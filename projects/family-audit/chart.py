"""Render the neighboring ranks using exact bounds from the sorting method."""
from study import DATA, TYPES, comparisons
from typed import curve


def limits(d, types):
    rows = list(curve(d,types))
    return min(r[1] for r in rows), max(r[2] for r in rows)


def x(value):
    return round(466 + 18*float(value), 2)


def chart():
    yield '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 508">'
    yield '<title>Only the last comparison crosses zero under regrouping</title>'
    yield '<rect width="1080" height="508" fill="#faf9f4"/>'
    yield '<g font-family="Arial, sans-serif" fill="#172a42">'
    yield '<text x="24" y="40" font-size="26" font-weight="bold">Which leads survive every grouping?</text>'
    yield '<text x="24" y="72" font-size="17">Adjacent ranks · lead of first system in score points</text>'
    for xx, text, color in [(24,'All groupings','#61758b'),(250,'Within task type','#007766'),(490,'Equal task weights','#bc4e10')]:
        yield f'<circle cx="{xx+6}" cy="105" r="6" fill="{color}"/>'
        yield f'<text x="{xx+22}" y="111" font-size="17">{text}</text>'
    for i in range(-10,31,5):
        color = '#172a42' if i==0 else '#d9dfe2'
        yield f'<path d="M{x(i)} 136v324" stroke="{color}" stroke-dasharray="4 3"/>'
        yield f'<text x="{x(i)}" y="485" font-size="16" text-anchor="middle">{i}</text>'
    order = sorted(DATA,key=lambda s:-sum(DATA[s]))
    for row,(a,b,d) in enumerate(p for p in comparisons() if order.index(p[1])==order.index(p[0])+1):
        y = 158 + row*40
        yield f'<text x="24" y="{y+6}" font-size="17">{a} vs {b}</text>'
        for types, color, width in [([0]*8,'#61758b',3),(TYPES,'#007766',10)]:
            lo,hi = limits(d,types)
            yield f'<path d="M{x(lo)} {y}H{x(hi)}" stroke="{color}" stroke-width="{width}"/>'
        yield f'<circle cx="{x(sum(d)/8)}" cy="{y}" r="6" fill="#bc4e10" stroke="white" stroke-width="2"/>'
    yield '</g></svg>'


if __name__ == '__main__':
    print(*chart(), sep='\n')
