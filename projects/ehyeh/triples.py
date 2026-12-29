"""Follow-up, using independent direct substring counts and a fresh random stream."""
from expansion import *
def text(s):return s.replace(' ','').translate(str.maketrans('ךםןףץ','כמנפצ'))
def score(s):
    t=text(s)
    return len(t)-2-len({t[i:i+3] for i in range(len(t)-2)})
target=corpus['Exod.3.14']
t=text(target)
assert len(t)==60 and score(target)==10
for scope in ('all','Exod','15 words','repeated','triple'):
    group=[s for k,s in corpus.items() if k!='Exod.3.14' and len(text(s))==60 and
           {'all':True,'Exod':k.startswith('Exod.'),'15 words':len(s.split())==15,'repeated':len(s.split())-len(set(s.split()))>=3,'triple':max(Counter(s.split()).values())>=3}[scope]]
    print(scope,len(group),sum(score(s)>=10 for s in group))
print('trigrams within individual words',sum(max(0,len(w)-2) for w in words)-len({text(w)[i:i+3] for w in words for i in range(len(w)-2)}))
r=np.random.default_rng(271828)
hits=0
for _ in range(200):
    a=r.permuted(np.tile(encode(t),(10000,1)),axis=1)
    b=np.sort(a[:,:-2]*484+a[:,1:-1]*22+a[:,2:],axis=1)
    hits+=np.count_nonzero((np.diff(b,axis=1)==0).sum(1)>=10)
print(hits,2000000,(hits+1)/2000001)
