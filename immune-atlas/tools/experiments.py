"""Reviewed HOST contrasts. A result's tags never add evidence to a map link."""
import json
import re
from collections import defaultdict

# Group by the comparator of the specific estimate, even in a randomized trial.
DESIGNS = {
    "Controlled": ("Randomized groups", "Randomized crossover", "Assigned groups", "Placebo control", "Parallel conditions",
                   "Paired samples", "Paired site controls"),
    "Over time": ("Within person", "Within a trial arm", "Repeated sampling", "Before and after"),
    "Group comparison": ("Cell subsets", "Nested subsets", "Donor groups", "Paired sites",
                         "Different target systems", "Groups as treated", "Sample groups"),
    "Model reference": ("Matched model comparison",),
}
GROUP = {design: name for name, values in DESIGNS.items() for design in values}
SYSTEMS = {"People", "Cell assays", "Human samples", "Human tissue"}
DIRECTIONS = {"Higher", "Lower", "Earlier", "Faster", "Mixed", "No clear difference",
              "Inconclusive", "Response detected", "No response detected",
              "Threshold met", "Below threshold"}
FITS = {
    "Input varied": "The investigators varied the named input and recorded a relevant response.",
    "Response measured": "The study measured the indicated response or feature. It may have varied a different input.",
    "Related readout": "A neighboring measurement helps interpret the link. It does not test the stated relationship.",
}


def load(path):
    items = json.loads(path.read_text(encoding="utf-8"))
    for x in items:
        x["group"] = GROUP.get(x.get("design"), "Unknown")
    return items


def by_link(net):
    pairs = defaultdict(list)
    for x in net["experiments"]:
        for link in x["links"]:
            pairs[link["source"], link["target"]].append((x, link))
    return pairs


def markers(net):
    """Most specific available comparison for display. A related readout gets no marker."""
    return {key: next(fit for fit in FITS if any(b["fit"] == fit for _, b in items))
            for key, items in by_link(net).items()}


def controlled_role(items):
    """Use the design and role of the same binding. A nearby control cannot qualify."""
    roles = {b["fit"] for x, b in items if x["group"] == "Controlled"}
    return next((r for r in ("Input varied", "Response measured") if r in roles), "")


def steps(path):
    return list(zip(path["points"], path["points"][1:]))


def path_roles(net):
    """A step may be used in two paths. Count each directed link once."""
    support = by_link(net)
    return {k: controlled_role(support[k]) for p in net["paths"] for k in steps(p)}


def link_class(items):
    """One class per directed link. Never take the control and outcome from different studies."""
    role = controlled_role(items)
    if role:
        return "controlled input" if role == "Input varied" else "controlled response"
    if any(b["fit"] != "Related readout" for _, b in items):
        return "other design"
    return "related only" if items else "unmapped"


def review(net, baseline, obs, questions):
    """Follow the same functions, arrows and path steps across editions.

    A path can also follow a context or observation link. Preserve membership
    separately and keep each directed pair once, even if two paths share it.
    """
    arrows = {e["source"] + "~" + e["target"] for e in net["links"]
              if e["kind"] in ("action", "restraint")}
    guided = {"~".join(k) for p in net["paths"] for k in steps(p)}
    # A new arrow has no historic evidence class. Keep an explicit, disjoint
    # register so a lost baseline entry cannot silently become a new arrow.
    added = {r["source"] + "~" + r["target"]: r["edition"] for r in net["additions"]}
    if (len(added) != len(net["additions"]) or set(added).intersection(baseline["arrows"] | baseline["steps"])
            or any(not re.fullmatch(r"\d+\.\d+\.\d+", v) for v in added.values())
            or arrows != baseline["arrows"].keys() | added.keys() or guided != baseline["steps"].keys()):
        raise ValueError("The experimental review must account for every arrow and path step")

    # A paper can give full results for one outcome and only an abstract for another.
    def access(binding):
        return {obs[k]["access"] for k in binding["observations"]}

    def limited(labels):
        return bool(labels) and all(v.startswith("Abstract") or "excerpt" in v for v in labels)

    support = by_link(net)
    links = {}
    introduced = {}
    for key, was in (baseline["arrows"] | baseline["steps"] | dict.fromkeys(added)).items():
        if key in baseline["arrows"] and was != baseline["arrows"][key]:
            raise ValueError(f"Conflicting baseline for shared step {key}")
        items = support[tuple(key.split("~"))]
        now = link_class(items)
        labels = {v for _, b in items if b["fit"] != "Related readout" for v in access(b)}
        # A full account of an uncontrolled time series cannot establish the
        # details of a placebo comparison on the same arrow. Show both sets.
        candidates = [(x["id"], access(b)) for x, b in items if link_class([(x, b)]) == now]
        current = {label for _, group in candidates for label in group}
        example = min(candidates, key=lambda item: limited(item[1]), default=("", set()))[0]
        status = dict(now=now, open_question=questions.get(key, ""), example=example,
                      access=sorted(labels), current_access=sorted(current), limited=limited(current))
        if key in added:
            introduced[key] = dict(edition=added[key], **status)
        else:
            links[key] = dict(arrow=key in arrows, step=key in guided, was=was, **status)
    missing = {k for k, row in (links | introduced).items()
               if k in arrows and not row["now"].startswith("controlled")}
    if questions.keys() != missing or any(not isinstance(q, str) or not q.endswith("?")
                                         for q in questions.values()):
        raise ValueError("Record one open question for each arrow without a controlled comparison")
    return dict(edition=baseline["edition"], commit=baseline["commit"],
                functions=baseline["functions"], links=links, introduced=introduced)


