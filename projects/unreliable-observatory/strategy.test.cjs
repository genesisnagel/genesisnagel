const {test} = require('node:test')
const assert = require('node:assert/strict')
const {solve} = require('./engine.js')

test('follow every optimal choice against each world and every possible lie', () => {
  const bits = ['00000000','11000000','00111000','11000111']
  const labels = [0,0,1,1]
  const {root,depth,fixed} = solve(bits,labels,1)
  assert.equal(depth,5)
  assert.deepEqual(fixed,[2,3,4,5,6,7])
  let longest = 0
  function walk(node,w,lie,used) {
    assert.ok(node.live.some(item => item.i === w))
    if (node.verdict !== null) {
      assert.equal(node.verdict,labels[w])
      longest = Math.max(longest,used.length)
      return
    }
    const best = node.moves.filter(m => m.cost === node.depth)
    assert.ok(best.length && used.length < 5)
    for (const {i,branches} of best) {
      assert.ok(!used.includes(i))
      const answer = Number(bits[w][i]) ^ Number(lie === i)
      walk(branches[answer],w,lie,[...used,i])
    }
  }
  for (let w=0; w<4; w++) for (let lie=-1; lie<8; lie++) walk(root,w,lie,[])
  assert.equal(longest,5)
})

test('a shared report, a repair and two opposite boundary cases', () => {
  assert.deepEqual(solve(['000','110'],[0,1],1).witness,{a:0,b:1,report:'100'})
  assert.equal(solve(['000','111'],[0,1],1).depth,3)
  assert.equal(solve(['01','01'],[0,1],0).depth,Infinity)
  assert.equal(solve(['01','01'],[1,1],1).depth,0)
})

test('reject invalid dimensions and nonbinary inputs', () => {
  for (const rows of [['10'],['10','111'],['1x','00'],['000000000','000000000']])
    assert.throws(() => solve(rows,[0,1],1))
  assert.throws(() => solve(['11','00'],[0,2],1))
  assert.throws(() => solve(['11','00'],[0,1],2))
})
