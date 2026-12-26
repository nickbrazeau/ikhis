"""Regression tests on disposable copies. Run with python3 -I tools/test_pilot.py."""
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_source
from validate_pilot import check_quote, norm, numbers
from rebuild import ROOT, check_followup


class PubMedRecordTests(unittest.TestCase):
    def render(self, record):
        raw = f"<PubmedArticleSet>{record}</PubmedArticleSet>".encode()
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(fetch_source, "http_get", return_value=(200, raw)), \
                mock.patch.object(fetch_source, "pmid_to_pmcid", return_value=""), \
                mock.patch.object(fetch_source.time, "sleep"):
            dest = Path(folder)
            result = fetch_source.fetch_pubmed("12345", dest)
            if not result["ok"]:
                self.assertFalse((dest / "source.xml").exists())
                return result, ""
            self.assertEqual((dest / "source.xml").read_bytes(), raw)
            return result, (dest / "abstract.txt").read_text(encoding="utf-8")

    def test_report_indexed_as_book(self):
        result, text = self.render("""
          <PubmedBookArticle><BookDocument><PMID>12345</PMID>
            <ArticleIdList><ArticleId IdType="doi">10.0/example</ArticleId></ArticleIdList>
            <Book><BookTitle>Travel <i>survey</i></BookTitle><PubDate><Year>2020</Year></PubDate>
              <CollectionTitle>Reports</CollectionTitle>
              <AuthorList><Author><LastName>Lee</LastName><Initials>A</Initials></Author></AuthorList>
            </Book><PublicationType>Book</PublicationType>
            <Abstract><AbstractText Label="METHODS">Survey.</AbstractText>
              <AbstractText Label="RESULTS">Short <i>trips</i>.</AbstractText></Abstract>
          </BookDocument><PubmedBookData><ArticleIdList><ArticleId IdType="pubmed">12345</ArticleId>
          </ArticleIdList></PubmedBookData></PubmedBookArticle>""")
        self.assertEqual((result["title"], result["journal"], result["year"]), ("Travel survey", "Reports", "2020"))
        self.assertEqual(result["doi"], "10.0/example")
        self.assertFalse(result["has_body"])
        for phrase in ("Authors: Lee A", "Publication types: Book", "pubmed=12345", "METHODS: Survey.", "RESULTS: Short trips."):
            self.assertIn(phrase, text)

    def test_chapter_keeps_its_own_title_and_byline(self):
        result, text = self.render("""
          <PubmedBookArticle><BookDocument><PMID>12345</PMID><Book><BookTitle>Travel</BookTitle>
            <AuthorList><Author><LastName>Editor</LastName></Author></AuthorList></Book>
            <ArticleTitle>Roads</ArticleTitle><AuthorList><Author><LastName>Writer</LastName></Author></AuthorList>
          </BookDocument></PubmedBookArticle>""")
        self.assertEqual(result["title"], "Roads")
        self.assertIn("Authors: Writer", text)
        self.assertNotIn("Editor", text)
        self.assertIn("[no abstract in PubMed]", text)

    def test_journal_identifiers_exclude_references(self):
        result, text = self.render("""
          <PubmedArticle><MedlineCitation><PMID>12345</PMID><Article>
            <ArticleTitle>Delays</ArticleTitle><Abstract><AbstractText>Rail.</AbstractText></Abstract>
            <PublicationTypeList><PublicationType>Journal Article</PublicationType></PublicationTypeList>
          </Article></MedlineCitation><PubmedData>
            <ArticleIdList><ArticleId IdType="pmc">PMC123</ArticleId></ArticleIdList>
            <ReferenceList><Reference><ArticleIdList><ArticleId IdType="pmc">PMC999</ArticleId>
            </ArticleIdList></Reference></ReferenceList>
          </PubmedData></PubmedArticle>""")
        self.assertEqual((result["title"], result["pmcid"]), ("Delays", "PMC123"))
        self.assertIn("Publication types: Journal Article", text)
        self.assertIn("Rail.", text)
        self.assertNotIn("PMC999", text)

    def test_missing_or_mismatched_record_is_not_cached(self):
        for record in ("", "<PubmedBookArticle><BookDocument><PMID>54321</PMID></BookDocument></PubmedBookArticle>",
                       "<PubmedArticle><MedlineCitation><PMID>54321</PMID></MedlineCitation></PubmedArticle>"):
            result, _ = self.render(record)
            self.assertFalse(result["ok"])


class PMCRecordTests(unittest.TestCase):
    error = b"<eFetchResult><ERROR>Status: Timeout</ERROR></eFetchResult>"
    front = b"<pmc-articleset><article><front><article-title>Travel</article-title></front></article></pmc-articleset>"
    body = b"<article><front><article-title>Road</article-title></front><body><p>Survey.</p></body></article>"

    def fetch(self, replies):
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(fetch_source, "http_get", side_effect=replies), \
                mock.patch.object(fetch_source.time, "sleep"):
            dest = Path(folder)
            rec = fetch_source.fetch_pmc("PMC123", dest)
            files = {f.name: f.read_bytes() for f in dest.iterdir()}
            return rec, files

    def test_http_error_and_error_xml_are_not_papers(self):
        for status in (200, 400, 502):
            record, files = self.fetch([(status, self.error), (404, b"")])
            self.assertFalse(record["ok"])
            self.assertEqual(files, {})

    def test_genuine_front_matter_is_preserved(self):
        record, files = self.fetch([(200, self.front), (404, b"")])
        self.assertTrue(record["ok"])
        self.assertFalse(record["has_body"])
        self.assertEqual(files["source.xml"], self.front)
        self.assertIn(b"Travel", files["fulltext.txt"])

    def test_only_valid_content_is_snapshot(self):
        record, files = self.fetch([(200, self.error), (200, self.body)])
        self.assertTrue(record["has_body"])
        self.assertNotIn("note", record)
        self.assertEqual(files["source.xml"], self.body)
        self.assertIn(b"Survey.", files["fulltext.txt"])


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
