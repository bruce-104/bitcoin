"""Fresh offline verification. Each reported measurement comes from one saved raw record."""
import csv, datetime, gzip, hashlib, json, re, shlex, sys
from pathlib import Path
from statistics import median
if not __debug__:raise RuntimeError('Assertions required')
project=Path(__file__).resolve().parents[1]
lab=project.parent
out=project/'results'
sys.path[:0]=[str(lab/'src'),str(lab/'fifo/src')]
from replay import account, sha
from measure import diff
from node import BASE
def load(p):return json.loads(p.read_text())
def records(p):
    with p.open() as f:return list(csv.DictReader(f))
def emit(name,rows):
    cols=list(dict.fromkeys(k for r in rows for k in r))
    with (out/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=cols,lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def plan():
    for s in (project/'src/series.sh').read_text().splitlines():
        if not s.startswith('run_cohort '):continue
        _,tag,*args=shlex.split(s)
        blocks=int(args[args.index('--blocks')+1]) if '--blocks' in args else 288
        workers=int(args[args.index('--workers')+1]) if '--workers' in args else 8
        condition=args[args.index('--condition')+1] if '--condition' in args else 'cold'
        par=int(args[args.index('--par')+1]) if '--par' in args else 3
        db='64' if blocks==36 else 'default'
        for arm in args:
            if arm.startswith('--'):break
            key=f'{tag}-{blocks}-{db}-{condition}-01-{arm}'
            yield key,tag,arm,blocks,workers,condition,db,par
def duration(s):return datetime.datetime.fromisoformat(s)
def verify_fixture():
    file=lab/'results/steady-fixture.json'
    manifest=load(file)
    for when in ('before','after','final'):
        log=out/f'fixture-{when}.log'
        if partial and not log.exists():continue
        assert log.read_text().split()==[sha(file),str(len(manifest)),'files',str(sum(v['bytes'] for v in manifest.values())),'bytes']
    assert sha(file)==(out/'fixture-before.log').read_text().split()[0]
def one(item):
    key,tag,arm,n,workers,thermal,db,par=item
    path=out/'replays'/key
    d=load(path/'result.json')
    assert (d['id'],d['arm'],d['binary_sha256'],d['blocks'],d['dbcache'],d['condition'])==(key,arm,builds[arm]['binary'],n,db,thermal)
    assert d['ballast_mib']==(8192 if n==36 else 0)
    assert d['ra_kib']==8192 and d['device']=='vda'
    assert [v for v in d['args'] if v.startswith('-par=')]==[f'-par={par}']
    assert {'-networkactive=0','-assumevalid=0','-maxmempool=8','-connect=0'}.issubset(d['args'])
    assert [v for v in d['args'] if v.startswith('-dbcache=')]==(['-dbcache=64'] if n==36 else [])
    assert [v for v in d['args'] if v.startswith('-prevoutfetchthreads=')]==([f'-prevoutfetchthreads={workers}'] if workers!=8 else [])
    offset=144 if n==144 else 0
    start=chain[offset-1]['block'] if offset else BASE
    active=d['start_states']['chainstates'][-1]
    assert active['bestblockhash']==start and active['blocks']==965000+offset
    blocks=chain[offset:offset+n]
    ids=[b['block'] for b in blocks]
    assert d['tx']==sum(b['transactions'] for b in blocks)
    ref=load(lab/f'results/result-{offset+n}.json')
    assert all(d['utxo'][k]==v for k,v in ref.items())
    assert d['tip']['bestblockhash']==ids[-1]==ref['bestblock'] and d['tip']['blocks']==ref['height']
    assert d['states']['chainstates'][-1]['bestblockhash']==ids[-1]
    log=gzip.decompress((path/'debug.log.gz').read_bytes())
    lines=log.decode()
    assert account(lines)==d['work_all'] and 'Shutdown done' in lines
    assert re.findall('UpdateTip: new best=([0-9a-f]{64})',lines)==ids
    assert f'Block input prevout fetching uses {workers} additional threads' in lines
    assert f'Script verification uses {par-1} additional threads' in lines
    verify=re.findall(r'Verify ([0-9]+) txins: ([0-9.]+)ms',lines)
    assert len(verify)==n
    assert d['work']['tips']==n and d['hash_delta']['cg_oom_kill']==0
    assert d['verification']=='concurrent stock readers, outside timed intervals'
    assert min(d[k] for k in ['startup_s','stop_s','restart_s','hash_s','wall_s'])>0
    assert d['delta']==diff(d['before'],d['after']) and d['delta']['cg_oom_kill']==0
    assert all(d['delta'][k]>=0 for k in 'user_s system_s read_bytes write_bytes major minor device_reads device_read_bytes device_write_bytes'.split())
    ts=d['elapsed_per_block']
    assert len(ts)==n and ts[-1]<=d['wall_s'] and all(t>s for t,s in zip(ts,[0]+ts[:-1]))
    source=lab/'pages/results/fixture.json' if offset else lab/'results/steady-fixture.json'
    manifest=load(source)
    assert d['fixture_sha256']==sha(source)
    sizes=[v['bytes'] for k,v in manifest.items() if k.startswith('chainstate_snapshot/') and k.endswith('.ldb')]
    assert d['tables']==len(sizes) and d['table_size']==sum(sizes)
    for k in ['prelaunch','pre','post']:
        v=d[k]
        assert v['pages']==sum((b+4095)//4096 for b in sizes)
        assert v['fraction']==v['resident']/v['pages']
    assert abs(d['prelaunch']['fraction']-int(thermal=='warm'))<=.0001
    assert not any(k.endswith(('_random','_sequential')) for name in ['flags','start_flags'] for k in d[name])
    r={k:d[k] for k in 'id arm condition dbcache blocks tx ballast_mib utc startup_s wall_s stop_s restart_s hash_s tables table_size db_start db_end blocks_end binary_sha256 fixture_sha256'.split()}
    r.update(mode=('limited' if tag in ('three','four') else 'cold') if n==288 else 'pressure',tag=tag,par=par,workers=workers,begin=965000+offset,first36_s=ts[35],db_change_B=d['db_end']-d['db_start'],
             idle_B=d['idle_400ms']['device_read_bytes'],peak_MiB=d['after']['VmHWM_KiB']/1024,
             anon_MiB=d['after']['RssAnon_KiB']/1024,file_MiB=d['after']['RssFile_KiB']/1024,
             prelaunch=d['prelaunch']['fraction'],pre=d['pre']['fraction'],post=d['post']['fraction'],
             **ref,**d['delta'],**d['work'])
    r.update({'all_'+k:v for k,v in d['work_all'].items()})
    hz=d['before']['role_hz']
    assert hz==d['after']['role_hz'] and hz>0 and d['before']['role_prevout_n']==workers*2
    for group in ['prevout','scripts','http','other']:
        pref='role_'+group+'_'
        stable=all(r[pref+k]==0 for k in ['id_sum','start_sum','n'])
        if group in ['prevout','scripts']:assert stable
        r[group+'_cpu_s']=(r[pref+'user_ticks']+r[pref+'kernel_ticks'])/hz
        r[group+'_kernel_s']=r[pref+'kernel_ticks']/hz
    import islands
    scan=tag=='one'
    assert scan==('transition' in d)
    if scan:
        p=d['transition']
        assert all(p['utxo'][k]==v for k,v in ref.items())
        assert p['delta']==diff(p['before'],p['after']) and p['delta']['cg_oom_kill']==0
        assert 0<p['start_pos']<=p['end_pos']<len(log)
        assert p['work']==account(log[p['start_pos']:p['end_pos']].decode()) and not p['work']['tips']
        mask=islands.verify(path,manifest,p)
        assert mask['pages']==d['post']['pages']
        assert p['post']['pages']==mask['pages'] and p['post']['fraction']==p['post']['resident']/mask['pages']
        assert abs(mask['resident']-d['post']['resident'])<1000
        r.update(scan_fd=p['after']['fd_total'],scan_snapshot_fd=p['after']['fd_snapshot'])
        r.update(pre_scan_resident=mask['resident'],post_scan_resident=p['post']['resident'],
                 scan_wall_minus_cpu=p['wall_s']-p['delta']['cpu_s'])
        assert (duration(p['utc'])-duration(d['utc'])).total_seconds()>=d['wall_s']
        r.update(scan_wall_s=p['wall_s'],missing_spans=mask['missing_spans'],missing_B=mask['missing_bytes'],
                 scan_peak_MiB=p['after']['VmHWM_KiB']/1024)
        r.update({'scan_'+k:v for k,v in {**p['delta'],**p['work']}.items()})
        for k in 'wall_s cpu_s system_s user_s read_bytes write_bytes device_reads device_read_bytes'.split():r['combined_'+k]=r[k]+r['scan_'+k]
    r['verify_s']=sum(float(x[1]) for x in verify)/1000
    r['txins']=sum(int(x[0]) for x in verify)
    r['connect_s']=r['connect_ms']/1000
    r['remaining_wall_s']=r['wall_s']-r['connect_s']
    r['after36_s']=r['wall_s']-r['first36_s']
    r['cpu_per_block']=r['cpu_s']/n
    r['shutdown_inclusive_s']=d['wall_s']+d['stop_s']
    # Process and device counters include separate startup and stop samples.
    b=d['before']
    last=d['transition']['after'] if scan else d['after']
    first_guest=d['guest_before_start']
    end_guest=d['guest_stopped']
    assert end_guest['cg_oom_kill']==first_guest['cg_oom_kill']
    for k in ['soft_fd_limit','hard_fd_limit']:
        assert d['before'][k]==d['after'][k]
        r[k]=d['after'][k]
    r.update(pre_fd=b['fd_total'],after_fd=d['after']['fd_total'],tables_fd=d['after']['fd_tables'],snapshot_fd=d['after']['fd_snapshot'])
    assert 0<=r['snapshot_fd']<=r['tables_fd']<=r['after_fd']
    r.update(pre_read_bytes=b['read_bytes'],pre_write_bytes=b['write_bytes'],
             pre_cpu_s=b['user_s']+b['system_s'],pre_peak_MiB=b['VmHWM_KiB']/1024,
             pre_resident_B=d['pre']['resident']*4096,
             pre_device_reads=b['device_reads']-first_guest['device_reads'],
             pre_device_read_bytes=b['device_read_bytes']-first_guest['device_read_bytes'],
             through_validation_bytes=d['after']['read_bytes'],
             through_validation_cpu_s=d['after']['user_s']+d['after']['system_s'],
             through_validation_device_reads=d['after']['device_reads']-first_guest['device_reads'],
             through_validation_device_bytes=d['after']['device_read_bytes']-first_guest['device_read_bytes'],
             through_last_read_bytes=last['read_bytes'],through_last_write_bytes=last['write_bytes'],
             through_last_cpu_s=last['user_s']+last['system_s'],
             start_plus_validation_s=d['startup_s']+d['wall_s'],
             measured_phases_s=d['startup_s']+d['wall_s']+r.get('scan_wall_s',0)+d['stop_s'])
    for k in ('device_reads','device_read_bytes','device_writes','device_write_bytes','cg_workingset_refault_file'):
        r['through_stop_'+k]=end_guest[k]-first_guest[k]
    assert r['pre_read_bytes']+r['read_bytes']==r['through_validation_bytes']<=r['through_last_read_bytes']
    assert r['pre_device_reads']+r['device_reads']==r['through_validation_device_reads']<=r['through_stop_device_reads']
    return r
partial='--partial' in sys.argv
chain=load(lab/'results/blocks-288.json')
load_old=load(lab/'results/steady-fixture.json')
verify_fixture()
builds={r['arm']:r for r in records(out/'builds.csv')}
assert set(builds)=={'vmaster','vpoint','vorder','vgroup','vfile','bcap'}
assert builds['vmaster']['commit']=='8e69dc824e5c0a3e4ef88056c21e753454676cb2'
assert len({r['binary'] for r in builds.values()})==len(builds)
restored=(out/'build/restored.log').read_text().splitlines()
assert restored==['Restored research/'+r['arm']+' '+r['commit']+' '+r['tree'] for r in builds.values() if r['arm']!='vmaster']
for arm,b in builds.items():
    log=(out/f'build/{arm}.log').read_text()
    assert all(b[k] in log for k in ['binary','archive','commit'])
    if arm!='vmaster':
        patch=(project/f'patches/{arm}-master.patch').read_text()
        assert sum(x.startswith('+') and not x.startswith('+++ ') for x in patch.splitlines())==int(b['added'])+int(b['test_added'])
        assert sum(x.startswith('-') and not x.startswith('--- ') for x in patch.splitlines())==int(b['removed'])+int(b['test_removed'])
planned=list(plan())
found={p.parent.name for p in (out/'replays').glob('*/result.json')}
expected={i[0] for i in planned}
assert len(expected)==len(planned)
if not partial:
    assert found==expected,(expected-found,found-expected)
    assert not list((out/'replays').glob('*/*[ek].json')) # No pending state.json or check.json.
rows=[one(item) for item in planned if item[0] in found]
n_replays=len(rows)
for left,right in zip(rows,rows[1:]):
    assert (duration(right['utc'])-duration(left['utc'])).total_seconds()>=left['wall_s']+left.get('scan_wall_s',0)+left.get('repeat_wall_s',0)
for r in rows:
    assert r['snapshot_fd']<=r['tables_fd'] and r['pre_fd']>0
    assert (r['snapshot_fd']>0)==(r['arm'] in ('vfile','bcap'))
    assert r['soft_fd_limit']==(256 if r['mode']=='limited' else 16384)
    if r['arm']=='bcap':
        assert r['tables_fd']<=min(64,r['soft_fd_limit']//20)
    if r['mode']=='limited':
        assert r['hard_fd_limit']==256
        assert r['tables_fd']<=51
    assert r['through_last_read_bytes']>=r['pre_read_bytes']+r['read_bytes']
if rows:emit('runs.csv',rows)
if not partial:
    assert len(rows)==24
    for name in ['pressure','cold','limited']:
        cohort=[r for r in rows if r['mode']==name]
        assert len(cohort)==8 and len({r['txins'] for r in cohort})==1
        arms=[r['arm'] for r in cohort]
        assert arms[:4]==arms[4:][::-1] and set(arms)=={'vmaster','vgroup','vfile','bcap'}
    assert sum('scan_wall_s' in r for r in rows)==4
print('Checked',n_replays,'replays with ordered tips, exact clocks and independent restarts.')
