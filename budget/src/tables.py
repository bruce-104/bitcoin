"""Render source medians and individual runs from the raw measurements."""
import csv
from pathlib import Path
from statistics import median
project=Path(__file__).resolve().parents[1]
def read(name):
    with (project/'results'/name).open() as f:return list(csv.DictReader(f))
runs=read('runs.csv')
labels=dict(vmaster='Master',vgroup='Group 32',vfile='Group FD',bcap='Bounded FD')
modes=dict(cold='288 blocks · 4 lookup workers and -par=4 · reversed orders',
           limited='288 blocks · same settings with a 256 descriptor limit',
           pressure='36 blocks under memory pressure · 8 lookup workers and -par=3')
out=['# Native results by configuration','',
'All times are seconds. Linux process read and write GB are decimal. Requests cover the entire virtual device. Each order uses a new node from the same file-verified mainnet state. Worker CPU comes from per-thread ticks. Connection and input verification timers come from Core’s benchmark log. Verification is nested within connection. Both are elapsed timers. The HTTP worker handles the RPC and validation work including some script checks.','',
'See the [full ledger](../results/runs.csv), [medians and ranges](../results/medians.csv), [within-order comparisons](../results/paired.csv), [intervals](../results/periods.csv) and [individual blocks](../results/blocks.csv).','']
def row(vals):out.append('| '+' | '.join(map(str,vals))+' |')
def header(vals):
    row(vals)
    row(['---']+['---:']*(len(vals)-1))
metrics=[('Wall','wall_s',1,3),('Connect','connect_s',1,3),('Input checks','verify_s',1,3),('CPU','cpu_s',1,3),('Kernel','system_s',1,3),('Read GB','read_bytes',1e9,4),('Requests','device_reads',1,0),('Peak MiB','peak_MiB',1,1)]
roles=[('Prevout CPU','prevout_cpu_s',1,3),('Of which kernel','prevout_kernel_s',1,3),('Script CPU','scripts_cpu_s',1,3),('HTTP CPU','http_cpu_s',1,3),('Voluntary prevout switches','role_prevout_voluntary',1,0),('Major','major',1,0),('Minor','minor',1,0),('File cache %','post',.01,2),('FDs','after_fd',1,0),('Table FDs','tables_fd',1,0),('Snapshot FDs','snapshot_fd',1,0)]
interval=[('Launch','startup_s',1,3),('Stop','stop_s',1,3),('Start + validation','start_plus_validation_s',1,3),('CPU through validation','through_validation_cpu_s',1,2),('GB through validation','through_validation_bytes',1e9,4),('Requests through stop','through_stop_device_reads',1,0),('DB Δ MB','db_change_B',1e6,3),('Compactions','all_compactions_finished',1,0),('Batch flushes','all_batch_flushes',1,0)]
def fmt(x,p):return f'{x:,.{p}f}'
for mode,title in modes.items():
    group=[r for r in runs if r['mode']==mode]
    if not group:continue
    arms=[a for a in labels if any(r['arm']==a for r in group)]
    out.extend(['## '+title,''])
    scan=[('Scan s','scan_wall_s',1,3),('Scan CPU','scan_cpu_s',1,3),('Scan GB','scan_read_bytes',1e9,4),('Scan requests','scan_device_reads',1,0),('Missing spans','missing_spans',1,0),('Joint s','combined_wall_s',1,3),('Joint CPU','combined_cpu_s',1,3),('Joint GB','combined_read_bytes',1e9,4)] if mode=='cold' else []
    for name,cols,aggregate in ([('Single live scan per build in the first order',scan,False)] if scan else [])+[('Medians',metrics,True),('Every observation in order',metrics,False),('Thread groups and cache',roles,False),('Launch and deferred work',interval,False)]:
        out.extend(['### '+name,''])
        header(([] if aggregate else ['Order'])+['Build']+[c[0] for c in cols])
        if aggregate:
            for a in arms:
                row([labels[a]]+[fmt(median(float(r[k])/s for r in group if r['arm']==a),max(p,1)) for label,k,s,p in cols])
        else:
            for r in group:
                if not r.get(cols[0][1]):continue
                row([r['tag'],labels[r['arm']]]+[fmt(float(r[k])/s,p) for label,k,s,p in cols])
        out.append('')
    out.extend(['### Changes relative to each earlier build','','Signed values are differences between medians. The range uses candidate minus control within each order. Positive values mean an increase.',''])
    header(['Reference','Candidate','Measure','Before','After','Δ','Δ %','Paired range'])
    for a in arms:
        for b in arms[:arms.index(a)]:
            for label,k,s,p in metrics+roles[:5]+roles[-3:]:
                def vals(arm):return {r['tag']:float(r[k])/s for r in group if r['arm']==arm}
                x,y=vals(b),vals(a)
                assert x.keys()==y.keys()
                u,v=median(x.values()),median(y.values())
                delta=[y[t]-x[t] for t in x]
                p=max(p,1)
                row([labels[b],labels[a],label,fmt(u,p),fmt(v,p),f'{v-u:+,.{p}f}',f'{100*(v/u-1):+.2f}%' if u else '—',f'{min(delta):+,.{p}f} to {max(delta):+,.{p}f}'])
    out.append('')
(project/'docs/tables.md').write_text('\n'.join(out))
print('Rendered',len(runs),'native records.')
