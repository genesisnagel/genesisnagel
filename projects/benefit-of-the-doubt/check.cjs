const assert = require('node:assert/strict')
const page = require('node:fs').readFileSync(process.argv[2] || 'index.html','utf8')
const inputs = [...page.matchAll(/type="checkbox"/g)].map(()=>({checked:false}))
assert.equal(inputs.length,3)
const output = {}
let update
require('node:vm').runInNewContext(page.split('<script>')[1].split('</script>')[0], {document:{
  querySelectorAll:()=>inputs, querySelector:()=>output,
  addEventListener(event,fn){ assert.equal(event,'change'); update=fn }
}})
assert.match(output.textContent,/symmetric/)
for(let n=7;n>=0;n--){
  inputs.forEach((box,i)=>box.checked=!!(n & (1<<i)))
  update()
  const text=output.textContent
  assert.equal(text.includes('symmetric'),n===0)
  const tests=['affiliation','attentiveness','disagreement']
  tests.forEach((key,i)=>assert.equal(text.includes(key),inputs[i].checked))
}
console.log('Eight evidence combinations passed')
