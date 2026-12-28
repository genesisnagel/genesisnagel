const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const page = fs.readFileSync(process.argv[2] || path.join(__dirname,'index.html'),'utf8')
const readme = fs.readFileSync(path.join(__dirname,'README.md'),'utf8')

// The testament map: seventeen paragraphs, each opening and closing.
const element = (textContent='',dataset={}) => ({textContent, dataset, style:{}, setAttribute(k,v){this[k]=String(v)}, addEventListener(e,f){assert.equal(e,'click'); this.click=f}})
const items = [...page.matchAll(/<li data-w="(\d+)" data-s="(\d+)">(.*?)<\/li>/g)].map(([,w,s,text])=>{
  const parts = {button:element(), div:element(text.split('<div')[1]), '.j':text.includes('class=j')?element():null, '.n':element(w)}
  return {dataset:{w,s}, text, parts, querySelector:k=>parts[k]}
})
const modes = [...page.matchAll(/data-mode="(\w+)"/g)].map(m=>element('',{mode:m[1]}))
const output = element()
require('node:vm').runInNewContext(page.split('<script>')[1].split('</script>')[0], {document:{
  querySelectorAll:s=>s==='li'?items:modes, querySelector:()=>output
}})
assert.equal(items.length,17)
for(const {parts} of items){
  assert.equal(parts.div.hidden,true)
  parts.button.click()
  assert.equal(parts.div.hidden,false)
  assert.equal(parts.button['aria-expanded'],'true')
  parts.button.click()
  assert.equal(parts.div.hidden,true)
}

// The counts match the paper, and every accusation is answered and sourced.
const sum = (list,key)=>list.reduce((n,i)=>n+Number(i.dataset[key]),0)
const testament = items, naming = testament.filter(i=>i.dataset.s!=='0')
assert.equal(sum(testament,'w'),1349)
assert.equal(sum(naming,'w'),493)
assert.equal(sum(naming,'s'),203)
assert.deepEqual(naming.map(i=>testament.indexOf(i)),[2,3,4,5,16])
for(const i of testament) for(const part of [' ◆<','WHY IT IS FALSE','href="#n']) assert.equal(i.text.includes(part),naming.includes(i))
assert.ok(page.includes('<output aria-live="polite">'+output.textContent+'</output>'))
for(const [n,figure] of [[1,'203 of 1,349 words, 15 percent'],[0,'493 of 1,349 words, 37 percent']]){
  modes[n].click()
  assert.ok(output.textContent.includes(figure))
  assert.deepEqual(modes.map(m=>m['aria-pressed']),modes.map((m,i)=>String(i===n)))
}

// Every cited note exists, and every note is cited.
const main = page.split('<main>')[1]
const cited = new Set([...main.matchAll(/href="#n(\d+)"/g)].map(m=>m[1]))
const notes = [...page.matchAll(/id="n(\d+)"/g)].map(m=>m[1])
assert.deepEqual([...cited].sort(),[...notes].sort())

// The page and the README carry the same paper.
const plain = s=>s.replace(/&amp;/g,'&').replace(/[^\p{L}\p{N}]/gu,'')
const fromPage = plain(main.replace(/<[^>]+>/g,''))
const fromReadme = plain('The Last Word'+readme.split('\n---\n')[1].replace(/\]\(https?:[^)]+\)/g,']').replace(/https?:\/\//g,''))
assert.equal(fromPage,fromReadme)

// The comparison of accusations: a header and seven groups, two cells each.
const [,heading,rows] = main.match(/<table><thead>(.*?)<\/thead><tbody>(.*?)<\/tbody><\/table>/s)
assert.equal(heading.split('<th>').length-1,2)
assert.deepEqual(rows.trim().split('\n').map(r=>r.split('<td>').length-1),Array(7).fill(2))
assert.match(rows.trim().split('\n')[6],/<td>Jews<\/td>/)
console.log('17 passages and '+notes.length+' notes passed; table complete; page matches README')
