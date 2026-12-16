"""Cross-check build and QA totals from the captured logs."""
from pathlib import Path
import csv,re
if not __debug__:raise RuntimeError("Assertions required")
out=Path(__file__).resolve().parents[1]/'results'
def log(name):return (out/f'tests/{name}.log').read_text()
unit=log('vgroup-unit')
assert '856 test cases out of 856 passed' in unit and '26850633 assertions out of 26850633 passed' in unit
for name,n in [('functional',10),('extra',8)]:
    s=log('vgroup-'+name)
    assert len(re.findall(r'(?m)^\w+\.py[^\n]*\| ✓ Passed',s))==n
    assert re.search('(?m)^ALL +[|] ✓ Passed',s)
s=log('vgroup-leveldb')
assert '100% tests passed, 0 tests failed out of 5' in s
for name in ['db_test','env_posix_test','table_test','fault_injection_test','recovery_test']:
    assert re.search(r'Test +#\d+: '+name+r' .* Passed',s)
for name in ('probe','sanitized'):
    s=log(name)
    assert s.count('PASS vgroup, 35 ordered probes, 4 failure controls, 9 overlapping filter probes, snapshots, tombstones, 800 concurrent groups, compaction and reopen')==3
    assert 'runtime error:' not in s and 'ERROR: AddressSanitizer' not in s
with (out/'frames.csv').open() as f:
    frames=list(csv.DictReader(f))
assert any('DBImpl::GetMany(' in r['function'] and int(r['frame_bytes'])==9456 for r in frames)
env=(out/'environment.log').read_text()
assert '8e69dc824e5c0a3e4ef88056c21e753454676cb2\trefs/heads/master' in env
assert 'f1fa37152556c29802428942ad4c3ab240009844\trefs/pull/70/head' in env
assert '2ac65fe73e8b0360e6f311058b9ef936a23b67a4' in env
print('Verified unit, functional, LevelDB, grouped stage, stack and sanitizer records.')
