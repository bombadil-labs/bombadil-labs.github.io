import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree
from html.parser import HTMLParser
from urllib.parse import urlsplit
from desk import ROOT, edition, validate, markup, digest


class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k not in ("src", "href") or not v or urlsplit(v).scheme:
                continue
            path = urlsplit(v).path
            if not path or path.startswith("/mechinterp-lab/"):
                continue
            target = (
                ROOT.parent if path.startswith("/") else self.page.parent
            ) / path.lstrip("/")
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                raise ValueError((self.page, v))


class Tests(unittest.TestCase):
    def test_routes(self):
        records = edition()
        rss = ElementTree.parse(ROOT.parent / "feed.xml")
        self.assertEqual(len(records), len(rss.findall("channel/item")))
        self.assertEqual(len({r["id"] for r in records}), len(records))
        for f in ROOT.parent.rglob("index.html"):
            if "model-research" in f.parts:
                continue
            parser = Links()
            parser.page = f
            parser.feed(f.read_text())

    def test_review(self):
        r = next(r for r in edition() if r["id"] == "zigcert")
        for update in [
            dict(release="draft"),
            dict(review=""),
            dict(id="../unsafe"),
            dict(status="essay"),
            dict(pin="main"),
            dict(questions=["unknown"]),
        ]:
            with self.assertRaises(ValueError):
                validate(dict(r, **update))

    def test_manuscript(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "site"
            desk = work / "_press"
            shutil.copytree(ROOT, desk)
            shutil.copy(ROOT.parent / "style.css", work)

            draft = Path(tmp) / "private"

            def run(*args, ok=True):
                proc = subprocess.run(
                    [sys.executable, desk / "desk.py", *args],
                    text=True,
                    capture_output=True,
                )
                self.assertEqual(proc.returncode == 0, ok, proc.stderr)
                return proc.stdout

            run("--new", draft)
            meta = draft / "metadata.json"
            meta.write_text(
                json.dumps(
                    dict(
                        json.loads(meta.read_text()),
                        id="test-only",
                        byline="A. Writer",
                        title="Trial",
                        summary="A private test",
                    )
                )
            )
            essay = draft / "article.md"
            essay.write_text("First text <script>alert(1)</script>")
            preview = run("--essay", draft)
            self.assertNotIn("<script>", preview)
            h = preview.strip()[-64:]
            args = ["--essay", draft, "--editor", "Editor", "--approve", h]
            run(*args, ok=False)
            essay.write_text("Changed text")
            run(*args, "--author-ok", h, ok=False)
            self.assertFalse((desk / "sources/test-only.json").exists())
            essay.write_text("First text <script>alert(1)</script>")
            run(*args, "--author-ok", h)
            subprocess.run([sys.executable, desk / "build.py"], check=True)
            page = (work / "research/test-only/index.html").read_text()
            inquiries = (work / "inquiries/index.html").read_text()
            self.assertRegex(inquiries, r'/style.css\?v=[a-f0-9]{12}')
            self.assertIn('<div><a href="#observer"><span>01</span> Observation</a></div>', inquiries)
            self.assertIn("A. Writer · Human-written", page)
            self.assertNotIn("<script>", page)
            self.assertIn("Trial", (work / "essays/index.html").read_text())
            self.assertIn("Trial", (work / "feed.xml").read_text())
            run(*args, "--author-ok", h, ok=False)


if __name__ == "__main__":
    unittest.main()
