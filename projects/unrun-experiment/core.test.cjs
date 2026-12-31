'use strict';
const test = require('node:test'), assert = require('node:assert/strict');
const { solve, witness, report, CASES } = require('./core.js');
const KEYS = ['ab', 'bc', 'ac'];
const mask = (r, m) => { const d = { n: r.n, a: r.a, b: r.b, c: r.c }; KEYS.forEach((k, i) => { if (m >> i & 1) d[k] = r[k]; }); return d; };
function* worlds(n, k = 8) { if (k === 1) { yield [n]; return; } for (let i = 0; i <= n; i++) for (const w of worlds(n - i, k - 1)) yield [i, ...w]; }
// Counts reports straight from machine answers, not through core.report.
function observe(w) {
  const r = { n: 0, a: 0, b: 0, c: 0, ab: 0, bc: 0, ac: 0 };
  w.forEach((v, i) => { const A = i >> 2 & 1, B = i >> 1 & 1, C = i & 1; r.n += v; r.a += v * A; r.b += v * B; r.c += v * C; r.ab += v * A * B; r.bc += v * B * C; r.ac += v * A * C; });
  return r;
}
const range = d => { const s = solve(d); return s.error ? s.error : [s.min, s.max]; };

test('worked story narrows at each unlock', () => {
  assert.deepEqual(['totals', 'ab', 'abbc', 'all', 'exact', 'parity'].map(k => range(CASES[k])), [[0, 6], [0, 4], [1, 3], [1, 2], [1, 1], [0, 3]]);
});
test('parity finale has the even and odd populations as its witnesses', () => {
  const s = solve(CASES.parity);
  assert.deepEqual(s.lo, [3, 0, 0, 3, 0, 3, 3, 0]);
  assert.deepEqual(s.hi, [0, 3, 3, 0, 3, 0, 0, 3]);
});
test('three always-differ reports are impossible, any two are possible', () => {
  const s = solve(CASES.impossible);
  assert.equal(s.certificate.type, 'triangle');
  assert.ok(s.certificate.lower.value > s.certificate.upper.value);
  for (const k of KEYS) { const d = { ...CASES.impossible }; delete d[k]; assert.equal(solve(d).error, undefined); }
});
test('all 50,388 populations of 12: ranges sharp, gap-free, witnesses real', () => {
  const groups = new Map(); let count = 0;
  for (const w of worlds(12)) {
    count++; const r = observe(w); assert.deepEqual(report(w), r);
    for (let m = 0; m < 8; m++) { const d = mask(r, m), key = JSON.stringify(d); if (!groups.has(key)) groups.set(key, [d, new Set()]); groups.get(key)[1].add(w[2]); }
  }
  assert.equal(count, 50388);
  for (const [d, seen] of groups.values()) {
    const s = solve(d), lo = Math.min(...seen), hi = Math.max(...seen);
    assert.deepEqual([s.min, s.max], [lo, hi]); assert.equal(seen.size, hi - lo + 1);
    for (const [w, x] of [[s.lo, lo], [s.hi, hi]]) { assert.equal(w[2], x); assert.ok(w.every(v => Number.isInteger(v) && v >= 0)); const o = observe(w); for (const k in d) assert.equal(o[k], d[k]); }
  }
});
test('every report of 5 machines: an error exactly when no population exists', () => {
  const real = new Set([...worlds(5)].map(w => JSON.stringify(observe(w)))); let bad = 0;
  const go = (d, ks) => {
    if (ks.length) { for (let v = 0; v <= 5; v++) go({ ...d, [ks[0]]: v }, ks.slice(1)); return; }
    const s = solve(d); assert.equal(!s.error, real.has(JSON.stringify(d)));
    if (s.error) { bad++; assert.ok(s.certificate.text); }
  };
  go({ n: 5 }, ['a', 'b', 'c', 'ab', 'bc', 'ac']); assert.ok(bad > 0);
});
test('witness reaches every value in range and none outside', () => {
  for (const k of ['totals', 'ab', 'abbc', 'all', 'parity']) { const s = solve(CASES[k]); for (let x = s.min - 1; x <= s.max + 1; x++) assert.equal(witness(CASES[k], x) !== null, x >= s.min && x <= s.max); }
});
test('bad input and the largest allowed size', () => {
  for (const d of [{ n: 0, a: 0, b: 0, c: 0 }, { n: 12, a: 13, b: 0, c: 0 }, { n: 12, a: 6, b: 6, c: 1.5 }, { n: 12, a: 6, b: 6, c: 6, ab: 7 }, { n: 12, a: 6, b: 6, c: 6, ab: '2' }]) assert.ok(solve(d).error);
  assert.deepEqual(range({ n: 60, a: 30, b: 30, c: 30 }), [0, 30]);
});
