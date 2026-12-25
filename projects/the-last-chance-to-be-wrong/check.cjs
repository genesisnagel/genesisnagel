const assert = require('node:assert/strict')
const page = require('node:fs').readFileSync(process.argv[2] || 'index.html','utf8')
const output = {}
let update
const slider = {value:10, addEventListener(event,fn){assert.equal(event,'input'); update=fn}}
require('node:vm').runInNewContext(page.split('<script>')[1].split('</script>')[0],{
  document:{querySelector: key => key === '#count' ? slider : output}
})
assert.match(output.textContent,/5.63%.*54.55%/)
let constant=1, falling=1
const label = x => x<0.0001 ? 'below 0.01%' : (x*100).toFixed(2)+'%'
for(let n=1;n<=100;n++){
  slider.value=n
  update()
  constant*=0.75
  falling*=1-1/(n+1)**2
  assert.ok(output.textContent.includes('Constant risk gives '+label(constant)))
  assert.ok(output.textContent.includes('Falling risk gives '+label(falling)))
}
console.log('100 survival comparisons passed')
