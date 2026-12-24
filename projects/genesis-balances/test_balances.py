import unittest
from itertools import permutations
from balances import HERE, VERSES, Fraction, census, expectation, json, sample, score


def direct(words):
    spans = []
    for i in range(len(words)):
        for j in range(i+1, min(i+4, len(words))+1):
            letters = ''.join(words[i:j]).translate(str.maketrans('ץףןםך', 'צפנמכ'))
            spans.append((i+1, j, sorted(letters), sum(map(score, words[i:j]))))
    eligible = 0
    hits = []
    for i,j,a,x in spans:
        for k,l,b,y in spans:
            if j < k and a != b:
                eligible += 1
                if x == y:
                    hits.append([i,j,k,l,x])
    return eligible, hits


class Checks(unittest.TestCase):
    def test_text(self):
        self.assertEqual((len(VERSES), sum(map(len, VERSES))), (31,434))
        self.assertEqual(list(map(score, VERSES[0])), [913,203,86,401,395,407,296])
        self.assertEqual(score('ךםןףץ'), 280)

    def test_exclusions(self):
        self.assertEqual(census(['אב','בא']), (0, []))
        self.assertEqual(census(['כן','נך']), (0, []))
        self.assertEqual(census(['א','ב','א'])[1], [])
        self.assertEqual(census(['ג','א','ב'])[1], [[1,1,2,3,3]])

    def test_all(self):
        data = json.loads((HERE/'results.json').read_text())
        self.assertEqual(len(data['results']), 31)
        for i, words in enumerate(VERSES):
            n, hits = direct(words)
            self.assertEqual(census(words), (n, hits))
            self.assertEqual(data['results'][i], dict(verse=i+1, candidates=n,
                             matches=hits, mean=str(expectation(words))))
        self.assertEqual(data['shuffles'], list(sample()))

    def test_blocks(self):
        for text in ('א ב ג ד ה ו', 'א ב ג ג בא אב', 'ד א ג ה ב'):
            counts = [len(direct(p)[1]) for p in permutations(text.split())]
            self.assertEqual(expectation(text.split()), Fraction(sum(counts),len(counts)))
