"""Write the poster and the booklet as PDFs."""
import re
from collections import Counter, defaultdict
from xml.sax.saxutils import escape
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A1, A4, landscape
from reportlab.lib.styles import ParagraphStyle as PS
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Flowable, Frame, NextPageTemplate, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)
from common import *

F = '/System/Library/Fonts/Supplemental/'
for name, file, i in (('S', 'PTSans.ttc', 0), ('T', 'PTSerif.ttc', 0)):
    faces = {}
    for k in range(12):
        try:
            t = TTFont(f'{name}{k}', F + file, subfontIndex=k)
        except Exception:
            break
        faces[t.face.name.decode() if isinstance(t.face.name, bytes) else t.face.name] = k
    for want, alias in (('Regular', name), ('Bold', name + 'B'), ('Italic', name + 'I')):
        k = next(v for n, v in faces.items() if n.replace('PTSans-', '').replace('PTSerif-', '') == want)
        pdfmetrics.registerFont(TTFont(alias, F + file, subfontIndex=k))
for f in 'ST':
    pdfmetrics.registerFontFamily(f, normal=f, bold=f + 'B', italic=f + 'I', boldItalic=f + 'B')

INK, INK2, LINE, LAND = map(HexColor, ('#191919', '#666666', '#c2c2c2', '#ecebe7'))
COL = [HexColor(p[3]) for p in PERIODS]
rows, base = load(), basemap()
doubt = lambda r: r['certainty'] == 'low' or r['disputed'] == 'yes'


def draw_map(c, x, y, w, h, pts, box, rad):
    """Draw outlines and dots inside the rectangle (x, y, w, h). box = projected x0, y0, x1, y1."""
    x0, y0, x1, y1 = box
    s = min(w / (x1 - x0), h / (y1 - y0))  # fit, so that no entry is cropped
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    X = lambda p: (x + w / 2 + (p[0] - cx) * s, y + h / 2 - (p[1] - cy) * s)
    c.saveState()
    p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0)
    c.setFillColor(LAND); c.setStrokeColor(white); c.setLineWidth(max(.35, rad * .16))
    for ring in base:
        q = c.beginPath()
        for i, pt in enumerate(ring):
            (q.lineTo if i else q.moveTo)(*X(pt))
        q.close(); c.drawPath(q, stroke=1, fill=1)
    for r in pts:
        a, b = X(r['xy'])
        c.setLineWidth(rad * (.5 if doubt(r) else .22))
        c.setFillColor(white if doubt(r) else COL[r['period']]); c.setStrokeColor(COL[r['period']] if doubt(r) else white)
        c.circle(a, b, rad, stroke=1, fill=1)
    c.restoreState()
    return X


