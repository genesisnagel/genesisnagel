"""Separate larger check of letter-model minP. Only the original scan is primary."""
import expansion as e
import numpy as np
e.rng=np.random.default_rng(314160)
N=250000
for j in range(0,N,2500):
    x,L=e.make('letters',2501)
    keys,vals=zip(*e.scores(x,L))
    a=np.array(vals)
    assert a.max()<32768
    if j==0:
        scores=np.empty((len(keys),N+1),np.int16)
        scores[:,0]=a[:,0]
    scores[:,j+1:j+2501]=a[:,1:]
best=np.full(N+1,N+1)
for v in scores:
    ranks=np.bincount(v)[::-1].cumsum()[::-1]
    best=np.minimum(best,ranks[v])
v=scores[keys.index('text/repeat3')]
r=(v>=v[0]).sum()
print('rank, rows, minP, five-model bound',r,N+1,np.mean(best<=r),5*np.mean(best<=r))
