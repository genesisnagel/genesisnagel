"""Inferences from published paired statistics. Synthetic witnesses only."""
from fractions import Fraction
from math import atan2, ceil, cos, pi, sin, sqrt
from statistics import mean, stdev

# Krüger et al. J Endocrinol 179, pp. 360–363, paired tests, Fig. 3.
N = 10
T = ('3.383', '3.498')
# J Nucl Med 64, Fig. 3. Positive means baseline minus post-orgasm.
PET = (6, '2.90', 21)


def lower(n, t):
    """Cauchy-Schwarz positive sign count, using exact input decimals."""
    u = Fraction(str(t))
    if n < 2 or u <= 0:
        raise ValueError('need n >= 2 and a positive t')
    return ceil(n*u*u / (u*u + n-1))


def t_p(t, df):
    """Two-sided Student p via the sine integral for positive integer df."""
    if df < 1 or not isinstance(df, int):
        raise ValueError('positive integer df needed')
    def integral(x):
        s, c = sin(x), cos(x)
        a, b = x, 1-c
        for j in range(2, df):
            a, b = b, ((j-1)*a - c*s**(j-1))/j
        return a if df == 1 else b
    return integral(atan2(sqrt(df), abs(t))) / integral(pi/2)


def paired_t(d):
    return mean(d) * sqrt(len(d)) / stdev(d)


def witness(n, t, positives):
    """Mean-one witnesses. The scale is arbitrary. No participant data."""
    if not lower(n, t) <= positives <= n or (positives == n and float(t) <= 1):
        raise ValueError('infeasible positive count')
    k = positives if positives < n else 1
    t = float(t)
    a = 1 + sqrt((n-1)*(n-k)/k)/t
    b = 1 - sqrt((n-1)*k/(n-k))/t
    if abs(b) < 1e-14:
        b = 0.
    return [a]*k + [b]*(n-k)


def episodes(overlap):
    """Construct every overlap from 2 through 10 for this published pair."""
    floor = max(lower(N, t) for t in T)
    if not 2*floor-N <= overlap <= N:
        raise ValueError('overlap outside attainable range')
    k = max(overlap, floor)
    first, second = (witness(N, t, k) for t in T)
    # Start the second block k-overlap places later.
    shift = k-overlap
    return first, second[-shift:] + second[:-shift]


def decompose(d, pleasure):
    """Illustrative four equal-weight changes from 0.5 on a 0–1 scale."""
    other = (4*d*0.05-pleasure)/3
    if max(abs(other), abs(pleasure)) > .5:
        raise ValueError('example leaves the scale')
    return [pleasure] + [other]*3


def render():
    lines = ['Paired contrasts | real-valued changes | no individual data',
             'Krüger et al. 2003, PMID 14656205 | combined orgasm rating']
    for i, t in enumerate(T, 1):
        z = float(t)
        p = t_p(z, N-1)
        lines += [f'Episode {i} | t(9)={t} | dz={z/sqrt(N):.4f} | minimum positive={lower(N,t)}/{N}',
                  f'Two-sided p from t={p:.6f} | Bonferroni x2={2*p:.6f} | x6={6*p:.6f} | x18={18*p:.6f}']
    lines += ['Feasible synthetic overlaps | higher in first, second, both']
    for i in range(2, N+1):
        a, b = episodes(i)
        lines += [f'{sum(x>0 for x in a):2} {sum(y>0 for y in b):2} {sum(x>0 and y>0 for x,y in zip(a,b)):2}']
    n, t, m = PET
    p = t_p(float(t), n-1)
    lines += ['PMID 37442599 | lower hippocampal binding, baseline minus post',
              f't(5)={t} | minimum positive={lower(n,t)}/{n} | two-sided p from t={p:.6f}',
              f'Bonferroni x{m}={min(1,p*m):.6f} | threshold={.05/m:.6f}']
    return '\n'.join(lines)


if __name__ == '__main__':
    print(render())
