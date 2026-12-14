"""Optional process and guest samples *between* submissions for the pressure series."""
from pathlib import Path
import time
EDGES=(36,44,48,52,56,60,64,72,84,96,108,120,132,144,168,192,216,240,264)
def install(replay):
    import measure
    sample,save=replay.sample,replay.save
    snapshots=[]
    costs=[]
    active=None
    def recording(node,meters):
        nonlocal active
        if active is None:
            active=node
            costs.clear()
            snapshots.clear()
            request=node.con.request
            submitted=0
            def before_next(*args,**kwargs):
                nonlocal submitted
                if active is node:
                    assert args[0:2]==('POST','/') and b'"submitblock"' in args[2][:72]
                    if submitted in EDGES:
                        t=time.monotonic_ns()
                        snapshots.append(dict(blocks=submitted,counters=measure.sample(node,None)))
                        costs.append(time.monotonic_ns()-t)
                    submitted+=1
                return request(*args,**kwargs)
            node.con.request=before_next
            node.progress=lambda:submitted
            return sample(node,meters)
        final=sample(node,meters)
        assert active is node and node.progress()==288 and len(snapshots)==len(EDGES)
        active=None
        return final
    def store(path,state):
        if path.name=='state.json' and 'wall_s' in state:
            state.update(intermediate=snapshots.copy(),sample_ns=costs.copy())
        save(path,state)
    replay.sample=recording
    replay.save=store

def series(state):
    from measure import diff
    assert [x['blocks'] for x in state['intermediate']]==list(EDGES)
    assert len(state['sample_ns'])==len(EDGES) and min(state['sample_ns'])>0
    fields='read_bytes write_bytes device_read_bytes device_reads cpu_s user_s system_s major minor cg_workingset_refault_file'.split()
    last={k:0 for k in fields}
    results=[]
    for i,row in enumerate(state['intermediate']+[dict(blocks=288,counters=state['after'])]):
        delta=diff(state['before'],row['counters'])
        assert delta['cg_oom_kill']==0
        p=row['blocks']
        r=dict(id=state['id'],arm=state['arm'],blocks=p,height=965000+p,
               wall_s=state['elapsed_per_block'][p-1],sample_ms=sum(state['sample_ns'][:i])/1e6)
        for k in fields:
            assert delta[k]>=last[k]
            r[k]=delta[k]
            r['interval_'+k]=delta[k]-last[k]
        last=delta
        results.append(r)
    return results
