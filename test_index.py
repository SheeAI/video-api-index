import json
import tempfile
import unittest
from pathlib import Path

from build import build


class TestIndex(unittest.TestCase):
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            build(out)
            rows = json.loads((out / "prices.json").read_text())
            self.assertNotIn("/*DATA*/", (out / "index.html").read_text())
            self.assertEqual(
                len((out / "prices.csv").read_text().splitlines()), len(rows) + 1
            )
            swift = next(
                r
                for r in rows
                if r["tier"] == "Base Swift" and r["date"] == "2026-12-15"
            )
            self.assertEqual(swift["micros"] * 10 * 100, 1950000)
