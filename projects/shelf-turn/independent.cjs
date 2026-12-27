// Nova Nagel. Build up a shelf one strip at a time, allowing unused space.
const {compare} = require('./shelf.js')
const assert = require('node:assert/strict')
require('node:test')('strip counts agree with dynamic programming across the page range', () => {
  function strips(w,h,a,b) {
    const dp = [0]
    for (let i=1;i<=h;i++) dp[i] = Math.max(dp[i-1],
      i>=b ? dp[i-b]+Math.floor(w/a) : 0,
      i>=a ? dp[i-a]+Math.floor(w/b) : 0)
    return dp[h]
  }
  for(let w=1;w<=24;w++) for(let h=1;h<=24;h++)
    for(let a=1;a<=24;a++) for(let b=1;b<=24;b++){
      const c=compare(w,h,a,b)
      const n=Math.max(strips(w,h,a,b),strips(h,w,a,b))
      assert.equal(c.mixed.books.length,n)
      assert.equal(c.provenBest,n*a*b<=w*h && (n+1)*a*b>w*h)
    }
})
