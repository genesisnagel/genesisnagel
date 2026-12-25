// Gaps follow buses A, B, C and D, including D to the next A.
function area(gaps) {
  return gaps.reduce((s,g)=>s+g*g,0);
}
function moves(gaps) {
  const out=[];
  for (let i=0;i<4;i++) {
    const prev=(i+3)%4;
    for (let d=1-gaps[prev];d<gaps[i];d++) {
      const next=gaps.slice();
      next[prev]+=d;
      next[i]-=d;
      out.push({i,d,next,gain:area(gaps)-area(next)});
    }
  }
  return out.sort((a,b)=>b.gain-a.gain);
}
if(typeof module!=='undefined') module.exports={moves,area};
