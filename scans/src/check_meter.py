"""Check the non-timing controls independently of runs.csv."""
import csv, gzip, hashlib, json, re, struct, sys
from pathlib import Path
project=Path(__file__).resolve().parents[1]
lab=project.parent
out=project/'results'
sys.path.insert(0,str(lab/'src'))
from replay import sha, account
from measure import diff,labels
sys.path.insert(0,str(lab/'fifo/src'))
import islands
labels=labels+'scan_hints scan_B initial_hints initial_B hint_calls hint_aligned_B hint_B hint_errors'.split()
def read(f):return json.loads(f.read_text())
summary=[]
for tag,n in [('ppoint',144),('sroll',144),('slead',144),('sgrow',144)]:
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
    p=d['transition']
    assert islands.verify(folder,read(manifest),p)['missing_spans']>0
    assert all(p['utxo'][k]==v for k,v in read(lab/'results/result-288.json').items())
    assert p['work']==account(data.encode()[p['start_pos']:p['end_pos']].decode())
    assert diff(p['before'],p['after'])==p['delta']
    assert all(final[k]>=p['after'][k]>=p['before'][k]>=d['after'][k] for k in labels)
    assert final['errors']==final['advised']==final['hint_errors']==0
    assert len(before_open)==len(actual)==332
    assert q['db_gets']==382500 and q['db_hits']<=q['db_gets']
    assert q['hint_calls']>0 and q['scan_hints']==0
    assert p['delta']['map_bytes']>10**10
    assert bool(p['delta']['scan_hints'])==(tag!='ppoint')
    assert bool(p['delta']['initial_hints'])==(tag in ('slead','sgrow'))
    for phase,c in [('validation',q),('scan',p['delta'])]:
        assert c['hint_calls']>=c['scan_hints']>=c['initial_hints']
        assert c['initial_B']<=c['initial_hints']*(64<<10)
        assert c['scan_B']-c['initial_B']<=(c['scan_hints']-c['initial_hints'])*((4<<20) if tag=='sgrow' else (512<<10))
        assert c['hint_aligned_B']>=c['hint_B']>=c['scan_B']>=c['initial_B']
        assert c['map_bytes']+c['pread_bytes']==c['table_bytes']>0
        assert c['amplification']==c['read_bytes']/c['table_bytes']
        assert c['cg_oom_kill']==0
        r={k:c[k] for k in labels+['read_bytes','device_reads','device_read_bytes','write_bytes','table_bytes','amplification']}
        summary.append(dict(mode=tag,phase=phase,blocks=n,startup_table_maps=d['before']['existing'],startup_distinct_tables=len(before_open),
                          startup_hint_calls=d['before']['hint_calls'],startup_scan_hints=d['before']['scan_hints'],
                          startup_read_B=d['before']['read_bytes'],point_calls=c['hint_calls']-c['scan_hints'],point_B=c['hint_B']-c['scan_B'],
                          unique_targets=len(found),through_stop_append_B=final['append_bytes'],
                          through_stop_batch_B=final['db_batch_bytes'],**r))
with (out/'logical.csv').open('w') as file:
    w=csv.DictWriter(file,fieldnames=summary[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(summary)
print('Checked four independent counters-only replays and stock restart hashes.')
for phase in ['validation','scan']:
    rows=[r for r in summary if r['phase']==phase]
    for k in ['db_gets','db_hits','db_key_bytes','db_value_bytes','point_calls','point_B','through_stop_batch_B']:
        assert len(set(r[k] for r in rows))==1,(k,phase)
    for r in rows:
        print(phase,r['mode'],*[r[k] for k in ['map_bytes','hint_calls','scan_hints','initial_hints','scan_B','append_bytes','read_bytes']])
