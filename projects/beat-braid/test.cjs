const assert = require('node:assert/strict')
const braid = require('./grid.js')
for(let a=1;a<=12;a++) for(let b=1;b<=12;b++){
  const ticks = braid(a,b)
  const times = count => Array.from({length:count},(_,i)=>i/count)
  const all = new Set([...times(a),...times(b)])
  assert.equal(ticks.filter(([x,y])=>x||y).length,all.size)
  for(const [k,count] of [a,b].entries())
    assert.deepEqual(ticks.flatMap((row,i)=>row[k]?[i/ticks.length]:[]),times(count))
  assert.ok(ticks.length<=132)
}
assert.equal(braid(3,4).length,12)
