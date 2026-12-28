"""Check the graph's meaning, geometry and offline deliverables."""

import copy
import itertools
import sys
import unittest
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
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
                         dict(function=75, molecule=91, cell=54, site=42))
        self.assertEqual(len(self.regions), 12)
        self.assertEqual(set(self.paths), set(self.links))
        self.assertEqual(set(self.centers), set(self.nodes))
        self.assertEqual(len(self.nodes), len({v["name"] for v in self.nodes.values()}))
        for q in self.questions.values():
            self.assertTrue(any(k in self.nodes and self.terms[k]["type"] == "function" for k in q["terms"]))

    def test_link_types_and_connectivity(self):
        self.assertEqual(Counter(e["kind"] for e in self.links.values()),
                         dict(action=145, restraint=7, context=163, observation=14))
        self.assertEqual(set(diagram.STYLES), network.KINDS)
        found = {next(iter(self.nodes))}
        while True:
            add = {x for pair in self.links if set(pair) & found for x in pair} - found
            if not add:
                break
            found.update(add)
        self.assertEqual(found, self.nodes.keys())
        self.assertEqual(sum(self.nodes[a]["family"] != self.nodes[b]["family"]
                             for a, b in self.links), 54)

    def test_missing_repeated_and_unknown_endpoints(self):
        self.invalid(lambda g: g["nodes"].pop(), "every function")
        self.invalid(lambda g: g["links"].append(g["links"][0]), "Repeated")
        self.invalid(lambda g: g["links"][0].update(target="fn.x"), "Invalid endpoints")
        self.invalid(lambda g: g["nodes"][0].update(col=5), "Bad map position")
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
        self.assertEqual(total, 39)
        self.invalid(lambda g: g["paths"][0]["points"].reverse(), "existing biological link")
        self.invalid(lambda g: g["paths"][0]["points"].pop(), "short path")
        self.invalid(lambda g: g["paths"].pop(), "connected reading path")

    def test_overview_is_a_subset_of_the_detailed_graph(self):
        root = ET.fromstring(diagram.overview_sheet(self.data))
        pairs = [tuple(g.attrib["data-link"].split("~")) for g in root.findall(".//*[@data-link]")]
        self.assertEqual(len(pairs), 19)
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
        self.assertEqual((len(ids), len(self.edges)), (4306, 18383))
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
        for k, (pts, center) in self.paths.items():
            w = diagram.text_width(self.links[k]["verb"], 14)+6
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
