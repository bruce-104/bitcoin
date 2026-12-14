"""Build a standalone explorer from the verified native runs."""
import csv, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with (root/'results/runs.csv').open() as f:
    rows=list(csv.DictReader(f))
keys='pre post guest_mean_read_B write_bytes id tag mode arm condition workers blocks wall_s cpu_s system_s read_bytes device_reads device_read_bytes peak_MiB anon_end_MiB major minor role_prevout_voluntary prevout_cpu_s first36_s cg_workingset_refault_file'.split()
data=[{k:r.get(k,'') for k in keys} for r in rows]
with (root/'results/transitions.csv').open() as f:
    instant={row['id']:row for row in csv.DictReader(f)}
for r in data:
    if r['id'] in instant:
        t=instant[r['id']]
        r['scan']={k:t.get(k,'') for k in keys+['missing_spans','short_spans','combined_wall_s','combined_cpu_s','combined_read_bytes','combined_device_reads']}
s=(root/'src/explorer.html').read_text()
assert '</' not in json.dumps(data) and s.count('@@ROWS@@')==1
(root/'report.html').write_text(s.replace('@@ROWS@@',json.dumps(data,sort_keys=True,separators=(',',':'))))
