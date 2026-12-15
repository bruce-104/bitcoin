"""Cross-check rounded public tables against the generated statistics."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def rows(p):
    with (root/'results'/p).open() as f:return list(csv.DictReader(f))
def tables(doc):
    return [[[v.strip() for v in s.strip('|').split('|')] for s in block.splitlines()[2:]]
        for block in (root/doc).read_text().split('\n\n') if block.startswith('|')]
names={'Master':'pmaster','Precise':'ppoint','Rolling':'sroll','Lead':'slead','Grow':'sgrow','First':'first','Each':'each'}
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
diffs,validate,live,overall,growth,other=tables('README.md')
for name,description,size in diffs:
    name=name.split(']')[0].lstrip('[')
    r=counts[names[name]]
    assert size==(f"+{r['added']} / −{r['removed']}" if name!='Master' else '0')
for name,*cells in validate:
    compare(cells,value('live',name,'wall_s cpu_s system_s read_bytes/1e9 device_reads peak_MiB'))
for name,pair,mid,pct,*cells in live:
    compare(pair.split(' / '),[r['scan_wall_s'] for r in runs if r['arm']==names[name] and r['mode']=='live'])
    compare([mid]+cells,value('live',name,'scan_wall_s scan_cpu_s scan_major scan_read_bytes/1e9 scan_device_reads'))
    if name!='Master':eq(pct,100*(med['live',names[name],'scan_wall_s']/med['live','pmaster','scan_wall_s']-1))
for name,*cells in overall:
    compare(cells,value('live',name,'pre_read_bytes/1e9 through_last_read_bytes/1e9 measured_phases_s scan_peak_MiB'))
for name,*cells in growth:
    compare(cells,value('growth',name,'wall_s cpu_s scan_wall_s scan_cpu_s scan_read_bytes/1e9 scan_device_reads scan_major'))
for i,(_,name,*cells) in enumerate(other):
    compare(cells,value(['pressure','lookup','scan'][i//4],name,'wall_s cpu_s read_bytes/1e9 device_reads peak_MiB'))
walk={(r['mode'],r['stop'],r['arm'],r['metric']):float(r['median']) for r in rows('fragment/summary.csv')}
seek={(r['mode'],r['length'],r['arm'],r['metric']):float(r['median']) for r in rows('seeks/summary.csv')}
stops,full,targets=tables('docs/tables.md')
for n,logical,*cells in stops:
    key=n.replace(',','') if n!='Entire table' else '0'
    eq(logical,walk['partial',key,'ppoint','logical_B']/1e6)
    compare(cells,[walk['partial',key,a,'read_B']/1e6 for a in ['ppoint','sroll','slead','sgrow']])
for name,*cells in full:
    compare(cells,[walk['partial','0',names[name],k]/s for k,s in zip(
        ['wall_ns','cpu_us','hints','major','settled_requests'],[1e6,1000,1,1,1])])
for n,name,*cells in targets:
    compare(cells,[seek['partial',n,names[name],k]/s for k,s in zip(
        ['blocks','hints','read_B','settled_requests','wall_ns'],[1,1,1e6,1,1e6])])
logical,model,scope=tables('docs/evidence.md')
for (name,*cells),r in zip(model,rows('boundaries.csv'),strict=True):
    assert names[name]==r['arm']
    compare(cells,[r[k] for k in 'ranges gaps splits gaps_plus_splits requests residual'.split()])
for name,*cells in scope:
    group=[x for x in rows('scope.csv') if x['arm']==names[name]]
    compare(cells,[sum(int(x[k]) for x in group if x['phase']==phase and (source is None or x['original_snapshot_table']==source))
        for phase,k,source in [('start','files',None),('start','hints',None),('hash','files','source'),('hash','initial',None)]])
counters=rows('logical.csv')
for (_,v,w),fields in zip(logical,['db_gets db_hits','db_key_bytes','db_value_bytes','map_calls','map_bytes','pread_calls',
                                   'point_calls','point_B','append_bytes','db_batch_bytes','amplification','hint_errors'],strict=True):
    for r in counters:
        compare((v if r['phase']=='validation' else w).split(' / '),[r[k] for k in fields.split()])
print('Checked',checked,'printed quantities against the raw and aggregate tables.')
