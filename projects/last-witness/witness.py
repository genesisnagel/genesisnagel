"""One-atom finite S5 public-announcement checker. Python 3.10+, no dependencies."""
import argparse
from dataclasses import dataclass
from itertools import combinations
from string import ascii_uppercase as LETTERS


@dataclass(frozen=True)
class Model:
    actual: int
    truth: frozenset
    cells: tuple
    worlds: frozenset


def model(size, truth, partitions, actual=0):
    """World IDs are 0..size-1. Unlisted cells are singletons."""
    worlds = frozenset(range(size))
    truth = frozenset(truth)
    if not truth <= worlds or actual not in truth:
        raise ValueError("Specify a true actual world and valid p-worlds")
    cells = []
    for blocks in partitions:
        row = [None] * size
        for block in blocks:
            cell = frozenset(block)
            if not cell or not cell <= worlds or any(row[x] is not None for x in cell):
                raise ValueError("Expected disjoint nonempty information cells")
            for x in cell:
                row[x] = cell
        cells.append(tuple(cell or frozenset({i}) for i, cell in enumerate(row)))
    if not cells:
        raise ValueError("At least one agent is required")
    return Model(actual, truth, tuple(cells), worlds)


def report(m, live, i):
    """Extension of 'i does not know whether p' in the current restriction."""
    yes, no = live & m.truth, live - m.truth
    mixed = set()
    pending = set(live)
    while pending:
        x = pending.pop()
        cell = m.cells[i][x]
        pending.difference_update(cell)
        if not cell.isdisjoint(yes) and not cell.isdisjoint(no):
            mixed.update(cell & live)
    return frozenset(mixed)


def ignorant(m, live):
    """Agents still ignorant at the actual world, including silent observers."""
    return frozenset(i for i in range(len(m.cells)) if m.actual in report(m, live, i))


def trace(m, schedule, dated=False):
    """Yield surviving worlds after each batch. All clauses use one snapshot."""
    unused = set(range(len(m.cells)))
    live = m.worlds
    for batch in schedule:
        batch = tuple(batch)
        if not batch or not set(batch) <= unused or len(set(batch)) != len(batch):
            raise ValueError("Use each listed agent once in a nonempty batch")
        before = m.worlds if dated else live
        for i in batch:
            live = live & report(m, before, i)
        if m.actual not in live:
            raise ValueError("A requested report is false at its reference time")
        unused.difference_update(batch)
        yield live


def run(m, schedule, dated=False):
    live = m.worlds
    for live in trace(m, schedule, dated):
        pass
    return live


def _check(n, facets):
    fs = tuple(frozenset(f) for f in facets)
    if n < 1 or not all(fs) or frozenset().union(*fs) != frozenset(range(n)):
        raise ValueError("Nonempty facets must cover exactly the agents")
    if any(x <= y or y <= x for x, y in combinations(fs, 2)):
        raise ValueError("Facets must be distinct and inclusion-maximal")
    return fs


def canonical(n, facets):
    """The minimum model. False world j+1 corresponds to facet j."""
    fs = _check(n, facets)
    cells = [[{0} | {j for j, f in enumerate(fs, 1) if i in f}] for i in range(n)]
    return model(1 + len(fs), {0}, cells)


def prefix(facets, target):
    """Largest proper prefix all remaining speakers can individually extend."""
    fs, t = tuple(facets), frozenset(target)
    if not t or not t <= frozenset().union(*fs):
        raise ValueError("Choose a nonempty target covered by the facets")
    for size in reversed(range(len(t))):
        for ids in combinations(sorted(t), size):
            p = frozenset(ids)
            if all(any(p | {i} <= f for f in fs) for i in t - p):
                return p
    raise AssertionError("The empty prefix must be eligible")


def width(facets, target):
    return len(target) - len(prefix(facets, target))


def spectrum(facets, target):
    low = width(facets, target)
    return low, max(low, (len(target) + 1) // 2)


def realize(n, facets, target, b=None):
    """Return (model, optimal schedule) at a chosen point of the spectrum."""
    fs, t = _check(n, facets), frozenset(target)
    p = prefix(fs, t)
    a = len(t) - len(p)
    if b is None or b == a:
        return canonical(n, fs), [frozenset({i}) for i in sorted(p)] + [t - p]
    if type(b) != int or not a < b <= (len(t) + 1) // 2:
        raise ValueError("Requested width is outside the spectrum")

    # Keep a short initial segment outside H. Every other target belongs to H.
    early = frozenset(sorted(p)[:max(0, len(t) - 2*b)])
    h = t - early
    middle = frozenset(sorted(p - early)[:len(h) - b])
    plan = [frozenset({i}) for i in sorted(early)] + [middle, h - middle]
    actual = [{0} for _ in range(n)]
    other = [[] for _ in range(n)]
    yes = {0}
    size = 1
    for f in fs:
        owners = sorted(f & h)
        for i in owners or [None]:
            v = size
            size += 1
            if i is not None:
                actual[i].add(v)
            for j in owners:
                if j != i:
                    u = size
                    size += 1
                    yes.add(u)
                    other[j].append({v, u})
            for r in f - h:
                actual[r].update(range(v, size))
    return model(size, yes, [[a] + rest for a, rest in zip(actual, other)]), plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('facets', nargs='+', help='maximal safe groups, e.g. AB AC BC')
    parser.add_argument('--target', help='speakers, default all agents')
    parser.add_argument('--realize', type=int, help='minimum width to realize, default lower endpoint')
    parser.add_argument('--order', nargs='+', help='test these batches, e.g. A BC')
    parser.add_argument('--dated', action='store_true', help='read reports fixed at the initial time')
    args = parser.parse_args()
    names = sorted(set(''.join(args.facets)))
    if not names or len(names)>10 or not set(names)<=set(LETTERS):
        parser.error("Use 1–10 uppercase letters for the agents")

    def parse(word):
        if not word or len(set(word)) != len(word) or not set(word)<=set(names):
            parser.error("Use distinct known agent letters in each group")
        return frozenset(names.index(c) for c in word)

    def show(ids):
        return ''.join(names[i] for i in sorted(ids)) or 'none'

    fs = list(map(parse, args.facets))
    target = parse(args.target if args.target is not None else ''.join(names))
    try:
        m, plan = realize(len(names), fs, target, args.realize)
    except ValueError as e:
        parser.error(str(e))
    low, high = spectrum(fs, target)
    print(f'Fresh width across models: {low} through {high}')
    print(f'This model: {len(m.worlds)} worlds. Optimal fresh schedule:', *map(show, plan))
    order = list(map(parse, args.order)) if args.order else plan
    if sum(map(len, order)) != len(target) or frozenset().union(*order) != target:
        parser.error("The order must cover exactly the target once")
    print('Initial slips' if args.dated else 'Fresh testimony')
    steps = trace(m, order, args.dated)
    live = m.worlds
    for batch in order:
        blocked = batch - ignorant(m, m.worlds if args.dated else live)
        if blocked:
            print(f'Blocked at {show(batch)}. Already know p: {show(blocked)}.')
            return
        live = next(steps)
        print(f'After {show(batch)}: {len(live)} world(s). Still ignorant: {show(ignorant(m, live))}.')
    print('All requested reports were truthful.')


if __name__ == '__main__':
    main()
