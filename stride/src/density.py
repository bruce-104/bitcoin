"""Matched block strata, exploratory. Never estimate CPU from elapsed time."""
import csv,statistics
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(file):
    with (root/'results'/file).open() as f:return list(csv.DictReader(f))
claims={int(r['height']):{k:int(v) for k,v in r.items()} for r in read('claims.csv')}
def bucket(r):
    if r['height']==965001:return 'opening'
    if not r['claims64']:return 'empty'
    fraction=r['multi64']/r['claims64']
    return 'low' if fraction<.25 else ('middle' if fraction<.5 else 'high')
byrun={}
for b in read('blocks.csv'):
    if b['mode']=='pressure':continue
    key=(b['mode'],b['tag'],b['arm'])
    group=byrun.setdefault(key,{})
    h=int(b['height'])
    assert h not in group
    group[h]=b
rows=[]
for mode,tag,arm in byrun:
    if arm!='s64':continue
    ref=byrun[mode,tag,'vgroup']
    new=byrun[mode,tag,'s64']
    assert ref.keys()==new.keys()==claims.keys()
    for which in ['opening','low','middle','high','empty']:
        ids=[h for h,r in claims.items() if bucket(r)==which]
        for timer in ['elapsed_ms','connect_ms','verify_ms']:
            x=[float(ref[h][timer]) for h in ids]
            y=[float(new[h][timer]) for h in ids]
            delta=[b-a for a,b in zip(x,y)]
            rows.append(dict(workers=4 if mode=='four' else 2,tag=tag,stratum=which,blocks=len(ids),
                 claims64=sum(claims[h]['claims64'] for h in ids),two_batches=sum(claims[h]['multi64'] for h in ids),
                 estimated_batches_saved=sum(claims[h]['batches32']-claims[h]['batches64'] for h in ids),
                 timer=timer,group32_s=sum(x)/1000,gather64_s=sum(y)/1000,
                 delta_s=sum(delta)/1000,pct=(sum(y)/sum(x)-1)*100 if sum(x)>0 else '',
                 median_delta_ms=statistics.median(delta),faster=sum(d<0 for d in delta)))
    assert sum(r['blocks'] for r in rows if r['tag']==tag and r['timer']=='connect_ms')==288
with (root/'results/density.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
lines=['# Does waiting for a second batch matter?', '',
'These are exploratory comparisons of matching block heights from the same worker configuration. The [input model](model.md) estimates how often a 64-input group would need two batches. Low means less than 25% of the groups, middle means 25% to below 50% and high means at least 50%. The opening block and two blocks without queued inputs are separate. The thresholds were chosen after examining the claim distribution.','',
'Connect measures elapsed time within Core. Positive differences mean Gather 64 was slower. The final column counts blocks with a shorter connection time. The [ledger](../results/density.csv) also gives submission time and the nested input check clock. These observations share a process and cache. They cannot isolate blocking time or measure per-block CPU.','',
'| Workers | Order | Estimated two-batch share | Blocks | Group 32 s | Gather 64 s | Change s | Change % | Median Δ ms | Faster blocks |',
'|---:|---|---|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:
    if r['timer']=='connect_ms':
        lines.append('| {workers} | {tag} | {stratum} | {blocks} | {group32_s:.3f} | {gather64_s:.3f} | {delta_s:+.3f} | {pct:+.2f}% | {median_delta_ms:+.2f} | {faster} |'.format(**r))
(root/'docs/density.md').write_text('\n'.join(lines)+'\n')
