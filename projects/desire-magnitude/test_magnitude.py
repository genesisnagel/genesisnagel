import contextlib
import io
import math
from statistics import stdev, mean
import unittest

import magnitude as m
from witnesses import examples


class TestMagnitude(unittest.TestCase):
    def test_ordinal(self):
        self.assertEqual(m.pool("Khanna","active","after"),[(0,2,22,14)])
        self.assertEqual(m.pool("Khanna","placebo","after"),[(3,33,0,2),(4,30,3,1),(5,27,6,0)])
        self.assertEqual(m.pool('Ebrahimpour','active','after'),[(0,0,0,2,22,22)])
        self.assertEqual(len(m.pool('Ebrahimpour','placebo','after')),38)

    def test_robust(self):
        for trial in ['Khanna','Ebrahimpour']:
            self.assertEqual(m.ordinal(trial),m.ordinal(trial,2))

    def test_non_linear_identity(self):
        for trial in ['Khanna','Ebrahimpour']:
            for arm in ['active','placebo']:
                for freq in m.pool(trial,arm,'after'):
                    for p in [.5,1,2,4]:
                        raw=sum(v*(i/(len(freq)-1))**p for i,v in enumerate(freq))/sum(freq)
                        self.assertAlmostEqual(m.score(m.tails(freq),p),raw)

    def test_reversal(self):
        x,y=[m.ordinal(k) for k in ['Khanna','Ebrahimpour']]
        def effect(t,p):
            return m.envelope(t['post'],t['pre'],p)
        self.assertGreater(effect(x,1)[0],effect(y,1)[1])
        self.assertLess(effect(x,4)[1],effect(y,4)[0])
        self.assertAlmostEqual(effect(x,1)[2],100*48/114)
        self.assertLess(effect(y,4)[2],effect(x,4)[3])

    def test_subset(self):
        self.assertEqual(m.needed(50,1.62,47,1.09),[30])
        self.assertEqual(m.needed(50,1.26,46,1.09),[13])
        self.assertEqual(m.needed(50,1,47,1),[3])

    def test_witnesses(self):
        studies={r['study']:r for r in m.rows('peaks') if r['condition']=='B'}
        out={}
        for study,world,gap,x,y in examples():
            row=studies[study]
            for a,mn,sd in [(x,'mean','sd'),(y,'control','control_sd')]:
                self.assertAlmostEqual(mean(a),float(row[mn]))
                self.assertAlmostEqual(stdev(a),float(row[sd]))
                self.assertTrue(all(0<=v<=100 for v in a))
                self.assertEqual(len(a),int(row['n']))
            out[study,world]=gap
            _,lo,hi=m.peak(row)
            self.assertTrue(lo<=gap<=hi)
        self.assertGreater(out['Johnson',1],out['Berry',1])
        self.assertLess(out['Johnson',2],out['Berry',2])

    def test_bounds_small(self):
        from itertools import product
        for x in product([0,2,10],repeat=5):
            for k in [1,2,3,4,5]:
                lo,hi=m.subgroup(mean(x),stdev(x),5,k,0,10,0)
                self.assertTrue(lo-1e-10<=mean(x[:k])<=hi+1e-10)

    def test_archive(self):
        self.assertEqual(len({r['pmid'] for r in m.rows('discovery')}),556)
        s=io.StringIO()
        with contextlib.redirect_stdout(s):
            m.calc()
        self.assertEqual(s.getvalue(),(m.ROOT/'results.txt').read_text())


if __name__=='__main__':
    unittest.main()
