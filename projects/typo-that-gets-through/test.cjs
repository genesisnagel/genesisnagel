'use strict';
const test = require('node:test'), assert = require('node:assert/strict');
const { schemes, complete, accepts, slips, doubled } = require('./check.js');
const ids = Object.keys(schemes);
const abs = Math.abs;

test('Published examples of each scheme', () => {
  assert.equal(schemes.barcode.check('400638133393'), '1');
  assert.equal(schemes.luhn.check('7992739871'), '3');
  assert.equal(schemes.verhoeff.check('236'), '3');
  assert.equal(schemes.eleven.check('030640615'), '2');
});

test('The worked example', () => {
  // By hand: 3×3 + 6 + 1×3 + 9 + 0×3 + 4 = 31, so 9 more reaches 40.
  const missed = id => slips(complete(id, '409163'), id).filter(s => s.missed && ['change', 'swap'].includes(s.kind)).map(s => s.typed);
  assert.equal(complete('barcode', '409163'), '4091639');
  assert.deepEqual(missed('barcode'), ['4096139']);
  assert.equal(complete('luhn', '409163'), '4091633');
  assert.deepEqual(missed('luhn'), ['4901633']);
  assert.deepEqual(missed('verhoeff'), []);
  assert.deepEqual(missed('eleven'), []);
});

test('Every code with 3 or 4 digits, plus 9-digit samples: exactly the stated slips get through', () => {
  const payloads = [];
  for (const n of [3, 4]) for (let i = 0; i < 10 ** n; i++) payloads.push(String(i).padStart(n, '0'));
  for (let i = 0, x = 7; i < 3000; i++) { x = (x * 48271) % 2147483647; payloads.push(String(x % 1e9).padStart(9, '0')); }
  for (const id of ids) for (const p of payloads) {
    const code = complete(id, p);
    assert.ok(accepts(id, code));
    for (const s of slips(code, id)) {
      if (s.kind === 'change') assert.equal(s.missed, false, id + code + s.typed);
      if (s.kind === 'swap') {
        const [a, b] = s.at.map(i => Number(code[i]));
        const expected = id === 'barcode' ? abs(a - b) === 5 : id === 'luhn' ? a + b === 9 && a * b === 0 : false;
        assert.equal(s.missed, expected, id + code + s.typed);
      }
      if (s.kind === 'jump' && id !== 'verhoeff') assert.equal(s.missed, id !== 'eleven', id + code + s.typed);
    }
  }
});

test('No slip list repeats or leaves the code unchanged', () => {
  for (const id of ids) {
    const code = complete(id, '440916377'), all = slips(code, id).map(s => s.typed);
    assert.equal(new Set(all).size, all.length);
    assert.ok(!all.includes(code));
  }
});

test('The proof: some pair always collides, and Luhn reaches the minimum of one', () => {
  const pairs = (f, g) => {
    const d = [...Array(10).keys()].map(x => (f(x) - g(x) + 10) % 10);
    let hits = 0;
    for (let a = 0; a < 10; a++) for (let b = a + 1; b < 10; b++) if (d[a] === d[b]) hits++;
    return hits;
  };
  assert.equal(pairs(doubled, x => x), 1);
  // Relabelling digits lets one scramble be the identity, so all 10! choices of the other suffice.
  const p = [...Array(10).keys()];
  let least = 99, seen = 0;
  const walk = k => {
    if (k === 10) { seen++; least = Math.min(least, pairs(x => p[x], x => x)); return; }
    for (let i = k; i < 10; i++) { [p[k], p[i]] = [p[i], p[k]]; walk(k + 1); [p[k], p[i]] = [p[i], p[k]]; }
  };
  walk(0);
  assert.equal(seen, 3628800);
  assert.equal(least, 1);
});
