"""Full offline verification of the point-cost cohort. No checkout or full node needed."""
import collections,csv,gzip,hashlib,json,re,statistics,struct,sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
project=Path(__file__).resolve().parents[1]
res=project/'results'
sys.path.insert(0,str(project.parent/'followup/src'))
import report as old
import measure
read=old.read
sha=old.prior.hashfile
table=old.prior.table
def records(p):
    with p.open() as f:return list(csv.DictReader(f))
def runfiles():
    bfile=res/'builds.csv'
    arms={b['arm']:b['binary'] for b in records(bfile)}
    for arm in ('latest','point'):assert old.binaries[arm]==arms[arm]
    old.binaries.update(arms)
    rows=[]
    for f in sorted(res.glob('*/*/result.json')):
        d=read(f)
        r=old.collect(f)
        if r['mode']=='replay':
            args=[a for a in d['args'] if a.startswith('-prevoutfetchthreads=')]
            expected={'workers4':4,'workers16':16}.get(r['tag'])
            assert args==([f'-prevoutfetchthreads={expected}'] if expected else [])
            r['workers']=expected or 8
            log=gzip.open(f.parent/'debug.log.gz','rb').read().decode()
            assert f"Block input prevout fetching uses {r['workers']} additional threads" in log
            assert r['ballast_mib']==(8192 if r['blocks']==36 else 0)
            assert r['dbcache']==('64' if r['blocks']==36 else 'default')
            assert r['tips']==r['blocks']
            assert r['all_batch_flushes']==5 and r['all_compactions_finished']==1
            assert r['db_change_B']=={288:91298502,36:22431744}[r['blocks']]
            assert all(r[k]==0 for k in ('batch_flushes','compactions_finished','compactions_started'))
            if r['arm']=='pointtrace':
                assert all(d['after'][k]==0 for k in ('advice_errors','overflow','errors'))
                assert d['delta']['calls']==721525
        r['guest_mean_read_B']=r['device_read_bytes']/r['device_reads'] if r['device_reads'] else ''
        r['guest_other_B']=r['device_read_bytes']-r['read_bytes']
        r['pre_pct']=100*r['pre']
        r['post_pct']=100*r['post']
        rows.append(r)
    rows.sort(key=lambda r:r['utc'])
    print('Checked',dict(collections.Counter(r['mode'] for r in rows)),'against source binaries and original mainnet commitments.')
    return rows

def inventory(rows):
    expect=[]
    def plan(tag,arms,mode='replay',condition='cold',blocks=288):
        label=f"{blocks}-{'64' if blocks==36 else 'default'}-{condition}-01" if mode=='replay' else f'{mode}-{condition}'
        expect.extend([f'{tag}-{label}-{arm}' for arm in arms.split()])
    plan('capture','pointtrace')
    plan('reference','latest point')
    plan('screen','once pairs plainread')
    plan('refine','defer point once3')
    plan('workers4','point defer latest')
    plan('confirm','fdhint point defer latest')
    plan('pressure','latest once3 point defer',blocks=36)
    plan('reversed','defer point latest',blocks=36)
    plan('sparse','latest point defer once3','lookup')
    plan('sparse','defer point latest','lookup','warm')
    plan('warm','latest defer point',condition='warm')
    plan('full','latest point defer','scan')
    plan('back','defer point latest','scan')
    plan('workers16','latest defer point')
    plan('lookup2','latest point defer','lookup','warm')
    plan('lookup2','once3 defer point latest','lookup')
    names=[r['id'] for r in rows]
    assert names==expect,(set(expect)-set(names),set(names)-set(expect))
    assert not list(res.glob('*/*/state.json')) and not list(res.glob('*/*/check.json'))
    for a,b in zip(rows,rows[1:]):
        import datetime
        start=lambda r:datetime.datetime.fromisoformat(r['utc'])
        assert (start(b)-start(a)).total_seconds()>=a['wall_s']
    assert (res/'fixture-before.log').read_text()==(res/'fixture-after.log').read_text()
    assert (res/'fixture-before.log').read_bytes()==(res/'fixture-final.log').read_bytes()
    manifest=project.parent/'results/steady-fixture.json'
    files=read(manifest)
    assert (res/'fixture-after.log').read_text().split()==[sha(manifest),str(len(files)),'files',str(sum(m['bytes'] for m in files.values())),'bytes']
    print(len(names),'runs in recorded order. Verified fixture digest, file count and lengths.')

