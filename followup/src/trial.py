"""Follow-up. Original fixture and timers. Same-executable count/skip controls."""
import argparse,fcntl,json,os,struct,subprocess,sys,tempfile,time
from pathlib import Path
from types import SimpleNamespace
import measure, readonly, replay
root=Path(__file__).resolve().parents[1]
results=root/'results'
data=Path('data/steady').resolve()
counter_names='proposed advice_bytes issued advice_errors sampled_ns samples'.split()

def run(opt):
    dest=results/('replays' if opt.mode=='replay' else 'scans')
    dest.mkdir(exist_ok=True,parents=True)
    hashes=[]
    paths=[]
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        queries=readonly.workload(data) if opt.mode=='lookup' else None
        for arm in opt.arms:
            exe=Path(arm)/'bin/bitcoind'
            assert exe.is_file(),exe
            env=dict(os.environ)
            with tempfile.TemporaryDirectory(dir='tmp') as tmp:
                namespaced=arm in {'hint','skip','guardcount'}
                if namespaced:
                    trace=(Path(tmp)/'stats.bin').resolve()
                    trace.write_bytes(bytes(4096))
                    os.environ.update(F2_TRACE=str(trace),F2_MODE='off' if arm=='skip' else 'on')
                    def with_count(node,counters):
                        values=measure.sample(node,counters)
                        fields=counter_names+(['probes','probe_errors','evicted'] if arm=='guardcount' else [])
                        values.update(zip(fields,struct.unpack_from(f'={len(fields)}Q',trace.read_bytes())))
                        return values
                    readonly.sample=replay.sample=with_count
                try:
                    if opt.mode=='replay':
                        args=SimpleNamespace(data=data,dest=dest,native=exe,upstream=Path('stock/bin/bitcoind'),
                            blocks=opt.blocks,tag=opt.tag,ballast=opt.ballast,defer=True)
                        d=replay.replay(args,arm,opt.dbcache,opt.condition,opt.round)
                        paths.append(dest/d['id'])
                    else:
                        args=SimpleNamespace(mode=opt.mode,dest=dest,tag=opt.tag,condition=opt.condition)
                        hashes.append(readonly.run(args,data,arm,queries))
                        d=json.loads((dest/f'{opt.tag}-{opt.mode}-{opt.condition}-{arm}'/'result.json').read_text())
                    if namespaced:
                        print('COUNT',arm,'startup',d['before']['proposed'],'in timer',
                              {k:d['delta'][k] for k in counter_names},flush=True)
                        assert d['after']['advice_errors']==0
                        if arm=='skip':assert d['after']['issued']==0
                        if arm=='guardcount':
                            print('RESIDENCY', {k:d['delta'][k] for k in ('probes','probe_errors','evicted')},flush=True)
                            assert not d['after']['probe_errors']
                finally:
                    for key in ('F2_MODE','F2_TRACE'):os.environ.pop(key,None)
                    readonly.sample=replay.sample=measure.sample
    if paths:
        subprocess.run([sys.executable,'lab/src/batchcheck.py',data,'stock/bin/bitcoind',*paths],check=True)
    else:assert len(set(hashes))==1

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Python assertions required')
    a=argparse.ArgumentParser()
    a.add_argument('tag')
    a.add_argument('mode',choices=['lookup','scan','replay'])
    a.add_argument('arms',nargs='+')
    a.add_argument('--dbcache',default='64')
    a.add_argument('--condition',choices=['cold','warm'],default='cold')
    a.add_argument('--round',type=int,default=1)
    a.add_argument('--ballast',type=int,default=0)
    a.add_argument('--blocks',type=int,choices=[36,288],default=36)
    opt=a.parse_args()
    assert len(opt.arms)==len(set(opt.arms))
    run(opt)
