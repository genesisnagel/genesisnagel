"""Recheck the central results with integer probability weights and a second interval scan."""
import sys
from pathlib import Path
from math import comb
from collections import defaultdict,Counter
from fractions import Fraction
from crown import read, books, edge, gem, back, section, segment
from scan import frames, targets
from context import rows
from intervals import script
import arch

def tail(t):
    # Count assignments of NAME labels, conditional on each book's row and column totals.
    total=1
    weights={0:1}
    obs=0
    for a,b,c,d in t.values():
        obs+=a
        total*=comb(a+b+c+d,a+b)
        change=defaultdict(int)
        for k in range(max(0,a-d),min(a+b,a+c)+1):
            for j,v in weights.items():
                change[j+k]+=v*comb(a+c,k)*comb(b+d,a+b-k)
        weights=change
    assert sum(weights.values())==total
    return Fraction(sum(v for k,v in weights.items() if k>=obs),total)

def check_deeds():
    t=arch.table(arch.R)
    assert arch.tot(t)==[29,17,185,108]
    assert round(float(tail(t)),5)==.04724
    arch.CLEAN=True
    for row in arch.R:
        row['d']=arch.deeds(row['ref'],row['w'])
        row['n']=arch.names(row['ref'],row['w'])
    for removed,counts,expected in [(None,[25,16,167,104],.04186),('Neh.8.18',[24,16,167,104],.06406)]:
        t=arch.table([r for r in arch.R if r['ref']!=removed])
        assert arch.tot(t)==counts
        p=tail(t)
        print('omit',removed,counts,arch.mh(t),float(p))
        assert round(float(p),5)==expected and abs(arch.exact(t)-float(p))<1e-12

def check_text(d):
    assert len(d)==23213
    assert len(set(w for v in d.values() for w in v))==39615
    assert gem('אהיה')==21 and back('אהיה')==620 and gem('תאמר')==641
    assert gem('אשר')==501
    assert len(section(d,'Exod.20',2,17))==172
    assert segment(section(d,'Exod.20',2,17))==(21,501,620)
    assert segment(section(d,'Deut.5',6,21))==(21,501,708)
    assert script(d)==Path('intervals.js').read_text(encoding='utf8')
    f=list(frames(d))
    assert len(f)==2557 and sum(bool(x[5]) for x in f)==42
    q={x[4] for x in f}
    index=defaultdict(list)
    # Accumulate forward, independently of the prefix-length lookup.
    for b,rs in books(d):
        lens=[len(''.join(d[r])) for r in rs]
        limit=max(k[2] for k in q)
        for i,r in enumerate(rs):
            n=wc=0
            for j in range(i,len(rs)):
                n+=lens[j]
                if n>limit:break
                t=rs[j]
                wc+=len(d[t])
                s=(*edge(d[r][0][0],d[t][-1][-1]),n)
                if s in q:index[s].append((r,t,wc,j-i+1))
    assert set(targets(d,q))=={(s,t) for s in index for t in index[s]}
    assert sum(len(index[x[4]]) for x in f)==65
    hits=[x for x in f if x[5] and index[x[4]]]
    assert hits==[('Exod.3.14',5,'אהיה','אשר',(21,501,620),[(10,'תאמר')])]
    assert len(index[hits[0][4]])==6
    for gap,n,ix in [(0,159,[1,6]),(2,161,[1,2,7])]:
        u=list(rows(d,gap))
        assert len(u)==n and [i+1 for i,x in enumerate(u) if x[3]=='אלהים']==ix
    print('Two enumerations agree. Source, targets and speech counts verified.')
if __name__=='__main__':
    check_text(read())
    check_deeds()
