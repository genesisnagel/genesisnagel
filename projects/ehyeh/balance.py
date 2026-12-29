"""Independent checks of Arch Nagel's hand derivation."""
from combinations_study import *
from itertools import permutations
from collections import Counter
from fractions import Fraction
def B(s):
    return sum((-1)**i*value(tables['standard'],c) for i,c in enumerate(s))
a,b,c=words[-3:]
print([(s,B(s)) for s in dict.fromkeys(words)])
assert [x for x,y in combinations(dict.fromkeys(words),2) if B(x)==B(y)]==[a]
assert B(a)==B(c)==1 and B(a+b+c)==B(b)==238
def dist(s):return Counter(B(''.join(p)) for p in set(permutations(s)))
x,y=dist(a),dist(c)
print(x,y)
den=sum(x.values())*sum(y.values())
print('both one',Fraction(x[1]*y[1],den),'any equality',Fraction(sum(x[i]*y[i] for i in x),den))
assert den==1440 and x[1]*y[1]==48
print('verses with Ehyeh and last word balance one', [k for k,s in corpus.items() if a in s.split() and B(s.split()[-1])==1])
print('all with last balance one',sum(B(s.split()[-1])==1 for s in corpus.values()))