def function_coverage(net):
    """Partition the links touching each function by the strongest available role.

    This is a navigation aid. A measurement on a link may concern the other
    endpoint, and a link between functions is visible from both ends.
    """
    support = by_link(net)
    result = {n["id"]: dict(varied=0, response=0, other=0, related=0, unmapped=0)
              for n in net["nodes"] if n["id"].startswith("fn.")}
    for link in net["links"]:
        pair = link["source"], link["target"]
        key = {"controlled input": "varied", "controlled response": "response",
               "other design": "other", "related only": "related", "unmapped": "unmapped"}[
                   link_class(support[pair])]
        for k in pair:
            if k in result:
                result[k][key] += 1
    return result


def path_readings(net):
    """Join each example to its numbered step, keeping the exact role of each result."""
    support = by_link(net)
    pairs = {p["id"]: p for p in net["path_examples"]}
    roles = path_roles(net)
    for path in net["paths"]:
        pairs_on_path = steps(path)
        row = pairs[path["id"]]
        key = row["source"], row["target"]
        fits = {oid: b["fit"] for _, b in support[key] for oid in b["observations"]}
        yield dict(row, title=path["title"], step=pairs_on_path.index(key)+1,
                   controlled=sum(bool(roles[k]) for k in pairs_on_path), total=len(pairs_on_path),
                   results=[(row[k], fits[row[k]]) for k in ("first", "second")])


def validate(items, obs, nodes, links, families, entries):
    ids, used, covered = set(), set(), set()

    def check(valid, message):
        if not valid:
            raise ValueError(f"Experiment {key} · {message}")

    for x in items:
        key = x.get("id", "")
        check(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) and key not in ids, "invalid or repeated ID")
        ids.add(key)
        check(x.get("family") in families, "unknown family")
        covered.add(x["family"])
        check(x.get("system") in SYSTEMS, "unknown human setting")
        check(x.get("design") in GROUP and GROUP[x["design"]] == x.get("group"), "check comparison design")
        check(all(isinstance(x.get(k), str) and x[k].strip() for k in ("title", "change", "reference"))
              and x["change"].casefold().strip() != x["reference"].casefold().strip(), "missing or identical groups")
        check(isinstance(x.get("results"), list) and x["results"], "missing results")
        measures, reports = set(), set()
        for row in x["results"]:
            k = row.get("observation")
            check(k in obs and obs[k]["arm"] == "HOST", f"{k} must identify a HOST observation")
            check(k not in used, f"result {k} used more than once")
            check(row.get("direction") in DIRECTIONS, f"unknown direction for {k}")
            used.add(k)
            measures.add(k)
            reports.add((obs[k]["study"], obs[k]["source"]))
        check(len(reports) == 1, "mixed studies or publications")
        check(isinstance(x.get("links"), list) and x["links"], "missing map links")
        pairs, mapped = set(), set()
        for b in x["links"]:
            pair = b.get("source"), b.get("target")
            check(pair in links and pair not in pairs, f"unknown, reversed or repeated link {pair}")
            pairs.add(pair)
            check(b.get("fit") in FITS, f"unknown measurement role for {pair}")
            check(isinstance(b.get("scope"), str) and b["scope"].strip(), f"missing scope for {pair}")
            evidence = b.get("observations")
            check(isinstance(evidence, list) and evidence and len(evidence) == len(set(evidence))
                  and set(evidence) <= measures, f"invalid supporting results for {pair}")
            check(x["group"] != "Model reference" or b["fit"] == "Related readout",
                  "a model reference cannot establish a measured link")
            check(b["fit"] != "Input varied" or x["group"] in {"Controlled", "Over time"},
                  "no assigned input for this design")
            for k in evidence:
                tags = set(obs[k]["terms"]).intersection(pair)
                check(len(tags) >= (1 if b["fit"] == "Related readout" else 2),
                      f"check endpoint tags on {k} for {pair}")
                mapped.add(k)
        check(mapped == measures, "result without a map link")
        # Optional reading suggestions do not put a new assay into the
        # denominators, clinical linkage or featured pair of an older question.
        refs = x.get("see_also", [])
        check(isinstance(refs, list) and len(refs) == len(set(refs)), "invalid reading suggestions")
        tagged = {t for k in measures for t in obs[k]["terms"] if t in nodes}
        for qid in refs:
            check(qid in entries, "unknown question")
            q = entries[qid]
            context = set(q["terms"]) | {t for i in q["observations"] for t in obs[i]["terms"]}
            check(tagged & context, f"no biological concept shared with {qid}")
        check(any(nodes[k]["family"] == x["family"] for pair in pairs for k in pair),
              "no map endpoint in the assigned family")
    if covered != set(families):
        raise ValueError("Each map family needs a HOST comparison")


