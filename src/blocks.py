"""Stage raw mainnet blocks, check headers and transaction counts. Core performs validation."""
from pathlib import Path
import hashlib, subprocess, sys, time, json
root=Path(sys.argv[1]).resolve()
raw=(root/'headers.bin').read_bytes()
blocks=root/'blocks'
blocks.mkdir(exist_ok=True)
out=[]
for h in range(965001,965001+int(sys.argv[2])):
    header=raw[h*80:h*80+80]
    assert len(header)==80
    bid=hashlib.sha256(hashlib.sha256(header).digest()).digest()[::-1].hex()
    fn=blocks/f'{h}.blk'
    if not fn.exists():
        for attempt in range(6):
            api=['blockstream.info','mempool.space'][(h+attempt)%2]
            url=f'https://{api}/api/block/{bid}/raw'
            tmp=fn.with_suffix('.part')
            r=subprocess.run(['curl','-fsSL','--max-time','45','--max-filesize','4000000',url,'-o',tmp])
            if r.returncode==0 and tmp.read_bytes()[:80]==header:
                tmp.rename(fn)
                break
            time.sleep(10*(1+attempt))
        time.sleep(.4)
    d=fn.read_bytes()
    assert d[:80]==header
    n=d[80] if d[80]<253 else int.from_bytes(d[81:81+{253:2,254:4,255:8}[d[80]]],'little')
    out.append(dict(height=h,block=bid,sha256=hashlib.sha256(d).hexdigest(),size=len(d),transactions=n))
    print(h,n,flush=True)
    if len(out) in (36,288,int(sys.argv[2])):
        total=sum(b['transactions'] for b in out)
        print('total',total,flush=True)
        if len(out)==36: assert total==171454
        if len(out)==288: assert total==1216665
        (root/f'blocks-{len(out)}.json').write_text(json.dumps(out,indent=1))
