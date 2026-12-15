"""Curriculum contracts use only repository-owned files and synthetic inputs."""

import ast
import json
import re
import unittest
from pathlib import Path

from labs.deadlines import TRACES, summarize


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = set("CS101 CS102 CS201 CS202 CS301 CS302 DS101 DS201 AI101 AI201 AI202 AI301 AI302 AI401".split())


class CurriculumTests(unittest.TestCase):
    def test_outlines_and_prerequisites(self):
        contents = (ROOT / "courses/README.md").read_text("utf-8")
        outlines = sorted((ROOT / "courses").glob("*/README.md"))
        self.assertEqual(len(outlines), len(EXPECTED))
        seen = set()
        for outline in outlines:
            code = outline.parent.name.split("-")[0]
            seen.add(code)
            self.assertIn(f"]({outline.parent.name}/README.md)", contents)
            text = outline.read_text("utf-8")
            self.assertTrue(text.startswith("# " + code + " "))
            for heading in ("Recommended entry:", "Learning objective.", "Proposed practical.", "Evidence to submit."):
                self.assertIn(heading, text)
        self.assertEqual(seen, EXPECTED)

    def test_links_and_anchors(self):
        pages = [ROOT / name for name in ("README.md", "AGENTS.md", "RESEARCH_ARCHIVE.md", "P-TRUST.md")]
        for section in ("curriculum", "courses", "resources", "labs", "assignments", "projects"):
            pages.extend((ROOT / section).rglob("*.md"))
        for page in pages:
            text = page.read_text("utf-8")
            for link in re.findall(r'\]\(([^)\s]+)\)|(?:href|src)="([^"]+)"', text):
                url = link[0] or link[1]
                if url.startswith(("https://", "http://")):
                    continue
                with self.subTest(page=page, url=url):
                    path, _, anchor = url.partition("#")
                    target = (page.parent / path).resolve() if path else page
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists())
                    if anchor:
                        headings = re.findall(r"^#+ (.*)$", target.read_text("utf-8"), re.M)
                        ids = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                        self.assertIn(anchor, ids)

    def test_mission_and_archive(self):
        landing = (ROOT / "README.md").read_text("utf-8")
        self.assertIn("https://github.com/pengpengyi92/P-ML", landing)
        self.assertIn("assets/p-csdsai-super-workspace.webp", landing)
        self.assertIn("AI research agenda", (ROOT / "RESEARCH_ARCHIVE.md").read_text("utf-8"))
        self.assertIn("npm run check", (ROOT / "P-TRUST.md").read_text("utf-8"))

    def test_pilot_nearest_rank_and_denominators(self):
        a, b = [summarize(TRACES[name], 100) for name in ("A", "B")]
        self.assertEqual((a["median_ms"], a["p95_ms"], a["deadline_rate"]), (77.5, 130, 0.9))
        self.assertEqual((b["median_ms"], b["p95_ms"], b["deadline_rate"]), (55, 70, 0.7))
        self.assertEqual([summarize(TRACES[k], 60)["met"] for k in ("A", "B")], [2, 5])
        self.assertEqual(summarize(list(range(20, 0, -1)), 1)["p95_ms"], 19)
        self.assertEqual(summarize([100, 101, None], 100)["met"], 1)

    def test_missing_and_invalid(self):
        missing = summarize([None, None], 10)
        self.assertIsNone(missing["median_ms"])
        self.assertIsNone(missing["p95_ms"])
        self.assertEqual((missing["timeouts"], missing["deadline_rate"]), (2, 0))
        for attempts, limit in (([], 5), ([1], -1), ([-1], 0), ([True], 3), (["1"], 1), ([3], 0.5)):
            with self.assertRaises(ValueError):
                summarize(attempts, limit)

    def test_notebook_is_clean_and_reuses_lab(self):
        book = json.loads((ROOT / "notebooks/DS101-deadlines.ipynb").read_text("utf-8"))
        self.assertEqual(book["nbformat"], 4)
        code = [cell for cell in book["cells"] if cell["cell_type"] == "code"]
        self.assertTrue(code)
        self.assertIn("from deadlines import TRACES, summarize", "".join(code[0]["source"]))
        for cell in code:
            self.assertEqual(cell["outputs"], [])
            self.assertIsNone(cell["execution_count"])
            ast.parse("".join(cell["source"]))
