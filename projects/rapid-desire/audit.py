"""Reproduce the aggregate checks in the paper. Python 3.9+, standard library."""
from csv import DictReader
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import ceil, sqrt, floor
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(DictReader(f))


def moments(counts):
    n = sum(counts)
    total = sum(i*x for i, x in enumerate(counts, 1))
    squares = sum(i*i*x for i, x in enumerate(counts, 1))
    return n, total, squares


def stats(counts):
    n, total, squares = moments(counts)
    return total/n, sqrt((n*squares-total**2)/(n*(n-1)))


@lru_cache(None)
def solutions(n, mean, sd, tol=1):
    """All six-category histograms within tol/200 of BOTH printed statistics.
    Integer comparisons include boundary ties. SD denominator n-1.
    """
    a, b = (round(float(v)*200) for v in (mean, sd))
    out = []
    for scores in combinations_with_replacement(range(1, 7), n):
        total = sum(scores)
        if abs(200*total-a*n) > tol*n:
            continue
        var_num = n*sum(x*x for x in scores)-total**2
        den = n*(n-1)
        if max(0, b-tol)**2*den <= 40000*var_num <= (b+tol)**2*den:
            out.append(tuple(scores.count(i) for i in range(1, 7)))
    if not out:
        raise ValueError((n, mean, sd, tol))
    return tuple(out)


def add(*counts):
    return tuple(map(sum, zip(*counts)))


def improvements(before, after, steps=1):
    """Sharp min/max counts with before-after >= steps across all pairings.
    Match as many successes as possible, then as many failures as possible.
    """
    def expand(hist):
        return [s for s,k in enumerate(hist,1) for _ in range(k)]

    def max_matches(high, low, gap):
        j = 0
        # Allocate the smallest available low to the first high that can cover it.
        for value in high:
            if j < len(low) and value-low[j] >= gap:
                j += 1
        return j

    x, y = expand(before), expand(after)
    assert len(x) == len(y)
    return len(x) - max_matches(y, x, 1-steps), max_matches(x, y, steps)


def beat(x, y):
    """Share of between-arm pairs where x scores lower, with half for ties."""
    return sum(a*(sum(y[i+1:]) + 0.5*y[i]) for i,a in enumerate(x))/(sum(x)*sum(y))


def trial(tol=1, verbose=False):
    data = load("syrup")
    output = {}
    for arm in ("placebo", "HBS"):
        rows = [r for r in data if r["arm"] == arm]
        assert [r["band"] for r in rows] == list("1234")
        sets = {period:[solutions(int(r["n"]),r[period+"_mean"],r[period+"_sd"],tol)
                        for r in rows] for period in ("pre","post")}
        merged = {t:{add(*choice) for choice in product(*s)} for t,s in sets.items()}
        pairs = list(zip(sets["pre"],sets["post"]))
        limits = []
        for threshold in (1,2,3):
            ranges = [[improvements(b,a,threshold) for b,a in product(p,q)] for p,q in pairs]
            limits.append((sum(min(x[0] for x in r) for r in ranges),
                           sum(max(x[1] for x in r) for r in ranges)))
        if verbose:
            print(arm, "possible distributions by band, pre/post",
                  [(len(p),len(q)) for p,q in pairs])
            for period,s in merged.items():
                print(period, len(s), "pooled histograms. Distinct (n,sum,sum of squares,mean,SD)")
                for n,u,v in sorted({moments(x) for x in s}):
                    print(n, u, v, round(u/n,5), round(sqrt((n*v-u*u)/(n*(n-1))),5))
            print("improvement counts for >=1, >=2, >=3 steps",limits)
        output[arm] = (merged, limits)
    return output


def syrup_report(tol=1):
    print("ASEX, tolerance",tol/200)
    data = trial(tol, True)
    a, p = [data[k][0] for k in ("HBS","placebo")]
    # Marginal summary statistics are unique in the primary analysis.
    if tol == 1:
        for t in ("pre","post"):
            for s in (a[t],p[t]):
                assert len({moments(x) for x in s}) == 1
        def mean(s):
            return stats(next(iter(s)))[0]
        print("post difference (P-H), difference in mean improvements (H-P)",
              mean(p["post"])-mean(a["post"]),
              mean(a["pre"])-mean(a["post"])-mean(p["pre"])+mean(p["post"]))
        print("post gap after assigning missing HBS=6, placebo=1",
              (moments(next(iter(p["post"])))[1]+7-
               moments(next(iter(a["post"])))[1]-4*6)/50)
        # Approximate Welch interval, numeric-score model, completers only.
        u,v = [stats(next(iter(x["post"])))[1]**2/n for x,n in ((a,46),(p,43))]
        df=(u+v)**2/(u*u/45+v*v/42)
        gap=mean(p["post"])-mean(a["post"])
        print("Welch df, approximate interval with critical value 2.00",
              df,gap-2*sqrt(u+v),gap+2*sqrt(u+v))
    for desc, extra_h, extra_p in [
            ("observed",(0,)*6,(0,)*6),("adverse missing",(0,0,0,0,0,4),(7,0,0,0,0,0))]:
        vals = [beat(add(x,extra_h),add(y,extra_p)) for x,y in product(a["post"],p["post"])]
        print(desc,"ordinal comparison",min(vals),max(vals))


