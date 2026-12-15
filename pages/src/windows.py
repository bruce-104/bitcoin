import csv, gzip, json, subprocess, sys, tempfile
from pathlib import Path
assert sys.byteorder=='little' and __debug__
project=Path(__file__).resolve().parents[1]
lab=project.parent if project.parent.name=='lab' else project.parent/'lab'
trace=lab/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
meta=list(csv.DictReader((project/'results/metadata.csv').open()))
files=[(int(r['number']),int(r['bytes']),int(r['filter_offset'])) for r in meta]
assert len(files)==331 and b'Level-0 table #1726: 451 bytes OK' in gzip.decompress((trace/'debug.log.gz').read_bytes())
files.append((1726,451,0))
boundaries=json.loads((trace/'boundaries.json').read_text())
counts=[boundaries[i]-boundaries[0] for i in [1,36,72,144,288]]
prefix=' '.join(map(str,[len(files)]+counts))+'\n'+''.join(f'{n} {b} {off}\n' for n,b,off in files)
with tempfile.TemporaryDirectory() as d:
    binary=Path(d)/'windows'
    subprocess.run(['c++','-std=c++20','-O3',project/'src/windows.cc','-o',binary],check=True)
    model=subprocess.check_output([binary],input=prefix.encode()+gzip.decompress((trace/'trace.bin.gz').read_bytes()))
    target=project/'results/windows.csv'
    if '--write' in sys.argv:target.write_bytes(model)
    assert model==target.read_bytes()
    print('Reproduced 75 counterfactuals from 721,525 real offsets.')
