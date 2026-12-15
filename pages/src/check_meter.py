"""Check the two non-timing controls independently of runs.csv."""
import csv, gzip, hashlib, json, re, struct, sys
from pathlib import Path
project=Path(__file__).resolve().parents[1]
lab=project.parent
out=project/'results'
sys.path.insert(0,str(lab/'src'))
from replay import sha, account
from measure import diff,labels
labels=labels+'batch_opens eligible_B suffix_calls suffix_B hint_calls hint_aligned_B hint_B hint_errors groups grouped_keys'.split()
def read(f):return json.loads(f.read_text())
summary=[]
actual={Path(k).name:v['bytes'] for k,v in read(lab/'results/steady-fixture.json').items() if k.startswith('chainstate_snapshot/') and k.endswith('.ldb')}
for tag in ['exact','bulk']:
    folder=out/f'diagnostic/{tag}-288-default-cold-01-meter'
    d=read(folder/'result.json')
    assert d['id']==folder.name and d['arm']=='meter'
    assert d['dbcache']=='default' and d['tx']==1216665 and d['blocks']==288
    assert d['fixture_sha256']==sha(lab/'results/steady-fixture.json')
    assert d['binary_sha256']==(out/'build/meter.sha256').read_text().split()[0]
    assert d['prelaunch']['fraction']<=.0001 and not d['ballast_mib']
    assert all(d['utxo'][k]==v for k,v in read(lab/'results/result-288.json').items())
    assert d['restart_s']>0 and d['hash_s']>0 and not d['hash_delta']['cg_oom_kill']
    assert d['verification']=='concurrent stock readers, outside timed intervals'
    data=gzip.decompress((folder/'debug.log.gz').read_bytes()).decode()
    assert account(data)==d['work_all'] and 'Shutdown done' in data
    assert re.findall(r'UpdateTip: new best=([0-9a-f]{64})',data)==[r['block'] for r in read(lab/'results/blocks-288.json')]
    q=d['delta']
    assert diff(d['before'],d['after'])==q
    assert q['cg_oom_kill']==0 and d['after']['errors']==d['after']['hint_errors']==0
    assert d['after']['advised']==0 and d['event_check']['unique_targets']>0
    found=set()
    for line in gzip.decompress((folder/'maps.tsv.gz').read_bytes()).decode().splitlines():
        file,length,target,advice,err=line.split('\t')
        assert advice=='-1' and err=='0'
        if int(target):
            assert actual[Path(file).name]==int(length)
            found.add(Path(file).name)
    assert len(found)==d['event_check']['unique_targets']
    final=dict(zip(labels,struct.unpack_from('='+str(len(labels))+'Q',(folder/'counters').read_bytes())))
    assert all(final[k]>=d['after'][k] for k in labels)
    assert q['groups']>0 and 0<q['grouped_keys']<=q['db_gets'] and q['db_hits']<=q['db_gets']
    assert q['batch_opens']>0 and q['eligible_B']<=q['batch_opens']*(6<<20)
    assert q['suffix_calls']==(q['batch_opens'] if tag=='bulk' else 0)
    assert q['suffix_B']==(q['eligible_B'] if tag=='bulk' else 0)
    assert q['hint_calls']>=q['suffix_calls'] and q['hint_aligned_B']>=q['hint_B']>=q['suffix_B']
    assert q['map_bytes']+q['pread_bytes']==q['table_bytes']>0
    assert q['amplification']==q['read_bytes']/q['table_bytes']
    r={k:q[k] for k in labels+['read_bytes','device_reads','device_read_bytes','write_bytes','table_bytes','amplification']}
    summary.append(dict(mode=tag,point_calls=q['hint_calls']-q['suffix_calls'],point_B=q['hint_B']-q['suffix_B'],
                        unique_targets=len(found),through_stop_append_B=final['append_bytes'],
                        through_stop_batch_B=final['db_batch_bytes'],**r))
with (out/'logical.csv').open('w') as file:
    w=csv.DictWriter(file,fieldnames=summary[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(summary)
print('Checked both independent counters-only replays and stock restart hashes.')
