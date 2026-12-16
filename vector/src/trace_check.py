"""Audit the isolated file-read measurements using the recorded Linux counters."""
from pathlib import Path
import csv,json,sys
from statistics import median
root=Path(__file__).resolve().parents[1]
out=root/'results'
sys.path.insert(0,str(root.parent/'src'))
from measure import diff
from replay import sha
def load(p):return json.loads(p.read_text())
with (out/'builds.csv').open() as f:libs={r['arm']:r['archive'] for r in csv.DictReader(f)}
source=root.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
known=sha(source/'trace.bin.gz')
fixture=sha(root.parent/'results/steady-fixture.json')
checks=set()
rows=[]
for i in (1,2):
    for w in (1,4):
        for a in ('vgroup','vfile'):
            d=load(out/f'trace/{i}-{w}-{a}.json')
            assert (d['trial'],d['workers'],d['arm'],d['library'],d['trace'],d['fixture'])==(i,w,a,libs[a],known,fixture)
            assert d['pre']['fraction']<.0001 and d['pre']['pages']==2776806
            assert d['after_tail']['resident']>=337694
            assert (d['fds']>=331)==(a=='vfile')
            for phase in ['cold','hot','nohint']:
                v=d[phase]
                x=v['delta']
                assert diff(v['before'],v['after'])==x and x['cg_oom_kill']==0 and v['wall_s']>0
                checks.add((d['tail'],v['checksum']))
                assert x['read_bytes']>=0 and x['device_reads']>=0
                rows.append(dict(trial=i,workers=w,arm=a,phase=phase,wall_s=v['wall_s'],fds=d['fds'],
                                 **{k:x[k] for k in 'cpu_s user_s system_s major minor read_bytes device_reads device_read_bytes'.split()}))
assert len(checks)==1 and len(rows)==24
def emit(name,items):
    with (out/name).open('w') as f:
        writer=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
emit('trace.csv',rows)
stats=[]
for w in (1,4):
    for p in ('cold','hot','nohint'):
        for a in ('vgroup','vfile'):
            pair=[r for r in rows if (r['workers'],r['phase'],r['arm'])==(w,p,a)]
            assert len(pair)==2
            stats.append(dict(workers=w,phase=p,arm=a,**{k:median(r[k] for r in pair) for k in list(pair[0])[4:]}))
emit('trace-medians.csv',stats)
print('Verified 24 offset replay phases and identical checksums',checks)
