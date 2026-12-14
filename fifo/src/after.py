"""Verify and split the same-process gettxoutsetinfo phase from its prior replay."""
from pathlib import Path
from datetime import datetime
import gzip, sys, json
import islands
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root.parent/'src'))
from measure import diff
from replay import account
def transition(d,f):
    p=d['transition']
    assert p['pid']>0 and p['wall_s']>0
    for k in ('height','bestblock','txouts','hash_serialized_3','total_amount'):
        assert p['utxo'][k]==d['utxo'][k]
    assert p['delta']==diff(p['before'],p['after']) and p['delta']['cg_oom_kill']==0
    assert (datetime.fromisoformat(p['utc'])-datetime.fromisoformat(d['utc'])).total_seconds()>d['wall_s']
    for k in ('user_s','system_s','major','minor','read_bytes','write_bytes','device_read_bytes','device_reads'):
        assert p['before'][k]>=d['after'][k] and p['delta'][k]>=0
    log=gzip.open(f.parent/'debug.log.gz','rb').read()
    start=p['start_pos']
    end=p['end_pos']
    assert 0<start<=end<len(log)
    assert account(log[start:end].decode())==p['work']
    assert p['work']['tips']==0 and d['post']['pages']==p['post']['pages']
    assert p['post']['resident']<=p['post']['pages']
    assert 0<=p['post']['fraction']<=1
    mask=islands.verify(f.parent,json.loads((root.parent/'results/steady-fixture.json').read_text()),p)
    assert mask['pages']==d['post']['pages']
    row=dict(id=d['id'],pid=p['pid'],start_pos=start,end_pos=end,tag=d['id'].split('-')[0],arm=d['arm'],utc=p['utc'],
             wall_s=p['wall_s'],pre=mask['resident']/mask['pages'],post=p['post']['fraction'],
             missing_source_bytes=mask['missing_bytes'],missing_spans=mask['missing_spans'],
             short_spans=mask['short_spans'],max_span_pages=mask['max_span_pages'],
             drift_pages=mask['resident']-d['post']['resident'],
             peak_MiB=p['after']['VmHWM_KiB']/1024,anon_end_MiB=p['after']['RssAnon_KiB']/1024,
             file_end_MiB=p['after']['RssFile_KiB']/1024,**p['delta'],**p['work'])
    row.update({k:p['utxo'][k] for k in ('height','bestblock','txouts','hash_serialized_3','total_amount')})
    row['guest_mean_read_B']=row['device_read_bytes']/row['device_reads'] if row['device_reads'] else ''
    for k in ('wall_s','cpu_s','user_s','system_s','read_bytes','write_bytes','device_reads','device_read_bytes'):
        row['combined_'+k]=row[k]+(d if k=='wall_s' else d['delta'])[k]
    return row
