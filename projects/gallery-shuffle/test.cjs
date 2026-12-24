const {score,survey,winners} = require('./scores');
const assert = require('node:assert/strict');
const rows = survey();
assert.equal(rows.length,120);
assert.equal(new Set(rows.map(r=>r.order.join())).size,120);
for (const {order,intact,loans,worst} of rows) {
  assert.deepEqual([...order].sort(),[1,2,3,4,5]);
  const [a,b,c,d,e] = order;
  const B = d+2*e-b-2*a;
  assert.equal(intact,Math.abs(B));
  assert.equal(worst,Math.max(B+Math.max(2*a,b), Math.max(d,2*e)-B));
  loans.forEach((value,i)=>{
    const p = order.slice();
    p[i]=0;
    assert.equal(value,Math.abs(2*(p[4]-p[0])+p[3]-p[1]));
  });
  const mirror = score([...order].reverse());
  assert.equal(mirror.intact,intact);
  assert.deepEqual(mirror.loans.reverse(),loans);
  assert.equal(mirror.worst,worst);
}
const perfect = winners(rows,'intact'), safe = winners(rows,'worst');
assert.equal(perfect.length,6);
assert.equal(safe.length,4);
assert.equal(safe[0].worst,5);
assert.equal(perfect.filter(r=>safe.includes(r)).length,2);
assert.equal(Math.max(...perfect.map(r=>r.worst)),10);
console.log('120 arrangements, 600 loans, mirror and extreme-value checks passed');
