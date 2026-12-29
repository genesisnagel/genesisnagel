"""Compile calibrate.cpp with c++ -O3 -std=c++17 -o /tmp/your-executable and pass path as argument."""
import subprocess,sys
from pathlib import Path
base=Path(__file__).resolve().parent
rows=[]
for line in (base.parent/'tanach-balances/tanach.tsv').read_text().splitlines():
    key,text=line.split('\t')
    s=text.replace(' ','').translate(str.maketrans('ךםןףץ','כמנפצ'))
    if len(s)==60:
        rows.append(key+' '+' '.join(str('אבגדהוזחטיכלמנסעפצקרשת'.index(c)) for c in s))
out=subprocess.check_output([sys.argv[1]],input='\n'.join(rows),text=True)
parsed=[(int(p),k,int(n)) for k,n,p in (r.split(',') for r in out.splitlines())]
assert len(parsed)==298
p0,=[p for p,k,n in parsed if k=='Exod.3.14' and n==10]
print(p0, sum(p<=p0 for p,k,n in parsed)-1,sum(p<=500 for p,k,n in parsed)-1)
print(sorted(parsed)[:10])
(base/'calibration.csv').write_text('verse,excess,rank_of_10000\n'+out)
