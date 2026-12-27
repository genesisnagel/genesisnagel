"""Regression checks for the review edition. Run with python3 scripts/test_timelines.py."""
from collections import Counter
import json
from common import load, ROOT

rows = load()
page = (ROOT / 'index.html').read_text(encoding='utf-8')
data, _ = json.JSONDecoder().raw_decode(page.split('const D=', 1)[1])
assert len(data) == len(rows) == 2128
assert Counter(d[1] for d in data)[1938] == 893
assert sum(bool(d[8]) for d in data) == 136
expected = {'Aad58c45d69': [400, 400], 'S5c780dd743': [15, 15], 'N7b49ff461f': [2, 2], 'N1de844f669': [49, 49], 'N51df8b6441': [400, 0], 'N82829169fe': [80, 0], 'N6ec72eb252': [340, 0]}
by_id = {r['id']: d for d, r in zip(data, rows)}
for key, bounds in expected.items():
    assert by_id[key][18:] == bounds
assert 'Missing figures are unknown' not in page
assert 'not given in the source' not in page
for d, r in zip(data, rows):
    assert (d[0], d[1], d[3]) == (r['no'], r['year'], r['place'])
    assert d[18:] == [int(r[k] or 0) for k in ('deaths_low', 'deaths_high')]
    assert bool(d[8]) == any(d[18:])
assert [d[2] for d in data if d[3] == 'Lviv' and d[1] == 1941] == ['1 July 1941', 'July 1941']
print('Verified all timeline records and bounds.')
