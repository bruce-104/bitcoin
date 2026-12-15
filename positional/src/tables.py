"""Generate readable native observations and comparisons with no hidden rounding in deltas."""
import csv
from pathlib import Path
from statistics import median
base=Path(__file__).resolve().parents[1]
def read(name):
    with (base/'results'/name).open() as f:return list(csv.DictReader(f))
data=read('runs.csv')
out=[]
line=out.append
names=dict(pmaster='Master',ppoint='Precise',rcopy='Copy',rkeep='Keep')
def fmt(x,p=3):return f'{x:,.{p}f}'
def num(r,k):return float(r[k])
def table(cols):
    line('| '+' | '.join(cols)+' |')
    line('|---|'+'---:|'*(len(cols)-1))
def add(values):line('| '+' | '.join(map(str,values))+' |')
line('# Individual observations and matched changes')
line('')
line('See the [run ledger](../results/runs.csv) for raw bytes, worker CPU, cache state, hashes, write counters, startup, shutdown and compaction. A guest request is a completed virtual device read. Process GB are decimal. CPU is summed across node threads. Peak RSS is the node high-water mark through each interval. The two phases of a live test use the same process. The repeat RPCs use a second timed pass on the same process. The warm and fresh scan runs have one observation per build.')
line('')
for mode,phase,title in [
    ('live','','Validation from 965,000 through 965,288'),
    ('live','scan_','Full UTXO hash after that validation'),
    ('pressure','','Validation from 965,000 through 965,036 under pressure'),
    ('warm','','Warm validation from 965,144 through 965,288'),
    ('lookup','','Lookup RPCs at 965,000'),
    ('lookup','repeat_','Same lookup RPCs on the same process'),
    ('scan','','Full UTXO hash from a fresh node at 965,000'),
]:
    group=[r for r in data if r['mode']==mode]
    if not group:continue
    line('## '+title)
    line('')
    metrics=[('Wall s','wall_s',1,3),('CPU s','cpu_s',1,3),('Kernel s','system_s',1,3),('Process GB','read_bytes',1e9,4),
        ('Guest requests','device_reads',1,0),('Guest GB','device_read_bytes',1e9,4),('Major','major',1,0),
        ('Minor','minor',1,0),('Written MB','write_bytes',1e6,2),('Peak MiB','peak_MiB',1,1)]
    table(['Order','Build']+[x[0] for x in metrics])
    for r in group:
        add([r['tag'],names[r['arm']]]+[fmt(num(r,phase+k)/scale,p) for label,k,scale,p in metrics])
    line('')
    line('### Differences '+('between single observations' if mode in ('scan','warm') else 'between medians'))
    line('')
    line('Signed values are candidate minus reference. Ranges below describe paired changes for the same order. Percentages use the reference median. No percentage is assigned to a zero reference.')
    line('')
    table(['Reference','Build','Measure','Baseline','Result','Difference','Change','Paired range'])
    by={(r['arm'],r['tag']):r for r in group}
    arms=[a for a in names if any(r['arm']==a for r in group)]
    for a in arms:
        for b in arms[:arms.index(a)]:
            if b not in ('pmaster','ppoint','rcopy'):continue
            for i in [0,1,2,3,4,6,9]:
                label,key,scale,p=metrics[i]
                x=[];y=[]
                for r in group:
                    if r['arm']==a:
                        x.append(num(by[b,r['tag']],phase+key)/scale)
                        y.append(num(r,phase+key)/scale)
                u=median(x);v=median(y)
                ds=[t-s for t,s in zip(y,x)]
                digits=max(1,p)
                pct=f'{100*(v/u-1):+.2f}%' if u else '—'
                interval=f'{min(ds):+,.{digits}f} to {max(ds):+,.{digits}f}' if len(ds)>1 else '—'
                add([names[b],names[a],label,fmt(u,digits),fmt(v,digits),f'{v-u:+,.{digits}f}',pct,interval])
    line('')
line('## End-to-end accounting for the 288-block sessions')
line('')
line('Read and CPU counters cover launch through the final pre-shutdown sample. The guest counts also include shutdown. The sum of the four clocks excludes setup, harness gaps and external verification. Each order includes a separate stock-reader restart outside the clocks.')
line('')
table(['Order','Build','Launch s','Stop s','Sum s','Through scan GB','Through scan CPU s','Guest requests through stop','Missing spans','File refaults in scan'])
for r in data:
    if r['mode']!='live':continue
    add([r['tag'],names[r['arm']],*[fmt(num(r,k)) for k in ['startup_s','stop_s','measured_phases_s']],
         fmt(num(r,'through_last_read_bytes')/1e9),fmt(num(r,'through_last_cpu_s')),
         *[fmt(num(r,k),0) for k in ['through_stop_device_reads','missing_spans','scan_cg_workingset_refault_file']]])
line('')
line('## Open descriptors and file cache')
line('')
line('The descriptors are counted at phase boundaries. Cache residency refers to the original snapshot files. Each RPC lookup row ends at the first pass.')
line('')
table(['Order','Build','FDs before','FDs after','Table FDs','Snapshot FDs','Resident before','Resident after','Anonymous MiB','File MiB'])
for r in data:
    add([r['tag'],names[r['arm']],*[fmt(num(r,k),0) for k in ['pre_fd','after_fd','tables_fd','snapshot_fd']],
         *[fmt(num(r,k)*100,2)+'%' for k in ['pre','post']],*[fmt(num(r,k),1) for k in ['anon_MiB','file_MiB']]])
line('')
(base/'docs/native.md').write_text('\n'.join(out))
print('Rendered all',len(data),'native records and their phase comparisons.')
