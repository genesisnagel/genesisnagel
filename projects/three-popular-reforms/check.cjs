// Independent checks for Three Popular Reforms. Run: node projects/three-popular-reforms/check.cjs
const assert = require('node:assert/strict');
const {rule, guaranteed, route} = require('./model.js');
const size = mask => mask.toString(2).replaceAll('0', '').length;

// Search every possible history, not only the model's route. It is enough to track who is ahead of
// the original law. A yes voter who was not behind ends up ahead. Anyone else can land on either
// side, because gains and losses can be any size. A look-back vote needs q people ahead.
// Returns the fewest people ahead at any moment, and the fewest reforms that leave nobody ahead.
function search(n, q, every) {
  const all = (1 << n) - 1;
  const coalitions = [];
  for (let c = 0; c <= all; c++) if (size(c) >= q) coalitions.push(c);
  let least = n, steps = 0, emptied = 0;
  const seen = new Set();
  let layer = [[all, 0]]; // everyone starts level, which is not behind
  while (layer.length) {
    const following = [];
    steps++;
    for (const [ahead, since] of layer) {
      const checked = since + 1 === every;
      for (const yes of coalitions) {
        const stay = ahead & yes, free = all & ~stay;
        for (let extra = free; ; extra = (extra - 1) & free) {
          const next = stay | extra;
          if (!checked || size(next) >= q) {
            const phase = checked || !every ? 0 : since + 1;
            const key = next * 64 + phase;
            if (!seen.has(key)) {
              seen.add(key);
              following.push([next, phase]);
              least = Math.min(least, size(next));
              if (!next && !emptied) emptied = steps;
            }
          }
          if (!extra) break;
        }
      }
    }
    layer = following;
  }
  return {least, emptied};
}

let searched = 0;
for (let n = 3; n <= 7; n++) {
  for (let q = Math.floor(n / 2) + 1; q < n; q++) {
    const {fewest, safeEvery} = rule(n, q);
    assert.equal(search(n, q, 0).emptied, fewest, `fewest reforms, n=${n} q=${q}`);
    for (let every = 1; every <= fewest + 1; every++) {
      const {least} = search(n, q, every);
      assert.equal(least, guaranteed(n, q, every), `guarantee, n=${n} q=${q} every=${every}`);
      assert.equal(least > 0, every <= safeEvery, `safe interval, n=${n} q=${q} every=${every}`);
      searched++;
    }
  }
}

// Replay every route from its numbers alone.
let routes = 0;
for (let n = 3; n <= 30; n++) {
  for (let q = Math.floor(n / 2) + 1; q < n; q++) {
    const {fewest, safeEvery} = rule(n, q);
    for (let every = 0; every <= fewest + 2; every++) {
      const {steps, ruined} = route(n, q, every);
      let before = Array(n).fill(0), least = n;
      for (const {number, checked, losers, yes, totals} of steps) {
        const gained = totals.filter((t, i) => t > before[i]).length;
        assert.ok(gained >= q && gained === yes && losers.length === n - yes);
        assert.equal(checked, every > 0 && number % every === 0);
        const ahead = totals.filter(t => t > 0).length;
        if (checked) assert.ok(ahead >= q, 'a look-back vote should have failed');
        least = Math.min(least, ahead);
        before = totals;
      }
      assert.equal(least, guaranteed(n, q, every), `route is not the worst, n=${n} q=${q} every=${every}`);
      assert.equal(ruined, before.every(t => t < 0));
      assert.equal(ruined, every === 0 || every > safeEvery);
      if (!every) assert.equal(steps.length, fewest);
      routes++;
    }
  }
}

assert.deepEqual(rule(5, 3), {fewest: 3, safeEvery: 2});
assert.deepEqual(rule(4, 3), {fewest: 4, safeEvery: 3});
assert.deepEqual(rule(12, 9), {fewest: 4, safeEvery: 3});
assert.deepEqual(rule(10, 9), {fewest: 10, safeEvery: 9});
for (const [n, q] of [[2, 1], [5, 2], [6, 3], [5, 5], [5, 3.5], ['5', 3], [61, 40]]) assert.throws(() => rule(n, q), RangeError);
for (const every of [-1, 1.5, 61, '2']) assert.throws(() => route(5, 3, every), RangeError);
console.log(`${searched} voting rules searched completely, ${routes} routes replayed`);
