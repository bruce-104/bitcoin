"""Offline report with native phases and repeat lookups kept separate."""
from pathlib import Path
import csv,json
base=Path(__file__).resolve().parents[1]
out=base/'results'
def read(path):
    with path.open() as f:return list(csv.DictReader(f))
rows=[]
for r in read(out/'runs.csv'):
    data=dict(arm=r['arm'],tag=r['tag'],mode=r['mode'],id=r['id'])
    for k in ('wall_s cpu_s user_s system_s peak_MiB major minor read_bytes write_bytes device_reads device_read_bytes '
              'startup_s stop_s pre_read_bytes through_last_read_bytes pre_resident_B post '
              'after_fd pre_fd tables_fd snapshot_fd scan_fd scan_snapshot_fd rchar syscr anon_MiB file_MiB '
              'repeat_wall_s repeat_cpu_s repeat_system_s repeat_user_s repeat_read_bytes repeat_write_bytes repeat_device_reads '
              'repeat_device_read_bytes repeat_major repeat_minor repeat_peak_MiB repeat_cg_workingset_refault_file repeat_p95_batch_ms repeat_mean_us '
              'through_validation_bytes through_validation_device_reads through_stop_device_reads through_stop_device_read_bytes '
              'measured_phases_s cg_workingset_refault_file mean_us p95_batch_ms prevout_cpu_s '
              'missing_spans missing_B scan_wall_s scan_cpu_s scan_user_s scan_system_s scan_major scan_minor '
              'scan_read_bytes scan_write_bytes scan_device_reads scan_device_read_bytes scan_peak_MiB '
              'scan_cg_workingset_refault_file combined_wall_s combined_cpu_s combined_read_bytes combined_device_reads').split():
        if r.get(k):data[k]=float(r[k])
    rows.append(data)
assert len({r['id'] for r in rows})==len(rows)==32
doc=(base/'src/viewer.html').read_text().replace('__RUNS__',json.dumps(rows,separators=(',',':'),allow_nan=False))
grid=[[int(r[k]) for k in ['capacity_B','publication_batch','hits','hits_on_trace_miss','eligible']] for r in read(out/'capacity.csv')]
assert len(grid)==240
doc=doc.replace('__CAPACITY__',json.dumps(grid,separators=(',',':')))
(base/'report.html').write_text(doc)
print('Embedded',len(rows),'native observations.')
