"""Follow-up checks, chosen after seeing patterns.txt. argv: nouns | esther | shaddai"""
import csv,sys
from collections import Counter,defaultdict
import numpy as np
rng=np.random.default_rng(2718);mode=sys.argv[1]
W=list(csv.DictReader(open('words.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
for w in W:w['v']=w['ref'].split('!')[0];w['ch']=w['v'].split(':')[0];w['book']=w['v'][:3]
pv=lambda n,o:(1+int((np.asarray(n)>=o-1e-9).sum()))/(1+len(n))
def nb(i,d):
    j=i+d;return W[j] if 0<=j<len(W) and W[j]['v']==W[i]['v'] else None
if mode=='nouns':
    R=[]
    for i,w in enumerate(W):
        ok=w['name']=='YHWH' and w['prefix']=='' or w['name']=='Elohim' and w['state']=='absolute' and w['suffix']=='0' and w['prefix'] in('','ה')
        if ok and not any((n:=nb(i,d)) and n['name'] in('YHWH','Elohim') for d in(-1,1)) and (n:=nb(i,-1)) and n['noun']:R.append((w['name']=='YHWH',n['noun'],w['ch'],w['book']))
    def test(R,tag,by=2,N=20000):
        y=np.array([r[0] for r in R],float);kn=sorted({r[1] for r in R});cn=sorted({r[2] for r in R});gn=sorted({r[by] for r in R})
        k=np.array([kn.index(r[1]) for r in R]);c=np.array([cn.index(r[2]) for r in R]);g=np.array([gn.index(r[by]) for r in R])
        q=(np.bincount(g,y)/np.bincount(g))[g];v=np.bincount(k,q*(1-q));keep=(np.bincount(k)>=10)&(v>.5)
        M=np.zeros((len(cn),len(kn)));np.add.at(M,(c,k),y-q);M=M[:,keep]/np.sqrt(v[keep]);o=M.sum(0)
        # whole chapters flip together: one chapter = one vote, however often it repeats a phrase
        sc=np.sqrt((M**2).sum(0));S=(rng.choice([-1.,1.],(N,len(cn)))@M)/sc;t=o/sc
        print(f'{tag}: {len(R)} pairs, global chapter-vote p={pv((S**2).sum(1),(t**2).sum()):.5f}')
        nm=np.array(kn)[keep];mx=abs(S).max(1)
        for a in np.argsort(-abs(t))[:7]:print(f'   {nm[a]} chapters {int((abs(M[:,a])>1e-9).sum())} t={t[a]:+.2f} corrected p={pv(mx,abs(t[a])):.4f}')
    X=[r for r in R if r[1] not in('איש','אדני')];test(X,'within chapter, without man-of and Adonai');test(X,'within book, without man-of and Adonai',3);test([r for r in X if r[3] in {'GEN','EXO','LEV','NUM','DEU','JOS','JDG','1SA','2SA','1KI','2KI'}],'X Gen-Kings, book',3);test([r for r in X if r[3] not in {'GEN','EXO','LEV','NUM','DEU','JOS','JDG','1SA','2SA','1KI','2KI'}],'X rest, book',3);sys.exit()
    test([r for r in R if r[1]!='איש'],'within chapter, without "man of"')
    test([r for r in R if r[1]!='איש'],'within book, without "man of"',3)
    T=set('GEN EXO LEV NUM DEU JOS JDG 1SA 2SA 1KI 2KI'.split())
    test([r for r in R if r[3] in T],'Genesis-Kings, within book',3);test([r for r in R if r[3] not in T],'the rest, within book',3)
    for n in 'איש דבר הר ארון מלאך רוח בית עבד יראה'.split():
        print(n,{('YHWH' if a else 'Elohim'):(sum(r[0]==a and r[1]==n for r in R),len({r[3] for r in R if r[0]==a and r[1]==n})) for a in(True,False)},'(count, books)')
if mode=='esther':
    vs={};g=np.array([vs.setdefault(w['v'],len(vs)) for w in W]);bs={};b=np.array([bs.setdefault(w['book'],len(bs)) for w in W])
    cd=lambda c:{'י':1,'ה':2,'ו':3}.get(c,0);F=np.array([cd((w['text'] or '-')[0]) for w in W]);E=np.array([cd((w['text'] or '-')[-1]) for w in W]);same=g[3:]==g[:-3]
    def f(o):
        r=np.zeros((4,len(bs)),int);x=0
        for A in(F[o],E[o]):
            for p in((1,2,3,2),(2,3,2,1)):
                h=same.copy()
                for j in range(4):h&=A[j:len(A)-3+j]==p[j]
                r[x]=np.bincount(b[3:][h],minlength=len(bs));x+=1
        return r
    o=f(np.arange(len(W)));S=np.array([f(np.lexsort((rng.random(len(g)),g))) for _ in range(1000)])
    tot=S.sum(1);ob=o.sum(0);pb=np.array([(1+(tot[:,j]>=ob[j]).sum())/1001 for j in range(len(bs))])
    ns=np.array([[ (tot[:,j]>=tot[i,j]).mean() for j in range(len(bs))] for i in range(1000)]).min(1)
    nm=list(bs);print('most surprising books',sorted((round(float(p),4),nm[j],int(ob[j]),round(float(tot[:,j].mean()),2)) for j,p in enumerate(pb))[:5])
    print('chance some book does as well as Esther',(ns<=pb[nm.index('EST')]).mean());al=(S>0).all(1);print('books with all four kinds in the text',[nm[j] for j in range(len(bs)) if (o[:,j]>0).all()],'; Esther has all four in shuffles',al[:,nm.index('EST')].mean(),'; average number of books with all four',al.sum(1).mean())
if mode=='shaddai':
    V=defaultdict(list)
    for i,w in enumerate(W):
        if w['name'] in('El','Shaddai'):V[w['v']].append((i,w['name']))
    for v,L in V.items():
        a=[i for i,n in L if n=='El'];c=[i for i,n in L if n=='Shaddai']
        if a and c:print(v,'adjacent' if any(abs(x-y)==1 for x in a for y in c) else ('El first' if a[0]<c[0] else 'Shaddai first'),' '.join(w['text'] for w in W[max(0,a[0]-12):a[0]+14] if w['v']==v)[:110])
    print(Counter((w['name'],w['book']) for w in W if w['name'] in('Shaddai','Eloah','Elyon','Yah')).most_common(14))