def trace():
    path=res/'replays/capture-288-default-cold-01-pointtrace'
    d=read(path/'result.json')
    bounds=read(path/'boundaries.json')
    blocks=read(project.parent/'results/blocks-288.json')
    assert len(bounds)==289 and all(a<=b for a,b in zip(bounds,bounds[1:]))
    assert [965001+i for i,(a,b) in enumerate(zip(bounds,bounds[1:])) if a==b]==[
        block['height'] for block in blocks if block['transactions']==1]==[965038,965128]
    assert bounds[0]==d['before']['calls'] and bounds[-1]==d['after']['calls']
    assert bounds[36]-bounds[0]==110815
    tables={int(Path(f).stem):v['bytes'] for f,v in read(project.parent/'results/steady-fixture.json').items()
            if f.startswith('chainstate_snapshot/') and f.endswith('.ldb')}
    assert 1726 not in tables and b'Level-0 table #1726: 451 bytes OK' in gzip.open(path/'debug.log.gz','rb').read()
    tables[1726]=451
    buf=gzip.open(path/'trace.bin.gz','rb').read()
    assert len(buf)==16*(bounds[-1]-bounds[0])
    base=bounds[0]
    seen=set()
    offsets=set()
    rows=[]
    newly=hit=0
    for i,(lo,hi) in enumerate(zip(bounds,bounds[1:])):
        keys='hints logical_block_B aligned_hint_B pages fully_resident nonresident_pages tiny_file new_pages'.split()
        c=collections.Counter(dict.fromkeys(keys,0))
        for f,o,n,mask in struct.iter_unpack('=4I',memoryview(buf)[(lo-base)*16:(hi-base)*16]):
            assert 5<=n and o+n<=tables[f]
            a=o//4096
            pages=(o+n+4095)//4096-a
            assert 1<=pages<=4 and mask<1<<pages
            offsets.add((f,o))
            c['hints']+=1
            c['logical_block_B']+=n
            c['aligned_hint_B']+=n+o%4096
            c['pages']+=pages
            c['fully_resident']+=int(mask.bit_count()==pages)
            c['nonresident_pages']+=pages-mask.bit_count()
            c['tiny_file']+=int(f==1726)
            for j in range(pages):
                if (f,a+j) in seen:continue
                seen.add((f,a+j))
                c['new_pages']+=1
                if mask>>j&1:hit+=1
                else:newly+=1
        rows.append(dict(height=965001+i,**c,cumulative_pages=len(seen),cumulative_blocks=len(offsets)))
    totals=collections.Counter()
    for r in rows:totals.update(r)
    assert (len(seen),len(offsets),hit,newly)==(983498,548714,93609,889889)
    assert (totals['fully_resident'],totals['tiny_file'],totals['aligned_hint_B'])==(227970,512,4456304053)
    print('Trace checked.',totals['hints'],'hints,',totals['logical_block_B'],'data block bytes including trailers,',totals['pages'],'page references.')
    return rows

