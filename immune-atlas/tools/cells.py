"""Index the map in both directions without inferring a relationship from tags."""
import csv
import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import experiments

EXAMPLES = Path(__file__).resolve().parents[1] / "data" / "concept_examples.tsv"
COMPARISONS = EXAMPLES.with_name("cell_comparisons.tsv")
GAPS = EXAMPLES.with_name("cell_gaps.json")
ASSESSMENTS = {
    "Independent agreement": "A comparable outcome moved in the same direction in demonstrably separate participants.",
    "Inconclusive trials": "Separate trials left the difference uncertain. Repeated uncertainty cannot establish equivalence.",
    "Separate collections": "The collection sources differ and the direction agrees. Individual donors cannot be cross-checked.",
    "Overlap unknown": "The reports address a related question. Participant independence remains unverified.",
    "Shared study": "The reports share a study or registration. Check which participants contributed to each result.",
    "Different tests": "A change in the population, intervention, comparator or outcome prevents a direct replication claim.",
}


def evidence(data, baseline, comparisons=None, gaps=None):
    """Count sources only for results explicitly measuring this cell–function pair.

    A registry and a paper can share a study ID. Different IDs still do not
    establish that participants are independent. Keep both levels available.
    """
    if comparisons is None:
        with COMPARISONS.open(encoding="utf-8", newline="") as fp:
            comparisons = list(csv.DictReader(fp, delimiter="\t"))
    if gaps is None:
        gaps = json.loads(GAPS.read_text(encoding="utf-8"))
    results = {o["id"]: o for o in data["observations"]}
    records = {r["id"]: r for r in data["studies"]}
    directions = {r["observation"]: r["direction"]
                  for x in data["network"]["experiments"] for r in x["results"]}
    support = experiments.by_link(data["network"])
    links = {}
    controls = {}
    related = {}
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
            related[pair] = {i for x, b in support[tuple(endpoints)]
                             if b["fit"] == "Related readout" and x["group"] == "Controlled"
                             for i in b["observations"]}
            by_study = defaultdict(set)
            for i in ids:
                by_study[results[i]["study"]].add(results[i]["source"])
            example = next(b["observations"][0] for x, b in items
                           if not role or (x["group"] == "Controlled" and b["fit"] == role))
            prior = baseline["links"].get(pair)
            gap = gaps["links"].get(pair)
            reports = sorted({results[i]["source"] for i in ids})
            if gap is not None:
                if (gap["example"] not in ids or not set(gap["reports"]) <= set(reports)
                        or sorted(set(gap["reports"])) != gap["reports"]
                        or results[gap["example"]]["source"] not in gap["reports"]
                        or not gap["note"].strip() or gap["example"] in ctrl):
                    raise ValueError(f"Invalid opening evidence for {pair}")
                # A near miss can illustrate why a gap is open. It must never close it.
                focus = gap["focus"]
                bound = [b["fit"] for x, b in support[tuple(endpoints)] if focus in b["observations"]]
                if len(bound) != 1 or (role and focus not in ctrl):
                    raise ValueError(f"Invalid gap review result for {pair}")
                gap = dict(gap, fit=bound[0])
            links[pair] = dict(cell=cell, function=next(k for k in endpoints if k != cell),
                               role=role, example=example, prior=prior, gap=gap, comparisons=[], related=[],
                               reports=reports,
                               controlled=sorted({results[i]["source"] for i in ctrl}),
                               studies=sorted(by_study),
                               shared=any(len(sources) > 1 for sources in by_study.values()),
                               controlled_studies=sorted({results[i]["study"] for i in ctrl}))
    missing = baseline["links"].keys() - links.keys()
    if missing:
        raise ValueError(f"Account for retired cell–function links {sorted(missing)}")
    if gaps["links"].keys() - links.keys():
        raise ValueError("Account for retired links from the gap review")
    expected = {(key, ids) for key, r in links.items() for ids in combinations(r["controlled"], 2)}
    reviewed = set()
    adjacent = set()
    samples = {}
    for row in comparisons:
        pair, a, b = (row[k] for k in ("link", "first", "second"))
        verdict = row.get("assessment")
        nearby = verdict == "Related outcome"
        eligible, seen = (related, adjacent) if nearby else (controls, reviewed)
        if not {a, b} <= eligible.get(pair, set()) or results[a]["source"] == results[b]["source"]:
            raise ValueError(f"Expected two controlled reports on the same link for {pair}")
        x, y = results[a], results[b]
        key = (pair, tuple(sorted([x["source"], y["source"]])))
        if (key in seen or (not nearby and verdict not in ASSESSMENTS) or not row.get("note", "").strip()
                or not row.get("sampling", "").strip()):
            raise ValueError(f"Duplicate or incomplete report comparison for {key}")
        registrations = [set(records[t["source"]]["registrations"]) for t in (x, y)]
        shared = x["study"] == y["study"] or bool(registrations[0] & registrations[1])
        if shared != (verdict == "Shared study"):
            raise ValueError(f"Check shared study or registration for {key}")
        # These checks reject incompatible labels. Comparability and independent
        # sampling require the source-specific reasoning recorded by the reviewer.
        if verdict in {"Independent agreement", "Separate collections", "Related outcome"}:
            if (directions[a] != directions[b] or directions[a] not in {"Higher", "Lower", "Earlier", "Faster"}
                    or x["context"]["readout"] != y["context"]["readout"]):
                raise ValueError(f"Check outcome and direction for {key}")
        if verdict == "Inconclusive trials" and any(
                directions[k] not in {"Inconclusive", "No clear difference"} for k in (a, b)):
            raise ValueError(f"Check inconclusive results for {key}")
        # A result can be attached to two different arrows. It still describes
        # the same people, even if the interpretation of each arrow differs.
        reading = (verdict, row["sampling"])
        # Outcomes can be measured on one link and provide context on another.
        # Compare ratings within the same role.
        if samples.setdefault((nearby, frozenset((a, b))), reading) != reading:
            raise ValueError(f"Inconsistent review of reused results for {key}")
        # A controlled pair can also be shown beside a different link as context.
        seen.add(key)
        bucket = "related" if nearby else "comparisons"
        links[pair][bucket].append({k: row[k] for k in ("first", "second", "assessment", "note", "sampling")})
    if expected != reviewed:
        raise ValueError(f"Review each pair of controlled reports on each link {sorted(expected - reviewed)}")
    return dict(edition=baseline["edition"], commit=baseline["commit"], links=links,
                review={k: gaps[k] for k in ("edition", "commit")}, assessments=ASSESSMENTS)


