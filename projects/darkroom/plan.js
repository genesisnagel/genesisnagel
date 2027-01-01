// Nova Nagel
const cells=Array.from({length:9},(_,i)=>i)
const bit=(x,i)=>x>>i&1
function totals(x){
  const t=[0,0,0,0,0,0]
  for(const i of cells){
    t[Math.floor(i/3)]+=bit(x,i)
    t[3+i%3]+=bit(x,i)
  }
  return t.join('')
}
const groups={}
for(let x=0;x<512;x++) (groups[totals(x)]??=[]).push(x)
function plan(xs){
  if(xs.length===1)return {cost:0,fixed:[]}
  let cost=10,probe,fixed=cells
  for(const i of cells){
    const parts=[0,1].map(b=>xs.filter(x=>bit(x,i)===b))
    if(parts.some(p=>!p.length))continue
    const c=1+Math.max(...parts.map(p=>plan(p).cost))
    if(c<cost){cost=c;probe=i}
  }
  for(let mask=1;mask<512;mask++){
    const list=cells.filter(i=>bit(mask,i))
    if(list.length<fixed.length && new Set(xs.map(x=>x&mask)).size===xs.length)fixed=list
  }
  return {cost,probe,fixed}
}
if(typeof module==='object')module.exports={plan,groups,totals,bit}
