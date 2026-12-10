import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import unittest
from urllib.parse import urlsplit
from zipfile import ZipFile

from build import build

DIST = Path(__file__).resolve().parents[1] / "dist"


class Links(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for attribute in ("href", "src"):
            if attribute in attrs:
                self.links.append(attrs[attribute])

  
class SiteTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        build()

    def test_internal_links(self):
        pages = {
            page: Links(page.read_text(encoding="utf-8"))
            for page in DIST.rglob("*.html")
        }

        for page, parsed in pages.items():
            for link in parsed.links:
                parts = urlsplit(link)

                if parts.scheme or parts.netloc:
                    continue

                if parts.path.startswith("/"):
                    target = (DIST / parts.path.lstrip("/")).resolve()
                elif parts.path:
                    target = (page.parent / parts.path).resolve()
                else:
                    target = page

                if target.is_dir():
                    target = target / "index.html"

                with self.subTest(page=page.name, link=link):
                    self.assertTrue(target.is_file(), target)

                    if parts.fragment:
                        self.assertIn(
                            parts.fragment,
                            pages[target].ids
                        )


    def test_ready_and_planned_content(self):
        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertEqual(home.count('data-topics='), 7)
        self.assertEqual(home.count('data-status="Planned"'), 2)
        self.assertNotIn("npx frameby", home)
        self.assertIn("PAPER &amp; LAB", home)
        flf003 = (DIST / "labs/safetensors-backdoors/index.html").read_text(encoding="utf-8")
        self.assertIn("Synthetic fixtures only", flf003)
        self.assertIn("Download lab ZIP", flf003)
        lab = (DIST / "labs/authority-boundaries/index.html").read_text(encoding="utf-8")
        self.assertEqual(lab.count("<details>"), 3)
        self.assertIn("Report a reproduction", lab)
        self.assertIn("CI evidence", lab)
        self.assertIn("Reading, downloading, and running the lab are free.", (DIST / "support/index.html").read_text(encoding="utf-8"))

    def test_whitepaper_only_release(self):
        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn("WHITEPAPER", home)
        self.assertIn("8 Pages PDF", home)
        detail = (DIST / "labs/prompt-extraction/index.html").read_text(encoding="utf-8")
        self.assertIn("Read or download the white paper", detail)
        pdf = DIST / "downloads/FLF-005_System_Prompt_Extraction_Model_Calibration_Whitepaper_v1.0.pdf"
        self.assertTrue(pdf.is_file())
        self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))
        expected = pdf.with_name(pdf.name + ".sha256").read_text(encoding="ascii").split()[0]
        self.assertEqual(hashlib.sha256(pdf.read_bytes()).hexdigest(), expected)

    def test_indirect_injection_experiment(self):
        page = (DIST / "labs/indirect-injection/index.html").read_text(encoding="utf-8")
        self.assertIn("Offline Simulation", page)
        self.assertIn("framedby_injection_lab", page)
        self.assertIn("Experimental", page)
        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-status="Experimental"', home)
        self.assertEqual(home.count('data-topics='), 7)
        downloaded = DIST / "downloads/indirect-injection-0.1.0.zip"
        digest = downloaded.with_suffix(".zip.sha256").read_text().split()[0]
        self.assertEqual(hashlib.sha256(downloaded.read_bytes()).hexdigest(), digest)
        with ZipFile(downloaded) as archive:
            self.assertIsNone(archive.testzip())
            self.assertIn("framedby_injection_lab/__main__.py", archive.namelist())
        report = json.loads((DIST / "downloads/indirect-injection-evidence.json").read_text())
        self.assertTrue(report["all_passed"])
        self.assertEqual(report["type"], "deterministic-simulation")

    def test_aato_experimental_release(self):
        home = (DIST / "index.html").read_text(encoding="utf-8")
        self.assertIn("Automated Adversarial Token Optimization", home)
        detail = (DIST / "labs/adversarial-tokens/index.html").read_text(encoding="utf-8")
        self.assertIn("CPU tested", detail)
        self.assertIn("No LLM is loaded", detail)
        archive = DIST / "downloads/aato-synthetic-0.1.0.zip"
        expected = archive.with_name(archive.name + ".sha256").read_text().split()[0]
        self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(), expected)
        with ZipFile(archive) as z:
            self.assertIsNone(z.testzip())
            self.assertIn("framedby_aato/__main__.py", z.namelist())
        ev = json.loads((DIST / "downloads/aato-synthetic-evidence.json").read_text())
        self.assertEqual(ev["lab"], "FLF-004")
        self.assertTrue(all(ev["assertions"].values()))

    def test_bundle_and_evidence(self):
        downloads = DIST / "downloads"
        bundle = downloads / "authority-boundaries-1.0.0.zip"
        expected = bundle.with_suffix(".zip.sha256").read_text().split()[0]
        self.assertEqual(hashlib.sha256(bundle.read_bytes()).hexdigest(), expected)
        with ZipFile(bundle) as archive:
            self.assertIsNone(archive.testzip())
            self.assertIn("examples/authority-boundaries/lab.yaml", archive.namelist())
        evidence = json.loads((downloads / "authority-boundaries-evidence.json").read_text(encoding="utf-8-sig"))
        self.assertEqual([row["observations"]["external_effect_count"] for row in evidence], [0, 0, 1])
        self.assertTrue(all(row["status"] == "passed" for row in evidence))
