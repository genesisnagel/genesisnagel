// Percentages of a total, rounded for a table. Counts are whole numbers and at least one is above zero.
// Everything is counted in steps: one step is 1 percent with no decimals, 0.1 with one, 0.01 with two.
// The steps must add up to `full`, which is 100, 1000 or 10000. By Arch Nagel.
const MAX = 1e9;

function parts(counts, places = 0) {
  if (!Array.isArray(counts) || !counts.length || !counts.every(c => Number.isInteger(c) && c >= 0 && c <= MAX)) throw new RangeError('Use whole numbers from 0 to a billion.');
  if (![0, 1, 2].includes(places)) throw new RangeError('Use 0, 1 or 2 decimal places.');
  const total = counts.reduce((a, b) => a + b, 0), full = 100 * 10 ** places;
  if (!total) throw new RangeError('At least one count must be above zero.');
  if (total > Number.MAX_SAFE_INTEGER / (2 * full)) throw new RangeError('The total is too large to work out exactly.');
  // The exact share of row i is low[i] + rest[i] / total steps.
  return { total, full, low: counts.map(c => Math.floor(c * full / total)), rest: counts.map(c => c * full % total) };
}

// Ordinary rounding, each row by itself. Exact halves go up.
function rounded(counts, places = 0) {
  const { total, full, low, rest } = parts(counts, places);
  const values = low.map((v, i) => v + (2 * rest[i] >= total ? 1 : 0)), sum = values.reduce((a, b) => a + b, 0);
  return { values, sum, off: sum - full, full };
}

// Round every row down, then hand out the missing steps to the rows that lost the most.
// Among equal losses the larger count goes first, then the earlier row.
function repair(counts, places = 0) {
  const { total, full, low, rest } = parts(counts, places);
  const need = full - low.reduce((a, b) => a + b, 0);
  const order = counts.map((_, i) => i).sort((a, b) => rest[b] - rest[a] || counts[b] - counts[a] || a - b);
  const values = low.slice();
  for (const i of order.slice(0, need)) values[i]++;
  const plain = rounded(counts, places).values;
  const split = [];
  counts.forEach((c, i) => { const j = counts.indexOf(c); if (j < i && values[j] !== values[i]) split.push([j, i]); });
  return { values, sum: full, changed: values.flatMap((v, i) => v === plain[i] ? [] : [i]), split, error: spread(values, low, rest, total) };
}

// Total distance from the truth, in steps, as a fraction over the total so that it stays exact.
function spread(values, low, rest, total) {
  return values.reduce((sum, v, i) => sum + Math.abs((v - low[i]) * total - rest[i]), 0) / total;
}

// Can the table add up while equal counts show equal figures and no figure is a full step from the truth?
// Rows with the same count go up or down together. Returns the closest such table, or null when none exists.
function evenRepair(counts, places = 0) {
  const { total, full, low, rest } = parts(counts, places);
  const usual = repair(counts, places);
  if (!usual.split.length) return { values: usual.values, sum: full, error: usual.error };
  const need = full - low.reduce((a, b) => a + b, 0);
  const groups = new Map();
  counts.forEach((c, i) => { if (rest[i]) groups.set(c, [...(groups.get(c) || []), i]); });
  // best[s] is the cheapest way to raise exactly s rows using the groups seen so far.
  let best = Array(need + 1).fill(null); best[0] = { cost: 0, up: [] };
  for (const rows of groups.values()) {
    const k = rows.length, r = rest[rows[0]], next = Array(need + 1).fill(null);
    for (let s = 0; s <= need; s++) {
      if (!best[s]) continue;
      const stay = { cost: best[s].cost + k * r, up: best[s].up };
      if (!next[s] || stay.cost < next[s].cost) next[s] = stay;
      if (s + k <= need) {
        const rise = { cost: best[s].cost + k * (total - r), up: [...best[s].up, ...rows] };
        if (!next[s + k] || rise.cost < next[s + k].cost) next[s + k] = rise;
      }
    }
    best = next;
  }
  if (!best[need]) return null;
  const values = low.slice();
  for (const i of best[need].up) values[i]++;
  return { values, sum: full, error: best[need].cost / total };
}

// A figure in steps written as a percentage, such as 333 with one decimal place as "33.3".
function show(steps, places = 0) { return (steps / 10 ** places).toFixed(places); }

// Ordinary rounding of n rows can miss the total by at most this many steps either way.
function worst(n) { return { over: Math.floor(n / 2), under: Math.floor((n - 1) / 2) }; }

const api = { parts, rounded, repair, evenRepair, show, worst };
if (typeof module !== 'undefined') module.exports = api; // In a page the functions above are available by name.
