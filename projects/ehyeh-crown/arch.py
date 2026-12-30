"""Do the divine Names follow the deeds assigned to them?  Arch Nagel.
Python 3.10+, standard library only.  Usage: python3 arch.py [path/to/tanach.tsv]
Default path: ../tanach-balances/tanach.tsv

SOURCE. Exodus Rabbah 3:6, on Exodus 3:14: 'I am called according to My deeds.
When I judge the creatures I am called Elohim, when I make war on the wicked
Tzevaot, when I suspend a person's sins El Shaddai, when I have mercy on My
world YHWH.'

DESIGN, written before the first count (2026-12-29).
 * All of Exodus is left out: it holds the verse and the midrash's prooftext.
 * NAME of a verse: YHWH-only or Elohim-only, free-standing or with a prefix.
   Forms with a possessive ending are not counted. Verses with 'other gods' out.
 * DEED of a verse: contains a judging word or a mercy word, not both.
 * PRIMARY, one test, one-sided: among verses with one such name and one such
   deed, is Elohim over-represented with judging, YHWH with mercy?  Exact
   conditional test, margins fixed inside each stratum.  Strata: books, with
   Psalms split into its five parts because Psalms 42-83 favour Elohim anyway.
 * FALSIFICATION / SENSITIVITY, not extra chances to win:
   A leave out each stratum;  B jackknife by chapter;  C drop echoes of the
   prooftext and the refrain 'for His mercy is forever';  D name within three
   words of the deed;  E 2,000 pairs of placebo word lists with matched verse
   counts;  F each half of the claim separately;  G all four names by four
   deeds, ranking the midrash's matching among all 24 matchings;
   H twin verses in which the same sentence appears with the other name.

ADDED AFTER THE FIRST RUN, and so exploratory:
 * CORRECTED, in two steps.  The printed word forms showed that the planned
   patterns caught proper names such as Midian (first correction, primary
   p = .046).  Independent review then found further false matches, including
   'my field', 'breasts' and Zurishaddai read as Shaddai, human armies read as
   Tzevaot, Elisha son of Shaphat, 'our hands', 'we give thanks', 'her womb'.
   Only the planned run and the final corrected run are printed.
 * I  the verse's own deeds, saying (root amar) and sending (root shalach):
   which Name do they accompany?  Two-sided, Bonferroni for two verbs.
 * J  who speaks to Moses: 'said/spoke NAME to Moses' across the Torah.
"""
import re, sys, random
from collections import Counter, defaultdict
from itertools import permutations
from math import comb, log, sqrt, erfc

path = sys.argv[1] if len(sys.argv) > 1 else '../tanach-balances/tanach.tsv'
V = {}
for l in open(path, encoding='utf8').read().splitlines():
    r, t = l.split('\t'); V[r] = t.split()
P = '[ובכלמשה]{0,3}'
NAME = {'Y': re.compile(f'{P}יהוה$'), 'E': re.compile(f'{P}אלהים$'),
        'T': re.compile(f'{P}צבאות$'), 'S': re.compile(f'{P}שדי$')}
BAD = re.compile('יהושפט|יושפט|אלישפט|שפטיה|שפטן|חסדיה')
DEED = {
 'judge': re.compile(f'.*(שפט|שופט|שפוט)|{P}(דין|דיני|דינו|דינך|דנני|ידין|תדין|ידינו|דינו)$'),
 'mercy': re.compile('.*(רחמ|רחום|חסד)|ו?[יתאנ]רחם$'),
 'war':   re.compile('.*(מלחמ|נלחם|נלחמ|ילחם|ילחמ|תלחם|תלחמ|להלחם)'),
 'sin':   re.compile(f'{P}(עונ|עון$|חטא|פשע)|.*סלח')}
isname = lambda k, w: bool(NAME[k].match(w))
CLEAN = False
WRONG = re.compile('[ובכלמשה]{0,3}(מדין|מדיני|ירחמאל|ירחמאלי|שמעון|שמעוני|מעון|מעונ.*|הודינו|ידינו)$')
SHADDAI = set("""Gen.17.1 Gen.28.3 Gen.35.11 Gen.43.14 Gen.48.3 Gen.49.25 Num.24.4 Num.24.16 Isa.13.6
 Ezek.1.24 Ezek.10.5 Joel.1.15 Ps.68.15 Ps.91.1 Ruth.1.20 Ruth.1.21""".split())     # and every case in Job
