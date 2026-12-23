// Run with node --test projects/examples.test.cjs from the repository root.
// Each offline page contains its own model so it works as one saved file.
const {test} = require('node:test')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')

function read(file) { return fs.readFileSync(path.join(__dirname,file),'utf8') }
function model(name, names) {
  const page = read(name+'/index.html')
  for (const [,script] of page.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)) {
    new vm.Script(script, {filename:name})
  }
  const code = page.match(/<script id="model">([\s\S]*?)<\/script>/)[1]
  return vm.runInNewContext(code+'\n;({'+names+'})')
}
const plain = value => JSON.parse(JSON.stringify(value))

test('Brief distinguishes repeats, spaces, case, punctuation and empty input', () => {
  const {countWords,buildBrief} = model('project-brief','countWords,buildBrief')
  for (const [sample,total,distinct] of [
    ['one two two',3,2],[' ',0,0],['red Red  red\tred!',4,3],['well-lit well-lit',2,1]
  ]) {
    for (const once of [true,false]) {
      const result = countWords(sample,once)
      assert.equal(result.count,once ? distinct : total)
      assert.equal(result.keep.filter(Boolean).length,result.count)
      assert.ok(buildBrief(sample,once).includes('Expect '+result.count+' word'))
    }
  }
  assert.ok(buildBrief('<sample>',true).includes('    <sample>'))
})

test('All six meeting plans match the half-hour blocks in demo.json', () => {
  const {evaluateDay,bestPlans,clock,starts} = model('quiet-window','evaluateDay,bestPlans,clock,starts')
  const demo = JSON.parse(read('quiet-window/demo.json'))
  assert.deepEqual(plain(starts.map(xs => xs.map(clock))),demo.events.map(e => e.starts))
  assert.deepEqual(demo.day,[clock(0),clock(16)])
  assert.ok(demo.events.every(e => e.minutes===30))
  for (const p of starts[0]) for (const d of starts[1]) {
    const day = evaluateDay(p,d)
    const calendar = Array.from({length:16},(_,i) => day.times.includes(i) ? 'X' : '_').join('')
    const longest = calendar.split('X').sort((a,b)=>b.length-a.length)[0]
    assert.equal(day.length,longest.length)
    assert.equal(day.first,calendar.indexOf(longest))
  }
  assert.deepEqual(plain(bestPlans().map(d=>[d.moves,d.length*30,clock(d.first)])),
    [[0,150,'12:30'],[1,240,'11:00'],[2,330,'09:30']])
})

test('Bridge selection is minimal on all 512 three-feature patterns', () => {
  const {original,smallest,covered} = model('failure-atlas','original,smallest,covered')
  assert.deepEqual(plain(smallest(original)),[1,2])
  assert.equal(covered(original,[0]).filter(xs=>xs.length).length,4)
  for (let bits=0;bits<512;bits++) {
    const masks = [0,1,2].map(i=>(bits >> (3*i))&7)
    const rows = masks.map(mask=>[1,2,4,0,0,0].map(bit=>Boolean(mask&bit)))
    const full = masks[0]|masks[1]|masks[2]
    const chosen = smallest(rows)
    const min = !full ? 0 : masks.includes(full) ? 1 :
      masks.some((a,i) => masks.some((b,j)=>i!==j && (a|b)===full)) ? 2 : 3
    assert.equal(chosen.length,min)
    assert.equal(chosen.reduce((all,i)=>all|masks[i],0),full)
  }
})

function* partitions(prefix=[0], highest=0) {
  if (prefix.length === 8) { yield prefix; return }
  for (let g=0;g<=highest+1;g++) yield* partitions([...prefix,g],Math.max(g,highest))
}
test('Classroom and historical groupings reproduce both reversals', () => {
  const {tally,school,historyScores:s} = model('family-audit','tally,school,historyScores')
  const classroom = tally(school.Alex,school.Sam,[0,0,2])
  assert.equal(classroom.margin,-0.5)
  assert.equal(classroom.baseline,1/3)
  assert.deepEqual(plain(s),JSON.parse(read('family-audit/contrasts.json')))
  const ex = tally(s.MostFrequent,s.CBoW,[0,1,2,3,3,5,6,7])
  assert.equal(ex.baseline,2.6)
  assert.equal(ex.margin,-0.575)
})

test('All 36 historical pairs across 4,140 groupings match the five published columns', () => {
  const {tally,historyScores:systems,typeGroups} = model('family-audit','tally,historyScores,typeGroups')
  const lines = read('family-audit/RESULTS.md').split('\n').filter(line=>line.startsWith('| ')).slice(1)
  const parts = [...partitions()]
  const sameType = parts.filter(g=>g.every((n,i)=>typeGroups[g.indexOf(n)]===typeGroups[i]))
  assert.equal(lines.length,36)
  assert.equal(parts.length,4140)
  assert.equal(sameType.length,30)
  for (const line of lines) {
    const [a,b,...cells] = line.slice(2,-2).split(' | ')
    const check = grouping => tally(systems[a],systems[b],grouping)
    const bounds = list => {
      const values = list.map(g=>check(g).margin)
      return [Math.min(...values), Math.max(...values)]
    }
    const observed = [check(parts[0]).baseline,...bounds(sameType),...bounds(parts)]
    // The study displays four decimals using Python's rounding rule.
    observed.forEach((v,i)=>assert.ok(Math.abs(v-Number(cells[i])) <= 0.000050001,a+' vs '+b))
  }
})
