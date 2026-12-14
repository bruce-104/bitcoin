"""Build a standalone explorer from the verified native runs."""
import csv, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with (root/'results/runs.csv').open() as f:
    rows=list(csv.DictReader(f))
keys='id tag mode arm condition workers blocks wall_s cpu_s system_s read_bytes device_reads device_read_bytes peak_MiB anon_end_MiB major minor role_prevout_voluntary prevout_cpu_s first36_s cg_workingset_refault_file'.split()
data=[{k:r.get(k,'') for k in keys} for r in rows]
s=(root/'src/explorer.html').read_text()
assert all('</' not in v for r in data for v in r.values()) and s.count('@@ROWS@@')==1
(root/'report.html').write_text(s.replace('@@ROWS@@',json.dumps(data,sort_keys=True,separators=(',',':'))))
