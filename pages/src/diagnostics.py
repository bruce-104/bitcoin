"""Separate labels and output directory. Timings never enter the native comparison."""
import fcntl, os, sys, subprocess
from types import SimpleNamespace
from pathlib import Path
import measure, run_replay as replay
project=Path(__file__).resolve().parents[1]
measure.labels+='batch_opens eligible_B suffix_calls suffix_B hint_calls hint_aligned_B hint_B hint_errors groups grouped_keys'.split()
dest=project/'results/diagnostic'
dest.mkdir(exist_ok=True)
reader=Path('stock/bin/bitcoind')
for n,folder,tags in [(288,'steady',('exact','bulk')),(144,'pages',('later',))]:
    if len(sys.argv)>1 and int(sys.argv[1])!=n:continue
    data=Path('data',folder).resolve()
    pending=[]
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        assert not list((data/'pending').iterdir())
        for tag in tags:
            if tag=='exact':os.environ['RA_EXACT_ONLY']='1'
            else:os.environ.pop('RA_EXACT_ONLY',None)
            args=SimpleNamespace(data=data,dest=dest,meter=Path('pages-meter/bitcoind-meter'),upstream=reader,
                                 blocks=n,tag=tag,ballast=0,defer=True)
            run=replay.replay(args,'meter','default','cold',1)
            pending.append(dest/run['id'])
            assert not run['after']['hint_errors']
            print(tag, 'startup', {k:run['before'][k] for k in ['existing','batch_opens','hint_calls']}, 'timed', {k:run['delta'][k] for k in measure.labels},flush=True)
    subprocess.run([sys.executable,project/'src/run_batchcheck.py',data,reader,*pending],check=True)
