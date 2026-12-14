"""Offline consistency audit. Reads the saved lab only. Never treats an unfinished run as a result."""
from collections import defaultdict,Counter
from pathlib import Path
import csv, json, hashlib, gzip, re, statistics as st
from node import BASE, UTXO

root=Path(__file__).resolve().parent.parent
res=root/'results'
def read(f): return json.loads(f.read_text())
def hashfile(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def check(p):
    def need(condition): 
        if not condition:raise ValueError(str(p))
    d=read(p)
    need(d['id']==p.parent.name)
    need(d['fixture_sha256']==hashfile(res/'steady-fixture.json'))
    need(d['prelaunch']['pages']==d['pre']['pages']==d['post']['pages'])
    need(d['prelaunch']['fraction']<.0001 if d['condition']=='cold' else d['prelaunch']['fraction']>.99)
    need(d['old_gone_before']==0)
    need(d['ra_kib']==8192 and d['device']=='vda')
    need({'-par=3','-maxmempool=8','-assumevalid=0','-networkactive=0'}.issubset(d['args']))
    need([a for a in d['args'] if a.startswith('-dbcache=')]==([] if d['dbcache']=='default' else ['-dbcache='+d['dbcache']]))
    n=d['blocks']
    m=read(res/f'blocks-{n}.json')
    need(len(m)==n and len(d['elapsed_per_block'])==n)
    need([b['height'] for b in m]==list(range(965001,965001+n)))
    need(d['tx']==sum(b['transactions'] for b in m))
    need(d['tx']=={36:171454,288:1216665}[n])
    with gzip.open(p.parent/'debug.log.gz','rt') as f:
        log=f.read()
        tips=re.findall('UpdateTip: new best=([0-9a-f]{64}) height=(\\d+)',log)
    need('Shutdown done' in log)
    need([(b['block'],str(b['height'])) for b in m]==tips[-n:])
    need(d['work']['tips']==n)
    need(d['tip']['bestblockhash']==m[-1]['block']==d['utxo']['bestblock'])
    need(d['start_states']['chainstates'][-1]['bestblockhash']==BASE)
    need(d['start_states']['chainstates'][-1]['blocks']==965000)
    need(d['utxo']['height']==d['tip']['blocks']==965000+n)
    need(d['utxo']['txouts']>0 and len(d['utxo']['hash_serialized_3'])==64)
    need(d['delta']['cg_oom_kill']==0)
    for k in ['user_s','system_s','major','minor','read_bytes','write_bytes','device_read_bytes','device_write_bytes','cg_pgscan','cg_workingset_refault_file']:
        need(d['after'][k]-d['before'][k]==d['delta'][k]>=0)
    need(0<d['wall_s'] and 0<=d['wall_s']-d['elapsed_per_block'][-1]<0.1)
    names=read(res/'steady-fixture.json')
    if d['arm'] in ('meter','random','sequential'):
        db=next(a.split('=',1)[1] for a in d['args'] if a.startswith('-datadir='))
        expected={'meter':-1,'random':1,'sequential':2}[d['arm']]
        cnt=Counter()
        files=set()
        with gzip.open(p.parent/'maps.tsv.gz','rt') as f:
            for line in f:
                name,length,target,advice,err=line.strip().split('\t')
                key=str(Path(name).relative_to(db))
                old=key in names and key.startswith('chainstate_snapshot/') and key.endswith(('.ldb','.sst'))
                need(int(target)==int(old) and int(err)==0 and int(advice)==(expected if old else -1))
                if old:
                    need(int(length)==names[key]['bytes'])
                    files.add(key)
                cnt['target' if old else 'other']+=1
        need(dict(cnt,unique_targets=len(files))==d['event_check'] and len(files)>0)
        need(d['delta']['map_bytes']>0 and d['delta']['db_gets']>0 and d['after']['errors']==0)
        with gzip.open(p.parent/'smaps.tsv.gz','rt') as f:
            for line in f:
                name,_,flag=line.strip().split('\t')
                key=str(Path(name.removesuffix(' (deleted)')).relative_to(db))
                need(flag==(d['arm'] if key in files and expected!=-1 else 'normal'))
    return d

def table(rows,file):
    with file.open('w',newline='') as f:
        w=csv.DictWriter(f,list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader()
        w.writerows(rows)
def main():
    assert read(res/'load.json')['coins_loaded']==165734792
    assert read(res/'load.json')['tip_hash']==BASE
    with gzip.open(res/'base-debug.log.gz','rt') as f: assert 'successfully activated snapshot '+BASE in f.read()
    rows=[]
    hashes=defaultdict(set)
    for p in sorted(res.glob('trials/*/result.json')):
        d=check(p)
        hashes[d['blocks']].add(tuple(d['utxo'][k] for k in ('bestblock','txouts','hash_serialized_3','total_amount')))
        row={k:d[k] for k in ('id','arm','trial','dbcache','condition','ballast_mib','blocks','tx','wall_s','startup_s','stop_s','restart_s','db_start','db_end','blocks_end','tables','table_size','old_gone_before','old_gone_after','utc','binary_sha256')}
        row.update(d['delta'])
        row.update(peak_KiB=d['after']['VmHWM_KiB'],anon_end_KiB=d['after']['RssAnon_KiB'],file_end_KiB=d['after']['RssFile_KiB'],resident_prelaunch=d['prelaunch']['fraction'],resident_start=d['pre']['fraction'],resident_end=d['post']['fraction'],os_reads_to_stop=d['guest_stopped']['device_read_bytes']-d['guest_before_start']['device_read_bytes'],idle_read_bytes=d['idle_400ms']['device_read_bytes'])
        row.update(d['work'])
        row.update({'all_'+k:v for k,v in d['work_all'].items()})
        row.update({k:d['utxo'][k] for k in ('bestblock','txouts','hash_serialized_3')})
        row.update({'event_'+k:v for k,v in d['event_check'].items()})
        rows.append(row)
    for n,s in hashes.items():
        if len(s)!=1:raise ValueError(f'UTXO disagreement, {n} blocks')
        print(n, 'blocks:', sum(r['blocks']==n for r in rows), 'checked. End state',next(iter(s)))
    incomplete=[p.parent.name for p in res.glob('trials/*/state.json')]
    print('Excluded, no result:',[p.name for p in (res/'trials').iterdir() if p.is_dir() and not (p/'result.json').exists()])
    if rows:table(rows,res/'runs.csv')
    micro=res/'mechanism.jsonl'
    if micro.exists():
        data=[json.loads(line) for line in micro.read_text().splitlines()]
        assert len(data)==180
        for j in range(1,6):
            for profile in ('sparse-cold','scan-cold','sparse-warm','scan-warm'):
                group=[d for d in data if d['trial']==j and d['profile']==profile]
                assert len(set(d['method'] for d in group))==len(group)==9
                assert len({(d['crc'],d['logical'],d['before_pages']) for d in group})==1
        print('180 synthetic controls passed CRC comparison')
    if incomplete:raise RuntimeError(f'Pending validation: {incomplete}')
if __name__=='__main__':main()
