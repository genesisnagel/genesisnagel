"""Extract the written text or encode the local TSV for scan.cpp."""
from pathlib import Path
import hashlib
import sys
import xml.etree.ElementTree as ET

BOOKS = 'Gen Exod Lev Num Deut Josh Judg 1Sam 2Sam 1Kgs 2Kgs Isa Jer Ezek Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Ps Prov Job Song Ruth Lam Eccl Esth Dan Ezra Neh 1Chr 2Chr'.split()
ABC = 'אבגדהוזחטיכלמנסעפצקרשת'
FINAL = str.maketrans('ךםןףץ', 'כמנפצ')


def extract(folder):
    pins = {name: digest for digest, name in
            (row.split() for row in Path('sources.sha256').read_text().splitlines())}
    for book in BOOKS:
        name = book + '.xml'
        data = (folder/name).read_bytes()
        if hashlib.sha256(data).hexdigest() != pins[name]:
            raise ValueError(name)
        for v in ET.fromstring(data).iterfind('.//{*}verse'):
            ref = v.get('osisID')
            words = [''.join(c for c in ''.join(w.itertext()) if 'א' <= c <= 'ת') for w in v.findall('{*}w')]
            assert words and all(words) and ref.startswith(book+'.')
            print(ref, ' '.join(words), sep='\t')


def encode():
    verses = [line.split('\t')[1].split() for line in Path('tanach.tsv').read_text(encoding='utf8').splitlines()]
    vocab = sorted(set(w for words in verses for w in words))
    ids = {w:i for i,w in enumerate(vocab)}
    print(len(vocab),len(verses),ids['בן'],ids['בת'],ids['אלעזר'],ids['אהרן'])
    for w in vocab:
        print(''.join(chr(97+ABC.index(c)) for c in w.translate(FINAL)))
    for words in verses:
        print(len(words), *(ids[w] for w in words))


if __name__ == '__main__':
    extract(Path(sys.argv[1])) if len(sys.argv)>1 else encode()
