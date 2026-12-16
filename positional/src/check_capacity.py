"""Check coverage against the source trace, including independent unlimited-cache counts."""
import csv, gzip, itertools, json, struct
from pathlib import Path
from statistics import median
base=Path(__file__).resolve().parents[1]
out=base/'results'
ref=base.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
def rows(name):
    with (out/name).open() as f:return list(csv.DictReader(f))
builds={r['arm']:r for r in rows('builds.csv')}
assert (out/'capacity.sha256').read_text().split()==[builds['rkeep']['archive'],'rkeep/libleveldb.a']
earlier=gzip.open(ref/'trace.bin.gz','rb').read()
stream=struct.iter_unpack('<IIII',earlier)
b=json.loads((ref/'boundaries.json').read_text())
assert len(b)==289 and b[-1]-b[0]==len(earlier)//16==721525
modes=[1,8,32,1000000]
caps=[0,1<<20,3984588]+[n<<20 for n in [4,8,16,32,64,96,128,256,512,1024,2048,4096]]
keys={}
eligible=charge=cold=0
cold_distances=[]
hits={n:[0,0,0,0] for n in modes}
for block,(start,stop) in enumerate(zip(b,b[1:]),965001):
    for i in range(stop-start):
        file,offset,size,mask=next(stream)
        if file==1726:
            assert offset+size<=451
            continue
        pages=(offset%4096+size+4095)//4096
        assert 0<=mask<1<<pages and size>5
        missing=pages-mask.bit_count()
        key=(file<<32)+offset
        eligible+=1
        charge+=size-5
        cold+=int(bool(missing))
        if key in keys:
            firstblock,firstindex,oldblock,oldindex,oldsize=keys[key]
            assert oldsize==size
            if missing:
                assert block==oldblock
                cold_distances.append(i-oldindex)
            for n in modes:
                # The first completed group including the key makes it visible indefinitely.
                if firstblock!=block or firstindex//n!=i//n:
                    totals=hits[n]
                    totals[0]+=1
                    totals[1]+=size-5
                    totals[2]+=int(bool(missing))
                    totals[3]+=missing
        else:
            firstblock,firstindex=block,i
        keys[key]=(firstblock,firstindex,block,i,size)
assert next(stream,None) is None
assert (eligible,len(keys),cold,charge)==(721013,548713,493555,2978744716)
assert len(cold_distances)==4871 and max(cold_distances)==35 and cold_distances.count(1)==3730
assert hits[1][0]==eligible-len(keys)
del keys,stream,earlier
control={r['mode']:r for r in rows('logical.csv')}
observed=int(control['rkeep']['block_hits'])
assert observed==16396 and int(control['rcopy']['point_preads'])==eligible
assert int(control['rkeep']['point_preads'])==eligible-observed
assert int(control['rcopy']['copied_B'])-5*eligible==charge
config=gzip.open(out/'replays/first-288-default-cold-01-rkeep/debug.log.gz','rt').read()
assert 'resized coinsdb cache to 7.6 MiB' in config
facts=[{k:int(v) for k,v in r.items()} for r in rows('capacity.csv')]
index={(r['capacity_B'],r['id_offset'],r['publication_batch']):r for r in facts}
assert len(index)==len(facts)==len(caps)*4*len(modes)
for s,n in itertools.product([0,63,246,1000],modes):
    for cap in caps:
        r=index[cap,s,n]
        assert (r['eligible'],r['logical_charge_B'],r['unique'],r['trace_cold'])==(eligible,charge,548713,cold)
        assert r['end_charge_B']>=0 and r['end_charge_B']<=cap+15
        count=[r[k] for k in ('hits','hit_charge_B','hits_on_trace_miss','missing_pages_on_hit')]
        if cap==0:assert count==[0]*4 and not r['end_charge_B']
        else:assert count[2:]==hits[n][2:]
        if cap==caps[-1]:assert count==hits[n]
        assert 0<=count[0]<=hits[n][0] and 0<=count[1]<=hits[n][1]
