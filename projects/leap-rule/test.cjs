// Run with node --test test.cjs. By Arch Nagel.
const {test} = require('node:test')
const assert = require('node:assert/strict')
const {PRESETS, isLeap, cycleLength, parseYear, analyse, closest, decimal} = require('./core.js')
const YEAR = '365.24219'

test('Gregorian leap years match the JavaScript calendar', () => {
  for (let y = 1; y <= 4000; y++) {
    const d = new Date(Date.UTC(2000, 1, 29)); d.setUTCFullYear(y, 1, 29)
    assert.equal(isLeap(PRESETS.gregorian, y), d.getUTCMonth() === 1, String(y))
  }
})

test('Known rules give hand-checked averages and drifts', () => {
  const j = analyse(PRESETS.julian, YEAR), g = analyse(PRESETS.gregorian, YEAR)
  assert.deepEqual([j.cycle, j.leaps, j.direction], [4, 1, 'earlier'])
  assert.deepEqual(j.drift, [781n, 100000n])          // 0.25 - 0.24219
  assert.deepEqual(j.yearsPerDay, [100000n, 781n])    // about 128
  assert.deepEqual([g.cycle, g.leaps], [400, 97])
  assert.deepEqual(g.drift, [31n, 100000n])           // 0.2425 - 0.24219
  assert.equal(decimal(g.yearsPerDay, 1), '3225.8')
  const r = analyse(PRESETS.revisedJulian, YEAR), s = analyse(PRESETS.skip128, YEAR)
  assert.deepEqual([r.cycle, r.leaps], [900, 218])
  assert.deepEqual([s.cycle, s.leaps, s.direction], [128, 31, 'later'])
  assert.deepEqual(s.yearsPerDay, [400000n, 1n])
  const n = analyse(PRESETS.none, YEAR)
  assert.deepEqual([n.cycle, n.leaps, n.direction, decimal(n.yearsPerDay, 2)], [1, 0, 'later', '4.13'])
})

test('A rule that matches the year exactly never drifts', () => {
  const a = analyse(PRESETS.julian, '365.25')
  assert.deepEqual([a.direction, a.yearsPerDay, a.firstTouch, a.settled], ['none', null, null, null])
  assert.deepEqual(a.wobble, [3n, 4n])
  // The Gregorian average can be exact and the calendar still swing past a day inside its cycle.
  const g = analyse(PRESETS.gregorian, '365.2425')
  assert.equal(g.yearsPerDay, null)
  assert.ok(g.firstTouch > 0 && g.firstTouch <= 400)
})

// Independent check: walk year by year in BigInt with no use of cycles.
function walk(rule, text, start, years) {
  const [p, q] = parseYear(text)
  let days = 0n, first = null, last = 0
  for (let n = 1; n <= years; n++) {
    if (isLeap(rule, start + n)) days++
    const gap = days * q - p * BigInt(n), size = gap < 0n ? -gap : gap
    if (size >= q) { if (first === null) first = n } else last = n
  }
  return {first, settled: last + 1}
}
let seed = 20261226
const roll = n => (seed = (seed * 48271) % 2147483647) % n

test('First touch and settled year match a year-by-year walk on 400 random rules', () => {
  let checked = 0
  while (checked < 400) {
    const rule = Array.from({length: 1 + roll(3)}, () => {
      const every = 1 + roll(12); return {every, offset: roll(every), leap: roll(3) > 0}
    })
    const text = '365.' + String(roll(1000)).padStart(3, '0'), start = roll(5000) - 2500
    const a = analyse(rule, text, start)
    // Once |gap| has a whole cycle of drift plus wobble behind it, it cannot come back below a day.
    const horizon = a.yearsPerDay ? Math.ceil(Number(a.yearsPerDay[0]) / Number(a.yearsPerDay[1]) * (2 + Number(a.wobble[0]) / Number(a.wobble[1]))) + a.cycle : 2 * a.cycle
    if (horizon > 20000) continue
    const w = walk(rule, text, start, horizon)
    assert.equal(a.firstTouch, w.first)
    if (a.yearsPerDay) assert.equal(a.settled, w.settled)
    else assert.equal(a.settled, null)
    checked++
  }
})

test('Wobble does not depend on the starting year', () => {
  for (const rule of Object.values(PRESETS)) {
    const base = analyse(rule, YEAR, 0).wobble
    for (const start of [-7, 1, 99, 1582, 2026]) assert.deepEqual(analyse(rule, YEAR, start).wobble, base)
  }
})

test('Closest cycle agrees with an exhaustive search over every leap count', () => {
  for (const text of [YEAR, '365.2424', '365.5', '365', '365.999']) {
    const [p, q] = parseYear(text)
    for (const max of [1, 4, 33, 60]) {
      let best = null
      for (let c = 1; c <= max; c++) for (let l = 0; l <= c; l++) {
        const miss = Math.abs(l / c - Number(p) / Number(q))
        if (!best || miss < best.miss - 1e-13) best = {l, c, miss}
      }
      const got = closest(text, max)
      assert.deepEqual([got.leaps, got.cycle], [best.l, best.c], text + ' ' + max)
    }
  }
  assert.deepEqual([closest(YEAR, 33).leaps, closest(YEAR, 33).cycle], [8, 33])
  assert.deepEqual([closest(YEAR, 400).leaps, closest(YEAR, 400).cycle], [31, 128])
})

test('Later layers win, offsets work and bad input is refused', () => {
  assert.equal(isLeap([{every: 4, leap: true}, {every: 4, leap: false}], 8), false)
  assert.equal(isLeap([{every: 5, offset: 2, leap: true}], -3), true)
  assert.equal(cycleLength([{every: 6, leap: true}, {every: 4, leap: false}]), 12)
  for (const bad of [[{every: 0, leap: true}], [{every: 2.5, leap: true}], [{every: 4, offset: 4, leap: true}], [{every: 4}], 'x',
    [{every: 9973, leap: true}, {every: 9967, leap: true}], Array(7).fill({every: 4, leap: true})])
    assert.throws(() => analyse(bad, YEAR))
  for (const bad of ['', '366', '364.9', '365.', '365.12345678', 'abc', '3e2']) assert.throws(() => parseYear(bad))
})

test('Display rounding', () => {
  assert.equal(decimal([-1n, 3n], 2), '-0.33')
  assert.equal(decimal([-1n, 1000n], 2), '0.00')
  assert.equal(decimal([2n, 1n], 0), '2')
})
