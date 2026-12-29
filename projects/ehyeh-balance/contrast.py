"""Post-scan exact check of standard alternating contrast."""
from expansion import *
from itertools import combinations
from math import comb
def vals(ws):return np.array([std[norm[encode(w)]].sum() for w in ws])
def contrast(v):return abs(v.sum()-2*v[::2].sum())
sets=np.array(list(combinations(range(15),8)))
def rank(v):
    d=abs(v.sum()-2*v[sets].sum(1))
    return (d>=contrast(v)).sum()
v=vals(words)
print(v[::2].sum(),v[1::2].sum(),contrast(v))
for model in ['words','fixed','length']:
    groups={'words':[range(15)],'fixed':[[i for i,w in enumerate(words) if words.count(w)==1]],'length':[[i for i,w in enumerate(words) if len(w)==k] for k in sorted(set(map(len,words)))]}[model]
    changes=np.array([0])
    for g in groups:
        odd=[i for i in g if i%2==0]
        changes=np.add.outer(changes,[sum(v[i] for i in sel)-sum(v[odd]) for sel in combinations(g,len(odd))]).ravel()
    totals=abs(v.sum()-2*(v[::2].sum()+changes))
    print(model,(totals>=contrast(v)).sum(),len(totals),np.mean(totals>=contrast(v)))
    if model=='words':assert rank(v)==(totals>=contrast(v)).sum()
for book in ('','Exod.'):
    rows=[vals(s.split()) for k,s in corpus.items() if k.startswith(book) and len(s.split())==15 and k!='Exod.3.14']
    print(book,len(rows),sum(contrast(x)>=contrast(v) for x in rows),sum(rank(x)<=rank(v) for x in rows))
