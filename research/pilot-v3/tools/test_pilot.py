"""Offline tests. Every study below is invented, and none is about health."""
import contextlib
from decimal import Decimal
import importlib.util
import io
import json
import math
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pilot, search = load("pilot"), load("search")
QUESTIONS = ("X01", "X02", "X03")
CLAIMS = "id function target prediction rival alignment leading_bias bridge".split()
RANGES = "id scale range other_range predicted must_say".split()
RECALLED, LOCKED, SEARCHED = "2026-01-01T08:00:00Z", "2026-01-01T00:00:00+00:00", "2026-01-02T09:00:00Z"
EVENT = dict(scale="risk ratio", bounds=(Decimal("0.90"), Decimal("1.11")), predicted="below 1")
LEVEL = dict(scale="ratio of geometric means", bounds=(Decimal("0.67"), Decimal("1.50")), predicted="above 1")
MARKER = dict(scale="direction only", bounds=None, predicted="below 1")
PMIDS = dict(X01a="11", X01b="12", X01c="13", X02a="21", X02b="22", X03a="31", X03b="32")


def result(slot="X01a", approach="nonrandom", measure="RR", numbers="0.80 0.70 0.91", **extra):
    est, low, high = numbers.split()
    return dict(slot=slot, pmid=PMIDS[slot], access="full", known="no", compared="Reminded with not reminded, one month", fits="yes", approach=approach,
                error="Keen members sign up", pull="away", measure=measure, flip="no", estimate=est, low=low, high=high, p_under_05="na",
                corrected_low="na", corrected_high="na", control_risk="na", locator="Table 2") | extra


def misfit(slot, approach="nonrandom"):
    return result(slot, approach) | dict.fromkeys(pilot.NUMBERS, "na") | dict(fits="no")


def link(slot, design="unpaired", order="na", risk="na", analysis="none"):
    return dict(slot=slot, measurement="Reminder read", event="Missed visit", design=design, order=order, risk=risk,
                analysis=analysis, locator="Table 3", reason="No joint analysis is reported")


def pair(left="X01a", right="X01b", data="independent", bias="distinct"):
    return dict(left=left, right=right, data=data, bias=bias, reason="Invented")


def record(pmid, slots, family, approach, people="500", found_by=None):
    return dict(question=(found_by or slots)[:3], pmid=pmid, found_by=found_by or slots, slots=slots, family=family, approach=approach,
                people=people, reason="Invented")


def label(left, right, setting=EVENT, **judgments):
    return pilot.judge(pair(**judgments), left, right, setting)["label"]


def write(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join("\t".join(str(r[f]) for f in fields) for r in [dict(zip(fields, fields)), *rows]) + "\n", encoding="utf-8")


class Pack:
    """An invented three-question pilot in a temporary folder. X03 can only show whether a result repeats."""
    def __init__(self, root):
        self.root = Path(root)
        self.results = [result("X01a", "random", control_risk="0.20"), result("X01b", "nonrandom", "HR", "0.78 0.70 0.87"),
                        result("X01c", "before-after", "OR", "0.72 0.55 0.94"),
                        result("X02a", "random", "GMR", "1.02 0.85 1.22"), result("X02b", "nonrandom", "GMR", "1.05 0.80 1.38"),
                        result("X03a", "marker", "HR", "0.60 0.40 0.90"), result("X03b", "marker", "OR", "0.50 0.30 0.83")]
        self.links = [link(r["slot"]) for r in self.results[:-2]] + [link(s, "linked", "before", "complete", "association") for s in ("X03a", "X03b")]
        self.pairs = [pair("X01a", "X01b"), pair("X01a", "X01c"), pair("X01b", "X01c", bias="shared"), pair("X02a", "X02b"), pair("X03a", "X03b")]
        self.screening = [record("11", "X01a", "Oak", "random", found_by="X01a X01b"), record("12", "X01b", "Elm", "nonrandom"),
                          record("13", "X01c", "Ash", "before-after"), record("14", "X01a", "Bay", "random", "90"),
                          record("15", "na", "na", "na", "na", found_by="X01c"),
                          record("21", "X02a", "Fir", "random"), record("22", "X02b", "Yew", "nonrandom"),
                          record("31", "X03a", "Box", "marker"), record("32", "X03b", "Gum", "marker")]
        self.changes, self.contrary = [], [self.unread("14")]
        self.ranges = [dict(id="X01", scale="risk ratio", range="0.90 to 1.11", other_range="0.80 to 1.25", predicted="below 1", must_say="Invented."),
                       dict(id="X02", scale="ratio of geometric means", range="0.67 to 1.50", other_range="na", predicted="above 1", must_say="Invented."),
                       dict(id="X03", scale="direction only", range="na", other_range="na", predicted="below 1", must_say="Invented.")]
        folder = self.root / "protocol"
        write(folder / "claims.tsv", [dict.fromkeys(CLAIMS, "Invented") | {"id": q} for q in QUESTIONS], CLAIMS)
        write(folder / "search-amended.tsv", [dict(slot=q + s, aim="Invented", query="one" if s == "a" else "two") for q in QUESTIONS for s in "abc"],
              ["slot", "aim", "query"])
        self.save_ranges()
        self.locks = []
        self.lock(LOCKED)

    @staticmethod
    def unread(pmid, numbers="na na", question="X01", **extra):
        low, high = numbers.split()
        return dict(question=question, pmid=pmid, measure="na" if low == "na" else "RR", flip="na" if low == "na" else "no", low=low, high=high,
                    reason="Invented") | extra

    def save_ranges(self):
        write(self.root / "protocol/ranges.tsv", self.ranges, RANGES)

    def lock(self, utc, reason="First lock"):
        self.locks.append(dict(utc=utc, reason=reason, sha256=pilot.hashes(self.root)))
        (self.root / "protocol/lock.json").write_text(json.dumps(self.locks), encoding="utf-8")

    def save(self, name, rows, kind=None):
        write(self.root / "inputs" / f"{name}.tsv", rows, pilot.FIELDS[kind or name.split("/")[-1]].split())

    def recall(self, **change):
        self.save("recall", [dict(who=w, utc=RECALLED, question=q, recalled="no") | change for w in pilot.PEOPLE for q in QUESTIONS])

    def search(self):
        self.save("to-screen", self.screening)
        self.save("searches", [dict(slot=q + s, query="one" if s == "a" else "two", run_utc=SEARCHED, hits=sum(q + s in r["found_by"].split() for r in self.screening), read_as="na", warnings="na")
                               for q in QUESTIONS for s in "abc"])
        pilot.freeze(pilot.protocol(self.root), "search")

    def screen(self):
        self.recall()
        self.search()
        self.save("screening", self.screening)

    def reader(self, who, **tables):
        for kind in ("results", "links", "pairs"):
            self.save(f"{who}/{kind}", tables.get(kind, getattr(self, kind)))

    def freeze(self):
        p = pilot.protocol(self.root)
        pilot.freeze(p, pilot.progress(p)[1])

    def arbitrate(self):
        self.reader("final")
        self.save("final/changes", self.changes)

    def conclude(self):
        self.save("conclusions", [dict(question=q, statement=f"Finding {q}.", rival=f"Rival {q}.", would_change=f"Change {q}.") for q in QUESTIONS])

    def everything(self):
        self.screen()
        self.freeze()
        for who in pilot.READERS:
            self.reader(who)
        self.freeze()
        self.arbitrate()
        self.freeze()
        return self.finish()

    def finish(self):
        self.save("contrary", self.contrary)
        self.freeze()
        self.conclude()
        return self.run()[2]

    def run(self):
        return pilot.progress(pilot.protocol(self.root))


class PackTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.pack = Pack(folder.name)

    def fails(self, message, action=None):
        with self.assertRaisesRegex(ValueError, message):
            (action or self.pack.everything)()

    def command(self, *words):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["pilot.py", "--root", str(self.pack.root), *map(str, words)]), contextlib.redirect_stdout(out):
            pilot.main()
        return out.getvalue()

    def step(self, number, text=""):
        found = self.pack.run()[0]
        self.assertTrue(found.startswith(f"{number}."), found)
        self.assertIn(text, found)


