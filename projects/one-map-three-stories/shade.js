// Cut points for a shaded map. Values are whole numbers. Breaks are the lowest value of each group after the first.
const distinct = values => [...new Set(values)].sort((a, b) => a - b);
const groupOf = (value, breaks) => breaks.filter(b => b <= value).length;

function equalSteps(values, k) {
  const low = Math.min(...values), range = Math.max(...values) - low;
  return Array.from({ length: k - 1 }, (_, i) => low + Math.ceil((i + 1) * range / k));
}

function equalCounts(values, k) {
  const s = [...values].sort((a, b) => a - b);
  return Array.from({ length: k - 1 }, (_, i) => s[Math.ceil((i + 1) * s.length / k)]);
}

// Total squared distance from each value to the average of its group.
function spread(values, breaks) {
  const groups = Array.from({ length: breaks.length + 1 }, () => []);
  values.forEach(v => groups[groupOf(v, breaks)].push(v));
  return groups.reduce((total, g) => {
    const mean = g.reduce((a, b) => a + b, 0) / (g.length || 1);
    return total + g.reduce((a, v) => a + (v - mean) ** 2, 0);
  }, 0);
}

// Every way to cut the sorted values into k groups, none empty.
function allBreaks(values, k) {
  const d = distinct(values), found = [];
  const add = (from, breaks) => {
    if (breaks.length === k - 1) return void found.push(breaks);
    for (let i = from; i < d.length; i++) add(i + 1, [...breaks, d[i]]);
  };
  add(1, []);
  return found;
}

function naturalGroups(values, k) {
  let best = null, least = Infinity;
  for (const breaks of allBreaks(values, k)) {
    const s = spread(values, breaks);
    if (s < least - 1e-9) { least = s; best = breaks; }
  }
  return best;
}

// The lightest and darkest group a value can reach when every group must be used.
function reach(values, k, target) {
  const d = distinct(values), below = d.indexOf(target), above = d.length - 1 - below;
  return { lightest: Math.max(0, k - 1 - above), darkest: Math.min(k - 1, below) };
}

// Cut points that put the target in the darkest or lightest group, or null if none exist.
function force(values, k, target, end) {
  const d = distinct(values), t = d.indexOf(target), above = d.length - 1 - t;
  if (end === 'dark') return t < k - 1 ? null : Array.from({ length: k - 1 }, (_, i) => d[Math.ceil((i + 1) * t / (k - 1))]);
  return above < k - 1 ? null : Array.from({ length: k - 1 }, (_, i) => d[t + 1 + Math.floor(i * above / (k - 1))]);
}

if (typeof module !== 'undefined') module.exports = { distinct, groupOf, equalSteps, equalCounts, spread, allBreaks, naturalGroups, reach, force };
