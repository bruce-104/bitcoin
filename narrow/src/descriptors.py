"""Sample open files at phase boundaries, never inside the block loop."""
import os
from pathlib import Path
def count(original):
    def sample(node,counters):
        root=Path('/proc')/str(node.p.pid)/'fd'
        names=[]
        for fd in root.iterdir():
            try:names.append(os.readlink(fd))
            except FileNotFoundError:continue
        tables=[p for p in names if p.removesuffix(' (deleted)').endswith(('.ldb','.sst'))]
        data=original(node,counters)
        data.update(fd_total=len(names),fd_tables=len(tables),
                    fd_snapshot=sum('/chainstate_snapshot/' in p for p in tables))
        return data
    return sample