class Steps(PackTest):
    def test_each_step_leads_to_the_next(self):
        self.step(1)
        self.pack.recall()
        self.step(2)
        self.pack.search()
        self.step(3, "fills in")
        self.pack.screen()
        self.step(3, "--freeze")
        self.pack.freeze()
        self.step(4, "reader-a: still missing reader-a/results.tsv, reader-a/links.tsv, reader-a/pairs.tsv")
        self.pack.reader("reader-a")
        self.step(4, "reader-a: all three tables pass\n  reader-b: still missing")
        self.pack.reader("reader-b", links=self.pack.links[1:])
        self.step(4, "\n  reader-b/links.tsv needs one row for each study in to-read.tsv. It is missing X01a")
        self.pack.reader("reader-b")
        self.step(4, "--freeze to lock their tables:\n  reader-a: all three tables pass\n  reader-b: all three tables pass")
        self.pack.freeze()
        self.pack.reader("final")
        self.step(5, "Still missing: final/changes.tsv")
        self.pack.arbitrate()
        self.step(5, "--freeze")
        self.pack.freeze()
        self.step(6, "abstracts of the 1 other reports that fit")
        self.pack.save("contrary", self.pack.contrary)
        self.step(6, "--freeze to lock it before the answers are shown")
        self.pack.freeze()
        self.step(7, "to go with these answers and pairs:\n  X01: Convergent for\n    X01a and X01b: Convergent for. X01a 0.80 (0.70 to 0.91); X01b 0.78 (0.70 to 0.87); ")
        self.step(7, "\n    X01b and X01c: Shared bias. X01b 0.78 (0.70 to 0.87); X01c ")
        self.step(7, "\n  X02: Convergent on a negligible effect\n    X02a and X02b: Convergent on a negligible effect. X02a 1.02 (0.85 to 1.22); ")
        self.step(7, "; both studies rule out more than 20% lower or 38% higher\n  X03: Replication only (for)\n    X03a and X03b: Replication only (for). X03a ")
        self.pack.conclude()
        self.step(7, "--write")

    def test_the_command_line_runs_the_same_steps(self):
        command = self.command
        (self.pack.root / "protocol/lock.json").unlink()
        self.assertIn("Next step: 1.", command("--lock", "First lock"))
        self.fails("already locked", lambda: command("--lock", "Again"))
        self.fails("Nothing is ready to lock", lambda: command("--freeze"))
        self.fails("report is not ready", lambda: command("--write"))
        for step, table in ((self.pack.screen, "to-read"), (lambda: [self.pack.reader(who) for who in pilot.READERS], "reader-b/pairs"),
                            (self.pack.arbitrate, "final/changes"), (lambda: self.pack.save("contrary", self.pack.contrary), "contrary")):
            step()
            # The invented times are in the past, so put the new lock before them.
            locks = json.loads((self.pack.root / "protocol/lock.json").read_text())
            (self.pack.root / "protocol/lock.json").write_text(json.dumps([locks[0] | dict(utc=LOCKED)]))
            self.assertRegex(command("--freeze"), f"^Locked .*inputs/{table}.tsv\n")
        self.pack.conclude()
        self.assertIn("The report matches the tables", command("--write"))
        self.assertIn("The report matches the tables", command())
        path = self.pack.root / "inputs/conclusions.tsv"
        path.write_text(path.read_text().replace("Finding", "Edited", 1))
        self.fails("does not match the tables", command)
        path.unlink()
        self.assertIn("Next step: 7.", command())

    def test_a_table_cannot_change_once_it_is_locked(self):
        report = self.pack.everything()
        for name in ("recall", "searches", "to-screen", "screening", "to-read", "reader-a/links", "reader-b/pairs", "final/results", "final/changes", "contrary"):
            with self.subTest(name):
                path = self.pack.root / f"inputs/{name}.tsv"
                before = path.read_text()
                path.write_text(before + "\n")
                self.fails(f"Changed after being locked: {name}", self.pack.run)
                path.write_text(before, newline="\r\n")
                self.assertEqual(self.pack.run()[2], report)
                path.unlink()
                self.fails(f"Changed after being locked: {name}", self.pack.run)
                path.write_text(before)

    def test_a_locked_table_can_be_corrected_after_an_amendment(self):
        self.pack.everything()
        self.pack.screening[3]["people"] = "900"
        self.pack.save("screening", self.pack.screening)
        self.fails("Changed after being locked: screening.* such as protocol/AMENDMENT-2.md, run --lock and then --freeze", self.pack.run)
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.pack.lock("2099-01-01T00:00:00+00:00", "Corrected the size of 14")
        self.step(3, "--freeze")
        self.pack.freeze()
        # The largest study is now another one, so the old readings no longer pass.
        self.step(4, "reader-a/results.tsv X01a: the reading list says PMID 14, not 11. Unless that is only a typing error, redo this study's rows in every table")
        frozen = pilot.history(self.pack.root)
        self.assertEqual([len(frozen[stage]) for stage in pilot.STAGES], [1, 2, 1, 1, 1])

    def test_a_new_lock_reopens_only_the_steps_locked_before_it(self):
        self.pack.everything()
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.pack.lock("2099-01-01T00:00:00+00:00", "Corrected a reason")
        path = self.pack.root / "inputs/final/changes.tsv"
        path.write_text(path.read_text() + "\n")
        self.step(5, "--freeze")
        self.pack.freeze()
        # The invented lock is in the future, so put the correction after it.
        record = pilot.history(self.pack.root)
        record["arbitration"][-1]["utc"] = "2099-01-02T00:00:00+00:00"
        (self.pack.root / "inputs/frozen.json").write_text(json.dumps(record))
        self.assertTrue(self.pack.run()[2])
        path.write_text(path.read_text() + "\n")
        self.fails("Changed after being locked: final/changes", self.pack.run)

    def test_a_correction_shows_in_the_report(self):
        self.pack.everything()
        self.pack.changes = [dict(item="X02a", weight="material", reason="The first version had the wrong time window")]
        self.pack.arbitrate()
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.pack.lock("2099-01-01T00:00:00+00:00", "Corrected X02a.")
        self.step(5, "--freeze")
        self.pack.freeze()
        text = self.pack.run()[2]
        self.assertIn("- The rules were locked again on 01 January 2099, 00:00 UTC: Corrected X02a. Files changed: protocol/AMENDMENT-2.md", text)
        self.assertRegex(text, r"- The arbitration tables were locked again on .* UTC\. Files changed: final/changes\n")
        self.assertIn("| X02a | material | The first version had the wrong time window |", text)

    def test_conclusions_never_outlive_the_answers_they_were_written_for(self):
        self.pack.everything()
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.fails("Move conclusions.tsv out of inputs/ first", lambda: self.command("--lock", "Corrected a study"))
        self.pack.lock("2099-01-01T00:00:00+00:00", "Corrected a study")
        self.pack.save("contrary", [self.pack.unread("14", "1.05 1.40")])
        self.fails("Move conclusions.tsv out of inputs/ first", lambda: self.command("--freeze"))
        (self.pack.root / "inputs/conclusions.tsv").unlink()
        self.assertIn("X01: Convergent for, contrary evidence not read in full (PMID 14)", self.command("--freeze"))

    def test_a_repaired_search_has_to_be_run_again(self):
        self.pack.screen()
        path = self.pack.root / "protocol/search-amended.tsv"
        path.write_text(path.read_text().replace("X02a\tInvented\tone", "X02a\tInvented\tthree"))
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.pack.lock("2099-01-01T00:00:00+00:00", "Repaired a search")
        self.step(2, "The query for X02a is new. Delete inputs/searches.tsv and inputs/to-screen.tsv, then run tools/search.py")
        with mock.patch.object(sys, "argv", ["search.py", "--root", str(self.pack.root)]), mock.patch.object(search, "run", side_effect=AssertionError):
            self.fails("A table from an earlier search is still there. Delete inputs/searches.tsv and inputs/to-screen.tsv", search.main)
        for name in ("searches", "to-screen"):
            (self.pack.root / f"inputs/{name}.tsv").unlink()
        self.step(2, "Run tools/search.py")

    def test_recall_comes_before_the_search(self):
        self.pack.recall(who="reader-a")
        self.fails("recall.tsv needs one row for each person and question. It is missing .* and repeats reader-a X01", self.pack.run)
        self.pack.recall(recalled="Yes")
        self.fails("recalled cannot be Yes", self.pack.run)
        self.pack.recall(utc="2026-01-01T08:00:00")
        self.fails("needs a time zone", self.pack.run)
        self.pack.recall(utc="2099-01-01T00:00:00Z")
        self.fails("recall.tsv: a time is still to come", self.pack.run)
        self.pack.recall(utc="2026-01-02T09:00:01Z")
        self.pack.search()
        self.fails("before the first search", self.pack.run)

    def test_the_list_holds_every_record_the_search_found(self):
        self.pack.recall()
        self.pack.search()
        path = self.pack.root / "inputs/to-screen.tsv"
        path.write_text(path.read_text().replace("X01\t14\tX01a\n", ""))
        self.fails("X01a: the search found 2 records, but to-screen.tsv lists 1", lambda: pilot.check_searches(pilot.protocol(self.pack.root)))

    def test_a_file_that_cannot_be_read_is_named(self):
        self.pack.recall()
        path = self.pack.root / "inputs/recall.tsv"
        for content, message in ((b"", "inputs/recall.tsv is empty"), ("who\tutc\u2013".encode("cp1252"), "inputs/recall.tsv is not plain text saved as UTF-8"),
                                 (b"who\tutc\n", "inputs/recall.tsv: the columns should be who utc"),
                                 (b"who\tutc\tquestion\trecalled\nscreener\t\tX01\tno\n", "inputs/recall.tsv line 2: blank or extra field")):
            with self.subTest(message):
                path.write_bytes(content)
                self.fails(message, self.pack.run)


