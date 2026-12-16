import csv
from pathlib import Path
from statistics import median
out=Path(__file__).resolve().parents[1]/'results'
with (out/'mixed.csv').open() as f:rows=list(csv.DictReader(f))
assert len(rows)==len({(r['limit'],r['arm'],r['round']) for r in rows})==54
results=[]
for limit in (64,256,16384):
    for arm in ('vgroup','vfile','bcap'):
        group=[r for r in rows if int(r['limit'])==limit and r['arm']==arm]
        assert {int(r['round']) for r in group}==set(range(1,7))
        expected={'vgroup':0,'vfile':min(128,limit//5),'bcap':min(64,limit//20)}[arm]
        ordinary=min(64,limit//5-expected)
        for r in group:
            assert (int(r['hint_fds']),int(r['mapped_hints']))==(expected,128-expected)
            assert (int(r['ordinary_fds']),int(r['held']))==(ordinary,ordinary+expected)
            assert int(r['reads'])==128000 and int(r['reopens'])==2000*(64-ordinary)
            assert float(r['elapsed_s'])>0
        x=[float(r['elapsed_s']) for r in group]
        y=[float(r['user_s'])+float(r['kernel_s']) for r in group]
        stats=dict(limit=limit,arm=arm,hint_fds=expected,ordinary_fds=ordinary,reads=128000,
                   reopens=2000*(64-ordinary),median_s=median(x),min_s=min(x),max_s=max(x),
                   median_cpu_s=median(y),min_cpu_s=min(y),max_cpu_s=max(y))
        results.append(stats)
with (out/'mixed-medians.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(results)
print('Verified 54 mixed-reader runs.')
