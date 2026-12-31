import unittest
import sensitivity as s
import export
from audit import ROOT


class Stress(unittest.TestCase):
    def test_shift(self):
        self.assertEqual(s.shift((1,1,2,2,3,4),2),(0,0,1,1,2,9))
        self.assertGreater(s.stress(1)[0],.5)
        self.assertLess(s.stress(2)[1],.5)

    def test_mix(self):
        rows=list(s.bands())
        self.assertEqual(sum(i for i,_ in rows),89)
        self.assertTrue(all(v>0 for _,v in rows))
        self.assertAlmostEqual(s.standardized(rows[:-1]),1.27205882352941)

    def test_gaps(self):
        self.assertAlmostEqual(s.responder_gap(1)[0],33/46-30/43)
        self.assertAlmostEqual(s.responder_gap(1,True)[0],-4/50)
        self.assertLess(s.responder_gap(3)[0],0)

    def test_live_data(self):
        self.assertEqual((ROOT/'data.js').read_text(encoding='utf-8'),export.render())
        atlas=export.model()['atlas']
        self.assertEqual(len({x['lead'] for x in atlas}),38)
        self.assertTrue(all(i.isdigit() for x in atlas for i in x['pmids'].split()))


if __name__ == "__main__":
    unittest.main()
