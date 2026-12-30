const fs=require("node:fs"),assert=require("node:assert/strict"),vm=require("node:vm");
const base=process.argv[2]||__dirname, page=fs.readFileSync(base+"/index.html","utf8"),els={};
function create(tag){return {tag,children:[],style:{},classList:{toggle(){}},setAttribute(k,v){this[k]=v},append(t){this.children.push(t)},replaceChildren(){this.children=[]}}}
for(const [code,id] of page.matchAll(/<[^>]+\bid="(.*?)"[^>]*>/g)){
 assert(!els[id]);els[id]=create(id);els[id].checked=code.includes("checked")
}
const ctx=vm.createContext({document:{createElement:create,getElementById:id=>els[id]}});
for(const [,f] of page.matchAll(/<script src="([a-z]+\.js)"/g))vm.runInContext(fs.readFileSync(base+"/"+f,"utf8"),ctx)
assert.equal(els.verse.children.length,15);
assert.equal(els.total.textContent,641);assert.equal(els.equal.textContent,"תאמר");
for(const [i,val] of [790,646,451,447,641,906,641,790,145,1055,461,1006,641,529,601].entries()){
 els.verse.children[i].onclick();assert.equal(els.total.textContent,val);assert.equal(els.equal.textContent,val===641?'תאמר':'—');
}
const change=(k,v)=>{els[k].checked=v;els[k].onchange()};
const count=n=>assert.equal(els.count.textContent,n+" of 484 passages");
count(6);assert.equal(els.rows.children[0].className,"sinai");
change("final",false);count(7);change("length",true);count(1);change("usual",false);count(7);change("length",false);count(484);
let size=els.rows.children.length;
while(!els.next.disabled){els.next.onclick();size+=els.rows.children.length;if(size>484)throw Error("pagination")}
assert.equal(size,484);els.prev.onclick();assert.equal(els.page.textContent,"60 / 61");
change("final",true);count(6);
for(const [i,[n,positions,p]] of [[161,[1,2,7],1/19504],[59,[1,2,7],35/32509],[157,[1,5],5/6123],[56,[1,5],1/154],[159,[5],5/159],[57,[5],5/57],[156,[4],1/39],[55,[4],4/55]].entries()){
 ["exodus","cluster","omit"].forEach((k,j)=>change(k,!!(i&(1<<j))));
 assert.equal(els.strip.children.length,n);
 assert.deepEqual(els.strip.children.flatMap((x,j)=>x.className==="chosen"?[j+1]:[]),positions);
 assert(els.odds.textContent.includes(p.toPrecision(4)));
}
console.log("Passed all words, destination counts, pagination and 8 concentration controls.")
