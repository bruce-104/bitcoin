"""Compare matched real mincore masks by distance from EOF. No access to live tables."""
from pathlib import Path
import csv,json,gzip,sys
base=Path(__file__).resolve().parents[1]
out=base/'results'
manifest=json.loads((base.parent/'results/steady-fixture.json').read_text())
sizes={Path(k).name:v['bytes'] for k,v in manifest.items() if Path(k).parent==Path('chainstate_snapshot') and Path(k).suffix in ('.ldb','.sst')}
def load(arm,tag):
    path=out/'replays'/f'{tag}-288-default-cold-01-{arm}'
    raw=gzip.decompress((path/'pre-scan.bin.gz').read_bytes())
    result={}
    offset=0
    for name,n in sorted(sizes.items()):
        count=(n+4095)//4096
        result[name]=int.from_bytes(raw[offset:offset+count],'little')
        offset+=count
    assert offset==len(raw)==raw.count(0)+raw.count(1)
    return result
def emit(name,rows):
    with (out/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def mask(n):return (1<<(n*8))-1
regions=['last 1 MiB','preceding 3 MiB','earlier']
details=[];sums=[]
for tag in ['first','second']:
    if '--partial' in sys.argv and not all((out/f'replays/{tag}-288-default-cold-01-{a}/pre-scan.bin.gz').exists() for a in ('nmaster','npoint','ntail')):continue
    master,point,tail=[load(a,tag) for a in ('nmaster','npoint','ntail')]
    for name,n in sorted(sizes.items()):
        # A page belongs to the smallest suffix with which it overlaps.
        cuts=[(n+4095)//4096,max(0,n-2**20)//4096,max(0,n-4*2**20)//4096,0]
        for band,(hi,lo) in zip(regions,zip(cuts,cuts[1:])):
            keep=mask(hi)^mask(lo)
            a=point[name]&keep
            b=tail[name]&keep
            common=(a&b).bit_count()
            details.append(dict(tag=tag,region=band,name=name,pages=hi-lo,master=(master[name]&keep).bit_count(),
                                both=common,point_only=a.bit_count()-common,suffix_only=b.bit_count()-common,
                                neither=hi-lo-(a|b).bit_count()))
    for region in regions+['total']:
        rows=[r for r in details if r['tag']==tag and (region=='total' or r['region']==region)]
        values={k:sum(r[k] for r in rows) for k in list(details[0])[3:]}
        assert values['pages']==sum(values[k] for k in ('both','point_only','suffix_only','neither'))
        sums.append(dict(tag=tag,region=region,**values,net_MB=(values['point_only']-values['suffix_only'])*4096/1e6))
    print(tag,[(s['region'],s['point_only'],s['suffix_only']) for s in sums if s['tag']==tag])
if sums:
    emit('regions.csv',sums)
    emit('regions-by-table.csv',details)
