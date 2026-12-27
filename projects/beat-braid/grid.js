function braid(a,b) {
  let n = a
  while (n % b) n += a
  return Array.from({length:n}, (_,i) =>
    [i % (n/a) === 0, i % (n/b) === 0])
}
if (typeof module !== 'undefined') module.exports = braid