class Locks(PackTest):
    def test_a_changed_or_added_rule_is_caught(self):
        (self.pack.root / "protocol/NEW.md").write_text("Invented")
        self.fails("Changed since the rules were locked: protocol/NEW.md.* such as protocol/AMENDMENT-2.md and lock again", self.pack.run)

    def test_locking_again_needs_an_amendment_and_shows_in_the_report(self):
        self.fails("already locked.* such as protocol/AMENDMENT-2.md first", lambda: pilot.lock(self.pack.root, "No reason"))
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.pack.lock("2026-01-03T00:00:00+00:00", "Fixed a typing error")
        text = self.pack.everything()
        self.assertIn("- The rules were locked again on 03 January 2026, 00:00 UTC: Fixed a typing error. Files changed: protocol/AMENDMENT-2.md", text)
        self.assertIn("Convergent on a negligible effect", text)

    def test_a_second_correction_needs_another_file(self):
        amendment, table = self.pack.root / "protocol/AMENDMENT-2.md", self.pack.root / "inputs/contrary.tsv"
        amendment.write_text("Invented")
        self.pack.lock("2026-01-03T00:00:00+00:00", "First correction")
        self.pack.everything()
        before = table.read_text()
        table.write_text(before + "\n")
        self.fails("explain the correction in a new file such as protocol/AMENDMENT-3.md, run --lock", self.pack.run)
        table.write_text(before)
        amendment.write_text("Invented twice")
        self.fails("explain the change in a new file such as protocol/AMENDMENT-3.md and lock again", self.pack.run)
        self.fails("explain the change in a new file such as protocol/AMENDMENT-3.md first", lambda: pilot.lock(self.pack.root, "Second correction"))

    def test_a_range_set_after_the_first_search_does_not_count(self):
        self.pack.locks.clear()
        self.pack.lock("2026-01-02T09:00:01+00:00")
        text = self.pack.everything()
        self.assertNotIn("Convergent on a negligible effect", text)
        self.assertIn("| [X02](#x02) | Invented | Inconclusive |", text)
        self.assertIn("no answer could be a negligible effect", text)

    def test_a_range_changed_after_the_first_search_does_not_count(self):
        self.pack.ranges[1]["range"] = "0.60 to 1.67"
        self.pack.save_ranges()
        self.pack.lock("2026-01-03T00:00:00+00:00", "Widened a range")
        self.assertIn("no answer could be a negligible effect", self.pack.everything())

    def test_searching_again_does_not_hide_a_changed_range(self):
        self.pack.screen()
        tables = [self.pack.root / f"inputs/{name}.tsv" for name in ("searches", "to-screen")]
        for path in tables:
            path.unlink()
        self.fails("Changed after being locked: searches, to-screen", self.pack.run)
        self.pack.ranges[1]["range"] = "0.60 to 1.67"
        self.pack.save_ranges()
        (self.pack.root / "protocol/AMENDMENT-2.md").write_text("Invented")
        self.pack.lock("2099-01-01T00:00:00+00:00", "Widened a range")
        self.step(2, "tools/search.py")
        with mock.patch(f"{__name__}.SEARCHED", "2099-01-02T09:00:00Z"):
            self.assertIn("no answer could be a negligible effect", self.pack.everything())


class Choosing(PackTest):
    def chosen(self, *records):
        p = pilot.protocol(self.pack.root)
        return {slot: row["pmid"] for slot, row in pilot.pick(p, records).items()}

    def test_the_largest_study_fills_each_slot_in_order(self):
        both = "X01a X01b"
        self.assertEqual(self.chosen(record("1", both, "Oak", "random", "50"), record("2", both, "Elm", "random", "80")), {"X01a": "2", "X01b": "1"})
        self.assertEqual(self.chosen(record("9", "X01a", "Oak", "random"), record("8", "X01a", "Elm", "random")), {"X01a": "8"})
        self.assertEqual(self.chosen(record("1", "X01a", "Oak", "random", "0"), record("2", "X01a", "Elm", "random", "1")), {"X01a": "2"})
        self.assertEqual(self.chosen(record("1", "X01c", "Oak", "random", "0")), {"X01c": "1"})

    def test_nobody_fills_two_slots_of_one_question(self):
        both = "X01a X01b"
        records = record("1", both, "Oak", "random", "90"), record("2", both, "Oak", "random", "80"), record("3", "X01b", "Elm", "nonrandom", "10")
        self.assertEqual(self.chosen(*records), {"X01a": "1", "X01b": "3"})
        self.assertEqual(self.chosen(*records, record("4", "X02a", "Oak", "random", "5"))["X02a"], "4")

    def test_the_reading_list_names_other_reports_of_the_same_study(self):
        self.pack.screening[3]["family"] = "Oak"
        self.pack.screen()
        self.pack.freeze()
        self.assertIn("X01a\tOak\t11\t14\n", (self.pack.root / "inputs/to-read.tsv").read_text())

    def test_screening_mistakes(self):
        self.pack.recall()
        self.pack.search()
        for change, message in ((dict(slots="X01b"), "a slot whose search found it"), (dict(people="about 90"), "whole number"),
                                (dict(slots="na"), "it fits no slot, so write na in family, approach and people"), (dict(approach="cohort"), "approach cannot be cohort"),
                                (dict(found_by="X01b"), "copy found_by"), (dict(family="na"), "give the study a name"), (dict(family="NA"), "give the study a name"),
                                (dict(family="None"), "give the study a name"), (dict(family="unknown"), "give the study a name"), (dict(family="oak"), "oak and Oak look like one study"),
                                (dict(pmid="99"), "It is missing X01 14 and doesn't need X01 99")):
            with self.subTest(change):
                self.pack.save("screening", self.pack.screening[:3] + [self.pack.screening[3] | change] + self.pack.screening[4:])
                self.fails(message, self.pack.run)
        self.pack.save("screening", self.pack.screening + self.pack.screening[:1])
        self.fails("one row for each record in to-screen.tsv. It repeats X01 11", self.pack.run)

    def test_pairs_that_can_compare_two_methods(self):
        p = pilot.protocol(self.pack.root)
        chosen = pilot.pick(p, self.pack.screening)
        self.assertEqual(pilot.comparable(p, chosen), [("X01a", "X01b"), ("X01a", "X01c"), ("X01b", "X01c"), ("X02a", "X02b")])
        chosen["X01a"] = chosen["X01a"] | dict(people="0")
        chosen["X02b"] = chosen["X02b"] | dict(approach="other")
        self.assertEqual(pilot.comparable(p, chosen), [("X01b", "X01c")])


