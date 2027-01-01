"""Check the released rows using a second XML reader and editorial tags.

Parse the book files with minidom. Use OSHB lexical codes for the Name and
the neighboring title instead of the spelling rules in audit.py.
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path
from xml.dom import minidom
from unicodedata import normalize

root = Path(__file__).resolve().parent
folder, output = map(Path, sys.argv[1:])


def read(table):
    with (output / (table + '.tsv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


rows = {key: {(r['verse'], int(r['word'])): r for r in read(key)}
        for key in ['names', 'joins', 'lamed']}
assert [len(s) for s in rows.values()] == [6828, 103, 636]
lexemes = Counter()
for line in (root / 'books.tsv').read_text(encoding='utf-8').splitlines():
    with minidom.parse(str(folder / line.split()[0])) as doc:
        for v in doc.getElementsByTagName('verse'):
            words = [w for w in v.childNodes if w.nodeName == 'w']
            ids = [w.getAttribute('lemma').split('/')[-1] for w in words]
            text = [normalize('NFC', ''.join(c.data for c in w.childNodes if c.nodeType == 3))
                    for w in words]
            clean = [re.sub(r'[\u0591-\u05af\u05bd/]', '', t) for t in text]
            for ix, code in enumerate(ids):
                k = v.getAttribute('osisID'), ix + 1
                if code in ('3068', '3069', '3071+'):
                    row = rows['names'].pop(k)
                    lexemes[code] += 1
                    assert row['waw'] == ('i' if code == '3069' else 'q'), k
                    assert row['holam'] == str(int('הֹ' in clean[ix])), k
                    prev = ids[ix-1] if ix else ''
                    after = ids[ix+1] if ix+1 < len(ids) else ''
                    assert (row['context'] == 'after-Adonai') == (prev == '136' and clean[ix-1].endswith('נָי')), k
                    assert (row['context'] == 'before-Adonai') == (after == '136' and clean[ix+1].endswith('נָי')), k
                lemma = words[ix].getAttribute('lemma')
                if (lemma not in ('l/113','l/136') or clean[ix].endswith(('נִי','נָי','נֵי'))) and lemma in {'l/3068', 'l/136', 'l/113', 'l/3080', 'l/3092', 'l/3083',
                             'l/3088', 'l/3077', 'l/3059', 'l/3091', 'l/3079'}:
                    row = rows['lamed'].pop(k)
                    assert row['prefix'] == clean[ix][:2], k
                    assert row['prefix'] == ('לִ' if row['group'] == 'control' else 'לַ'), k
                if ix+1 == len(text):
                    continue
                if re.search(r'י[^א-ת]*ה[^א-ת]*ו[^א-ת]*$', text[ix]) and text[ix+1].startswith('ה'):
                    row = rows['joins'].pop(k)
                    found = re.search(r'יָּ?הוּ הַ', clean[ix]+' '+clean[ix+1])
                    assert row['match'] == str(int(bool(found))), k
                    assert row['prophet'] == str(int(ids[ix+1] == '5030' and
                                                   clean[ix+1].startswith('הַ'))), k
assert not any(rows.values()), {k:list(v)[:5] for k,v in rows.items()}
print('All three tables agree with the second pass.', dict(lexemes))
