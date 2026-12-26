'use strict';
// Every scheme takes a string of 3 to 9 digits and returns one check character.
const digits = s => [...s].map(c => c === 'X' ? 10 : Number(c));
const doubled = d => d > 4 ? 2 * d - 9 : 2 * d;

// Verhoeff: combine digits like the turns and flips of a pentagon.
const turn = (a, b) => {
  if (a < 5) return b < 5 ? (a + b) % 5 : 5 + (a + b) % 5;
  return b < 5 ? 5 + (a - b) % 5 : (a - b + 5) % 5;
};
const shuffle = [1, 5, 7, 6, 2, 8, 3, 0, 9, 4];
const inverse = d => d > 0 && d < 5 ? 5 - d : d;
const scramble = (d, times) => { while (times--) d = shuffle[d]; return d; };

// Each sum runs from the digit beside the check character, moving left.
const fromRight = (s, f) => digits(s).reverse().reduce((t, d, i) => t + f(d, i), 0);
const schemes = {
  barcode: { name: 'Shop barcode', check: s => String((10 - fromRight(s, (d, i) => d * (i % 2 ? 1 : 3)) % 10) % 10) },
  luhn: { name: 'Payment card (Luhn)', check: s => String((10 - fromRight(s, (d, i) => i % 2 ? d : doubled(d)) % 10) % 10) },
  verhoeff: { name: 'Pentagon (Verhoeff)', check: s => String(inverse(digits(s).reverse().reduce((c, d, i) => turn(c, scramble(d, (i + 1) % 8)), 0))) },
  eleven: { name: 'Older book number (modulo 11)', check: s => { const c = (11 - fromRight(s, (d, i) => d * (i + 2)) % 11) % 11; return c === 10 ? 'X' : String(c); } }
};
const complete = (id, s) => s + schemes[id].check(s);
const accepts = (id, code) => (id === 'eleven' ? /^\d{3,9}[\dX]$/ : /^\d{4,10}$/).test(code)
  && schemes[id].check(code.slice(0, -1)) === code.at(-1);

const kinds = { change: 'One wrong character', swap: 'Neighbors swapped', jump: 'Swapped across one', twin: 'Double mistyped (44 as 77)' };
// Every distinct slip of each kind, including slips that touch the check character.
function slips(code, id) {
  const out = [], c = [...code], n = c.length;
  const put = (kind, at, pairs) => {
    const next = [...c];
    pairs.forEach(([i, v]) => { next[i] = v; });
    const typed = next.join('');
    out.push({ kind, at, typed, missed: accepts(id, typed) });
  };
  for (let i = 0; i < n; i++) {
    const symbols = id === 'eleven' && i === n - 1 ? '0123456789X' : '0123456789';
    for (const v of symbols) if (v !== c[i]) put('change', [i], [[i, v]]);
    if (i + 1 < n && c[i] !== c[i + 1]) put('swap', [i, i + 1], [[i, c[i + 1]], [i + 1, c[i]]]);
    if (i + 2 < n && c[i] !== c[i + 2]) put('jump', [i, i + 2], [[i, c[i + 2]], [i + 2, c[i]]]);
    if (i + 1 < n && c[i] === c[i + 1]) for (const v of '0123456789') if (v !== c[i]) put('twin', [i, i + 1], [[i, v], [i + 1, v]]);
  }
  return out;
}
if (typeof module !== 'undefined') module.exports = { schemes, complete, accepts, slips, kinds, doubled };
