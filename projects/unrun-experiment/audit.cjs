// Independent dynamic program. Add a single machine in every possible way.
// Limit singles to six because no further addition can lower them.
const assert=require('node:assert/strict'), {solve,witness}=require('./core.js')
const increments=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]]
  .map(([a,b,c])=>[a,b,c,a*b,b*c,a*c,b*(1-a)*(1-c)])
let states=new Map([['',[0,0,0,0,0,0,0]]])
for(let i=0;i<12;i++){
  const next=new Map()
  for(const s of states.values()) for(const v of increments){
    const t=v.map((x,j)=>x+s[j])
    if(Math.max(...t.slice(0,3))<=6) next.set(String(t),t)
  }
  states=next
}
const rows=[...states.values()].filter(r=>r.slice(0,3).every(x=>x===6))
const options=[undefined,0,1,2,3,4,5,6]
for(const ab of options) for(const bc of options) for(const ac of options){
  const d={n:12,a:6,b:6,c:6,ab,bc,ac}, s=solve(d)
  const possible=new Set(rows.filter(r=>[ab,bc,ac].every((x,i)=>x===undefined||x===r[i+3])).map(r=>r[6]))
  assert.equal(Boolean(s.error),possible.size===0)
  for(let x=0;x<=6;x++){
    assert.equal(x>=s.min&&x<=s.max,possible.has(x))
    const w=witness(d,x)
    assert.equal(Boolean(w),possible.has(x))
    if(w){
      assert.equal(w.reduce((a,b)=>a+b),12)
      const row=increments[0].map((_,i)=>w.reduce((a,b,j)=>a+b*increments[j][i],0))
      assert.ok([6,6,6,ab,bc,ac,x].every((v,i)=>v===undefined||v===row[i]))
    }
  }
}
console.log('512 evidence settings verified')
