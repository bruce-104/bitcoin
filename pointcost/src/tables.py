"""Before/after and raw observations. All deltas are candidate minus comparator."""
from check import res,records,table
from collections import defaultdict
import statistics as st
metrics='wall_s user_s system_s cpu_s read_bytes write_bytes device_reads device_read_bytes device_writes device_write_bytes device_busy_ms major minor peak_MiB anon_end_MiB file_end_MiB post cg_workingset_refault_file cg_pgscan cg_throttled_usec first36_s later_s startup_s stop_s db_change_B'.split()
def stats(groups,controls,stem):
    results=[]
    changes=[]
    for name,rs in groups.items():
        byarm=defaultdict(list)
        for r in rs:byarm[r['arm']].append(r)
        for arm,values in byarm.items():
            for field in metrics:
                vs=[float(r[field]) for r in values if r.get(field,'')!='']
                if not vs:continue
                med=st.median(vs)
                results.append(dict(cohort=name,arm=arm,metric=field,n=len(vs),median=med,
                       minimum=min(vs),maximum=max(vs),median_abs_dev=st.median(abs(v-med) for v in vs)))
                for base in controls:
                    if arm==base or base not in byarm:continue
                    xs=[float(r[field]) for r in byarm[base] if r.get(field,'')!='']
                    if not xs:continue
                    m=st.median(xs)
                    changes.append(dict(cohort=name,control=base,arm=arm,metric=field,baseline_n=len(xs),n=len(vs),
                        baseline=m,median=med,absolute=med-m,pct=100*(med/m-1) if m else ''))
    table(results,res/(stem+'medians.csv'))
    table(changes,res/(stem+'comparisons.csv'))

def groups(rows):
    by=defaultdict(list)
    for r in rows:
        if r['arm']=='pointtrace':continue
        if r['mode']!='replay':label=r['mode']+'-'+r['condition']
        elif int(r['blocks'])==36:label='pressure'
        elif r['condition']=='warm':label='warm'
        elif int(r['workers'])!=8:label='workers'+str(r['workers'])
        else:label='cold'
        by[label].append(r)
    return by

def matched(rows):
    # Prespecified same-tag controls only. No reuse of the earlier point in
    # "reference" as a within-group comparator for the "screen" experiments.
    pairs=[]
    for name,rs in groups(rows).items():
        for base in ('point','latest'):
            for candidate in ('point','defer','once3','fdhint'):
                if base==candidate:continue
                for row in rs:
                    if row['arm']!=candidate:continue
                    reference=[r for r in rs if r['arm']==base and row['tag']==r['tag']]
                    if not reference:continue
                    x=reference[0]
                    for metric in metrics:
                        if row.get(metric,'')=='' or x.get(metric,'')=='':continue
                        a,b=map(float,(x[metric],row[metric]))
                        pairs.append(dict(cohort=name,tag=row['tag'],control=base,arm=candidate,control_first=x['utc']<row['utc'],
                                     metric=metric,baseline=a,measured=b,absolute=b-a,pct=(b/a-1)*100 if a else ''))
    table(pairs,res/'matched.csv')
if __name__=='__main__':
    runs=records(res/'runs.csv')
    stats(groups(runs),['latest','point'],'')
    matched(runs)
    extra={'eight','sixteen','again','ordered'}
    tests=defaultdict(list)
    for r in records(res/'offsets.csv'):
        tests['depth' if r['arm'] in extra else 'offsets'].append(r)
    stats(tests,['exact','lead','adjacent','again','eight'],'offset-')
