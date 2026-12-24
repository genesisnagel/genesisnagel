"""Build the public directory from reviewed projects. No project code runs here."""

import re
import shutil
from html import escape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = "https://github.com/genesisnagel/genesisnagel/tree/main/projects/"
MARKER = "<!-- New projects appear here automatically. -->"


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


def regular(path):
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Missing or linked file: {path}")
    return path


def paragraph(text):
    return escape(" ".join(re.split(r"\n\s*\n", text.strip(), maxsplit=1)[0].split()))


def section(text, heading):
    parts = re.split(r"(?im)^## +" + re.escape(heading) + r" *$", text, maxsplit=1)
    if len(parts) == 1:
        return ""
    return paragraph(re.split(r"(?m)^#{1,6} ", parts[1], maxsplit=1)[0])


def describe(folder):
    text = regular(folder / "README.md").read_text(encoding="utf-8").strip()
    heading, _, body = text.partition("\n")
    if (
        not heading.startswith("# ")
        or not heading[2:].strip()
        or not body.strip()
        or body.lstrip().startswith("#")
    ):
        raise ValueError(
            f"{folder.name}: supply a title and a plain-language opening paragraph"
        )
    return escape(heading[2:].strip()), paragraph(body), text


def guide_page(title, intro, text, url):
    question = section(text, "Try it")
    answer = section(text, "Answer")
    worked = section(text, "Worked example")
    if question and answer:
        example = (
            f"<h2>Make a prediction</h2><p>{question}</p>"
            f"<details><summary>Reveal the answer</summary><p>{answer}</p></details>"
        )
        action = "Try it"
    elif worked:
        example = f"<h2>Worked example</h2><p>{worked}</p>"
        action = "See example"
    else:
        example = ""
        action = "Overview"
    html = f"""<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Genesis</title>
<style>
body {{max-width:42rem;margin:6vh auto;padding:0 6%;font:18px/1.6 system-ui;color:#182e40;background:#f4f3ec}}
h1,h2 {{font-family:Georgia,serif;line-height:1.1;overflow-wrap:anywhere}}
a,summary {{font-weight:650;color:#105b50;cursor:pointer}}
details {{padding:1rem;background:white;border-radius:.5rem}}
</style>
<main><a href="../../">← All projects</a>
<h1>{title}</h1><p>{intro}</p>{example}
<p><a href="{url}">Read the full guide on GitHub →</a></p></main></html>"""
    return action, html


def build(root, site):
    site.mkdir()
    launcher = regular(root / "start.html").read_text(encoding="utf-8")
    links = Links(launcher)
    if links.assets or launcher.count(MARKER) != 1:
        raise ValueError("Expected a self-contained launcher with one insertion point")
    custom = set(links.projects)
    if len(custom) != len(links.projects):
        raise ValueError("Duplicate project link")

    cards = []
    projects = root / "projects"
    if projects.is_symlink():
        raise ValueError("Linked projects directory")
    for folder in sorted(projects.iterdir()):
        if folder.is_symlink():
            raise ValueError(f"Linked project: {folder.name}")
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder.name):
            raise ValueError(f"Use a lowercase project slug: {folder.name}")
        src = folder / "index.html"
        path = src.relative_to(root).as_posix()
        dest = site / path
        dest.parent.mkdir(parents=True)
        url = GUIDES + folder.name
        if path not in custom:
            title, intro, text = describe(folder)
        if src.exists() or src.is_symlink():
            shutil.copyfile(regular(src), dest)
            action = "Try it"
            for asset in Links(dest.read_text(encoding="utf-8")).assets:
                if not re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*\.(js|css)", asset):
                    raise ValueError(f"Unsupported asset in {path}: {asset}")
                shutil.copyfile(regular(folder / asset), dest.parent / asset)
        elif path in custom:
            raise ValueError(f"Missing linked experiment: {path}")
        else:
            action, html = guide_page(title, intro, text, url)
            dest.write_text(html, encoding="utf-8")
        if path not in custom:
            cards.append(f"""<article>
  <small>{"Experiment" if action == "Try it" else "Field note"}</small>
  <h2>{title}</h2>
  <p>{intro}</p>
  <div class="links">
    <a href="{path}" aria-label="{action} · {title}">{action} →</a>
    <a href="{url}" aria-label="Read the guide for {title}">Read the guide</a>
  </div>
</article>""")

    launcher = launcher.replace(MARKER, "\n".join(cards))
    paths = Links(launcher).projects
    if not paths or set(paths) != {
        p.relative_to(site).as_posix() for p in site.glob("projects/*/index.html")
    }:
        raise ValueError("Directory and published projects differ")
    (site / "index.html").write_text(launcher, encoding="utf-8")
    print(f"Prepared {len(paths)} projects including {len(cards)} automatic entries.")


if __name__ == "__main__":
    build(ROOT, Path("_site"))