class Labels(unittest.TestCase):
    """The rules for one pair, in the order the method asks its questions."""
    FOR, FLAT = result(approach="random"), result(numbers="1.01 0.95 1.07")

    def test_the_earlier_questions_come_first(self):
        other = result("X01b", numbers="0.78 0.70 0.87")
        self.assertEqual(label(self.FOR, other), "Convergent for")
        for expected, left, judgments in (
                ("Different questions", misfit("X01a"), dict(data="shared", bias="shared")), ("Unresolved", self.FOR | dict(fits="unclear"), {}),
                ("Dependent", self.FOR, dict(data="shared", bias="shared")), ("Unresolved", self.FOR, dict(data="unknown")),
                ("Replication only", self.FOR | dict(approach="nonrandom"), dict(bias="shared")), ("Unresolved", self.FOR | dict(approach="other"), {}),
                ("Shared bias", self.FOR, dict(bias="shared")), ("Unresolved", self.FOR, dict(bias="unknown"))):
            with self.subTest(expected=expected, judgments=judgments):
                self.assertEqual(label(left, other, **judgments), expected)

    def test_the_first_answer_that_fits_is_used(self):
        def found(first, second):
            return label(result(approach="random", numbers=first), result(numbers=second))
        self.assertEqual(found("0.95 0.92 0.98", "0.96 0.93 0.99"), "Convergent on a negligible effect")
        self.assertEqual(found("0.95 0.92 0.98", "0.80 0.70 0.91"), "Convergent for")
        self.assertEqual(found("1.40 1.20 1.63", "1.30 1.10 1.54"), "Convergent against")
        self.assertEqual(found("0.50 0.40 0.62", "0.95 0.80 1.13"), "Discordant")
        self.assertEqual(found("0.80 0.70 0.91", "0.95 0.80 1.13"), "Inconclusive")
        self.assertEqual(found("0.80 0.70 0.91", "1.00 0.95 1.05"), "Discordant")
        self.assertEqual(found("1.00 0.95 1.05", "0.98 0.70 1.37"), "Inconclusive")

    def test_a_limit_of_exactly_1_excludes_nothing(self):
        for touching, clear in (("0.80 0.64 1.00", "0.80 0.70 0.91"), ("1.25 1.00 1.56", "1.25 1.10 1.42")):
            self.assertEqual(label(result(approach="random", numbers=touching), result(numbers=clear)), "Inconclusive")

    def test_direction_follows_the_prediction(self):
        up = result(approach="random", measure="GMR", numbers="1.80 1.30 2.49")
        self.assertEqual(label(up, result(measure="GMR", numbers="1.60 1.20 2.13"), LEVEL), "Convergent for")
        self.assertEqual(label(up, result(measure="GMR", numbers="1.60 1.20 2.13"), LEVEL | dict(predicted="below 1")), "Convergent against")

    def test_both_limits_lie_strictly_between_the_bounds_as_printed(self):
        for numbers, expected in (("1.00 0.901 1.109", True), ("1.00 0.90 1.05", False), ("1.00 0.95 1.11", False), ("1.00 0.895 1.05", False)):
            with self.subTest(numbers):
                self.assertEqual(not pilot.not_negligible(result(numbers=numbers), EVENT), expected)

    def test_effectiveness_becomes_a_ratio_and_odds_ratios_stay_as_printed(self):
        row = result(measure="VE", numbers="2 -10 9")
        self.assertEqual([str(v) for v in pilot.as_ratio(row)], ["0.98", "0.91", "1.1"])
        self.assertFalse(pilot.not_negligible(row, EVENT))
        self.assertTrue(pilot.not_negligible(row | dict(low="-11"), EVENT))
        self.assertTrue(pilot.not_negligible(row | dict(high="10"), EVENT))
        self.assertTrue(pilot.not_negligible(result(measure="OR", numbers="1.00 0.85 1.15", control_risk="0.50"), EVENT))

    def test_turning_a_ratio_round_swaps_its_limits(self):
        self.assertEqual([str(v) for v in pilot.as_ratio(result(numbers="2 1.25 4", flip="yes"))], ["0.5", "0.25", "0.8"])
        self.assertEqual([str(v) for v in pilot.as_ratio(result(numbers="2 na na", flip="yes"))], ["0.5", "None", "None"])
        self.assertEqual(label(result(approach="random", numbers="1.25 1.10 1.43", flip="yes"), result(numbers="0.78 0.70 0.87")), "Convergent for")

    def test_a_p_value_stands_in_only_when_there_is_no_interval(self):
        bare = result(approach="random", numbers="0.70 na na")
        self.assertEqual(label(bare, self.FOR | dict(approach="nonrandom")), "Inconclusive")
        self.assertEqual(label(bare | dict(p_under_05="yes"), self.FOR | dict(approach="nonrandom")), "Convergent for")
        self.assertEqual(label(bare | dict(p_under_05="yes"), result(numbers="1.40 1.20 1.63")), "Discordant")
        self.assertEqual(label(bare | dict(estimate="1.00"), self.FLAT), "Inconclusive")
        wide = result(approach="random", numbers="0.80 0.62 1.03", p_under_05="yes")
        self.assertEqual(label(wide, self.FOR | dict(approach="nonrandom")), "Inconclusive")

    def test_an_error_that_could_hide_an_effect_blocks_negligible(self):
        steady = result(approach="random", numbers="0.99 0.93 1.05")
        self.assertEqual(label(steady, self.FLAT), "Convergent on a negligible effect")
        for pull in ("toward", "unclear"):
            hidden = steady | dict(pull=pull)
            self.assertEqual(label(hidden, self.FLAT), "Inconclusive")
            self.assertEqual(label(hidden | dict(corrected_low="0.92", corrected_high="1.08"), self.FLAT), "Convergent on a negligible effect")
            self.assertEqual(label(hidden | dict(corrected_low="0.85", corrected_high="1.08"), self.FLAT), "Inconclusive")
        clear = result(approach="random", numbers="0.95 0.92 0.98", pull="toward")
        self.assertEqual(label(clear, result(numbers="0.96 0.93 0.99")), "Convergent for")

    def test_medians_cannot_show_a_negligible_effect(self):
        medians = result(approach="random", measure="other", numbers="1.02 0.90 1.15")
        self.assertEqual(label(medians, result(measure="GMR", numbers="1.01 0.90 1.13"), LEVEL), "Inconclusive")
        self.assertEqual(label(medians | dict(estimate="1.40", low="1.10", high="1.78"), result(measure="GMR", numbers="1.60 1.20 2.13"), LEVEL), "Convergent for")

    def test_direction_only_never_compares_sizes(self):
        big, small = result(approach="random", numbers="0.10 0.05 0.20"), result(numbers="0.95 0.80 1.13")
        self.assertEqual(label(big, small), "Discordant")
        self.assertEqual(label(big, small, MARKER), "Inconclusive")
        self.assertEqual(label(big, result(numbers="1.40 1.20 1.63"), MARKER), "Discordant")

    def test_the_ratio_of_two_results(self):
        # Worked out separately: exp(ln 0.8 - ln 1.0) with the two standard errors combined.
        a, b = result(numbers="0.80 0.70 0.91"), result(numbers="1.00 0.90 1.11")
        se = math.sqrt(sum((math.log(high / low) / (2 * 1.959964)) ** 2 for low, high in ((0.70, 0.91), (0.90, 1.11))))
        for got, expected in zip(pilot.compare(a, b, EVENT), (0.8, 0.8 * math.exp(-1.959964 * se), 0.8 * math.exp(1.959964 * se))):
            self.assertAlmostEqual(got, expected, places=6)
        self.assertIsNone(pilot.compare(result(numbers="0 0 0.60"), b, EVENT))
        for rounded in ("1.00 1.00 1.01", "1.00 0.99 1.00"):  # an estimate can round to one of its limits
            self.assertTrue(pilot.compare(result(numbers=rounded), b, EVENT) and pilot.compare(b, result(numbers=rounded), EVENT))
        self.assertEqual(label(result(approach="random", numbers="0 0 0.60"), self.FOR | dict(approach="nonrandom")), "Convergent for")

    def test_too_small_means_wider_than_the_range(self):
        for low, high, setting, expected in (("0.90", "1.11", EVENT, True), ("0.901", "1.109", EVENT, False), ("0.70", "0.80", EVENT, False),
                                             ("0", "0.50", EVENT, True), ("0.80", "1.25", EVENT | dict(bounds=(Decimal("0.80"), Decimal("1.25"))), True),
                                             ("0.68", "1.49", LEVEL, False), ("0.67", "1.50", LEVEL, True), ("0.10", "9", MARKER, False)):
            with self.subTest(low=low, high=high):
                self.assertEqual(pilot.too_small(result(numbers=f"{low} {low} {high}"), setting), expected)

    def test_impossible_numbers(self):
        pilot.check_result(result(), "risk ratio", "X01a")
        pilot.check_result(result(numbers="0.80 na na", p_under_05="yes"), "risk ratio", "X01a")
        for change in (dict(p_under_05="yes"), dict(low="na", high="na"), dict(measure="VE", estimate="0.24", low="0.17", high="0.30"),
                       dict(low="0.95"), dict(high="0.70"), dict(high="na"), dict(estimate="12%"), dict(estimate="nan"), dict(estimate="na"), dict(control_risk="20"), dict(measure="GMR"),
                       dict(measure="VE", estimate="120", low="110", high="130"), dict(measure="VE", estimate="20", low="9", high="30", flip="yes"),
                       dict(measure="VE", estimate="0.24", low="-1.50", high="0.77"), dict(measure="VE", estimate="-0.17", low="-0.30", high="-0.05"),
                       dict(measure="VE", estimate="-1.20", low="-4.00", high="0.30"),
                       dict(pull="unclear", corrected_low="0.9"), dict(pull="unclear", corrected_low="1.2", corrected_high="0.9"), dict(corrected_low="0.85", corrected_high="1.05"),
                       dict(access="none"), dict(access="none", fits="unclear"), dict(fits="no"), dict(estimate="0", low="0", flip="yes"),
                       dict(high="1e7"), dict(low="0.0000009"), dict(low="1e-30", flip="yes"), dict(pull="unclear", corrected_low="0.9", corrected_high="1e27")):
            with self.subTest(change), self.assertRaises(ValueError):
                pilot.check_result(result() | change, "risk ratio", "X01a")
        pilot.check_result(misfit("X01a"), "risk ratio", "X01a")
        unread = dict.fromkeys(("estimate", "low", "high"), "na") | dict(access="none", fits="unclear", pull="unclear", approach="other", measure="other", p_under_05="no")
        for row in (result() | unread, result(measure="VE", numbers="-17 -30 -5"), result(measure="VE", numbers="0 -30 23"),
                    result(measure="VE", numbers="0 na na", p_under_05="no"), result(numbers="0 0 0.60"),
                    result(numbers="1.00 1.00 1.01"), result(numbers="1.00 0.99 1.00"), result(numbers="0.80 0.000001 9999999")):
            pilot.check_result(row, "risk ratio", "X01a")
        for change, message in ((dict(low="0,70"), "X01a low: 0,70 is not a number"), (dict(measure="VE", estimate="1", low="na", high="na", p_under_05="no"), "1% is an RR of 0.99")):
            with self.assertRaisesRegex(ValueError, message):
                pilot.check_result(result() | change, "risk ratio", "X01a")

    def test_direct_link_codes(self):
        pilot.check_link(link("X01a"), "X01a")
        pilot.check_link(link("X01a", "linked", "before", "complete", "correlate"), "X01a")
        for bad in (link("X01a", "linked"), link("X01a", "group", analysis="association"), link("X01a", "paired")):
            with self.subTest(bad["design"]), self.assertRaises(ValueError):
                pilot.check_link(bad, "X01a")

    def test_a_small_ratio_never_prints_as_0(self):
        self.assertEqual([pilot.show(result(numbers=n)) for n in ("0.028 0.002 0.46", "0.006 0.00049 0.0951", "0 0 0.60")],
                         ["0.03 (0.002 to 0.46)", "0.01 (0.0005 to 0.10)", "0.00 (0.00 to 0.60)"])

    def test_a_number_near_1_never_prints_as_1(self):
        self.assertEqual([pilot.show(result(numbers=n)) for n in ("0.998 0.81 1.004", "1 0.9 1.1", "0.80 na na", "na na na", "0.9996 0.99 1.00004")],
                         ["0.998 (0.81 to 1.004)", "1.00 (0.90 to 1.10)", "0.80 (no interval)", "no estimate", "0.9996 (0.99 to 1.00004)"])
        self.assertEqual(pilot.show(result(numbers="0.80 na na", p_under_05="yes")), "0.80 (no interval, P below 0.05)")


