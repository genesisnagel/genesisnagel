"""Exact within-book conditional test. Python 3.10 or later, standard library."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction
from math import comb
import csv
root=Path(__file__).resolve().parent
verses=dict(row.split('\t') for row in (root.parent/'tanach-balances/tanach.tsv').read_text().splitlines())
name='אהיה'
goal='עמך'
def hyper(N,K,n):
    return {k:Fraction(comb(K,k)*comb(N-K,n-k),comb(N,n)) for k in range(max(0,n+K-N),min(n,K)+1)}
def test(margins,omit=None):
    pmf={0:Fraction(1)}
    observed=0
    for book,(N,K,n,a) in margins.items():
        if book==omit or not n:continue
        observed+=a
        d=defaultdict(Fraction)
        for j,p in hyper(N,K,n).items():
            for i,q in pmf.items():d[i+j]+=p*q
        pmf=d
    assert sum(pmf.values())==1
    return sum(p for i,p in pmf.items() if i>=observed)
def analyze(dedup=False,kind='exact'):
    margins=defaultdict(lambda:[0,0,0,0])
    seen=set()
    follows=Counter()
    refs=[]
    for k,v in verses.items():
        book=k.split('.')[0]
        if book=='Exod' or (dedup and v in seen):continue
        seen.add(v)
        w=v.split()
        for a,b in zip(w,w[1:]):
            if not (len(a)==4 and a.startswith('א') and a.endswith('ה')):continue
            if kind=='middle' and a[1]!='ה':continue
            if kind=='penultimate' and a[2]!='י':continue
            if a==name:
                follows[b]+=1
                if b==goal:refs.append(k)
            row=margins[book]
            for j,val in enumerate([1,b==goal,a==name,a==name and b==goal]):row[j]+=val
    print('dedup',dedup,kind,[sum(t) for t in zip(*margins.values())],float(test(margins)),refs)
    if not dedup and kind=='exact':
        print('followers',follows)
        print('worst omission',max((float(test(margins,b)),b) for b in margins))
        with (root/'books.csv').open('w') as f:
            out=csv.writer(f,lineterminator='\n')
            out.writerow(['book','eligible','before_goal','name','both','p_omitting_book'])
            for k,v in margins.items():out.writerow([k,*v,float(test(margins,k))])
    return margins
if __name__=='__main__':
    analyze()
    analyze(True)
    for k in ['middle','penultimate']:analyze(kind=k)
    freq=Counter(' '.join(verses.values()).split())
    r={}
    for key,s in verses.items():
        if len(s.split())!=15:continue
        r[key]=min([(freq[w],w) for w,n in Counter(s.split()).items() if n>=3],default=(float('inf'),''))
    print('rarity',r['Exod.3.14'],len(r),sum(v[1]!='' for v in r.values()),[(k,v) for k,v in r.items() if v[0]<=freq[name]])
    print('formula',verses['Exod.6.2'])
    for l in (True,False):
        rows=[v for v in verses.values() if len(v.replace(' ',''))==60 and (not l or len(v.split())==15)]
        print('boundaries',l,len(rows),sum({15,26}<=set(__import__('itertools').accumulate(map(len,v.split()[:-1]))) for v in rows))
