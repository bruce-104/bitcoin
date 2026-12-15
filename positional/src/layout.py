"""Build a private subset with a different physical layout. Linux lab use only."""
import datetime, fcntl, hashlib, json, os, shutil, subprocess as sp, tempfile
from pathlib import Path
from types import SimpleNamespace
from measure import cache, diff, sample
from descriptors import count
from readonly import workload
from replay import copy, save, sha
root=Path(__file__).resolve().parents[1]
data=Path("data/steady").resolve()
out=root/"results/layout"
sample=count(sample)
arms=['pmaster','ppoint','rcopy','rkeep']
def varint(v):
    # Bitcoin VARINT, unsigned output index.
    a=[v&127]
    while v>127:
        v=(v>>7)-1
        a.append(128|(v&127))
    return bytes(reversed(a))
def run(temp,source,keyfile,name,exe,cap):
    dest=out/(name+'.json')
    assert not dest.exists()
    with tempfile.TemporaryDirectory(dir=temp) as trial:
        clone=Path(trial)/'db'
        shutil.copytree(source,clone,copy_function=copy,ignore=shutil.ignore_patterns('LOCK','LOG','LOG.old'))
        files=sorted(clone.glob('*.ldb'))
        assert files and all(f.samefile(source/f.name) for f in files)
        record=dict(id=name,arm=exe.name,sha256=sha(exe),capacity=cap,utc=str(datetime.datetime.now(datetime.UTC)),phases=[])
        record['cold']=cache(files,'cold')
        assert record['cold']['resident']==0
        with sp.Popen([exe,'trial',keyfile,clone,str(cap)],stdin=sp.PIPE,stdout=sp.PIPE,text=True) as process:
            node=SimpleNamespace(p=process)
            previous={k:0 for k in ('preads','bytes','hints','hint_bytes','advised','rejected')}
            def proceed():
                process.stdin.write('GO\n')
                process.stdin.flush()
            for phase in ['first','repeat','hot','scan']:
                assert process.stdout.readline().split()==['WAIT',phase]
                before=sample(node,None)
                proceed()
                words=process.stdout.readline().split()
                after=sample(node,None)
                assert len(words)==13 and words[0]==phase,words
                current=dict(zip(previous,map(int,words[4:10])))
                moves={k:current[k]-previous[k] for k in previous}
                previous=current
                ns,user,system=map(int,words[10:])
                record['phases'].append(dict(phase=phase,ops=int(words[1]),digest=words[2],charge=int(words[3]),
                    counters=current,calls=moves,wall_ns=ns,user_us=user,system_us=system,
                    before=before,after=after,delta=diff(before,after),resident=cache(files)))
            assert process.stdout.readline().split()==['WAIT','stop']
            proceed()
            assert process.wait()==0
        assert record['phases'][0]['digest']==record['phases'][1]['digest']
        save(dest,record)
        print(name,[(r['phase'],round(r['wall_ns']/1e6,2),r['calls']['preads'],r['delta']['device_reads']) for r in record['phases']],flush=True)
def main(temp):
    out.mkdir(exist_ok=True)
    assert not (out/'created.json').exists()
    manifest=json.loads((data/'fixture.json').read_text())
    assert sha(data/'fixture.json')==sha(root.parent/'results/steady-fixture.json')
    base=data/'base/chainstate_snapshot'
    assert not (data/'base/bitcoind.pid').exists()
    clone=temp/'source'
    shutil.copytree(base,clone,copy_function=copy,ignore=shutil.ignore_patterns('LOCK','LOG','LOG.old'))
    for f in clone.iterdir():
        info=manifest['chainstate_snapshot/'+f.name]
        assert f.stat().st_size==info['bytes']
        if f.suffix in ('.ldb','.sst'):assert f.samefile(base/f.name)
        else:assert sha(f)==info['sha256']
    queries=workload(data)
    query_sha=hashlib.sha256(json.dumps(queries,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    keys=temp/'keys'
    with keys.open('wb') as file:
        for query in queries:
            txid,vout,flag=query['params']
            key=b'C'+bytes.fromhex(txid)[::-1]+varint(vout)
            file.write(bytes([len(key)])+key)
    # Only public headers included by the standalone reader. All are unchanged.
    executables={}
    for arm in arms:
        exe=temp/arm
        sp.run(['g++','-std=c++20','-O2','-pthread','-Ipages-core/src/leveldb/include',root/'src/layout.cc',arm+'/libleveldb.a',
            'pages-build/src/libcrc32c.a','-lcrypto','-Wl,--wrap=pread','-Wl,--wrap=posix_madvise','-Wl,--wrap=posix_fadvise','-o',exe],check=True)
        executables[arm]=dict(sha256=sha(exe),archive=sha(Path(arm)/'libleveldb.a'))
    source=temp/'rebuilt'
    result=sp.check_output([temp/'pmaster','build',keys,clone,source],text=True)
    print(result,flush=True)
    ok,seen,kept,hits,digest=result.split()
    assert ok=='BUILT'
    def tables():
        return {p.name:dict(bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(source.glob('*.ldb'))}
    info=dict(seen=int(seen),kept=int(kept),hits=int(hits),digest=digest,keys_sha256=sha(keys),query_sha256=query_sha,
        fixture_sha256=sha(data/'fixture.json'),builds=executables,tables=tables())
    save(out/'created.json',info)
    for order,cap,sequence in [('one',8,arms),('two',96,arms[2:]+arms[:2]),('three',96,(arms[2:]+arms[:2])[::-1]),('four',8,arms[::-1])]:
        for arm in sequence:run(temp,source,keys,f'{order}-{cap}-{arm}',temp/arm,cap)
    after=tables()
    assert info['tables']==after
    save(out/'closed.json',after)
if __name__=='__main__':
    with (data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        assert not list((data/'pending').iterdir())
        assert shutil.disk_usage(data).free>3*(1<<30)
        with tempfile.TemporaryDirectory(dir='tmp',prefix='subset-') as temp:
            main(Path(temp).resolve())
