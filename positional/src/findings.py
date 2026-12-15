"""Recompute the decision tables using raw observations and separate controls."""
from pathlib import Path
from statistics import median
import csv, sys, json
base=Path(__file__).resolve().parents[1]
out=base/'results'
def read(name):
    with (out/name).open() as f:return list(csv.DictReader(f))
native=read('runs.csv')
names={'pmaster':'Master','ppoint':'Precise','rcopy':'Copy','rkeep':'Keep'}
def group(label,arm):return [r for r in native if r['mode']==label and r['arm']==arm]
def med(label,arm,k):return median(float(r[k]) for r in group(label,arm))
def fmt(v,places=2):return f'{v:,.{places}f}'
lines=[]
def say(s=''):lines.append(s)
def header(*titles):
    say('| '+' | '.join(titles)+' |')
    say('|---|'+'---:|'*(len(titles)-1))
def row(*data):say('| '+' | '.join(map(str,data))+' |')
def table(title,condition,cols):
    if not group(condition,'pmaster'):return
    say('## '+title)
    say()
    header('Build',*[title for title,_,_,_ in cols])
    for a,n in names.items():
        row(n,*[fmt(med(condition,a,k)/scale,p) for _,k,scale,p in cols])
    say()
def changes(title,condition,metrics):
    if not group(condition,'pmaster'):return
    say('### '+title)
    say()
    header('Reader','Reference','Metric','Reference median','Reader median','Difference','Change','Paired differences')
    pairs={(r['arm'],r['tag']):r for r in native if r['mode']==condition}
    for a,b in [('ppoint','pmaster'),('rcopy','pmaster'),('rkeep','pmaster'),('rcopy','ppoint'),('rkeep','ppoint'),('rkeep','rcopy')]:
        for label,k,scale,p in metrics:
            x=med(condition,b,k)/scale
            y=med(condition,a,k)/scale
            delta=[(float(r[k])-float(pairs[b,r['tag']][k]))/scale for r in group(condition,a)]
            sign=lambda v:f'{v:+,.{max(1,p)}f}'
            row(names[a],names[b],label,fmt(x,p),fmt(y,p),sign(y-x),f'{(y/x-1)*100:+.2f}%' if x else '—',', '.join(map(sign,delta)))
    say()
core=[('Wall s','wall_s',1,3),('CPU s','cpu_s',1,3),('Kernel s','system_s',1,3),('Process GB','read_bytes',1e9,4),
      ('Guest requests','device_reads',1,1),('Guest GB','device_read_bytes',1e9,4),('Peak MiB','peak_MiB',1,1)]
say('# Cost breakdown and trade-offs')
say()
say('All mainnet entries use the uninstrumented builds. Values are medians of two matched orders unless stated otherwise. A positive difference means an increase. Percentages compare unrounded medians. Process and whole-guest counters have different scopes. Guest requests count completed virtual device reads. GB and MB are decimal. The [full observation tables](native.md) and [pair ledger](../results/paired.csv) include individual outcomes.')
say()
table('288 blocks from 965,000', 'live', core)
changes('Validation costs', 'live', core[:5]+[core[-1]])
table('Where CPU time went during validation','live',[
    ('User s','user_s',1,3),('Kernel s','system_s',1,3),('Prevout CPU s','prevout_cpu_s',1,3),('Prevout kernel s','prevout_kernel_s',1,3),
    ('Script CPU s','scripts_cpu_s',1,3),('Prevout voluntary switches','role_prevout_voluntary',1,1),('Read calls','syscr',1,1),
    ('Minor faults','minor',1,1),('Major faults','major',1,1)])
say('Prevout and script thread totals are sampled CPU counters, with user and kernel components included. Only part of a change in total node CPU can be attributed to the reader. Read calls include other system calls counted in Linux syscr. The two matched orders are too few to resolve small differences.')
say()
table('Memory at the end of validation','live',[
    ('Peak MiB','peak_MiB',1,1),('File RSS MiB','file_MiB',1,1),('Anon RSS MiB','anon_MiB',1,1),
    ('Source pages resident %','post',.01,3),('Source pages MiB','pre_scan_resident',256,1),
    ('All FDs','after_fd',1,1),('Snapshot FDs','snapshot_fd',1,1),('Missing spans','missing_spans',1,1)])
say('The process can have few file-backed pages in its resident set while the kernel still holds gigabytes of the same files. Peak RSS and final anonymous RSS are different quantities. Descriptor counts exclude transient opens between samples.')
say()
table('Live full hash after the 288 blocks','live',[(label,'scan_'+k,scale,p) for label,k,scale,p in core])
table('Paired validation plus scan','live',[
    ('Wall s','combined_wall_s',1,3),('CPU s','combined_cpu_s',1,3),('Process GB','combined_read_bytes',1e9,4),
    ('Guest requests','combined_device_reads',1,1),('Launch s','startup_s',1,3),('Stop s','stop_s',1,3),
    ('Four clocks s','measured_phases_s',1,3),('Guest GB through stop','through_stop_device_read_bytes',1e9,4)])
