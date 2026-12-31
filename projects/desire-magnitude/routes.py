"""Cross-route contrasts and sensitivity checks. No individual patient data."""
from math import sqrt
from itertools import product
from magnitude import rows, limits


def compatible(total_a=13, total_p=4, design=((2,2),)*9+((1,3),)):
    """All feasible subject summaries for a hypothetical crossover layout.
    State = total reports A, P, men ever A, ever P, higher rate A, higher rate P.
    A subject ties if the two fractions are equal.
    """
    states = {(0,)*6}
    for a,p in design:
        new=set()
        for i,j in product(range(a+1),range(p+1)):
            for x,y,u,v,w,z in states:
                if x+i<=total_a and y+j<=total_p:
                    new.add((x+i,y+j,u+(i>0),v+(j>0),w+(i*p>j*a),z+(i*p<j*a)))
        states=new
    return sorted((u,v,w,z) for x,y,u,v,w,z in states if (x,y)==(total_a,total_p))


def peak_sensitivity(r,rho):
    """Illustrative two-sided paired t intervals under assumed correlation.
    Quantiles are for 11 and 18 df. No multiplicity or period adjustment.
    """
    n=int(r['n'])
    s,t=float(r['sd']),float(r['control_sd'])
    gap=float(r['mean'])-float(r['control'])
    half={12:2.20098516,19:2.10092204}[n]*sqrt((s*s+t*t-2*rho*s*t)/n)
    return gap-half,gap+half


def report():
    print('Melanotan II, percentage point difference per session %.3f, ratio %.3f' %
          (100*(13/19-4/21),(13/19)/(4/21)))
    bounds=compatible()
    for label,values in zip(['ever active','ever placebo','higher active rate','higher placebo rate'],zip(*bounds)):
        print('Assumed layout:',label,limits(values))
    print('Assumed layout: difference in men ever reporting increase',limits(x-y for x,y,*_ in bounds))
    print('Testosterone day 30 minus placebo, daily rating (PMID 15477371)')
    for label,value in zip(['gel higher','gel lower','patch'],[1.2,.4,.7]):
        print(label,'%+.1f'%(value-.4))
    for r in rows('peaks'):
        print(r['study'],r['condition'],'illustrative 95% intervals for rho = -0.5, 0, 0.5')
        print(' '.join('[%.2f, %.2f]'%peak_sensitivity(r,rho) for rho in [-.5,0,.5]))


if __name__=='__main__':
    report()
