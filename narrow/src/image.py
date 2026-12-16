"""Prepare two disjoint cohorts using the prior 288-block trace. No database writes."""
import json,hashlib,struct,gzip,shutil,os,subprocess
from pathlib import Path
lab=Path('lab')
out=lab/'narrow/results'
tmp=Path('narrow')
data=Path('data/steady')
ref=lab/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
m=json.loads((lab/'results/steady-fixture.json').read_text())
files=sorted((int(Path(f).stem),f) for f,s in m.items() if f.startswith('chainstate_snapshot/') and f.endswith('.ldb') and s['bytes']>30000000)
ids=[files[(2*i+1)*len(files)//32] for i in range(16)]
masks={n:i%2 for i,(n,f) in enumerate(ids)}
stage=tmp/'tables'
stage.mkdir(exist_ok=True)
ledger=[]
for n,f in ids:
 src=data/'base'/f
 assert hashlib.sha256(src.read_bytes()).hexdigest()==m[f]['sha256']
 shutil.copyfile(src,stage/str(n))
 ledger.append(dict(id=n,cohort=masks[n],path=f,**m[f]))
(out/'selection.json').write_text(json.dumps(ledger,indent=1)+'\n')
b=json.loads((ref/'boundaries.json').read_text())
t=gzip.open(ref/'trace.bin.gz','rb').read()
assert (b[-1]-b[0])*16==len(t)
with (out/'calls.txt').open('w') as dest:
 for i,(n,off,length,_) in enumerate(struct.iter_unpack('<IIII',t)):
    if n in masks:print(masks[n],i,n,off,length,file=dest)
print('Blocks 36 and 288 stop at',b[36]-b[0],b[-1]-b[0])
assert b[36]-b[0]==110815
env=dict(os.environ,LD_LIBRARY_PATH=str((tmp/'usr/lib/x86_64-linux-gnu').resolve()),MKE2FS_CONFIG=str((tmp/'etc/mke2fs.conf').resolve()))
subprocess.run([tmp/'usr/sbin/mke2fs','-t','ext4','-q','-O','^has_journal','-b','4096','-d',stage,tmp/'tables.img','640M'],check=True,env=env)
