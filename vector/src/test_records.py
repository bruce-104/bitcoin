"""Cross-check build and QA totals from the captured logs."""
from pathlib import Path
import csv,re
if not __debug__:raise RuntimeError("Assertions required")
out=Path(__file__).resolve().parents[1]/'results'
def log(name):return (out/f'tests/{name}.log').read_text()
unit=log('vfile-unit')
assert '856 test cases out of 856 passed' in unit and '27064821 assertions out of 27064821 passed' in unit
for name,n in [('functional',10),('extra',8)]:
    s=log('vfile-'+name)
    assert len(re.findall(r'(?m)^\w+\.py[^\n]*\| ✓ Passed',s))==n
    assert re.search('(?m)^ALL +[|] ✓ Passed',s)
s=log('vfile-leveldb')
assert '100% tests passed, 0 tests failed out of 5' in s
for name in ['db_test','env_posix_test','table_test','fault_injection_test','recovery_test']:
    assert re.search(r'Test +#\d+: '+name+r' .* Passed',s)
for name in ('probe',):
    s=log(name)
    assert s.count('PASS vfile, 35 ordered probes, 4 failure controls, 9 overlapping filter probes, snapshots, tombstones, 800 concurrent groups, compaction and reopen')==3
    assert 'runtime error:' not in s and 'ERROR: AddressSanitizer' not in s
assert 'release, data and reuse x100' in log('lifetime')
with (out/'builds.csv').open() as f:builds={r['arm']:r for r in csv.DictReader(f)}
assert builds['vfile']['archive']!=builds['vgroup']['archive']
assert builds['vfile']['parent']==builds['vgroup']['commit']
assert builds['vfile']['commit']=='2c9b8ce6b81a937dd8335d32234802d8a5431bbe'
env=(out/'environment.log').read_text()
assert '4832a03363ca1b796589556ec9ffce155dcddda3\trefs/heads/master' in env
print('Verified Group FD test logs, fallback and distinct LevelDB archives.')
assert log('overlap').count('Unable to bind any endpoint')==4
assert sum(log('vfile-'+a+'-overlap').count('Error: Unable to start HTTP server.') for a in ['functional','extra'])==4
assert 'Expected exactly one newly opened file descriptor' in (out/'initial/vfd-leveldb.log').read_text()
