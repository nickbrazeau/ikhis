"""Standard-library regression and adversarial checks for this six-question snapshot."""
import copy
import csv
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis as model
import rebuild
import source_checks as sources


class Pilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = model.build()
        cls.m = cls.d["metrics"]
        cls.files = rebuild.outputs(cls.d)

    def test_frozen_inputs(self):
        self.assertEqual(model.check_freeze(), "2026-12-25T03:59:50+00:00")
        self.assertEqual(len(model.hashes("inputs/readings.sha256")), 13)
        with patch.object(model, "digest", return_value="changed"), self.assertRaises(ValueError):
            model.check_freeze()

    def test_observation_scope(self):
        self.assertEqual(self.m["total_records"], 160)
        self.assertEqual(self.m["followups"], 11)
        self.assertEqual(self.m["original_hosts"], dict(therapy=18, vaccine=16, none=8,
                         **{"therapy+vaccine": 2, "ex-vivo": 1}))
        used = [v for v in self.d["inventory"].values() if v["use"] == "specified comparison"]
        self.assertEqual(len(used), 24)
        self.assertEqual(self.d["inventory"]["P05-P5"]["role"], "decision")
        self.assertEqual(self.d["inventory"]["P06-H2"]["arm"], "HOST")
        self.assertEqual(self.d["inventory"]["P05-H6"]["imposed"], "none")

    def test_duplicate_or_missing_id(self):
        with self.assertRaises(ValueError):
            model.index([dict(id="P01a")] * 2, "id")
        with self.assertRaises(ValueError):
            model.index([dict(id="P01a")], "id", model.IDS)

    def test_primary_and_controls(self):
        self.assertEqual(self.m["design_counts"], dict(group=5, linked=5, separate=4, gap=1,
                         context=1, unpaired=1, within=1))
        self.assertEqual(self.m["controls"], 5)
        self.assertFalse(any(r["design"] == "linked" for k,r in self.d["comparisons"].items() if k.endswith("a")))
        self.assertEqual(self.m["agreement"], dict(design=17, all=17, order=18, risk=18, analysis=18))
        discordant = [k for k, r in self.d["comparisons"].items() if not r["agreement"]]
        self.assertEqual(discordant, ["P06c"])
        self.assertEqual(self.m["material"], ["P04c"])
        self.assertEqual(self.m["audits"], dict(material=1, minor=5, confirmed=12))
        self.assertEqual(self.m["sensitivity"]["additional_material_rows_to_fail"], 3)
        self.assertEqual(len(self.m["sensitivity"]["annotated"]), 6)

    def test_design_control_cannot_drift(self):
        orig = model.rows
        def bad_control(name, *args):
            data = orig(name, *args)
            if name == "controls":
                data[0]["expected"] = "linked"
            return data
        with patch.object(model, "rows", side_effect=bad_control), self.assertRaisesRegex(ValueError,"control"):
            model.primary(self.d["inventory"])

    def test_causal_claim_needs_more_than_an_association(self):
        with self.assertRaises(ValueError):
            model.validate_code(dict(design="group", order="na", risk="na", analysis="association"))
        row = dict(design="linked", order="before", risk="complete", analysis="mediation")
        with self.assertRaises(ValueError):
            model.validate_code(row)
        # A fully specified synthetic analysis can be represented without unblocking expansion.
        model.validate_code({**row, "assumptions":"example", "estimand":"example",
                             "pathway_review":"example", "effect_locator":"example"})
        self.assertFalse(self.m["causal"])

    def test_no_selection_upgrade(self):
        self.assertFalse(model.prospective(self.d["comparisons"]["P04b"]))
        self.assertFalse(model.prospective(self.d["comparisons"]["P06a"]))
        self.assertTrue(model.prospective(self.d["comparisons"]["P04c"]))
        self.assertEqual(self.m["prospective"], ["P02c", "P04c", "P05c"])
        self.assertEqual(self.m["prospective_dedicated"], [])
        self.assertEqual(self.m["prospective_including_nested"], ["P04c"])
        self.assertEqual(self.m["sensitivity"]["nested_with_verified_risk_sets"], [])
        self.assertEqual(self.m["sensitivity"]["both_challenges"], ["P02c"])

    def test_one_record_one_access_count(self):
        self.assertEqual(sum(self.m["access"].values()),24)
        self.assertEqual(self.m["access"]["abstract"],3)
        self.assertEqual(self.m["limited"],11)
        self.assertEqual(self.m["checks"]["access"],"passed")
        self.assertEqual(self.m["sensitivity"]["access_including_unarchived"],"failed")

    def test_boundaries(self):
        def compute(agreement, n_abstract, n_material):
            e = {i: {"access": "abstract" if i < n_abstract else "article"} for i in range(24)}
            c = {k: {**r, "audit":"material" if i < n_material else "confirmed"}
                 for i,(k,r) in enumerate(self.d["comparisons"].items())}
            return model.metric_gate(c, e, {"design":agreement}, self.d["screening"])[0]
        self.assertEqual(compute(15,8,3)["checks"]["repeatability"], "passed")
        self.assertEqual(compute(15,8,3)["checks"]["access"], "passed")
        self.assertEqual(compute(14,8,3)["checks"]["repeatability"], "failed")
        self.assertEqual(compute(15,8,4)["checks"]["repeatability"], "failed")
        self.assertEqual(compute(15,9,3)["checks"]["access"], "failed")
        self.assertEqual(compute(18,0,0)["decision"], "hold expansion")
        self.assertEqual(self.m["checks"]["clinical"], "unevaluated")

    def test_secondary_coverage(self):
        self.assertEqual((self.m["previous_n"], self.m["proposals"], self.m["parts"]), (39,42,87))
        self.assertEqual(self.m["proposal_agreement"],36)
        self.assertEqual(self.m["flagged"],16)
        parents = [r for r in self.d["parents"] if r["prior"]=="supports"]
        self.assertEqual(len(parents),11)
        self.assertEqual(sum("linked" in r["designs"].split() for r in parents),5)
        self.assertEqual([r["proposal"] for r in self.d["parts"] if r["phase"]!="first"],["P04.6"]*2)

    def test_drop_a_component(self):
        orig = model.rows
        def reduced(name, *args):
            data = orig(name,*args)
            if name == "components":
                return [r for r in data if r["part"] != "toronto"]
            return data
        with patch.object(model,"rows", side_effect=reduced), self.assertRaisesRegex(ValueError,"Dropped"):
            model.continuity(self.d["inventory"], self.d["comparisons"])

    def test_masked_screen(self):
        self.assertEqual((self.m["first_hits"],self.m["search_n"],self.m["search_agreement"]),(35,29,19))
        self.assertEqual((self.m["core_common"],self.m["core_union"],self.m["binary_agreement"]),(4,9,24))
        self.assertEqual(self.m["search_counts"],dict(core=4,linked=2,boundary=4,exclude=12,related=5,unresolved=2))
        repeated = [v["paired_to"] for v in self.d["supplement"].values() if v["status"] == "linked"]
        self.assertEqual(set(repeated),{"P04-H6","P04-H7"})
        self.assertNotIn("32293299", " ".join(v["source"] for v in self.d["evidence"].values()))

    def test_retrieval_is_distinct_from_eligibility(self):
        cases = [("yes", "none", "yes", "priority"),
                 ("yes", "controlled", "none", "priority"),
                 ("yes", "possible", "none", "retrieve to decide"),
                 ("yes", "none", "unclear", "retrieve to decide"),
                 ("unclear", "unclear", "unclear", "retrieve to decide"),
                 ("yes", "none", "none", "set aside"),
                 ("no", "na", "na", "set aside")]
        for scope, response, joint, expected in cases:
            with self.subTest(scope=scope, response=response, joint=joint):
                self.assertEqual(model.triage_action(dict(scope=scope, response=response, joint=joint)), expected)
        for bad in [("no", "controlled", "yes"), ("yes", "na", "none"), ("yes", "none", "absent")]:
            with self.assertRaises(ValueError):
                model.triage_action(dict(zip(("scope", "response", "joint"), bad)))

    def test_calibration_keeps_null_result(self):
        c = self.m["triage"]
        self.assertEqual((c["n"],c["known"],c["either"],c["both"],c["binary"]), (29,6,15,14,28))
        self.assertEqual(c["fields"], dict(scope=29, response=28, joint=29, action=28))
        self.assertEqual(c["missed"], [])
        self.assertEqual(c["missed_if_both"], ["30131801"])
        stored = list(csv.DictReader(io.StringIO(self.files["triage.csv"].decode())))
        self.assertEqual({r["entry"] for r in stored}, set(model.ENTRIES))
        self.assertEqual(len(stored), c["n"])
        known = {r["pmid"] for r in self.d["screening"] if r["status"] in ("core","linked")}
        union = {r["pmid"] for r in stored if r["check_full_text"] == "True"}
        self.assertEqual(len(union), c["either"])
        self.assertTrue(known <= union)
        self.assertEqual([r["pmid"] for r in stored if r["a_action"] != r["b_action"]], ["30131801"])

    def test_calibration_locked_separately(self):
        original = model.digest
        for target in ("triage-lock.json","triage.sha256","triage-a.tsv","TRIAGE.md","screen-reconciliation.tsv"):
            def changed(path):
                return "changed" if path.name == target else original(path)
            with self.subTest(target=target), patch.object(model,"digest",side_effect=changed), self.assertRaises(ValueError):
                model.triage(self.d["screening"])

    def test_dictionary(self):
        phrases = self.d["mappings"]
        self.assertEqual(len(self.d["terms"]),282)
        self.assertEqual(len(self.d["glossary"]),10)
        self.assertEqual(len({(r["source"],r["raised_term"]) for r in phrases}),127)
        self.assertEqual(len({r["raised_term"] for r in phrases}),126)
        self.assertEqual(sum(r["dictionary"] == "provisional" for r in self.d["inventory"].values()),13)

    def test_every_definition_rejects_a_substitution(self):
        self.assertEqual(len(self.d["definitions"]),6)
        for k,r in self.d["definitions"].items():
            with self.subTest(k):
                bad=copy.deepcopy(self.d["inventory"])
                row=bad[r["reject_record"]]
                if r["rule"]=="term":
                    row["term_ids"]+=" "+r["reject_attribute"]
                else:
                    row[r["rule"]] = r["reject_attribute"]
                with self.assertRaisesRegex(ValueError,"substitution"):
                    model.definitions(bad)

    def test_reversed_counts_or_wrong_visit(self):
        self.assertEqual(len(model.arithmetic(self.d)),22)
        for key,field,value in [("P02-P3","estimate","0/386 vs 1/383"),
                                ("P04-H1","denominator","78 vs 71"),
                                ("P03-P8","estimate","0/44 vs 2/26")]:
            data = copy.deepcopy(self.d)
            data["evidence"][key][field] = value
            with self.assertRaisesRegex(ValueError,"Transcription"):
                model.arithmetic(data)

    def test_review_sheet_not_signed(self):
        sheet = list(csv.DictReader(io.StringIO(self.files["clinical-review-template.csv"].decode())))
        self.assertEqual(len(sheet), 34)
        self.assertEqual(len(set(r["id"] for r in sheet)), 34)
        self.assertEqual({r["id"] for r in sheet[:18]}, model.IDS)
        self.assertEqual(len({r["question"] for r in sheet[:18]}), 18)
        for r in sheet:
            self.assertTrue(all(not r[k] for k in ("reviewer","minutes","disposition",*model.FIELDS)))
            links = r["sources"].split()
            self.assertTrue(links and all(model.https(url) for url in links))
            self.assertEqual(len(links),len(set(links)))
        self.assertIn("PMC10716365", next(r["sources"] for r in sheet if r["id"] == "P03c"))
        self.assertIn("PMC1895804", next(r["sources"] for r in sheet if r["id"] == "P01b"))

    def test_integrated_views(self):
        self.assertEqual(self.files, rebuild.outputs(model.build()))
        html = self.files["atlas.html"].decode()
        self.assertNotIn("__DATA__",html)
        self.assertNotIn("__SCRIPT__",html)
        self.assertNotIn("/Users/",html)
        self.assertNotIn("<script src=",html)
        payload = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>',html).group(1))
        self.assertEqual(set(payload["comparisons"]),model.IDS)
        self.assertEqual(len(payload["inventory"]),160)
        self.assertEqual(len(payload["terms"]),292)
        self.assertEqual(len(payload["parents"]),42)
        self.assertEqual(len(payload["evidence"]),24)
        for k in model.IDS:
            self.assertIn("#### "+k+" ·",self.files["QUESTIONS.md"].decode())
        for k in self.d["evidence"]:
            self.assertIn("## "+k+"\n",self.files["EVIDENCE.md"].decode())

    def test_clean_copy_and_stale_output_detection(self):
        import shutil
        with tempfile.TemporaryDirectory() as staging:
            dest=Path(staging)/"research/pilot-v2"
            dest.mkdir(parents=True)
            for folder in ("protocol","inputs","tools"):
                shutil.copytree(model.ROOT / folder,dest / folder,ignore=shutil.ignore_patterns("__pycache__"))
            for filename in json.loads((dest/"protocol/lock.json").read_text())["sha256"]:
                if filename.startswith("../pilot/"):
                    (dest/filename).parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(model.ROOT/filename,dest/filename)
            cmd=[sys.executable,"-I",str(dest/"tools/rebuild.py")]
            def run(*args):
                return subprocess.run(cmd+list(args),cwd=staging,text=True,capture_output=True,timeout=45)
            create=run("--write")
            self.assertEqual(create.returncode,0,create.stderr)
            self.assertFalse((dest.parent/"pilot/.cache").exists())
            for name,content in self.files.items():
                self.assertEqual((dest/"results"/name).read_bytes(), content, name)
            self.assertEqual(run().returncode,0)
            (dest/"results/evidence.csv").write_text("changed\n")
            self.assertIn("Stale",run().stderr)
            (dest/"inputs/reader-a.tsv").write_text("edited\n")
            self.assertIn("Frozen input",run("--write").stderr)
            self.assertEqual((dest/"results/evidence.csv").read_text(),"changed\n")

    @unittest.skipUnless((sources.CACHE/"sources/NCT01610414/record.json").exists(),"local registries absent")
    def test_registry_guards_visit_and_arm_order(self):
        rec={k:json.loads((sources.CACHE/path).read_text())["resultsSection"] for k,path in sources.registry_files().items()}
        sources.check_registry(rec)
        groups=rec["NCT02497469"]["adverseEventsModule"]["eventGroups"]
        groups.reverse()
        sources.check_registry(rec)
        old=groups[0]["title"]
        groups[0]["title"]="Unexpected arm"
        with self.assertRaisesRegex(ValueError,"arm"):
            sources.check_registry(rec)
        groups[0]["title"]=old
        month=sources.one(rec["NCT01610414"]["outcomeMeasuresModule"]["outcomeMeasures"][4]["classes"],
                          "title","Anti-gE, Month 2")
        month["denoms"][0]["counts"][0]["value"]="78"
        with self.assertRaisesRegex(ValueError,"month 2 cohort"):
            sources.check_registry(rec)


if __name__ == "__main__":
    unittest.main()
