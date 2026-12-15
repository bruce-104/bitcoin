"""Separate the first block, sustained work and remaining scan time.
The prior hint trace labels heights only. It is never used as a native measurement.
"""
from pathlib import Path
from statistics import median
from math import ceil
import csv, json
base=Path(__file__).resolve().parents[1]
lab=base.parent
out=base/'results'
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
def write(p,rows):
    with (out/p).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
order={'pmaster':'Master','ppoint':'Precise','rcopy':'Copy','rkeep':'Keep'}
trace=read(lab/'pointcost/results/trace-blocks.csv')
meta=json.loads((lab/'results/blocks-288.json').read_text())
assert len(trace)==len(meta)==288 and sum(int(r['hints']) for r in trace)==721525
for r,m in zip(trace,meta):assert int(r['height'])==m['height']
blocks=[]
whole=[]
for tag in ['first','second']:
    runs={}
    for arm in order:
        src=out/f'replays/{tag}-288-default-cold-01-{arm}/result.json'
        d=json.loads(src.read_text())
        ts=d['elapsed_per_block']
        x=[v-u for u,v in zip([0]+ts,ts)]
        assert len(x)==288 and all(v>0 for v in x) and 0<=d['wall_s']-sum(x)<.01
        runs[arm]=x
    for i,m in enumerate(meta):
        block=dict(tag=tag,height=m['height'],transactions=m['transactions'],prior_hints=int(trace[i]['hints']))
        for arm in order:
            block[arm+'_ms']=1000*runs[arm][i]
        for arm in ['rcopy','rkeep']:
            for ref in ['pmaster','ppoint']:
                block[arm+'_minus_'+ref+'_ms']=1000*(runs[arm][i]-runs[ref][i])
        blocks.append(block)
    for arm,x in runs.items():
        for label,ids in [
                ('first',[0]),('early',range(1,36)),('middle',range(36,144)),('late',range(144,288)),
                ('all',range(288)),('without_first',range(1,288)),
                ('light',[i for i in range(1,288) if int(trace[i]['hints'])<1000]),
                ('medium',[i for i in range(1,288) if 1000<=int(trace[i]['hints'])<4000]),
                ('heavy',[i for i in range(1,288) if int(trace[i]['hints'])>=4000])]:
            values=[x[i] for i in ids]
            count=len(ids)
            assert count>0
            row=dict(tag=tag,arm=arm,period=label,n=count,prior_hints=sum(int(trace[i]['hints']) for i in ids),
                     wall_s=sum(values),median_ms=median(values)*1000,p95_ms=sorted(values)[ceil(.95*count)-1]*1000)
            for ref in ('pmaster','ppoint'):
                delta=[x[i]-runs[ref][i] for i in ids]
                row[ref+'_delta_s']=sum(delta)
                row[ref+'_median_delta_ms']=1000*median(delta)
                row[ref+'_faster']=sum(v<0 for v in delta)
            whole.append(row)
write('blocks.csv',blocks)
write('periods.csv',whole)
doc=['# Where the validation time changed','',
     'The times below come from successive local block-submission replies. A range sum excludes work before the first call and after the final reply. The node and its caches stay live between blocks. Blocks are correlated observations. The two schedules remain the units of replication.','',
     'The [block ledger](../results/blocks.csv) contains the same heights side by side. The [period ledger](../results/periods.csv) also reports groups by hint count in the [earlier captured trace](../../pointcost/docs/trace.md). Those counts describe point demand in a different execution of the same chain. They do not establish this trial’s page hits, cache decisions or requests. All demand groups exclude the first block. This is a descriptive breakdown selected after seeing order variability.','']
def table(title,fields):
    doc.extend(['## '+title,'','| '+' | '.join(fields)+' |','|---|'+'---:|'*(len(fields)-1)])
def row(*v):doc.append('| '+' | '.join(map(str,v))+' |')
for tag in ['first','second']:
    table('Initial order' if tag=='first' else 'Reverse order',
          ['Build','Block 1 s','2–36 s','37–144 s','145–288 s','Median ms','p95 ms','Faster than Precise, 2–288','Change vs Precise, 2–288 s'])
    for arm,n in order.items():
        g={r['period']:r for r in whole if r['tag']==tag and r['arm']==arm}
        row(n,*[f"{g[k]['wall_s']:.3f}" for k in ['first','early','middle','late']],
            f"{g['all']['median_ms']:.1f}",f"{g['all']['p95_ms']:.1f}",
            g['without_first']['ppoint_faster'] if arm!='ppoint' else '—',
            f"{g['without_first']['ppoint_delta_s']:+.3f}" if arm!='ppoint' else '—')
    doc.append('')
table('Change from Precise by earlier point demand',['Hints per block','Blocks','Copy first s','Copy reverse s','Keep first s','Keep reverse s'])
for period,title in [('light','Below 1,000'),('medium','1,000 to 3,999'),('heavy','At least 4,000')]:
    r={(r['arm'],r['tag']):r for r in whole if r['period']==period}
    row(title,r['pmaster','first']['n'],*[f"{r[a,t]['ppoint_delta_s']:+.3f}" for a in ('rcopy','rkeep') for t in ('first','second')])
doc.extend(['','A negative change is shorter elapsed time for the candidate. The per-block p95 uses the nearest rank. These are elapsed RPC intervals, with no per-block CPU claim.',''])
(base/'docs/periods.md').write_text('\n'.join(doc))
print('Checked all',len(blocks)*len(order),'submission intervals and both 288-block orders.')
