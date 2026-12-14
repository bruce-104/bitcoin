"""Process-local role accounting, sampled only at the two replay boundaries."""
import os
from pathlib import Path
from collections import Counter

def enrich(before):
    def sample(node,meters):
        result=before(node,meters)
        rate=os.sysconf("SC_CLK_TCK")
        groups=Counter()
        root=Path('/proc')/str(node.p.pid)/'task'
        for entry in sorted(root.iterdir()):
            try:
                line=(entry/'stat').read_text()
                name,cols=line.rsplit(')',1)
                name=name.split('(',1)[1].split('.',1)[0]
                role={'b-prevout':'prevout','b-scriptch':'scripts','b-http':'http'}.get(name,'other')
                v=cols.split()
                status=dict(x.split(':',1) for x in (entry/'status').read_text().splitlines() if ':' in x)
                io=dict(x.split(':',1) for x in (entry/'io').read_text().splitlines())
                fields=dict(n=1,user_ticks=int(v[11]),kernel_ticks=int(v[12]),minor=int(v[7]),major=int(v[9]),
                    voluntary=int(status['voluntary_ctxt_switches']),preempt=int(status['nonvoluntary_ctxt_switches']),
                    read_bytes=int(io['read_bytes']))
                # A fingerprint of the set of live tasks to detect turnover.
                fields['id_sum']=int(entry.name)
                fields['start_sum']=int(v[19])
            except ProcessLookupError:
                continue
            except FileNotFoundError:
                continue
            for k,x in fields.items():
                groups['role_'+role+'_'+k]+=x
        result.update(groups)
        result['role_hz']=rate
        return result
    return sample
