"""Generate two vector figures for the paper. Requires ReportLab."""
from math import log
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as color

INK = color('#172941')
TEAL = color('#096859')
RUST = color('#a03d21')
LINE = color('#c5d4cf')
PALE = color('#edf4f0')
SAND = color('#fbefe6')


def label(c, x, y, text, size=10, hue=INK, bold=False, center=True):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica', size)
    c.setFillColor(hue)
    (c.drawCentredString if center else c.drawString)(x, y, text)


def tree():
    c = Canvas('trees.pdf', pagesize=(480,142), invariant=1)
    for offset, b in [(0,4),(244,5)]:
        c.saveState()
        c.translate(offset,0)
        c.setFillColor(PALE)
        c.roundRect(0,0,236,142,7,fill=1,stroke=0)
        label(c,14,122,f'COUNTS   (2, {b}, {30-b})',9,TEAL,True,False)
        for x, y, value, leaves in [(75,99,'7/2','1, 2'),(148,65,'15/2',f'3 to {2+b}')]:
            c.setStrokeColor(INK)
            c.setLineWidth(.8)
            c.line(x,y,x-35,y-34)
            c.line(x,y,(148 if x==75 else 202),y-34)
            c.setFillColor(TEAL)
            c.roundRect(x-19,y-10,38,20,7,fill=1,stroke=0)
            label(c,x,y-3,value,10,color('#ffffff'),True)
            c.setFillColor(color('#ffffff'))
            c.roundRect(x-61,y-44,52,20,4,fill=1,stroke=0)
            label(c,x-35,y-37,leaves)
        c.setFillColor(SAND)
        c.setStrokeColor(RUST)
        c.roundRect(174,14,56,30,4,fill=1,stroke=1)
        label(c,202,32, '39/2' if b==4 else '20',10,RUST,True)
        label(c,202,19, f'{3+b} to 32',9)
        c.restoreState()
    c.save()


def exponent(x):
    # Exact limit lies in an interval of length <= 2^(-k) log(1+4/u_k).
    # At u >= 1e12 the error is far below a plotting unit.
    u = x
    for k in range(50):
        if u > 1e12:
            return log(u/4) / 2**k
        b = int(u/2)
        u = (u-b)*(b+1)
    return 0.0


def curves():
    c = Canvas('corners.pdf', pagesize=(480,164), invariant=1)
    for panel in [0,1]:
        left = 31 + panel*246
        bottom = 24
        w,h = 193,106
        lo,hi = (0,.9) if not panel else (.145,.165)
        ticks = [0,.2,.4,.6,.8] if not panel else [.145,.15,.155,.16,.165]
        label(c,left,149,'Growth exponent  L(x)' if not panel else 'Ratio  L(x) / (x - 2)',11,INK,True,False)
        def point(t):
            x = (2 + 6*t) if not panel else (3 + t)
            y = exponent(x)
            if panel:
                y /= x - 2
            return left+w*t,bottom+h*(y-lo)/(hi-lo)
        c.setStrokeColor(LINE)
        c.setLineWidth(.5)
        for tick in ticks:
            y = bottom+h*(tick-lo)/(hi-lo)
            c.line(left,y,left+w,y)
            label(c,left-16,y-3,f'{tick:g}',9)
        for i in range(5 if panel else 4):
            t = i/(4 if panel else 3)
            x = 3+t if panel else 2+6*t
            c.line(left+t*w,bottom,left+t*w,bottom+h)
            label(c,left+t*w,bottom-13,f'{x:g}',9)
        label(c,left+w+12,bottom-13,'x',10)
        c.setStrokeColor(RUST if panel else TEAL)
        c.setLineWidth(1.6)
        p = c.beginPath()
        p.moveTo(*point(0))
        for i in range(1,1201):
            p.lineTo(*point(i/1200))
        c.drawPath(p)
    c.save()


if __name__ == '__main__':
    tree()
    curves()
