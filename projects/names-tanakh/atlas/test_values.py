from census import key,v,Counter
import random
names=[key(l.split('\t')[0]) for l in list(open('catalogue.tsv'))[1:]]
def score(weights):
 a=[sum(weights[i] for i in word) for word in names]
 result=[]
 for b in [a[:10],a]:
  c=Counter(b)
  result.extend([sum(x*(x-1)//2 for x in c.values()),sum(c[2*i]*n for i,n in c.items()),sum(c[i+26]*n for i,n in c.items())])
 return result
obs=score(v)
print(len(names),obs)
for mode in ['all','bands']:
 rng=random.Random(61429)
 counts=[0]*6; totals=[0]*6
 for j in range(19999):
  t=rng.sample(v,22) if mode=='all' else rng.sample(v[:9],9)+rng.sample(v[9:18],9)+rng.sample(v[18:],4)
  for i,x in enumerate(score(t)):
   counts[i]+=x>=obs[i];totals[i]+=x
 for i,n in enumerate(counts):print(mode,i,obs[i],round(totals[i]/19999,3),n,(1+n)/20000,min(1,12*(1+n)/20000))
