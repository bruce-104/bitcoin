from pathlib import Path
import json, sys
from replay import sha,save
data=Path(sys.argv[1])
base=data/'base'
assert not (base/'bitcoind.pid').exists() and (data/'load.json').exists()
dest=data/'fixture.json'
files={str(p.relative_to(base)):dict(bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(base.rglob('*')) if p.is_file() and p.name not in {'debug.log','.cookie','.lock','LOCK'}}
if dest.exists():assert files==json.loads(dest.read_text())
else:save(dest,files)
print(sha(dest),len(files),'files',sum(item['bytes'] for item in files.values()),'bytes')
