// Exact inference on a manuscript family tree with two readings, 0 and 1.
// Each copyist turns 0 into 1 with chance r01, and 1 into 0 with chance r10, independently.
// parent[i] is the index of the manuscript that i was copied from. The original is index 0.
// read[i] is 0, 1 or null (lost or illegible). extra[i] = [j, k] adds j direct copies of i reading 0 and k reading 1.
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make();
  else root.Stemma = make();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  const add = (x, y) => { const m = Math.max(x, y); return m === -Infinity ? m : m + Math.log(Math.exp(x - m) + Math.exp(y - m)); };

  function valid(parent) {
    if (parent[0] !== -1) return false;
    for (let i = 1; i < parent.length; i++) {
      let v = i, steps = 0;
      while (v !== 0) { v = parent[v]; if (!(v >= 0) || ++steps > parent.length) return false; }
    }
    return true;
  }

  // Log chance of everything written below and at each node, given what that node said.
  function solve(t) {
    const { parent, read, r01, r10 } = t, n = parent.length, kids = parent.map(() => []);
    if (!valid(parent)) throw new Error('Not a family tree.');
    if (!(r01 > 0 && r01 < 0.5 && r10 > 0 && r10 < 0.5)) throw new Error('Error chances must lie between 0 and 50%.');
    parent.forEach((p, i) => { if (i) kids[p].push(i); });
    const log = [[Math.log(1 - r01), Math.log(r01)], [Math.log(r10), Math.log(1 - r10)]];
    const branch = new Array(n).fill(0);
    const visit = v => {
      const L = [0, 0], more = (t.extra && t.extra[v]) || [0, 0];
      for (const s of [0, 1]) {
        if (read[v] !== null && read[v] !== s) L[s] = -Infinity;
        for (const r of [0, 1]) if (more[r]) L[s] += more[r] * log[s][r];
      }
      for (const k of kids[v]) {
        const M = visit(k), up = [0, 1].map(s => add(log[s][0] + M[0], log[s][1] + M[1]));
        branch[k] = up[0] - up[1];
        L[0] += up[0]; L[1] += up[1];
      }
      return L;
    };
    const L = visit(0), odds = L[0] - L[1];
    // branch[k]: log odds that k and all below it give to reading 0 in the manuscript k was copied from.
    return { p0: 1 / (1 + Math.exp(-odds)), odds, branch };
  }

  // The most any one family can count for: the same as reading its head without doubt.
  const ceiling = t => [Math.log((1 - t.r01) / t.r10), Math.log((1 - t.r10) / t.r01)];

  function moves(parent) {
    const out = [];
    for (let i = 1; i < parent.length; i++) for (let p = 0; p < parent.length; p++) {
      if (p === i || p === parent[i]) continue;
      const next = parent.slice(); next[i] = p;
      if (valid(next)) out.push({ node: i, to: p, parent: next });
    }
    return out;
  }

  // Fewest changes of parent, up to two, that make the other reading more likely than not.
  // Among equally short answers it returns the one that swings furthest.
  function overturn(t) {
    const start = solve(t).odds;
    if (Math.abs(start) < 1e-9) return { tie: true };
    const side = Math.sign(start), score = q => side * solve({ ...t, parent: q }).odds;
    const first = moves(t.parent).map(m => ({ m, s: score(m.parent) }));
    const pick = list => list.reduce((x, y) => !x || y.s < x.s - 1e-12 ? y : x, null);
    const weakest = pick(first);
    if (weakest && weakest.s < -1e-9) return { count: 1, steps: [weakest.m], weakest: weakest.m };
    let best = null;
    for (const { m } of first) for (const k of moves(m.parent)) {
      if (k.node === m.node) continue;
      const s = score(k.parent);
      if (s < -1e-9 && (!best || s < best.s - 1e-12)) best = { s, steps: [m, k] };
    }
    return best ? { count: 2, steps: best.steps, weakest: weakest.m } : { count: null, weakest: weakest && weakest.m };
  }
  return { solve, ceiling, moves, overturn, valid };
});
