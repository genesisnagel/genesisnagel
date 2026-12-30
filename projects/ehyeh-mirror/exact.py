"""Exact version of the main shuffle test, by rook polynomials. argv: WLC xml folder."""
import sys
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import permutations
from math import comb,factorial
from mirror import units,key
def matches(L,R):
    """P(k positions agree) when R is shuffled uniformly against L."""
    n=len(L);a,b=Counter(L),Counter(R);rook=[1]
    for x in a:
        m=min(a[x],b[x]);p=[comb(a[x],j)*comb(b[x],j)*factorial(j) for j in range(m+1)];q=[0]*(len(rook)+m)
        for i,u in enumerate(rook):
            for j,v in enumerate(p):q[i+j]+=u*v
        rook=q
    w=[r*factorial(n-j) for j,r in enumerate(rook)]
    return [F(sum((-1)**(j-k)*comb(j,k)*w[j] for j in range(k,len(w))),factorial(n)) for k in range(len(w))]
def tail(U,strata):
    g=defaultdict(list)
    for u in U:g[strata(u)].append(u)
    d=[1.0]
    for q in g.values():
        p=[float(x) for x in matches([u['l'][1] for u in q],[u['r'][1] for u in q])];z=[0.0]*(len(d)+len(p)-1)
        for i,x in enumerate(d):
            for j,y in enumerate(p):z[i+j]+=x*y
        d=z
    obs=sum(u['echo'] for u in U);return obs,sum(k*x for k,x in enumerate(d)),sum(d),sum(d[obs:])
def main():
    L,R='aabcd','aabdc';c=Counter(sum(map(str.__eq__,L,p)) for p in permutations(R))
    assert matches(L,R)==[F(c[k],120) for k in range(len(matches(L,R)))]
    U=[u for u in units(sys.argv[1]) if u['book']!='Exod']
    print('observed %d expected %.4f total probability %.12f upper tail %.4g'%tail(U,key))
if __name__=='__main__':main()
