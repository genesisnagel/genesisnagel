"""Who says "I will be"? Exact conditional tests within books and chapters."""
import csv
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb
from pathlib import Path
BE='1961'
ALL=list(csv.DictReader(open(Path(__file__).with_name('verbs.tsv'),encoding='utf8'),delimiter='\t'))
R=[r for r in ALL if r['form']=='i']
def table(rows,strata,lemma=BE,col='clear',spell=None):
    t=defaultdict(lambda:[0,0,0,0])
    for r in rows:
        if not r[col]:continue
        x=r['strong']==lemma and (spell is None or r['spelling']==spell)
        if r['strong']==lemma and not x:continue
        t[strata(r)][(0 if x else 2)+(r[col]!='God')]+=1
    return t
def dist(t):
    """Counts of God among the chosen verb, all margins fixed in each stratum."""
    w={0:1};tot=1
    for a,b,c,d in t.values():
        n,k,g=a+b+c+d,a+b,a+c
        if not k:continue
        tot*=comb(n,k);z=defaultdict(int)
        for j in range(max(0,k-(n-g)),min(k,g)+1):
            m=comb(g,j)*comb(n-g,k-j)
            for s,v in w.items():z[s+j]+=v*m
        w=z
    return w,tot
def test(t):
    a,b,c,d=map(sum,zip(*t.values()));w,tot=dist(t)
    up=F(sum(v for s,v in w.items() if s>=a),tot);lo=F(sum(v for s,v in w.items() if s<=a),tot)
    exp=F(sum(s*v for s,v in w.items()),tot)
    num=sum(F(x[0]*x[3],sum(x)) for x in t.values());den=sum(F(x[1]*x[2],sum(x)) for x in t.values())
    return dict(cells=(a,b,c,d),expected=round(float(exp),2),mh=round(float(num/den),2) if den else None,up=float(up),two=min(1,2*float(min(up,lo))))
def once(rows,key):
    seen={}
    for r in rows:seen.setdefault(key(r),r)
    return list(seen.values())
book=lambda r:r['book']
chap=lambda r:(r['book'],r['chapter'])
def cls(r,c='clear'):return '' if not r[c] else r[c]=='God'
def main():
    O=[r for r in R if r['book']!='Exod'];L=[r for r in O if r['clear']]
    print('units outside Exodus',len(O),'labelled',len(L))
    def say(n,t):print(f'{n:44}',test(t))
    say('P1 within book',table(O,book))
    v=once(L,lambda r:(chap(r),r['verse'],r['strong'],cls(r)));say('one per verse and verb',table(v,book))
    c=once(L,lambda r:(chap(r),r['strong'],cls(r)));say('one per chapter and verb',table(c,book))
    say('within chapter only',table(O,chap))
    say('exact spelling, without prefix',table(O,book,spell='אהיה'))
    for k in ('esv','nasb'):say('labels from '+k,table(O,book,col=k))
    drop=[(test(table([r for r in O if r['book']!=b],book))['up'],b) for b in sorted({r['book'] for r in O})]
    print('worst book dropped',max(drop))
    n=Counter(r['strong'] for r in L);S=[]
    for l,k in n.items():
        if k>=10:S.append((test(table(O,book,l))['two'],l,k,test(table(O,book,l))))
    S.sort(key=lambda x:x[0]);print('P2 verbs scanned',len(S))
    for i,(p,l,k,t) in enumerate(S,1):
        if i<=12 or l in (BE,'7971'):print(i,l,Counter(r['spelling'] for r in L if r['strong']==l).most_common(2),k,t['cells'],'expected',t['expected'],'adj',min(1,p*len(S)))
    print('EVERY "I WILL BE"')
    for r in R:
        if r['strong']==BE:print(r['book'],r['chapter']+':'+r['verse'],r['spelling'],r['next'],'|',r['clear'] or '-')
if __name__=='__main__':main()
