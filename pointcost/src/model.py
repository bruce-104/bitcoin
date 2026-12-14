from pathlib import Path
import gzip, json,subprocess,struct,tempfile
project=Path(__file__).resolve().parents[1]
old=project.parent/'results'
source=project/'results/replays/capture-288-default-cold-01-pointtrace'
files={int(Path(f).stem):(v['bytes']+4095)//4096 for f,v in json.loads((old/'steady-fixture.json').read_text()).items() if f.startswith('chainstate_snapshot/') and f.endswith('.ldb')}
# The verification log on launch flushes a 451-byte record outside the timed replay.
assert b'Level-0 table #1726: 451 bytes OK' in gzip.open(source/'debug.log.gz','rb').read()
files[1726]=1
bounds=json.loads((source/'boundaries.json').read_text())
prefix=f'{len(files)} {bounds[36]-bounds[0]} {bounds[-1]-bounds[0]}\n'+''.join(f'{k} {v}\n' for k,v in sorted(files.items()))
with tempfile.TemporaryDirectory() as d:
 binary=Path(d)/'model'
 subprocess.run(['c++','-O3','-std=c++20',project/'src/model.cc','-o',binary],check=True)
 report=subprocess.check_output([binary],input=prefix.encode()+gzip.open(source/'trace.bin.gz','rb').read())
 (project/'results/model.csv').write_bytes(report)
with tempfile.TemporaryDirectory() as d:
 binary=Path(d)/'locality'
 subprocess.run(['c++','-O3','-std=c++20',project/'src/locality.cc','-o',binary],check=True)
 head=prefix+' '.join(str(x-bounds[0]) for x in bounds)+'\n'
 report=subprocess.check_output([binary],input=head.encode()+gzip.open(source/'trace.bin.gz','rb').read())
 (project/'results/locality.csv').write_bytes(report)
