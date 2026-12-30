import csv,collections
n=collections.Counter()
with open('words.tsv') as f,open('register.tsv','w') as out:
 print('tag','written','reference',sep='\t',file=out)
 for w in csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE):
  if w['name']:
   print(w['name'],w['text'],w['ref'],sep='\t',file=out)
   n[w['name']]+=1
print(n)
