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
for i in range(1,7):
    for w in ((1,4) if i<=2 else (4,)):
        for a in ('vgroup','vfile'):
            d=load(out/f'trace/{i}-{w}-{a}.json')
            assert (d['trial'],d['workers'],d['arm'],d['library'],d['trace'],d['fixture'])==(i,w,a,libs[a],known,fixture)
            assert d['pre']['fraction']<.0001 and d['pre']['pages']==2776806
            extra=d['after_tail']['resident']-337694
            assert 0<=extra<=d['pre']['resident']
            assert (d['fds']>=331)==(a=='vfile')
            for phase in ['cold','hot','nohint']:
                v=d[phase]
                x=v['delta']
                assert diff(v['before'],v['after'])==x and x['cg_oom_kill']==0 and v['wall_s']>0
                checks.add((d['tail'],v['checksum']))
                assert x['read_bytes']>=0 and x['device_reads']>=0
                # 889886 distinct demanded pages beyond the suffix. Targeted
                # eviction may leave some of them resident before the clock.
                cold_bytes=889886*4096
                if phase=='cold':
                    assert x['read_bytes']%4096==0
                    assert cold_bytes-extra*4096<=x['read_bytes']<=cold_bytes
                else:
                    assert x['read_bytes']==0
                rows.append(dict(trial=i,workers=w,arm=a,phase=phase,wall_s=v['wall_s'],fds=d['fds'],
                                 **{k:x[k] for k in 'cpu_s user_s system_s major minor read_bytes device_reads device_read_bytes'.split()}))
assert len(checks)==1 and len(rows)==48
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
            assert len(pair)==(2 if w==1 else 6)
            stats.append(dict(workers=w,phase=p,arm=a,**{k:median(r[k] for r in pair) for k in list(pair[0])[4:]}))
emit('trace-medians.csv',stats)
pairs=[]
for i in range(1,7):
    for w in ((1,4) if i<=2 else (4,)):
        for p in ('cold','hot','nohint'):
            selected=[r for r in rows if (r['trial'],r['workers'],r['phase'])==(i,w,p)]
            left,right=selected
            assert left['arm']=='vgroup' and right['arm']=='vfile'

            pairs.append(dict(trial=i,workers=w,phase=p,first='vgroup' if (w==4 and i in (1,3,6)) or (w==1 and i==2) else 'vfile',
                              **{k:right[k]-left[k] for k in list(left)[4:]}))
emit('trace-paired.csv',pairs)
for key in ('wall_s','cpu_s','system_s'):
    for omit in (False,True):
        sub=[r for r in rows if r['workers']==4 and r['phase']=='cold' and not(omit and r['trial']==3)]
        a,b=[median(r[key] for r in sub if r['arm']==arm) for arm in ('vgroup','vfile')]
        print(key,'drop trial 3',omit,a,b,100*(b/a-1))
print('Verified 48 offset replay phases and identical checksums',checks)
