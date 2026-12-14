"""Read-only offset replay. The existing base directory is never opened as a DB."""
from types import SimpleNamespace
from pathlib import Path
import datetime,sys,fcntl,gzip,json,subprocess as sp,tempfile,time
from measure import cache,diff,sample
from replay import save,sha
root=Path(__file__).resolve().parents[1]
results=root/'results'
source=results/'replays/capture-288-default-cold-01-pointtrace'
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
policies=[('exact',0,0,1),('lead',0,0,128),('adjacent',1,0,128),('local',1,64,128),('window',16,8,128),('future',72,4,128)]
extra=sys.argv[1:]==['--depth']
assert extra or not sys.argv[1:]
checksums=set()
if extra:
    policies=[('eight',0,0,8),('sixteen',0,0,16),('again',0,0,128),('ordered',1,0,128)]
    checksums.add(json.loads((results/'offsets/1-exact.json').read_text())['checksum'])
with (data/'experiment.lock').open('a') as lock,tempfile.TemporaryDirectory(dir='tmp') as tmp:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    binary=Path(tmp)/'offsets'
    sp.run(['c++','-O3','-Wall','-Wextra','-std=c++20',*(['-DORDER_STUDY'] if extra else []),root/'src/offsets.cc','-o',binary],check=True)
    for trial,order in enumerate((policies,policies[::-1]),1):
        for policy,blocks,gap,lead in order:
            path=results/'offsets'/f'{trial}-{policy}.json'
            path.parent.mkdir(exist_ok=True)
            if path.is_file():
                checksums.add(json.loads(path.read_text())['checksum'])
                continue
            d=dict(arm=policy,round=trial,batch=blocks,gap=gap,lead=lead,utc=str(datetime.datetime.now(datetime.UTC)),
                   trace=sha(source/'trace.bin.gz'),binary=sha(binary),fixture=sha(data/'fixture.json'))
            print('STAGE',trial,policy,d['utc'],flush=True)
            d['pre']=cache(files,'cold')
            assert d['pre']['fraction']<.0001
            with sp.Popen([binary,str(blocks),str(gap),str(lead)],stdin=sp.PIPE,stdout=sp.PIPE) as p:
                p.stdin.write(payload)
                p.stdin.flush()
                ready=p.stdout.readline().split()
                assert ready==[b'READY',b'721013'],ready
                d['used']=int(ready[1])
                obj=SimpleNamespace(p=p)
                d['before']=sample(obj,None)
                t=time.monotonic()
                p.stdin.write(b'g')
                p.stdin.flush()
                line=p.stdout.readline().decode().split()
                d['wall_s']=time.monotonic()-t
                d['after']=sample(obj,None)
                assert line[0]=='DONE',line
                p.stdin.write(b'q')
                p.stdin.flush()
                assert p.wait(timeout=30)==0
            d['checksum'],d['tail_checksum'],d['calls'],d['submitted_pages']=map(int,line[1:5])
            d['tail_s'],d['demand_s']=map(float,line[5:])
            d['post']=cache(files)
            x=d['delta']=diff(d['before'],d['after'])
            checksums.add(d['checksum'])
            assert len(checksums)==1 and x['cg_oom_kill']==0
            save(path,d)
            print('END',trial,policy,round(d['wall_s'],3),x['cpu_s'],x['read_bytes'],x['device_reads'],flush=True)