ARMIES = set('Deut.20.9 1Sam.2.22 1Kgs.2.5 Jer.3.19 Ps.68.13 Song.2.7 Song.3.5 1Chr.27.3'.split())
WOMB = set('Gen.29.31 Gen.30.22 1Sam.1.5 1Sam.1.6'.split())
isdeed = lambda d, w: bool(DEED[d].match(w)) and not BAD.search(w) and not (CLEAN and WRONG.match(w))

def stratum(ref):
    b, c, _ = ref.split('.'); c = int(c)
    return b if b != 'Ps' else 'Ps' + str(1 + sum(c > x for x in (41, 72, 89, 106)))
def hits(ref, w, d):
    """Words of verse ref that count for deed d."""
    out = []
    for i, x in enumerate(w):
        if not isdeed(d, x): continue
        if CLEAN and d == 'mercy' and (ref in WOMB and x == 'רחמה' or x == 'ירחם' and ref.split('.')[0] in ('1Sam', '1Chr', '2Chr', 'Neh')): continue
        if CLEAN and d == 'judge' and x in ('שפט', 'ושפט') and (i and w[i-1] == 'בן' or w[i+1:i+2] == ['בן'] or ref.startswith('1Chr')): continue
        out.append(i)
    return out
def deeds(ref, w): return {d for d in DEED if hits(ref, w, d)}
def names(ref, w):
    n = {k for k in NAME if any(isname(k, x) for x in w)}
    if CLEAN and ref not in SHADDAI and not ref.startswith('Job.'): n.discard('S')
    if CLEAN and ref in ARMIES: n.discard('T')
    return n
R = []
for ref, w in V.items():
    if ref.startswith('Exod.') or any(x.endswith('אחרים') for x in w): continue
    R.append(dict(ref=ref, w=w, s=stratum(ref), ch=ref.rsplit('.', 1)[0],
                  n=names(ref, w),
                  d=deeds(ref, w)))

def one(have, a, b): return a if a in have and b not in have else b if b in have and a not in have else None
def table(rows, da=lambda r: one(r['d'], 'judge', 'mercy')):
    t = defaultdict(lambda: [0, 0, 0, 0])          # E1 E2 Y1 Y2
    for r in rows:
        n, d = one(r['n'], 'E', 'Y'), da(r)
        if n and d: t[r['s']][(0 if n == 'E' else 2) + (d in ('mercy', 'no', 2))] += 1
    return dict(t)
def exact(t, lower=False):
    pmf, obs = {0: 1.0}, 0
    for a, b, c, d in t.values():
        N, K, n = a+b+c+d, a+c, a+b; obs += a; new = defaultdict(float)
        for k in range(max(0, n+K-N), min(n, K)+1):
            q = comb(K, k)*comb(N-K, n-k)/comb(N, n)
            for i, p in pmf.items(): new[i+k] += p*q
        pmf = new
    return min(1, sum(p for i, p in pmf.items() if (i <= obs if lower else i >= obs)))
def mh(t):
    x = sum(a*d/(a+b+c+d) for a, b, c, d in t.values()); y = sum(b*c/(a+b+c+d) for a, b, c, d in t.values())
    return x/y if x and y else (float('inf') if x else 0.0)
def zed(t):
    o = v = 0
    for a, b, c, d in t.values():
        N = a+b+c+d
        if N > 1: o += a-(a+b)*(a+c)/N; v += (a+b)*(c+d)*(a+c)*(b+d)/N/N/(N-1)
    return o/sqrt(v) if v else 0.0
def tot(t): return [sum(x) for x in zip(*t.values())] if t else [0]*4
def say(lab, t): print(f'{lab}: E-judge/E-mercy/Y-judge/Y-mercy {tot(t)}, odds ratio {mh(t):.2f}, p {exact(t):.4g}, opposite p {exact(t, True):.4g}')

