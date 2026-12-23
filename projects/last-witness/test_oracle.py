"""Exhaustive small cases using observation signals and direct schedule search."""
from itertools import combinations
from unittest import TestCase, main

from witness import canonical, run, width


def subsets(items):
    items = sorted(items)
    for k in range(len(items) + 1):
        yield from map(frozenset, combinations(items, k))


def patterns(n):
    """Enumerate every safe family by including or excluding each nonsingleton."""
    required = {s for s in subsets(range(n)) if len(s) < 2}
    optional = [s for s in subsets(range(n)) if len(s) >= 2]
    for mask in range(1 << len(optional)):
        safe = required.union(s for i, s in enumerate(optional) if mask >> i & 1)
        if all(s - {i} in safe for s in safe for i in s):
            facets = [s for s in safe if not any(s < t for t in safe)]
            yield safe, facets


def schedules(target):
    """All ordered partitions, each determined by its first nonempty batch."""
    if not target:
        yield ()
        return
    for first in subsets(target):
        if first:
            for tail in schedules(target - first):
                yield (first,) + tail


def signal(i, world):
    # None denotes the true world. A false world is named by its facet.
    return None if world is None or i in world else world


def ignorant(i, world, live):
    values = {v is None for v in live if signal(i, v) == signal(i, world)}
    return len(values) == 2


def simulate(facets, schedule):
    """Evaluate every report against the same pre-batch observations."""
    live = {None, *facets}
    for batch in schedule:
        live = {w for w in live if all(ignorant(i, w, live) for i in batch)}
        if None not in live:
            return None
    return live


class Oracle(TestCase):
    def test_every_schedule_through_four_agents(self):
        counts = []
        for n in range(1, 5):
            count = 0
            for safe, facets in patterns(n):
                count += 1
                model = canonical(n, facets)
                self.assertEqual(model.truth, {model.actual})
                self.assertEqual(len(model.worlds), 1 + len(facets))
                # Identify the worlds by their signals, without relying on numbering.
                ids = {None: model.actual}
                for w in model.worlds - model.truth:
                    label = frozenset(i for i in range(n) if w in model.cells[i][model.actual])
                    ids[label] = w
                self.assertEqual(set(ids), {None, *facets})
                for i in range(n):
                    for label, world in ids.items():
                        cell = {v for name, v in ids.items() if signal(i, name) == signal(i, label)}
                        self.assertEqual(model.cells[i][world], cell)

                for target in subsets(range(n)):
                    if not target:
                        continue
                    joint = simulate(facets, [target])
                    for i in range(n):  # including agents who did not speak
                        self.assertEqual(ignorant(i, None, joint), target | {i} in safe)
                    least = n + 1
                    for schedule in schedules(target):
                        live = simulate(facets, schedule)
                        if live is None:
                            with self.assertRaises(ValueError):
                                run(model, list(schedule))
                        else:
                            self.assertEqual(run(model, list(schedule)), {ids[w] for w in live})
                            least = min(least, max(map(len, schedule)))
                    self.assertEqual(width(facets, target), least, (facets, target))
            counts.append(count)
        self.assertEqual(counts, [1, 2, 9, 114])


if __name__ == '__main__':
    main()
