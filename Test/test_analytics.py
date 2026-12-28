"""Run from the repository root with python -m unittest discover -s Test -v."""
import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import tempfile
import unittest

from scripts.analytics import ROOT, SOURCES, Row, clean, metrics, outputs, read_csv


class StoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = read_csv(SOURCES / "campus_store_raw.csv")
        cls.dirty = read_csv(SOURCES / "campus_store_dirty.csv", allow_blank_orders=True)
        cls.rows, cls.audit = clean(cls.raw, cls.dirty)

    def test_original_csv_bytes(self):
        hashes = {
            "raw": "2c46bb59a80443f71ac8d33a88cf0edd246281ca443c116ede2e4a2e8bf6df55",
            "dirty": "96f9f4f00330105f683b719dafc555ffe2e91cc18f13407a83a62f36a69867ad",
        }
        for file, expected in hashes.items():
            self.assertEqual(sha256((SOURCES / f"campus_store_{file}.csv").read_bytes()).hexdigest(), expected)

    def test_minimum_example(self):
        row = next(r for r in self.rows if r.key == (1, "Books"))
        self.assertEqual(metrics([row]), (200, 40, 8000, 2, .20, 200, .05))

    def test_restore_and_deduplicate(self):
        self.assertEqual(len(self.dirty), 13)
        self.assertIsNone(self.dirty[4].orders)
        self.assertEqual(self.dirty[-1], self.dirty[0])
        self.assertEqual(len(self.audit), 2)
        self.assertEqual(self.rows[4].orders, 96)
        self.assertEqual(len(set(r.key for r in self.rows)), 12)
        self.assertEqual(self.rows, self.raw)
        self.assertEqual(read_csv(ROOT / "data/campus_store_clean.csv"), self.raw)

    def test_repair_uses_key_independent_of_order(self):
        rows, _ = clean(self.raw[::-1], self.dirty[4:] + self.dirty[:4])
        self.assertEqual(rows, self.raw[::-1])

    def test_store_totals_and_weighting(self):
        totals = metrics(self.rows)
        self.assertEqual(totals, (3060, 624, 80550, 43, 624/3060, 80550/624, 43/624))
        mean = sum(r.orders/r.visits for r in self.rows) / len(self.rows)
        self.assertNotAlmostEqual(mean, totals[4])

    def test_categories(self):
        for category, expected in {
            "Books": (950, 147, 29400, 13),
            "Stationery": (1330, 399, 19950, 14),
            "Accessories": (780, 78, 31200, 16),
        }.items():
            with self.subTest(category=category):
                self.assertEqual(metrics([r for r in self.rows if r.category == category])[:4], expected)

    def test_weeks(self):
        for week, expected in enumerate([(650, 145, 18500, 7), (720, 158, 20800, 9),
                                         (810, 161, 20650, 12), (880, 160, 20600, 15)], 1):
            with self.subTest(week=week):
                self.assertEqual(metrics([r for r in self.rows if r.week == week])[:4], expected)

    def test_endpoint_rates(self):
        def series(cat, index):
            return [metrics([r])[index] for r in self.rows if r.category == cat]
        self.assertEqual(series("Books", 4), [.20, .20, .14, .10])
        self.assertEqual(series("Accessories", 6), [2/15, 3/18, 5/21, 6/24])

    def test_unknown_and_zero_are_distinct(self):
        with self.assertRaisesRegex(ValueError, "unknown orders"):
            metrics(self.dirty)
        self.assertEqual(metrics([Row(1, "Books", 20, 0, 0, 0)])[4:], (0, None, None))
        self.assertEqual(metrics([])[4:], (None, None, None))

    def test_disallow_conflicting_duplicates(self):
        with self.assertRaisesRegex(ValueError, "Conflicting duplicate"):
            clean(self.raw, self.dirty[:-1] + [replace(self.dirty[-1], revenue=0)])

    def test_reject_missing_keys_or_source_mismatch(self):
        with self.assertRaisesRegex(ValueError, "Missing week/category"):
            clean(self.raw, self.dirty[:4] + self.dirty[5:])
        with self.assertRaisesRegex(ValueError, "12 expected keys"):
            clean(self.raw + [self.raw[0]], self.dirty)
        with self.assertRaisesRegex(ValueError, "Canonical mismatch"):
            clean(self.raw, self.dirty[:4] + [replace(self.dirty[4], orders=0)] + self.dirty[5:])

    def test_source_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.csv"
            for bad in ("1,Books,1,3,600,1", "1,Books,10,,600,1", "1,Books,10,1,-600,0",
                        "5,Books,10,1,600,0", "1,Other,10,1,600,0", "1,Books,10,1,600"):
                with self.subTest(row=bad), self.assertRaises(ValueError):
                    path.write_text("week,category,visits,orders,revenue,returns\n"+bad, encoding="utf-8")
                    read_csv(path)

    def test_embedded_dashboard_records(self):
        html = (ROOT / "Build/dashboard.html").read_text(encoding="utf-8")
        data = html.split('<script id="rows" type="application/json">')[1].split("</script>")[0]
        self.assertEqual([Row(**item) for item in json.loads(data)], self.raw)

    def test_saved_results_are_current(self):
        for name, contents in outputs().items():
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), contents, name)


if __name__ == "__main__":
    unittest.main()
