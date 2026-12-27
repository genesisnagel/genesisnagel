"""Regression checks for the review edition. Run with python3 scripts/test_timelines.py."""
from collections import Counter
import json
from common import load, ROOT

rows = load()
page = (ROOT / 'index.html').read_text(encoding='utf-8')
data, _ = json.JSONDecoder().raw_decode(page.split('const D=', 1)[1])
assert len(data) == len(rows) == 2128
assert Counter(d[1] for d in data)[1938] == 893
assert sum(bool(d[8]) for d in data) == 129
for d, r in zip(data, rows):
    assert (d[0], d[1], d[3]) == (r['no'], r['year'], r['place'])
    assert d[18:] == [int(r[k] or 0) for k in ('deaths_low', 'deaths_high')]
    assert bool(d[8]) == any(d[18:])
assert [d[2] for d in data if d[3] == 'Lviv' and d[1] == 1941] == ['1 July 1941', 'July 1941']
print('Verified all timeline records and bounds.')