def review_pairs(data):
    """One reading per distinct result pair, with every applicable map link."""
    distinct = {}
    for key, row in data["cell_evidence"]["links"].items():
        for comparison in row["comparisons"]:
            ids = frozenset((comparison["first"], comparison["second"]))
            distinct.setdefault(ids, []).append((key, comparison))
    return sorted(distinct.values(), key=lambda group: list(ASSESSMENTS).index(group[0][1]["assessment"]))


def related_pairs(data):
    """Selected comparisons of neighboring results, outside all measured-link counts."""
    return [(key, c) for key, row in data["cell_evidence"]["links"].items() for c in row["related"]]


def counts(data):
    links = list(data["cell_evidence"]["links"].values())
    reviews = review_pairs(data)
    return dict(total=len(links), controlled=sum(bool(r["role"]) for r in links),
                new=sum(1 for r in links if r["role"] and r["prior"] and not r["prior"]["role"]),
                open=sum(not r["role"] for r in links),
                single=sum(len(r["reports"]) == 1 for r in links),
                multiple=sum(len(r["controlled"]) > 1 for r in links),
                gaps=sum(bool(r["gap"]) for r in links),
                gained=sum(bool(r["gap"] and r["role"]) for r in links),
                reviews=sum(map(len, reviews)), distinct=len(reviews),
                assessments=dict(Counter(group[0][1]["assessment"] for group in reviews)))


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
