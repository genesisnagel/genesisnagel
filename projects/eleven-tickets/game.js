const dice = [[1,1,7,8,9,10],[2,4,6,7,7,10],[2,2,3,5,10,10]]
const matrix = dice.map(d => dice.map(e =>
  d.flatMap(x => e.map(y => Math.sign(x-y))).reduce((a,b)=>a+b)))
function scores(bag) {
  return dice.map((_,j)=>bag.reduce((s,n,i)=>s+n*matrix[i][j],0))
}
function best(n) {
  let floor = -Infinity, bags = []
  for(let a=0;a<=n;a++) for(let b=0;b<=n-a;b++){
    const bag=[a,b,n-a-b], v=Math.min(...scores(bag))
    if(v>floor) {floor=v; bags=[]}
    if(v===floor) bags.push(bag)
  }
  return {floor,bags}
}
if(typeof module!=='undefined') module.exports={best,scores,dice,matrix}
