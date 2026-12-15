"""Logical controls on the same 288 blocks. No instrumented clock enters native results."""
import fcntl, os, sys, subprocess
from types import SimpleNamespace
from pathlib import Path
project=Path(__file__).resolve().parents[1]
lab=project.parent
sys.path[:0]=[str(lab/d) for d in ('pages/src','fifo/src','src')]
import measure, run_replay as replay
from positional_counters import extra
from descriptors import count
measure.labels+=extra
replay.sample=count(replay.sample)
dest=project/'results/diagnostic'
dest.mkdir(exist_ok=True)
reader=Path('stock/bin/bitcoind')
data=Path('data/steady').resolve()
def run_pair(tags):
    pending=[]
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        assert not list((data/'pending').iterdir())
        for tag in tags:
            for name in ['LAB_NO_HINT','LAB_MAPPED','LAB_COPY']:os.environ.pop(name,None)
            if tag in ('pmaster','ppoint'):os.environ['LAB_MAPPED']='1'
            if tag=='pmaster':os.environ['LAB_NO_HINT']='1'
            if tag=='rcopy':os.environ['LAB_COPY']='1'
            args=SimpleNamespace(data=data,dest=dest,meter=Path('positional-meter/bitcoind-meter'),upstream=reader,
                                 blocks=288,tag=tag,ballast=0,defer=True)
            run=replay.replay(args,'meter','default','cold',1)
            pending.append(dest/run['id'])
            print(tag,{k:run['delta'][k] for k in measure.labels},flush=True)
    subprocess.run([sys.executable,lab/'pages/src/run_batchcheck.py',data,reader,*pending],check=True)
if __name__=='__main__':
    run_pair(['pmaster','rkeep'])
    run_pair(['rcopy','ppoint'])
