"""One canonical term per biological vertex. Study membership is a separate relation.

Every visible edge is authored. The export also retains the full incidence graph,
including results that appear in more than one question. No pairs are inferred by
co-occurrence or by using a shared category as a causal intermediate.
"""
import csv
import json

import experiments
import cytokines
from map_layout import COLUMNS, MAX_ROWS, REGION_ROWS
import re
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BIOLOGY = {"cell or cell state": "cell", "molecule or complex": "molecule",
           "function": "function", "tissue or compartment": "site"}
KINDS = {"action", "restraint", "context", "observation"}
GRAPH_NS = "http://graphml.graphdrawing.org/xmlns"


def read_table(name):
    with (ROOT / "data" / f"network_{name}.tsv").open(encoding="utf-8", newline="") as fp:
        return list(csv.DictReader(fp, delimiter="\t"))


def collection():
    net = {name: read_table(name) for name in
           ("nodes", "regions", "links", "overview", "reading", "paths", "path_examples", "additions")}
    for row in net["nodes"] + net["regions"]:
        for field in ("col", "row"):
            row[field] = int(row[field])
    for edge in net["links"]:
        edge["reading"] = edge["reading"].split()
    for path in net["paths"]:
        path["points"] = path["points"].split()
    net["experiments"] = experiments.load(ROOT / "data" / "experiments.json")
    return net


def require(ok, why):
    if not ok:
        raise ValueError(why)


def unique(rows, f):
    out = {}
    for row in rows:
        key = f(row)
        require(key not in out, f"Repeated map identifier {key}")
        out[key] = row
    return out


def validate(data):
    net = data["network"]
    for name, group in net.items():
        if name == "experiments":
            continue
        for row in group:
            require(all(isinstance(v, int) or v and str(v).strip() for v in row.values()),
                    f"Incomplete map record {row}")
    terms = {v["id"]: v for v in data["terms"]}
    entries = {q["id"]: q for q in data["entries"]}
    obs = {o["id"]: o for o in data["observations"]}
    nodes = unique(net["nodes"], lambda v: v["id"])
    regions = unique(net["regions"], lambda v: v["id"])
    reading = unique(net["reading"], lambda v: v["id"])
    require(nodes.keys() == {k for k, t in terms.items() if t["type"] in BIOLOGY},
            "Map must contain every function, cell, molecule and tissue exactly once")
    require(regions.keys() == {f["id"] for f in data["families"]}, "Map family mismatch")
    unique(net["regions"], lambda v: (v["col"], v["row"]))
    for key, r in regions.items():
        require(0 <= r["row"] < len(REGION_ROWS) and 0 <= r["col"] < REGION_ROWS[r["row"]] and
                re.fullmatch("[0-9a-f]{6}", r["color"]), f"Bad map region {key}")
        require(entries.get(r["example"], {}).get("family") == key, f"Wrong example for {key}")
    unique(net["nodes"], lambda v: (v["family"], v["col"], v["row"]))
    for k, v in nodes.items():
        require(v["family"] in regions and 0 <= v["col"] < COLUMNS and 0 <= v["row"] < MAX_ROWS,
                f"Bad map position for {k}")
        if terms[k]["type"] == "function":
            require(terms[k].get("parent") == v["family"], f"Function family mismatch for {k}")
    for f in data["families"]:
        key = f["id"]
        functions = {k for k, v in nodes.items()
                     if v["family"] == key and terms[k]["type"] == "function"}
        covered = []
        for branch in f["branches"]:
            require(branch["title"].strip() and branch["reading"].strip() and branch["functions"],
                    f"Empty branch in {key}")
            covered.extend(branch["functions"])
        require(functions and len(covered) == len(functions) and set(covered) == functions,
                f"Each function needs one branch in {key}")
    for k, r in reading.items():
        a = r["accession"]
        if a.startswith("PMID"):
            # Some primary papers have a public publisher copy but no PMC record.
            url = f"https://pubmed.ncbi.nlm.nih.gov/{a[4:]}/"
            require(any(s["id"] == a[4:] and s["url"] == url for s in data["studies"]),
                    f"Missing publication for map reference {k}")
        elif a.startswith("NBK"):
            url = f"https://www.ncbi.nlm.nih.gov/books/{a}/"
        else:
            url = f"https://pmc.ncbi.nlm.nih.gov/articles/{a}/"
        require(re.fullmatch(r"(?:PMC|NBK|PMID)\d+", a) and r["url"] == url,
                f"Inconsistent network reference {k}")
    links = unique(net["links"], lambda v: (v["source"], v["target"]))
    graph = defaultdict(set)
    experiment_links = experiments.by_link(net)
    for (a, b), edge in links.items():
        require(a in nodes and b in nodes and a != b and (b, a) not in links, f"Invalid endpoints {a}, {b}")
        require(edge["kind"] in KINDS and len(edge["verb"]) <= 19, f"Invalid relation {a}, {b}")
        graph[a].add(b)
        graph[b].add(a)
        refs = edge["reading"]
        require(bool(refs) and len(set(refs)) == len(refs), f"Check map references for {a}, {b}")
        for ref in refs:
            if ref.startswith("@"):
                q = entries.get(ref[1:])
                require(q is not None, f"Missing human comparison {ref}")
                related = {term for i in q["observations"] for term in obs[i]["terms"]}
                require({a, b} & related, f"Unrelated comparison {ref} for {a}, {b}")
            else:
                require(ref in reading, f"Missing map reading {ref}")
        if edge["kind"] == "observation":
            require(any(k.startswith("@") for k in refs) or
                    any(binding["fit"] != "Related readout" for _, binding in experiment_links[a, b]),
                    f"Missing study for {a}, {b}")
    experiments.validate(net["experiments"], obs, nodes, links, regions, entries)
    paths = unique(net["paths"], lambda p: p["id"])
    require(paths.keys() == regions.keys(), "Each family needs a connected reading path")
    for k, path in paths.items():
        points = path["points"]
        require(len(set(points)) == len(points) >= 3, f"Repeated or short path {k}")
        for a, b in zip(points, points[1:]):
            require((a, b) in links and links[a, b]["kind"] != "observation",
                    f"Path {k} must follow an existing biological link {a}, {b}")
        example = entries[regions[k]["example"]]
        require(set(example["terms"]) & set(points), f"Unrelated path example {k}")
    pairs = unique(net["path_examples"], lambda p: p["id"])
    require(pairs.keys() == paths.keys(), "Each path needs a HOST example")
    support = experiments.by_link(net)
    for k, row in pairs.items():
        key = row["source"], row["target"]
        require(key in experiments.steps(paths[k]), f"HOST example outside path {k}")
        available = {oid for _, binding in support[key] for oid in binding["observations"]}
        ids = {row["first"], row["second"]}
        require(len(ids) == 2 and ids <= available, f"HOST example needs two distinct results on step {k}")
    overview = unique(net["overview"], lambda v: (v["source"], v["target"]))
    macro = defaultdict(set)
    for pair in overview:
        require(pair in links, f"Overview link missing in detailed network {pair}")
        a, b = (nodes[x]["family"] for x in pair)
        require(a != b, f"Expected a cross-family link {pair}")
        macro[a].add(b)
        macro[b].add(a)
    for g, expected in [(graph, nodes), (macro, regions)]:
        # Connectivity here is only for navigation. It ignores arrow direction.
        remaining, stack = set(expected), [next(iter(expected))]
        while stack:
            k = stack.pop()
            if k in remaining:
                remaining.remove(k)
                stack.extend(g[k])
        require(not remaining, f"Unreachable map concepts {sorted(remaining)[:3]}")
    for q in entries.values():
        require(any(v in nodes and terms[v]["type"] == "function" for v in q["terms"]),
                f"No map function for {q['id']}")


