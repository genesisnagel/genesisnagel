const assert = require('node:assert/strict')
const source = require('node:fs').readFileSync(__dirname+'/index.html','utf8')
const groups = require('node:vm').runInNewContext(source.split('<script>')[1].split('const get')[0]+';groups')
assert.deepEqual([...groups(10,4)],[2,3,2,3])
for(let n=1;n<=300;n++) for(let k=1;k<=n;k++){
  const sizes=groups(n,k)
  assert.equal(sizes.length,k)
  let total=0
  sizes.forEach((size,i)=>{
    total+=size
    assert(size>=1 && Math.abs(size-n/k)<1)
    assert(total*k<=(i+1)*n && (total+1)*k>(i+1)*n)
  })
  assert.equal(total,n)
}
