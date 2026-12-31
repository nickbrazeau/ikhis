"""Index the map in both directions without inferring a relationship from tags."""
import csv
from collections import defaultdict
from pathlib import Path

import experiments

EXAMPLES = Path(__file__).resolve().parents[1] / "data" / "concept_examples.tsv"
COMPARISONS = EXAMPLES.with_name("cell_comparisons.tsv")


def evidence(data, baseline, comparisons=None):
    """Count sources only for results explicitly measuring this cell–function pair.

    A registry and a paper can share a study ID. Different IDs still do not
    establish that participants are independent. Keep both levels available.
    """
    if comparisons is None:
        with COMPARISONS.open(encoding="utf-8", newline="") as fp:
            comparisons = list(csv.DictReader(fp, delimiter="\t"))
    results = {o["id"]: o for o in data["observations"]}
    support = experiments.by_link(data["network"])
    links = {}
    controls = {}
    for cell, guide in data["cell_index"].items():
        if not cell.startswith("cell."):
            continue
        for pair in guide["pairs"]:
            endpoints = pair.split("~")
            items = [(x, b) for x, b in support[tuple(endpoints)] if b["fit"] != "Related readout"]
            ids = {i for x, b in items for i in b["observations"]}
            if not ids or any(results[i]["arm"] != "HOST" for i in ids):
                raise ValueError(f"Missing HOST result for {pair}")
            role = experiments.controlled_role(items)
            ctrl = controls[pair] = {i for x, b in items if x["group"] == "Controlled"
                                     for i in b["observations"]}
            by_study = defaultdict(set)
            for i in ids:
                by_study[results[i]["study"]].add(results[i]["source"])
            example = next(b["observations"][0] for x, b in items
                           if not role or (x["group"] == "Controlled" and b["fit"] == role))
            prior = baseline["links"].get(pair)
            links[pair] = dict(cell=cell, function=next(k for k in endpoints if k != cell),
                               role=role, example=example, prior=prior,
                               reports=sorted({results[i]["source"] for i in ids}),
                               controlled=sorted({results[i]["source"] for i in ctrl}),
                               studies=sorted(by_study),
                               shared=any(len(sources) > 1 for sources in by_study.values()),
                               controlled_studies=sorted({results[i]["study"] for i in ctrl}))
    missing = baseline["links"].keys() - links.keys()
    if missing:
        raise ValueError(f"Account for retired cell–function links {sorted(missing)}")
    for row in comparisons:
        pair, a, b = (row[k] for k in ("link", "first", "second"))
        if (not {a, b} <= controls.get(pair, set()) or results[a]["source"] == results[b]["source"]
                or "compare" in links[pair] or not row["note"].strip()):
            raise ValueError(f"Expected two controlled reports on the same link for {pair}")
        links[pair]["compare"] = dict(first=a, second=b, note=row["note"])
    return dict(edition=baseline["edition"], commit=baseline["commit"], links=links)


def counts(data):
    links = list(data["cell_evidence"]["links"].values())
    return dict(total=len(links), controlled=sum(bool(r["role"]) for r in links),
                new=sum(1 for r in links if r["role"] and r["prior"] and not r["prior"]["role"]),
                open=sum(not r["role"] for r in links),
                single=sum(len(r["reports"]) == 1 for r in links),
                multiple=sum(len(r["controlled"]) > 1 for r in links))


def collection(data, examples=None):
    """Require a traceable HOST comparison on each selected link.

    A cell may be a target, source, responder or participant in a mixed system.
    Preserve the authored orientation and the exact observation on that link.
    """
    if examples is None:
        with EXAMPLES.open(encoding="utf-8", newline="") as fp:
            examples = list(csv.DictReader(fp, delimiter="\t"))
    net = data["network"]
    nodes = {n["id"]: n for n in net["nodes"]}
    regions = {r["id"]: r["title"] for r in net["regions"]}
    results = {o["id"]: o for o in data["observations"]}
    kinds = {t["id"]: t["type"] for t in data["terms"]}
    wanted = {"cell or cell state", "function"}
    concepts = {k for k, v in kinds.items() if v in wanted}
    support = experiments.by_link(net)
    paired = defaultdict(list)
    examples_by_key = defaultdict(list)
    publishers = defaultdict(set)
    for e in net["links"]:
        a, b = e["source"], e["target"]
        for x, binding in support.get((a, b), []):
            if binding["fit"] == "Related readout":
                continue
            pair = a + "~" + b
            for k, other in ((a, b), (b, a)):
                if k not in concepts:
                    continue
                if {kinds[a], kinds[b]} == wanted and pair not in paired[k]:
                    paired[k].append(pair)
                for oid in binding["observations"]:
                    examples_by_key[k, other, oid].append((pair, x["id"]))
                    publishers[k].add(results[oid]["source"])

    index = {}
    for row in examples:
        k, other, oid, group = (row[name] for name in ("concept", "partner", "observation", "group"))
        matches = examples_by_key[k, other, oid]
        if k in index or k not in concepts or len(matches) != 1:
            raise ValueError(f"Missing, repeated or unrelated cell guide example {k}, {other}, {oid}")
        if results[oid]["arm"] != "HOST" or not {k, other}.issubset(results[oid]["terms"]):
            raise ValueError(f"Both ends of the link must occur in the HOST result {oid}")
        pair, experiment = matches[0]
        cell = kinds[k] == "cell or cell state"
        if (cell or paired[k]) and pair not in paired[k]:
            raise ValueError(f"Select a measured cell and function together for {k}")
        if not group.strip() or (group == "-") == cell:
            raise ValueError(f"Only cell groups are assigned by hand in the guide ({k})")
        family = nodes[k]["family"]
        index[k] = dict(group=group if cell else f"{family} · {regions[family]}",
                        partner=other, observation=oid, experiment=experiment, pair=pair,
                        pairs=paired[k], screen_only=publishers[k] == {data["cytokines"]["source"]})
    if index.keys() != concepts:
        raise ValueError(f"Missing cell or function examples {sorted(concepts - index.keys())}")
    return index
