"""Publish only the launcher, listed experiments and their local scripts/styles."""
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path

root = Path(__file__).resolve().parents[1]
site = Path("_site")
site.mkdir()  # Always start with an empty output directory.


class Links(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.projects = []
        self.assets = set()
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href", "").startswith("projects/"):
            self.projects.append(a["href"])
        if tag == "script" and "src" in a:
            self.assets.add(a["src"])
        if tag == "link" and a.get("rel") == "stylesheet":
            self.assets.add(a["href"])


def copy(path):
    source = root / path
    if source.resolve() != source or not source.is_file():
        raise ValueError(f"Missing or linked file: {path}")
    dest = site / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest)


launcher = (root / "start.html").read_text(encoding="utf-8")
links = Links(launcher)
if not links.projects or links.assets:
    raise ValueError("Expected a self-contained launcher with project links")
if len(set(links.projects)) != len(links.projects):
    raise ValueError("Duplicate project link")
for path in links.projects:
    if not re.fullmatch(r"projects/[a-z0-9-]+/index\.html", path):
        raise ValueError(f"Invalid project link: {path}")
    copy(path)
    page = Links((site / path).read_text(encoding="utf-8"))
    for asset in page.assets:
        if not re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*\.(js|css)", asset):
            raise ValueError(f"Unsupported asset in {path}: {asset}")
        copy(Path(path).parent / asset)

(site / "index.html").write_text(launcher, encoding="utf-8")
print(f"Published layout ready for {len(links.projects)} experiments.")
