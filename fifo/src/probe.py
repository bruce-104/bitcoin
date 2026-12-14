"""Run the independent LevelDB probes and focused overlay cases per saved build."""
import argparse,tempfile,subprocess as sp
from pathlib import Path
root=Path(__file__).resolve().parents[1]
logs=root/'results/tests'
p=argparse.ArgumentParser()
p.add_argument('names',nargs='+')
args=p.parse_args()
with tempfile.TemporaryDirectory(dir='tmp') as d:
    t=Path(d)
    for name in args.names:
        sp.run(['c++','-std=c++20','-O2','-pthread','-DLEVELDB_PLATFORM_POSIX=1',
                '-Ibitcoin/src/leveldb','-Ibitcoin/src/leveldb/include',root/'src/stage_test.cc',
                name+'/libleveldb.a','build/src/libcrc32c.a','-Wl,--wrap=posix_madvise','-o',t/name],check=True)
        with (logs/(name+'-probe.log')).open('w') as f:
            for i in range(5):
                sp.run([t/name,t/(name+str(i)),'serial' if name=='fifoserial' else name],stdout=f,check=True,timeout=90)
        with (logs/(name+'-overlay.log')).open('w') as f:
            sp.run([name+'/bin/test_bitcoin','--run_test=coinsviewoverlay_tests,coinsviewoverlay_tests_noworkers,dbwrapper_tests',
                    '--report_level=short','--color_output=no'],stdout=f,stderr=sp.STDOUT,check=True,timeout=90)
        print('passed',name,flush=True)
