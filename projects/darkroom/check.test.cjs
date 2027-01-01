const assert=require('node:assert/strict')
const {groups,plan}=require('./plan')
function possible(xs,n){
  if(xs.length>2**n)return false
  if(xs.length<=1)return true
  for(let b=1;b<512;b*=2)
    if(possible(xs.filter(x=>x&b),n-1)&&possible(xs.filter(x=>!(x&b)),n-1))return true
  return false
}
let seen=new Set()
for(const [key,xs] of Object.entries(groups)){
  for(const x of xs){
    seen.add(x)
    const count=m=>(x&m).toString(2).split('1').length-1
    assert.equal([7,56,448,73,146,292].map(count).join(''),key)
  }
  const {cost,fixed}=plan(xs)
  assert(possible(xs,cost))
  assert(!possible(xs,cost-1))
  const differences=xs.flatMap((x,i)=>xs.slice(i+1).map(y=>x^y))
  const distinguishes=m=>differences.every(d=>d&m)
  assert(distinguishes(fixed.reduce((m,i)=>m|1<<i,0)))
  for(let m=0;m<512;m++)if(distinguishes(m))assert(m.toString(2).split('1').length-1>=fixed.length)
}
assert.equal(seen.size,512)
assert.equal(plan(groups['111111']).fixed.length,4)
