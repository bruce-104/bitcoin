"""Construct an independent experimental patch on point from two read-ahead variants."""
from pathlib import Path
import subprocess as sp,difflib
project=Path(__file__).resolve().parents[1]
patches=project/'patches'
arm='pipeline12defer'
file='src/leveldb/util/env_posix.cc'
def source(name):
    return sp.check_output(['git','-C','bitcoin','show',Path(name,'commit').read_text().strip()+':'+file],text=True)
point,delay,window=map(source,['point','defer','pipeline12'])
trigger='    const size_t off = static_cast<size_t>(offset);'
start='    const size_t start = off - off % page_size;'
switch='    if (::posix_madvise(mmap_base_ + start, end - start,'
end='  }\n#endif'
note='    // The kernel reads these pages and nothing around them.'
assert window.count(trigger)==window.count(switch)==window.count(note)==1
joined=window[:window.index(trigger)] + delay[delay.index(trigger):delay.index('    ::posix_madvise(mmap_base_ + start')] + window[window.index(switch):window.index(end,window.index(switch))] + delay[delay.index(end,delay.index(start)):]
assert joined.count('kWarmup')==3 and joined.count('PointWindow::Issued();')==1
earlier=(patches/'pipeline12.patch').read_text()
earlier=earlier[:earlier.index('diff --git a/'+file)]
(patches/(arm+'.patch')).write_text(earlier+'diff --git a/'+file+' b/'+file+'\n'+''.join(difflib.unified_diff(point.splitlines(True),joined.splitlines(True),'a/'+file,'b/'+file)))
(patches/(arm+'.description')).write_text('research: test the twelve-input window with delayed widening\n\nUse the same per-mapping threshold as the earlier point-cost experiment.\n')
