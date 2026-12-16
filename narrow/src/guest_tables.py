"""Describe emulation separately. Paired deltas keep the two file groups distinct."""
from pathlib import Path
import csv
from statistics import median
base=Path(__file__).resolve().parents[1]
out=base/'results'
data=list(csv.DictReader((out/'guest.csv').open()))
arms={'nmaster':'Master','npoint':'Precise','ntail':'Suffix'}
widths=[128,512,2048,8192]
phases=dict(opened='Open eight tables',one='Through block 1',early='Through block 36',quarter='Through block 72',
            half='Through block 144',all='Through block 288',repeat='Immediate repeat',scan='Full table walk',total='Open, points, repeat and walk')
rows={}
for r in data:
    if r['arm'] not in arms:continue
    assert r['guest_B']==r['process_B']
    if r['phase']=='repeat':assert r['requests']==r['process_B']=='0'
    key=int(r['window_KiB']),r['arm'],r['phase'],int(r['group'])
    rows[key]={k:float(r[k]) for k in ['process_B','requests','wall_ms','cpu_ms','major','minor','resident_B','files_B','logical_B','peak_KiB','hints','hint_B']}
for w in widths:
    for a in arms:
        for g in [0,1]:
            parts=[rows[w,a,p,g] for p in ('all','repeat','scan')]
            both={k:parts[-1][k] if k in ['peak_KiB','resident_B','files_B'] else sum(s[k] for s in parts) for k in parts[0]}
            assert both['process_B']==both['files_B']==both['resident_B']
            rows[w,a,'total',g]=both
lines=['# Linux table experiments under emulation','',
       'Each row represents two groups of eight disjoint tables in opposite build orders. Group 0 runs master first. Group 1 runs Suffix first. Reported medians are midpoints. The difference between groups combines workload and order. All clocks are emulated and include measurement overhead. They cannot predict hardware latency or node CPU time.','',
       'Through each block boundary the counters include open. Repeat and walk are incremental. The walk follows both point passes on the same mappings. Peak RSS is cumulative. Process and virtual disk read bytes agreed at these boundaries. No virtual writes or hint errors were observed. Logical point bytes count the selected data blocks including trailers. Logical walk bytes count key and value payloads.','',
       'See [all individual checkpoints](../results/guest.csv), [ranges](../results/guest-stats.csv) and [paired differences](../results/guest-pairs.csv). The earlier control build pair is included only in the individual file.','']
def table(h):
    lines.extend(['| '+' | '.join(h)+' |','|---|'+'---:|'*(len(h)-1)])
def add(values):
    lines.append('| '+' | '.join(map(str,values))+' |')
paired=[]
for p,title in phases.items():
    lines.extend(['## '+title,''])
    table(['KiB','Build','Read MB','Requests','Group 0','Group 1','CPU ms','Wall ms','Major','Peak MiB','Resident %'])
    for w in widths:
        for a in arms:
            pair=[rows[w,a,p,g] for g in [0,1]]
            def fmt(k,d=1,scale=1):return f'{median(z[k] for z in pair)/scale:,.{d}f}'
            add([w,arms[a],fmt('process_B',3,1e6),fmt('requests'),*[f"{z['requests']:,.0f}" for z in pair],
                fmt('cpu_ms'),fmt('wall_ms'),fmt('major'),fmt('peak_KiB',1,1024),
                f"{median(z['resident_B']/z['files_B'] for z in pair):.2%}"])
            for b in list(arms)[:list(arms).index(a)]:
                for g in [0,1]:
                    for k,y in pair[g].items():
                        x=rows[w,b,p,g][k]
                        paired.append(dict(window_KiB=w,phase=p,group=g,base=b,arm=a,metric=k,base_value=x,value=y,
                                           delta=y-x,pct=100*(y/x-1) if x else ''))
    lines.extend(['','### Change between medians',''])
    table(['KiB','Reference','Build','Δ MB','Read %','Δ requests','Requests %','Δ CPU ms','CPU %'])
    for w in widths:
        for b,a in [('nmaster','npoint'),('nmaster','ntail'),('npoint','ntail')]:
            values=[w,arms[b],arms[a]]
            for k,s,d in [('process_B',1e6,3),('requests',1,1),('cpu_ms',1,1)]:
                x,y=[median(rows[w,t,p,g][k] for g in [0,1])/s for t in (b,a)]
                values.extend([f'{y-x:+,.{d}f}',f'{100*(y/x-1):+.2f}%' if x else '—'])
            add(values)
    lines.append('')
with (out/'guest-pairs.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=list(paired[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(paired)
(base/'docs/guest.md').write_text('\n'.join(lines))
print('Verified full read totals and rendered',len(paired),'paired guest changes.')
