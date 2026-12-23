'use strict'
const el = id => document.getElementById(id)
const letter = i => 'ABCDEFGH'[i]
const verdict = x => ['Quiet','Signal'][x]
const show = x => x === Infinity ? '∞' : x
const examples = [
  ['0 00000000','0 11000000','1 00111000','1 11000111'],
  ['0 000','1 110'], ['0 000','1 111']
]
let bits, labels, plan, historyLog
function load(rows) {
  const parsed = rows.map(row => /^([01])\s+([01]{2,8})$/.exec(row.trim()))
  if (parsed.some(p => !p)) throw new Error('Expected a verdict and a binary row, e.g. 0 001.')
  const nextBits = parsed.map(p => p[2])
  const nextLabels = parsed.map(p => +p[1])
  plan = solve(nextBits,nextLabels,+el('limit').value)
  bits = nextBits
  labels = nextLabels
  el('data').value = rows.join('\n')
  el('error').textContent = ''
  const fixed = plan.fixed
  el('stats').innerHTML = [
    ['Adaptive',show(plan.depth)],['Fixed',fixed ? fixed.length : '∞'],
    ['Fixed set',fixed ? fixed.map(letter).join(' ') || 'None' : 'Impossible'],
    ['Readings saved',fixed ? fixed.length - plan.depth : '—']
  ].map(([label,value]) => '<div><small>'+label+'</small><b>'+value+'</b></div>').join('')
  reset()
}
function reset() { historyLog = []; render() }
function ask(move,reply) {
  const [a,b] = move.branches
  if (reply === undefined) reply = !a || (b && b.depth > a.depth) ? 1 : 0
  historyLog.push({i:move.i,reply,node:move.branches[reply]})
  render()
}
function button(parent,label,fn) {
  const b = document.createElement('button')
  b.textContent = label
  b.onclick = fn
  parent.append(b)
  return b
}
function render() {
  const node = historyLog.length ? historyLog[historyLog.length-1].node : plan.root
  const replies = new Map(historyLog.map(h => [h.i,h.reply]))
  const done = node.verdict !== null
  el('title').textContent = done ? 'Verdict · '+verdict(node.verdict) :
    node.moves.length ? 'Choose an instrument' : 'No verdict possible'
  el('status').textContent = done ? 'Certain after '+historyLog.length+' readings.' :
    node.depth === Infinity ? 'No guaranteed verdict from here.' : node.depth+' more at most with optimal play.'
  el('log').textContent = historyLog.map(h => letter(h.i)+'='+h.reply).join('  ') || 'No readings yet'
  el('undo').disabled = !historyLog.length
  const best = node.moves.find(m => m.cost === node.depth)
  el('auto').disabled = !best || node.depth === Infinity
  el('auto').onclick = () => ask(best)
  el('instruments').replaceChildren()
  el('routes').textContent = node.moves.length ? '' : 'End of this path.'
  for (const m of node.moves) {
    const b = button(el('instruments'),letter(m.i),() => ask(m))
    if (m.cost === node.depth && isFinite(m.cost)) b.className = 'best'
    const cost = document.createElement('span')
    cost.textContent = 'cost '+show(m.cost)
    b.append(cost)
    const line = document.createElement('div')
    line.textContent = letter(m.i)+' '
    m.branches.forEach((child,r) => {
      button(line,r+' → '+(child ? show(child.depth) : '—'),() => ask(m,r)).disabled = !child
    })
    el('routes').append(line)
  }
  const cols = Array.from(bits[0],(_,i) => i)
  const heads = cols.map(i => '<th>'+letter(i)+'</th>').join('')
  const rows = bits.map((s,i) => {
    const live = node.live.some(w => w.i === i)
    const cells = cols.map(j => {
      const type = !replies.has(j) ? '' : +s[j] === replies.get(j) ? 'hit' : 'miss'
      return '<td class="'+type+'">'+s[j]+'</td>'
    }).join('')
    return '<tr class="'+(live ? '' : 'out')+'"><td>'+(i+1)+' '+verdict(labels[i])+'</td>'+cells+'</tr>'
  })
  el('worlds').innerHTML = '<table><tr><th>World</th>'+heads+'</tr>'+rows.join('')+'</table>'
  let note = node.live.length+' of '+bits.length+' worlds still fit.'
  if (el('preset').selectedIndex === 0 && +el('limit').value === 1 && replies.has(0) && replies.has(1)) {
    note += replies.get(0) !== replies.get(1)
      ? ' A and B disagree. The lie is spent. One reading per bank suffices, even without knowing the active bank.'
      : ' A and B agree. The active bank is '+(replies.get(0) ? 'F G H' : 'C D E')+'. Its majority gives the verdict.'
  }
  if (plan.witness) {
    const {a,b,report} = plan.witness
    const lie = k => cols.filter(i => bits[k][i] !== report[i]).map(letter).join('') || 'none'
    note += ' From the start, '+report+' fits both world '+(a+1)+' (lie: '+lie(a)+') and world '+(b+1)+' (lie: '+lie(b)+').'
  }
  el('note').textContent = note
}
el('undo').onclick = () => {historyLog.pop(); render()}
el('reset').onclick = reset
el('preset').onchange = () => load(examples[el('preset').selectedIndex])
el('limit').onchange = () => {
  const draft = el('data').value
  load(bits.map((s,i) => labels[i]+' '+s))
  el('data').value = draft
}
el('apply').onclick = () => {
  try {
    load(el('data').value.trim().split('\n'))
    el('preset').selectedIndex = 3
    el('editor').open = false
  } catch (e) { el('error').textContent = e.message }
}
el('preset').selectedIndex = 0
el('limit').value = '1'
load(examples[0])
