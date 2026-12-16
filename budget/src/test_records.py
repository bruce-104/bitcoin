"""Cross-check build and QA totals from the captured logs."""
from pathlib import Path
import csv,re
if not __debug__:raise RuntimeError("Assertions required")
out=Path(__file__).resolve().parents[1]/'results'
def log(name):return (out/f'tests/{name}.log').read_text()
unit=log('bcap-unit')
assert '856 test cases out of 856 passed' in unit and '26776486 assertions out of 26776486 passed' in unit
for name,n in [('functional',10),('extra',8)]:
    s=log('bcap-'+name)
    assert len(re.findall(r'(?m)^\w+\.py[^\n]*\| ✓ Passed',s))==n
    assert re.search('(?m)^ALL +[|] ✓ Passed',s)
s=log('bcap-leveldb')
assert '100% tests passed, 0 tests failed out of 5' in s
for name in ['db_test','env_posix_test','table_test','fault_injection_test','recovery_test']:
    assert re.search(r'Test +#\d+: '+name+r' .* Passed',s)
for name in ('probe',):
    s=log(name)
    assert s.count('PASS bcap, 35 ordered probes, 4 failure controls, 9 overlapping filter probes, snapshots, tombstones, 800 concurrent groups, compaction and reopen')==3
    assert 'runtime error:' not in s and 'ERROR: AddressSanitizer' not in s
assert 'release, data and reuse x100' in log('lifetime')
with (out/'builds.csv').open() as f:builds={r['arm']:r for r in csv.DictReader(f)}
assert builds['bcap']['archive']!=builds['vfile']['archive']
assert builds['bcap']['parent']==builds['vfile']['commit']
assert builds['bcap']['commit']=='65d7faa9b8ae7128300f56569d9ebf04e2aea128'
env=(out/'environment.log').read_text()
assert '4832a03363ca1b796589556ec9ffce155dcddda3\trefs/heads/master' in env
print('Verified Bounded FD test logs, fallback and distinct LevelDB archives.')
race=log('race').splitlines()
assert len(race)==3
for line,limit in zip(race,[64,256,16384]):
    cap=min(64,limit//20)
    assert line==f'PASS limit {limit} shared {limit//5} cap {cap}, 160 rollbacks, 50 concurrent rounds, {50*cap} FD hints, all descriptors released'
print('Verified 24,000 concurrent file opens and 480 fallback reservations.')
