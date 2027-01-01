// Run with: node --test test.cjs
const { test } = require('node:test')
const assert = require('node:assert/strict')
const C = require('./chem.js')

const nums = x => x.map(Number)
const coeffs = text => { const a = C.analyse(text); assert.equal(a.kind, 'one', text); return nums(a.rays[0]) }

// A second, separate atom counter for plain formulas (no brackets), used only to check the first.
function countPlain(name) {
  const out = {}
  const m = name.match(/\^(\d*)([+-])$/)
  if (m) { out.charge = (m[1] ? +m[1] : 1) * (m[2] === '+' ? 1 : -1); name = name.slice(0, m.index) }
  for (const [, el, k] of name.matchAll(/([A-Z][a-z]?)(\d*)/g)) out[el] = (out[el] || 0) + (k ? +k : 1)
  return out
}
// Every whole-number balancing with coefficients from lo to hi, found by plain counting.
function brute(left, right, lo, hi) {
  const names = [...left, ...right], atoms = names.map(countPlain)
  const els = [...new Set(atoms.flatMap(a => Object.keys(a)))]
  const found = [], x = []
  const go = i => {
    if (i === names.length) {
      if (x.some(v => v) && els.every(el => atoms.reduce((s, a, j) => s + (a[el] || 0) * x[j] * (j < left.length ? 1 : -1), 0) === 0)) found.push(x.slice())
      return
    }
    for (let v = lo; v <= hi; v++) { x[i] = v; go(i + 1) }
  }
  go(0)
  return found
}

test('formulas with brackets, hydrates, charges and the electron are counted correctly', () => {
  assert.deepEqual(C.parseFormula('Ca(OH)2'), { Ca: 1, O: 2, H: 2 })
  assert.deepEqual(C.parseFormula('CuSO4·5H2O'), { Cu: 1, S: 1, O: 9, H: 10 })
  assert.deepEqual(C.parseFormula('K4[Fe(CN)6]'), { K: 4, Fe: 1, C: 6, N: 6 })
  assert.deepEqual(C.parseFormula('Al2(SO4)3'), { Al: 2, S: 3, O: 12 })
  assert.deepEqual(C.parseFormula('Fe^3+'), { Fe: 1, charge: 3 })
  assert.deepEqual(C.parseFormula('MnO4^-'), { Mn: 1, O: 4, charge: -1 })
  assert.deepEqual(C.parseFormula('e^-'), { charge: -1 })
  assert.deepEqual(C.parseFormula('e'), { charge: -1 })
  assert.deepEqual(C.parseFormula('H₂O'), { H: 2, O: 1 })
  for (const name of ['H2O', 'KMnO4', 'C6H12O6', 'SO4^2-', 'Na^+', 'Cl2']) assert.deepEqual(C.parseFormula(name), countPlain(name))
})

test('unreadable input gets a plain message, never a crash', () => {
  for (const bad of ['', 'H2 + O2', 'H2 -> -> O2', 'h2o -> H2', 'Ca(OH2 -> Ca', 'H2 + -> H2O', 'H2 + H2 -> H4', 'Fe^3+x -> Fe', 'Ca)2 -> Ca', '2 -> H2']) {
    assert.throws(() => C.analyse(bad), e => e.friendly === true, bad)
  }
})

test('typed coefficients and spacing are ignored, and charges survive a missing space', () => {
  assert.deepEqual(coeffs('2 H2 + O2 -> 2 H2O'), [2, 1, 2])
  assert.deepEqual(coeffs('H2+O2=H2O'), [2, 1, 2])
  assert.deepEqual(coeffs('Fe^3++e^-→Fe^2+'), [1, 1, 1])
})

test('textbook equations with a single answer', () => {
  assert.deepEqual(coeffs('C3H8 + O2 -> CO2 + H2O'), [1, 5, 3, 4])
  assert.deepEqual(coeffs('Al + Fe2O3 -> Al2O3 + Fe'), [2, 1, 1, 2])
  assert.deepEqual(coeffs('Ca(OH)2 + H3PO4 -> Ca3(PO4)2 + H2O'), [3, 2, 1, 6])
  assert.deepEqual(coeffs('C6H12O6 -> C2H5OH + CO2'), [1, 2, 2])
  assert.deepEqual(coeffs('K4[Fe(CN)6] + H2SO4 + H2O -> K2SO4 + FeSO4 + (NH4)2SO4 + CO'), [1, 6, 6, 2, 1, 3, 6])
  assert.deepEqual(coeffs('CuSO4·5H2O -> CuSO4 + H2O'), [1, 1, 5])
})

