"""Independent exact-depth oracle for small arbitrary averaging trees."""

import unittest
from fractions import Fraction
from functools import lru_cache
from itertools import product


def partitions(labels):
    """Insert the next label into each existing block or its own new block."""
    if not labels:
        yield ()
        return
    for blocks in partitions(labels[:-1]):
        yield blocks + (labels[-1:],)
        for i, block in enumerate(blocks):
            yield blocks[:i] + (block + labels[-1:],) + blocks[i + 1:]


@lru_cache(maxsize=None)
def exact_minima(labels):
    """Return (depth, minimum) pairs over every possible root branching.

    At fixed child depths, replacing a child by a smaller value can only
    improve its parent's mean. This is the only pruning rule.
    """
    if len(labels) == 1:
        return ((0, Fraction(labels[0])),)
    best = {}
    for blocks in partitions(labels):
        if len(blocks) == 1:
            continue  # No unary node.
        for children in product(*(exact_minima(block) for block in blocks)):
            depth = 1 + max(h for h, _ in children)
            mean = sum(value for _, value in children) / len(children)
            if depth not in best or mean < best[depth]:
                best[depth] = mean
    return tuple(sorted(best.items()))


def evaluate(counts):
    """Read the returned certificate literally, assigning 1, 2, ... in order."""
    labels = iter(range(1, sum(counts) + 1))

    def node(level):
        children = [Fraction(next(labels)) for _ in range(counts[level])]
        if level + 1 < len(counts):
            children.append(node(level + 1))
        return sum(children) / len(children)

    return node(0)


class ArbitraryTrees(unittest.TestCase):
    def test_oracle(self):
        # Bell numbers detect, for example, omission of disconnected blocks
        # in the numerical ordering of the labels.
        self.assertEqual(sum(1 for _ in partitions(tuple(range(8)))), 4140)
        self.assertEqual(dict(exact_minima((1, 2, 3, 4))),
                         {1: Fraction(5, 2), 2: Fraction(2), 3: Fraction(15, 8)})

    def test_all_small_trees(self):
        from means import optimum

        for n in range(1, 10):
            table = dict(exact_minima(tuple(range(1, n + 1))))
            self.assertEqual(set(table), {0} if n == 1 else set(range(1, n)))
            for d in range(1, n + 2):
                with self.subTest(n=n, d=d):
                    value, counts = optimum(n, d)
                    self.assertEqual(value, min(v for h, v in table.items() if h <= d))
                    self.assertIsInstance(counts, tuple)
                    self.assertTrue(all(isinstance(c, int) and c >= 1 for c in counts))
                    self.assertEqual(sum(counts), n)
                    if n == 1:
                        self.assertEqual(counts, (1,))
                    else:
                        self.assertGreaterEqual(counts[-1], 2)
                        self.assertLessEqual(len(counts), d)
                        self.assertEqual(value, table[len(counts)])
                    self.assertEqual(evaluate(counts), value)


if __name__ == '__main__':
    unittest.main()
