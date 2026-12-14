"""Exercise the unchanged HiddenValuesAreRemoved test on each build in rotating order."""
import csv, gzip, hashlib, os, subprocess as sp, sys, tempfile, time
from pathlib import Path
from collections import Counter
from replay import sha
out=Path('lab/pointcost/results/tests/hidden')
out.mkdir(exist_ok=True)
order=['latest','point','defer']
if len(sys.argv)>3:order=sys.argv[3:]
binaries={k:Path('db-probe')/k/'bin/db_test' for k in order}
if 'defer' in order:binaries['defer']=Path('ldb-base/db_test')
hashes={k:sha(v) for k,v in binaries.items()}
repeat=int(sys.argv[1])
tag=sys.argv[2]
rows=[]
for i in range(repeat):
    for n in order[i%len(order):]+order[:i%len(order)]:
        with tempfile.TemporaryDirectory(dir='tmp') as tmp:
            d=Path(tmp).resolve()
            exe=binaries[n]
            start=time.monotonic()
            p=sp.run([exe],env=dict(os.environ,TEST_TMPDIR=str(d),LEVELDB_TESTS='DBTest.HiddenValuesAreRemoved'),
                     stdout=sp.PIPE,stderr=sp.STDOUT,timeout=30)
            elapsed=time.monotonic()-start
            text=p.stdout.decode('ascii',errors='replace')
            assert '==== Test DBTest.HiddenValuesAreRemoved' in text
            ok=p.returncode==0
            assert (not ok or '==== PASSED 1 tests' in text)
            result='pass'
            if not ok:
                base=out/f'{tag}-{i+1:03}-{n}'
                with gzip.open(str(base)+'.stdout.gz','wb') as f:f.write(p.stdout)
                logs=d/'db_test/LOG'
                if logs.is_file():Path(str(base)+'.db.log').write_bytes(logs.read_bytes())
                result='old-version' if 'failed: [ tiny, ' in text and ' ] == [ tiny ]' in text else 'other'
            rows.append(dict(round=i+1,arm=n,result=result,rc=p.returncode,wall_s=elapsed,
                             sha256=hashes[n],output_sha256=hashlib.sha256(p.stdout).hexdigest()))
with (out/(tag+'.csv')).open('x',newline='') as f:
    w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
for arm in order:
    print(arm,Counter(r['result'] for r in rows if r['arm']==arm))
