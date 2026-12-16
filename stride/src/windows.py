from pathlib import Path
import gzip, json,subprocess,struct,tempfile
project=Path(__file__).resolve().parents[1]
old=project.parent/'results'
source=project.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
files={int(Path(f).stem):(v['bytes']+4095)//4096 for f,v in json.loads((old/'steady-fixture.json').read_text()).items() if f.startswith('chainstate_snapshot/') and f.endswith('.ldb')}
# The verification log on launch flushes a 451-byte record outside the timed replay.
assert b'Level-0 table #1726: 451 bytes OK' in gzip.open(source/'debug.log.gz','rb').read()
files[1726]=1
bounds=json.loads((source/'boundaries.json').read_text())
prefix=f'{len(files)} {bounds[36]-bounds[0]} {bounds[-1]-bounds[0]}\n'+''.join(f'{k} {v}\n' for k,v in sorted(files.items()))
with tempfile.TemporaryDirectory() as d:
 binary=Path(d)/'windows'
 subprocess.run(['c++','-O3','-std=c++20',project/'src/windows.cc','-o',binary],check=True)
 head=prefix+' '.join(str(x-bounds[0]) for x in bounds)+'\n'
 report=subprocess.check_output([binary],input=head.encode()+gzip.open(source/'trace.bin.gz','rb').read())
 (project/'results/windows.csv').write_bytes(report)

import csv, io
rows=list(csv.DictReader(io.StringIO(report.decode())))
def subset(size):
    return [r for r in rows if int(r['hints_per_window'])==size]
assert len(rows)==80
assert all((int(r['missing_runs']),int(r['bytes']))==(488656,5028171776) for r in subset(1))
with (project.parent/'pointcost/results/locality.csv').open() as f:
    prior=[r for r in csv.DictReader(f) if r['blocks_in_batch']=='1']
for row in subset(0):
    for prev in prior:
        if row['max_gap_pages']==prev['max_gap_pages']:
            assert all(row[k]==v for k,v in prev.items() if k!='blocks_in_batch')
for n in (1,16,32,64,128,256,512,1024,4096,0):
    best=min((r for r in subset(n) if int(r['bytes'])<=5680000000),key=lambda r:int(r['missing_runs']))
    print(n, 'adjacent runs',subset(n)[0]['missing_runs'],'best within 5.68 GB',best['missing_runs'],best['bytes'],'gap',best['max_gap_pages'])
