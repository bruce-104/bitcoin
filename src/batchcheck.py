"""Hash a batch of stopped replay directories concurrently, outside all measurements."""
import concurrent.futures,fcntl,json,os,sys,shutil,time
from pathlib import Path
from node import Node
from replay import save
from measure import sample,diff

def verify(out):
    state=out/'state.json'
    p=json.loads(state.read_text())
    root=data/'pending'/p['id']
    assert out.name==p['id'] and root.is_relative_to(data/'pending') and root.is_dir()
    t=time.monotonic()
    with Node(root,exe,p['dbcache']) as verifier:
        assert verifier.info['bestblockhash']==p['tip']['bestblockhash']
        p['restart_s']=verifier.ready-verifier.start
        before=sample(verifier,None)
        u=time.monotonic()
        p['utxo']=verifier.rpc('gettxoutsetinfo','hash_serialized_3')
        p['hash_s']=time.monotonic()-u
        p['hash_delta']=diff(before,sample(verifier,None))
        assert p['utxo']['bestblock']==p['tip']['bestblockhash'] and p['utxo']['height']==965000+p['blocks']
        print('HASH',p['id'],p['hash_s'],p['utxo'],flush=True)
    p['check_total_s']=time.monotonic()-t
    p['verification']='concurrent stock readers, outside timed intervals'
    save(out/'check.json',p)
    return p

if __name__=='__main__':
    data=Path(sys.argv[1]).resolve()
    exe=Path(sys.argv[2]).resolve()
    todo=[Path(t).resolve() for t in sys.argv[3:] if (Path(t)/'state.json').exists()]
    assert todo and len(set(todo))==len(todo)
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            results=list(pool.map(verify,todo))
        for p in results:
            ref=data/f"result-{p['blocks']}.json"
            check={k:p['utxo'][k] for k in ('height','bestblock','txouts','hash_serialized_3','total_amount')}
            if ref.exists():assert json.loads(ref.read_text())==check
            else:save(ref,check)
        for p,out in zip(results,todo):
            (out/'check.json').replace(out/'result.json')
            (out/'state.json').unlink()
            # Only the private clone produced by --defer. Base and results remain.
            shutil.rmtree(data/'pending'/p['id'])
