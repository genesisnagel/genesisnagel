"""Find every source, target and witness. No random draws, no chapter barriers."""
from crown import read, books, edge, ABC, E, gem, back
from itertools import accumulate, permutations
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

@lru_cache(None)
def signature(x,y):
    return gem(x),gem(y),back(x)

def frames(d):
    for r,w in d.items():
        for i,(x,y,z) in enumerate(zip(w,w[1:],w[2:])):
            if x!=y and x==z:
                s=signature(x,y)
                extra=[(j+1,t) for j,t in enumerate(w) if t not in (x,y) and gem(t)==sum(s[::2])]
                yield r,i+1,x,y,s,extra

def targets(d,queries,words=False):
    # Search by cumulative lengths (an interval can end at only one boundary per start).
    lengths=sorted(set(s[2] for s in queries))
    edges={(a,b):edge(a,b) for a in ABC for b in ABC+''.join(E)}
    for b,rs in books(d):
        rows=[(r,d[r]) for r in rs] if not words else [
            (r+'#'+str(i+1),[w]) for r in rs for i,w in enumerate(d[r])]
        pref=list(accumulate((sum(map(len,row)) for r,row in rows),initial=0))
        wc=list(accumulate((len(row) for r,row in rows),initial=0))
        ends={k:j for j,k in enumerate(pref)}
        for i,(r,row) in enumerate(rows):
            a=row[0][0]
            for n in lengths:
                j=ends.get(pref[i]+n)
                if j is None: continue
                t,last=rows[j-1]
                s=(*edges[a,last[-1][-1]],n)
                if s in queries: yield s,(r,t,wc[j]-wc[i],j-i)

def sensitivity(d):
    stat=Counter()
    for _,rs in books(d):
        pref=list(accumulate((sum(map(len,d[r])) for r in rs),initial=0))
        wp=list(accumulate((len(d[r]) for r in rs),initial=0))
        ends={k:j for j,k in enumerate(pref)}
        for i,r in enumerate(rs):
            stat['intervals']+=len(rs)-i
            j=ends.get(pref[i]+620)
            if j is None:continue
            stat['length']+=1
            stat['ordinary + length']+=edge(d[r][0][0],d[rs[j-1]][-1][-1])[0]==21
            stat['words + length']+=wp[j]-wp[i]==172
    return stat

def main():
    d=read()
    keys=list(dict.fromkeys(d['Exod.3.14']))
    trials={signature(x,y):(x,y) for x,y in permutations(keys,2)}
    sources=list(frames(d))
    feasible={edge(a,b) for a in ABC for b in ABC+''.join(E)}
    queries={f[4] for f in sources}|set(trials)
    found=defaultdict(list)
    for k,t in targets(d,queries):
        found[k].append(t)
    conditions={'all':lambda s,e:True,'witness':lambda s,e:e,
                'possible':lambda s,e:s[:2] in feasible,
                'both':lambda s,e:e and s[:2] in feasible,
                'target':lambda s,e:found[s],'target+witness':lambda s,e:found[s] and e}
    print('filter, occurrences, verses, pairs, numerical signatures, source-target matches, same-book matches')
    for lab,test in conditions.items():
        ff=[f for f in sources if test(*f[4:])]
        print(lab,len(ff),len({f[0] for f in ff}),len({f[2:4] for f in ff}),len({f[4] for f in ff}),
              sum(len(found[f[4]]) for f in ff),sum(t[0].split('.')[0]==f[0].split('.')[0] for f in ff for t in found[f[4]]))
    for r,i,x,y,s,e in sources:
        if s[:2] in feasible: print(r,i,x,y,s,e,len(found[s]))
    print('all verse pairs',len(trials),'with target',[(p,s,len(found[s])) for s,p in trials.items() if found[s]])
    print('unique targets',len({t for f in sources for t in found[f[4]]}))
    print(sensitivity(d))
    k=(21,501,620)
    for t in found[k]: print(t)
    loose=[t for _,t in targets(d,{k},words=True)]
    print('word boundaries',len(loose),'also 172 words',sum(t[2]==172 for t in loose))
    print('word windows in Exodus', [t for t in loose if t[0].startswith('Exod.')])
    print('verse with same witness sum',[(x,y) for x,y in permutations(keys,2) if gem(x)+back(x)==gem(y)])
    print('verse witnesses by word',[(w,gem(w)+back(w)) for w in keys])
if __name__=='__main__':
    main()
