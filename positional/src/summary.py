"""Matched and aggregate comparisons. Positive change means an increase."""
from pathlib import Path
from statistics import median
from collections import defaultdict
import csv
out=Path(__file__).resolve().parents[1]/'results'
with (out/'runs.csv').open() as f:rows=list(csv.DictReader(f))
def emit(name,rows):
    with (out/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def cohort(r):
    return r['mode']
fields=('pre_read_bytes pre_cpu_s pre_device_reads pre_device_read_bytes pre_resident_B through_validation_bytes '
        'through_validation_cpu_s through_validation_device_reads through_validation_device_bytes through_last_read_bytes '
        'through_last_write_bytes through_last_cpu_s start_plus_validation_s measured_phases_s through_stop_device_reads '
        'through_stop_device_read_bytes through_stop_device_writes through_stop_device_write_bytes through_stop_cg_workingset_refault_file '
        'wall_s cpu_s user_s system_s prevout_cpu_s prevout_kernel_s scripts_cpu_s role_prevout_voluntary '
        'role_http_voluntary read_bytes device_reads device_read_bytes write_bytes device_write_bytes device_writes '
        'peak_MiB anon_MiB file_MiB cg_pgscan cg_pgsteal cg_workingset_refault_file major minor first36_s post startup_s stop_s '
        'restart_s hash_s db_change_B all_compactions_finished all_batch_flushes all_flush_bytes '
        'scan_wall_s scan_cpu_s scan_system_s scan_user_s scan_peak_MiB scan_major scan_minor scan_wall_minus_cpu scan_cg_workingset_refault_file scan_cg_pgscan post_scan_resident pre_scan_resident mean_us median_batch_ms p95_batch_ms scan_read_bytes scan_write_bytes scan_device_reads scan_device_read_bytes '
        'rchar syscr pre_fd after_fd tables_fd snapshot_fd scan_fd scan_snapshot_fd scan_syscr scan_rchar '
        'repeat_wall_s repeat_cpu_s repeat_mean_us repeat_median_batch_ms repeat_p95_batch_ms repeat_user_s repeat_system_s '
        'repeat_read_bytes repeat_device_reads repeat_peak_MiB repeat_minor repeat_major repeat_post repeat_syscr repeat_rchar '
        'missing_spans missing_B combined_wall_s combined_cpu_s combined_system_s combined_read_bytes combined_device_reads').split()
groups=defaultdict(lambda:defaultdict(list))
pairs=defaultdict(dict)
for r in rows:
    groups[cohort(r)][r['arm']].append(r)
    assert r['arm'] not in pairs[r['tag']]
    pairs[r['tag']][r['arm']]=r
stats=[]
matched=[]
comparisons=[]
labels=['pmaster','ppoint','rcopy','rkeep']
for condition,g in groups.items():
    for k in fields:
        numbers={a:[float(r[k]) for r in g[a] if r.get(k)] for a in labels}
        for a,x in numbers.items():
            if not x:continue
            m=median(x)
            stats.append(dict(cohort=condition,arm=a,metric=k,n=len(x),minimum=min(x),median=m,maximum=max(x),MAD=median(abs(i-m) for i in x)))
            for b in labels[:labels.index(a)]:
                other=numbers[b]
                if not other:continue
                def pct(v,u):return 100*(v/u-1) if u else ''
                base=median(other)
                changes=[]
                for r in g[a]:
                    baseline=pairs[r['tag']].get(b)
                    if not baseline or not baseline.get(k) or not r.get(k):continue
                    u=float(baseline[k])
                    v=float(r[k])
                    changes.append(v-u)
                    matched.append(dict(tag=r['tag'],cohort=condition,base=b,arm=a,metric=k,base_value=u,value=v,delta=v-u,pct=pct(v,u)))
                if changes:
                    comparisons.append(dict(cohort=condition,base=b,arm=a,metric=k,n_pairs=len(changes),base_median=base,median=m,
                           delta=m-base,pct=pct(m,base),paired_min=min(changes),paired_max=max(changes),decreases=sum(v<0 for v in changes)))
emit('medians.csv',stats)
emit('paired.csv',matched)
emit('comparisons.csv',comparisons)
print(len(stats),'medians and ranges,',len(matched),'paired metric differences,',len(comparisons),'comparisons of medians')
for condition,g in groups.items():
    print(condition)
    for a in labels:
        if not g[a]:continue
        print(a,len(g[a]),' '.join(f'{k}={median(float(r[k]) for r in g[a]):.3f}' for k in 'wall_s cpu_s system_s read_bytes device_reads peak_MiB scan_wall_s combined_wall_s'.split() if g[a][0].get(k)))
