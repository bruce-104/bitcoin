"""Independent completeness checks for the distributed cohort, after report.py."""
from pathlib import Path
import csv, gzip, hashlib, json, re
if not __debug__:raise RuntimeError('Python assertions required.')
root=Path(__file__).resolve().parents[1]
res=root/'results'
t=res/'tests'
expected=set()
def add(tag,mode,arms,cache='cold',blocks=288):
    middle=f'{blocks}-{"default" if blocks==288 else "64"}-{cache}-01' if mode=='replay' else mode+'-'+cache
    for arm in arms.split():
        name=f'{tag}-{middle}-{arm}'
        assert name not in expected
        expected.add(name)
for tag,arms in [('repeat','prefetch stock'),('isolate','skip hint'),('swap','hint skip'),
                 ('fresh','latest guard point'),('links','layoutpoint layoutguard layoutlatest'),
                 ('backscan','resident point latest')]:
    add(tag,'scan',arms)
add('stats','none','latest point guard resident')
for condition in ('cold','warm'):
    add('costs','lookup','hint skip',condition)
    add('real','lookup','latest point resident guard guardcount residentcount',condition)
add('costs2','lookup','hint skip','warm')
add('normal','replay','latest point guard')
add('limited','replay','guard point latest',blocks=36)
add('warm','replay','latest point guard','warm')
add('reversal','replay','guard resident point latest')
add('observe','replay','guardcount hint skip')
add('backtrace','replay','residentcount hint')
add('pressureobs','replay','hint guardcount residentcount',blocks=36)
add('repeatlimit','replay','latest resident point',blocks=36)
add('repeatwarm','replay','resident latest point','warm')
with (res/'runs.csv').open() as f:rows=list(csv.DictReader(f))
seen={r['id'] for r in rows}
assert seen==expected and len(rows)==len(seen), (expected-seen,seen-expected)
for r in rows:
    pressure=r['tag'] in ('limited','repeatlimit','pressureobs')
    assert int(r['ballast_mib'])==8192*pressure
    if r['tag'] in ('isolate','swap'):
        assert int(r['proposed'])==1 and int(r['advice_bytes'])==297
    if r['mode']=='replay':
        assert r['hash_serialized_3'] and r['bestblock'] and r['restart_s']
for arm in ('guard','resident','point'):
    def log(suffix):return (t/f'{arm}-{suffix}.log').read_text()
    assert '850 test cases out of 850 passed' in log('unit')
    if arm=='guard':
        assert '80% tests passed, 1 tests failed out of 5' in log('leveldb')
        assert 'HiddenValuesAreRemoved' in log('leveldb') and 'failed: [ tiny, ' in log('leveldb')
        assert log('leveldb')==(t/'hidden/first-ctest.log').read_text()
    assert '100% tests passed, 0 tests failed out of 5' in log('leveldb-retry' if arm=='guard' else 'leveldb')
    for suffix,n in [('functional',9),('extra',8)]:
        lines=log(suffix).splitlines()
        ok=[l for l in lines if '✓ Passed' in l]
        assert len(ok)==n+1 and ok[-1].startswith('ALL'),(arm,suffix,ok)
    if arm!='point':
        assert len(re.findall(r'^PASS ',log('test'),re.MULTILINE))==10
def check_sequence(path):
    data=path.read_text()
    prev=data.index('Compacted 6@0 + 1@1 files')
    empty=data.index('compacted to: files[ 0 1 1 0 0 0 0 ]',prev)
    request=data.index('Manual compaction at level-0',empty)
    assert '(end)' in data[request:]
hidden=t/'hidden'
check_sequence(hidden/'first-db.log')
builds={k:h for h,k in re.findall(r'([a-f0-9]{64})  db-probe/(\w+)/bin/db_test',(hidden/'build.log').read_text())}
assert len(builds)==4
for label,n,arms in [('matched',80,['latest','point','guard','resident']),('baseline',256,['latest'])]:
    with (hidden/(label+'.csv')).open() as f:data=list(csv.DictReader(f))
    assert len(data)==n*len(arms)
    assert {(int(r['round']),r['arm']) for r in data}=={(i+1,a) for a in arms for i in range(n)}
    failures=[]
    for r in data:
        assert r['sha256']==builds[r['arm']]
        if r['result']=='pass':
            assert int(r['rc'])==0
            continue
        assert r['result']=='old-version' and int(r['rc'])!=0
        failures.append((r['round'],r['arm']))
        id=f"{label}-{int(r['round']):03d}-{r['arm']}"
        check_sequence(hidden/(id+'.db.log'))
        with gzip.open(hidden/(id+'.stdout.gz'),'rb') as logdata:raw=logdata.read()
        assert hashlib.sha256(raw).hexdigest()==r['output_sha256']
        assert b'failed: [ tiny, ' in raw and b' ] == [ tiny ]' in raw
    assert failures==([('42','resident')] if label=='matched' else [('175','latest')])
print('Preserved the initial LevelDB failure, the matched panel and the stock reproduction.')
manifest=root.parent/'results/steady-fixture.json'
m=json.loads(manifest.read_text())
assert (res/'rehash.log').read_text().strip().split()==[hashlib.sha256(manifest.read_bytes()).hexdigest(),
        str(len(m)), 'files',str(sum(v['bytes'] for v in m.values())),'bytes']
print(len(rows),'named mainnet measurements, three native regression suites and final fixture rehash verified.')
