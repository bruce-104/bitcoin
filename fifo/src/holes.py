"""Model, no node run. Only the previously recorded trace and fixture manifest."""
import gzip,json,subprocess,tempfile,sys
from pathlib import Path
assert sys.byteorder=='little' and __debug__
project=Path(__file__).resolve().parents[1]
source=project.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
files={int(Path(f).stem):v['bytes'] for f,v in json.loads((project.parent/'results/steady-fixture.json').read_text()).items() if f.startswith('chainstate_snapshot/') and f.endswith('.ldb')}
assert b'Level-0 table #1726: 451 bytes OK' in gzip.open(source/'debug.log.gz','rb').read()
files[1726]=451
edges=json.loads((source/'boundaries.json').read_text())
prefix=' '.join(map(str,[len(files),*[edges[i]-edges[0] for i in (36,72,144,288)]]))+'\n'
prefix+=''.join(f'{k} {v}\n' for k,v in sorted(files.items()))
with tempfile.TemporaryDirectory() as d:
    binary=Path(d)/'grid'
    subprocess.run(['c++','-O3','-std=c++20',project/'src/holes.cc','-o',binary],check=True)
    out=subprocess.check_output([binary],input=prefix.encode()+gzip.open(source/'trace.bin.gz','rb').read())
    (project/'results/holes.csv').write_bytes(out)
