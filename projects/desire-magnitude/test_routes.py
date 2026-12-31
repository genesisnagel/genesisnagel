import unittest
import io
import contextlib
from itertools import product
from urllib.parse import urlsplit
from magnitude import ROOT, rows, limits
from routes import compatible, report, peak_sensitivity
from witnesses import near_tie, threshold
from export import bundle


class TestRoutes(unittest.TestCase):
    def test_crossover(self):
        states=compatible()
        self.assertEqual([limits(v) for v in zip(*states)],[(7,10),(2,4),(5,10),(0,3)])
        self.assertEqual(limits(u-v for u,v,*_ in states),(3,8))

    def test_brute_force(self):
        design=[(1,3),(2,2)]
        groups={}
        for a,b,c,d,e,f,g,h in product((0,1),repeat=8):
            counts=(a+e+f,b+c+d+g+h)
            v=b+c+d
            diff1=a*3-v
            diff2=e+f-g-h
            groups.setdefault(counts,set()).add((a+(e+f>0),(v>0)+(g+h>0),
                                                (diff1>0)+(diff2>0),(diff1<0)+(diff2<0)))
        for k,z in groups.items():
            self.assertEqual(set(compatible(*k,design)),z)

    def test_all_settings(self):
        for h in [i/10 for i in range(481)]+[threshold()]:
            (_,j,j2),(_,b,b2)=near_tie(h)
            self.assertAlmostEqual(j2-j,h)
            self.assertAlmostEqual(b-b2,h)
            self.assertAlmostEqual(j-b,30.92-h*(1/3+6/19))
        self.assertAlmostEqual(j,b)
        self.assertAlmostEqual(threshold(),47.6335135135)

    def test_paired(self):
        for r in rows("peaks"):
            a,b=peak_sensitivity(r,-.5)
            c,d=peak_sensitivity(r,.5)
            self.assertTrue(a<c<d<b)
            self.assertAlmostEqual((a+b)/2,float(r['mean'])-float(r['control']))

    def test_clinical(self):
        clinical=rows("clinical")
        for r in clinical:
            if r['active_gain']:
                self.assertAlmostEqual(float(r['active_gain'])-float(r['comparator_gain']),float(r['contrast']))
            if r['lo']:
                self.assertTrue(float(r['lo'])<float(r['contrast'])<float(r['hi']))
        self.assertEqual(len(clinical),13)
        self.assertEqual(max(float(r['contrast']) for r in clinical),2.32)

    def test_map(self):
        a=rows('map')
        self.assertEqual(len(a),len({r['substance'] for r in a}))
        self.assertEqual(len(a),85)
        self.assertEqual({v for r in a for v in r['previous'].split()},
                         {p+str(i+1) for p,n in [('A',38),('E',29)] for i in range(n)})
        for r in a:
            self.assertTrue(r['reading'] and r['sources'])
            for url in r['sources'].split():
                u=urlsplit(url)
                self.assertTrue(u.scheme=='https' and u.netloc and not u.username)

    def test_export(self):
        self.assertEqual((ROOT/'data.js').read_text(encoding='utf8'),bundle())
        s=io.StringIO()
        with contextlib.redirect_stdout(s):
            report()
        self.assertEqual(s.getvalue(),(ROOT/'routes.txt').read_text())


if __name__=='__main__':
    unittest.main()
