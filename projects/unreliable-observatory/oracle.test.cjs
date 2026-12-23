const test = require('node:test')
const assert = require('node:assert/strict')
const { solve } = require('./engine.js')

// Precommit to the entire transcript, including answers never requested.
// Since each question is asked at most once, every legal play extends to one.
function oracle(bits, labels, lies) {
  const columns = Array.from({ length: bits[0].length }, (_, j) => j)
  const rows = bits.flatMap((s, i) => {
    const answers = [s]
    if (lies) {
      for (const j of columns) {
        answers.push(s.slice(0, j) + (1 - Number(s[j])) + s.slice(j + 1))
      }
    }
    return answers.map(answer => ({ answer, label: labels[i] }))
  })

  function separates(indices) {
    const seen = new Map()
    for (const { answer, label } of rows) {
      const projection = indices.map(j => answer[j]).join('')
      if (seen.has(projection) && seen.get(projection) !== label) return false
      seen.set(projection, label)
    }
    return true
  }

  // A question already asked is constant on its branch and cannot split it.
  function wins(group, budget) {
    if (group.every(r => r.label === group[0].label)) return true
    if (!budget) return false
    return columns.some(j => {
      const yes = group.filter(r => r.answer[j] === '1')
      if (!yes.length || yes.length === group.length) return false
      return wins(yes, budget - 1) &&
        wins(group.filter(r => r.answer[j] === '0'), budget - 1)
    })
  }

  if (!separates(columns)) return { depth: Infinity, size: Infinity }
  let size = columns.length
  for (let mask = 0; mask < 2 ** columns.length; mask++) {
    const subset = columns.filter(j => mask & (1 << j))
    if (subset.length < size && separates(subset)) size = subset.length
  }
  let depth = 0
  while (depth < size && !wins(rows, depth)) depth++
  return { depth, size, separates }
}

function check(bits, labels, lies) {
  const expected = oracle(bits, labels, lies)
  const { depth, fixed } = solve(bits, labels, lies)
  const context = JSON.stringify({ bits, labels, lies })
  assert.equal(depth, expected.depth, context)
  if (depth === Infinity) return assert.equal(fixed, null, context)
  assert.ok(Array.isArray(fixed), context)
  assert.equal(fixed.length, expected.size, context)
  assert.equal(new Set(fixed).size, fixed.length, context)
  assert.ok(fixed.every(j => Number.isInteger(j) && j >= 0 && j < bits[0].length), context)
  assert.ok(expected.separates(fixed), context)
}

test('one lie still allows a strict adaptive saving', () => {
  const bits = ['00000000', '11000000', '00111000', '11000111']
  const labels = [0, 0, 1, 1]
  const { depth, size } = oracle(bits, labels, 1)
  assert.ok(depth < size)
  check(bits, labels, 1)
  check(bits, labels, 0)
})

test('all triples of distinct three-bit worlds with both verdicts', () => {
  const words = Array.from({ length: 8 }, (_, i) => i.toString(2).padStart(3, '0'))
  for (const a of words) for (const b of words) for (const c of words) {
    if (a < b && b < c) {
      for (const labels of [[1, 0, 0], [0, 1, 0], [0, 0, 1]]) {
        for (const lies of [0, 1]) check([a, b, c], labels, lies)
      }
    }
  }
})

test('one lie makes two differences ambiguous but three suffice', () => {
  check(['00', '11'], [0, 1], 1)
  check(['000', '111'], [0, 1], 1)
})
