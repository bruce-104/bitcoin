"""Run one or more independent trials. Each uses a new closed-base clone in a private tempdir."""
import argparse, datetime, fcntl, gzip, hashlib, json, os, re, resource, shutil, struct, subprocess, tempfile, time
from pathlib import Path
from node import Node, BASE
from measure import guest, cache, sample, diff, smaps, events, block

def sha(f):
    with f.open('rb') as io: return hashlib.file_digest(io,'sha256').hexdigest()
def save(path,item):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(item,indent=1,sort_keys=True))
    tmp.replace(path)
def size(root):
    return sum(f.stat().st_size for f in root.rglob('*') if f.is_file())
def copy(a,b):
    if Path(a).suffix in ('.ldb','.sst'): return os.link(a,b)
    return shutil.copy2(a,b)
def compress(src,dest):
    with src.open('rb') as f,gzip.open(dest,'wb',compresslevel=4) as g: shutil.copyfileobj(f,g)
def account(lines):
    return dict(compactions_started=lines.count('Compacting '),compactions_finished=lines.count('Compacted '),
        trivial_moves=lines.count('Moved #'),batch_flushes=len(re.findall(r'BatchWrite: .*?completed',lines)),
        generated_bytes=sum(map(int,re.findall(r'Generated table .*?keys, (\d+) bytes',lines))),
        flush_bytes=sum(map(int,re.findall(r'Level-0 table #\d+: (\d+) bytes',lines))),
        tips=lines.count('UpdateTip: new best='), connect_ms=sum(map(float,re.findall(r'Connect block: ([0-9.]+)ms',lines))))
