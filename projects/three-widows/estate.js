// Dividing an estate that is too small for its debts, in exact fractions.
// Claims are whole numbers. The estate is a whole number or a fraction made with F(n, d).
// Every rule returns one fraction {n, d} per claimant, in the order the claims were given.
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make();
  else root.Estate = make();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a || 1; };
  const F = (n, d = 1) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); return { n: n / g, d: d / g }; };
  const fr = x => (typeof x === 'number' ? F(x) : x);
  const add = (a, b) => F(a.n * b.d + b.n * a.d, a.d * b.d);
  const sub = (a, b) => F(a.n * b.d - b.n * a.d, a.d * b.d);
  const mul = (a, b) => F(a.n * b.n, a.d * b.d);
  const div = (a, b) => F(a.n * b.d, a.d * b.n);
  const cmp = (a, b) => Math.sign(a.n * b.d - b.n * a.d);
  const min = (a, b) => (cmp(a, b) <= 0 ? a : b);
  const max = (a, b) => (cmp(a, b) >= 0 ? a : b);
  const sum = list => list.reduce(add, F(0));
  const num = a => a.n / a.d;
  const ZERO = F(0);
  // "33 1/3", "75", "1/2"
  function text(a) {
    const neg = a.n < 0, n = Math.abs(a.n), whole = Math.floor(n / a.d), rest = n - whole * a.d;
    return (neg ? '−' : '') + (rest ? (whole ? whole + ' ' : '') + rest + '/' + a.d : String(whole));
  }

  function check(claims, estate) {
    if (!Array.isArray(claims) || claims.length < 2) return 'Enter at least two claims.';
    if (claims.some(c => !Number.isInteger(c) || c < 1 || c > 1e6)) return 'Each claim must be a whole number from 1 to 1,000,000.';
    const e = fr(estate);
    if (!e || !Number.isInteger(e.n) || !Number.isInteger(e.d) || e.n < 0) return 'The estate must be zero or more.';
    if (cmp(e, F(claims.reduce((a, b) => a + b, 0))) > 0) return 'The estate covers every claim, so there is nothing to divide by rule.';
    return '';
  }

  // Everyone gets the same amount, except that nobody gets more than their cap.
  function level(caps, estate) {
    const order = caps.map((c, i) => i).sort((a, b) => cmp(caps[a], caps[b]));
    const out = new Array(caps.length);
    let left = fr(estate);
    order.forEach((i, k) => {
      const share = div(left, F(caps.length - k));
      out[i] = min(caps[i], share);
      left = sub(left, out[i]);
    });
    return out;
  }

  const total = claims => F(claims.reduce((a, b) => a + b, 0));
  const equalAwards = (claims, estate) => level(claims.map(c => F(c)), estate);
  function equalLosses(claims, estate) {
    const loss = level(claims.map(c => F(c)), sub(total(claims), fr(estate)));
    return claims.map((c, i) => sub(F(c), loss[i]));
  }
  const proportional = (claims, estate) => claims.map(c => div(mul(F(c), fr(estate)), total(claims)));
  // The Mishnah's rule as Aumann and Maschler read it. While the estate is at most half the debts,
  // share it equally but give nobody more than half their claim. Past that point, share the
  // shortfall equally but let nobody lose more than half their claim.
  function talmud(claims, estate) {
    const half = claims.map(c => F(c, 2)), e = fr(estate), halfTotal = div(total(claims), F(2));
    if (cmp(e, halfTotal) <= 0) return level(half, e);
    const loss = level(half, sub(total(claims), e));
    return claims.map((c, i) => sub(F(c), loss[i]));
  }
  const RULES = { talmud, proportional, equalAwards, equalLosses };

  // Two people hold one garment. Each gives up whatever the other does not claim, and they halve the rest.
  function garment(pot, a, b) {
    const p = fr(pot), toA = max(ZERO, sub(p, F(b))), toB = max(ZERO, sub(p, F(a)));
    const each = div(sub(sub(p, toA), toB), F(2));
    return [add(toA, each), add(toB, each)];
  }
  // For every pair: what the two hold together, and how the garment rule would split that between them.
  function pairs(claims, awards) {
    const out = [];
    for (let i = 0; i < claims.length; i++) for (let j = i + 1; j < claims.length; j++) {
      const pot = add(awards[i], awards[j]), fair = garment(pot, claims[i], claims[j]);
      out.push({ i, j, pot, fair, agrees: cmp(fair[0], awards[i]) === 0 && cmp(fair[1], awards[j]) === 0 });
    }
    return out;
  }

  // The members pool their claims into one. gain is what the pool receives minus what they received apart.
  function pool(rule, claims, estate, members) {
    const before = RULES[rule](claims, estate), inside = new Set(members);
    const rest = claims.filter((c, i) => !inside.has(i));
    const merged = rest.concat(members.reduce((s, i) => s + claims[i], 0));
    const after = RULES[rule](merged, estate);
    return { members, gain: sub(after[after.length - 1], sum(members.map(i => before[i]))) };
  }
  function bestPool(rule, claims, estate) {
    let best = null, worst = null;
    const n = claims.length;
    for (let mask = 3; mask < 1 << n; mask++) {
      const members = []; for (let i = 0; i < n; i++) if (mask >> i & 1) members.push(i);
      if (members.length < 2 || (members.length === n && n > 2)) continue;
      const r = pool(rule, claims, estate, members);
      if (!best || cmp(r.gain, best.gain) > 0) best = r;
      if (!worst || cmp(r.gain, worst.gain) < 0) worst = r;
    }
    return { best, worst };
  }
  // Claimant i presents the claim as two separate claims, part and the remainder.
  function split(rule, claims, estate, i, part) {
    const before = RULES[rule](claims, estate);
    const after = RULES[rule](claims.filter((c, k) => k !== i).concat(part, claims[i] - part), estate);
    return { i, part, gain: sub(add(after[after.length - 1], after[after.length - 2]), before[i]) };
  }
  // Tries every whole-number split of every claim. Ties go to the more even split.
  function bestSplit(rule, claims, estate) {
    let best = null, worst = null;
    claims.forEach((c, i) => {
      for (let part = Math.floor(c / 2); part >= 1; part--) {
        const r = split(rule, claims, estate, i, part);
        if (!best || cmp(r.gain, best.gain) > 0) best = r;
        if (!worst || cmp(r.gain, worst.gain) < 0) worst = r;
      }
    });
    return { best, worst };
  }

  // Each claim is a vessel as tall as the largest claim: half the claim at the bottom, half at the top,
  // joined by a thin pipe. Pour the estate in and let it settle at one height in every vessel.
  function vessels(claims, estate) {
    const e = fr(estate), top = F(Math.max(...claims)), halfTotal = div(total(claims), F(2));
    const half = claims.map(c => F(c, 2));
    let height;
    if (cmp(e, halfTotal) <= 0) {
      const a = level(half, e);
      height = cmp(e, halfTotal) === 0 ? div(top, F(2)) : a.reduce(max, ZERO);
    } else {
      const loss = level(half, sub(total(claims), e));
      height = sub(top, loss.reduce(max, ZERO));
    }
    return { top, height, held: claims.map((c, i) => add(min(height, half[i]), max(ZERO, sub(height, sub(top, half[i]))))) };
  }

  return { F, add, sub, mul, div, cmp, sum, num, text, check, level, total, equalAwards, equalLosses, proportional, talmud, RULES, garment, pairs, pool, bestPool, split, bestSplit, vessels };
});
