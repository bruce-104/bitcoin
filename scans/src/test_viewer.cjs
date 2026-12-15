// Exercise every combination without network access or a browser dependency.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict'), vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'..','report.html'),'utf8');
const targets={};
for(const id of ['workload','baseline','metric','bars','context','title','matrix','columns','rows','note']){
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
  const masked=/^(partial|cold-data|warm|seek)/.test(workload.value);
  const count=masked?25:(workload.value==='growth'?4:8);
  assert.equal(baseline.options.length,masked?5:4);
  assert(metric.options.length>=10);
  for(let b of baseline.options){
    baseline.value=b.value;
    baseline.onchange();
    for(let m of metric.options){
      metric.value=m.value;
      metric.onchange();
      assert.equal(targets.bars.innerHTML.match(/<tr /g).length,masked?5:4);
      assert.equal(targets.matrix.innerHTML.match(/<tr /g).length,metric.options.length);
      assert.equal(targets.rows.innerHTML.match(/<tr /g).length,count);
      assert.equal(targets.bars.innerHTML.match(/class="point"/g).length,count);
      assert(!targets.bars.innerHTML.includes('null'));
      for(let item of Object.values(targets))assert(!/NaN|Infinity|undefined/.test((item.innerHTML||'')+(item.textContent||'')));
      assert(targets.title.textContent.includes(b.text));
      num++;
    }
  }
}
assert.equal(workload.options.length,23);
assert(!html.includes('__RUNS__') && !/<script src=/.test(html));
console.log('Verified',num,'workload, metric and reference settings.');
