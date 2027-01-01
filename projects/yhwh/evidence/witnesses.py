"""Recheck the six whole spellings and report the selected competing series."""
from collections import Counter
from pathlib import Path
import sys
import json
import audit

root = Path(__file__).resolve().parent
tokens = 'ההרה הדרה הרודף הרדף ירדוף ירדף'.split()


def census(folder, out):
    rows = [(r, i, w, audit.bare(w)) for r, words in audit.verses(folder)
            for i, w in enumerate(words, start=1) if audit.bare(w) in tokens]
    audit.write(out, 'words', 'verse word form spelling', rows)
    freq = Counter(w for r, i, w, spelling in rows)
    expected = {'הָהָרָה': 13, 'הֲדָרָהּ': 2, 'הָרוֹדֵף': 1, 'יִרְדֹּף': 4,
                'יִרְדָּף': 1, 'יְרַדֶּף': 1, 'יִרַדֹּף': 1}
    assert freq == {audit.point(w): n for w, n in expected.items()}
    for token in tokens:
        print(token, sum(s == token for r, i, w, s in rows))


def compare():
    records = json.loads((root / 'vocalizations.json').read_text(encoding='utf-8'))['sets']
    by_id = {r['id']: r for r in records}
    assert len(by_id) == len(records)
    for entry in records:
        forms = entry['forms']
        assert len(forms) == 3
        assert all(len(f) == 4 and set(f) <= set('aqseio:-m') for f in forms)
        print(entry['id'], *(''.join(f[:3]) for f in forms))
    # Compare only Y H W. An unspecified last H does not settle its realization.
    first = [x[:3] for x in by_id['bahya']['forms']]
    assert first == [x[:3] for x in by_id['ibn_gaon']['forms']]
    # The JTS Bahir differs from the decoded whisper only at the start of form 2.
    jts = [x[:3] for x in by_id['bahir_jts']['forms']]
    assert jts[0] == ['q', 'q', 'q']
    assert jts[1:] == [x[:3] for x in by_id['bahir_treves']['forms'][1:]]
    differences = [(i, j, a, b) for i, (x, y) in enumerate(zip(first, jts), 1)
                   for j, (a, b) in enumerate(zip(x, y), 1) if a != b]
    assert differences == [(2, 1, 'q', 'a')]
    assert first[:2] == [x[:3] for x in by_id['milan']['forms']][:2]
    assert first[2] != by_id['milan']['forms'][2][:3]
    assert by_id['elhanan']['forms'][2][:3] == ['a', ':', 's']


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: python3 witnesses.py PATH_TO_wlc OUTPUT_DIRECTORY')
    out = Path(sys.argv[2])
    out.mkdir(exist_ok=True, parents=True)
    census(Path(sys.argv[1]), out)
    compare()
