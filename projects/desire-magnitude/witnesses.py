"""Construct two possible allocations of peak ratings. Synthetic data only."""
from math import sqrt
from statistics import mean, stdev
from magnitude import rows


def make(n, m, mu, sd, target, k):
    """Group 2 is constant. In group 1, k observations receive the high value."""
    other = (n*mu-m*target)/(n-m)
    budget = (n-1)*sd**2-m*(target-mu)**2-(n-m)*(other-mu)**2
    delta = sqrt(budget*k/((m-k)*m))
    x = [target-delta]*(m-k)+[target+(m-k)*delta/k]*k+[other]*(n-m)
    if min(x)<0 or max(x)>100 or abs(mean(x)-mu)>1e-8 or abs(stdev(x)-sd)>1e-8:
        raise ValueError('Infeasible allocation')
    return x


def examples():
    studies = {r['study']:r for r in rows('peaks') if r['condition']=='B'}
    for study,targets in [('Johnson', [(60,12,4,2),(46,17,4,4)]),
                          ('Berry', [(29,8.16,5,1),(39,8.16,6,1)])]:
        r=studies[study]
        n,m=int(r['n']),int(r['men'])
        for i,(a,b,k,h) in enumerate(targets):
            x=make(n,m,float(r['mean']),float(r['sd']),a,k)
            y=make(n,m,float(r['control']),float(r['control_sd']),b,h)
            yield study, i+1, mean(x[:m])-mean(y[:m]), x, y


if __name__=='__main__':
    for label,world,gap,*_ in examples():
        print(label,'allocation',world,'male difference %.2f'%gap)


def threshold():
    j,b=[r for r in rows('peaks') if r['condition']=='B']
    def rshare(r):
        return 1-int(r['men'])/int(r['n'])
    def contrast(r):
        return float(r['mean'])-float(r['control'])
    return (contrast(j)-contrast(b))/(rshare(j)+rshare(b))


def near_tie(h):
    """Adverse sex differences of exactly h in opposite directions."""
    studies={r['study']:r for r in rows('peaks') if r['condition']=='B'}
    for name,sign,base,k in [('Johnson',-1,14,5),('Berry',1,6,3)]:
        r=studies[name]
        n,m=int(r['n']),int(r['men'])
        mu,ctrl=float(r['mean']),float(r['control'])
        gap=mu-ctrl+sign*h*(n-m)/n
        a=make(n,m,mu,float(r['sd']),gap+base,k)
        b=make(n,m,ctrl,float(r['control_sd']),base,1)
        yield name,mean(a[:m])-mean(b[:m]),mean(a[m:])-mean(b[m:])


if __name__=='__main__':
    for h in (threshold(),48):
        for name,x,y in near_tie(h):
            print('%s cap %.6f men %.6f others %.6f'%(name,h,x,y))
