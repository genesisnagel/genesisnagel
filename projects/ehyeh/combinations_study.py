"""Run with the same environment as expansion.py."""
from expansion import corpus,words,encode,tables,base,np,csv
from itertools import combinations
targets=['אהיה','יהוה','אלהים','משה','אשר','ישראל','אהיה אשר אהיה']
rows={k:s.split() for k,s in corpus.items() if len(s.split())==15}
index=list(rows).index('Exod.3.14')
def stats(v,goals):
    p=np.ones(1,dtype=np.int64)
    q=p.copy()
    for a in v:
        new=np.zeros(len(p)+a,dtype=np.int64)
        new[:len(p)]+=p
        new[a:]+=p
        p=new
        new=np.zeros(len(q)+2*a,dtype=np.int64)
        for j in (0,a,2*a):new[j:j+len(q)]+=q
        q=new
    hits=[(int(p[t]) if t<len(p) else 0)-v.count(t) for t in goals]
    half=p[len(p)//2]//2 if len(p)%2 else 0
    return hits+[half,(q[len(q)//2]-1)//2,((p@p)-2**len(v))//2]
def value(t,w):return int(t[encode(w.replace(' ',''))].sum())
def main():
    result=[]
    for name,t in tables.items():
        goals=[value(t,x) for x in targets]
        cache={w:value(t,w) for s in rows.values() for w in s}
        matrix=np.array([stats([cache[w] for w in s],goals) for s in rows.values()])
        for label,col in zip(targets+['halves','disjoint','overlap-allowed'],matrix.T):
            high=int((col>=col[index]).sum())
            result.append([name,label,col[index],high,len(col),high/len(col),min(1,50*high/len(col))])
    with (base/'combinations.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('system,goal,count,at_least,total,upper_fraction,adjusted'.split(','))
        w.writerows(result)
    print(sorted(result,key=lambda r:r[3])[:4])
    v=[value(tables['standard'],w) for w in words]
    goals=[value(tables['standard'],x) for x in targets]
    subsets=[(sum(v[i] for i in g),g) for k in range(1,16) for g in combinations(range(15),k)]
    for t in goals+[sum(v)//2]:
        hits=[tuple(i+1 for i in g) for n,g in subsets if n==t and len(g)>1]
        print(t,len(hits),hits[:7])
    print('unique words',stats(list(dict.fromkeys(v)),goals))
    from collections import Counter
    c=Counter(x for x,g in subsets)
    assert sum(k*(k-1)//2 for k in c.values())==result[9][2]
    for m in range(1,16):
        for n in range(1,16):
            for z in range(1,16):
                a=[m,n,z]
                assert stats(a,[])[1]==sum(a[i]==a[j] for i,j in combinations(range(3),2))+sum(2*b==sum(a) for b in a)
if __name__=='__main__':main()
