"""Cross-check rounded public tables against the generated statistics."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def rows(p):
    with (root/'results'/p).open() as f:return list(csv.DictReader(f))
def tables(doc):
    return [[[v.strip() for v in s.strip('|').split('|')] for s in block.splitlines()[2:]]
        for block in (root/doc).read_text().split('\n\n') if block.startswith('|')]
names={'Master':'pmaster','Precise':'ppoint','Copy':'rcopy','Keep':'rkeep'}
checked=0
def eq(text,actual):
    global checked
    original=text
    text=text.replace(',','').replace('−','-').strip('%')
    tolerance=.500001*10**(-len(text.split('.')[1])) if '.' in text else .500001
    assert abs(float(text)-actual)<=tolerance+1e-9,(original,actual)
    checked+=1
def compare(cells,values):
    for cell,v in zip(cells,values,strict=True):eq(cell,float(v))
med={(r['cohort'],r['arm'],r['metric']):float(r['median']) for r in rows('medians.csv')}
counts={r['arm']:r for r in rows('builds.csv')}
runs=rows('runs.csv')
def value(group,name,fields):
    for f in fields.split():
        k,_,scale=f.partition('/')
        yield med[group,names[name],k]/float(scale or '1')
diffs,validate,pressure=tables('README.md')
for name,description,size in diffs:
    name=name.split(']')[0].lstrip('[')
    r=counts[names[name]]
    assert size==(f"+{r['added']} / −{r['removed']}" if name!='Master' else '0')
for name,*cells in validate:
    compare(cells,value('live',name,'wall_s cpu_s system_s read_bytes/1e9 device_reads peak_MiB'))
for name,*cells in pressure:
    compare(cells,value('pressure',name,'wall_s cpu_s read_bytes/1e9 device_reads peak_MiB'))
readme=(root/'README.md').read_text()
def verify(g,k,text):
    compare(text.split(),[med[g,a,k] for a in names.values()])
    assert all(x in readme for x in text.split())
verify('live','scan_wall_s','77.03 84.56 83.65 84.65')
verify('live','combined_wall_s','134.95 148.27 146.47 149.19')
verify('scan','wall_s','80.52 83.88 85.68 80.91')
verify('warm','wall_s','27.18 28.41 28.87 27.22')
verify('lookup','wall_s','9.90 5.36 5.04 4.83')
for group,build,ref,metric,reported in [
    ('scan','rkeep','pmaster','wall_s','0.48'),('live','rcopy','pmaster','read_bytes','55.78'),('live','rcopy','pmaster','cpu_s','15.65'),
    ('live','rcopy','pmaster','wall_s','8.45'),('live','rcopy','ppoint','cpu_s','1.46'),
    ('live','rcopy','ppoint','system_s','54.41'),('live','rcopy','ppoint','peak_MiB','78.3'),
    ('live','rcopy','pmaster','scan_wall_s','8.6'),('lookup','rkeep','ppoint','wall_s','9.84'),
    ('pressure','rcopy','pmaster','read_bytes','98.99'),('pressure','rcopy','pmaster','wall_s','85.31'),
    ('pressure','rcopy','pmaster','device_reads','89.48')]:
    eq(reported,abs(100*(med[group,build,metric]/med[group,ref,metric]-1)))
    assert reported+'%' in readme
for name,delta in [('rcopy',['−12.77','+8.08']),('rkeep',['−15.66','+15.03'])]:
    compare(delta,[r['delta'] for r in rows('paired.csv') if r['cohort']=='live' and r['base']=='ppoint' and r['arm']==name and r['metric']=='cpu_s'])
    assert all(x in readme for x in delta)
for a,x in [('rcopy','81,310.5'),('ppoint','81,171.5')]:
    eq(x,med['pressure',a,'through_stop_device_reads'])
    assert x in readme
for r in runs:
    if r['mode']=='live':
        assert int(r['after_fd'])==(354 if r['arm'] in ('rcopy','rkeep') else 20)
    if r['mode']=='pressure':
        assert int(r['all_batch_flushes'])==5 and int(r['all_compactions_finished'])==1 and int(r['db_change_B'])==22431744
        if r['arm']=='pmaster':assert int(r['cg_workingset_refault_file'])>45000000
    if r['mode']=='lookup':
        assert int(r['repeat_syscr'])==int(r['repeat_device_reads'])==int(r['repeat_read_bytes'])==0
print('Checked',checked,'rounded native quantities, source diffs, pressure work and repeat counts.')

logical={r['mode']:r for r in rows('logical.csv')}
for r in logical.values():
    assert int(r['point_B'])==2982501845 and int(r['point_blocks'])==721525 and int(r['through_stop_batch_B'])==62068276
keep=logical['rkeep']
assert int(keep['block_hits'])==16396 and int(keep['point_inserts'])==704617 and int(keep['hint_calls'])==512
for token in ['721,525','2,982,501,845','16,396','704,617','62,068,276','15,078','10,408,446','4,871']:
    assert token in readme
eq('2.27',100*int(keep['block_hits'])/int(keep['point_blocks']))
eq('2.91',int(keep['inserted_B'])/1e9)
details={(r['cache_MiB'],r['arm'],r['phase'],r['metric']):float(r['median']) for r in rows('layout/medians.csv')}
for cap,arm,phase,metric,v in [
    ('8','rkeep','repeat','preads','15,078'),('96','rkeep','repeat','preads','0'),
    ('8','rkeep','repeat','cpu_ms','99.75'),('96','rkeep','repeat','cpu_ms','43.87'),
    ('8','pmaster','first','read_MB','718.59'),('8','rcopy','first','read_MB','350.71'),
    ('8','pmaster','first','wall_ms','318'),('8','rcopy','first','wall_ms','1,532')]:
    eq(v,details[cap,arm,phase,metric])
    assert v in readme
print('Checked logical and new-layout claims.')
for name,values in [('Precise',['818,079','669','30.995','10.495']),('Copy',['276,177','721,682','30.245','19.405'])]:
    compare(values,value('live',name,'minor syscr prevout_cpu_s prevout_kernel_s'))
    assert all(x in readme for x in values)
print('CPU breakdown agrees with the worker clocks.')
