"""Write docs/index.html, a single offline page."""
import json
from common import *

rows = load()
src = sorted({r[k] for r in rows for k in ('source_1', 'source_2') if r[k]})
si = {s: i for i, s in enumerate(src)}
waves = list(dict.fromkeys(r['wave'] for r in rows))
wi = {w: i for i, w in enumerate(waves)}
countries = sorted({r['country_today'] for r in rows})
data = [[r['no'], r['year'], r['when'], r['place'], r['historical_name'], r['country_today'], *r['xy'], r['deaths'], r['perpetrators'],
         r['summary'], r['certainty'], r['disputed'] == 'yes', si[r['source_1']], si.get(r['source_2'], -1), wi[r['wave']], r['period'],
         int(r['end_date'][:4]) if r['end_date'] else r['year'], int(r['deaths_low'] or 0), int(r['deaths_high'] or 0)] for r in rows]
land = ''.join('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in ring) + 'Z' for ring in basemap())
x0, y0, x1, y1 = bounds(rows)
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = (Path(__file__).parent / 'map_template.html').read_text(encoding='utf-8')
for k, v in {'TITLE': TITLE, 'AUTHORS': AUTHORS, 'DATA': js(data), 'SRC': js(src), 'WAVES': js(waves), 'COUNTRIES': js(countries),
             'LAND': land, 'BOX': js([x0, y0, x1 - x0, y1 - y0]), 'COUNT': f'{len(rows):,}',
             'PERIODS': js([p[0] for p in PERIODS]), 'YMIN': str(min(r['year'] for r in rows)), 'YMAX': str(max(r['year'] for r in rows))}.items():
    page = page.replace('{{' + k + '}}', v)
DOCS.mkdir(exist_ok=True)
(ROOT / 'index.html').write_text(page, encoding='utf-8')
print('map:', len(rows), 'entries,', len(page) // 1024, 'KB')
