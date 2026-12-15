"""Audit each suite separately. Unit subsets are not added to the suite total."""
from pathlib import Path
import re
tests=Path(__file__).resolve().parents[1]/'results/tests'
def log(s):return (tests/s).read_text()
for a in ['pordered','pbulk']:
    assert '23 test cases out of 855 passed' in log(a+'-overlay.log')
    stage=log(a+'-stage.log').splitlines()
    assert len(stage)==5 and all(s.startswith('PASS '+a+', 35 ordered probes, 4 failure controls') and
        '800 concurrent groups, compaction and reopen' in s for s in stage)
    opening=log(a+'-open.log').splitlines()
    assert len(opening)==20
    for rows in [1024,34000]:
        for rejected in [0,1]:
            matches=[x for x in opening if x.startswith(f'PASS rows={rows} ') and x.endswith(f'reject={rejected}')]
            assert len(matches)==5
            for line in matches:
                d={k:int(v) for k,v in re.findall(r'(\w+)=(\d+)',line)}
                assert d['bulk']==int(a=='pbulk') and d['cap']==min(d['bytes']//5,6<<20)
assert '855 test cases out of 855 passed' in log('pbulk-unit.log')
for name,count in [('functional',10),('extra',8)]:
    s=log(f'pbulk-{name}.log')
    assert len(re.findall(r'^[a-z][^\n]*\| ✓ Passed',s,re.M))==count
    assert re.search(r'ALL +\| ✓ Passed',s) and '✖ Failed' not in s
s=log('pbulk-leveldb.log')
assert '100% tests passed, 0 tests failed out of 5' in s
for t in ['db_test','table_test','env_posix_test','recovery_test','fault_injection_test']:
    assert re.search(r': '+t+r' \.+ +Passed',s)
for pos in [0,11,12,23,34]:
    s=log(f'bad-coin-{pos}.log')
    assert f'Testing 35 inputs at index {pos}\n' in s and 'Tests successful' in s
    assert 'node0 aborted cleanly' in s and 'Restored coin, accepted spending block and matched full UTXO hashes' in s
print('Checked both focused suites, 855 unit cases, 18 functional variants, 5 LevelDB suites, 5 malformed-coin tests.')

crash=log('pbulk-crash.log')
assert 'PRNG seed is: 4712510583798965244' in crash and 'Tests successful' in crash
assert list(map(int,re.findall(r'Iteration (\d+), generating 2500 transactions',crash)))==list(range(40))
assert 'Verifying utxo hash matches for all nodes' in crash
summary=re.search(r'Restarted nodes: \[(\d+), (\d+), (\d+)\]; crashes on restart: (\d+)',crash)
assert summary and sum(map(int,summary.groups()[:3]))>0 and int(summary.group(4))>0
print('Checked 40 fresh interrupted-write rounds on Batch open.',summary.group())
