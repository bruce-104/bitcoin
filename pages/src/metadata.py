"""Read only SST footers and metaindexes. Derive the exact metadata footprint."""
import csv, json, os
from pathlib import Path
ref=Path('data/steady')
output=Path(__file__).resolve().parents[1]/'results/metadata.csv'
def varint(it):
    v=0
    for shift in range(0,64,7):
        b=next(it)
        v|=(b&127)<<shift
        if b<128:return v
    raise ValueError('unterminated handle')
files=json.loads((ref/'fixture.json').read_text())
with output.open('w') as out:
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['number','bytes','filter_offset','filter_bytes','metaindex_offset','metaindex_bytes','index_offset','index_bytes','metadata_bytes'])
    for rel,stored in files.items():
        if not (rel.startswith('chainstate_snapshot/') and rel.endswith('.ldb')):continue
        size=stored['bytes']
        with (ref/'base'/rel).open('rb',buffering=0) as f:
            footer=os.pread(f.fileno(),48,size-48)
            assert footer[-8:]==bytes.fromhex('57fb808b247547db')
            it=iter(footer[:40])
            meta,mlen,index,ilen=(varint(it) for _ in range(4))
            assert meta+mlen+5==index and index+ilen+5==size-48
            data=os.pread(f.fileno(),mlen+5,meta)
            assert data[-5]==0 and data[mlen-8:mlen]==bytes.fromhex('0000000001000000')
            it=iter(data[:mlen-8])
            shared,unused,vlen=varint(it),varint(it),varint(it)
            assert shared==0 and bytes(next(it) for _ in range(unused)).startswith(b'filter.')
            value=bytes(it)
            assert len(value)==vlen
            it=iter(value)
            bloom,blen=varint(it),varint(it)
            assert not bytes(it) and bloom+blen+5==meta
            writer.writerow([int(Path(rel).stem),size,bloom,blen,meta,mlen,index,ilen,size-bloom])
print('Read and checked footer handles from the parent snapshot.')
