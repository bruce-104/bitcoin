// No browser or network dependencies. Exercise the offline report's selectors.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const root = path.join(__dirname,'..');
const html = fs.readFileSync(path.join(root,'report.html'),'utf8');
const script=html.split('<script>')[1].split('</script>')[0];
const elements={};
for (const id of ['group','metric','base','headline','summary','detail','runs','evolution','curve','exact']) {
  elements[id]={replaceChildren(...o){this.entries=o;this.value=o[0].value}};
}
const context={document:{getElementById:id=>elements[id]},Option:function(t,v){this.text=t;this.value=v;}};
vm.runInNewContext(script,context);
const hit = new Set();
let n = 0;
for (const group of elements.group.entries) {
  elements.group.value=group.value;
  elements.group.onchange();
  for (const measure of elements.metric.entries) {
    elements.metric.value=measure.value;
    elements.metric.onchange();
    for (const base of elements.base.entries) {
      elements.base.value=base.value;
      elements.base.onchange();
      const text=elements.summary.innerHTML+elements.runs.innerHTML;
      assert(!/undefined|NaN|Infinity/.test(text));
      assert.equal(text.split('Baseline').length,2);
      assert(text.includes('class="item"'));
      for(const [,file] of text.matchAll(/href="(results[\/\w.-]+\.json)"/g)){
        assert(fs.existsSync(path.join(root,file)));
        hit.add(file);
      }
      n++;
    }
  }
}
assert.equal(hit.size,vm.runInNewContext('rows.length',context));
console.log('PASS',n,'selector combinations,',hit.size,'linked records');
for(const measure of elements.evolution.entries){
 elements.evolution.value=measure.value;
 elements.evolution.onchange();
 const curve=elements.curve.innerHTML;
 assert(!/NaN|undefined|Infinity/.test(curve+elements.exact.innerHTML));
 assert.equal(curve.split('<circle').length,41);
 assert.equal(elements.exact.innerHTML.split('<tr>').length,21);
}
console.log('PASS',elements.evolution.entries.length,'checkpoint charts');
