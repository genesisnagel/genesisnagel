const assert = require('node:assert/strict')
const page = require('node:fs').readFileSync(process.argv[2] || 'index.html','utf8')
const script = page.split('<script>')[1].split('</script>')[0]
const inputs = [{}, {}, {}], output = {}
let change
require('node:vm').runInNewContext(script, {document:{
  querySelectorAll: () => inputs, querySelector: () => output,
  addEventListener: (_, fn) => { change = fn }
}})
for (let i=0;i<8;i++){
  inputs.forEach((item,j) => item.checked = Boolean(i & (1<<j)))
  change()
  assert.match(output.textContent, [/hidden/,/ignore/,/hidden/,/gone/,/hidden/,/ignore/,/hidden/,/still choose/][i])
}
console.log('All eight combinations passed')
