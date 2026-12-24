"""Run from this folder with Python 3 and Node. No third-party packages."""
from collections import Counter
from itertools import product
import json
import subprocess

def splits(n):
    for a in range(n+1):
        for b in range(n-a+1):
            yield a,b,n-a-b

def bound(n):
    # Relax ballot feasibility. Even arbitrary fixed pairwise outcomes
    # must respect first-choice lower bounds and any outright majority.
    best = 1
    for d in range(n//4+1):
        for start in splits(n-d):
            if tuple(sorted(start)) != start or min(start)<=d or 2*max(start)>n:
                continue
            for results in product((0,1,2),repeat=3):
                wins = set()
                for move in splits(d):
                    s = [a+b for a,b in zip(start,move)]
                    matches = [tuple(j for j in range(3) if j!=i) for i in range(3)]
                    # 2 represents a tied pair. A strict pairwise loser
                    # cannot already hold half the continuing votes.
                    if any((2*s[p[1-r]] >= n if r<2 else 2*max(s[j] for j in p)>n)
                           for r,p in zip(results,matches)):
                        continue
                    if 2*max(s)>n:
                        wins.add(s.index(max(s)))
                    elif s.count(min(s))==1:
                        i = s.index(min(s))
                        if results[i]==2:
                            continue
                        wins.add(matches[i][results[i]])
                best = max(best,len(wins))
    return best

def audit(rows):
    assert all(sorted(p)==list("ABCD") for p in rows)
    key = (Counter((i,x) for p in rows for i,x in enumerate(p)),
           Counter((x,y) for p in rows for i,x in enumerate(p) for y in p[i+1:]))
    live = set("ABCD")
    trace = []
    while True:
        scores = Counter({x:0 for x in live})
        scores.update(next(x for x in p if x in live) for p in rows)
        trace.append(dict(scores))
        if max(scores.values())*2>len(rows):
            return key, trace, max(scores,key=scores.get)
        low = [x for x in live if scores[x]==min(scores.values())]
        assert len(low)==1
        live.remove(low[0])

script = """
const {profiles,count,maximum} = require('./model');
for(let n=1;n<=200;n++){
  const rows=profiles(n);
  console.log(JSON.stringify([maximum(n),rows,rows.map(count)]));
}
for(const bad of [[],['AABC'],['ABCD','BACD','CABD','DABC']]){
  let failed=false;
  try {count(bad)} catch {failed=true}
  if(!failed) throw Error('invalid or tied profile accepted');
}
"""
lines = subprocess.check_output(['node','-e',script],text=True).splitlines()
assert len(lines)==200
for n,line in enumerate(lines,1):
    size,sets,counts = json.loads(line)
    expected = bound(n) if n<=18 else 3
    assert size==expected==len(sets)==len(counts), n
    wins = set()
    for rows,result in zip(sets,counts):
        assert len(rows)==n
        key,trace,winner = audit(rows)
        if not wins:
            first = key
        assert key==first and winner==result['win']
        assert trace==[dict(zip(r['live'],r['scores'])) for r in result['rounds']]
        for i,x in enumerate('ABCD'):
            for j,y in enumerate('ABCD'):
                assert result['ranks'][i][j]==key[0][j,x]
                assert result['pairs'][i][j]==key[1][x,y]
        wins.add(winner)
    assert len(wins)==expected,n
print('Verified sizes 1–200 and exhaustive relaxed upper bounds through 18.')
