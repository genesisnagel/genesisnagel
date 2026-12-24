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
        d=dict(read('torah.tsv'))
        self.assertEqual(len(d),5853)
        self.assertEqual(sum(len(v.split()) for v in d.values()),79982)
        self.assertEqual(sum(len(v.replace(' ','')) for v in d.values()),304850)
        self.assertEqual(d['Deut.6.4'],'שמע ישראל יהוה אלהינו יהוה אחד')
        self.assertIn('גחון',d['Lev.11.42'])
        self.assertIn('משפטן',d['Num.27.5'])
        self.assertEqual(list(d.values())[:31],Path('../genesis-balances/genesis.txt').read_text(encoding='utf8').splitlines())

    def test_endpoints(self):
        found=[]
        count=0
        for r,s in read('torah.tsv'):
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
        self.assertEqual(count,6254735)
        self.assertEqual(found,read('matches.tsv')[1:])

    def test_frequency(self):
        tables=[defaultdict(set) for _ in range(4)]
        tested=0
        for r,a,b,c,d,t,x,y,ok in read('matches.tsv')[1:]:
            if ok=='0': continue
            tested+=1
            k=tuple(sorted((x,y)))
            tables[0][k].add(r)
            if int(b)+1==int(c):
                tables[1][k].add(r)
                if a==b and int(d)==int(c)+1:
                    tables[3][k].add(r)
                    if y.split()[0] in ('בן','בת'):
                        tables[2][k].add(r)
        self.assertEqual([max(map(len,t.values())) for t in tables],[15,14,6,14])
        sims=read('trials.csv',',')
        self.assertEqual(sims[0],['O','1','15',str(tested),'14','6','14'])
        self.assertEqual([r[0] for r in sims[1:]],['W']*1999+['L']*1999)
        rec=read('repeated.tsv')[1:]
        self.assertEqual(len(rec),94)
        self.assertEqual({(x,y):set(rs.split(',')) for x,y,_,_,_,_,rs in rec},
                         {k:v for k,v in tables[0].items() if len(v)>1})
        for x,y,t,n,w,l,rs in rec:
            self.assertEqual(len(set(rs.split(','))),int(n))
            for model,p in zip('WL',(w,l)):
                self.assertEqual(float(p),(1+sum(int(r[2])>=int(n) for r in sims if r[0]==model))/2000)

    def test_context(self):
        triples=defaultdict(set)
        for r,s in read('torah.tsv'):
            words=s.split()
            for x,y,z in zip(words,words[1:],words[2:]):
                if x not in (y,z) and signature(x)!=signature(y+z):
                    triples[x,y,z].add(r)
        limited={k:rs for k,rs in triples.items() if k[1] in ('בן','בת')}
        self.assertEqual(sum(len(v)>=6 for v in limited.values()),8)
        self.assertEqual({k:len(rs) for k,rs in limited.items() if value(k[0])==value(k[1:])},
                         {('אלעזר','בן','אהרן'):6,('אחותך','בת','אביך'):1})