class Answers(PackTest):
    def test_the_report(self):
        text = self.pack.everything()
        self.assertIn("converged on 2 of 2 questions (X01 for the prediction and X02 on a negligible effect). The screener found no two studies that could "
                      "compare methods for X03, so the count leaves it out. The reading met its repeatability marks. No clinician has reviewed it", text)
        self.assertIn("· [Who filled each role](../README.md#where-it-stands) ·", text)
        self.assertIn("**Prediction** · Invented A ratio below 1 supports it.\n\n**Answer** · Convergent for. Finding X01.\n\n**Strongest rival** · Rival X01.\n\n"
                      "**What would change this** · Change X01.\n", text)
        self.assertIn("**Prediction** · Invented A ratio above 1 supports it.\n\n**Answer** · Convergent on a negligible effect. Finding X02.", text)
        self.assertIn("The searches found 5 records, and 4 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record", text)
        self.assertRegex(text, r"\| Clinical review by a person \|.*\|\n\nAgreement between readers shows that the rules can be repeated\. It does not show that the answers are right\.\n\n## What the arbitrator")
        self.assertIn("| Study | People at screening | What it compared |", text)
        self.assertIn("| X01a · Oak (PMID 11) | 500 | Reminded with not reminded, one month | yes | random | RR 0.80 (0.70 to 0.91) | 0.80 (0.70 to 0.91) | "
                      "Keen members sign up. This would make the effect look bigger than it is | no | full: Table 2 |", text)
        self.assertIn("| Question | Function | Do different methods agree? | What the studies show | Pairs that carry the answer | Other pairs |", text)
        self.assertIn("| [X01](#x01) | Invented | Convergent for | Finding X01. | X01a and X01b; X01a and X01c | X01b and X01c: Shared bias | None |", text)
        self.assertIn("| [X03](#x03) | Invented | Replication only (for) | Finding X03. | None | X03a and X03b: Replication only (for) | X03a, X03b |", text)
        self.assertIn("- X02c is empty. No study fits it.", text)
        self.assertIn("| Question | PMID | Study | People | What its abstract reports | 95% interval as a ratio, in the question's order | Contradicts the answer? |", text)
        self.assertIn("| X01 | 14 | Bay | 90 | Invented | None given | Can't tell |", text)
        self.assertNotIn("no effect", text)
        self.assertNotIn("not on the size", text)
        self.assertEqual(text.count("It does not show that the answers are right."), 1)
        for wrong in ("no answer could be a negligible effect", "effect: X02", "X01a is empty", "preferred, na", "| X01 | screener"):
            self.assertNotIn(wrong, text)
        self.assertEqual(text.count("| X01a and X01b | Convergent for |"), 1)
        self.assertIn("| X01a | Reminder read → Missed visit | unpaired |", text)
        self.assertIn("| X03a | Reminder read → Missed visit | linked, association, order before, risk set complete |", text)

    def test_an_empty_slot_and_a_second_report(self):
        self.pack.screening[7]["slots"] = self.pack.screening[7]["found_by"] = "X03a X03b"
        self.pack.screening[8]["family"], self.pack.screening[8]["people"] = "Box", "0"
        for name in ("results", "links", "pairs"):
            setattr(self.pack, name, [r for r in getattr(self.pack, name) if "X03b" not in r.values()])
        self.pack.contrary.append(self.pack.unread("32", question="X03"))
        text = self.pack.everything()
        self.assertIn("- X03b is empty. Every study that fits it shares people or data with another slot.", text)
        # X03 has one study left, so it has no answer that another report could contradict.
        self.assertIn("| X03 | 32 | Box (shares people or data with X03a) | None for this comparison | Invented | None given | Doesn't apply |", text)
        self.assertIn("| Without X03a (Box) | Insufficient evidence. No study is left |", text)

    def test_the_bottom_line_says_which_way_and_names_conflicts(self):
        for row in self.pack.results[:2]:
            row.update(estimate="1.40", low="1.20", high="1.63")
        self.pack.results[4].update(estimate="1.80", low="1.60", high="2.03")
        text = self.pack.everything()
        self.assertIn("Different methods converged on 0 of 2 questions. Results conflict or are mixed on X01 and X02.", text)
        self.assertIn("| Discordant | Finding X01. | X01a and X01c | X01a and X01b: Convergent against; X01b and X01c: Shared bias |", text)

    def test_two_converging_labels_make_a_mixed_answer(self):
        for row, numbers in zip(self.pack.results, ("0.95 0.92 0.98", "0.96 0.93 0.99", "0.85 0.73 0.99")):
            row.update(zip(("estimate", "low", "high"), numbers.split()))
        text = self.pack.everything()
        self.assertIn("| Mixed: Convergent on a negligible effect / Convergent for | Finding X01. | X01a and X01b; X01a and X01c | X01b and X01c: Shared bias |", text)
        self.assertIn("converged on 1 of 2 questions (X02 on a negligible effect). Results conflict or are mixed on X01. The screener", text)

    def test_marks_that_cannot_be_evaluated_are_not_met(self):
        for name in ("results", "links"):
            setattr(self.pack, name, [r for r in getattr(self.pack, name) if r["slot"].endswith("a")])
        self.pack.screening, self.pack.pairs = [r for r in self.pack.screening if r["pmid"] in ("11", "21", "31")], []
        self.pack.contrary = []
        self.assertIn("No question had two studies that could compare methods. The reading is not yet repeatable, so the next step is to revise the rules. "
                      "Not evaluated: Readers gave the same pair label; Pairs materially changed or still disputed. No clinician", self.pack.everything())

    def test_what_if(self):
        for row in self.pack.results[:2]:
            row["known"] = "yes"
        self.pack.results[2]["access"] = "abstract"
        text = self.pack.everything()
        self.assertIn("| Without studies read only as an abstract, or not at all | Convergent for |", text)
        self.assertIn("| Without studies read only as an abstract, or not at all | Nothing to leave out |", text)
        self.assertIn("| Without studies someone knew before | One method left, so no triangulation. X01c 0.72 (0.55 to 0.94) |", text)
        self.assertIn("| Without X03a (Box) | Insufficient evidence. Only X03b is left: 0.50 (0.30 to 0.83) |", text)
        self.assertIn("| Without X01a (Oak) | Shared bias |", text)
        self.assertIn("| Without the method: nonrandom | Convergent for |", text)
        self.assertIn("| With the range the reviewers preferred, 0.80 to 1.25 | Convergent for |", text)
        self.assertIn("| Without X02a (Fir) | One method left, so no triangulation. X02b 1.05 (0.80 to 1.38) |", text)

    def test_a_study_whose_method_is_unknown_is_not_a_method_that_was_lost(self):
        self.pack.results[5:] = [r | dict(approach="marker") for r in self.pack.results[5:]] + [result("X03a") | dict(
            slot="X03c", pmid="33", access="none", fits="unclear", approach="other", pull="unclear", measure="other", p_under_05="no") | dict.fromkeys(("estimate", "low", "high"), "na")]
        self.pack.links.append(link("X03a", "gap") | dict(slot="X03c"))
        self.pack.pairs += [pair(s, "X03c", "unknown", "unknown") for s in ("X03a", "X03b")]
        self.pack.screening.append(record("33", "X03c", "Fig", "other"))
        text = self.pack.everything()
        self.assertIn("| [X03](#x03) | Invented | Replication only (for) / Unresolved |", text)
        for row in ("Without X03c (Fig)", "Without the method: other", "Without studies read only as an abstract, or not at all"):
            self.assertIn(f"| {row} | Replication only (for) |", text)
        self.assertIn("| Without the method: marker | Insufficient evidence. Only X03c is left: no estimate |", text)

    def test_one_method_is_left_only_if_every_study_left_uses_it(self):
        self.pack.results[2]["approach"] = "other"
        for row in self.pack.results[:2]:
            row["known"] = "yes"
        text = self.pack.everything()
        self.assertIn("| Without X01a (Oak) | Unresolved |", text)
        self.assertIn("| Without X01c (Ash) | Convergent for |", text)
        self.assertIn("| Without studies someone knew before | Insufficient evidence. Only X01c is left: 0.72 (0.55 to 0.94) |", text)

    def test_negligible_says_what_is_still_possible(self):
        self.pack.results[3].update(pull="unclear", corrected_low="0.70", corrected_high="1.25")
        text = self.pack.everything()
        self.assertIn("X02a is above 1; X02b is above 1; both studies rule out more than 30% lower or 38% higher", text)
        self.assertIn("Which way this pushes the result is unclear. Corrected analysis: 0.70 to 1.25 |", text)
        # 0.213 of 1,000 people is 213 cases. 6% fewer is 12.78 and 7% more is 14.91, and both round up.
        a, b = result(numbers="0.97 0.94 0.995", control_risk="0.213"), result(numbers="1.01 0.95 1.07")
        self.assertEqual(pilot.rules_out(a, b, EVENT), "both studies rule out more than 13 fewer or 15 more cases per 1,000 people")
        self.assertEqual(pilot.rules_out(a | dict(control_risk="na"), b, EVENT), "both studies rule out more than 6% lower or 7% higher")
        self.assertEqual(pilot.rules_out(a, a, EVENT), "both studies rule out more than 13 fewer or 0 more cases per 1,000 people")
        self.assertEqual(pilot.rules_out(a, b | dict(control_risk="0.05"), EVENT), "both studies rule out more than 13 fewer or 4 more cases per 1,000 people")
        self.assertEqual(pilot.rules_out(*[result(numbers="1.04 1.01 1.07")] * 2, EVENT), "both studies rule out more than 0% lower or 7% higher")

    def test_a_pair_inside_the_range_that_is_not_negligible_says_why(self):
        self.pack.results[3].update(pull="toward")
        self.assertIn("first divided by second 0.97 (0.70 to 1.35); X02a cannot support a negligible effect because its main error could hide an effect, "
                      "and no analysis that deals with that error lies inside the range | Invented |", self.pack.everything())

    def test_the_label_under_the_range_the_reviewers_preferred(self):
        self.pack.results[0].update(estimate="0.95", low="0.84", high="1.07")
        self.pack.results[1].update(estimate="1.00", low="0.86", high="1.09")
        self.pack.results[2].update(estimate="0.60", low="0.48", high="0.75")
        self.pack.pairs[1]["bias"] = "shared"
        text = self.pack.everything()
        self.assertIn("| [X01](#x01) | Invented | Inconclusive / Shared bias |", text)
        self.assertIn("| With the range the reviewers preferred, 0.80 to 1.25 | Convergent on a negligible effect, but contradicted by X01c |", text)
        self.assertIn("X01a is below 1; X01b is exactly 1; both studies rule out more than 32 fewer or 18 more cases per 1,000 people", text)

    def test_the_report_repeats_what_was_typed(self):
        self.pack.results[1].update(known="yes", low="na", high="na", p_under_05="yes")
        self.pack.results[2] = misfit("X01c", "before-after")
        self.pack.recall = lambda: Pack.recall(self.pack, recalled="yes")
        text = self.pack.everything()
        for line in ("**Negligible range** · 0.90 to 1.11. Invented.", "**Negligible range** · None. Invented.", "| X01 | screener, reader-a, reader-b, arbitrator |",
                     "| yes | nonrandom | HR 0.78, no interval | 0.78 (no interval, P below 0.05) | Keen members sign up. This would make the effect look bigger than it is | yes |",
                     "| no | before-after | None | na | Keen members sign up. This would make the effect look bigger than it is | no |"):
            self.assertIn(line, text)

    def test_no_effect_is_never_written(self):
        self.pack.everything()
        path = self.pack.root / "inputs/conclusions.tsv"
        path.write_text(path.read_text().replace("Finding X01.", "Reminders have No Effect."))
        self.fails("never 'no effect'", self.pack.run)

    def test_a_study_too_small_for_the_range_is_named(self):
        self.assertIn("- Studies too small to show a negligible effect: X01a, X01b, X01c.", self.pack.everything())

    def test_contrary_evidence_that_was_not_read_in_full(self):
        for numbers, flagged in (("1.05 1.40", "on the other side of 1"), ("0.95 1.05", "inside the negligible range"), ("0.60 0.80", ""), ("0.70 1.30", "")):
            with self.subTest(numbers):
                self.pack.contrary = [self.pack.unread("14", numbers)]
                (self.pack.root / "inputs/frozen.json").unlink(missing_ok=True)
                text = self.pack.everything()
                self.assertEqual("| Convergent for, contrary evidence not read in full (PMID 14) |" in text, bool(flagged))
                self.assertEqual("| Without X01b (Elm) | Convergent for, contrary evidence not read in full (PMID 14) |" in text, bool(flagged))
                self.assertEqual("converged on 1 of 2 questions (X02 on a negligible effect). X01 converged too, but contrary evidence" in text, bool(flagged))
                self.assertIn(f"| Invented | {numbers.replace(' ', ' to ')} | {f'Yes, it lies {flagged}' if flagged else 'No'} |", text)
        self.pack.results[3].update(estimate="1.80", low="1.60", high="2.03")
        self.pack.contrary = [self.pack.unread("14", "1.05 1.40")]
        (self.pack.root / "inputs/frozen.json").unlink()
        self.assertIn("converged on 0 of 2 questions. Results conflict or are mixed on X02. X01 converged, but contrary evidence", self.pack.everything())

    def test_contrary_evidence_counts_only_for_its_own_question(self):
        self.pack.screening.insert(7, record("23", "X02a", "Ivy", "random", "90"))
        self.pack.contrary.append(self.pack.unread("23", "1.05 1.40", question="X02", measure="GMR"))
        text = self.pack.everything()
        self.assertIn("| [X01](#x01) | Invented | Convergent for |", text)
        self.assertIn("| [X02](#x02) | Invented | Convergent on a negligible effect |", text)
        self.assertIn("| X02 | 23 | Ivy | 90 | Invented | 1.05 to 1.40 | No |", text)

    def test_how_another_report_contradicts_an_answer(self):
        def found(text, numbers="na na", **extra):
            return pilot.speaks_against(Pack.unread("1", numbers, **extra), text, EVENT)
        self.assertEqual(found("Convergent on a negligible effect", "1.11 1.40"), "Yes, it lies outside the negligible range")
        self.assertEqual(found("Convergent for, still in dispute (X01a)", "1.05 1.40"), "Yes, it lies on the other side of 1")
        self.assertEqual(found("Convergent for", "-40 -5", measure="VE"), "Yes, it lies on the other side of 1")
        self.assertEqual(found("Convergent against", "1.01 1.08"), "Yes, it lies inside the negligible range")
        self.assertEqual(found("Convergent for"), "Can't tell")
        for unsettled in ("Discordant", "Mixed: Convergent for / Convergent on a negligible effect", "Inconclusive / Shared bias", "Insufficient evidence. No study is left"):
            self.assertEqual({found(unsettled), found(unsettled, "1.05 1.40")}, {"Doesn't apply"})

    def test_the_interval_of_another_report_is_shown_in_the_question_s_order(self):
        for change, shown in ((dict(measure="VE", low="4", high="51"), "0.49 to 0.96"), (dict(measure="OR", flip="yes", low="1.25", high="500"), "0.002 to 0.80")):
            with self.subTest(shown):
                (self.pack.root / "inputs/frozen.json").unlink(missing_ok=True)
                self.pack.contrary = [self.pack.unread("14", "1 2") | change]
                self.assertIn(f"| X01 | 14 | Bay | 90 | Invented | {shown} | No |", self.pack.everything())

    def test_contrary_evidence_mistakes(self):
        for change, message in ((dict(measure="VE", low="0.04", high="0.51"), "effectiveness is in percent"), (dict(measure="VE", low="4", high="51", flip="yes"), "never turned round"),
                                (dict(measure="RR", flip="no", low="na", high="na"), "write na in measure, flip, low and high"), (dict(measure="GMR"), "belongs to another question"), (dict(flip="Yes"), "flip cannot be Yes"),
                                (dict(measure="VE", low="-1.50", high="0.77"), "effectiveness is in percent"), (dict(high="1e27"), "X01 14 high: 1e27 is too large or too small to be right"),
                                (dict(pmid="99"), "It is missing X01 14 and doesn't need X01 99")):
            with self.subTest(message):
                (self.pack.root / "inputs/frozen.json").unlink(missing_ok=True)
                self.pack.contrary = [self.pack.unread("14", "0.60 0.80") | change]
                self.fails(message)

    def test_a_study_of_size_0_has_no_interval_that_could_contradict(self):
        self.pack.screening[3]["people"] = "0"
        self.pack.contrary = [self.pack.unread("14", "1.05 1.40")]
        self.fails("X01 14: its size is 0 in screening.tsv, so write na in measure, flip, low and high")

    def test_contradicting_a_label(self):
        def against(numbers, text, setting=EVENT):
            return pilot.contradicts(Pack.unread("1", numbers), text, setting)
        self.assertTrue(against("0.70 0.90", "Convergent against"))
        self.assertFalse(against("1.20 1.40", "Convergent against"))
        self.assertTrue(against("0.70 0.90", "Convergent on a negligible effect"))
        self.assertTrue(against("1.11 1.40", "Convergent on a negligible effect"))
        self.assertFalse(against("0.70 0.91", "Convergent on a negligible effect"))
        self.assertFalse(against("na na", "Convergent for"))
        # A study that was read counts by its P value if it has no interval.
        self.assertTrue(pilot.contradicts(result(numbers="1.40 na na", p_under_05="yes"), "Convergent for", EVENT))
        self.assertFalse(pilot.contradicts(result(numbers="1.40 na na", p_under_05="yes"), "Convergent on a negligible effect", EVENT))

    def test_a_study_that_was_read_can_contradict_too(self):
        self.pack.results[2].update(estimate="1.40", low="1.20", high="1.63")
        self.pack.pairs[1]["bias"] = "shared"
        self.assertIn("| [X01](#x01) | Invented | Convergent for, but contradicted by X01c |", self.pack.everything())

    def test_a_study_never_contradicts_the_answer_it_carries(self):
        self.pack.results[2].update(estimate="0.95", low="0.92", high="0.98")
        text = self.pack.everything()
        self.assertIn("| [X01](#x01) | Invented | Convergent for | Finding X01. | X01a and X01b; X01a and X01c |", text)
        self.assertIn("they agree on the direction but not on the size", text)

    def test_the_ratio_of_two_results_never_rounds_to_1(self):
        for first, second, ratio in (("0.84 0.75 0.95", "1.12 0.86 1.45", "0.75 (0.56 to 0.999)"), ("0.84 0.80 0.88", "1.22 0.84 1.76", "0.69 (0.47 to 0.9997)")):
            with self.subTest(ratio):
                (self.pack.root / "inputs/frozen.json").unlink(missing_ok=True)
                for row, numbers in ((self.pack.results[0], first), (self.pack.results[2], second)):
                    row.update(zip(("estimate", "low", "high"), numbers.split()))
                self.assertRegex(self.pack.everything(), rf"\| X01a and X01c \| Discordant \| .*; first divided by second {re.escape(ratio)} \|")

    def test_a_conflict_always_shows(self):
        self.pack.results[2].update(estimate="1.40", low="1.20", high="1.63")
        self.assertIn("| [X01](#x01) | Invented | Discordant | Finding X01. | X01a and X01c | X01a and X01b: Convergent for; X01b and X01c: Shared bias |", self.pack.everything())

    def test_too_few_studies(self):
        self.pack.results[1:3] = [misfit("X01b"), misfit("X01c", "before-after")]
        text = self.pack.everything()
        self.assertIn("| Insufficient evidence. Only X01a addresses the question: 0.80 (0.70 to 0.91) |", text)
        self.assertIn("| X01a and X01b | Different questions | Not compared | Invented |", text)

    def test_every_study_and_pair_is_judged(self):
        self.pack.screen()
        self.pack.freeze()
        for change, message in ((dict(pairs=self.pack.pairs[1:]), "one row for each pair"), (dict(pairs=self.pack.pairs + [pair("X01b", "X01a")]), "It repeats X01a X01b"),
                                (dict(results=self.pack.results[1:]), "results.tsv needs one row"), (dict(pairs=[pair(data="yes"), *self.pack.pairs[1:]]), "data cannot be yes"),
                                (dict(results=[self.pack.results[0] | dict(pmid="14"), *self.pack.results[1:]]), "the reading list says PMID 11, not 14"),
                                (dict(results=[self.pack.results[0] | dict(fits="Yes"), *self.pack.results[1:]]), "fits cannot be Yes"),
                                (dict(results=[self.pack.results[0] | dict(flip="Yes"), *self.pack.results[1:]]), "flip cannot be Yes"),
                                (dict(links=[link("X01a", "paired"), *self.pack.links[1:]]), "design cannot be paired")):
            with self.subTest(message):
                self.pack.reader("reader-a", **change)
                self.step(4, message)


