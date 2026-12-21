"""Read-only classroom validation. Run with Python 3.10+ from any directory.
Checks complete packs and candidate packs with slides without upgrading gates.
"""
from pathlib import Path
from html.parser import HTMLParser
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
TOPICS = sorted(p for p in (ROOT / "topics").iterdir() if p.is_dir())
assert len(TOPICS) == 20, "Expected exactly 20 topic folders"
REQUIRED = ["slides.html", "reading.md", "instructor.md", "pre-class.md", "post-class.md",
            "practicals.md", "starter.py", "solutions.py", "test_solutions.py", "quiz.md",
            "assessment.md", "mark-scheme.md", "resources.md"]
for folder in TOPICS:
    readme = folder / "README.md"
    assert readme.is_file(), folder
    status = readme.read_text(encoding="utf-8")
    assert "SKELETON ONLY" in status or "Status: COMPLETE" in status, f"Unknown gate: {folder}"
    if "Status: COMPLETE" in status:
        assert (folder / "slides.html").is_file(), f"Complete gate without slides: {folder}"

for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for href in re.findall(r"\[[^\]]*\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
        href = href.split("#")[0]
        if not href or "://" in href or href.startswith("mailto:"):
            continue
        assert (md.parent / href).exists(), f"Broken local link: {md}: {href}"

class Deck(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.slides = 0
        self.remote_assets = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and "slide" in a.get("class", "").split():
            self.slides += 1
        asset = a.get("src") if tag in ("script", "img", "iframe", "audio", "video") else None
        if tag == "link" and a.get("rel") == "stylesheet":
            asset = a.get("href")
        if asset and not asset.startswith("data:"):
            if "://" in asset or asset.startswith("//"):
                self.remote_assets.append(asset)
            else:
                assert (self.path.parent / asset).exists(), f"Missing asset: {asset}"
        if tag == "a":
            href = a.get("href", "").split("#")[0]
            if href and "://" not in href and not href.startswith("mailto:"):
                assert (self.path.parent / href).exists(), f"Broken HTML link: {self.path}: {href}"

checked = []
for folder in TOPICS:
    if not (folder / "slides.html").is_file():
        continue
    for filename in REQUIRED:
        assert (folder / filename).is_file(), f"Missing artefact: {folder}/{filename}"
    path = folder / "slides.html"
    source = path.read_text(encoding="utf-8")
    parser = Deck(path)
    parser.feed(source)
    assert parser.slides >= 18, f"Too few slides in {folder}: {parser.slides}"
    if folder.name[:2] in ("01", "02"):
        assert parser.slides == 36, f"Expected 36 slides: {folder}"
    assert not parser.remote_assets, f"Deck needs network assets: {parser.remote_assets}"
    assert "@import" not in source, "External CSS imports not permitted"
    # Separate processes prevent identically named test/solution modules colliding.
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(folder),
                    "-p", "test_*.py", "-v"], check=True, cwd=ROOT)
    checked.append(folder.name)

for path in ROOT.glob("*.html"):
    parser = Deck(path)
    parser.feed(path.read_text(encoding="utf-8"))
assert not list((ROOT / "topics").rglob("*.pdf")), "No mirrored official PDFs"
print("PASS: 20 topic gates; local Markdown/HTML links; offline assets; reference tests")
print("Validated complete/candidate packs:", ", ".join(checked))
