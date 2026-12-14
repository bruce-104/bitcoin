"""Linux I/O mechanism control. Synthetic offsets on one uncompressed file, no Bitcoin logic."""
import hashlib, json, mmap, os, random, resource, sys, tempfile, time, zlib
from pathlib import Path
from measure import guest,cache,diff
LENGTH=32<<20
PAGE=mmap.PAGESIZE
def get():
    # Device columns include all guest activity. The reads of this harness are process scoped.
    out=guest()
    out.update({k:int(v) for k,v in (z.split(':') for z in Path('/proc/self/io').read_text().splitlines())})
    r=resource.getrusage(resource.RUSAGE_SELF)
    out.update(user_s=r.ru_utime,system_s=r.ru_stime,major=r.ru_majflt,minor=r.ru_minflt)
    return out

def run(file,trial,profile,method):
    workload,condition=profile.split('-')
    if workload=='scan':
        ops=[(i,4096) for i in range(0,LENGTH,4096)]
    else:
        gen=random.Random(36753+trial)
        ops=[(gen.randrange(LENGTH-4101),4101) for _ in range(32 if condition=='cold' else 16384)]
    state=cache([file],condition)
    assert state['fraction']==int(condition=='warm')
    reader,advice=method.split('/')
    with file.open('rb',buffering=0) as f:
        fd=f.fileno()
        # A fresh descriptor and mapping every time, even on warm runs.
        if advice.startswith('f'):os.posix_fadvise(fd,0,0,{'fr':os.POSIX_FADV_RANDOM,'fs':os.POSIX_FADV_SEQUENTIAL}[advice])
        mapped=mmap.mmap(fd,LENGTH,access=mmap.ACCESS_READ) if reader=='map' else None
        if advice in ('mr','ms'):mapped.madvise({'mr':mmap.MADV_RANDOM,'ms':mmap.MADV_SEQUENTIAL}[advice])
        crc=0
        before=get()
        start=time.perf_counter_ns()
        for i,n in ops:
            if advice=='exact' and workload!='scan':
                mapped.madvise(mmap.MADV_WILLNEED,i//PAGE*PAGE,n+i%PAGE)
            val=mapped[i:i+n] if mapped is not None else os.pread(fd,n,i)
            if len(val)!=n: raise RuntimeError('short read')
            crc=zlib.crc32(val,crc)
        elapsed=time.perf_counter_ns()-start
        delta=diff(before,get())
        if mapped is not None: mapped.close()
    res=cache([file])
    return dict(trial=trial,profile=profile,method=method,crc=crc,ops=len(ops),
                logical=sum(n for _,n in ops),time_ns=elapsed,us_per_op=elapsed/1000/len(ops),
                before_pages=state['resident'],after_pages=res['resident'],**delta)
def main():
    directory,output=sys.argv[1:]
    modes='map/default map/mr map/ms map/fr map/fs map/exact pread/default pread/fr pread/fs'.split()
    with tempfile.TemporaryDirectory(dir=directory) as tmp,open(output,'x') as f:
        file=Path(tmp)/'synthetic.bin'
        with file.open('wb') as w:
            w.write(random.Random(65800).randbytes(LENGTH))
            w.flush()
            os.fdatasync(w.fileno())
        for trial in range(1,6):
            for profile in ('sparse-cold','scan-cold','sparse-warm','scan-warm'):
                order=modes[trial:]+modes[:trial]
                if trial%2==0:order.reverse()
                ref=None
                for mode in order:
                    row=run(file,trial,profile,mode)
                    if ref is None:ref=row['crc']
                    assert ref==row['crc']
                    print(json.dumps(row),file=f,flush=True)
                print(trial,profile,flush=True)
if __name__=='__main__':main()
