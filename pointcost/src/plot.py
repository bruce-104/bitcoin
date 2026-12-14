"""Optional descriptive plot. Run after tables.py using Matplotlib."""
import csv,statistics as st
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
out=Path(__file__).resolve().parents[1]/'results'
with (out/'runs.csv').open() as f:
    raw=[r for r in csv.DictReader(f) if r['mode']=='replay' and r['condition']=='cold'
         and r['blocks']=='288' and r['workers']=='8' and r['arm']!='pointtrace']
labels={'latest':'Unmodified master','point':'Precise point hint','defer':'Delayed 3 MiB','once':'First 2 MiB',
        'once3':'First 3 MiB','pairs':'Two-page alignment','fdhint':'Descriptor hint','plainread':'Conventional pread'}
ink='#162f43'
muted='#52697a'
accent='#006d61'
blue='#365cbb'
orange='#b74e1c'
colors={'latest':ink,'point':blue,'defer':accent,'plainread':orange,'pairs':orange}
fig=plt.figure(figsize=(13,6.6),facecolor='white')
fig.text(.042,.927,'What a lower request count costs',weight='bold',size=21,color=ink)
fig.text(.042,.869,'Cold validation of 288 mainnet blocks    /    Default database cache    /    Eight prevout workers',size=11,color=muted)
fig.text(.042,.781,'BUILD',size=9,weight='bold',color=muted)
fig.text(.232,.781,'RUNS',size=9,weight='bold',color=muted)
y0=.173
height=.58
for i,(arm,label) in enumerate(labels.items()):
    y=y0+height*(7.5-i)/8
    if i in (0,2,4,6):
        fig.add_artist(Rectangle((.036,y-height/16),.932,height/8,transform=fig.transFigure,
                        color='#e6f3f0' if i==2 else '#f2f5f8',zorder=-3,linewidth=0))
    fig.text(.043,y,label,size=11,color=colors.get(arm,ink),weight='bold' if i<=2 else 'normal',va='center')
    fig.text(.247,y,str(sum(r['arm']==arm for r in raw)),size=11,color=muted,ha='center',va='center')
cols=[('read_bytes',1e9,'Process reads',12.6,'GB'),('device_reads',1000,'Guest requests',650,'k'),('cpu_s',1,'Process CPU',205,'s')]
for j,(metric,scale,title,limit,unit) in enumerate(cols):
    x=.302+j*.229
    ax=fig.add_axes([x,y0,.144,height],facecolor='none')
    ax.set_xlim(0,limit)
    ax.set_ylim(-.5,7.5)
    ax.axis('off')
    fig.text(x,.781,title.upper(),size=9,weight='bold',color=muted)
    for i,arm in enumerate(labels):
        vals=[float(r[metric])/scale for r in raw if r['arm']==arm]
        med=st.median(vals)
        color=colors.get(arm,muted)
        y=7-i
        ax.barh(y,med,height=.28,color=color,alpha=.88,lw=0)
        if len(vals)>1:
            ax.plot([min(vals),max(vals)],[y,y],color=ink,lw=1.2)
            ax.plot([min(vals),max(vals)],[y,y],'|',color=ink,ms=8,mew=1.1)
        lab=(f'{med:.2f} GB' if j==0 else (f'{med:.1f}k' if j==1 else f'{med:.1f} s'))
        fig.text(x+.206,y0+height*(7.5-i)/8,lab,ha='right',va='center',size=10.5,color=ink)
    if j==0:
        target=st.median(float(r['read_bytes'])/1e9 for r in raw if r['arm']=='latest')/2
        ax.axvline(target,color='#9f480d',ls=(0,(2,2)),lw=1.4)
fig.text(.043,.102,'Bars show medians. Whiskers span observed values. The dashed line marks half of master’s read volume.',color=ink,size=10.2)
fig.text(.043,.052,'Guest requests include all virtual-disk activity. Single runs are screening results. Lower is better in all columns.',color=muted,size=10.2)
fig.savefig(out/'costs.png',dpi=155)
