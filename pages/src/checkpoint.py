"""Derive a cold restart checkpoint from the verified 965000 parent. No timed work."""
from pathlib import Path
import fcntl, hashlib, json, shutil, subprocess, sys
from node import BASE, Node
from replay import copy, save, sha, compress, account

if not __debug__: raise RuntimeError('Assertions required')
logs=Path(__file__).resolve().parents[1]/'results'
data=Path('data/steady').resolve()
here=Path('data/pages').resolve()
root=here/'base'
ref=Path('stock/bin/bitcoind')
chain=json.loads((data/'blocks-288.json').read_text())
assert chain==json.loads(Path('lab/results/blocks-288.json').read_text())
assert [b['height'] for b in chain]==list(range(965001,965289))
assert sha(data/'fixture.json')=='fd914dcfdb11e04d9339bd72348dcfcb9aea72b91faf235559e09d0917ba8816'
tip=chain[143]['block']
assert tip=='000000000000000000022fd18c49e4ac8b7719930bb94e119e273f78d821517e'
ignore=shutil.ignore_patterns('debug.log','*.pid','.cookie','.lock','LOCK')
with (data/'experiment.lock').open('a') as lock:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    here.mkdir()
    (here/'blocks').symlink_to('../steady/blocks')
    (here/'pending').mkdir()
    for n in (36,144):save(here/f'blocks-{n}.json',chain[144:144+n])
    shutil.copyfile('lab/results/result-288.json',here/'result-144.json')
    assert not (data/'base/bitcoind.pid').exists()
    shutil.copytree(data/'base',root,copy_function=copy,ignore=ignore)
    with Node(root,ref,'default') as node:
        assert node.info['blocks']==965000 and node.info['bestblockhash']==BASE
        for i,b in enumerate(chain[:144],1):
            raw=(data/'blocks'/f"{b['height']}.blk").read_bytes()
            assert hashlib.sha256(raw).hexdigest()==b['sha256']
            assert node.rpc('submitblock',raw.hex()) is None
            assert node.rpc('getbestblockhash')==b['block']
            if i%12==0:print('verified',b['height'],flush=True)
        assert node.rpc('getblockcount')==965144
    # Recover pending logs with the stock reader before freezing the checkpoint.
    with Node(root,ref,'default') as node:
        assert node.info['bestblockhash']==tip and node.info['blocks']==965144
        u=node.rpc('gettxoutsetinfo','hash_serialized_3')
        assert u['height']==965144 and u['bestblock']==tip
        print(u,flush=True)
    save(here/'load.json',dict(utxo=u,reader=sha(ref),parent=sha(data/'fixture.json'),
         tx=sum(b['transactions'] for b in chain[:144]),work=account((root/'debug.log').read_text())))
    compress(root/'debug.log',logs/'checkpoint.log.gz')
    subprocess.run([sys.executable,'lab/src/manifest.py',here],check=True)
    for f in ['load.json','fixture.json']:shutil.copyfile(here/f,logs/f)
    print('Closed checkpoint ready',flush=True)
