"""Separate labels and output directory. Timings never enter the native comparison."""
import fcntl, os, sys, subprocess
from types import SimpleNamespace
from pathlib import Path
import measure, run_replay as replay
project=Path(__file__).resolve().parents[1]
measure.labels+='batch_opens eligible_B suffix_calls suffix_B hint_calls hint_aligned_B hint_B hint_errors groups grouped_keys'.split()
data=Path('data/steady').resolve()
dest=project/'results/diagnostic'
dest.mkdir(exist_ok=True)
reader=Path('stock/bin/bitcoind')
pending=[]
with (data/'experiment.lock').open('a') as lock:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    assert not list((data/'pending').iterdir())
    for tag in ('exact','bulk'):
        if tag=='exact':os.environ['RA_EXACT_ONLY']='1'
        else:os.environ.pop('RA_EXACT_ONLY',None)
        args=SimpleNamespace(data=data,dest=dest,meter=Path('pages-meter/bitcoind-meter'),upstream=reader,
                             blocks=288,tag=tag,ballast=0,defer=True)
        run=replay.replay(args,'meter','default','cold',1)
        pending.append(dest/run['id'])
        assert not run['after']['hint_errors']
        print(tag, {k:run['delta'][k] for k in measure.labels},flush=True)
subprocess.run([sys.executable,project/'src/run_batchcheck.py',data,reader,*pending],check=True)
