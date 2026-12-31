const {best,scores,matrix}=require('./game.js')
const assert=require('node:assert/strict')
assert.deepEqual(matrix,[[0,3,-2],[-3,0,6],[2,-6,0]])
let states=[[0,0,0]]
for(let n=1;n<=33;n++){
  const next=new Map()
  for(const v of states) for(const row of matrix){
    const w=v.map((x,i)=>x+row[i])
    next.set(String(w),w)
  }
  states=[...next.values()]
  const f=Math.max(...states.map(w=>Math.min(...w)))
  const r=best(n)
  assert.equal(r.floor,f)
  assert.equal(f===0,n%11===0)
  assert.equal(r.bags.length,states.filter(w=>Math.min(...w)===f).length)
  for(const b of r.bags) assert.equal(Math.min(...scores(b)),f)
}
console.log('All 33 sizes match reachable scores')