def graph_records(data):
    """Return the reproducible biological map plus the evidence view for external tools."""
    net = data["network"]
    bio = {n["id"]: n for n in net["nodes"]}
    refs = {r["id"]: r["url"] for r in net["reading"]}
    vertices, edges = [], []

    def vertex(key, label, kind, **attrs):
        vertices.append((key, dict(label=label, category=kind, **attrs)))

    def edge(a, b, kind, label, **attrs):
        edges.append((a, b, dict(relation=kind, caption=label, **attrs)))

    for f in data["families"]:
        vertex(f["id"], f["name"], "family", detail=f["capability"])
    for t in data["terms"]:
        k = t["id"]
        example = data["cell_index"].get(k)
        guide = {}
        if example:
            guide = dict(guide_group=example["group"], guide_link=example["pair"],
                         guide_result="result." + example["observation"],
                         guide_experiment="experiment." + example["experiment"])
        vertex(k, t["label"], t["type"], detail=t["definition"],
               region=bio.get(k, {}).get("family", ""), **guide)
        if t.get("parent"):
            edge(k, t["parent"], "index", "dictionary parent")
    steps = defaultdict(list)
    for path in net["paths"]:
        points = path["points"]
        for number, pair in enumerate(zip(points, points[1:]), start=1):
            steps[pair].append(f'{path["id"]}/{number}')
    support = experiments.by_link(net)
    review = data["experimental_review"]
    pairs = defaultdict(list)
    for row in net["path_examples"]:
        pairs[row["source"], row["target"]].append(row)
    for l in net["links"]:
        key = l["source"], l["target"]
        sources = [refs[k] for k in l["reading"] if not k.startswith("@")]
        examples = [k[1:] for k in l["reading"] if k.startswith("@")]
        pair = "~".join(key)
        row = review["links"].get(pair) or review["introduced"].get(pair)
        tracked = {}
        if row:
            tracked = dict(current_evidence=row["now"], measured_access=" | ".join(row["access"]),
                           current_access=" | ".join(row["current_access"]),
                           open_question=row["open_question"],
                           example_experiment="experiment." + row["example"] if row["example"] else "")
            if "was" in row:
                tracked.update(baseline_edition=review["edition"], baseline_evidence=row["was"])
            else:
                tracked["introduced_in"] = row["edition"]
        cell = data["cell_evidence"]["links"].get(pair)
        if cell:
            if cell["prior"]:
                tracked.update(cell_baseline=data["cell_evidence"]["edition"],
                               cell_previous_role=cell["prior"]["role"] or "No control")
            tracked.update(cell_reports=" ".join(cell["reports"]), cell_studies=" ".join(cell["studies"]),
                           cell_controlled_reports=" ".join(cell["controlled"]),
                           cell_controlled_studies=" ".join(cell["controlled_studies"]),
                           cell_example="result." + cell["example"])
            for kind, field in (("comparisons", "cell_reviews"), ("related", "cell_related_reviews")):
                if not cell[kind]:
                    continue
                reviews = [dict(c, first="result." + c["first"], second="result." + c["second"])
                           for c in cell[kind]]
                tracked[field] = json.dumps(reviews, ensure_ascii=False, separators=(",", ":"))
            if cell["comparisons"]:
                comparison = cell["comparisons"][0]
                tracked.update(cell_compare=" ".join("result." + comparison[k] for k in ("first", "second")),
                               cell_note=comparison["note"], cell_assessment=comparison["assessment"])
            if gap := cell["gap"]:
                tracked.update(cell_review_edition=data["cell_evidence"]["review"]["edition"],
                               cell_review_previous_result="result." + gap["example"],
                               cell_review_reports=" ".join(gap["reports"]),
                               cell_review_focus="result." + gap["focus"], cell_review_fit=gap["fit"],
                               cell_review_note=gap["note"])
        edge(l["source"], l["target"], l["kind"], l["verb"], description=l["explanation"],
             readings=" ".join(sources), questions=" ".join(examples),
             paths=" ".join(steps[key]), **tracked,
             **experiments.annotations(support[key]), **experiments.example_fields(pairs[key]))
    experiments.add_graph_records(net, vertex, edge)
    cytokines.graph_records(data["cytokines"], edge)
    for q in data["entries"]:
        key = "question." + q["id"]
        vertex(key, q["name"], "question", detail=q["question"], region=q["family"])
        edge(q["family"], key, "index", "explores")
        for t in q["terms"]:
            edge(key, t, "index", "covers")
        focus = q["focus"]
        for o in q["observations"]:
            caption = ("featured host result" if o == focus["host"] else
                       "featured clinical result" if o == focus["clinical"] else "includes")
            edge(key, "result." + o, "evidence", caption)
        edge("result." + focus["host"], "result." + focus["clinical"], "comparison",
             focus["relation"], description=focus["reading"], questions=q["id"],
             direction="HOST first for reading only. No chronology or causation implied.")
    for o in data["observations"]:
        k = "result." + o["id"]
        vertex(k, o["outcome"], "observation", detail=o["estimate"], arm=o["arm"],
               study=o["study"], result_contrast=o["contrast"], scope=o["qualification"], denominator=o["denominator"],
               interval=o["window"], uncertainty=o["uncertainty"], access=o["access"])
        for t in o["terms"]:
            edge(k, t, "annotation", "tagged with")
        edge(k, "source." + o["source"], "source", "reported in", description=o["locator"])
    for s in data["studies"]:
        vertex("source." + s["id"], s["title"], "reference", url=s["url"], report_url=s.get("reading", ""),
               scope=s.get("notice", ""), access=s["access"])
    return vertices, edges


