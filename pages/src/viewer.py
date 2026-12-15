"""Inline the verified measurements for a portable, offline browser view."""
import csv, json
from pathlib import Path
base=Path(__file__).resolve().parents[1]
rows=[]
with (base/'results/runs.csv').open() as f:
    for r in csv.DictReader(f):
        mode={'36':'pressure','144':'later','288':r['condition']}[r['blocks']]
        item=dict(mode=mode,arm=r['arm'],tag=r['tag'])
        for k in ('pre_read_bytes startup_s through_validation_bytes start_plus_validation_s through_validation_device_reads '
                  'through_last_read_bytes through_stop_device_reads through_stop_device_read_bytes '
                  'wall_s cpu_s user_s system_s first36_s read_bytes write_bytes device_reads device_read_bytes peak_MiB '
                  'anon_MiB file_MiB cg_workingset_refault_file minor major prevout_cpu_s role_prevout_voluntary '
                  'scan_wall_s scan_cpu_s scan_device_reads scan_read_bytes missing_spans combined_wall_s combined_cpu_s '
                  'combined_read_bytes combined_device_reads').split():
            if r.get(k):item[k]=float(r[k])
        item['times']=[round(v,5) for v in json.loads((base/'results/replays'/r['id']/'result.json').read_text())['elapsed_per_block']]
        assert len(item['times'])==int(r['blocks'])
        rows.append(item)
text=(base/'src/viewer.html').read_text().replace('__RUNS__',json.dumps(rows,separators=(',',':'),allow_nan=False))
(base/'report.html').write_text(text)
print('Embedded',len(rows),'complete native records.')
