"""Out-of-tree probes for exact on-demand hints *while positioning* a table iterator."""
import csv, datetime, difflib, fcntl, json, sys, tempfile
from pathlib import Path
from fragment import base, data, describe, masks, measures, orders, sha, timed
from probe import build
if not __debug__:raise RuntimeError('Assertions required')
out=base/'results/seeks'
arms={'pmaster':'pmaster','ppoint':'ppoint','first':'ppoint','each':'ppoint','slead':'slead'}
cases=[('partial',1),('partial',128),('partial',512),('cold-data',1)]
def plan():
    for cycle,order in enumerate(orders,1):
        for mode,n in cases if cycle%2 else cases[::-1]:
            for i in order:yield cycle,mode,n,list(arms)[i]
def changes():
    body=(base/'src/masked.cc').read_text()
    alt=body.replace('Counts total;', '''Counts total;
int budget=0;''')
    alt=alt.replace('    ++total.blocks;total.logical+=n;', '''#ifndef ORIGINAL
    // Only this file wrapper supplies exact hints. No counter is active
    // during table opening, metadata selection or subsequent Next calls.
    if(budget>0){--budget;Prefetch(pos,n);}
#endif
    ++total.blocks;total.logical+=n;''')
    alt=alt.replace('  assert(argc==2 &&','  assert(argc==3 &&')
    alt=alt.replace('  int stop=std::stoi(argv[1]);','''  int stop=std::stoi(argv[1]);
  assert(stop<0);
  std::string policy=argv[2];
  int credit=policy=="first" ? 1 : policy=="each" ? INT32_MAX : 0;''')
    alt=alt.replace('''        it->Seek(target);
        assert(it->Valid());
        total.take(*it);''','''        budget=credit;
        it->Seek(target);
        budget=0;
        for(int j=0;j < -stop;++j){
          if(j)it->Next();
          assert(it->Valid());
          total.take(*it);
        }''')
    assert alt.count('budget=credit;')==1
    return alt,''.join(difflib.unified_diff(body.splitlines(True),alt.splitlines(True),'a/src/masked.cc','b/src/masked.cc'))
def run():
    items=data()
    root=Path('data/pages/base/chainstate_snapshot')
    for name,b,m in items:
        assert (root/name).stat().st_size==m['bytes'] and sha(root/name)==m['sha256']
    out.mkdir(exist_ok=True)
    expected=json.loads((base/'results/fragment/masks.json').read_text())
    assert all(describe(items,m)==expected[m] for m,_ in cases)
    with tempfile.TemporaryDirectory(dir='tmp') as f:
        p=Path(f)/'seek.cc'
        src,patch=changes()
        p.write_text(src)
        (base/'patches/seek-probe.patch').write_text(patch)
        exes={a:build(p,a,f) for a in sorted(set(arms.values()))}
        with (out/'runs.csv').open('x') as handle:
            w=None
            for i,(cycle,mode,n,arm) in enumerate(plan(),1):
                stock=arms[arm]
                stream=f'{len(items)}\n'.encode()
                for name,b,m in masks(items,mode):
                    stream+=f"{root/name} {m['bytes']}\n".encode()+b
                row=dict(seq=i,cycle=cycle,mode=mode,length=n,arm=arm,utc=str(datetime.datetime.now(datetime.UTC)),
                  mask=expected[mode]['sha256'],archive=sha(Path(stock,'libleveldb.a')))
                nums=timed([exes[stock],str(-n),arm],stream,out,i)
                row.update(zip(measures,nums,strict=True))
                row.update(cpu_us=row['user_us']+row['system_us'])
                if not w:
                    w=csv.DictWriter(handle,list(row),lineterminator='\n')
                    w.writeheader()
                w.writerow(row)
                handle.flush()
                print(i,mode,n,arm,row['blocks'],row['hints'],row['read_B'],row['settled_requests'],round(row['wall_ns']/1e6,2),flush=True)
if __name__=='__main__':
    with Path('data/pages/experiment.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        run()
