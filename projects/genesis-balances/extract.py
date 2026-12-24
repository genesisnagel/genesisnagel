"""Print Genesis 1 from the pinned Gen.xml supplied on the command line."""
from hashlib import sha256
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

data = Path(sys.argv[1]).read_bytes()
if sha256(data).hexdigest() != '0526e5c9a5fb4d907847645f954ed3d1268fa69decbd872056cedd2668d86449':
    raise ValueError('Expected Gen.xml at the revision in README.md')
chapter = ET.fromstring(data).find(".//{*}chapter[@osisID='Gen.1']")
for i, verse in enumerate(chapter.findall('{*}verse'), 1):
    assert verse.get('osisID') == f'Gen.1.{i}'
    words = [''.join(c for c in w.text if 'א' <= c <= 'ת')
             for w in verse.findall('{*}w')]
    assert words and all(words)
    print(*words)
