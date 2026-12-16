"""Recompute offset coverage and verify the actual file-reader measurements."""
import csv,gzip,json,struct,sys
from collections import Counter
from pathlib import Path
from statistics import median
if not __debug__:raise RuntimeError("Assertions required")
root=Path(__file__).resolve().parents[1]
out=root/'results'
sys.path.insert(0,str(root.parent/'src'))
from measure import diff
from replay import sha
def load(p):return json.loads(p.read_text())
with (out/'builds.csv').open() as f:libs={r['arm']:r['archive'] for r in csv.DictReader(f)}
source=root.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace/trace.bin.gz'
known=sha(source)
with gzip.open(source) as f:
    hits=Counter(file for file,*rest in struct.iter_unpack('<IIII',f.read()) if file!=1726)
assert sum(hits.values())==721013
manifest=root.parent/'results/steady-fixture.json'
fixture=sha(manifest)
eligible=[int(Path(k).stem) for k,v in sorted(load(manifest).items())
          if k.startswith('chainstate_snapshot/') and k.endswith('.ldb') and v['bytes']>4096]
assert len(eligible)==330
checks=set()
rows=[]
plan=[('vgroup',16384,0),('bcap',256,12),('bcap',640,32),('bcap',16384,64),('vfile',16384,330)]
for i in [1,2]:
    for a,limit,cap in plan:
        d=load(out/f'trace/{i}-{cap}.json')
        assert (d['trial'],d['workers'],d['arm'],d['library'],d['trace'],d['fixture'])==(i,4,a,libs[a],known,fixture)
        assert (d['limit'],d['cap'],d['fds'])==(limit,cap,3+cap)
        assert d['retained']==sorted(eligible[:cap])
        coverage=sum(hits[x] for x in d['retained'])
        assert d['pre']['fraction']<.0001 and d['pre']['pages']==2776806
        extra=d['after_tail']['resident']-337694
        assert 0<=extra<=d['pre']['resident']
        for phase in ['cold','hot','nohint']:
            v=d[phase]
            x=v['delta']
            assert diff(v['before'],v['after'])==x and x['cg_oom_kill']==0 and v['wall_s']>0
            checks.add((d['tail'],v['checksum']))
            assert x['device_reads']>=0 and x['read_bytes']%4096==0
            # 889886 distinct replay pages beyond the suffix. Cold staging
            # may leave some already resident, bounded by the measured extra.
            if phase=='cold':
                assert (889886-extra)*4096<=x['read_bytes']<=889886*4096
            else:
                assert x['read_bytes']==0
            rows.append(dict(trial=i,arm=a,limit=limit,cap=cap,phase=phase,covered_offsets=coverage,
                        coverage_pct=100*coverage/721013,wall_s=v['wall_s'],
                        **{k:x[k] for k in 'cpu_s user_s system_s major minor read_bytes device_reads device_read_bytes'.split()}))
assert len(checks)==1 and len(rows)==30
def emit(name,items):
    with (out/name).open('w') as f:
        writer=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
emit('trace.csv',rows)
stats=[]
for p in ('cold','hot','nohint'):
    for a,limit,cap in plan:
        pair=[r for r in rows if (r['phase'],r['cap'])==(p,cap)]
        assert len(pair)==2
        stats.append(dict(arm=a,limit=limit,cap=cap,phase=p,**{k:median(r[k] for r in pair) for k in list(pair[0])[5:]}))
emit('trace-medians.csv',stats)
print('Verified 30 offset replay phases and identical checksums',checks)
