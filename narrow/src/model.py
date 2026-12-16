"""Static suffix counterfactual for the 329 largest source tables only."""
from pathlib import Path
import csv,gzip,struct,json,collections
base=Path(__file__).resolve().parents[1]
out=base/'results'
fixture=json.loads((base.parent/'results/steady-fixture.json').read_text())
tables={int(Path(k).stem):v['bytes'] for k,v in fixture.items() if k.startswith('chainstate_snapshot/') and k.endswith('.ldb') and v['bytes']>=32<<20}
assert len(tables)==329
source=base.parent/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
bounds=json.loads((source/'boundaries.json').read_text())
by_file=collections.defaultdict(list)
for i,(n,offset,size,_) in enumerate(struct.iter_unpack('<IIII',gzip.decompress((source/'trace.bin.gz').read_bytes()))):
    if n in tables:
        assert offset+size<=tables[n]
        by_file[n].append((i,offset//4096,(offset+size-1)//4096))
assert set(by_file)==set(tables)
cohorts={r['id']:str(r['cohort']) for r in json.loads((out/'selection.json').read_text())}
results=collections.defaultdict(collections.Counter)
for n,seq in by_file.items():
    size=tables[n]
    pages=(size+4095)//4096
    for width in [1024,1536,2048,3072,4096]:
        start=(size-width*1024)//4096
        present=bytearray(pages)
        present[start:]=b'\x01'*(pages-start)
        j=runs=0
        for blocks in [36,288]:
            limit=bounds[blocks]-bounds[0]
            while j<len(seq) and seq[j][0]<limit:
                _,lo,hi=seq[j]
                j+=1
                if hi==lo+1:
                    runs+=1-(present[lo]&present[hi])
                    present[lo]=present[hi]=1
                else:
                    hole=False
                    for k in range(lo,hi+1):
                        if not present[k]:
                            if not hole:runs+=1
                            present[k]=1
                            hole=True
                        else:hole=False
            # Each missing run within a point hint is counted once. The scan
            # would need all remaining holes, possibly split further by Linux.
            record=dict(files=1,calls=j,open_B=(pages-start)*4096,point_runs=runs,
                        read_B=present.count(1)*4096,scan_B=present.count(0)*4096,
                        scan_holes=present.count(b'\x01\x00')+(not present[0]))
            for group in (['full',cohorts[n]] if n in cohorts else ['full']):
                results[group,width,blocks].update(record)
def write(name,rows):
    with (out/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
rows=[dict(group=g,suffix_KiB=k,blocks=b,**results[g,k,b]) for g,k,b in sorted(results)]
write('model.csv',rows)
# Compare point-only runs with measured requests after subtracting open.
measured={}
for r in csv.DictReader((out/'guest.csv').open()):
    if r['arm'] in ['ntail','npoint'] and r['window_KiB']=='8192':
        measured[r['group'],r['arm'],r['phase']]=r
checks=[]
for group in ['0','1']:
    for arm,width in [('ntail',1024),('npoint',4096)]:
        for phase,b in [('early',36),('all',288)]:
            z=results[group,width,b]
            opening=measured[group,arm,'opened']
            r=measured[group,arm,phase]
            actual=int(r['requests'])-int(opening['requests'])
            checks.append(dict(group=group,arm=arm,blocks=b,model_B=z['read_B'],observed_B=r['process_B'],
                delta_B=int(r['process_B'])-z['read_B'],runs=z['point_runs'],observed_requests_after_open=actual,
                delta_requests=actual-z['point_runs']))
write('model-check.csv',checks)
for r in rows:
    if r['group']=='full':print(*r.values())
print('Largest absolute table replay errors in bytes and requests',*[max(abs(r[k]) for r in checks) for k in ['delta_B','delta_requests']])
