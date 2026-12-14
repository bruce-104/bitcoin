"""Offline recheck and report. No daemon or private data required. Python 3.11+."""
import csv, gzip, json, statistics as st, sys
from collections import defaultdict, Counter
from pathlib import Path
root = Path(__file__).resolve().parents[1]
out = root / 'results'
sys.path.insert(0, str(root.parent/'src'))
import audit as prior
from node import BASE, UTXO
from measure import diff
read = prior.read
if not __debug__:raise RuntimeError('Run with assertions enabled.')
old = prior.res
ref = read(old/'readonly/real-lookup-cold-stock/result.json')
stats = read(old/'readonly/single-scan-cold-stock/result.json')['utxo']
fixture = prior.hashfile(old/'steady-fixture.json')
binaries = {}
for file in ('native.sha256','controls.sha256','resident.sha256'):
    for line in (out/file).read_text().splitlines():
        h,name=line.split()
        assert name not in binaries and len(h)==64
        binaries[name]=h
assert binaries['hint']==binaries['skip']
for arm in ('stock','prefetch'):assert prior.binaries()[arm]==binaries[arm]
layouts=read(out/'layout.json')
for arm,d in layouts.items():
    assert d['original_sha256']==binaries[arm]
    binaries['layout'+arm]=d['layout_sha256']
    assert d['layout']==layouts['latest']['layout'] and len(d['layout'])==7
    assert d['objects']==layouts['latest']['objects'] and len(d['objects'])==5
prior.binaries=lambda:binaries

def collect(file):
    d=read(file)
    mode=d.get('mode','replay')
    arm=d['arm']
    assert d['id']==file.parent.name and d['binary_sha256']==binaries[arm]
    assert d['fixture_sha256']==fixture
    assert d['condition'] in ('cold','warm')
    assert d['prelaunch']['pages']==d['pre']['pages']==d['post']['pages']==2776806
    assert abs(d['prelaunch']['fraction']-int(d['condition']=='warm'))<.0001
    assert d['wall_s']>0 and d['startup_s']>0 and d['stop_s']>0
    assert {'-par=3','-networkactive=0','-assumevalid=0','-maxmempool=8'}.issubset(d['args'])
    delta=d['delta']
    assert delta==diff(d['before'],d['after']) and delta['cg_oom_kill']==0
    assert all(delta[k]>=0 for k in ('user_s','system_s','read_bytes','write_bytes','major','minor','device_reads','device_read_bytes','device_write_bytes'))
    for flags in (d.get('start_flags',{}),d.get('flags',{})):
        assert not any(k.endswith(('_random','_sequential')) for k in flags)
    row={k:d[k] for k in ('id','arm','condition','utc','wall_s','startup_s','stop_s','binary_sha256')}
    row.update(mode=mode,tag=d['id'].split('-')[0],dbcache=d.get('dbcache','64'),
               ballast_mib=d.get('ballast_mib',0),blocks=d.get('blocks',0),
               peak_MiB=d['after']['VmHWM_KiB']/1024,anon_end_MiB=d['after']['RssAnon_KiB']/1024,
               file_end_MiB=d['after']['RssFile_KiB']/1024,prelaunch=d['prelaunch']['fraction'],
               pre=d['pre']['fraction'],post=d['post']['fraction'],**delta)
    if mode=='replay':
        prior.check(file)
        refstate=read(old/f"result-{d['blocks']}.json")
        assert all(d['utxo'][k]==v for k,v in refstate.items())
        assert d['verification']=='concurrent stock readers, outside timed intervals'
        assert d['restart_s']>0 and d['hash_s']>0 and d['hash_delta']['cg_oom_kill']==0
        row.update({k:d[k] for k in ('tx','db_start','db_end','blocks_end','tables','table_size','restart_s','hash_s')})
        row.update(d['work'])
        row.update(idle_read_bytes=d['idle_400ms']['device_read_bytes'],first36_s=d['elapsed_per_block'][35],
                   later_s=d['wall_s']-d['elapsed_per_block'][35] if d['blocks']>36 else '',
                   first_s=d['elapsed_per_block'][0],db_change_B=d['db_end']-d['db_start'],
                   through_stop_read_bytes=d['guest_stopped']['device_read_bytes']-d['guest_before_start']['device_read_bytes'],
                   through_stop_write_bytes=d['guest_stopped']['device_write_bytes']-d['guest_before_start']['device_write_bytes'])
    else:
        assert '-dbcache=64' in d['args']
        row['resident_pages_start']=d['pre']['resident']
        row['resident_pages_end']=d['post']['resident']
        with gzip.open(file.parent/'debug.log.gz','rt') as f:assert 'Shutdown done' in f.read()
        if mode=='lookup':
            assert d['query_sha256']==ref['query_sha256'] and d['answer_sha256']==ref['answer_sha256']
            assert d['ops']==16384 and len(d['batches_s'])==128
            row.update(ops=d['ops'],answer_sha256=d['answer_sha256'],amortized_us=1e6*d['wall_s']/d['ops'],
                       median_batch_ms=st.median(d['batches_s'])*1e3,p95_batch_ms=sorted(d['batches_s'])[121]*1e3)
        else:
            u=d['utxo']
            row['nonresident_start_B']=4096*(d['pre']['pages']-d['pre']['resident'])
            row['read_minus_nonresident_start_B']=delta['read_bytes']-row['nonresident_start_B']
            assert mode in ('none','scan')
            for k in ('height','bestblock','txouts','transactions','bogosize','total_amount'):
                assert u[k]==stats[k],(file,k,u[k])
            assert u['bestblock']==BASE and u['height']==965000 and u['txouts']==165734792
            if mode=='scan':assert u['hash_serialized_3']==UTXO
            else:assert 'hash_serialized_3' not in u
    if 'utxo' in d:
        for k in ('height','bestblock','txouts','total_amount','hash_serialized_3'):
            if k in d['utxo']:row[k]=d['utxo'][k]
    row.update({'all_'+k:v for k,v in d['work_all'].items()})
    if arm in ('hint','skip','guardcount','residentcount'):
        assert d['after']['advice_errors']==0
        assert delta['issued']==(0 if arm=='skip' else delta['proposed'])
        if arm in ('guardcount','residentcount'):
            assert d['after']['probe_errors']==0 and delta['probes']>=delta['evicted']>=0
        if delta['samples']:row['mean_sample_return_us']=delta['sampled_ns']/delta['samples']/1000
        row['hints_before_timer']=d['before']['issued']
        row['requests_before_timer']=d['before']['proposed']
    return row

