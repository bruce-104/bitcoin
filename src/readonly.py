"""Separate read-only RPC workloads on closed snapshot clones. Run from lab's parent."""
import argparse, datetime, fcntl, hashlib, json, os, random, shutil, sys, tempfile, time
from pathlib import Path
from measure import cache, diff, events, sample, smaps
from node import BASE, UTXO, Node, cmd
from replay import copy, save, sha, compress, account

def workload(data):
    # Real prevouts consumed after the checkpoint, excluding spends of new outputs.
    sys.path.insert(0, str(Path('bitcoin/test/functional').resolve()))
    from test_framework.messages import CBlock, from_binary
    created=set()
    points=[]
    for meta in json.loads((data/'blocks-36.json').read_text()):
        raw=(data/'blocks'/f"{meta['height']}.blk").read_bytes()
        assert hashlib.sha256(raw).hexdigest()==meta['sha256']
        block=from_binary(CBlock,raw)
        for tx in block.vtx:
            created.add(tx.txid_int)
            for txin in tx.vin:
                op=txin.prevout
                if op.hash and op.hash not in created:
                    points.append((f'{op.hash:064x}',op.n))
        if len(points)>=32768: break
    points=random.Random(965000).sample(points,16384)
    assert len(set(points))==16384
    return [cmd('gettxout',txid,n,False,i=i) for i,(txid,n) in enumerate(points)]

def run(opt,data,arm,queries):
    base=data/'base'
    out=opt.dest/f'{opt.tag}-{opt.mode}-{opt.condition}-{arm}'
    out.mkdir(parents=True)
    isprobe=arm in {'random','meter','sequential'}
    exe=Path('instruments/bitcoind-meter') if isprobe else Path(arm)/'bin/bitcoind'
    p={'id':out.name,'mode':opt.mode,'condition':opt.condition,'arm':arm,'exe':str(exe),
       'binary_sha256':sha(exe),'fixture_sha256':sha(data/'fixture.json'),'utc':str(datetime.datetime.now(datetime.UTC))}
    print('STAGE',p['id'],p['utc'],flush=True)
    assert (data/'load.json').exists() and not (base/'bitcoind.pid').exists()
    with tempfile.TemporaryDirectory(dir=data,prefix='readonly-') as temp:
        root=Path(temp)/'node'
        shutil.copytree(base,root,copy_function=copy,ignore=shutil.ignore_patterns('debug.log','*.pid','.cookie','.lock','LOCK'))
        fixture=json.loads((data/'fixture.json').read_text())
        for k,v in fixture.items():
            if Path(k).suffix in {'.ldb','.sst'}:
                assert (root/k).samefile(base/k) and (root/k).stat().st_size==v['bytes']
            else:assert sha(root/k)==v['sha256']
        folder=root/'chainstate_snapshot'
        paths=sorted(f for f in folder.iterdir() if f.suffix in {'.ldb','.sst'})
        names={str(f):f.stat().st_size for f in paths}
        env=dict(os.environ)
        meters=None
        if isprobe:
            listing=Path(temp)/'tables'
            listing.write_text(''.join(f'{f}\n' for f in paths))
            meters=out.resolve()/'counters'
            trace=out.resolve()/'maps.tsv'
            env.update(RA_DB=str(folder),RA_MODE=arm,RA_COUNTERS=str(meters),RA_EVENTS=str(trace),RA_FILES=str(listing))
        p['prelaunch']=cache(paths,opt.condition)
        assert abs(p['prelaunch']['fraction']-int(opt.condition=='warm'))<.0001
        with Node(root,exe,64,env) as node:
            assert node.info['bestblockhash']==BASE
            p['args']=node.args
            p['startup_s']=node.ready-node.start
            p['pre']=cache(paths)
            p['before']=sample(node,meters)
            print('BEGIN',p['id'],p['pre']['fraction'],flush=True)
            t=time.monotonic()
            if queries:
                batches=[]
                replies=[]
                for i in range(0,len(queries),128):
                    start=time.monotonic()
                    replies.extend(node.request(queries[i:i+128]))
                    batches.append(time.monotonic()-start)
            else:
                p['utxo']=node.rpc('gettxoutsetinfo','hash_serialized_3')
            p['wall_s']=time.monotonic()-t
            p['after']=sample(node,meters)
            p['delta']=diff(p['before'],p['after'])
            if queries:
                replies.sort(key=lambda r:r['id'])
                assert [r['id'] for r in replies]==list(range(len(queries)))
                assert all(not r.get('error') and r['result']['bestblock']==BASE for r in replies)
                def digest(obj):
                    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
                p.update(batches_s=batches,ops=len(replies),query_sha256=digest(queries),answer_sha256=digest(replies))
            else:
                u=p['utxo']
                assert u['bestblock']==BASE and u['height']==965000 and u['txouts']==165734792 and u['hash_serialized_3']==UTXO
            p['post']=cache(paths)
            p['flags'],_=smaps(node,names)
            assert node.rpc('getbestblockhash')==BASE
            t=time.monotonic()
        p['stop_s']=time.monotonic()-t
        compress(root/'debug.log',out/'debug.log.gz')
        p['work_all']=account((root/'debug.log').read_text())
        if isprobe:
            p['events']=events(trace,names,arm)
            assert p['events']['unique_targets'] and not p['after']['errors']
            compress(trace,out/'maps.tsv.gz')
            trace.unlink()
        save(out/'result.json',p)
        print('END',p['id'],p['wall_s'],p['delta']['cpu_s'],p['delta']['read_bytes'],flush=True)
        return p.get('answer_sha256',UTXO)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--tag',required=True)
    a.add_argument('--mode',choices=['lookup','scan'],required=True)
    a.add_argument('--condition',choices=['cold','warm'],default='cold')
    a.add_argument('--data',type=Path,default=Path('data/steady'))
    a.add_argument('--dest',type=Path,default=Path('lab/results/readonly'))
    a.add_argument('--variants',nargs='+',default=['stock','prefetch'])
    opt=a.parse_args()
    data=opt.data.resolve()
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        q=workload(data) if opt.mode=='lookup' else None
        hashes=[run(opt,data,arm,q) for arm in opt.variants]
        assert len(set(hashes))==1
