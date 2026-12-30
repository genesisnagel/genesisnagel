"""Two boundary readings and a length. All searches use the same consonantal text."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations, groupby, accumulate
from pathlib import Path
from math import factorial, prod

ABC = 'אבגדהוזחטיכלמנסעפצקרשת'
V = dict(zip(ABC, [*range(1,10),*range(10,100,10),100,200,300,400]))
F = dict(zip('ךםןףץ','כמנפצ'))
E = dict(zip(F,range(500,1000,100)))
R = dict(zip(ABC, ABC[::-1]))
def norm(s):
    return ''.join(F.get(c,c) for c in s)
def gem(s):
    return sum(V[c] for c in norm(s))
def mirror(s):
    return ''.join(R[c] for c in norm(s))
def back(s):
    return gem(mirror(s))
def edge(a,b):
    return gem(a+b),gem(a)+E.get(b,gem(b))
def read():
    p = Path(__file__).resolve().parents[1]/'tanach-balances'/'tanach.tsv'
    return {ref:line.split() for ref,line in (row.split('\t') for row in p.read_text(encoding='utf8').splitlines())}
def books(d):
    for b,refs in groupby(d,lambda r:r.split('.')[0]):
        yield b,list(refs)
def segment(words):
    return (*edge(words[0][0],words[-1][-1]),sum(map(len,words)))
def section(d,b,i,j):
    return sum((d[f'{b}.{k}'] for k in range(i,j+1)),[])
def inv(words):
    four=list(combinations_with_replacement(ABC,4))
    for g,a in [(21,None),(None,620),(21,620)]:
        bags=[''.join(t) for t in four if (g is None or gem(t)==g) and (a is None or back(t)==a)]
        n=sum(factorial(4)//prod(factorial(k) for k in Counter(t).values()) for t in bags)
        hits=sorted(w for w in words if len(w)==4 and (g is None or gem(w)==g) and (a is None or back(w)==a))
        print('values',g,a,'bags',len(bags),'strings',n,'types',len(hits),'tokens',sum(words[w] for w in hits), hits if len(hits)<32 else '')
    print('permutations',[(s,words[s]) for s in sorted(set(map(''.join,permutations('אהיה'))))])
    print('all lengths',[(w,words[w]) for w in words if gem(w)==21 and back(w)==620])
def table():
    for k,names in zip('כתר חכמה בינה חסד גבורה תפארת נצח הוד יסוד מלכות'.split(),
        ['אהיה','יה','יהוה','אל','אלהים','יהוה','צבאות יהוהצבאות','צבאות אלהיםצבאות','שדי אלחי','אדני']):
        for x in names.split():
            print(k,gem(k),x,mirror(x),back(x))
def main():
    d=read()
    w=Counter(t for row in d.values() for t in row)
    print(len(d),len(w),sum(w.values()),sum(len(x)*n for x,n in w.items()))
    for b,i,j in [('Exod.20',2,17),('Deut.5',6,21),('Exod.3',14,14)]:
        s=section(d,b,i,j)
        print(b,s[0],s[-1],len(s),segment(s))
    print('verse words')
    for x in dict.fromkeys(d['Exod.3.14']):
        print(x,gem(x),mirror(x),back(x))
    inv(w)
    table()
if __name__=='__main__':
    main()
