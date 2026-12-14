"""Resume the 965k snapshot by byte range. Core's loadtxoutset is mandatory after download."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib, os, subprocess, sys, tempfile, time

SIZE = 9468312119
STEP = 32 << 20
URLS = ('https://achow101.com/files/utxo-snapshots/', 'https://utxo.download/')
p = Path(sys.argv[1]).resolve()
assert not p.exists(), f'{p} exists'
partial = p.with_suffix('.partial')
parts = p.with_suffix('.parts')
parts.mkdir(exist_ok=True)
fd = os.open(partial,os.O_CREAT|os.O_RDWR,0o600)
start = time.monotonic()

def chunk(i):
    a = STEP*i
    b = min(SIZE,a+STEP)-1
    dst = parts / f'{i:04d}'
    if dst.exists() and hashlib.sha256(os.pread(fd,b-a+1,a)).hexdigest()==dst.read_text().split()[0]:
        return
    with tempfile.TemporaryDirectory(dir=parts) as tmp:
        s = Path(tmp)/'part'
        for k in range(6):
            url = URLS[(i%3//2+k)%2]+'mainnet-965000-utxos.dat'
            r = subprocess.run(['curl','-fsSL','--max-time','120','--range',f'{a}-{b}',url,
                                '-D','-','-o',s],capture_output=True,text=True)
            if not r.returncode and f'content-range: bytes {a}-{b}/{SIZE}' in r.stdout.lower() and s.stat().st_size==b-a+1:
                d = s.read_bytes()
                if os.pwrite(fd,d,a)!=len(d):
                    raise OSError('short local write')
                dst.write_text(f'{hashlib.sha256(d).hexdigest()} {a} {b} {url}\n')
                print(f'{time.monotonic()-start:.2f} s chunk {i} complete',flush=True)
                return
            print(i,k,r.stderr,flush=True)
            time.sleep(3*(1+k))
        raise RuntimeError(i)

with ThreadPoolExecutor(6) as pool:
    list(pool.map(chunk,range((SIZE+STEP-1)//STEP)))
os.fsync(fd)
os.close(fd)
assert partial.stat().st_size==SIZE
with partial.open('rb') as f:
    h=f.read(51)
    assert h[:11]==bytes.fromhex('7574786fff0200f9beb4d9')
    assert h[11:43][::-1].hex()=='00000000000000000001595977e6000ce56129f5c9b4073e31ccc30b90b97da9'
    assert int.from_bytes(h[43:],'little')==165734792
    f.seek(0)
    print('sha256',hashlib.file_digest(f,'sha256').hexdigest())
partial.rename(p)
