"""Counter controls only. No instrumented timing is pooled with native trials."""
import fcntl, os, sys, subprocess
from types import SimpleNamespace
from pathlib import Path
project=Path(__file__).resolve().parents[1]
lab=project.parent
sys.path[:0]=[str(lab/d) for d in ('pages/src','fifo/src','src')]
import measure, run_replay as replay, transition
measure.labels+='scan_hints scan_B initial_hints initial_B hint_calls hint_aligned_B hint_B hint_errors'.split()
dest=project/'results/diagnostic'
dest.mkdir(exist_ok=True)
reader=Path('stock/bin/bitcoind')
data=Path('data/pages').resolve()
pending=[]
transition.install(replay,data)
# The native scan hook normally samples procfs only. Read the same shared
# counters at its two boundaries, as well as at the validation boundaries.
def sample(node,source):return measure.sample(node,source if source else counters)
replay.sample=sample
with (data/'experiment.lock').open('a') as lock:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    assert not list((data/'pending').iterdir())
    for tag in ['ppoint','sroll','slead','sgrow']:
        for name in ['LAB_NO_SCAN','LAB_NO_INITIAL','LAB_GROW']:os.environ.pop(name,None)
        if tag=='ppoint':os.environ['LAB_NO_SCAN']='1'
        if tag=='sroll':os.environ['LAB_NO_INITIAL']='1'
        if tag=='sgrow':os.environ['LAB_GROW']='1'
        args=SimpleNamespace(data=data,dest=dest,meter=Path('scans-meter/bitcoind-meter'),upstream=reader,
                             blocks=144,tag=tag,ballast=0,defer=True)
        counters=dest/f'{tag}-144-default-cold-01-meter/counters'
        ranges=counters.with_name('ranges.tsv')
        os.environ['LAB_RANGES']=str(ranges)
        run=replay.replay(args,'meter','default','cold',1)
        if ranges.exists():
            replay.compress(ranges,ranges.with_suffix('.tsv.gz'))
            ranges.unlink()
        pending.append(dest/run['id'])
        for stage in [run,run['transition']]:
            assert not stage['after']['hint_errors']
            print(tag,{k:stage['delta'][k] for k in measure.labels},flush=True)
subprocess.run([sys.executable,lab/'pages/src/run_batchcheck.py',data,reader,*pending],check=True)
