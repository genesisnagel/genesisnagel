const assert = require('node:assert/strict')
const frame = require('./geometry.js')
for (let x=0; x<=100; x++) for (let y=0; y<=100; y++) {
  const {left, top, poster, banner} = frame(x,y)
  assert(left>=0 && left+640<=1200 && top>=0 && top+600<=800)
  assert.equal(poster, x>=55)
  assert.equal(banner, y>=45)
  if (left>0 && left<560) assert.equal(left+320,12*x)
  if (top>0 && top<200) assert.equal(top+300,8*y)
}
assert.deepEqual(frame(50,50),{left:280,top:100,poster:false,banner:true})
assert.deepEqual(frame(100,0),{left:560,top:0,poster:true,banner:false})
