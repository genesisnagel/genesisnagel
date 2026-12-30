"""Build the lab's full list of 620-letter windows from the repository transcription."""
from crown import read, books
from itertools import accumulate
from pathlib import Path
import json

def index(d):
    for _,rs in books(d):
        letters=list(accumulate((len(''.join(d[r])) for r in rs),initial=0))
        words=list(accumulate((len(d[r]) for r in rs),initial=0))
        lookup={n:i for i,n in enumerate(letters)}
        for i,r in enumerate(rs):
            j=lookup.get(letters[i]+620)
            if j is not None:
                last=rs[j-1]
                yield [r,last,d[r][0],d[last][-1],words[j]-words[i]]
def script(d):
    return 'const intervals = [\n'+',\n'.join(json.dumps(a,ensure_ascii=False) for a in index(d))+'\n];\n'
if __name__=='__main__':
    Path(__file__).with_suffix('.js').write_text(script(read()),encoding='utf8')
