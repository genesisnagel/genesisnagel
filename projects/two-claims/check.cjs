const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const page = fs.readFileSync(process.argv[2] || path.join(__dirname,'index.html'),'utf8')
const readme = fs.readFileSync(path.join(__dirname,'README.md'),'utf8')

// The seven observations: one shown at a time, each labelled, answered and sourced.
const buttons = [...page.matchAll(/<button[^>]*>([^<]+)</g)].map(m=>({textContent:m[1], setAttribute(k,v){this[k]=v}, addEventListener(e,f){assert.equal(e,'click'); this.click=f}}))
const entries = [...page.matchAll(/<li>(.*?)<\/li>/g)].map(m=>({text:m[1], hidden:false}))
const output = {}
require('node:vm').runInNewContext(page.split('<script>')[1].split('</script>')[0], {document:{
  querySelectorAll:s=>s==='button'?buttons:entries, querySelector:()=>output
}})
assert.equal(buttons.length,7)
assert.equal(entries.length,7)
assert.ok(entries.every(e=>e.hidden))
buttons.forEach((button,i)=>{
  button.click()
  button.click()
  assert.deepEqual(entries.filter(e=>!e.hidden),[entries[i]])
  assert.ok(entries[i].text.startsWith('<b>'+button.textContent+'</b>'))
  for(const part of ['NAZI CLAIM','WHY IT IS FALSE','href="#n']) assert.ok(entries[i].text.includes(part))
  assert.deepEqual(buttons.filter(b=>b['aria-pressed']==='true'),[button])
  assert.ok(output.textContent.startsWith((i+1)+' of 7 tried. Guilty: '+(i+1)+'. Not guilty: 0.'))
  assert.equal(output.textContent.includes('The verdict came first'), i===6)
})

// Every cited note exists, and every note is cited.
const main = page.split('<main>')[1]
const cited = new Set([...main.matchAll(/href="#n(\d+)"/g)].map(m=>m[1]))
const notes = [...page.matchAll(/id="n(\d+)"/g)].map(m=>m[1])
assert.deepEqual([...cited].sort(),[...notes].sort())

// The page and the README carry the same paper.
const plain = s=>s.replace(/&amp;/g,'&').replace(/[^\p{L}\p{N}]/gu,'')
const fromPage = plain(main.replace(/<[^>]+>/g,''))
const fromReadme = plain('Two Claims'+readme.split('\n---\n')[1].replace(/\]\(https?:[^)]+\)/g,']').replace(/https?:\/\//g,''))
assert.equal(fromPage,fromReadme)
console.log('7 observations and '+notes.length+' notes passed; page matches README')
