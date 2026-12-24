"""Synthetic publishing checks. Never run a submitted project."""

import runpy
import tempfile
import unittest
from pathlib import Path

pages = runpy.run_path(str(Path(__file__).with_name("build_pages.py")))


class DirectoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.out = self.root / "out"
        self.folder = self.root / "projects" / "sample"
        self.folder.mkdir(parents=True)
        self.readme = self.folder / "README.md"
        self.readme.write_text("# One & two\n\nChange one number.\n")
        self.index = self.folder / "index.html"
        self.home = self.root / "start.html"
        self.home.write_text("<nav>" + pages["MARKER"] + "</nav>")

    def build(self):
        pages["build"](self.root, self.out)
        return (self.out / "index.html").read_text()

    def test_automatic_demo(self):
        self.index.write_text(
            '<link rel="stylesheet" href="app.css"><script src="app.js"></script>'
        )
        for asset in ["app.css", "app.js", "secret.txt", "test.py"]:
            (self.folder / asset).write_text("sample")
        home = self.build()
        self.assertIn("One &amp; two", home)
        self.assertIn("Change one number.", home)
        self.assertIn("Try it", home)
        self.assertEqual(home.count("projects/sample/index.html"), 1)
        self.assertEqual(
            {p.name for p in (self.out / "projects/sample").iterdir()},
            {"app.js", "app.css", "index.html"},
        )

    def test_prediction_without_javascript(self):
        self.readme.write_text(
            "# Sum\n\nAdd two numbers.\n\n## Try it\n\n2 + 3?\n\n## Answer\n\n5"
        )
        self.assertIn("Try it", self.build())
        result = (self.out / "projects/sample/index.html").read_text()
        self.assertIn("<summary>Reveal the answer</summary><p>5</p>", result)

    def test_worked_example(self):
        self.readme.write_text(
            "# Example\n\nA comparison.\n\n## Worked example\n\n2 < 3"
        )
        self.assertIn("See example", self.build())
        self.assertIn("2 &lt; 3", (self.out / "projects/sample/index.html").read_text())

    def test_guide_only_escapes_markup(self):
        self.readme.write_text("# Project\n\n<script>alert(1)</script>")
        home = self.build()
        self.assertNotIn("<script>", home)
        self.assertIn("Overview", home)
        self.assertNotIn("Try it", home)

    def test_existing_entry(self):
        self.home.write_text(
            self.home.read_text() + '<a href="projects/sample/index.html">Existing</a>'
        )
        self.index.write_text("<h1>Sample</h1>")
        self.assertEqual(self.build().count("projects/sample/index.html"), 1)

    def test_missing_intro(self):
        self.readme.write_text("# Title only")
        with self.assertRaises(ValueError):
            self.build()

    def test_symlink(self):
        self.index.symlink_to(self.home)
        with self.assertRaises(ValueError):
            self.build()

    def test_path_escape(self):
        self.index.write_text('<script src="../other.js"></script>')
        with self.assertRaises(ValueError):
            self.build()


if __name__ == "__main__":
    unittest.main()
