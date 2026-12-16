"""Compare read-through costs when mapped and positional readers share the file limit."""
import csv, subprocess as sp, tempfile, time, hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]
dest=root/'results'
arms=['vgroup','vfile','bcap']
with (dest/'builds.csv').open() as f:libs={r['arm']:r['archive'] for r in csv.DictReader(f)}
with tempfile.TemporaryDirectory(dir='tmp') as tmp:
    scratch=Path(tmp)
    for i in range(192):
        (scratch/str(i)).write_bytes(bytes([i])*8192)
    for arm in arms:
        library=Path(arm,'libleveldb.a')
        assert hashlib.sha256(library.read_bytes()).hexdigest()==libs[arm]
        sp.run(['g++','-std=c++20','-O2','-Wall','-Wextra','-fno-rtti','-pthread','-DLEVELDB_PLATFORM_POSIX=1',
                '-Ipages-core/src/leveldb','-Ipages-core/src/leveldb/include',root/'src/mixed.cc',library,
                'pages-build/src/libcrc32c.a','-Wl,--wrap=open,--wrap=posix_madvise,--wrap=posix_fadvise',
                '-o',scratch/arm],check=True)
    with (dest/'mixed.csv').open('x') as out:
        out.write('round,arm,limit,hint_fds,mapped_hints,ordinary_fds,held,reads,reopens,elapsed_s,user_s,kernel_s\n')
        for limit in [64,256,16384]:
            for trial in range(6):
                order=arms[trial%3:]+arms[:trial%3]
                if trial>=3:order.reverse()
                for arm in order:
                    budget={'vgroup':0,'vfile':min(128,limit//5),'bcap':min(64,limit//20)}[arm]
                    row=sp.check_output(['prlimit',f'--nofile={limit}:{limit}','--',scratch/arm,scratch,str(budget),str(limit)],text=True)
                    out.write(f'{trial+1},{arm},'+row)
                    out.flush()
            print('Verified six mixed-reader rounds at',limit,flush=True)
