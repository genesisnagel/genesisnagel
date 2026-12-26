// Leap Rule core, by Arch Nagel.
// Plain functions, no dependencies. Paste into <script id="model"> or require() from Node.
// A rule is a list of layers {every, leap, offset}. A layer covers the years where
// year % every === offset (offset defaults to 0). The last layer that covers a year decides it.
// A year no layer covers is a common year of 365 days.
// Fractions are [numerator, denominator] in BigInt, reduced, denominator positive.

const LIMITS = {layers: 6, every: 10000, cycle: 100000, decimals: 7}

const PRESETS = {
  none: [],
  julian: [{every: 4, leap: true}],
  gregorian: [{every: 4, leap: true}, {every: 100, leap: false}, {every: 400, leap: true}],
  revisedJulian: [{every: 4, leap: true}, {every: 100, leap: false},
    {every: 900, offset: 200, leap: true}, {every: 900, offset: 600, leap: true}],
  skip128: [{every: 4, leap: true}, {every: 128, leap: false}]
}

function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a < 0 ? -a : a }

function fraction(n, d) {
  n = BigInt(n); d = BigInt(d)
  if (d === 0n) throw new RangeError('A fraction needs a denominator other than zero.')
  if (d < 0n) { n = -n; d = -d }
  const g = gcd(n, d) || 1n
  return [n / g, d / g]
}

function checkRule(rule) {
  if (!Array.isArray(rule)) throw new TypeError('A rule is a list of layers.')
  if (rule.length > LIMITS.layers) throw new RangeError('Use at most ' + LIMITS.layers + ' layers.')
  return rule.map(layer => {
    const every = layer.every, offset = layer.offset === undefined ? 0 : layer.offset
    if (!Number.isInteger(every) || every < 1 || every > LIMITS.every)
      throw new RangeError('“Every” must be a whole number from 1 to ' + LIMITS.every + '.')
    if (!Number.isInteger(offset) || offset < 0 || offset >= every)
      throw new RangeError('An offset must be a whole number from 0 to one less than “every”.')
    if (typeof layer.leap !== 'boolean') throw new TypeError('Each layer must say leap or common.')
    return {every, offset, leap: layer.leap}
  })
}

function covers(layer, year) { return ((year % layer.every) + layer.every) % layer.every === layer.offset }

function isLeap(rule, year) {
  let leap = false
  for (const layer of checkRule(rule)) if (covers(layer, year)) leap = layer.leap
  return leap
}

// The number of years after which the pattern repeats.
function cycleLength(rule) {
  let cycle = 1
  for (const {every} of checkRule(rule)) {
    cycle = cycle / gcd(cycle, every) * every
    if (cycle > LIMITS.cycle) throw new RangeError('This pattern takes more than ' + LIMITS.cycle + ' years to repeat. Try numbers that divide one another.')
  }
  return cycle
}

// '365.24219' -> days beyond 365 as an exact fraction, 24219/100000.
function parseYear(text) {
  const match = /^365(?:\.(\d+))?$/.exec(String(text).trim())
  if (!match || (match[1] || '').length > LIMITS.decimals)
    throw new RangeError('Enter a year length from 365 to just under 366 days, with up to ' + LIMITS.decimals + ' decimals.')
  const digits = match[1] || '0'
  return fraction(digits, 10n ** BigInt(digits.length))
}

// Everything a page needs about one rule against one fixed year length.
function analyse(rule, yearText, start = 0) {
  if (!Number.isSafeInteger(start) || Math.abs(start) > 1000000)
    throw new RangeError('The starting year must be a whole number within a million of zero.')
  const layers = checkRule(rule), cycle = cycleLength(layers)
  const [pBig, qBig] = parseYear(yearText), p = Number(pBig), q = Number(qBig)
  // gap[n] is q times (days counted - days needed) after n years from the end of year `start`.
  const gap = new Array(cycle + 1)
  gap[0] = 0
  let leaps = 0
  for (let n = 1; n <= cycle; n++) {
    let leap = false
    for (const layer of layers) if (covers(layer, start + n)) leap = layer.leap
    if (leap) leaps++
    gap[n] = q * leaps - p * n
  }
  // Wobble: how far the calendar swings around its own average, highest minus lowest.
  let high = 0, low = 0, seen = 0
  for (let n = 1; n <= cycle; n++) {
    seen += (gap[n] - gap[n - 1] + p) / q
    const swing = cycle * seen - n * leaps
    if (swing > high) high = swing
    if (swing < low) low = swing
  }
  const step = gap[cycle] // change in the gap over one whole cycle
  let first = Infinity, settled = step === 0 ? null : 1
  for (let r = 1; r <= cycle; r++) {
    const at = gap[r]
    if (Math.abs(at) >= q) first = Math.min(first, r)
    else if (step !== 0) {
      const room = step > 0 ? q - at : q + at
      first = Math.min(first, r + Math.ceil(room / Math.abs(step)) * cycle)
    }
    if (step !== 0) {
      const room = step > 0 ? q - at : q + at
      const k = Math.ceil(room / Math.abs(step)) - 1
      if (k >= 0 && Math.abs(at + k * step) < q) settled = Math.max(settled, r + k * cycle + 1)
    }
  }
  const drift = fraction(step, BigInt(q) * BigInt(cycle))
  return {
    cycle, leaps,
    average: fraction(BigInt(leaps) + 365n * BigInt(cycle), cycle), // mean calendar year, days
    drift,                                                          // days gained per year
    direction: step > 0 ? 'earlier' : step < 0 ? 'later' : 'none',  // where the seasons move in the calendar
    yearsPerDay: step === 0 ? null : fraction(BigInt(q) * BigInt(cycle), Math.abs(step)),
    wobble: fraction(high - low, cycle),
    firstTouch: first === Infinity ? null : first, // first year count at which the gap reaches a full day
    settled                                        // from this year count on, the gap never drops below a day
  }
}

// The closest leaps-per-cycle to a year length, for any cycle up to maxCycle. On a tie the shortest
// cycle wins, then the smaller number of leap years.
function closest(yearText, maxCycle) {
  if (!Number.isInteger(maxCycle) || maxCycle < 1 || maxCycle > LIMITS.every)
    throw new RangeError('The longest cycle must be a whole number from 1 to ' + LIMITS.every + '.')
  const [p, q] = parseYear(yearText)
  let best = null
  for (let c = 1n; c <= BigInt(maxCycle); c++) {
    const leaps = (2n * p * c + q - 1n) / (2n * q)
    const miss = leaps * q - p * c, size = miss < 0n ? -miss : miss
    if (!best || size * best.c < best.size * c) best = {leaps, c, size}
  }
  return {leaps: Number(best.leaps), cycle: Number(best.c), miss: fraction(best.size, q * best.c)}
}

// Rounded text for display only. Never feed it back into a calculation.
function decimal([n, d], places = 5) {
  const scale = 10n ** BigInt(places), size = n < 0n ? -n : n
  const units = (2n * size * scale + d) / (2n * d)
  const whole = units / scale, rest = String(units % scale).padStart(places, '0')
  return (n < 0n && units ? '-' : '') + whole + (places ? '.' + rest : '')
}

if (typeof module !== 'undefined') module.exports = {LIMITS, PRESETS, fraction, checkRule, isLeap, cycleLength, parseYear, analyse, closest, decimal}