def progress(file):
    points=read(file)
    d=read(file.with_name('result.json'))
    assert len(points)==d['blocks']
    rows=[]
    for i,(cur,t) in enumerate(zip(points,d['elapsed_per_block'])):
        inc={k:v-(points[i-1][k] if i else 0) for k,v in cur.items()}
        assert min(inc.values())>=-1e-7 and all(v<=d['delta'][k]+1e-7 for k,v in cur.items())
        rows.append(dict(id=d['id'],height=965001+i,elapsed_s=t,cumulative_reads=cur['read_bytes'],
                         cumulative_hints=cur['issued'],**inc))
    assert points[-1]['issued']==d['delta']['issued']
    return rows

metrics='wall_s user_s system_s cpu_s read_bytes write_bytes device_reads device_read_bytes device_write_bytes major minor peak_MiB anon_end_MiB post cg_workingset_refault_file startup_s stop_s first36_s later_s'.split()
def compare(rows):
    # A separate pair for each protocol, tag and condition. Controls are never
    # included in medians for the original production binaries.
    groups=defaultdict(dict)
    for r in rows:
        key=(r['tag'],r['mode'],r['condition'],r['blocks'],r['dbcache'],r['ballast_mib'])
        assert r['arm'] not in groups[key]
        groups[key][r['arm']]=r
    result=[]
    for key,g in sorted(groups.items()):
        assert len(g)>=2
        for a,b in [('stock','prefetch'),('latest','point'),('latest','guard'),('point','guard'),
                    ('latest','resident'),('point','resident'),('guard','resident'),('hint','residentcount'),('resident','residentcount'),('skip','hint'),('hint','guardcount'),('guard','guardcount'),('layoutlatest','layoutpoint'),
                    ('layoutlatest','layoutguard')]:
            if a not in g or b not in g:continue
            assert (g[a]['utc']!=g[b]['utc'])
            for metric in metrics:
                if g[a].get(metric,'')=='':continue
                x,y=g[a][metric],g[b][metric]
                result.append(dict(tag=key[0],mode=key[1],condition=key[2],blocks=key[3],dbcache=key[4],ballast_mib=key[5],
                                   order=' '.join(sorted(g,key=lambda k:g[k]['utc'])),base=a,variant=b,
                                   metric=metric,before=x,after=y,delta=y-x,pct=100*(y-x)/x if x else ''))
    return result

