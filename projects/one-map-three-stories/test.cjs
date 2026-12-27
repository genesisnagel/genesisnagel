const test = require('node:test'), assert = require('node:assert/strict');
const m = require('./shade.js');
const TOWN = [12, 38, 9, 21, 5, 61, 14, 30, 18, 94, 3, 24, 8, 15, 6, 11];
const sizes = (v, b) => { const n = Array(b.length + 1).fill(0); v.forEach(x => n[m.groupOf(x, b)]++); return n; };
let seed = 7;
const rand = n => (seed = (seed * 48271) % 2147483647) % n;
const sample = (n, top) => Array.from({ length: n }, () => rand(top));

test('the worked example in the guide', () => {
  assert.deepEqual(m.equalSteps(TOWN, 4), [26, 49, 72]);
  assert.deepEqual(sizes(TOWN, m.equalSteps(TOWN, 4)), [12, 2, 1, 1]);
  assert.deepEqual(m.equalCounts(TOWN, 4), [9, 15, 30]);
  assert.deepEqual(sizes(TOWN, m.equalCounts(TOWN, 4)), [4, 4, 4, 4]);
  assert.deepEqual(m.naturalGroups(TOWN, 4), [21, 61, 94]);
  assert.deepEqual(sizes(TOWN, m.naturalGroups(TOWN, 4)), [10, 4, 1, 1]);
});

test('equal steps match the plain definition', () => {
  for (let r = 0; r < 2000; r++) {
    const v = sample(12, 200), k = 3 + rand(3), low = Math.min(...v), high = Math.max(...v);
    if (low === high) continue;
    const b = m.equalSteps(v, k);
    for (const x of v) assert.equal(m.groupOf(x, b), Math.min(k - 1, Math.floor((x - low) * k / (high - low))));
  }
});

test('equal counts differ by at most one when no values are tied', () => {
  for (let n = 5; n <= 16; n++) for (let k = 3; k <= 5; k++) {
    const s = sizes(Array.from({ length: n }, (_, i) => i * i), m.equalCounts(Array.from({ length: n }, (_, i) => i * i), k));
    assert.ok(Math.max(...s) - Math.min(...s) <= 1);
  }
});

test('natural groups beat every assignment of districts to shades, in order or not', () => {
  for (let r = 0; r < 60; r++) {
    const v = sample(7, 60), k = 3;
    if (m.distinct(v).length < k) continue;
    let least = Infinity;
    for (let code = 0; code < k ** v.length; code++) {
      const g = Array.from({ length: k }, () => []);
      let c = code; for (const x of v) { g[c % k].push(x); c = Math.floor(c / k); }
      if (g.some(a => !a.length)) continue;
      // Variance identity, so the check does not share the method's own formula.
      least = Math.min(least, g.reduce((t, a) => t + a.reduce((q, x) => q + x * x, 0) - a.reduce((q, x) => q + x, 0) ** 2 / a.length, 0));
    }
    assert.ok(Math.abs(least - m.spread(v, m.naturalGroups(v, k))) < 1e-6);
  }
});

test('reach and force agree with every possible set of cut points, ties included', () => {
  for (let r = 0; r < 400; r++) {
    const v = sample(4 + rand(6), 15), k = 3 + rand(3);
    if (m.distinct(v).length < k) continue;
    const all = m.allBreaks(v, k);
    for (const x of m.distinct(v)) {
      const groups = all.map(b => m.groupOf(x, b)), got = m.reach(v, k, x);
      assert.deepEqual(got, { lightest: Math.min(...groups), darkest: Math.max(...groups) });
      for (const [end, goal] of [['dark', k - 1], ['light', 0]]) {
        const b = m.force(v, k, x, end);
        assert.equal(b !== null, groups.includes(goal));
        if (b) { assert.equal(m.groupOf(x, b), goal); assert.ok(sizes(v, b).every(Boolean)); }
      }
    }
  }
});

test('ten of the sixteen districts can be shown at either end', () => {
  const both = TOWN.filter(x => m.force(TOWN, 4, x, 'dark') && m.force(TOWN, 4, x, 'light')).sort((a, b) => a - b);
  assert.deepEqual(both, [8, 9, 11, 12, 14, 15, 18, 21, 24, 30]);
});
