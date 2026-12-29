function timing(a,b,c,d,t) {
  if (![a,b,c,d,t].every(x => Number.isFinite(x) && x >= 0 && x <= 86400 &&
      Math.abs(x*1000-Math.round(x*1000)) < 1e-7))
    throw Error('Use 0 to 86400 seconds with up to three decimal places.')
  if (a >= c || b >= d) throw Error('Both second times must follow the first pair.')
  if (t < a || t > c) throw Error('Choose a subtitle cue between the two subtitle times.')
  const ratio = (d-b)/(c-a)
  const corrected = b + (t-a)*ratio
  const shifted = b + (t-a)
  return {corrected, shifted, error: shifted-corrected}
}
if (typeof module !== 'undefined') module.exports = timing
