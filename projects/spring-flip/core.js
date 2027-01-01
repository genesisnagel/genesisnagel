// Spring Flip, closed-form core by Arch Nagel.
// wall, spring kWall, junction mass m, spring kTip, tip load M. The springs have no mass and there is no damping.
// "Arrangement a" has k1 at the wall and k2 at the tip. "Arrangement b" is the same two springs swapped.
// Everything is in consistent units (kg, N/m, s). w2 means angular frequency squared, in rad^2/s^2.
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make();
  else root.SpringFlip = make();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const TAU = 2 * Math.PI;
  const ok = v => typeof v === 'number' && Number.isFinite(v) && v > 0;
  const bad = text => ({ type: 'input', text });

  function check(d, names) {
    if (!d || typeof d !== 'object') return bad('Give the values as one object.');
    for (const k of names) if (!ok(d[k])) return bad(`${k} must be a positive, finite number.`);
    return null;
  }

  // Both modes of one arrangement. The characteristic equation in x = w2 is
  //   m M x^2 - (M (kWall + kTip) + m kTip) x + kWall kTip = 0.
  // The slow root is computed as 2c / (b + sqrt(b^2 - 4ac)) so that it keeps its digits when the roots are far apart.
  function modes(m, M, kWall, kTip) {
    const e = check({ m, M, kWall, kTip }, ['m', 'M', 'kWall', 'kTip']);
    if (e) return e;
    const b = M * (kWall + kTip) + m * kTip, c = kWall * kTip, a = m * M;
    // b^2 - 4ac = (M (kWall + kTip) - m kTip)^2 + 4 m M kTip^2, which is positive. Written this way it cannot cancel to below zero.
    const h = M * (kWall + kTip) - m * kTip;
    const root = Math.sqrt(h * h + 4 * m * M * kTip * kTip);
    const slow = 2 * c / (b + root), fast = (b + root) / (2 * a);
    // Mode shape as tip movement per unit junction movement: x_tip / x_junction = kTip / (kTip - M w2).
    // Subtracting there would lose digits when a root sits close to kTip/M, so both shapes are written without a subtraction:
    //   slow: (b + root) / (q + root), q = (M + m) kTip - M kWall, and root^2 - q^2 = 4 M^2 kWall kTip
    //   fast: -2 m kTip / (h + root), and root^2 - h^2 = 4 m M kTip^2
    const q = (M + m) * kTip - M * kWall;
    const slowShape = (b + root) / (q >= 0 ? q + root : 4 * M * M * kWall * kTip / (root - q));
    const fastShape = h >= 0 ? -2 * m * kTip / (h + root) : -(root - h) / (2 * M * kTip);
    return {
      slow: { w2: slow, period: TAU / Math.sqrt(slow), tipPerJunction: slowShape },
      fast: { w2: fast, period: TAU / Math.sqrt(fast), tipPerJunction: fastShape }
    };
  }

  // The band every pair of slow timings must lie in: lo < w2a / w2b < hi, whatever the springs are.
  function band(m, M) {
    const e = check({ m, M }, ['m', 'M']);
    if (e) return e;
    const hi = (M + m) / M;
    return { w2: { lo: 1 / hi, hi }, period: { lo: 1 / Math.sqrt(hi), hi: Math.sqrt(hi) } };
  }

  // Forward: the two springs are known. What the outside sees, and what a clock sees before and after the swap.
  function forward(d) {
    const e = check(d, ['m', 'M', 'k1', 'k2']);
    if (e) return e;
    const a = modes(d.m, d.M, d.k1, d.k2), b = modes(d.m, d.M, d.k2, d.k1);
    return {
      mass: d.m + d.M,
      compliance: 1 / d.k1 + 1 / d.k2,          // tip movement per unit steady force, the same in both arrangements
      a, b,
      ratio: a.slow.w2 / b.slow.w2,
      stifferAtWallIn: d.k1 > d.k2 ? 'a' : d.k1 < d.k2 ? 'b' : 'both'
    };
  }

  // All tip springs k2 that give slow w2 with a given wall spring k1 in one arrangement (one timing is one curve):
  //   (k1 - (M + m) w2) (k2 - M w2) = M^2 w2^2,  with k1 > (M + m) w2.
  function partner(m, M, w2, kWall) {
    const e = check({ m, M, w2, kWall }, ['m', 'M', 'w2', 'kWall']);
    if (e) return e;
    if (!(kWall > (M + m) * w2)) return { type: 'none', text: 'No tip spring gives this slow mode: the wall spring must be stiffer than (M + m) w2.' };
    return { kTip: M * w2 + M * M * w2 * w2 / (kWall - (M + m) * w2) };
  }

  // Inverse: the slow timings before (a) and after (b) the swap are known, as periods Ta, Tb or as w2a, w2b.
  // Returns the one pair of springs that produces them, or says that none can.
  function inverse(d) {
    let e = check(d, ['m', 'M']);
    if (e) return e;
    let x = d.w2a, y = d.w2b;
    if (x === undefined && y === undefined) {
      e = check(d, ['Ta', 'Tb']);
      if (e) return e;
      x = (TAU / d.Ta) * (TAU / d.Ta); y = (TAU / d.Tb) * (TAU / d.Tb);
    } else {
      e = check(d, ['w2a', 'w2b']);
      if (e) return e;
    }
    const m = d.m, M = d.M;
    const alpha = (M + m) * y - M * x, beta = (M + m) * x - M * y;
    if (!(alpha > 0 && beta > 0)) {
      return { type: 'none', text: 'No two springs give these timings. The ratio of the squared frequencies must lie strictly between M/(M+m) and (M+m)/M.', ratio: x / y, band: band(m, M).w2 };
    }
    // Subtracting the two characteristic equations leaves a straight line: -alpha k1 + beta k2 = gamma.
    const gamma = m * M * (x - y) * (x + y);
    // Put the line into the curve for arrangement a, measuring k1 from its asymptote: k1 = (M + m) x + u, u > 0.
    //   alpha u^2 + B u - beta M^2 x^2 = 0,  B = gamma + alpha (M + m) x - beta M x.
    const B = gamma + alpha * (M + m) * x - beta * M * x;
    const C = beta * M * M * x * x;                         // minus the constant term, positive
    const root = Math.sqrt(B * B + 4 * alpha * C);
    const u = B > 0 ? 2 * C / (B + root) : (root - B) / (2 * alpha);   // the one positive root, without cancellation
    const k1 = (M + m) * x + u;
    const k2 = M * x + M * M * x * x / u;
    // edge: how far the timings sit from the nearer edge of the band, from 0 (on it) upward. Near 0 the answer is very sensitive to timing error.
    return { k1, k2, w2a: x, w2b: y, ratio: x / y, edge: Math.min(alpha / ((M + m) * y), beta / ((M + m) * x)) };
  }

  // Residual of the characteristic equation, scaled so that 0 means "on the nose" and 1 means "not a root at all".
  function residual(m, M, kWall, kTip, w2) {
    const t1 = m * M * w2 * w2, t2 = (M * (kWall + kTip) + m * kTip) * w2, t3 = kWall * kTip;
    return Math.abs(t1 - t2 + t3) / (t1 + t2 + t3);
  }

  return { check, modes, band, forward, partner, inverse, residual };
});
