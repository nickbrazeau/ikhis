"""Check the graph's meaning, geometry and offline deliverables."""

import copy
import hashlib
import itertools
import json
import math
import sys
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import cytokines  # noqa: E402
import experiments  # noqa: E402
import diagram  # noqa: E402
import immune_network as network  # noqa: E402
import map_layout as layout  # noqa: E402

SVG = "{http://www.w3.org/2000/svg}"
GM = "{" + network.GRAPH_NS + "}"


class NetworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build.validate(build.collection())
        cls.net = cls.data["network"]
        cls.regions, cls.nodes, cls.links = diagram.indexes(cls.net)
        cls.centers, cls.paths = diagram.geometry(cls.net)
        cls.terms = {r["id"]: r for r in cls.data["terms"]}
        cls.obs = {o["id"]: o for o in cls.data["observations"]}
        cls.questions = {q["id"]: q for q in cls.data["entries"]}
        cls.sheet = diagram.poster(cls.data)
        cls.drawing = ET.fromstring(cls.sheet)
        cls.vertices, cls.edges = network.graph_records(cls.data)

    def invalid(self, mutate, pattern):
        net = copy.deepcopy(self.net)
        mutate(net)
        with self.assertRaisesRegex(ValueError, pattern):
            network.validate(dict(self.data, network=net))

    def test_scope_of_network(self):
        self.assertEqual(set(self.nodes), {k for k, v in self.terms.items() if v["type"] in network.BIOLOGY})
        self.assertEqual(Counter(network.BIOLOGY[self.terms[k]["type"]] for k in self.nodes),
                         dict(function=110, molecule=300, cell=118, site=46))
        self.assertEqual(len(self.regions), 14)
        self.assertEqual(set(self.paths), set(self.links))
        self.assertEqual(set(self.centers), set(self.nodes))
        self.assertEqual(len(self.nodes), len({v["name"] for v in self.nodes.values()}))
        for q in self.questions.values():
            self.assertTrue(any(k in self.nodes and self.terms[k]["type"] == "function" for k in q["terms"]))

    def test_function_homes_are_a_partition_and_match_the_dictionary(self):
        families = {f["id"]: f for f in self.data["families"]}
        branches = [b for f in families.values() for b in f["branches"]]
        homes = [(k, f["id"]) for f in families.values() for b in f["branches"] for k in b["functions"]]
        self.assertEqual(len(branches), 40)
        self.assertEqual(len(homes), len(set(k for k, _ in homes)))
        self.assertEqual(dict(homes), {k: t["parent"] for k, t in self.terms.items() if t["type"] == "function"})
        self.assertEqual(dict(homes), {k: n["family"] for k, n in self.nodes.items() if k.startswith("fn.")})
        paired = {k for q in self.questions.values() for k in q["terms"] if k.startswith("fn.")}
        self.assertEqual(len(paired), 82)
        # New functions can enter through a specific HOST measurement, without
        # inventing a paired clinical question about the same cell or endpoint.
        measured = {k for pair, vs in experiments.by_link(self.net).items()
                    if any(b["fit"] != "Related readout" for x, b in vs)
                    for k in pair if k.startswith("fn.")}
        self.assertEqual(set(dict(homes)), paired | measured)
        self.assertEqual(len(measured - paired), 28)
        bad = copy.deepcopy(self.data["families"])
        bad[0]["branches"][0]["functions"].append("fn.fever")
        with self.assertRaisesRegex(ValueError, "one branch"):
            network.validate(dict(self.data, families=bad))
        bad = copy.deepcopy(self.data["terms"])
        next(t for t in bad if t["id"] == "fn.fever")["parent"] = "F03"
        with self.assertRaisesRegex(ValueError, "Function family mismatch"):
            network.validate(dict(self.data, terms=bad))

    def test_each_function_counts_adjacent_links_without_pooling_comparators(self):
        rows = self.data["function_coverage"]
        self.assertEqual(set(rows), {k for k in self.nodes if k.startswith("fn.")})
        totals = Counter()
        for k, counts in rows.items():
            self.assertEqual(sum(counts.values()), sum(k in pair for pair in self.links), k)
            status = next(r for r in ("varied", "response", "other", "related", "unmapped") if counts[r])
            totals[status] += 1
            self.assertEqual(status == "unmapped", bool(self.terms[k].get("gap")), k)
        self.assertEqual(totals, {"varied": 58, "response": 51, "other": 1})
        self.assertEqual({k for k, row in rows.items() if not (row["varied"] or row["response"])},
                         {"fn.disease-tolerance"})
        self.assertEqual(rows["fn.fever"]["other"], 0)
        self.assertEqual(rows["fn.fever"]["response"], 1)
        self.assertGreater(rows["fn.respond-chemokine"]["varied"], 0)
        self.assertEqual(rows["fn.checkpoint"]["varied"], 1)
        self.assertGreater(rows["fn.checkpoint"]["other"], 0)
        # A control on a related readout cannot promote a different comparison.
        pair = {"source": "fn.example", "target": "mol.example"}
        example = dict(links=[pair], nodes=[dict(id=key) for key in pair.values()],
                       experiments=[dict(group=design, links=[dict(pair, fit=fit)]) for design, fit in
                                    [("Controlled", "Related readout"), ("Over time", "Input varied")]])
        self.assertEqual(experiments.function_coverage(example)["fn.example"],
                         dict(varied=0, response=0, other=1, related=0, unmapped=0))

    def test_new_paths_do_not_promote_untested_steps(self):
        paths = {p["id"]: p for p in self.net["paths"]}
        support = experiments.by_link(self.net)
        roles = experiments.path_roles(self.net)
        original = {k for fid, path in paths.items() if fid not in {"F13", "F14"}
                    for k in experiments.steps(path)}
        self.assertEqual((len(original), sum(bool(roles[k]) for k in original)), (38, 38))
        self.assertEqual(roles["fn.release-mediators", "mol.ifnb"], "Response measured")
        self.assertEqual(roles["mol.il6", "mol.hepcidin"], "Input varied")
        self.assertFalse(experiments.controlled_role(
            [(x, b) for x, b in support["mol.il6", "mol.hepcidin"] if x["id"] == "il6-iron"]))
        self.assertEqual(roles["mol.hepcidin", "fn.redistribute-iron"], "Input varied")
        self.assertEqual({(x["id"], b["fit"]) for x, b in support["mol.hepcidin", "fn.redistribute-iron"]},
                         {("il6-iron", "Related readout"), ("hepcidin-iron", "Input varied")})
        self.assertNotIn("fn.limit-injury", self.nodes)
        bridge = ("fn.limit-activation", "fn.limit-damage")
        self.assertEqual(self.links[bridge]["kind"], "context")
        self.assertNotIn(bridge, support)

    def test_cell_guide_links_are_measured_in_both_views_with_authored_direction(self):
        guide = self.data["cell_index"]
        vertices = dict(self.vertices)
        self.assertEqual(set(guide), {k for k, t in self.terms.items()
                                     if t["type"] in {"function", "cell or cell state"}})
        pairs = {"~".join(key) for key, items in experiments.by_link(self.net).items()
                 if {self.terms[k]["type"] for k in key} == {"function", "cell or cell state"}
                 and any(b["fit"] != "Related readout" for _, b in items)}
        self.assertEqual(len(pairs), 227)
        for k, row in guide.items():
            self.assertCountEqual(row["pairs"], [p for p in pairs if k in p.split("~")], k)
            self.assertEqual({k, row["partner"]}, set(row["pair"].split("~")))
            if k.startswith("cell.") or row["pairs"]:
                self.assertIn(row["pair"], row["pairs"])
            oid = row["observation"]
            self.assertEqual(self.obs[oid]["arm"], "HOST")
            self.assertEqual(vertices[k]["guide_group"], row["group"])
            self.assertEqual(vertices[k]["guide_link"], row["pair"])
            self.assertEqual(vertices[k]["guide_result"], "result." + oid)
            self.assertEqual(vertices[k]["guide_experiment"], "experiment." + row["experiment"])
        self.assertEqual(sum(not r["pairs"] for r in guide.values()), 13)
        self.assertFalse(guide["fn.regain"]["pairs"])
        self.assertEqual(guide["fn.regain"]["partner"], "site.lung")
        self.assertEqual(guide["cell.tuft"]["pair"], "fn.epithelial-fates~cell.tuft")

    def test_guide_rejects_unrelated_missing_and_duplicate_examples(self):
        rows = [dict(concept=k, partner=r["partner"], observation=r["observation"],
                     group=r["group"] if k.startswith("cell.") else "-")
                for k, r in self.data["cell_index"].items()]
        self.assertEqual(build.cells.collection(self.data, rows), self.data["cell_index"])
        for bad in (rows[1:], rows + rows[:1], [dict(rows[0], observation="mono-specks"), *rows[1:]]):
            with self.assertRaisesRegex(ValueError, "Missing|repeated|unrelated"):
                build.cells.collection(self.data, bad)
        # A result can mention both populations without being a measurement on that link.
        net = copy.deepcopy(self.net)
        item = next(x for x in net["experiments"] if x["id"] == "tuft-combined")
        next(b for b in item["links"] if b["source"] == "fn.epithelial-fates")["fit"] = "Related readout"
        with self.assertRaisesRegex(ValueError, "unrelated cell guide example cell.tuft"):
            build.cells.collection(dict(self.data, network=net))

    def test_blood_screen_labels_do_not_assign_primary_cell_subtypes(self):
        rows = self.data["cell_index"]
        self.assertEqual({k for k, r in rows.items() if r["screen_only"]}, {"cell.mono16", "cell.nkt"})
        for k, signal in [("cell.mono16", "il1a"), ("cell.nkt", "il33")]:
            self.assertEqual(rows[k]["observation"], "hcd-breadth-" + signal)
            self.assertEqual(rows[k]["partner"], "fn.receive-signal")
        for k in ["cell.classical", "cell.intermediate", "cell.nonclassical", "cell.inkt"]:
            self.assertNotEqual(self.obs[rows[k]["observation"]]["source"], self.data["cytokines"]["source"])

    def test_cell_control_baseline_and_report_counts_use_only_exact_measured_results(self):
        path = build.ROOT / "data" / "cell_baseline.json"
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         "c997085c16fb1771de2853a5047c1585408670617e9404a278de600d3d214884")
        old = json.loads(path.read_bytes())
        audit = self.data["cell_evidence"]
        rows = audit["links"]
        self.assertEqual(audit["commit"], "14049ebcd0cfe74f76fc0531c5340928314c5a35")
        self.assertEqual(set(old["links"]), set(rows))
        self.assertEqual(Counter(r["role"] for r in old["links"].values()),
                         {"Input varied": 28, "Response measured": 139, "": 60})
        self.assertEqual(sum(len(r["reports"]) == 1 for r in old["links"].values()), 180)
        self.assertEqual(build.cells.counts(self.data),
                         dict(total=227, controlled=221, new=54, open=6, single=136, multiple=36,
                              gaps=25, gained=19, reviews=78, distinct=71,
                              assessments={"Independent agreement": 1, "Inconclusive trials": 1,
                                           "Separate collections": 3, "Overlap unknown": 6,
                                           "Shared study": 1, "Different tests": 59}))
        self.assertEqual(sum(len(r["controlled_studies"]) > 1 for r in rows.values()), 35)
        self.assertEqual(Counter(r["role"] for r in rows.values()),
                         {"Input varied": 29, "Response measured": 192, "": 6})
        binding = experiments.by_link(self.net)
        edges = {a+"~"+b: attrs for a, b, attrs in self.edges if attrs["relation"] in network.KINDS}
        for pair, row in rows.items():
            self.assertEqual(row["prior"], old["links"][pair])
            self.assertTrue(set(row["prior"]["reports"]) <= set(row["reports"]), pair)
            self.assertTrue(set(row["prior"]["controlled"]) <= set(row["controlled"]), pair)
            matches = [(x, b) for x, b in binding[tuple(pair.split("~"))] if b["fit"] != "Related readout"]
            chosen = [x for x, b in matches if row["example"] in b["observations"]]
            self.assertEqual(len(chosen), 1, pair)
            self.assertEqual(chosen[0]["group"] == "Controlled", bool(row["role"]), pair)
            self.assertEqual(edges[pair]["cell_example"], "result." + row["example"])
            reviews = json.loads(edges[pair].get("cell_reviews", "[]"))
            self.assertEqual(reviews, [dict(c, first="result." + c["first"], second="result." + c["second"])
                                       for c in row["comparisons"]])
            related = json.loads(edges[pair].get("cell_related_reviews", "[]"))
            self.assertEqual(related, [dict(c, first="result." + c["first"], second="result." + c["second"])
                                       for c in row["related"]])
            if reviews:
                self.assertEqual(edges[pair]["cell_compare"], reviews[0]["first"] + " " + reviews[0]["second"])
                self.assertEqual(edges[pair]["cell_assessment"], reviews[0]["assessment"])
                self.assertEqual(edges[pair]["cell_note"], reviews[0]["note"])
            self.assertEqual("cell_review_focus" in edges[pair], bool(row["gap"]))
            if gap := row["gap"]:
                self.assertEqual(edges[pair]["cell_review_edition"], audit["review"]["edition"])
                self.assertEqual(edges[pair]["cell_review_reports"].split(), gap["reports"])
                self.assertEqual(edges[pair]["cell_review_previous_result"], "result." + gap["example"])
                self.assertEqual(edges[pair]["cell_review_focus"], "result." + gap["focus"])
                self.assertEqual(edges[pair]["cell_review_fit"], gap["fit"])
                self.assertEqual(edges[pair]["cell_review_note"], gap["note"])
            for reports, studies in [("reports", "studies"), ("controlled", "controlled_studies")]:
                obs = [self.obs[i] for x, b in matches if reports == "reports" or x["group"] == "Controlled"
                       for i in b["observations"]]
                self.assertEqual(row[reports], sorted({o["source"] for o in obs}), pair)
                self.assertEqual(row[studies], sorted({o["study"] for o in obs}), pair)
                key = "cell_reports" if reports == "reports" else "cell_controlled_reports"
                self.assertEqual(edges[pair][key].split(), row[reports])
                self.assertEqual(edges[pair]["cell_"+studies].split(), row[studies])
        self.assertEqual(rows["cell.llpc~fn.persist"]["controlled_studies"], ["GOMEZ-THYMUS"])
        self.assertEqual(self.obs["mart-damage"]["study"], self.obs["mart-recognition"]["study"])
        self.assertEqual(rows["cell.hspc~fn.renew-cells"]["studies"], ["NCT02730299"])
        self.assertEqual(rows["cell.hspc~fn.variable-assembly"]["controlled"], ["40829114"])
        self.assertEqual(rows["fn.expand~cell.plasmablast"]["reports"], ["29129929", "37367734"])
        self.assertEqual(rows["fn.expand~cell.plasmablast"]["controlled"], ["29129929"])
        self.assertIn("blood-b-il21-plasmablast", edges["fn.expand~cell.plasmablast"]["evidence_links"])

    def test_opening_examples_are_the_exact_uncontrolled_links_from_v010(self):
        audit = self.data["cell_evidence"]
        self.assertEqual(audit["review"], {"edition": "0.10.0", "commit": "90628c069400da1eb178e950b8705cb496f55f17"})
        opening = {k: {key: r["gap"][key] for key in ("reports", "example")}
                   for k, r in audit["links"].items() if r["gap"]}
        frozen = json.dumps(opening, sort_keys=True, separators=(",", ":")).encode()
        self.assertEqual(hashlib.sha256(frozen).hexdigest(),
                         "77b94285e0d1c7cfe71060a984c3a6378e2453d7281553b8544ab2c20179e86e")
        remaining = {"cell.kupffer~fn.complex-disposal", "cell.tc17~fn.store-granules",
                     "cell.tc22~fn.release-mediators", "cell.tc22~fn.store-granules",
                     "cell.unswitched-b~fn.hypermutation", "cell.igm-only~fn.hypermutation"}
        self.assertEqual({k for k, r in audit["links"].items() if not r["role"]}, remaining)
        self.assertLess(remaining, set(opening))
        for pair in opening.keys() - remaining:
            r = audit["links"][pair]
            self.assertEqual((r["role"], r["gap"]["fit"]), ("Response measured", "Response measured"))
        baseline = build.curated("cell_baseline")
        for field, value in [("focus", "blood-b-il21-plasmablast"), ("focus", "monocyte-return"),
                             ("example", "plasmablast-yield"), ("reports", ["29129929"]), ("note", "")]:
            gaps = build.curated("cell_gaps")
            gaps["links"]["fn.expand~cell.plasmablast"][field] = value
            with self.subTest(field=field, value=value), self.assertRaisesRegex(ValueError, "Invalid"):
                build.cells.evidence(self.data, baseline, gaps=gaps)

    def test_cell_report_comparisons_require_two_sources_with_controls_on_the_same_link(self):
        audit = self.data["cell_evidence"]
        baseline = build.curated("cell_baseline")
        selected = [dict(link=k, **c) for k, r in audit["links"].items() for c in r["comparisons"]]
        self.assertEqual(len(selected), 78)
        selected += [dict(link=k, **c) for k, c in build.cells.related_pairs(self.data)]
        self.assertEqual(build.cells.evidence(self.data, baseline, selected), audit)
        self.assertEqual({(c["first"], c["second"]) for c in selected if c["assessment"] == "Independent agreement"},
                         {("marrow-anc", "marrow-tunis-anc")})
        for c in selected:
            if c["assessment"] == "Shared study":
                self.assertEqual({self.obs[c[i]]["study"] for i in ("first", "second")}, {"GOMEZ-THYMUS"})
        with self.assertRaisesRegex(ValueError, "each pair"):
            build.cells.evidence(self.data, baseline, selected[1:])
        reverse = dict(selected[0], first=selected[0]["second"], second=selected[0]["first"])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            build.cells.evidence(self.data, baseline, [*selected, reverse])
        for key, changes, error in [
                ("Shared study", {"assessment": "Independent agreement"}, "shared study"),
                ("Inconclusive trials", {"assessment": "Independent agreement"}, "outcome and direction"),
                ("Independent agreement", {"assessment": "Inconclusive trials"}, "inconclusive results"),
                ("Separate collections", {"sampling": ""}, "incomplete"),
                ("Overlap unknown", {"assessment": "Shared study"}, "shared study"),
                ("Shared study", {"sampling": "Different participants"}, "Inconsistent")]:
            bad = copy.deepcopy(selected)
            next(c for c in bad if c["assessment"] == key).update(changes)
            with self.subTest(key=key, changes=changes), self.assertRaisesRegex(ValueError, error):
                build.cells.evidence(self.data, baseline, bad)
        for other in ["th9-il-23-release", "th9-extra-il4", "skin-th9-fluid", "nk-primed-ifng"]:
            bad = dict(link="cell.th9~fn.release-mediators", first="th9-extra-il4", second=other, note="Test")
            with self.assertRaisesRegex(ValueError, "two controlled reports"):
                build.cells.evidence(self.data, baseline, [bad])
        baseline["links"]["cell.hspc~fn.nonexistent"] = {}
        with self.assertRaisesRegex(ValueError, "retired"):
            build.cells.evidence(self.data, baseline)

    def test_tissue_remission_is_neither_recruitment_nor_an_extra_control(self):
        key = "cell.eosinophil~fn.recruit-cells-into-tissue"
        r = self.data["cell_evidence"]["links"][key]
        self.assertEqual(r["reports"], ["12193745", "9300720"])
        self.assertEqual(r["controlled"], r["reports"])
        self.assertEqual(len(r["comparisons"]), 1)
        self.assertEqual(len(r["related"]), 1)
        c = r["related"][0]
        self.assertEqual((c["first"], c["second"]), ("eoe-treet", "eoe-kids-high"))
        for k in ("eoe-treet", "eoe-kids-high", "eoe-kids-low"):
            self.assertIn("read.tissue-eos", self.obs[k]["terms"])
            self.assertNotIn("fn.recruit-cells-into-tissue", self.obs[k]["terms"])
        self.assertEqual(self.obs["eoe-kids-high"]["study"], self.obs["eoe-kids-low"]["study"])
        self.assertNotEqual(self.obs["eoe-kids-high"]["study"], self.obs["eoe-treet"]["study"])
        row = dict(c, link=key, assessment="Independent agreement")
        with self.assertRaisesRegex(ValueError, "two controlled reports"):
            build.cells.evidence(self.data, build.curated("cell_baseline"), [row])

    def test_edition_additions_cannot_replace_an_arrow_in_the_frozen_comparison(self):
        baseline = build.curated("experimental_baseline")
        questions = build.curated("experimental_questions")
        rows = self.net["additions"]
        self.assertEqual(len(rows), 22)
        original = next(iter(baseline["arrows"]))
        a, b = original.split("~")
        for bad in (rows[1:], rows + rows[:1], rows + [dict(rows[0], source=a, target=b)]):
            with self.assertRaisesRegex(ValueError, "every arrow"):
                experiments.review(dict(self.net, additions=bad), baseline, self.obs, questions)
        introduced = self.data["experimental_review"]["introduced"]
        self.assertEqual(Counter(v["now"] for v in introduced.values()),
                         {"controlled input": 14, "controlled response": 8})
        for key, row in introduced.items():
            self.assertNotIn("was", row)
            self.assertNotIn(key, baseline["arrows"])
            self.assertEqual(row["edition"], "0.9.0")

    def test_same_study_retains_distinct_directions_and_reference_groups(self):
        outcomes = {r["observation"]: (x["group"], r["direction"])
                    for x in self.net["experiments"] for r in x["results"]}
        for a, b in (("myelin-amount", "myelin-fraction"), ("tuft-combined", "tuft-single"),
                     ("cd4-two-early", "cd4-two-auc")):
            self.assertEqual(self.obs[a]["source"], self.obs[b]["source"])
            self.assertEqual(outcomes[a][1], "Higher")
            self.assertEqual(outcomes[b][1], "No clear difference")
        self.assertEqual(outcomes["cd4-two-early"][0], "Over time")
        self.assertEqual(outcomes["cd4-two-auc"][0], "Controlled")
        self.assertIn("fields", self.obs["surface-particles"]["denominator"])
        self.assertIn("unresolved", self.obs["mono-specks"]["uncertainty"])
        self.assertIn("remains unclear", self.obs["circulating-help-fraction"]["uncertainty"])
        self.assertIn("exact two-sided", self.obs["late-precursor-count"]["uncertainty"])
        self.assertIn("representative", self.obs["gland-volume"]["denominator"])
        for k in ("contact-mutations", "iron-in-medium", "exporter-reduced"):
            self.assertEqual(self.obs[k]["access"], "Article result excerpt")
        self.assertTrue(build.index(self.data["studies"])["18813111"]["pending_correction"])

    def test_link_types_and_connectivity(self):
        self.assertEqual(Counter(e["kind"] for e in self.links.values()),
                         dict(action=261, restraint=18, context=421, observation=486))
        self.assertEqual(set(diagram.STYLES), network.KINDS)
        found = {next(iter(self.nodes))}
        while True:
            add = {x for pair in self.links if set(pair) & found for x in pair} - found
            if not add:
                break
            found.update(add)
        self.assertEqual(found, self.nodes.keys())
        self.assertEqual(sum(self.nodes[a]["family"] != self.nodes[b]["family"]
                             for a, b in self.links), 522)

    def test_missing_repeated_and_unknown_endpoints(self):
        self.invalid(lambda g: g["nodes"].pop(), "every function")
        self.invalid(lambda g: g["links"].append(g["links"][0]), "Repeated")
        self.invalid(lambda g: g["links"][0].update(target="fn.x"), "Invalid endpoints")
        self.invalid(lambda g: g["nodes"][0].update(col=layout.COLUMNS), "Bad map position")
        self.invalid(lambda g: g["overview"][0].update(target="fn.x"), "Overview link missing")
        self.invalid(lambda g: g["regions"][0].update(example="not-a-question"), "Wrong example")

    def test_bad_support_is_rejected(self):
        self.invalid(lambda g: g["links"][0].update(reading=["no-source"]), "Missing map reading")
        self.invalid(lambda g: g["reading"][0].update(url="http://unverified"), "Inconsistent")
        self.invalid(lambda g: g["links"][0].update(reading=["@airway-clearance"]), "Unrelated")
        self.invalid(lambda g: g["links"][0].update(kind="observation", reading=["immune"]), "Missing study")
        self.invalid(lambda g: g["links"][0].update(kind="causes"), "Invalid relation")
        self.invalid(lambda g: g["links"][0].update(reading=[]), "Check map references|Incomplete")

    def test_study_examples_can_be_followed_to_individual_results(self):
        cited = {r for e in self.links.values() for r in e["reading"] if not r.startswith("@")}
        self.assertEqual(cited, {r["id"] for r in self.net["reading"]})
        for (a, b), e in self.links.items():
            for ref in e["reading"]:
                if ref.startswith("@"):
                    q = self.questions[ref[1:]]
                    self.assertTrue(any({a, b} & set(self.obs[i]["terms"]) for i in q["observations"]),
                                    (a, b, ref))
        for term, ref in [("mol.ifna", "@interferon-source"), ("mol.ifnb", "@interferon-response")]:
            self.assertIn(ref, self.links[term, "fn.respond-to-type-i-interferon"]["reading"])

    def test_guided_paths_have_no_inferred_steps(self):
        self.assertEqual({p["id"] for p in self.net["paths"]}, set(self.regions))
        graph = {(a, b): fields for a, b, fields in self.edges if fields["relation"] in network.KINDS}
        total = 0
        for p in self.net["paths"]:
            points = p["points"]
            q = self.questions[self.regions[p["id"]]["example"]]
            self.assertTrue(set(points) & set(q["terms"]))
            for step, pair in enumerate(zip(points, points[1:]), start=1):
                self.assertIn(pair, self.links)
                self.assertNotEqual(self.links[pair]["kind"], "observation")
                self.assertIn(f'{p["id"]}/{step}', graph[pair]["paths"].split())
                total += 1
        self.assertEqual(total, 43)
        self.invalid(lambda g: g["paths"][0]["points"].reverse(), "existing biological link")
        self.invalid(lambda g: g["paths"][0]["points"].pop(), "short path")
        self.invalid(lambda g: g["paths"].pop(), "connected reading path")

    def test_experiments_cover_each_family_and_keep_comparators_separate(self):
        comparisons = self.net["experiments"]
        self.assertEqual(Counter(x["group"] for x in comparisons),
                         {"Controlled": 549, "Over time": 53, "Group comparison": 84, "Model reference": 1})
        self.assertEqual({x["family"] for x in comparisons if x["group"] == "Controlled"}, self.regions.keys())
        ids = [r["observation"] for x in comparisons for r in x["results"]]
        self.assertEqual(len(ids), 990)
        self.assertEqual(len(set(ids)), len(ids))
        self.assertEqual(len({self.obs[k]["source"] for k in ids}), 429)
        self.assertEqual(len({self.obs[k]["study"] for k in ids}), 424)
        self.assertEqual(sum(k.startswith("NCT") for k in {self.obs[k]["source"] for k in ids}), 2)
        self.assertEqual({self.obs[k]["arm"] for k in ids}, {"HOST"})
        for x in comparisons:
            self.assertEqual(len({self.obs[r["observation"]]["source"] for r in x["results"]}), 1)
        self.assertEqual({x["id"]: x["group"] for x in comparisons if x["id"] in
                          {"node-blood", "il2-blood", "il6-iron", "clone-fates"}},
                         {"node-blood": "Group comparison", "il2-blood": "Over time",
                          "il6-iron": "Over time", "clone-fates": "Model reference"})

    def test_control_must_belong_to_the_binding_on_this_step(self):
        roles = experiments.path_roles(self.net)
        self.assertEqual(Counter(roles.values()), {"Input varied": 15, "Response measured": 27})
        self.assertEqual(sum(len(experiments.steps(p)) for p in self.net["paths"]), 43)
        self.assertEqual(len(roles), 42)
        review = self.data["experimental_review"]["links"]
        previous = {tuple(k.split("~")) for k, r in review.items()
                    if r["step"] and not r["was"].startswith("controlled")}
        self.assertEqual(Counter(roles[k] for k in previous), {"Input varied": 3, "Response measured": 4})
        grouped = experiments.by_link(self.net)
        for k, unrelated in [
            (("fn.trigger-inflammation", "fn.release-mediators"), {"urate-processing", "nasal-signals"}),
            (("cell.memory-b", "fn.recall-b"), {"tonsil-switch", "booster-cells"}),
        ]:
            # A control with a related readout plus a separate time series must
            # not pass. A different comparison can legitimately fill the gap.
            subset = [(x, b) for x, b in grouped[k] if x["id"] in unrelated]
            self.assertEqual(len(subset), 2)
            self.assertTrue(any(x["group"] == "Controlled" for x, _ in subset))
            self.assertTrue(any(b["fit"] == "Response measured" for _, b in subset))
            self.assertFalse(experiments.controlled_role(subset))
            self.assertEqual(roles[k], "Response measured")
        self.assertEqual(roles["fn.release-granule", "mol.perforin"], "Response measured")
        self.assertEqual(previous,
                         {("mol.urate", "mol.inflammasome"), ("fn.display", "fn.prime"),
                          ("cell.b", "fn.select-clones"), ("fn.select-clones", "fn.differentiate"),
                          ("mol.perforin", "fn.kill-cell"), ("fn.release-mediators", "mol.ifnb"),
                          ("mol.il6", "mol.hepcidin")})
        self.assertTrue(all(r["controlled"] == r["total"] for r in experiments.path_readings(self.net)))

    def test_path_examples_require_distinct_mapped_results_on_the_same_step(self):
        self.invalid(lambda g: g["path_examples"].pop(), "Each path needs a HOST example")
        def change(**fields):
            return lambda g: next(r for r in g["path_examples"] if r["id"] == "F02").update(fields)
        self.invalid(change(source="fn.clear-surfaces", target="site.cilia"), "outside path")
        self.invalid(change(second="bronchial-load-beat"), "two distinct results")
        # cf-layer shares a comparison with cf-particles but only the latter is bound here.
        self.invalid(change(first="cf-layer"), "two distinct results")
        self.invalid(change(second="P01-P1"), "two distinct results")
        self.invalid(change(question=" "), "Incomplete map record")
        pairs = {r["id"]: r for r in experiments.path_readings(self.net)}
        self.assertEqual(pairs["F06"]["results"], [("flu-clone-count", "Related readout"),
                                                   ("flu-largest", "Related readout")])
        self.assertEqual(pairs["F08"]["results"], [("mart-perforin", "Related readout"),
                                                   ("mart-damage", "Related readout")])
        self.assertEqual(pairs["F10"]["results"], [("menc-crm-tt", "Response measured"),
                                                   ("menc-tt-control", "Response measured")])
        self.assertEqual({role for _, role in pairs["F11"]["results"]}, {"Related readout"})
        self.assertEqual(pairs["F04"]["step"], 2)

    def test_direction_belongs_to_an_outcome_and_its_reference(self):
        comparisons = {x["id"]: x for x in self.net["experiments"]}
        for key, expected in [
                ("csf-journey", {"marrow-transit": "Lower"}),
                ("spleen-division", {"spleen-division": "Earlier"}),
                ("clone-fates", {"clone-fates": "Higher"}),
                ("bcma-compartments", {"bcma-surface": "Higher", "bcma-shed": "Lower"}),
                ("position-release", {"granule-location": "Higher", "granule-surface": "No response detected"}),
                ("april-alone", {"april-solo": "No clear difference"}),
                ("april-mixture", {"april-support": "Higher"})]:
            self.assertEqual({r["observation"]: r["direction"] for r in comparisons[key]["results"]}, expected)
        self.assertIn("shuffled", comparisons["clone-fates"]["reference"])
        self.assertIn("one state", self.obs["clone-fates"]["estimate"])
        self.assertIn("Untreated", comparisons["csf-journey"]["reference"])
        self.assertIn("6.4 days in untreated", self.obs["marrow-transit"]["estimate"])

    def test_experiment_rejects_invalid_design_and_reused_measurements(self):
        def change(mutate, message):
            self.invalid(lambda g: mutate(g["experiments"][0]), message)

        change(lambda x: x.update(reference=x["change"]), "identical groups")
        change(lambda x: x.update(design="Within person"), "check comparison design")
        change(lambda x: x["results"][0].update(observation="P01-P1"), "must identify a HOST")
        change(lambda x: x["results"].append(x["results"][0]), "used more than once")
        change(lambda x: x["results"].append(dict(observation="bcma-shed", direction="Lower")), "mixed studies")
        change(lambda x: x["results"][0].update(direction="Beneficial"), "unknown direction")
        change(lambda x: x["links"][0].update(observations=["bcma-surface"]), "invalid supporting results")
        change(lambda x: x["links"][0].update(scope=" "), "missing scope")
        change(lambda x: x["links"][0].update(source="mol.tslp"), "unknown, reversed or repeated link")
        change(lambda x: x.update(see_also=["typo"]), "unknown question")

    def test_nonexperimental_references_cannot_become_assigned_inputs(self):
        for key, fit, message in [("clone-fates", "Response measured", "model reference"),
                                  ("node-blood", "Input varied", "no assigned input")]:
            def promote(g):
                x = next(x for x in g["experiments"] if x["id"] == key)
                x["links"][0]["fit"] = fit
            self.invalid(promote, message)

    def test_tags_and_related_readouts_do_not_create_evidence_markers(self):
        grouped = experiments.by_link(self.net)
        ranked = experiments.markers(self.net)
        self.assertEqual(Counter(ranked.values()),
                         {"Input varied": 386, "Response measured": 449, "Related readout": 34})
        for k in ("cascade-epithelium", "pegasus-transfusion", "hlh-assays"):
            self.assertFalse(any(k in b["observations"] for rows in grouped.values() for _, b in rows))
        self.assertEqual([x["id"] for x, _ in grouped["cell.epithelium", "mol.tslp"]], ["epithelial-tslp"])
        self.assertEqual(ranked["fn.release-granule", "mol.perforin"], "Response measured")
        self.assertEqual(ranked["mol.perforin", "fn.kill-cell"], "Input varied")
        self.assertEqual([x["id"] for x, b in grouped["mol.perforin", "fn.kill-cell"]
                          if b["fit"] == "Input varied"], ["perforin-function"])
        self.assertEqual({b["fit"] for _, b in grouped["cell.treg", "fn.regulatory"]}, experiments.FITS.keys())
        self.assertEqual(ranked["mol.hladq", "cell.cd4"], "Input varied")
        for g in self.drawing.findall(".//*[@class='m-caption']"):
            pair = tuple(g.attrib["data-link"].split("~"))
            role = ranked.get(pair)
            self.assertEqual(g.get("data-evidence"), role)
            self.assertEqual(g.find(SVG+"g/"+SVG+"path") is not None, role == "Input varied")
            self.assertEqual(g.find(SVG+"g/"+SVG+"circle") is not None, role == "Response measured")
            for _, b in grouped[pair]:
                self.assertIn(b["scope"], g.find(SVG+"title").text)

    def test_cytokine_grid_keeps_the_same_twelve_populations_and_published_calls(self):
        sc = self.data["cytokines"]
        stimuli = {p["stimulus"]: p for p in sc["profiles"]}
        cells = [c["term"] for c in sc["cells"]]
        self.assertEqual((len(stimuli), len(cells)), (90, 12))
        self.assertNotIn("cell.pdc", cells)  # Table 3 only. Its column shifts the monocytes and HSPCs.
        calls = Counter(v["strong"] for p in stimuli.values() for v in p["values"])
        self.assertEqual(calls, {True: 349, False: 731})
        for p in stimuli.values():
            self.assertEqual([v["cell"] for v in p["values"]], cells)
            self.assertEqual(self.obs[p["result"]]["arm"], "HOST")
            # TPO reuses an existing contextual link to progenitors with two separate studies.
            kind = "context" if p["stimulus"] == "mol.thpo" else "observation"
            self.assertEqual(self.links[p["stimulus"], p["example"]]["kind"], kind)
        self.assertEqual([v for v in stimuli["mol.thpo"]["values"] if v["strong"]],
                         [dict(cell="cell.hspc", magnitude=0.6108, strong=True)])
        self.assertEqual(stimuli["mol.cd70"]["receptors"], [["CD27"]])
        self.assertEqual({v["cell"] for v in stimuli["mol.cd40l"]["values"] if v["strong"]},
                         {"cell.b", "cell.cdc", "cell.nkt"})
        self.assertIn("NKT", stimuli["mol.cd40l"]["note"])
        self.assertEqual(stimuli["mol.il22"]["count"], 0)
        self.assertIn("colon-signal-flux", sc["comparisons"]["mol.il22"])

    def test_cytokine_catalog_distinguishes_a_listed_gene_from_a_tested_product(self):
        sc = self.data["cytokines"]
        added = {p["stimulus"] for p in sc["profiles"]}
        outputs = {r["target"] for r in sc["rna"]}
        listed = {t["term"] for t in sc["terms"]} - added - outputs
        self.assertEqual((len(listed), len(outputs), len(sc["other"])), (49, 85, 10))
        gaps = {k for k in listed if not sc["comparisons"][k]}
        self.assertEqual(gaps, {"mol.ifna13", "mol.ccl3l3"})
        self.assertEqual(sc["comparisons"]["mol.ifna1"], ["type-i-stat"])
        self.assertEqual(sc["comparisons"]["mol.ccl4l1"], ["ccl4l-groups"])
        self.assertIn("ccl4l-groups", sc["comparisons"]["mol.ccl4l2"])
        self.assertEqual(experiments.markers(self.net)["mol.ccl4l1", "mol.ccl4l2"], "Response measured")
        self.assertIn("52%", self.obs["ccl4l-fraction"]["estimate"])
        self.assertFalse(gaps.intersection(self.obs["type-i-stat1"]["terms"]))
        self.assertIn("One donor", self.obs["type-i-stat1"]["denominator"])
        self.assertNotIn("mol.il39", added | outputs | listed)
        self.assertEqual(sc["comparisons"]["mol.il39"], ["candidate-pair"])
        self.assertEqual(sc["comparisons"]["mol.txlna"], [])
        bad = copy.deepcopy(sc)
        bad["comparisons"]["mol.ifna13"].append("type-i-stat")
        with self.assertRaisesRegex(ValueError, "outside comparisons"):
            cytokines.validate(dict(self.data, cytokines=bad))

    def test_cytokine_rna_preserves_signed_values_subunits_and_prior_identifiers(self):
        rows = {r["row"]: r for r in self.data["cytokines"]["rna"]}
        self.assertEqual(len(rows), 3162)
        for i, marker, value in ((2652, "cxcl8", 5.13277), (2654, "cxcl10", -4.31719)):
            row = rows[i]
            self.assertEqual((row["stimulus"], row["cell"], row["target"]),
                             ("mol.il32-beta", "cell.mono14", "mol." + marker))
            self.assertEqual(row["log2fc"], value)
            self.assertEqual(row["result"], "hcd-il32-" + marker)
            self.assertIn("cell.mono14", self.obs[row["result"]]["terms"])
        r = rows[1593]  # Different signs on the two IL-27 subunits.
        self.assertEqual((r["stimulus"], r["cell"], r["target"]), ("mol.ifna1", "cell.cdc", "mol.il27"))
        self.assertEqual((r["classification"], r["log2fc"], r["subunit_log2fc"]),
                         ("neither", 0, [0.859992, -0.546226]))

    def test_non_screen_experiments_keep_forms_cell_subsets_and_readouts_separate(self):
        sc = self.data["cytokines"]
        assays = build.index(self.net["experiments"])
        inputs = {p["stimulus"] for p in sc["profiles"]}
        self.assertTrue({"mol.il17", "mol.il17f"} <= inputs)
        self.assertNotIn("mol.il17af", inputs)
        self.assertEqual(sc["comparisons"]["mol.il17af"], ["il17af-skin-subsets"])
        self.assertEqual({self.links["mol.il17af", k]["kind"] for k in ("mol.il17", "mol.il17f")},
                         {"context"})
        outcomes = assays["il17d-skin-subsets"]["results"]
        self.assertEqual({(r["observation"], r["direction"]) for r in outcomes},
                         {("il17d-skin-ksc", "Higher"), ("il17d-skin-eta", "Lower")})
        for r in outcomes:
            self.assertIn("mol.camp", self.obs[r["observation"]]["terms"])
        self.assertEqual(sc["comparisons"]["mol.xcl2"], ["xc-calcium"])
        self.assertIn("xcl1-dendritic", sc["comparisons"]["mol.xcl1"])
        self.assertIn("ccl28-b-cells", sc["comparisons"]["mol.ccl28"])
        tagged = {k for o in self.obs.values() for k in o["terms"]}
        self.assertEqual(self.nodes.keys() - tagged, {"mol.txlna", "mol.ifna13", "mol.ccl3l3"})

    def test_cytokine_measurements_remain_separate_from_mechanistic_arrows(self):
        for role, count, prefix, target in (("screen_response", 1080, "result.", "cell."),
                                             ("rna_readout", 3162, "experiment.", "mol.")):
            found = [(a, b, d) for a, b, d in self.edges if d["relation"] == role]
            self.assertEqual(len(found), count)
            for a, b, attrs in found:
                self.assertTrue(a.startswith(prefix) and b.startswith(target))
                self.assertEqual(attrs["screen_doi"], cytokines.DOI)
                self.assertIn("by-nc", attrs["dataset_terms"])
        self.assertEqual([(a, b, d["population"], d["log2fc"]) for a, b, d in self.edges
                          if d.get("source_row") == "Table 8 row 2652"],
                         [("experiment.hcd-il32-myeloid", "mol.cxcl8", "cell.mono14", "5.13277")])
        pair = ("mol.il38", "mol.cxcl8")
        self.assertEqual(self.links[pair]["kind"], "observation")
        self.assertEqual({(self.obs[r["observation"]]["role"], r["direction"])
                          for x, b in experiments.by_link(self.net)[pair] for r in x["results"]
                          if r["observation"] in b["observations"]},
                         {("RNA response", "Lower"), ("Protein release", "No clear difference")})

    def test_graph_preserves_exact_support_and_separates_related_questions(self):
        vertices = dict(self.vertices)
        actual = {(a, b): d for a, b, d in self.edges if d["relation"] in network.KINDS}
        mapped = {(a, b): d["caption"] for a, b, d in self.edges if d["relation"] == "measurement"}
        references = {(a, b) for a, b, d in self.edges if d["relation"] == "cross_reference"}
        expected, questions = {}, set()
        for x in self.net["experiments"]:
            key = "experiment." + x["id"]
            self.assertEqual(vertices[key]["reference"], x["reference"])
            self.assertEqual(vertices[key]["comparator_type"], x["group"])
            self.assertEqual(vertices[key]["condition"], x["change"])
            self.assertEqual(vertices[key]["arm"], "HOST")
            expected.update({(key, "result."+r["observation"]): r["direction"] for r in x["results"]})
            questions.update((key, "question."+qid) for qid in x.get("see_also", []))
        self.assertEqual(mapped, expected)
        self.assertEqual(references, questions)
        review = self.data["experimental_review"]
        self.assertEqual({"~".join(pair) for pair, attrs in actual.items() if "current_evidence" in attrs},
                         review["links"].keys() | review["introduced"].keys())
        for pair, row in review["introduced"].items():
            attrs = actual[tuple(pair.split("~"))]
            self.assertEqual(attrs["introduced_in"], row["edition"])
            self.assertNotIn("baseline_evidence", attrs)
            self.assertNotIn("baseline_edition", attrs)
            self.assertEqual(attrs["current_evidence"], row["now"])
            self.assertEqual(attrs["example_experiment"], "experiment." + row["example"])
        for pair, row in review["links"].items():
            attrs = actual[tuple(pair.split("~"))]
            self.assertEqual(attrs["baseline_edition"], review["edition"])
            self.assertEqual(attrs["baseline_evidence"], row["was"])
            self.assertEqual(attrs["current_evidence"], row["now"])
            self.assertEqual(attrs["measured_access"], " | ".join(row["access"]))
            self.assertEqual(attrs["current_access"], " | ".join(row["current_access"]))
            self.assertEqual(attrs.get("open_question", ""), row["open_question"])
            self.assertEqual(attrs["example_experiment"], "experiment." + row["example"])
        for o in self.data["observations"]:
            self.assertEqual(vertices["result." + o["id"]]["result_contrast"], o["contrast"])
        grouped = experiments.by_link(self.net)
        self.assertEqual({k for k, d in actual.items() if "evidence_links" in d}, set(grouped))
        examples = {(r["source"], r["target"]): r for r in self.net["path_examples"]}
        self.assertEqual({k for k, d in actual.items() if "path_examples" in d}, set(examples))
        for pair, row in examples.items():
            self.assertEqual(json.loads(actual[pair]["path_examples"]),
                             [dict(family=row["id"], question=row["question"], reading=row["reading"],
                                   results=["result."+row[k] for k in ("first", "second")])])
        for pair, items in grouped.items():
            attrs = actual[pair]
            self.assertEqual(attrs["controlled_role"], experiments.controlled_role(items))
            self.assertEqual(json.loads(attrs["evidence_links"]), [
                dict(experiment="experiment."+x["id"], fit=b["fit"], scope=b["scope"],
                     results=["result."+i for i in b["observations"]]) for x, b in items])
            for role in experiments.FITS:
                self.assertEqual(attrs[role.lower().replace(" ", "_")].split(),
                                 ["experiment."+x["id"] for x, b in items if b["fit"] == role])

    def test_overview_is_a_subset_of_the_detailed_graph(self):
        root = ET.fromstring(diagram.overview_sheet(self.data))
        pairs = [tuple(g.attrib["data-link"].split("~")) for g in root.findall(".//*[@data-link]")]
        self.assertEqual(len(pairs), 21)
        self.assertEqual(len(set(pairs)), len(pairs))
        self.assertEqual({g.attrib["data-region"] for g in root.findall(".//*[@data-region]")},
                         self.regions.keys())
        for a, b in pairs:
            self.assertIn((a, b), self.links)
            self.assertNotEqual(self.nodes[a]["family"], self.nodes[b]["family"])

    def test_svg_text_and_tooltips(self):
        objects = self.drawing.findall(".//*[@data-concept]")
        self.assertEqual(len(objects), len(self.nodes))
        for node in objects:
            k = node.attrib["data-concept"]
            self.assertIn(self.terms[k]["definition"], node.find(SVG + "title").text)
            label = "".join(t.text for t in node.findall(SVG + "text"))
            self.assertEqual(label.replace(" ", ""), self.nodes[k]["name"].replace(" ", ""))
        drawn = Counter()
        for g in self.drawing.findall(".//*[@data-link]"):
            pair = tuple(g.attrib["data-link"].split("~"))
            edge = self.links[pair]
            self.assertIn(edge["explanation"], g.find(SVG + "title").text)
            if g.attrib["class"] == "m-caption":
                self.assertEqual(g.find(SVG + "text").text, edge["verb"])
            drawn[pair] += 1
        self.assertEqual(drawn, {key: 2 for key in self.links})

    def test_all_illustrations_are_local(self):
        for svg in [self.drawing, ET.fromstring(diagram.overview_sheet(self.data))]:
            ids = [el.attrib["id"] for el in svg.iter() if "id" in el.attrib]
            self.assertEqual(len(ids), len(set(ids)))
            for element in svg.iter():
                self.assertNotIn(element.tag, {SVG+"script", SVG+"image", SVG+"foreignObject"})
                for k, value in element.attrib.items():
                    if k.endswith("href"):
                        self.assertTrue(value.startswith("#") and value[1:] in ids, value)

    def test_generated_files_match_current_sources(self):
        for filename, out in [("network.svg", self.sheet), ("overview.svg", diagram.overview_sheet(self.data)),
                              ("network.graphml", network.graphml(self.data))]:
            self.assertTrue((build.ROOT / filename).read_bytes() == out.encode(), filename)
        html = build.read(build.ROOT / "index.html")
        self.assertIn('<template id="network-sheet">' + self.sheet + '</template>', html)
        self.assertIn(diagram.overview(self.net), html)

    def test_graphml_integrity(self):
        root = ET.fromstring(network.graphml(self.data))
        fields = {p.attrib["id"]: p.attrib["for"] for p in root.findall(GM+"key")}
        graph = root.find(GM+"graph")
        nodes = graph.findall(GM+"node")
        ids = {v.attrib["id"] for v in nodes}
        self.assertEqual(len(nodes), len(ids))
        self.assertEqual((len(ids), len(self.edges)), (6637, 30905))
        self.assertEqual(len(ids), len(self.vertices))
        self.assertEqual(len(graph.findall(GM+"edge")), len(self.edges))
        for e in graph.findall(GM+"edge"):
            self.assertIn(e.attrib["source"], ids)
            self.assertIn(e.attrib["target"], ids)
        for kind in ["node", "edge"]:
            for item in graph.findall(GM+kind):
                for field in item.findall(GM+"data"):
                    self.assertEqual(fields[field.attrib["key"]], kind)
                    self.assertTrue(field.text)

    def test_export_separates_catalog_and_biology(self):
        actual = {(a, b): attrs for a, b, attrs in self.edges if attrs["relation"] in network.KINDS}
        self.assertEqual(actual.keys(), self.links.keys())
        for key, link in self.links.items():
            fields = actual[key]
            self.assertEqual(fields["caption"], link["verb"])
            self.assertEqual(fields["description"], link["explanation"])
            self.assertEqual(fields["relation"], link["kind"])
            self.assertEqual(fields["questions"].split(), [k[1:] for k in link["reading"] if k.startswith("@")])
        comparison = [(a, b, d) for a, b, d in self.edges if d["relation"] == "comparison"]
        self.assertEqual(len(comparison), len(self.questions))
        for a, b, attrs in comparison:
            focus = self.questions[attrs["questions"]]["focus"]
            self.assertEqual((a, b), ("result."+focus["host"], "result."+focus["clinical"]))
            self.assertEqual(attrs["caption"], focus["relation"])
            self.assertIn("No chronology", attrs["direction"])
        self.assertTrue(any(d["caption"] == "Illness before testing" for a, b, d in comparison))
        sources = {(a, b) for a, b, d in self.edges if d["relation"] == "source"}
        self.assertEqual(sources, {("result."+o["id"], "source."+o["source"]) for o in self.obs.values()})

    def test_no_lines_cover_unrelated_nodes_labels_or_arrowheads(self):
        lines = [(k, a, b) for k, (path, _) in self.paths.items() for a, b in zip(path, path[1:])]
        captions = []
        plates = {k: layout.rectangle(pt, 79.8, 27.7) for k, pt in self.centers.items()}
        markers = experiments.markers(self.net)
        for k, (pts, center) in self.paths.items():
            w = diagram.caption_width(self.links[k], markers.get(k))+6
            box = layout.rectangle(center, w/2, 9)
            tip = layout.rectangle(pts[-1], 8, 8)
            for key, a, b in lines:
                if k != key:
                    self.assertFalse(layout.cuts_box(a, b, box), ("caption", k, key))
                    self.assertFalse(layout.cuts_box(a, b, tip), ("tip", k, key))
            for rect in captions:
                self.assertFalse(layout.overlap(box, rect), ("two captions", k))
            for key, rect in plates.items():
                self.assertFalse(layout.overlap(box, rect), ("caption on node", k, key))
            captions.append(box)
        for k, a, b in lines:
            for key, rect in plates.items():
                self.assertFalse(layout.cuts_box(a, b, rect), ("node", k, key))

    def test_connections_keep_distinct_ports_on_busy_concepts(self):
        ends = {key: [] for key in self.nodes}
        for (source, target), (points, _) in self.paths.items():
            ends[source].append(points[0])
            ends[target].append(points[-1])
        for key, points in ends.items():
            for a, b in itertools.combinations(points, 2):
                self.assertGreaterEqual(math.dist(a, b), 12, (key, a, b))

    def test_no_superimposed_tracks(self):
        lines = [(k, a, b) for k, (path, _) in self.paths.items() for a, b in zip(path, path[1:])]
        for (k, a, b), (l, c, d) in itertools.combinations(lines, 2):
            if k == l:
                continue
            for i in (0, 1):
                if a[i] == b[i] and c[i] == d[i] and abs(a[i]-c[i]) <= 6:
                    u = 1-i
                    overlap = min(max(a[u], b[u]), max(c[u], d[u])) - max(min(a[u], b[u]), min(c[u], d[u]))
                    self.assertLessEqual(overlap, 4, (k, l, a, b, c, d))


if __name__ == "__main__":
    unittest.main(verbosity=2)
