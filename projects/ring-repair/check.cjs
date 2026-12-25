// Independent checks for Ring Repair, by Arch (Claude). Run: node projects/ring-repair/check.cjs
const assert = require('node:assert/strict');
const path = require('node:path');
const {solve} = require(process.argv[2] ? path.resolve(process.argv[2]) : './solver.js');

// Press by press, straight from the rules.
function press(n, presses) {
  const lamps = Array(n).fill(0);
  for (const i of presses) for (const d of [n - 1, 0, 1]) lamps[(i + d) % n] ^= 1;
  return lamps;
}
const tidy = list => list.map(s => [...s].sort((a, b) => a - b).join(' ')).sort();
let patterns = 0;

// Every pattern on 3 to 12 lamps, compared with every possible set of presses.
for (let n = 3; n <= 12; n++) {
  const reached = new Map();
  for (let set = 0; set < 1 << n; set++) {
    const presses = [...Array(n).keys()].filter(i => set >> i & 1);
    const key = press(n, presses).join('');
    if (!reached.has(key)) reached.set(key, []);
    reached.get(key).push(presses);
  }
  let worst = 0;
  for (let p = 0; p < 1 << n; p++) {
    const bits = Array.from({length: n}, (_, i) => p >> i & 1);
    const before = [...bits];
    const got = solve(bits), want = reached.get(bits.join('')) || [];
    assert.deepEqual(bits, before, 'input changed');
    assert.deepEqual(tidy(got), tidy(want), `wrong solutions for ${bits.join('')}`);
    if (got.length) worst = Math.max(worst, Math.min(...got.map(s => s.length)));
    patterns++;
  }
  assert.equal(worst, n % 3 ? n : Math.floor(n / 2), `worst case for ${n} lamps`);

  // Break one switch. If 3 divides n, repair stays possible and costs at most 2n/3 - 2 more presses.
  // Otherwise the only repair either survives or is lost.
  for (let broken = 0; broken < n; broken++) {
    let extra = 0;
    for (const repairs of reached.values()) {
      const left = repairs.filter(s => !s.includes(broken));
      if (n % 3) assert.ok(repairs.length === 1 && left.length <= 1);
      else {
        assert.equal(left.length, 2);
        extra = Math.max(extra, Math.min(...left.map(s => s.length)) - Math.min(...repairs.map(s => s.length)));
      }
    }
    if (n % 3 === 0) assert.equal(extra, 2 * n / 3 - 2, `broken switch ${broken}, ${n} lamps`);
  }
}

// Larger rings: the solution count, each solution, and the hardest pattern.
let seed = 20261225;
const coin = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) >>> 31;
for (let n = 13; n <= 24; n++) {
  const hardest = [];
  if (n % 3) for (let i = 0; i < n; i++) hardest.push(i);
  else {
    const m = n / 3, need = [Math.ceil(m / 2), Math.floor(m / 2), Math.floor(m / 2)];
    for (let i = 0; i < n; i++) if (Math.floor(i / 3) < need[i % 3]) hardest.push(i);
  }
  const answers = solve(press(n, hardest));
  assert.equal(Math.min(...answers.map(s => s.length)), n % 3 ? n : Math.floor(n / 2), `hardest pattern, ${n} lamps`);
  for (let trial = 0; trial < 200; trial++) {
    const bits = Array.from({length: n}, coin);
    const parity = [0, 1, 2].map(r => bits.filter((_, i) => i % 3 === r).reduce((a, b) => a ^ b, 0));
    const solvable = n % 3 !== 0 || (parity[0] === parity[1] && parity[1] === parity[2]);
    const got = solve(bits);
    assert.equal(got.length, n % 3 ? 1 : solvable ? 4 : 0);
    assert.equal(new Set(tidy(got)).size, got.length);
    for (const s of got) assert.deepEqual(press(n, s), bits);
    patterns++;
  }
}
console.log(`${patterns} lamp patterns checked`);
