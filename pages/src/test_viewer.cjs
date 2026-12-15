// Exercise every combination without network access or a browser dependency.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict'), vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'..','report.html'),'utf8');
const targets={};
for(const id of ['workload','baseline','metric','bars','context','title','matrix','outcomes','plot','legend','rows','detail']){
  assert(html.includes('id="'+id+'"'));
  targets[id]={replaceChildren(...options){this.options=options;this.value=options[0].value}};
}
const env={document:{getElementById:id=>targets[id]},Option:function(t,v){this.text=t;this.value=v;}};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],env);
let num=0;
const {baseline,workload,metric}=targets;
for(let w of workload.options){
  workload.value=w.value;
  workload.onchange();
  const count=workload.value==='warm'?4:8;
  for(let b of baseline.options){
    baseline.value=b.value;
    baseline.onchange();
    for(let m of metric.options){
      metric.value=m.value;
      metric.onchange();
      assert.equal(targets.bars.innerHTML.match(/<tr /g).length,4);
      assert.equal(targets.matrix.innerHTML.match(/<tr /g).length,4);
      assert.equal(targets.rows.innerHTML.match(/<tr /g).length,count);
      assert.equal(targets.plot.innerHTML.match(/<polyline/g).length,count);
      for(let item of Object.values(targets))assert(!/NaN|Infinity|undefined/.test((item.innerHTML||'')+(item.textContent||'')));
      assert(targets.title.textContent.includes(b.text));
      num++;
    }
  }
}
assert(!html.includes('__RUNS__') && !/<script src=/.test(html));
console.log('Verified',num,'workload, metric and reference settings.');
