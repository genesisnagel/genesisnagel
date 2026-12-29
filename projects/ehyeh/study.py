from pathlib import Path
from itertools import product, accumulate
from collections import Counter
from random import Random
from functools import lru_cache
from hashlib import sha256
src = Path(__file__).resolve().parents[1]/'tanach-balances/tanach.tsv'
print(sha256(src.read_bytes()).hexdigest())
verses = {k:v.split() for k,v in (line.split('\t') for line in src.read_text().splitlines())}
w = verses['Exod.3.14']
values = dict(zip('אבגדהוזחטיכלמנסעפצקרשת',[*range(1,10),*range(10,100,10),100,200,300,400]))
def gem(x):
    return sum(values[c] for c in x.translate(str.maketrans('ךםןףץ','כמנפצ')))
v = list(map(gem,w))
print(list(zip(w,v)),sum(v))
def score(x):
    counts=Counter(i%21 for i in accumulate(x,initial=0))
    runs=sum(n*(n-1)//2 for n in counts.values())-sum(i%21==0 for i in x)
    return runs,sum((i-j)%21==0 for i,j in zip(x[:7],reversed(x)))
target=score(v)
print(target,[(i+1,j,sum(v[i:j])) for i in range(15) for j in range(i+2,16) if sum(v[i:j])%21==0])
for fixed in (True,False):
    idx=[i for i,x in enumerate(w) if not fixed or w.count(x)==1]
    rng=Random(314)
    pool=[v[i] for i in idx]
    x=v.copy()
    hist=Counter()
    for _ in range(99999):
        rng.shuffle(pool)
        for i,j in zip(idx,pool): x[i]=j
        hist[score(x)]+=1
    for k,t in enumerate(target):
        hits=sum(n for s,n in hist.items() if s[k]>=t)
        print(fixed,k,hits,(hits+1)/100000,sum(n*s[k] for s,n in hist.items())/99999)
def patterns(x):
    for i in range(len(x)-3):
        if x[i]==x[i+2]!=x[i+1] and x[i] in x[i+3:]:
            yield x[i+3]!=x[i] and x[i+3] in x[:i] and x[i] in x[i+4:]
for name,group in [('All',verses),('Torah',dict(list(verses.items())[:list(verses).index('Josh.1.1')])),('Exodus',{k:x for k,x in verses.items() if k.startswith('Exod.')})]:
    for length in (None,15):
        rows={k:list(patterns(x)) for k,x in group.items() if length is None or len(x)==length}
        print(name,length,len(rows),sum(map(bool,rows.values())),[k for k,r in rows.items() if any(r)])
@lru_cache(None)
def ends(s):
    choices=[s[:i]+'a'+s[i+3:] for i in range(len(s)-2) if s[i:i+3]=='ara']
    return set().union(*(ends(t) for t in choices)) if choices else {s}
for n in range(11):
    assert all(len(ends(''.join(s)))==1 for s in product('ar',repeat=n))
def mul(x,y):
    return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))%2 for i,j in product(range(2),repeat=2))
a=(1,0,0,0)
assert [r for r in product(range(2),repeat=4) if mul(mul(a,r),a)==a]==[(1,*u) for u in product(range(2),repeat=3)]
assert [m for m in range(2,523) if sum(v[4:7])%m==v[12]%m]==[2,3,6,9,18,29,58,87,174,261,522]
print('Algebra checks passed')
# Post hoc contextual search. Count three successive verses within a chapter.
for scope in ('Exod','all'):
    triples=Counter()
    examples=[]
    for key,x in verses.items():
        book,ch,i=key.split('.')
        if scope!='all' and scope!=book: continue
        y,z=[verses.get(f'{book}.{ch}.{int(i)+k}') for k in (1,2)]
        if not y or not z or len(y)<2: continue
        triples['windows']+=1
        pair=y[-2:]
        def has(seq):
            return any(seq[j:j+2]==pair for j in range(len(seq)-1))
        if has(x) and has(z):
            triples['shared']+=1
            if x[-2:]!=pair and z[-2:]!=pair:
                examples.append(key)
                if any(patterns(y)): print("intersection",key)
    print(scope,triples,len(examples),examples[:20])
