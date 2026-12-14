"""Mainnet comparisons using the unchanged replay and read-only workloads."""
from pathlib import Path
from types import SimpleNamespace
import argparse,fcntl,gzip,json,mmap,os,struct,subprocess,sys,tempfile
import replay,measure,readonly
project=Path(__file__).resolve().parents[1]
results=project/'results'
data=Path('data/steady').resolve()

def run(cfg):
    parent=results/('replays' if cfg.mode=='replay' else 'scans')
    parent.mkdir(exist_ok=True,parents=True)
    pending=[]
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        queries=readonly.workload(data) if cfg.mode=='lookup' else None
        for arm in cfg.arms:
            exe=Path(arm)/'bin/bitcoind'
            assert exe.is_file()
            if cfg.mode!='replay':
                args=SimpleNamespace(dest=parent,tag=cfg.tag,mode=cfg.mode,condition=cfg.condition)
                readonly.run(args,data,arm,queries)
                continue
            args=SimpleNamespace(data=data,dest=parent,native=exe,upstream=Path('stock/bin/bitcoind'),
                blocks=cfg.blocks,tag=cfg.tag,ballast=cfg.ballast,defer=True)
            with tempfile.TemporaryDirectory(dir='tmp') as tmp:
                original=replay.sample
                boundaries=[]
                def recording(node,meters):
                    nonlocal original
                    snap=original(node,meters)
                    names=('calls','errors','overflow','advice_errors')
                    vals=dict(zip(names,struct.unpack_from('=4Q',buf)))
                    snap.update(vals)
                    if not boundaries:
                        boundaries.append(vals['calls'])
                        get=node.con.getresponse
                        def response(*a,**kw):
                            v=get(*a,**kw)
                            boundaries.append(struct.unpack_from('=Q',buf)[0])
                            return v
                        node.con.getresponse=response
                    return snap
                tracing=arm=='pointtrace'
                if tracing:
                    trace=Path(tmp,'buffer').resolve()
                    with trace.open('w+b') as f:
                        f.truncate(32+16*1000000)
                        buf=mmap.mmap(f.fileno(),0)
                    os.environ['POINT_TRACE']=str(trace)
                    replay.sample=recording
                try:
                    d=replay.replay(args,arm,cfg.dbcache,cfg.condition,1)
                    out=parent/d['id']
                    pending.append(out)
                    if tracing:
                        end=d['after']['calls']
                        boundaries=boundaries[:cfg.blocks+1]
                        assert len(boundaries)==cfg.blocks+1 and end==boundaries[-1]
                        assert all(d['after'][k]==0 for k in ('errors','overflow','advice_errors'))
                        replay.save(out/'boundaries.json',boundaries)
                        with gzip.open(out/'trace.bin.gz','wb',compresslevel=4) as file:
                            file.write(buf[32+16*boundaries[0]:32+16*end])
                        print('TIMED POINTS',d['delta']['calls'],flush=True)
                finally:
                    if tracing:
                        buf.close()
                        replay.sample=original
                        os.environ.pop('POINT_TRACE',None)
    if pending:
        subprocess.run([sys.executable,'lab/src/batchcheck.py',data,'stock/bin/bitcoind',*pending],check=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    p=argparse.ArgumentParser()
    p.add_argument('tag')
    p.add_argument('mode',choices=['replay','lookup','scan'])
    p.add_argument('arms',nargs='+')
    p.add_argument('--blocks',type=int,choices=[36,288],default=288)
    p.add_argument('--condition',choices=['warm','cold'],default='cold')
    p.add_argument('--dbcache',default='default')
    p.add_argument('--ballast',type=int,default=0)
    p.add_argument('--workers',type=int,choices=[0,1,2,3,4,8,16],default=None,
                   help='Diagnostic control only. Defaults to the upstream worker count.')
    a=p.parse_args()
    if a.workers is not None:
        assert a.mode=='replay'
        original_node=replay.Node
        def node_with_workers(*args):
            return original_node(*args, extra=(f'-prevoutfetchthreads={a.workers}',))
        replay.Node=node_with_workers
    assert len(a.arms)==len(set(a.arms))
    run(a)
