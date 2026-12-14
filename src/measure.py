"""Per-process, guest-device and mapping measurements. No global cache changes."""
from pathlib import Path
import ctypes, mmap, os, re, struct, time
from collections import Counter

libc=ctypes.CDLL(None,use_errno=True)
libc.mincore.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
cgroup=Path('/sys/fs/cgroup')
block=Path('/sys/block')/os.getenv('RA_DEVICE','vda')
labels='map_calls map_bytes pread_calls pread_bytes append_calls append_bytes db_gets db_key_bytes db_value_bytes db_batch_bytes mappings mapped_bytes existing advised errors db_hits db_batches'.split()
def cache(paths,mode=None):
    """Use the caller's own table files. Count resident pages without faulting them in."""
    total=active=0
    if mode:
        for file in paths:
            with file.open('rb',buffering=0) as f:
                if mode=='cold':
                    os.fdatasync(f.fileno())
                    os.posix_fadvise(f.fileno(),0,0,os.POSIX_FADV_DONTNEED)
                elif mode=='warm':
                    while f.read(1<<20):pass
                else:raise ValueError(mode)
    for file in paths:
        with file.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_COPY) as m:
            n=(len(m)+mmap.PAGESIZE-1)//mmap.PAGESIZE
            vec=ctypes.create_string_buffer(n)
            if libc.mincore(ctypes.addressof(ctypes.c_char.from_buffer(m)),len(m),vec):
                raise OSError(ctypes.get_errno(),'mincore')
            active+=vec.raw.count(b'\x01')
            total+=n
    return dict(pages=total,resident=active,fraction=active/total)
def guest():
    v=list(map(int,(block/'stat').read_text().split()))
    out=dict(device_reads=v[0],device_read_bytes=v[2]*512,device_writes=v[4],device_write_bytes=v[6]*512,device_busy_ms=v[9])
    for cat in ['memory.stat','memory.events','cpu.stat']:
        if (cgroup/cat).exists():
            counts=dict(line.split() for line in (cgroup/cat).read_text().splitlines())
            for k in ('file','anon','file_dirty','file_writeback','pgscan','pgsteal','workingset_refault_file','oom_kill','high','max','throttled_usec'):
                if k in counts: out['cg_'+k]=int(counts[k])
    return out
def sample(node,counters):
    out=guest()
    root=Path('/proc')/str(node.p.pid)
    stat=(root/'stat').read_text().rsplit(')',1)[-1].split()
    hz=os.sysconf('SC_CLK_TCK')
    out.update(minor=int(stat[7]),major=int(stat[9]),user_s=int(stat[11])/hz,system_s=int(stat[12])/hz)
    for line in (root/'status').read_text().splitlines():
        if line.startswith(('VmHWM:','VmRSS:','RssAnon:','RssFile:','VmPTE:')):
            k,v,_=line.split()
            out[k[:-1]+'_KiB']=int(v)
    out.update({k:int(v) for k,v in (z.split(':') for z in (root/'io').read_text().splitlines())})
    if counters and counters.exists():
        out.update(zip(labels,struct.unpack_from('='+str(len(labels))+'Q',counters.read_bytes())))
    return out
def diff(before,after):
    d={k:v-before.get(k,0) for k,v in after.items() if k not in ('cg_file','cg_anon','cg_file_dirty','cg_file_writeback') and not k.endswith('_KiB')}
    if 'system_s' in d: d['cpu_s']=d['system_s']+d['user_s']
    if 'map_bytes' in d:
        d['table_bytes']=d['map_bytes']+d['pread_bytes']
        if d['table_bytes']:d['amplification']=d['read_bytes']/d['table_bytes']
    return d
def smaps(node,names):
    v=Counter()
    rows=[]
    file=None
    for line in (Path('/proc')/str(node.p.pid)/'smaps').read_text().splitlines():
        if re.match('^[a-f0-9]+-',line):
            fields=line.split(None,5)
            file=fields[-1] if len(fields)==6 and fields[-1].endswith(('.ldb','.sst','.ldb (deleted)','.sst (deleted)')) else None
            rss=0
        elif file and line.startswith('Rss:'):rss=int(line.split()[1])
        elif file and line.startswith('VmFlags:'):
            parts=line.split()
            flags='random' if 'rr' in parts else 'sequential' if 'sr' in parts else 'normal'
            cat='target' if file.removesuffix(' (deleted)') in names else 'other'
            v[cat+'_'+flags]+=1
            v[cat+'_rss_kib']+=rss
            rows.append((file,rss,flags))
    return dict(v),rows
def events(f,names,mode):
    flags=Counter()
    files=set()
    if f.exists():
        with f.open() as inp:
            for line in inp:
                file,length,target,advice,err=line.rstrip().split('\t')
                match=file in names
                assert match==bool(int(target)),file
                assert int(advice)==({'sequential':2,'random':1}.get(mode,-1) if match else -1)
                flags['target' if match else 'other']+=1
                if match:
                    assert int(length)==names[file]
                    files.add(file)
                if int(err):flags['error_'+err]+=1
    return dict(flags,unique_targets=len(files))
