// Balanced Twice · exact arithmetic for balancing chemical equations.
// Everything is done in whole numbers (BigInt), so no answer depends on rounding.
(function (root) {
  'use strict'

  const abs = a => (a < 0n ? -a : a)
  const gcd = (a, b) => { a = abs(a); b = abs(b); while (b) { [a, b] = [b, a % b] } return a }

  // ---- Reading a formula -------------------------------------------------

  function fail(message) { const e = new Error(message); e.friendly = true; throw e }

  // Counts the atoms in one formula. The charge is kept under the key "charge".
  function parseFormula(text) {
    let s = text.replace(/\s+/g, '').replace(/[₀-₉]/g, c => String(c.charCodeAt(0) - 0x2080))
      .replace(/[⁺]/g, '+').replace(/[⁻−–]/g, '-').replace(/\(aq\)|\(s\)|\(l\)|\(g\)/g, '')
    if (!s) fail('There is an empty place where a formula should be.')
    let charge = 0
    const m = s.match(/\^(\d*)([+-])$/)
    if (m) { charge = (m[1] ? Number(m[1]) : 1) * (m[2] === '+' ? 1 : -1); s = s.slice(0, m.index) }
    else if (s.includes('^')) fail('Write a charge at the end, like Fe^3+ or SO4^2-. I could not read “' + text + '”.')
    const atoms = {}
    const add = (el, n) => { atoms[el] = (atoms[el] || 0) + n }
    if (s === 'e') { if (!m) charge = -1 }
    else for (const part of s.split(/[·.*]/)) {
      const lead = part.match(/^\d+/)
      const times = lead ? Number(lead[0]) : 1
      const body = lead ? part.slice(lead[0].length) : part
      if (!body) fail('I could not read “' + text + '”.')
      let i = 0
      const number = () => { const d = body.slice(i).match(/^\d+/); if (!d) return 1; i += d[0].length; return Number(d[0]) }
      const group = close => {
        const here = {}
        while (i < body.length) {
          const c = body[i]
          if (c === '(' || c === '[') {
            i++
            const inner = group(c === '(' ? ')' : ']')
            const n = number()
            for (const el in inner) here[el] = (here[el] || 0) + inner[el] * n
          } else if (c === ')' || c === ']') {
            if (c !== close) fail('The brackets in “' + text + '” do not match.')
            i++
            return here
          } else {
            const el = body.slice(i).match(/^[A-Z][a-z]?/)
            if (!el) fail('I could not read “' + text + '”. Element symbols start with a capital letter, as in NaCl.')
            i += el[0].length
            here[el[0]] = (here[el[0]] || 0) + number()
          }
        }
        if (close) fail('A bracket in “' + text + '” is never closed.')
        return here
      }
      const counted = group('')
      for (const el in counted) add(el, counted[el] * times)
    }
    for (const el in atoms) if (!(atoms[el] > 0) || atoms[el] > 1e6) fail('The numbers in “' + text + '” are out of range.')
    if (charge) atoms.charge = charge
    return atoms
  }

  // Splits an equation into its two sides. Coefficients already typed are ignored.
  function parseEquation(text) {
    const sides = String(text).split(/-+>|→|⟶|⇌|=+>?/)
    if (sides.length !== 2) fail('Write one arrow between the two sides, like H2 + O2 -> H2O.')
    const species = []
    sides.forEach((side, k) => {
      for (const raw of side.split(/(?<!\^\d*)\+/)) {
        const name = raw.trim().replace(/^\d+\s*(?=[A-Za-z(\[])/, '')
        if (!name) fail('There is a plus sign with nothing beside it.')
        const atoms = parseFormula(name)
        if (species.some(sp => sp.name === name)) fail('“' + name + '” appears twice. Write each substance once.')
        species.push({ name, atoms, side: k === 0 ? 'left' : 'right' })
      }
    })
    const elements = []
    for (const sp of species) for (const el in sp.atoms) if (!elements.includes(el)) elements.push(el)
    return { species, elements }
  }

  // One row for each element (and one for charge), one column for each substance.
  // Substances on the right count as negative, so a balanced equation sums to zero.
  function matrix(eq) {
    return eq.elements.map(el => eq.species.map(sp => BigInt((sp.atoms[el] || 0) * (sp.side === 'left' ? 1 : -1))))
  }

  // ---- Exact linear algebra ---------------------------------------------

  // Whole-number basis of all x with M x = 0, by elimination without fractions.
  function nullspace(M, n) {
    const A = M.map(r => r.slice())
    const pivots = []
    let row = 0
    for (let col = 0; col < n && row < A.length; col++) {
      let p = row
      while (p < A.length && A[p][col] === 0n) p++
      if (p === A.length) continue
      [A[row], A[p]] = [A[p], A[row]]
      for (let r = 0; r < A.length; r++) {
        if (r === row || A[r][col] === 0n) continue
        const a = A[row][col], b = A[r][col]
        let g = 0n
        for (let c = 0; c < n; c++) { A[r][c] = A[r][c] * a - A[row][c] * b; g = gcd(g, A[r][c]) }
        if (g > 1n) for (let c = 0; c < n; c++) A[r][c] /= g
      }
      pivots.push(col)
      row++
    }
    const basis = []
    for (let free = 0; free < n; free++) {
      if (pivots.includes(free)) continue
      // x_free = L, and each pivot variable follows from its own row.
      let L = 1n
      pivots.forEach((pc, r) => { const d = A[r][pc]; L = L * d / gcd(L, d) })
      const x = Array(n).fill(0n)
      x[free] = L
      pivots.forEach((pc, r) => { x[pc] = -A[r][free] * L / A[r][pc] })
      basis.push(primitive(x))
    }
    return { rank: pivots.length, basis }
  }

  function primitive(x) {
    let g = 0n
    for (const v of x) g = gcd(g, v)
    if (g === 0n) return x
    const first = x.find(v => v !== 0n)
    const sign = first < 0n ? -1n : 1n
    return x.map(v => v / g * sign)
  }

  // The elementary reactions: balanced equations that use as few substances as
  // possible, with nothing on the wrong side. Every balanced equation is a mix of these.
  // Found by trying every small set of substances, so nothing is assumed.
  function elementary(M, n, rank) {
    const rays = []
    const pick = []
    const visit = start => {
      if (pick.length >= 1) {
        const sub = M.map(r => pick.map(c => r[c]))
        const ns = nullspace(sub, pick.length)
        if (ns.basis.length === 1) {
          const v = ns.basis[0]
          if (v.every(a => a > 0n)) {
            const x = Array(n).fill(0n)
            pick.forEach((c, i) => { x[c] = v[i] })
            rays.push(x)
          }
        }
      }
      if (pick.length === rank + 1) return
      for (let c = start; c < n; c++) { pick.push(c); visit(c + 1); pick.pop() }
    }
    visit(0)
    return rays
  }

  // ---- The whole analysis ------------------------------------------------

  const LIMIT = 14

  // facts: [{a, b, p, q}] meaning "substance a and substance b react in the ratio p : q".
  function analyse(text, facts) {
    const eq = parseEquation(text)
    const n = eq.species.length
    if (n > LIMIT) fail('This page handles up to ' + LIMIT + ' substances.')
    const M = matrix(eq)
    const atomRows = M.length
    for (const f of facts || []) {
      const row = Array(n).fill(0n)
      row[f.a] = BigInt(f.q); row[f.b] = -BigInt(f.p)
      M.push(row)
    }
    const ns = nullspace(M, n)
    const rays = elementary(M, n, ns.rank)
    const used = Array(n).fill(false)
    for (const r of rays) r.forEach((v, i) => { if (v > 0n) used[i] = true })
    const out = { eq, M, atomRows, rank: ns.rank, freedom: n - ns.rank, basis: ns.basis, rays, used }
    if (!rays.length) {
      out.kind = 'none'
      out.oneSided = eq.elements.filter(el => el !== 'charge' &&
        new Set(eq.species.filter(sp => sp.atoms[el]).map(sp => sp.side)).size === 1)
      // With one degree of freedom, the signs say which substances are on the wrong side.
      if (ns.basis.length === 1 && ns.basis[0].every(v => v !== 0n)) {
        const v = ns.basis[0]
        const pos = v.filter(a => a > 0n).length
        const minority = pos * 2 <= n ? 1n : -1n
        out.wrongSide = eq.species.map((sp, i) => i).filter(i => (v[i] > 0n ? 1n : -1n) === minority)
        out.ifMoved = v.map(abs)
      }
    } else if (used.includes(false)) {
      out.kind = 'idle'          // some substance can never take part
    } else if (rays.length === 1) {
      out.kind = 'one'
    } else {
      out.kind = 'many'
    }
    return out
  }

  // Adds up elementary reactions with whole-number weights and removes any common factor.
  function mix(rays, weights) {
    const n = rays[0].length
    const x = Array(n).fill(0n)
    rays.forEach((r, k) => r.forEach((v, i) => { x[i] += v * BigInt(weights[k] || 0) }))
    let g = 0n
    for (const v of x) g = gcd(g, v)
    return g > 1n ? x.map(v => v / g) : x
  }

  // Checks a set of coefficients directly against the atom counts.
  function balanced(eq, x) {
    return eq.elements.every(el => {
      let sum = 0n
      eq.species.forEach((sp, i) => { sum += BigInt(sp.atoms[el] || 0) * (sp.side === 'left' ? 1n : -1n) * BigInt(x[i]) })
      return sum === 0n
    })
  }

  function show(eq, x, html) {
    const pretty = name => !html ? name : name
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/\^(\d*[+-])$/, '<sup>$1</sup>')
      .replace(/([A-Za-z)\]])(\d+)/g, '$1<sub>$2</sub>')
    const side = which => eq.species.map((sp, i) => [sp, x[i]]).filter(([sp, c]) => sp.side === which && c !== 0n && c !== 0)
      .map(([sp, c]) => (String(c) === '1' ? '' : String(c) + (html ? '\u2009' : ' ')) + pretty(sp.name)).join(' + ')
    return (side('left') || 'nothing') + ' → ' + (side('right') || 'nothing')
  }

  const api = { parseFormula, parseEquation, matrix, nullspace, elementary, analyse, mix, balanced, show, primitive }
  if (typeof module !== 'undefined' && module.exports) module.exports = api
  else root.Chem = api
})(typeof globalThis !== 'undefined' ? globalThis : this)
