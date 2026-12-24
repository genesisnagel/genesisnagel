"""Cross-check the census without using either search implementation."""
import csv
import unittest
from collections import defaultdict
from pathlib import Path

def read(path,sep='\t'):
    with open(path,encoding='utf8') as f:
        return list(csv.reader(f,delimiter=sep))

def signature(w):
    return sorted(''.join(w).translate(str.maketrans('םךץןף','מכצנפ')))

def value(w):
    return sum((n%9+1)*10**(n//9) for n in map('אבגדהוזחטיכלמנסעפצקרשת'.index,signature(w)))

class Tests(unittest.TestCase):
    def test_source(self):
        d=dict(read('tanach.tsv'))
        self.assertEqual(len(d),23213)
        self.assertEqual(sum(len(v.split()) for v in d.values()),305507)
        self.assertEqual(sum(len(v.replace(' ','')) for v in d.values()),1197042)
        self.assertEqual(d['Deut.6.4'],'שמע ישראל יהוה אלהינו יהוה אחד')
        self.assertIn('גחון',d['Lev.11.42'])
        self.assertIn('משפטן',d['Num.27.5'])
        self.assertEqual(list(d.values())[:31],Path('../genesis-balances/genesis.txt').read_text(encoding='utf8').splitlines())

    def test_endpoints(self):
        found=[]
        count=0
        for r,s in read('tanach.tsv'):
            v=s.split()
            spans=[(i+1,j,v[i:j],value(v[i:j]),signature(v[i:j]))
                   for i in range(len(v)) for j in range(i+1,min(len(v),i+4)+1)]
            for a,b,x,t,sx in spans:
                for c,d,y,u,sy in spans:
                    if b>=c or sx==sy: continue
                    count+=1
                    if t==u:
                        flag=int((a!=b or c!=d) and not set(x)&set(y))
                        found.append(list(map(str,[r,a,b,c,d,t,' '.join(x),' '.join(y),flag])))
        self.assertEqual(count,24407781)
        self.assertEqual(found,read('matches.tsv')[1:])

    def test_families(self):
        text=read('tanach.tsv')
        self.assertEqual(text[:5853],read('../torah-balances/torah.tsv'))
        hits=[]
        for r,s in text:
            v=s.split()
            for i,(x,y,z) in enumerate(zip(v,v[1:],v[2:]),1):
                if y in ('בן','בת') and x not in (y,z) and signature(x)!=signature(y+z) and value(x)==value(y+z):
                    hits.append(list(map(str,(r,i,i,i+1,i+2,value(x),x,y+' '+z))))
        self.assertEqual(hits,read('family.tsv')[1:])
        self.assertEqual([r[0] for r in hits[7:]],['Judg.20.28','Ezra.7.5','Neh.11.17'])
        self.assertEqual(value('ואלעזר'),314)
        self.assertEqual(value('אלהיהם'),91)

    def test_three(self):
        from itertools import combinations
        triples=[]
        for ref,s in read('tanach.tsv'):
            v=s.split()
            buckets=defaultdict(list)
            for i in range(len(v)):
                for j in range(i+1,min(i+4,len(v))+1):
                    buckets[value(v[i:j])].append((i+1,j,v[i:j]))
            for t,spans in buckets.items():
                for (a,b,x),(c,d,y),(e,f,z) in combinations(spans,3):
                    if b>=c or d>=e or sum(map(lambda w:len(w)==1,(x,y,z)))>1: continue
                    if any(set(u)&set(w) or signature(u)==signature(w) for u,w in combinations((x,y,z),2)): continue
                    triples.append(list(map(str,(ref,a,b,c,d,e,f,t,' '.join(x),' '.join(y),' '.join(z)))))
        self.assertEqual(sorted(triples),sorted(read('three.tsv')[1:]))

    def test_counts(self):
        text=read('tanach.tsv')
        hits=read('matches.tsv')[1:]
        for file,skip,expected in [('full.csv',0,[94,13903,92,8,92,1,9]),('outside.csv',5853,[94,10459,92,2,92,1,9])]:
            allowed={r for r,_ in text[skip:]}
            tables=[defaultdict(set) for _ in range(6)]
            accepted=0
            for r,a,b,c,d,t,x,y,flag in hits:
                if r not in allowed or flag!='1': continue
                accepted+=1
                key=tuple(sorted((x,y)))
                tables[0][key].add(r)
                if int(b)+1==int(c):
                    tables[1][key].add(r)
                    if a==b and int(c)+1==int(d):
                        tables[3][key].add(r)
                        if y.split()[0] in ('בן','בת'):
                            tables[2][key].add(r)
                            if (x,y)!=('אלעזר','בן אהרן'): tables[4][key].add(r)
            for row in read('three.tsv')[1:]:
                if row[0] in allowed: tables[5][tuple(sorted(row[-3:]))].add(row[0])
            counts=[max(map(len,t.values())) for t in tables]
            counts.insert(1,accepted)
            self.assertEqual(counts,expected)
            trials=read(file,',')
            self.assertEqual(list(map(int,trials[0][2:])),expected)
            self.assertEqual([r[0] for r in trials[1:]],['W']*1999+['L']*1999)
            tails=[[sum(int(r[i])>=expected[i-2] for r in trials if r[0]==m) for m in 'WL'] for i in (2,5,7,8)]
            if skip:
                self.assertEqual(tails,[[0,79],[10,450],[1432,1432],[0,12]])
            else:
                self.assertEqual(tails,[[0,142],[0,43],[1645,1540],[0,32]])
                self.assertEqual(len(tables[5]),100)
                self.assertEqual(sum(len(v)>1 for v in tables[5].values()),1)
                pairs=read('repeated.tsv')[1:]
                self.assertEqual(len(pairs),472)
                self.assertEqual({(x,y):set(rs.split(',')) for x,y,_,_,_,_,rs in pairs},
                                 {k:v for k,v in tables[0].items() if len(v)>1})
                for x,y,t,n,w,l,rs in pairs:
                    self.assertEqual(len(set(rs.split(','))),int(n))
                    for model,p in zip('WL',(w,l)):
                        self.assertEqual(float(p),(1+sum(int(r[2])>=int(n) for r in trials if r[0]==model))/2000)
