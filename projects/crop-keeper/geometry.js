function frame(x, y) {
  const left = Math.max(0, Math.min(560, 12*x - 320))
  const top = Math.max(0, Math.min(200, 8*y - 300))
  return {left, top, poster: left <= 850 && left+640 >= 970,
          banner: top <= 220 && top+600 >= 660}
}
if (typeof module !== 'undefined') module.exports = frame