say('Combined costs are summed inside each trial and then aggregated. Launch and shutdown are added only in the four-clock column. Independent stock restarts and harness gaps are outside those clocks.')
say()
table('36 blocks with pressure and a 64 MiB database cache','pressure',core)
changes('Under pressure', 'pressure',core[:5]+[core[-1]])
table('Pressure and reclaim','pressure',[
    ('Anon MiB','anon_MiB',1,1),('File MiB','file_MiB',1,1),('Source pages resident %','post',.01,3),
    ('File refaults','cg_workingset_refault_file',1,1),('Pages scanned','cg_pgscan',1,1),
    ('Batch flushes','all_batch_flushes',1,1),('Compactions','all_compactions_finished',1,1),('Written MB','write_bytes',1e6,2)])
table('Including launch and shutdown under pressure','pressure',[
    ('Startup s','startup_s',1,3),('Stop s','stop_s',1,3),('Clock sum s','measured_phases_s',1,3),
    ('Pre-validation MB','pre_read_bytes',1e6,2),('Process GB before stop','through_last_read_bytes',1e9,4),
    ('Guest GB through stop','through_stop_device_read_bytes',1e9,4),('Requests through stop','through_stop_device_reads',1,1)])
say('The pressure-limited processes can incur different amounts of I/O before the timed interval. Whole-device read counts through shutdown account for additional activity and are more sensitive to other guest tasks.')
say()
table('Warm validation from 965,144, single runs','warm',core)
table('First 16,384 outpoints','lookup',core+[('Mean µs','mean_us',1,1),('Batch p95 ms','p95_batch_ms',1,2)])
table('Repeated 16,384 outpoints','lookup',[(title,'repeat_'+k,scale,p) for title,k,scale,p in core]+[
    ('Mean µs','repeat_mean_us',1,1),('Batch p95 ms','repeat_p95_batch_ms',1,2)])
table('Fresh full hash at 965,000, single runs','scan',core)
if '--partial' in sys.argv:
    print('\n'.join(lines[:10]));quit()
say('## Logical controls on the 288-block workload')
say()
say('One diagnostic executable emulates the four read policies under counter instrumentation. The point demand column counts filtered blocks before the block cache. Mapped and positional bytes include all file-read requests across LevelDB instances. The amplification ratio divides process read bytes by those requested file bytes. Storage requests and logical calls are different measurements.')
say()
header('Policy','DB Gets','Point demand','LRU hits','Hints','Point preads','Inserts','Mapped GB','Positional GB','Read GB','Amplification')
for r in read('logical.csv'):
    row(names[r['mode']],*[fmt(int(r[k]),0) for k in ('db_gets','point_blocks','block_hits','hint_calls','point_preads','point_inserts')],
        *[fmt(int(r[k])/1e9,4) for k in ('map_bytes','pread_bytes','read_bytes')],fmt(float(r['amplification']),3)+'×')
say()
header('Policy','Key MB','Returned MB','Table appends MB','DB batch MB through stop','Appended MB through stop','Process writes MB')
for r in read('logical.csv'):
    row(names[r['mode']],*[fmt(int(r[k])/1e6,3) for k in ('db_key_bytes','db_value_bytes','append_bytes','through_stop_batch_B','through_stop_append_B','write_bytes')])
say()
say('## Rebuilt subset, separate mechanism test')
say()
m=json.loads((out/'layout/created.json').read_text())
say(f"The regenerated layout holds {m['kept']:,} entries in {len(m['tables'])} tables. Each cache size and reader has two opposite-order trials. Each lookup pass performs 16,384 Gets. The hot pass cycles the first 1,024 keys sixteen times. The scan verifies all entries. CPU includes SHA-256 and diagnostic counting. [Individual results](../results/layout/runs.csv) and [ranges](../results/layout/medians.csv) are separate from the node measurements.")
say()
subset=read('layout/runs.csv')
for cap in ('8','96'):
    say('### '+cap+' MiB block cache')
    say()
    header('Pass','Build','Wall ms','CPU ms','Process MB','Guest requests','pread calls','Hint calls','Cache MiB','File pages MiB')
    for phase in ('first','repeat','hot','scan'):
        for arm,n in names.items():
            g=[r for r in subset if r['arm']==arm and r['phase']==phase and r['capacity_MiB']==cap]
            assert len(g)==2
            row(phase,n,*[fmt(median(float(r[k]) for r in g),p) for k,p in [
              ('wall_ms',2),('cpu_ms',2),('read_MB',2),('guest_requests',1),('preads',1),('hints',1),('cache_MiB',2),('resident_MiB',2)]])
    say()
(base/'docs/findings.md').write_text('\n'.join(lines))
print('Recomputed native, logical and subset tables.')
