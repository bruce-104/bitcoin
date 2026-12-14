"""Exercise both archives while the source is on either pipeline branch."""
import subprocess as sp,tempfile,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(dir='tmp') as temp:
    t=Path(temp)
    for cap in (4,12):
        arm=f'pipeline{cap}'
        symbols=sp.check_output(['nm','-C',arm+'/bin/bitcoind'],text=True)
        assert symbols.count('leveldb::PointWindow::active_')==1
        sp.run(['c++','-std=c++20','-O2','-pthread','-Ibitcoin/src/leveldb/include',
                root/'src/window_test.cc',arm+'/libleveldb.a','build/src/libcrc32c.a',
                '-Wl,--wrap=posix_madvise','-o',t/arm],check=True)
        with (root/f'results/tests/{arm}-window.log').open('w') as log:
            for index in range(5):
                sp.run([t/arm,t/str(index),str(cap)],stdout=log,check=True,timeout=30)
        print(arm,'five passes')
