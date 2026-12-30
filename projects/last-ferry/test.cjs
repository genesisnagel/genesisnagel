const {plan,times}=require('./policy.js')
const assert=require('node:assert/strict')
// Enumerate policies by their four actual finish times, without recursion.
for(let f=0;f<=15;f++)for(let b=0;b<=15;b++){
 const roads=[0,1,2].map(i=>times.map(row=>row[i]))
 const scores=roads.map(r=>Math.max(...r))
 for(const [first,second,order] of [[f,b,[0,1,2,3]],[b,f,[0,2,1,3]]]){
   const actions=[...roads,times.map(row=>second+Math.min(...row))]
   const totals=[]
   for(const left of actions)for(const right of actions)
     totals.push(first+Math.max(left[order[0]],left[order[1]],right[order[2]],right[order[3]]))
   scores.push(Math.min(...totals))
 }
 const p=plan([f,b])
 assert.deepEqual(p.choices.map(c=>c.time),scores)
 assert.equal(p.time,Math.min(...scores))
}
