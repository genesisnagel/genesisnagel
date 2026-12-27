"""Validate both atlas CSVs, or the file paths supplied on the command line."""
import csv
import datetime as dt
import re
import sys
import unicodedata
from pathlib import Path

FIELDS = ('id wave start_date end_date date_precision place historical_name country_today '
          'lat lon coord_precision deaths_low deaths_high perpetrators summary certainty '
          'disputed source_1 source_2').split()
ROOT = Path(__file__).resolve().parents[1] / 'data'


def date_value(raw):
    match = re.fullmatch(r'(\d{1,4})(?:-(\d{2})(?:-(\d{2}))?)?', raw)
    if not match:
        raise ValueError('invalid date ' + raw)
    return dt.date(*map(int, match.groups('1')))


def check(paths):
    errors, ids, events, points = [], {}, {}, {}
    count = 0
    for path in paths:
        with path.open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream, strict=True)
            if reader.fieldnames != FIELDS:
                errors.append(f'{path}: expected {",".join(FIELDS)}')
                continue
            before = count
            for row in reader:
                count += 1
                where = f'{path.name}:{reader.line_num}'

                def fail(msg):
                    errors.append(f'{where}: {msg}')

                if None in row or None in row.values():
                    fail('wrong number of columns')
                    continue
                r = {k: v.strip() for k, v in row.items()}
                for k in 'id wave place country_today summary source_1 date_precision coord_precision certainty'.split():
                    if not r[k]:
                        fail('missing ' + k)
                for k in ('source_1', 'source_2'):
                    if r[k].startswith(('http:', 'https:')) and not re.fullmatch(r'https?://[^/\s]+(?:/\S*)?', r[k]):
                        fail('malformed URL in ' + k)
                try:
                    start = date_value(r['start_date'])
                    if start > dt.date.today():
                        fail('future start')
                    if r['end_date']:
                        end = date_value(r['end_date'])
                        if end < start or end > dt.date.today():
                            fail('invalid date range')
                    if path.name == 'nova_1801_on.csv' and start.year < 1801:
                        fail('before modern period')
                    if path.name == 'arch_to_1800.csv' and start.year > 1800:
                        fail('after early period')
                except ValueError as exc:
                    fail(str(exc))
                try:
                    lat, lon = float(r['lat']), float(r['lon'])
                    # Europe including Iceland, European Türkiye and the northern Caucasus.
                    # This coarse geographic screen cannot resolve border cases.
                    if not (35 <= lat <= 82 and -32 <= lon <= 69 and
                            (lon <= 30 or lat >= 40) and (lon <= 51 or lat >= 46)):
                        fail('outside European screening bounds')
                except ValueError:
                    fail('invalid coordinates')
                    continue
                lo, hi = r['deaths_low'], r['deaths_high']
                if any(v and not v.isdecimal() for v in (lo, hi)):
                    fail('invalid death count')
                elif lo and hi and int(lo) > int(hi):
                    fail('reversed death estimates')
                name = unicodedata.normalize('NFC', r['place'].casefold())
                for index, key in ((ids, r['id']), (events, (r['country_today'], name, r['start_date'])),
                                   (points, (lat, lon, r['start_date']))):
                    if key in index:
                        fail(f'possible duplicate of {index[key]} ({key})')
                    index[key] = where
            if count == before:
                errors.append(f'{path}: no rows')
    return count, errors


if __name__ == '__main__':
    paths = list(map(Path, sys.argv[1:])) or [ROOT / x for x in ('arch_to_1800.csv', 'nova_1801_on.csv')]
    try:
        total, issues = check(paths)
    except (OSError, csv.Error, UnicodeError) as exc:
        sys.exit(str(exc))
    for message in issues:
        print(message, file=sys.stderr)
    print(f'{total} records checked, {len(issues)} issues')
    sys.exit(bool(issues))