class Arbitration(PackTest):
    def split(self, arbitrate=True, **change):
        """Reader B differs from reader A, and the arbitrator sides with reader A."""
        self.pack.screen()
        self.pack.freeze()
        self.pack.reader("reader-a")
        self.pack.reader("reader-b", results=[self.pack.results[0] | change, *self.pack.results[1:]])
        self.pack.freeze()
        if arbitrate:
            self.pack.arbitrate()

    def settle(self, *changes):
        self.pack.save("final/changes", [dict(item=item, weight=weight, reason="Invented") for item, weight in changes])

    def marks(self):
        self.pack.freeze()
        return self.pack.finish()

    def test_each_difference_needs_a_reason(self):
        self.split(estimate="0.81", pull="unclear")
        self.fails("no reason for X01a$", self.pack.run)
        for changes, message in (([("X01a", "Open")], "weight cannot be Open"), ([("X01a", "minor"), ("X01a", "open")], "each study or pair once"),
                                 ([("X01a", "minor"), ("X01a X02a", "open")], "each study or pair once")):
            self.settle(*changes)
            self.fails(message, self.pack.run)
        self.settle(("X01a", "minor"), ("X02a", "minor"))
        self.fails("lists X02a as minor, but nothing that needs a row differs there", self.pack.run)
        self.settle(("X01a", "minor"), ("X02a", "open"))
        text = self.marks()
        self.assertIn("| Studies materially changed or still disputed | 1 of 7 | At most 1 | Passed |", text)
        self.assertIn("| X02a | open | Invented |", text)
        self.assertIn("(X01 for the prediction). X02 converged too, but contrary evidence or an open dispute keeps it out of the count.", text)
        self.assertIn("| Convergent on a negligible effect, still in dispute (X02a) |", text)
        self.assertIn("| Without X02a (Fir) | One method left, so no triangulation. X02b 1.05 (0.80 to 1.38) |", text)

    def test_a_material_correction_outside_the_codes_counts(self):
        self.split()
        self.pack.save("final/results", [self.pack.results[0] | dict(compared="Reminded with not reminded, two months"), *self.pack.results[1:]])
        self.settle(("X01a", "material"))
        self.assertIn("| Studies materially changed or still disputed | 1 of 7 | At most 1 | Passed |", self.marks())

    def test_a_changed_label_is_never_minor(self):
        self.split(estimate="1.40", low="1.20", high="1.63")
        self.settle(("X01a", "material"), ("X01b X01a", "minor"), ("X01a X01c", "material"))
        self.fails("a changed pair label is never minor. Write material or open for X01a X01b", self.pack.run)

    def test_a_changed_pair_code_needs_a_row_even_if_the_label_stays(self):
        self.pack.screen()
        self.pack.freeze()
        self.pack.reader("reader-a")
        self.pack.reader("reader-b", pairs=[*self.pack.pairs[:-1], pair("X03a", "X03b", bias="unknown")])
        self.pack.freeze()
        self.step(5, "the readers differ on:\n  X03a X03b: bias")
        self.pack.arbitrate()
        self.fails("no reason for X03a X03b$", self.pack.run)
        self.settle(("X03a X03b", "minor"))
        self.assertIn("| Pairs materially changed or still disputed | 0 of 5 | At most 1 | Passed |", self.marks())

    def test_both_codes_of_a_pair_are_compared(self):
        self.pack.screen()
        self.pack.freeze()
        for who, change in zip(pilot.READERS, (dict(data="unknown"), dict(bias="unknown"))):
            self.pack.reader(who, pairs=[pair(**change), *self.pack.pairs[1:]])
        self.pack.freeze()
        # Both labels are Unresolved, for different reasons.
        self.assertTrue(self.pack.run()[0].endswith("the readers differ on:\n  X01a X01b: data, bias"))

    def test_a_point_that_everybody_calls_unknown_is_not_a_dispute(self):
        self.pack.results[2] |= dict.fromkeys(("estimate", "low", "high"), "na") | dict(access="none", fits="unclear", pull="unclear", approach="other", measure="other", p_under_05="no")
        self.pack.pairs[3]["data"] = "unknown"
        self.split()
        for item in ("X01c", "X02a X02b"):
            self.settle((item, "open"))
            self.fails(f"don't write open for {item}. You and both readers call the same point unclear or unknown", self.pack.run)
        self.settle()
        self.step(5, "--freeze")

    def test_a_point_that_one_reader_was_sure_of_can_stay_open(self):
        self.pack.screen()
        self.pack.freeze()
        self.pack.reader("reader-a")
        self.pack.pairs[3]["data"] = "unknown"
        self.pack.reader("reader-b")
        self.pack.freeze()
        self.pack.arbitrate()
        self.settle(("X02a X02b", "open"))
        self.assertIn("| [X02](#x02) | Invented | Unresolved, still in dispute (X02a X02b) |", self.marks())

    def test_the_arbitrator_sees_where_the_readers_differ(self):
        self.split(arbitrate=False, estimate="1.40", low="1.20", high="1.63")
        self.step(5, "Tell the arbitrator the rest only after they have settled their own answers. In codes, numbers and labels, "
                     "the readers differ on:\n  X01a: estimate, low, high\n  X01a X01b: label\n  X01a X01c: label")

    def test_a_corrected_analysis_is_compared_too(self):
        self.split(arbitrate=False, pull="unclear", corrected_low="0.85", corrected_high="1.05")
        self.step(5, "the readers differ on:\n  X01a: pull, corrected_low, corrected_high")

    def test_the_same_number_written_differently_is_no_difference(self):
        self.split(arbitrate=False, estimate="0.8", low="0.700", control_risk="0.21")
        self.step(5, "the readers differ on: nothing")
        self.pack.arbitrate()
        self.step(5, "--freeze")

    def test_studies_and_pairs_are_counted_separately(self):
        self.split(estimate="1.40", low="1.20", high="1.63")
        self.settle(("X01a", "material"), ("X01b X01a", "material"), ("X01a X01c", "material"))
        text = self.marks()
        self.assertIn("| Studies materially changed or still disputed | 1 of 7 | At most 1 | Passed |", text)
        self.assertIn("| Pairs materially changed or still disputed | 2 of 5 | At most 1 | Missed |", text)
        self.assertIn("| Readers gave the same pair label | 3 of 5 | At least 5 | Missed |", text)
        self.assertIn("| Same label, on pairs that can compare two methods | 2 of 4 | No pass mark, too few pairs | Shown only |", text)
        self.assertIn("The reading is not yet repeatable, so the next step is to revise the rules. "
                      "Missed: Readers gave the same pair label; Pairs materially changed or still disputed. No clinician", text)

    def test_a_study_one_reader_knew_stays_marked(self):
        self.split(known="yes")
        self.assertIn("| Without studies someone knew before | Shared bias |", self.marks())

    def test_pass_marks_at_the_edge(self):
        def outcome(designs, labels, studies, pairs, abstracts, n=18):
            slots, keys = [f"S{i:02}" for i in range(n)], [(f"S{i:02}", "T") for i in range(n)]
            a = dict(links={s: dict(design="linked") for s in slots}, pairs={k: dict(label="x") for k in keys})
            b = dict(links={s: dict(design="linked" if i < designs else "gap") for i, s in enumerate(slots)},
                     pairs={k: dict(label="x" if i < labels else "y") for i, k in enumerate(keys)})
            weights = dict.fromkeys(slots[:studies], "material") | dict.fromkeys([" ".join(k) for k in keys[:pairs]], "open") | {slots[-1]: "minor"}
            final = a | dict(results={s: dict(access=("none", "abstract")[i % 2] if i < abstracts else "full") for i, s in enumerate(slots)},
                             changes={item: dict(weight=weight) for item, weight in weights.items()})
            return [m[3] for m in pilot.pass_marks((a, b), final, [])[:5]]
        self.assertEqual(outcome(15, 15, 3, 3, 6), ["Passed"] * 5)
        self.assertEqual(outcome(14, 14, 4, 4, 7), ["Missed"] * 5)
        self.assertEqual(outcome(10, 10, 2, 2, 3, n=11), ["Passed"] * 5)
        self.assertEqual(outcome(9, 9, 3, 3, 4, n=11), ["Missed"] * 5)


