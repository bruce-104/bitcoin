import subprocess as sp,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(dir='tmp') as temp:
    t=Path(temp)
    for arm in ('tighttail','widetail'):
        sp.run(['c++','-std=c++20','-O2','-pthread','-Ibitcoin/src/leveldb/include',
                root/'src/tail_test.cc',arm+'/libleveldb.a','build/src/libcrc32c.a',
                '-Wl,--wrap=posix_madvise','-o',t/arm],check=True)
        with (root/f'results/tests/{arm}-tail.log').open('w') as log:
            sp.run([t/arm,t/'db',arm],stdout=log,check=True,timeout=60)
        print(arm,'three sizes passed')
