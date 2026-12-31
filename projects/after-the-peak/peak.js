'use strict';
const byId = id => document.getElementById(id);
const put = (id, html) => { byId(id).innerHTML = html; };
const sum = arr => arr.reduce((a,b) => a+b,0);
const table = (heads,rows) => '<table><thead><tr>'+heads.map(h=>'<th scope="col">'+h+'</th>').join('')+
  '</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(s=>'<td>'+s+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
const signed = v => (v>0?'+':'') + v.toFixed(2);
let sign = 1, family = 21, high = 0;
function buttons(key,change) {
  const items = document.querySelectorAll('button[data-'+key+']');
  items.forEach(b=>b.onclick=()=>{
    items.forEach(el=>el.setAttribute('aria-pressed',String(el===b)));
    change(Number(b.dataset[key]));
  });
}
function draw() {
  const k = +byId('overlap').value;
  const ex = example.episodes.find(d=>d.higher===k);
  const p = ex.pairs;
  const n = p.length;
  const positive = col => p.filter(d=>d[col]>0).length;
  byId('both').value = k+' of '+n;
  let html='<span>Row</span>'+p.map((_,i)=>'<span>'+(i+1)+'</span>').join('');
  ['First','Second'].forEach((name,j)=>{
    html+='<b>'+name+'</b>'+p.map(row=>row[j]>0?'<i aria-label="higher">+</i>':'<i class="neg" aria-label="lower">−</i>').join('');
  });
  put('plot',html);
  put('contrastText','Higher ratings in the first episode for <b>'+positive(0)+'</b> men, in the second for <b>'+positive(1)+'</b>, and in both for <b>'+k+'</b>. The paired t statistics remain <b>'+ex.t.join(' and ')+'</b>.');
  put('numbers',table(['Row','First','Second'],p.map(([a,b],i)=>[i+1,signed(a),signed(b)])));
  const total = p[0][0]*5;
  const rest = (4*total-sign*10)/3;
  put('parts',table(['Illustrative item','Change'],[['Pleasure',signed(sign*10)],['Each of three other items',signed(rest)],['<b>Combined mean</b>','<b>'+signed(total)+'</b>']]));
}
function pet(){
  const p = example.pet.p, threshold = .05/family;
  put('petResult','<p class="big">'+(p<=threshold?'Below':'Above')+' the threshold</p>'+
    '<div class="track"><div style="width:'+100*p/.05+'%"></div><b style="left:'+100/family+'%"></b></div>'+
    '<p>Observed p ≈ <strong>'+p.toFixed(4)+'</strong>. Threshold <strong>'+threshold.toFixed(4)+'</strong>. '+
    (family===1?'This treats the hippocampus as the sole test.':'The finding does not pass this correction for 21 regions.')+'</p>');
}
function counts(){
  const minimum = Number(byId('one').checked);
  const d = example.counts.filter(s=>s.minimum===minimum)[high];
  const map = new Map();
  for(const pair of d.pairs){
    const key=pair.join(',');
    if(!map.has(key)) map.set(key,[...pair,0]);
    map.get(key)[2]++;
  }
  const totals=[0,1].map(i=>sum(d.pairs.map(r=>r[i])));
  put('tally','<p class="big">'+d.higher+' of 20 men</p><p>The count is higher under naltrexone for this many men in the example. The totals are still '+totals.join(' and ')+'.</p>');
  put('totals',table(['Naltrexone','Placebo','Men with this pair'],Array.from(map.values())));
}
buttons('sign',v=>{sign=v;draw();});
buttons('family',v=>{family=v;pet();});
buttons('high',v=>{high=v;counts();});
byId('one').onchange=counts;
byId('overlap').oninput=draw;
draw();pet();counts();
