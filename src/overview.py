"""Sustained comparison, with the initial 36 blocks split from the remaining 252."""
from collections import defaultdict
from audit import res, read, table

def main():
    paired=defaultdict(dict)
    for f in sorted(res.glob('trials/*/result.json')):
        p=read(f)
        if p['blocks']!=288:continue
        key=(p['dbcache'],p['condition'],p['ballast_mib'],p['id'].split('-')[0],p['trial'])
        paired[key][p['arm']]=p
    rows=[]
    md=['# Sustained mainnet comparisons','',
        'Each row compares two independent 288-block replays from the same closed fixture. Order is chronological within the pair. Positive savings mean lower values with the candidate. Guest residency refers to the original table files at the start of the measured interval. A few KiB of reads can round to zero. Full integer counters and exact times are in runs.csv. These rows are single pairs. The first 36 blocks are included in the total.','',
        '| Cache MiB | State | Control → candidate, in run order | Stock s | Test s | Saved s | Time saved | Process GB, stock → test | Read saved | CPU saved | RSS saved |',
        '|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    def key(k):
        c,t,b,tag,n=k
        return (int(c) if c.isdigit() else 1025,t,b,tag,n)
    for (cache,condition,ballast,tag,trial),group in sorted(paired.items(),key=lambda i:key(i[0])):
        base=group.get('stock')
        if not base:continue
        for arm,p in group.items():
            if arm=='stock':continue
            a,b=base['delta'],p['delta']
            order=' → '.join(r['arm'] for r in sorted([p,base],key=lambda z:z['utc']))
            row=dict(tag=tag,trial=trial,cache=cache,condition=condition,ballast_mib=ballast,order=order,arm=arm,
                stock_id=base['id'],candidate_id=p['id'])
            for name,r in [('master',base),('test',p)]:
                row.update({name+'_'+k:v for k,v in {
                  'wall_s':r['wall_s'],'first36_s':r['elapsed_per_block'][35],
                  'last252_s':r['wall_s']-r['elapsed_per_block'][35],
                  'read_GB':r['delta']['read_bytes']/1e9,'guest_GB':r['delta']['device_read_bytes']/1e9,
                  'cpu_s':r['delta']['cpu_s'],'rss_MiB':r['after']['VmHWM_KiB']/1024,
                  'resident_pct':r['pre']['fraction']*100,
                  'peak_before_KiB':r['before']['VmHWM_KiB'],
                  'compactions':r['work']['compactions_finished'],'batches':r['work']['batch_flushes'],
                  'coins_db_MiB':r['start_states']['chainstates'][-1]['coins_db_cache_bytes']/2**20,
                  'coins_tip_MiB':r['start_states']['chainstates'][-1]['coins_tip_cache_bytes']/2**20,
                  'stop_s':r['stop_s'],'db_growth_MB':(r['db_end']-r['db_start'])/1e6,
                }.items()})
            for k in ['wall_s','first36_s','last252_s','cpu_s','rss_MiB','read_GB','guest_GB']:
                x=row['master_'+k]
                y=row['test_'+k]
                row[k+'_saved']=x-y
                row[k+'_saved_pct']=100*(1-y/x) if x else None
            def pct(k):
                value=row[k+'_saved_pct']
                return f'{value:+.1f}%' if value is not None else '—'
            temp=condition+(f' + {ballast} MiB' if ballast else '')
            read_saved=pct('read_GB') if max(a['read_bytes'],b['read_bytes'])>=1000000 else 'low I/O'
            md.append(f"| {cache} | {temp} | {order} | {base['wall_s']:.2f} | {p['wall_s']:.2f} | {row['wall_s_saved']:+.2f} | {pct('wall_s')} | {row['master_read_GB']:.3f} → {row['test_read_GB']:.3f} | {read_saved} | {pct('cpu_s')} | {pct('rss_MiB')} |")
            rows.append(row)
    md+=['','## Earlier versus later blocks','',
        '| Group | Cache | State | Test | First 36 s, stock → test | Remaining 252 s, stock → test | Timed compactions, stock → test | Timed batch flushes, stock → test |',
        '|---|---:|---|---|---:|---:|---:|---:|']
    for row in rows:
        def pair(k,fmt='.2f'):
            return format(row['master_'+k],fmt)+' → '+format(row['test_'+k],fmt)
        md.append(f"| {row['tag']} | {row['cache']} | {row['condition']} | {row['arm']} | {pair('first36_s')} | {pair('last252_s')} | {pair('compactions','d')} | {pair('batches','d')} |")
    if rows:
        table(rows,res/'sustained.csv')
        (res/'sustained.md').write_text('\n'.join(md)+'\n')
if __name__=='__main__':main()
