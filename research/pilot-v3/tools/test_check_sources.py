"""Offline checks for the source inventory, using invented records."""
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_sources


class SourceInventory(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.lines = []
        for record, files in (("PMID12", ("source.xml", "abstract.txt")), ("PMC45", ("source.xml", "fulltext.txt")),
                              ("NCT07", ("record.json", "record.txt"))):
            for leaf in files:
                name = f".cache/{record}/{leaf}"
                raw = name.encode()
                self.put(name, name)
                self.lines.append(f"{hashlib.sha256(raw).hexdigest()}  {name}")
        self.put("inputs/snapshots.sha256", "\n".join(self.lines))

    def put(self, name, content):
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")

    def test_prior_ids_include_screened_only_and_supplement(self):
        self.put("pilot/data/observations.csv", "id,pmid\na,12\nb,\nc,12\n")
        self.put("pilot/data/supplement/P06.observations.csv", "pmid\n34\n")
        self.put("pilot-v2/inputs/supplement.tsv", "id\tpmid\na\t56\n")
        self.put("pilot-v2/inputs/search.json", '[{"screened_ids":["56","78"]}]')
        self.assertEqual(check_sources.earlier_pmids(self.root), {"12", "34", "56", "78"})

    def test_local_files_are_optional_and_checked_byte_for_byte(self):
        self.assertEqual(check_sources.snapshots(self.root, {"12"}, True), {"PMID": 1, "PMC": 1, "NCT": 1})
        self.put(".cache/PMID12/source.xml", "changed")
        check_sources.snapshots(self.root, {"12"}, False)
        with self.assertRaisesRegex(ValueError, "Changed snapshot"):
            check_sources.snapshots(self.root, {"12"}, True)

    def test_missing_id_incomplete_pair_duplicate_and_invalid_path(self):
        with self.assertRaisesRegex(ValueError, "Missing PubMed snapshots"):
            check_sources.snapshots(self.root, {"12", "45"}, False)
        for lines in (self.lines[:-1], self.lines * 2,
                      [self.lines[0].replace("source.xml", "../source.xml")], [self.lines[0].replace("source.xml", "x")]):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                self.put("inputs/snapshots.sha256", "\n".join(lines))
                check_sources.snapshots(self.root, {"12"}, False)


if __name__ == "__main__":
    unittest.main()
