"""Full offline verification of the point pipeline cohort. No checkout or full node needed."""
import collections,csv,gzip,hashlib,json,re,statistics,struct,sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
project=Path(__file__).resolve().parents[1]
res=project/'results'
sys.path.insert(0,str(project.parent/'followup/src'))
import report as old
import measure
read=old.read
sha=old.prior.hashfile
table=old.prior.table
def records(p):
    with p.open() as f:return list(csv.DictReader(f))
def runfiles():
    bfile=res/'builds.csv'
    arms={b['arm']:b['binary'] for b in records(bfile)}
    for arm in ('latest','point'):assert old.binaries[arm]==arms[arm]
    oldcontrols={b['arm']:b for b in records(project.parent/'pointcost/results/builds.csv')}
    expected={'latest':(0,0),'point':(34,1),'defer':(43,1),'pipeline4':(104,1),'pipeline12':(104,1),
              'pipeline12defer':(113,1),'tighttail':(48,5),'widetail':(48,5)}
    assert set(arms)==set(expected) and len(set(arms.values()))==len(arms)
    trees=(res/'tests/trees.log').read_text()
    point=oldcontrols['point']['commit']
    for b in records(bfile):
        arm=b['arm']
        assert (int(b['added']),int(b['removed']))==expected[arm]
        if arm in ('latest','point','defer'):assert b==oldcontrols[arm]
        else:
            assert b['parent']==point
            assert (project/f'patches/{arm}.mbox').read_text().startswith('From '+b['commit']+' ')
            assert b['commit']+' refs/heads/research/'+arm in trees
        assert ('checked '+arm+' '+b['commit']+' ') in trees
    old.binaries.update(arms)
    rows=[]
    for f in sorted(res.glob('*/*/result.json')):
        d=read(f)
        r=old.collect(f)
        if r['mode']=='replay':
            args=[a for a in d['args'] if a.startswith('-prevoutfetchthreads=')]
            expected={'workers2':2,'workers4':4,'repeat2':2}.get(r['tag'])
            assert args==([f'-prevoutfetchthreads={expected}'] if expected else [])
            r['workers']=expected or 8
            log=gzip.open(f.parent/'debug.log.gz','rb').read().decode()
            assert f"Block input prevout fetching uses {r['workers']} additional threads" in log
            assert r['ballast_mib']==(8192 if r['blocks']==36 else 0)
            assert r['dbcache']==('64' if r['blocks']==36 else 'default')
            assert r['tips']==r['blocks']
            assert r['all_batch_flushes']==5 and r['all_compactions_finished']==1
            assert r['db_change_B']=={288:91298502,36:22431744}[r['blocks']]
            assert all(r[k]==0 for k in ('batch_flushes','compactions_finished','compactions_started'))
            if 'role_hz' in d['after']:
                roles(d,r)
        r['guest_mean_read_B']=r['device_read_bytes']/r['device_reads'] if r['device_reads'] else ''
        r['guest_other_B']=r['device_read_bytes']-r['read_bytes']
        r['pre_pct']=100*r['pre']
        r['post_pct']=100*r['post']
        rows.append(r)
    rows.sort(key=lambda r:r['utc'])
    print('Checked',dict(collections.Counter(r['mode'] for r in rows)),'against source binaries and original mainnet commitments.')
    return rows

def inventory(rows):
    expect=[]
    def plan(tag,arms,mode='replay',condition='cold',blocks=288):
        label=f"{blocks}-{'64' if blocks==36 else 'default'}-{condition}-01" if mode=='replay' else f'{mode}-{condition}'
        expect.extend([f'{tag}-{label}-{arm}' for arm in arms.split()])
    plan('control','latest point defer')
    plan('overlap','pipeline4 point pipeline12')
    plan('reverse','pipeline12 point pipeline4')
    plan('tails','tighttail point widetail')
    plan('join','latest point pipeline12defer')
    plan('workers2','latest point pipeline12')
    plan('confirm','pipeline12defer point latest')
    plan('pressure','latest point pipeline12defer',blocks=36)
    plan('alternatives','tighttail pipeline12 widetail',blocks=36)
    plan('flipped','pipeline12defer point latest',blocks=36)
    plan('warm','latest pipeline12defer point',condition='warm')
    plan('sparse','latest tighttail point widetail pipeline12defer','lookup')
    plan('again','pipeline12defer widetail point tighttail latest','lookup')
    plan('full','latest point pipeline12defer','scan')
    plan('tailscan','tighttail widetail','scan')
    plan('backward','pipeline12defer point latest','scan')
    plan('isolate','defer pipeline12defer')
    plan('switchback','pipeline12defer defer')
    names=[r['id'] for r in rows]
    assert names==expect,(set(expect)-set(names),set(names)-set(expect))
    assert not list(res.glob('*/*/state.json')) and not list(res.glob('*/*/check.json'))
    for a,b in zip(rows,rows[1:]):
        import datetime
        start=lambda r:datetime.datetime.fromisoformat(r['utc'])
        assert (start(b)-start(a)).total_seconds()>=a['wall_s']

    manifest=project.parent/'results/steady-fixture.json'
    files=read(manifest)
    for when in ('before','after'):
        report=res/f'fixture-{when}.log'
        assert report.read_text().split()==[sha(manifest),str(len(files)),'files',str(sum(m['bytes'] for m in files.values())),'bytes']
    assert (res/'fixture-before.log').read_bytes()==(res/'fixture-after.log').read_bytes()
    print(len(names),'runs in recorded order. Verified fixture digest, file count and lengths.')

