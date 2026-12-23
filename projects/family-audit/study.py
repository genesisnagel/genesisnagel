"""Regenerate the sensitivity table from task contrasts in 1/20 point units."""
import json
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from audit import frontier, summary

TASKS = 'BoolQ CB COPA MultiRC ReCoRD RTE WiC WSC'.split()
TYPES = 'QA NLI QA QA QA NLI WSD Coref'.split()
EDGES = [(i,j) for i,j in combinations(range(8),2) if TYPES[i] == TYPES[j]]
DATA = json.loads(Path(__file__).with_name('contrasts.json').read_text())


def comparisons():
    for a,b in combinations(sorted(DATA, key=lambda s: -sum(DATA[s])),2):
        d = [F(x-y,20) for x,y in zip(DATA[a], DATA[b])]
        yield a,b,d


def report():
    print('# SuperGLUE sensitivity results\n')
    print('All margins in score points. Within-type bounds use zero extra links. '
          'Free bounds permit all partitions. The last columns give minimum extra links '
          'for a strict reversal and minimum merges at that cost. A dash means impossible.\n')
    print('| A | B | Raw | Within min | Within max | Free min | Free max | Links | Merges |')
    print('|---|---|---:|---:|---:|---:|---:|---:|---:|')
    notes = []
    for a,b,d in comparisons():
        table = frontier(d, EDGES)
        s = summary(table)
        free = summary(table,28)
        flip = s['loss']['fewest_extra_links_then_merges']
        vals = [s['raw'],s['low'][0],s['high'][0],free['low'][0],free['high'][0]]
        row = [a,b] + [f'{float(x):.4f}' for x in vals] + (list(map(str,flip[:2])) if flip else ['–','–'])
        print('| ' + ' | '.join(row) + ' |')
        if flip:
            e,r,(margin,blocks) = flip
            groups = [' + '.join(TASKS[i] for i in group) for group in blocks if len(group)>1]
            notes.append(f'* **{a} vs {b}**. Group '+', '.join(groups)+f'. Margin {margin} points.')
    print('\n## Strict reversal witnesses\n')
    print('Each comma separates families. Keep every unlisted task separate.\n')
    print('\n'.join(notes))


if __name__ == '__main__':
    report()
