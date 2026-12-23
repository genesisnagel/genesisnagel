"""Compare the short search against unpruned recurrences and known cases."""
from fractions import Fraction as F
from functools import cache
from unittest import TestCase

from means import capacity, compact, evaluate, optimum, recipes


@cache
def full(n, d):
    """Unscaled mean, with every nonunary first group and every tie."""
    if d == 1 or n == 1:
        return F(n+1, 2), {(n,)}
    best, groups = full(n, d-1)
    groups = groups.copy()
    for j in range(1, n-1):
        inner, tails = full(n-j, d-1)
        cost = (j*(j+1)//2 + j + inner)/(j+1)
        if cost < best:
            best, groups = cost, set()
        if cost == best:
            groups.update((j,)+t for t in tails)
    return best, groups


@cache
def unrestricted_capacity(x, d):
    if d == 1:
        return int(x)
    return max(j + unrestricted_capacity((x-j)*(j+1),d-1)
               for j in range(int(x)+1))


class Means(TestCase):
    def test_all_counts(self):
        for n in range(1,101):
            for d in range(1,14):
                expected, groups = full(n,d)
                plans = [r.expanded() for r in recipes(n,d)]
                self.assertEqual(len(plans),len(groups))
                self.assertEqual({c for v,c in plans},groups)
                for value, counts in plans:
                    self.assertEqual(sum(counts),n)
                    self.assertEqual(evaluate(counts),value)
                    self.assertEqual(value,expected)

    def test_thirty_two(self):
        self.assertEqual(optimum(31,3),(F(52,15),(2,4,25)))
        self.assertEqual([r.expanded() for r in recipes(32,3)],
                         [(F(7,2),(2,4,26)),(F(7,2),(2,5,25))])

    def test_capacity_by_all_splits(self):
        for d in range(1,5):
            for i in range(121):
                x = F(i,20)
                self.assertEqual(capacity(1+x/2,d),1+unrestricted_capacity(x,d))
        self.assertEqual(capacity('2.95',2),8)

    def test_capacity_endpoints(self):
        for d in range(1,9):
            for i in range(26):
                bound = 1+F(i,16)
                n = capacity(bound,d)
                self.assertLessEqual(optimum(n,d)[0],bound)
                self.assertGreater(optimum(n+1,d)[0],bound)
        self.assertEqual([capacity('5/2',d) for d in range(1,9)],
                         [4,6,10,19,55,496,53857,718079473])

    def test_long_binary_prefix(self):
        n = 10**100
        result = compact(n,n-1)
        self.assertEqual(result.ones+sum(result.tail),n)
        self.assertEqual(result.tail,(1,)*(len(result.tail)-1)+(2,))
        self.assertEqual(result.base,2-F(1,2**len(result.tail)))
        self.assertEqual(capacity(2,n),n+2)
        self.assertEqual(capacity(2-F(1,2**100),n),101)
        # Scaled gap doubles for 99 levels, leaving 2 levels at x = 3.
        self.assertEqual(capacity(2+F(1,2**100),101),99+6)

    def test_bad_input(self):
        self.assertEqual(capacity('0.9',10),0)
        for n,d in [(0,1),(2,0),(-1,2),(2,1.5)]:
            with self.assertRaises(ValueError):
                optimum(n,d)
        with self.assertRaises(OverflowError):
            capacity(3,20)
