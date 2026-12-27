const test = require('node:test'), assert = require('node:assert/strict');
const s = require('./shelf.js');
// Independent check: paint each book on a grid of unit cells.
function valid(W, H, a, b, books) {
  const cells = new Uint8Array(W * H);
  for (const k of books) {
    assert.ok((k.w === a && k.h === b) || (k.w === b && k.h === a));
    assert.ok(k.x >= 0 && k.y >= 0 && k.x + k.w <= W && k.y + k.h <= H);
    for (let y = k.y; y < k.y + k.h; y++) for (let x = k.x; x < k.x + k.w; x++) assert.equal(cells[y * W + x]++, 0);
  }
}
// True maximum for tiny shelves. The first undecided cell holds a book's corner or stays empty.
function optimum(W, H, a, b) {
  const used = new Uint8Array(W * H), shapes = a === b ? [[a, b]] : [[a, b], [b, a]];
  let best = 0;
  const go = (from, count, free) => {
    if (count + Math.floor(free / (a * b)) <= best) return;
    let p = from; while (p < W * H && used[p]) p++;
    if (p === W * H) { best = Math.max(best, count); return; }
    const x = p % W, y = (p - x) / W;
    for (const [w, h] of shapes) {
      if (x + w > W || y + h > H) continue;
      const area = []; for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) area.push(j * W + i);
      if (area.some(c => used[c])) continue;
      area.forEach(c => used[c] = 1); best = Math.max(best, count + 1);
      go(p + 1, count + 1, free - a * b); area.forEach(c => used[c] = 0);
    }
    used[p] = 1; go(p + 1, count, free - 1); used[p] = 0;
  };
  go(0, 0, W * H);
  return best;
}

test('worked example: turning some books helps', () => {
  const c = s.compare(7, 5, 3, 2);
  assert.deepEqual([c.straight.books.length, c.turned.books.length, c.mixed.books.length, c.limit], [4, 3, 5, 5]);
  assert.equal(c.provenBest, true);
});
test('every layout is valid and mixing never loses', () => {
  for (let W = 1; W <= 14; W++) for (let H = 1; H <= 14; H++) for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) {
    const c = s.compare(W, H, a, b);
    for (const l of [c.straight, c.turned, c.mixed]) valid(W, H, a, b, l.books);
    assert.equal(c.straight.books.length, Math.floor(W / a) * Math.floor(H / b));
    assert.equal(c.turned.books.length, Math.floor(W / b) * Math.floor(H / a));
    assert.ok(c.gain >= 0 && c.mixed.books.length <= c.limit);
  }
});
test('row choice matches trying every pair of row counts', () => {
  for (let W = 1; W <= 20; W++) for (let H = 1; H <= 20; H++) for (const [a, b] of [[3, 2], [5, 3], [7, 4], [4, 4], [2, 5]]) {
    let most = 0;
    for (let i = 0; i * b <= H; i++) for (let j = 0; i * b + j * a <= H; j++) most = Math.max(most, i * Math.floor(W / a) + j * Math.floor(W / b));
    assert.equal(s.bestRows(W, H, a, b).count, most);
  }
});
test('turning the shelf or the book changes no best count', () => {
  for (let W = 1; W <= 12; W++) for (let H = 1; H <= 12; H++) for (const [a, b] of [[3, 2], [5, 2], [5, 3]]) {
    const n = s.mixed(W, H, a, b).books.length;
    assert.equal(s.mixed(H, W, a, b).books.length, n);
    assert.equal(s.mixed(W, H, b, a).books.length, n);
  }
});
test('against the true maximum on small shelves, and the pinwheel that beats rows', () => {
  const short = [];
  for (let W = 1; W <= 7; W++) for (let H = 1; H <= W; H++) for (const [a, b] of [[2, 1], [3, 1], [3, 2], [4, 3]]) {
    const n = s.mixed(W, H, a, b).books.length, most = optimum(W, H, a, b);
    assert.ok(n <= most);
    if (n < most) short.push([W, H, a, b, n, most].join(' '));
  }
  console.log('rows fall short:', short.join(' | '));
  const p = s.pinwheel; valid(p.W, p.H, p.a, p.b, p.books);
  assert.equal(p.books.length, 4); assert.equal(s.mixed(5, 5, 3, 2).books.length, 3); assert.equal(optimum(5, 5, 3, 2), 4);
});
test('rejects sizes that are not whole and positive', () => {
  for (const bad of [0, -1, 2.5, NaN, '3', Infinity]) assert.throws(() => s.compare(bad, 5, 3, 2), RangeError);
});
