"""Exhaustive tier test and vocabulary control. Standard library."""
from itertools import permutations,product
from collections import Counter
from random import Random
from context import verses
abc='אבגדהוזחטיכלמנסעפצקרשת'
def norm(s):return s.translate(str.maketrans('ךםןףץ','כמנפצ'))
U,T,H=range(1,10),range(10,100,10),range(100,500,100)
def solutions():
    for (a,h),(i,m),t in product(permutations(U,2),permutations(T,2),H):
        s=a+2*h+i
        if s*s==a+m+t:yield s,s*s,a,h,i,m,t
def main():
    hits=sorted(solutions())
    print('solutions',hits)
    assert len(hits)==3
    # Second derivation, decompose the decimal digits of the square.
    check=[]
    for s in range(11,23):
        a,m,t=s*s%10,s*s//10%10*10,s*s//100*100
        for h in U:
            i=s-a-2*h
            if a in U and h!=a and i in T and m in T and m!=i and t in H:
                check.append((s,s*s,a,h,i,m,t))
    assert hits==check
    assert sum(r[2:5]==(1,5,10) for r in hits)==1
    print('fixed name',1,'of',8*4)
    lex=sorted({norm(x) for s in verses.values() for x in s.split() if len(x)==3})
    tier=[x for x in lex if all(c in a for c,a in zip(x,(abc[:9],abc[9:18],abc[18:])))]
    def sig(x):return tuple(sorted(abc.index(c) for c in x))
    vals=list(U)+list(T)+list(H)
    print('lexicon',len(lex),'tier',len(tier))
    print('441', [x for x in lex if sum(vals[j] for j in sig(x))==441])
    # For each attainable square, list all multisets of three values that sum to it.
    from itertools import combinations_with_replacement
    combos={s:[c for c in combinations_with_replacement(range(22),3) if sum(vals[i] for i in c)==s*s] for s in range(1,35)}
    targets=[{sig(x) for x in L} for L in (tier,lex)]
    rng=Random(3314)
    counts=Counter()
    for _ in range(200000):
        # inverse maps a numerical rank to the index of the letter that has it
        inv=sum((rng.sample(r,len(r)) for r in (range(9),range(9,18),range(18,22))),[])
        s=vals[inv.index(0)]+2*vals[inv.index(4)]+vals[inv.index(9)]
        if s>34:continue
        options={tuple(sorted(inv[i] for i in c)) for c in combos[s]}
        for j,pool in enumerate(targets):counts[j]+=bool(options & pool)
        counts[2]+=sig('אמת') in options
    print('of 200000 tier targets, all targets, truth',counts[0],counts[1],counts[2])
if __name__=='__main__':main()
