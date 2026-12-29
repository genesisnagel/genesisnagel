"""Independent checks of the three principal counts."""
from fractions import Fraction
from context import *
from square import solutions
assert len(list(solutions()))==3
assert len(verses)==23213
x=verses['Exod.3.14'].split()
assert len(x)==15 and sum(map(len,x))==60 and sum(map(len,x[:4]))==15 and sum(map(len,x[:7]))==26
assert all('כאשר הייתי עם משה אהיה עמך' in verses[k] for k in ['Josh.1.5','Josh.3.7'])
for k in (13,14,15):assert 'שלחני אליכם' in verses[f'Exod.3.{k}']
m=analyze()
assert {k for k,v in m.items() if v[1]}=={'Deut','Josh','Judg','2Sam'}
assert [m[k] for k in ['Deut','Josh','Judg','2Sam']]==[[31,1,1,1],[21,2,2,2],[46,1,2,1],[56,1,4,0]]
# Exactly four (one failure), or all five.
a,b,c,d=Fraction(1,31),Fraction(1,210),Fraction(2,46),Fraction(4,56)
p=a*b*c*(1-d)+b*c*d*(1-a)+a*b*d*(1-c)+a*c*d*Fraction(38,210)+a*b*c*d
assert p==test(m)==Fraction(26,524055)
print('Exact association and square checks passed')
