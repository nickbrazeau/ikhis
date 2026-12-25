"""Regression tests on disposable copies. Run with python3 -I tools/test_pilot.py."""
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_pilot import check_quote, norm, numbers
from rebuild import ROOT, check_followup


class QuoteTests(unittest.TestCase):
    def check(self, quote, texts, pmid="1"):
        snapshots = {"PMID1": {"texts": [norm(t) for t in texts],
                               "nums": set(numbers(" ".join(texts)))}}
        return check_quote({"quote": quote, "source": {"pmid": pmid}}, snapshots, {})[0]

    def test_only_cited_snapshots(self):
        self.assertEqual(self.check("a test phrase", ["a test phrase"], "2"), "elsewhere")

    def test_do_not_strip_or_swap_signs_units_or_boundaries(self):
        for changed in ["P > .05", "P < .05", "p ≤ .05", "P ≤ .5", "P ≤.05"]:
            with self.subTest(changed=changed):
                self.assertNotEqual(self.check("Study " + changed, ["Study P ≤ .05"]), "exact")
        for changed in ["2.5 mg/L", "−2.5 g/L", "−25 mg/L", "−2.5 mgL"]:
            with self.subTest(changed=changed):
                self.assertNotEqual(self.check("Value " + changed, ["Value −2.5 mg/L"]), "exact")

    def test_fragment_boundaries(self):
        for quote, source in [("P = 0.01", "P = 0.012"), ("severe infection", "severe infections"),
                              ("0.015 units", "−0.015 units"), ("9 events", "19 events"),
                              ("treated people", "untreated people"), ("124 people", "1,124 people")]:
            with self.subTest(quote=quote):
                self.assertNotEqual(self.check(quote, [source]), "exact")
        self.assertEqual(self.check("P = 0.01", ["It was P = 0.01."]), "exact")

    def test_joined_passages_must_come_from_one_file(self):
        self.assertNotEqual(self.check("one [...] two", ["one", "two"]), "exact")
        self.assertEqual(self.check("one [...] two", ["one more two"]), "exact")

    def test_text_export_normalization(self):
        self.assertEqual(self.check("CD14+ cells", ["CD14^+  cells"]), "exact")
        self.assertEqual(self.check("time-limited", ["time-\nlimited"]), "exact")


class TableTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "pilot"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".cache", "__pycache__"))

    def reject(self, message, *cmd):
        result = subprocess.run(cmd, cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stdout + result.stderr)

    def edit_row(self, filename, field, value, key=None):
        path = self.root / "data" / filename
        with path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        row = rows[0] if key is None else next(r for r in rows if r["term_id"] == key)
        row[field] = value
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    def test_missing_cache_preserves_saved_results(self):
        path = self.root / "data/observations.csv"
        original = path.read_bytes()
        self.reject("no local source snapshots", sys.executable, "-I", "tools/validate_pilot.py", ".", "--write")
        self.assertEqual(path.read_bytes(), original)

    def test_duplicate_observation(self):
        path = self.root / "data/P01.observations.json"
        values = json.loads(path.read_text())
        path.write_text(json.dumps(values + values[:1]))
        self.reject("duplicate id", sys.executable, "-I", "tools/validate_pilot.py", ".", "--offline")

    def test_stale_csv(self):
        self.edit_row("observations.csv", "result", "wrong result")
        self.reject("differs from observation JSON", sys.executable, "-I", "tools/validate_pilot.py", ".", "--offline")

    def test_wrong_arm(self):
        self.edit_row("supplement/P06.observations.csv", "arm", "PATHOGEN")
        with self.assertRaisesRegex(ValueError, "invalid arm"):
            check_followup(self.root, False)

    def test_update_cannot_target_missing_record(self):
        self.edit_row("source_updates.csv", "obs_id", "P09-H42")
        with self.assertRaisesRegex(ValueError, "Unknown observation"):
            check_followup(self.root, False)

    def test_function_family(self):
        self.edit_row("terms.csv", "parent", "fn.maintain-neutrophil-supply")
        self.reject("function term without a family", "Rscript", "--vanilla", "tools/build_index.R", ".")

    def test_dictionary_cycle(self):
        self.edit_row("terms.csv", "parent", "is.healthy", key="is.healthy")
        self.reject("Term hierarchy cycle", "Rscript", "--vanilla", "tools/build_index.R", ".")

    def test_unchecked_dictionary_wording(self):
        self.edit_row("terms.csv", "source_wording", "An unverified revision")
        self.reject("dictionary source wording differs", sys.executable, "-I", "tools/validate_pilot.py", ".", "--offline")

    def test_missing_link_reference(self):
        self.edit_row("link_questions.csv", "Link", "97")
        self.reject("Invalid link review question", "Rscript", "--vanilla", "tools/pilot_summary.R", ".")

    def test_stale_saved_checks(self):
        self.edit_row("observations.csv", "quote_found_in", "")
        self.reject("saved source checks", sys.executable, "-I", "tools/validate_pilot.py", ".", "--offline")

    def test_unknown_tag(self):
        self.edit_row("observation_tags.csv", "term_ids", "ev.no-such-term")
        self.reject("unknown term id", "Rscript", "--vanilla", "tools/build_index.R", ".")


if __name__ == "__main__":
    unittest.main()
