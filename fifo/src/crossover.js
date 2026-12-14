// Cumulative pressure measurements. Keep the scheduled exact-hint build fixed.
const checkpoints=@@STAGES@@;
const tracked={device_reads:'Guest read requests',read_bytes:'Process read bytes',cpu_s:'CPU seconds',system_s:'Kernel CPU seconds',wall_s:'Elapsed seconds'};
const linecolors=['#176a96','#ae450b'];
function traceChart(){
 const metric=$('evolution').value;
 const reference=checkpoints.filter(r=>r.arm==='fifo12');
 const lines=['fifo12defer','fifo12tidy'].map(arm=>checkpoints.filter(r=>r.arm===arm).map((r,i)=>{
   const v=+r[metric],base=+reference[i][metric];
   return {b:+r.blocks,delta:v-base,pct:100*(v/base-1)};
 }));
 const values=lines.flat().map(x=>x.pct);
 const min=Math.min(0,...values), max=Math.max(0,...values);
 const step=Math.max(0.05, Math.ceil((max-min)/6*10)/10);
 const low=Math.floor(min/step)*step, high=Math.max(low+step,Math.ceil(max/step)*step);
 const X=n=>84+(n-36)*860/252, Y=v=>26+(high-v)*230/(high-low);
 const sign=(v,d=2)=>(v>0?'+':'')+fmt(v,d);
 let markup='<svg role="img" aria-label="Percentage change from ordered precise reads" viewBox="0 0 990 308" width="100%" style="min-width:650px;display:block;font:14px system-ui" xmlns="http://www.w3.org/2000/svg">';
 for(let j=0;j<=Math.round((high-low)/step);j++){
   const v=low+j*step, zero=Math.abs(v)<1e-8;
   markup+='<path d="M84 '+Y(v)+'H944" stroke="'+(zero?'#41566b':'#dae3e9')+'" stroke-width="'+(zero?1.8:1)+'"/><text x="74" y="'+(Y(v)+5)+'" text-anchor="end" fill="#405a70">'+fmt(zero?0:v,1)+'%</text>';
 }
 for(const n of [36,72,108,144,192,240,288])markup+='<text x="'+X(n)+'" y="280" text-anchor="middle" fill="#405a70">'+n+'</text>';
 markup+='<text x="515" y="303" text-anchor="middle" fill="#405a70">Blocks validated</text>';
 lines.forEach((line,i)=>{
   const path=line.map((p,n)=>(n?'L':'M')+X(p.b)+','+Y(p.pct)).join(' ');
   markup+='<path d="'+path+'" stroke="'+linecolors[i]+'" stroke-width="2.2" fill="none" '+(i?'stroke-dasharray="7 4"':'')+'/>';
   for(const p of line)markup+='<circle cx="'+X(p.b)+'" cy="'+Y(p.pct)+'" r="'+(i?3:4.5)+'" stroke="'+linecolors[i]+'" stroke-width="1.7" fill="'+(i?linecolors[i]:'white')+'"><title>'+p.b+' blocks · '+(i?'After cleanup':'Original')+' · '+sign(p.pct)+'%</title></circle>';
 });
 $('curve').innerHTML=markup+'</svg>';
 const digits=metric.endsWith('_s')?2:0;
 $('exact').innerHTML=reference.map((q,i)=>'<tr><td>'+q.blocks+'</td><td>'+fmt(+q[metric],digits)+'</td>'+lines.map(line=>'<td>'+sign(line[i].delta,digits)+' ('+sign(line[i].pct)+'%)</td>').join('')+'</tr>').join('');
}
options('evolution',Object.entries(tracked),'device_reads');
$('evolution').onchange=traceChart;traceChart()
