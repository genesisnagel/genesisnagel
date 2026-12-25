const assert = require('node:assert/strict')
const page = require('node:fs').readFileSync(process.argv[2] || 'index.html','utf8')
const script = page.split('<script>')[1].split('</script>')[0]
const select = {value: '60'}, output = {}
let change
require('node:vm').runInNewContext(script, {document:{
  querySelector: key => key === 'select' ? select : output,
  addEventListener: (event, fn) => { assert.equal(event,'change'); change = fn }
}})
const expected = {60:['10.00','10.00'],40:['15.00','10.20'],20:['30.00','10.42'],10:['60.00','10.53'],6:['100.00','10.57']}
const choices = [...page.matchAll(/<option>(\d+)<\/option>/g)].map(m=>m[1])
assert.equal(choices.length,5)
for (const n of choices) {
  select.value = n
  change()
  assert.deepEqual(output.textContent.match(/[\d.]+%/g), [expected[n][0]+'%', '10.00%', expected[n][1]+'%'])
}
console.log('All five lotteries passed')
