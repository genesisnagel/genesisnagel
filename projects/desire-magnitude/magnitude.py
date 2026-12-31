"""Audit the published summaries. Python 3.9+ standard library, no network."""
import csv
import itertools
import math
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(file):
    with (ROOT / (file + '.csv')).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


def limits(data):
    values = list(data)
    return min(values), max(values)


@lru_cache(None)
def histograms(n, levels, reverse, mean, sd, tol=1):
    """Integer scores. One tolerance unit is .005. Test squared SD exactly."""
    # ASEX runs 1..6, SD is invariant under translation or reversal.
    m = round(float(mean)*200) - (200 if reverse else 0)
    d = round(float(sd)*200)
    den = n*(n-1)
    result = []
    for bars in itertools.combinations(range(n+levels-1), levels-1):
        stops = (-1,) + bars + (n+levels-1,)
        freq = tuple(b-a-1 for a,b in zip(stops,stops[1:]))
        s = sum(i*v for i,v in enumerate(freq))
        if abs(200*s-n*m) > n*tol:
            continue
        q = sum(i*i*v for i,v in enumerate(freq))
        v = (n*q-s*s)*40000
        if max(0,d-tol)**2 * den <= v <= (d+tol)**2 * den:
            result.append(freq[::-1] if reverse else freq)
    if not result:
        raise ValueError((n,levels,reverse,mean,sd))
    return tuple(result)


def pool(trial, arm, time, tol=1):
    blocks = [histograms(int(r['n']),int(r['levels']),int(r['reverse']),
                         r['mean_'+time], r['sd_'+time], tol)
              for r in rows('ordinal') if (r['trial'],r['arm'])==(trial,arm)]
    if not blocks:
        raise ValueError(trial)
    return sorted({tuple(map(sum,zip(*group))) for group in itertools.product(*blocks)})


def tails(h):
    """Proportion at or above each successive cut point, weakest to strongest."""
    return tuple(sum(h[i:])/sum(h) for i in range(1,len(h)))


def gaps(active, control):
    return tuple(100*(a-b) for a,b in zip(tails(active),tails(control)))


def contrasts(trial, time, tol=1):
    return [gaps(a,b) for a,b in itertools.product(pool(trial,'active',time,tol),
                                                  pool(trial,'placebo',time,tol))]


def score(g, power):
    """Map category j of K+1 to (j/K)^power. Equal intervals when power=1."""
    if power <= 0:
        raise ValueError(power)
    k=len(g)
    return sum(x*(((i+1)/k)**power-(i/k)**power) for i,x in enumerate(g))


def envelope(post, pre, power):
    a,b = limits(score(g,power) for g in post)
    c,d = limits(score(g,power) for g in pre)
    return a,b,a-d,b-c


def ordinal(trial, tol=1):
    post = contrasts(trial,'after',tol)
    pre = contrasts(trial,'before',tol)
    cuts = [limits(v) for v in zip(*post)]
    change = [(a-d,b-c) for (a,b),(c,d) in zip(cuts,map(limits,zip(*pre)))]
    return dict(post=post,pre=pre,cuts=cuts,change=change)


def subgroup(mean, sd, n, men, low=0, high=100, rounding=.005):
    """Conservative bounds on a male sample mean, unknown group assignment."""
    if not 0 < men <= n:
        raise ValueError(men)
    r=n-men
    x=mean-rounding
    y=mean+rounding
    radius=(sd+rounding)*math.sqrt((n-1)*r/(men*n))
    return max(low,(n*x-r*high)/men,x-radius), min(high,(n*y-r*low)/men,y+radius)


def peak(r, low=0):
    n,m=int(r['n']),int(r['men'])
    a,b=subgroup(float(r['mean']),float(r['sd']),n,m,low)
    c,d=subgroup(float(r['control']),float(r['control_sd']),n,m,low)
    return float(r['mean'])-float(r['control']),a-d,b-c


def needed(total_n, total_mean, sub_n, sub_mean, maximum=3):
    """Totals that integer responses would need in the excluded subset."""
    def sums(n,mu):
        return [s for s in range(maximum*n+1) if abs(200*s-round(mu*200)*n)<=n]
    return sorted({a-b for a in sums(total_n,total_mean) for b in sums(sub_n,sub_mean)})


def calc():
    for t in ['Khanna','Ebrahimpour']:
        print(t)
        obj=ordinal(t)
        print('post histograms, ascending desire (counts of possibilities then first vector)')
        for arm in ('active','placebo'):
            p=pool(t,arm,'after')
            print(arm,len(p),p[0])
        for what in ['cuts','change']:
            print(what, ' '.join('[%.3f, %.3f]'%pair for pair in obj[what]))
        for power in [.5,1,2,4]:
            print('power',power,'post [%.3f, %.3f], net [%.3f, %.3f]' %
                  envelope(obj['post'],obj['pre'],power))
        print('same bounds at .01 tolerance:',obj==ordinal(t,2))
    print('Peak, mixed mean difference and outer male limits')
    for r in rows('peaks'):
        low=-100 if r['study']=='Berry' else 0
        print(r['study'],r['condition'],'%.3f [%.3f, %.3f]'%peak(r,low),
              'unsigned assumption [%.3f, %.3f]'%peak(r)[1:])
    print('Mutha required excluded sum / maximum')
    for n,x in [(47,1.62),(46,1.26)]:
        print(needed(50,x,n,1.09),3*(50-n))
    print('EDRS conditional vs overall, percentages (approximate)')
    for drug,never,intense in [('Mephedrone',33,19),('2C-B',59,46)]:
        print(drug,100-never,intense,round((100-never)*intense/100,2))


if __name__ == '__main__':
    calc()
