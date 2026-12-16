"""Validate private mainnet clones serially and rehash all endpoints separately."""
import argparse, fcntl, json, os, subprocess, sys
from pathlib import Path
from types import SimpleNamespace
import run_replay as replay
if not __debug__:raise RuntimeError("Assertions required")
project=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(project.parent/d) for d in ('pipeline/src','fifo/src')]
import tasks
p=argparse.ArgumentParser()
p.add_argument('tag')
p.add_argument('arms',nargs='+',choices=['vmaster','vpoint','vorder','vgroup'])
p.add_argument('--blocks',type=int,choices=(36,144,288),default=288)
p.add_argument('--condition',choices=('warm','cold'),default='cold')
p.add_argument('--workers',type=int,choices=(2,4,8),default=None)
p.add_argument('--par',type=int,choices=(3,4),default=3)
a=p.parse_args()
# Add the Ordered 12 control in both pressure orders, before the first pressure run.
if a.blocks==36 and a.tag in ('five','six') and 'vorder' not in a.arms:
    a.arms.insert(2 if a.tag=='five' else 1,'vorder')
assert len(set(a.arms))==len(a.arms)
folder='pages' if a.blocks==144 else 'steady'
data=Path('data',folder).resolve()
dest=project/'results/replays'
dest.mkdir(exist_ok=True)
db='64' if a.blocks==36 else 'default'
reader=Path('stock/bin/bitcoind')
assert json.loads((data/f'result-{a.blocks}.json').read_text())==json.loads((project.parent/f"results/result-{36 if a.blocks==36 else 288}.json").read_text())
assert json.loads((data/f'blocks-{a.blocks}.json').read_text())==json.loads((project.parent/'results/blocks-288.json').read_text())[144 if a.blocks==144 else 0:288 if a.blocks==144 else a.blocks]
from descriptors import count
replay.sample=count(tasks.enrich(replay.sample))
Node=replay.Node
replay.Node=lambda *args:Node(*args,par=a.par,extra=(f'-prevoutfetchthreads={a.workers}',) if a.workers else ())
pending=[]
with (data/'experiment.lock').open('a') as lock:
    fcntl.flock(lock,fcntl.LOCK_EX | fcntl.LOCK_NB)
    assert not list((data/'pending').iterdir())
    for arm in a.arms:
        args=SimpleNamespace(data=data,dest=dest,native=Path(arm)/'bin/bitcoind',upstream=reader,
            blocks=a.blocks,tag=a.tag,ballast=8192 if a.blocks==36 else 0,defer=True)
        d=replay.replay(args,arm,db,a.condition,1)
        pending.append(dest/d['id'])
        print('CPU',d['id'],d['delta']['cpu_s'],'requests',d['delta']['device_reads'],flush=True)
subprocess.run([sys.executable,project.parent/'pages/src/run_batchcheck.py',data,reader,*pending],check=True)
