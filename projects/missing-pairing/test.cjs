const assert = require('node:assert/strict');
const M = require('./model');

// Independently trace out the complement. Each computational basis
// string in this Bell product has amplitude 1/sqrt(2^n).
function checkState(p, l, r, bits) {
  const n=p.length, d=2**n;
  const groups=new Map(), rho=new Map();
  for(let x=0;x<d;x++) {
    const early=x.toString(2).padStart(n,'0');
    const late=p.map((_,i)=>early[p.indexOf(i+1)]).join('');
    const state=early+late, env=state.slice(0,l-1)+state.slice(r);
    if(!groups.has(env)) groups.set(env,[]);
    groups.get(env).push(state.slice(l-1,r));
  }
  for(const g of groups.values()) for(const i of g) for(const j of g) {
    if(!rho.has(i)) rho.set(i,new Map());
    const row=rho.get(i);
    row.set(j,(row.get(j)||0)+1/d);
  }
  const at=(i,j)=>rho.get(i).get(j)||0;
  const keys=[...rho.keys()];
  assert.equal(keys.reduce((v,i)=>v+at(i,i),0),1);
  for(const i of keys) for(const j of keys)
    assert.equal(keys.reduce((v,k)=>v+at(i,k)*at(k,j),0),at(i,j)/2**bits);
}

// Independent depth-limited decision tree feasibility, with ordinary arrays.
function feasible(rows, depth, cache=new Map()) {
  if(rows.length<=1) return true;
  if(rows.length>3**depth) return false; // n<=5, at most 3 outcomes
  const key=depth+'|'+rows.join('/');
  if(cache.has(key)) return cache.get(key);
  const ok=rows[0].some((_,k)=>{
    const bins=[];
    for(const row of rows) (bins[row[k]]??=[]).push(row);
    const groups=bins.filter(Boolean).sort((a,b)=>b.length-a.length);
    return groups.length>1 && groups.every(g=>feasible(g,depth-1,cache));
  });
  cache.set(key,ok);
  return ok;
}

let total=0;
for(let n=1;n<=6;n++) {
  const perms=M.permutations(n), cells=M.probes(n);
  assert.equal(new Set(perms.map(String)).size,[1,1,2,6,24,120,720][n]);
  for(const p of perms) {
    total++;
    assert.deepEqual(M.recover(n,M.signature(p)),p);
    for(let k=0;k<=2*n;k++) assert.equal(M.entropy(p,1,k),Math.min(k,2*n-k));
    for(let l=1;l<=2*n;l++) for(let r=l;r<=2*n;r++) {
      const bits=M.entropy(p,l,r);
      if(n<=3) checkState(p,l,r,bits);
      const parity=(r-l+1)%2;
      for(const delta of [-.999,.999])
        assert.equal(2*Math.round((bits+delta-parity)/2)+parity,bits);
    }
  }
  for(const [a,b] of cells) {
    const [p,q]=M.twins(n,a,b);
    for(let l=1;l<=2*n;l++) for(let r=l;r<=2*n;r++)
      assert.equal(M.entropy(p,l,r)-M.entropy(q,l,r),l===a+1&&r===n+b?2:0);
  }
  if(n>5) continue;
  const e=M.solver(n), depth=e.solve(e.all).depth;
  assert.equal(depth,[0,0,1,3,5,8][n]);
  if(depth) assert.equal(feasible(e.signatures,depth-1),false);
  let worst=0;
  e.signatures.forEach((row,i)=>{
    let set=e.all, used=0;
    while(e.solve(set).depth) {
      const k=e.solve(set).probe;
      set &= e.masks[k].get(row[k]);
      assert(++used<=depth);
    }
    assert.equal(set,1n<<BigInt(i));
    worst=Math.max(worst,used);
  });
  assert.equal(worst,depth);
  console.log(n,'pairs, fixed',cells.length,'adaptive',worst);
}
console.log(total,'pairings checked');
