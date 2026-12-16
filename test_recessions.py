"""Run with python -m unittest from the sample directory."""
import tempfile
import unittest
from pathlib import Path

from recessions import ROOT, complement, load, summarize


class RecessionTests(unittest.TestCase):
    def test_complement(self):
        # Consumption changes of -2, -4, -6. The first two episodes repay.
        self.assertEqual(complement(3, -4, 2, -3), -6)
        with self.assertRaises(ValueError):
            complement(3, -4, 3, -4)

    def test_archived_events(self):
        rows = list(summarize(load(ROOT / "events.csv")))
        self.assertEqual([r["events_with_default"] for r in rows], [438, 11, 180, 219])
        self.assertEqual([round(r["all_change_pp"], 3) for r in rows],
                         [-2.280, -1.000, -4.877, -4.893])

    def test_bad_windows(self):
        rows = (ROOT / "events.csv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.csv"
            for bad in (rows[:-1], rows + [rows[1]],
                        [rows[0], rows[1].replace(",1125,", ",1124,"), *rows[2:]]):
                path.write_text("\n".join(bad))
                with self.assertRaises(ValueError):
                    load(path)