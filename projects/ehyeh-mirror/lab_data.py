"""Write data.js for index.html. argv: WLC xml folder. Reads mirror.txt for the shuffle counts."""
import json,re,sys,ast
from collections import Counter
from mirror import units,verbs,key
f=sys.argv[1];V={r:ws for _,r,ws in verbs(f)};A=units(f);U=[u for u in A if u['book']!='Exod']
ids={};roots={};strata={}
for u in U:strata.setdefault(key(u),[]).append([roots.setdefault(u['l'][1],len(roots)),roots.setdefault(u['r'][1],len(roots))])
E=[]
for u in A:
    if not u['echo']:continue
    ws=[w[0] for w in V[u['ref']]]
    # locate this unit by its words and distances
    for i,w in enumerate(V[u['ref']]):
        a=i-u['l'][4];b=i+u['r'][4]
        if w[3] and a>=0 and b<len(ws) and ws[a]==u['l'][0] and ws[b]==u['r'][0] and V[u['ref']][a][1]==u['l'][1]:
            row=[u['ref'],ws,a,i,b,int(u['l'][0]==u['r'][0]),int(u['l'][2]==u['r'][2])]
            if row not in E:E.append(row);break
h=ast.literal_eval(next(l for l in open('mirror.txt') if l.startswith('histogram'))[10:])
open('data.js','w',encoding='utf8').write('window.MIRROR='+json.dumps(dict(strata=list(strata.values()),echoes=E,hist=h),ensure_ascii=False,separators=(',',':'))+';\n')
t=[e for e in E if e[4]-e[2]==2]
print('echoes',len(E),'touching',len(t),'touching, same grammar',[e[0] for e in t if e[6]],'touching, same spelling',[e[0] for e in t if e[5]])
print('touching list',[(e[0],e[1][e[2]],e[1][e[3]],e[1][e[4]]) for e in t])
print('all touching pairs of verbs',sum(u['gap']==2 for u in A))
