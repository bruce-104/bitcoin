"""Build a standalone offline reader of the native and emulated measurements."""
from pathlib import Path
import csv,json
base=Path(__file__).resolve().parents[1]
def load(name):
    with (base/'results'/name).open() as f:return list(csv.DictReader(f))
native=load('runs.csv')
guest=load('guest.csv')
groups={}
metrics=[
 ('Process read MB','read_bytes','process_B',1e6,1e6),
 ('Device read requests','device_reads','requests',1,1),
 ('Wall seconds','wall_s','wall_ms',1,1e3),
 ('CPU seconds','cpu_s','cpu_ms',1,1e3),
 ('Kernel CPU seconds','system_s','sys_us',1,1e6),
 ('Device read MB','device_read_bytes','guest_B',1e6,1e6),
 ('Major faults','major','major',1,1),
 ('Minor faults','minor','minor',1,1),
 ('Peak RSS MiB','peak_MiB','peak_KiB',1,1024),
 ('Process write MB','write_bytes','',1e6,1),
 ('Snapshot residency %','post','resident_B',0.01,1),
 ('Point hints','','hints',1,1),
 ('Hinted MB','','hint_B',1,1e6),
]
def entry(r,emulated,prefix=''):
    tag=r['group'] if emulated else r['tag']
    values={}
    for label,n,g,s,t in metrics:
        k=g if emulated else prefix+n
        if not emulated and prefix=='scan_' and n=='post':k='post_scan_resident'
        if (not emulated and not n) or not r.get(k):continue
        x=float(r[k])/(t if emulated else s)
        if g=='resident_B' and emulated:x*=100/float(r['files_B'])
        if k=='post_scan_resident':x/=float(r['pre_scan_resident'])+float(r['missing_B'])/4096
        values[label]=x
    return [r['arm'],tag,values]
for title,mode,prefix in [
    ('Validation · 288 blocks','long',''),('Live scan · after 288 blocks','long','scan_'),
    ('Validation + live scan','long','combined_'),('Memory pressure · 36 blocks','pressure',''),
    ('Cold RPC · 16,384 outpoints','lookup',''),('Repeat RPC · same process','lookup','repeat_')]:
    rows=[entry(r,False,prefix) for r in native if r['mode']==mode]
    if rows:groups[title]=rows
for w in (128,512,2048,8192):
    for p,label in [('opened','open'),('early','through 36'),('all','through 288'),('repeat','repeat'),('scan','walk')]:
        groups[f'Emulated · {w:,} KiB · {label}']=[entry(r,True) for r in guest if r['arm'].startswith('n') and r['window_KiB']==str(w) and r['phase']==p]
for rows in groups.values():
    assert len(rows)==6 and all(r[2].keys()==rows[0][2].keys() for r in rows)
    assert all(len([1 for r in rows if r[0]==a])==2 for a in ['nmaster','npoint','ntail'])
template=(base/'src/view.html').read_text()
(base/'report.html').write_text(template.replace('__DATA__',json.dumps(groups,separators=(',',':'))))
print('Wrote offline report for',len(groups),'workloads and phases.')
