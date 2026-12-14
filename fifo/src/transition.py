"""After a timed replay, optionally measure a full scan on the SAME active node.

The save hook runs after replay.py has captured the complete timed record and
the source-table residency, before its shutdown clock starts. A separate stock
reader still verifies the stopped node. No new node or cache operation is
inserted between submission and this second measured phase.
"""
import datetime, gzip, json, time
import islands
from pathlib import Path

def install(replay,data):
    original_save=replay.save
    original_node=replay.Node
    active=None
    def capture(*args,**kwargs):
        nonlocal active
        active=original_node(*args,**kwargs)
        return active
    paths=sorted(f for f in (data/'base/chainstate_snapshot').iterdir() if f.suffix in {'.ldb','.sst'})
    def save(path,state):
        original_save(path,state)
        if (path.name!='state.json' or 'lasttip' not in state or 'stop_s' in state
            or 'transition' in state):
            return
        assert active and active.args==state['args'] and active.p.poll() is None
        log=active.root/'debug.log'
        mask,sizes=islands.capture(paths)
        start_pos=log.stat().st_size
        before=replay.sample(active,None)
        print('SCAN',state['id'],state['post'],flush=True)
        utc=str(datetime.datetime.now(datetime.UTC))
        t=time.monotonic()
        result=active.rpc('gettxoutsetinfo','hash_serialized_3')
        wall=time.monotonic()-t
        after=replay.sample(active,None)
        end_pos=log.stat().st_size
        ref=json.loads((data/f"result-{state['blocks']}.json").read_text())
        assert all(result[k]==v for k,v in ref.items())
        with log.open('rb') as f:
            f.seek(start_pos)
            work=replay.account(f.read(end_pos-start_pos).decode())
        delta=replay.diff(before,after)
        (path.parent/'pre-scan.bin.gz').write_bytes(gzip.compress(mask,compresslevel=5,mtime=0))
        state['transition']=dict(mask=islands.summarize(mask,sizes),sizes=sizes,utc=utc,wall_s=wall,utxo=result,before=before,
            after=after,delta=delta,post=replay.cache(paths),work=work,
            start_pos=start_pos,end_pos=end_pos,pid=active.p.pid)
        original_save(path,state)
        print('SCANNED',state['id'],round(wall,3),delta['read_bytes'],delta['device_reads'],state['transition']['mask']['missing_spans'],work,flush=True)
    replay.Node=capture
    replay.save=save