def legend(c, x, y, size, gap):
    for i, p in enumerate(PERIODS):
        c.setFillColor(COL[i]); c.circle(x + size * .4, y + size * .33, size * .36, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont('S', size); c.drawString(x + size * 1.1, y, p[0])
        x += size * 1.1 + c.stringWidth(p[0], 'S', size) + gap
    c.setFillColor(white); c.setStrokeColor(INK2); c.setLineWidth(size * .14); c.circle(x + size * .4, y + size * .33, size * .32, stroke=1, fill=1)
    c.setFillColor(INK); c.drawString(x + size * 1.1, y, 'Hollow: doubtful or disputed')


def timeline(c, x, y, w, h, fs):
    first = min(r['year'] for r in rows) // 25 * 25
    n = (max(r['year'] for r in rows) - first) // 25 + 1
    cnt = Counter((r['year'] - first) // 25 for r in rows)
    m, s = max(cnt.values()), w / n
    c.setStrokeColor(LINE); c.setLineWidth(.6); c.line(x, y, x + w, y)
    c.setFont('S', fs)
    for i in range(n):
        yr = first + i * 25
        if cnt[i]:
            k = max(1.5, cnt[i] / m * (h - fs * 1.6))
            c.setFillColor(COL[0 if yr < 1500 else 1 if yr < 1875 else 2]); c.rect(x + i * s + s * .08, y, s * .84, k, stroke=0, fill=1)
            c.setFillColor(INK); c.drawCentredString(x + i * s + s / 2, y + k + fs * .35, str(cnt[i]))
        if yr % 250 == 0:
            c.setFillColor(INK2); c.drawCentredString(x + i * s, y - fs * 1.3, str(yr))


def para(c, text, x, top, w, size, color=INK, font='S', lead=1.35):
    p = Paragraph(text, PS('p', fontName=font, fontSize=size, leading=size * lead, textColor=color))
    _, h = p.wrap(w, 9999); p.drawOn(c, x, top - h)
    return top - h


PANELS = [('1096: First Crusade', lambda r: r['year'] == 1096), ('1298 to 1338: Rintfleisch and Armleder', lambda r: 1298 <= r['year'] <= 1338 and r['country_today'] not in ('Spain',) and not r['wave'].startswith('Shep')),
          ('1348 to 1350: Black Death', lambda r: r['wave'].startswith('Black')), ('1391: Spain', lambda r: r['wave'].startswith('Spanish')),
          ('1637 to 1768: Cossack wars, Haidamaks', lambda r: r['wave'].startswith(('Coss', 'Khm', 'Haid'))), ('1903 to 1906: Russian Empire', lambda r: r['wave'] == 'Russian Empire, 1903–06'),
          ('1918 to 1921: war and revolution', lambda r: r['wave'] == 'War and revolution, 1918–21'), ('November 1938', lambda r: r['wave'].startswith('Nov'))]


def poster(path):
    W, H = landscape(A1); M = 22 * mm
    c = canvas.Canvas(str(path), pagesize=(W, H)); c.setTitle(TITLE + ': poster'); c.setAuthor(AUTHORS)
    c.setFillColor(INK); c.setFont('TB', 62); c.drawString(M, H - M - 48, TITLE)
    para(c, f'{len(rows):,} recorded outbreaks, 418 to 2024. Every entry is plotted; repeated attacks in one town share a point. The record is incomplete, and dots follow the surviving sources: '
         'dense areas are often the best documented, not always the worst affected.', M, H - M - 72, W * .8, 23, INK2)
    top = H - M - 150; side = 212 * mm; mw = W - 2 * M - side - 10 * mm; low = M + 112 * mm
    x0, y0, x1, y1 = bounds(rows, 60)
    draw_map(c, M, low, mw, top - low, rows, (x0, y0 - 560, x1, y1), 4.2)  # look north, away from the outline's clipped southern edge
    legend(c, M, low - 30, 20, 26)
    px, gap = W - M - side, 8 * mm; pw = (side - gap) / 2; ph = (top - low) / 4
    for i, (name, test) in enumerate(PANELS):
        pts = [r for r in rows if test(r)]
        x, y = px + (i % 2) * (pw + gap), top - (i // 2 + 1) * ph
        t = para(c, f'<b>{name}</b><br/><font color="#666666">{len(pts)} entries</font>', x, y + ph, pw, 16)
        b = bounds(pts, 110)
        draw_map(c, x, y + 12, pw, t - y - 20, pts, b, 3.1)
    c.setFillColor(INK); c.setFont('SB', 22); c.drawString(M, M + 74 * mm, 'Entries by 25-year period')
    c.setFillColor(INK2); c.setFont('S', 16); c.drawString(M, M + 67 * mm, 'Counts of entries, not of victims')
    timeline(c, M, M + 18 * mm, mw, 47 * mm, 13)
    para(c, 'The tallest bars stand where sources name towns one by one: the Black Death lists and the 1938 synagogue inventory. '
         'Other waves were as deadly or deadlier. The pogroms of 1918 to 1921 and of 1941 are still heavily under-represented here.<br/><br/>'
         f'By {AUTHORS}. Borders are modern. Outlines: Natural Earth, public domain. Early coordinates: GeoNames, CC BY 4.0. '
         '1938 series: German Wikipedia contributors, CC BY-SA 4.0. Adapted by locality. See booklet and creativecommons.org/licenses/by-sa/4.0/', px, M + 76 * mm, side, 16, INK2)
    c.save()


B = PS('b', fontName='T', fontSize=10.5, leading=15, textColor=INK, spaceAfter=7)
H1 = PS('h1', fontName='TB', fontSize=20, leading=25, textColor=INK, spaceAfter=10)
H2 = PS('h2', fontName='SB', fontSize=12.5, leading=16, textColor=INK, spaceBefore=8, spaceAfter=5, keepWithNext=1)
BU = PS('bu', parent=B, leftIndent=11, bulletIndent=1, spaceAfter=4)
E1 = PS('e1', fontName='SB', fontSize=8.6, leading=10.8, textColor=INK, keepWithNext=1)
E2 = PS('e2', fontName='S', fontSize=7.6, leading=9.8, textColor=INK2, keepWithNext=1)
E3 = PS('e3', fontName='T', fontSize=8.2, leading=10.6, textColor=INK, spaceAfter=6.5)
IX = PS('ix', fontName='S', fontSize=7.6, leading=9.8, textColor=INK, leftIndent=8, firstLineIndent=-8)


class Draw(Flowable):
    def __init__(self, w, h, fn):
        super().__init__(); self.width, self.height, self.fn = w, h, fn

    def draw(self):
        self.fn(self.canv, self.width, self.height)


class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if getattr(f, 'toc', None):
            self.canv.bookmarkPage(f.toc); self.canv.addOutlineEntry(f.toc, f.toc, f.level, True)
            if self.page not in marks.setdefault(f.toc, []):
                marks[f.toc].append(self.page)


marks = {}


def head(text, style=H1, level=0):
    p = Paragraph(escape(text), style); p.toc, p.level = text, level
    return p


def md(path):
    out = []
    inline = lambda s: re.sub(r'\*(.+?)\*', r'<i>\1</i>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(
        r'\[(.+?)\]\((\S+?)\)', r'<link href="\2"><u>\1</u></link>', escape(s))))
    for block in re.split(r'\n\s*\n|\n(?=- |#|\d+\. )', path.read_text(encoding='utf-8').strip()):
        block = ' '.join(block.split())
        if block.startswith('# '):
            out.append(head(block[2:]))
        elif block.startswith('#'):
            out.append(Paragraph(inline(block.lstrip('# ')), H2))
        elif block.startswith('- '):
            out.append(Paragraph(inline(block[2:]), BU, bulletText='•'))
        elif re.match(r'\d+\. ', block):
            n, rest = block.split(' ', 1)
            out.append(Paragraph(inline(rest), PS('nu', parent=BU, leftIndent=16), bulletText=n))
        elif block:
            out.append(Paragraph(inline(block), B))
    return out


SECTIONS = [('418 to 1095', 0, 1095), ('1096 to 1297', 1096, 1297), ('1298 to 1347', 1298, 1347), ('1348 to 1350', 1348, 1350),
            ('1351 to 1499', 1351, 1499), ('1500 to 1800', 1500, 1800), ('1801 to 1937', 1801, 1937), ('1938 to today', 1938, 9999)]


def booklet(path):
    src = {}
    for r in rows:
        for k in ('source_1', 'source_2'):
            if r[k]:
                src.setdefault(r[k], len(src) + 1)
    PW, PH = A4; M = 18 * mm; cw = PW - 2 * M; col = (cw - 8 * mm) / 2

    def foot(c, d):
        c.setFont('S', 8); c.setFillColor(INK2); c.drawString(M, 10 * mm, TITLE); c.drawRightString(PW - M, 10 * mm, str(d.page))
    doc = Doc(str(path), pagesize=A4, title=TITLE + ': booklet', author=AUTHORS)
    two = [Frame(M + i * (col + 8 * mm), 17 * mm, col, PH - 34 * mm, 0, 0, 0, 0) for i in (0, 1)]
    doc.addPageTemplates([PageTemplate('cover', [Frame(M, M, cw, PH - 2 * M, 0, 0, 0, 0)]),
                          PageTemplate('one', [Frame(M, 17 * mm, cw, PH - 34 * mm, 0, 0, 0, 0)], onPage=foot),
                          PageTemplate('two', two, onPage=foot)])
    lo, hi = min(r['year'] for r in rows), max(r['year'] for r in rows)
    s = [Spacer(1, 18 * mm), Paragraph(TITLE, PS('t', fontName='TB', fontSize=34, leading=40, textColor=INK, spaceAfter=10)),
         Paragraph(f'A booklet of {len(rows):,} recorded outbreaks, {lo} to {hi}', PS('t2', fontName='T', fontSize=15, leading=20, textColor=INK2, spaceAfter=16)),
         Draw(cw, 125 * mm, lambda c, w, h: draw_map(c, 0, 0, w, h, rows, bounds(rows, 40), 1.7)), Spacer(1, 5 * mm),
         Draw(cw, 14, lambda c, w, h: legend(c, 0, 2, 10, 14)), Spacer(1, 14 * mm), Paragraph(AUTHORS, PS('a', fontName='S', fontSize=13, leading=17)),
         Paragraph('Review edition, 26 December 2026. Arch Nagel has checked Nova Nagel’s 1938 entries against their source by sample. Nova Nagel checked a sample of Arch Nagel’s Year Book and 1938 entries. Coverage remains incomplete.', PS('a2', fontName='S', fontSize=10, leading=14, textColor=INK2)),
         NextPageTemplate('one'), PageBreak()]
    s += [head('What this booklet holds'),
          Paragraph('This booklet lists every dot on the map. An entry is one outbreak of collective violence against Jews at one place in Europe: an attack by a crowd, an armed band, rebels or soldiers. '
                    'Expulsions without recorded violence, court executions, camps and mass shootings by occupation forces are left out. The wartime pogroms in which local people took part are included.', B),
          Paragraph('<b>The list is not complete.</b> No list can be. It names places where we could open a source that names them. The largest known gap is 1918 to 1921: a 1921 report counted at least 700 pogroms in 372 places by September 1919, '
                    'and later research counts more than 1,300. Only a part of those is entered. Also thin are the wartime pogroms of 1941, which struck at least 219 places in what had been eastern Poland, and the pogroms of 1882 to 1884. '
                    'More than a hundred places named in the sources could not be located safely. The notes at the back list them.', B),
          Paragraph('How to read an entry', H2),
          Paragraph('The number matches the interactive map. The date is given only as exactly as the source allows. A range such as “1348 to 1350” means the year within it is unknown. '
                    'A blank means no death figure was entered here. Other estimates may exist. “Up to … claimed” marks a figure from a chronicle or later tradition. Do not add these figures together. '
                    'Certainty is high, medium or low, and “disputed” means writers disagree about the event or about whether it belongs here. Numbers in square brackets point to the source list at the back.', B),
          Paragraph('Entries by 25-year period', H2), Draw(cw, 58 * mm, lambda c, w, h: timeline(c, 0, 14, w, h - 14, 6.4)), Spacer(1, 6),
          Paragraph('These are counts of entries, not of victims. The tallest bars stand where a source names towns one by one: the Black Death lists and the 1938 synagogue inventory.', B), PageBreak(),
          head('Waves of violence')]
    wv = {}
    for r in rows:
        wv.setdefault(r['wave'], []).append(r)
    cell = PS('c', fontName='S', fontSize=9, leading=11.5)
    tb = [[Paragraph(f'<b>{x}</b>', cell) for x in ('Wave', 'Years', 'Entries')]]
    for w, rs in sorted(wv.items(), key=lambda k: k[1][0]['year']):
        a, b = min(r['year'] for r in rs), max(int((r['end_date'] or r['start_date'])[:4]) for r in rs)
        tb.append([Paragraph(escape(w), cell), str(a) if a == b else f'{a} to {b}', str(len(rs))])
    s += [Table(tb, [cw - 65 * mm, 40 * mm, 25 * mm], repeatRows=1, style=TableStyle([('FONT', (0, 1), (-1, -1), 'S', 9), ('ALIGN', (2, 0), (2, -1), 'RIGHT'), ('LINEBELOW', (0, 0), (-1, -1), .4, LINE),
          ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3), ('LEFTPADDING', (0, 0), (0, -1), 0)])), NextPageTemplate('two'), PageBreak()]
    for name, a, b in SECTIONS:
        rs = [r for r in rows if a <= r['year'] <= b]
        if not rs:
            continue
        s += [CondPageBreak(60 * mm), head(f'{name} ({len(rs)} entries)', PS('sec', parent=H1, fontSize=15, leading=19, spaceBefore=6))]
        for r in rs:
            title = f"{r['no']}. {r['place']}" + (f" ({r['historical_name']})" if r['historical_name'] else '')
            refs = ', '.join(str(src[r[k]]) for k in ('source_1', 'source_2') if r[k])
            tail = [f"Deaths: {r['deaths']}."] if r['deaths'] else []
            tail.append(f"Certainty {r['certainty']}{', disputed' if r['disputed'] == 'yes' else ''}. [{refs}]")
            s += [Paragraph(escape(title), E1), Paragraph(escape(f"{r['when']} · {r['country_today']} · {r['wave']}"), E2),
                  Paragraph(escape(r['summary']) + ' <font name="S" size="7.4" color="#666666">' + escape(' '.join(tail)) + '</font>', E3)]
    s += [PageBreak(), head('Index of places by country', PS('sec', parent=H1, fontSize=15, leading=19)), ]
    ix = defaultdict(lambda: defaultdict(list))
    for r in rows:
        ix[r['country_today']][r['place']].append(r['no'])
    for ct in sorted(ix):
        s.append(Paragraph(escape(ct), H2))
        s += [Paragraph(f"{escape(p)} {', '.join(map(str, n))}", IX) for p, n in sorted(ix[ct].items(), key=lambda k: sort_key(k[0]))]
    s += [NextPageTemplate('one'), PageBreak()]
    for i, n in enumerate(('arch_gaps.md', 'nova_gaps.md', 'supplement_gaps.md')):
        if (NOTES / n).exists():
            s += md(NOTES / n) + [PageBreak()]
    s += [head('Sources'), Paragraph('Entries cite these by number.', B)]
    s += [Paragraph(f'[{i}] <link href="{escape(u)}">{escape(u)}</link>', PS('u', fontName='S', fontSize=8.2, leading=11, spaceAfter=2, leftIndent=20, firstLineIndent=-20, wordWrap='CJK')) for u, i in src.items()]
    doc.build(s)
    return doc.page


def sort_key(x):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFKD', x.replace('Ł', 'L')) if not unicodedata.combining(c)).casefold()


if __name__ == '__main__':
    DOCS.mkdir(exist_ok=True)
    poster(DOCS / 'pogrom-atlas-poster.pdf')
    print('booklet:', booklet(DOCS / 'pogrom-atlas-booklet.pdf'), 'pages')
