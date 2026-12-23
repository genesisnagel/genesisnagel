"""Exact optimization of nested arithmetic means on 1,...,n. Python 3.10+."""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import isqrt


def _positive(value):
    if type(value) is not int or value < 1:
        raise ValueError("Use positive integers for n and depth")


def _cutoff(m, d):
    """Stop at d or the first level l with C_l(3) >= m."""
    x, spent, level = 3, 0, 1
    while level < d and spent + x < m:
        spent += x // 2
        x = (x + 1)**2 // 4
        level += 1
    return level


def _solve(m, d):
    """Return scaled minimum H and a compact DAG of all optimal choices."""
    @cache
    def visit(size, depth):
        if depth == 1:
            return Fraction(size), ()
        # Recursion can reach a subproblem with more depth than useful.
        if size <= depth:
            return 2 - Fraction(2, 1 << size), ()
        y, _ = visit(size, depth - 1)
        r = isqrt(int(y))
        costs = {}
        for j in range(max(1, r - 1), r + 1):
            inner, choices = visit(size - j, depth - 1)
            costs[j] = (j + inner / (j+1), choices)
        best = min(value for value, _ in costs.values())
        return best, tuple((j, choices) for j, (value, choices) in costs.items()
                           if value == best)

    answer = visit(m, d)
    visit.cache_clear()
    return answer


def _paths(m, d, choices):
    if not choices:
        if d == 1 or m == 0:
            yield (m+1,)
        else:
            yield (1,) * (m-1) + (2,)
        return
    for j, rest in choices:
        for tail in _paths(m-j, d-1, rest):
            yield (j,) + tail


@dataclass(frozen=True)
class Recipe:
    """A prefix of 'ones' singleton levels followed by 'tail' counts.

    base is the value of the tail renumbered from 1. The original value
    is exactly 2 + (base - 2)/2**ones, even for enormous depths.
    """
    ones: int
    tail: tuple
    base: Fraction

    def expanded(self):
        return 2 + (self.base - 2) / (1 << self.ones), (1,) * self.ones + self.tail


def recipes(n, d):
    """Yield all optimal count vectors, suppressing unused levels."""
    _positive(n)
    _positive(d)
    if n == 1:
        yield Recipe(0, (1,), Fraction(1))
        return
    m = n - 1
    d = min(d, m)
    level = _cutoff(m, d)
    ones = d - level
    h, choices = _solve(m-ones, level)
    for counts in _paths(m-ones, level, choices):
        yield Recipe(ones, counts, 1 + h/2)


def compact(n, d):
    """One exact optimum, without expanding a potentially enormous prefix."""
    return next(recipes(n, d))


def optimum(n, d):
    """Return an exact Fraction and explicit counts. Use compact for large d."""
    return compact(n, d).expanded()


def evaluate(counts):
    """Evaluate a sorted spine by summing each consecutive interval."""
    counts = tuple(counts)
    if not counts or any(type(c) is not int or c < 1 for c in counts):
        raise ValueError("Expected positive group sizes")
    top = sum(counts)
    result = None
    for count in reversed(counts):
        subtotal = (2*top - count + 1)*count // 2
        result = (Fraction(subtotal, count) if result is None
                  else (subtotal + result)/(count+1))
        top -= count
    return result


def capacity(ceiling, d, *, bit_limit=12000):
    """Largest n with F_d(n) <= ceiling, not the scaled m = n-1.

    Use a rational or a string such as '5/2'. An optional guard checks the size
    of scaled numerators on the main path. It is not a memory limit.
    """
    _positive(d)
    x = 2*(Fraction(ceiling) - 1)
    if x < 0:
        return 0
    if x < 2:
        return 1 + min(d, int(2 / (2-x)).bit_length()-1)
    if x == 2:
        return d + 2

    def visit(y, depth):
        # Skip every forced initial j=1 step with 2 < y < 3.
        if y < 3 and depth > 1:
            gap = y - 2
            jump = min(depth-1, ((gap.denominator-1)//gap.numerator).bit_length())
            return jump + visit(2 + gap*(1 << jump), depth-jump)
        if y.numerator.bit_length() > bit_limit:
            raise OverflowError("Capacity calculation exceeds the bit limit")
        if depth == 1:
            return int(y)
        j = y // 2
        best = j + visit((y-j)*(j+1), depth-1)
        if y > 2*j+1:
            alt = j+1 + visit((y-j-1)*(j+2), depth-1)
            best = max(best, alt)
        return best

    return 1 + visit(x, d)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('value', help='n, or a rational bound in ceiling mode')
    parser.add_argument('depth', type=int)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--ceiling', action='store_true', help='compute largest n')
    group.add_argument('--all', action='store_true', help='show all optimal count vectors')
    args = parser.parse_args()
    try:
        if args.ceiling:
            print('Largest n:', capacity(args.value, args.depth))
            return
        for r in recipes(int(args.value), args.depth):
            if r.ones > 64:
                print(f'Minimum: 2 + ({r.base} - 2) / 2^{r.ones}')
                print(f'Counts: {r.ones} ones followed by', *r.tail)
            else:
                value, counts = r.expanded()
                print('Minimum:', value)
                print('Counts:', *counts)
            if not args.all:
                break
    except (ValueError, ZeroDivisionError, OverflowError) as err:
        parser.error(str(err))


if __name__ == '__main__':
    main()