class Calculators(PackTest):
    def test_the_command_line_prints_each_answer(self):
        for words, answer in ((("--counts", 15, 100, 30, 100), "0.500 (0.287 to 0.870)"), (("--odds", 30, 60, 70, 40), "0.286 (0.159 to 0.513)"),
                              (("--rates", 120, 300, 150, 300), "0.800 (0.629 to 1.017)"), (("--means", 200, 160, 250, 100, 80, 125), "2.000 (1.459 to 2.742)"),
                              (("--to-95", 90, 0.80, 0.70, 0.92), "0.800 (0.682 to 0.945)")):
            with self.subTest(words[0]):
                self.assertEqual(self.command(*words), answer + "\n")

    def test_each_calculator(self):
        def show(numbers):
            return ["%.3f" % v for v in numbers]
        self.assertEqual(show(pilot.from_counts(15, 100, 30, 100)), ["0.500", "0.287", "0.870"])
        self.assertEqual(show(pilot.from_means(200, 160, 250, 100, 80, 125)), ["2.000", "1.459", "2.742"])
        # Checked in R: exp(log(30 * 40 / (60 * 70)) + c(0, -1, 1) * 1.959964 * sqrt(1/30 + 1/60 + 1/70 + 1/40))
        self.assertEqual(show(pilot.from_odds(30, 60, 70, 40)), ["0.286", "0.159", "0.513"])
        self.assertEqual(show(pilot.from_odds(0, 10, 10, 10)), show(pilot.from_odds(0.5, 10.5, 10.5, 10.5)))
        # Checked in R: exp(log((120 / 300) / (150 / 300)) + c(0, -1, 1) * 1.959964 * sqrt(1/120 + 1/150))
        self.assertEqual(show(pilot.from_rates(120, 300, 150, 300)), ["0.800", "0.629", "1.017"])
        # A half added to every cell: 0.5/101 over 10.5/101.
        self.assertEqual(show(pilot.from_counts(0, 100, 10, 100)), ["0.048", "0.003", "0.802"])
        # And if everybody in one group has the event: 10.5/11 over 5.5/11.
        self.assertEqual(show(pilot.from_counts(10, 10, 5, 10)), ["1.909", "1.043", "3.496"])
        self.assertEqual(show(pilot.from_counts(5, 10, 10, 10)), ["0.524", "0.286", "0.959"])
        # The same for rates: 0.5/100 over 10.5/100.
        self.assertEqual(show(pilot.from_rates(0, 100, 10, 100)), ["0.048", "0.003", "0.813"])
        # A 90% interval of 0.80 to 1.25 around 1 widens by 1.959964/1.644854 on the log scale. So does one around 0.80.
        self.assertEqual(show(pilot.to_95(90, 1, 0.80, 1.25)), ["1.000", "0.767", "1.305"])
        self.assertEqual(show(pilot.to_95(90, 0.80, 0.70, 0.92)), ["0.800", "0.682", "0.945"])
        for bad in (lambda: pilot.from_counts(0, 100, 0, 100), lambda: pilot.from_counts(9, 9, 5, 5), lambda: pilot.from_counts(9, 5, 1, 5),
                    lambda: pilot.from_counts(0, 0, 5, 10), lambda: pilot.from_odds(0, 5, 0, 5), lambda: pilot.from_rates(0, 10, 0, 10), lambda: pilot.from_rates(5, 0, 5, 10),
                    lambda: pilot.from_means(1, 2, 3, 1, 1, 1), lambda: pilot.to_95(95, 1, 0, 2)):
            with self.assertRaises(ValueError):
                bad()


