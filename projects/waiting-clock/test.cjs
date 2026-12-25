const {area,moves}=require('./clock');
const assert=require('node:assert/strict');
function midpoint(gaps){
  let total=0;
  for(const gap of gaps) for(let t=.5;t<gap;t++) total+=gap-t;
  return total/60;
}
let count=0, stuck=0;
for(let a=1;a<=57;a++) for(let b=1;b<59-a;b++) for(let c=1;c<60-a-b;c++){
  const g=[a,b,c,60-a-b-c];
  assert.equal(midpoint(g),area(g)/120);
  const options=moves(g);
  assert.equal(options.length,116);
  const best=options[0].gain;
  assert.equal(best,Math.max(...g.map((v,i)=>Math.floor((v-g[(i+3)%4])**2/2))));
  if(best===0 && area(g)>900) { stuck++; console.log(g); }
  for(const {i,d,next,gain} of options){
    assert(next.every(x=>x>0));
    assert.equal(next.reduce((x,y)=>x+y),60);
    assert.equal(next[i],g[i]-d);
    assert.equal(next[(i+3)%4],g[(i+3)%4]+d);
    assert(gain<=best);
  }
  count++;
}
assert.equal(count,32509);
assert.equal(stuck,4);
assert.equal(midpoint([5,25,5,25]),1300/120);
assert.equal(moves([5,25,5,25])[0].gain,200);
console.log(count,'gap patterns checked');
