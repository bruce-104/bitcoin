"""Optional figure. Run after report.py, with Matplotlib available."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parents[1]/'results'
with (out/'progress.csv').open() as f: data=list(csv.DictReader(f))
def trace(tag,arm,n):
    rows=[r for r in data if r['id'].startswith(tag+'-') and r['id'].endswith('-'+arm)]
    assert len(rows)==n and int(rows[-1]['height'])==965000+n
    return [0]+[int(r['cumulative_reads'])/1e9 for r in rows]
ink='#152f43'
soft='#4d6275'
grey='#536677'
teal='#007769'
blue='#335ec0'
orange='#bf5113'
plt.rcParams.update({'font.family':'DejaVu Sans','axes.labelcolor':soft,'text.color':ink,
                     'xtick.color':soft,'ytick.color':soft,'font.size':11})
fig,axes=plt.subplots(1,2,figsize=(13.6,5.6),facecolor='white')
fig.subplots_adjust(left=.066,right=.966,top=.705,bottom=.19,wspace=.215)
fig.text(.019,.925,'When the read savings disappear',size=21,weight='bold')
fig.text(.019,.858,'Cumulative Linux process reads, in decimal GB, measured after each validated mainnet block',size=12,color=soft)
fig.text(.019,.043,'Diagnostic builds on one KVM guest   •   First block at height 965,001   •   The two panels use different scales   •   No physical-drive counters',color=soft,size=10)
for ax,n,yticks,xticks,title in [
    (axes[0],288,[0,3,6,9,12],[0,36,72,108,144,180,216,252,288],'Default cache, cold start'),
    (axes[1],36,[0,10,20,30,40],[0,6,12,18,24,30,36],'64 MiB cache, 8 GiB added pressure')]:
    ax.spines[:].set_visible(False)
    ax.set(yticks=yticks,xticks=xticks,xlim=(0,n),ylim=(0,yticks[-1]*1.055))
    ax.tick_params(axis='both',length=0,pad=6,labelsize=10)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#d3dfe5',linewidth=.8)
    ax.set_xlabel('Blocks validated',labelpad=9)
    ax.set_title(title,loc='left',fontsize=13,pad=14,weight='bold')
    def draw(tag,arm,color,style='-',w=2.6):
        y=trace(tag,arm,n)
        ax.plot(range(n+1),y,color=color,linestyle=style,lw=w,solid_capstyle='round')
        return y
    if n==288:
        skip=draw('observe','skip',grey,'-',4.3)
        guard=draw('observe','guardcount',orange,(0,(5,4)),2.5)
        hint=draw('backtrace','hint',teal)
        resident=draw('backtrace','residentcount',blue,(0,(3,1.6)))
        ax.text(280,11.84,'Skip and guard',ha='right',color=ink,weight='bold',size=10,
                bbox=dict(facecolor='white',edgecolor='none',pad=1))
        ax.plot(121,resident[121],'o',color=blue,markersize=4)
        ax.annotate('First skipped hints',xy=(121,resident[121]),xytext=(138,1.24),
                    arrowprops=dict(arrowstyle='-',color=blue),color=blue,size=10)
        ax.text(285,hint[-1]-.87,'Point',ha='right',color=teal,weight='bold',size=10)
        i=min(range(25,n-18),key=lambda j:abs(resident[j]-7))
        ax.annotate('Backoff',xy=(i,resident[i]),xytext=(max(18,i-78),7.75),
                    arrowprops=dict(arrowstyle='-',color=blue),size=10,weight='bold',color=blue)
    else:
        guard=draw('pressureobs','guardcount',orange)
        hint=draw('pressureobs','hint',teal,'-',4)
        resident=draw('pressureobs','residentcount',blue,(0,(3,2)),2.3)
        ax.text(35.5,guard[-1]-4,f'Guard   {guard[-1]:.2f} GB',ha='right',color=orange,weight='bold',size=10)
        ax.text(35.5,4.4,f'Point and backoff   {hint[-1]:.2f} GB',ha='right',color=ink,weight='bold',size=10)
fig.savefig(out/'read-paths.png',dpi=155,facecolor='white')
