"""Keep the actual per-SST resident masks just before the in-process scan."""
import collections, ctypes, gzip, mmap, re
from pathlib import Path

def capture(paths):
    assert mmap.PAGESIZE==4096
    raw=bytearray()
    lengths={}
    lib=ctypes.CDLL(None,use_errno=True)
    lib.mincore.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
    for f in paths:
        with f.open('rb') as file, mmap.mmap(file.fileno(),0,access=mmap.ACCESS_COPY) as m:
            n=(len(m)+4095)//4096
            vec=ctypes.create_string_buffer(n)
            if lib.mincore(ctypes.addressof(ctypes.c_char.from_buffer(m)),len(m),vec):
                raise OSError(ctypes.get_errno(),'mincore')
            raw.extend(vec.raw)
            lengths[f.name]=n
    return raw,lengths

def summarize(raw,lengths):
    cursor=0
    hist=collections.Counter()
    ready=0
    for name,n in sorted(lengths.items()):
        buf=raw[cursor:cursor+n]
        assert len(buf)==n and buf.count(0)+buf.count(1)==n
        ready+=buf.count(1)
        for match in re.finditer(b'\x00+',buf):
            hist[match.end()-match.start()]+=1
        cursor+=n
    assert len(raw)==cursor==ready+sum(k*v for k,v in hist.items())
    return dict(resident=ready,pages=cursor,missing_spans=sum(hist.values()),max_span_pages=max(hist,default=0),
                short_spans=sum(v for k,v in hist.items() if k<=4),missing_bytes=(cursor-ready)*4096,
                histogram={str(k):v for k,v in sorted(hist.items())})

def verify(folder,manifest,measurement):
    sizes={Path(k).name:(v['bytes']+4095)//4096 for k,v in manifest.items()
           if Path(k).parent==Path('chainstate_snapshot') and Path(k).suffix in ('.ldb','.sst')}
    raw=gzip.decompress((folder/'pre-scan.bin.gz').read_bytes())
    assert sizes==measurement['sizes']
    assert summarize(raw,sizes)==measurement['mask']
    return measurement['mask']
