"""Index the map in both directions without inferring a relationship from tags."""
import csv
from collections import defaultdict
from pathlib import Path

import experiments

EXAMPLES = Path(__file__).resolve().parents[1] / "data" / "concept_examples.tsv"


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
