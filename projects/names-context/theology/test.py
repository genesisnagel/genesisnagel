"""Run with path to Paper VI patterns directory after its extraction."""
import math,random,sys,csv,itertools,re
from collections import defaultdict,Counter
from pathlib import Path
root=Path(sys.argv[1])
themes={a:set(map(int,b)) for a,*b in (l.split()[1:] for l in Path('PLAN.md').read_text().splitlines() if l.startswith('* '))}
marks=defaultdict(set)
for line in open(root/'src/macula.tsv'):
 f=line.split('\t',7)
 num=int(re.sub('[^0-9]','',f[6]) or 0)
 for t,s in themes.items():
  if num in s: marks[f[1]].add(t)
rows=[]
for ref,it in itertools.groupby(csv.DictReader(open(root/'words.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE),lambda w:w['ref'].split('!')[0]):
 a=list(it); options=[]
 for i,w in enumerate(a):
  y=w['name']=='YHWH'
  if not (y and not w['prefix'] or w['name']=='Elohim' and w['state']=='absolute' and w['suffix']=='0' and w['prefix'] in ('','ה')):continue
  if any(x['name'] in ('YHWH','Elohim') for x in a[max(0,i-1):i]+a[i+1:i+2]):continue
  j=i-1
  if not y and not w['prefix'] and j>=0 and a[j]['text']=='ה':j-=1
  k=a[j]['noun'] if j>=0 else ''
  options.append((y,k,j))
 if len({o[0] for o in options})!=1:continue
 y,k,j=options[0]
 profile=frozenset().union(*(marks.get(x['ref'],()) for h,x in enumerate(a) if not k or h!=j))
 rows.append((ref.split(':')[0],k,profile,int(y)))
def group(data,key):
 g=defaultdict(list)
 for ch,k,p,y in data:g[key(ch,k,p)].append((k,p,y))
 return g.values()
C=math.comb
def exact(data,key):
 groups=group(data,key)
 print(len(data),'verses, YHWH',sum(x[-1] for x in data))
 for t in themes:
  d=[1.];obs=total=count=0;exp=0.
  for a in groups:
   n=len(a);m=sum(y for k,p,y in a);b=[y for k,p,y in a if t in p];r=len(b)
   if not (0<m<n and 0<r<n):continue
   count+=1;obs+=sum(b);total+=r;exp+=m*r/n
   new=[0.]*(len(d)+r)
   for i in range(r+1):
    pr=C(m,i)*C(n-m,r-i)/C(n,r)
    for j,v in enumerate(d):new[i+j]+=v*pr
   d=new
  pv=min(1,2*sum(d[:obs+1]),2*sum(d[obs:]))
  print(t,count,obs,total,round(exp,2),f'{pv:.5g}',f'{min(1,pv*12):.5g}' if count else 'NA')
def shuffle(data,key):
 rng=random.Random(718)
 n,e,v,o=Counter(),Counter(),Counter(),Counter()
 mixed=[]
 for a in group(data,key):
  m=sum(y for k,p,y in a);q=m/len(a)
  for k,p,y in a:n[k]+=1;v[k]+=q*(1-q)
  if 0<q<1:
   mixed.append(([k for k,p,y in a],m))
   for k,p,y in a:e[k]+=q;o[k]+=y
 keys=[k for k in n if n[k]>=10 and v[k]>.5]
 def score(b):return sum((b[k]-e[k])**2/v[k] for k in keys)
 hits=0
 for _ in range(9999):
  b=Counter()
  for ks,m in mixed:b.update(rng.sample(ks,m))
  hits+=score(b)>=score(o)-1e-9
 print('noun shuffle',len(mixed),len(keys),round(score(o),3),hits,(hits+1)/10000)
chapter=lambda c,k,p:c
noun=lambda c,k,p:(c.split()[0],k)
def torah(x):return x[0].split()[0] in 'GEN EXO LEV NUM DEU'.split()
for label,data in [('all',rows),('Torah',list(filter(torah,rows))),('rest',list(itertools.filterfalse(torah,rows)))]:
 print(label)
 exact(data,chapter)
 subset=[x for x in data if x[1]]
 exact(subset,noun)
 if label=='all':
  for sample in (subset,list({x[:3]:x for x in reversed(subset)}.values())):
   print('sample',len(sample))
   for key in (chapter,lambda c,k,p:(c,p)):shuffle(sample,key)
for books in ('1SA 2SA 1KI 2KI','PSA','ISA JER EZK'):
 sample=[x for x in rows if x[1] and x[0].split()[0] in books.split()]
 print(books,len(sample))
 shuffle(sample,chapter)
