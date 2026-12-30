"""T1-T3 and T5. Needs words.tsv from study VI beside argv[1]."""
import csv,re,sys,random
from collections import Counter,defaultdict
from math import comb
random.seed(1000);N=20000
L=list(csv.DictReader(open('ledger.tsv',encoding='utf8'),delimiter='\t'))
def fisher(a,b,c,d):
    n=a+b+c+d;f=lambda x:comb(a+b,x)*comb(c+d,a+c-x)/comb(n,a+c);r=range(max(0,a-d),min(a+b,a+c)+1);return sum(f(x) for x in r if f(x)<=f(a)*(1+1e-9))
def tab(L):
    t=Counter((r['gain'],r['distance']) for r in L);return t['1','1'],t['1','0'],t['0','1'],t['0','0']
t=tab(L);p1=fisher(*t);print('T1 gained: distanced/not',t[:2],'no gain:',t[2:],f'p={p1:.4f}')
import copy
worst=[]
for i in range(len(L)):
    for k in('gain','distance'):
        M=copy.deepcopy(L);M[i][k]='10'[int(M[i][k])];worst.append((fisher(*tab(M)),L[i]['who'],k))
print('  one recoding: p from %.4f to %.4f;'%(min(worst)[0],max(worst)[0]),sum(x[0]>.05 for x in worst),'of',len(worst),'single changes lose .05')
J=[r for r in L if r['who'] not in('Jonathan','Abinadab and Malchishua')];print('  Gilboa counted once:',tab(J),f'p={fisher(*tab(J)):.4f}')
V=defaultdict(list)
for w in csv.DictReader(open(sys.argv[1],encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):V[w['ref'].split('!')[0]].append(w['text'])
ch=defaultdict(list)
for v,t_ in V.items():ch[v.split(':')[0]].append(v)
words=set('הדם בדם נקי דמו דמים העון עון בדמים דמי הדמים כצדקתי בעון להנקם כפשע ופשע לפשע דם צדקתו דמך מדם מדמי לבדם מחמס'.split())
rise=[f'1SA {i}' for i in range(16,32)]+[f'2SA {i}' for i in range(1,6)];sam=[c for c in ch if c[:3] in('1SA','2SA')]
h={c:sum(w in words for v in ch[c] for w in V[v]) for c in sam};n={c:sum(len(V[v]) for v in ch[c]) for c in sam}
rate=lambda s:1000*sum(h[c] for c in s)/sum(n[c] for c in s)
rest=[c for c in sam if c not in rise];d=lambda s:rate(s)-rate([c for c in sam if c not in s]);o=d(set(rise))
p2=(1+sum(abs(d(set(random.sample(sam,len(rise)))))>=abs(o)-1e-12 for _ in range(N)))/(N+1)
print(f'T2 rise {rate(rise):.2f} per 1000, rest {rate(rest):.2f}, p={p2:.4f}; top',sorted(((h[c],c) for c in sam),reverse=True)[:6])
C=[Counter(V[v]) for v in V if v[:3]=='1CH' and int(v.split(' ')[1].split(':')[0])>=10]
def told(v):
    a=Counter(V[v]);s=sum(a.values());return max(2*sum((a&c).values())/(s+sum(c.values())) for c in C)>=.5
S=[c for c in sam if c>='1SA' and (c[:3]=='2SA' or int(c[4:])>=16)];sh={c:sum(told(v) for v in ch[c])/len(ch[c]) for c in S}
G={'1SA 25','1SA 31','2SA 3','2SA 4','2SA 11','2SA 17','2SA 18','2SA 20','2SA 21'}
av=lambda s:sum(sh[c] for c in s)/len(s);D=lambda s:av(s)-av([c for c in S if c not in s]);o=D(G)
p3=(1+sum(abs(D(set(random.sample(S,len(G)))))>=abs(o)-1e-12 for _ in range(N)))/(N+1)
print(f'T3 retold share: gain-death chapters {av(G):.2f}, others {av([c for c in S if c not in G]):.2f}, p={p3:.4f}');print('  retold at all:',{c:round(x,2) for c,x in sh.items() if x>.05})
P=sorted([(p1,'T1'),(p2,'T2'),(p3,'T3')]);m=0
for i,(p,k) in enumerate(P):m=max(m,min(1,p*(3-i)));print(f'Holm {k} {m:.4f}',end='; ')
print('\nT5 prior .5; chance of a denial if guilty .9; if innocent but accused .85; if innocent and never accused .1')
for r in(.1,.5,.9):
    q=r*.85+(1-r)*.1;print(f'  chance an innocent David was accused {r}: posterior guilt {.9/(.9+q):.2f}')
for label,rows in [('Samuel only, Gilboa once',[r for r in J if not r['ref'].startswith('1Ki')]),('Direct surrender',[dict(r,distance='0') if r['who'].startswith('Seven') else r for r in L])]:
    p=fisher(*tab(rows))
    print(label,tab(rows),p,'three-test adjustment',min(1,3*p))
