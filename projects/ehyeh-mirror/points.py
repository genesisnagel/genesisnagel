"""T2. Which letters do the Masoretes leave without a point? argv: folder of WLC xml files."""
import sys,re,unicodedata
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as X
from breath import ABC,FOLD,T
N='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
PTS={chr(c) for c in range(0x5b0,0x5bd)}|{'\u05c7'}
def words(folder):
    for f in sorted(Path(folder).glob('*.xml')):
        if f.stem=='VerseMap':continue
        for v in X.parse(f).iter(N+'verse'):
            for w in v.findall(N+'w'):
                if w.get('type')=='x-ketiv':continue
                yield v.get('osisID'),w.get('lemma',''),unicodedata.normalize('NFD',''.join(w.itertext())).replace('/','')
def letters(s):
    out=[]
    for c in s.translate(FOLD):
        if c in ABC:out.append([c,set()])
        elif c in PTS and out:out[-1][1].add(c)
    return out
def main():
    modes={'planned: every noninitial letter':Counter(),'medial letters only':Counter()}
    tot={k:Counter() for k in modes};seen=0
    for ref,lem,s in words(sys.argv[1]):
        l=letters(s)
        if ''.join(c for c,_ in l).endswith('יהוה'):continue
        if not any(p for _,p in l):continue
        seen+=1
        for i,(c,p) in enumerate(l[1:],1):
            for k in modes:
                if k.startswith('medial') and i==len(l)-1:continue
                tot[k][c]+=1;modes[k][c]+=not p
    print('words',seen)
    for k in modes:
        r=sorted(ABC,key=lambda c:-modes[k][c]/tot[k][c]);print(k)
        print('  '.join(f'{c} {modes[k][c]}/{tot[k][c]}={modes[k][c]/tot[k][c]:.4f}' for c in r));print('top four hits',len(T&set(r[:4])))
if __name__=='__main__':main()