def coverage(data, obs):
    """Use the comparison's family, even for links crossing a regional boundary."""
    assigned = {k for q in data["entries"] for k in q["observations"]}
    unclear = {"No clear difference", "No response detected", "Inconclusive"}
    out = []
    for fid in [f["id"] for f in data["families"]] + [""]:
        xs = [x for x in data["network"]["experiments"] if not fid or x["family"] == fid]
        results = {r["observation"] for x in xs for r in x["results"]}
        marked = {(b["source"], b["target"]) for x in xs for b in x["links"] if b["fit"] != "Related readout"}
        out.append(dict(family=fid, comparisons=len(xs), results=len(results), standalone=len(results-assigned),
                        reports=len({obs[k]["source"] for k in results}), marked=len(marked),
                        controlled=sum(x["group"] == "Controlled" for x in xs),
                        unclear=sum(any(r["direction"] in unclear for r in x["results"]) for x in xs)))
    return out


def add_graph_records(net, vertex, edge):
    for x in net["experiments"]:
        key = "experiment." + x["id"]
        vertex(key, x["title"], "experiment", arm="HOST", region=x["family"], setting=x["system"],
               design=x["design"], comparator_type=x["group"], condition=x["change"], reference=x["reference"])
        edge(x["family"], key, "index", "includes experimental comparison")
        for qid in x.get("see_also", []):
            edge(key, "question." + qid, "cross_reference", "related question only")
        for r in x["results"]:
            edge(key, "result." + r["observation"], "measurement", r["direction"],
                 direction="Condition relative to reference. Read the outcome and uncertainty before interpreting.")


def example_fields(pairs):
    """Examples annotate existing links without creating edges between results."""
    if not pairs:
        return {}
    examples = [dict(family=p["id"], question=p["question"], reading=p["reading"],
                     results=["result."+p[k] for k in ("first", "second")]) for p in pairs]
    return dict(path_examples=json.dumps(examples, ensure_ascii=False, separators=(",", ":")))


def annotations(items):
    """Retain the exact result subset and rationale for each link without duplicating vertices."""
    if not items:
        return {}
    ids = {role: [] for role in FITS}
    matches = []
    for x, b in items:
        key = "experiment." + x["id"]
        ids[b["fit"]].append(key)
        matches.append(dict(experiment=key, fit=b["fit"], scope=b["scope"],
                            results=["result." + k for k in b["observations"]]))
    return dict(controlled_role=controlled_role(items),
                input_varied=" ".join(ids["Input varied"]), response_measured=" ".join(ids["Response measured"]),
                related_readout=" ".join(ids["Related readout"]),
                evidence_links=json.dumps(matches, ensure_ascii=False, separators=(",", ":")))
