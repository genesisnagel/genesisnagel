"""Independent enumeration. Stop counting at the third hit."""
from itertools import permutations
from collections import Counter
from pathlib import Path
from re import search
s=Path(__file__).resolve().parents[1].joinpath('tanach-balances/tanach.tsv').read_text()
# Independent check of word frame using non-overlapping token boundaries
frame=r'(?<!\S)(\S+) (?:\S+ )*?(?!\1 )(\S+) (?!\2 )\S+ \2 \1 (?:\S+ )*?\2(?!\S)'
refs=[line.split()[0] for line in s.splitlines() if search(frame,line.split('\t')[1])]
print(len(refs),refs)
single=[86,31,345,501,25,641,92,541,398,101]
hist=Counter()
for a,b,c,d,e,f,g,h,i,j in permutations(single):
    seq=(257,a,b,c,21,d,21,257,e,f,g,h,21,i,j)
    # prefix sums. Three singletons (each 21) always count, so need six ties.
    n=t=0
    counts=[1]+[0]*20
    for value in seq:
        t=(t+value)%21
        n+=counts[t]
        if n>=6: break
        counts[t]+=1
    hist[min(n-3,3)]+=1
print(hist, hist[3]/3628800)