def bounds(n,m,d,f):
    """Moment-only bounds on subgroup mean and minimum positive paired count.
    Assumes a simple paired t^2 = F. No sampling inference.
    """
    assert 0 < m <= n and f > 0 and d > 0
    radius = d*sqrt((n-1)*(n-m)/(m*f))
    count = max(0,ceil(n*f/(n-1+f)-1e-12)-(n-m))
    return d-radius, d+radius, count


def contrast(r):
    n, m = int(r["n"]), int(r["men"])
    assert int(r["df2"]) == n-1
    d = float(r["active"])-float(r["placebo"])
    f = float(r["F"])
    # Allow an error of one last place on EACH reported value.
    e = 2*10**(-int(r["decimals"]))
    endpoints = [bounds(n,m,x,f-0.01) for x in (d-e,d+e)]
    low,high,k = min(v[0] for v in endpoints),max(v[1] for v in endpoints),endpoints[0][2]
    if r["span"]:
        # Also constrain the complement using the support of the difference.
        span = float(r["span"])
        low = max(low,-span,((d-e)*n-(n-m)*span)/m)
        high = min(high,span,((d+e)*n+(n-m)*span)/m)
    return d,sqrt(f/n),low,high,k


def paired_report():
    print("Study, endpoint, arm, delta, d_z, outward rounded bounds, min positive men")
    for r in load("contrasts"):
        d,z,lo,hi,k = contrast(r)
        print(*[r[x] for x in ("study","endpoint","arm")],round(d,3),round(z,3),
              floor(lo*1000)/1000,ceil(hi*1000)/1000,k)
    print("Cabergoline, paired d_z for two sequences",*[round(t/sqrt(10),3) for t in (2.681,2.465)])
    print("GHB, partial eta squared for motivation by time", round(3*5.28/(3*5.28+84),3))


def pooled(n, mean, sd):
    """Enumerate integer histograms with truncated two-place positive moments.
    Independent implementation. Enumerate counts of scores 4-6 and solve
    for counts of 1-3 from total count, score sum and squared score sum.
    """
    a,b = (round(100*float(x)) for x in (mean,sd))
    values = []
    for s in range(n,6*n+1):
        if not a*n <= 100*s < (a+1)*n:
            continue
        for q in range(n,36*n+1):
            if not b*b*n*(n-1) <= 10000*(n*q-s*s) < (b+1)**2*n*(n-1):
                continue
            for w in range(n+1):
                for v in range(n+1-w):
                    for u in range(n+1-w-v):
                        left=n-u-v-w
                        total=s-4*u-5*v-6*w
                        squares=q-16*u-25*v-36*w
                        twice=squares-3*total+2*left
                        if twice < 0 or twice%2:
                            continue
                        z=twice//2
                        y=total-left-2*z
                        x=left-y-z
                        if min(x,y)>=0:
                            values.append((x,y,z,u,v,w))
    return values


def pooled_report():
    print("Ignoring age strata, Table 5 as printed, assuming truncation")
    active=pooled(46,1.56,0.58)
    placebo=pooled(43,3.39,1.21)
    print("Post HBS possible histograms",active)
    print("Post placebo possible histogram count",len(placebo))
    print("Before HBS possible histogram count",len(pooled(46,3.25,1.25)))
    if active and placebo:
        vals=[beat(a,p) for a,p in product(active,placebo)]
        print("post comparison",min(vals),max(vals))


def columns():
    labels = ("P0","H0","P1","H1")
    ns = {code:[int(r["n"]) for r in load("syrup") if r["arm"]==arm]
          for code,arm in [("P","placebo"),("H","HBS")]}
    for row in load("columns"):
        printed = [float(row["T5_"+k]) for k in labels]
        weighted = []
        for k in labels:
            v = list(map(float,row["T6_"+k].split()))
            w = ns[k[0]]
            assert len(v) == len(w)
            weighted.append(sum(x*n for x,n in zip(v,w))/sum(w))
        def error(order):
            return max(abs(printed[j]-weighted[i]) for i,j in enumerate(order))
        yield row["item"],weighted,error([0,1,2,3]),error([0,2,1,3])


def sensitivity():
    print("Table 6 weighted means P0 H0 P1 H1, maximum discrepancy with Table 5 as printed and swapped")
    for item,weighted,err,flip in columns():
        print(item,*[round(x,4) for x in weighted],round(err,4),round(flip,4))
    print("Subgroup bound using only the scale and the two means")
    for r in load("contrasts"):
        if not r["span"]:
            continue
        n,m = int(r["n"]),int(r["men"])
        d = float(r["active"])-float(r["placebo"])
        low = (n*(d-2*10**(-int(r["decimals"])))-(n-m)*float(r["span"]))/m
        print(r["study"],r["endpoint"],r["arm"],round(low,5))
    print("Berry higher direct contrast, pairwise illustration only")
    # One possible set of group-constant differences giving the same F.
    low = bounds(19,13,10.32,6.48)[0]
    print("men, others",low,(19*10.32-13*low)/6)


if __name__ == "__main__":
    syrup_report()
    syrup_report(2)
    pooled_report()
    paired_report()
    sensitivity()
