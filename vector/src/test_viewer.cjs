// Exercise every control combination with no browser or network.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const page=fs.readFileSync(path.join(__dirname,'..','report.html'),'utf8');
const controls={};
for(const id of ['work','ref','metric','bars','raw','heading','note']){
  assert(page.includes('id="'+id+'"'));
  controls[id]={replaceChildren(...opts){this.options=opts;this.value=opts[0].value;}};
}
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0],
 {document:{getElementById:id=>controls[id]},Option:function(name,v){this.text=name;this.value=v;}});
let count=0;
const {work,ref,metric,bars,raw}=controls;
assert.equal(work.options.length,2);
for(const w of work.options){
  work.value=w.value;
  work.onchange();
  const n=3, size=work.value.includes("288")?3:2;
  assert.equal(ref.options.length,n);
  for(const r of ref.options){
    ref.value=r.value;
    ref.onchange();
    for(const m of metric.options){
      metric.value=m.value;
      metric.onchange();
      assert.equal(bars.innerHTML.match(/<tr /g).length,n);
      assert.equal(bars.innerHTML.match(/<b /g).length,size*n);
      assert.equal(raw.innerHTML.match(/<tr>/g).length,size*n);
      assert(!/undefined|NaN|Infinity/.test(bars.innerHTML+raw.innerHTML));
      count++;
    }
  }
}
console.log('Checked',count,'offline report configurations.');
