"""Run from this directory with python3 -m unittest -v."""
from itertools import combinations_with_replacement, permutations, product
from statistics import mean, variance
import unittest
import audit as a


class TestAudit(unittest.TestCase):
    def test_distribution_checks(self):
        d=a.trial()
        self.assertEqual(d, a.trial(2))
        self.assertEqual(d["HBS"][0]["post"],{(22,22,2,0,0,0)})
        self.assertEqual(d["placebo"][1],[(5,30),(0,15),(0,8)])
        self.assertEqual(d["HBS"][1],[(33,46),(18,37),(6,20)])
        for arm,pre,post in (("placebo",(3.46,1.27),(3.25,1.25)),
                             ("HBS",(3.39,1.21),(1.56,.58))):
            for key,printed in (("pre",pre),("post",post)):
                hists=d[arm][0][key]
                pooled=set(a.pooled(sum(next(iter(hists))),*printed))
                self.assertLessEqual(hists,pooled)
        self.assertEqual(a.pooled(46,3.25,1.25),[])
        self.assertEqual(a.pooled(46,1.56,.58),[(22,22,2,0,0,0)])

    def test_permutation_oracle(self):
        # All small marginals by exhaustive pairings, independent of the greedy rule.
        choices=list(combinations_with_replacement([1,2,3,6],4))
        def hist(x):
            return tuple(x.count(i) for i in range(1,7))
        for before,after in product(choices,repeat=2):
            for k in (1,2,3):
                scores=[sum(i-j>=k for i,j in zip(before,ordered)) for ordered in permutations(after)]
                self.assertEqual((min(scores),max(scores)),a.improvements(hist(before),hist(after),k))

    def test_bounds_by_enumeration(self):
        # All four-person samples on a small grid, in every order.
        for x in product(range(-2,4),repeat=4):
            if sum(x)<=0 or min(x)==max(x):
                continue
            f=4*mean(x)**2/variance(x)
            for m in range(1,5):
                low,high,k=a.bounds(4,m,mean(x),f)
                self.assertLessEqual(low-1e-10,mean(x[:m]))
                self.assertGreaterEqual(high+1e-10,mean(x[:m]))
                self.assertLessEqual(k,sum(z>0 for z in x[:m]))

    def test_witness(self):
        x=a.bounds(19,13,10.32,6.48)[0]
        d=[x]*13+[(19*10.32-13*x)/6]*6
        self.assertLess(x,0)
        self.assertAlmostEqual(19*mean(d)**2/variance(d),6.48)
        self.assertTrue(all(0<=z+6.47<=100 for z in d))

    def test_checks(self):
        self.assertEqual([r[0] for r in a.columns() if r[3]<.02],["desire","arousal","erection"])
        self.assertEqual(a.beat((0,1),(0,1)),.5)
        self.assertEqual(a.beat((3,0),(0,7)),1)
        self.assertEqual([a.contrast(r)[-1] for r in a.load("contrasts")],[0,2,3,5,0,0,0,2])
        self.assertEqual(len({r["pmid"] for r in a.load("ids")}),163)

    def test_display(self):
        import classify
        rows=a.load("evidence")
        self.assertEqual(len(rows),29)
        self.assertEqual({r["compound"] for r in rows if classify.group(r).startswith("Male ")},
                         {"Herbal Based Syrup","Cabergoline","Gamma-hydroxybutyrate","Cocaine"})
        self.assertFalse(any(classify.group(r)=="Male direct desire within hours" for r in rows))
        self.assertEqual(len({r["source"] for r in rows}),25)


if __name__ == "__main__":
    unittest.main()
