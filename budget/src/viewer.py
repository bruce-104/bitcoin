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
    ('Open descriptors','after_fd',1), ('Snapshot descriptors','snapshot_fd',1),
    ('Startup seconds','startup_s',1),('Shutdown seconds','stop_s',1)]
for key,name in [('cold','288 blocks · 4 lookup workers · par 4'),('limited','288 blocks · 4 lookup workers · par 4 · 256 file limit'),('pressure','36 blocks · 8 lookup workers · 8 GiB pressure · par 3')]:
    groups[name]=[[r['arm'],r['tag'],{label:float(r[k])/s for label,k,s in fields}] for r in runs if r['mode']==key]
    assert len(groups[name])==8
labels={'vmaster':'Master','vgroup':'Group 32','vfile':'Group FD','bcap':'Bounded FD'}
scans=[]
for arm,name in labels.items():
    r,=[r for r in runs if r['arm']==arm and r['scan_wall_s']]
    cells=[(r['scan_wall_s'],1,3),(r['scan_cpu_s'],1,3),(r['scan_read_bytes'],1e9,4),
           (r['scan_device_reads'],1,0),(r['combined_wall_s'],1,3),(r['combined_read_bytes'],1e9,4)]
    scans.append('<tr><td>'+name+'</td>'+''.join(f'<td>{float(v)/scale:,.{digits}f}</td>' for v,scale,digits in cells)+'</tr>')
template=(base/'src/view.html').read_text()
(base/'report.html').write_text(template.replace('__SCANS__',''.join(scans)).replace('__DATA__',json.dumps(groups,separators=(',',':'))))
print('Rendered offline viewer for',len(runs),'full-node runs.')
