"""Read-only offset replay. The existing base directory is never opened as a DB."""
from types import SimpleNamespace
from pathlib import Path
import datetime,sys,os,resource,fcntl,gzip,json,subprocess as sp,tempfile,time
from measure import cache,diff,sample
from replay import save,sha
root=Path(__file__).resolve().parents[1]
results=root/'results'
source=root.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
data=Path('data/steady')
assert __debug__ and sha(data/'fixture.json')==sha(root.parent/'results/steady-fixture.json')
files=[]
for name,x in sorted(json.loads((data/'fixture.json').read_text()).items()):
    if name.startswith('chainstate_snapshot/') and name.endswith('.ldb'):
        file=data/'base'/name
        assert file.stat().st_size==x['bytes']
        files.append(file)
bounds=json.loads((source/'boundaries.json').read_text())
head=f'{len(files)} {bounds[-1]-bounds[0]}\n'+''.join(f'{int(f.stem)} {f.stat().st_size} {f}\n' for f in files)
head+=' '.join(str(x-bounds[0]) for x in bounds)+'\n'
payload=head.encode()+gzip.open(source/'trace.bin.gz','rb').read()

with (data/'experiment.lock').open('a') as lock,tempfile.TemporaryDirectory(dir='tmp') as tmp:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    assert not list((data/'pending').iterdir())
    for arm in ['vgroup','vfile','bcap']:
        sp.run(['g++','-O2','-Wall','-Wextra','-std=c++20','-fno-rtti','-pthread','-Ipages-core/src/leveldb/include',
                root/'src/trace.cc',Path(arm)/'libleveldb.a','pages-build/src/libcrc32c.a','-o',Path(tmp)/arm],check=True)
    checks=set()
    out=results/'trace'
    out.mkdir(exist_ok=True)
    plan=[('vgroup',16384,0),('bcap',256,12),('bcap',640,32),('bcap',16384,64),('vfile',16384,330)]
    workers=4
    assert sys.argv[1:] in ([],['--repeat'])
    # Repeat the noisy first pair with two other orderings and their reversals.
    a=plan[2:]+plan[:2]
    b=plan[1:]+plan[:1]
    orders=(a,a[::-1],b,b[::-1]) if sys.argv[1:] else (plan,plan[::-1])
    for trial,order in enumerate(orders,3 if sys.argv[1:] else 1):
        for arm,limit,cap in order:
            path=out/f'{trial}-{cap}.json'
            assert not path.exists()
            exe=Path(tmp)/arm
            d=dict(limit=limit,cap=cap,arm=arm,workers=workers,trial=trial,utc=str(datetime.datetime.now(datetime.UTC)),binary=sha(exe),
                   library=sha(Path(arm)/'libleveldb.a'),trace=sha(source/'trace.bin.gz'),fixture=sha(data/'fixture.json'))
            d['pre']=cache(files,'cold')
            assert d['pre']['fraction']<.0001
            with sp.Popen(['prlimit',f'--nofile={limit}:{limit}','--',exe,str(workers)],stdin=sp.PIPE,stdout=sp.PIPE) as p:
                p.stdin.write(payload)
                p.stdin.flush()
                ready=p.stdout.readline().split()
                assert ready[:2]==[b'READY',b'721013'],ready
                d['tail']=int(ready[2])
                d['after_tail']=cache(files)
                d['fds']=len(list(Path('/proc',str(p.pid),'fd').iterdir()))
                assert resource.prlimit(p.pid,resource.RLIMIT_NOFILE)==(limit,limit)
                names=[os.readlink(f) for f in Path('/proc',str(p.pid),'fd').iterdir()]
                d['retained']=sorted(int(Path(name).stem) for name in names if name.endswith('.ldb'))
                assert len(d['retained'])==cap,d['retained']
                obj=SimpleNamespace(p=p)
                phases=['hot','nohint'] if trial%2 else ['nohint','hot']
                for phase in ['cold',*phases]:
                    before=sample(obj,None)
                    start=time.monotonic()
                    p.stdin.write(b'n' if phase=='nohint' else b'h')
                    p.stdin.flush()
                    line=p.stdout.readline().split()
                    elapsed=time.monotonic()-start
                    after=sample(obj,None)
                    assert line[0]==b'DONE',line
                    checks.add((d['tail'],int(line[1])))
                    assert len(checks)==1
                    x=diff(before,after)
                    d[phase]=dict(wall_s=elapsed,checksum=int(line[1]),before=before,after=after,delta=x)
                    print(trial,cap,arm,phase,round(elapsed,4),x['cpu_s'],x['system_s'],x['read_bytes'],x['device_reads'],flush=True)
                p.stdin.write(b'q')
                p.stdin.flush()
                assert p.wait(timeout=30)==0
            save(path,d)
