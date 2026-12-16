"""Audit build logs and the test suite summaries as archived."""
from pathlib import Path
import csv,re
if not __debug__:raise RuntimeError("Run without -O")
out=Path(__file__).resolve().parents[1]/'results'
def log(name):return (out/f'tests/{name}.log').read_text()
unit=log('ntail-unit')
assert '853 test cases out of 853 passed' in unit and '26994190 assertions out of 26994190 passed' in unit
for name,n in [('functional',10),('extra',8)]:
    s=log('ntail-'+name)
    assert len(re.findall(r'(?m)^\w+\.py[^\n]*\| ✓ Passed',s))==n
    assert re.search('(?m)^ALL +[|] ✓ Passed',s)
s=log('ntail-leveldb')
assert '100% tests passed, 0 tests failed out of 5' in s
for name in ['db_test','env_posix_test','table_test','fault_injection_test','recovery_test']:
    assert re.search(r'Test +#\d+: '+name+r' .* Passed',s)
assert log('bounds').strip()=='Checked 20 suffix boundaries and footer failures.'
env=(out/'environment.log').read_text()
assert '7089f549fc8a2d5cecc37e69ce5777e4dabf061a\trefs/heads/master' in env
assert 'f1fa37152556c29802428942ad4c3ab240009844\trefs/pull/70/head' in env
def hashes(arm):
    return [line.split()[0] for line in (out/(arm+'.sha256')).read_text().splitlines()]
for b in csv.DictReader((out/'builds.csv').open()):
    arm=b['arm']
    assert hashes(arm)[0]==b['archive']
    if arm!='ntail':assert hashes(arm)==hashes('p'+arm[1:])
print('Verified QA totals and control archive and table-reader identity.')
