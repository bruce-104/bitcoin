"""Audit the 16 separate LevelDB processes, query commitments, and before/after samples."""
import csv, json, sys, datetime
from pathlib import Path
from statistics import median
lab=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(lab/'src'))
from measure import diff
from replay import sha
out=lab/'positional/results/layout'
def get(p):return json.loads(p.read_text())
meta=get(out/'created.json')
assert get(out/'closed.json')==meta['tables']
assert meta['fixture_sha256']==sha(lab/'results/steady-fixture.json')
assert meta['query_sha256']==get(lab/'fifo/results/scans/sparse-lookup-cold-latest/result.json')['query_sha256']
assert meta['seen']==165734792 and meta['hits']==16384 and 9e6<meta['kept']<12e6
with (out.parent/'builds.csv').open() as f:builds={r['arm']:r for r in csv.DictReader(f)}
for a in builds:assert meta['builds'][a]['archive']==builds[a]['archive']
pages=sum((v['bytes']+4095)//4096 for v in meta['tables'].values())
rows=[]
ids=[]
arms=list(builds)
previous_time=None
for tag,cap,sequence in [('one',8,arms),('two',96,arms[2:]+arms[:2]),('three',96,(arms[2:]+arms[:2])[::-1]),('four',8,arms[::-1])]:
    for a in sequence:
        key=f'{tag}-{cap}-{a}'
        ids.append(key)
        d=get(out/(key+'.json'))
        assert (d['id'],d['capacity'],d['arm'],d['sha256'])==(key,cap,a,meta['builds'][a]['sha256'])
        utc=datetime.datetime.fromisoformat(d['utc'])
        assert previous_time is None or previous_time<utc
        previous_time=utc
        assert d['cold']['pages']==pages and d['cold']['resident']==0
        assert [r['phase'] for r in d['phases']]==['first','repeat','hot','scan']
        prev={}
        for r in d['phases']:
            phase=r['phase']
            q=r['delta']
            assert q==diff(r['before'],r['after']) and q['cg_oom_kill']==0
            assert r['wall_ns']>0 and r['user_us']+r['system_us']>0
            assert 0<=r['charge']<=cap*2**20
            assert r['resident']['pages']==pages and r['resident']['fraction']==r['resident']['resident']/pages
            c=r['counters']
            assert c['rejected']==0
            assert r['calls']=={k:v-prev.get(k,0) for k,v in c.items()}
            prev=c
            if phase=='scan':
                assert r['ops']==meta['kept'] and r['digest']==meta['digest']
                assert r['calls']['preads']==r['calls']['hints']==0
            else:
                assert r['ops']==16384
                if a=='pmaster':assert c['hints']==c['preads']==0
                if a=='ppoint':assert r['calls']['hints']==r['ops'] and not c['preads']
                if a=='rcopy':assert r['calls']['preads']==r['ops'] and not c['hints']
                if a=='rkeep':assert 0<=r['calls']['preads']<=r['ops'] and not c['hints']
            assert bool(r['charge'])==(a=='rkeep')
            assert bool(c['advised'])==(a in ('rcopy','rkeep'))
            rows.append(dict(id=key,order=tag,capacity_MiB=cap,arm=a,phase=phase,ops=r['ops'],digest=r['digest'],
                wall_ms=r['wall_ns']/1e6,cpu_ms=(r['user_us']+r['system_us'])/1000,kernel_ms=r['system_us']/1000,
                read_MB=q['read_bytes']/1e6,guest_requests=q['device_reads'],guest_MB=q['device_read_bytes']/1e6,
                major=q['major'],minor=q['minor'],cache_MiB=r['charge']/2**20,resident_MiB=r['resident']['resident']/256,
                after_fd=r['after']['fd_total'],peak_MiB=r['after']['VmHWM_KiB']/1024,**r['calls']))
assert len(rows)==64 and set(ids)=={p.stem for p in out.glob('*-*.json')}
assert len({r['digest'] for r in rows if r['phase'] in ('first','repeat')})==1
assert len({r['digest'] for r in rows if r['phase']=='hot'})==1
def save(name,data):
    with (out/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(data)
save('runs.csv',rows)
stats=[]
for cap in [8,96]:
    for phase in ['first','repeat','hot','scan']:
        for a in arms:
            matches=[r for r in rows if r['capacity_MiB']==cap and r['arm']==a and r['phase']==phase]
            assert len(matches)==2
            for k in list(matches[0])[7:]:
                x=[r[k] for r in matches]
                stats.append(dict(cache_MiB=cap,arm=a,phase=phase,metric=k,n=len(x),minimum=min(x),median=median(x),maximum=max(x)))
save('medians.csv',stats)
print('Verified 64 subset phases, including 16 hash-checked scans of',meta['kept'],'rebuilt entries.')
