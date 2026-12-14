"""Exercise all three archives while on any window branch."""
import subprocess as sp,tempfile,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(dir='tmp') as temp:
    t=Path(temp)
    for arm,cap in [('pipeline4',4),('pipeline12',12),('pipeline12defer',12)]:
        symbols=sp.check_output(['nm','-C',arm+'/bin/bitcoind'],text=True)
        assert symbols.count('leveldb::PointWindow::active_')==1
        sp.run(['c++','-std=c++20','-O2','-pthread','-Ibitcoin/src/leveldb/include',
                root/'src/window_test.cc',arm+'/libleveldb.a','build/src/libcrc32c.a',
                '-Wl,--wrap=posix_madvise','-o',t/arm],check=True)
        with (root/f'results/tests/{arm}-window.log').open('w') as log:
            for index in range(5):
                sp.run([t/arm,t/str(index),str(cap)],stdout=log,check=True,timeout=30)
        print(arm,'five passes')
    sp.run(['c++','-std=c++20','-O2','-pthread','-Ibitcoin/src/leveldb/include',
            root.parent/'pointcost/src/test.cc','pipeline12defer/libleveldb.a','build/src/libcrc32c.a',
            '-Wl,--wrap=posix_madvise','-o',t/'threshold'],check=True)
    with (root/'results/tests/pipeline12defer-threshold.log').open('w') as log:
        for i in range(5):
            sp.run([t/'threshold',t/f'case{i}','defer'],stdout=log,check=True,timeout=30)
