// One row of identical tiles across a wall, no gaps between tiles. All sizes are whole numbers.
// The offset is how much of the first tile is cut away at the left edge, from 0 (flush) to tile - 1.
// A piece is { x, w, cut } with its left side at x. Core by Arch Nagel.
const whole = n => Number.isInteger(n) && n > 0;

function layout(wall, tile, offset = 0) {
  if (!whole(wall) || !whole(tile)) throw new RangeError('Use whole numbers above zero.');
  if (!Number.isInteger(offset) || offset < 0 || offset >= tile) throw new RangeError('The offset runs from 0 to one less than the tile.');
  const pieces = [];
  for (let start = -offset; start < wall; start += tile) {
    const x = Math.max(start, 0), w = Math.min(start + tile, wall) - x;
    pieces.push({ x, w, cut: w < tile });
  }
  const left = pieces[0].w, right = pieces[pieces.length - 1].w;
  return { wall, tile, offset, pieces, left, right, narrow: Math.min(left, right), tiles: pieces.length, cuts: pieces.filter(p => p.cut).length };
}

// Every offset is tried. The widest narrower end wins, then the fewest tiles, then the fewest cuts, then the smallest offset.
function best(wall, tile) {
  if (!whole(wall) || !whole(tile)) throw new RangeError('Use whole numbers above zero.');
  let top = null; const ties = [];
  for (let offset = 0; offset < tile; offset++) {
    const l = layout(wall, tile, offset);
    const better = !top || l.narrow > top.narrow || (l.narrow === top.narrow && (l.tiles < top.tiles || (l.tiles === top.tiles && l.cuts < top.cuts)));
    if (better) { top = l; ties.length = 0; }
    if (l.narrow === top.narrow && l.tiles === top.tiles && l.cuts === top.cuts) ties.push(offset);
  }
  return { ...top, offsets: ties };
}

// Flush start beside the best start. gain is how much wider the narrower end becomes.
function compare(wall, tile) {
  const flush = layout(wall, tile, 0), shifted = best(wall, tile);
  return { flush, best: shifted, gain: shifted.narrow - flush.narrow, extraTiles: shifted.tiles - flush.tiles, extraCuts: shifted.cuts - flush.cuts };
}

const api = { layout, best, compare };
if (typeof module !== 'undefined') module.exports = api; else globalThis.TileSeam = api;
