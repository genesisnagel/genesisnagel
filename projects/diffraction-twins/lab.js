"use strict";
const el = id => document.getElementById(id);
const cells = Array.from({length:25},(_,i)=>i);
const x = i=>i%5, y = i=>Math.floor(i/5);
let masks, openSamples=false;
function analyze(mask){
  const points=cells.filter(i=>mask & (1<<i));
  const bins=Array(81).fill(0), labels=Array(25).fill(0);
  let groups=0;
  function visit(i){
    if(labels[i])return;
    labels[i]=groups;
    for(const j of points)
      if(Math.abs(x(i)-x(j))+Math.abs(y(i)-y(j))===1)visit(j);
  }
  for(const i of points){
    if(!labels[i]){groups++;visit(i)}
    for(const j of points)bins[40+x(i)-x(j)+9*(y(i)-y(j))]++;
  }
  return {points,bins,labels,groups};
}
function paint(canvas,points){
  const ctx=canvas.getContext("2d"), size=canvas.width;
  const frame=ctx.createImageData(size,size);
  for(let v=0;v<size;v++)for(let u=0;u<size;u++){
    let re=0,im=0;
    for(const i of points){
      const phase=2*Math.PI*((u-100)*x(i)+(v-100)*y(i))/200;
      re+=Math.cos(phase); im+=Math.sin(phase);
    }
    const t=Math.log1p(re*re+im*im)/Math.log1p(625);
    frame.data.set([6+249*t**2,12+243*t,32+220*Math.sin(t*2.4),255],4*(v*size+u));
  }
  ctx.putImageData(frame,0,0);
}
function draw(){
  const reports=masks.map(analyze);
  const diff=reports[0].bins.filter((v,i)=>v!==reports[1].bins[i]).length;
  el("status").textContent=diff?diff+" of 81 displacement counts differ. The ideal intensities differ.":"81 of 81 displacement counts match. The ideal intensities agree at every angle.";
  reports.forEach(({points,groups,labels},side)=>{
    const grid=el("grid"+side);
    grid.hidden=!openSamples;
    el("title"+side).textContent="AB"[side]+(openSamples?" · "+points.length+" sites · "+groups+(groups===1?" cluster":" clusters"):" · Detector");
    labels.forEach((g,i)=>{
      const b=grid.children[i];
      b.className=g>1?"on other":g?"on":"";
      b.textContent=g||"·";
      b.setAttribute("aria-label","Sample "+"AB"[side]+", row "+(y(i)+1)+", column "+(x(i)+1)+(g?", cluster "+g:", empty"));
      b.setAttribute("aria-pressed",String(Boolean(g)));
    });
    paint(el("c"+side),points);
  });
  el("matrix").textContent=reports.map(({bins},side)=>"AB"[side]+"\n"+Array.from({length:9},(_,j)=>bins.slice(j*9,j*9+9).map(v=>String(v).padStart(3)).join("")).join("\n")).join("\n\n");
  el("show").textContent=openSamples?"Hide samples":"Reveal samples";
  el("tip").textContent=openSamples?"Click any square to add or remove a site. Numbers mark clusters connected by shared sides. Diagonals do not count. Reset to restore the exact twins.":"Both images use the same logarithmic brightness scale. Reveal the samples to see what the images leave out.";
}
for(let s=0;s<2;s++)for(const i of cells){
  const b=document.createElement("button");
  b.onclick=()=>{masks[s]^=1<<i;draw()};
  el("grid"+s).append(b);
}
twins.forEach(([k],i)=>el("pair").add(new Option((i+1)+" / 36 · "+k+" sites",i)));
function reset(){masks=twins[el("pair").selectedIndex].slice(1);draw()}
el("pair").onchange=el("reset").onclick=reset;
el("show").onclick=()=>{openSamples=!openSamples;draw()};
reset();
