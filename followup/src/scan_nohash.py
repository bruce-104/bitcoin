"""Independent fresh clones for Core's full iterator and statistics path, hashing disabled."""
import argparse,datetime,fcntl,json,shutil,tempfile,time
from pathlib import Path
from node import Node,BASE
from replay import copy,compress,save,sha,account
from measure import sample,cache,diff
from trial import data,results

def run(tag,arm,condition):
    base=data/'base'
    dest=results/'scans'/f'{tag}-none-{condition}-{arm}'
    dest.mkdir(parents=True)
    exe=Path(arm)/'bin/bitcoind'
    assert (data/'load.json').exists() and not (base/'bitcoind.pid').exists()
    p=dict(id=dest.name,mode='none',condition=condition,arm=arm,exe=str(exe),
           binary_sha256=sha(exe),fixture_sha256=sha(data/'fixture.json'),
           utc=str(datetime.datetime.now(datetime.UTC)))
    print('STAGE',p['id'],p['utc'],flush=True)
    with tempfile.TemporaryDirectory(dir=data,prefix='plain-') as tmp:
        nodepath=Path(tmp)/'node'
        shutil.copytree(base,nodepath,copy_function=copy,ignore=shutil.ignore_patterns('debug.log','*.pid','.cookie','.lock','LOCK'))
        for k,v in json.loads((data/'fixture.json').read_text()).items():
            if Path(k).suffix in {'.ldb','.sst'}:assert (nodepath/k).samefile(base/k) and (nodepath/k).stat().st_size==v['bytes']
            else:assert sha(nodepath/k)==v['sha256']
        paths=sorted(f for f in (nodepath/'chainstate_snapshot').iterdir() if f.suffix in {'.ldb','.sst'})
        p['prelaunch']=cache(paths,condition)
        assert abs(p['prelaunch']['fraction']-int(condition=='warm'))<.0001
        with Node(nodepath,exe,64) as node:
            p['args']=node.args
            p['startup_s']=node.ready-node.start
            assert node.info['bestblockhash']==BASE
            assert 'coinstatsindex' not in node.rpc('getindexinfo')
            p['pre']=cache(paths)
            p['before']=sample(node,None)
            t=time.monotonic()
            u=p['utxo']=node.rpc('gettxoutsetinfo','none',None,False)
            p['wall_s']=time.monotonic()-t
            p['after']=sample(node,None)
            p['delta']=diff(p['before'],p['after'])
            assert u['bestblock']==BASE and u['height']==965000
            assert u['txouts']==165734792 and u['transactions']==114686949 and u['bogosize']==12980812534
            assert u['total_amount']==20077898.00887204 and 'hash_serialized_3' not in u
            p['post']=cache(paths)
            assert node.rpc('getbestblockhash')==BASE
            t=time.monotonic()
        p['stop_s']=time.monotonic()-t
        compress(nodepath/'debug.log',dest/'debug.log.gz')
        p['work_all']=account((nodepath/'debug.log').read_text())
        save(dest/'result.json',p)
        print('END',p['id'],p['wall_s'],p['delta']['cpu_s'],p['delta']['read_bytes'],flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('tag')
    a.add_argument('arms',nargs='+')
    a.add_argument('--condition',choices=['cold','warm'],default='cold')
    opt=a.parse_args()
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for arm in opt.arms: run(opt.tag,arm,opt.condition)
