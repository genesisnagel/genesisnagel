'use strict';
const test = require('node:test'), assert = require('node:assert/strict');
const E = require('./estate.js');
const { F, cmp, sub, add, sum, num, text } = E;
let seed = 20261231; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647, pick = n => Math.floor(rnd() * n);
const same = (a, b, note) => assert.equal(cmp(a, b), 0, `${text(a)} vs ${text(b)} ${note || ''}`);
const shown = list => list.map(text).join(', ');
function problem(maxN = 5, maxClaim = 40) {
  const claims = Array.from({ length: 2 + pick(maxN - 1) }, () => 1 + pick(maxClaim));
  const totalClaims = claims.reduce((a, b) => a + b, 0);
  return { claims, estate: F(pick(2 * totalClaims + 1), 2), totalClaims };
}

// Independent check: find the water height in the vessels by bisection, in ordinary decimals.
function byWater(claims, estate) {
  const top = Math.max(...claims), held = h => claims.map(c => Math.min(h, c / 2) + Math.max(0, h - (top - c / 2)));
  let lo = 0, hi = top;
  for (let k = 0; k < 200; k++) { const mid = (lo + hi) / 2; if (held(mid).reduce((a, b) => a + b, 0) < estate) lo = mid; else hi = mid; }
  return held((lo + hi) / 2);
}

test('the three cases in Mishnah Ketubot 10:4', () => {
  assert.equal(shown(E.talmud([100, 200, 300], 100)), '33 1/3, 33 1/3, 33 1/3');
  assert.equal(shown(E.talmud([100, 200, 300], 200)), '50, 75, 75');
  assert.equal(shown(E.talmud([100, 200, 300], 300)), '50, 100, 150');
});

test('the garment of Bava Metzia 1:1 and its sequel', () => {
  assert.equal(shown(E.garment(1, 1, 1)), '1/2, 1/2');
  assert.equal(shown(E.garment(12, 12, 6)), '9, 3');
});

test('the other three rules on the 200 estate', () => {
  assert.equal(shown(E.proportional([100, 200, 300], 200)), '33 1/3, 66 2/3, 100');
  assert.equal(shown(E.equalAwards([100, 200, 300], 200)), '66 2/3, 66 2/3, 66 2/3');
  assert.equal(shown(E.equalLosses([100, 200, 300], 200)), '0, 50, 150');
});

test('every rule hands out the whole estate and stays between nothing and the claim', () => {
  for (let k = 0; k < 2000; k++) {
    const { claims, estate } = problem();
    for (const rule of Object.keys(E.RULES)) {
      const out = E.RULES[rule](claims, estate);
      same(sum(out), estate, rule);
      out.forEach((x, i) => assert.ok(cmp(x, F(0)) >= 0 && cmp(x, F(claims[i])) <= 0, rule));
    }
  }
});

test('the exact rule matches water settling in the vessels', () => {
  for (let k = 0; k < 2000; k++) {
    const { claims, estate } = problem();
    const exact = E.talmud(claims, estate), water = byWater(claims, num(estate)), v = E.vessels(claims, estate);
    exact.forEach((x, i) => { assert.ok(Math.abs(num(x) - water[i]) < 1e-7, `${claims} ${text(estate)}`); same(v.held[i], x, 'vessel'); });
  }
});

test('under the Mishnah rule every pair divides its joint share as a contested garment', () => {
  for (let k = 0; k < 2000; k++) {
    const { claims, estate } = problem();
    assert.ok(E.pairs(claims, E.talmud(claims, estate)).every(p => p.agrees), `${claims} ${text(estate)}`);
  }
});

test('no other division passes the pair test: moving any amount between two claimants breaks it', () => {
  for (let k = 0; k < 2000; k++) {
    const { claims, estate } = problem();
    const out = E.talmud(claims, estate), i = pick(claims.length), j = (i + 1 + pick(claims.length - 1)) % claims.length;
    const room = [out[i], sub(F(claims[j]), out[j])].reduce((a, b) => (cmp(a, b) <= 0 ? a : b));
    if (cmp(room, F(0)) === 0) continue;
    const moved = E.mul(room, F(1 + pick(8), 8)), other = out.slice();
    other[i] = sub(out[i], moved); other[j] = add(out[j], moved);
    assert.ok(!E.pairs(claims, other).every(p => p.agrees));
  }
});

