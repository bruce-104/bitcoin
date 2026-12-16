"""Model worker claims from verified raw blocks, without invoking a database.
Use only to estimate batching. Do not treat input origin as cache state.
"""
import csv,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def sha(x):return hashlib.sha256(x).digest()
def parse(b):
    i=80
    def take(n):
        nonlocal i
        pos=i
        i+=n
        assert i<=len(b)
        return b[pos:i]
    def size():
        prefix=take(1)[0]
        if prefix<253:return prefix
        return int.from_bytes(take(1<<(prefix-252)),'little')
    count=size()
    for _ in range(count):
        version=take(4)
        witness=b[i]==0
        if witness:assert take(2)==b'\x00\x01'
        start=i
        ins=[]
        for _ in range(size()):
            ins.append(take(32))
            take(4)
            take(size()+4)
        for _ in range(size()):
            take(8)
            take(size())
        bare=b[start:i]
        if witness:
            for _ in ins:
                for _ in range(size()):take(size())
        yield sha(sha(version+bare+take(4))),ins
    assert i==len(b)
def analyze():
    known=set()
    rows=[]
    for meta in json.loads((root.parent/'results/blocks-288.json').read_text()):
        raw=Path('data/steady/blocks',str(meta['height'])+'.blk').read_bytes()
        assert sha(raw).hex()==meta['sha256'] and sha(sha(raw[:80]))[::-1].hex()==meta['block']
        block=list(parse(raw))
        assert len(block)==meta['transactions']
        tree=[t for t,_ in block]
        while len(tree)>1:
            if len(tree)%2:tree.append(tree[-1])
            tree=[sha(sha(a+b)) for a,b in zip(tree[::2],tree[1::2])]
        assert tree[0]==raw[36:68]
        prior={block[0][0]}
        spends=[]
        same=0
        for tx,ins in block[1:]:
            for prev in ins:
                if prev in prior:same+=1
                else:spends.append(int(prev not in known))
            prior.add(tx)
        known.update(prior)
        row=dict(height=meta['height'],transactions=len(block),same_block=same,inputs=len(spends),older=sum(spends))
        for width in (32,64):
            groups=[sum(spends[i:i+width]) for i in range(0,len(spends),width)]
            row.update({f'claims{width}':len(groups),f'batches{width}':sum((n+31)//32 for n in groups),
                        f'multi{width}':sum(n>32 for n in groups),f'empty{width}':groups.count(0)})
        rows.append(row)
    with (root/'results/claims.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__':analyze()
