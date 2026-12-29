"""Exact vocabulary correction within the units-tens-hundreds template."""
from itertools import permutations,product
from fractions import Fraction
from square import abc, U,T,H,norm,verses
ordered={norm(w) for v in verses.values() for w in v.split() if len(w)==3}
ordered={w for w in ordered if all(x in s for x,s in zip(w,(abc[:9],abc[9:18],abc[18:])))}
def compute(pool):
    total=Fraction()
    for (a,h),y in product(permutations(U,2),T):
        power=(a+2*h+y)**2
        # The decimal digits tell which values the three letters must take.
        u,t,b=power%10,(power//10%10)*10,(power//100)*100
        if u not in U or t not in T or b not in H:continue
        units='א' if u==a else 'ה' if u==h else abc[:9].replace('א','').replace('ה','')
        tens='י' if t==y else abc[10:18]
        possible={i+j+k for i,j,k in product(units,tens,abc[18:])}
        p=Fraction(len(possible & pool),len(possible))
        if (a,h,y)==(1,5,10):fixed=p
        total+=p
    return total/(9*8*9),fixed
if __name__=='__main__':
    assert compute({'אמת'})==(Fraction(1,6912),Fraction(1,32))
    print(len(ordered))
    for pool in ({'אמת'},ordered):
        p,fixed=compute(pool)
        print('unconditional',p,float(p),'fixed',fixed,float(fixed))
    print('Targets possible with fixed name:',sorted(w for w in ordered if w.startswith('א') and w[1]!='י'))
