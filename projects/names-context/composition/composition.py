"""Study VII composition tests. argv: nouns | speakers | retold | predict"""
import csv,sys,re
from collections import Counter,defaultdict
from math import comb,log
from difflib import SequenceMatcher
if sys.argv[1]!='retold': import numpy as np
rng=np.random.default_rng(37) if sys.argv[1]!='retold' else None;mode=sys.argv[1];N=20000
W=list(csv.DictReader(open('../../names-tanakh/patterns/words.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
T=dict(Genesis='GEN',Exodus='EXO',Leviticus='LEV',Numbers='NUM',Deuteronomy='DEU')
S={} if mode=='retold' else {(T[r['book']],int(r['chapter']),int(r['verse'])):r for r in csv.DictReader(open('src/ps.csv'))}
for w in W:
    w['v']=w['ref'].split('!')[0];b,c=w['v'].split(' ');w['k']=(b,*map(int,c.split(':')));w['b']=b;w['c']=w['v'].split(':')[0]
pv=lambda n,o:(1+int((np.asarray(n)>=o-1e-9).sum()))/(1+len(n))
def nb(i,d):
    j=i+d;return W[j] if 0<=j<len(W) and W[j]['v']==W[i]['v'] else None
R=[]
for i,w in enumerate(W):
    if (w['name']=='YHWH' and w['prefix']=='' or w['name']=='Elohim' and w['state']=='absolute' and w['suffix']=='0' and w['prefix'] in('','ה')) and not any((n:=nb(i,d)) and n['name'] in('YHWH','Elohim') for d in(-1,1)):
        n=nb(i,-1);s=S.get(w['k'],{})
        R.append(dict(y=float(w['name']=='YHWH'),n=n['noun'] if n else '',b=w['b'],c=w['c'],k=w['k'],sp=w['speaker'],F=s.get('friedman',''),C=s.get('consensus_core',''),w=i))
late=lambda r:r['b'] in('LEV','NUM','DEU') or r['b']=='EXO' and r['k'][1:]>(6,3)
torah=set(T.values())
ix=lambda x:np.unique(np.array(x),return_inverse=True)[1]
def shuf(g):return np.lexsort((rng.random(len(g)),g))
def noun(R,by,tag):
    R=sorted([r for r in R if r['n']],key=by);y=np.array([r['y'] for r in R]);g=ix([by(r) for r in R]);nm,k=np.unique([r['n'] for r in R],return_inverse=True);c=ix([r['c'] for r in R])
    q=(np.bincount(g,y)/np.bincount(g))[g];v=np.bincount(k,q*(1-q));keep=(np.bincount(k)>=10)&(v>.5);d=y-q
    if not keep.any():print(tag,len(R),'pairs, too little variation');return 1
    f=lambda d:(np.bincount(k,d,len(nm))[keep]**2/v[keep]).sum()
    a=pv([f(d[shuf(g)]) for _ in range(N)],f(d))
    M=np.zeros((c.max()+1,len(nm)));np.add.at(M,(c,k),d);M=M[:,keep];sd=np.sqrt((M**2).sum(0))+1e-12
    b=pv((((rng.choice([-1.,1.],(N,len(M)))@M)/sd)**2).sum(1),((M.sum(0)/sd)**2).sum())
    z=M.sum(0)/np.sqrt(v[keep]);o=np.argsort(-abs(z))[:4]
    print(f'{tag}: {len(R)} pairs, YHWH {int(y.sum())} Elohim {int(len(y)-y.sum())}, {keep.sum()} nouns, shuffle p={a:.5f}, chapter p={b:.5f};',' '.join(f'{nm[keep][j]}{z[j]:+.1f}' for j in o));return max(a,b)
if mode=='nouns':
    p1=noun([r for r in R if late(r) and r['F']],lambda r:r['b']+r['F'],'Q1 Torah after Ex 6:3, book x Friedman source')
    noun([r for r in R if late(r) and r['C']],lambda r:r['b']+r['C'],'   same, verses where both divisions agree')
    noun([r for r in R if r['b'] in torah and not late(r) and r['F']],lambda r:r['F'],'   Genesis-Ex 6:3 inside source (circular zone)')
    p2=noun([r for r in R if r['b'] not in torah],lambda r:r['b'],'Q2 outside the Torah, by book')
    noun([r for r in R if r['b'] not in torah and r['n']!='איש'],lambda r:r['b'],'   same, without "man of"')
    print('RAW',p1,p2)
    for l,h in((0,'before'),(1,'after')):
        for s in('J','E','P','D'):
            x=[r['y'] for r in R if r['b'] in torah and late(r)==l and r['C']==s]
            if x:print(f'   {s} {h} Ex 6:3: YHWH {int(sum(x))} Elohim {int(len(x)-sum(x))}',end=';')
    print()
if mode=='speakers':
    pat=r'Abimelech|Achish|Araunah|^Balaam|Balak|Ben-Hadad|Cyrus|Doeg|Egyptian|Gibeonites|Hazael|Hiram|Ittai|Jethro|Laban|Midianite|Moabites|Naaman|Nebuzaradan|Neco|Pharaoh|Philistine|Rabshakeh|Rahab|^Ruth|Syria|king of Nineveh|magicians|nations|queen of Sheba|sailors|captain.*'
    pat=pat.replace('|captain.*','')
    # fixed from names alone; ambiguous cases (Job and friends, unnamed enemies, captains) left out of both groups
    amb=r'^Job|Eliphaz|Bildad|Zophar|Elihu|enem|captain|foreigner|messengers|person who told king'
    Q=[r for r in R if r['sp'] and r['sp']!='God' and not re.search(amb,r['sp'])];Q.sort(key=lambda r:r['b'])
    for lab,U in(('Q3 all',Q),('   without Balaam',[r for r in Q if not r['sp'].startswith('Balaam')]),('   outside Genesis',[r for r in Q if r['b']!='GEN'])):
        y=np.array([r['y'] for r in U]);s=np.array([bool(re.search(pat,r['sp'])) for r in U],float);g=ix([r['b'] for r in U]);sp=ix([r['sp']+r['b'] for r in U])
        d=y-(np.bincount(g,y)/np.bincount(g))[g];ss=s-(np.bincount(g,s)/np.bincount(g))[g];o=(d*ss).sum();a=pv([abs((d[shuf(g)]*ss).sum()) for _ in range(N)],abs(o))
        u=np.bincount(sp,d*ss);b=pv(abs(rng.choice([-1.,1.],(N,len(u)))@u),abs(o))
        print(f'{lab}: foreign YHWH {int(y[s==1].sum())} Elohim {int((1-y)[s==1].sum())}; Israelite {int(y[s==0].sum())}/{int((1-y)[s==0].sum())}; YHWH excess {(d*s).sum():+.1f}; shuffle p={a:.5f}, speaker p={b:.5f}; RAW {max(a,b)}')
if mode=='retold':
    def fr(i):
        w=W[i];return w['name']=='YHWH' or w['name']=='Elohim' and w['state']=='absolute' and w['suffix']=='0'
    free={id(W[i]) for i in range(len(W)) if fr(i) and not any((n:=nb(i,d)) and n['name'] in('YHWH','Elohim') for d in(-1,1))}
    V=defaultdict(list)
    for w in W:V[w['k']].append(w)
    old={k:x for k,x in V.items() if k[0] in('1SA','2SA','1KI','2KI')};inv=defaultdict(set);tok={}
    def t(x):return ['@' if w['name'] in('YHWH','Elohim','Adonai') else w['text'] for w in x if w['text']!='ה']
    for k,x in V.items():tok[k]=t(x)
    for k in old:
        for a in set(tok[k]):inv[a].add(k)
    nm=lambda x:[w for w in x if w['text']!='ה'];ch=[];same=Counter();pairs=0
    for k in V:
        if k[0] not in('1CH','2CH'):continue
        a=Counter(tok[k]);c=Counter()
        for q in a:
            if len(inv[q])<400:c.update(sorted(inv[q]))
        best=max(((2*sum((a&Counter(tok[j])).values())/(len(tok[k])+len(tok[j])),j) for j,_ in c.most_common(15)),default=(0,None))
        if best[0]<.5:continue
        pairs+=1;A=nm(V[best[1]]);B=nm(V[k])
        for m in SequenceMatcher(None,t(A),t(B),False).get_matching_blocks():
            for z in range(m.size):
                p,q=A[m.a+z],B[m.b+z]
                if id(p) in free and id(q) in free:
                    if p['name']==q['name']:same[p['name']]+=1
                    else:ch.append((p['name'],best[1],k,A[m.a+z-1]['text'] if m.a+z else '-'))
    c=Counter(x[0] for x in ch);n=len(ch);h=c['YHWH'];p=sum(comb(n,j) for j in range(n+1) if comb(n,j)<=comb(n,h))/2**n if n else 1
    print(f'Q4 {pairs} verse pairs; kept {dict(same)}; YHWH->Elohim {h}; Elohim->YHWH {n-h}; exact p={p:.3g}; chapters {len({(x[2][0],x[2][1]) for x in ch})}; RAW {p}')
    print('   word before the swapped name:',Counter(x[3] for x in ch if x[0]=='YHWH').most_common(8));print('   examples',[(x[1],x[2]) for x in ch if x[0]=='YHWH'][:4],'reverse',[(x[1],x[2]) for x in ch if x[0]!='YHWH'][:3])
if mode=='predict':
    def cv(Q,feats,rep=20):
        L=[]
        for _ in range(rep):
            cs=sorted({r['c'] for r in Q});f=dict(zip(cs,rng.permutation(len(cs))%10));l=0
            for h in range(10):
                tr=[r for r in Q if f[r['c']]!=h];te=[r for r in Q if f[r['c']]==h];base=sum(r['y'] for r in tr)/len(tr);lo=lambda p:log(p/(1-p));H=[]
                for fe in feats:
                    a,b=Counter(),Counter()
                    for r in tr:a[fe(r)]+=r['y'];b[fe(r)]+=1
                    H.append((fe,a,b))
                for r in te:
                    z=lo(base)
                    for fe,a,b in H:k=fe(r);z+=lo((a[k]+4*base)/(b[k]+4))-lo(base)
                    p=min(max(1/(1+np.exp(-z)),1e-6),1-1e-6);l-=log(p if r['y'] else 1-p)
            L.append(l/len(Q))
        return np.mean(L)
    bk,no,so=(lambda r:r['b']),(lambda r:r['n']),(lambda r:r['F'])
    A=[r for r in R if r['b'] in torah and r['F']]
    for tag,Q,M in(('Whole Tanakh',R,dict(book=[bk],noun=[no],book_noun=[bk,no])),('Torah',A,dict(book=[bk],source=[so],noun=[no],source_noun=[so,no])),('Torah after Ex 6:3',[r for r in A if late(r)],dict(book=[bk],source=[so],noun=[no],source_noun=[so,no]))):
        z=cv(Q,[]);print(tag,len(Q),{k:f'{100*(1-cv(Q,f)/z):+.1f}%' for k,f in M.items()})
if mode=='retold':
    votes=Counter()
    for name,oldref,newref,_ in ch:
        votes[newref[:2]]+=1 if name=='YHWH' else -1
        print(name,*oldref,*newref)
    a=sum(v>0 for v in votes.values());b=sum(v<0 for v in votes.values())
    print(a,b,2*sum(comb(a+b,j) for j in range(min(a,b)+1))/2**(a+b))
