"""Offline HTML requiring no external resources."""
from pathlib import Path
import csv,json
base=Path(__file__).resolve().parents[1]
with (base/'results/runs.csv').open() as f:runs=list(csv.DictReader(f))
groups={}
fields=[
    ('Wall seconds','wall_s',1),('CPU seconds','cpu_s',1),
    ('Connection seconds','connect_s',1),('Input check seconds','verify_s',1),
    ('Prevout CPU seconds','prevout_cpu_s',1),('Prevout kernel seconds','prevout_kernel_s',1),
    ('Script worker CPU seconds','scripts_cpu_s',1),('HTTP worker CPU seconds','http_cpu_s',1),
    ('Kernel CPU seconds','system_s',1),('Voluntary prevout switches','role_prevout_voluntary',1),
    ('Process read GB','read_bytes',1e9),('Device read requests','device_reads',1),
    ('Device read GB','device_read_bytes',1e9),('Process write MB','write_bytes',1e6),
    ('Major faults','major',1),('Minor faults','minor',1),
    ('Peak RSS MiB','peak_MiB',1),('Source pages resident %','post',0.01),
    ('Startup seconds','startup_s',1),('Shutdown seconds','stop_s',1),('Launch + validation + optional scan + stop seconds','measured_phases_s',1),
    ('Launch through validation CPU seconds','through_validation_cpu_s',1)]
fields.extend([('Live scan seconds','scan_wall_s',1),('Scan CPU seconds','scan_cpu_s',1),
    ('Scan read GB','scan_read_bytes',1e9),('Scan requests','scan_device_reads',1),
    ('Missing page runs','missing_spans',1),('Validation + scan seconds','combined_wall_s',1),
    ('Validation + scan CPU seconds','combined_cpu_s',1),('Validation + scan GB','combined_read_bytes',1e9)])
for key,name in [('four','288 blocks · 4 lookup workers · par 4 + scan'),('two','288 blocks · 2 lookup workers · par 4'),('pressure','36 blocks · 8 lookup workers · 8 GiB pressure · par 3')]:
    groups[name]=[[r['arm'],r['tag'],{label:float(r[k])/s for label,k,s in fields if r.get(k)}] for r in runs if r['mode']==key]
    assert len(groups[name])==6
template=(base/'src/view.html').read_text()
(base/'report.html').write_text(template.replace('__DATA__',json.dumps(groups,separators=(',',':'))))
print('Rendered offline viewer for',len(runs),'full-node runs.')
