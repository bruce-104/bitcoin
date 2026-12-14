"""Reconstruct mainnet headers through Core's 966143 checkpoint. Untrusted inputs, validate with Core."""
import concurrent.futures, hashlib, struct, subprocess, sys, xml.etree.ElementTree as ET
from pathlib import Path
import duckdb

root = Path(sys.argv[1]).resolve()
folder = root/'days'
folder.mkdir(parents=True,exist_ok=True)
def fetch(url, dest):
    if not dest.exists():
        subprocess.run(['curl','-fLsS','--retry','3','--max-time','120',url,'-o',dest.with_suffix('.part')],check=True)
        dest.with_suffix('.part').rename(dest)
    return dest
archive = fetch('https://nip-333.github.io/btc-archive/btc.archive.bin',root/'archive.bin')
base='https://aws-public-blockchain.s3.us-east-2.amazonaws.com/'
listing=fetch(base+'?list-type=2&prefix=v1.0/btc/blocks/date=202&start-after=v1.0/btc/blocks/date=2025-12-09/',root/'days.xml')
keys=[e.text for e in ET.parse(listing).iter('{*}Key')]
if not keys:
    keys=[e.text for e in ET.parse(listing).findall('.//{*}Key')]
keys=[key for key in keys if 'date=2025-12-09'<=key.split('/')[3]<='date=2026-09-12' and key.endswith('.parquet')]
print(len(keys),'partitions',flush=True)
assert len(keys)>250
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    files=list(pool.map(lambda key: str(fetch(base+key,folder/(key.split('/')[3]+key.split('/')[-1]))),keys))
raw=archive.read_bytes()[:927360*80]
assert len(raw)==927360*80
tail={}
for n,ident,ver,prev,merkle,ts,bits,nonce,n_tx in duckdb.sql("""select number,hash,version,previousblockhash,merkle_root,epoch(timestamp)::bigint,bits,nonce,transaction_count
from read_parquet($files) where number>=927360 and number<=966143 order by number""",params={'files':files}).fetchall():
    h=struct.pack('<I',ver & 0xffffffff)+bytes.fromhex(prev)[::-1]+bytes.fromhex(merkle)[::-1]+struct.pack('<III',ts,int(bits,16),int(nonce))
    assert hashlib.sha256(hashlib.sha256(h).digest()).digest()[::-1].hex()==ident,n
    tail[n]=(h,n_tx)
raw+=b''.join(tail[n][0] for n in range(927360,966144))
last=bytes(32)
for n in range(966144):
    h=raw[80*n:80*n+80]
    assert h[4:36]==last,n
    last=hashlib.sha256(hashlib.sha256(h).digest()).digest()
    if n==965000: assert last[::-1].hex()=='00000000000000000001595977e6000ce56129f5c9b4073e31ccc30b90b97da9'
assert last[::-1].hex()=='00000000000000000000748969ec33043c0e52a763c6dd5193861f559f2c72e3'
print('sha256',hashlib.sha256(raw).hexdigest())
for length in (36,288): print(length, sum(tail[n][1] for n in range(965001,965001+length)))
(root/'headers.bin').write_bytes(raw)
