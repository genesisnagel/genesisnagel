"use strict";
const $=id=>document.getElementById(id);
const alphabet="אבגדהוזחטיכלמנסעפצקרשת", ends="ךםןףץ";
const values=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400];
const index=c=>alphabet.indexOf(ends.includes(c)?"כמנפצ"[ends.indexOf(c)]:c);
const gem=w=>Array.from(w,c=>values[index(c)]).reduce((a,b)=>a+b,0);
const mirror=w=>Array.from(w,c=>alphabet[21-index(c)]).join("");
const verse="ויאמר אלהים אל משה אהיה אשר אהיה ויאמר כה תאמר לבני ישראל אהיה שלחני אליכם".split(" ");
const words=verse.map(w=>{
  const b=document.createElement("button");
  b.textContent=w;b.onclick=()=>choose(w);$("verse").append(b);return b;
});
function choose(w){
  const v=mirror(w), s=gem(w)+gem(v), found=verse.find(t=>gem(t)===s);
  words.forEach(b=>{b.setAttribute("aria-pressed",String(b.textContent===w));b.classList.toggle("pair",b.textContent===found)});
  for(const [id,t] of Object.entries({word:w,turned:v,plain:gem(w),atbash:gem(v),total:s,equal:found||"—"}))$(id).textContent=t;
  $("story").textContent=found?"The sum appears in “you shall say.” Only one of the twelve distinct words produces a match.":"No word in this verse has the value "+s+". Try another word.";
}
choose("אהיה");
function label(a,b){
  const [book,c,i]=a.split("."),[,d,j]=b.split(".");
  return book+" "+c+":"+i+(a===b?"":"–"+(c===d?"":d+":")+j);
}
const passages=intervals.map(([a,b,w,v,n])=>{
  const u=w[0],t=v.slice(-1);
  const ext=ends.includes(t)?500+100*ends.indexOf(t):gem(t);
  return [label(a,b),w+" · "+v,gem(u+t),gem(u)+ext,n];
});
let page=0;
function show(){
  const keep=passages.filter(p=>(!$("usual").checked||p[2]===21)&&(!$("final").checked||p[3]===501)&&(!$("length").checked||p[4]===172));
  $("count").textContent=keep.length+" of "+passages.length+" passages";
  $("rows").replaceChildren();
  for(const [ref,words,g,h,n] of keep.slice(page*8,page*8+8)){
    const tr=document.createElement("tr");
    if(ref==="Exod 20:2–17")tr.className="sinai";
    [ref,words,g+" / "+h,n].forEach((s,i)=>{
      const cell=document.createElement("td");cell.textContent=s;
      if(i===1){cell.lang="he";cell.dir="rtl"}
      tr.append(cell);
    });
    $("rows").append(tr);
  }
  $("paging").style.display=keep.length<=8?"none":"flex";
  $("prev").disabled=page===0;$("next").disabled=(page+1)*8>=keep.length;
  $("page").textContent=(page+1)+" / "+Math.ceil(keep.length/8);
}
for(const id of ["usual","final","length"])$(id).onchange=()=>{page=0;show()};
$("prev").onclick=()=>{page--;show()};$("next").onclick=()=>{page++;show()};show();
function chance(n,k){
  let result=1;
  for(let i=0;i<k;i++)result*= (n-i)/(k-i);
  return Math.round(result);
}
function draw(){
  const group=$("cluster").checked, drop=$("omit").checked;
  const n=($("exodus").checked?(group?56:59):(group?157:161))-(drop?(group?1:2):0);
  const at=group?(drop?[4]:[1,5]):(drop?[5]:[1,2,7]);
  const p=chance(at.at(-1),at.length)/chance(n,at.length);
  $("strip").replaceChildren();
  for(let i=1;i<=n;i++){
    const bar=document.createElement("i");
    if(at.includes(i))bar.className="chosen";
    $("strip").append(bar);
  }
  $("position").textContent="Elohim at "+(at.length===1?"position ":"positions ")+at.join(", ")+" of "+n;
  $("odds").textContent="The chance under random placement is "+(100*p).toPrecision(3)+"%  (p = "+p.toPrecision(4)+"). "+(drop?"Only Exodus 6:2 remains.":"The last mark is Exodus 6:2.");
}
for(const id of ["cluster","exodus","omit"])$(id).onchange=draw;
draw();
