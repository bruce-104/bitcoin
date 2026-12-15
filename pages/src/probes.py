"""Run correctness-only executables, never preload or wrap the timed node."""
from pathlib import Path
import subprocess as sp, tempfile
folder=Path(__file__).resolve().parents[1]
lab=folder.parent
out=folder/'results/tests'
assert sp.check_output(['git','-C','pages-core','rev-parse','HEAD'])==Path('pbulk/commit').read_bytes()
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    for name in ['pordered','pbulk']:
        # Only the private TableCache declaration differs between these headers.
        # Compile each probe against its precise declaration.
        headers=Path(tmp)/name
        (headers/'db').mkdir(parents=True)
        ref=Path(name,'commit').read_text().strip()
        (headers/'db/table_cache.h').write_bytes(sp.check_output(
            ['git','-C','pages-core','show',ref+':src/leveldb/db/table_cache.h']))
        for probe in ['open','stage']:
            source=(folder if probe=='open' else lab/'fifo')/f'src/{probe}_test.cc'
            exe=Path(tmp)/f'{name}-{probe}'
            flags=['-Wl,--wrap=posix_madvise'] if probe=='stage' else []
            sp.run(['c++','-std=c++20','-O2','-pthread','-DLEVELDB_PLATFORM_POSIX=1',
                  '-I'+str(headers),'-Ipages-core/src/leveldb','-Ipages-core/src/leveldb/include',source,
                  name+'/libleveldb.a','pages-build/src/libcrc32c.a',*flags,'-o',exe],check=True)
            with (out/f'{name}-{probe}.log').open('w') as f:
                for i in range(5):sp.run([exe,str(exe)+'-'+str(i),name],stdout=f,check=True,timeout=180)
        with (out/f'{name}-overlay.log').open('w') as f:
            sp.run([name+'/bin/test_bitcoin','--run_test=coinsviewoverlay_tests,coinsviewoverlay_tests_noworkers,dbwrapper_tests',
                 '--report_level=short','--color_output=no'],stdout=f,stderr=sp.STDOUT,check=True,timeout=180)
        print('passed',name,flush=True)
