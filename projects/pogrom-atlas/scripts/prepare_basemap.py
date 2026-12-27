"""Clip Natural Earth 1:50m countries (public domain) to Europe. Usage: prepare_basemap.py IN.geojson OUT.json"""
import json, sys
BOX = (-26, 32, 62, 73)


def clip(ring):
    for axis, lim, keep in ((0, BOX[0], 1), (0, BOX[2], -1), (1, BOX[1], 1), (1, BOX[3], -1)):
        out = []
        for a, b in zip(ring, ring[1:] + ring[:1]):
            ia, ib = (a[axis] - lim) * keep >= 0, (b[axis] - lim) * keep >= 0
            if ia:
                out.append(a)
            if ia != ib:
                t = (lim - a[axis]) / (b[axis] - a[axis])
                out.append([a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
        ring = out
        if not ring:
            break
    return ring


rings = []
for f in json.load(open(sys.argv[1], encoding='utf-8'))['features']:
    g = f['geometry']
    for poly in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
        r = clip([p[:2] for p in poly[0][:-1]])
        if len(r) > 3:
            rings.append([[round(x, 2), round(y, 2)] for x, y in r])
json.dump(rings, open(sys.argv[2], 'w'), separators=(',', ':'))
print(len(rings), 'outlines')
