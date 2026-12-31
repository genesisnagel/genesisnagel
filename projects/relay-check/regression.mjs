import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
const source=readFileSync(process.argv[2] || 'index.html','utf8')
const parse=source.slice(source.indexOf('async function info('),source.indexOf('const valid=n'))
const missing=source.match(/const missing=k=>[^\n]+/)[0]
for(const value of [undefined,null,{},'bad',[],false,0,{auth_required:true}]){
 const fetch=async()=>new Response(JSON.stringify({limitation:value}))
 const l=await Function('fetch',parse+';return info("wss://example.invalid")')(fetch)
 const expected=value==null?{}:typeof value==='object'&&!Array.isArray(value)?value:null
 assert.deepEqual(l,expected)
 assert.equal(Function('l',missing+';return missing("max_content_length")')(l),expected?'not published':'unknown')
}
console.log('8 cases passed')
