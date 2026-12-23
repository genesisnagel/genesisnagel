"""Checks of arbitrary S5 frames, the width spectrum and the examples."""
from itertools import product
from unittest import TestCase

from test_oracle import patterns, schedules, subsets
from witness import canonical, ignorant, model, realize, run, spectrum, width


def minimum(m, t):
    """Search ordered partitions, without using the prefix characterization."""
    best = len(t) + 1
    for order in schedules(t):
        try:
            run(m, order)
        except ValueError:
            continue
        best = min(best, max(map(len, order)))
    return best


def experiments(m):
    """One independent announcement experiment for every possible group."""
    for c in subsets(range(len(m.cells))):
        if c:
            yield c, ignorant(m, run(m, [c]))


def partitions(size):
    if not size:
        yield ()
        return
    for rest in partitions(size - 1):
        last = {size - 1}
        yield rest + (last,)
        for i, block in enumerate(rest):
            yield rest[:i] + (block | last,) + rest[i+1:]


class Spectrum(TestCase):
    def check_realization(self, n, facets, t, b):
        m, plan = realize(n, facets, t, b)
        self.assertEqual(frozenset().union(*plan), t)
        self.assertEqual(max(map(len, plan)), b)
        run(m, plan)
        self.assertEqual(minimum(m, t), b)
        for c, observers in experiments(m):
            expected = {i for i in range(n) if any(c | {i} <= f for f in facets)}
            self.assertEqual(observers, expected)
        return m

    def test_realizations_through_four(self):
        cases = 0
        for n in range(1,5):
            for safe, fs in patterns(n):
                for t in subsets(range(n)):
                    if t:
                        a, u = spectrum(fs, t)
                        for b in range(a, u+1):
                            self.check_realization(n, fs, t, b)
                            cases += 1
        self.assertEqual(cases,1858)

    def test_intermediate_and_odd_widths(self):
        # Includes a proper target, an R-only facet, several overlapping
        # facets, and two distinct widths above the lower endpoint.
        t = frozenset(range(5))
        fs = [t, {0,5}, {1,2,5}, {3,4,5}]
        self.assertEqual(spectrum(fs,t),(1,3))
        for b in [1,2,3]:
            self.check_realization(6, fs, t, b)
        all_six = frozenset(range(6))
        proper = [all_six-{i} for i in all_six]
        self.assertEqual(spectrum(proper,all_six),(2,3))
        for b in [2,3]:
            self.check_realization(6, proper, all_six, b)

    def test_arbitrary_frames(self):
        # Three labelled agents, 2–4 labelled worlds, actual world 0 true.
        # No assumption that a frame is one of our constructions.
        agents = frozenset(range(3))
        checked = split = 0
        for size in range(2,5):
            for others in subsets(range(1,size)):
                truth = others | {0}
                options = [p for p in partitions(size) if any(0 in b and b-truth for b in p)]
                for cells in product(options, repeat=3):
                    m = model(size, truth, cells)
                    outcomes = dict(experiments(m))
                    if any(c & left and not c <= left for c,left in outcomes.items()):
                        split += 1
                        continue
                    safe = {c for c,left in outcomes.items() if c <= left}
                    facets = [c for c in safe if not any(c<d for d in safe)]
                    self.assertGreaterEqual(size, len(facets)+1)
                    for c,left in outcomes.items():
                        self.assertEqual(left, {i for i in agents if c | {i} in safe})
                    a, u = spectrum(facets,agents)
                    self.assertIn(minimum(m,agents),range(a,u+1))
                    checked += 1
        self.assertEqual((checked, split), (2487, 468))

    def test_deed(self):
        m = canonical(3, [{0,1},{0,2},{1,2}])
        self.assertEqual(width([{0,1},{0,2},{1,2}], {0,1,2}),2)
        self.assertEqual(ignorant(m, run(m,[{0},{1}])), {0,1})
        with self.assertRaises(ValueError):
            run(m,[{0},{1},{2}])
        self.assertEqual(run(m,[{0},{1},{2}],dated=True), {0})
        self.assertEqual(run(m,[{0},{1,2}]), {0})

    def test_countermodels(self):
        split = model(4,{0,1},[[{0,2}],[{0,3},{1,2}]])
        self.assertEqual(ignorant(split,run(split,[{0,1}])),{0})
        bits = model(4,{0,3},[[{0,1},{2,3}],[{0,2},{1,3}]])
        self.assertEqual(bits.cells[0][0] & bits.cells[1][0],{0})
        self.assertEqual(run(bits,[{0,1}]),bits.worlds)

    def test_reject_invalid(self):
        with self.assertRaises(ValueError):
            canonical(2,[{0},{0,1}])
        with self.assertRaises(ValueError):
            canonical(2,[{0}])
        with self.assertRaises(ValueError):
            realize(3,[{0,1,2}],{0,1,2},3)
        m = canonical(2,[{0},{1}])
        for schedule in [[{0},{0}], [[1,1]], [set()], [{2}]]:
            with self.assertRaises(ValueError):
                run(m,schedule)
