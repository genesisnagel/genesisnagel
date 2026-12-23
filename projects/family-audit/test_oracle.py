"""Small exhaustive reference calculations, independent of the audit algorithm."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase, main


def partitions(n):
    """Insert the newest item into each old block or as its own singleton."""
    if n == 0:
        yield ()
        return
    for old in partitions(n - 1):
        yield old + ((n - 1,),)
        for i, block in enumerate(old):
            yield old[:i] + (block + (n - 1,),) + old[i + 1:]


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for include in product((False, True), repeat=len(pairs)):
        yield [p for p, keep in zip(pairs, include) if keep]


def measure(d, edges, blocks):
    missing = sum(pair not in edges for block in blocks
                  for pair in combinations(sorted(block), 2))
    total = sum(sum(d[i] for i in block) / len(block) for block in blocks)
    return (len(blocks), missing), total / len(blocks)


class Oracle(TestCase):
    def check_table(self, d, edges):
        from audit import frontier

        expected = {}
        for blocks in partitions(len(d)):
            key, score = measure(d, edges, blocks)
            expected.setdefault(key, []).append(score)
        actual = frontier(d, edges)
        self.assertEqual(set(actual), set(expected))
        for key, values in expected.items():
            low, high = actual[key]
            for (score, witness), wanted in [(low, min(values)), (high, max(values))]:
                self.assertEqual(score, wanted)
                blocks = [tuple(block) for block in witness]
                self.assertTrue(all(blocks))
                self.assertEqual(sorted(i for block in blocks for i in block),
                                 list(range(len(d))))
                self.assertEqual(measure(d, edges, blocks), (key, score))

    def test_fractional_and_tied_rows(self):
        self.check_table([F(0)], [])
        for edges in graphs(4):
            self.check_table([F(1, 3), F(0), F(-2, 7), F(1, 3)], edges)
        self.check_table([F(1), F(1), F(0), F(-1), F(2, 5), F(-1, 6)],
                         [(0, 1), (0, 2), (1, 2), (2, 3), (4, 5)])

    def test_binary_thresholds_by_full_enumeration(self):
        # Check every graph on the wins, both with all and no loss links.
        for wins in range(1, 5):
            for losses in range(wins):
                n = wins + losses
                d = [F(1)] * wins + [F(-1)] * losses
                touching = [e for e in combinations(range(n), 2) if e[1] >= wins]
                for edges in graphs(wins):
                    costs = {}
                    for p in partitions(wins):
                        (k, b), _ = measure(d, edges, p)
                        costs[k] = min(costs.get(k, b), b)
                    for graph in (edges, edges + touching):
                        best = {}
                        for p in partitions(n):
                            (k, b), margin = measure(d, graph, p)
                            if margin <= 0:
                                sign = 'tie' if margin == 0 else 'reverse'
                                pair = (b, n - k)
                                prev = best.get(sign, pair)
                                best[sign] = tuple(map(min, prev, pair))
                        for sign, target in [('tie', losses), ('reverse', losses - 1)]:
                            expected = (costs[target], wins - target) if target > 0 else None
                            self.assertEqual(best.get(sign), expected)


if __name__ == '__main__':
    main()
