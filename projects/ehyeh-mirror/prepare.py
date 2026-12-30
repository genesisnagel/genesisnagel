"""Join speaker labels to every first person singular verb. argv: WLC xml folder, speaker folder. Writes verbs.tsv"""
import csv,re,sys,unicodedata
from bisect import bisect_right
from collections import defaultdict,Counter
from pathlib import Path
import xml.etree.ElementTree as X
from difflib import SequenceMatcher
N='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
ORDER='Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split()
def bare(s):return ''.join(c for c in unicodedata.normalize('NFD',s) if 'א'<=c<='ת')
def spans(path):
    out=[]
    for r in csv.DictReader(open(path,encoding='utf-8-sig'),delimiter='\t'):
        a,b=r['CLEAR START'],r['CLEAR END']
        if a[:1]=='o' and b[:1]=='o':out.append((int(a[1:]),int(b[1:]),r['SPEAKER (FCBH)']))
    return sorted(out)
def finder(path):
    by=defaultdict(list)
    for a,b,s in spans(path):
        for ch in range(a//10**7,b//10**7+1):by[ch].append((a,b,s))
    def f(x):
        hit=[(b-a,s) for a,b,s in by[x//10**7] if a//10<=x//10<=b//10]
        return min(hit)[1] if hit else ''
    return f
def after(ws,i):return ws[i+1][1] if i+1<len(ws) else '-'
def main():
    wlc,sp=map(Path,sys.argv[1:3])
    clear=defaultdict(dict)
    for l in open(sp/'alignment-quotations-clear.tsv',encoding='utf8'):
        c=l.rstrip('\n').split('\t')
        if len(c)>4 and c[2][:1]=='o':
            i=int(c[2][1:]);clear[i//10000][i//10]=clear[i//10000].get(i//10,'')+bare(c[4])
    f={k:finder(sp/(v+'-Aligned-Projections.tsv')) for k,v in dict(clear='Clear',esv='ESV',nasb='NASB95').items()}
    rows=[];miss=0
    for bi,b in enumerate(ORDER,1):
        for v in X.parse(wlc/(b+'.xml')).iter(N+'verse'):
            _,c,n=v.get('osisID').split('.');key=(bi*1000+int(c))*1000+int(n)
            ws=[(w.get('lemma',''),w.get('morph',''),''.join(w.itertext())) for w in v.iter(N+'w') if w.get('type')!='x-ketiv']
            ids=sorted(clear[key]);pos={}
            for m in SequenceMatcher(None,[bare(w[2]) for w in ws],[clear[key][i] for i in ids],False).get_matching_blocks():
                for k in range(m.size):pos[m.a+k]=ids[m.b+k]
            for i,(lem,mo,t) in enumerate(ws):
                lang,segs=mo[:1],mo[1:].split('/');ls=lem.split('/')
                if lang!='H':continue
                for j,g in enumerate(segs):
                    if re.fullmatch(r'V.[iqp]1cs',g):
                        root=re.sub(r'\D','',ls[min(j,len(ls)-1)]) or re.sub(r'\D','',lem)
                        if i not in pos:miss+=1;continue
                        nxt=bare(ws[i+1][2]) if i+1<len(ws) else ''
                        rows.append([b,c,n,i+1,bare(t),root,g[1],nxt,g[2],after(ws,i),' '.join(bare(w[2]) for w in ws[i+1:i+3])]+[f[k](pos[i]*10) for k in f])
    with open('verbs.tsv','w',encoding='utf8') as o:
        o.write('book\tchapter\tverse\tword\tspelling\tstrong\tstem\tnext\tform\ttag\ttwo\tclear\tesv\tnasb\n')
        for r in rows:o.write('\t'.join(map(str,r))+'\n')
    print('units',len(rows),'unaligned',miss,'labelled',sum(bool(r[11]) for r in rows),Counter(r[11] for r in rows).most_common(8))
if __name__=='__main__':main()
