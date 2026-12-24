// A matching p is a permutation of 1..n. Early i pairs with late p[i-1].
const Pairing = (() => {
  function permutations(n) {
    if (!Number.isInteger(n) || n < 1 || n > 7) throw new RangeError('Use 1–7 pairs');
    const out = [];
    function visit(p) {
      if (p.length === n) out.push(p);
      else for (let j = 1; j <= n; j++) if (!p.includes(j)) visit([...p, j]);
    }
    visit([]);
    return out;
  }

  // Inclusive, one-based endpoints in emission order.
  function entropy(p, first, last) {
    const inside = k => first <= k && k <= last;
    return p.reduce((s, j, i) => s + Number(inside(i + 1) !== inside(p.length + j)), 0);
  }

  function probes(n) {
    const out = [];
    for (let a = 1; a < n; a++)
      for (let b = 1; b < n; b++) out.push([a, b]);
    return out;
  }

  function signature(p) {
    return probes(p.length).map(([a,b]) => entropy(p, a + 1, p.length + b));
  }

  function twins(n, a, b) {
    const p = Array.from({length:n}, (_,i) => i+1).filter(j => j !== b && j !== b+1);
    p.splice(a-1, 0, b, b+1);
    const q = p.slice();
    [q[a-1], q[a]] = [q[a], q[a-1]];
    return [p, q];
  }

  function recover(n, values) {
    const c = Array.from({length:n+1}, () => Array(n+1).fill(0));
    for (let i = 1; i <= n; i++) c[i][n] = c[n][i] = i;
    probes(n).forEach(([a,b], k) => {
      c[a][b] = (values[k] - n + a + b) / 2;
    });
    const p = [];
    for (let i = 1; i <= n; i++) {
      for (let j = 1; j <= n; j++) {
        const entry = c[i][j] - c[i-1][j] - c[i][j-1] + c[i-1][j-1];
        if (entry === 1) p.push(j);
        else if (entry !== 0) throw new Error('Inconsistent entropy table');
      }
    }
    return p;
  }

  // Exact minimax search over subsets of candidate matchings.
  // A nonconstant probe strictly shrinks every branch. Limit exhaustive work.
  function solver(n) {
    if (!Number.isInteger(n) || n < 1 || n > 5) throw new RangeError('Use 1–5 pairs');
    const candidates = permutations(n);
    const signatures = candidates.map(signature);
    const masks = probes(n).map((_, k) => {
      const byValue = new Map();
      signatures.forEach((row,i) => {
        byValue.set(row[k], (byValue.get(row[k]) || 0n) | (1n << BigInt(i)));
      });
      return byValue;
    });
    const all = (1n << BigInt(candidates.length)) - 1n;
    const memo = new Map();
    function solve(set) {
      if (!set) throw new Error('No candidates');
      if ((set & (set-1n)) === 0n) return {depth:0, probe:null};
      if (memo.has(set)) return memo.get(set);
      let best = {depth:Infinity, probe:null};
      for (let k = 0; k < masks.length; k++) {
        const groups = [...masks[k].values()].map(m => set & m).filter(Boolean);
        if (groups.length < 2) continue;
        let depth = 0;
        for (const g of groups) {
          depth = Math.max(depth, 1 + solve(g).depth);
          if (depth >= best.depth) break;
        }
        if (depth < best.depth) best = {depth, probe:k};
      }
      memo.set(set, best);
      return best;
    }
    return {candidates, signatures, masks, all, solve};
  }

  return {permutations, entropy, probes, signature, twins, recover, solver};
})();
if (typeof module !== 'undefined') module.exports = Pairing;