class Searching(PackTest):
    def test_a_shared_search_runs_once_and_warnings_are_kept(self):
        asked = []

        def fake(query):
            asked.append(query)
            return dict(count="2", idlist=["30", "4"] if query == "one" else ["30", "7"], querytranslation="read\n as", warninglist=dict(phrasesignored=[], quotedphrasesnotfound=["x"]))
        run = mock.patch.object(sys, "argv", ["search.py", "--root", str(self.pack.root)]), mock.patch.object(search, "run", fake), contextlib.redirect_stdout(io.StringIO())
        with run[0], run[1], run[2]:
            self.fails("Not the time to search", search.main)
            self.pack.recall()
            search.main()
            self.fails("Not the time to search", search.main)
        self.assertEqual(asked, ["one", "two"])
        self.assertEqual(list(pilot.history(self.pack.root)), ["search"])  # locked at once
        self.assertIn("X01\t4\tX01a\nX01\t7\tX01b X01c\nX01\t30\tX01a X01b X01c\n", (self.pack.root / "inputs/to-screen.tsv").read_text())
        self.assertRegex((self.pack.root / "inputs/searches.tsv").read_text(), "\nX01b\ttwo\t.*\t2\tread as\tquotedphrasesnotfound: x\n")
        self.assertEqual(search.warnings({}), "na")

    def test_a_request_limits_the_dates_and_refuses_part_of_an_answer(self):
        def ask(count, *found):
            reply = io.BytesIO(json.dumps(dict(esearchresult=dict(count=count, idlist=list(found)))).encode())
            with mock.patch.object(search.time, "sleep"), mock.patch.object(search.urllib.request, "urlopen", return_value=reply) as opened:
                return search.run("one OR two"), opened.call_args[0][0]
        found, request = ask("2", "30", "4")
        self.assertEqual(found["idlist"], ["30", "4"])
        sent = search.urllib.parse.parse_qs(request.data.decode())
        self.assertEqual(sent["term"], ["(one OR two) AND 1800:2026/12/25[dp] AND 1800:2026/12/24[crdt]"])
        self.assertEqual(sent.keys(), {"db", "retmode", "retmax", "term"})
        self.fails("Got 2 of 3 records", lambda: ask("3", "30", "4"))


class RealProtocol(unittest.TestCase):
    """The pilot's own files say what the arbitrator ruled."""
    def setUp(self):
        self.p = pilot.rules(pilot.HOME)

    def test_ranges(self):
        found = {q: (r["scale"], r["range"], r["other_range"], r["predicted"]) for q, r in self.p["ranges"].items()}
        strict, below = ("risk ratio", "0.90 to 1.11"), "below 1"
        self.assertEqual(found, {"F01": (*strict, "0.80 to 1.25", below), "F02": (*strict, "na", below),
                                 "F03": ("ratio of geometric means", "0.67 to 1.50", "na", "above 1"), "F04": ("direction only", "na", "na", below),
                                 "F05": (*strict, "0.80 to 1.25", below), "F06": ("risk ratio", "0.80 to 1.25", "na", below)})

    def test_study_sizes_quoted_with_the_ranges(self):
        def smallest(risk, low=0.90, high=1.11):
            """People in one study, in two equal groups, whose interval is just narrow enough."""
            return 4 * (1 - risk) / risk * (2 * pilot.Z / math.log(high / low)) ** 2
        for risk, quoted, about in ((0.02, "70,000", 70_000), (0.01, "140,000", 140_000), (0.20, "5,600", 5_600), (0.05, "27,000", 27_000)):
            self.assertAlmostEqual(smallest(risk) / about, 1, delta=0.025)
            self.assertTrue(any(quoted in r["must_say"] for r in self.p["ranges"].values()))

    def test_searches(self):
        original = pilot.index(pilot.read(pilot.HOME / "protocol/search.tsv")[1], "slot")
        self.assertEqual(set(self.p["searches"]), set(original))
        for slot, row in self.p["searches"].items():
            with self.subTest(slot):
                self.assertEqual(row["query"].count("("), row["query"].count(")"))
                self.assertEqual(row["query"].count('"') % 2, 0)
                for word in ("HARMONIE", "VROOM", "NOT ", "[dp]", "[ad]", "United States", "Catalonia", "Galicia", "Canada"):
                    self.assertNotIn(word, row["query"])
        self.assertEqual(self.p["searches"]["F04b"]["query"], self.p["searches"]["F04c"]["query"])

    def test_the_guide_covers_every_column_and_code(self):
        guide = (pilot.HOME / "protocol/READING.md").read_text(encoding="utf-8")
        for kind, names in pilot.FIELDS.items():
            if kind not in ("searches", "to-screen", "to-read"):  # the program writes these
                self.assertEqual([n for n in names.split() if f"`{n}`" not in guide], [], kind)
        self.assertEqual([code for name, codes in pilot.CODES.items() if name != "design" for code in codes.split() if code not in guide], [])
        for heading in ("How a question gets its answer", "Calculators"):  # the report and the guide link to these
            self.assertIn(f"\n## {heading}\n", guide.replace("### ", "## "))
        self.assertIn("\n## Where it stands\n", (pilot.HOME / "README.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
