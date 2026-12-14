"""Generate readable per-run tables and ordered pair comparisons from the audited CSV files."""
from pathlib import Path
from statistics import median
import csv, collections

root=Path(__file__).resolve().parents[1]
def records(name):
    with (root/'results'/name).open() as f:return list(csv.DictReader(f))
runs=records('runs.csv')
after=records('transitions.csv')
labels={'latest':'Master','point':'Precise','pipeline12defer':'Nested + delay','fifoserial':'Grouped serial',
        'fifo12':'Ordered 12','fifo48':'Ordered 48','fifo12defer':'Ordered + delay','fifo12tidy':'Delay + cleanup'}
V={
'wall_s':('Wall s',1,3),'cpu_s':('CPU s',1,2),'system_s':('Kernel s',1,2),'user_s':('User s',1,2),
'read_bytes':('Process GB',1e9,4),'write_bytes':('Written MB',1e6,2),'device_reads':('Guest requests',1,0),
'device_read_bytes':('Guest GB',1e9,4),'peak_MiB':('Peak MiB',1,1),'anon_end_MiB':('Anon MiB',1,1),
'prevout_cpu_s':('Prevout CPU s',1,2),'role_prevout_voluntary':('Worker switches',1,0),
'role_http_voluntary':('HTTP switches',1,0),'scripts_cpu_s':('Scripts s',1,2),
'cg_workingset_refault_file':('Refaults',1,0),'pre':('Resident %',.01,2),
'missing_spans':('Missing spans',1,0),'short_spans':('1–4 pages',1,0),
'combined_wall_s':('Combined s',1,3),'combined_cpu_s':('Combined CPU s',1,2),
'combined_read_bytes':('Combined GB',1e9,4),'combined_device_reads':('Combined requests',1,0),
'major':('Major faults',1,0),'minor':('Minor faults',1,0),'startup_s':('Startup s',1,3),'stop_s':('Stop s',1,3),
'db_change_B':('DB growth MB',1e6,3),'all_batch_flushes':('Flushes',1,0),'all_compactions_finished':('Compactions',1,0),
'median_batch_ms':('Median batch ms',1,2),'p95_batch_ms':('P95 batch ms',1,2),'amortized_us':('µs per lookup',1,2)}
out=[]
def add(line=''):out.append(line)
def row(fields):add('| '+' | '.join(str(x) for x in fields)+' |')
def head(first,cols):
    row([first,*cols])
    row(['---',*['---:' for _ in cols]])
def values(r,k):
    return [float(a[k])/V[k][1] for a in r]
def fmt(k,v,sign=False):
    n=V[k][2] or int(v!=int(v))
    return format(v,('+' if sign else '')+',.'+str(n)+'f').replace('-','−')
def table(rs,metrics,summary=False):
    ks=metrics.split()
    head('Build' if summary else 'Tag · build',[V[k][0] for k in ks])
    if summary:
        for key in labels:
            group=[r for r in rs if r['arm']==key]
            if not group:continue
            row([labels[key]+' ×'+str(len(group)),*[fmt(k,median(values(group,k))) for k in ks]])
    else:
        for r in rs:
            link='../results/'+('replays' if r.get('mode','replay')=='replay' else 'scans')+'/'+r['id']+'/result.json'
            row(['['+r['tag']+' · '+labels[r['arm']]+']('+link+')',*[fmt(k,values([r],k)[0]) for k in ks]])
    add()
def compare(rs,base,key,metrics):
    left=[r for r in rs if r['arm']==base]
    right=[r for r in rs if r['arm']==key]
    assert left and [r['tag'] for r in left]==[r['tag'] for r in right]
    add('#### '+labels[key]+' compared with '+labels[base]);add()
    head('Measure',[labels[base],labels[key],'Absolute','Change','Lowest and highest paired change'])
    for k in metrics.split():
        x,y=values(left,k),values(right,k)
        a,b=median(x),median(y)
        pairs=[100*(v/u-1) for u,v in zip(x,y) if u]
        if not pairs or not a:continue
        pct=lambda p:format(p,'+.2f').replace('-','−')+'%'
        row([V[k][0],fmt(k,a),fmt(k,b),fmt(k,b-a,True),pct(100*(b/a-1)),pct(min(pairs))+' to '+pct(max(pairs)) if len(pairs)>1 else 'Single run'])
    add()
main='wall_s cpu_s system_s read_bytes device_reads peak_MiB'
worker='prevout_cpu_s role_prevout_voluntary role_http_voluntary scripts_cpu_s'
total='combined_wall_s combined_cpu_s combined_read_bytes combined_device_reads'
add('# Individual mainnet observations and matched medians');add()
add('Every tag links to a raw record. Rows under **Runs** follow the recorded order. Each median uses the rows above it, independently for each column. Differences subtract the first numeric column from the second and use the first as denominator. Paired changes use the same tag. GB and MB are decimal, MiB is binary. Guest counters cover the entire virtual disk. Worker and HTTP switches are voluntary.');add()
for title,tags,pairs,extras in [
    ('Initial controls','base',[],''),
    ('Scheduling screen','screen',[('fifoserial','fifo12')],worker),
    ('Matched predecessor comparison','joint back',[('pipeline12defer','fifo12defer'),('latest','fifo12defer')],worker),
    ('Cold validation before the live scan','depth depthrev',[('latest','fifo12'),('point','fifo12'),('fifo12','fifo12defer'),('latest','fifo12defer')],worker),
    ('Subsequent same-process scan','after',[('latest','fifo12'),('latest','fifo12defer'),('point','fifo12defer')],total),
    ('Two workers','workers2',[('point','fifo12')],worker),
    ('Short pressure test','pressure flipped',[('latest','fifo12'),('point','fifo12'),('latest','fifo12defer')],'anon_end_MiB cg_workingset_refault_file'),
    ('Sustained pressure','sustained',[('point','fifo12'),('fifo12','fifo12defer')],'anon_end_MiB cg_workingset_refault_file'),
    ('Warm validation','warm',[('latest','fifo12')],worker),
    ('Sparse RPC queries','sparse again',[('latest','fifo12'),('point','fifo12defer')],'amortized_us median_batch_ms p95_batch_ms'),
    ('Independent cold full scans','full backward',[('latest','fifo12'),('latest','fifo12defer')],'major minor')]:
    group=after if tags=='after' else [r for r in runs if r['tag'] in tags.split()]
    add('## '+title);add()
    add('**Runs**');add()
    table(group,main)
    if len(tags.split())>1 or tags=='after':
        add('**Medians**');add()
        table(group,main,True)
    if tags=='after':
        table(group,'pre missing_spans short_spans device_read_bytes write_bytes')
    if extras:table(group,extras)
    for x,y in pairs:compare(group,x,y,main+' '+extras)
add('## Other validation counters');add()
valid=[r for r in runs if r['mode']=='replay']
table(valid,'user_s device_read_bytes write_bytes major minor')
table(valid,'startup_s stop_s db_change_B all_batch_flushes all_compactions_finished')
add('Counts in the last table cover launch through shutdown, including the extra RPC in the two live-scan groups. For all remaining counters, [download the full ledger](../results/runs.csv).')
(root/'docs/ledger.md').write_text('\n'.join(out)+'\n')
