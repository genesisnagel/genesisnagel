"""Cross-check the two algorithms, every historical comparison and the proofs."""
import io
import json
from contextlib import redirect_stdout
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from unittest import TestCase

from audit import frontier, summary
from study import EDGES, TYPES, comparisons, report
from test_oracle import measure, partitions
from typed import curve

ROOT = Path(__file__).parent


class Research(TestCase):
    def check_chain(self, d, types, table):
        left = {i: [i] for i in range(len(d))}
        right = {i: [i] for i in range(len(d))}
        edges = [p for p in combinations(range(len(d)), 2) if types[p[0]] == types[p[1]]]
        sequence = list(curve(d, types))
        self.assertEqual(len(sequence), len(d) - len(set(types)) + 1)
        for m, low, high, a, b in sequence:
            self.assertEqual((low, high), table[m])
            for blocks, step, value in [(left, a, low), (right, b, high)]:
                if step:
                    i,j = step
                    blocks[i].extend(blocks.pop(j))
                self.assertEqual(measure(d, edges, list(blocks.values())), ((m,0),value))

    def test_typed_all_five_item_type_patterns_and_ternary_scores(self):
        for groups in partitions(5):
            types = [next(j for j,g in enumerate(groups) if i in g) for i in range(5)]
            edges = [p for g in groups for p in combinations(g,2)]
            feasible = [p for p in partitions(5) if all(len({types[i] for i in g}) == 1 for g in p)]
            for d in product(map(F, [-1,0,1]), repeat=5):
                by_count = {}
                for p in feasible:
                    by_count.setdefault(len(p), []).append(measure(d, edges, p)[1])
                self.check_chain(d, types, {k:(min(v),max(v)) for k,v in by_count.items()})

    def test_historical_case_against_all_partitions(self):
        # Independent integer scaling. 840 is divisible by all possible sizes.
        universe = list(partitions(8))
        self.assertEqual(len(universe),4140)
        within = [p for p in universe if all(len({TYPES[i] for i in g}) == 1 for g in p)]
        self.assertEqual(len(within),30)
        fragile = []
        stable = []
        for a,b,d in comparisons():
            table = frontier(d, EDGES)
            self.check_chain(d,TYPES,{m:(x[0],y[0]) for (m,e),(x,y) in table.items() if not e})
            self.check_chain(d,[0]*8,{m:(min(x[0] for (k,e),(x,y) in table.items() if k==m),
                                         max(y[0] for (k,e),(x,y) in table.items() if k==m))
                                      for m in range(1,9)})
            nums = [int(x*20) for x in d]
            def score(p):
                return sum((840//len(g))*sum(nums[i] for i in g) for g in p)*(840//len(p))
            scores = [score(p) for p in universe]
            low = F(min(scores),20*840**2)
            self.assertEqual(summary(table,28)['low'][0],low)
            self.assertEqual(summary(table,28)['high'][0],F(max(scores),20*840**2))
            if low <= 0:
                fragile.append((a,b,sum(score(p)<0 for p in within)))
            else:
                stable.append(low)
        self.assertEqual(fragile,[('MostFrequent','CBoW',9)])
        self.assertEqual(len(stable),35)
        self.assertEqual(min(stable),F(31,90))

    def test_example_and_report(self):
        ex = json.loads((ROOT/'example.json').read_text())
        d = list(map(F,ex['differences']))
        self.assertEqual(d,list(comparisons())[-1][2])
        self.assertEqual(ex['types'],TYPES)
        self.assertEqual(set(map(tuple,ex['edges'])),set(EDGES))
        result = summary(frontier(d,EDGES))
        self.assertEqual(result['loss']['fewest_extra_links_then_merges'][:2],(0,1))
        buf = io.StringIO()
        with redirect_stdout(buf):
            report()
        self.assertEqual(buf.getvalue(),(ROOT/'RESULTS.md').read_text())

    def test_missing_links_and_matching(self):
        p = frontier([1,1,1,-1,'-1/2'],[(0,1),(1,2)])
        self.assertEqual(summary(p)['low'][0], F(1,8))
        self.assertEqual(summary(p)['loss']['fewest_extra_links_then_merges'][:2],(1,2))
        q = frontier(['1/2',1,1,'1/2',-1,'-3/4'],[(0,1),(1,2),(2,3)])
        self.assertEqual([q[m,0][0][0] for m in [6,5,4]], [F(5,24),F(1,20),F(-1,16)])

    def test_finite_bound(self):
        # At a vertex of the box cut by sum <= 0, at most one coordinate
        # is free. If free it equals the negative sum of integer endpoints.
        for k in range(1,5):
            for m in range(1,7):
                best = {}
                for sizes in product(range(1,k+1), repeat=m):
                    if sizes != tuple(sorted(sizes)):
                        continue
                    n = sum(sizes)
                    top = max(sum(a*b for a,b in zip(sizes,x)) for x in product((-1,0,1),repeat=m)
                              if sum(x)<=0)
                    best[n] = max(best.get(n,0),top)
                for n,v in best.items():
                    self.assertEqual(v,min(n-m,k*m-n,(k-1)*(m//2)))
