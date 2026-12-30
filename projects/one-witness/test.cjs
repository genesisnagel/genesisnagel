'use strict';
const test = require('node:test'), assert = require('node:assert/strict');
const S = require('./stemma.js');
let seed = 20261230; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647, pick = n => Math.floor(rnd() * n);
const near = (x, y, e = 1e-9) => assert.ok(Math.abs(x - y) < e, `${x} vs ${y}`);
// Independent check: write out every possible history and add up the ones that match.
function brute(t) {
  const n = t.parent.length, sum = [0, 0];
  for (let h = 0; h < 2 ** n; h++) {
    const s = i => h >> i & 1; let p = 1;
    for (let i = 0; i < n; i++) {
      if (t.read[i] !== null && t.read[i] !== s(i)) p = 0;
      if (i) { const x = s(t.parent[i]), y = s(i); p *= x === y ? 1 - (x ? t.r10 : t.r01) : (x ? t.r10 : t.r01); }
    }
    sum[s(0)] += p;
  }
  return sum[0] / (sum[0] + sum[1]);
}
function tree(n) {
  const order = [...Array(n).keys()].slice(1).sort(() => rnd() - .5), parent = Array(n).fill(-1), done = [0];
  for (const i of order) { parent[i] = done[pick(done.length)]; done.push(i); }
  return { parent, read: parent.map((_, i) => i && rnd() < .7 ? pick(2) : null), r01: .01 + rnd() * .45, r10: .01 + rnd() * .45 };
}
// 0 original, 1 alpha, 2 beta, 3-7 A-E copied from alpha, 8-9 F and G copied from the original. 0 = wept, 1 = slept.
const example = { parent: [-1, 0, 0, 1, 1, 1, 1, 1, 0, 0], read: [null, null, null, 1, 1, 1, 1, 1, 0, 0], r01: .05, r10: .05 };

test('worked example: two beat five', () => {
  const s = S.solve(example); near(s.p0, .95, 5e-4); near(s.p0, brute(example));
});
test('1,500 random trees agree with full enumeration', () => {
  for (let i = 0; i < 1500; i++) { const t = tree(2 + pick(8)); near(S.solve(t).p0, brute(t)); }
});
test('no branch ever exceeds one certain witness', () => {
  for (let i = 0; i < 3000; i++) {
    const t = tree(2 + pick(12)), [hi, lo] = S.ceiling(t), { branch } = S.solve(t);
    for (const b of branch.slice(1)) assert.ok(b <= hi + 1e-9 && b >= -lo - 1e-9);
  }
});
test('a thousand more copies cannot rescue the family', () => {
  const t = { ...example, extra: { 1: [0, 1000] } }, s = S.solve(t);
  near(s.p0, .95, 1e-6); near(-s.branch[1], Math.log(19), 1e-9);
  const few = { ...example, extra: { 1: [0, 2] } };
  const spelled = { ...example, parent: [...example.parent, 1, 1], read: [...example.read, 1, 1] };
  near(S.solve(few).p0, brute(spelled));
});
test('a copy of a surviving manuscript adds nothing', () => {
  const t = { ...example, parent: [...example.parent, 8], read: [...example.read, 1] };
  near(S.solve(t).p0, S.solve(example).p0);
});
test('overturning search agrees with trying every tree at that distance', () => {
  for (let i = 0; i < 120; i++) {
    const t = tree(3 + pick(3)), n = t.parent.length, start = Math.log(brute(t) / (1 - brute(t)));
    if (Math.abs(start) < 1e-6) continue;
    let best = Infinity;
    for (let c = 0; c < n ** (n - 1); c++) {
      const q = [-1]; let x = c; for (let j = 1; j < n; j++) { q.push(x % n); x = Math.floor(x / n); }
      if (!S.valid(q)) continue;
      const d = q.filter((p, j) => p !== t.parent[j]).length;
      if (d < best) { const b = brute({ ...t, parent: q }); if (Math.sign(start) * Math.log(b / (1 - b)) < -1e-9) best = d; }
    }
    const r = S.overturn(t); assert.equal(r.count, best <= 2 ? best : null);
    if (r.count) { const b = brute({ ...t, parent: r.steps.at(-1).parent }); assert.ok(Math.sign(start) * Math.log(b / (1 - b)) < 0); }
  }
});
test('example needs two changes, and loops are refused', () => {
  const r = S.overturn(example); assert.equal(r.count, 2);
  assert.equal(S.valid([-1, 2, 1]), false); assert.throws(() => S.solve({ ...example, r01: 0 }));
});
