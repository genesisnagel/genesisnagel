// Independent census using numeric mask order, graph traversal and all 81 bins.
const fs = require("node:fs"), assert = require("node:assert/strict");
const data = require("node:vm").runInNewContext(fs.readFileSync("twins.js","utf8")+"\ntwins");
const rows = fs.readFileSync("census.txt","utf8").trim().split("\n").slice(1);
assert.equal(rows.length,25);
const neighbors = Array.from({length:25},(_,i)=>{
  let m=0;
  for(let j=0;j<25;j++)
    if(Math.abs(i%5-j%5)+Math.abs(Math.floor(i/5)-Math.floor(j/5))===1) m |= 1<<j;
  return m;
});
function joined(mask) {
  let pending = mask & -mask;
  while(pending){
    const i = 31-Math.clz32(pending);
    mask ^= 1<<i;
    pending = (pending | neighbors[i]) & mask;
  }
  return !mask;
}
const counts = Buffer.alloc(81);
function signature(mask){
  counts.fill(0);
  for(let x=mask;x;x&=x-1){
    const i=31-Math.clz32(x & -x);
    for(let y=mask;y;y&=y-1){
      const j=31-Math.clz32(y & -y);
      counts[40+i%5-j%5+9*(Math.floor(i/5)-Math.floor(j/5))]++;
    }
  }
  return counts.toString("latin1");
}
function each(k,fn){
  // Next larger integer with the same population count.
  for(let m=(1<<k)-1;m<1<<25;){
    fn(m);
    const low=m & -m, next=m+low;
    m=next | (((next^m)>>>2)/low);
  }
}
let sum=0;
for(let k=1;k<=25;k++){
  const connected=new Set(), shared=new Set();
  let total=0, whole=0;
  each(k,m=>{
    total++;
    if(joined(m)){whole++;connected.add(signature(m));}
  });
  each(k,m=>{
    if(joined(m))return;
    const s=signature(m);
    if(connected.has(s)) shared.add(s);
  });
  assert.deepEqual(rows[k-1].split(" ").slice(0,4).map(Number),[k,total,whole,shared.size]);
  for(const [n,a,b] of data) if(n===k){
    assert(a>0 && b>0 && a<1<<25 && b<1<<25 && joined(a) && !joined(b));
    assert.equal(signature(a),signature(b));
    assert(shared.delete(signature(a)));
  }
  assert.equal(shared.size,0);
  sum+=total;
  console.log(k,total,whole);
}
assert.equal(sum,2**25-1);
assert.equal(data.length,36);
