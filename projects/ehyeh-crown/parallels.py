"""Pair passages by their OTHER words, then reveal the Name."""
from crown import read
from collections import Counter, defaultdict
from itertools import product
from math import comb
from fractions import Fraction
from pathlib import Path
import re

def initial():
    s=Path(__file__).with_name('arch.txt').read_text(encoding='utf8')
    pairs={tuple(row.split()[1:3]) for row in s.splitlines() if row.startswith('H ') and 'Chr.' in row and ('Sam.' in row or 'Kgs.' in row)}
    assert len(pairs)==11
    return {r for p in pairs for r in p}

def select(d,prefix):
    a,b={},{}
    mask=re.compile('[ובכלמשה]{0,3}(יהוה|אלהים)$')
    for r,w in d.items():
        book=r.split('.')[0]
        if book not in ('1Sam','2Sam','1Kgs','2Kgs','1Chr','2Chr'):continue
        names={m[1] for t in w if (m:=mask.fullmatch(t))}
        if len(names)!=1 or any(t.endswith('אחרים') for t in w):continue
        name=next(iter(names))
        if not prefix and name not in w:continue
        words={t for t in w if not mask.fullmatch(t)}
        (a if 'Chr' not in book else b)[r]=(words,'Y' if name=='יהוה' else 'E')
    return a,b

def match(a,b):
    # Only consider pairs sharing at least four non-name types. No name enters the score.
    best=defaultdict(list)
    high=defaultdict(int)
    for (r,(x,_)),(t,(y,_)) in product(a.items(),b.items()):
        common=len(x&y)
        if common<4:continue
        j=Fraction(common,len(x)+len(y)-common)
        for i,k in [(r,t),(t,r)]:
            if j>high[i]:
                high[i]=j
                best[i]=[k]
            elif j==high[i]:
                best[i].append(k)
    for r in a:
        if len(best[r])!=1:continue
        t=best[r][0]
        if best[t]==[r]:
            yield r,t,a[r][1]+b[t][1],high[r]

def components(changes,connect):
    sets=[]
    for r,t,d,j in changes:
        pair={r.rsplit('.',1)[0],t.rsplit('.',1)[0]}
        labs=[d]
        for group,signs in sets[:]:
            if group==pair or (connect and pair&group):
                pair|=group
                labs+=signs
                sets.remove((group,signs))
        sets.append((pair,labs))
    return ['YE' if s.count('YE')>s.count('EY') else 'EY' if s.count('YE')<s.count('EY') else 'tie' for _,s in sets]

def sign(dirs):
    a,b=dirs.count('YE'),dirs.count('EY')
    p=min(1,2*sum(comb(a+b,k) for k in range(min(a,b)+1))/2**(a+b))
    return f'{a}:{b} ({p:.6g})'

def main():
    d=read()
    old=initial()
    for prefix,hold in product((False,True),(True,False)):
        a,b=select({r:w for r,w in d.items() if not hold or r not in old},prefix)
        pairs=list(match(a,b))
        for cutoff in (Fraction(1,3),Fraction(1,2),Fraction(1,4)):
            use=[p for p in pairs if p[3]>=cutoff]
            swaps=[p for p in use if p[2] in ('YE','EY')]
            print('prefix',prefix,'drop 22',hold,'threshold',cutoff,'of',len(a),len(b),'pairs',len(use),
                  'YY',sum(p[2]=='YY' for p in use),'EE',sum(p[2]=='EE' for p in use),
                  'YE:EY (2-sided p)',sign([p[2] for p in swaps]),'chapter pairs',sign(components(swaps,False)),
                  'connected',sign(components(swaps,True)))
            if cutoff==Fraction(1,3):
                for p in swaps:print(*p)
if __name__=='__main__':
    main()
