"""Check the non-timing controls independently of runs.csv."""
import csv, gzip, json, re, struct, sys
from pathlib import Path
project=Path(__file__).resolve().parents[1]
lab=project.parent
out=project/'results'
sys.path.insert(0,str(lab/'src'))
from replay import sha, account
from measure import diff,labels
from positional_counters import extra
labels=labels+extra
def read(f):return json.loads(f.read_text())
# Match the earlier independent mapping log, including the exact untouched SST.
prior=lab/'pages/results/diagnostic/exact-288-default-cold-01-meter/maps.tsv.gz'
expected={Path(s.split('\t')[0]).name for s in gzip.open(prior,'rt') if s.split('\t')[2]=='1'}
summary=[]
n=288
for tag in ('pmaster','ppoint','rcopy','rkeep'):
    manifest=lab/'pages/results/fixture.json' if n==144 else lab/'results/steady-fixture.json'
    actual={Path(k).name:v['bytes'] for k,v in read(manifest).items() if k.startswith('chainstate_snapshot/') and k.endswith('.ldb')}
    folder=out/f'diagnostic/{tag}-{n}-default-cold-01-meter'
    d=read(folder/'result.json')
    assert d['id']==folder.name and d['arm']=='meter'
    assert d['dbcache']=='default' and d['tx']==(637198 if n==144 else 1216665) and d['blocks']==n
    assert d['fixture_sha256']==sha(manifest)
    assert d['binary_sha256']==(out/'build/meter.sha256').read_text().split()[0]
    assert d['prelaunch']['fraction']<=.0001 and not d['ballast_mib']
    assert all(d['utxo'][k]==v for k,v in read(lab/'results/result-288.json').items())
    assert d['restart_s']>0 and d['hash_s']>0 and not d['hash_delta']['cg_oom_kill']
    assert d['verification']=='concurrent stock readers, outside timed intervals'
    data=gzip.decompress((folder/'debug.log.gz').read_bytes()).decode()
    assert account(data)==d['work_all'] and 'Shutdown done' in data
    assert re.findall(r'UpdateTip: new best=([0-9a-f]{64})',data)==[r['block'] for r in read(lab/'results/blocks-288.json')[-n:]]
    q=d['delta']
    assert diff(d['before'],d['after'])==q
    assert q['cg_oom_kill']==0 and d['after']['errors']==d['after']['hint_errors']==0
    assert d['after']['advised']==0 and d['event_check']['unique_targets']>0
    found=set()
    before_open=set()
    maps=0
    for line in gzip.decompress((folder/'maps.tsv.gz').read_bytes()).decode().splitlines():
        maps+=1
        file,length,target,advice,err=line.split('\t')
        assert advice=='-1' and err=='0'
        if int(target):
            assert actual[Path(file).name]==int(length)
            found.add(Path(file).name)
            if maps<=d['before']['mappings']:before_open.add(Path(file).name)
    assert len(found)==d['event_check']['unique_targets']
    final=dict(zip(labels,struct.unpack_from('='+str(len(labels))+'Q',(folder/'counters').read_bytes())))
    assert all(final[k]>=d['after'][k]>=d['before'][k] for k in labels)
    assert final['errors']==final['advised']==final['hint_errors']==final['random_errors']==0
    assert maps==final['mappings'] and len(actual)==331
    assert found==expected and actual.keys()-expected=={'001718.ldb'} and actual['001718.ldb']==207
    assert q['db_gets']>=q['db_hits']>0 and q['point_blocks']>=q['hint_calls']
    assert q['hint_aligned_B']>=q['hint_B'] and q['point_B']>=q['copied_B']+q['hit_B']
    assert q['map_bytes']+q['pread_bytes']==q['table_bytes']>0
    assert q['amplification']==q['read_bytes']/q['table_bytes']
    assert q['point_preads']==q['pread_calls'] and q['copied_B']==q['pread_bytes']
    assert bool(q['block_hits'])==bool(q['point_inserts'])==(tag=='rkeep')
    assert bool(final['random_advised'])==bool(q['point_preads'])==(tag in ('rcopy','rkeep'))
    if tag=='pmaster':
        assert not final['hint_calls']
    else:
        assert q['hint_calls']+q['point_preads']+q['block_hits']==q['point_blocks']
        assert q['hint_B']+q['copied_B']+q['hit_B']==q['point_B']
    if tag=='rkeep':
        assert q['point_inserts']==q['point_preads']
        assert q['inserted_B']+5*q['point_inserts']==q['copied_B']
    r={k:q[k] for k in labels+['read_bytes','device_reads','device_read_bytes','write_bytes','table_bytes','amplification']}
    summary.append(dict(mode=tag,blocks=n,startup_table_maps=d['before']['existing'],startup_distinct_tables=len(before_open),
                        startup_read_B=d['before']['read_bytes'],unique_targets=len(found),through_stop_append_B=final['append_bytes'],
                        through_stop_batch_B=final['db_batch_bytes'],through_stop_random_advised=final['random_advised'],**r))
with (out/'logical.csv').open('w') as file:
    w=csv.DictWriter(file,fieldnames=summary[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(summary)
print('Checked four independent counters-only replays and stock restart hashes.')
for k in ['db_gets','db_hits','db_key_bytes','db_value_bytes','point_blocks','point_B','through_stop_batch_B']:
    assert len(set(r[k] for r in summary))==1,(k,[r[k] for r in summary])
for r in summary:
    print(r['mode'],*[r[k] for k in ['map_bytes','hint_calls','point_preads','point_inserts','block_hits','append_bytes','read_bytes']])
