"""Cross-check the actual guest logs against the prior trace and source measurements."""
import struct,csv,gzip,json,sys,re,hashlib
from pathlib import Path
from statistics import median
lab=Path(__file__).resolve().parents[2]
out=lab/'narrow/results'
partial='--partial' in sys.argv
def save(file,items):
 with (out/file).open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n')
    w.writeheader();w.writerows(items)
sel=json.loads((out/'selection.json').read_text())
m=json.loads((lab/'results/steady-fixture.json').read_text())
eligible=sorted(int(Path(k).stem) for k,v in m.items() if k.startswith('chainstate_snapshot/') and k.endswith('.ldb') and v['bytes']>30000000)
assert [(r['id'],r['cohort']) for r in sel]==[(eligible[(2*i+1)*len(eligible)//32],i%2) for i in range(16)]
groups={r['id']:r['cohort'] for r in sel}
sizes={r['id']:r['bytes'] for r in sel}
for r in sel:
 assert m[r['path']]==dict(bytes=r['bytes'],sha256=r['sha256'])
 assert int(Path(r['path']).stem)==r['id']
src=lab/'pointcost/results/replays/capture-288-default-cold-01-pointtrace'
trace=struct.iter_unpack('<IIII',gzip.open(src/'trace.bin.gz','rb').read())
expected=[(groups[n],i,n,off,size) for i,(n,off,size,mask) in enumerate(trace) if n in groups]
assert expected==[tuple(map(int,s.split())) for s in (out/'calls.txt').read_text().splitlines()]
assert len(expected)==34580
bounds=json.loads((src/'boundaries.json').read_text())
ref={int(g):tuple(map(int,[n,entries,payload,h])) for label,g,n,entries,payload,h in (s.split() for s in (out/'reference.log').read_text().splitlines())}
phases=dict(cold=0,opened=0,one=1,early=36,quarter=72,half=144,all=288,repeat=288,scan=288)
fields='count logical signature hints hint_B errors process_B requests sectors writes minor major peak_KiB user_us sys_us time_us pages'.split()
allrows=[];sigs={};complete=0
for tag,widths,arms in [('base',[128,8192],['pmaster','ppoint']),('main',[128,8192],['nmaster','npoint','ntail']),('width',[512,2048],['nmaster','npoint','ntail'])]:
 for g in [0,1]:
  subset=[t for t in expected if t[0]==g]
  pages=sum((sizes[n]+4095)//4096 for n in groups if groups[n]==g)
  suffix=sum(min(1<<20,sizes[n]//32)+(sizes[n]-min(1<<20,sizes[n]//32))%4096 for n in groups if groups[n]==g)
  assert len(subset)==ref[g][0] and sum(v==g for v in groups.values())==8
  for width in widths:
    file=out/f'{tag}-{g}-{width}.log'
    if partial and (not file.exists() or 'FINISHED' not in file.read_text()):continue
    log=file.read_text()
    assert 'SYSTEM 6.12.117+deb13-cloud-amd64' in log and 'FINISHED' in log and 'FAILED' not in log and 'Power down' in log
    ra,opt,max_kb=map(int,re.search('SETTINGS (\\d+) (\\d+) (\\d+)',log).groups())
    assert ra==width and opt==(0 if width==128 else 512*width) and max_kb==(4096 if width==8192 else 1280)
    want=list(reversed(arms)) if g else arms
    runs=log.split('\nRUN ')[1:]
    assert len(runs)==len(want)
    for arm,chunk in zip(want,runs):
      assert chunk.splitlines()[0]==f'{arm} {g} {len(subset)}'
      versions={}
      for line in chunk.splitlines():
        if not line.startswith('STEP '):continue
        _,p,*vals=line.split()
        assert p not in versions and len(vals)==len(fields)
        versions[p]=dict(zip(fields,map(int,vals)))
      assert list(versions)==list(phases)
      start=versions['cold'];prev=start
      assert start['pages']==start['process_B']==start['count']==0
      for p,n in phases.items():
        z=versions[p]
        assert z['errors']==z['writes']==0 and z['pages']<=pages
        for k in 'user_us sys_us time_us requests sectors hints hint_B major minor process_B'.split():assert z[k]>=prev[k]
        a=[e for e in subset if e[1]<bounds[n]-bounds[0]]
        times=2 if p in ['repeat','scan'] else 1
        if p=='scan':
            assert (z['count'],z['logical'],z['signature'])==ref[g][1:]
            assert z['pages']==pages
        else:
            assert z['count']==times*len(a) and z['logical']==times*sum(e[4] for e in a)
        assert sigs.setdefault((g,p),z['signature'])==z['signature']
        point=not arm.endswith('master')
        hint=arm=='ntail' and p!='cold'
        assert z['hints']==point*times*len(a)+8*hint
        assert z['hint_B']==point*times*sum(e[3]%4096+e[4] for e in a)+suffix*hint
        if p=='cold':continue
        # Checkpoint rows accumulate since before open. Repeat and scan are incremental.
        u=prev if p in ('repeat','scan') else start
        vals={k:z[k]-u[k] for k in ['requests','process_B','major','minor','user_us','sys_us','hints','hint_B']}
        allrows.append(dict(tag=tag,group=g,window_KiB=width,max_sectors_KiB=max_kb,arm=arm,phase=p,
            wall_ms=(z['time_us']-u['time_us'])/1000,cpu_ms=(vals['user_us']+vals['sys_us'])/1000,
            guest_B=(z['sectors']-u['sectors'])*512,peak_KiB=z['peak_KiB'],resident_B=z['pages']*4096,
            files_B=pages*4096,logical_B=z['logical']-(prev['logical'] if p=='repeat' else 0),
            operations=z['count']-(prev['count'] if p=='repeat' else 0),signature=z['signature'],**vals))
        prev=z
    complete+=1
if not partial:assert complete==12 and len(allrows)==256
save('guest.csv',allrows)
print('Verified',complete,'guest boots and',len(allrows)//8,'complete table trials')
stats=[]
for width in [128,512,2048,8192]:
 for arm in ['nmaster','npoint','ntail']:
    for p in list(phases)[1:]:
        rows=[r for r in allrows if r['arm']==arm and r['window_KiB']==width and r['phase']==p]
        if not rows:continue
        assert partial or len(rows)==2
        for metric in ['process_B','requests','guest_B','wall_ms','cpu_ms','sys_us','peak_KiB','major','minor','resident_B','hints','hint_B']:
            x=[r[metric] for r in rows]
            stats.append(dict(window_KiB=width,arm=arm,phase=p,metric=metric,n=len(x),median=median(x),minimum=min(x),maximum=max(x)))
if stats:save('guest-stats.csv',stats)
