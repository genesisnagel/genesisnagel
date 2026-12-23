'use strict'

// Each position records the questions already asked and the answers seen.
// A world survives exactly when its row disagrees at most 'lies' times.
function solve(bits, labels, lies) {
  if (!Array.isArray(bits) || bits.length < 2 || bits.length > 10 ||
      !bits.every(s => typeof s === 'string' && /^[01]{2,8}$/.test(s) && s.length === bits[0].length) ||
      !Array.isArray(labels) || labels.length !== bits.length ||
      !labels.every(x => x === 0 || x === 1) || ![0,1].includes(lies))
    throw new Error('Use 2–10 worlds with equal widths of 2–8 bits, binary verdicts and 0 or 1 lie.')

  const cols = Array.from(bits[0], (_, i) => i)
  const masks = bits.map(s => cols.reduce((m,i) => m | (Number(s[i]) << i), 0))
  const all = (1 << cols.length) - 1
  const count = [0]
  for (let m = 1; m <= all; m++) count[m] = count[m >> 1] + (m & 1)
  const indices = m => cols.filter(i => m & (1 << i))
  const pairs = []
  for (let i = 0; i < bits.length; i++)
    for (let j = 0; j < i; j++)
      if (labels[i] !== labels[j]) pairs.push([j, i, masks[i] ^ masks[j]])

  // Opposite verdicts need disjoint balls of possible replies.
  let fixed = null
  for (let m = 0; m <= all; m++) {
    if (fixed && count[m] >= fixed.length) continue
    if (pairs.every(([, , diff]) => count[m & diff] > 2 * lies)) fixed = indices(m)
  }
  let witness = null
  if (!fixed) {
    const [a,b,diff] = pairs.find(([, , d]) => count[d] <= 2 * lies)
    const report = [...bits[a]]
    for (const i of indices(diff).slice(0,lies)) report[i] = bits[b][i]
    witness = {a,b,report:report.join('')}
  }

  const memo = new Map()
  function visit(asked, yes) {
    const key = (asked << 8) | yes
    if (memo.has(key)) return memo.get(key)
    const live = []
    masks.forEach((row,i) => {
      const errors = count[(row ^ yes) & asked]
      if (errors <= lies) live.push({i,errors})
    })
    if (!live.length) return null
    const first = labels[live[0].i]
    const done = live.every(w => labels[w.i] === first)
    const node = {live, verdict:done ? first : null, depth:done ? 0 : Infinity, moves:[]}
    memo.set(key,node)
    if (done) return node
    for (const i of indices(all ^ asked)) {
      const next = asked | (1 << i)
      const branches = [visit(next,yes), visit(next,yes | (1 << i))]
      const cost = 1 + Math.max(...branches.filter(Boolean).map(b => b.depth))
      node.moves.push({i,branches,cost})
      node.depth = Math.min(node.depth,cost)
    }
    return node
  }
  const root = visit(0,0)
  return {root, depth:root.depth, fixed, witness}
}
if (typeof module !== 'undefined') module.exports = {solve}