def graphml(data):
    vertices, edges = graph_records(data)
    root = ET.Element("graphml", {"xmlns": GRAPH_NS})
    for kind, items in (("node", vertices), ("edge", edges)):
        for name in sorted({k for row in items for k in row[-1]}):
            ET.SubElement(root, "key", {"id": name, "for": kind,
                                      "attr.name": name, "attr.type": "string"})
    g = ET.SubElement(root, "graph", id="IKHIS", edgedefault="directed")
    ET.SubElement(g, "desc").text = (
        "Arrows read subject to object. Only action and restraint describe a biological process. "
        "Other links describe context, measurements, comparisons or catalog membership. "
        "screen_response and rna_readout refer to one 24-hour mixed blood-cell screen versus PBS. "
        "Only the first gives the strong-response classification. Neither denotes direct signaling. "
        "The questions field points to examples. The evidence_links field gives the role, limits and exact "
        "results of each HOST comparison for this particular link. A related readout is indirect. "
        "Cell–function links list measured report and study IDs separately. Different studies can share donors.")
    for key, attrs in vertices:
        v = ET.SubElement(g, "node", id=key)
        for k, value in attrs.items():
            if value:
                ET.SubElement(v, "data", key=k).text = value
    for i, (a, b, attrs) in enumerate(edges):
        e = ET.SubElement(g, "edge", id=f"e{i}", source=a, target=b)
        for k, value in attrs.items():
            if value:
                ET.SubElement(e, "data", key=k).text = value
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"
