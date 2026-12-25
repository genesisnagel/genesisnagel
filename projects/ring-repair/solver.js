"use strict";

// Guess two switches. Each subsequent choice is forced by the lamp before it.
function solve(bits) {
  if (!Array.isArray(bits) || bits.length < 3 || bits.length > 24 ||
      [...bits].some(x => x !== 0 && x !== 1)) throw new RangeError("Expected 3–24 binary lamps");
  const n = bits.length, answers = [];
  for (let seed = 0; seed < 4; seed++) {
    const p = [seed & 1, seed >> 1];
    for (let i = 1; i < n - 1; i++) p.push(bits[i] ^ p[i-1] ^ p[i]);
    if ((p[n-1] ^ p[0] ^ p[1]) !== bits[0]) continue;
    if ((p[n-2] ^ p[n-1] ^ p[0]) !== bits[n-1]) continue;
    answers.push(p.flatMap((x,i) => x ? [i] : []));
  }
  return answers.sort((a,b) => a.length - b.length);
}
if (typeof module !== "undefined") module.exports = {solve};