def replay(opt,variant,dbcache,condition,trial):
    data=opt.data
    base=data/'base'
    exe=(opt.upstream if variant=='stock' else opt.meter if variant in ('meter','random','sequential') else opt.native).resolve()
    if not (data/'load.json').exists() or (base/'bitcoind.pid').exists() or (base/'.cookie').exists():raise RuntimeError('need closed verified fixture')
    if shutil.disk_usage(data).free<3*(1<<30):raise RuntimeError('too little headroom')
    out=(opt.dest/f'{opt.tag}-{opt.blocks}-{dbcache}-{condition}-{trial:02d}-{variant}').resolve()
    out.mkdir(parents=True)
    db='chainstate_snapshot'
    blocks=json.loads((data/f'blocks-{opt.blocks}.json').read_text())
    assert len(blocks)==opt.blocks
    payloads=[]
    for blockmeta in blocks:
        raw=(data/'blocks'/f"{blockmeta['height']}.blk").read_bytes()
        assert hashlib.sha256(raw).hexdigest()==blockmeta['sha256']
        payloads.append(b'{"jsonrpc":"2.0","id":1,"method":"submitblock","params":["'+raw.hex().encode()+b'"]}')
    assert sum(b['transactions'] for b in blocks)=={36:171454,288:1216665}.get(opt.blocks,sum(b['transactions'] for b in blocks))
    del raw
    p={'id':out.name,'arm':variant,'dbcache':dbcache,'condition':condition,'trial':trial,'blocks':opt.blocks,
       'tx':sum(b['transactions'] for b in blocks),'exe':str(exe),'binary_sha256':sha(exe),
       'utc':str(datetime.datetime.now(datetime.UTC)),'device':block.name,'ra_kib':int((block/'queue/read_ahead_kb').read_text()),'ballast_mib':opt.ballast}
    fixture=json.loads((data/'fixture.json').read_text())
    p['fixture_sha256']=sha(data/'fixture.json')
    print('STAGE',out.name,p['utc'],flush=True)
    with tempfile.TemporaryDirectory(dir=data,prefix='scratch-') as temp:
        root=Path(temp)/'node'
        shutil.copytree(base,root,copy_function=copy,ignore=shutil.ignore_patterns('debug.log','*.pid','.cookie','.lock','LOCK'))
        paths=sorted(f for f in (root/db).iterdir() if f.suffix in {'.ldb','.sst'})
        names={str(f):f.stat().st_size for f in paths}
        source_paths=[base/db/f.name for f in paths]
        assert paths and {f.name:f.stat().st_size for f in paths}=={Path(k).name:v['bytes'] for k,v in fixture.items() if Path(k).parent==Path(db) and Path(k).suffix in ('.ldb','.sst')}
        for f in paths:assert f.samefile(base/db/f.name)
        for rel,details in fixture.items():
            if Path(rel).suffix not in ('.ldb','.sst'):assert sha(root/rel)==details['sha256'],rel
        p.update(tables=len(paths),table_size=sum(names.values()),db_start=size(root/db))
        env=dict(os.environ)
        meters=out/'counters'
        trace=out/'maps.tsv'
        if variant in ('meter','random','sequential'):
            filelist=Path(temp)/'files'
            filelist.write_text(''.join(f'{f}\n' for f in paths))
            env.update(RA_DB=str(root/db),RA_MODE=variant,RA_COUNTERS=str(meters),RA_EVENTS=str(trace),RA_FILES=str(filelist))
        # Bounded anonymous pressure only. No swap, cgroup or block-device changes.
        if opt.ballast:
            limit=int(Path('/sys/fs/cgroup/memory.max').read_text())
            if (opt.ballast<<20)+guest()['cg_anon']+(5<<30)>limit:raise RuntimeError('insufficient headroom')
            ballast=bytearray(opt.ballast<<20)
        p['prelaunch']=cache(paths,condition)
        if condition=='cold' and p['prelaunch']['fraction']>.0001: raise RuntimeError(p['prelaunch'])
        p['guest_before_start']=guest()
        daemon=Node(root,exe,dbcache,env)
        try:
            p['startup_s']=daemon.ready-daemon.start
            p['args']=daemon.args
            p['start_states']=daemon.rpc('getchainstates')
            assert daemon.info['bestblockhash']==BASE and daemon.info['blocks']==965000 and daemon.info['headers']==966143
            p['start_flags'],_=smaps(daemon,names)
            p['pre']=cache(source_paths)
            p['old_gone_before']=sum(not f.exists() for f in paths)
            # Baseline guest activity after startup, outside the replay.
            quiet=guest()
            time.sleep(.4)
            p['idle_400ms']=diff(quiet,guest())
            log=root/'debug.log'
            pos=log.stat().st_size
            before=sample(daemon,meters)
            p['before']=before
            save(out/'state.json',p)
            auth={'Content-Type':'application/json','Authorization':'Basic '+daemon.auth}
            print('BEGIN',out.name,p['pre'],time.ctime(),flush=True)
            checkpoints=[]
            t=time.monotonic()
            for j,request in enumerate(payloads,1):
                daemon.con.request('POST','/',request,auth)
                resp=daemon.con.getresponse()
                value=json.loads(resp.read())
                if resp.status!=200 or value.get('error') or value.get('result',False) is not None:
                    raise RuntimeError((j,value))
                checkpoints.append(time.monotonic()-t)
            end=time.monotonic()
            after=sample(daemon,meters)
            p.update(wall_s=end-t,after=after,delta=diff(before,after),elapsed_per_block=checkpoints)
            endpos=log.stat().st_size
            p['tip']=daemon.rpc('getblockchaininfo')
            assert p['tip']['blocks']==965000+opt.blocks and p['tip']['bestblockhash']==blocks[-1]['block']
            p['states']=daemon.rpc('getchainstates')
            p['flags'],rows=smaps(daemon,names)
            with gzip.open(out/'smaps.tsv.gz','wt') as f:
                for file,rss,flag in rows:f.write(f'{file}\t{rss}\t{flag}\n')
            p['post']=cache(source_paths)
            p['old_gone_after']=sum(not f.exists() for f in paths)
            with log.open('rb') as f:
                f.seek(pos)
                lines=f.read(endpos-pos).decode()
            p['work']=account(lines)
            expected=[m['block'] for m in blocks]
            assert re.findall(r'UpdateTip: new best=([a-f0-9]{64})',lines)==expected
            p['lasttip']=next(l for l in reversed(lines.splitlines()) if 'UpdateTip: new best=' in l)
            print('END',out.name,round(p['wall_s'],3),p['delta']['read_bytes'],p['work'],p['flags'],flush=True)
            save(out/'state.json',p)
        finally:
            t=time.monotonic()
            daemon.stop()
            p['stop_s']=time.monotonic()-t
            p['guest_stopped']=guest()
            compress(root/'debug.log',out/'debug.log.gz')
        p['post_to_stop']=diff(after,p['guest_stopped'])
        p['work_all']=account(log.read_text())
        p['db_end']=size(root/db)
        p['blocks_end']=size(root/'blocks')
        p['event_check']=events(trace,names,variant)
        if trace.exists():
            compress(trace,out/'maps.tsv.gz')
            trace.unlink()
            assert p['event_check']['unique_targets'] and not any(k.startswith('error_') for k in p['event_check'])
            assert p['delta']['db_gets'] and after['errors']==0
        if variant=='random':
            assert p['flags'].get('target_random') and not p['flags'].get('target_normal') and not p['flags'].get('other_random')
        if opt.ballast: del ballast
        save(out/'state.json',p)
        if opt.defer:
            hold=data/'pending'/p['id']
            hold.parent.mkdir(exist_ok=True)
            assert not hold.exists()
            root.rename(hold)
            return p
        if variant in opt.verify or 'all' in opt.verify:
            # Separate process for recovery and full hash. Use a clean, unmodified reader.
            with Node(root,opt.upstream,dbcache) as verifier:
                assert verifier.info['bestblockhash']==blocks[-1]['block']
                p['restart_s']=verifier.ready-verifier.start
                before=sample(verifier,None)
                t=time.monotonic()
                p['utxo']=verifier.rpc('gettxoutsetinfo','hash_serialized_3')
                p['hash_s']=time.monotonic()-t
                p['hash_delta']=diff(before,sample(verifier,None))
                assert p['utxo']['bestblock']==blocks[-1]['block'] and p['utxo']['height']==965000+opt.blocks
                print('HASH',p['id'],p['hash_s'],p['utxo'],flush=True)
            ref=data/f'result-{opt.blocks}.json'
            check={k:p['utxo'][k] for k in ('height','bestblock','txouts','hash_serialized_3','total_amount')}
            if ref.exists():assert check==json.loads(ref.read_text()),check
            else:save(ref,check)
        save(out/'result.json',p)
        (out/'state.json').unlink()
        return p

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--defer',action='store_true')
    arg.add_argument('--tag',required=True)
    arg.add_argument('--data',type=Path,default=Path('data').resolve())
    arg.add_argument('--dest',type=Path,default=Path('lab/results/trials'))
    arg.add_argument('--upstream',type=Path,default=Path('stock/bin/bitcoind') if Path('stock/bin/bitcoind').exists() else Path('build/bin/bitcoind'))
    arg.add_argument('--meter',type=Path,default=Path('instruments/bitcoind-meter'))
    arg.add_argument('--native',type=Path)
    arg.add_argument('--blocks',type=int,default=36)
    arg.add_argument('--first',type=int,default=1)
    arg.add_argument('--repeat',type=int,default=1)
    arg.add_argument('--ballast',type=int,default=0)
    arg.add_argument('--dbs',nargs='+',default=['64'])
    arg.add_argument('--conditions',nargs='+',default=['cold'])
    arg.add_argument('--variants',nargs='+',default=['stock','meter','random'])
    arg.add_argument('--verify',nargs='*',default=['all'])
    opt=arg.parse_args()
    opt.data=opt.data.resolve()
    with (opt.data/'experiment.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for trial in range(opt.first,opt.first+opt.repeat):
            for db in opt.dbs:
                for condition in opt.conditions:
                    for variant in (opt.variants if trial%2 else opt.variants[::-1]):
                        replay(opt,variant,db,condition,trial)
if __name__=='__main__':main()
