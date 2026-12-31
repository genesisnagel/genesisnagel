"""Exact consistency checks on the two-hour totals reported by Sathe et al.

Condition on integer counts for the same 20 people, ordinary sample SEMs
rounded to tenths, and the two totals. Do not impute missing data or infer
a paired test from two marginal SEMs. No external dependencies.
"""
from math import sqrt
from collections import Counter

from paired import paired_t, t_p

N = 20
DRUG = (67, 2)     # total, SEM in tenths
PLACEBO = (51, 3)


def sem(row):
    n = len(row)
    return sqrt((n * sum(x*x for x in row) - sum(row)**2) / (n*n*(n-1)))


def margins(n, total, tenths, lower):
    """All sorted nonnegative integer rows consistent with a printed SEM.

    20 * SEM is in [2*tenths - 1, 2*tenths + 1). Work with integers.
    """
    base = 400 * total**2
    step = n*n*(n-1)
    lo = (base + step*(2*tenths - 1)**2 + 400*n - 1) // (400*n)
    hi = (base + step*(2*tenths + 1)**2 - 1) // (400*n)

    def visit(left, remaining, squares, minimum):
        if not left:
            if remaining == 0 and lo <= squares <= hi:
                yield ()
            return
        mean, extra = divmod(remaining, left)
        if mean < minimum:
            return
        # For a fixed sum, the flattest possible integer tail minimizes SS.
        if squares + left*mean**2 + extra*(2*mean+1) > hi:
            return
        largest = remaining - (left - 1)*minimum
        if squares + largest**2 + (left-1)*minimum**2 < lo:
            return
        for x in range(minimum, mean+1):
            for tail in visit(left-1, remaining-x, squares+x*x, x):
                yield (x,) + tail
    yield from visit(n, total, 0, lower)


def pair(x, y, maximize):
    """Extremize strict x>y matches for two sorted margins by greedy pairing."""
    if len(x) != len(y):
        raise ValueError('equal lengths required')
    unused = list(y)
    matched = []
    for a in x:
        if maximize:
            # Use the least remaining y for a win, else sacrifice the largest.
            b = unused.pop(0 if a > unused[0] else -1)
        else:
            # Match a to the smallest y >= a. If none qualifies all others win.
            j = next((j for j, b in enumerate(unused) if b >= a), 0)
            b = unused.pop(j)
        matched.append(b)
    return tuple(matched)


def wins(x, y):
    return sum(a > b for a, b in zip(x, y))


def envelope(lower):
    xs = list(margins(N, *DRUG, lower))
    ys = list(margins(N, *PLACEBO, lower))
    if not xs or not ys:
        raise ValueError('infeasible')
    bounds = []
    for maximize in (False, True):
        pairs = ((x, pair(x, y, maximize)) for x in xs for y in ys)
        bounds.append((max if maximize else min)(pairs, key=lambda z: wins(*z)))
    return (len(xs), len(ys)), bounds


def render():
    lines = ['Two-hour orgasm counts | Sathe et al. 2001 | PMID 11395188',
             'Entirely synthetic possibilities based on two totals and rounded SEMs.',
             'Bounds use no significance filter. Extra paired t tests illustrate sensitivity.',
             'No inference about pleasure or probability of responding.']
    for lower in (0, 1):
        (nx, ny), bounds = envelope(lower)
        lines += ['', f'Minimum count in each session = {lower}',
                  f'Feasible histograms (naltrexone, placebo) = {nx}, {ny}']
        for label, (x, y) in zip(('Minimum', 'Maximum'), bounds):
            freq = Counter(zip(x, y))
            lines += [f'{label} higher under naltrexone = {wins(x,y)}/{N}',
                      f'  SEMs = {sem(x):.5f}, {sem(y):.5f}',
                      '  Pairs (naltrexone, placebo) x frequency = ' +
                      ', '.join(f'{k} x {v}' for k, v in sorted(freq.items()))]
    # With >=1 in each session both extreme pairings pass a hypothetical paired test.
    lines += ['', 'Sensitivity only | independent computation on synthetic pairs']
    for x, y in bounds:
        t = paired_t([a-b for a, b in zip(x, y)])
        lines += [f'Minimum count 1 | {wins(x,y)} higher | paired t={t:.4f} | two-sided p={t_p(t,N-1):.6f}']
    # With zero allowed and four wins of +4, take the remaining 16 changes as 0.
    shared = [2]*3 + [3]*7 + [4]*6
    x, y = [4]*4 + shared, [0]*4 + shared
    t = paired_t([a-b for a, b in zip(x, y)])
    lines += [f'Minimum count 0 | {wins(x,y)} higher | paired t={t:.4f} | two-sided p={t_p(t,N-1):.6f}',
              f'  Example 4 x (4,0), remaining ties at {shared}',
              f'  SEMs = {sem(x):.5f}, {sem(y):.5f}']
    return '\n'.join(lines)


if __name__ == '__main__':
    print(render())