def main():
    print('verse check', ' '.join(V['Exod.3.14']))
    print('verses outside Exodus', len(R), 'names', Counter(k for r in R for k in r['n']), 'deeds', Counter(k for r in R for k in r['d']))
    for d in DEED: print(' forms', d, Counter(r['w'][i] for r in R for i in hits(r['ref'], r['w'], d)).most_common(14))
    T = table(R); say('\nPRIMARY', T)
    print(' unstratified odds ratio', round(mh({'all': tot(T)}), 2))
    for s, t in T.items():
        if (t[0]+t[1])*(t[2]+t[3]) and (t[0]+t[2])*(t[1]+t[3]): print('  informative', s, t)
    A = [(exact({k: v for k, v in T.items() if k != s}), round(mh({k: v for k, v in T.items() if k != s}), 2), s) for s in T]
    print('A leave one out: smallest and largest p', min(A), max(A))
    chs = sorted({r['ch'] for r in R if one(r['n'], 'E', 'Y') and one(r['d'], 'judge', 'mercy')})
    full = log(mh(T)); L = [log(mh(table([r for r in R if r['ch'] != c]))) for c in chs]
    m = sum(L)/len(L); se = sqrt((len(L)-1)/len(L)*sum((x-m)**2 for x in L))
    print(f'B {len(chs)} chapters, log OR {full:.3f}, jackknife se {se:.3f}, one-sided p {erfc(full/se/sqrt(2))/2:.4g}, 95% OR {2.718281828**(full-1.96*se):.2f}-{2.718281828**(full+1.96*se):.2f}')
    say('C no echoes', table([r for r in R if not (any('רחום' in x for x in r['w']) or 'לעולם חסדו' in ' '.join(r['w']))]))
    def near(r):
        out = set()
        for d in ('judge', 'mercy'):
            at = hits(r['ref'], r['w'], d)
            if any(abs(i-j) <= 3 for i in at for j, x in enumerate(r['w']) if isname('E', x) or isname('Y', x)): out.add(d)
        return one(out, 'judge', 'mercy')
    say('D within three words', table(R, near))
    # E placebo
    rng = random.Random(314); use = [r for r in R if one(r['n'], 'E', 'Y')]
    where = defaultdict(set)
    for i, r in enumerate(use):
        for x in sorted(set(r['w'])): where[x].add(i)   # sorted: repeatable draws
    skip = lambda x: any(isname(k, x) for k in NAME) or any(isdeed(k, x) for k in DEED)
    bins = defaultdict(list)
    for x, s in where.items():
        if not skip(x): bins[int(2*log(len(s)))].append(x)
    forms = {d: [x for x in where if isdeed(d, x)] for d in ('judge', 'mercy')}
    zs, z0 = [], zed(T)
    for _ in range(2000):
        g = [set().union(*(where[rng.choice(bins[int(2*log(len(where[x])))])] for x in forms[d])) for d in ('judge', 'mercy')]
        t = defaultdict(lambda: [0]*4)
        for i in g[0] ^ g[1]: t[use[i]['s']][(0 if one(use[i]['n'], 'E', 'Y') == 'E' else 2)+(i in g[1])] += 1
        zs.append(zed(t))
    m = sum(zs)/2000; sd = sqrt(sum((x-m)**2 for x in zs)/2000)
    print(f'E real z {z0:.2f}; placebo mean {m:.2f} sd {sd:.2f}; placebo >= real {sum(x >= z0 for x in zs)}/2000, p {(1+sum(x >= z0 for x in zs))/2001:.4g}')
    for d in ('judge', 'mercy', 'war', 'sin'):
        t = table(R, lambda r: 'yes' if d in r['d'] else 'no')
        print(f'F {d}: Elohim verses {tot(t)[0]}/{sum(tot(t)[:2])}, YHWH verses {tot(t)[2]}/{sum(tot(t)[2:])}, stratified OR (Elohim) {mh(t):.2f}, p Elohim-more {exact(t):.4g}, p YHWH-more {exact(t, True):.4g}')
    # G: verse may carry several names; observed over stratum-expected
    dl = ['judge', 'war', 'sin', 'mercy']; nl = ['E', 'T', 'S', 'Y']; M = {}
    ref = [r for r in R if r['n']]; bys = defaultdict(list)
    for r in ref: bys[r['s']].append(r)
    for n in nl:
        for d in dl:
            o = sum(n in r['n'] and d in r['d'] for r in ref)
            e = sum(sum(n in r['n'] for r in q)*sum(d in r['d'] for r in q)/len(q) for q in bys.values())
            M[n, d] = (o, e, log((o+.5)/(e+.5)))
        print('G', n, {d: f'{M[n, d][0]} seen, {M[n, d][1]:.1f} expected' for d in dl})
    sc = {p: sum(M[n, d][2] for n, d in zip(nl, p)) for p in permutations(dl)}
    print('G midrash matching ranks', 1+sum(v > sc[tuple(dl)] for v in sc.values()), 'of 24; best', max(sc, key=sc.get), 'for', nl)
    # H twins
    Y = [(r, set(r['w'])) for r in R if one(r['n'], 'E', 'Y') == 'Y']; E = [(r, set(r['w'])) for r in R if one(r['n'], 'E', 'Y') == 'E']
    c = Counter()
    for a, x in Y:
        for b, y in E:
            if a['ch'] == b['ch'] or min(len(x), len(y)) < 5: continue
            j = len(x & y)/len(x | y)
            if j >= .5: c['twins'] += 1; print('H', a['ref'], b['ref'], round(j, 2), 'deeds', sorted(a['d']), sorted(b['d'])); c['same deeds'] += a['d'] == b['d']; c['with judge or mercy in both'] += bool(a['d'] & b['d'] & {'judge', 'mercy'})
    print('H', dict(c))

