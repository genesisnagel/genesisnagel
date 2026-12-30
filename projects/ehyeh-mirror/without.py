"""Is the excess special to asher? Neighbouring verbs with and without it, same distance. argv: WLC xml folder."""
import sys
from collections import defaultdict
from mirror import verbs,pgn
from voice import test
def pairs(folder):
    P=[]
    for b,ref,ws in verbs(folder):
        if b=='Exod':continue
        at=[i for i,w in enumerate(ws) if w[1]]
        for i,j in zip(at,at[1:]):
            mid=[k for k in range(i+1,j) if ws[k][3]]
            if ws[j][3]:continue
            if mid and any(k-i<=3 and j-k<=3 for k in mid):a=True
            elif not mid and 2<=j-i<=6:a=False
            else:continue
            P.append(dict(book=b,chap=ref.rsplit('.',1)[0],gap=j-i,l=ws[i],r=ws[j],asher=a,echo=ws[i][1]==ws[j][1]))
    return P
def tab(P,k):
    t=defaultdict(lambda:[0,0,0,0])
    for p in P:t[k(p)][(0 if p['asher'] else 2)+(not p['echo'])]+=1
    return {s:x for s,x in t.items() if x[0]+x[1] and x[2]+x[3]}
def main():
    P=pairs(sys.argv[1]);A=[p for p in P if p['asher']];B=[p for p in P if not p['asher']]
    print('with asher',len(A),'echoes',sum(p['echo'] for p in A),'without',len(B),'echoes',sum(p['echo'] for p in B))
    for g in range(2,7):
        x=[p['echo'] for p in A if p['gap']==g];y=[p['echo'] for p in B if p['gap']==g]
        print('distance',g,f'with {sum(x)}/{len(x)}={sum(x)/len(x):.3f} without {sum(y)}/{len(y)}={sum(y)/len(y):.3f}')
    for n,k in (('chapter, distance, right form',lambda p:(p['chap'],p['gap'],p['r'][2])),('chapter, distance',lambda p:(p['chap'],p['gap'])),
                ('book, distance, right form',lambda p:(p['book'],p['gap'],p['r'][2])),('book, distance, both forms',lambda p:(p['book'],p['gap'],p['l'][2],p['r'][2])),('book, distance',lambda p:(p['book'],p['gap']))):
        t=tab(P,k);print(f'{n:30}',test(t))
    print('touching one word, identical spelling, any word between:')
    H=[(p['chap'],p['l'][0],p['r'][0]) for p in P if p['gap']==2 and p['l'][0]==p['r'][0]]
    print(len(H),H)
if __name__=='__main__':main()
