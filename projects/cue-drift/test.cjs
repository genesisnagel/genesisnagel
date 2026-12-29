const test = require('node:test')
const assert = require('node:assert/strict')
const timing = require('./timing.js')
test('middle, end and constant offset',()=>{
  assert.deepEqual(timing(10,12,110,108,60),{corrected:60,shifted:62,error:2})
  assert.equal(timing(10,12,110,108,110).error,4)
  assert.equal(timing(5,2,10,7,8).error,0)
})
test('stretch and millisecond boundaries',()=>{
  assert.equal(timing(0,0,1,3,.5).error,-1)
  assert.equal(timing(0,0,.001,86400,.001).corrected,86400)
})
test('reject bad anchors and extrapolation',()=>{
  for(const args of [[1,0,1,2,1],[0,2,1,1,1],[0,0,1,1,2],[0,0,1,1,NaN],[0,0,1,1,.0001]])
    assert.throws(()=>timing(...args))
})
