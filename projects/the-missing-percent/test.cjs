const test = require('node:test'), assert = require('node:assert/strict');
const p = require('./percent.js');

// Independent arithmetic: exact fractions with BigInt, never the helpers under test.
const exact = (counts, full) => { const t = counts.reduce((a, b) => a + b, 0); return counts.map(c => [BigInt(c) * BigInt(full), BigInt(t)]); };
const halfUp = ([n, d]) => Number((2n * n + d) / (2n * d));
const abs = x => x < 0n ? -x : x;
// Distance of whole steps v from the fraction n/d, as a numerator over d.
const miss = (v, [n, d]) => abs(BigInt(v) * d - n);
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} vs ${b}`);
function* tables(n, top) { const c = Array(n).fill(0); for (;;) { if (c.some(Boolean)) yield c.slice(); let i = 0; while (i < n && c[i] === top) c[i++] = 0; if (i === n) return; c[i]++; } }

test('worked examples from the guide', () => {
  assert.deepEqual(p.rounded([137, 98, 65]), { values: [46, 33, 22], sum: 101, off: 1, full: 100 });
  const fix = p.repair([137, 98, 65]);
  assert.deepEqual(fix.values, [46, 33, 21]); assert.deepEqual(fix.changed, [2]); assert.deepEqual(fix.split, []);
  assert.equal(p.rounded([13, 39, 61, 67, 20]).sum, 102);
  assert.deepEqual(p.repair([13, 39, 61, 67, 20]).values, [6, 19, 31, 34, 10]);
  assert.deepEqual(p.rounded([1, 1, 1]).values, [33, 33, 33]);
  assert.deepEqual(p.repair([1, 1, 1]).values, [34, 33, 33]);
  assert.deepEqual(p.repair([1, 1, 1]).split, [[0, 1], [0, 2]]);
  assert.equal(p.evenRepair([1, 1, 1]), null);
  assert.equal(p.rounded([1, 1, 1, 1, 1, 1]).sum, 102);
  assert.equal(p.rounded([2, 2, 1, 1, 1], 1).sum, 1001);
  assert.equal(p.evenRepair([2, 2, 1, 1, 1], 1), null);
  // The usual repair splits the two equal rows, yet an even table exists.
  assert.deepEqual(p.repair([1, 1, 30, 38]).values, [2, 1, 43, 54]);
  assert.deepEqual(p.repair([1, 1, 30, 38]).split, [[0, 1]]);
  assert.deepEqual(p.evenRepair([1, 1, 30, 38]).values, [1, 1, 43, 55]);
  assert.equal(p.show(333, 1), '33.3'); assert.equal(p.show(7, 0), '7'); assert.equal(p.show(1205, 2), '12.05');
});

test('ordinary rounding matches exact fractions, and misses by no more than half the rows', () => {
  const seen = {};
  for (const places of [0, 1]) for (const [n, top] of [[1, 12], [2, 12], [3, 12], [4, 9], [5, 5]]) for (const c of tables(n, top)) {
    const full = 100 * 10 ** places, r = p.rounded(c, places), want = exact(c, full).map(halfUp);
    assert.deepEqual(r.values, want); assert.equal(r.off, want.reduce((a, b) => a + b, 0) - full);
    const { over, under } = p.worst(n);
    assert.ok(r.off <= over && r.off >= -under, `${c}`);
    seen[n] = seen[n] || [0, 0]; seen[n][0] = Math.max(seen[n][0], r.off); seen[n][1] = Math.min(seen[n][1], r.off);
  }
  // Both limits are actually reached.
  for (let n = 1; n <= 5; n++) assert.deepEqual(seen[n], [p.worst(n).over, 0 - p.worst(n).under], `rows ${n}`);
  assert.equal(p.rounded([1, 1, 1, 1, 1, 1, 1, 1]).off, 4); // eight rows of 12.5
});

test('the repair adds up, stays within one step, and nothing closer exists', () => {
  for (const places of [0, 1]) for (const [n, top] of [[2, 12], [3, 9], [4, 6]]) for (const c of tables(n, top)) {
    const full = 100 * 10 ** places, ex = exact(c, full), fix = p.repair(c, places), plain = p.rounded(c, places);
    assert.equal(fix.values.reduce((a, b) => a + b, 0), full);
    const lows = ex.map(([a, d]) => Number(a / d));
    fix.values.forEach((v, i) => assert.ok(v === lows[i] || (v === lows[i] + 1 && ex[i][0] % ex[i][1] !== 0n)));
    assert.deepEqual(fix.changed, fix.values.flatMap((v, i) => v === plain.values[i] ? [] : [i]));
    if (plain.off === 0) assert.deepEqual(fix.values, plain.values);
    // Every other whole-step table near the truth that adds up: none has a smaller total miss or a smaller worst miss.
    const mine = fix.values.map((v, i) => miss(v, ex[i])), sum = mine.reduce((a, b) => a + b, 0n), max = mine.reduce((a, b) => a > b ? a : b);
    near(fix.error, Number(sum) / Number(ex[0][1]));
    const v = Array(n).fill(0);
    const go = (i, left, total, worst) => {
      if (i === n - 1) { const m = miss(left, ex[i]); assert.ok(total + m >= sum, `${c} total`); assert.ok((m > worst ? m : worst) >= max, `${c} worst`); return; }
      for (let x = lows[i] - 2; x <= lows[i] + 3; x++) { const m = miss(x, ex[i]); go(i + 1, left - x, total + m, m > worst ? m : worst); }
    };
    go(0, full, 0n, 0n);
  }
});

test('equal rows: the even table exists exactly when a full search finds one, and is the closest', () => {
  let none = 0, differs = 0;
  for (const places of [0, 1]) for (const [n, top] of [[2, 9], [3, 9], [4, 6], [5, 4], [6, 3]]) for (const c of tables(n, top)) {
    const full = 100 * 10 ** places, ex = exact(c, full), lows = ex.map(([a, d]) => Number(a / d));
    let best = null;
    for (let mask = 0; mask < 1 << n; mask++) {
      const v = lows.map((l, i) => l + (mask >> i & 1));
      if (v.some((x, i) => x !== lows[i] && ex[i][0] % ex[i][1] === 0n)) continue;
      if (v.reduce((a, b) => a + b, 0) !== full) continue;
      if (c.some((x, i) => c.some((y, j) => x === y && v[i] !== v[j]))) continue;
      const cost = v.reduce((s, x, i) => s + miss(x, ex[i]), 0n);
      if (best === null || cost < best) best = cost;
    }
    const even = p.evenRepair(c, places), usual = p.repair(c, places);
    // The reported split is every later row whose figure differs from the first row with the same count.
    const split = []; c.forEach((x, i) => { const j = c.indexOf(x); if (j < i && usual.values[i] !== usual.values[j]) split.push([j, i]); });
    assert.deepEqual(usual.split, split);
    if (best === null) { assert.equal(even, null, `${c}`); assert.ok(split.length); none++; continue; }
    assert.ok(even, `${c}`);
    assert.equal(even.values.reduce((a, b) => a + b, 0), full);
    c.forEach((x, i) => c.forEach((y, j) => { if (x === y) assert.equal(even.values[i], even.values[j]); }));
    even.values.forEach((v, i) => assert.ok(miss(v, ex[i]) < ex[i][1]));
    near(even.error, Number(best) / Number(ex[0][1]));
    if (!split.length) assert.deepEqual(even.values, usual.values); else differs++;
  }
  assert.ok(none > 0 && differs > 0);
});

test('bad input is refused', () => {
  for (const c of [[], [0, 0], [1, -1], [1.5, 2], ['3', 4], [2e9, 1], 'abc', null]) assert.throws(() => p.rounded(c), RangeError);
  for (const places of [3, -1, 0.5, '1']) assert.throws(() => p.repair([1, 2], places), RangeError);
  assert.throws(() => p.evenRepair([0]), RangeError);
});
