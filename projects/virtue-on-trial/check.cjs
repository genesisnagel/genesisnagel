const assert = require('node:assert/strict')
const page = require('node:fs').readFileSync(process.argv[2] || 'index.html','utf8')
const inputs = [...page.matchAll(/type="checkbox"/g)].map(()=>({checked:false}))
assert.equal(inputs.length,5)
const output = {}
let update
require('node:vm').runInNewContext(page.split('<script>')[1].split('</script>')[0], {document:{
  querySelectorAll:()=>inputs, querySelector:()=>output,
  addEventListener(event,fn){ assert.equal(event,'change'); update=fn }
}})
for(let n=0;n<32;n++){
  inputs.forEach((box,i)=>box.checked=!!(n & (1<<i)))
  update()
  // No combination of evidence moves the verdict. Only the classification does.
  assert.equal(output.textContent.includes('Verdict: sincere.'),inputs[4].checked)
  assert.equal(output.textContent.includes('for herself'),!inputs[4].checked)
}
const cited=new Set([...page.matchAll(/href="#n(\d+)"/g)].map(m=>m[1]))
const notes=new Set([...page.matchAll(/id="n(\d+)"/g)].map(m=>m[1]))
assert.deepEqual([...cited].sort(),[...notes].sort())
console.log('32 verdicts and '+notes.size+' notes passed')
