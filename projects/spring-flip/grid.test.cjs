// Nova Nagel. Check the two eigenvalues independently via the symmetric matrix.
const S=require('./core'),assert=require('node:assert/strict')
function verify(k,l,t){
  const slow=(k+2*l-Math.hypot(k,2*l))/2
  assert(Math.abs(slow*(t/100)**2-4*Math.PI**2)<1e-8)
  assert(k>0&&l>0)
}
for(let t=70;t<=160;t++)for(let u=68;u<=162;u++){
  const p=S.inverse({m:1,M:1,Ta:t/100,Tb:u/100})
  if(t*t>=2*u*u||u*u>=2*t*t)assert.equal(p.type,'none')
  else {verify(p.k1,p.k2,t);verify(p.k2,p.k1,u)}
}
