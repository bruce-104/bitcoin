"""Reconstruct masks and validate the complete schedule from the archived records."""
import collections, csv, json, statistics
from fragment import base, arms, data, describe, measures, out, plan, runs
from statistics import median
items=data()
states=json.loads((out/'masks.json').read_text())
assert states=={mode:describe(items,mode) for mode,_ in runs}
def records(p):
    with p.open() as f:return list(csv.DictReader(f))
builds={r['arm']:r for r in records(base/'results/builds.csv')}
series=collections.defaultdict(list)
work=collections.defaultdict(set)
for i,(expect,r) in enumerate(zip(plan(),records(out/'runs.csv'),strict=True),1):
    cycle,mode,stop,arm=expect
    assert (int(r['seq']),int(r['cycle']),r['mode'],int(r['stop']),r['arm'])==(i,*expect)
    assert r['archive']==builds[arm]['archive'] and r['mask']==states[mode]['sha256']
    assert all(int(r[k])>=0 for k in measures) and int(r['wall_ns'])>0
    assert int(r['user_us'])+int(r['system_us'])==int(r['cpu_us'])
    assert int(r['settled_B'])>=int(r['guest_B']) and int(r['settled_requests'])>=int(r['guest_requests'])
    assert 0<int(r['payload_B']) and 0<int(r['logical_B']) and int(r['blocks'])>0
    if stop!=0:assert int(r['entries'])==len(items)*(stop if stop>0 else 8)
    else:assert int(r['entries'])>10**7
    lat=list(map(int,r['first_ns'].split()))
    assert len(lat)==(0 if stop<0 else len(items))
    if lat:
        assert min(lat)>0 and float(r['median_first_ns'])==median(lat)
        assert sum(lat)==int(r['first_total_ns'])<int(r['wall_ns'])
    else:assert r['median_first_ns']==r['first_total_ns']==''
    if arm in ('pmaster','ppoint'):assert int(r['hints'])==int(r['hinted_B'])==0
    if stop in (-1,1,128):
        expected=(8 if stop<0 else 1)*len(items) if arm in ('slead','sgrow') else 0
        assert int(r['hints'])==expected and int(r['hinted_B'])==expected*65536
    if arm in ('sroll','slead','sgrow') and stop in (512,4096,8192,32768,65536,0):
        assert int(r['hints'])>=len(items) and int(r['hinted_B'])<=int(r['hints'])*(4194304 if arm=='sgrow' else 524288)
    r['amp']=int(r['read_B'])/int(r['logical_B'])
    series[mode,stop,arm].append(r)
    work[stop].add(tuple(r[k] for k in ['blocks','logical_B','entries','payload_B','crc']))
assert all(len(sets)==1 for sets in work.values())
cols=['mode','stop','arm','metric','n','min','median','max','MAD','delta_vs_precise','pct_vs_precise']
with (out/'summary.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(cols)
    for mode,stop in runs:
        for arm in arms:
            g=series[mode,stop,arm]
            assert len(g)==5
            for k in measures+['cpu_us','median_first_ns','first_total_ns','amp']:
                if not g[0][k]:continue
                numbers=[float(r[k]) for r in g]
                m=median(numbers)
                ref=median(float(r[k]) for r in series[mode,stop,'ppoint'])
                w.writerow([mode,stop,arm,k,len(g),min(numbers),m,max(numbers),median(abs(v-m) for v in numbers),m-ref,(m/ref-1)*100 if ref else ''])
print('Verified',i,'isolated table runs including all mask digests, block reads, entry counts and content CRCs.')
for mode,stop in runs:
    print(mode,stop,'medians of elapsed ms, MB, settled requests and major faults')
    for a in arms:
        g=series[mode,stop,a]
        print(a,*[round(median(float(r[k]) for r in g)/scale,3) for k,scale in [('wall_ns',1e6),('read_B',1e6),('settled_requests',1),('major',1)]])
