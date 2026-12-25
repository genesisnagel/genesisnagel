'use strict';
// The Empty Seat. People 0..n-1 (n from 2 to 4). Each boat is a list of the people it can save.
// Exactly one boat can sail, and a lottery decides which.
//   equal: the highest chance p that a lottery can give to EVERYONE exactly.
//   best:  the lottery whose worst-off person has the highest chance.
// All chances are exact fractions, written [numerator, denominator].

const emptySeat = (() => {
  const gcd = (a, b) => (b ? gcd(b, a % b) : Math.abs(a));
  const frac = (a, b = 1) => {
    const g = gcd(a, b) * Math.sign(b);
    return [a / g, b / g];
  };
  const add = (x, y) => frac(x[0] * y[1] + y[0] * x[1], x[1] * y[1]);
  const times = (x, y) => frac(x[0] * y[0], x[1] * y[1]);
  const less = (x, y) => x[0] * y[1] < y[0] * x[1];

  // The only weights that cover each person exactly once, if they exist and are all positive.
  function weights(sets, n) {
    const rows = Array.from({length: n}, (_, i) => [...sets.map(s => frac(s >> i & 1)), frac(1)]);
    for (let c = 0; c < sets.length; c++) {
      const pivot = rows.findIndex((row, i) => i >= c && row[c][0]);
      if (pivot < 0) return null;
      [rows[c], rows[pivot]] = [rows[pivot], rows[c]];
      const inverse = frac(rows[c][c][1], rows[c][c][0]);
      rows[c] = rows[c].map(x => times(x, inverse));
      rows.forEach((row, i) => {
        if (i === c || !row[c][0]) return;
        const factor = times(row[c], [-1, 1]);
        rows[i] = row.map((x, k) => add(x, times(factor, rows[c][k])));
      });
    }
    if (rows.slice(sets.length).some(row => row[sets.length][0])) return null;
    const answer = rows.slice(0, sets.length).map(row => row[sets.length]);
    return answer.every(x => x[0] > 0) ? answer : null;
  }

  // Every minimal way to cover all n people equally, best chance first.
  const cache = {};
  function covers(n) {
    if (cache[n]) return cache[n];
    const found = [];
    (function grow(sets, from) {
      const w = sets.length ? weights(sets, n) : null;
      if (w) {
        const total = w.reduce(add);
        const p = frac(total[1], total[0]);
        found.push({sets, p, chances: w.map(x => times(x, p))});
      }
      if (sets.length === n) return;
      for (let s = from; s < 1 << n; s++) grow([...sets, s], s + 1);
    })([], 1);
    return cache[n] = found.sort((a, b) => (less(a.p, b.p) ? 1 : less(b.p, a.p) ? -1 : 0));
  }

  return function analyze(n, boats) {
    if (![2, 3, 4].includes(n) || !Array.isArray(boats) || !boats.length || boats.length > 15) {
      throw new RangeError('Use 2 to 4 people and 1 to 15 boats.');
    }
    const masks = boats.map(boat => {
      if (!Array.isArray(boat) || !boat.length || new Set(boat).size !== boat.length ||
          boat.some(i => !Number.isInteger(i) || i < 0 || i >= n)) {
        throw new RangeError('Each boat needs at least one person, each listed once.');
      }
      return boat.reduce((mask, i) => mask | 1 << i, 0);
    });
    if (masks.reduce((a, b) => a | b) !== (1 << n) - 1) throw new RangeError('Everyone must fit in at least one boat.');

    const exact = covers(n).find(c => c.sets.every(s => masks.includes(s)));
    const equal = exact
      ? {p: exact.p, lottery: exact.sets.map((s, k) => ({boat: masks.indexOf(s), chance: exact.chances[k]}))}
      : {p: [0, 1], lottery: []};

    // Leaving seats empty turns the best lottery into an equal one, so search equal lotteries over
    // part-filled boats, then fill the seats. Among ties, keep the one expected to save the most.
    const size = mask => boats[mask].length;
    const host = s => masks.reduce((b, mask, i) => ((mask & s) === s && (b < 0 || size(i) > size(b)) ? i : b), -1);
    let best = null;
    for (const c of covers(n)) {
      if (best && less(c.p, best.p)) break;
      const used = c.sets.map(host);
      if (used.includes(-1)) continue;
      const lottery = [];
      used.forEach((boat, k) => {
        const same = lottery.find(x => x.boat === boat);
        if (same) same.chance = add(same.chance, c.chances[k]);
        else lottery.push({boat, chance: c.chances[k]});
      });
      const chances = Array.from({length: n}, (_, i) =>
        lottery.filter(x => masks[x.boat] >> i & 1).map(x => x.chance).reduce(add, [0, 1]));
      const saved = chances.reduce(add);
      if (!best || less(best.saved, saved)) best = {p: c.p, lottery, chances, saved};
    }
    return {equal, best: {p: best.p, lottery: best.lottery, chances: best.chances}};
  };
})();

function analyze(n, boats) {
  return emptySeat(n, boats);
}

if (typeof module !== 'undefined') module.exports = {analyze};