def micro():
    hot=records(res/'hot.csv')
    arms='point once once3 defer pairs fdhint'.split()
    assert len(hot)==120 and len({r['checksum'] for r in hot})==1
    assert all(int(r['ops'])==262144 and r['major']==r['inblock']=='0' for r in hot)
    out=[]
    for arm in arms:
        ns=[]
        for i in range(1,11):
            pair={r['advise']:float(r['cpu_ns'])/int(r['ops']) for r in hot if r['arm']==arm and int(r['round'])==i}
            ns.append(pair['1']-pair['0'])
        out.append(dict(arm=arm,pairs=len(ns),min_ns=min(ns),median_ns=statistics.median(ns),max_ns=max(ns)))
    table(out,res/'hot-summary.csv')
    t=res/'tests'
    for arm in arms[1:]:
        lines=(t/f'{arm}-test.log').read_text().splitlines()
        assert len(lines)==(5 if arm=='fdhint' else 10) and all(v.startswith('PASS ') for v in lines)
    log=lambda name:(t/f'defer-{name}.log').read_text()
    assert '850 test cases out of 850 passed' in log('unit')
    assert '80% tests passed, 1 tests failed out of 5' in log('leveldb')
    assert '100% tests passed, 0 tests failed out of 5' in log('leveldb-retry')
    hidden=t/'hidden'
    counted=(hidden/'observed.log').read_text()
    def failure(raw,path):
        assert 'HiddenValuesAreRemoved' in raw and 'failed: [ tiny, ' in raw and ' ] == [ tiny ]' in raw
        data=path.read_text()
        one=data.index('Compacted 6@0 + 1@1 files')
        two=data.index('compacted to: files[ 0 1 1 0 0 0 0 ]',one)
        three=data.index('Manual compaction at level-0',two)
        assert '(end)' in data[three:]
    failure(log('leveldb'),t/'defer-first-db.log')
    failure(counted,hidden/'counted-db.log')
    assert re.findall(r'mapped hints across the entire process (\d+)',counted)==['4','4','4','4','3']
    assert counted.count('PASSED 1 tests')==4
    binaries=[l.split()[0] for l in (hidden/'binaries.txt').read_text().splitlines()]
    assert len(binaries)==3 and binaries[-1] in counted
    builds=dict(zip(['latest','point','defer'],binaries))
    for v in records(project.parent/'followup/results/tests/hidden/matched.csv'):
        if v['arm'] in ('latest','point'):assert v['sha256']==builds[v['arm']]
    panel=records(hidden/'matched.csv')
    assert len(panel)==240 and {(r['arm'],int(r['round'])) for r in panel}=={(k,i) for k in builds for i in range(1,81)}
    for obs in panel:
        assert obs['sha256']==builds[obs['arm']]
        if obs['result']=='pass':
            assert int(obs['rc'])==0
        else:
            assert obs['result']=='old-version' and int(obs['rc'])!=0
            name=f"matched-{int(obs['round']):03}-{obs['arm']}"
            raw=gzip.open(hidden/(name+'.stdout.gz'),'rb').read()
            assert hashlib.sha256(raw).hexdigest()==obs['output_sha256']
            failure(raw.decode(),hidden/(name+'.db.log'))
    print('Compaction reproduction checked.',collections.Counter((v['arm'],v['result']) for v in panel))
    for name,n in [('functional',9),('extra',8)]:
        ok=[l for l in log(name).splitlines() if '✓ Passed' in l]
        assert len(ok)==n+1 and ok[-1].startswith('ALL')
    print('Checked hot-file passes, semantic tests and upstream suites.')

def offsets():
    runs=[]
    policies={'exact':(0,0,1),'lead':(0,0,128),'adjacent':(1,0,128),'local':(1,64,128),'window':(16,8,128),'future':(72,4,128)}
    extra={'eight':(0,0,8),'sixteen':(0,0,16),'again':(0,0,128),'ordered':(1,0,128)}
    original=sha(res/'replays/capture-288-default-cold-01-pointtrace/trace.bin.gz')
    model={(int(v['blocks_in_batch']),int(v['max_gap_pages'])):v for v in records(res/'locality.csv')}
    for f in sorted((res/'offsets').glob('*.json')):
        r=read(f)
        assert f.name==f"{r['round']}-{r['arm']}.json"
        assert (r['batch'],r['gap'],r['lead'])=={**policies,**extra}[r['arm']]
        assert r['used']==721013 and r['trace']==original and r['fixture']==old.fixture
        assert r['pre']['pages']==r['post']['pages']==2776806 and r['pre']['fraction']<.0001
        assert r['delta']==measure.diff(r['before'],r['after']) and r['delta']['cg_oom_kill']==0
        assert r['delta']['write_bytes']==0 and abs(r['wall_s']-r['tail_s']-r['demand_s'])<.1
        if r['batch'] and r['arm']!='ordered':
            pred=model[r['batch'],r['gap']]
            assert r['calls']==int(pred['missing_runs'])+331
            assert r['submitted_pages']==int(pred['bytes'])//4096-1
        else:assert r['calls']==721013+331
        runs.append(dict(**{k:v for k,v in r.items() if k not in ['before','after','delta','pre','post']},
                         **r['delta'],pre=r['pre']['fraction'],post=r['post']['fraction'],peak_MiB=r['after']['VmHWM_KiB']/1024))
    runs.sort(key=lambda r:r['utc'])
    sequence=[]
    for group in [policies,extra]:
        sequence.extend([(a,1) for a in group]+[(a,2) for a in reversed(group)])
        assert len({r['binary'] for r in runs if r['arm'] in group})==1
    assert [(r['arm'],r['round']) for r in runs]==sequence
    for k in ('checksum','tail_checksum'):assert len({r[k] for r in runs})==1
    print(len(runs),'offset passes with identical checksums and checked model spans.')
    table(runs,res/'offsets.csv')

if __name__=='__main__':
    main=runfiles()
    inventory(main)
    table(main,res/'runs.csv')
    table(trace(),res/'trace-blocks.csv')
    micro()
    offsets()
