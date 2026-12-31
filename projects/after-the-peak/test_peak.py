"""Run directly or with python3 -m unittest. Python standard library only."""
import csv
import itertools
import math
import unittest
from fractions import Fraction as F
from pathlib import Path
from statistics import mean

import counts as c
import export
import paired as p


class SourceChecks(unittest.TestCase):
    def test_numeric_inputs(self):
        with Path(__file__).with_name('inputs.csv').open(encoding='utf-8') as f:
            a,b,pet,x,y = list(csv.DictReader(f))
        self.assertEqual((a['value'], b['value']),p.T)
        self.assertEqual([int(row['n']) for row in (a,b,x,y)], [p.N,p.N,c.N,c.N])
        self.assertEqual((int(pet['n']),pet['value'],int(pet['additional_input'].split()[0])),p.PET)
        for row, original in [(x,c.DRUG),(y,c.PLACEBO)]:
            self.assertEqual((int(row['value']), int(F(row['additional_input'].split()[1])*10)),original)

    def test_prolactin_differences(self):
        # Incoronato et al. group means in tenths of a microgram per litre.
        paper = Path(__file__).with_name('README.md').read_text(encoding='utf-8')
        for name, before, after in [('Placebo',81,173),('Naltrexone',155,185)]:
            self.assertIn(f'| {name} | {before/10:.1f} | {after/10:.1f} | +{(after-before)/10:.1f} |',paper)
        self.assertIn(f'{((173-81)-(185-155))/10:.1f} µg/L smaller',paper)

    def test_traceability(self):
        folder = Path(__file__).parent
        text = ''.join(q.read_text(encoding='utf-8') for q in folder.glob('*.md'))
        with (folder / 'evidence.csv').open(encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows),35)
        self.assertIn(f'[{len(rows)}-source evidence table](evidence.csv)',text)
        for key in ('id','source'):
            self.assertEqual(len({r[key] for r in rows}),len(rows))
        for row in rows:
            self.assertNotIn(None,row)
            self.assertTrue(all(row.values()))
            self.assertIn(row['source'],text)


class Contrasts(unittest.TestCase):
    def test_rounding_and_signs(self):
        for n,t,minimum in [(10,'3.383',6),(10,'3.498',6),(6,'2.90',4)]:
            for offset in (-1,0,1):
                # Even allowing a whole unit in the last printed place.
                z = F(t) + F(offset, 10**len(t.split('.')[1]))
                self.assertEqual(p.lower(n,z),minimum)
                for k in range(minimum,n+1):
                    d=p.witness(n,z,k)
                    self.assertEqual(sum(x>0 for x in d),k)
                    self.assertAlmostEqual(p.paired_t(d),float(z))
                    self.assertAlmostEqual(mean(d),1)

    def test_overlap_examples(self):
        for k in range(2,11):
            a,b = p.episodes(k)
            self.assertEqual(sum(x>0 and y>0 for x,y in zip(a,b)),k)
            for col,t in zip((a,b),p.T):
                self.assertAlmostEqual(p.paired_t(col),float(t))
            for w in (0,.01,.5,.8,1):
                avg = [x*w+y*(1-w) for x,y in zip(a,b)]
                self.assertGreaterEqual(sum(v>0 for v in avg),6)

    def test_components(self):
        for k in range(2,11):
            for row in p.episodes(k):
                for v in row:
                    for sign in (-1,1):
                        parts = p.decompose(v, sign*.1)
                        self.assertTrue(all(0 <= .5+x <= 1 for x in parts))
                        self.assertAlmostEqual(mean(parts),v*.05)
                        self.assertGreater(sign*parts[0],0)

    def test_boundary_and_exceptions(self):
        self.assertEqual(p.lower(10,3),5)
        self.assertEqual(p.witness(10,3,5),[2.]*5+[0.]*5)
        for k in (1,11):
            with self.assertRaises(ValueError):
                p.episodes(k)
        for n,t,k in [(6,2.90,3),(10,1,10),(1,1,1),(3,0,2)]:
            with self.assertRaises(ValueError):
                p.witness(n,t,k)

    def test_reference_t_quantiles(self):
        for df,q in [(1,12.706205),(2,4.302653),(5,2.570582),(9,2.262157),(19,2.093024)]:
            self.assertAlmostEqual(p.t_p(q,df),.05,6)
            self.assertAlmostEqual(p.t_p(-q,df),.05,6)
            self.assertAlmostEqual(p.t_p(0,df),1)
        self.assertAlmostEqual(p.t_p(1,1),.5)
        self.assertAlmostEqual(p.t_p(2.9,5)*21,.709605,5)

    def test_published_output(self):
        self.assertEqual(Path(__file__).with_name('paired.txt').read_text(),p.render()+'\n')


class Counts(unittest.TestCase):
    def test_all_small_margins(self):
        for minimum in (0,1):
            for total in range(5,11):
                rows = [r for r in itertools.combinations_with_replacement(range(minimum,total+1),4) if sum(r)==total]
                for code in range(1,13):
                    exact = [r for r in rows if (2*code-1)**2*48 <=
                             400*(4*sum(x*x for x in r)-total**2) < (2*code+1)**2*48]
                    self.assertEqual(list(c.margins(4,total,code,minimum)),exact)

    def test_pairing_against_all_permutations(self):
        rows = list(itertools.combinations_with_replacement(range(4),4))
        for x in rows:
            for y in rows:
                possibilities=[c.wins(x,q) for q in itertools.permutations(y)]
                for flag,fn in [(False,min),(True,max)]:
                    z = c.pair(x,y,flag)
                    self.assertEqual(sorted(z),list(y))
                    self.assertEqual(c.wins(x,z),fn(possibilities))

    def test_full_envelopes(self):
        for m,low,shapes in [(0,3,(130,983)),(1,5,(118,372))]:
            dims, extremes=c.envelope(m)
            self.assertEqual(dims,shapes)
            for (x,y),k in zip(extremes,(low,19)):
                self.assertEqual(c.wins(x,y),k)
                self.assertEqual((sum(x),sum(y)),(67,51))
                self.assertTrue(.15<=c.sem(x)<.25 and .25<=c.sem(y)<.35)
                self.assertGreaterEqual(min(x+y),m)
                if m:
                    self.assertLess(p.t_p(p.paired_t([a-b for a,b in zip(x,y)]),19),.05)

    def test_additional_significance_filter(self):
        self.assertEqual(p.lower(20,2.093024),4)
        z=[2]*3+[3]*7+[4]*6
        x,y=[4]*4+z, [0]*4+z
        self.assertEqual((sum(x),sum(y)),(67,51))
        self.assertTrue(.15<=c.sem(x)<.25 and .25<=c.sem(y)<.35)
        self.assertLess(p.t_p(p.paired_t([a-b for a,b in zip(x,y)]),19),.05)

    def test_saved_outputs(self):
        self.assertEqual(Path(__file__).with_name('counts.txt').read_text(),c.render()+'\n')
        self.assertEqual(Path(__file__).with_name('examples.js').read_text(),export.script())


if __name__ == '__main__':
    unittest.main()
