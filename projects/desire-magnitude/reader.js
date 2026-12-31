'use strict';
const $ = id => document.getElementById(id);
const node = (tag, content='', cls='') => {
  const el=document.createElement(tag);
  el.textContent=content;
  if(cls) el.className=cls;
  return el;
};
let mode='peak', tie=false;
function bar(name,low,high,max) {
  const row=node('div','','row'), label=node('div','','barlabel');
  const range=low.toFixed(2)===high.toFixed(2) ? low.toFixed(2) : low.toFixed(2)+'–'+high.toFixed(2);
  label.append(node('span',name),node('b',range));
  const track=node('div','','track'), fill=node('div','','fill'), band=node('div','','band');
  fill.style.width=(100*high/max)+'%';
  band.style.width=(100*(high-low)/high)+'%';
  fill.append(band);track.append(fill);row.append(label,track);$('bars').append(row);
}
function envelope(t,p,net) {
  const bounds=groups=>{
    const scores=groups.map(row=>row.reduce((s,x,i)=>s+x*(((i+1)/row.length)**p-(i/row.length)**p),0));
    return [Math.min(...scores),Math.max(...scores)];
  };
  const [a,b]=bounds(t.post), [c,d]=net?bounds(t.pre):[0,0];
  return [a-d,b-c];
}
function draw(){
  $('bars').replaceChildren();
  let metric,answer,note;
  if(mode==='peak'){
    const h=tie?dataset.threshold:Number($('cap').value);
    $('capval').textContent=h.toFixed(tie?4:1);
    const [x,y]=dataset.peaks.map(([v,f],i)=>v+(i?1:-1)*h*f);
    bar('Cocaine',x,x,60);bar('Methamphetamine',y,y,60);
    metric='Peak gap vs placebo · points out of 100';
    answer=h===0?'Pooled difference of '+Math.abs(x-y).toFixed(2)+' points.':tie?'The two estimates meet.':(x>y?'Cocaine':'Methamphetamine')+' leads by '+Math.abs(x-y).toFixed(2)+'.';
    note=h===0?'Published pooled results from 12 and 19 participants. Each bar compares mean individual peaks with placebo. Move the slider to explore possible male-only contrasts.':'These are hypothetical male sample contrasts at the specified differences. The two studies pooled men and women. At zero, the bars give the published pooled contrasts. The paper verifies feasible allocations at every slider setting and at the tie.';
  }else if(mode==='course'){
    const net=$('adjust').checked;
    const items=['Mutha','Ganu','Srivastava'].map(study=>dataset.clinical.filter(r=>r.study===study).pop());
    const values=items.map(r=>Number(net?r.contrast:r.active_gain));
    items.forEach((r,i)=>bar(r.intervention,values[i],values[i],5));
    metric='IIEF desire · change on a 2–10 scale';
    const ordered=values.slice().sort((a,b)=>b-a);
    answer=items[values.indexOf(ordered[0])].intervention+' has a '+(ordered[0]-ordered[1]).toFixed(2)+' point lead.';
    note='Final visits at 8 weeks, 90 days and 84 days, respectively. These studies recruited different men. Point estimates alone cannot establish superiority.';
  }else{
    const p=Number($('power').value), net=$('net').checked;
    $('pval').textContent=p.toFixed(1);
    const a=envelope(dataset.curves.Khanna,p,net),b=envelope(dataset.curves.Ebrahimpour,p,net);
    bar('Ashwagandha',...a,60);bar('Six-plant syrup',...b,60);
    metric=(net?'Change':'Follow-up')+' gap · rescaled points out of 100';
    answer=a[0]>b[1]?'Ashwagandha has the larger gap.':b[0]>a[1]?'The syrup has the larger gap.':'The ranges overlap.';
    note='Hatching spans possible values from rounded summaries. These are not confidence intervals. One item asked about the last day after eight weeks, the other about a single encounter.';
  }
  $('metric').textContent=metric;$('verdict').textContent=answer;$('caption').textContent=note;
}
document.querySelectorAll('[data-mode]').forEach(btn=>btn.onclick=()=>{
  mode=btn.dataset.mode;
  document.querySelectorAll('[data-mode]').forEach(b=>{
    $(b.dataset.mode).hidden=b!==btn;b.setAttribute('aria-pressed',String(b===btn));
  });draw();
});
$('cap').oninput=()=>{tie=false;draw();};
$('tie').onclick=()=>{$('cap').value=dataset.threshold;tie=true;draw();};
for(const id of ['adjust','power','net']) $(id).oninput=draw;
for(const t of [...new Set(dataset.map.map(r=>r.evidence))].sort()) $('kind').add(new Option(t,t));
let limit=10;
function list(){
  const q=$('query').value.toLowerCase().trim(), kind=$('kind').value;
  const rows=dataset.map.filter(r=>(!kind||r.evidence===kind)&&
    [r.substance,r.reading,r.route,r.evidence].join(' ').toLowerCase().includes(q))
    .sort((a,b)=>a.substance.localeCompare(b.substance,'en'));
  $('entries').replaceChildren();
  for(const r of rows.slice(0,limit)){
    const entry=node('div','','entry'), title=node('div'), links=node('div','','refs');
    title.append(node('b',r.substance),node('small',r.route+' · '+r.evidence));
    r.sources.split(' ').forEach((url,i)=>{
      const a=node('a','Ref '+(i+1));a.href=url;a.target='_blank';a.rel='noopener noreferrer';
      a.setAttribute('aria-label',r.substance+' source '+(i+1));links.append(a);
    });
    entry.append(title,node('span',r.reading),links);$('entries').append(entry);
  }
  $('count').textContent='Showing '+Math.min(limit,rows.length)+' of '+rows.length+' matching entries';
  $('more').hidden=rows.length<=limit;
}
$('query').oninput=$('kind').onchange=()=>{limit=10;list();};
$('more').onclick=()=>{limit+=15;list();};
draw();list();
