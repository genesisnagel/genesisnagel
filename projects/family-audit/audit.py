"""Exact family-weight sensitivity audit. Python 3.10+, standard library."""
import argparse
import json
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import lcm


def frontier(d, edges):
    """Map (family count, missing pairs) to ((low, witness), (high, witness))."""
    n = len(d)
    if not 1 <= n <= 12:
        raise ValueError("Use 1 to 12 tasks")
    values = [Fraction(str(x)) for x in d]
    graph = set()
    for a, b in edges:
        if type(a) != int or type(b) != int or not (0 <= a < n and 0 <= b < n) or a == b:
            raise ValueError("Expected two distinct zero-based task indices")
        graph.add(tuple(sorted((a, b))))

    # Use one exact integer scale for every possible block mean.
    scale = lcm(*(x.denominator for x in values)) * lcm(*range(1, n + 1))
    units = [int(x * scale) for x in values]

    @cache
    def block(mask):
        ids = tuple(i for i in range(n) if mask >> i & 1)
        cost = sum(e not in graph for e in combinations(ids, 2))
        return ids, cost, sum(units[i] for i in ids) // len(ids)

    @cache
    def visit(mask):
        if not mask:
            return {(0, 0): ((0, ()), (0, ()))}
        out = {}
        anchor = mask & -mask
        rest = mask ^ anchor
        sub = rest
        while True:
            ids, cost, score = block(anchor | sub)
            for (m, e), (lo, hi) in visit(rest ^ sub).items():
                key = m + 1, e + cost
                old = out.get(key)
                low = old[0] if old and old[0][0] <= score + lo[0] else (score + lo[0], (ids,) + lo[1])
                high = old[1] if old and old[1][0] >= score + hi[0] else (score + hi[0], (ids,) + hi[1])
                out[key] = low, high
            if not sub:
                break
            sub = (sub - 1) & rest
        return out

    result = {(m, e): tuple((Fraction(s, m * scale), p) for s, p in pair)
              for (m, e), pair in visit((1 << n) - 1).items()}
    visit.cache_clear()
    block.cache_clear()
    return result


def summary(table, budget=0):
    """Positive values favor A. Thresholds concern loss of an A lead."""
    if type(budget) != int or budget < 0:
        raise ValueError("Use a nonnegative integer link budget")
    n = max(m for m, e in table)
    allowed = [pair for (m, e), pair in table.items() if e <= budget]
    result = dict(raw=table[n, 0][0][0],
                  low=min(lo for lo, hi in allowed),
                  high=max(hi for lo, hi in allowed))
    for name, test in [('tie_or_worse', lambda x: x <= 0), ('loss', lambda x: x < 0)]:
        cases = [(e, n-m, lo) for (m, e), (lo, hi) in table.items() if test(lo[0])]
        result[name] = dict(
            fewest_extra_links_then_merges=min(cases, default=None),
            fewest_merges_within_budget=min(((r, e, lo) for e, r, lo in cases if e <= budget),
                                             default=None))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='JSON object with differences and edges')
    parser.add_argument('--budget', type=int, default=0)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    with open(args.file, encoding='utf-8') as f:
        data = json.load(f, parse_float=str)
    table = frontier(data['differences'], data['edges'])
    report = summary(table, args.budget)
    if args.full:
        report['frontier'] = [[m, e, lo, hi] for (m, e), (lo, hi) in sorted(table.items())]
    print(json.dumps(report, default=str, indent=2))
