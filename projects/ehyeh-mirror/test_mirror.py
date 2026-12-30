"""Check the shuffle and exact tests against full enumeration on small cases."""
from itertools import permutations
from fractions import Fraction
from mirror import perm
from voice import test
def case(L,R):return [dict(book='x',l=(a,a),r=(b,b,'t'),echo=a==b) for a,b in zip(L,R)]
L,R='aabcd','aabdc';c=[sum(map(str.__eq__,L,p)) for p in permutations(R)]
d,_=perm(case(L,R),lambda u:0,40000);assert abs(d['p']-sum(x>=3 for x in c)/120)<.01 and abs(d['expected']-sum(c)/120)<.01
assert test({0:[2,0,0,2]})['up']==float(Fraction(1,6))
print('ok')
