// Checks for the Spring Flip core. Run: node --test core.test.cjs
const test = require('node:test');
const assert = require('node:assert/strict');
const S = require('./core.js');

// A small deterministic generator, so every run tests the same cases.
function rng(seed) { let s = seed >>> 0; return () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296); }
const span = (r, lo, hi) => Math.exp(Math.log(lo) + r() * (Math.log(hi) - Math.log(lo)));   // log-uniform
const near = (a, b, rel) => Math.abs(a - b) <= rel * Math.max(Math.abs(a), Math.abs(b));

// Exact fractions on BigInt, for the identities the proof rests on.
const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
const F = (n, d = 1n) => { n = BigInt(n); d = BigInt(d); if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return [n / g, d / g]; };
const add = (a, b) => F(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const sub = (a, b) => F(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const mul = (a, b) => F(a[0] * b[0], a[1] * b[1]);
const div = (a, b) => F(a[0] * b[1], a[1] * b[0]);
const eq = (a, b) => a[0] === b[0] && a[1] === b[1];
const pos = a => a[0] > 0n;
// g(x) = m M x^2 - (M (kWall + kTip) + m kTip) x + kWall kTip, exactly.
const g = (m, M, kWall, kTip, x) => add(sub(mul(mul(m, M), mul(x, x)), mul(add(mul(M, add(kWall, kTip)), mul(m, kTip)), x)), mul(kWall, kTip));

test('modes agree with an independent route: trace and determinant of the 2 by 2 matrix', () => {
  const r = rng(1);
  for (let i = 0; i < 4000; i++) {
    const m = span(r, 1e-3, 1e3), M = span(r, 1e-3, 1e3), kw = span(r, 1e-2, 1e6), kt = span(r, 1e-2, 1e6);
    const q = S.modes(m, M, kw, kt);
    // Inverse mass times stiffness: [[(kw+kt)/m, -kt/m], [-kt/M, kt/M]].
    const tr = (kw + kt) / m + kt / M, det = kw * kt / (m * M);
    assert.ok(near(q.slow.w2 + q.fast.w2, tr, 1e-12));
    assert.ok(near(q.slow.w2 * q.fast.w2, det, 1e-12));
    assert.ok(q.slow.w2 < q.fast.w2);
    assert.ok(S.residual(m, M, kw, kt, q.slow.w2) < 1e-12);
    // The mode shape satisfies both equations of motion.
    const s = q.slow.tipPerJunction;
    // The shapes are checked through products that involve no subtraction of near-equal numbers:
    // slow shape times fast shape is -m/M (the two modes are orthogonal with respect to the masses),
    // and (slow shape - 1) is the stretch of the tip spring, which must carry the tip load's inertia: kt (s - 1) = M w2 s,
    // judged against kt s, the larger of the two terms that are subtracted inside it.
    assert.ok(near(q.slow.tipPerJunction * q.fast.tipPerJunction, -m / M, 1e-11));
    assert.ok(Math.abs(kt * (s - 1) - M * q.slow.w2 * s) <= 1e-11 * kt * s);
    const sf = q.fast.tipPerJunction;
    assert.ok(near(kt * (1 - sf), -M * q.fast.w2 * sf, 1e-11));
    assert.ok(s > 1, 'in the slow mode both masses move the same way and the tip moves more');
    assert.ok(q.fast.tipPerJunction < 0, 'in the fast mode they move against each other');
  }
});

test('the slow mode lies below kTip/M and below the junction frequency, the fast mode above both', () => {
  const r = rng(2);
  for (let i = 0; i < 4000; i++) {
    const m = span(r, 1e-2, 1e2), M = span(r, 1e-2, 1e2), kw = span(r, 1, 1e5), kt = span(r, 1, 1e5);
    const q = S.modes(m, M, kw, kt);
    assert.ok(q.slow.w2 < kt / M && kt / M < q.fast.w2);
    assert.ok(q.slow.w2 < (kw + kt) / m && (kw + kt) / m < q.fast.w2);
  }
});

test('swapping the springs changes nothing an outside steady test can see', () => {
  const a = S.forward({ m: 1, M: 2, k1: 300, k2: 100 }), b = S.forward({ m: 1, M: 2, k1: 100, k2: 300 });
  assert.equal(a.mass, b.mass);
  assert.equal(a.compliance, b.compliance);
  assert.equal(a.a.slow.w2, b.b.slow.w2);
  assert.equal(a.b.slow.w2, b.a.slow.w2);
  assert.notEqual(a.a.slow.w2, a.b.slow.w2);
});

test('the slow mode is quicker with the stiffer spring at the wall, and equal springs give equal timings', () => {
  const r = rng(3);
  for (let i = 0; i < 6000; i++) {
    const m = span(r, 1e-2, 1e2), M = span(r, 1e-2, 1e2), k1 = span(r, 1, 1e5), k2 = span(r, 1, 1e5);
    const f = S.forward({ m, M, k1, k2 });
    if (Math.abs(k1 - k2) > 1e-9 * (k1 + k2)) assert.equal(f.a.slow.w2 > f.b.slow.w2, k1 > k2);
  }
  const f = S.forward({ m: 0.7, M: 1.9, k1: 55, k2: 55 });
  assert.equal(f.a.slow.w2, f.b.slow.w2);
  assert.equal(f.stifferAtWallIn, 'both');
});

test('every pair of timings lies strictly inside the band, and the edges are approached but not reached', () => {
  const r = rng(4);
  let top = 0;
  for (let i = 0; i < 20000; i++) {
    const m = span(r, 1e-2, 1e2), M = span(r, 1e-2, 1e2), k1 = span(r, 1e-1, 1e6), k2 = span(r, 1e-1, 1e6);
    const f = S.forward({ m, M, k1, k2 }), b = S.band(m, M).w2;
    assert.ok(f.ratio > b.lo && f.ratio < b.hi);
    top = Math.max(top, (f.ratio - 1) / (b.hi - 1));
  }
  assert.ok(top > 0.999, 'a very stiff wall spring comes within a tenth of a percent of the upper edge');
  const f = S.forward({ m: 1, M: 2, k1: 1e12, k2: 100 });
  assert.ok(f.ratio < 1.5 && 1.5 - f.ratio < 1e-8);
});

test('the inverse recovers both springs from the two timings', () => {
  const r = rng(5);
  let worst = 0;
  for (let i = 0; i < 20000; i++) {
    const m = span(r, 1e-2, 1e2), M = span(r, 1e-2, 1e2), k1 = span(r, 1, 1e4), k2 = span(r, 1, 1e4);
    if (Math.max(k1 / k2, k2 / k1) > 50) continue;                // keep away from the edge, where timing error is magnified
    const f = S.forward({ m, M, k1, k2 });
    const v = S.inverse({ m, M, Ta: f.a.slow.period, Tb: f.b.slow.period });
    assert.ok(!v.type);
    worst = Math.max(worst, Math.abs(v.k1 - k1) / k1, Math.abs(v.k2 - k2) / k2);
  }
  assert.ok(worst < 1e-7, `worst relative error ${worst}`);
  const f = S.forward({ m: 1, M: 2, k1: 300, k2: 100 });
  const v = S.inverse({ m: 1, M: 2, w2a: f.a.slow.w2, w2b: f.b.slow.w2 });
  assert.ok(near(v.k1, 300, 1e-11) && near(v.k2, 100, 1e-11));
});

test('whatever the inverse returns really does produce the timings it was given', () => {
  const r = rng(6);
  for (let i = 0; i < 10000; i++) {
    const m = span(r, 1e-2, 1e2), M = span(r, 1e-2, 1e2), b = S.band(m, M).w2;
    const w2b = span(r, 1e-1, 1e3), t = 0.02 + 0.96 * r();
    const w2a = w2b * (b.lo + t * (b.hi - b.lo));                   // any point inside the band
    const v = S.inverse({ m, M, w2a, w2b });
    assert.ok(!v.type && v.k1 > 0 && v.k2 > 0, 'every point inside the band has springs');
    const f = S.forward({ m, M, k1: v.k1, k2: v.k2 });
    assert.ok(near(f.a.slow.w2, w2a, 1e-8) && near(f.b.slow.w2, w2b, 1e-8));
  }
});

test('there is no second answer: along the curve of one timing, the other timing only ever goes one way', () => {
  const r = rng(7);
  for (let i = 0; i < 300; i++) {
    const m = span(r, 1e-1, 1e1), M = span(r, 1e-1, 1e1), w2a = span(r, 1, 100);
    let last = Infinity;
    // Walk every wall spring that can give w2a, from just above the asymptote outward. The tip spring is then forced.
    for (let j = 0; j <= 400; j++) {
      const k1 = (M + m) * w2a * (1 + Math.exp(-9 + 0.05 * j));
      const k2 = S.partner(m, M, w2a, k1).kTip;
      const w2b = S.modes(m, M, k2, k1).slow.w2;
      assert.ok(w2b < last, 'the swapped timing falls strictly as the wall spring stiffens');
      last = w2b;
    }
  }
});

test('one timing alone leaves a whole curve of springs', () => {
  const m = 1, M = 2, w2 = S.modes(m, M, 300, 100).slow.w2;
  const seen = [];
  for (const k1 of [150, 300, 600, 5000]) {
    const k2 = S.partner(m, M, w2, k1).kTip;
    assert.ok(near(S.modes(m, M, k1, k2).slow.w2, w2, 1e-12));
    seen.push(k2);
  }
  assert.ok(near(seen[1], 100, 1e-12));
  assert.ok(seen[0] > seen[1] && seen[1] > seen[2] && seen[2] > seen[3] && seen[3] > M * w2);
  assert.equal(S.partner(m, M, w2, (M + m) * w2).type, 'none');
});

test('the three identities the proof uses hold exactly in rational arithmetic', () => {
  const r = rng(8), R = (lo, hi) => F(BigInt(1 + Math.floor(r() * 999)) * BigInt(hi - lo) + BigInt(lo) * 1000n, 1000n);
  for (let i = 0; i < 2000; i++) {
    const m = R(0, 9), M = R(0, 9), x = R(0, 9);                    // x is the slow w2 of arrangement a
    const k1 = add(mul(add(M, m), x), R(0, 50));                    // any k1 above (M + m) x
    const k2 = add(mul(M, x), div(mul(mul(M, M), mul(x, x)), sub(k1, mul(add(M, m), x))));
    // 1. The curve is the characteristic equation in another form.
    assert.ok(eq(g(m, M, k1, k2, x), F(0)));
    assert.ok(pos(sub(k2, mul(M, x))));
    // 2. The swapped equation at the same x: g_b(x) = m (k2 - k1) x.
    assert.ok(eq(g(m, M, k2, k1, x), mul(mul(m, sub(k2, k1)), x)));
    // 3. The swapped equation at t = M x / (M + m): (M + m)^2 g_b(t) = m (2M + m) k1 (k2 - M x), which is positive.
    const t = div(mul(M, x), add(M, m));
    const left = mul(mul(add(M, m), add(M, m)), g(m, M, k2, k1, t));
    const right = mul(mul(m, add(add(M, M), m)), mul(k1, sub(k2, mul(M, x))));
    assert.ok(eq(left, right) && pos(left));
    // 4. The straight line: -alpha k1 + beta k2 = gamma follows from the two equations, for any y that solves the swapped one.
    //    Checked in the form g_a(x) - g_b(y) = 0 rearranged, with y free: the difference of the two polynomials is linear in k1, k2.
    const y = R(0, 9);
    const lin = sub(sub(mul(sub(mul(add(M, m), x), mul(M, y)), k2), mul(sub(mul(add(M, m), y), mul(M, x)), k1)), mul(mul(m, M), mul(sub(x, y), add(x, y))));
    assert.ok(eq(sub(g(m, M, k2, k1, y), g(m, M, k1, k2, x)), lin));
  }
});

test('timings outside the band, on its edge, or malformed are refused', () => {
  assert.equal(S.inverse({ m: 1, M: 2, w2a: 1.5, w2b: 1 }).type, 'none');      // exactly on the upper edge
  assert.equal(S.inverse({ m: 1, M: 2, w2a: 1, w2b: 1.5 }).type, 'none');      // exactly on the lower edge
  assert.equal(S.inverse({ m: 1, M: 2, w2a: 2, w2b: 1 }).type, 'none');
  assert.equal(S.inverse({ m: 1, M: 2, Ta: 1, Tb: 3 }).type, 'none');
  assert.ok(!S.inverse({ m: 1, M: 2, w2a: 1.49, w2b: 1 }).type);
  for (const d of [null, {}, { m: 1, M: 2 }, { m: 1, M: 2, Ta: 1 }, { m: 0, M: 2, Ta: 1, Tb: 1 }, { m: 1, M: -2, Ta: 1, Tb: 1 }, { m: 1, M: 2, Ta: NaN, Tb: 1 }, { m: 1, M: 2, w2a: '3', w2b: 1 }, { m: 1, M: 2, w2a: Infinity, w2b: 1 }])
    assert.equal(S.inverse(d).type, 'input');
  assert.equal(S.forward({ m: 1, M: 2, k1: 0, k2: 1 }).type, 'input');
  assert.equal(S.modes(1, 2, 3, -1).type, 'input');
  assert.equal(S.band(1, 0).type, 'input');
});

test('the worked numbers quoted in PROOF.md', () => {
  const f = S.forward({ m: 1, M: 2, k1: 300, k2: 100 });
  console.log(JSON.stringify({ w2a: f.a.slow.w2, w2b: f.b.slow.w2, Ta: f.a.slow.period, Tb: f.b.slow.period, ratio: f.ratio, compliance: f.compliance }));
  // m M x^2 - (2*400 + 100) x + 30000 = 0 gives x = 225 - 5 sqrt(1425); swapped, x = 275 - 5 sqrt(2425).
  assert.ok(near(f.a.slow.w2, 225 - 5 * Math.sqrt(1425), 1e-12));
  assert.ok(near(f.b.slow.w2, 275 - 5 * Math.sqrt(2425), 1e-12));
  const v = S.inverse({ m: 1, M: 2, Ta: f.a.slow.period, Tb: f.b.slow.period });
  assert.ok(near(v.k1, 300, 1e-10) && near(v.k2, 100, 1e-10));
});
