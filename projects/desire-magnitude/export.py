"""Build the offline reader from the checked-in data, without network calls."""
import json
import sys
from magnitude import ROOT, rows, ordinal
from witnesses import threshold


def bundle():
    data=dict(map=rows("map"), clinical=rows("clinical"), threshold=threshold())
    data["curves"]={}
    for trial in ["Khanna","Ebrahimpour"]:
        obj=ordinal(trial)
        # Keep eight decimal places in percentage points for the browser.
        data["curves"][trial]={k:[[round(v,8) for v in g] for g in obj[k]]
                               for k in ["pre","post"]}
    data["peaks"]=[[float(r['mean'])-float(r['control']),1-int(r['men'])/int(r['n'])]
                   for r in rows('peaks') if r['condition']=='B']
    return 'const dataset='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n'


if __name__=='__main__':
    dst=ROOT/'data.js'
    if '--check' in sys.argv:
        if dst.read_text(encoding='utf8')!=bundle():
            raise SystemExit('Regenerate data.js with python3 -B export.py')
    else:
        dst.write_text(bundle(),encoding='utf8')
