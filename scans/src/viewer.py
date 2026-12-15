"""Offline report with native phases and isolated table diagnostics kept separate."""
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
              'through_validation_bytes through_validation_device_reads through_stop_device_reads through_stop_device_read_bytes '
              'measured_phases_s cg_workingset_refault_file mean_us p95_batch_ms prevout_cpu_s '
              'missing_spans missing_B scan_wall_s scan_cpu_s scan_user_s scan_system_s scan_major scan_minor '
              'scan_read_bytes scan_write_bytes scan_device_reads scan_device_read_bytes scan_peak_MiB '
              'scan_cg_workingset_refault_file combined_wall_s combined_cpu_s combined_read_bytes combined_device_reads').split():
        if r.get(k):data[k]=float(r[k])
    rows.append(data)
for r in read(out/'fragment/runs.csv')+read(out/'seeks/runs.csv'):
    if 'length' in r:
        data=dict(arm=r['arm'],mode='seek'+('cold' if r['mode']=='cold-data' else r['length']),tag='cycle '+r['cycle'],id='seek '+r['seq'])
    else:
        data=dict(arm=r['arm'],mode=r['mode']+r['stop'],tag='cycle '+r['cycle'],id='mask '+r['seq'])
    for k in ('wall_ns user_us system_us cpu_us read_B guest_requests guest_B settled_requests settled_B major minor blocks '
              'logical_B hints hinted_B entries payload_B median_first_ns first_total_ns').split():
        if r.get(k):data[k]=float(r[k])
    rows.append(data)
assert len({r['id'] for r in rows})==len(rows)==436
doc=(base/'src/viewer.html').read_text().replace('__RUNS__',json.dumps(rows,separators=(',',':'),allow_nan=False))
(base/'report.html').write_text(doc)
print('Embedded',len(rows),'native and diagnostic observations.')
