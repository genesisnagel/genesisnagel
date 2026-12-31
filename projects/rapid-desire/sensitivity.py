"""Exploratory checks on the importance of age mix, attrition and retrospective reporting."""
from audit import trial, load, solutions, stats, beat
from itertools import product


def bands():
    rows = load("syrup")
    def gain(row):
        def value(t):
            hs = solutions(int(row['n']), row[t+'_mean'], row[t+'_sd'])
            values = {stats(h)[0] for h in hs}
            assert len(values) == 1
            return values.pop()
        return value('pre') - value('post')
    for a, b in zip(rows[:4], rows[4:]):
        assert a['band'] == b['band'] and a['arm']=='placebo' and b['arm']=='HBS'
        yield int(a['n'])+int(b['n']), gain(b)-gain(a)


def standardized(rows):
    return sum(n*d for n,d in rows)/sum(n for n,d in rows)


def shift(hist, k):
    """Move all active-arm reports k steps toward lower desire, with a ceiling at 6."""
    out = [0]*6
    for i, x in enumerate(hist):
        out[min(i+k,5)] += x
    return tuple(out)


def stress(k):
    d = trial()
    pairs = product(d['HBS'][0]['post'], d['placebo'][0]['post'])
    scores = [beat(shift(x,k), y) for x,y in pairs]
    return min(scores),max(scores)


def responder_gap(k, missing=False):
    d = trial()
    a, b = d["HBS"][1][k-1]
    c, e = d["placebo"][1][k-1]
    if missing:
        return (a-e-7)/50, (b+4-c)/50
    return a/46-e/43, b/46-c/43


if __name__ == '__main__':
    rows=list(bands())
    print(rows, standardized(rows), standardized(rows[:-1]))
    for k in range(3): print('Reporting shift',k,stress(k))
    for k in range(1,4): print('Response threshold',k,responder_gap(k),responder_gap(k,True))