test('on small problems, a search of every division in half units finds only the Mishnah division', () => {
  for (let k = 0; k < 300; k++) {
    const claims = Array.from({ length: 3 }, () => 1 + pick(6)), estate = pick(claims[0] + claims[1] + claims[2] + 1);
    const found = [];
    for (let a = 0; a <= 2 * claims[0]; a++) for (let b = 0; b <= 2 * claims[1]; b++) {
      const c = 2 * estate - a - b;
      if (c < 0 || c > 2 * claims[2]) continue;
      const out = [F(a, 2), F(b, 2), F(c, 2)];
      if (E.pairs(claims, out).every(p => p.agrees)) found.push(shown(out));
    }
    const exact = E.talmud(claims, estate);
    if (exact.every(x => x.d <= 2)) assert.deepEqual(found, [shown(exact)]); else assert.deepEqual(found, []);
  }
});

test('what you get from a small estate is what you lose from the mirror-image large one', () => {
  for (let k = 0; k < 1000; k++) {
    const { claims, estate, totalClaims } = problem();
    const small = E.talmud(claims, estate), large = E.talmud(claims, sub(F(totalClaims), estate));
    claims.forEach((c, i) => same(add(small[i], large[i]), F(c)));
  }
});

test('a larger estate never gives anyone less, and a larger claim never gets less', () => {
  for (let k = 0; k < 1000; k++) {
    const { claims, estate, totalClaims } = problem();
    const more = add(estate, F(1 + pick(4), 2));
    if (cmp(more, F(totalClaims)) > 0) continue;
    for (const rule of Object.keys(E.RULES)) {
      const a = E.RULES[rule](claims, estate), b = E.RULES[rule](claims, more);
      a.forEach((x, i) => assert.ok(cmp(b[i], x) >= 0, rule));
      claims.forEach((c, i) => claims.forEach((d, j) => { if (c <= d) assert.ok(cmp(a[i], a[j]) <= 0, rule); }));
    }
  }
});

test('pooling and splitting: the sign of every gain, rule by rule', () => {
  const sign = { best: 0, worst: 0 };
  for (let k = 0; k < 1500; k++) {
    const { claims, estate, totalClaims } = problem(4, 14);
    const side = cmp(estate, F(totalClaims, 2));
    const every = rule => {
      const p = E.bestPool(rule, claims, estate), s = E.bestSplit(rule, claims, estate);
      return { poolMax: cmp(p.best.gain, F(0)), poolMin: cmp(p.worst.gain, F(0)), splitMax: s.best ? cmp(s.best.gain, F(0)) : 0, splitMin: s.worst ? cmp(s.worst.gain, F(0)) : 0 };
    };
    const prop = every('proportional');
    assert.deepEqual(prop, { poolMax: 0, poolMin: 0, splitMax: 0, splitMin: 0 });
    const ea = every('equalAwards'); assert.ok(ea.poolMax <= 0 && ea.splitMin >= 0);
    const el = every('equalLosses'); assert.ok(el.poolMin >= 0 && el.splitMax <= 0);
    const t = every('talmud');
    if (side <= 0) assert.ok(t.poolMax <= 0 && t.splitMin >= 0, `${claims} ${text(estate)}`);
    if (side >= 0) assert.ok(t.poolMin >= 0 && t.splitMax <= 0, `${claims} ${text(estate)}`);
    if (side === 0) assert.deepEqual(t, { poolMax: 0, poolMin: 0, splitMax: 0, splitMin: 0 });
    sign.best += t.poolMax > 0; sign.worst += t.poolMin < 0;
  }
  assert.ok(sign.best > 100 && sign.worst > 100);
});

test('the worked examples in the guide', () => {
  const c = [100, 200, 300];
  assert.equal(shown(E.talmud(c, 400)), '50, 125, 225');
  assert.equal(text(E.pool('talmud', c, 200, [0, 1]).gain), '−25');
  assert.equal(text(E.pool('talmud', c, 400, [0, 1]).gain), '25');
  assert.equal(text(E.split('talmud', c, 200, 2, 150).gain), '25');
  assert.equal(text(E.split('talmud', c, 400, 2, 150).gain), '−25');
  const p = E.pairs(c, E.talmud(c, 200));
  assert.equal(text(p[0].pot), '125'); assert.equal(shown(p[0].fair), '50, 75');
  assert.equal(E.pairs(c, E.proportional(c, 200)).filter(x => x.agrees).length, 0);
  const v = E.vessels(c, 200); assert.equal(text(v.height), '75'); assert.equal(text(v.top), '300');
});

test('bad input is refused in words', () => {
  assert.match(E.check([100], 50), /two claims/);
  assert.match(E.check([100, 0], 50), /whole number/);
  assert.match(E.check([100, 200], 301), /covers every claim/);
  assert.equal(E.check([100, 200], 300), '');
});
