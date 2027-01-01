"""Rebuild the three descriptive comparisons. Standard library, Python 3.10+."""
import csv
import hashlib
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
N = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
CONTROLS = set('ליהויריב ליהושפט ליהונתן ליהורם ליהוידע ליהואחז ליהושע ליהויקים'.split())


@lru_cache(maxsize=None)
def point(s):
    # Remove accents, meteg, punctuation and morphological separators.
    s = unicodedata.normalize('NFD', s)
    return re.sub(r'[^א-ת\u05b0-\u05bc\u05c1\u05c2\u05c7]', '', s)


@lru_cache(maxsize=None)
def bare(s):
    return re.sub('[^א-ת]', '', s)


def verses(folder):
    manifest = (HERE / 'books.tsv').read_text(encoding='utf-8').splitlines()
    if len(manifest) != 39:
        raise ValueError('Expected the 39 book files')
    for entry in manifest:
        book, expected = entry.split()
        data = (folder / book).read_bytes()
        blob = b'blob %d\0' % len(data) + data
        if hashlib.sha1(blob).hexdigest() != expected:
            raise ValueError('Unexpected Git blob for ' + book)
        root = ET.fromstring(data)
        for v in root.iter(N + 'verse'):
            yield v.attrib['osisID'], [point(''.join(w.itertext())) for w in v.findall(N + 'w')]


def neighbor(s):
    if bare(s).endswith('אדני'):
        if s.endswith('נָי'):
            return 'Adonai'
        return 'other-adny'
    return ''


def collect(src):
    names, joins, prefixes = [], [], []
    for ref, words in src:
        for j, w in enumerate(words):
            lft = words[j - 1] if j else ''
            rgt = words[j + 1] if j + 1 < len(words) else ''
            key = (ref, j + 1)
            form = bare(w)
            if form.endswith('יהוה'):
                if ('וִ' in w) == ('וָ' in w):
                    raise ValueError((ref, w))
                side = [a + '-' + neighbor(s) for a, s in [('after', lft), ('before', rgt)] if neighbor(s)]
                names.append((*key, w, '+'.join(side) or 'neither', 'i' if 'וִ' in w else 'q',
                              int('הֹ' in w), lft, rgt))
            if form in CONTROLS or form in ('ליהוה', 'לאדני'):
                tag = 'control' if form in CONTROLS else 'YHWH' if form == 'ליהוה' else neighbor(w)
                prefixes.append((*key, w, tag, w[:2]))
            if form.endswith('יהו') and bare(rgt).startswith('ה'):
                end = w[w.rindex('י'):]
                start = re.match('ה[^א-ת]*', rgt).group()
                hit = end in ('יָהוּ', 'יָּהוּ') and start == 'הַ'
                joins.append((*key, w, rgt, end, start, int(hit), int(bare(rgt) == 'הנביא')))
    return names, joins, prefixes


def write(out, name, header, rows):
    with (out / (name + '.tsv')).open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def report(names, joins, prefixes):
    print('YHWH endings', len(names))
    print('Context, point on waw, holam on first he (1 yes, 0 no)')
    for key, n in sorted(Counter(t[3:6] for t in names).items()):
        print(*key, n)
    print('Exact unprefixed יְהֹוָה', sum(t[2] == 'יְהֹוָה' for t in names))
    print('Adonai next to qamats', *(t[0] for t in names if 'Adonai' in t[3] and t[4] == 'q'))
    kinds = defaultdict(set)
    for row in names:
        kinds[row[0]].add(row[4])
    print('Both readings in a verse', *(ref for ref, v in kinds.items() if len(v) == 2))
    print('Lamed test')
    for key, n in sorted(Counter(t[3:] for t in prefixes).items()):
        print(*key, n)
    print('All yhw | h boundaries', len(joins))
    hits = [t for t in joins if t[6]]
    print('With the specified vowels', len(hits))
    print('With dagesh in yod', sum(t[4] == 'יָּהוּ' for t in hits))
    print('Second word is HNBYʾ', sum(t[7] for t in hits))
    print('Second word is HNBYʾ and first ends in Elijah or Isaiah',
          sum(t[7] for t in hits if bare(t[2]).endswith(('אליהו', 'ישעיהו'))))
    print('Other second words', sum(1 - t[7] for t in hits))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: python3 audit.py PATH_TO_wlc OUTPUT_DIRECTORY')
    out = Path(sys.argv[2])
    out.mkdir(exist_ok=True, parents=True)
    names, joins, prefixes = collect(verses(Path(sys.argv[1])))
    write(out, 'names', 'verse word form context waw holam previous next', names)
    write(out, 'joins', 'verse word left right end start match prophet', joins)
    write(out, 'lamed', 'verse word form group prefix', prefixes)
    report(names, joins, prefixes)
