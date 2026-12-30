"""MACULA Hebrew TSV + speaker spans -> words.tsv (one row per written word)."""
import csv,re,sys,unicodedata
from collections import defaultdict,Counter
csv.field_size_limit(10**9)
bare=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if 'א'<=c<='ת')
by=defaultdict(list)
for r in csv.DictReader(open('src/Clear-Aligned-Projections.tsv',encoding='utf-8-sig'),delimiter='\t'):
    a,b=r['CLEAR START'],r['CLEAR END']
    if a[:1]==b[:1]=='o':
        a,b=int(a[1:]),int(b[1:])
        for ch in range(a//10**9 if len(str(b))>11 else 0,b//10**9+1) if False else range(a//10**7,b//10**7+1):by[ch].append((a,b,r['SPEAKER (FCBH)']))
def speaker(x):
    h=[(b-a,s) for a,b,s in by[x//10**7] if a<=x<=b];return min(h)[1] if h else ''
GOD={'God','Lord','LORD','Yahweh','GOD','God’s','LORD’s','Lord’s','LORD’S','GOD’s','El','Elohe','Mighty One','Almighty','most high','the most high','mighty one','Lord’'}
NAME={'3068':'YHWH','3069':'YHWH','430':'Elohim','433':'Eloah','426':'Elah (Aramaic)','410':'El','136':'Adonai','113':'Adon','7706':'Shaddai','5945':'Elyon','5943':'Elyon (Aramaic)','3050':'Yah','46':'Abir','4756':'Mare (Aramaic)'}
words=[];names=[];cur=None
def flush():
    if cur:words.append(cur)
for r in csv.DictReader(open('src/macula.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    if cur is None or r['ref']!=cur['ref']:
        flush();cur=dict(ref=r['ref'],t='',pos=[],lem=[],state=[],pre='',name='',suf=0,verb='',noun='',x=int(r['xml:id'][1:]))
    b=bare(r['text']);n=re.sub(r'\D','',r['strongnumberx']).lstrip('0');cur['t']+=b;cur['pos'].append(r['pos']);cur['lem'].append(r['lemma'])
    if cur['name'] and r['pos'] =='suffix':cur['suf']=1
    if r['pos']=='verb':cur['verb']=bare(r['lemma'])
    if r['pos']=='noun' and r['state']=='construct':cur['noun']=bare(r['lemma'])
    if n in NAME and r['pos']!='suffix':
        g=r['english'].strip()
        ok=(n in('3068','3069','3050','7706')) or g in GOD and n not in('426',) or n=='426' and g=='god' or n=='4756' and g=='Lord' or n=='46'
        if ok:
            cur['name']=NAME[n];cur['st']=r['state'];cur['gloss']=g;cur['nm']=b
    elif not cur['name'] and b:cur['pre']+=b
flush()
with open('words.tsv','w') as o:
    o.write('ref\ttext\tname\tstate\tsuffix\tprefix\tverb\tnoun\tspeaker\tpos\n')
    for w in words:o.write('\t'.join(map(str,[w['ref'],w['t'],w['name'],w.get('st',''),w['suf'],w['pre'] if w['name'] else '',w['verb'],w['noun'],speaker(w['x']),'+'.join(w['pos'])]))+'\n')
print(len(words),Counter(w['name'] for w in words if w['name']).most_common())
print(Counter((w['name'],w['pre']) for w in words if w['name'] in('YHWH','Elohim')).most_common(20))
print(Counter(w.get('st') for w in words if w['name']=='Elohim'),sum(w['suf'] for w in words if w['name']=='Elohim'))
