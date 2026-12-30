// Minutes to the dock. Row bits encode the two signals.
const times = [[10,31,26],[14,29,26],[33,11,26],[32,34,16]]
const routes = ['Ridge','Canal','Market']
const signals = ['Flag','Bell']
function plan(cost, worlds=[0,1,2,3], available=[0,1]) {
  const choices=routes.map((name,i)=>({name,time:Math.max(...worlds.map(w=>times[w][i]))}))
  for(const s of available){
    const branches=[0,1].map(bit=>plan(cost,
      worlds.filter(w=>((w>>(1-s))&1)===bit),available.filter(i=>i!==s)))
    choices.push({name:signals[s],branches,time:cost[s]+Math.max(...branches.map(b=>b.time))})
  }
  return {...choices.reduce((a,b)=>a.time<=b.time?a:b),choices}
}
if(typeof module!=='undefined') module.exports={plan,times}
