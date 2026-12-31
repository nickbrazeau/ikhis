"""Oesinghaus et al. v1. Keep the stimulus, recipient, and RNA label distinct.

Read only local, attributed factual extracts. No effect is assigned by tracing
a path, matching a name, interpreting a receptor annotation or thresholding
the rounded magnitude. The matrix and RNA results describe the same screen.
"""
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
PMID = "41446101"
DOI = "10.64898/2025.12.12.693897"
BOOK = "https://pmc-oa-opendata.s3.amazonaws.com/PMC12724453.1/media-2.xlsx"
DIGEST = "9a8e91c4fccbd91a2660bd1cfcdd30ad8370cf615f471223522b62850d0611a4"
CREDIT = ("Oesinghaus et al., A single-cell cytokine dictionary of human peripheral blood, "
          "bioRxiv v1 (2025), Supplementary Tables 2–4, 6 and 8. "
          "IKHIS harmonized the labels and rounded the numeric fields to six significant digits.")
LIMIT = ("One 24-hour screen in mixed blood cells. Strong refers to the authors’ RNA criterion. "
         "A result below it can include gene changes. Neither category identifies direct signaling, "
         "protein release or a clinical effect.")
DISPUTE = ("Table 4 marks NKT cells, B cells and conventional dendritic cells for CD40L. "
           "The Results text names only B cells and conventional dendritic cells. "
           "IKHIS retains the table value and flags the disagreement.")
# Keep existing permalinks. These two comparisons already have other readouts.
EXISTING = {"mol.il32-beta": "hcd-il32-myeloid", "mol.ifnb": "hcd-ifnb-program"}
PREVIOUS = {2626: "hcd-il32-il10", 2652: "hcd-il32-cxcl8", 2654: "hcd-il32-cxcl10"}


def check(ok, message):
    if not ok:
        raise ValueError("Cytokine screen · " + message)