test('charge is balanced as well as atoms', () => {
  assert.deepEqual(coeffs('Fe^2+ + MnO4^- + H^+ -> Fe^3+ + Mn^2+ + H2O'), [5, 1, 8, 5, 1, 4])
  assert.deepEqual(coeffs('Cr2O7^2- + H^+ + e^- -> Cr^3+ + H2O'), [1, 14, 6, 2, 7])
  // Atoms alone cannot settle this one: without the charge row it has a spare degree of freedom.
  const a = C.analyse('Fe^2+ + MnO4^- + H^+ -> Fe^3+ + Mn^2+ + H2O')
  const noCharge = C.nullspace(a.M.filter((r, i) => a.eq.elements[i] !== 'charge'), 6)
  assert.equal(noCharge.basis.length, 2)
})

test('permanganate and peroxide: two elementary reactions and infinitely many answers', () => {
  const text = 'KMnO4 + H2O2 + H2SO4 -> MnSO4 + K2SO4 + O2 + H2O'
  const a = C.analyse(text)
  assert.equal(a.kind, 'many')
  assert.equal(a.freedom, 2)
  assert.deepEqual(a.rays.map(nums).sort(), [[0, 2, 0, 0, 0, 1, 2], [4, 0, 6, 4, 2, 5, 6]])
  const byName = r => nums(r)[1] ? 'peroxide' : 'permanganate'
  const w = a.rays.map(r => (byName(r) === 'peroxide' ? 5 : 1))
  assert.deepEqual(nums(C.mix(a.rays, w)), [2, 5, 3, 2, 1, 5, 8])           // the textbook line
  assert.deepEqual(nums(C.mix(a.rays, a.rays.map(r => (byName(r) === 'peroxide' ? 1 : 1)))), [2, 1, 3, 2, 1, 3, 4])
  for (const x of [[2, 5, 3, 2, 1, 5, 8], [2, 1, 3, 2, 1, 3, 4], [2, 3, 3, 2, 1, 4, 6], [4, 2, 6, 4, 2, 6, 8], [2, 7, 3, 2, 1, 6, 10]]) assert.ok(C.balanced(a.eq, x), x.join(' '))
  assert.ok(!C.balanced(a.eq, [2, 5, 3, 2, 1, 5, 7]))
})

test('one chemical fact picks the textbook answer', () => {
  const text = 'KMnO4 + H2O2 + H2SO4 -> MnSO4 + K2SO4 + O2 + H2O'
  // Every O2 molecule comes from one H2O2 molecule.
  const a = C.analyse(text, [{ a: 1, b: 5, p: 1, q: 1 }])
  assert.equal(a.kind, 'one')
  assert.deepEqual(nums(a.rays[0]), [2, 5, 3, 2, 1, 5, 8])
  // The same answer from the electron count: two permanganates for five peroxides.
  const b = C.analyse(text, [{ a: 0, b: 1, p: 2, q: 5 }])
  assert.deepEqual(nums(b.rays[0]), [2, 5, 3, 2, 1, 5, 8])
  // A fact that contradicts the atoms leaves no answer.
  assert.equal(C.analyse(text, [{ a: 1, b: 5, p: 3, q: 1 }]).kind, 'none')
})

test('every balancing found by plain counting is a mix of the elementary reactions', () => {
  const cases = [
    [['CO', 'CO2', 'H2'], ['CH4', 'H2O'], 20],
    [['KClO3', 'HCl'], ['KCl', 'ClO2', 'Cl2', 'H2O'], 12],
    [['H2O2', 'O3'], ['H2O', 'O2'], 12],
  ]
  for (const [left, right, hi] of cases) {
    const a = C.analyse(left.join(' + ') + ' -> ' + right.join(' + '))
    assert.equal(a.kind, 'many')
    assert.equal(a.rays.length, 2)
    // Each elementary reaction here has a substance the other lacks, so the weights can be read off.
    const own = a.rays.map((r, k) => r.findIndex((v, i) => v > 0n && a.rays[1 - k][i] === 0n))
    assert.ok(own.every(i => i >= 0))
    const found = brute(left, right, 1, hi)
    assert.ok(found.length >= 5, 'several balancings exist')
    for (const x of found) {
      assert.ok(C.balanced(a.eq, x))
      // x * r0[own0] * r1[own1] = x[own0] * r1[own1] * r0 + x[own1] * r0[own0] * r1
      const d0 = a.rays[0][own[0]], d1 = a.rays[1][own[1]]
      x.forEach((v, i) => assert.equal(BigInt(v) * d0 * d1, BigInt(x[own[0]]) * d1 * a.rays[0][i] + BigInt(x[own[1]]) * d0 * a.rays[1][i]))
    }
  }
})

