"""How many pre-existing holes also contain a scan request boundary?"""
import csv,gzip,json,struct
from collections import Counter
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'results'
rows=[]
scope=[]
for tag in ('ppoint','sroll','slead','sgrow'):
    root=out/f'diagnostic/{tag}-144-default-cold-01-meter'
    d=json.loads((root/'result.json').read_text())
    p=d['transition']
    raw=gzip.decompress((root/'pre-scan.bin.gz').read_bytes())
    pieces={}
    offset=0
    for name,n in sorted(p['sizes'].items()):
        pieces[name]=raw[offset:offset+n]
        offset+=n
    assert offset==len(raw)
    records=[]
    if (root/'ranges.tsv.gz').exists():
        for line in gzip.decompress((root/'ranges.tsv.gz').read_bytes()).decode().splitlines():
            fn,start,length,initial=line.split('\t')
            records.append((Path(fn),int(start),int(length),int(initial)))
    final=struct.unpack_from('=25Q',(root/'counters').read_bytes())
    assert final[17]==len(records) and final[18]==sum(n for _,_,n,_ in records)
    assert final[19]==sum(b for _,_,_,b in records) and final[20]==sum(n*b for _,_,n,b in records)
    cumulative=[0]+[z['scan_hints'] for z in (d['before'],d['after'],p['before'],p['after'])]+[len(records)]
    assert sorted(cumulative)==cumulative
    for phase,lo,hi in zip(['start','validation','gap','hash','shutdown'],cumulative,cumulative[1:]):
        buckets={}
        for path,start,n,flag in records[lo:hi]:
            group=path.parent.name
            if group=='index' and path.parent.parent.name=='blocks':group='blocks/index'
            key='source' if group=='chainstate_snapshot' and path.name in p['sizes'] else 'other'
            buckets.setdefault((group,key),[]).append((path.name,n,flag))
        for (group,key),ranges in sorted(buckets.items()):
            scope.append(dict(arm=tag,phase=phase,database=group,original_snapshot_table=key,
              files=len(set(path for path,n,flag in ranges)),hints=len(ranges),initial=sum(b for _,_,b in ranges),
              hinted_B=sum(n for _,n,_ in ranges),max_B=max(n for _,n,_ in ranges)))
    before=p['before']['scan_hints']
    sample=records[before:p['after']['scan_hints']]
    assert len(sample)==p['delta']['scan_hints']
    assert sum(n for _,_,n,_ in sample)==p['delta']['scan_B']
    assert sum(b for _,_,_,b in sample)==p['delta']['initial_hints']
    assert sum(b*n for _,_,n,b in sample)==p['delta']['initial_B']
    ends=Counter()
    files=set()
    for fn,start,n,initial in sample:
        assert start>=0 and 0<n<=(65536 if initial else (4194304 if tag=='sgrow' else 524288))
        if fn.parent.name!='chainstate_snapshot' or fn.name not in pieces:continue
        name=fn.name
        files.add(name)
        end=(start+n+4095)//4096
        assert 0<end<=len(pieces[name])
        ends[name,end]+=1
    splits=sum(pieces[name][j-1:j+1]==bytes(2) for name,j in ends)
    gaps=p['mask']['missing_spans']
    measured=p['delta']['device_reads']
    rows.append(dict(arm=tag,requests=measured,gaps=gaps,files=len(files),ranges=len(sample),source_ranges=ends.total(),
        unique_ends=len(ends),splits=splits,gaps_plus_splits=gaps+splits,residual=measured-gaps-splits))
    print(tag,'gaps',gaps,'potential splits',splits,'sum',gaps+splits,'actual guest requests',measured)
assert not rows[0]['ranges'] and all(r['files']>300 for r in rows[1:])
with (out/'boundaries.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)

with (out/'scope.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(scope[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(scope)
