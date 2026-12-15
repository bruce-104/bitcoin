"""Controlled, read-only table scans. Run serially after native measurements."""
import csv, datetime, fcntl, gzip, hashlib, json, statistics, subprocess as sp, sys, tempfile
from pathlib import Path
from probe import base,build
if not __debug__:raise RuntimeError("Assertions required")
lab=base.parent
sys.path.insert(0,str(lab/'fifo/src'))
import islands
out=base/'results/fragment'
saved=lab/'pages/results/replays/later-144-default-cold-01-ppoint'
arms=('pmaster','ppoint','sroll','slead','sgrow')
orders=[tuple((i+j)%5 for j in (0,1,4,2,3)) for i in range(5)]
runs=[('partial',s) for s in [1,128,512,4096,8192,32768,65536,0,-1]]+[('cold-data',1),('cold-data',0),('warm',0)]
measures='wall_ns user_us system_us read_B guest_requests guest_B settled_requests settled_B major minor blocks logical_B hints hinted_B entries payload_B crc'.split()
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def digest(buf):return hashlib.sha256(buf).hexdigest()
def data():
    manifest=json.loads((lab/'pages/results/fixture.json').read_text())
    t=json.loads((saved/'result.json').read_text())['transition']
    islands.verify(saved,manifest,t)
    raw=gzip.decompress((saved/'pre-scan.bin.gz').read_bytes())
    all_tables=[]
    cursor=0
    for name,n in sorted(t['sizes'].items()):
        mask=raw[cursor:cursor+n]
        cursor+=n
        if n>=8192:
            all_tables.append((name,mask,manifest['chainstate_snapshot/'+name]))
    assert cursor==len(raw)
    # Midpoints of 24 equal strata by file number, independent of outcome.
    return [all_tables[(2*i+1)*len(all_tables)//48] for i in range(24)]
def masks(items,mode):
    for name,b,m in items:
        if mode=='warm':b=bytes([1])*len(b)
        if mode=='cold-data':b=bytes(len(b)-256)+bytes([1])*256
        yield name,b,m
def describe(items,mode):
    lengths={name:len(b) for name,b,_ in masks(items,mode)}
    raw=b''.join(b for name,b,_ in masks(items,mode))
    return dict(sha256=digest(raw),tables=lengths,**islands.summarize(raw,lengths))
def plan():
    for cycle,order in enumerate(orders,1):
        for mode,stop in (runs if cycle%2 else runs[::-1]):
            for i in order:
                yield cycle,mode,stop,arms[i]
def timed(command,stream,folder,seq):
    for attempt in range(1,5):
        proc=sp.run(command,input=stream,capture_output=True)
        if proc.returncode==75 and b'mismatched residency' in proc.stderr and not proc.stdout:
            with (folder/'staging.log').open('a') as f:
                print(seq,attempt,proc.stderr.decode().strip(),file=f)
            continue
        if proc.stderr:print(proc.stderr.decode(),file=sys.stderr)
        proc.check_returncode()
        return list(map(int,proc.stdout.split()))
    raise RuntimeError(f'Unable to match residency before run {seq}')
def run():
    items=data()
    folder=Path('data/pages/base/chainstate_snapshot')
    for name,b,m in items:
        path=folder/name
        assert path.stat().st_size==m['bytes'] and sha(path)==m['sha256']
    out.mkdir(exist_ok=True)
    by_mode={mode:describe(items,mode) for mode in sorted({m for m,s in runs})}
    (out/'masks.json').write_text(json.dumps(by_mode,indent=2,sort_keys=True)+'\n')
    with tempfile.TemporaryDirectory(dir='tmp') as f:
        executables={a:build('masked',a,f) for a in arms}
        with (out/'runs.csv').open('x') as handle:
            writer=None
            for seq,(cycle,mode,stop,arm) in enumerate(plan(),1):
                stream=f'{len(items)}\n'.encode()
                for name,b,m in masks(items,mode):
                    stream+=f"{folder/name} {m['bytes']}\n".encode()+b
                row=dict(seq=seq,cycle=cycle,mode=mode,stop=stop,arm=arm,utc=str(datetime.datetime.now(datetime.UTC)),
                    mask=by_mode[mode]['sha256'],archive=sha(Path(arm,'libleveldb.a')))
                nums=timed([executables[arm],str(stop)],stream,out,seq)
                row.update(zip(measures,nums[:len(measures)],strict=True))
                lat=nums[len(measures):]
                assert len(lat)==(len(items) if stop>=0 else 0)
                row.update(cpu_us=row['user_us']+row['system_us'],first_ns=' '.join(map(str,lat)),
                  median_first_ns=statistics.median(lat) if lat else '',first_total_ns=sum(lat) if lat else '')
                if not writer:
                    writer=csv.DictWriter(handle,list(row),lineterminator='\n')
                    writer.writeheader()
                writer.writerow(row)
                handle.flush()
                print(seq,mode,stop,arm,row['entries'],row['hints'],row['major'],row['read_B'],round(row['wall_ns']/1e6,2),flush=True)
if __name__=='__main__':
    with Path('data/pages/experiment.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        run()