def read(name):
    with (DATA / f"cytokine_{name}.tsv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def collection():
    cells = read("cells")
    terms = read("terms")
    shots = []
    for row in read("matrix"):
        stimulus = row["stimulus"]
        values = []
        for c in cells:
            key = c["label"]
            flag = row[key + " strong"]
            check(flag in ("0", "1"), f"missing or invalid classification for {stimulus} / {key}")
            values.append(dict(cell=c["term"], magnitude=float(row[key]), strong=flag == "1"))
        receptors = row["receptor_annotation"]
        shots.append(dict(row=int(row["row"]), stimulus=stimulus, group=row["group"],
                          receptors=[] if receptors == "-" else [s.split(",") for s in receptors.split("|")],
                          example=row["example"], values=values, count=sum(v["strong"] for v in values),
                          result="hcd-breadth-" + stimulus[4:],
                          experiment=EXISTING.get(stimulus, "hcd-" + stimulus[4:]),
                          note=DISPUTE if stimulus == "mol.cd40l" else ""))
    examples = read("examples")
    chosen = {int(d["row"]): d for d in examples}
    check(len(chosen) == len(examples), "duplicate RNA illustration")
    rna = read("rna")
    for r in rna:
        number = r["row"] = int(r["row"])
        r["log2fc"] = float(r["log2fc"])
        r["adjusted_p"] = float(r["adjusted_p"])
        r["subunit_log2fc"] = [float(v) for v in r["subunit_log2fc"].split(",")]
        if number in chosen:
            check(all(chosen[number][key] == r[key] for key in ("stimulus", "target", "cell")),
                  f"RNA illustration no longer matches source row {number}")
            r["result"] = f"hcd-rna-{number}"
        if number in PREVIOUS:
            r["result"] = PREVIOUS[number]
    check(chosen.keys() <= {r["row"] for r in rna} - PREVIOUS.keys(), "unmatched or repeated example")
    return dict(source=PMID, doi=DOI, credit=CREDIT, url=BOOK, sha256=DIGEST, limit=LIMIT,
                license="https://creativecommons.org/licenses/by-nc/4.0/",
                cells=cells, terms=terms, profiles=shots, rna=rna, other=read("other"))


def other_comparisons(screen, net, obs):
    """Return only authored endpoint comparisons from outside this screen.

    A paper may supply many outcomes but appears once per comparison. A gene
    annotation, shared protein record or neighboring measurement cannot fill a gap.
    """
    pairs = {t["term"]: [] for t in screen["terms"] + screen["other"]}
    for x in net["experiments"]:
        if obs[x["results"][0]["observation"]]["source"] == PMID:
            continue
        for b in x["links"]:
            if b["fit"] == "Related readout":
                continue
            for k in (b["source"], b["target"]):
                if k in pairs and x["id"] not in pairs[k]:
                    pairs[k].append(x["id"])
    return pairs


# Two curated examples for cell labels defined by this study. Do not extend
# the mark to a receptor-defined subset, a protein measurement or every hit.
CELL_EXAMPLES = {"mol.il1a": "cell.mono16", "mol.il33": "cell.nkt"}


def assign(screen, net, observations):
    """Add a profile to each PBS comparison, reusing the study and earlier results."""
    items = {x["id"]: x for x in net["experiments"]}
    nodes = {n["id"]: n for n in net["nodes"]}
    obs = {o["id"]: o for o in observations}
    names = {c["term"]: c["name"] for c in screen["cells"]}
    targets = {r["term"]: r["genes"] for r in screen["terms"]}
    examples = defaultdict(list)
    for r in screen["rna"]:
        if r.get("result"):
            examples[r["stimulus"]].append(r)
    for row in screen["profiles"]:
        key = row["stimulus"]
        name = nodes[key]["name"]
        title = f"Which blood populations met the strong RNA criterion after {name}?"
        xid = row["experiment"]
        if xid not in items:
            item = dict(id=xid, family=nodes[key]["family"], title=title, system="Cell assays",
                        design="Parallel conditions", group="Controlled", change=f"Added {name}",
                        reference="PBS vehicle", results=[], links=[], see_also=[])
            net["experiments"].append(item)
            items[xid] = item
        x = items[xid]
        x["title"] = title if not examples[key] else f"How did blood-cell RNA change after {name}?"
        common = dict(source=PMID, study="PMID-" + PMID, arm="HOST", setting=title,
                      population="Mixed peripheral blood mononuclear cells from 12 healthy donors aged 34–75",
                      design="Parallel conditions · cell or tissue assay", contrast=f"{name} versus PBS vehicle",
                      window="24 hours", screen=key)
        count = row["count"]
        members = [names[v["cell"]] for v in row["values"] if v["strong"]]
        sample = row["example"]
        match = next(v for v in row["values"] if v["cell"] == sample)
        scope = (f'The RNA response in {names[sample]} {"met" if match["strong"] else "fell below"} '
                 f'the study criterion. Table 3 magnitude {match["magnitude"]:.6g}. '
                 'The map shows one population. The grid covers all twelve.')
        estimate = f"{count} of 12 populations met the strong-response criterion."
        if 0 < count < 12:
            estimate += " These were " + ", ".join(members[:-1]) + (" and " if count > 1 else "") + members[-1] + "."
        if row["note"]:
            estimate += " " + row["note"]
        oid = row["result"]
        observations.append(dict(common, id=oid, role="RNA response breadth",
            compartment="Twelve blood-cell populations in mixed culture",
            denominator="12 populations, each counted once. The same 12-donor screen contributes all profiles. "
                        "Donor counts for individual comparisons may vary.",
            terms=["read.cytokine-breadth", key, sample],
            outcome=f"{name} · breadth of strong RNA responses", estimate=estimate,
            uncertainty="Table 4 gives an empirical classification, without a confidence interval for breadth. "
                        "The composite magnitude is a separate, unsigned measure.",
            qualification=LIMIT, locator=f'Supplementary Tables 2, 3 and 4, row {row["row"]} ({name}).'))
        x["results"].append(dict(observation=oid, direction="Threshold met" if count else "Below threshold"))
        x["links"].append(dict(source=key, target=sample, fit="Input varied", observations=[oid], scope=scope))
        if key in CELL_EXAMPLES:
            check(sample == CELL_EXAMPLES[key] and match["strong"], f"changed RNA example for {key}")
            observations[-1]["terms"].append("fn.receive-signal")
            x["links"].append(dict(source=sample, target="fn.receive-signal", fit="Response measured",
                                   observations=[oid], scope=f"{name} versus PBS. {scope} "
                                   "This mixed culture cannot separate direct and indirect responses."))
        for r in examples[key]:
            marker, t, cell = r["result"], r["target"], r["cell"]
            gene = targets[t]
            direction = {"upregulated": "Higher", "downregulated": "Lower"}[r["classification"]]
            scope = (f'RNA in {names[cell]} within mixed blood cultures. An indirect response is possible. '
                     'This comparison does not measure protein release or activity.')
            if t in ("mol.ccl4l2", "mol.ccl3l1"):
                scope += " The gene label does not establish unique read assignment among similar loci."
            if key == "mol.il5":
                scope += " This single-gene change coexists with a below-threshold overall response."
            record = dict(common, id=marker, role="RNA response", compartment=names[cell] + " in mixed culture",
                denominator="The screen included 12 donors. Counts were aggregated by donor, cell type and condition. "
                            "The table does not give a donor count for this row.",
                terms=["read.induced-rna", key, t, cell], setting=f"How did {name} affect {gene} RNA in {names[cell]}?",
                outcome=f"{direction} {gene} RNA in {names[cell]}",
                estimate=f'{gene} log₂ fold change {r["log2fc"]:+.3f} versus PBS.',
                uncertainty=f'Adjusted P = {r["adjusted_p"]:.3g}. Table 8 reports no confidence interval.',
                qualification=scope, locator=f'Supplementary Table 8, row {r["row"]}.')
            if marker in obs:
                # Preserve the original myeloid context for the earlier named results.
                check(set((key, t)) <= set(obs[marker]["terms"]), "previous RNA result changed identity")
                record["terms"].append("cell.monocyte")
                obs[marker].update(record)
                continue
            observations.append(record)
            x["results"].append(dict(observation=marker, direction=direction))
            x["links"].append(dict(source=key, target=t, fit="Input varied", observations=[marker], scope=scope))
    screen["comparisons"] = other_comparisons(screen, net, {o["id"]: o for o in observations})


def validate(data):
    sc = data["cytokines"]
    cells = [c["term"] for c in sc["cells"]]
    terms = {t["term"]: t for t in sc["terms"]}
    grouped = {p["stimulus"]: p for p in sc["profiles"]}
    nodes = {n["id"] for n in data["network"]["nodes"]}
    obs = {o["id"]: o for o in data["observations"]}
    xs = {x["id"]: x for x in data["network"]["experiments"]}
    check(len(set(cells)) == len(cells) == 12 and set(cells) <= nodes and "cell.pdc" not in cells,
          "wrong set of analyzed cells")
    check(len(terms) == len(sc["terms"]) == 186 and terms.keys() <= nodes and
          [t["row"] for t in terms.values() if t["row"] != "-"] == [str(i) for i in range(2, 185)],
          "check all 183 reference entries and three additional RNA labels")
    supplement = {t["term"] for t in sc["other"]}
    check(len(supplement) == len(sc["other"]) and supplement <= nodes - terms.keys() and
          all(t["group"] and t["genes"] and t["scope"] for t in sc["other"]),
          "non-screen names must be distinct and have an explicit interpretation")
    check(sc["comparisons"] == other_comparisons(sc, data["network"], obs),
          "outside comparisons must refer to measured endpoints from separate studies")
    check(all(sc["comparisons"][t["term"]] or t["group"] == "historical name" for t in sc["other"]),
          "missing comparison for a signal outside the reference roster")
    check(len(grouped) == 90 and grouped.keys() <= terms.keys() and
          [p["row"] for p in sc["profiles"]] == list(range(2, 92)), "missing or repeated input")
    for k, p in grouped.items():
        vals = p["values"]
        check([v["cell"] for v in vals] == cells and p["example"] in cells, f"misaligned cells for {k}")
        check(all(isinstance(v["strong"], bool) and math.isfinite(v["magnitude"]) and v["magnitude"] >= 0
                  for v in vals) and sum(v["strong"] for v in vals) == p["count"], f"invalid profile for {k}")
        check(next(v["strong"] for v in vals if v["cell"] == p["example"]) == bool(p["count"]),
              f"illustrated population contradicts the overall classification for {k}")
        check(bool(p["note"]) == (k == "mol.cd40l"), f"check conflict for {k}")
        x = xs[p["experiment"]]
        check(obs[p["result"]].get("screen") == k and obs[p["result"]]["source"] == PMID and
              x["reference"] == "PBS vehicle" and any(b["source"] == k and b["target"] == p["example"]
              and b["fit"] == "Input varied" and p["result"] in b["observations"] for b in x["links"]),
              f"illustration does not match comparison for {k}")
    check(sum(p["count"] for p in grouped.values()) == 349, "Table 4 count changed")
    seen = set()
    for i, r in enumerate(sc["rna"], 2):
        s, c, t = key = r["stimulus"], r["cell"], r["target"]
        check(r["row"] == i and key not in seen and c in cells and s in grouped and t in terms,
              f"unmatched or duplicate RNA record {i}")
        check(0 <= r["adjusted_p"] <= 1 and math.isfinite(r["log2fc"]) and
              len(r["subunit_log2fc"]) == len(terms[t]["genes"].split(",")) and
              all(math.isfinite(a) for a in r["subunit_log2fc"]), f"invalid numeric fields at row {i}")
        if "result" in r:
            x = xs[grouped[s]["experiment"]]
            check({s, c, t} <= set(obs[r["result"]]["terms"]) and
                  any(b["source"] == s and b["target"] == t and r["result"] in b["observations"]
                      for b in x["links"]), f"RNA illustration mismatch at row {i}")
        seen.add(key)
    check(Counter(r["classification"] for r in sc["rna"]) ==
          {"upregulated": 925, "downregulated": 416, "neither": 1821}, "Table 8 classifications changed")


def graph_records(sc, edge):
    """Rows belong to results or comparisons. No RNA change becomes a biological arrow."""
    by_input = {p["stimulus"]: p for p in sc["profiles"]}
    terms = {r["term"]: r for r in sc["terms"]}
    common = dict(screen_doi=DOI, screen_context="24 hours versus PBS in mixed blood cells",
                  dataset_terms=sc["license"])
    for k, p in by_input.items():
        for v in p["values"]:
            edge("result." + p["result"], v["cell"], "screen_response",
                 "met criterion" if v["strong"] else "below criterion", **common,
                 stimulus=k, magnitude=str(v["magnitude"]), strong=str(v["strong"]).lower(),
                 source_row=f'Tables 2–4 row {p["row"]}', discrepancy=p["note"])
    for r in sc["rna"]:
        key = by_input[r["stimulus"]]["experiment"]
        edge("experiment." + key, r["target"], "rna_readout", r["classification"], **common,
             stimulus=r["stimulus"], population=r["cell"], response_genes=terms[r["target"]]["genes"],
             log2fc=str(r["log2fc"]), subunit_log2fc=",".join(map(str, r["subunit_log2fc"])),
             adjusted_p=str(r["adjusted_p"]), source_row=f'Table 8 row {r["row"]}',
             illustrated_result="result." + r["result"] if r.get("result") else "")