def hitlist(cap,n):return [r['hits'] for r in facts if r['capacity_B']==cap and r['publication_batch']==n]
lines=['# Would a larger block cache reduce storage requests?','',
    'The full-node Keep diagnostic served 16,396 of 721,525 point-block accesses from LevelDB’s LRU. The [native trials](native.md) produced effectively the same number of guest requests as Precise. A separate replay asks how many *additional logical hits* would be possible with a larger cache, and whether they would have avoided a recorded miss in the kernel cache.','',
    '## Inputs and assumptions','',
    'The [prior mainnet trace](../../pointcost/docs/trace.md) supplies file numbers, byte offsets, block lengths and page-residency masks immediately before each selective hint. The workload and logical byte count agree with this study. The replay omits 512 accesses to a 451-byte file that would use the mapped fallback, leaving 721,013 accesses, 548,713 distinct file and offset pairs and 172,300 repeats. The recorded masks come from an earlier Precise-style run. They are held fixed across counterfactual cache sizes.','',
    'The [C++ replay](../src/capacity.cc) uses the actual sharded LevelDB LRU from Keep. Each entry is charged the uncompressed block length without its five-byte trailer. It stores no payload. Stable file IDs begin in first-touch order. Four offsets for those IDs vary the shard assignments. Reopening a real table can give it a new ID. There is no table churn, thread timing, duplicate in-flight suppression, simulated reclaim or competition for actual page-cache memory.','',
    'The snapshot received 7.6 MiB of coins database cache after startup rebalance. Core assigns half to the LevelDB block cache. The 3.8 MiB row approximates that allocation. The other sizes are sensitivity tests. The database cache option also controls other memory pools. Changing it does not directly select the LRU sizes in this table.','',
    'For each recorded Bitcoin block the replay groups consecutive lookups. It delays all missing entries until the end of each group. Repeated misses may replace an entry. A group of one represents immediate visibility. The full-block column waits for the next block. These are approximate schedules, including one with the default worker count as its group size. They are unrelated to the native code and carry no timing information.','',
    '## Logical hits by admission delay','',
    'Cells report medians across four shard assignments. The [raw grid](../results/capacity.csv) contains all 240 configurations. The last column divides the eight-at-a-time median by the 721,013 eligible accesses.','',
    '| Budget MiB | Immediate | Every 8 | Every 32 | After block | Every 8 hit rate |',
    '|---:|---:|---:|---:|---:|---:|']
for cap in caps:
    g=[median(hitlist(cap,n)) for n in modes]
    label='3.8' if cap==3984588 else f'{cap//(1<<20):,}'
    lines.append('| '+label+' | '+' | '.join(f'{v:,.1f}' for v in g)+f' | {100*g[1]/eligible:.2f}% |')
lines+=['','## Where the added hits land','',
    'Exactly 4,871 repeats touched at least one page recorded as absent. All followed an earlier lookup of that block within the same Bitcoin block and at most 35 trace positions later. Of these, 3,730 were consecutive. The recorded trace spans concurrent readers. A page may already have an outstanding read when a second worker observes it missing. A repeated observation of a missing page cannot identify another dispatched device request.','',
    '| Admission | Min–max hits at 3.8 MiB | Hits on prior nonresident pages at any tested positive capacity |',
    '|---|---:|---:|']
for label,n in zip(['Immediate','Every 8','Every 32','After block'],modes):
    v=hitlist(3984588,n)
    lines.append(f'| {label} | {min(v):,}–{max(v):,} | {hits[n][2]:,} |')
lines+=['','At a fixed schedule, increasing capacity from 1 MiB through 4 GiB adds hits exclusively on point ranges that were already fully resident in the earlier trace. A larger application cache could still reduce system calls, copies and decoding. These data give little reason to expect fewer cold device requests from that change alone. The approximate eight-at-a-time prediction is close to the measured Keep hit count. It is a sensitivity check chosen after observing the node. The model does not predict the effects of greater memory pressure.','',
    'The offline audit independently reconstructs the fully retained case from the trace at all four delays, checks the no-cache limit and count bounds, and checks the constant overlap with recorded missing pages at every nonzero capacity. Replay with Bash from the workspace root using `bash lab/positional/src/capacity.sh` after building the Keep library.','']
(base/'docs/capacity.md').write_text('\n'.join(lines))
print('Verified 240 cache configurations against the trace and four independently counted no-eviction controls.')
