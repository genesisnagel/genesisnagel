// The Unrun Experiment, exact core by Arch Nagel.
// n machines, each with a fixed answer (0 or 1) to settings A, B and C.
// a, b, c: how many light under each setting. ab, bc, ac: how many light under both (omit if unknown).
// A world is eight counts indexed 4A+2B+C, so world[2] is the number that light only under B.
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make();
  else root.Unrun = make();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const LIMIT = 60;
  const PAIRS = [['ab', 'a', 'b'], ['bc', 'b', 'c'], ['ac', 'a', 'c']];
  const known = v => v !== undefined && v !== null;

  function check(d) {
    if (!Number.isInteger(d.n) || d.n < 1 || d.n > LIMIT) return { type: 'input', text: `n must be a whole number from 1 to ${LIMIT}.` };
    for (const k of ['a', 'b', 'c']) if (!Number.isInteger(d[k]) || d[k] < 0 || d[k] > d.n)
      return { type: 'total', key: k, text: `${k.toUpperCase()} must be a whole number from 0 to ${d.n}.` };
    for (const [p, x, y] of PAIRS) if (known(d[p])) {
      const lower = Math.max(0, d[x] + d[y] - d.n), upper = Math.min(d[x], d[y]);
      if (!Number.isInteger(d[p]) || d[p] < lower || d[p] > upper)
        return { type: 'pair', key: p, lower, upper, text: `${p.toUpperCase()} must be a whole number from ${lower} to ${upper} with these totals.` };
    }
    return null;
  }

  // Everything known except t, the number that light under all three settings.
  function triple(d) {
    const { n, a, b, c, ab, bc, ac } = d;
    const lows = [
      { value: 0, why: 'no count is negative' },
      { value: ab + ac - a, why: 'AB and AC must overlap inside A' },
      { value: ab + bc - b, why: 'AB and BC must overlap inside B' },
      { value: ac + bc - c, why: 'AC and BC must overlap inside C' }];
    const highs = [
      { value: ab, why: 'all three is part of AB' },
      { value: bc, why: 'all three is part of BC' },
      { value: ac, why: 'all three is part of AC' },
      { value: n - a - b - c + ab + bc + ac, why: `only ${n} machines exist` }];
    return { low: lows.reduce((x, y) => y.value > x.value ? y : x), high: highs.reduce((x, y) => y.value < x.value ? y : x) };
  }

  function range(d) {
    const { n, a, b, c, ab, bc, ac } = d, AB = known(ab), BC = known(bc), AC = known(ac);
    if (AB && BC && AC) { const t = triple(d), k = b - ab - bc; return [k + t.low.value, k + t.high.value]; }
    if (AB && BC) return [Math.max(0, b - ab - bc), b - Math.max(ab, bc)];
    if (AB && AC) return [Math.max(0, b - ab - c + ac), Math.min(b - ab, n - a - c + ac)];
    if (BC && AC) return [Math.max(0, b - bc - a + ac), Math.min(b - bc, n - c - a + ac)];
    if (AB) return [Math.max(0, b - ab - c), Math.min(b - ab, n - c)];
    if (BC) return [Math.max(0, b - bc - a), Math.min(b - bc, n - a)];
    if (AC) return [Math.max(0, b - a - c + ac), Math.min(b, n - a - c + ac)];
    return [Math.max(0, b - a - c), Math.min(b, n - a, n - c)];
  }

  // A population matching the reports with exactly x machines that light only under B, or null.
  function witness(d, x) {
    if (check(d) || !Number.isInteger(x)) return null;
    const { n, a, b, c } = d;
    const span = ([p, i, j]) => known(d[p]) ? [d[p], d[p]] : [Math.max(0, d[i] + d[j] - n), Math.min(d[i], d[j])];
    const [r, s, q] = PAIRS.map(span);
    for (let ab = r[0]; ab <= r[1]; ab++) for (let bc = s[0]; bc <= s[1]; bc++) {
      const t = x - b + ab + bc;
      if (t < 0 || t > ab || t > bc) continue;
      for (let ac = q[0]; ac <= q[1]; ac++) {
        const w = [n - a - b - c + ab + bc + ac - t, c - ac - bc + t, x, bc - t, a - ab - ac + t, ac - t, ab - t, t];
        if (w.every(v => v >= 0)) return w;
      }
    }
    return null;
  }

  function solve(d) {
    const bad = check(d);
    if (bad) return { error: bad.text, certificate: bad };
    if (PAIRS.every(([p]) => known(d[p]))) {
      const { low, high } = triple(d);
      if (low.value > high.value) return {
        error: 'No population can produce all three pair reports.',
        certificate: { type: 'triangle', lower: low, upper: high,
          text: `At least ${low.value} must light under all three (${low.why}), but at most ${high.value} can (${high.why}).` } };
    }
    const [min, max] = range(d);
    return { min, max, lo: witness(d, min), hi: witness(d, max) };
  }

  // What a world would report, for checking any answer by hand.
  function report(w) {
    const sum = m => w.reduce((s, v, i) => s + ((i & m) === m ? v : 0), 0);
    return { n: sum(0), a: sum(4), b: sum(2), c: sum(1), ab: sum(6), bc: sum(3), ac: sum(5) };
  }

  const base = { n: 12, a: 6, b: 6, c: 6 };
  const CASES = {
    totals: base,
    ab: { ...base, ab: 2 },
    abbc: { ...base, ab: 2, bc: 3 },
    all: { ...base, ab: 2, bc: 3, ac: 2 },
    exact: { ...base, ab: 2, bc: 3, ac: 1 },
    parity: { ...base, ab: 3, bc: 3, ac: 3 },
    impossible: { ...base, ab: 0, bc: 0, ac: 0 }
  };
  return { LIMIT, CASES, solve, witness, report };
});
