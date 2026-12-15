"""Verify logical equality and mechanism for the seek-only probes."""
import csv, json, collections
from statistics import median
from seeks import out, base, arms, cases, changes, plan, measures
def records(p):
    with p.open() as f:return list(csv.DictReader(f))
masks=json.loads((base/'results/fragment/masks.json').read_text())
builds={r['arm']:r['archive'] for r in records(base/'results/builds.csv')}
assert changes()[1]==(base/'patches/seek-probe.patch').read_text()
logical=collections.defaultdict(set)
series=collections.defaultdict(list)
for i,(expected,r) in enumerate(zip(plan(),records(out/'runs.csv'),strict=True),1):
    cycle,mode,n,arm=expected
    assert (int(r['seq']),int(r['cycle']),r['mode'],int(r['length']),r['arm'])==(i,*expected)
    assert r['archive']==builds[arms[arm]] and r['mask']==masks[mode]['sha256']
    assert all(int(r[k])>=0 for k in measures)
    assert int(r['cpu_us'])==int(r['user_us'])+int(r['system_us'])
    assert int(r['entries'])==192*n and int(r['settled_requests'])>=int(r['guest_requests'])
    assert int(r['settled_B'])>=int(r['guest_B'])
    logical[n].add(tuple(r[k] for k in ['crc','entries','blocks','logical_B','payload_B']))
    if arm in ('pmaster','ppoint'):assert int(r['hints'])==int(r['hinted_B'])==0
    if arm=='first':assert int(r['hints'])==192 and int(r['hinted_B'])<int(r['logical_B'])
    if arm=='each':
        assert 192<int(r['hints'])<=int(r['blocks']) and int(r['hinted_B'])<=int(r['logical_B'])
        if n==1:assert int(r['hinted_B'])==int(r['logical_B'])
    if arm=='slead':assert int(r['hints'])>=192
    series[mode,n,arm].append(r)
assert all(len(s)==1 for s in logical.values())
short=next(iter(logical[1]))
assert all(tuple(r[k] for k in ['crc','entries','blocks','logical_B','payload_B'])==short
    for r in records(base/'results/fragment/runs.csv') if r['stop']=='-1')
print('Verified',i,'isolated seek comparisons. Identical logical reads, checksums, returned bytes and counts at each length.')
with (out/'summary.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['mode','length','arm','metric','n','min','median','max','MAD','delta_vs_precise','pct_vs_precise'])
    for mode,n in cases:
        for arm in arms:
            g=series[mode,n,arm]
            assert len(g)==5
            for k in measures+['cpu_us']:
                nums=[int(r[k]) for r in g]
                m=median(nums)
                ref=median(int(r[k]) for r in series[mode,n,'ppoint'])
                w.writerow([mode,n,arm,k,len(nums),min(nums),m,max(nums),median(abs(x-m) for x in nums),m-ref,(m/ref-1)*100 if ref else ''])
            print(mode,n,arm,*[round(median(int(r[k]) for r in g)/scale,3) for k,scale in [('wall_ns',1e6),('read_B',1e6),('settled_requests',1),('major',1)]])
