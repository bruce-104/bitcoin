"""Generate human-readable run tables from audited CSV files, with units."""
from pathlib import Path
import csv, statistics as st
out=Path(__file__).resolve().parents[1]/'results'
def read(name):
    with (out/name).open() as f:return list(csv.DictReader(f))
def table(head,items):
    doc.append('| '+' | '.join(head)+' |')
    doc.append('|'+'|'.join('---' if i<2 else '---:' for i in range(len(head)))+'|')
    for row in items:
        assert len(row)==len(head)
        doc.append('| '+' | '.join(map(str,row))+' |')
    doc.append('')
def number(row,k,n=2,scale=1):
    return f'{float(row[k])/scale:,.{n}f}' if row.get(k) else '—'
def pairlabel(r):
    return r['tag']+' '+r['condition'] if r['mode']=='lookup' else r['tag']
runs=read('runs.csv')
pairs=read('pairs.csv')
doc=['# All mainnet measurements','',
     'Each run starts from the same closed 965,000 snapshot. Rows within each section follow execution order. Group names and build labels match the [methods](../docs/method.md) and raw directories. GB is decimal. Guest requests are device-wide. RSS includes mapped data. Elapsed and CPU deltas below use variant minus reference. Negative values indicate a reduction. A dash indicates an unavailable metric or a zero denominator.','']
def measurements(rows):
    return [[pairlabel(r),r['arm'],number(r,'wall_s',3),number(r,'cpu_s'),number(r,'user_s'),number(r,'system_s'),
            number(r,'read_bytes',5,1e9),number(r,'device_reads',0),number(r,'peak_MiB',0),number(r,'anon_end_MiB',0)]
            for r in rows]
def comparisons(mode):
    g={}
    for p in pairs:
        if p['mode']!=mode or p['metric'] not in ('wall_s','cpu_s','read_bytes','peak_MiB'):continue
        if (p['base'],p['variant']) in [('guard','guardcount'),('resident','residentcount')]: continue
        k=(pairlabel(p),p['base'],p['variant'])
        g.setdefault(k,{})[p['metric']]=p
    result=[]
    for (lab,a,b),m in g.items():
        r=[lab,a+' → '+b]
        for k,scale,prec in [('wall_s',1,3),('cpu_s',1,2),('read_bytes',1e9,5),('peak_MiB',1,1)]:
            r.extend([number(m[k],'delta',prec,scale),number(m[k],'pct',2)])
        result.append(r)
    return result
for mode,title,description in [
    ('replay','Block validation','Normal, reversal, warm and repeatwarm use the default cache for 288 blocks. Limited and repeatlimit use 64 MiB and 8 GiB of added pressure over 36 blocks. Observe, backtrace and pressureobs are diagnostic controls with per-block counters.'),
    ('scan','Full scans with hash','Repeat is the earlier source pair. Isolate and swap use the same binary. Fresh and backscan are native. Links changes the link order.'),
    ('none','Full scans without hash','These runs compute UTXO statistics without an index. They do not produce a hash.'),
    ('lookup','Batched RPC lookups','All 16,384 previous outputs are checked in every run. Cold and warm refer to table residency before launch.')]:
    doc.extend(['## '+title,'',description,''])
    data=[r for r in runs if r['mode']==mode]
    table(['Group','Build','Wall s','CPU s','User s','Kernel s','Read GB','Guest requests','Peak MiB','Anon MiB'],measurements(data))
    table(['Group','Comparison','Δ wall s','Δ %','Δ CPU s','Δ %','Δ read GB','Δ %','Δ MiB','Δ %'],comparisons(mode))
doc.extend(['## Repeated measurements','',
    'Each cell shows the median paired percent change and the range in parentheses. The last row groups the three comparisons on the original base. The native results on the newer master and the single-binary controls are kept separate.',''])
g={}
for p in read('repeated.csv')+read('original-scans.csv'):
    if p['metric'] not in ('wall_s','cpu_s','read_bytes','peak_MiB'):continue
    k=(p['tags'],p['base'],p['variant'],p['n'])
    g.setdefault(k,{})[p['metric']]=p
items=[]
for (tags,a,b,n),m in g.items():
    val=[tags,a+' → '+b,n]
    for k in ('wall_s','cpu_s','read_bytes','peak_MiB'):
        r=m[k]
        val.append(f"{number(r,'pct_median')} ({number(r,'pct_min')} to {number(r,'pct_max')})" if r.get('pct_median') else '—')
    items.append(val)
table(['Groups','Comparison','Pairs','Wall %','CPU %','Process read %','RSS %'],items)
doc.extend(['## Requests and probes in diagnostic builds','',
    'Sampled time covers submission latency only. Absent means a nonresident sample. For guardcount the probe checks an earlier offset and for residentcount it checks the current first page. Proposed and issued lengths count overlapping ranges.',''])
items=[]
for row in runs:
    if not row.get('proposed'):continue
    items.append([pairlabel(row),row['arm']]+[number(row,k,0) for k in ('requests_before_timer','proposed','issued','advice_bytes','probes','evicted','samples')]+[number(row,'mean_sample_return_us',3)])
table(['Group','Build','Before timer','Proposed','Issued','Bytes','Probes','Absent','Timed samples','Mean µs'],items)
doc.extend(['## Startup and sequential reads','',
    'Cold conditioning runs before launch. The last column subtracts the bytes in initially nonresident table pages at RPC start from process reads during that RPC. It checks whether startup residency is enough to account for apparent read differences. It does not assign individual disk sectors.',''])
items=[]
for r in runs:
    if r['mode'] not in ('scan','none'):continue
    items.append([r['tag'],r['arm'],number(r,'resident_pages_start',0),number(r,'read_bytes',0),number(r,'major',0),number(r,'minor',0),number(r,'read_minus_nonresident_start_B',0)])
table(['Group','Build','Resident pages at start','Read B','Major faults','Minor faults','Residual B'],items)
doc.extend(['## Startup, shutdown, compaction and guest I/O','',
    'Each row covers a full validation replay. The guest read and write columns cover only the timer. Through-stop counts include startup and shutdown. Database growth is measured after stopping. The [ledger](runs.csv) includes through-stop I/O, execution hashes, tips, per-process writes and file refault counts.',''])
items=[]
for r in runs:
    if r['mode']!='replay':continue
    items.append([r['tag'],r['arm'],number(r,'startup_s'),number(r,'stop_s'),number(r,'restart_s'),number(r,'device_read_bytes',3,1e9),
                  number(r,'device_write_bytes',3,1e9),number(r,'write_bytes',3,1e9),r['compactions_finished']+' / '+r['all_compactions_finished'],
                  r['batch_flushes']+' / '+r['all_batch_flushes'],number(r,'db_change_B',2,1e6)])
table(['Group','Build','Start s','Stop s','Restart s','Guest read GB','Guest write GB','Process write GB','Compactions timed / all','Flushes timed / all','DB Δ MB'],items)
(out/'measurements.md').write_text('\n'.join(doc)+'\n')
