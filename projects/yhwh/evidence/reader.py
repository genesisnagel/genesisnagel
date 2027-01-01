"""Render the paper and package it with the three tables in a portable reader."""
import csv
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parent
data = {}
for name in ['joins', 'names', 'lamed']:
    with (root / f'{name}.tsv').open(encoding='utf-8') as f:
        data[name] = list(csv.reader(f, delimiter='\t'))[1:]
template = (root / 'reader.html.in').read_text(encoding='utf-8')
payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
md = (root.parent / 'README.md').read_text(encoding='utf-8')
md = md.replace('(evidence/', '(https://github.com/genesisnagel/genesisnagel/blob/main/projects/yhwh/evidence/')
md = md.replace('(https://genesisnagel.github.io/genesisnagel/projects/yhwh/)', '(#reader)')
md = re.sub(r'^\[Read the full paper in the interactive edition\].*? · ', '', md, flags=re.M)
paper = subprocess.run(['pandoc','--from=gfm','--to=html5','--wrap=none','--no-highlight'],
                       input=md, text=True, check=True, capture_output=True).stdout
paper = re.sub(r'<colgroup>.*?</colgroup>', '', paper, flags=re.S)
paper = re.sub(r'<table[^>]*>', '<div class="wrap" tabindex="0"><table>', paper).replace('</table>','</table></div>')
paper = re.sub(r'([\u0590-\u05ff]+(?: (?:[·…] )?[\u0590-\u05ff]+)*)', r'<bdi lang="he" dir="rtl">\1</bdi>', paper)
headings = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', paper)
assert len(headings) == 15
menu = ''.join(f'<a href="#{slug}">{t}</a>' for slug, t in headings)
paper = paper.replace('<h2 ', '<div id="contents"><strong>Contents</strong>@@MENU@@</div><h2 ', 1)
for key, value in [('@@CORPUS@@',payload), ('@@PAPER@@',paper), ('@@MENU@@',menu)]:
    assert template.count(key) == 1
    template = template.replace(key,value)
(root.parent / 'index.html').write_text(template,encoding='utf-8')
