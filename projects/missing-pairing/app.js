'use strict';
const $ = id => document.getElementById(id);
const svg = (height, label, body) =>
  `<svg role="img" aria-label="${label}" viewBox="0 0 440 ${height}">${body}</svg>`;
let n, cells, engine, secret, possible, log;
const nameOf = ([a,b]) => `E${a+1}–L${b}`;
const x = i => 26 + (i-1)*388/(2*n-1);

function curve() {
  const values = Array.from({length:2*n+1}, (_,k) => Math.min(k,2*n-k));
  $('count').textContent = engine.candidates.length + ' pairings, one curve';
  $('plot').innerHTML = svg(202, 'Entropy in bits after each arrival, starting empty. '+values.join(', '),
    '<path d="M24 30V155H416" fill="none" stroke="#53717c"/>'+
    '<text x="10" y="18">Entropy (bits)</text><text x="220" y="194" text-anchor="middle">Bits collected</text>'+
    '<path d="M24 155L220 34L416 155" fill="#83e4d015" stroke="#83e4d0" stroke-width="2"/>'+
    values.map((v,i) => `<g transform="translate(${24+196*i/n} 155)">
      <circle cy="${-121*v/n}" r="4" fill="#83e4d0"/>
      <text text-anchor="middle" y="${-121*v/n-11}">${v}</text>
      <text text-anchor="middle" y="19">${i}</text></g>`).join(''));
}

function diagram(p,a,b,title) {
  const s = Pairing.entropy(p,a+1,n+b);
  const label = title+' · '+s+' bits';
  return svg(145,label+'. Late partners in early order '+p.join(', '),
    `<text x="8" y="16">${label}</text>
    <rect x="${x(a+1)-17}" y="24" width="${x(n+b)-x(a+1)+34}" height="116" rx="6" fill="#83e4d01c"/>`+
    p.map((j,k) => {
      const u=x(k+1), v=x(n+j), h=24+(v-u)*.22;
      const color=k===a-1||k===a?'#ffd28a':'#83e4d0';
      return `<path d="M${u} 110 C${u} ${110-h} ${v} ${110-h} ${v} 110" fill="none" stroke="${color}" stroke-width="2"/>
        <circle cx="${u}" cy="110" r="4" fill="${color}"/><circle cx="${v}" cy="110" r="4" fill="${color}"/>
        <text x="${u}" y="132" text-anchor="middle">E${k+1}</text><text x="${v}" y="132" text-anchor="middle">L${j}</text>`;
    }).join(''));
}

function grid(id, action) {
  const box=$(id);
  box.style.gridTemplateColumns='repeat('+n+', 1fr)';
  box.innerHTML='<span>↘</span>';
  for(let j=1;j<n;j++) box.insertAdjacentHTML('beforeend','<span>L'+j+'</span>');
  cells.forEach(([a,b],k)=>{
    if(b===1) box.insertAdjacentHTML('beforeend','<span>E'+(a+1)+'</span>');
    const button=document.createElement('button');
    button.setAttribute('aria-label',nameOf([a,b]));
    button.textContent=id==='grid'?'○':'?';
    button.onclick=()=>action(k);
    box.append(button);
  });
}

function compare(k) {
  const [a,b]=cells[k], pair=Pairing.twins(n,a,b);
  $('grid').querySelectorAll('button').forEach((btn,i)=>{
    btn.setAttribute('aria-pressed',i===k);
    btn.textContent=i===k?'●':'○';
  });
  $('diagrams').innerHTML=pair.map((p,i)=>diagram(p,a,b,i?'B':'A')).join('');
  const readings=pair.map(p=>Pairing.entropy(p,a+1,n+b));
  $('result').textContent=`${nameOf(cells[k])} gives ${readings.join(' vs ')} bits. All ${n*(2*n+1)-1} other nonempty windows agree.`;
}

function render() {
  const ids=engine.candidates.map((_,i)=>i).filter(i=>possible & (1n<<BigInt(i)));
  const done=ids.length===1;
  $('remaining').textContent=done?'Solved! Late partners in early order: '+engine.candidates[ids[0]].join(', '):ids.length+' possibilities left';
  $('history').textContent=log.length+' readings taken\n'+log.join('\n');
  $('best').disabled=done;
  $('game').querySelectorAll('button').forEach((btn,k)=>{
    const values=new Set(ids.map(i=>engine.signatures[i][k]));
    btn.disabled=values.size===1;
    btn.textContent=btn.disabled?[...values][0]:'?';
    btn.setAttribute('aria-label',nameOf(cells[k])+(btn.disabled?' gives '+btn.textContent+' bits':''));
  });
}
function read(k) {
  const value=engine.signatures[secret][k];
  possible &= engine.masks[k].get(value);
  log.push(nameOf(cells[k])+' → '+value+' bits');
  render();
}
function reset() {
  secret=Math.floor(Math.random()*engine.candidates.length);
  possible=engine.all;
  log=[];
  render();
}
function init() {
  n=Number($('size').value);
  cells=Pairing.probes(n);
  engine=Pairing.solver(n);
  curve();
  grid('grid',compare);
  compare(Math.floor(cells.length/2));
  grid('game',read);
  $('strategy').textContent=`To guarantee success with a list fixed in advance, you need all ${cells.length} windows shown here. Choosing based on previous answers takes at most ${engine.solve(engine.all).depth} with optimal play. Pick a question mark or let the solver choose. Known values fill in automatically, in bits.`;
  reset();
}
$('best').onclick=()=>read(engine.solve(possible).probe);
$('reset').onclick=reset;
$('size').onchange=init;
init();
