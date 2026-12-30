"""All planned tests. Reads words.tsv, writes patterns.txt to stdout."""
import csv,sys
from collections import Counter,defaultdict
from math import comb,log
import numpy as np
rng=np.random.default_rng(314)
W=list(csv.DictReader(open('words.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
for w in W:
    b,c=w['ref'].split(' ');w['book']=b;w['ch']=b+' '+c.split(':')[0];w['v']=w['ref'].split('!')[0]
N=20000
def codes(x):
    d={};return np.array([d.setdefault(i,len(d)) for i in x]),d
def pv(null,obs):return (1+int((np.asarray(null)>=obs-1e-9).sum()))/(1+len(null))
def shuffler(g):
    """permute positions inside groups g (sorted contiguous codes)"""
    def f():return np.lexsort((rng.random(len(g)),g))
    return f
def bare(i):
    w=W[i]
    if w['name']=='YHWH':return w['prefix']==''
    return w['name']=='Elohim' and w['state']=='absolute' and w['suffix']=='0' and w['prefix'] in('','ה')
def nb(i,d):
    j=i+d;return W[j] if 0<=j<len(W) and W[j]['v']==W[i]['v'] else None
B=[i for i in range(len(W)) if bare(i)]
B=[i for i in B if not any((n:=nb(i,d)) and n['name'] in('YHWH','Elohim') for d in(-1,1))]
print('bare, free-standing',Counter(W[i]['name'] for i in B))
P={}
# ---------- P1 P2
def speaker(tag,cls):
    R=[(i,cls(W[i]['speaker'])) for i in B];R=[(i,c) for i,c in R if c is not None]
    y=np.array([W[i]['name']=='YHWH' for i,_ in R],float);s=np.array([c for _,c in R],float)
    ch,_=codes([W[i]['ch'] for i,_ in R]);bk,_=codes([W[i]['book'] for i,_ in R])
    print(f'\n{tag}');
    for k in(1,0):print('  class',k,'YHWH',int(y[s==k].sum()),'Elohim',int((1-y)[s==k].sum()),f'share {y[s==k].mean():.3f}')
    def res(g):
        n=np.bincount(g);yy=y-(np.bincount(g,y)/n)[g];ss=s-(np.bincount(g,s)/n)[g];return yy,ss
    yb,sb=res(bk);u=np.bincount(ch,yb*sb);obs=u.sum()
    sg=rng.choice([-1.,1.],(N,len(u)))@u;pf=pv(abs(sg),abs(obs))
    yc,sc=res(ch);o=(y*sc).sum();sh=shuffler(ch);pc=pv([abs((y[sh()]*sc).sum()) for _ in range(N)],abs(o))
    n=np.bincount(bk);print(f'  within-book excess of YHWH in class 1: {obs:+.1f}; within-chapter {o:+.1f}; chapter flip p={pf:.5f}; within-chapter p={pc:.5f}')
    a=np.zeros(4)
    num=den=0
    for g in range(ch.max()+1):
        m=ch==g;t=m.sum();num+=(y[m]*s[m]).sum()*((1-y[m])*(1-s[m])).sum()/t;den+=((1-y[m])*s[m]).sum()*(y[m]*(1-s[m])).sum()/t
    print(f'  odds ratio inside chapters {num/den:.2f}')
    P[tag]=max(pf,pc)
speaker('P1 God speaking (1) vs humans speaking (0)',lambda s:None if not s else int(s=='God'))
speaker('P2 narrator (1) vs humans speaking (0)',lambda s:None if s=='God' else int(s==''))
# ---------- P3 P4
TORAHFP=set('GEN EXO LEV NUM DEU JOS JDG 1SA 2SA 1KI 2KI'.split())
def word(tag,key,mn=10):
    R=[]
    for i in B:
        d=-1;n=nb(i,-1)
        if W[i]['name']=='Elohim' and W[i]['prefix']=='' and n and n['text']=='ה':n=nb(i,-2)
        if n and n[key]:R.append((i,n[key]))
    y=np.array([W[i]['name']=='YHWH' for i,_ in R],float);k,d=codes([a for _,a in R]);ch,_=codes([W[i]['ch'] for i,_ in R]);nm=list(d)
    order=np.argsort(ch,kind='stable');y,k,ch=y[order],k[order],ch[order];idx=[R[j][0] for j in order]
    n=np.bincount(k);e=np.bincount(k,(np.bincount(ch,y)/np.bincount(ch))[ch])
    q=(np.bincount(ch,y)/np.bincount(ch))[ch];v=np.bincount(k,q*(1-q))
    keep=(n>=mn)&(v>0.5)
    def z(yy):return (np.bincount(k,yy,len(n))-e)[keep]/np.sqrt(v[keep])
    o=z(y);sh=shuffler(ch);S=np.array([z(y[sh()]) for _ in range(N)])
    p=pv((S**2).sum(1),(o**2).sum());P[tag]=p;mx=abs(S).max(1)
    print(f'\n{tag}: {len(y)} pairs, {int(keep.sum())} words tested, global p={p:.5f}')
    kk=np.where(keep)[0]
    old=np.array([W[i]['book'] in TORAHFP for i in idx])
    for a in np.argsort(-abs(o))[:9]:
        g=kk[a];m=k==g
        half=[f'{(y[m&h]).sum()-q[m&h].sum():+.1f}' for h in(old,~old)]
        print(f'  {nm[g]}: YHWH {int(y[m].sum())}, Elohim {int((1-y[m]).sum())}, YHWH expected {e[g]:.1f}, corrected p={pv(mx,abs(o[a])):.4f}, excess Gen-Kings/rest {half}')
word('P3 verb before the name','verb');word('P4 noun before the name','noun')
# ---------- P5
V=defaultdict(list)
for i,w in enumerate(W):
    if w['name']:V[w['v']].append((i,w['name'],w))
def binom2(k,n):
    t=sum(comb(n,j) for j in range(n+1) if comb(n,j)<=comb(n,k));return t/2**n
def order(a,b,wide=False):
    f=s=0
    for v,L in V.items():
        A=[i for i,n,w in L if n==a];C=[i for i,n,w in L if n==b and (wide or w['state']=='absolute' and w['suffix']=='0')]
        if A and C and not any(abs(x-y)==1 for x in A for y in C):f+=A[0]<C[0];s+=C[0]<A[0]
    return f,s
f,s=order('YHWH','Elohim');P['P5 order']=binom2(f,f+s);print(f"\nP5 YHWH first {f}, Elohim (absolute) first {s}, p={P['P5 order']:.3g}")
NM=['YHWH','Elohim','El','Eloah','Shaddai','Elyon','Adonai','Yah']
print('  all pairs, any form, not adjacent, 10+ verses')
for x in range(8):
    for y in range(x+1,8):
        f,s=order(NM[x],NM[y],True)
        if f+s>=10:print(f'   {NM[x]} first {f}, {NM[y]} first {s}, p={binom2(f,f+s):.2g}')
# ---------- P6
cnt=[Counter(w['ch'] for w in W if w['name']==n) for n in('YHWH','Elohim')]
H=Counter(v for c in cnt for v in c.values());a=sum(H[j] for j in range(7,200,7));b=sum(H[j-1]+H[j+1] for j in range(7,200,7))
n=a+b;pt=[comb(n,j)*(1/3)**j*(2/3)**(n-j) for j in range(n+1)];P['P6 sevens']=min(1,sum(x for x in pt if x<=pt[a]*(1+1e-9)))
print(f"\nP6 chapters at a multiple of 7: {a}; one off: {b}; expected {n/3:.1f}; p={P['P6 sevens']:.3f}; 6/7/8 = {H[6]}/{H[7]}/{H[8]}")
# ---------- P7
bk=defaultdict(list)
for w in W:bk[w['book']].append(bool(w['name']))
L=len(bk['EST']);z=t=0;by=Counter();mn=[]
for b,x in bk.items():
    if b=='EST' or len(x)<L:continue
    c=np.concatenate([[0],np.cumsum(x)]);d=c[L:]-c[:-L];t+=len(d);z+=int((d==0).sum());by[b]=int((d==0).sum());mn.append((int(d.min()),b))
print(f'\nP7 Esther {L} words, {sum(bk["EST"])} names. Windows of that length elsewhere {t}, empty {z}. Lowest counts {sorted(mn)[:5]}')
print('  books with fewest names:',sorted((sum(x),b,len(x)) for b,x in bk.items())[:6])
run=[];best=0
for b,x in bk.items():
    r=0;m=0
    for y in x:
        r=0 if y else r+1;m=max(m,r)
    run.append((m,b))
print('  longest nameless runs in words',sorted(run)[::-1][:6])
# ---------- P8 P9
def acro(M,n):
    vs,_=codes([w['v'] for w in M]);T=[w['text'] or '-' for w in M];lt=lambda s:np.array([{'י':1,'ה':2,'ו':3}.get(c,0) for c in s])
    F=lt([t[0] for t in T]);E=lt([t[-1] for t in T]);same=vs[3:]==vs[:-3]
    def hits(o):
        r=[]
        for A in(F[o],E[o]):
            for pat in((1,2,3,2),(2,3,2,1)):
                h=same.copy()
                for j in range(4):h&=A[j:len(A)-3+j]==pat[j]
                r.append(h)
        return r
    h0=hits(np.arange(len(M)));o=[int(h.sum()) for h in h0];sh=shuffler(vs);nul=np.array([sum(int(h.sum()) for h in hits(sh())) for _ in range(n)])
    return o,nul,[[M[i]['ref'] for i in np.where(h)[0]] for h in h0]
o,nu,r=acro([w for w in W if w['book']=='EST'],20000);P['P8 Esther acrostic']=pv(nu,sum(o));print(f"\nP8 Esther acrostics first/forward, first/back, last/forward, last/back {o} {r}; expected {nu.mean():.2f}; p={P['P8 Esther acrostic']:.4f}")
o,nu,r=acro(W,2000);P['P9 Tanakh acrostic']=min(1,2*min(pv(nu,sum(o)),pv(-nu,-sum(o))));print(f"P9 Tanakh {o} total {sum(o)}, expected {nu.mean():.1f} sd {nu.std():.1f}; two-sided p={P['P9 Tanakh acrostic']:.4f}")
hb=Counter(x.split()[0] for q in r for x in q);print('  rate per 1000 words by book, top:',sorted(((round(1000*hb[b]/len(bk[b]),2),b,hb[b]) for b in bk),reverse=True)[:8])
# ---------- controls
ps=[(int(k.split()[1]),) for k in cnt[0]|cnt[1] if k.startswith('PSA ')]
c=np.array([[sum(1 for i in B if W[i]['ch']==f'PSA {j}' and W[i]['name']==n) for n in('YHWH','Elohim')] for j in range(1,151)],float)
def scan(c):
    S=np.vstack([[0,0],np.cumsum(c,0)]);T=S[-1];best=(0,)
    d=S[None]-S[:,None];y,e=d[...,0],d[...,1];iu=np.triu(np.ones((151,151),bool),5)
    def ll(a,b):
        t=a+b
        with np.errstate(divide='ignore',invalid='ignore'):return np.nan_to_num(a*np.log(a/t))+np.nan_to_num(b*np.log(b/t))
    l=np.where(iu,ll(y,e)+ll(T[0]-y,T[1]-e)-ll(*T),0);k=np.unravel_index(l.argmax(),l.shape);return l.max(),k[0]+1,k[1]
o=scan(c);nu=[scan(c[rng.permutation(150)])[0] for _ in range(2000)];print(f'\nC1 Psalms: strongest block {o[1]}-{o[2]}, p={pv(nu,o[0]):.4f}; inside {c[o[1]-1:o[2]].sum(0)}, outside {c.sum(0)-c[o[1]-1:o[2]].sum(0)}')
y=np.array([W[i]['name']=='YHWH' for i in B]);ch,_=codes([W[i]['ch'] for i in B]);same=ch[1:]==ch[:-1];f=lambda y:int(((y[1:]!=y[:-1])&same).sum());sh=shuffler(ch);nu=np.array([f(y[sh()]) for _ in range(5000)])
print(f'C2 switches inside chapters {f(y)}, expected {nu.mean():.1f}, p={pv(-nu,-f(y)):.4f}')
print('\nHolm');prev=0;m=len(P)
for j,(k,p) in enumerate(sorted(P.items(),key=lambda t:t[1])):prev=max(prev,min(1,p*(m-j)));print(f'  {k}: raw {p:.3g}, corrected {prev:.3g}')
# descriptive
print('\nI am + name, by speaker');q=Counter()
for i,w in enumerate(W):
    if w['name'] and (n:=nb(i,-1)) and n['text'] in('אני','אנכי','ואני','ואנכי'):q[(w['name'],'God' if w['speaker']=='God' else w['speaker'] or 'narrator')]+=1
print(q.most_common(14))
