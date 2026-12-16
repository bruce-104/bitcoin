"""Extract Debian binaries privately. No install, maintainer scripts or root access."""
import tempfile, hashlib, subprocess as sp, pathlib, sys, re, lzma, json
from concurrent.futures import ThreadPoolExecutor
P=pathlib.Path
index=P('repo/Packages.xz')
with tempfile.TemporaryDirectory() as tmp:
 out=P(tmp,'signed')
 sp.run(['sqv','--keyring','/usr/share/keyrings/debian-archive-keyring.gpg','--cleartext','--output',out,'repo/InRelease'],check=True)
 signed=out.read_bytes()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert re.search(r'^ '+sha(index)+r' +\d+ main/binary-amd64/Packages.xz$',signed.decode(),re.M)
records=P('../lab/narrow/results/debian.json')
items=json.loads(records.read_text()) if records.exists() else {}
wanted=set(sys.argv[1:]) or set(items)
for info in lzma.decompress(index.read_bytes()).decode().split('\n\n'):
 name=info.split('\n',1)[0][9:]
 if name in wanted:
    entry={s.split(': ',1)[0]:s.split(': ',1)[1] for s in info.splitlines() if s.startswith(('Filename: ','SHA256: ','Version: '))}
    assert items.setdefault(name,entry)==entry
assert not wanted-set(items),wanted-set(items)
def get(k):
 r=items[k]
 f=P('pkgs',k+'.deb')
 if not f.exists():sp.run(['curl','-fSsL','--retry','2','--max-time','90','https://deb.debian.org/debian/'+r['Filename'],'-o',f],check=True)
 assert sha(f)==r['SHA256'],k
 return f
with ThreadPoolExecutor(5) as pool:
 for f in pool.map(get,sorted(wanted)):
    sp.run(['dpkg-deb','-x',f,'.'],check=True)
    print('Verified',f,flush=True)
records.write_text(json.dumps(items,indent=1,sort_keys=True)+'\n')
