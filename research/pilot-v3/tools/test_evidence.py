"""Offline checks for the optional source index using the pilot's invented examples."""
import sys
from pathlib import Path
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import evidence
from test_pilot import PackTest, record


class EvidenceIndex(PackTest):
    def build(self):
        report = self.pack.everything()
        path = self.pack.root / "results/RESULTS.md"
        path.parent.mkdir()
        path.write_text(report, encoding="utf-8")
        with mock.patch.object(evidence, "ROOT", self.pack.root):
            return evidence.render()

    def test_selected_related_other_and_excluded(self):
        self.pack.screening.append(record("41", "X01a", "Oak", "random", people="30"))
        self.pack.contrary.append(self.pack.unread("41"))
        html = self.build()
        self.assertEqual(html.count('<article '), len(self.pack.screening))
        self.assertEqual(html.count('data-role="Selected"'), len(self.pack.results))
        for role in ("Related", "Excluded", "Other eligible"):
            self.assertEqual(html.count(f'data-role="{role}"'), 1)
        for row in self.pack.screening:
            self.assertIn('https://pubmed.ncbi.nlm.nih.gov/' + row["pmid"] + '/', html)
        self.assertEqual(html.count('class="pair"'), len(self.pack.pairs))
        self.assertIn("Replication only (for)", html)
        self.assertIn("No eligible study remained", html)
        self.assertIn('href="#X01a"', html)
        self.assertNotIn("{{", html)

    def test_user_text_is_escaped(self):
        self.pack.results[0]["locator"] = '<script>alert("source")</script> & table'
        self.pack.screening[0]["family"] = 'Oak & <Elm>'
        html = self.build()
        self.assertIn("Oak &amp; &lt;Elm&gt;", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertEqual(html.count("<script>"), 1)
        with self.assertRaisesRegex(ValueError, "PubMed ID"):
            evidence.pubmed("11/invalid")

    def test_stale_report_or_changed_input_stops_the_index(self):
        self.build()
        with mock.patch.object(evidence, "ROOT", self.pack.root):
            (self.pack.root / "results/RESULTS.md").write_text("Stale")
            with self.assertRaisesRegex(ValueError, "verify RESULTS"):
                evidence.render()
            (self.pack.root / "inputs/reader-b/links.tsv").write_text("Changed")
            with self.assertRaisesRegex(ValueError, "Changed after being locked"):
                evidence.render()


if __name__ == "__main__":
    unittest.main()