test('plain counting agrees on which equations have exactly one answer', () => {
  const cases = [
    [['H2', 'O2'], ['H2O']], [['N2', 'H2'], ['NH3']], [['C3H8', 'O2'], ['CO2', 'H2O']],
    [['Fe', 'O2'], ['Fe2O3']], [['Na', 'H2O'], ['NaOH', 'H2']], [['Fe^2+', 'MnO4^-', 'H^+'], ['Fe^3+', 'Mn^2+', 'H2O']],
  ]
  for (const [left, right] of cases) {
    const x = coeffs(left.join(' + ') + ' -> ' + right.join(' + '))
    const found = brute(left, right, 1, 8)
    assert.ok(found.length >= 1)
    for (const y of found) { const k = y[0] / x[0]; assert.deepEqual(y, x.map(v => v * k)) }
    assert.deepEqual(found[0], x)
  }
})

test('equations that cannot be balanced say why', () => {
  const a = C.analyse('H2 + O2 -> H2O + CO2')
  assert.equal(a.kind, 'idle')
  assert.deepEqual(a.used, [true, true, true, false])
  const b = C.analyse('H2 + H2O -> O2')
  assert.equal(b.kind, 'none')
  assert.deepEqual(b.wrongSide.map(i => b.eq.species[i].name), ['H2'])   // 2 H2O → 2 H2 + O2
  assert.deepEqual(nums(b.ifMoved), [2, 2, 1])
  const c = C.analyse('NaCl -> Na + Cl2 + K')
  assert.equal(c.kind, 'idle')
  const d = C.analyse('H2O -> H2O2')
  assert.equal(d.kind, 'none')
  assert.equal(d.freedom, 0)
  const e = C.analyse('Au -> Pb')
  assert.deepEqual(e.oneSided, ['Au', 'Pb'])
  assert.equal(brute(['H2', 'H2O'], ['O2'], 1, 6).length, 0)
})

test('random systems: the elementary reactions are exactly the smallest balanced sets', () => {
  let seed = 20270101
  const rnd = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % k }
  let withRays = 0
  for (let t = 0; t < 400; t++) {
    const rows = 2 + rnd(2), n = 4 + rnd(2)
    const M = Array.from({ length: rows }, () => Array.from({ length: n }, () => BigInt(rnd(5) - 2)))
    const { rank } = C.nullspace(M, n)
    const rays = C.elementary(M, n, rank)
    const zero = x => M.every(r => r.reduce((s, v, i) => s + v * BigInt(x[i]), 0n) === 0n)
    for (const r of rays) { assert.ok(zero(r)); assert.ok(r.every(v => v >= 0n)); assert.ok(r.some(v => v > 0n)) }
    // All non-negative solutions with entries 0 to 4, by plain search.
    const sols = []
    const x = []
    const go = i => { if (i === n) { if (x.some(v => v) && zero(x)) sols.push(x.slice()); return } for (let v = 0; v <= 4; v++) { x[i] = v; go(i + 1) } }
    go(0)
    const supp = v => v.map((a, i) => (a > 0 ? i : -1)).filter(i => i >= 0).join(',')
    const raySupp = new Set(rays.map(supp))
    assert.equal(raySupp.size, rays.length)
    const within = (a, b) => a.split(',').every(i => b.split(',').includes(i))
    for (const s of sols) {
      assert.ok([...raySupp].some(rs => within(rs, supp(s))), 'a solution contains an elementary reaction')
    }
    // A solution whose support contains no smaller solution's support must be an elementary reaction.
    const supports = [...new Set(sols.map(supp))]
    // (Only when every elementary reaction is small enough for the plain search to have seen it.)
    if (rays.every(r => r.every(v => v <= 4n))) for (const s of supports) if (!supports.some(o => o !== s && within(o, s))) assert.ok(raySupp.has(s))
    if (rays.length) withRays++
    if (!rays.length) assert.equal(sols.length, 0)
  }
  assert.ok(withRays > 40)
})

test('the printed equation matches the coefficients', () => {
  const a = C.analyse('H2 + O2 -> H2O')
  assert.equal(C.show(a.eq, a.rays[0]), '2 H2 + O2 → 2 H2O')
  assert.equal(C.show(a.eq, a.rays[0], true), '2\u2009H<sub>2</sub> + O<sub>2</sub> → 2\u2009H<sub>2</sub>O')
  const b = C.analyse('Fe^3+ + e^- -> Fe^2+')
  assert.equal(C.show(b.eq, b.rays[0], true), 'Fe<sup>3+</sup> + e<sup>-</sup> → Fe<sup>2+</sup>')
})
