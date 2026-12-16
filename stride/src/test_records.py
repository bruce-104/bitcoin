"""Cross-check build and QA totals from the captured logs."""
from pathlib import Path
import csv,re
if not __debug__:raise RuntimeError("Assertions required")
out=Path(__file__).resolve().parents[1]/'results'
def log(name):return (out/f'tests/{name}.log').read_text()
unit=log('s64-unit')
assert '856 test cases out of 856 passed' in unit and '26868769 assertions out of 26868769 passed' in unit
for name,n in [('functional',10),('extra',8)]:
    s=log('s64-'+name)
    assert len(re.findall(r'(?m)^\w+\.py[^\n]*\| ✓ Passed',s))==n
    assert re.search('(?m)^ALL +[|] ✓ Passed',s)
s=log('s64-leveldb')
assert '100% tests passed, 0 tests failed out of 5' in s
for name in ['db_test','env_posix_test','table_test','fault_injection_test','recovery_test']:
    assert re.search(r'Test +#\d+: '+name+r' .* Passed',s)
for name in ('probe',):
    s=log(name)
    assert s.count('PASS s64, 35 ordered probes, 4 failure controls, 9 overlapping filter probes, snapshots, tombstones, 800 concurrent groups, compaction and reopen')==3
    assert 'runtime error:' not in s and 'ERROR: AddressSanitizer' not in s
with (out/'frames.csv').open() as f:
    frames=list(csv.DictReader(f))
assert any('DBImpl::GetMany(' in r['function'] and int(r['frame_bytes'])==9456 for r in frames)
assert any('CoinsViewOverlay::ProcessInput(' in r['function'] and int(r['frame_bytes'])==1120 for r in frames)
with (out/'builds.csv').open() as f:builds={r['arm']:r for r in csv.DictReader(f)}
assert builds['s64']['archive']==builds['vgroup']['archive']
assert builds['s64']['parent']==builds['vgroup']['commit']
assert builds['s64']['commit']=='5f0a8f1838f3236b70cc8eabe9e2ec4bd6c6afb6'
env=(out/'environment.log').read_text()
assert '4832a03363ca1b796589556ec9ffce155dcddda3\trefs/heads/master' in env
print('Verified Gather 64 test logs, stack estimates and identical LevelDB archives.')
