"""Post hoc inspection, not an extra confirmatory test."""
from combinations_study import *
from collections import Counter
def check(s,t):
    v=[value(t,w) for w in s]
    count=stats(v,[])[0]
    return int(count),count in v,count==value(t,'אהיה')
t=tables['standard']
allrows={k:check(s,t) for k,s in rows.items()}
print('exactly 21',[k for k,(n,h,z) in allrows.items() if z])
print('any own word',sum(h for n,h,z in allrows.values()),'even',sum(sum(value(t,w) for w in s)%2==0 for s in rows.values()))
v=[value(t,w) for w in words]
groups=Counter()
with (base/'splits.csv').open('w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['positions including 1','complement','name copies on first side'])
    for k in range(1,15):
        for rest in combinations(range(1,15),k-1):
            g=(0,)+rest
            if sum(v[i] for i in g)!=1669:continue
            h=tuple(i for i in range(15) if i not in g)
            groups[tuple(sorted([tuple(sorted(words[i] for i in side)) for side in (g,h)]))]+=1
            writer.writerow([' '.join(str(i+1) for i in side) for side in (g,h)]+[sum(words[i]=='אהיה' for i in g)])
assert sum(groups.values())==21
print(len(groups),Counter(groups.values()))
for (a,b),n in groups.items():print(n,' '.join(a),'//',' '.join(b))
print('Ehyeh in text',sum('אהיה' in s.split() for s in corpus.values()))
for k,s in corpus.items():
    if 'אהיה' in s.split() and len(s.split())<=30:print(k,len(s.split()),check(s.split(),t)[0])
for label in ['standard','ordinal','reduced','atbash','extended']:
    table=tables[label]
    cache={}
    count=rev=double=joint=0
    for ref,line in corpus.items():
        x=line.split()
        for i in range(1,len(x)-2):
            a,b,c=x[i:i+3]
            if a!=c or a==b:continue
            for word in (a,b,x[i-1]):
                if word not in cache:cache[word]=value(table,word)
            left=cache[x[i-1]]
            phrase=2*cache[a]+cache[b]
            flip=str(left)==str(phrase)[::-1] and left!=phrase
            ratio=cache[b]==2*cache[a]
            count+=1
            rev+=flip
            double+=ratio
            joint+=flip and value(tables['ordinal'],b)==2*value(tables['ordinal'],a)
            if flip and label=='standard':print('reverse',ref,x[i-1:i+3],left,phrase)
    print(label,count,rev,double,joint)
