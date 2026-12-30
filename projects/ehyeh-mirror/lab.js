const D=window.MIRROR,$=id=>document.getElementById(id);
const REAL=144;
function shuffleCount(strata,rand=Math.random){
  let s=0;
  for(const g of strata){
    const r=g.map(x=>x[1]);
    for(let i=r.length-1;i>0;i--){const j=Math.floor(rand()*(i+1));[r[i],r[j]]=[r[j],r[i]]}
    g.forEach((x,i)=>{s+=x[0]===r[i]});
  }
  return s;
}
let mine=[];
const X=n=>30+(n-50)*8.4,Y=230;
function draw(){
  const top=Math.max(...D.hist.map(h=>h[1]));let o='';
  for(const [k,v] of D.hist)o+=`<rect x="${X(k)-3.6}" y="${Y-190*v/top}" width="7.2" height="${190*v/top}" fill="#c3c5cf"/>`;
  const c={};mine.forEach(n=>c[n]=(c[n]||0)+1);const m=Math.max(8,...Object.values(c));
  for(const k in c)o+=`<rect x="${X(k)-1.8}" y="${Y-150*c[k]/m}" width="3.6" height="${150*c[k]/m}" fill="#d97c32"/>`;
  o+=`<line x1="20" x2="880" y1="${Y}" y2="${Y}" stroke="#555b73"/>`;
  for(let t=60;t<=140;t+=20)o+=`<text x="${X(t)}" y="262" text-anchor="middle">${t}</text>`;
  o+=`<line x1="${X(REAL)}" x2="${X(REAL)}" y1="50" y2="${Y}" stroke="#a3431f" stroke-width="3"/><text x="890" y="40" text-anchor="end" style="fill:#a3431f;font-weight:700">The Bible: 144</text>`;
  $('plot').innerHTML=o;
}
function run(n){
  let last;for(let i=0;i<n;i++)mine.push(last=shuffleCount(D.strata));
  const best=mine.reduce((a,b)=>Math.max(a,b)),hits=mine.filter(x=>x>=REAL).length;
  $('say').textContent=(n===1?`This shuffle made ${last} echoes. `:'')+`After ${mine.length} ${mine.length===1?'shuffle':'shuffles'}, your highest is ${best}. ${hits?`${hits} reached 144.`:'None reached 144.'}`;
  draw();
}
$('one').onclick=()=>run(1);$('many').onclick=()=>run(500);
$('reset').onclick=()=>{mine=[];$('say').textContent='Your shuffles will appear as orange bars.';draw()};
let gap=1,shown=8;
const between=e=>e[4]-e[2]-1;
function list(){
  const all=D.echoes.filter(e=>between(e)===gap).sort((a,b)=>b[5]-a[5]);
  const same=all.filter(e=>e[5]).length;
  $('count').textContent=`${all.length} echoes. ${same===1?'One uses':same+' use'} the identical spelling on both sides.`;
  $('list').innerHTML=all.slice(0,shown).map(e=>{
    const [ref,w,a,m,b]=e,[bk,c,v]=ref.split('.');
    const from=Math.max(0,a-4),to=Math.min(w.length,b+5);
    const t=w.slice(from,to).map((x,i)=>{i+=from;return i===a||i===b?`<mark>${x}</mark>`:i===m?`<u>${x}</u>`:x}).join(' ');
    return `<div class="verse"><a href="https://www.sefaria.org/${NAMES[bk]}.${c}.${v}">${NAMES[bk].replace(/_/g,' ')} ${c}:${v}</a>${e[5]?' · <b>identical</b>':''}<p dir="rtl" lang="he">${from?'… ':''}${t}${to<w.length?' …':''}</p></div>`}).join('');
  $('more').hidden=shown>=all.length;
}
const NAMES={Gen:'Genesis',Exod:'Exodus',Lev:'Leviticus',Num:'Numbers',Deut:'Deuteronomy',Josh:'Joshua',Judg:'Judges',Ruth:'Ruth','1Sam':'I_Samuel','2Sam':'II_Samuel','1Kgs':'I_Kings','2Kgs':'II_Kings','1Chr':'I_Chronicles','2Chr':'II_Chronicles',Ezra:'Ezra',Neh:'Nehemiah',Esth:'Esther',Job:'Job',Ps:'Psalms',Prov:'Proverbs',Eccl:'Ecclesiastes',Song:'Song_of_Songs',Isa:'Isaiah',Jer:'Jeremiah',Lam:'Lamentations',Ezek:'Ezekiel',Dan:'Daniel',Hos:'Hosea',Joel:'Joel',Amos:'Amos',Obad:'Obadiah',Jonah:'Jonah',Mic:'Micah',Nah:'Nahum',Hab:'Habakkuk',Zeph:'Zephaniah',Hag:'Haggai',Zech:'Zechariah',Mal:'Malachi'};
for(const g of [1,2,3,4,5]){
  const b=document.createElement('button');b.textContent=g===1?'Only asher':`${g} words`;b.setAttribute('aria-pressed',g===gap);
  b.onclick=()=>{gap=g;shown=8;[...$('gaps').children].forEach(x=>x.setAttribute('aria-pressed',x===b));list()};
  $('gaps').append(b);
}
$('more').onclick=()=>{shown+=20;list()};
draw();list();
