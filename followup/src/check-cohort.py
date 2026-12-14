"""Independent completeness checks for the distributed cohort, after report.py."""
from pathlib import Path
import csv, hashlib, json, re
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
    assert '100% tests passed, 0 tests failed out of 5' in log('leveldb')
    for suffix,n in [('functional',9),('extra',8)]:
        lines=log(suffix).splitlines()
        ok=[l for l in lines if '✓ Passed' in l]
        assert len(ok)==n+1 and ok[-1].startswith('ALL'),(arm,suffix,ok)
    if arm!='point':
        assert len(re.findall(r'^PASS ',log('test'),re.MULTILINE))==10
manifest=root.parent/'results/steady-fixture.json'
m=json.loads(manifest.read_text())
assert (res/'rehash.log').read_text().strip().split()==[hashlib.sha256(manifest.read_bytes()).hexdigest(),
        str(len(m)), 'files',str(sum(v['bytes'] for v in m.values())),'bytes']
print(len(rows),'named mainnet measurements, three native regression suites and final fixture rehash verified.')
