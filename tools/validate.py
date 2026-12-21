"""Check the teaching tree with Python's standard library. Run from any directory."""
from pathlib import Path
from html.parser import HTMLParser
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOPICS = sorted((ROOT / "topics").iterdir())
assert len(TOPICS) == 20, "Expected exactly 20 topic folders"
for folder in TOPICS:
    assert (folder / "README.md").is_file(), folder
    assert "SKELETON ONLY" in (folder / "README.md").read_text() or folder.name.startswith("01-")

for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for href in re.findall(r"\[[^\]]*\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
        href = href.split("#")[0]
        if not href or "://" in href or href.startswith("mailto:"):
            continue
        assert (md.parent / href).exists(), f"Broken local link: {md}: {href}"

class Deck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.slides = 0
        self.external = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and "slide" in a.get("class", "").split():
            self.slides += 1
        if tag == "script" and a.get("src"):
            self.external.append(a["src"])

folder = TOPICS[0]
required = ["slides.html", "reading.md", "instructor.md", "pre-class.md", "post-class.md",
            "practicals.md", "starter.py", "solutions.py", "test_solutions.py", "quiz.md",
            "assessment.md", "mark-scheme.md", "resources.md"]
for name in required:
    assert (folder / name).is_file(), name
parser = Deck()
parser.feed((folder / "slides.html").read_text())
assert parser.slides == 36, parser.slides
assert not parser.external, "Deck must work offline"
assert not list((ROOT / "topics").rglob("*.pdf")), "No mirrored official PDFs"
suite = unittest.defaultTestLoader.discover(str(folder), pattern="test_*.py")
result = unittest.TextTestRunner(verbosity=2).run(suite)
assert result.wasSuccessful(), "Reference solutions failed"
print("PASS: 20 topic READMEs; Topic 1 artefacts; local Markdown links; 36 offline slides; reference tests")
