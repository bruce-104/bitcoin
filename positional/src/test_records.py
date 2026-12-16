"""Audit each suite separately. Unit subsets are not added to the suite total."""
from pathlib import Path
import re
tests=Path(__file__).resolve().parents[1]/'results/tests'
def log(s):return (tests/s).read_text()
import csv
with (tests.parent/'builds.csv').open() as f: builds={r['arm']:r for r in csv.DictReader(f)}
probes=log('faults.log').splitlines()
assert len(probes)==20
for idx,a in enumerate(['rcopy','rkeep']):
    for j in range(5):
        i=10*idx+2*j
        assert probes[i]=='PASS '+a+' unmapped fallback'
        assert probes[i+1]=='PASS '+a+' descriptor lifecycle, advice rejection, EINTR, EIO, short read, CRC failure, mapped scans, 8000 concurrent comparisons'
    assert '853 test cases out of 853 passed' in log(a+'-unit.log')
    for name,count in [('functional',10),('extra',8)]:
        s=log(f'{a}-{name}.log')
        assert len(re.findall(r'^[a-z][^\n]*\| ✓ Passed',s,re.M))==count
        assert re.search(r'ALL +\| ✓ Passed',s) and '✖ Failed' not in s
    s=log(a+'-leveldb.log')
    assert '100% tests passed, 0 tests failed out of 5' in s
    for t in ['db_test','table_test','env_posix_test','recovery_test','fault_injection_test']:
        assert re.search(r': '+t+r' \.+ +Passed',s)
    assert not re.search('warning:|error:',(tests.parent/f'build/{a}.log').read_text())
    print(a,'passed 853 Bitcoin unit cases, 18 functional variants and 5 LevelDB suites.')
print('Checked all 20 focused probe runs.')
portable=log('portable.log').splitlines()
assert portable==['PASS fallback unmapped fallback','PASS fallback ordinary mapped point and walk, no retained descriptor or advice']*5
print('Checked 10 host-side POSIX fallback runs with Linux reader guards disabled.')
if '--partial' in __import__('sys').argv:quit()
crash=log('rkeep-crash.log')
assert 'PRNG seed is: 4712510583798965244' in crash and 'Tests successful' in crash
assert list(map(int,re.findall(r'Iteration (\d+), generating 2500 transactions',crash)))==list(range(40))
assert 'Verifying utxo hash matches for all nodes' in crash
summary=re.search(r'Restarted nodes: \[(\d+), (\d+), (\d+)\]; crashes on restart: (\d+)',crash)
assert summary and sum(map(int,summary.groups()[:3]))>0 and int(summary.group(4))>0
print('Checked 40 fresh interrupted-write rounds on rkeep.',summary.group())