def verse_deeds():
    print('\n=== EXPLORATORY: the deeds of Exodus 3:14 itself ===')
    pats = {'say': re.compile('ו?[יתאנ]?אמר(ו|ת|תי|תם|ה)?$'), 'send': re.compile('ו?[יתאנ]?שלח(ו|ת|תי|תיך|תיו|תים|ה|ני|ך|נו|ם|הו|תני)?$')}
    for lab, rx in pats.items():
        print(' forms', lab, Counter(x for r in R for x in r['w'] if rx.match(x)).most_common(8))
        # 'done by the Name' proxy: Name directly before or after the verb
        def adj(r):
            w = r['w']
            return 'yes' if any(rx.match(x) and any(0 <= j < len(w) and re.match('(יהוה|אלהים)$', w[j]) for j in (i-1, i+1)) for i, x in enumerate(w)) else 'no'
        t = table(R, adj); lo, hi = exact(t, True), exact(t)
        print(f'I {lab} beside the Name: Elohim {tot(t)[0]}/{sum(tot(t)[:2])}, YHWH {tot(t)[2]}/{sum(tot(t)[2:])}, stratified OR (Elohim) {mh(t):.2f}, two-sided p x2 verbs {min(1, 4*min(lo, hi)):.4g}')
        q = {k: v for k, v in t.items() if k != 'Gen'}
        print(f'  without Genesis: {tot(q)}, OR {mh(q):.2f}, p {min(1, 4*min(exact(q, True), exact(q))):.4g}')
    say = re.compile('ו?[יתאנ]?אמר(ו|ת|תי|תם|ה)?$')
    def beside(w, i): return any(0 <= j < len(w) and re.match('(יהוה|אלהים)$', w[j]) for j in (i-1, i+1))
    for lab, test in (('say, not beside the Name', lambda w, i: not beside(w, i)),
                      ('say beside the Name, without koh amar', lambda w, i: beside(w, i) and not (i and w[i-1] == 'כה'))):
        t = table(R, lambda r: 'yes' if any(say.match(x) and test(r['w'], i) for i, x in enumerate(r['w'])) else 'no')
        print(f'I {lab}: {tot(t)}, OR {mh(t):.2f}, two-sided p, uncorrected {min(1, 2*min(exact(t, True), exact(t))):.4g}')
    c, wide = defaultdict(list), defaultdict(list)
    for ref, w in V.items():
        if ref.split('.')[0] not in ('Gen', 'Exod', 'Lev', 'Num', 'Deut'): continue
        for i in range(len(w)-3):
            if w[i] in ('ויאמר', 'וידבר') and w[i+1] in ('יהוה', 'אלהים') and w[i+2:i+4] == ['אל', 'משה']: c[w[i+1]].append(ref)
    for ref, w in V.items():                      # wide: up to two extra words on either side of the Name
        if ref.split('.')[0] not in ('Gen', 'Exod', 'Lev', 'Num', 'Deut'): continue
        m = re.search(r'(?:^| )(?:ויאמר|וידבר)(?: [^ ]+){0,2} (יהוה|אלהים)(?: [^ ]+){0,2} אל משה(?: |$)', ' '.join(w))
        if m: wide[m[1]].append(ref)
    print('J by verb:', Counter((w[i], w[i+1]) for ref, w in V.items() if ref.split('.')[0] in ('Exod', 'Lev', 'Num', 'Deut') for i in range(len(w)-3)
          if w[i] in ('ויאמר', 'וידבר') and w[i+1] in ('יהוה', 'אלהים') and w[i+2:i+4] == ['אל', 'משה']))
    print('J wide pattern:', {k: len(v) for k, v in wide.items()}, 'Elohim at', wide['אלהים'])
    print('J to Moses:', {k: len(v) for k, v in c.items()}, 'Elohim at', c['אלהים'])

if __name__ == '__main__':
    print('=== AS PLANNED ==='); main()
    CLEAN = True
    for r in R: r['d'], r['n'] = deeds(r['ref'], r['w']), names(r['ref'], r['w'])
    print('\n=== CORRECTED WORD LISTS, after the first run ==='); main()
    verse_deeds()
