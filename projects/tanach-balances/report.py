"""Run from projects/tanach-balances after generating full.csv."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
import csv
import json
from itertools import combinations
sys.path.insert(0,str(Path('../genesis-balances').resolve()))
from balances import census, score

verses = dict(line.split('\t') for line in Path('tanach.tsv').read_text(encoding='utf8').splitlines())
assert len(verses)==23213
results = defaultdict(list)
refs = defaultdict(dict)
eligible = accepted = 0
books = Counter()
with open('matches.tsv','w',encoding='utf8') as f:
    print('verse','start1','end1','start2','end2','value','group1','group2','tested',sep='\t',file=f)
    for ref, line in verses.items():
        words = line.split()
        count, rows = census(words)
        eligible += count
        books[ref.split('.')[0]] += len(rows)
        for a,b,c,d,total in rows:
            x,y=words[a-1:b],words[c-1:d]
            ok=len(x)+len(y)>2 and set(x).isdisjoint(y)
            accepted += ok
            left,right=' '.join(x),' '.join(y)
            print(ref,a,b,c,d,total,left,right,int(ok),sep='\t',file=f)
            if ok:
                key=tuple(sorted((left,right)))
                refs[key][ref]=total
                results[key].append((ref,a,b,c,d))
print(len(verses),sum(len(s.split()) for s in verses.values()),eligible,books,sum(books.values()),accepted,len(refs))
order=sorted((k for k in refs if len(refs[k])>=2),key=lambda k:(-len(refs[k]),k))
print(Counter(len(refs[k]) for k in order))
for k in order[:12]: print(len(refs[k]),k,score(k[0].replace(' ','')),list(refs[k])[:4])

with open('full.csv') as inp:
    data = list(csv.reader(inp))
assert len(data)==3999 and data[0][:4]==['O','1',str(len(refs[order[0]])),str(accepted)]
models = ['W','L']
def tails(col,n):
    return [sum(int(row[col])>=n for row in data if row[0]==m) for m in models]

def stats(col,n):
    return [(x+1)/2000 for x in tails(col,n)]

items=[]
with open('repeated.tsv','w',encoding='utf8') as f:
    print('group1','group2','value','verses','W','L','references',sep='\t',file=f)
    for k in order:
        total=next(iter(refs[k].values()))
        n=len(refs[k])
        print(*k,total,n,*stats(2,n),','.join(refs[k]),sep='\t',file=f)
        items.append([*k,total,n,*tails(2,n),results[k]])
for filename in ('full.csv','outside.csv'):
    with open(filename) as inp:
        data=list(csv.reader(inp))
    assert len(data)==3999
    print(filename,data[0])
    for col in (2,4,5,6,7,8):
        n=int(data[0][col])
        print(col,n,tails(col,n),stats(col,n))
edges=defaultdict(dict)
family=[]
with open('matches.tsv',encoding='utf8') as f:
    for row in list(csv.reader(f,delimiter='\t'))[1:]:
        r,a,b,c,d,t,x,y,ok=row
        if ok!='1': continue
        a,b,c,d=map(int,(a,b,c,d))
        edges[r][(a,b),(c,d)]=(x,y,int(t))
        if a==b and c==b+1 and d==c+1 and y.split()[0] in ('בן','בת'):
            family.append([r,a,b,c,d,int(t),x,y])
with open('family.tsv','w',encoding='utf8') as f:
    print('verse','start1','end1','start2','end2','total','word','description',sep='\t',file=f)
    for row in family: print(*row,sep='\t',file=f)
triangles=defaultdict(list)
for r,links in edges.items():
    nodes=sorted({span for pair in links for span in pair})
    for a,b,c in combinations(nodes,3):
        if (a,b) in links and (b,c) in links and (a,c) in links:
            x,y,t=links[a,b]
            z=links[b,c][1]
            triangles[tuple(sorted((x,y,z)))].append([r,*a,*b,*c,t,x,y,z])
with open('three.tsv','w',encoding='utf8') as f:
    print('verse','start1','end1','start2','end2','start3','end3','total','first','second','third',sep='\t',file=f)
    for rows in triangles.values():
        for row in rows: print(*row,sep='\t',file=f)
ranked=sorted(triangles.values(),key=lambda rows:-len({r[0] for r in rows}))
print('Three-way',len(ranked),[len({r[0] for r in rows}) for rows in ranked[:10]])
subset={r:verses[r] for key in order for r in refs[key]}
for row in family+ranked[0]: subset[row[0]]=verses[row[0]]
payload=json.dumps([items,subset,ranked[0],family],ensure_ascii=False,separators=(',',':'))
html=Path('explorer.template').read_text(encoding='utf8')
Path('index.html').write_text(html.replace('PAYLOAD',payload),encoding='utf8')
