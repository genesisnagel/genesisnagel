"""Which 'I will be' stands where a name stands?  Arch Nagel.
Python 3.10+, standard library only.  Usage: python3 arch.py path/to/tanach.tsv

DESIGN, fixed before the first run (the verse itself was already known):
 * Two word lists chosen by hand: NAMES and first-person imperfect VERBS.
 * All of Exodus is excluded from training and calibration.
 * Score of a token = log-ratio, name versus verb, of its previous word plus
   that of its next word.  Verse edges count as words.  A neighbour seen with
   neither class contributes 0.  Smoothing: pooled corpus frequency, weight 1.
 * Calibration leaves out the whole word being scored, so no word helps to
   recognise itself.
 * Primary endpoint: occurrence 3.  p = (1 + verb tokens scoring at least as
   high) / (1 + verb tokens).  Multiply by 3 for the three occurrences.
 * Sensitivities: next word only, previous word only, names without the divine
   ones, and a names list of the divine name alone.
"""
import sys
from collections import Counter
from math import log

NAMES = 'יהוה אלהים משה דוד אהרן יהושע שמואל ירמיהו אברהם יעקב יוסף שאול שלמה'.split()
VERBS = ('אלך אעשה אתן אשלח אדבר אשמע אבוא אקח אשים אביא אכרת אשמר אזכר אשוב אקום '
         'אעלה אקרא אשא אירא אבטח אראה אוכל אמצא אשב אכתב אענה אשאל אצא').split()
T = 'אהיה'
rows = [l.split('\t') for l in open(sys.argv[1], encoding='utf8').read().splitlines()]
verses = {r: v.split() for r, v in rows}
assert ' '.join(verses['Exod.3.14']) == ('ויאמר אלהים אל משה אהיה אשר אהיה ויאמר כה '
                                         'תאמר לבני ישראל אהיה שלחני אליכם')

def contexts(keep):
    out = {}
    for r, w in verses.items():
        if not keep(r): continue
        e = ['^'] + w + ['$']
        for i in range(1, len(e) - 1):
            out.setdefault(e[i], []).append((e[i-1], e[i+1], r))
    return out

C = contexts(lambda r: not r.startswith('Exod.'))
TARGET = contexts(lambda r: r == 'Exod.3.14')[T]
pool = [Counter(), Counter()]
for toks in C.values():
    for t in toks:
        pool[0][t[0]] += 1; pool[1][t[1]] += 1
size = sum(pool[0].values())

def train(words):
    c = [Counter(t[s] for w in words for t in C.get(w, [])) for s in (0, 1)]
    return c, sum(c[0].values())

def score(tok, nm, vb, sides=(0, 1)):
    total = 0
    for s in sides:
        a, b, x = nm[0][s][tok[s]], vb[0][s][tok[s]], tok[s]
        if a + b:
            q = pool[s][x] / size
            total += log((a + q) / (nm[1] + 1)) - log((b + q) / (vb[1] + 1))
    return total

def run(label, names, sides=(0, 1), show=False):
    nm, vb = train(names), train(VERBS)
    vs = []
    for w in VERBS:
        rest = train([x for x in VERBS if x != w])
        vs += [(score(t, nm, rest, sides), w, t) for t in C.get(w, [])]
    ns = []
    if len(names) > 1:
        for w in names:
            rest = train([x for x in names if x != w])
            ns += [score(t, rest, vb, sides) for t in C.get(w, [])]
    others = sorted(((score(t, nm, vb, sides), t) for t in C[T]), reverse=True)
    print(f'\n[{label}] name tokens {nm[1]}, verb tokens {vb[1]}')
    if ns:
        v = sorted(x[0] for x in vs); wins = 0
        from bisect import bisect_left, bisect_right
        for n in ns: wins += bisect_left(v, n) + bisect_right(v, n)
        print(f'  held-out separation (AUC) {wins / 2 / len(ns) / len(v):.3f}')
    for k, t in enumerate(TARGET, 1):
        s = score(t, nm, vb, sides)
        hi = sum(x[0] >= s for x in vs)
        p = (1 + hi) / (1 + len(vs))
        line = f'  #{k} {t[0]} _ {t[1]}: score {s:+.2f}, verbs >= {hi}/{len(vs)}, p {p:.5f}, x3 {min(1, 3*p):.5f}'
        if ns: line += f', names <= {sum(n <= s for n in ns)}/{len(ns)}'
        print(line + f', other {T} >= {sum(o[0] >= s for o in others)}/{len(others)}')
    if show:
        print('  parts prev/next:', [tuple(round(score(t, nm, vb, (s,)), 2) for s in (0, 1)) for t in TARGET])
        print('  top verbs:', [(round(a, 2), b, *t) for a, b, t in sorted(vs, reverse=True)[:8]])
        print('  top other', T, [(round(a, 2), *t) for a, t in others[:8]])

print('per word', {w: len(C.get(w, [])) for w in NAMES + VERBS + [T]})
run('primary', NAMES, show=True)
run('next word only', NAMES, (1,))
run('previous word only', NAMES, (0,))
run('human names only', NAMES[2:])
run('divine name only', NAMES[:1])
run('added after review: next word only, human names only', NAMES[2:], (1,))
print('\nWhat stands before שלחני, whole corpus:')
for r, w in verses.items():
    for i, x in enumerate(w):
        if x == 'שלחני': print(' ', r, ' '.join(w[max(0, i-3):i+2]))

# Separate exact control on the square: how easy is "n squared is a word"?
val = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [*range(1, 10), *range(10, 100, 10), 100, 200, 300, 400]))
val.update(zip('ךםןףץ', (20, 40, 50, 80, 90)))
types = Counter(x for w in verses.values() for x in w)
by = {}
for w in types: by.setdefault(sum(map(val.get, w)), []).append(w)
hit = [n for n in range(2, 32) if n*n in by]
print('\nn = 2..31 whose square is the value of some written word:', len(hit), 'of 30; missing', [n for n in range(2, 32) if n not in hit])
print('spellings worth 441:', len(by[441]), [(w, types[w]) for w in sorted(by[441], key=lambda w: (-types[w], w))[:6]])
three = [n for n in range(2, 32) if any(len(w) == 3 for w in by.get(n*n, []))]
print('  same letters as אמת:', [(w, types[w]) for w in by[441] if sorted(w.replace('ם', 'מ')) == sorted('אמת')])
print('same, three-letter words only:', len(three), 'of 30')
small = {w for w in types if 2 <= sum(map(val.get, w)) <= 31}
print('written words worth 2..31:', len(small), '; with a three-letter square word:', sum(sum(map(val.get, w)) in three for w in small))
print('distinct words of the verse with an attested square value:', [w for w in dict.fromkeys(verses['Exod.3.14']) if sum(map(val.get, w))**2 in by])
