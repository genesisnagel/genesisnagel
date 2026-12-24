"use strict";
const names = [..."ABCD"];
const copies = (n, text) => Array(n).fill(text);
function maximum(n) {
  if (n < 8 || n === 10) return 1;
  if ([11,14,15].includes(n) || n >= 17) return 3;
  return 2;
}

function profiles(n) {
  if (!Number.isSafeInteger(n) || n < 1 || n > 200) throw RangeError("Choose 1–200");
  if (maximum(n) === 1) return [copies(n,"ABCD")];
  if (maximum(n) === 2) {
    const q = Math.floor((n-2)/3);
    const fixed = [...copies(q,"ABCD"), ...copies(q,"BACD"), ...copies(n-2*q-2,"CABD")];
    return [["CBAD","DABC"],["CABD","DBAC"]].map(pair => [...fixed,...pair]);
  }
  const extra = (n-11)%3;
  const q = (n-2-extra)/3;
  // Order by winner A, B, C. In the last profile B must receive no transfers.
  return [
    ["BCAD","CABD","DACB","DBAC"],
    ["BACD","CABD","DBAC","DCAB"],
    ["BACD","CBAD","DABC","DCAB"]
  ].map(([b,c,d,e],i) => [
    ...copies(q,"ABCD"), ...copies(q-1,"BCAD"), b,
    ...copies(q-1-extra,"CABD"), ...copies(extra,i===2?"CBAD":"CABD"), c,
    d,e,...copies(extra,i===2?"DABC":"DBAC")
  ]);
}

function count(ballots) {
  if (!ballots.length || ballots.some(p => [...p].sort().join("") !== "ABCD"))
    throw Error("Expected complete strict ballots");
  const total = test => ballots.filter(test).length;
  const ranks = names.map(x => names.map((_,i) => total(p => p[i]===x)));
  const pairs = names.map(x => names.map(y => total(p => p.indexOf(x)<p.indexOf(y))));
  const rounds = [];
  let live = names.slice();
  while (true) {
    const choices = ballots.map(p => [...p].find(x => live.includes(x)));
    const scores = live.map(x => choices.filter(y => x===y).length);
    const win = live.find((_,i) => 2*scores[i] > ballots.length);
    const low = live.filter((_,i) => scores[i]===Math.min(...scores));
    rounds.push({live,scores,choices,out:win?null:low[0]});
    if (win) return {ranks,pairs,rounds,win};
    if (low.length!==1) throw Error("Tie for elimination");
    live = live.filter(x => x!==low[0]);
  }
}
if (typeof module !== "undefined") module.exports = {count,profiles,maximum};
