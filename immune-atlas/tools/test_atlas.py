"""Run from any directory with python3 -I path/to/test_atlas.py."""

import copy
import hashlib
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import check_binding_pairs as binding  # noqa: E402
import check_cell_workbooks as workbooks  # noqa: E402


class AtlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build.validate(build.collection())
        cls.markdown = build.markdown(cls.data)
        cls.obs = build.index(cls.data["observations"])
        cls.entries = build.index(cls.data["entries"])
        cls.sources = build.index(cls.data["studies"])
        cls.terms = build.index(cls.data["terms"])

    @unittest.skipUnless(sys.version_info >= (3, 11), "TOML parsing requires Python 3.11")
    def test_project_instructions_name_the_reviewers_source_file(self):
        import tomllib

        project = build.ROOT.parent
        brief = Path(".codex/agents/atlas_steward.toml")
        instructions = build.read(project / "AGENTS.md")
        self.assertIn("](" + brief.as_posix() + ")", instructions)
        with (project / brief).open("rb") as source:
            role = tomllib.load(source)
        self.assertEqual(role["name"], brief.stem)
        self.assertIn("read-only", role["developer_instructions"].lower())
        self.assertTrue(role["description"].strip())

    def test_standalone_host_results_have_a_family_without_claiming_a_clinical_pair(self):
        comparisons = self.data["network"]["experiments"]
        measured = {r["observation"] for x in comparisons for r in x["results"]}
        questions = {k for q in self.entries.values() for k in q["observations"]}
        self.assertEqual(measured | questions, self.obs.keys())
        self.assertEqual((len(measured - questions), len(measured & questions)), (880, 110))
        self.assertEqual({self.obs[k]["arm"] for k in measured - questions}, {"HOST"})
        for f in self.data["families"]:
            k = f["id"]
            results = build.family_results(k, self.data)
            expected = {i for q in self.entries.values() if q["family"] == k for i in q["observations"]}
            expected.update(r["observation"] for x in comparisons if x["family"] == k for r in x["results"])
            self.assertEqual(results, expected)

    def test_experimental_coverage_uses_unique_reports_and_measured_links(self):
        rows = self.data["experiment_coverage"]
        self.assertEqual([row["family"] for row in rows[:-1]], [f["id"] for f in self.data["families"]])
        self.assertEqual(rows[-1], dict(family="", comparisons=687, controlled=549, unclear=140,
                                        results=990, standalone=880, reports=429, marked=835))
        self.assertGreater(sum(r["reports"] for r in rows[:-1]), rows[-1]["reports"])
        self.assertGreater(sum(r["marked"] for r in rows[:-1]), rows[-1]["marked"])
        self.assertIn("| All distinct | 687 | 549 | 140 | 990 | 429 | 835 |", self.markdown["COVERAGE.md"])
        self.assertIn("zero frequencies", self.obs["booster-memory-b"]["uncertainty"])
        self.assertIn("single activation condition", self.obs["ipex-suppression"]["qualification"])

    def test_path_pairs_have_exact_result_and_step_addresses(self):
        guide = self.markdown["EXPERIMENTS.md"]
        net = self.data["network"]
        for r in build.experiments.path_readings(net):
            url = (f"index.html#compare/{r['first']},{r['second']}?link={r['source']}~{r['target']}"
                   f"&step={r['id']}/{r['step']}")
            self.assertIn(f"[{build.md(r['question'])}]({url}) | {build.md(r['reading'])}", guide)
        self.assertIn("42 of 42 distinct steps", self.markdown["COVERAGE.md"])
        self.assertIn("429 source records", guide)

    def test_cell_directory_preserves_controls_and_cross_report_comparisons(self):
        guide = self.markdown["CELLS.md"]
        for pair, r in self.data["cell_evidence"]["links"].items():
            url = f"view=links&pick={r['cell']}&via={r['function']}&result={r['example']}"
            self.assertIn(url, guide)
            if gap := r["gap"]:
                self.assertIn(build.md(gap["note"]), guide)
                for k in ("example", "focus"):
                    self.assertIn("EVIDENCE.md#" + gap[k], guide)
            for c in r["comparisons"] + r["related"]:
                self.assertIn(f"index.html#compare/{c['first']},{c['second']}?link={pair}", guide)
                self.assertIn(build.md(c["note"]), guide)
                self.assertIn(build.md(c["sampling"]), guide)
        self.assertIn("221 of 227 measured links have a control", guide)
        self.assertEqual(self.obs["exercise-crossover-mono"]["study"], self.obs["exercise-crossover-t"]["study"])
        self.assertIn("P = 0.071", self.obs["exercise-crossover-mono"]["uncertainty"])
        self.assertIn("CD107a", self.obs["decidua-metabolism-cd107"]["qualification"])
        results = {r["observation"]: r["direction"] for x in self.data["network"]["experiments"]
                   for r in x["results"]}
        for oid in ["th9-il-23-release", "exercise-crossover-t", "naive-primed-il10", "il10-annexin",
                    "decidua-metabolism-cd107"]:
            self.assertEqual(results[oid], "No clear difference")
        self.assertEqual(results["decidua-rapamycin-cd107"], "Lower")
        self.assertEqual(results["tt-recall-tcm"], "Response detected")

    def test_cell_review_preserves_sampling_and_access(self):
        tissue = self.obs["intestine-integrity-output"]
        output = self.obs["intestine-iga-amount"]
        self.assertEqual(tissue["study"], output["study"])
        self.assertIn("five donors", tissue["denominator"])
        self.assertIn("Eight experiments from four donors", output["denominator"])
        self.assertIn("Figure 3A", tissue["locator"])
        self.assertIn("Figure 2B", output["locator"])
        self.assertNotEqual(tissue["context"]["readout"], output["context"]["readout"])
        self.assertIn("day 20", tissue["estimate"])
        self.assertIn("20–30 ng", output["estimate"])
        for field in ("studies", "observations"):
            rows = self.data[field]
            bad = dict(self.data, **{field: [dict(rows[0], access="Abstract only"), *rows[1:]]})
            with self.assertRaisesRegex(ValueError, "abstract-only access"):
                build.validate(bad)

    def test_binding_pair_check_rejects_crossed_samples_and_respects_censoring(self):
        row = dict(publish_analyte="GT8", Specimen_Type="FNA", weeks_post=3, is_vrc01_class=False,
                   is_igl=False, cellid="a", PubID="one", KD_fix=binding.LIMIT)
        pool = [row, dict(row, cellid="b", KD_fix=1e-6), dict(row, cellid="c", PubID="two")]
        refs = [dict(item, is_igl=True, KD_fix=binding.LIMIT) for item in pool[:2]]
        groups, total, matched = binding.summarize(pool, refs)
        self.assertEqual((total, matched), (2, 1))
        self.assertEqual(groups[3, False], (3, 2, 2, 1, 1, 0, 1, 0, 1, 2))
        self.assertEqual(groups[11, True], (0,) * 10)
        for field, value in (("PubID", "two"), ("weeks_post", 11), ("is_vrc01_class", True),
                             ("KD_fix", float("nan")), ("KD_fix", -1), ("cellid", "missing")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                binding.summarize(pool, [dict(refs[0], **{field: value})])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            binding.summarize(pool + [row], refs)
        for key in ("node-kd-class", "node-kd-other", "node-kd-late"):
            self.assertIn("16 of the 88 node measurements from 16 participants", self.obs[key]["denominator"])
            self.assertIn("16 pairs came from 11 participants", self.obs[key]["denominator"])

    def test_cell_workbooks_match_ids_and_use_within_donor_differences(self):
        header = ("Phenotype day 0", "Phenotype day 7", "Value", "DonorID", "Condition", "Division")
        row = ("Tcm", "Tcm", 24, "A", "IL15 NA", "div")
        records = workbooks.retention([header, row, row, (*row[:-1], "other")])
        self.assertEqual(records["Tcm", "IL15 NA"], {"A": 24})
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            workbooks.retention([header, row, ("Tcm", "Tcm", 25, *row[3:])])
        with self.assertRaisesRegex(ValueError, "No donor IDs"):
            workbooks.paired({"A": 5}, {"B": 11})
        # Median of differences is five, while the difference of medians is one.
        self.assertEqual(workbooks.paired({"A": 6, "B": 7, "C": 25, "D": 99},
                                          {"A": 1, "B": 24, "C": 6, "E": 2}), (3, 7, 6, 5))
        self.assertIn("12.00 percentage points", self.obs["retention-il7-high"]["estimate"])
        self.assertIn("2 donor IDs", self.obs["retention-tcr-high"]["denominator"])
        self.assertIn("Two recorded percentages", self.obs["cd4-inhibitor-caspase"]["denominator"])

    def test_host_examples_keep_the_analysis_population_and_readout_distinct(self):
        assigned, treated = (self.obs[k] for k in ("cord-expanded-anc", "cord-expanded-treated"))
        self.assertEqual(assigned["study"], treated["study"])
        self.assertNotEqual(assigned["source"], treated["source"])
        self.assertIn("62 vs 63 assigned", assigned["denominator"])
        self.assertIn("52 omidubicel and 56 standard", treated["denominator"])
        self.assertIn("48 versus 48", self.obs["arterial-3m-il6"]["denominator"])
        self.assertIn("13 versus 14", self.obs["arterial-12m-il6"]["denominator"])
        self.assertIn("13 clonal lineages from two participants", self.obs["node-all-lineages"]["denominator"])
        self.assertIn("0.2123", self.obs["node-all-lineages"]["uncertainty"])
        self.assertIn("Two of three", self.obs["mart-perforin"]["denominator"])
        self.assertIn("Three healthy donors", self.obs["mart-damage"]["denominator"])
        for k in ("foot-division", "foot-closure"):
            self.assertIn("One selected fibroblast strain", self.obs[k]["denominator"])
        self.assertEqual(self.obs["df-il2-share"]["study"], self.obs["df-il2-count"]["study"])
        self.assertNotEqual(self.obs["df-il2-share"]["role"], self.obs["df-il2-count"]["role"])

    def test_experimental_examples_preserve_shared_groups_and_subset_denominators(self):
        o = self.obs
        self.assertEqual(o["menc-crm-tt"]["study"], o["menc-tt-control"]["study"])
        self.assertIn("57 versus 34 children", o["menc-crm-tt"]["denominator"])
        self.assertIn("34 versus 21 children", o["menc-tt-control"]["denominator"])
        self.assertIn("Six adults", o["flu-clone-count"]["denominator"])
        self.assertEqual(self.data["plots"]["flu-clone-count"]["values"], ["27", "12", "5", "3", "3", "2"])
        self.assertIn("1.05%", o["flu-largest"]["estimate"])
        self.assertIn("0.78%", o["flu-largest"]["estimate"])
        self.assertIn("cells assigned to expanding clones", o["flu-clone-states"]["denominator"])
        self.assertEqual(o["fhl-lysis"]["study"], o["fhl-granules"]["study"])
        self.assertIn("24 controls", o["fhl-lysis"]["denominator"])
        self.assertIn("four healthy controls", o["fhl-granules"]["denominator"])
        self.assertIn("Control SD 1.15", o["fhl-granules"]["uncertainty"])
        self.assertIn("46 older and 20", o["priming-age"]["denominator"])
        self.assertIn("representative panel", o["priming-subsets"]["denominator"])

    def test_experiment_guide_traces_every_result_to_its_source_and_map(self):
        guide = self.markdown["EXPERIMENTS.md"]
        ledger = self.markdown["EVIDENCE.md"]
        for x in self.data["network"]["experiments"]:
            body = guide.split(build.anchor(x["id"])+"\n### ", 1)[1].split('<a id="', 1)[0]
            self.assertIn("index.html#network/experiment/"+x["id"], body)
            for field in ("change", "reference"):
                self.assertIn(build.md(x[field]), body)
            for r in x["results"]:
                k = r["observation"]
                o = self.obs[k]
                self.assertIn(f"**{r['direction']}** · " + build.link("EVIDENCE.md", k, o["outcome"]), body)
                self.assertIn("SOURCES.md#"+o["source"].lower(), body)
                for name in ("estimate", "uncertainty", "denominator", "locator", "qualification"):
                    self.assertIn(build.md(o[name]), body)
                record = ledger.split(build.anchor(k)+"\n", 1)[1].split('<a id="', 1)[0]
                self.assertIn("EXPERIMENTS.md#"+x["id"], record)
            for b in x["links"]:
                self.assertIn("index.html#network/"+b["source"]+"~"+b["target"], body)
                self.assertIn(build.md(b["scope"]), body)

    def test_committed_edition_matches_inputs(self):
        for name, content in {**self.markdown, "index.html": build.offline(self.data)}.items():
            with self.subTest(name=name):
                self.assertTrue((build.ROOT / name).read_bytes() == content.encode(), name)

    def test_offline_catalog_and_no_remote_assets(self):
        page = build.offline(self.data)
        encoded = page.split('id="data">', 1)[1].split("</script>", 1)[0]
        self.assertEqual(json.loads(encoded), self.data)
        self.assertNotRegex(page, r"<(?:script|link|img)\b[^>]+(?:src|href)=")
        self.assertNotIn("fetch(", page)

    def test_html_text_is_data(self):
        example = copy.deepcopy(self.data)
        example["terms"][0]["definition"] = "</script><script>alert(1)</script>"
        page = build.offline(example)
        self.assertEqual(page.count("</script>"), 2)
        self.assertNotIn("</script><script>alert", page)

    def test_all_markdown_references_resolve(self):
        anchors = {"README.md": set(re.findall(
            r'<a id="([^"]+)"></a>', build.read(build.ROOT / "README.md")))}
        pages = dict(self.markdown)
        pages["FAMILIES.md"] = build.read(build.ROOT / "FAMILIES.md")
        for name, content in pages.items():
            matches = re.findall(r'<a id="([^"]+)"></a>', content)
            self.assertEqual(len(set(matches)), len(matches))
            anchors[name] = set(matches)
        for name, content in pages.items():
            for filename, anchor in re.findall(r"\]\(([A-Z_]*\.md|)#([a-z0-9.-]+)\)", content):
                self.assertIn(anchor, anchors[filename or name])
            for path in re.findall(r"\]\((?!https?:|#)([^#)]+)(?:#[^)]*)?\)", content):
                self.assertTrue((build.ROOT / path).is_file(), path)

    def test_family_review_and_function_gaps_are_navigable(self):
        review = build.read(build.ROOT / "FAMILIES.md")
        self.assertEqual(re.findall(r"^\| \[(F\d+) · ", review, re.M),
                         [f["id"] for f in self.data["families"]])
        experiments = build.index(self.data["network"]["experiments"])
        examples = re.findall(r"index.html#network/experiment/([\w-]+)", review)
        self.assertEqual({experiments[k]["family"] for k in examples}, set(build.index(self.data["families"])))
        keys = re.findall(r"index.html#network/(fn\.[\w-]+)\)", self.markdown["COVERAGE.md"])
        self.assertEqual(Counter(keys), Counter(t["id"] for t in self.terms.values() if t["type"] == "function"))
        for t in self.terms.values():
            if "gap" in t:
                self.assertIn(t["gap"]["reason"], self.markdown["COVERAGE.md"])
                self.assertIn(t["id"], self.entries[t["gap"]["question"]]["terms"])
        self.assertIn(build.anchor("fn.limit-injury"), self.markdown["DICTIONARY.md"])
        self.assertEqual(self.terms["fn.release-mediators"]["previous"]["parent"], "F04")
        self.assertEqual(self.terms["fn.release-mediators"]["parent"], "F13")
        self.assertIn("Hepatocytes", self.terms["site.liver"]["definition"])
        partial = copy.deepcopy(self.data["terms"])
        note = build.index(partial)["fn.select-thymus"]["measurement"]
        note["question"] = "platelets"
        with self.assertRaisesRegex(ValueError, "original question"):
            build.validate(dict(self.data, terms=partial))
        note.update(question="thymic-selection", experiment="blood-spot-output")
        with self.assertRaisesRegex(ValueError, "No input or response"):
            build.validate(dict(self.data, terms=partial))

    def test_experimental_review_preserves_the_previous_denominators(self):
        path = build.ROOT / "data" / "experimental_baseline.json"
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         "a48116fe5807b614ed90b2a9c870263d3cdeeac09f2bc4358a58044be598b74d")
        old = json.loads(path.read_bytes())
        review = self.data["experimental_review"]
        rows = review["links"]
        self.assertEqual(set(rows), set(old["arrows"]) | set(old["steps"]))
        self.assertEqual(review["functions"], old["functions"])
        self.assertEqual(len(review["functions"]), 6)
        page = self.markdown["EXPERIMENTAL_REVIEW.md"]
        by_family = re.findall(r"^\| \[(F\d+) · [^\n]+?\) \|" + r" (\d+) \|" * 7, page, re.M)
        self.assertEqual([r[0] for r in by_family], [f["id"] for f in self.data["families"]])
        self.assertEqual([sum(int(r[i]) for r in by_family) for i in range(1, 8)],
                         [257, 125, 254, 22, 279, 127, 149])
        for fid, *numbers in by_family:
            original, before, now, added, total, varied, measured = map(int, numbers)
            self.assertEqual(original + added, total, fid)
            self.assertEqual(now + added, varied + measured, fid)
            self.assertLessEqual(now, original, fid)
            self.assertGreater(now, before, fid)
        for k, prior in old["functions"].items():
            note = self.terms[k]["measurement"]
            self.assertIn(build.md(prior["reason"]), page)
            self.assertIn(build.md(note["reason"]), page)
            self.assertIn(build.md(note["reason"]), self.markdown["DICTIONARY.md"])
            self.assertEqual(note["question"], prior["question"])
        for what, key in [("arrows", "arrow"), ("steps", "step")]:
            self.assertEqual({k: r["was"] for k, r in rows.items() if r[key]}, old[what])
        self.assertEqual(Counter(r["now"] for r in rows.values() if r["arrow"]),
                         {"controlled input": 113, "controlled response": 141, "other design": 3})
        for prior, counts in {"unmapped": (30, 34, 3), "related only": (16, 26, 0),
                              "other design": (7, 16, 0)}.items():
            current = Counter(r["now"] for r in rows.values() if r["arrow"] and r["was"] == prior)
            self.assertEqual(tuple(current[v] for v in ("controlled input", "controlled response", "other design")),
                             counts, prior)
        comparisons = build.index(self.data["network"]["experiments"])
        for k, r in rows.items():
            x = comparisons[r["example"]]
            b = next(b for b in x["links"] if k == b["source"] + "~" + b["target"])
            self.assertIn(b["fit"], ("Input varied", "Response measured"))
            self.assertEqual(x["group"] == "Controlled", r["now"].startswith("controlled"), k)
            if r["was"].startswith("controlled"):
                expected = "controlled input" if k == "cell.langerhans~cell.t" else r["was"]
                self.assertEqual(r["now"], expected, k)
            if r["arrow"] or not r["was"].startswith("controlled"):
                self.assertIn("index.html#network/" + k + ")", page)
                self.assertIn(build.md(b["scope"]), page)
        # A link cannot disappear or change class by editing the derived table alone.
        incomplete = copy.deepcopy(old)
        incomplete["arrows"].popitem()
        with self.assertRaisesRegex(ValueError, "every arrow"):
            build.experiments.review(self.data["network"], incomplete, self.obs, {})
        stale = copy.deepcopy(review)
        stale["links"]["site.hypothalamus~fn.fever"]["now"] = "controlled input"
        with self.assertRaisesRegex(ValueError, "Stale experimental review"):
            build.validate(dict(self.data, experimental_review=stale))

    def test_access_refers_to_the_endpoints_on_each_arrow(self):
        data = self.data
        links = data["experimental_review"]["links"]
        arrows = {k: row for k, row in links.items() if row["arrow"]}
        self.assertEqual({k for k, row in arrows.items() if row["access"] == ["Abstract"]},
                         set())
        self.assertEqual({k for k, r in arrows.items() if r["limited"]},
                         {"mol.pge2~site.hypothalamus", "site.hypothalamus~fn.fever"})
        fever = arrows["site.hypothalamus~fn.fever"]
        self.assertEqual(fever["access"], ["Abstract", "Article results and figures"])
        self.assertEqual(fever["current_access"], ["Abstract"])
        self.assertEqual(fever["example"], "fever-with-imaging")
        self.assertEqual(arrows["mol.pge2~site.hypothalamus"]["access"], ["Abstract and secondary review"])
        bindings = build.experiments.by_link(data["network"])
        for k, row in links.items():
            pair = tuple(k.split("~"))
            access = {self.obs[oid]["access"] for _, b in bindings[pair] if b["fit"] != "Related readout"
                      for oid in b["observations"]}
            self.assertEqual(row["access"], sorted(access), k)
            role = {"controlled input": "Input varied", "controlled response": "Response measured"}.get(row["now"])
            current = {self.obs[oid]["access"] for x, b in bindings[pair]
                       if x["group"] == "Controlled" and b["fit"] == role
                       for oid in b["observations"]} if role else access
            self.assertEqual(row["current_access"], sorted(current), k)
            self.assertEqual(row["limited"], bool(current) and all(
                item.startswith("Abstract") or "excerpt" in item for item in current), k)
        # New primary material must be accessible from the example when it fits
        # the same category as an earlier abstract. Earlier studies stay on file.
        for pair, example in [("site.marrow~site.thymus", "marrow-thymus-origin"),
                              ("mol.sele~fn.recruit-cells-into-tissue", "adhesion-and-crossing"),
                              ("fn.thymic-output~fn.rebuild-lymphocytes", "recovery-and-output"),
                              ("fn.activate-complement~fn.trigger-inflammation", "complement-biopsy")]:
            self.assertFalse(links[pair]["limited"])
            self.assertIn("Abstract", links[pair]["access"])
            self.assertEqual(links[pair]["example"], example)

    def test_measurement_denominators_and_nulls_remain_distinct(self):
        table = build.index(self.data["network"]["experiments"])
        self.assertEqual({r["observation"]: r["direction"] for r in table["recovery-and-output"]["results"]},
                         {"recovery-circles": "Inconclusive", "recovery-scan": "Higher", "recovery-naive": "Higher"})
        self.assertIn("Four of 11", self.obs["recovery-circles"]["denominator"])
        self.assertIn("Eight of 11", self.obs["recovery-naive"]["denominator"])
        self.assertIn("Table II covers eight", self.obs["complement-biopsy"]["denominator"])
        self.assertIn("76.5%", self.obs["iron-heme-share"]["estimate"])
        self.assertIn("single", self.obs["iron-heme-share"]["uncertainty"])
        self.assertEqual(table["iron-into-heme"]["links"][0]["observations"], ["iron-heme-share"])
        self.assertIn("CL2/6", self.obs["selectin-attachment"]["contrast"])
        self.assertIn("among adherent", self.obs["selectin-crossing"]["outcome"])
        self.assertIn("without showing", self.obs["plasmablast-secretion"]["uncertainty"])
        self.assertEqual(table["ferritin-synthesis"]["design"], "Parallel conditions")

    def test_open_questions_follow_exactly_the_uncontrolled_arrows(self):
        questions = build.curated("experimental_questions")
        links = self.data["experimental_review"]["links"]
        self.assertEqual({k: r["open_question"] for k, r in links.items() if r["open_question"]}, questions)
        self.assertEqual(questions.keys(), {k for k, r in links.items() if r["arrow"] and r["now"] == "other design"})
        page = self.markdown["EXPERIMENTAL_REVIEW.md"]
        for q in questions.values():
            self.assertIn(build.md(q), page)
        baseline = build.curated("experimental_baseline")
        questions.pop("site.marrow~site.thymus")
        with self.assertRaisesRegex(ValueError, "open question"):
            build.experiments.review(self.data["network"], baseline, self.obs, questions)
        questions["site.hypothalamus~fn.fever"] = "Wrong link?"
        with self.assertRaisesRegex(ValueError, "open question"):
            build.experiments.review(self.data["network"], baseline, self.obs, questions)

    def test_related_readouts_cannot_supply_a_missing_control(self):
        net = self.data["network"]
        support = build.experiments.by_link(net)
        items = support["fn.limit-damage", "fn.disease-tolerance"]
        self.assertEqual({x["id"] for x, b in items if x["group"] == "Controlled"},
                         {"falciparum-kidney", "knowlesi-kidney"})
        self.assertTrue(all(b["fit"] == "Related readout" for x, b in items if x["group"] == "Controlled"))
        self.assertEqual(build.experiments.link_class(items), "other design")
        self.assertEqual(build.experiments.link_class([(x, b) for x, b in items if x["group"] == "Controlled"]),
                         "related only")
        self.assertEqual(build.experiments.link_class([]), "unmapped")
        # The controls for crossing with thymic stroma used fetal liver precursors.
        # Marrow was a different panel and cannot be attached to those controls.
        origin = support["site.marrow", "site.thymus"]
        self.assertEqual(build.experiments.link_class(origin), "other design")
        watson = {"precursor-sources", "thymic-stroma-crossing"}
        self.assertEqual({x["id"]: b["fit"] for x, b in origin if x["id"] in watson},
                         {k: "Related readout" for k in watson})
        self.assertIn("fetal liver", self.obs["stroma-precursor-crossing"]["qualification"])
        self.assertNotIn("site.marrow", self.obs["stroma-precursor-crossing"]["terms"])
        selected = support["fn.select-thymus", "fn.self-tolerance"]
        self.assertEqual(build.experiments.link_class(selected), "controlled response")
        self.assertEqual([(x["id"], b["observations"]) for x, b in selected if x["group"] == "Controlled"],
                         [("thymus-self-response", ["thymus-self-lysis"])])
        self.assertIn("A27L", self.obs["self-binding-thymus"]["qualification"])
        self.assertIn("Nine HLA-A2-positive", self.obs["self-binding-thymus"]["denominator"])
        self.assertIn("One thymus donor", self.obs["thymus-self-lysis"]["denominator"])
        self.assertIn("natural", self.obs["thymus-self-lysis"]["contrast"])
        self.assertEqual(self.obs["thymus-self-lysis"]["study"], self.obs["self-binding-thymus"]["study"])
        cleavage = support["fn.engulf", "fn.process"]
        self.assertEqual(build.experiments.link_class(cleavage), "controlled response")
        self.assertEqual(build.experiments.link_class([(x, b) for x, b in cleavage
                                                       if x["id"] != "lung-protein-cleavage"]), "other design")
        self.assertEqual(build.experiments.link_class(support["fn.acute-phase", "mol.ferritin"]),
                         "controlled response")
        self.assertEqual(build.index(net["experiments"])["rescue-iron"]["results"],
                         [dict(observation=k, direction="No clear difference")
                          for k in ("rescue-ferritin", "rescue-hepcidin")])

    def test_cell_subsets_and_dose_comparisons_keep_their_references(self):
        table = build.index(self.data["network"]["experiments"])
        def directions(k):
            return {r["observation"]: r["direction"] for r in table[k]["results"]}

        # Detecting a receptor class and measuring its share among positives
        # have different denominators even in the same lymph-node study.
        for week, total, higher, lower, p, subset in (
                (3, 16, 10, 6, "0.2269", "node-share-first"),
                (11, 14, 8, 3, "0.0640", "node-share-second")):
            for group, count, direction in [("higher", higher, "Higher"), ("lower", lower, "No clear difference")]:
                k = f"node-class-{group}-{week}"
                self.assertIn(f"{count} of {total}", self.obs[k]["estimate"])
                self.assertIn("0 of 6", self.obs[k]["estimate"])
                self.assertEqual(directions("node-receptor-class")[k], direction)
                self.assertIn(p, self.obs[k]["uncertainty"])
            self.assertEqual(directions("node-class-share")[subset], "No clear difference")
        self.assertIn("Six participants", self.obs["node-share-first"]["denominator"])
        self.assertIn("Three participants", self.obs["node-share-second"]["denominator"])
        self.assertEqual(directions("baff-survival"), {"baff-earliest": "Lower", "baff-survival": "Higher"})
        self.assertIn("2.5 days", self.obs["baff-survival"]["window"])
        self.assertEqual(directions("early-baff-viability"), {"baff-day-one": "No clear difference"})
        self.assertEqual(directions("switch-classes-rna")["switch-rna-iga"], "No clear difference")
        self.assertEqual(directions("switch-classes-rna")["switch-rna-igg"], "Higher")

    def test_tissue_assays_do_not_promote_nearby_links(self):
        table = build.index(self.data["network"]["experiments"])
        nasal = table["nasal-resolution"]
        self.assertEqual(nasal["design"], "Randomized groups")
        self.assertEqual([b["observations"] for b in nasal["links"] if b["target"] == "fn.resolve-inflammation"],
                         [["nasal-apoptotic"]])
        self.assertIn("No apoptotic eosinophils", self.obs["nasal-apoptotic"]["estimate"])
        self.assertIn("ten receiving budesonide and eleven", self.obs["nasal-apoptotic"]["denominator"])
        self.assertIn("Figure 3A", self.obs["nasal-apoptotic"]["qualification"])
        lining = self.obs["nasal-tissue-lining"]
        self.assertIn("per 0.1 mm on the plotted axis", lining["estimate"])
        self.assertNotIn("basement membrane", lining["estimate"])
        self.assertIn("length", lining["qualification"])
        self.assertIn("0.1 mm²", lining["qualification"])
        self.assertEqual([r["direction"] for r in nasal["results"]],
                         ["No response detected", "Lower", "No clear difference", "Lower"])
        self.assertIn("rat liver control", self.obs["liver-complex-capture"]["qualification"])
        self.assertEqual({b["target"]: b["fit"] for b in table["fibroblast-repair"]["links"]},
                         {"fn.close": "Response measured", "fn.resolve-inflammation": "Related readout",
                          "fn.replace-loss": "Related readout"})
        self.assertIn("Four independent biological", self.obs["lymphatic-crossing"]["denominator"])
        self.assertIn("six technical", self.obs["lymphatic-crossing"]["denominator"])
        for k, n in [("lung-collagen-cleavage", "Five"), ("lung-albumin-cleavage", "Four")]:
            self.assertIn(n + " donor points", self.obs[k]["denominator"])
        self.assertEqual(self.obs["thymus-specific-output"]["study"], self.obs["thymus-ixazomib"]["study"])
        self.assertIn("Three donors", self.obs["thymus-specific-output"]["denominator"])
        self.assertIn("none to its three-donor", self.obs["thymus-ixazomib"]["denominator"])
        self.assertIn("90% of visits", self.obs["haldar-sputum"]["denominator"])
        self.assertNotIn("90% of visits", self.obs["haldar-blood"]["denominator"])
        self.assertIn("neutrophil", self.sources["19264686"]["notice"])
        self.assertEqual(self.sources["19264686"]["notice_url"], "https://doi.org/10.1056/NEJMx110005")

    def test_published_meeting_abstract_does_not_supply_a_regional_control(self):
        table = build.index(self.data["network"]["experiments"])
        fever = table["fever-with-imaging"]
        self.assertEqual((fever["design"], fever["group"]), ("Placebo control", "Controlled"))
        self.assertEqual([b["fit"] for b in fever["links"]], ["Response measured"])
        self.assertIn("no separate hypothalamic estimate", self.obs["pet-fever"]["qualification"])
        k = self.obs["pet-fever"]["source"]
        self.assertEqual(k, "PII-S0197458004817810")
        self.assertEqual(self.sources[k]["access"], "Abstract")
        # The page in the archive also contains a different abstract.
        bad = copy.deepcopy(self.data["studies"])
        build.index(bad)[k]["doi"] = "10.1016/s0197-4580(04)81783-4"
        with self.assertRaisesRegex(ValueError, "meeting abstract"):
            build.validate(dict(self.data, studies=bad))

    def test_repeat_pairs_and_assay_only_readings_are_visible(self):
        counts = Counter((r["focus"]["host"], r["focus"]["clinical"]) for r in self.entries.values())
        repeated = set()
        for k, q in self.entries.items():
            pair = (q["focus"]["host"], q["focus"]["clinical"])
            self.assertEqual("paired_with" in q, counts[pair] > 1, k)
            if "paired_with" in q:
                repeated.add(k)
                self.assertEqual(self.entries[q["paired_with"]]["paired_with"], k)
            if "scope_note" in q:
                self.assertEqual(q["family"], "F10")
                self.assertIn(q["scope_note"], self.markdown["ATLAS.md"])
        self.assertEqual(repeated, {"replacement", "replacement-endpoints", "clinical-recovery", "post-illness-selection"})
        self.assertEqual({k for k, v in self.entries.items() if v.get("scope_note")},
                         {"screening-context", "tb-retesting", "mycobacterial-records", "tb-ascertainment",
                          "tb-immune-followup", "tb-diagnosis"})
        self.assertIn("fn.recall-t", self.obs["improve-cells"]["terms"])
        for oid in ("baff-pps", "baff-breadth"):
            self.assertIn("read.breadth", self.obs[oid]["terms"])
            self.assertNotIn("fn.memory-breadth", self.obs[oid]["terms"])

    def test_experimental_arms_preserve_comparators_and_discrepancies(self):
        xs = build.index(self.data["network"]["experiments"])
        self.assertEqual(xs["track-motion"]["group"], "Controlled")
        self.assertEqual(xs["motion-groups"]["group"], "Group comparison")
        for name, values in (("velocity", ("0.60", "0.73")), ("accuracy", ("0.10", "0.23"))):
            record = self.obs["track-" + name]
            for value in values:
                self.assertIn(value, record["qualification"])
            self.assertIn("Ten donors per age group", record["denominator"])
        self.assertIn("younger with older", self.obs["motion-speed"]["uncertainty"])
        self.assertEqual(xs["motion-groups"]["results"][0]["direction"], "No clear difference")
        self.assertEqual([r["direction"] for r in xs["hepcidin-iron"]["results"]], ["Higher", "Lower"])
        self.assertIn("+15.9", self.obs["lex-iron"]["estimate"])
        self.assertIn("−8.3", self.obs["lex-iron"]["estimate"])
        self.assertEqual(xs["receptor-hepcidin"]["design"], "Groups as treated")
        self.assertEqual(xs["measure-times"]["design"], "Within a trial arm")
        self.assertIn("69 versus 63", self.obs["measure-hepcidin"]["denominator"])
        self.assertEqual(xs["post-vaccine-temperature"]["results"][0]["direction"], "No clear difference")
        for ratio in ("0.66", "0.63"):
            self.assertIn(ratio, self.obs["avis-fever"]["estimate"])
        self.assertEqual({self.obs[k]["study"] for k in ("pectin-passage", "pectin-iga", "pectin-profile")},
                         {"NCT02376270"})
        self.assertEqual(xs["pectin-community"]["group"], "Over time")
        self.assertEqual(xs["pectin-barrier"]["group"], "Controlled")
        self.assertTrue(self.obs["pnh-activity"]["outcome"].startswith("LDH"))
        self.assertIn("364 samples from 22 people", xs["terminal-residual"]["links"][0]["scope"])
        self.assertIn("177 vs 148", self.obs["waypoint-identify"]["denominator"])
        self.assertIn("149 vs 132", self.obs["waypoint-anosmia"]["denominator"])
        self.assertIn("48 in rehabilitation and 44", self.obs["uganda-symptoms"]["denominator"])
        self.assertEqual(xs["inhibitor-replacement"]["design"], "Randomized crossover")

    def test_prevention_and_method_of_comparison_are_distinct(self):
        # A trial can report a pooled count or a marker association even when
        # vaccination was assigned. Separate the setting from the analysis.
        trials = {"NCT02075203", "NCT04152161", "NCT00380393", "NCT00872963"}
        rows = {k: r["context"] for k, r in self.obs.items()
                if r["arm"] == "PATHOGEN" and r["study"] in trials}
        self.assertEqual({c["frame"] for c in rows.values()}, {"Assigned prevention or vaccine"})
        self.assertEqual(rows["bcg-first-disease"]["comparison"], "Descriptive follow-up")
        self.assertEqual(rows["bcg-confirm-disease"]["comparison"], "Randomized groups")
        for key in ("kilifi-early-link", "kilifi-four-link"):
            self.assertEqual(rows[key]["comparison"], "Marker association")
        self.assertEqual(self.obs["kilifi-severe"]["context"]["frame"], "Course in diagnosed cases")

    def test_opportunistic_disease_can_include_cancer(self):
        for study in ("esprit", "silcaat"):
            for component in ("illness", "events"):
                row = self.obs[study + "-" + component]
                self.assertIn("lymphoma", row["qualification"])
                self.assertEqual(row["context"]["endpoint"], "Composite or mixed endpoints")
                self.assertEqual(row["context"]["etiology"], "Infectious and noninfectious conditions")
        self.assertEqual(self.obs["xla-periods"]["context"]["etiology"], "Bacterial")

    def test_association_and_chronology_are_distinct(self):
        for key in ("ms-ig-classes", "cvid-trough"):
            self.assertNotEqual(self.obs[key]["context"]["frame"], "Earlier immune marker")
        self.assertEqual(self.obs["adcc-children"]["context"]["comparison"], "Selected cases")

    def test_replacement_syntheses_keep_denominators_by_outcome(self):
        for prefix, n, denominators in (("current", 3, [353, 42, 439]),
                                        ("transplant", 2, [441, 560]),
                                        ("earlier", 3, [])):
            key = "ig-meta-" + prefix
            rows = [self.obs[key + suffix] for suffix in
                    (("", "-serious", "-mortality") if n == 3 else ("", "-mortality"))]
            self.assertEqual(len({r["context"]["endpoint"] for r in rows}), n)
            self.assertEqual(len({r["source"] for r in rows}), 1)
            self.assertEqual(len({r.get("prior") for r in rows}), 1)
            for row, number in zip(rows, denominators):
                self.assertTrue(row["denominator"].startswith(str(number)))
            for row in rows:
                self.assertEqual(len([t for t in row["terms"] if t.startswith("ev.")]), 1)

    def test_clinical_and_measured_subsets_remain_separate(self):
        self.assertIn("46 of 105", self.obs["neonate-thymus-count"]["denominator"])
        self.assertIn("90 through 12 months", self.obs["neonate-thymus-any"]["window"])
        self.assertIn("100 for adjustment", self.obs["neonate-thymus-illness"]["denominator"])
        self.assertIn("94 definitive pairs", self.obs["tb-pair"]["denominator"])
        self.assertIn("72.2 months", self.obs["tb-incident"]["window"])
        self.assertIn("38.7 months", self.obs["tb-incident"]["window"])
        for key in ("pcd-baseline", "pcd-state"):
            self.assertEqual(self.obs[key]["context"]["ascertainment"], "Clinical and laboratory criteria")

    def test_older_adult_trial_counts_seasons_in_three_analysis_sets(self):
        for key, count in (("flu-age-serum", "5,254"), ("flu-age-illness", "31,983"),
                           ("flu-age-protocol", "31,803")):
            row = self.obs[key]
            self.assertEqual(row["study"], "NCT01427309")
            self.assertIn("design.person-season", row["terms"])
            self.assertIn(count, row["denominator"])
        self.assertIn("228/15,990", self.obs["flu-age-illness"]["estimate"])
        self.assertIn("301/15,993", self.obs["flu-age-illness"]["estimate"])
        self.assertIn("7,645", self.sources["25119609"]["catalog_note"])
        self.assertEqual(self.obs["flu-age-protocol"]["source"], "NCT01427309")

    def test_correction_scope_and_same_trial_verification(self):
        pending = {s["id"] for s in self.sources.values() if s.get("pending_correction")}
        self.assertEqual(pending, {"34256031", "31522849", "7510813", "18813111"})
        for key in pending:
            self.assertIn(self.sources[key]["notice"][:35], self.markdown["SOURCES.md"])
        for key in ("29227470", "32870250", "33730455", "35120656"):
            self.assertTrue(self.sources[key]["notice_url"].startswith("https://"))
        self.assertIn("met the definition", self.obs["pegasus-transfusion"]["estimate"])
        self.assertIn("withdrew early", self.obs["pegasus-transfusion"]["qualification"])
        for name in ("illness", "febrile", "documented"):
            row = self.obs["lenograstim-" + name]
            self.assertIn("298 evaluable", row["denominator"])
            self.assertNotIn("og.sepsis", row["terms"])
        for source in self.sources.values():
            self.assertNotRegex(source["title"], r"</?(?:sub|sup|i|b)>")
        example = copy.deepcopy(self.data)
        build.index(example["studies"])["40175001"]["checks"][0]["url"] = "file:///private"
        with self.assertRaisesRegex(ValueError, "HTTPS citation"):
            build.validate(example)

    def test_prior_extractions_preserved(self):
        old = build.table("pilot-v2/results/evidence.csv")
        self.assertEqual(len(old), 24)
        for row in old:
            for key in build.DETAILS:
                self.assertEqual(self.obs[row["obs_id"]][key], row[key])
        self.assertEqual(self.obs["P01-H2"]["source"], "8490166")
        self.assertNotIn("og.cytomegalovirus", self.obs["P02-P3"]["terms"])
        self.assertNotIn("ev.respiratory-virus-detection", self.obs["pad-swabs"]["terms"])

    def test_interventions_cover_exactly_the_terms_with_results(self):
        items = build.index(self.data["interventions"])
        indexed = {k for o in self.obs.values() for k in o["terms"]
                   if self.terms[k]["type"] == "perturbation"}
        self.assertEqual(set(items), indexed)
        for k, r in items.items():
            self.assertIn("(INTERVENTIONS.md#tx-" + k + ")", self.markdown["DICTIONARY.md"])
            for field, arm in (("host", "HOST"), ("clinical", "PATHOGEN")):
                self.assertEqual(field in r, any(o["arm"] == arm and k in o["terms"]
                                                 for o in self.obs.values()))
        self.assertEqual(items["drug.tacrolimus"]["clinical_role"], "Shared background")
        self.assertEqual(items["pt.oral-cholera-vaccine"]["host_role"], "Measurement probe")
        self.assertNotIn("clinical", items["pt.oral-cholera-vaccine"])

    def test_agent_reference_counts_one_ingredient_across_routes(self):
        items = build.index(self.data["interventions"])
        matched = [r for r in items.values() if "reference_row" in r]
        self.assertEqual(len(build.agent_matches(self.data)), len(matched) - 1)
        self.assertEqual(items["pt.mepolizumab"]["reference_row"], 24)
        self.assertEqual(items["drug.rux-cream"]["reference_row"], items["drug.ruxolitinib"]["reference_row"])
        self.assertNotEqual(items["drug.rux-cream"]["host"], items["drug.ruxolitinib"]["host"])
        self.assertNotIn("reference_row", items["pt.anti-tnf-therapy"])

    def test_missing_arms_spurious_exposures_and_ambiguous_ingredients_fail(self):
        for field, bad in (("clinical", "gut-injected"), ("host", "beyond-tt"),
                           ("clinical_role", "none"), ("reference_row", 213), ("host", None)):
            data = dict(self.data, interventions=copy.deepcopy(self.data["interventions"]))
            r = build.index(data["interventions"])["pt.vedolizumab"]
            if bad is None:
                del r[field]
                del r["host_role"]
            else:
                r[field] = bad
            with self.assertRaises(ValueError):
                build.validate_interventions(data, self.obs, self.terms)

    def test_disorder_guide_spans_the_2026_tables(self):
        groups = build.disorder_terms(self.data)
        self.assertEqual(len(groups), 35)
        for key, number in [("state.22q", 10), ("state.good", 11), ("state.vexas", 11),
                            ("state.athymia", 2), ("state.congenital-asplenia", 6),
                            ("state.icos", 1), ("state.aid", 3), ("state.ataxia-telangiectasia", 2)]:
            self.assertEqual(groups[key]["table"], number)
        for term in groups:
            self.assertIn("(CONDITIONS.md#dx-" + term + ")", self.markdown["DICTIONARY.md"])
        self.assertIn("https://doi.org/10.70962/jhi.20260225", self.markdown["CONDITIONS.md"])

    def test_disorders_require_two_indexed_results_and_a_single_placement(self):
        for field, value, message in [
                ("host", "scid-survival", "direct HOST"),
                ("host", "lad-cd18", "direct HOST"),
                ("clinical", "lad-admissions", "direct PATHOGEN"),
                ("relation", "Matched genes", "classification scope")]:
            changed = dict(self.data, disorders=copy.deepcopy(self.data["disorders"]))
            changed["disorders"][0]["topics"][0][field] = value
            with self.assertRaisesRegex(ValueError, message):
                build.validate_disorders(changed, self.obs, self.terms)
        changed = dict(self.data, disorders=copy.deepcopy(self.data["disorders"]))
        changed["disorders"][1]["topics"].append(changed["disorders"][9]["topics"][0])
        with self.assertRaisesRegex(ValueError, "duplicate condition"):
            build.validate_disorders(changed, self.obs, self.terms)
        changed["disorders"].pop()
        with self.assertRaisesRegex(ValueError, "11 IUIS"):
            build.validate_disorders(changed, self.obs, self.terms)

    def test_clinical_timing_and_denominators(self):
        frames = {k: r["context"].get("frame") for k, r in self.obs.items()}
        for key in ("P01-P6", "gbs-matched-a", "gbs-matched-b", "gbs-a-early", "gbs-b-early"):
            self.assertEqual(frames[key], "Timing uncertain")
        self.assertEqual(frames["gbs-b-late"], "Earlier immune marker")
        self.assertEqual(frames["influenza-illness-time"], "Course in diagnosed cases")
        links = build.index(self.data["followup"])
        self.assertEqual(links["first-month"]["measurement"], "neonatal-panel")
        self.assertIn("response-spread", links["sepsis-early"]["questions"])
        self.assertIn("response-spread", links["admission-blood"]["questions"])
        self.assertIn("37 vs 39", self.obs["aiid-entry"]["denominator"])
        self.assertIn("38 vs 38", self.obs["aiid-later"]["denominator"])
        self.assertIn("47", self.sources["39355249"]["catalog_note"])
        self.assertIn("45", self.sources["39355249"]["catalog_note"])
        self.assertIn("Unadjusted", self.obs["aiid-late-rbd"]["estimate"])

    def test_clinical_topics_distinguish_the_role_of_each_finding(self):
        by_record, by_term = build.topic_index(self.data)
        self.assertEqual(set(by_record), {k for k, r in self.obs.items() if r["arm"] == "PATHOGEN"})
        self.assertEqual(len(self.data["topics"]), 63)
        self.assertEqual(by_term["event.ulcer-recurrence"], "wounds")
        self.assertEqual(by_record["themba-condition"]["tb"], "Part of a broader result")
        self.assertEqual(by_record["jun-ntm"]["tb"], "Starting clinical context")
        self.assertEqual(by_record["jun-ntm"]["ntm"], "Reported finding")
        self.assertEqual(by_record["recovery-survival"]["sars-cov-2"], "Course during or after illness")
        self.assertNotIn("event.cmv", self.obs["cmv-kidney-replication"]["terms"])
        self.assertNotIn("og.sepsis", self.obs["scnir-cyclic"]["terms"])
        self.assertNotIn("read.recovery", self.obs["recovery-survival"]["terms"])
        self.assertIn("event.grade-infection", self.obs["isa-infection"]["terms"])
        self.assertIn("event.covid-pcr", self.obs["community-variant"]["terms"])
        for t in self.data["topics"]:
            dest = "(EVENTS.md#" + t["id"] + ")"
            self.assertIn(build.anchor(t["id"]), self.markdown["EVENTS.md"])
            self.assertEqual(self.markdown["DICTIONARY.md"].count(dest), len(t["terms"]))
            self.assertEqual(self.markdown["EVIDENCE.md"].count(dest), sum(map(len, t["uses"].values())))

    def test_clinical_topics_reject_conflicting_or_missing_uses(self):
        for mode, error in (("missing", "missing clinical roles"), ("duplicate", "multiple roles"),
                            ("unrelated", "unknown rows"), ("self", "related to itself")):
            data = dict(self.data, topics=copy.deepcopy(self.data["topics"]))
            topic = build.index(data["topics"])["tb"]
            ids = topic["uses"]["Reported finding"]
            if mode == "missing":
                ids.remove("yoo-tb")
            elif mode == "duplicate":
                ids.append("themba-condition")
            elif mode == "unrelated":
                ids.append("cart-infections-late")
            else:
                topic["related"].append("tb")
            with self.assertRaisesRegex(ValueError, error):
                build.validate_topics(data, self.obs, self.terms)

    def test_settings_place_every_clinical_record_once(self):
        by_record, by_term = build.setting_index(self.data)
        self.assertEqual(len(build.setting_groups(self.data)), 7)
        clinical = {k for k, o in self.obs.items() if o["arm"] == "PATHOGEN"}
        self.assertEqual(set(by_record), clinical)
        self.assertEqual(sum(len(p["observations"]) for p in self.data["settings"]), len(clinical))
        page = self.markdown["SETTINGS.md"]
        for oid in clinical:
            self.assertEqual(page.count("(EVIDENCE.md#" + oid.lower() + ")"), 1)
        for profile in self.data["settings"]:
            self.assertIn(build.anchor(profile["id"]), page)
            ref = "(SETTINGS.md#" + profile["id"] + ")"
            self.assertEqual(self.markdown["EVIDENCE.md"].count(ref), len(profile["observations"]))
            self.assertEqual(self.markdown["DICTIONARY.md"].count(ref), len(profile["terms"]))
        self.assertIn("tonsil-history", by_term["site.tonsil"])
        self.assertEqual(by_record["tonsil-episodes"], "tonsil-history")

    def test_clinical_placements_fail_on_wrong_arm_duplicates_or_missing_terms(self):
        for field, key, error in [("observations", "P01-H2", "unknown observations"),
                                  ("observations", "P01-P1", "duplicates a clinical placement"),
                                  ("terms", "drug.eculizumab", "unsupported clinical term"),
                                  ("observations", None, "Missing clinical placements")]:
            with self.subTest(field=field, key=key):
                changed = dict(self.data, settings=copy.deepcopy(self.data["settings"]))
                values = build.index(changed["settings"])["tonsil-history"][field]
                if key:
                    values.append(key)
                else:
                    values.pop()
                with self.assertRaisesRegex(ValueError, error):
                    build.validate_settings(changed, self.obs, self.terms)

    def test_review_headings_are_separate_from_search_terms(self):
        tb = self.terms["ev.tb-disease"]
        self.assertIn("presumptive", " ".join(tb["source_headings"]))
        self.assertNotIn("presumptive", " ".join(tb["aliases"]))
        self.assertIn("presumptive", " ".join(self.terms["ev.presumptive-tb"]["aliases"]))
        self.assertNotIn("recrudescence", " ".join(self.terms["ev.reinfection"]["aliases"]))
        self.assertNotIn("event.pneumococcus", self.obs["subclass-clinical"]["terms"])
        self.assertNotIn("event.influenza", self.obs["mali-syndrome"]["terms"])
        self.assertIn("event.ili", self.obs["mali-syndrome"]["terms"])
        self.assertIn("event.invasive-disease", self.obs["sickle-ipd"]["terms"])
        self.assertNotIn("event.invasive-disease", self.obs["capita-pneumonia"]["terms"])
        self.assertIn("PROPS", self.sources["7472817"]["includes"])

    def test_worked_comparison_per_family(self):
        readings = self.data["synthesis"]
        self.assertEqual([r["id"] for r in readings], [f["id"] for f in self.data["families"]])
        self.assertEqual(len({r["question"] for r in readings}), 14)
        for r in readings:
            q = self.entries[r["entry"]]
            self.assertEqual(r["id"], q["family"])
            self.assertTrue(set(r["observations"]) <= set(q["observations"]))
            self.assertIn(build.md(r["change"]), self.markdown["SYNTHESIS.md"])
        bad = copy.deepcopy(self.data)
        bad["synthesis"][0]["followup"] = ["prism-detect"]
        with self.assertRaisesRegex(ValueError, "mismatched follow-up"):
            build.validate_synthesis(bad, self.entries, self.obs, build.index(bad["families"]))

    def test_access_notes_at_the_point_of_interpretation(self):
        for q in self.entries.values():
            results = [self.obs[k] for k in q["observations"]]
            for arm in ("HOST", "PATHOGEN"):
                values = [o["access"] for o in results if o["arm"] == arm]
                self.assertEqual(arm in q["abstract_arms"], bool(values) and all(x == "Abstract" for x in values))
            if q["abstract_arms"]:
                self.assertIn("abstracts alone", q["source_limit"])
        for section in (s for ch in self.data["chapters"] for s in ch["sections"]):
            results = [self.obs[k] for k in section["observations"]]
            self.assertEqual(all(o["access"] == "Abstract" for o in results),
                             "abstracts alone" in section["source_limit"])
            for o in results:
                if self.sources[o["source"]].get("pending_correction"):
                    self.assertIn(o["source"], section["source_limit"])

    def test_coverage_distinguishes_whole_questions_from_selected_pairs(self):
        limited = [q for q in self.entries.values() if any(
            self.obs[k]["access"] == "Abstract" for k in q["observations"])]
        selected = [q for q in self.entries.values() if q["focus"]["abstract_arms"]]
        self.assertGreater(len(limited), len(selected))
        self.assertTrue(selected)
        self.assertTrue(all(q in limited for q in selected))
        text = self.markdown["COVERAGE.md"]
        self.assertIn(f"{len(limited)} of {len(self.entries)} questions include at least one", text)
        self.assertIn(f"abstract alone in {len(selected)} of the {len(self.entries)} selections", text)
        self.assertFalse(any(q["abstract_arms"] for q in self.entries.values()))
        self.assertIn("Every question has evidence beyond the abstract in each arm", text)
        self.assertNotIn("| Arm supported by abstracts alone |", text)

    def test_clinical_capture_and_selection_notes(self):
        for q in self.entries.values():
            ctx = [self.obs[k]["context"] for k in q["observations"] if self.obs[k]["arm"] == "PATHOGEN"]
            self.assertTrue(ctx)
            safety = {"Trial adverse event", "Spontaneous or safety reports"}
            trial = all(x["ascertainment"] == "Trial adverse event" for x in ctx)
            self.assertEqual(q["clinical_limit"] == "trial", trial, q["id"])
            self.assertEqual(q["clinical_limit"] in ("trial", "safety"),
                             all(x["ascertainment"] in safety for x in ctx), q["id"])
            self.assertEqual(q["clinical_limit"] == "course",
                             all(x["frame"] == "Course in diagnosed cases" for x in ctx), q["id"])
            if q["clinical_limit"]:
                self.assertIn(build.CLINICAL_LIMITS[q["clinical_limit"]], q["source_limit"])
        self.assertEqual(self.entries["crohn-monitoring"]["clinical_limit"], "trial")
        self.assertEqual(self.entries["measles-paired"]["clinical_limit"], "")
        self.assertEqual(build.clinical_limit([]), "")

    def test_focused_readings_link_exact_observations(self):
        pairs = [q["focus"] for q in self.entries.values()]
        self.assertEqual(len({(r["host"], r["clinical"]) for r in pairs}), 284)
        for r in pairs:
            q = self.entries[r["id"]]
            for field, arm in (("host", "HOST"), ("clinical", "PATHOGEN")):
                oid = r[field]
                self.assertIn(oid, q["observations"])
                self.assertEqual(self.obs[oid]["arm"], arm)
                self.assertEqual(arm in r["abstract_arms"], self.obs[oid]["access"] == "Abstract")
            self.assertIn(build.md(r["reading"]), self.markdown["ATLAS.md"])
            self.assertIn(build.md(r["change"]), self.markdown["ATLAS.md"])
            if q["link"] == "Individual follow-up":
                self.assertIn(r["relation"], build.FOLLOWUP)
                self.assertTrue(r["trace"])
        self.assertEqual(self.entries["improve-booster"]["focus"]["corrections"], [])
        self.assertIn("August notice addresses the appendix", build.index(self.data["followup"])["improve"]["limit"])

    def test_selected_pair_is_distinct_from_whole_question(self):
        for k, label in (("crohn-therapy", "Different study labels"), ("hlh-activation", "Same study"),
                         ("baff-safety", "Overlapping studies"), ("neutrophil-supply", "Group results only"),
                         ("rzv-cll", "Illness before testing"), ("influenza-recall", "Among later cases")):
            self.assertEqual(self.entries[k]["focus"]["relation"], label, k)

    def test_selected_pair_rejects_crossed_arms_and_stale_annotations(self):
        for k, key, value, error in (
                ("replacement", "host", "P05-P9", "own HOST"),
                ("replacement", "clinical", "P01-P1", "own PATHOGEN"),
                ("replacement", "reading", "", "missing reading"),
                ("allergy-withdrawal", "corrections", [], "stale comparison corrections"),
                ("influenza-recall", "relation", "Same study", "stale comparison relation"),
                ("rzv-cll", "trace", "improve", "stale comparison trace")):
            with self.subTest(k=k, field=key):
                q = copy.deepcopy(self.entries[k])
                q["focus"][key] = value
                with self.assertRaisesRegex(ValueError, error):
                    build.validate_comparisons({k: q}, self.obs, self.sources, self.data["followup"])

    def test_followup_timing_and_question_coverage(self):
        pairs = self.data["followup"]
        self.assertEqual(len(pairs), 162)
        self.assertEqual(build.index(pairs)["graft-early"]["timing"], "Uncertain order")
        self.assertIn("14,131 and 15,537", self.obs["graft-early-illness"]["denominator"])
        self.assertIn("2/76 vs 2/56", self.obs["lilac-infections"]["estimate"])
        self.assertEqual(tuple(self.data["edition"]["earlier"]), build.FOLLOWUP)
        self.assertEqual(build.index(pairs)["rzv-cll-time"]["timing"], "Illness before testing")
        eligible = [x for x in pairs if x["timing"] in build.FOLLOWUP]
        self.assertEqual(Counter(r["timing"] for r in eligible), {
            "Earlier measurement": 53, "Among later cases": 13, "Updated measurement": 5})
        icu = build.index(pairs)["icu-changing-fraction"]
        self.assertEqual(icu["timing"], "Updated measurement")
        self.assertIn("two days before infection", icu["sequence"])
        self.assertEqual(self.obs[icu["measurement"]]["arm"], "CONTEXT")
        self.assertIn("48 report group results only", self.data["edition"]["timing_summary"])
        self.assertIn(self.data["edition"]["timing_summary"], self.markdown["FOLLOWUP.md"])
        self.assertEqual(build.index(pairs)["kidney-peaks"]["timing"], "During illness")
        self.assertEqual(build.index(pairs)["essen-detection"]["timing"], "Uncertain order")
        self.assertIn("In nine cases", self.obs["kidney-lysis"]["estimate"])
        self.assertIn("three weeks after", self.obs["kidney-lysis"]["estimate"])
        self.assertIn("15 specimens from four recipients", self.obs["kidney-lysis"]["denominator"])
        questions = {k for x in eligible for k in x["questions"] if self.obs[x["measurement"]]["arm"] == "HOST"}
        # Separating cell movement from signaling moves the three earlier HOST
        # comparisons to F13. A group trajectory in F14 cannot fill this gap.
        families = {self.entries[k]["family"] for k in questions}
        self.assertEqual(set(build.index(self.data["families"])) - families, {"F04", "F14"})
        traces = build.index(pairs)
        for trace in ("sepsis-early", "admission-blood", "bypass"):
            self.assertIn("F13", {self.entries[q]["family"] for q in traces[trace]["questions"]})
        self.assertEqual(traces["step-time"]["timing"], "Group results only")
        self.assertEqual(self.obs[traces["oulu-local-time"]["measurement"]]["arm"], "CONTEXT")
        for row in pairs:
            for oid in [row["measurement"], row["clinical"]]:
                self.assertIn("(EVIDENCE.md#" + oid.lower() + ")", self.markdown["FOLLOWUP.md"])
            self.assertIn("(FOLLOWUP.md#" + row["id"] + ")", self.markdown["ATLAS.md"])
            self.assertIn("(FOLLOWUP.md#" + row["id"] + ")", self.markdown["EVIDENCE.md"])

    def test_followup_needs_more_than_a_common_study_name(self):
        for k, key, value, error in (
                ("kidney-cmv", "timing", "Uncertain order", "needs an earlier host"),
                ("kidney-cmv", "association", "allo-repeat", "inconsistent association"),
                ("renal-care", "measurement", "dci-binding", "different studies"),
                ("junju-cells", "measurement", "junju-ab-event", "invalid follow-up"),
                ("artcc", "questions", ["measles-paired"], "not in question"),
                ("renal-care", "questions", ["dialysis-followup"], "missing timing links"),
                ("mtx-groups", "association", "vroom-infections", "inconsistent association")):
            with self.subTest(k=k, key=key):
                changed = dict(self.data, followup=copy.deepcopy(self.data["followup"]))
                build.index(changed["followup"])[k][key] = value
                with self.assertRaisesRegex(ValueError, error):
                    build.validate_followup(changed, self.entries, self.obs)

    def test_historical_pilot_labels_and_sources(self):
        pilot = build.index(self.data["pilot"])
        self.assertEqual(len(pilot), 18)
        for row in build.table("pilot-v3/inputs/final/links.tsv"):
            current = pilot[row["slot"]]
            for field in ("measurement", "event", "order", "risk", "design", "reason"):
                self.assertEqual(current[field], row[field])
            self.assertIn("(EVIDENCE.md#" + current["observation"] + ")", self.markdown["PILOT.md"])
            self.assertIn("(PILOT.md#" + current["id"].lower() + ")", self.markdown["EVIDENCE.md"])
        self.assertEqual(pilot["F03a"]["design"], "unpaired")
        self.assertEqual(self.entries["methotrexate-response"]["link"], "Shared trial")
        self.assertEqual(pilot["F06b"]["order"], "unclear")
        self.assertEqual(pilot["F04a"]["pmid"], "34671782")
        self.assertEqual(self.obs[pilot["F04a"]["observation"]]["source"], "34904856")

    def test_pilot_rejects_wrong_source_or_missing_history(self):
        with self.assertRaisesRegex(ValueError, "Earlier pilot"):
            build.validate_pilot(self.data["pilot"][:-1], self.obs, self.sources)
        for key, source, issue in (("vroom-binding", "35772416", "wrong pilot source"),
                                   ("renal-care-matched", "36462570", "journal update")):
            changed = dict(self.obs)
            changed[key] = dict(changed[key], source=source)
            with self.assertRaisesRegex(ValueError, issue):
                build.validate_pilot(self.data["pilot"], changed, self.sources)

    def test_allergy_trial_results_cross_two_registers(self):
        s = self.sources["EUDRACT-2009-011235-12"]
        self.assertEqual(s["url"], build.registry_results(s["id"]))
        self.assertEqual(s["registrations"], ["NCT01061203", s["id"]])
        self.assertEqual(self.obs["gap-markers"]["study"], self.obs["gap-nose"]["study"])
        self.assertNotEqual(self.obs["gap-markers"]["source"], self.obs["gap-nose"]["source"])
        for a, b in [("leap-negative", "leap-uri"), ("palisade-challenge", "palisade-ge")]:
            self.assertEqual(self.obs[a]["study"], self.obs[b]["study"])
            self.assertEqual(self.obs[b]["context"]["ascertainment"], "Trial adverse event")
        with self.assertRaisesRegex(ValueError, "No results page"):
            build.registry_results("ISRCTN44723643")
        with self.assertRaisesRegex(ValueError, "Invalid trial identifier"):
            build.registry_results("EUDRACT-2009-011235-12/test")

    def test_separate_record_sets(self):
        self.assertEqual(len(self.data["history"]), 160)
        self.assertEqual(len(self.data["families"]), 14)
        self.assertNotIn("C1-O1", self.obs)
        self.assertIn("C1-O1", build.index(self.data["history"]))
        self.assertNotEqual(self.obs["P02-P1"]["outcome"], self.obs["uc-detection"]["outcome"])
        self.assertEqual(self.obs["P02-P1"]["source"], self.obs["uc-detection"]["source"])
        self.assertEqual(self.obs["uc-detection"]["access"], "Article and tables")
        self.assertIn("Fig 3A", self.obs["P02-P1"]["locator"])
        self.assertIn("Figure 3B", self.obs["uc-detection"]["locator"])

    def test_inventory_review_accounts_for_every_record(self):
        review = build.index(self.data["history"])
        self.assertEqual(sum(bool(h["current"]) for h in review.values()), 150)
        self.assertEqual(Counter(h["reference"]["role"] for h in review.values() if h["reference"]),
                         {"Guidance": 3, "Case definition": 3, "Product label": 4})
        for k, h in review.items():
            self.assertIn(build.anchor(k), self.markdown["INVENTORY.md"])
            self.assertNotEqual(bool(h["current"]), bool(h["reference"]))
            for oid in h["current"]:
                self.assertEqual(self.obs[oid]["prior"], k)
        self.assertEqual(review["P01-H2"]["identifiers"], ["PMC4120868"])
        self.assertEqual(len(review["P01-C3"]["current"]), 4)
        self.assertEqual(review["C1-O3"]["reference"]["entry"], "post-graft-infection")

    def test_inventory_detects_missing_duplicated_and_unrelated_mappings(self):
        cases = [("P01-C1", "reference", None, "one inventory disposition"),
                 ("P01-H2", "reference", {"id": "P01-H2"}, "one inventory disposition"),
                 ("C1-O1", "identifiers", ["99999999"], "unrelated source"),
                 ("C2-O2", "current", [], "inconsistent inventory links")]
        for k, field, value, error in cases:
            with self.subTest(k=k):
                changed = copy.deepcopy(self.data)
                build.index(changed["history"])[k][field] = value
                with self.assertRaisesRegex(ValueError, error):
                    build.validate(changed)

    def test_early_recovery_and_infection_sources(self):
        self.assertEqual(self.obs["cord-expanded-anc"]["study"], self.obs["cord-expanded-risk"]["study"])
        self.assertNotEqual(self.obs["cord-expanded-events"]["source"], self.obs["cord-expanded-risk"]["source"])
        self.assertIn("24 vs 38", self.obs["cord-expanded-events"]["estimate"])
        self.assertIn("37% vs 57%", self.obs["cord-expanded-risk"]["estimate"])
        self.assertEqual(len({self.obs[k]["study"] for k in
                              ("costop-first", "costop-episodes", "costop-small")}), 1)
        self.assertNotEqual(self.obs["ch-sot-icu"]["denominator"], self.obs["ch-sot-deaths"]["denominator"])

    def test_one_record_can_support_multiple_questions(self):
        obs_entries, term_obs, _, _ = build.linked(self.data)
        self.assertIn("cell-recruitment", obs_entries["lad-skin"])
        self.assertIn("wound-repair", obs_entries["lad-skin"])
        self.assertEqual(term_obs["state.lad"].count("lad-skin"), 1)
        self.assertEqual(self.markdown["EVIDENCE.md"].count('<a id="lad-skin">'), 1)
        self.assertIn("Shingles", self.terms["ev.herpes-zoster"]["aliases"])
        self.assertIn("CVID", self.terms["is.common-variable-immunodeficiency"]["aliases"])

    def test_external_concepts_are_qualified(self):
        mapped = [t for t in self.terms.values() if t["mappings"]]
        self.assertEqual(len(mapped), 697)
        self.assertEqual(sum(len(t["mappings"]) for t in mapped), 1011)
        for term in self.terms.values():
            if term["type"] in ("cell or cell state", "tissue or compartment"):
                self.assertTrue(term["mappings"])
        self.assertEqual({m["identifier"] for m in self.terms["mol.il6"]["mappings"]},
                         {"HGNC:6018", "UniProtKB:P05231"})
        self.assertEqual(self.terms["site.node"]["mappings"][0]["relation"], "Broader category")
        self.assertEqual(self.terms["fn.clear-surfaces"]["mappings"][0]["identifier"], "GO:0120197")
        self.assertFalse(self.terms["fn.disease-tolerance"]["mappings"])
        for k, field, val, message in [("site.node", "note", "", "missing mapping qualification"),
                                       ("mol.il6", "relation", "Concept", "invalid mapping relation"),
                                       ("site.node", "url", "https://example.com/", "identifier URL")]:
            t = copy.deepcopy(self.terms[k])
            t["mappings"][0][field] = val
            with self.assertRaisesRegex(ValueError, message):
                build.validate_mappings(t)

    def test_disease_and_ingredient_scope(self):
        def ref(k):
            return self.terms[k]["mappings"][0]
        self.assertEqual(ref("drug.abatacept")["identifier"], "RxNorm:614391")
        self.assertEqual(ref("pt.methotrexate")["relation"], "Ingredient")
        self.assertEqual(ref("state.hlh")["identifier"], "MONDO:0015541")
        self.assertEqual(ref("is.haemophagocytic-lymphohistiocytosis")["identifier"], "MONDO:0015540")
        self.assertEqual(ref("state.dialysis")["relation"], "Broader category")
        for k in ("pt.jak-inhibitor", "pt.anti-tnf-therapy", "drug.barzolvolimab", "drug.litifilimab"):
            self.assertFalse(self.terms[k]["mappings"])
        with self.assertRaisesRegex(ValueError, "invalid identifier type"):
            build.validate_mappings(dict(self.terms["state.dialysis"], mappings=[ref("drug.abatacept")]))
        with self.assertRaisesRegex(ValueError, "invalid mapping relation"):
            build.validate_mappings(dict(self.terms["drug.abatacept"],
                                         mappings=[dict(ref("drug.abatacept"), relation="Concept")]))

    def test_multiple_gene_products_keep_their_qualifications_and_pairs(self):
        for term, codes in (("mol.cd16", {"UniProtKB:P08637", "UniProtKB:O75015"}),
                            ("mol.c4", {"UniProtKB:P0C0L4", "UniProtKB:P0C0L5"})):
            t = copy.deepcopy(self.terms[term])
            refs = {m["identifier"]: m for m in t["mappings"]}
            self.assertEqual(codes, {k for k in refs if k.startswith("UniProtKB:")})
            self.assertTrue(all(m["relation"].startswith("Example") and m["note"]
                                for m in refs.values()))
            a, b = sorted(codes)
            refs[a]["paired"] = refs[b]["paired"]
            with self.assertRaisesRegex(ValueError, "must be paired"):
                build.validate_mappings(t)
        self.assertEqual(self.terms["cell.llpc"]["mappings"][0]["relation"], "Broader category")

    def test_review_follows_original_records_and_comparisons(self):
        path = build.ROOT / "data" / "evidence_baseline.json"
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         "24a179df2591be1426966c077a8d8e7945f2fe8b37d6a29d535706161ade8cad")
        prior = json.loads(path.read_bytes())
        review = self.data["verification"]
        self.assertEqual(len(prior["abstracts"]), 168)
        self.assertEqual(len(review["records"]), 245)
        self.assertEqual(len(review["pairs"]), 14)
        self.assertEqual(sum(len(r["original"]) for r in review["pairs"]), 22)
        self.assertEqual(Counter(review["records"].values()), review["counts"])
        # Keep additions separate from the frozen review population and account for both.
        abstracts = {k for k, o in self.obs.items() if o["access"] == "Abstract"}
        self.assertEqual({k for k, grade in review["records"].items() if grade == "abstract"},
                         abstracts & review["records"].keys())
        later = abstracts - review["records"].keys()
        self.assertEqual(len(later), 15)
        self.assertIn("df-il2-share", later)
        text = self.markdown["VERIFICATION.md"]
        for k in later:
            self.assertIn("(EVIDENCE.md#" + k.lower() + ")", text)
        for source, ids in prior["abstracts"].items():
            for k in ids:
                self.assertEqual(self.obs[k]["source"], source)
                self.assertIn("(EVIDENCE.md#" + k.lower() + ")", text)
                self.assertIn("(SOURCES.md#" + source.lower() + ")", text)
        for row in review["pairs"]:
            k = row["id"]
            pair = self.entries[k]["focus"]
            self.assertEqual([pair["host"], pair["clinical"]], prior["highlights"][k])
            self.assertEqual(row["remaining"], [i for i in prior["highlights"][k]
                                               if self.obs[i]["access"] == "Abstract"])
            self.assertIn(build.md(row["note"]), text)
        for f in review["families"]:
            keys = {i for q in self.entries.values() if q["family"] == f["id"]
                    for i in q["observations"] if i in review["records"]}
            self.assertEqual(len(keys), f["total"])
            for label in review["labels"]:
                self.assertEqual(f[label], sum(review["records"][i] == label for i in keys))

    def test_review_rejects_undocumented_changes(self):
        for section, key, field, value, reason in (
                ("observations", "park-switch", "source", "7510813", "reassigned baseline"),
                ("observations", "park-switch", "locator", "Abstract", "location beyond"),
                ("observations", "P05-P7", "corroboration", "", "missing corroboration"),
                ("studies", "21237715", "pending_correction", True, "unresolved reinstatement"),
                ("studies", "40175001", "notice", "", "missing notice"),
                ("entries", "carrier-function", "focus", self.entries["replacement"]["focus"],
                 "replaced baseline comparison")):
            with self.subTest(section=section, key=key, field=field):
                rows = [dict(r, **{field: value}) if r["id"] == key else r for r in self.data[section]]
                with self.assertRaisesRegex(ValueError, reason):
                    build.evidence_review(dict(self.data, **{section: rows}))
        with self.assertRaisesRegex(ValueError, "Stale evidence review"):
            build.validate(dict(self.data, verification={}))

    def test_review_notices_and_mixed_source_access(self):
        v = self.data["verification"]
        statuses = {r["source"]: r["status"] for r in v["notices"]}
        self.assertEqual(statuses, {"25913272": "Scope checked", "31522849": "Scope unresolved",
                                    "7510813": "Scope unresolved", "40175001": "Scope checked",
                                    "35320592": "Scope checked", "21237715": "Restored",
                                    "14962793": "Withheld", "30765242": "Withheld"})
        self.assertEqual(len([o for o in self.obs.values() if o["source"] == "21237715"]), 4)
        self.assertEqual(self.obs["myeloma-challenge"]["source"], self.obs["myeloma-serious"]["source"])
        self.assertEqual(self.obs["uptake-antibodies"]["source"], self.obs["uptake-illness"]["source"])
        self.assertEqual(v["records"]["uptake-antibodies"], "article")
        self.assertEqual(v["records"]["uptake-illness"], "article")
        self.assertEqual(v["records"]["lee-conversion"], "additional")
        self.assertEqual(v["records"]["lee-course"], "additional")
        self.assertEqual(v["records"]["myeloma-serious"], "additional")
        self.assertEqual(v["records"]["uc-detection"], "article")
        self.assertIn(self.obs["P05-P7"]["corroboration"], self.markdown["EVIDENCE.md"])

    def test_timing_of_shingles_and_substudy_denominators(self):
        phases = build.index(self.data["followup"])
        self.assertEqual(phases["zoster-history"]["timing"], "Uncertain order")
        self.assertIn("timing relative to each test is unclear", self.entries["zoster-order"]["clinical"])
        for key in ("asan-zoster", "hokkaido-zoster"):
            self.assertEqual(phases[key]["timing"], "Among later cases")
        self.assertIn("20-month gap", phases["asan-zoster"]["limit"])
        self.assertIn("month 23", self.obs["asan-episode"]["estimate"])
        self.assertIn("fourfold", self.obs["hokkaido-serum"]["estimate"])
        self.assertIn("passively acquired", self.obs["hokkaido-serum"]["qualification"])
        self.assertIn("four autologous", self.sources["17035500"]["catalog_note"])
        for key, arm in (("sps-rash", "HOST"), ("sps-rash-serum", "CONTEXT")):
            row = phases[key]
            self.assertEqual((row["timing"], row["clinical"]), ("Earlier measurement", "sps-rash-groups"))
            record = self.obs[row["measurement"]]
            self.assertEqual((record["arm"], record["source"]), (arm, "19712037"))
            self.assertIn("73 cases", record["denominator"])
            for count in ("23", "680", "70", "679"):
                self.assertIn(count, record["denominator"])
        self.assertIn("642 placebo recipients", self.obs["sps-course"]["denominator"])

    def test_secondary_sources_preserve_the_scope_of_the_comparison(self):
        records = self.data["verification"]["records"]
        rows = build.index(self.data["followup"])
        for key in ("adcc-age", "myeloma-challenge", "kim-change", "kim-disease", "oulu-collagen"):
            self.assertEqual(records[key], "additional")
        self.assertIn("46–59", self.obs["adcc-age"]["qualification"])
        self.assertIn("continuous readout", self.obs["adcc-age"]["uncertainty"])
        self.assertIn("normal circulating neutrophil counts", self.obs["myeloma-challenge"]["estimate"])
        self.assertIn("interaction", self.obs["myeloma-challenge"]["uncertainty"])
        self.assertEqual(rows["myeloma-vaccine-response"]["association"], "myeloma-challenge")
        self.assertEqual(rows["kim-order"]["timing"], "Uncertain order")
        for interval in ("25.9", "12.3"):
            self.assertIn(interval, rows["kim-order"]["sequence"])
        self.assertIn("two diagnoses among 14", self.obs["kim-disease"]["estimate"])
        self.assertIn("35 of the 44", self.sources["20484539"]["notice"])
        self.assertEqual(self.obs["oulu-collagen"]["study"], self.obs["oulu-protein-basis"]["study"])
        self.assertIn("3.4 versus 3.8 µg/g", self.obs["oulu-protein-basis"]["estimate"])
        self.assertIn("40.8 versus 69.6 µg/L", self.obs["oulu-collagen"]["estimate"])

    def test_trial_specific_populations_and_response_criteria(self):
        self.assertEqual(self.sources["20039397"]["registrations"], ["NCT00282308"])
        self.assertIn("64 with rituximab and 26", self.obs["ra-tetanus"]["denominator"])
        self.assertIn("63 with rituximab and 28", self.obs["ra-capsule"]["denominator"])
        self.assertIn("57.1%", self.obs["ra-capsule"]["estimate"])
        self.assertIn("42.9%", self.obs["ra-capsule"]["estimate"])
        self.assertIn("19.0%", self.obs["ra-breadth"]["estimate"])
        self.assertIn("is unclear", self.obs["ra-new"]["denominator"])
        self.assertEqual(self.sources["26392095"]["registrations"], ["NCT01232504"])
        for key in ("wan-fungal", "wan-mortality"):
            self.assertEqual(self.obs[key]["denominator"], self.obs["wan-engraftment"]["denominator"])
        self.assertIn("23.19%", self.obs["wan-fungal"]["estimate"])
        self.assertIn("600 days", self.obs["wan-mortality"]["window"])
        self.assertEqual(build.index(self.data["followup"])["wan-groups"]["timing"], "Group results only")
        self.assertIn("20 of 39", self.obs["clinic-influenza"]["qualification"])
        self.assertIn("17 of 41,237", self.obs["snds-care"]["estimate"])
        self.assertIn("Table 85", self.obs["myeloma-serious"]["locator"])

    def test_followup_uses_the_analysed_population(self):
        pairs = build.index(self.data["followup"])
        for key, expected in [
            ("siga-clinic-time", "Illness before testing"),
            ("siga-survey-time", "Illness before testing"),
            ("ataxia-survey-time", "Illness before testing"),
            ("transfer-cmv-responder-time", "Uncertain order"),
            ("varicella-us-groups", "Group results only"),
        ]:
            self.assertEqual(pairs[key]["timing"], expected)
        self.assertIn("two-dose", self.obs["varicella-six-week"]["contrast"])
        for text in ("7.3%", "7.5%"):
            self.assertIn(text, self.obs["varicella-clinical"]["estimate"])
        self.assertIn("50 recipients", self.obs["cmv-transfer-timing"]["denominator"])
        self.assertIn("37 of the 50", self.obs["cmv-transfer-peak"]["denominator"])
        self.assertIn("9/54", self.obs["cmv-treatment-use"]["estimate"])
        self.assertIn("0.46–1.14", self.obs["cmv-treatment-use"]["uncertainty"])
        for key, n in [("oulu-staining-time", "17"), ("oulu-type-iv-time", "13")]:
            pair = pairs[key]
            self.assertEqual(pair["timing"], "Earlier measurement")
            self.assertEqual(self.obs[pair["measurement"]]["arm"], "CONTEXT")
            self.assertTrue(self.obs[pair["clinical"]]["denominator"].startswith(n + " "))
            self.assertEqual(pair["association"], pair["clinical"])

    def test_endpoint_specific_denominators_and_uncertainty(self):
        for key, field, fragment in [
            ("siga-history-other", "estimate", "63/127"),
            ("siga-igg2", "estimate", "20/46"),
            ("tc-hk-fever", "denominator", "855"),
            ("tc-hk-fever", "denominator", "2,518"),
            ("snds-one-year", "denominator", "37,336"),
            ("snds-second", "denominator", "37,320"),
            ("swiss-any-hearing", "estimate", "3/60"),
            ("swiss-severe-hearing", "estimate", "2/60"),
            ("us-any-hearing", "estimate", "10/67"),
            ("meningitis-audio", "denominator", "143 evaluable"),
            ("pdmc-malawi", "estimate", "86 events among 74"),
            ("pdmc-malawi-admissions", "estimate", "119 admissions in 97"),
            ("pdmc-malawi-mortality", "estimate", "9 deaths versus 10"),
            ("ig-meta-culture", "uncertainty", "0.46–1.23")
        ]:
            with self.subTest(key=key, field=field):
                self.assertIn(fragment, self.obs[key][field])
        self.assertEqual(self.obs["swiss-any-hearing"]["study"],
                         self.obs["swiss-severe-hearing"]["study"])
        self.assertNotEqual(self.obs["swiss-any-hearing"]["study"],
                            self.obs["us-any-hearing"]["study"])
        self.assertIn("37,366", self.sources["42573985"]["notice"])
        self.assertEqual(self.obs["subclass-early"]["access"], "Abstract and secondary review")
        self.assertNotEqual(self.obs["subclass-clinical"]["access"], "Abstract")

    def test_responses_have_distinct_denominators_and_levels_of_support(self):
        grades = self.data["verification"]["records"]
        self.assertEqual(grades["switch-test"], "additional")
        self.assertEqual(grades["switch-phenotype"], "abstract")
        self.assertIn("17 people across six diagnoses", self.obs["switch-test"]["denominator"])
        self.assertIn("number immunized", self.obs["switch-test"]["denominator"])
        self.assertEqual(grades["subclass-early"], "additional")
        self.assertIn("12 of the 69", build.index(self.data["verification"]["pairs"])["subclass-response"]["note"])
        for n in (69, 72):
            self.assertEqual(round(1200 / n), 17)
            self.assertIn(f"{1200 / n:.1f}%", self.obs["subclass-early"]["estimate"])
        self.assertIn("Both percentages round", self.obs["subclass-early"]["qualification"])
        self.assertIn("42/45", self.obs["subclass-clinical"]["estimate"])
        margins = self.obs["subclass-margins"]
        self.assertEqual(margins["study"], self.obs["subclass-early"]["study"])
        self.assertIn("60 had a serologic response", margins["estimate"])
        low, high = max(0, 69 - 60), min(69, 72 - 60)
        self.assertIn(f"at least {low} and at most {high}", margins["uncertainty"])
        for oid in ("synovial-macrophages", "synovial-death"):
            self.assertEqual(grades[oid], "additional")
            self.assertIn("meeting abstract", self.obs[oid]["locator"].lower())
        self.assertIn("48 hours", self.obs["synovial-macrophages"]["estimate"])
        self.assertIn("3/60", self.obs["meningitis-late"]["estimate"])
        self.assertIn("0.93 to 11.47", self.obs["meningitis-late"]["uncertainty"])
        self.assertIn("meta-analysis", self.obs["meningitis-late"]["locator"])

    def test_analysis_sets_and_subsequent_illness_in_spain(self):
        grades = self.data["verification"]["records"]
        self.assertEqual(grades["sot-tran-response"], "additional")
        self.assertIn("202 booster and 227 control", self.obs["sot-tran-response"]["denominator"])
        model = self.obs["sot-tran-model"]
        self.assertIn("211 booster and 213 control", model["denominator"])
        self.assertIn("1.01–4.40", model["uncertainty"])
        self.assertIn("Discussion", model["qualification"])
        order = build.index(self.data["followup"])["transgripe-cases"]
        self.assertEqual(order["timing"], "Among later cases")
        self.assertEqual(order["measurement"], "sot-tran-threshold")
        self.assertEqual(order["clinical"], "sot-tran-cases")
        self.assertIn("Three of five", self.obs[order["clinical"]]["estimate"])
        self.assertEqual(self.obs[order["measurement"]]["study"], model["study"])
        self.assertNotEqual(self.obs[order["measurement"]]["source"], model["source"])
        self.assertIn("0.8% for controls", self.obs[order["clinical"]]["estimate"])
        for key in ("sot-tran-crude", "sot-tran-year"):
            row = self.obs[key]
            counts = re.findall(r"(\d+) \((\d+\.\d)%\)", row["estimate"])
            self.assertEqual(len(counts), 6)
            for group, (count, percent) in enumerate(counts):
                # For each printed numerator and percentage, enumerate all
                # compatible denominators at one decimal place.
                n = int(count)
                p = int(percent.replace(".", ""))
                matches = [d for d in range(n, (211, 213)[group % 2] + 1)
                           if abs(2000 * n - 2 * p * d) < d]
                self.assertEqual(matches, [[92], [101], [115], [126], [83], [83]][group])
            self.assertIn("92 versus 101", row["denominator"])

    def test_adverse_events_and_case_counts_stay_distinct(self):
        any_event = self.obs["caps-followup"]
        serious = self.obs["caps-extension-serious"]
        self.assertEqual(any_event["study"], serious["study"])
        self.assertIn("109/166", any_event["estimate"])
        self.assertIn("8/166", serious["estimate"])
        self.assertIn("18/166", serious["estimate"])
        self.assertIn("33 participants from D2304", any_event["qualification"])
        self.assertEqual(set(self.sources[any_event["source"]]["registrations"]),
                         {"NCT00685373", "EUDRACT-2007-004367-22"})
        cases = self.obs["stevens-cases"]
        self.assertIn("four later cases", cases["denominator"])
        self.assertIn("three after", cases["denominator"])
        self.assertIn("50%", self.obs["dialysis-passive"]["estimate"])

    def test_birth_cohorts_and_seasons_stay_distinct(self):
        new, first, second = (self.obs[k] for k in ("udine-new", "udine-first", "udine-second"))
        self.assertEqual(first["study"], second["study"])
        self.assertNotEqual(first["study"], new["study"])
        self.assertIn("October 2025", new["window"])
        self.assertIn("November 2025", second["window"])
        for row, odds, hazard in [(first, "0.12", "0.20"), (new, "0.22", "0.27")]:
            self.assertIn("odds ratio was " + odds, row["estimate"])
            self.assertIn("sensitivity analysis gave a hazard ratio of " + hazard, row["estimate"])
        self.assertIn("1,238 control records", self.obs["spain-birth"]["denominator"])
        self.assertIn("−20.7 to 46.3%", self.obs["spain-birth"]["uncertainty"])
        self.assertIn("0.73–1.43", self.obs["snds-second"]["uncertainty"])
        self.assertIn("Between groups P = .0168", self.obs["barrier-active"]["uncertainty"])

    def test_influenza_case_timing_and_comparison_sets(self):
        timing = build.index(self.data["followup"])
        self.assertEqual(timing["uptake-cells"]["timing"], "Uncertain order")
        self.assertIn("At least three", timing["uptake-cells"]["limit"])
        later = timing["uptake-eight"]
        self.assertEqual(later["timing"], "Among later cases")
        self.assertEqual(later["measurement"], "uptake-before-illness")
        self.assertEqual(later["association"], later["measurement"])
        self.assertIn("Two of the nine", self.obs[later["measurement"]]["estimate"])
        cases = self.obs[later["clinical"]]
        self.assertEqual(cases["context"]["comparison"], "Selected cases")
        self.assertNotIn("subsequent", cases["contrast"])
        self.assertIn("13 influenza A", cases["uncertainty"])
        self.assertIn("16/262", self.obs["uptake-illness"]["estimate"])
        for oid in ("care-ifn-flu", "care-ifn-rise"):
            self.assertIn("Panama", self.obs[oid]["contrast"])
        self.assertIn("80/86", self.obs["care-ifn-flu"]["estimate"])
        self.assertIn("70/77", self.obs["care-ifn-flu"]["estimate"])

    def test_paired_vaccine_participants_and_background_therapy(self):
        by_assignment = self.obs["psa-breadth"]
        by_exposure = self.obs["psa-background"]
        self.assertEqual(by_assignment["study"], by_exposure["study"])
        self.assertIn("184 of 205", self.obs["psa-vaccine"]["denominator"])
        totals = []
        for o, expected in ((by_assignment, [(56, 94), (45, 90)]),
                            (by_exposure, [(64, 83), (37, 101)])):
            for numerator, denominator in expected:
                self.assertIn(f"{numerator}/{denominator}", o["estimate"])
            totals.append(tuple(map(sum, zip(*expected))))
        self.assertEqual(totals, [(101, 184)] * 2)
        self.assertIn("approximate adjusted", by_exposure["estimate"])

    def test_exam_findings_and_recovery_frames(self):
        for k in ("saliva-disease", "saliva-carriage", "bowel-colonoscopy"):
            self.assertEqual(self.obs[k]["context"]["frame"], "Cross-sectional assessment")
        oral = self.obs["saliva-disease"]
        self.assertEqual(oral["context"]["endpoint"], "Clinical finding on examination")
        self.assertIn("8/61", oral["estimate"])
        self.assertIn("3/122", oral["estimate"])
        for k in ("marrow-fever", "thymus-early-deaths", "cmv-recovery-event"):
            self.assertEqual(self.obs[k]["context"]["frame"],
                             "Care around transplantation or immune recovery")

    def test_source_discrepancies_remain_visible(self):
        levels = self.data["verification"]["records"]
        self.assertEqual(levels["cold-nasal-time"], "article")
        self.assertIn("35 analyzed", self.obs["cold-nasal-time"]["denominator"])
        self.assertIn("31 distinct participant labels", self.sources["18658112"]["catalog_note"])
        self.assertIn("93 public sample titles", self.sources["18658112"]["catalog_note"])
        self.assertIn("11,887 transcripts", self.obs["cold-nasal-time"]["estimate"])
        for number in ("626", "628"):
            self.assertIn(number, self.obs["bsi-class"]["denominator"])
        for number in ("3,084", "919"):
            self.assertIn(number, self.obs["ad-meta-mono"]["denominator"])
        for number in ("seven", "nine"):
            self.assertIn(number, self.sources["37837270"]["catalog_note"])
        self.assertIn("15/20", self.obs["rsv-serum-decay"]["estimate"])

    def test_tolerance_markers_and_function_are_distinct(self):
        self.assertIn("Six participants per group", self.obs["aire-blood-suppression"]["denominator"])
        self.assertIn("15 participants per group", self.obs["aire-expanded-suppression"]["denominator"])
        self.assertIn("84.7%", self.obs["aire-expanded-suppression"]["estimate"])
        for k in ("aire-blood-suppression", "aire-expanded-suppression"):
            self.assertIn(k, self.entries["central-tolerance"]["observations"])
            self.assertIn(k, self.entries["regulatory-function"]["observations"])
            self.assertEqual(self.obs[k]["arm"], "HOST")
        self.assertEqual(self.obs["aire-recent-share"]["arm"], "CONTEXT")
        self.assertEqual(self.obs["aire-activated-marker"]["arm"], "CONTEXT")
        self.assertIn("1.6%", self.obs["aire-recent-share"]["estimate"])
        self.assertIn("6,903", self.obs["aire-activated-marker"]["estimate"])
        for k, n in (("aire-first-history", 26), ("aire-later-history", 20)):
            self.assertIn(f"{n}/{n}", self.obs[k]["estimate"])
            self.assertIn("Overlap", self.obs[k]["qualification"])
            self.assertEqual(self.obs[k]["arm"], "PATHOGEN")

    def test_followup_does_not_reclassify_an_earlier_cohort(self):
        records = self.data["verification"]["records"]
        followup = build.index(self.data["followup"])
        self.assertEqual(followup["meyers-after"]["timing"], "Illness before testing")
        self.assertEqual(followup["zoster-history"]["timing"], "Uncertain order")
        self.assertIn("16 of 18", self.obs["meyers-response"]["estimate"])
        self.assertIn("15 of 29", self.obs["meyers-response"]["estimate"])
        self.assertIn("7 of 37", self.obs["bmt-detection"]["estimate"])
        self.assertNotEqual(self.obs["meyers-history"]["study"], self.obs["bmt-detection"]["study"])
        self.assertEqual(self.obs["bmt-reactivation"]["study"], self.obs["bmt-detection"]["study"])
        self.assertIn("percentages", self.entries["switch-selection"]["host"])
        self.assertEqual(self.obs["switch-initial"]["study"], self.obs["switch-test"]["study"])
        for new in ("bmt-detection", "meyers-response", "switch-initial"):
            self.assertNotIn(new, records)
        for original in ("bmt-reactivation", "bmt-proliferation", "switch-test"):
            self.assertEqual(records[original], "additional")
        self.assertEqual(records["switch-phenotype"], "abstract")

    def test_french_first_year_and_extension_are_distinct(self):
        cohorts = [("snds-one-year", "snds-ent-first", 37336, [299, 899], "1.36"),
                   ("snds-next-birth", "snds-other", 87763, [456, 1711], "1.43")]
        for rsv, ent, n, cases, hr in cohorts:
            self.assertEqual(self.obs[rsv]["study"], self.obs[ent]["study"])
            self.assertIn(f"{n:,}", self.obs[ent]["denominator"])
            self.assertIn(hr, self.obs[ent]["estimate"])
            self.assertEqual(self.data["plots"][rsv]["values"], [f"{100 * k/n:.1f}" for k in cases])
        self.assertEqual(self.obs["snds-ent-second"]["study"], self.obs["snds-one-year"]["study"])
        self.assertNotEqual(self.obs["snds-ent-second"]["study"], self.obs["snds-other"]["study"])
        self.assertIn("37,320", self.obs["snds-ent-second"]["denominator"])
        self.assertIn("1.56", self.obs["snds-ent-second"]["estimate"])
        self.assertIn("hazards", self.entries["infant-seasons"]["clinical"])

    def test_nested_influenza_antibody_samples(self):
        row = self.obs["adcc-older"]
        self.assertIn("NCT00735475", self.sources[row["source"]]["registrations"])
        self.assertIn(f"{16 + 17 + 17} of {623 + 626:,}", row["denominator"])
        self.assertIn(f"{631 + 637:,}", row["denominator"])
        self.assertIn("both before and after", row["qualification"])
        self.assertIn("30 participants", self.obs["adcc-older-function"]["denominator"])
        self.assertEqual(self.data["plots"]["adcc-older-hai"]["values"],
                         [str(round(100 * a/b)) for a, b in ((0, 16), (9, 17), (16, 17))])
        self.assertEqual(self.data["verification"]["records"]["adcc-older"], "article")

    def test_fever_episode_counts_and_clinical_grade_denominators(self):
        rows = self.obs
        phase = build.index(self.data["followup"])["dutch-fever"]
        self.assertEqual(phase["timing"], "During illness")
        self.assertIn("248 of the 416", rows[phase["measurement"]]["denominator"])
        self.assertIn("1.03", rows[phase["association"]]["estimate"])
        self.assertIn("direction is unresolved", rows[phase["association"]]["qualification"])
        self.assertIn("63 in 60 people", rows["dutch-fever-bsi"]["estimate"])
        self.assertIn("NCT02149329", self.sources["39115709"]["registrations"])
        self.assertIn("Eight people", self.sources["39115709"]["catalog_note"])
        for site, missing, cases in [("mouth", 2, 59), ("intestine", 13, 58)]:
            oid = "dutch-fever-" + site
            pairs = [(int(a), int(b)) for a, b in re.findall(r"(\d+)/(\d+)", rows[oid]["estimate"])]
            self.assertEqual(sum(a for a, b in pairs), cases)
            self.assertEqual(sum(b for a, b in pairs), 416 - missing)
            self.assertEqual(self.data["plots"][oid]["values"], [f"{100*a/b:.1f}" for a, b in pairs])
        for episodes, days in [(4, 2893), (24, 2870), (29, 1871), (3, 859), (3, 910)]:
            self.assertIn(f"{1000*episodes/days:.3g}", rows["dutch-fever-time"]["estimate"])

    def test_partial_checks_are_specific_to_the_outcome(self):
        for key in ("felty-history", "switch-phenotype", "ulcer-activity", "airway-swabs",
                    "mhc-recognition", "felty-quarters", "bsi-class", "carrier-survey"):
            with self.subTest(key=key):
                self.assertEqual(self.data["verification"]["records"][key], "abstract")
                rows = [dict(o, access="Abstract and secondary review") if o["id"] == key else o
                        for o in self.data["observations"]]
                with self.assertRaisesRegex(ValueError, "checks do not match result access"):
                    build.evidence_review(dict(self.data, observations=rows))
        for ids, message in ((["felty-smaller"], "unknown results"),
                             (["felty-marrow"] * 2, "duplicates a results"),
                             (["felty-history"], "checks do not match result access")):
            with self.subTest(ids=ids):
                src = self.sources["7435511"]
                checks = [dict(src["checks"][0], results=ids), src["checks"][1]]
                studies = [dict(s, checks=checks) if s["id"] == src["id"] else s
                           for s in self.data["studies"]]
                with self.assertRaisesRegex(ValueError, message):
                    build.evidence_review(dict(self.data, studies=studies))
        self.assertNotEqual(build.source_notice(self.sources["7435511"], "felty-history"),
                            build.source_notice(self.sources["7435511"], "felty-marrow"))
        self.assertIn("Study context only", self.markdown["SOURCES.md"])

    def test_felty_series_event_counts_and_periods_are_distinct(self):
        for key, rates in (("felty-infection-rate", [24, 29, 88]), ("felty-major-rate", [5, 5, 8])):
            row = self.obs[key]
            self.assertEqual(row["study"], self.obs["felty-quarters"]["study"])
            self.assertNotEqual(row["study"], self.obs["felty-smaller"]["study"])
            self.assertNotIn(key, self.data["verification"]["records"])
            self.assertIn("431 patient-quarters", row["denominator"])
            self.assertIn("per 100 patient-quarters", row["estimate"])
            self.assertEqual(self.data["plots"][key]["values"], list(map(str, rates)))
            self.assertIn("Table S1", row["locator"])
        self.assertIn(str(20 + 95), self.obs["felty-major-rate"]["estimate"])
        self.assertIn("20 major and 95 minor", self.obs["felty-infection-rate"]["estimate"])
        self.assertIn("reference 43", self.sources["3579444"]["catalog_note"])

    def test_secondary_checks_preserve_limits_on_cells_and_windows(self):
        for key in ("mhc-lineage", "icos-tissue", "celiac-register", "felty-smaller"):
            self.assertEqual(self.data["verification"]["records"][key], "additional")
        self.assertIn("Negative findings", self.obs["mhc-lineage"]["locator"])
        self.assertIn("endothelial", self.obs["mhc-recognition"]["outcome"])
        self.assertIn("tissue denominator remains unknown", self.sources["16384931"]["catalog_note"])
        celiac = self.obs["celiac-register"]
        self.assertIn("1.24 beyond", celiac["estimate"])
        self.assertIn("1.23", celiac["uncertainty"])
        self.assertEqual([f"{1000 * n / years:.1f}" for n, years in ((6167, 173695), (19131, 743260))],
                         self.data["plots"]["celiac-register"]["values"])

    def test_review_requires_article_access_on_the_underlying_source(self):
        for key in ("opera-imaging", "injury-timing", "rsv-baseline-selection", "cvid-per-infusion",
                    "adult-overlap", "uptake-without-serum", "skin-eotaxin"):
            with self.subTest(key=key):
                self.assertEqual(self.data["verification"]["records"][key], "additional")
                rows = [dict(o, access="Article and tables") if o["id"] == key else o
                        for o in self.data["observations"]]
                with self.assertRaisesRegex(ValueError, "article-level source"):
                    build.evidence_review(dict(self.data, observations=rows))
        for key in ("rsv-challenge-illness", "sot-tran-response"):
            self.assertEqual(self.data["verification"]["records"][key], "additional")
        studies = [dict(s, reading="") if s["id"] == "9300720" else s
                   for s in self.data["studies"]]
        with self.assertRaisesRegex(ValueError, "reading link"):
            build.evidence_review(dict(self.data, studies=studies))

    def test_opera_conference_table_is_one_imaging_subset(self):
        for key, values in (("opera-tendons-start", ["5.2", "7.3"]),
                            ("opera-imaging", ["1.3", "3.9"]),
                            ("opera-tendons-year", ["1.6", "2.0"]),
                            ("opera-joint-six", ["5.0", "4.9"]),
                            ("opera-joint-year", ["4.8", "4.7"])):
            row = self.obs[key]
            self.assertEqual(row["study"], self.obs["opera-serious"]["study"])
            self.assertIn("42 assigned", row["denominator"])
            self.assertEqual(self.data["plots"][key]["groups"], ["Adalimumab", "Placebo"])
            self.assertEqual(self.data["plots"][key]["values"], values)
            self.assertIn("2802", row["locator"])
        for value in ("−3.3", "−5.3", "−31 to +32", "0–30"):
            self.assertIn(value, self.sources["24412895"]["catalog_note"])

    def test_patient_and_exposure_denominators(self):
        self.assertIn("35 adult volunteers", self.obs["rsv-baseline-selection"]["denominator"])
        self.assertIn("low serum", self.obs["rsv-baseline-selection"]["qualification"])
        repeated = self.obs["cvid-per-infusion"]
        self.assertIn("21 adults", repeated["denominator"])
        self.assertEqual([f"{n / infusions:.2f}" for n, infusions in
                          ((484, 305), (205, 170), (436, 247))],
                         self.data["plots"]["cvid-per-infusion"]["values"])
        self.assertIn("footnote c", self.sources["8872499"]["catalog_note"])

    def test_timing_and_serial_decline_do_not_check_the_admission_contrast(self):
        review = self.data["verification"]["records"]
        self.assertNotIn("injury-serial-response", review)
        self.assertEqual(review["injury-receptor"], "additional")
        checks = self.sources["23603769"]["checks"]
        self.assertEqual([c["label"].split(",")[0] for c in checks
                          if "injury-receptor" in c["results"]], ["Kilpatrick"])
        self.assertIn("P = .009 in the abstract", self.obs["injury-receptor"]["uncertainty"])
        seq = build.index(self.data["followup"])["injury-early"]["sequence"]
        for text in ("after injury", "after admission", "nine", "all ten"):
            self.assertIn(text, seq)
            self.assertIn(text, self.obs["injury-timing"]["estimate"])

    def test_catheter_episode_denominators_and_regimen_correlations(self):
        case = self.obs["bsi-class"]
        self.assertEqual(case["access"], "Abstract")
        for events in (268, 179):
            self.assertIn(f"{100 * events/626:.1f}%", case["estimate"])
            self.assertIn(f"{100 * events/628:.1f}%", case["qualification"])
        self.assertIn("eight regimen groups", self.obs["bsi-duration"]["denominator"])
        for value in ("0.96", "0.42"):
            self.assertIn(value, self.obs["bsi-duration"]["estimate"])
        self.assertIn("0.85", self.obs["bsi-cumulative"]["estimate"])
        self.assertEqual(self.obs["bsi-cumulative"]["study"], case["study"])
        self.assertNotIn("bsi-cumulative", self.data["verification"]["records"])

    def test_two_reports_of_invasive_illness_disagree_on_linkage(self):
        row = self.obs["sickle-ipd"]
        self.assertIn("Three of 182", row["estimate"])
        self.assertIn("one case of meningitis and one death", row["estimate"])
        for phrase in ("same patient", "different patients", "unresolved"):
            self.assertIn(phrase, self.sources["42411720"]["catalog_note"])
        self.assertEqual(self.data["verification"]["records"]["sickle-ipd"], "additional")
        samples = self.obs["airway-swabs"]
        self.assertEqual(samples["access"], "Abstract")
        self.assertIn("18 of 19 children", samples["qualification"])
        self.assertIn("86 of 193", samples["estimate"])
        self.assertEqual(self.sources["39739363"]["checks"][0]["results"], [])

    def test_liver_recipients_and_controls_have_separate_ranges(self):
        results = self.data["verification"]["records"]
        self.assertEqual(results["liver-tetramer"], "additional")
        self.assertEqual(results["liver-tetramer-course"], "additional")
        self.assertNotIn("liver-tetramer-late", results)
        groups = self.obs["liver-tetramer-late"]
        self.assertIn("0.3–5.8% and 0.1–5.0%", groups["uncertainty"])
        self.assertIn("22 of 25", self.obs["liver-tetramer"]["estimate"])
        self.assertIn("2 initially seronegative", self.obs["liver-tetramer-course"]["denominator"])
        self.assertEqual(self.sources["10868622"]["checks"][0]["results"],
                         ["liver-tetramer", "liver-tetramer-late"])

    def test_remission_indices_use_two_different_denominators(self):
        whole = self.obs["arthritis-rates"]
        part = self.obs["arthritis-indices"]
        self.assertEqual(whole["study"], part["study"])
        self.assertIn("899", whole["denominator"])
        self.assertNotIn("899", part["denominator"])
        self.assertIn("26% and 20.7%", part["uncertainty"])
        self.assertIn("missed CDAI remission", part["qualification"])
        plot = self.data["plots"]["arthritis-rates"]
        self.assertEqual(list(zip(plot["groups"], plot["values"])),
                         [("DAS28", "30"), ("SDAI", "7.9"), ("CDAI", "6.6")])
        self.assertIn("opposite group", self.obs["arthritis-joints-esr"]["qualification"])

    def test_familial_subgroup_and_different_tracer_reports(self):
        broader, familial = (self.obs[k] for k in ("hlh-concurrent", "hlh-siblings"))
        self.assertEqual(broader["study"], familial["study"])
        self.assertIn("13 of 16", familial["estimate"])
        self.assertIn("22/32", broader["estimate"])
        self.assertIn("included in the 22", familial["uncertainty"])
        self.assertNotIn("hlh-siblings", self.data["verification"]["records"])
        late = self.obs["complex-liver"]
        self.assertNotEqual(late["source"], self.obs["complex-blood"]["source"])
        self.assertIn("reference 9", late["locator"])
        self.assertIn("56% vs 74%", late["estimate"])
        self.assertIn("overlap is unknown", late["qualification"])

    def test_hospital_case_series_and_eligibility_are_distinct(self):
        workplace = self.obs["measles-workplace"]
        self.assertIn("106 staff", workplace["denominator"])
        self.assertIn("83 born after 1965", workplace["denominator"])
        self.assertEqual(4 + 8 + 50 + 2 + 19, 83)
        for cases, exposed in [(6, 50), (1, 4), (1, 8)]:
            self.assertIn(f"{cases}/{exposed}", workplace["estimate"])
        self.assertIn(f"{1 - (6/50)/(1/4):.0%}", workplace["estimate"])
        self.assertIn("−207% to 93%", workplace["uncertainty"])
        self.assertIn("four of the five", self.obs["measles-convalescent"]["qualification"])
        earlier = self.obs["measles-archived"]
        self.assertEqual(earlier["arm"], "CONTEXT")
        self.assertEqual(earlier["study"], workplace["study"])
        self.assertIn("Two of four", earlier["estimate"])
        self.assertNotEqual(earlier["study"], self.obs["measles-donors"]["study"])
        self.assertIn("18 of 36 noncases", self.obs["measles-pairs"]["denominator"])
        self.assertIn("other dormitories", self.obs["measles-donors"]["population"])

    def test_primary_and_late_serology_use_different_visit_sets(self):
        primary, late, registry, aligned = (self.obs["bee-" + k] for k in
                                           ("primary", "late", "registry", "aligned"))
        self.assertEqual({row["study"] for row in (primary, late, registry, aligned)}, {"NCT04193189"})
        for n in (187 + 189 + 187, 187 + 188 + 186, 174 + 169 + 165):
            self.assertIn(str(n), primary["denominator"])
        self.assertIn("173, 177 and 174", late["denominator"])
        self.assertIn("159, 161 and 153", registry["denominator"])
        self.assertIn("97.2%", late["estimate"])
        self.assertNotIn("97.2%", registry["estimate"])
        self.assertIn("week 52", aligned["window"])
        self.assertIn("week 72", aligned["window"])
        # Reconstruct the response count from the three qualifying categories
        # of posted outcome 4. Only the two-dose group changes visits.
        for row, positive, n in ((registry, 45 + 77 + 15, 159), (aligned, 39 + 84 + 22, 162)):
            for count, total in [(positive, n), (25 + 76 + 55, 161), (32 + 39 + 17, 153)]:
                self.assertIn(f"{count}/{total}", row["estimate"])
                if row is registry and total == 159:
                    self.assertIn("86.1%", row["estimate"])
                    self.assertIn(f"{count/total:.1%}", row["uncertainty"])
                else:
                    self.assertIn(f"{count/total:.1%}", row["estimate"])
        self.assertIn("21.3–42.3, 28.9–48.1 and 0.7–14.2", aligned["uncertainty"])
        self.assertIn("97.5%", aligned["uncertainty"])

    def test_trial_assignment_and_repeat_events(self):
        rows = {k: self.obs["cord-expanded-" + k]
                for k in ("anc", "treated", "repeat", "risk", "events", "viral")}
        self.assertEqual({r["study"] for r in rows.values()}, {"NCT02730299"})
        self.assertIn("day 43", rows["anc"]["qualification"])
        self.assertIn("12 vs 22", rows["anc"]["estimate"])
        self.assertIn("10 vs 20", rows["treated"]["estimate"])
        for phrase in ("125", "117", "108", "assigned to omidubicel"):
            self.assertIn(phrase, rows["treated"]["qualification"])
        self.assertIn("Post hoc", rows["repeat"]["design"])
        self.assertIn("10 months", rows["repeat"]["qualification"])
        self.assertIn("0.4–0.8", rows["repeat"]["uncertainty"])
        self.assertIn("37% vs 57%", rows["risk"]["estimate"])
        self.assertIn("24 vs 38", rows["events"]["estimate"])
        self.assertIn("10% with omidubicel and 26%", rows["viral"]["estimate"])

    def test_airway_scales_and_visit_sets(self):
        self.assertIn("14 vs 13", self.obs["amg-early"]["denominator"])
        self.assertIn("14 vs 12", self.obs["amg-volume"]["denominator"])
        self.assertIn("9.91 percentage points", self.obs["amg-volume"]["estimate"])
        self.assertIn("−12.064% vs −19.366%", self.obs["amg-observed"]["estimate"])
        self.assertIn("45 vs 46", self.obs["cascade-epithelium"]["denominator"])
        self.assertIn("48 vs 51", self.obs["cascade-eos"]["denominator"])
        self.assertIn("90% CI", self.obs["cascade-eos"]["uncertainty"])
        self.assertIn("percentage points", self.obs["cascade-epithelium"]["qualification"])
        self.assertEqual(self.obs["cascade-epithelium"]["access"], "Registry results")
        self.assertIn("probable", self.obs["skin-series-infection"]["estimate"])

    def test_capsular_responses_and_case_definitions(self):
        activity, binding = (self.obs["capita-3-" + k] for k in ("activity", "binding"))
        self.assertIn("915 vs 904", activity["denominator"])
        self.assertIn("902 vs 861", binding["denominator"])
        self.assertIn("13 vs 7", activity["estimate"])
        self.assertIn("0.53 vs 0.34", binding["estimate"])
        self.assertIn("half the detection limit", activity["qualification"])
        self.assertIn("half the quantification limit", activity["qualification"])
        self.assertNotIn("mol.igg", activity["terms"])
        self.assertNotIn("read.opa", binding["terms"])
        for k, cases, effect, level in [("pneumonia", "49 versus 90", "45.6%", "95.2%"),
                                        ("modified", "66 vs 106", "37.7%", "95.2%"),
                                        ("pneumococcal", "135 vs 174", "22.4%", "95%"),
                                        ("all", "747 versus 787", "5.1%", "95%")]:
            row = self.obs["capita-" + k]
            self.assertEqual(row["study"], activity["study"])
            self.assertIn(cases, row["estimate"])
            self.assertIn(effect, row["estimate"])
            self.assertIn(level, row["uncertainty"])

    def test_repeated_events_and_available_tissue(self):
        self.assertIn("Figure 5A", self.obs["cmv-central"]["locator"])
        self.assertIn("slopes", self.obs["cmv-central"]["uncertainty"])
        self.assertIn("Table 3", self.obs["cmv-central-event"]["locator"])
        self.assertIn("reference", self.obs["cmv-central-event"]["uncertainty"])
        self.assertEqual(39 + 28 - 23, 37 + 7)
        self.assertIn("44 people", self.obs["cmv-central-first"]["estimate"])
        follow = build.index(self.data["followup"])
        self.assertEqual(follow["cmv-central"]["timing"], "Uncertain order")
        node = self.obs["hiv-node-vaccines"]
        self.assertIn("15 enrolled, 11 analyzed", node["denominator"])
        self.assertIn("six of the nine vector recipients", node["denominator"])
        self.assertIn("Six of eight", node["qualification"])
        self.assertIn("All nine", node["estimate"])

    def test_partial_corroboration_is_scoped_to_reported_outcomes(self):
        records = self.data["verification"]["records"]
        for k in ("bmt-proliferation", "bmt-reactivation", "switch-test",
                  "lad2-lifetime", "epidermal-recovery", "siga-registry", "siga-respiratory"):
            self.assertEqual(records[k], "additional")
        for k in ("bmt-proliferation", "bmt-reactivation"):
            self.assertIn("reference 134", self.obs[k]["locator"])
        self.assertIn("Wilson abstract for the 12", self.obs["bmt-proliferation"]["locator"])
        self.assertIn("predominantly IgM", self.obs["switch-test"]["estimate"])
        self.assertIn("low-normal", self.obs["switch-initial"]["qualification"])
        for item in self.sources["33276124"]["checks"]:
            self.assertNotIn("switch-phenotype", item["results"])
        self.assertIn("delay", self.obs["epidermal-recovery"]["locator"])
        self.assertIn("not returned to baseline", self.obs["epidermal-recovery"]["estimate"])
        self.assertIn("Gazit abstract", self.obs["lad2-lifetime"]["locator"])
        self.assertIn(f"{29/153:.2%}", self.obs["ulcer-activity"]["estimate"])
        self.assertEqual(self.sources["29346149"]["checks"][0]["results"], [])
        for key, a, b, ratio in [("siga-registry", 36.1, 18.8, "2.4"),
                                 ("siga-respiratory", 17.8, 6.3, "3.2")]:
            row = self.obs[key]
            self.assertIn("prevalence ratio", row["estimate"])
            self.assertIn(ratio, row["estimate"])
            self.assertIn(f"{a/b:.2f}", row["uncertainty"])
            self.assertIn(f"{(a/(100-a))/(b/(100-b)):.2f}", row["uncertainty"])
            self.assertIn("reference 13", row["locator"])

    def test_dialysis_counts_at_assignment_completion_and_followup(self):
        antibody = self.obs["dialysis-antibody"]
        self.assertIn("88%", antibody["estimate"])
        self.assertIn("75%", antibody["qualification"])
        self.assertIn("170", antibody["qualification"])
        self.assertIn("Burdick", self.sources["6139668"]["catalog_note"])
        for item in self.sources["6139668"]["checks"]:
            self.assertNotIn("dialysis-hepatitis", item["results"])
        trial = self.obs["dialysis-desmyter"]
        for a, b in ((7, 197), (30, 191)):
            self.assertIn(f"{a}/{b}", trial["estimate"])
            self.assertIn(f"{a/b:.1%}", trial["qualification"])
        self.assertIn(f"{401 - (197 + 191)} fewer", trial["qualification"])
        sera = self.obs["dialysis-attrition"]
        for a, b in ((202, 248), (7, 9)):
            self.assertIn(f"{a}/{b}", sera["estimate"])
            self.assertIn(f"{a/b:.1%}", sera["uncertainty"])
        event = self.obs["dialysis-incident"]
        self.assertIn("denominator observed for infection is unclear", event["denominator"])
        self.assertIn("person-time", event["qualification"])
        self.assertEqual(event["study"], sera["study"])

    def test_lee_screening_subgroup_is_nested_and_followup_is_a_case(self):
        all_screen, ibd, course = (self.obs[i] for i in ("lee-conversion", "lee-ibd", "lee-course"))
        self.assertEqual(len({o["study"] for o in (all_screen, ibd, course)}), 1)
        self.assertIn(f"17/90 ({17/90:.1%})", all_screen["estimate"])
        self.assertIn(f"15/{83-5} ({15/78:.1%})", ibd["estimate"])
        self.assertIn("16 months", ibd["window"])
        self.assertIn("part of the 17", ibd["qualification"])
        self.assertIn("One persistently elevated result", course["denominator"])
        self.assertIn("14 of 17", course["qualification"])
        self.assertIn("7.1%", course["qualification"])
        self.assertEqual(build.index(self.data["followup"])["lee-history"]["timing"],
                         "Among later cases")
        for check in self.sources["29757355"]["checks"]:
            if "course" in str(check["results"]):
                self.assertIn("supplementary Table 5", check["label"])
        incidence = self.obs["cortis-incident"]
        self.assertIn("0.60–10.69", incidence["uncertainty"])
        self.assertIn("post-selection", incidence["uncertainty"])

    def test_felty_series_distinguishes_diagnosis_history_and_paired_followup(self):
        group = {o["id"].removeprefix("felty-toronto-"): o for o in self.obs.values()
                 if o["source"] == "596944"}
        self.assertEqual(set(group), {"marrow", "blood", "history", "paired", "later"})
        self.assertEqual({item["study"] for item in group.values()}, {"SIENKNECHT1977-FELTY"})
        marrow = group["marrow"]["estimate"]
        self.assertEqual([int(n) for n in re.findall(r"(\d+)/30", marrow)],
                         [21, 6, 3, 1, 17, 12])
        for n in (21, 21+6):
            self.assertIn(f"{n/30:.0%}", group["marrow"]["qualification"])
        self.assertIn("29/33", group["blood"]["estimate"])
        self.assertIn("41 episodes in 27/34", group["history"]["estimate"])
        self.assertIn("7 of the 12", group["paired"]["denominator"])
        self.assertIn("four had 17", group["later"]["estimate"])
        self.assertIn("separate from the initial 41", group["later"]["uncertainty"])
        phases = build.index(self.data["followup"])
        self.assertEqual(phases["felty-toronto-count"]["timing"], "Uncertain order")
        self.assertEqual(phases["felty-toronto-surgery"]["association"], "")
        self.assertNotEqual(group["history"]["study"], self.obs["felty-history"]["study"])
        self.assertEqual(self.entries["marrow-egress"]["focus"]["clinical"], "felty-history")

    def test_blood_transit_and_tissue_recovery_keep_their_own_denominators(self):
        gm = self.obs["marrow-gm"]
        for text in ("6.4 ± 0.6", "3.9 ± 0.5", f"{1-3.9/6.4:.0%}", "P < .01"):
            self.assertIn(text, gm["uncertainty"])
        self.assertIn("7 volunteers", gm["denominator"])
        skin = self.obs["marrow-gm-skin"]
        self.assertIn("No separate number", skin["denominator"])
        self.assertIn("five volunteers", skin["qualification"])
        self.assertEqual(self.sources["9423810"]["checks"][-1]["results"], ["marrow-gm"])
        self.assertIn("5–7 days", self.obs["marrow-anemia"]["estimate"])
        self.assertIn("3–4 days", self.obs["marrow-anemia"]["estimate"])
        self.assertIn("Brons abstract", self.obs["marrow-anemia"]["locator"])
        self.assertIn("six times", self.obs["marrow-lung"]["estimate"])
        self.assertIn("reference 22", self.obs["P01-H6"]["corroboration"])
        self.assertIn("assay-specific", self.obs["adhesion-directed"]["uncertainty"])

    def test_confirmation_of_related_readouts_has_limits(self):
        review = self.data["verification"]["records"]
        for key in ("nk-lysis", "siga-nasal", "langerhans-recall", "skin-eotaxin-receptor"):
            self.assertEqual(review[key], "additional")
        self.assertEqual(review["siga-nasal-history"], "abstract")
        self.assertIn("without specifying a peak", self.obs["nk-lysis"]["locator"])
        self.assertIn("slight difference", self.obs["langerhans-recall"]["locator"])
        self.assertEqual([c["results"] for c in self.sources["12193745"]["checks"]],
                         [["skin-eotaxin"], ["skin-eotaxin"], ["skin-eotaxin-receptor"]])
        self.assertEqual(self.sources["10868622"]["checks"][-1]["results"],
                         ["liver-tetramer-course"])
        self.assertIn("precise interval", self.obs["liver-tetramer-course"]["qualification"])

    def test_discrepant_secondary_tables_and_meeting_reports(self):
        self.assertIn("113 central line-associated", self.obs["bsi-class"]["qualification"])
        for c in self.sources["35661156"]["checks"]:
            self.assertNotIn("bsi-class", c["results"])
        for k in ("pcd-baseline", "pcd-state", "carrier-survey", "P06-P3"):
            self.assertEqual(self.obs[k]["access"], "Abstract")
            for c in self.sources[self.obs[k]["source"]]["checks"]:
                self.assertEqual(c["results"], [])
        self.assertIn("19 negative", self.obs["pcd-baseline"]["qualification"])
        self.assertIn("21 had negative", self.obs["pcd-baseline"]["estimate"])
        self.assertIn("two missing", self.obs["pcd-baseline"]["qualification"])
        self.assertIn(f"{29/45:.1%}", self.sources["42425271"]["catalog_note"])
        self.assertIn("43 of 54", self.obs["carrier-survey"]["estimate"])

    def test_new_warnings_are_outside_the_original_review(self):
        review = self.data["verification"]
        earlier = {r["source"] for r in review["notices"]}
        self.assertEqual(len(earlier), 8)
        self.assertNotIn("34256031", earlier)
        self.assertEqual({r["source"] for r in review["later_notices"]}, {"34256031", "18813111"})
        for row in review["later_notices"]:
            source = row["source"]
            self.assertTrue(self.sources[source]["pending_correction"])
            self.assertIn(self.sources[source]["notice"][:45], self.markdown["VERIFICATION.md"])
            self.assertEqual(set(row["records"]), {o["id"] for o in self.obs.values() if o["source"] == source})
        self.assertFalse(self.sources["25913272"].get("pending_correction"))
        self.assertIn("acknowledgments", self.sources["25913272"]["notice"])

    def test_airway_measurements_and_safety_use_distinct_units(self):
        o = self.obs
        self.assertIn("42 vs 40", o["cascade-width"]["denominator"])
        self.assertIn("−0.16 μm", o["cascade-width"]["estimate"])
        self.assertIn("45 vs 46", o["cascade-epithelium"]["denominator"])
        self.assertIn("28 vs 22", o["cascade-nose"]["estimate"])
        self.assertIn("22/59 vs 21/57", o["cascade-nose"]["estimate"])
        self.assertIn("1/59", o["cascade-influenza"]["estimate"])
        self.assertIn("unresolved", o["cascade-severe"]["estimate"])
        self.assertIn("471 vs 453", o["nav-volume"]["denominator"])
        self.assertIn("0.09 L", o["nav-volume"]["qualification"])
        self.assertIn("0.10 L", o["nav-volume"]["estimate"])
        self.assertIn("46/528 vs 46/531", o["nav-severe"]["estimate"])
        self.assertEqual(build.index(self.data["followup"])["cascade-paired"]["timing"],
                         "Group results only")

    def test_influenza_series_respect_study_and_time(self):
        pairs = build.index(self.data["followup"])
        o = self.obs
        self.assertEqual(pairs["sa-paired"]["timing"], "Among later cases")
        self.assertEqual(pairs["sa-rise-after"]["timing"], "Illness before testing")
        self.assertEqual(pairs["sa-stalk"]["timing"], "Earlier measurement")
        self.assertIn("52/77", o["sa-paired-hai"]["estimate"])
        self.assertIn("7/88", o["sa-serial-illness"]["estimate"])
        self.assertIn("150/230", o["soweto-hai"]["estimate"])
        self.assertIn("20/265", o["soweto-confirmed"]["estimate"])
        self.assertEqual(len({o[k]["study"] for k in
                              ("sa-paired-hai", "soweto-confirmed", "hiv-flu-strata")}), 3)
        self.assertEqual(o["sa-paired-hai"]["study"], o["sa-serial-illness"]["study"])

    def test_uncertain_timing_and_competing_events(self):
        pairs = build.index(self.data["followup"])
        for key in ("lad-third", "kingston-early", "prepare-sa-maternal"):
            self.assertEqual(pairs[key]["timing"], "Uncertain order")
        self.assertEqual(pairs["lad-cord"]["timing"], "Group results only")
        self.assertEqual(pairs["lad-fever"]["timing"], "Illness before testing")
        self.assertIn("4/17", self.obs["kingston-first"]["estimate"])
        self.assertIn("0/35", self.obs["kingston-first"]["estimate"])
        self.assertIn("ICU admission", self.obs["lyon-icu"]["window"])
        self.assertIn("study inclusion", self.obs["lyon-icu-dr"]["window"])
        self.assertIn("899, 886 and 650", self.obs["lyon-icu-dr"]["denominator"])
        self.assertIn("1.1–2.32", self.obs["lyon-icu-dr"]["uncertainty"])
        self.assertIn("design.subdistribution", self.obs["lyon-icu-dr"]["terms"])
        self.assertEqual(self.sources["40986015"]["registrations"], ["NCT02803346", "NCT04067674"])

    def test_antibody_comparisons_preserve_nested_endpoints(self):
        o = self.obs
        self.assertIn("72 hours", o["prepare-transfer"]["window"])
        self.assertIn("41/2,765", o["prepare-primary"]["estimate"])
        self.assertIn("14 cases", o["prepare-sa-hypoxemia"]["denominator"])
        self.assertIn("Holm-adjusted P = .100", o["prepare-sa-hypoxemia"]["uncertainty"])
        self.assertIn("Figure 2 caption", o["prepare-sa-birth"]["qualification"])
        for key in ("prepare-sa-disease", "prepare-sa-hypoxemia"):
            self.assertEqual(o[key]["context"]["frame"], "Timing uncertain")
        self.assertEqual(build.index(self.data["followup"])["prepare-sa-newborn"]["timing"],
                         "Earlier measurement")
        self.assertNotEqual(o["matisse-transfer"]["study"], o["prepare-transfer"]["study"])
        self.assertIn("0.79", o["kilifi-cord-admit"]["estimate"])
        self.assertIn("60 matched controls", o["kilifi-cord-admit"]["denominator"])

    def test_skin_visit_counts_and_original_registry_extraction(self):
        o = self.obs
        self.assertIn("44 vs 26", o["P03-H1"]["denominator"])
        self.assertIn("34 vs 22", o["P03-H1"]["corroboration"])
        self.assertIn("39 vs 26", o["adrn-intact"]["denominator"])
        self.assertIn("29 vs 20", o["adrn-curve"]["denominator"])
        self.assertEqual(o["adrn-lesion-series"]["study"], o["P03-H1"]["study"])
        self.assertIn("0.28", o["adrn-burden-series"]["estimate"])
        self.assertIn("−75.2%", o["explore-mean"]["estimate"])
        self.assertIn("66.7%", o["explore-easi"]["estimate"])
        self.assertIn("27 vs 25", o["explore-rna"]["denominator"])

    def test_skin_report_identity_and_counting_unit(self):
        k = self.obs["traski-simplex"]["source"]
        self.assertTrue(k.startswith("DIMDI-"))
        self.assertIn("EUDRACT-2019-000598-22", self.sources[k]["registrations"])
        self.assertIn("41 events", self.obs["traski-simplex"]["estimate"])
        self.assertIn("All 16", self.obs["tralo-tewl"]["denominator"])
        self.assertIn("57.9%", self.obs["tralo-hydration"]["qualification"])
        for field, value in (("url", "https://portal.dimdi.de/data/ctr/other.pdf"),
                             ("registrations", ["NCT04556461"]), ("access", "Registry results")):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "German clinical study report"):
                data = copy.deepcopy(self.data)
                build.index(data["studies"])[k][field] = value
                build.validate(data)

    def test_follow_up_means_and_single_visit_thresholds(self):
        for key in ("iron-mean-zpp", "iron-year-receptor"):
            self.assertIn("6- and 12-month", self.obs[key]["window"])
        self.assertEqual(self.obs["iron-mean-zpp"]["context"]["readout"], "Red cell biochemistry")
        self.assertEqual(self.obs["iron-year-status"]["context"]["readout"], "Response classification")
        self.assertIn("6.1 vs 7.8", self.obs["iron-year-receptor"]["estimate"])
        self.assertIn("5/42 vs 9/45", self.obs["iron-recovery-zpp"]["estimate"])

    def test_regulatory_report_identity_and_population_are_preserved(self):
        for key, bad in (("FDA-125166-MedR", {"registrations": []}),
                         ("FDA-215014-IntegratedR", {"year": "2000"}),
                         ("FDA-218276-IntegratedR", {"url": self.sources["FDA-215014-IntegratedR"]["url"]})):
            data = copy.deepcopy(self.data)
            build.index(data["studies"])[key].update(bad)
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "FDA review"):
                build.validate(data)
        self.assertIn("1/43 vs 4/44", self.obs["triumph-serious"]["estimate"])
        self.assertIn("0/43 vs 4/44", self.obs["triumph-serious"]["estimate"])
        for key, number in (("pegasus-airway", "1 of 41"), ("pegasus-grouped", "6/41"),
                            ("pegasus-hgb", "3.84"), ("pegasus-all-values", "2.69"),
                            ("alpha-ldh", "−8.7"), ("alpha-c3-visits", "14.4% vs 29.4%"),
                            ("apply-estimate", "80.2"), ("apply-missing", "81.5"),
                            ("appoint-missing", "31/40")):
            self.assertIn(number, self.obs[key]["estimate"])

    def test_randomization_safety_and_crossovers_keep_their_own_denominators(self):
        self.assertIn("310 randomized, 309", self.obs["reach2-day"]["denominator"])
        self.assertIn("0/152 versus 3/150", self.obs["reach2-ebv"]["estimate"])
        self.assertIn("10/152 (7%) vs 5/150", self.obs["reach2-sepsis"]["estimate"])
        compact = self.obs["hae-respiratory"]
        self.assertIn("1/43 vs 3/44 and 8/43 vs 3/42", compact["estimate"])
        self.assertIn("EG000 vs EG002 and EG001 vs EG003", compact["locator"])
        self.assertIn("9/86 vs 6/86", self.obs["hae-pooled"]["estimate"])
        self.assertIn("82 crossed over", self.obs["hae-attacks"]["denominator"])
        self.assertIn("da.incidence-rate-people", self.obs["varsity-adverse"]["terms"])
        self.assertNotIn("da.incidence-rate-episodes", self.obs["varsity-adverse"]["terms"])
        self.assertIn("152/383", self.obs["varsity-scope"]["estimate"])
        for key, num in (("stardust-response", "83/219"), ("stardust-observed", "83/193"),
                         ("stardust-carried", "88/219"), ("stardust-ulcers", "31/219")):
            self.assertIn(num, self.obs[key]["estimate"])
        self.assertIn("Avoidance vs consumption", self.obs["leap-uri-pooled"]["contrast"])
        self.assertIn("337 vs 470", self.obs["leap-uri-pooled"]["estimate"])
        self.assertIn("187 vs 57 reports", self.obs["palisade-uri"]["estimate"])
        self.assertIn("8/60 vs 13/35", self.obs["poised-late"]["estimate"])
        self.assertTrue(self.sources["31522849"]["pending_correction"])

    def test_public_summary_checks_ratios_without_turning_examples_into_counts(self):
        # Cochrane CD015719, Main findings. Pairs of rounded figures, not events.
        illustrations = {"current": (543, 597), "current-serious": (211, 556),
                         "current-mortality": (88, 60), "transplant": (789, 789),
                         "transplant-mortality": (486, 430)}
        for name, (treated, comparator) in illustrations.items():
            oid = "ig-meta-" + name
            result = self.obs[oid]
            self.assertEqual(result["source"], "43152433")
            self.assertEqual(result["estimate"], f"Risk ratio {treated / comparator:.2f}.")
            self.assertNotIn(f"{treated}/{comparator}", result["denominator"])
            self.assertEqual(self.data["verification"]["records"][oid], "additional")
        self.assertIn("must not be used as event counts", self.sources["43152433"]["catalog_note"])

    def test_distinct_followup_denominators_and_source_conflicts(self):
        sepsis = self.obs["asplenia-sepsis"]
        admission = self.obs["asplenia-admitted"]
        self.assertIn("180 days", sepsis["window"])
        self.assertIn("20,132", sepsis["denominator"])
        self.assertIn("372 deaths after 2,243 admissions", admission["estimate"])
        self.assertEqual(admission["context"]["frame"], "Course in diagnosed cases")
        self.assertIn("30 days from hospitalization", admission["window"])
        self.assertEqual(sepsis["study"], admission["study"])
        self.assertIn("four assays in three people", self.obs["vitiligo-target"]["denominator"])
        self.assertIn("41 volunteers", self.obs["flu-challenge-memory"]["denominator"])
        self.assertIn("Eight of 158", self.obs["pcd-ever"]["estimate"])
        self.assertIn("111–121", self.obs["influenza-secretion"]["uncertainty"])
        self.assertIn("day −2", self.obs["influenza-secretion"]["window"])
        self.assertIn("day 2", self.obs["influenza-secretion"]["window"])
        for percentage in ("85%", "86%"):
            self.assertIn(percentage, self.obs["xla-earlier"]["estimate"])
        self.assertIn("excluded", self.sources["37219739"]["catalog_note"])

    def test_historical_dialysis_trial_reading_depth_and_timing(self):
        grades = self.data["verification"]["records"]
        for key in ("dialysis-desmyter", "desmyter-cases"):
            self.assertEqual(grades[key], "additional")
        self.assertEqual(grades["dialysis-antibody"], "additional")
        self.assertEqual(grades["dialysis-hepatitis"], "abstract")
        self.assertIn("435 patients", self.sources["6139668"]["catalog_note"])
        self.assertIn("401 patients", self.obs["dialysis-desmyter"]["denominator"])
        self.assertIn("7/201", self.obs["desmyter-review-infection"]["estimate"])
        self.assertIn("five of seven", self.obs["desmyter-cases"]["estimate"])
        self.assertEqual(build.index(self.data["followup"])["desmyter-cases"]["timing"],
                         "Uncertain order")

    def test_recheck_retains_reported_and_inferred_counts(self):
        reading = self.data["verification"]["records"]
        for oid in ("siga-response", "siga-history"):
            self.assertEqual(reading[oid], "article")
        self.assertIn("35 responders", self.obs["siga-history"]["denominator"])
        self.assertIn("33 is inferred", self.obs["siga-history"]["uncertainty"])
        self.assertIn("26/32", self.obs["siga-response"]["estimate"])
        self.assertIn("4/26", self.obs["ataxia-history"]["estimate"])
        self.assertEqual(self.sources["29432648"]["registrations"], ["NCT00438048"])
        self.assertIn("72 participants", self.obs["saliva-tears"]["denominator"])
        self.assertIn("76 enrolled", self.obs["saliva-tears"]["denominator"])
        for oid, text in [("pawar-serious", "13,198"), ("pawar-bacterial", "13,221"),
                          ("pawar-abatacept", "10,414"), ("menc-child", "25 children")]:
            self.assertIn(text, self.obs[oid]["denominator"])
        self.assertIn("16 of 50", self.entries["meningococcal-recall"]["host"])

    def test_family_distinctions_keep_scientific_capitalization(self):
        for family in self.data["families"]:
            self.assertIn("Keep distinct — " + family["distinction"], self.markdown["ATLAS.md"])

    def test_published_inventory(self):
        self.assertEqual((len(self.entries), len(self.obs), len(self.sources), len(self.terms)),
                         (286, 2859, 1230, 1561))
        self.assertEqual(Counter(o["arm"] for o in self.obs.values()),
                         {"HOST": 1798, "PATHOGEN": 933, "CONTEXT": 128})
        self.assertEqual(sum(s["access"] == "Abstract" for s in self.sources.values()), 21)
        self.assertEqual(sum(o["access"] == "Abstract" for o in self.obs.values()), 32)
        self.assertEqual(len(self.data["registrations"]), 314)
        self.assertEqual(sum(bool(s["registrations"]) for s in self.sources.values()), 389)
        self.assertEqual(sum(q["link"] == "HOST only" for q in self.entries.values()), 0)

    def test_trial_marker_analysis_keeps_the_regulatory_qualification(self):
        trial = self.sources["40305711"]
        self.assertEqual(trial["registrations"], ["NCT03812263", "NCT06282432"])
        self.assertIn("fda.gov", trial["notice_url"])
        for key, n in [("lad-cd18", "Seven"), ("lad-cd11a", "All nine")]:
            self.assertTrue(self.obs[key]["denominator"].startswith(n))
            self.assertEqual(self.obs[key]["access"], "Regulatory review")
        self.assertIn("uninterpretable", self.obs["lad-admissions"]["estimate"])
        self.assertNotIn("lad-admissions", self.data["plots"])

    def test_measurements_cover_each_observation_once(self):
        page = self.markdown["MEASURES.md"]
        found = re.findall(r"\]\(EVIDENCE.md#([a-z0-9.-]+)\)", page)
        self.assertCountEqual(found, [k.lower() for k in self.obs])
        rows = dict(re.findall(r'^\| <a id="([^"]+)"></a>(.*)$', page, re.M))
        self.assertEqual(len(rows), len(self.obs))
        for k, obs in self.obs.items():
            line = rows[k.lower()]
            self.assertIn(f"(SOURCES.md#{obs['source'].lower()})", line)
            for t in obs["terms"]:
                self.assertIn(f"(DICTIONARY.md#{t.lower()})", line)

    def test_separate_reports_and_denominators(self):
        self.assertEqual(self.obs["mf-first"]["study"], self.obs["mf-relative"]["study"])
        self.assertNotEqual(self.obs["mf-first"]["denominator"], self.obs["mf-cases"]["denominator"])
        self.assertEqual(self.obs["gbs-surveillance"]["source"], self.obs["gbs-six"]["source"])
        self.assertNotEqual(self.obs["gbs-surveillance"]["study"], self.obs["gbs-six"]["study"])
        self.assertIn("246", self.obs["four-season-illness"]["denominator"])
        self.assertIn("four-season-cases", self.entries["cellular-readouts"]["observations"])
        self.assertIn("136", self.obs["ulcer-recurrence"]["denominator"])
        self.assertEqual(self.obs["measles-pairs"]["arm"], "CONTEXT")
        self.assertIn("30765242", {r["source"] for r in self.data["review"]})
        self.assertNotIn("30765242", self.sources)

    def test_population_and_outcome_reconciliation(self):
        for oid, field, text in [
            ("pal-days", "denominator", "214 randomized"),
            ("pal-among", "denominator", "67 versus 104"),
            ("airway-transport", "denominator", "excluded one"),
            ("ms-ig", "estimate", "17 people"),
            ("ms-ig-classes", "qualification", "one serious"),
            ("apippra-alto", "denominator", "110 versus 103"),
            ("rsv-older-hospital", "qualification", "missed visits"),
            ("flu-watch-serology", "denominator", "1,431 of 1,703"),
        ]:
            self.assertIn(text, self.obs[oid][field])
        for one, two in [("rsv-admissions", "rsv-very-severe"),
                         ("cmv-kidney-monitor", "cmv-kidney-replication")]:
            self.assertEqual(self.obs[one]["denominator"], self.obs[two]["denominator"])
            self.assertEqual(self.obs[one]["source"], self.obs[two]["source"])
            self.assertNotEqual(self.obs[one]["context"]["endpoint"],
                                self.obs[two]["context"]["endpoint"])

    def test_dissertation_preserves_the_trial_and_the_counting_unit(self):
        reference = "DNB-1202043739"
        self.assertEqual(self.sources[reference]["access"], "Doctoral dissertation")
        for oid in ("gm-people", "gm-episodes", "gm-devices"):
            self.assertEqual(self.obs[oid]["study"], self.obs["gm-expression"]["study"])
            self.assertEqual(self.obs[oid]["source"], reference)
        self.assertIn("13/19", self.obs["gm-people"]["estimate"])
        self.assertIn("28 vs 27", self.obs["gm-episodes"]["estimate"])
        self.assertIn("unresolved", self.obs["gm-ventilation"]["window"])
        self.assertIn("34/45", self.obs["c1q-ever"]["estimate"])
        a = copy.deepcopy(self.data)
        build.index(a["studies"])[reference]["url"] = "https://d-nb.info/1068208236/34"
        with self.assertRaisesRegex(ValueError, "German National Library"):
            build.validate(a)

    def test_source_conflicts_remain_visible(self):
        for source, issue, oid, evidence in (
            ("26119135", "Table 3 gives six", "c1q-history", "16 with both"),
            ("14670782", "193", "meningitis-survivors", "71/107"),
            ("29435314", "579", "celiac-healing", "597"),
            ("26843153", "medians", "iron-markers", "geometric means"),
            ("25653453", "5–6%", "tcell-memory-share", "8,507"),
        ):
            with self.subTest(source=source):
                report = self.sources[source]
                self.assertIn(issue, report.get("notice", "") + report.get("catalog_note", ""))
                self.assertEqual(self.obs[oid]["source"], source)
                self.assertIn(evidence, self.obs[oid]["estimate"])
                self.assertIn(issue, self.markdown["SOURCES.md"])

    def test_denominators_and_observation_order(self):
        for oid, field, text in (
            ("ms-toxoid", "denominator", "16/67 vs 18/33"),
            ("recovery-function", "denominator", "450 assessed among 751"),
            ("hlh-assays", "denominator", "276 had all three"),
            ("myeloma-cohort-response", "qualification", "monitoring ended at immunization"),
            ("mepari-illness", "qualification", ".025 cutoff"),
            ("mali-detection", "denominator", "251 of 547"),
            ("hiv-node-change", "outcome", "frequency"),
            ("transfer-frequency", "denominator", "19 evaluable"),
            ("prose-illness", "qualification", "counts per child"),
            ("rsv-surveillance", "denominator", "860"),
            ("cold-symptoms", "denominator", "Three affected adults returned"),
        ):
            with self.subTest(observation=oid):
                self.assertIn(text, self.obs[oid][field])
        self.assertEqual(self.obs["rsv-challenge-illness"]["access"], "Article table and abstract")
        self.assertNotEqual(self.obs["rsv-challenge-illness"]["access"],
                            self.obs["rsv-challenge-b"]["access"])
        self.assertEqual(self.obs["rsv-challenge-illness"]["source"],
                         self.obs["rsv-challenge-b"]["source"])

    def test_clinical_ascertainment_and_registry_scope(self):
        for key in ("cilia-exacerbations", "cftr-flares", "cvid-diary"):
            self.assertEqual(self.obs[key]["arm"], "CONTEXT")
            self.assertNotIn("endpoint", self.obs[key]["context"])
        self.assertEqual(self.obs["cvid-viral"]["context"]["endpoint"], "Detection or carriage")
        microbiology = self.sources["36976651"]
        self.assertEqual(microbiology["population_groups"], ["Children and adolescents", "Adults"])
        self.assertEqual(microbiology["population_basis"], "Study description")
        self.assertIn("85 aged 12–17", microbiology["catalog_note"])
        self.assertIn("Table S1", microbiology["checks"][0]["label"])
        reg = build.index(self.data["registrations"])["NCT04038047"]
        self.assertTrue(reg["eligibility"])
        self.assertEqual(self.sources["36976651"]["registrations"], [reg["id"]])
        self.assertEqual(self.sources["37845149"]["registrations"], [reg["id"]])
        self.assertEqual(self.obs["cftr-transport"]["study"], self.obs["promise-persistence"]["study"])
        self.assertEqual(self.entries["airway-hydration"]["link"], "Shared cohort")

    def test_opera_preserves_thresholds_and_serious_event_counts(self):
        q = self.entries["joint-targets"]
        self.assertEqual(q["link"], "Shared trial")
        self.assertEqual(q["focus"]["trace"], "opera-window")
        self.assertIn("no recorded TNF inhibitor use", q["clinical"])
        self.assertNotIn("untreated", q["clinical"])
        row = build.index(self.data["followup"])["opera-window"]
        self.assertEqual(row["timing"], "Group results only")
        self.assertEqual(row["measurement"], "opera-remission")
        self.assertEqual(row["clinical"], "opera-serious")
        for key in ["opera-low", "opera-remission", "opera-serious"]:
            self.assertEqual(self.obs[key]["source"], "23434570")
            self.assertEqual(self.obs[key]["access"], "Article and tables")
        self.assertIn("78% vs 71%", self.obs["opera-low"]["qualification"])
        self.assertIn("P = 0.0008", self.obs["opera-remission"]["uncertainty"])
        safety = self.obs["opera-serious"]
        self.assertIn("Three serious infections in each group", safety["estimate"])
        self.assertIn("distinct people", safety["denominator"])
        self.assertIn("after withdrawal", safety["qualification"])
        self.assertEqual(safety["context"]["ascertainment"], "Trial adverse event")
        self.assertIn("170 people attending", self.sources["23434570"]["catalog_note"])

    def test_source_subgroups_keep_their_own_denominators_and_locations(self):
        tonsils = self.sources["38301653"]
        self.assertEqual(tonsils["study_setting"], "Multi-country")
        self.assertIn("Newcastle upon Tyne", tonsils["catalog_note"])
        self.assertIn("Barcelona", tonsils["catalog_note"])
        self.assertIn("one center", self.sources["28855902"]["catalog_note"])
        self.assertIn("seven of 24", self.sources["42928785"]["catalog_note"].lower())
        graft = self.sources["28620390"]
        self.assertEqual(graft["population_groups"], ["Adults", "Older adults"])
        self.assertIn("does not describe the donors", graft["catalog_note"])

    def test_context_is_typed_and_missingness_is_explicit(self):
        for name, key, field, value, message in [
            ("observations", "cvid-diary", "context", self.obs["cvid-viral"]["context"],
             "inconsistent with arm"),
            ("observations", "cvid-diary", "context", {"site": "unknown", "readout": "Organ function"},
             "invalid context"),
            ("studies", "37845149", "registrations", ["NCT99999999"], "unknown registrations"),
            ("studies", "36976651", "population_basis", "", "age provenance"),
            ("studies", "36976651", "population_groups", [], "age provenance"),
            ("studies", "37845149", "includes", ["HYPOTHETICAL"], "unknown includes"),
            ("review", "varicella-global", "source", "37845149", "withheld source"),
        ]:
            with self.subTest(key=key, field=field):
                data = copy.deepcopy(self.data)
                build.index(data[name])[key][field] = value
                with self.assertRaisesRegex(ValueError, message):
                    build.validate(data)

    def test_chapters_cite_both_arms_in_each_family(self):
        self.assertEqual(set(build.index(self.data["chapters"])), set(build.index(self.data["families"])))
        for ch in self.data["chapters"]:
            with self.subTest(chapter=ch["id"]):
                refs = [i for s in ch["sections"] for i in s["observations"]]
                self.assertTrue({"HOST", "PATHOGEN"} <= {self.obs[k]["arm"] for k in refs})
                self.assertIn(ch["title"], self.markdown["ATLAS.md"])
        d = copy.deepcopy(self.data)
        d["chapters"][0]["sections"][0]["observations"] = ["cftr-flares"]
        with self.assertRaisesRegex(ValueError, "unknown observations"):
            build.validate(d)

    def test_tissue_guide_points_to_measured_terms_and_donors(self):
        page = self.markdown["TISSUES.md"]
        for ch in self.data["chapters"]:
            section = build.tissue_section(ch)
            tissue = section["anatomy"]
            self.assertIn(tissue["place"], page)
            self.assertIn(build.md(tissue["limit"]), page)
            self.assertEqual(self.entries[tissue["question"]]["family"], ch["id"])
            for oid in section["observations"]:
                record = self.obs[oid]
                self.assertIn(build.md(record["denominator"]), page)
                self.assertIn("EVIDENCE.md#" + oid.lower(), page)
        for t in self.terms.values():
            if t["type"] in ("cell or cell state", "tissue or compartment"):
                self.assertIn("DICTIONARY.md#" + t["id"], page)
        d = copy.deepcopy(self.data)
        t = build.tissue_section(d["chapters"][0])["anatomy"]
        t["terms"].append("site.decidua")
        with self.assertRaisesRegex(ValueError, "need a cited observation"):
            build.validate(d)
        d["chapters"][0]["sections"] = []
        with self.assertRaisesRegex(ValueError, "exactly one tissue"):
            build.validate(d)

    def test_anatomy_and_follow_up_denominators(self):
        for k, field, expected in (
            ("femur-map", "denominator", "eight in both sets"),
            ("neonatal-plasma", "denominator", "202"),
            ("ureca-colds", "denominator", "66 infants"),
            ("ureca-visits", "denominator", "38 symptomatic"),
            ("petite-tetanus", "denominator", "383 and 391"),
            ("petite-eczema", "estimate", "89/1,205"),
            ("petite-impetigo", "estimate", "143/1,205"),
            ("marrow-repeat", "denominator", "One returning participant"),
            ("turnover-half", "uncertainty", "SD"),
        ):
            with self.subTest(record=k):
                self.assertIn(expected, self.obs[k][field])
        self.assertEqual(build.shared_labels(self.entries["skin-presentation"],
                                             self.obs, self.sources), (["NCT00120523"], []))
        self.assertNotEqual(self.obs["epidermal-trial"]["study"],
                            self.obs["petite-eczema"]["study"])

    def test_definition_matches_the_observation(self):
        # Naming a disease or a probe alone leaves the measured outcome unspecified.
        for key in ("ms-toxoid", "myeloma-cohort-stage", "promise-samples"):
            data = copy.deepcopy(self.data)
            row = build.index(data["observations"])[key]
            row["terms"] = [t for t in row["terms"] if self.terms[t]["type"] not in
                            ("clinical event", "host measurement", "design or analysis term")]
            self.assertTrue(row["terms"])
            with self.assertRaisesRegex(ValueError, "missing direct outcome or design definition"):
                build.validate(data)
        for key in ("ra-air", "melanoma-infection", "rheum-igg", "myeloma-cohort-stage"):
            self.assertIn("ev.serious-or-severe-infection", self.obs[key]["terms"])
            self.assertNotIn("ev.serious-infection-adverse-event", self.obs[key]["terms"])
        self.assertIn("ev.serious-infection-adverse-event", self.obs["P02-P3"]["terms"])
        self.assertIn("read.node-yield", self.obs["node-yield"]["terms"])
        self.assertIn("read.node-frequency", self.obs["hiv-node-change"]["terms"])
        self.assertIn("hm.antibody-threshold-attainment", self.obs["nkr-antibody"]["terms"])
        self.assertIn("hm.humoral-vaccine-response", self.obs["ms-toxoid"]["terms"])

    def test_all_clinical_observations_have_a_reverse_path(self):
        index = self.markdown["CLINICAL.md"].split('<a id="clinical"></a>')[-1]
        found = re.findall(r"\]\(EVIDENCE.md#([a-z0-9.-]+)\)", index)
        expected = [k.lower() for k, v in self.obs.items() if v["arm"] == "PATHOGEN"]
        self.assertCountEqual(found, expected)
        self.assertEqual(len(self.data["clinical"]), 97)
        for route in self.data["clinical"]:
            ids = route["observations"]
            self.assertEqual(self.obs[ids[0]]["arm"], "PATHOGEN")
            self.assertIn("HOST", {self.obs[i]["arm"] for i in ids})
            self.assertIn(route["id"], self.markdown["CLINICAL.md"])

    def test_direct_study_and_overlapping_reporting(self):
        for key, expected in [("airway-hydration", (["NCT04038047"], [])),
                              ("ciliary-transport", ([], [])),
                              ("target-remission", ([], ["NCT02435849"]))]:
            self.assertEqual(build.shared_labels(self.entries[key], self.obs, self.sources), expected)
        reports, groups, registries = build.source_index(self.data, self.obs, self.sources)
        self.assertEqual(set(reports), set(self.sources))
        self.assertEqual(set(groups["NCT04038047"]), {"36976651", "37845149"})
        self.assertIn("NCT04038047", registries)
        self.assertNotIn("30765242", reports)
        self.assertCountEqual(reports["28296257"], self.entries["gland-response"]["observations"])
        self.assertEqual(groups["TRACTISS"], ["28296257"])

    def test_registry_setting_and_participant_evidence(self):
        registries = [s for s in self.sources.values() if s["id"].startswith("NCT")]
        for s in registries:
            with self.subTest(source=s["id"]):
                self.assertTrue(s["study_setting"])
                self.assertTrue(s["population_groups"])
        self.assertEqual(self.sources["NCT03562377"]["study_setting"], "Canada and the United States")
        balistad = self.sources["NCT04447417"]
        self.assertEqual(balistad["population_groups"], ["Children and adolescents", "Adults"])
        self.assertIn("safety table", balistad["catalog_note"])
        self.assertIn("Table III", balistad["checks"][0]["label"])

    def test_population_counts_use_reports_and_reported_participants(self):
        reports = build.family_sources("F02", self.data, self.obs, self.sources)
        self.assertEqual(sum(r["id"] == "28296257" for r in reports), 1)
        self.assertEqual(len({s["id"] for s in reports}), len(reports))
        partial = [{"population_groups": ["Adults", "Older adults"], "study_setting": "Spain"},
                   {"population_groups": [], "study_setting": "", "age_headings": ["Child"]}]
        self.assertEqual(build.population_counts(partial), [2, 0, 0, 0, 0, 1, 1, 1, 1])
        text = self.markdown["COVERAGE.md"].split('id="family-populations"')[1].split("## What connects")[0]
        for k, f in build.index(self.data["families"]).items():
            distinct = {self.obs[i]["source"] for q in self.entries.values() if q["family"] == k
                        for i in q["observations"]}
            distinct.update(self.obs[r["observation"]]["source"]
                            for x in self.data["network"]["experiments"] if x["family"] == k for r in x["results"])
            self.assertIn(f"[{f['name']}](TISSUES.md#{k.lower()}) | {len(distinct)} |", text)
        self.assertIn(f"| All distinct reports | {len(self.sources)} |", text)

    def test_corrected_results_and_paired_study_registers(self):
        self.assertIn("33460295", self.sources["28296257"]["notice"])
        corrected = self.obs["tractiss-systemic"]
        self.assertIn("0.79", corrected["estimate"])
        self.assertIn("0.59–1.07", corrected["uncertainty"])
        self.assertIn("33460295", corrected["locator"])
        self.assertEqual(self.obs["tractiss-events"]["arm"], "PATHOGEN")
        self.assertIn("1.71", self.obs["tractiss-flow"]["estimate"])
        self.assertEqual(set(self.sources["28296257"]["registrations"]),
                         {"ISRCTN65360827", "EUDRACT-2010-021430-64"})
        for key, name in [("NCT04038047", "ClinicalTrials.gov"), ("ISRCTN65360827", "ISRCTN"),
                          ("DRKS00010050", "German Clinical Trials Register"),
                          ("EUDRACT-2010-021430-64", "EU Clinical Trials Register")]:
            self.assertEqual(build.trial_register(key)[0], name)
        for bad in ("ISRCTN123", "DRKS00010050/abc", "NCT0001234", "EUDRACT-2011"):
            with self.assertRaisesRegex(ValueError, "Invalid trial identifier"):
                build.trial_register(bad)

    def test_distinguish_people_events_and_repeat_measurements(self):
        safety = self.obs["varsity-adverse"]
        self.assertIn("103/383 vs 124/386", safety["estimate"])
        self.assertIn("people with an event", safety["qualification"])
        self.assertIn("126 days", safety["window"])
        seavue = self.obs["seavue-serious"]
        self.assertIn("4/191 vs 5/195", seavue["estimate"])
        self.assertIn("four vs six events", seavue["estimate"])
        self.assertIn("week 52 visit", seavue["window"])
        self.assertIn("95 on ustekinumab and 58 on placebo", self.obs["uniti-biopsy"]["denominator"])
        self.assertIn("−2.4 vs −1.0", self.obs["uniti-biopsy"]["estimate"])
        self.assertIn("nine positive and 34 negative", self.obs["liver-poly-event"]["denominator"])
        self.assertIn("24 of 49", self.obs["liver-poly-event"]["estimate"])
        self.assertIn("22/22, 20/21 and 18/19", self.obs["bliss-earlier"]["estimate"])
        self.assertIn("430–1,600 vs 320–873", self.obs["critical-monocytes"]["uncertainty"])

    def test_follow_up_samples_can_be_smaller_than_enrollment(self):
        graft = self.obs["bmt0201-graft"]
        self.assertIn("143 evaluable recipients", graft["denominator"])
        self.assertIn("129 for naive T cells", graft["denominator"])
        early = self.obs["transplant-early"]
        self.assertIn("121 randomized", early["denominator"])
        self.assertIn("25, 24, 22 and 22 for CD4", early["denominator"])
        self.assertIn("17.78–58.71", early["uncertainty"])
        self.assertIn("preemptive treatment or disease", self.obs["liver-poly-event"]["qualification"])

    def test_clinical_denominators_and_outcomes_are_specific(self):
        self.assertIn("95 and 103 infants", self.obs["sa-titers"]["denominator"])
        self.assertIn("19/1,026 (1.9%) vs 37/1,023", self.obs["sa-infant"]["estimate"])
        self.assertIn("0.2–82.1%", self.obs["sa-mothers-hiv"]["uncertainty"])
        self.assertIn("76% vs 62%", self.obs["airway-flare"]["estimate"])
        self.assertIn("41% vs 16%", self.obs["airway-flare"]["estimate"])
        self.assertIn("90 daily observations", self.obs["hae-protein"]["denominator"])
        self.assertIn("week 3", self.obs["hae-attacks"]["window"])
        self.assertIn("11/34", self.obs["ema-safety"]["estimate"])
        self.assertIn("8/23", self.obs["ema-safety"]["estimate"])
        self.assertIn("13/24 had 23", self.obs["cardinal-events"]["estimate"])
        self.assertIn("exit food challenge", self.obs["palisade-events"]["window"])

    def test_episode_counts_use_the_population_eligible_for_each_outcome(self):
        for name, text in [
            ("ch-sot-burden", "221/646"), ("ch-sot-icu", "27/691"),
            ("ch-sot-deaths", "696 episodes"), ("uk-isa-admit", "159 of 207"),
            ("luanda-tested", "45/374"), ("luanda-death-or-impairment", "68/451"),
            ("xla-followup", "42/201"), ("xla-followup", "24/101"),
            ("iowa-detection", "26/39 to 17/39"), ("brazil-ms-events", "47 episodes"),
        ]:
            with self.subTest(name=name):
                self.assertIn(text, self.obs[name]["estimate"])
        self.assertIn("Five began", self.obs["ch-sot-icu"]["denominator"])
        self.assertIn("milder infections", self.obs["xla-followup"]["qualification"])
        self.assertIn("17 patients", self.obs["uk-isa-admit"]["denominator"])

    def test_discrepant_reports_preserve_both_readings(self):
        self.assertIn("24 affected people", self.obs["uk-isa-all"]["estimate"])
        self.assertIn("25 people", self.obs["uk-isa-admit"]["qualification"])
        self.assertEqual(self.obs["uk-isa-all"]["study"], self.obs["uk-isa-admit"]["study"])
        for fragment in ("13 infections", "seven infectious episodes"):
            self.assertIn(fragment, self.obs["vexas-japan-events"]["estimate"])
        for fragment in ("1.46–5.77", "P = .002", "P < .001"):
            self.assertIn(fragment, self.obs["sot-independent"]["uncertainty"])

    def test_links_to_additional_analyses_preserve_differences(self):
        trial = self.obs["tralo-trial-summary"]
        self.assertEqual(trial["study"], self.obs["tralo-tetanus"]["study"])
        self.assertEqual(trial["access"], "Abstract and regulatory review")
        for fragment in ("79/86", "80/87"):
            self.assertIn(fragment, trial["estimate"])
        self.assertIn("Table 10", trial["locator"])
        self.assertIn("physician-attended", self.obs["neonatal-rsv"]["estimate"])
        self.assertIn("41/291", self.obs["neonatal-rsv"]["estimate"])
        self.assertIn("22", self.obs["neonatal-rsv"]["estimate"])
        self.assertIn("402", self.obs["neonatal-panel"]["denominator"])
        self.assertIn("five patients", self.obs["aid-early"]["denominator"])
        self.assertIn("6–10", self.obs["icu-regulatory-first"]["estimate"])
        self.assertEqual(self.obs["xla-followup"]["role"], "Composite outcome")

    def test_mite_antibody_subsets_and_reporting_units(self):
        pair = self.entries["mite-comparisons"]["focus"]
        self.assertEqual((pair["trace"], pair["relation"]), ("matic-window", "Group results only"))
        for k in ("matic-block", "matic-symptoms", "matic-upper", "matic-nose", "matic-igg4"):
            self.assertEqual(self.obs[k]["study"], "NCT04145219")
        self.assertIn("103 and 140", self.obs["matic-block"]["denominator"])
        self.assertIn("178 and 184", self.obs["matic-igg4"]["denominator"])
        self.assertIn("693 of 727", self.obs["matic-symptoms"]["denominator"])
        for k, people, episodes in [("matic-upper", "22/727", "29 vs 53"),
                                    ("matic-nose", "185/727", "250 vs 206")]:
            self.assertIn(people, self.obs[k]["estimate"])
            self.assertIn(episodes, self.obs[k]["estimate"])
            self.assertIn("seven days after the last dose", self.obs[k]["window"])
            self.assertIn("for this term", self.obs[k]["qualification"])
        timeline = build.index(self.data["followup"])["matic-window"]
        self.assertIn("seven days after the last dose", timeline["sequence"])
        self.assertIn("overlap", self.sources["26240793"]["catalog_note"])
        self.assertIn("32 and 33", self.obs["matic-brazil"]["denominator"])
        self.assertIn("34 active and 31", self.obs["matic-brazil"]["denominator"])

    def test_full_text_error_labels_follow_figures(self):
        self.assertIn("SD", self.sources["41611123"]["catalog_note"])
        for key in ("peli-basal", "peli-structure"):
            self.assertIn("Standard errors", self.obs[key]["uncertainty"])
            self.assertIn("Figure", self.obs[key]["locator"])

    def test_invalid_records_fail_closed(self):
        for name, field, value, reason in [
            ("entries", "observations", ["unknown-id"], "unknown observations"),
            ("entries", "observations", ["P01-H2", "P01-H2"], "duplicates"),
            ("entries", "link", "HOST only", "wrong arms"),
            ("entries", "link", "Separate studies", "overlapping studies"),
            ("observations", "arm", "BOTH", "unknown arm"),
            ("observations", "denominator", "", "missing denominator"),
            ("observations", "locator", "", "missing locator"),
            ("observations", "uncertainty", "", "missing uncertainty"),
            ("observations", "terms", ["missing"], "unknown terms"),
            ("observations", "source", "123", "unknown source"),
            ("studies", "url", "https://example.com/", "Wrong PMID"),
            ("studies", "reading", "invalid", "HTTPS"),
            ("terms", "parent", "missing", "unknown parent"),
        ]:
            with self.subTest(field=field, reason=reason):
                data = copy.deepcopy(self.data)
                data[name][0][field] = value
                with self.assertRaisesRegex(ValueError, reason):
                    build.validate(data)

    def test_plot_groups_and_percent_scale(self):
        key = "bliss-serious"
        self.assertEqual(len(self.data["plots"][key]["values"]), 3)
        for groups in (["A", "B"], ["A", "B", "A"], ["A", "", "C"]):
            data = copy.deepcopy(self.data)
            data["plots"][key]["groups"] = groups
            with self.assertRaisesRegex(ValueError, "distinct group"):
                build.validate(data)
        data = copy.deepcopy(self.data)
        data["plots"][key]["values"] = ["275", "7.0", "7.3"]
        with self.assertRaisesRegex(ValueError, "percentage scale"):
            build.validate(data)

    def test_invalid_plot_values(self):
        for values in [["0.21", "6.10"], ["6.20", "0.21"]]:
            data = copy.deepcopy(self.data)
            data["plots"]["P01-H2"]["values"] = values
            with self.assertRaisesRegex(ValueError, "plotted value"):
                build.validate(data)

    def test_duplicate_observation(self):
        data = copy.deepcopy(self.data)
        data["observations"].append(data["observations"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate id"):
            build.validate(data)

    def test_shared_trial_requires_same_study(self):
        data = copy.deepcopy(self.data)
        entry = build.index(data["entries"])["neutrophil-supply"]
        self.assertEqual(entry["link"], "Shared trial")
        obs = build.index(data["observations"])
        for key in entry["observations"]:
            if obs[key]["arm"] == "HOST":
                obs[key]["study"] = "another trial"
        with self.assertRaisesRegex(ValueError, "lacks a shared study"):
            build.validate(data)

    def test_shared_cohort_requires_both_arms_in_one_study(self):
        data = copy.deepcopy(self.data)
        entry = build.index(data["entries"])["resident-cells"]
        self.assertEqual(entry["link"], "Shared cohort")
        build.index(data["observations"])["skin-series-infection"]["study"] = "a separate series"
        with self.assertRaisesRegex(ValueError, "lacks a shared study"):
            build.validate(data)

    def test_pool_needs_a_documented_link_to_the_trial(self):
        data = copy.deepcopy(self.data)
        build.index(data["studies"])["34353848"]["includes"] = ["some-other-trial"]
        with self.assertRaisesRegex(ValueError, "lacks a documented trial overlap"):
            build.validate(data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
