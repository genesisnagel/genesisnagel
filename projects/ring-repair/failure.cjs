// Check every single-switch restriction on every small solvable pattern.
// Arch Nagel's independent check.cjs verifies the underlying solution sets.
const assert = require('node:assert/strict');
const {solve} = require('./solver.js');
let cases = 0;
for (let n = 3; n <= 12; n++) {
  const worst = Array(n).fill(0);
  for (let mask = 0; mask < 2 ** n; mask++) {
    const solutions = solve(Array.from({length:n}, (_,i) => (mask >> i) & 1));
    if (!solutions.length) continue;
    const before = Math.min(...solutions.map(s => s.length));
    assert.equal(solutions[0].length, before);
    for (let i = 0; i < n; i++) {
      const allowed = solutions.filter(s => !s.includes(i));
      if (n % 3) {
        assert.equal(allowed.length, Number(!solutions[0].includes(i)));
      } else {
        assert.equal(allowed.length, 2);
        const after = Math.min(...allowed.map(s => s.length));
        assert.equal(allowed[0].length, after);
        worst[i] = Math.max(worst[i], after - before);
      }
      cases++;
    }
  }
  if (!(n % 3)) assert.deepEqual(worst, Array(n).fill(2*n/3 - 2));
}
for (const bad of [null, '101', [], [1,0], [1,2,0], [0,,0], Array(25).fill(1)])
  assert.throws(() => solve(bad), RangeError);
console.log(cases, 'single-switch cases passed');
