"""Position and wording of the spoken commission. No lemmatization."""
from crown import read,books
from itertools import combinations,groupby
from math import comb
from fractions import Fraction
import re

def longest(source,verse):
    # Disallow counting the same spelling twice, but allow either occurrence.
    s=set(verse)
    reduced=[x for x in source if x in s]
    for n in range(len(set(reduced)),0,-1):
        for seq in combinations(reduced,n):
            if len(set(seq))<n: continue
            it=iter(verse)
            if all(x in it for x in seq): return seq
    return ()

def echoes(d):
    rs=[r for r in d if r.startswith('Exod.')]
    src=d['Exod.3.14']
    m=rs.index('Exod.20.2')
    size=16
    bigrams=list(zip(src,src[1:]))
    def pairs(w): return set(zip(w,w[1:]))
    print('Each source bigram, verses in Exodus')
    for bg in bigrams:
        hits=[r for r in rs if bg in pairs(d[r])]
        print(*bg,len(hits),hits if len(hits)<=8 else '(see corpus)')
    for label,key in [('frame',[t for t in src if t not in ('אהיה','אשר')]),
                      ('full',src),('commission',src[8:12])]:
        shared=[longest(key,d[r]) for r in rs]
        for width in [25,5,10,20,24,30,50]:
            def best(i):return max(range(i,i+width),key=lambda j:len(shared[j]))
            def score(i):return min(len(shared[best(i-width)]),len(shared[best(i+size)]))
            choices=range(width,len(rs)-size-width+1)
            a,b=best(m-width),best(m+size)
            ge=[rs[i] for i in choices if score(i)>=score(m)]
            print(label,width,score(m),len(ge),'/',len(choices),rs[a],*shared[a],'-',rs[b],*shared[b])
    # Additional criterion. Can any one of the source bigrams occur on both sides?
    for width in [25,24,30,50]:
        choices=range(width,len(rs)-size-width+1)
        common=[pairs(d[r])&set(bigrams) for r in rs]
        def both(i):
            return set.union(*common[i-width:i]) & set.union(*common[i+size:i+size+width])
        cnt={p:sum(p in both(i) for i in choices) for p in bigrams}
        rare=min(cnt[p] for p in both(m)) if both(m) else 0
        print('any bigram at least as rare', width, sorted(both(m)),rare,
              sum(any(cnt[p]<=rare for p in both(i)) for i in choices),'/',len(choices))
        if width==25: print('all bracket counts',list(cnt.values()))
    print('exact phrase followed later in verse by Israel')
    print([r for r,w in d.items() if re.search(r'(?:^| )כה תאמר (?:[^ ]+ )*ישראל(?: |$)',' '.join(w))])

def rows(d,gap):
    for i,(ref,w) in enumerate(d.items()):
        if ref.split('.')[0] not in ('Gen','Exod','Lev','Num','Deut'):continue
        matches=[]
        for j,t in enumerate(w):
            if t not in ('ויאמר','וידבר'):continue
            for k in range(j+1,min(j+2+gap,len(w))):
                if w[k] not in ('יהוה','אלהים'):continue
                for e in range(k+1,k+2+gap):
                    if w[e:e+2]==['אל','משה']:
                        matches.append((i,ref,t,w[k]))
        if matches:
            assert len(set(matches))==1
            yield matches[0]
def positions(d):
    for gap in [2,0]:
        events=list(rows(d,gap))
        for name,subset in [('Torah',events),('Exodus',[x for x in events if x[1].startswith('Exod.')])]:
            for collapse in (False,True):
                a=subset
                if collapse:
                    groups=groupby(enumerate(subset),lambda p:p[1][0]-p[0])
                    a=[max((x for _,x in g),key=lambda x:x[3]=='אלהים') for _,g in groups]
                pos=[i+1 for i,row in enumerate(a) if row[3]=='אלהים']
                n,k,r=len(a),len(pos),max(pos)
                p=Fraction(comb(r,k),comb(n,k))
                print(gap,name,'groups' if collapse else 'verses',pos,n,p,float(p))
                removed=sum(x[1].startswith("Exod.3.") for x in a)
                assert k==removed+1
                print("condition out chapter 3",Fraction(r-removed,n-removed))
                # Hold number of Elohim labels fixed within verb, using same rank cutoff.
                if not collapse:
                    q=Fraction(1)
                    for verb in ['ויאמר','וידבר']:
                        total=sum(x[2]==verb for x in a)
                        k1=sum(x[2]==verb and x[3]=='אלהים' for x in a)
                        upto=sum(x[2]==verb for x in a[:r])
                        q*=Fraction(comb(upto,k1),comb(total,k1))
                    print('stratified by verb',q,float(q))
        print('initial matches',[(r,t,z) for _,r,t,z in events[:10]])
if __name__=='__main__':
    d=read()
    positions(d)
    echoes(d)