role_rows=[]
def roles(d,r):
    diff=d['delta']
    hz=d['before']['role_hz']
    assert hz==d['after']['role_hz'] and hz>0
    assert d['before']['role_prevout_n']==2*r['workers']
    for g in ('prevout','scripts','http','other'):
        k='role_'+g+'_'
        fields={name[len(k):]:v for name,v in diff.items() if name.startswith(k)}
        stable=all(fields[f]==0 for f in ('n','id_sum','start_sum'))
        if g in ('prevout','scripts'):assert stable
        cpu=(fields['user_ticks']+fields['kernel_ticks'])/hz
        role_rows.append(dict(id=r['id'],role=g,threads=d['before'][k+'n'],stable=stable,
                              cpu_s=cpu,user_s=fields['user_ticks']/hz,kernel_s=fields['kernel_ticks']/hz,
                              **fields))
        r[g+'_cpu_s']=cpu
    r['residual_s']=r['cpu_s']-sum(r[g+'_cpu_s'] for g in ('prevout','scripts','http','other'))

def focused():
    tests=res/'tests'
    for arm in ['pipeline4','pipeline12','pipeline12defer']:
        report=(tests/(arm+'-window.log')).read_text().splitlines()
        assert len(report)==5 and all(s.startswith('PASS cap '+arm[8:].removesuffix('defer')+', eight threads') for s in report)
        assert '7 test cases out of 850 passed' in (tests/(arm+'-overlay.log')).read_text()
    for arm in ['tighttail','widetail']:
        lines=(tests/(arm+'-tail.log')).read_text().splitlines()
        assert len(lines)==3
        for size,line in zip((20,3000,35000),lines):
            assert line==f'PASS {arm}, {size} rows, point-open 1, data 3, hint failures 4, scan 0, verified CRCs'
    threshold=(tests/'pipeline12defer-threshold.log').read_text().splitlines()
    assert len(threshold)==10 and all(s.startswith('PASS defer size=') and '8 readers and correct data' in s for s in threshold)
    for arm in ('pipeline12','pipeline12defer'):
        assert '850 test cases out of 850 passed' in (tests/(arm+'-unit.log')).read_text()
        for typ,n in [('functional',10),('extra',8)]:
            f=(tests/f'{arm}-{typ}.log').read_text()
            assert f.count('✓ Passed')==n+1 and 'ALL' in f and '✖' not in f
        log=(tests/(arm+'-leveldb.log')).read_text()
        assert '100% tests passed, 0 tests failed out of 5' in log
        assert all(x in log for x in ('fault_injection_test','db_test','env_posix_test','recovery_test','table_test'))
    crash=(tests/'pipeline12defer-crash.log').read_text()
    assert list(map(int,re.findall(r'Iteration (\d+), generating 2500 transactions',crash)))==list(range(40))
    assert 'Tests successful' in crash and 'PRNG seed is: 4712510583798965244' in crash
    m=re.search(r'Restarted nodes: \[(\d+), (\d+), (\d+)\]; crashes on restart: (\d+)',crash)
    assert m and sum(map(int,m.groups()[:3]))>0 and int(m.group(4))>0
    print('Verified the two complete suites and 40 rounds of interrupted writes and recovery.')
    frames=records(res/'frames.csv')
    assert all(any(k in f['function'] and int(f['frame_bytes'])>0 for f in frames)
               for k in ['CoinsViewOverlay::ProcessInput','CCoinsViewDB::GetCoin','CDBWrapper::ReadImpl','DBImpl::Get(',
                         'TableCache::Get(','Table::InternalGet','PosixMmapReadableFile::Prefetch'])
    grid=records(res/'ranges.csv')
    assert len(grid)==468
    assert all(float(x['GB'])>=float(x['tail_GB']) and int(x['missing_runs'])>0 for x in grid)
    assert [x['missing_runs'] for x in grid if x['policy']=='point' and x['tail_pages']=='1025']==['80039','488656']
    print('Checked callback limits, failed hints, point-open eligibility, scopes, overlay tests and model anchors.')

if __name__=='__main__':
    rows=runfiles()
    inventory(rows)
    focused()
    table(rows,res/'runs.csv')
    table(role_rows,res/'roles.csv')
