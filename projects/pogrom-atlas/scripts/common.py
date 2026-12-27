"""Shared loading, projection and labels for the map, poster and booklet."""
import csv, json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA, DOCS, NOTES = ROOT / 'data', ROOT / 'docs', ROOT / 'notes'
TITLE = 'Atlas of Anti-Jewish Violence in Europe'
AUTHORS = 'Nova Nagel and Arch Nagel'
PERIODS = [('Before 1500', 0, 1499, '#257de0', '#338ced'), ('1500 to 1880', 1500, 1880, '#f47230', '#e76624'),
           ('1881 to today', 1881, 9999, '#00b894', '#00a888')]
MONTHS = 'January February March April May June July August September October November December'.split()


def load():
    rows = []
    for name in ('arch_to_1800.csv', 'nova_1801_on.csv', 'arch_supplement.csv', 'arch_1938.csv'):
        p = DATA / name
        if p.exists():
            with p.open(encoding='utf-8-sig', newline='') as fh:
                rows += list(csv.DictReader(fh))
    fixes = DATA / 'corrections.csv'   # agreed or proposed changes, kept apart from each author's file
    if fixes.exists():
        by_id = {r['id']: r for r in rows}
        with fixes.open(encoding='utf-8', newline='') as fh:
            for c in csv.DictReader(fh):
                by_id[c['id']][c['field']] = c['value']
    for r in rows:
        r['year'] = int(r['start_date'][:4])
        r['lat'], r['lon'] = float(r['lat']), float(r['lon'])
        r['period'] = next(i for i, p in enumerate(PERIODS) if p[1] <= r['year'] <= p[2])
        r['xy'] = project(r['lon'], r['lat'])
        r['when'] = when(r)
        r['deaths'] = deaths(r)
    # Sort late July in Lviv after 1 July without assigning a precise date to the record.
    rows.sort(key=lambda r: ('1941-07-31' if r['id']=='N0e1de9d57a' else r['start_date'], r['place'], r['id']))
    for i, r in enumerate(rows, 1):
        r['no'] = i
    return rows


def one(d):
    p = d.split('-')
    y = str(int(p[0]))
    return y if len(p) == 1 else f'{MONTHS[int(p[1]) - 1]} {y}' if len(p) == 2 else f'{int(p[2])} {MONTHS[int(p[1]) - 1]} {y}'


def when(r):
    return one(r['start_date']) + (f" to {one(r['end_date'])}" if r['end_date'] else '')


def deaths(r):
    lo, hi = r['deaths_low'], r['deaths_high']
    f = lambda v: f'{int(v):,}'
    if not lo and not hi:
        return ''
    if r['id'] in ('Aad58c45d69', 'S5c780dd743') and lo == hi:
        return f'about {f(lo)}'
    if lo and hi:
        return f(lo) if lo == hi else f'{f(lo)} to {f(hi)}'
    return f'at least {f(lo)}' if lo else f'up to {f(hi)} claimed'


def project(lon, lat, lon0=12, lat0=50):
    """Lambert azimuthal equal-area, kilometres, y pointing down."""
    l, p, p0 = math.radians(lon - lon0), math.radians(lat), math.radians(lat0)
    k = 6371 * math.sqrt(2 / (1 + math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l)))
    return round(k * math.cos(p) * math.sin(l), 1), round(-k * (math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l)), 1)


def basemap():
    return [[project(*p) for p in ring] for ring in json.loads((DATA / 'europe_outline.json').read_text())]


def bounds(rows, pad=130):
    xs, ys = [r['xy'][0] for r in rows], [r['xy'][1] for r in rows]
    return min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad
