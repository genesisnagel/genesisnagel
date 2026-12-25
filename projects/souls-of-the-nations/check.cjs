const assert = require('node:assert/strict')
const page = require('node:fs').readFileSync(process.argv[2] || 'index.html','utf8')
const buttons = [...page.matchAll(/<button[^>]*>([^<]+)</g)].map(m=>({textContent:m[1], setAttribute(k,v){this[k]=v}, addEventListener(e,f){assert.equal(e,'click'); this.click=f}}))
const entries = [...page.matchAll(/<li data-voice="([^"]+)"/g)].map(m=>({dataset:{voice:m[1]}, hidden:false}))
const output = {}
require('node:vm').runInNewContext(page.split('<script>')[1].split('</script>')[0], {document:{
  querySelectorAll:s=>s==='button'?buttons:entries, querySelector:()=>output
}})
assert.equal(buttons.length,6)
for(const button of buttons){
  button.click()
  const voice=button.textContent, visible=entries.filter(e=>!e.hidden)
  assert.ok(visible.length)
  assert.equal(visible.length, voice==='Everyone' ? entries.length : entries.filter(e=>e.dataset.voice===voice).length)
  assert.ok(voice==='Everyone' || visible.every(e=>e.dataset.voice===voice))
  assert.deepEqual(buttons.filter(b=>b['aria-pressed']==='true'),[button])
  assert.equal(output.textContent, visible.length+' of '+entries.length+' entries')
}
const cited=new Set([...page.matchAll(/href="#n(\d+)"/g)].map(m=>m[1]))
const notes=new Set([...page.matchAll(/id="n(\d+)"/g)].map(m=>m[1]))
assert.deepEqual([...cited].sort(),[...notes].sort())
console.log(buttons.length+' voices, '+entries.length+' entries and '+notes.size+' notes passed')
