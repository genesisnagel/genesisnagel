import re,sys,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
abc='אבגדהוזחטיכלמנסעפצקרשת'
v=list(range(1,10))+list(range(10,100,10))+[100,200,300,400]
def key(s):return [abc.index(c) for c in s.translate(str.maketrans('ךםןףץ','כמנפצ')) if c!=' ']
def value(s):return sum(v[i] for i in key(s))
def bare(s):return re.sub('[^א-ת]','',s)
if __name__=='__main__':
 files=sorted(Path(sys.argv[1]).glob('*.xml'))
 assert len(files)==39
 chains={};forms={};verses={}; hits=Counter()
 with open('sources.tsv','w') as src,open('index.tsv','w') as idx:
  print('verse','position','lemma','written','value',sep='\t',file=idx)
  for f in files:
   print(f.name,hashlib.sha256(f.read_bytes()).hexdigest(),sep='\t',file=src)
   for verse in ET.parse(f).iterfind('.//{*}verse'):
    r=verse.get('osisID'); words=[]
    for w in verse.findall('{*}w'):
     s=bare(''.join(w.itertext()));words.append(s)
     l=w.get('lemma','').split('/')[-1].split(' ')[0]
     if l in '3068 3069 3050 410 433 430 136 7706 5945 426 5943 5946 6635'.split() or (l=='1961' and s.endswith('אהיה')):
      hits[l]+=1;print(r,len(words),l,s,value(s),sep='\t',file=idx)
    for i,w in enumerate(verse.findall('{*}w')):
     l=w.get('lemma','').split('/')[-1].split(' ')[0]
     if l in '3068 3069 3050 410 433 430 136 7706 5945 426 5943 5946 6635'.split() or (l=='1961' and words[i].endswith('אהיה')):
      forms.setdefault((l,words[i]),[]).append(r)
      if l in ('410','430','426','433') and w.get('morph','').endswith('c') and i+1<len(words):
       chains.setdefault(' '.join(words[i:i+2]),[]).append(r)
    verses[r]=words
 for file,data in [('constructs',chains),('forms',forms)]:
  with open(file+'.tsv','w') as table:
   print('key','value','tokens','references',sep='\t',file=table)
   for k,rr in sorted(data.items()):
    print(k if isinstance(k,str) else ':'.join(k),value(k if isinstance(k,str) else k[1]),len(rr),','.join(rr),sep='\t',file=table)
 print(len(verses),hits)
 with open("bearers.tsv","w") as f:
  print("verse","label","value","bearer",sep="\t",file=f)
  for line,obj in zip(open("bearers.txt"),["place","altar","altar","altar","king","Jerusalem","city"]):
   r,s=line.strip().split(" ",1)
   if s not in " ".join(verses[r]):print(r,s,verses[r])
   print(r,s,value(s),obj,sep="\t",file=f)
 with open('catalogue.tsv','w') as out:
  print('expression','value','example','exact sequences','verses',sep='\t',file=out)
  phrases={}
  for line in open('names.txt'):
   r,s=line.strip().split(' ',1)
   if not re.search(r'(?:^| )[ובכלמשה]*'+s+r'(?: |$)',' '.join(verses[r])):
    print(r,s,' '.join(verses[r]));continue
   phrases.setdefault(s,r)
  refs={s:[] for s in phrases}
  for r,ws in verses.items():
   for i in range(len(ws)):
    for n in range(1,min(5,len(ws)-i)+1):
     s=' '.join(ws[i:i+n])
     if s in refs:refs[s].append(r)
  for s,r in phrases.items():print(s,value(s),r,len(refs[s]),','.join(dict.fromkeys(refs[s])),sep='\t',file=out)
