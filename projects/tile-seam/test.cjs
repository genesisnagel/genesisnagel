const test = require('node:test'), assert = require('node:assert/strict');
const s = require('./seam.js');

// Independent check: paint the wall unit by unit and rebuild every piece from the tile grid.
function valid(l) {
  const owner = new Int32Array(l.wall).fill(-1);
  l.pieces.forEach((p, i) => {
    assert.ok(p.w >= 1 && p.w <= l.tile && p.x >= 0 && p.x + p.w <= l.wall);
    assert.equal(p.cut, p.w !== l.tile);
    for (let x = p.x; x < p.x + p.w; x++) { assert.equal(owner[x], -1); owner[x] = i; }
  });
  assert.ok(owner.every(o => o >= 0), 'no gaps');
  // Two units share a piece exactly when they fall in the same tile of the shifted grid.
  for (let x = 1; x < l.wall; x++)
    assert.equal(owner[x] === owner[x - 1], Math.floor((x + l.offset) / l.tile) === Math.floor((x - 1 + l.offset) / l.tile));
  assert.equal(l.pieces.reduce((t, p) => t + p.w, 0), l.wall);
  assert.equal(l.left, l.pieces[0].w); assert.equal(l.right, l.pieces.at(-1).w);
  assert.equal(l.narrow, Math.min(l.left, l.right));
  assert.equal(l.tiles, l.pieces.length); assert.equal(l.cuts, l.pieces.filter(p => p.w < l.tile).length);
}

test('starting example: 250 wall, 60 tile', () => {
  const c = s.compare(250, 60);
  assert.deepEqual(c.flush.pieces.map(p => p.w), [60, 60, 60, 60, 10]);
  assert.deepEqual(c.best.pieces.map(p => p.w), [35, 60, 60, 60, 35]);
  assert.equal(c.best.offset, 25); assert.deepEqual(c.best.offsets, [25]);
  assert.equal(c.gain, 25); assert.equal(c.extraTiles, 0); assert.equal(c.extraCuts, 1);
});

test('every layout covers the wall once, for all small sizes and offsets', () => {
  for (let wall = 1; wall <= 40; wall++) for (let tile = 1; tile <= 12; tile++) for (let o = 0; o < tile; o++) valid(s.layout(wall, tile, o));
});

test('best agrees with the rule worked out by hand', () => {
  for (let wall = 1; wall <= 200; wall++) for (let tile = 1; tile <= 30; tile++) {
    const b = s.best(wall, tile), r = wall % tile;
    valid(b);
    // Whole tiles fit: no cut. Wall no wider than a tile: one piece. Otherwise the two ends share tile + remainder.
    const expected = r === 0 ? tile : wall < tile ? wall : Math.floor((tile + r) / 2);
    assert.equal(b.narrow, expected, `${wall} ${tile}`);
    for (let o = 0; o < tile; o++) assert.ok(s.layout(wall, tile, o).narrow <= b.narrow);
    assert.ok(b.offsets.includes(b.offset)); assert.equal(b.offset, Math.min(...b.offsets));
    for (const o of b.offsets) assert.equal(s.layout(wall, tile, o).narrow, b.narrow);
  }
});

test('shifting never needs an extra tile and never narrows the end', () => {
  for (let wall = 1; wall <= 200; wall++) for (let tile = 1; tile <= 30; tile++) {
    const c = s.compare(wall, tile);
    assert.ok(c.gain >= 0); assert.equal(c.extraTiles, 0); assert.ok(c.extraCuts >= 0 && c.extraCuts <= 1);
    if (wall % tile === 0) { assert.equal(c.best.offset, 0); assert.equal(c.best.cuts, 0); }
  }
});

test('ties: an odd total gives two mirror-image answers', () => {
  const b = s.best(10, 3); // remainder 1, ends share 4: 2 and 2
  assert.deepEqual(b.pieces.map(p => p.w), [2, 3, 3, 2]); assert.deepEqual(b.offsets, [1]);
  const d = s.best(11, 4); // remainder 3, ends share 7: 3 and 4, either way round
  assert.equal(d.narrow, 3); assert.deepEqual(d.offsets, [0, 1]);
  assert.deepEqual(s.layout(11, 4, 1).pieces.map(p => p.w), [3, 4, 4]);
});

test('bad input is refused', () => {
  for (const args of [[0, 5], [5, 0], [2.5, 5], [5, '3'], [10, 4, 4], [10, 4, -1], [10, 4, 1.5]]) assert.throws(() => s.layout(...args), RangeError);
  assert.throws(() => s.best(10, 0), RangeError);
});
