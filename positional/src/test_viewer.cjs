// Exercise every combination without network access or a browser dependency.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict'), vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'..','report.html'),'utf8');
const targets={};
for(const id of ['workload','baseline','metric','bars','context','title','matrix','columns','rows','note','grouping','cache-grid','cache-reading']){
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
  const count=['warm','scan'].includes(workload.value)?4:8;
  assert.equal(baseline.options.length,4);
  assert(metric.options.length>=10);
  for(let b of baseline.options){
    baseline.value=b.value;
    baseline.onchange();
    for(let m of metric.options){
      metric.value=m.value;
      metric.onchange();
      assert.equal(targets.bars.innerHTML.match(/<tr /g).length,4);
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
assert.equal(workload.options.length,8);
assert(!html.includes('__RUNS__') && !/<script src=/.test(html));
console.log('Verified',num,'workload, metric and reference settings.');

const figures=[];
for(const group of targets.grouping.options){
  targets.grouping.value=group.value;
  targets.grouping.onchange();
  const chart=targets['cache-grid'].innerHTML;
  assert.equal(chart.match(/<tr /g).length,15);
  assert.equal(chart.match(/class="selected"/g).length,1);
  assert(!/NaN|Infinity|undefined/.test(chart));
  figures.push(targets['cache-reading'].textContent);
}
assert.equal(new Set(figures).size,4);
assert(!html.includes('__CAPACITY__'));
assert(figures[0].includes('16,329') && figures[0].includes('1,485'));
console.log('All four trace schedules and 15 cache limits verified.');
