"""Standard library only. Run beside expansion.py with Python 3.12."""
from pathlib import Path
from collections import Counter
from random import Random
from itertools import permutations
from math import factorial
data=dict(row.split('\t') for row in (Path(__file__).resolve().parents[1]/'tanach-balances/tanach.tsv').read_text().splitlines())
def normalize(s):return s.translate(str.maketrans('ךםןףץ','כמנפצ'))
w=normalize(data['Exod.3.14']).split()
s=''.join(w)
def triples(s):return {s[i:i+3] for i in range(len(s)-2)}
def excess(s):return len(s)-2-len(triples(s))
def pairs(s):return Counter(zip(s,s[1:]))
def audit(words):
    inner=set().union(*(triples(x) for x in words))
    cross=set()
    text=''.join(words)
    i=0
    for word in words[:-1]:
        i+=len(word)
        for j in (i-2,i-1):
            if 0<=j<=len(text)-3:cross.add(text[j:j+3])
    return inner & cross,any(len(x)==5 and x[1:4] in cross and x[2:] in cross for x in words)
assert excess(s)==10
print('Observed',audit(w))
N=200000
rng=Random(314161)
Q={a:[] for a in set(s)}
for a,b in zip(s,s[1:]):Q[a].append(b)
Q=dict(sorted(Q.items()))
def walks():
    attempts=accepted=0
    while accepted<N:
        attempts+=1
        q={a:v.copy() for a,v in Q.items()}
        for v in q.values():rng.shuffle(v)
        path=[s[0]]
        while q[path[-1]]:path.append(q[path[-1]].pop())
        if len(path)!=len(s):continue
        assert path[-1]==s[-1]
        if accepted<100:assert pairs(path)==pairs(s)
        accepted+=1
        yield ''.join(path)
    print('attempts',attempts)
def shared():
    for _ in range(N):
        d={a:''.join(rng.sample(a,len(a))) for a in dict.fromkeys(w)}
        yield ''.join(d[a] for a in w)
for sampler in [walks,shared]:
    hist=Counter(excess(t) for t in sampler())
    hits=sum(v for k,v in hist.items() if k>=10)
    print(sampler.__name__,hist,hits,(hits+1)/(N+1),sum(k*v for k,v in hist.items())/N,flush=True)
inner=sorted(set().union(*(triples(x) for x in w)))
def bits(strings):return sum(1<<inner.index(z) for z in set(strings) if z in inner)
assert min(map(len,w))>=2
masks=[[bits([a[-2:]+b[:1],a[-1:]+b[:2]]) for b in w] for a in w]
goals={bits([x[1:4],x[2:]]) for x in w if len(x)==5}
def exact():
    h=Counter()
    both=0
    for a,b,c,d,e,f,g,i,j,k in permutations([n for n,x in enumerate(w) if w.count(x)==1]):
        mask=(masks[0][a]|masks[a][b]|masks[b][c]|masks[c][4]|masks[4][d]|
              masks[d][6]|masks[6][7]|masks[7][e]|masks[e][f]|masks[f][g]|
              masks[g][i]|masks[i][12]|masks[12][j]|masks[j][k])
        if sum(h.values())<50:
            result=audit([w[t] for t in (0,a,b,c,4,d,6,7,e,f,g,i,12,j,k)])
            assert bits(result[0])==mask and result[1]==any(mask&z==z for z in goals)
        h[mask.bit_count()]+=1
        if mask.bit_count()>=2:both+=any(mask&z==z for z in goals)
    assert sum(h.values())==factorial(10)
    print('cross',h,sum(v for k,v in h.items() if k>=2)/factorial(10),'both',both,both/factorial(10))
exact()
for match in ('letters','words','repeats'):
    rows=[normalize(v).split() for ref,v in data.items() if ref!='Exod.3.14' and len(v.replace(' ',''))==60]
    if match=='words':rows=[x for x in rows if len(x)==15]
    if match=='repeats':rows=[x for x in rows if max(Counter(x).values())>=3]
    print(match,len(rows),sum(len(audit(x)[0])>=2 for x in rows),sum(audit(x)[1] for x in rows))
