"""Does a verb return across asher? argv: WLC xml folder."""
import re,sys,random
from collections import Counter,defaultdict
from pathlib import Path
import xml.etree.ElementTree as X
from prepare import N,ORDER,bare
from voice import test
TORAH='Gen Exod Lev Num Deut'.split();WRIT='Ruth 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Lam Dan'.split()
def verbs(folder):
    """verse -> list of (spelling, verb root or '', verb tag, is asher)"""
    for b in ORDER:
        for v in X.parse(Path(folder)/(b+'.xml')).iter(N+'verse'):
            out=[]
            for w in v.iter(N+'w'):
                if w.get('type')=='x-ketiv':continue
                mo=w.get('morph','');ls=w.get('lemma','').split('/');root=tag=''
                if mo[:1]=='H':
                    for j,g in enumerate(mo[1:].split('/')):
                        if g[:1]=='V':root=re.sub(r'\D','',ls[min(j,len(ls)-1)]);tag=g;break
                out.append((bare(''.join(w.itertext())),root,tag,any(re.sub(r'\D','',x)=='834' for x in ls)))
            yield b,v.get('osisID'),out
def units(folder,win=3):
    U=[]
    for b,ref,ws in verbs(folder):
        for i,w in enumerate(ws):
            if not w[3]:continue
            l=next((ws[j]+(i-j,) for j in range(i-1,max(-1,i-win-1),-1) if ws[j][1]),None)
            r=next((ws[j]+(j-i,) for j in range(i+1,min(len(ws),i+win+1)) if ws[j][1]),None)
            if l and r:U.append(dict(book=b,ref=ref,l=l,r=r,mid=w[0],echo=l[1]==r[1],gap=l[4]+r[4]))
    return U
def perm(U,strata,n,seed=314):
    """Shuffle right-hand verbs inside strata. Only strata that can change are shuffled."""
    g=defaultdict(list)
    for u in U:g[strata(u)].append(u)
    rng=random.Random(seed);obs=sum(u['echo'] for u in U);exp=0;fixed=0;live=[];free=0
    for q in g.values():
        L=[u['l'][1] for u in q];Rr=[u['r'][1] for u in q];cl,cr=Counter(L),Counter(Rr)
        exp+=sum(cl[x]*cr[x] for x in cl)/len(q)
        if len(cl)>1 and len(cr)>1 and set(cl)&set(cr):live.append((L,Rr));free+=len(q)
        else:fixed+=sum(map(str.__eq__,L,Rr))
    h=Counter()
    for _ in range(n):
        s=fixed
        for L,Rr in live:
            rng.shuffle(Rr);s+=sum(map(str.__eq__,L,Rr))
        h[s]+=1
    hit=sum(v for k,v in h.items() if k>=obs);m=sum(k*v for k,v in h.items())/n;sd=(sum(v*(k-m)**2 for k,v in h.items())/n)**.5
    return dict(units=len(U),movable=free,echoes=obs,expected=round(exp,2),sd=round(sd,2),z=round((obs-m)/sd,2) if sd else None,largest=max(h),hits=hit,n=n,p=(hit+1)/(n+1)),h
def pgn(tag):
    return tag[3:6] if len(tag)>=6 and tag[2] in 'pqiwhjv' else ''
key=lambda u:(u['book'],u['r'][2])
person=lambda u:(u['book'],pgn(u['r'][2]) or u['r'][2])
ch=lambda u:(u['ref'].rsplit('.',1)[0],)
def job(a):
    name,folder,seed,n=a;w=int(name[-1]) if name.startswith('window') else 3
    U=[u for u in units(folder,w) if u['book']!='Exod'];k=key
    if name.startswith('shuffle'):pass
    elif name=='inside chapter':k=ch
    elif name=='inside chapter and tag':k=lambda u:ch(u)+(u['r'][2],)
    elif name=='each pair once':U=list({(u['l'][0],u['r'][0]):u for u in reversed(U)}.values())
    elif name=='each root once per book':U=list({(u['book'],u['l'][1],u['r'][1]):u for u in reversed(U)}.values())
    elif name=='without be, do, say':U=[u for u in U if not {u['l'][1],u['r'][1]}&{'1961','6213','559'}]
    elif name=='without kaasher':U=[u for u in U if u['mid']=='אשר']
    elif name=='Torah':U=[u for u in U if u['book'] in TORAH]
    elif name=='Prophets':U=[u for u in U if u['book'] not in TORAH+WRIT]
    elif name=='Writings':U=[u for u in U if u['book'] in WRIT]
    return name,perm(U,k,n,seed)
def main():
    from concurrent.futures import ProcessPoolExecutor
    f=sys.argv[1];A=units(f);U=[u for u in A if u['book']!='Exod']
    jobs=[(f'shuffle {i}',f,314+i,50000) for i in range(4)]+[(n,f,314,20000) for n in ('inside chapter','inside chapter and tag','each pair once','each root once per book','without be, do, say','without kaasher','Torah','Prophets','Writings','window 1','window 2','window 5')]
    with ProcessPoolExecutor(4) as ex:R=list(ex.map(job,jobs))
    H=sum((r[1][1] for r in R[:4]),Counter());hit=sum(r[1][0]['hits'] for r in R[:4])
    print('S1, 200,000 shuffles, hits',hit,'p',(hit+1)/200001,R[0][1][0])
    print('histogram',sorted(H.items()))
    for n,(d,_) in R[4:]:print(f'{n:24}',d)
    t=defaultdict(lambda:[0,0,0,0])
    for u in U:
        a,b=pgn(u['l'][2]),pgn(u['r'][2])
        if a and b:t[u['book']][(0 if u['echo'] else 2)+(a!=b)]+=1
    print('S2 same person',test(t))
    E=[u for u in A if u['echo']];print('echo gaps',sorted(Counter(u['gap'] for u in E).items()),'exact spelling',sum(u['l'][0]==u['r'][0] for u in E))
    print('identical words:');[print('  ',u['ref'],u['l'][0],u['mid'],u['r'][0],'gap',u['gap'],u['l'][2],u['r'][2]) for u in E if u['l'][0]==u['r'][0]]
    print('first person both sides:');[print('  ',u['ref'],u['l'][0],u['mid'],u['r'][0]) for u in E if pgn(u['l'][2])[:1]=='1'==pgn(u['r'][2])[:1]]
    print('any word A asher A, touching:',[(r,ws[i-1][0],ws[i][0]) for b,r,ws in verbs(f) for i in range(1,len(ws)-1) if ws[i][3] and ws[i-1][0]==ws[i+1][0]])
    with open('echoes.tsv','w',encoding='utf8') as o:
        for u in E:o.write('\t'.join([u['ref'],u['l'][0],u['mid'],u['r'][0],u['l'][1],u['l'][2],u['r'][2],str(u['gap'])])+'\n')
if __name__=='__main__':main()
