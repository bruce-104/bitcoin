"""Generate auditable comparisons from completed runs. Units GB=10^9, MiB=2^20."""
from collections import defaultdict
from pathlib import Path
from statistics import median
from audit import read,res,table
import json, re
def fmt(x):
    return f'{x:,.3f}' if abs(x)<100 else f'{x:,.1f}'
def fmtdata(v):
    return fmt(median(v))+(f' [{fmt(min(v))}–{fmt(max(v))}]' if len(v)>1 else '')
def pct(x,y):
    return f'{(1-y/x)*100:+.2f}%' if x else '—'
def project(p):
    d=p['delta']
    return {'Wall s':p['wall_s'],'Connect s':p['work']['connect_ms']/1000,
        'Process read GB':d['read_bytes']/1e9,'Guest read GB':d['device_read_bytes']/1e9,
        'Guest read requests':d['device_reads'],'Process write MB':d['write_bytes']/1e6,
        'Guest write MB':d['device_write_bytes']/1e6,'CPU s':d['cpu_s'],'System CPU s':d['system_s'],
        'Peak RSS MiB':p['after']['VmHWM_KiB']/1024,'End anon MiB':p['after']['RssAnon_KiB']/1024,
        'Major faults':d['major'],'Minor faults':d['minor'],'File refaults, cgroup':d['cg_workingset_refault_file'],
        'End resident %':p['post']['fraction']*100,'Startup s':p['startup_s'],'Stop s':p['stop_s'],
        'DB growth MB':(p['db_end']-p['db_start'])/1e6,'Compactions completed':p['work']['compactions_finished'],
        'Compactions through stop':p['work_all']['compactions_finished'],'Full-lifetime guest GB read':(p['guest_stopped']['device_read_bytes']-p['guest_before_start']['device_read_bytes'])/1e9}
def main():
    ps=[read(f) for f in sorted(res.glob('trials/*/result.json'))]
    cohorts=defaultdict(lambda:defaultdict(list))
    for p in ps:
        tag=p['id'].split('-')[0]
        if re.fullmatch(r'rep[1-5]',tag):tag='rep'
        cohorts[(tag,p['blocks'],p['dbcache'],p['condition'],p['ballast_mib'])][p['arm']].append(p)
    out=['# Run-level results','', 'Every row represents a checked, restarted database. Each cohort lists medians and ranges. Savings use (reference − comparison) / reference, so a negative value denotes an increase. Pairwise percentages use the median of matched per-round savings. Guest counters include other activity. GB and MB are decimal. RSS includes file-backed pages. The raw CSV and per-trial JSON preserve integer counters.', '']
    flat=[]
    for key,g in sorted(cohorts.items()):
        tag,n,c,t,b=key
        out+= [f'## {tag} · {n} blocks · dbcache {c} · {t} · {b} MiB ballast','']
        if tag in {'preflight','squeeze'}:out+=['Pilot only. An independent Core regression test was active. Excluded from the quiet series.','']
        out+=['| Run | Replay s | Process GB | Guest GB | CPU s | Peak MiB | Major faults | DB Gets | Table MB | Read amplification |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
        for p in sorted((p for rows in g.values() for p in rows),key=lambda p:p['utc']):
            d=p['delta']
            logical=fmt(d['table_bytes']/1e6) if 'table_bytes' in d else '—'
            amp=fmt(d['amplification'])+'×' if 'amplification' in d else '—'
            out.append(f"| {p['id']} | {p['wall_s']:.3f} | {d['read_bytes']/1e9:.4f} | {d['device_read_bytes']/1e9:.4f} | {d['cpu_s']:.2f} | {p['after']['VmHWM_KiB']/1024:.1f} | {d['major']:,} | {d.get('db_gets','—')} | {logical} | {amp} |")
        out+=['']
        pairs=[('stock',a) for a in g if a!='stock']
        if 'meter' in g and 'random' in g:pairs.append(('meter','random'))
        for arm in ('prefetch','metadata'):
            if arm in g and 'random' in g:pairs.append(('random',arm))
        if 'prefetch' in g and 'metadata' in g:pairs.append(('prefetch','metadata'))
        for a,z in pairs:
            if a not in g:continue
            left={p['trial']:project(p) for p in g[a]}
            right={p['trial']:project(p) for p in g[z]}
            matched=sorted(left.keys() & right.keys())
            if not matched:continue
            out+=[f'| Metric | {a} | {z} | Saved | Savings | Paired savings |','|---|---:|---:|---:|---:|---:|']
            for k in left[matched[0]]:
                x=[left[i][k] for i in matched]
                y=[right[i][k] for i in matched]
                mx,my=median(x),median(y)
                paired=median((1-j/i)*100 for i,j in zip(x,y)) if all(x) else None
                pp=f'{paired:+.2f}%' if paired is not None else '—'
                out.append(f'| {k} | {fmtdata(x)} | {fmtdata(y)} | {fmt(mx-my)} | {pct(mx,my)} | {pp} |')
                flat.append(dict(group=tag,blocks=n,dbcache=c,condition=t,ballast=b,ref=a,other=z,metric=k,count=len(x),before=mx,after=my,change=mx-my,pct_saved=(1-my/mx)*100 if mx else None,paired_pct_saved=paired,ref_min=min(x),ref_max=max(x),other_min=min(y),other_max=max(y)))
            out+=['']
    (res/'comparisons.md').write_text('\n'.join(out))
    if flat:table(flat,res/'comparisons.csv')
    if (res/'mechanism.jsonl').exists():
        aux=defaultdict(list)
        for l in (res/'mechanism.jsonl').read_text().splitlines():
            row=json.loads(l)
            aux[row['profile'],row['method']].append(row)
        table([dict(profile=k[0],method=k[1],n=len(v),**{field:median(r[field] for r in v) for field in ('ops','logical','us_per_op','time_ns','cpu_s','read_bytes','device_read_bytes','major','minor','before_pages','after_pages')},min_ns=min(r['time_ns'] for r in v),max_ns=max(r['time_ns'] for r in v)) for k,v in sorted(aux.items())],res/'mechanism.csv')
if __name__=='__main__':main()
