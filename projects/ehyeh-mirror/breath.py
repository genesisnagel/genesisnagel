"""Do four letters of the Hebrew text single themselves out? See plan.md."""
import sys
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
ABC='אבגדהוזחטיכלמנסעפצקרשת'
FOLD=str.maketrans('ךםןףץ','כמנפצ')
T=frozenset('אהוי')
HERE=Path(__file__).resolve().parent
def corpus():
    p=HERE.parent/'tanach-balances'/'tanach.tsv'
    return {a:b.translate(FOLD).split() for a,b in (l.split('\t') for l in p.read_text(encoding='utf8').splitlines())}
def part(ref):
    b=ref.split('.')[0]
    if b in TORAH:return 'Torah'
    return 'Prophets' if b in PROPHETS else 'Writings'
TORAH={'Gen','Exod','Lev','Num','Deut'}
PROPHETS=set('Josh Judg 1Sam 2Sam 1Kgs 2Kgs Isa Jer Ezek Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split())
def pairs(words):
    """Symmetric counts of different letters standing side by side in a word."""
    m=Counter()
    for w,n in words.items():
        for a,b in zip(w,w[1:]):
            if a!=b:m[a,b]+=n;m[b,a]+=n
    return m
def sukhotin(words):
    """Letters in the order chosen. The method stops when no positive sum remains."""
    m=pairs(words);s={a:sum(m[a,b] for b in ABC) for a in ABC};out=[]
    while len(out)<22:
        a=max((x for x in ABC if x not in out),key=lambda x:s[x])
        if s[a]<=0:break
        out.append(a)
        for b in ABC:s[b]-=2*m[a,b]
    return ''.join(out)
def chance(k):
    return sum(comb(4,j)*comb(18,4-j) for j in range(k,5)),comb(22,4)
def show(name,words):
    o=sukhotin(words);k=len(T&set(o[:4]));print(f'{name:34} chosen {o:22} first four hit {k}/4  chance {chance(k)[0]}/{chance(k)[1]}')
def main():
    d=corpus();sec={k:Counter() for k in ('Torah','Prophets','Writings')}
    for r,ws in d.items():sec[part(r)].update(ws)
    print('T1 vowel finder')
    for k,c in sec.items():
        show(k+' tokens',c);show(k+' distinct spellings',Counter(set(c)))
        c2=Counter({w:n for w,n in c.items() if not set(w)<=T});show(k+' without four-letter-only words',c2)
    books={}
    for r,ws in d.items():books.setdefault(r.split('.')[0],Counter()).update(ws)
    res={b:sukhotin(c)[:4] for b,c in books.items()}
    print('books, tokens, hits of four:',sorted(Counter(len(T&set(o)) for o in res.values()).items()),{b:o for b,o in res.items() if set(o)!=T})
    print('T3 rival alphabets')
    allw=sum(sec.values(),Counter())
    base={w:n for w,n in allw.items() if len(w)>1 and len(set(w))<=4 and w not in ('יהוה','יה','אהיה')}
    by=Counter();tk=Counter()
    for w,n in base.items():by[frozenset(w)]+=1;tk[frozenset(w)]+=n
    score=[]
    for q in combinations(ABC,4):
        subs=[frozenset(c) for i in range(1,5) for c in combinations(q,i)]
        score.append((''.join(q),sum(by[s] for s in subs),sum(tk[s] for s in subs)))
    me=next(x for x in score if set(x[0])==T)
    for i,l in ((1,'spellings'),(2,'tokens')):
        print(l,me[i],'rank',sum(x[i]>=me[i] for x in score),'of',len(score),'top',[(x[0],x[i]) for x in sorted(score,key=lambda x:-x[i])[:6]])
    print('words of the four letters:',[(w,n) for w,n in sorted(base.items(),key=lambda x:-x[1]) if set(w)<=T][:45])
    print('T4 the verse')
    def share(ws):
        s=''.join(ws);return sum(c in T for c in s)/len(s)
    v=share(d['Exod.3.14']);a=[share(w) for w in d.values()];f=[share(w) for w in d.values() if len(w)==15]
    print('verse',v,'corpus mean',sum(a)/len(a),'all',sum(x>=v for x in a),len(a),'fifteen words',sum(x>=v for x in f),len(f))
    rest=[w for w in d['Exod.3.14'] if w!='אהיה'];u=share(rest);print('without Ehyeh',u,'all',sum(x>=u for x in a))
if __name__=='__main__':main()
