// Identical rectangular books lying flat in one layer. All sizes are whole numbers.
// A placed book is { x, y, w, h } with its corner at x, y. Core by Arch Nagel.
const whole = n => Number.isInteger(n) && n > 0;
function check(...sizes) { if (!sizes.every(whole)) throw new RangeError('Use whole numbers above zero.'); }

// Fill rows of the given kinds from the top. Each kind is { w, h, rows }.
function layRows(W, kinds) {
  const books = [];
  let y = 0;
  for (const { w, h, rows } of kinds) for (let r = 0; r < rows; r++, y += h)
    for (let x = 0; x + w <= W; x += w) books.push({ x, y, w, h });
  return books;
}

// Every book the same way round.
function sameWay(W, H, a, b) {
  check(W, H, a, b);
  const lay = (w, h) => ({ books: layRows(W, [{ w, h, rows: Math.floor(H / h) }]) });
  return { straight: lay(a, b), turned: lay(b, a) };
}

// Best mix of full rows, where all books in one row face the same way. Fewest turned rows wins a tie.
function bestRows(W, H, a, b) {
  let best = null;
  for (let turned = 0; turned * a <= H; turned++) {
    const straight = Math.floor((H - turned * a) / b);
    const count = straight * Math.floor(W / a) + turned * Math.floor(W / b);
    if (!best || count > best.count) best = { count, straight, turned };
  }
  return best;
}

// Rows across the shelf, or the same idea in columns, whichever holds more.
function mixed(W, H, a, b) {
  check(W, H, a, b);
  const rows = bestRows(W, H, a, b), cols = bestRows(H, W, a, b);
  if (rows.count >= cols.count) return { direction: 'rows', books: layRows(W, [{ w: a, h: b, rows: rows.straight }, { w: b, h: a, rows: rows.turned }]) };
  const books = layRows(H, [{ w: a, h: b, rows: cols.straight }, { w: b, h: a, rows: cols.turned }]).map(({ x, y, w, h }) => ({ x: y, y: x, w: h, h: w }));
  return { direction: 'columns', books };
}

// No layout of any kind can beat this. Matching it proves a layout is the best possible. Missing it proves nothing.
function areaLimit(W, H, a, b) { check(W, H, a, b); return Math.floor(W * H / (a * b)); }

function compare(W, H, a, b) {
  const { straight, turned } = sameWay(W, H, a, b), mix = mixed(W, H, a, b), limit = areaLimit(W, H, a, b);
  const bestSame = Math.max(straight.books.length, turned.books.length);
  return { straight, turned, mixed: mix, limit, gain: mix.books.length - bestSame, provenBest: mix.books.length === limit };
}

// Four 3 by 2 books around a gap on a 5 by 5 shelf. Rows and columns reach only three.
const pinwheel = { W: 5, H: 5, a: 3, b: 2, books: [{ x: 0, y: 0, w: 3, h: 2 }, { x: 3, y: 0, w: 2, h: 3 }, { x: 2, y: 3, w: 3, h: 2 }, { x: 0, y: 2, w: 2, h: 3 }] };

if (typeof module !== 'undefined') module.exports = { sameWay, bestRows, mixed, areaLimit, compare, pinwheel };
