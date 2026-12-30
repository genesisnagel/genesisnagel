"""Independent recount and within-chapter randomization, Nova Nagel. Run after extract.py."""
import sys
import csv,random,itertools,collections as c
rng=random.Random(323)
groups=c.defaultdict(list)
counts=c.Counter()
bare=c.Counter()
with open('words.tsv') as f:
 for ref,it in itertools.groupby(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE),lambda w:w['ref'].split('!')[0]):
  a=list(it)
  for i,w in enumerate(a):
   y=w['name']=='YHWH'
   if not (y and not w['prefix'] or w['name']=='Elohim' and w['state']=='absolute' and w['suffix']=='0' and w['prefix'] in ('','ה')):continue
   if any(x['name'] in ('YHWH','Elohim') for x in a[max(0,i-1):i]+a[i+1:i+2]):continue
   bare[y]+=1
   j=i-1
   if not y and not w['prefix'] and j>=0 and a[j]['text']=='ה':j-=1
   if j>=0 and a[j]['noun']:
    k=a[j]['noun'];counts[k,y]+=1;groups[ref.split(" " if "--book" in sys.argv else ":")[0]].append((k,int(y)))
print(bare)
for k in 'איש דבר מלאך עבד רוח ארון הר'.split():print(k,counts[k,True],counts[k,False])
n,e,v=c.Counter(),c.Counter(),c.Counter()
mixed=[]
for row in groups.values():
 m=sum(y for k,y in row);p=m/len(row)
 for k,y in row:n[k]+=1;e[k]+=p;v[k]+=p*(1-p)
 if 0<p<1:mixed.append(([k for k,y in row],m))
keys=[k for k in n if n[k]>=10 and v[k]>.5]
def score(b):return sum((b[k]-e[k])**2/v[k] for k in keys)
base=c.Counter(k for row in groups.values() if all(y for k,y in row) for k,y in row)
obs=score({k:counts[k,True] for k in keys})
print(sum(n.values()),len(keys),obs)
hits=0
for _ in range(20000):
 b=base.copy()
 for ks,m in mixed:b.update(rng.sample(ks,m))
 hits+=score(b)>=obs-1e-9
print(hits,(hits+1)/20001)
