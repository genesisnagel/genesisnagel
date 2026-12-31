"""Regenerate the interactive page data from the tabulated source values."""
import json
import audit
import sensitivity as s


def model():
    d = audit.trial()
    return dict(
        counts=[[d[arm][1][k] for arm in ('HBS','placebo')] for k in range(3)],
        gaps=[[s.responder_gap(k,missing) for missing in (False,True)] for k in (1,2,3)],
        ranks=[s.stress(k) for k in range(3)],
        contrasts=[dict(study=r['study'],endpoint=r['endpoint'],n=int(r['n']),men=int(r['men']),
                        points=audit.contrast(r)) for r in audit.load('contrasts')
                   if r['arm']=='higher' and r['endpoint']!='delay_task'],
        atlas=audit.load('atlas'))


def render():
    return 'const data = '+json.dumps(model(),ensure_ascii=False,indent=1)+';\n'


if __name__ == '__main__':
    (audit.ROOT / 'data.js').write_text(render(), encoding='utf-8')
