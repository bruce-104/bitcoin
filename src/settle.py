"""Make a second fixture with snapshot-load and index-recovery compactions drained."""
from pathlib import Path
import shutil,time,sys
from node import Node,BASE
from replay import copy
data=Path(sys.argv[1]).resolve()
dest=data/'steady'
dest.mkdir(exist_ok=True)
base=dest/'base'
assert (data/'load.json').exists() and not (data/'base/bitcoind.pid').exists()
if not base.exists():
    for name in ('blocks','blocks-36.json','blocks-288.json','load.json'):
        (dest/name).symlink_to(Path('..')/name)
    shutil.copytree(data/'base',base,copy_function=copy,ignore=shutil.ignore_patterns('debug.log','*.pid','.cookie','.lock','LOCK'))
assert not (dest/'fixture.json').exists()
with Node(base,sys.argv[2]) as n:
    assert n.info['bestblockhash']==BASE
    print('ready',n.ready-n.start,flush=True)
    last=None
    since=time.monotonic()
    while time.monotonic()-since<6:
        snap=sorted((f.name,f.stat().st_size) for f in (base/'chainstate_snapshot').glob('*.ldb') if f.exists())
        if snap!=last:
            print(len(snap),sum(v for _,v in snap),flush=True)
            last=snap
            since=time.monotonic()
        time.sleep(.5)
    print(n.rpc('getchainstates'),flush=True)
print('closed',flush=True)
