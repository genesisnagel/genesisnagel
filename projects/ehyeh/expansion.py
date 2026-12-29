"""Run with Python 3 and NumPy 2.3.5. Scores and tests are deterministic."""
from pathlib import Path
from collections import Counter
import numpy as np, csv
base=Path(__file__).resolve().parent
corpus=dict(line.split('\t') for line in (base.parent/'tanach-balances/tanach.tsv').read_text().splitlines())
words=corpus['Exod.3.14'].split()
abc='אבגדהוזחטיכלמנסעפצקרשתךםןףץ'
norm=np.array([abc.index(c) for c in abc.translate(str.maketrans('ךםןףץ','כמנפצ'))])
std=np.array([*range(1,10),*range(10,100,10),100,200,300,400])
tables=dict(standard=std[norm],ordinal=norm+1,reduced=std[norm]%9,atbash=std[21-norm],extended=np.r_[std,500:1000:100])
tables['reduced'][tables['reduced']==0]=9
names='אהיה אשר יהוה אלהים משה ישראל שלחני אליכם'.split()
rng=np.random.default_rng(314159)
def encode(s):return np.array([abc.index(c) for c in s])
def make(model,n):
    lens=np.array(list(map(len,words)))
    idx=np.tile(np.arange(15),(n,1))
    if model in ('fixed','words','length'):
        groups={'fixed':[[i for i,w in enumerate(words) if words.count(w)==1]],'words':[range(15)],'length':[np.where(lens==k)[0] for k in sorted(set(lens))]}
        for g in groups[model]:
            idx[1:,g]=rng.permuted(idx[1:,g],axis=1)
    L=lens[idx]
    tokens=np.array([list(encode(w))+[-1]*(max(lens)-len(w)) for w in words])[idx]
    raw=tokens[tokens>=0].reshape(n,-1)
    if model=='inside':
        j=0
        for k in lens:
            raw[1:,j:j+k]=rng.permuted(raw[1:,j:j+k],axis=1)
            j+=k
    if model=='letters':raw[1:]=rng.permuted(raw[1:],axis=1)
    return raw,L
def scores(raw,L):
    n=len(L)
    ends=L.cumsum(1)-1
    starts=ends-L+1
    def take(x,i):return np.take_along_axis(x,i,axis=1)
    def sums(t):
        p=take(t[raw].cumsum(1),ends)
        return np.diff(p,prepend=0,axis=1)
    for name,t in [('length',None),*tables.items()]:
        v=L if t is None else sums(t)
        p=np.c_[np.zeros(n,dtype=int),v.cumsum(1)]
        i,j=np.triu_indices(16,2)
        block=p[:,j]-p[:,i]
        for m in range(2,51):yield name+'/mod'+str(m),(block%m==0).sum(1)
        yield name+'/equal-blocks',sum(((p[:,2*k:]-2*p[:,k:-k]+p[:,:-2*k])==0).sum(1) for k in range(1,8))
        yield name+'/cuts',(2*p[:,1:-1]==p[:,[-1]]).sum(1)
        yield name+'/mirror',(v[:,:7]==v[:,::-1][:,:7]).sum(1)
        d=np.diff(v,axis=1)
        yield name+'/progression',(d[:,1:]==d[:,:-1]).sum(1)
        yield name+'/monotone',(d[:,1:]*d[:,:-1]>0).sum(1)
        yield name+'/alternate',abs(v@((-1)**np.arange(15)))
        yield name+'/trend',abs(v@np.arange(-7,8))
    for tag,x in [('text',norm[raw]),('initial',norm[take(raw,starts)]),('final',norm[take(raw,ends)])]:
        a=x.shape[1]
        for k in range(1,a):yield tag+'/lag'+str(k),(x[:,k:]==x[:,:-k]).sum(1)
        for label,y in [('reflect',x),('complement',21-x)]:
            yield tag+'/'+label,(x[:,:a//2]==y[:,::-1][:,:a//2]).sum(1)
        for k in range(2,9):
            windows=np.lib.stride_tricks.sliding_window_view(x,k,axis=1)
            yield tag+'/pal'+str(k),(windows==windows[:,:,::-1]).all(2).sum(1)
            codes=np.sort(windows@(22**np.arange(k)),axis=1)
            yield tag+'/repeat'+str(k),(np.diff(codes,axis=1)==0).sum(1)
        for word in names:
            target=norm[encode(word)]
            k=len(target)
            for step in ('unit','skip'):
                hits=np.zeros(n,dtype=int)
                bags=hits.copy()
                for gap in ([1] if step=='unit' else range(2,(a-1)//(k-1)+1)):
                    size=a-gap*(k-1)
                    f=b=True
                    # Base 8 digits store multiplicities for the target's distinct letters.
                    code=np.zeros(22,dtype=int)
                    for j,c in enumerate(set(target)):code[c]=8**j
                    count=0
                    for j,c in enumerate(target):
                        z=x[:,j*gap:j*gap+size]
                        f=f&(z==c)
                        b=b&(z==target[-1-j])
                        count=count+code[z]
                    hits+=(f|b).sum(1)
                    bags+=(count==code[target].sum()).sum(1)
                yield tag+'/'+step+'/'+word,hits
                yield tag+'/'+step+'-bag/'+word,bags
def run():
    rows=[]
    for model in ('fixed','words','length','inside','letters'):
        # Generate once, then score in small blocks.
        x,L=make(model,50000)
        data=[]
        for j in range(0,len(x),2500):
            keys,vals=zip(*scores(x[j:j+2500],L[j:j+2500]))
            data.append(np.array(vals,dtype=np.int32))
        A=np.hstack(data)
        best=np.full(len(x),len(x))
        for v in A:
            count=np.bincount(v)
            rank=count[::-1].cumsum()[::-1]
            best=np.minimum(best,rank[v])
        for key,v in zip(keys,A):
            r=int(sum_np(v>=v[0]))
            adj=np.mean(best<=r)
            rows.append([model,key,v[0],v.mean(),r/len(x),adj,min(1,5*adj),min(1,5*len(A)*r/len(x))])
        print(model,len(A),sorted(rows[-len(A):],key=lambda r:r[4])[:3],flush=True)
    with (base/'scores.csv').open('w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('model,score,observed,mean,raw_p,minP,adjusted,bonferroni'.split(','))
        w.writerows(rows)
sum_np=np.sum
if __name__=='__main__':run()
