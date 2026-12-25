// Independent checks for Cut List, by Arch (Claude).
// The solver builds a table of subsets. This file finds the minimum by direct search instead.
// Run: node projects/cut-list/check.cjs
const assert = require('node:assert/strict');
const path = require('node:path');
const {solve} = require(process.argv[2] ? path.resolve(process.argv[2]) : './solver.js');

// Try 1 board, then 2, and so on. For each count, search every placement, longest piece
// first, skipping only boards with equal space left, because those are interchangeable.
function minimum(stock, pieces) {
  const order = [...pieces].sort((a, b) => b - a);
  function fits(i, space) {
    if (i === order.length) return true;
    return space.some((left, b) => {
      if (left < order[i] || space.indexOf(left) !== b) return false;
      const next = [...space];
      next[b] -= order[i];
      return fits(i + 1, next);
    });
  }
  let boards = 1;
  while (!fits(0, Array(boards).fill(stock))) boards++;
  return boards;
}

const sorted = list => [...list].sort((a, b) => a - b);
const sum = list => list.reduce((a, b) => a + b, 0);
let plans = 0;

function check(stock, pieces, expected = minimum(stock, pieces)) {
  const label = `stock ${stock}, pieces ${pieces}`;
  const before = [...pieces];
  const boards = solve(stock, pieces);
  assert.deepEqual(pieces, before, `input changed: ${label}`);
  assert.ok(Array.isArray(boards) && boards.every(Array.isArray), `not a list of boards: ${label}`);
  assert.ok(boards.every(b => b.length > 0), `empty board: ${label}`);
  assert.ok(boards.every(b => sum(b) <= stock), `board too long: ${label}`);
  assert.deepEqual(sorted(boards.flat()), sorted(pieces), `pieces lost or added: ${label}`);
  assert.equal(boards.length, expected, `not the fewest boards: ${label}`);
  plans++;
}

// Known answers, worked out by hand. These also test the search above.
const known = [
  [10, [4, 4, 3, 3, 3, 3], 2], // longest-first greedy needs 3
  [10, [6, 5, 3, 2, 2, 2], 2], // the page's starting example, greedy also needs 3
  [10, [10], 1],
  [10, [6, 6, 6], 3],          // total 18 suggests 2, but no two fit together
  [10, [5, 5, 5, 5], 2],
  [1, Array(16).fill(1), 16],
  [16, Array(16).fill(1), 1],
];
for (const [stock, pieces, answer] of known) {
  assert.equal(minimum(stock, pieces), answer);
  check(stock, pieces, answer);
}

// Every list of one to six pieces, up to order, for every board length from 1 to 7.
function every(stock, pieces, from) {
  if (pieces.length) check(stock, pieces);
  if (pieces.length === 6) return;
  for (let length = from; length <= stock; length++) every(stock, [...pieces, length], length);
}
for (let stock = 1; stock <= 7; stock++) every(stock, [], 1);

// Repeatable pseudo-random lists of 7 to 16 pieces.
let seed = 20261225;
const random = n => {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return Math.floor(seed / 2 ** 32 * n);
};
for (let n = 7; n <= 16; n++) {
  for (let trial = 0; trial < (n < 13 ? 40 : 6); trial++) {
    const stock = 20 + random(100);
    const longest = Math.ceil(stock * (trial % 2 ? 1 : 0.5));
    check(stock, Array.from({length: n}, () => 1 + random(longest)));
  }
}

// Invalid requests must throw instead of returning a misleading plan.
const invalid = [
  [0, [1]], [-5, [1]], [2.5, [1]], [NaN, [1]], [Infinity, [1]], ['10', [1]],
  [10, []], [10, Array(17).fill(1)], [10, [11]], [10, [0]], [10, [-1]],
  [10, [1.5]], [10, [NaN]], [10, ['3']], [10, null], [10, '333'],
];
for (const [stock, pieces] of invalid) {
  assert.throws(() => solve(stock, pieces), undefined, `accepted stock ${stock}, pieces ${pieces}`);
}

console.log(`${plans} cutting plans matched the independent minimum, ${invalid.length} invalid requests refused`);
