"""Report attributed and whole-device traffic, including shutdown. Read-only source rows."""
from collections import defaultdict
from statistics import median
from audit import read, res, table

def aggregate(ps):
    def med(f):return median(f(p) for p in ps)
    def delta(k):return med(lambda p:p['delta'][k]) if all(k in p['delta'] for p in ps) else None
    def through(k):return med(lambda p:p['guest_stopped'][k]-p['guest_before_start'][k])
    fields='db_gets db_hits db_key_bytes db_value_bytes db_batches db_batch_bytes map_bytes pread_bytes append_bytes table_bytes amplification read_bytes write_bytes device_read_bytes device_write_bytes device_reads major minor user_s system_s cpu_s'.split()
    return {**{k:delta(k) for k in fields},'through_stop_guest_read_bytes':through('device_read_bytes'),
            'through_stop_guest_write_bytes':through('device_write_bytes'),
            'sum_timed_stages_s':med(lambda p:p['startup_s']+p['wall_s']+p['stop_s']),
            'db_start':med(lambda p:p['db_start']),'db_end':med(lambda p:p['db_end']),
            'db_delta':med(lambda p:p['db_end']-p['db_start']),
            'replay_compactions':med(lambda p:p['work']['compactions_finished']),
            'through_stop_compactions':med(lambda p:p['work_all']['compactions_finished']),
            'through_stop_batches':med(lambda p:p['work_all']['batch_flushes'])}
def main():
    groups=defaultdict(list)
    for f in sorted(res.glob('trials/*/result.json')):
        p=read(f)
        tag=p['id'].split('-')[0]
        if tag in {'preflight','squeeze'}:continue
        if tag in {'rep1','rep2','rep3','rep4','rep5'}:tag='rep'
        groups[tag,p['arm']].append(p)
    rows=[]
    for (tag,arm),ps in sorted(groups.items()):
        p=ps[0]
        assert len({(x['blocks'],x['condition'],x['dbcache'],x['ballast_mib']) for x in ps})==1
        rows.append(dict(tag=tag,arm=arm,n=len(ps),blocks=p['blocks'],dbcache=p['dbcache'],state=p['condition'],ballast_mib=p['ballast_mib'],**aggregate(ps)))
    table(rows,res/'io.csv')
    md=['# Storage and deferred work','',
        'The rep rows give medians over the five alternating quiet rounds. Other groups show individual checked measurements. The two initial pilots are in runs.csv only for this analysis. Through-stop counters begin after cache conditioning and include launch, sample collection, replay, diagnostics and clean shutdown. They exclude the restart hash. Device writeback can finish later. Blank measurements are unavailable. All display units below use decimal multiples.','',
        '## Application and table operations','',
        'Probes counted requests at specific LevelDB call sites. Key and value bytes cover successful and attempted snapshot DB lookups as defined in the measurement notes. Table and append bytes span LevelDB stores. Slice requests can include repeated metadata reads. The ratio divides process-attributed storage bytes by requested table bytes.','',
        '| Group | Build | Gets | Keys MB | Values MB | Batches | Batch MB | Mapped MB | pread MB | Append MB | Read ratio |',
        '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in rows:
        if r['db_gets'] is None:continue
        md.append(f"| {r['tag']} | {r['arm']} | {r['db_gets']:,.0f} | {r['db_key_bytes']/1e6:.3f} | {r['db_value_bytes']/1e6:.3f} | {r['db_batches']} | {r['db_batch_bytes']/1e6:.3f} | {r['map_bytes']/1e6:.2f} | {r['pread_bytes']/1e6:.2f} | {r['append_bytes']/1e6:.2f} | {r['amplification']:.2f}× |")
    md+=['','## Bytes attributed to the node and guest','',
         '| Group | Build | Process read GB | Guest read GB | Process write MB | Guest write MB | Guest read GB through stop | Guest write MB through stop | DB growth MB | Compactions in replay / through stop |',
         '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for r in rows:
        md.append(f"| {r['tag']} | {r['arm']} | {r['read_bytes']/1e9:.4f} | {r['device_read_bytes']/1e9:.4f} | {r['write_bytes']/1e6:.3f} | {r['device_write_bytes']/1e6:.3f} | {r['through_stop_guest_read_bytes']/1e9:.3f} | {r['through_stop_guest_write_bytes']/1e6:.2f} | {r['db_delta']/1e6:.2f} | {r['replay_compactions']} / {r['through_stop_compactions']} |")
    (res/'io.md').write_text('\n'.join(md)+'\n')
if __name__=='__main__':main()
