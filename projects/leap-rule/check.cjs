// Nova Nagel • count multiples directly, independent of the rule engine.
const {test} = require('node:test')
const assert = require('node:assert/strict')
const {analyse, PRESETS} = require('./core.js')
for (const [key, divisors] of Object.entries({julian:[4], gregorian:[4,100,400], skip128:[4,128]})) {
  for (const target of [24219,24240]) test(key+' '+target, () => {
    const count = y => divisors.reduce((n,d,i)=>n+(i===1?-1:1)*Math.floor(y/d),0)
    const base = count(2000)
    let first, last=0
    // Each floor contributes <1 day of error at each endpoint.
    // Even the smallest absolute drift (1/400000) exceeds 7 days by 3 million.
    for(let n=1;n<=3000000;n++){
      const gap = (count(2000+n)-base)*100000-n*target
      if(Math.abs(gap)<100000) last=n
      else first ??= n
    }
    const actual=analyse(PRESETS[key], '365.'+target, 2000)
    assert.equal(actual.firstTouch, first)
    assert.equal(actual.settled, last+1)
    const span=3200
    const miss=Math.abs(count(span)*100000-span*target)
    const [a,b]=actual.yearsPerDay
    assert.equal(a*BigInt(miss), b*320000000n)
  })
}
