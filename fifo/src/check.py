"""Full offline verification of the staged point lookup cohort. No checkout or full node needed."""
import collections,csv,gzip,re,sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
project=Path(__file__).resolve().parents[1]
res=project/'results'
sys.path.insert(0,str(project.parent/'followup/src'))
import report as old
import measure
from after import transition
from replay import account
import checkpoints
after_rows=[]
progress_rows=[]
read=old.read
sha=old.prior.hashfile
table=old.prior.table
def records(p):
    with p.open() as f:return list(csv.DictReader(f))
def runfiles():
    bfile=res/'builds.csv'
    arms={b['arm']:b['binary'] for b in records(bfile)}
    for arm in ('latest','point'):assert old.binaries[arm]==arms[arm]
    oldcontrols={b['arm']:b for b in records(project.parent/'pipeline/results/builds.csv')}
    expected={'latest':(0,0),'point':(34,1),'defer':(43,1),'pipeline12':(104,1),
              'pipeline12defer':(113,1),'fifo12':(351,57),'fifo48':(351,57),
              'fifoserial':(351,57),'fifo12defer':(360,57),'fifo12tidy':(362,57)}
    assert set(arms)==set(expected) and len(set(arms.values()))==len(arms)
    trees=(res/'tests/trees.log').read_text()
    assert trees==(res/'tests/trees-recheck.log').read_text()
    assert '9cbb313207efe4cb5a72134e82daa72c2477633a' in trees
    builds={r['arm']:r for r in records(bfile)}
    assert builds['fifo12defer']['archive']==builds['fifo12tidy']['archive']
    assert builds['fifo12']['archive']==builds['fifo48']['archive']
    point=oldcontrols['point']['commit']
    first=next(b['commit'] for b in records(bfile) if b['arm']=='fifo12')
    delay=next(b['commit'] for b in records(bfile) if b['arm']=='fifo12defer')
    from plan import plan
    planned=dict(plan())
    for b in records(bfile):
        arm=b['arm']
        assert (int(b['added']),int(b['removed']))==expected[arm]
        if arm in oldcontrols:assert b==oldcontrols[arm]
        else:
            assert b['parent']==(point if arm=='fifo12' else delay if arm=='fifo12tidy' else first)
            assert (int(b['test_added']),int(b['test_removed']))==(130,3)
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
            options=planned[r['id']]
            expected=int(options.get('--workers',0))
            assert args==([f'-prevoutfetchthreads={expected}'] if expected else [])
            r['workers']=expected or 8
            log=gzip.open(f.parent/'debug.log.gz','rb').read().decode()
            assert account(log)==d['work_all']
            assert f"Block input prevout fetching uses {r['workers']} additional threads" in log
            assert r['ballast_mib']==int(options.get('--ballast',0))
            assert r['dbcache']==('64' if r['blocks']==36 else 'default')
            assert r['tips']==r['blocks']
            paired_scan=options.get('--scan-after')=='yes'
            assert r['all_batch_flushes']==5+int(paired_scan) and r['all_compactions_finished']==1
            if r['blocks']==288:
                assert r['all_flush_bytes']==62781109
                assert log.count('BatchWrite: write coins cache to disk (1249493 out of 1249493 cached coins) completed')==1
                assert 'Level-0 table #1731: 34205927 bytes OK' in log and 'Level-0 table #1733: 28573899 bytes OK' in log
                retired='Delete type=0 #1730' in log
                r['deleted_log_1730']=retired
                assert r['db_change_B']==(62778866 if retired else 91298502)
            else:
                assert r['db_change_B']==22431744
            assert all(r[k]==0 for k in ('batch_flushes','compactions_finished','compactions_started'))
            assert 'role_hz' in d['after']
            roles(d,r)
            assert ('intermediate' in d)==(options.get('--checkpoints')=='yes')
            if 'intermediate' in d:progress_rows.extend(checkpoints.series(d))
            assert ('transition' in d)==(options.get('--scan-after')=='yes')
            if 'transition' in d:
                phase=transition(d,f)
                assert phase['batch_flushes']==1 and phase['tips']==0 and phase['compactions_finished']==0
                r['scan_after_s']=phase['wall_s']
                after_rows.append(phase)
        r['guest_mean_read_B']=r['device_read_bytes']/r['device_reads'] if r['device_reads'] else ''
        r['guest_other_B']=r['device_read_bytes']-r['read_bytes']
        r['pre_pct']=100*r['pre']
        r['post_pct']=100*r['post']
        rows.append(r)
    rows.sort(key=lambda r:r['utc'])
    print('Checked',dict(collections.Counter(r['mode'] for r in rows)),'against source binaries and original mainnet commitments.')
    return rows

