"use strict";

// For each subset, minimize (board count, length used on last board).
// At equal count, a shorter last fill can accept every future continuation.
function solve(stock, pieces) {
  if (!Number.isSafeInteger(stock) || stock < 1 || !Array.isArray(pieces) ||
      pieces.length < 1 || pieces.length > 16 ||
      [...pieces].some(x => !Number.isSafeInteger(x) || x < 1 || x > stock))
    throw new RangeError("Enter 1–16 positive whole lengths, each within the board.");
  const size = 1 << pieces.length;
  const count = new Uint8Array(size).fill(17);
  const used = new Float64Array(size);
  const last = new Uint8Array(size);
  count[0] = 1;
  for (let mask = 1; mask < size; mask++) {
    for (let i = 0; i < pieces.length; i++) {
      if (!(mask & (1 << i))) continue;
      const prev = mask ^ (1 << i);
      const fresh = pieces[i] > stock - used[prev];
      const n = count[prev] + Number(fresh);
      const fill = pieces[i] + (fresh ? 0 : used[prev]);
      if (n < count[mask] || (n === count[mask] && fill < used[mask])) {
        count[mask] = n;
        used[mask] = fill;
        last[mask] = i;
      }
    }
  }
  const boards = Array.from({length: count[size - 1]}, () => []);
  for (let mask = size - 1; mask; mask ^= 1 << last[mask])
    boards[count[mask] - 1].push(pieces[last[mask]]);
  return boards;
}
if (typeof module !== "undefined") module.exports = {solve};
