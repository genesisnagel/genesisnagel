// Independent checks for The Empty Seat. Run: node projects/empty-seat/check.cjs
// Each claimed best chance p comes with a proof that no lottery does better. Give every person a
// number of points. If no boat carries more than p times the total points, then no lottery can give
// everyone a chance above p. For equal chances points may be negative, for the best lottery not.
const assert = require('node:assert/strict');
const {analyze} = require('./model.js');

function certificates(n, low) {
  const list = [];
  (function build(points) {
    if (points.length < n) {
      for (let v = low; v <= 3; v++) build([...points, v]);
      return;
    }
    const total = points.reduce((a, b) => a + b, 0);
    if (total <= 0) return;
    list.push({total, load: Array.from({length: 1 << n}, (_, s) => points.reduce((a, v, i) => a + (s >> i & 1 ? v : 0), 0))});
  })([]);
  return list;
}
const proves = (list, masks, [a, b]) => list.some(({total, load}) => masks.every(m => load[m] * b <= a * total));

const near = (x, y) => Math.abs(x - y) < 1e-12;
function chances(n, boats, lottery) {
  assert.ok(near(lottery.reduce((t, x) => t + x.chance[0] / x.chance[1], 0), 1));
  assert.ok(lottery.every(x => x.chance[0] > 0));
  return Array.from({length: n}, (_, i) =>
    lottery.reduce((t, x) => t + (boats[x.boat].includes(i) ? x.chance[0] / x.chance[1] : 0), 0));
}

const expected = {2: [5, 0, 0], 3: [103, 6, 0], 4: [30817, 936, 544]};
const summary = [];
for (const n of [2, 3, 4]) {
  const any = certificates(n, -3), positive = certificates(n, 0);
  const count = [0, 0, 0]; // equality costs the worst-off nothing, saves nobody, saves some but hurts all
  for (let family = 1; family < 2 ** ((1 << n) - 1); family++) {
    const masks = [];
    for (let s = 1; s < 1 << n; s++) if (family >> (s - 1) & 1) masks.push(s);
    if (masks.reduce((a, b) => a | b) !== (1 << n) - 1) continue;
    const boats = masks.map(m => [...Array(n).keys()].filter(i => m >> i & 1));
    const {equal, best} = analyze(n, boats);
    const e = equal.p[0] / equal.p[1], b = best.p[0] / best.p[1];
    if (e) assert.ok(chances(n, boats, equal.lottery).every(c => near(c, e)));
    else assert.equal(equal.lottery.length, 0);
    const got = chances(n, boats, best.lottery);
    assert.ok(near(Math.min(...got), b));
    got.forEach((c, i) => assert.ok(near(c, best.chances[i][0] / best.chances[i][1])));
    assert.ok(proves(any, masks, equal.p), `equal chance not proved best: ${JSON.stringify(boats)}`);
    assert.ok(proves(positive, masks, best.p), `best lottery not proved best: ${JSON.stringify(boats)}`);
    assert.ok(e <= b);
    if (e && e < b) assert.ok(boats.length >= 4, 'a smaller example exists');
    count[e === b ? 0 : e === 0 ? 1 : 2]++;
  }
  assert.deepEqual(count, expected[n]);
  summary.push(`${n} people: ${count.reduce((a, b) => a + b)} fleets, ${count[1]} save nobody, ${count[2]} hurt everyone`);
}

const main = analyze(4, [[1], [2], [0, 1, 2], [0, 3]]);
assert.deepEqual(main.equal.p, [1, 3]);
assert.deepEqual(main.best.chances, [[1, 1], [1, 2], [1, 2], [1, 2]]);
const none = analyze(3, [[0, 1], [1, 2]]);
assert.deepEqual(none.equal, {p: [0, 1], lottery: []});
assert.deepEqual(none.best.chances, [[1, 2], [1, 1], [1, 2]]);
for (const [n, boats] of [[1, [[0]]], [5, [[0]]], [3, []], [3, [[0, 1]]], [3, [[0, 1, 2], []]], [3, [[0, 0, 1, 2]]], [3, [[0, 1, 3]]], [3, null]]) {
  assert.throws(() => analyze(n, boats), RangeError);
}
console.log(summary.join('\n'));