def inventory(rows):
    from plan import plan
    expect=[k for k,_ in plan()]
    assert len(set(expect))==len(expect)
    names=[r['id'] for r in rows]
    assert names==expect,(set(expect)-set(names),set(names)-set(expect))
    assert not list(res.glob('*/*/state.json')) and not list(res.glob('*/*/check.json'))
    for a,b in zip(rows,rows[1:]):
        import datetime
        start=lambda r:datetime.datetime.fromisoformat(r['utc'])
        assert (start(b)-start(a)).total_seconds()>=a['wall_s']

    after_rows.sort(key=lambda r:r['utc'])
    assert len(after_rows)==8
    for t in after_rows:
        r=rows[names.index(t['id'])+1]
        assert (start(r)-start(t)).total_seconds()>=t['wall_s']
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
    for arm in ['fifo12','fifo48','fifoserial','fifo12defer','fifo12tidy']:
        report=(tests/(arm+'-probe.log')).read_text().splitlines()
        label='serial' if arm=='fifoserial' else arm
        assert len(report)==5 and all(s.startswith('PASS '+label+', 35 ordered probes, 4 failure controls') and
             'snapshots, tombstones, 800 concurrent groups, compaction and reopen' in s for s in report)
        assert '23 test cases out of 852 passed' in (tests/(arm+'-overlay.log')).read_text()
    san=(tests/'fifo12defer-sanitized.log').read_text()
    assert san.count('PASS fifo12defer, 35 ordered probes')==5 and not re.search('AddressSanitizer:|runtime error:',san)
    threshold=(tests/'fifo12defer-threshold.log').read_text().splitlines()
    assert len(threshold)==10 and all(s.startswith('PASS defer size=') and '8 readers and correct data' in s for s in threshold)
    assert (tests/'original-compile.log').read_text().count('warning:')==2
    assert (tests/'tidy-compile.log').read_text().strip()=='exit code 0'
    assert 'warning:' not in (tests/'build-fifo12tidy.log').read_text()
    for arm in ('fifo12','fifo12defer','fifo12tidy'):
        assert '852 test cases out of 852 passed' in (tests/(arm+'-unit.log')).read_text()
        for typ,n in [('functional',10),('extra',8)]:
            f=(tests/f'{arm}-{typ}.log').read_text()
            assert f.count('✓ Passed')==n+1 and 'ALL' in f and '✖' not in f
        log=(tests/(arm+'-leveldb.log')).read_text()
        assert '100% tests passed, 0 tests failed out of 5' in log
        assert all(x in log for x in ('fault_injection_test','db_test','env_posix_test','recovery_test','table_test'))
    for i in (0,11,12,23,34):
        case=(tests/f'bad-coin-{i}.log').read_text()
        assert f'Testing 35 inputs at index {i}\n' in case
        assert 'node0 aborted cleanly' in case and 'Tests successful' in case
        assert 'Restored coin, accepted spending block and matched full UTXO hashes' in case
    crash=(tests/'fifo12tidy-crash.log').read_text()
    assert list(map(int,re.findall(r'Iteration (\d+), generating 2500 transactions',crash)))==list(range(40))
    assert 'Tests successful' in crash and 'PRNG seed is: 4712510583798965244' in crash
    m=re.search(r'Restarted nodes: \[(\d+), (\d+), (\d+)\]; crashes on restart: (\d+)',crash)
    assert m and sum(map(int,m.groups()[:3]))>0 and int(m.group(4))>0
    print('Verified the three complete suites and 40 rounds of interrupted writes and recovery.')
    grid=records(res/'holes.csv')
    assert len(grid)==484 and len({(r['gate'],r['width_KiB'],r['blocks']) for r in grid})==484
    for row in grid:
        assert int(row['point_bytes'])+int(row['remaining_bytes'])==2776807*4096
        assert int(row['point_spans'])+int(row['remaining_spans'])==int(row['total_spans'])
    anchor=[int(x['remaining_spans']) for x in grid if x['gate']=='0']
    assert anchor==[74321,131754,235187,308550]
    assert [int(x['point_spans']) for x in grid if x['gate']=='512' and x['width_KiB']=='3072']==[80052,157809,305319,465808]
    frames=records(res/'frames.csv')
    assert all(any(k in f['function'] and int(f['frame_bytes'])>0 for f in frames)
               for k in ['CoinsViewOverlay::ProcessInput','CCoinsViewDB::PeekCoins','CDBWrapper::ReadBatch',
                         'DBImpl::GetMany','TableCache::Prepare','Table::PrepareGet','Table::FinishGet'])
    print('Checked ordering, fallback, error propagation, cancellation, threshold, instrumented probes and stack frames.')

if __name__=='__main__':
    rows=runfiles()
    inventory(rows)
    focused()
    table(rows,res/'runs.csv')
    table(role_rows,res/'roles.csv')
    table(after_rows,res/'transitions.csv')
    progress_rows.sort(key=lambda r:(r['blocks'],r['arm']))
    assert len(progress_rows)==80
    table(progress_rows,res/'checkpoints.csv')
