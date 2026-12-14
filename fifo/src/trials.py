"""Reuse the verified replay/scan protocols. Isolate every new output by tag."""
import argparse,importlib.util,sys
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
project=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(project.parent/"pipeline/src"))
spec=importlib.util.spec_from_file_location('runner',project.parent/'pointcost/src/trials.py')
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
old.results=project/'results'
p=argparse.ArgumentParser()
p.add_argument('tag')
p.add_argument('mode',choices=['replay','lookup','scan'])
p.add_argument('arms',nargs='+')
p.add_argument('--blocks',type=int,choices=[36,288],default=288)
p.add_argument('--condition',choices=['warm','cold'],default='cold')
p.add_argument('--dbcache',default='default')
p.add_argument('--ballast',type=int,default=0)
p.add_argument('--workers',type=int,choices=[0,1,2,3,4,8,16],default=None)
p.add_argument("--threads",action="store_true")
p.add_argument("--scan-after",choices=["yes","no"],default="no")
p.add_argument("--checkpoints",choices=["yes","no"],default="no")
a=p.parse_args()
if a.threads:
    assert a.mode=="replay"
    from tasks import enrich
    old.replay.sample=enrich(old.replay.sample)
if a.workers is not None:
    assert a.mode=='replay'
    original_node=old.replay.Node
    def node_with_workers(*args):
        return original_node(*args,extra=(f'-prevoutfetchthreads={a.workers}',))
    old.replay.Node=node_with_workers
assert len(a.arms)==len(set(a.arms))
if a.scan_after=="yes":
    assert a.mode=="replay" and a.blocks==288 and not a.ballast
    import transition
    transition.install(old.replay,old.data)
if a.checkpoints=="yes":
    assert a.mode=="replay" and a.blocks==288 and a.scan_after=="no"
    import checkpoints
    checkpoints.install(old.replay)
old.run(a)