def summarize(pairs):
    groups=defaultdict(list)
    for row in pairs:
        k=tuple((f,row[f]) for f in ('mode','condition','blocks','dbcache','ballast_mib','base','variant','metric'))
        groups[k].append(row)
    result=[]
    for key,g in groups.items():
        if len(g)<2:continue
        d=dict(key,n=len(g),tags=' '.join(row['tag'] for row in g))
        for field in ('before','after','delta','pct'):
            data=[r[field] for r in g if r[field]!='']
            if len(data)==len(g):
                d.update({field+'_'+k:v for k,v in [('min',min(data)),('median',st.median(data)),('max',max(data))]})
        result.append(d)
    return result

def hot():
    with (out/'hot.csv').open() as f: data=list(csv.DictReader(f))
    assert len(data)==60 and len({r['checksum'] for r in data})==1
    assert all(r['major']=='0' and r['inblock']=='0' and int(r['ops'])==1<<18 for r in data)
    stats=[]
    for arm in ['point','guard','resident']:
        for i in range(1,11):
            vals=[r for r in data if r['arm']==arm and int(r['round'])==i]
            assert [int(r['advise']) for r in vals]==[i%2,1-i%2]
            cost={r['advise']:int(r['cpu_ns'])/int(r['ops']) for r in vals}
            stats.append(dict(arm=arm,round=i,off_ns=cost['0'],on_ns=cost['1'],increment_ns=cost['1']-cost['0']))
    prior.table(stats,out/'hot-pairs.csv')
    for arm in ('point','guard','resident'):
        values=[r['increment_ns'] for r in stats if r['arm']==arm]
        print(arm,'hot incremental CPU ns, min / median / max:',*(round(f(values),3) for f in (min,st.median,max)))

def main():
    paths=[p for category in ('replays','scans') for p in (out/category).iterdir() if p.is_dir()]
    assert not list(out.glob('replays/*/state.json')) and not list(out.glob('replays/*/check.json'))
    rows=sorted([collect(p/'result.json') for p in paths],key=lambda r:r['utc'])
    assert len(rows)==len({r['id'] for r in rows})
    points=[]
    for p in paths:
        if p.parent.name=='replays' and p.name.split('-')[-1] in ('hint','skip','guardcount','residentcount'):
            points.extend(progress(p/'progress.json'))
    pairs=compare(rows)
    # Include the two earlier pairs only in the separate scan replication table.
    scans=[]
    for tag in ('single','reverse'):
        for arm in ('stock','prefetch'):
            scans.append(collect(old/'readonly'/f'{tag}-scan-cold-{arm}'/'result.json'))
    scans.extend(r for r in rows if r['tag']=='repeat')
    assert len(scans)==6
    prior.table(rows,out/'runs.csv')
    prior.table(pairs,out/'pairs.csv')
    prior.table(summarize(pairs),out/'repeated.csv')
    prior.table(summarize(compare(scans)),out/'original-scans.csv')
    if points:prior.table(sorted(points,key=lambda r:(r['id'],r['height'])),out/'progress.csv')
    print('Verified mainnet workloads:',dict(sorted(Counter(r['mode'] for r in rows).items())))
    print('Diagnostic block samples:',len(points))
    hot()
if __name__=='__main__':main()
