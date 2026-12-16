"""Verify isolated RPC-only runs against the earlier reference digests."""
import gzip, json, shlex
from pathlib import Path
from statistics import median
from measure import diff
from node import BASE, UTXO
from replay import sha, account
project=Path(__file__).resolve().parents[1]
lab=project.parent
out=project/'results/readonly'
def plan():
    for line in (project/'src/series.sh').read_text().splitlines():
        if not line.startswith('run_rpc '):continue
        _,tag,mode,*arms=shlex.split(line)
        for arm in arms:yield f'{tag}-{mode}-cold-{arm}',tag,mode,arm
def read(p):return json.loads(p.read_text())
def check_readonly(builds,partial):
    rows=[]
    manifest=lab/'results/steady-fixture.json'
    sizes=[m['bytes'] for k,m in read(manifest).items() if k.startswith('chainstate_snapshot/') and k.endswith('.ldb')]
    reference=lab/'fifo/results/scans'
    look=read(reference/'sparse-lookup-cold-latest/result.json')
    scan=read(reference/'full-scan-cold-latest/result.json')['utxo']
    assert scan['bestblock']==BASE and scan['hash_serialized_3']==UTXO and scan['txouts']==165734792
    expected=[i[0] for i in plan()]
    found={p.parent.name for p in out.glob('*/result.json')}
    assert len(expected)==len(set(expected)) and not found-set(expected)
    if not partial:assert set(expected)==found
    for key,tag,mode,arm in plan():
        if key not in found:continue
        path=out/key
        d=read(path/'result.json')
        assert (d['id'],d['arm'],d['mode'],d['condition'],d['binary_sha256'])==(key,arm,mode,'cold',builds[arm]['binary'])
        assert d['fixture_sha256']==sha(manifest)
        assert {'-dbcache=64','-par=3','-networkactive=0','-assumevalid=0','-maxmempool=8','-connect=0'}.issubset(d['args'])
        assert min(d[k] for k in ('wall_s','startup_s','stop_s'))>0
        assert d['delta']==diff(d['before'],d['after']) and d['delta']['cg_oom_kill']==0
        lines=gzip.decompress((path/'debug.log.gz').read_bytes()).decode()
        assert account(lines)==d['work_all'] and not d['work_all']['tips'] and 'Shutdown done' in lines
        assert not any(k.endswith(('_random','_sequential')) for k in d['flags'])
        for k in ('prelaunch','pre','post'):
            state=d[k]
            assert state['fraction']==state['resident']/state['pages'] and state['pages']==sum((b+4095)//4096 for b in sizes)
        assert d['prelaunch']['fraction']<=.0001
        a,b=d['before'],d['after']
        r={k:d[k] for k in ('id','arm','mode','condition','utc','wall_s','startup_s','stop_s','binary_sha256','fixture_sha256')}
        r.update(tag=tag,begin=965000,dbcache='64',prelaunch=d['prelaunch']['fraction'],pre=d['pre']['fraction'],post=d['post']['fraction'],
            tables=len(sizes),table_size=sum(sizes),peak_MiB=b['VmHWM_KiB']/1024,anon_MiB=b['RssAnon_KiB']/1024,
            file_MiB=b['RssFile_KiB']/1024,pre_read_bytes=a['read_bytes'],pre_write_bytes=a['write_bytes'],
            pre_resident_B=d['pre']['resident']*4096,through_last_read_bytes=b['read_bytes'],through_last_write_bytes=b['write_bytes'],
            through_last_cpu_s=b['user_s']+b['system_s'],measured_phases_s=d['startup_s']+d['wall_s']+d['stop_s'],**d['delta'])
        r.update({'all_'+k:v for k,v in d['work_all'].items()})
        r.update(pre_fd=a['fd_total'],after_fd=b['fd_total'],snapshot_fd=b['fd_snapshot'],tables_fd=b['fd_tables'])
        assert 0<=r['snapshot_fd']<=r['tables_fd']<=r['after_fd']
        if mode=='lookup':
            q=d['again']
            assert q['id']==key+'-repeat' and all(q[k]==d[k] for k in ['query_sha256','answer_sha256','ops'])
            assert q['delta']==diff(q['before'],q['after']) and q['delta']['cg_oom_kill']==0
            assert q['before']['read_bytes']>=d['after']['read_bytes']
            assert len(q['batches_s'])==128 and sum(q['batches_s'])<=q['wall_s'] and min(q['batches_s'])>0
            assert q['post']['pages']==d['post']['pages']
            r.update(repeat_wall_s=q['wall_s'],repeat_post=q['post']['fraction'],repeat_mean_us=q['wall_s']*1e6/q['ops'],
                     repeat_median_batch_ms=median(q['batches_s'])*1000,repeat_p95_batch_ms=sorted(q['batches_s'])[121]*1000,
                     repeat_peak_MiB=q['after']['VmHWM_KiB']/1024)
            r.update({'repeat_'+k:v for k,v in q['delta'].items()})
            r['through_last_read_bytes']=q['after']['read_bytes']
            r['through_last_write_bytes']=q['after']['write_bytes']
            r['through_last_cpu_s']=q['after']['user_s']+q['after']['system_s']
            r['measured_phases_s']+=q['wall_s']
            assert d['answer_sha256']==look['answer_sha256'] and d['query_sha256']==look['query_sha256']
            batches=sorted(d['batches_s'])
            assert 0<min(batches)<=max(batches) and sum(batches)<=d['wall_s'] and len(batches)*128==d['ops']==16384
            r.update(ops=d['ops'],mean_us=d['wall_s']*1e6/d['ops'],median_batch_ms=median(batches)*1000,
                  p95_batch_ms=batches[(95*len(batches)+99)//100-1]*1000,answers=d['answer_sha256'])
        else:
            assert mode=='scan' and all(d['utxo'][k]==v for k,v in scan.items() if k!='disk_size')
            r.update(d['utxo'])
        rows.append(r)
    print('Verified',len(rows),'fresh RPC trials against saved full-set commitments or lookup reply digests.')
    return rows
