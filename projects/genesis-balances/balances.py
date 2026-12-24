"""Rebuild the census, permutation expectation and shuffle sample offline."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import json

HERE = Path(__file__).parent
VERSES = [line.split() for line in (HERE/'genesis.txt').read_text(encoding='utf8').splitlines()]
VALUES = dict(zip('אבגדהוזחטיכלמנסעפצקרשת',
                  [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))
FINAL = str.maketrans('ךםןףץ', 'כמנפצ')


def score(word):
    return sum(VALUES[c] for c in word.translate(FINAL))


def groups(words, contiguous):
    """Group either runs or arbitrary subsets of word positions by sum."""
    scores = list(map(score, words))
    buckets = defaultdict(list)
    n = len(words)
    for k in range(1, min(n, 4) + 1):
        sets = (range(i, i+k) for i in range(n-k+1)) if contiguous else combinations(range(n), k)
        for ids in sets:
            buckets[sum(scores[i] for i in ids)].append(ids)
    return buckets


def pairs(words, contiguous=True):
    normalized = [w.translate(FINAL) for w in words]
    def signature(ids):
        return sorted(''.join(normalized[i] for i in ids))
    for total, spans in groups(words, contiguous).items():
        for a, b in combinations(spans, 2):
            disjoint = (a[-1] < b[0] or b[-1] < a[0]) if contiguous else set(a).isdisjoint(b)
            if not disjoint:
                continue
            if signature(a) != signature(b):
                yield a, b, total


def census(words):
    n = len(words)
    candidates = sum(comb(n-i-j+2, 2) for i in range(1, 5) for j in range(1, 5) if i+j <= n)
    signatures = defaultdict(list)
    for spans in groups(words, True).values():
        for span in spans:
            key = ''.join(sorted(''.join(words[i] for i in span).translate(FINAL)))
            signatures[key].append(span)
    candidates -= sum(a[-1] < b[0] or b[-1] < a[0] for spans in signatures.values()
                      for a, b in combinations(spans, 2))
    rows = []
    for a, b, total in pairs(words):
        if a[0] > b[0]:
            a, b = b, a
        rows.append([a[0]+1, a[-1]+1, b[0]+1, b[-1]+1, total])
    return candidates, sorted(rows)


def expectation(words):
    """Two specified disjoint groups must each form a block, in either order."""
    n = len(words)
    counts = defaultdict(int)
    for a, b, _ in pairs(words, False):
        counts[len(a), len(b)] += 1
    return sum((Fraction(count * (n-i-j+2) * (n-i-j+1), comb(n, i)*comb(n-i, j))
                for (i, j), count in counts.items()), Fraction())


def sample():
    rng = Random(19)
    for _ in range(1000):
        hits = 0
        for verse in VERSES:
            words = verse.copy()
            rng.shuffle(words)
            hits += sum(1 for _ in pairs(words))
        yield hits


if __name__ == '__main__':
    results = []
    for v, words in enumerate(VERSES, 1):
        count, rows = census(words)
        results.append(dict(verse=v, candidates=count, matches=rows, mean=str(expectation(words))))
    print(json.dumps(dict(results=results, shuffles=list(sample())), indent=2))
