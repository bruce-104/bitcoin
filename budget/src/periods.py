"""Break out actual logged block connection and verification time from harness elapsed."""
import csv,json,re,gzip,statistics
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'results'
def write(name,rows):
    with (out/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
blocks=[]
periods=[]
with (out/'runs.csv').open() as f:runs=list(csv.DictReader(f))
for r in runs:
    d=out/'replays'/r['id']
    times=json.loads((d/'result.json').read_text())['elapsed_per_block']
    lines=gzip.decompress((d/'debug.log.gz').read_bytes()).decode()
    connect=list(map(float,re.findall(r'Connect block: ([0-9.]+)ms',lines)))
    verify=re.findall(r'Verify ([0-9]+) txins: ([0-9.]+)ms',lines)
    assert len(times)==len(connect)==len(verify)==int(r['blocks'])
    assert abs(sum(connect)/1000-float(r['connect_s']))<1e-6
    prev=0
    group=[]
    for i,t in enumerate(times):
        item=dict(run=r['id'],arm=r['arm'],mode=r['mode'],tag=r['tag'],height=965001+i,
                  elapsed_ms=1000*(t-prev),connect_ms=connect[i],verify_ms=float(verify[i][1]),inputs=int(verify[i][0]))
        group.append(item)
        prev=t
    blocks.extend(group)
    bounds=[0,1,36]+([72,144,216,288] if len(times)>36 else [])
    for lo,hi in zip(bounds,bounds[1:]):
        part=group[lo:hi]
        periods.append(dict(run=r['id'],arm=r['arm'],mode=r['mode'],tag=r['tag'],start=965001+lo,end=965000+hi,
                            **{k:sum(x[k] for x in part) for k in ['inputs','elapsed_ms','connect_ms','verify_ms']}))
assert all([x['inputs'] for x in blocks if x['run']==r['id']]==[x['inputs'] for x in blocks if x['run']==runs[0]['id']][:int(r['blocks'])] for r in runs)
write('blocks.csv',blocks)
write('periods.csv',periods)
print('Reconciled',len(blocks),'block windows and',len(periods),'intervals.')
# Is the difference concentrated in the first table opens?
deltas=[]
for run in runs:
    if run['arm']=='vmaster':continue
    for reference in runs:
        if reference['tag']!=run['tag'] or reference['arm'] not in ['vmaster','vgroup','vfile']:continue
        rank=['vmaster','vpoint','vorder','vgroup','vfile','bcap']
        if rank.index(reference['arm'])>=rank.index(run['arm']):continue
        left=[b for b in blocks if b['run']==reference['id']]
        right=[b for b in blocks if b['run']==run['id']]
        for skip in [0,1,36]:
            if skip>=len(left):continue
            for k in ['elapsed_ms','connect_ms','verify_ms']:
                x,y=[sum(b[k] for b in side[skip:])/1000 for side in (left,right)]
                diffs=[(r[k]-l[k]) for l,r in zip(left[skip:],right[skip:])]
                deltas.append(dict(mode=run['mode'],tag=run['tag'],base=reference['arm'],arm=run['arm'],skip=skip,
                    timer=k,n=len(diffs),base_s=x,candidate_s=y,change_s=y-x,pct=(y/x-1)*100,
                    median_block_delta_ms=statistics.median(diffs),faster_blocks=sum(v<0 for v in diffs)))
write('sensitivity.csv',deltas)
