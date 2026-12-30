"""Counterexamples and null models. Intended for exploration."""
from crown import read, books, gem, back, edge, E, ABC, norm
from scan import frames,targets
from fractions import Fraction
from collections import Counter,defaultdict
from itertools import accumulate
from math import prod

def number_checks(d):
    w=Counter(t for words in d.values() for t in words)
    print('641',[(t,w[t]) for t in w if gem(t)==641])
    sizes=Counter()
    for b,rs in books(d):
        pref=list(accumulate((sum(map(len,d[r])) for r in rs),initial=0))
        ix=set(pref)
        for a in pref:
            for n in range(600,641): sizes[n]+=a+n in ix
    print('620',sizes[620], 'range',min(sizes.values()),max(sizes.values()),'mean',sum(sizes.values())/41)
    q={(*edge(a,b),620) for a in ABC for b in ABC+''.join(E) if gem(a+b)==21}
    for s,(r,t,n,k) in targets(d,q):
        print(s,r,t,d[r][0][0]+d[t][-1][-1],n,k)

def witness(d):
    possible={edge(a,b) for a in ABC for b in ABC+''.join(E)}
    keep=[f for f in frames(d) if f[4][:2] in possible]
    assert len({f[0] for f in keep})==len(keep)
    candidates={r: {t:gem(t) for t in set(w)} for r,w in d.items()}
    ps=defaultdict(list)
    for r,i,x,y,(a,b,c),extra in keep:
        B=r.split('.')[0]
        n=len(candidates[r])
        for label,selected in [
            ('book & distinct count',[u for u in d if u.split('.')[0]==B and len(candidates[u])==n]),
            ('book & token count',[u for u in d if u.split('.')[0]==B and len(d[u])==len(d[r])]),
            ('distinct count',[u for u in d if len(candidates[u])==n]),
            ('book',[u for u in d if u.split('.')[0]==B])]:
            for mode,values in [('sum',{a+c}),('sum or difference',{a+c,abs(a-c)})]:
                k=sum(any(v in values and w not in (x,y) for w,v in candidates[u].items()) for u in selected)
                ps[label,mode].append(Fraction(k,len(selected)))
                if r=='Exod.3.14':print(r,label,mode,k,len(selected))
    for key,p in ps.items():
        print('any of 15, donors with replacement',*key,float(1-prod(1-z for z in p)))
    # Keep every witnessed context intact. Circularly shift all verse contexts together.
    # A source r is compared with the verse k positions after it in its book, wrapping at end.
    offsets=defaultdict(set)
    for book,rs in books(d):
        for r,i,x,y,(a,b,c),extra in keep:
            if r not in rs:continue
            loc=rs.index(r)
            for j,u in enumerate(rs):
                if any(w not in (x,y) and v==a+c for w,v in candidates[u].items()):
                    offsets[book].add((j-loc)%len(rs))
    print('any of 15, independent shifts per book',float(1-prod(1-Fraction(len(offsets[b]),len(rs)) for b,rs in books(d))))
    # A separate comparison with the same number of *other* word tokens as the witness pool.
    for b,rs in books(d):
        if b!='Exod':continue
        stream=[w for r in rs for w in d[r]]
        n=sum(w not in ('אהיה','אשר') for w in d['Exod.3.14'])
        at=[i for i,t in enumerate(stream) if gem(t)==641]
        starts={j for i in at for j in range(i-n+1,i+1) if 0<=j<=len(stream)-n}
        print('Exodus',n,'token windows with 641',len(starts),len(stream)-n+1)
def commission(d):
    e=[r for r in d if r.startswith('Exod.')]
    m=e.index('Exod.20.2')
    for words in ['כה תאמר','דבר אל בני ישראל','ואמרת אליהם','כה אמר','ויאמר אלהים','שלחני אליכם','לבני ישראל','אל משה']:
        def has(r):return ' '+words+' ' in ' '+' '.join(d[r])+' '
        refs=[r for r in d if has(r)]
        tor=[r for r in refs if r.split('.')[0] in ('Gen','Exod','Lev','Num','Deut')]
        ex=[e.index(r) for r in tor if r in e]
        print(words,len(refs),len(tor),len(ex),'25-verse flanks',
              [e[i] for i in ex if 0<m-i<=25],[e[i] for i in ex if 0<=i-m-16<25])
        if words=='כה תאמר':print(refs)
if __name__=='__main__':
    d=read()
    number_checks(d)
    witness(d)
    commission(d)
