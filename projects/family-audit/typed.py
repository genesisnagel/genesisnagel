"""All exact family-count bounds for disjoint task types."""
import argparse
import json
from fractions import Fraction as F


def _chain(values, groups):
    changes = []
    for ids in groups.values():
        order = sorted(ids, key=values.__getitem__, reverse=True)
        total = values[order[0]]
        for s, i in enumerate(order[1:], 1):
            saving = (total / s + s * values[i]) / (s + 1)
            changes.append((saving, order[0], i))
            total += values[i]
    # Stable sorting preserves the prefix requirement even on tied savings.
    changes.sort(key=lambda c: c[0], reverse=True)
    return changes


def curve(d, types):
    """Yield (families, low, high, low_merge, high_merge), starting ungrouped.

    Each merge is (anchor, new_item). Replay the two chains separately.
    """
    if not d or len(types) != len(d):
        raise ValueError("Use one type per task and at least one task")
    values = [F(str(x)) for x in d]
    groups = {}
    for i, t in enumerate(types):
        groups.setdefault(t, []).append(i)
    low = high = sum(values)
    n = len(d)
    yield n, low/n, high/n, None, None
    for left, right in zip(_chain(values, groups), _chain([-x for x in values], groups)):
        n -= 1
        low -= left[0]
        high += right[0]
        yield n, low/n, high/n, left[1:], right[1:]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='JSON with differences and types')
    args = parser.parse_args()
    with open(args.file, encoding='utf-8') as f:
        data = json.load(f, parse_float=str)
    for row in curve(data['differences'], data['types']):
        print(json.dumps(row, default=str))
