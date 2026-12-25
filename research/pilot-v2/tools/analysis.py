"""Validate the frozen comparisons and link them to their study and observation records."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re
from urllib.parse import urlparse

from packet import proposals
from source_checks import ANCHORS, REGISTRY, SCANS, digest, source_mode

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent / "pilot/data"
ENTRIES = tuple(f"P{i:02d}" for i in range(1, 7))
IDS = {entry + letter for entry in ENTRIES for letter in "abc"}
FIELDS = ("design", "order", "risk", "analysis")
DESIGNS = ("within", "context", "linked", "group", "separate", "unpaired", "gap")
LOCK = "b80ab8f4dc7f1ee6d80e803e5c8bde9b2dbaed9e6aa15895662624d7294e04a4"
READINGS = "3a440969bcb23ef0d289c4962f00ed2b210f904ce7dc4323d9c17ce2fa1a4db8"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def https(url):
    parsed = urlparse(url)
    return parsed.scheme == "https" and bool(parsed.netloc) and not re.search(r"\s", url)


def hashes(file):
    result = {}
    for line in (ROOT / file).read_text(encoding="utf-8").splitlines():
        value, name = line.split("  ", 1)
        require(name not in result and not Path(name).is_absolute() and ".." not in Path(name).parts
                and re.fullmatch("[a-f0-9]{64}", value), f"Invalid hash entry in {file}")
        result[name] = value
    return result


def check_freeze():
    for name, expected in [("protocol/lock.json", LOCK), ("inputs/readings.sha256", READINGS)]:
        require(digest(ROOT / name) == expected, "Modified lock " + name)
    protocol = json.loads((ROOT / "protocol/lock.json").read_text(encoding="utf-8"))
    for name, expected in {**protocol["sha256"], **hashes("inputs/readings.sha256")}.items():
        require(digest(ROOT / name) == expected, f"Frozen input changed {name}")
    return protocol["frozen_utc"]


def rows(name, folder="inputs"):
    path = ROOT / folder / (name + ".tsv") if not name.endswith(".csv") else BASE / name
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t" if path.suffix == ".tsv" else ",")
        require(len(set(reader.fieldnames)) == len(reader.fieldnames), f"Repeated column in {path}")
        data = list(reader)
    require(data, f"Empty input {path}")
    for i, item in enumerate(data, 2):
        require(None not in item and all(v is not None for v in item.values()), f"Columns in {path} line {i}")
        if path.suffix == ".tsv":
            require(all(v.strip() for v in item.values()), f"Blank field in {path} line {i}")
    return data


def index(data, key, expected=None):
    out = {}
    for r in data:
        k = r[key]
        require(k and k not in out, f"Missing or duplicate {key} {k}")
        out[k] = r
    if expected is not None:
        require(set(out) == set(expected), f"Wrong {key} coverage {set(out) ^ set(expected)}")
    return out


def coding(r):
    return tuple(r[k] for k in FIELDS)


def validate_code(r):
    design, order, risk, analysis = coding(r)
    require(design in DESIGNS, f"Unknown design {design}")
    if design in ("linked", "within"):
        require(order in {"before", "after", "unclear"} and risk in {"complete", "selected", "unclear"}
                and analysis in {"association", "correlate", "mediation", "isolated"},
                f"Invalid analysis {coding(r)}")
        if analysis in {"mediation", "isolated"}:
            require(prospective(r) and all(r.get(k, "").strip() for k in
                    ["estimand", "assumptions", "pathway_review", "effect_locator"]),
                    "Causal analysis needs an identified effect and an explicit justification")
    else:
        require((order, risk, analysis) == ("na", "na", "none"), f"Unjustified association {coding(r)}")


def prospective(r):
    return coding(r)[:3] == ("linked", "before", "complete")


def source(row):
    if row.get("url"):
        return row["url"]
    if row.get("pmcid") and re.fullmatch(r"PMC\d+", row["pmcid"]):
        return "https://pmc.ncbi.nlm.nih.gov/articles/" + row["pmcid"] + "/"
    if row.get("pmid"):
        return "https://pubmed.ncbi.nlm.nih.gov/" + row["pmid"] + "/"
    if row.get("registry_id"):
        return "https://clinicaltrials.gov/study/" + row["registry_id"].split(";")[0] + "?tab=results"
    if row.get("doi"):
        return "https://doi.org/" + row["doi"]
    if row["obs_id"] == "C3-O2":
        return "https://iris.who.int/handle/10665/376612"
    if row["obs_id"].startswith("C3-"):
        return ("https://www.idsociety.org/globalassets/idsa/practice-guidelines/immunomod/"
                "idsa-immunomod-mycobacterial-paper-12.23.26.pdf")
    require(row["quote_found_in"].startswith("URL_e22f803a1d43"), "Missing source for " + row["obs_id"])
    return "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=97cc73cc-b5b7-458a-a933-77b00523e193"


def inventory():
    main = index(rows("observations.csv"), "obs_id")
    extra = index(rows("supplement/P06.observations.csv"), "obs_id")
    require(len(main) == 147 and len(extra) == 13 and not main.keys() & extra.keys(), "Pilot roster")
    obs = {**main, **extra}
    cls = index(rows("classification"), "obs_id", obs)
    updates = index(rows("source_updates.csv"), "obs_id")
    require(len(updates) == 11 and updates.keys() <= main.keys(), "Follow-up roster")
    tags = index(rows("observation_tags.csv"), "obs_id", main)
    dictionary = index(rows("terms.csv"), "term_id")
    mapping = rows("term_sources.csv")
    require(len(dictionary) == 282 and len(mapping) == 156 and all(
        x["term_id"] in dictionary for x in mapping), "Dictionary or source phrases")
    provisional = index(rows("glossary"), "term_id")
    provisional_links = defaultdict(list)
    for term, r in provisional.items():
        require(term.startswith("v2.") and term not in dictionary, f"Unmarked provisional term {term}")
        for k in r["records"].split():
            provisional_links[k].append(term)
    require(set(provisional_links) == set(extra), "Supplement glossary coverage")
    catalog = {}
    for k, raw in obs.items():
        desc = cls[k]
        require(desc["role"] in {"event", "marker", "response", "frame", "proxy", "definition",
                                 "decision", "synthesis", "context"}, "Invalid role " + k)
        require(not (desc["role"] == "response" and desc["imposed"] == "none"), "No perturbation " + k)
        require(not (raw["arm"] == "HOST" and desc["role"] in ("event", "proxy")), "HOST event " + k)
        term_ids = tags[k]["term_ids"].split(";") if k in tags else provisional_links[k]
        require(all(t in (dictionary if k in tags else provisional) for t in term_ids), "Unknown term " + k)
        require(https(source(raw)), "Invalid source " + k)
        update = updates.get(k, {})
        identifiers = " ".join(x for x in ["PMID " + raw["pmid"] if raw["pmid"] else "",
                               raw.get("pmcid"), raw.get("doi"), raw.get("registry_id")] if x)
        catalog[k] = dict(**desc, identifiers=identifiers, entry=k.split("-")[0], arm=raw["arm"], study=raw["study_family"],
                          original_design=raw["design"], dictionary="archived" if k in tags else "provisional",
                          term_ids=" ".join(term_ids), source=source(raw), original_access=raw["access"],
                          locator=raw["locator"], amendment=update.get("finding", ""),
                          amendment_limit=update.get("remaining_limit", ""), amendment_url=update.get("url", ""))
    return catalog, dictionary, provisional, mapping, updates


def primary(catalog):
    sheet = index(rows("questions", "protocol"), "id", IDS)
    lead, a, b, final, audit, appraisal = [index(rows(file), "id", IDS) for file in
        ["lead", "reader-a", "reader-b", "decisions", "source-audit", "appraisal"]]
    evidence = index(rows("evidence"), "obs_id")
    seen = {k for row in final.values() for k in row["evidence"].split()}
    require(seen == evidence.keys() and seen <= catalog.keys(), "Result coverage")
    require(len(evidence) == 24, "Empirical denominator changed")
    for k, r in evidence.items():
        access = r["access"]
        require(access in {"registry", "scan", "abstract", "article", "indexed", "online"}
                and https(r["source"]), "Access or locator " + k)
        require((access in {"article", "abstract"} or (k == "P02-P1" and access == "indexed")) == (k in ANCHORS)
                and (access == "registry") == (k in REGISTRY) and (access == "scan") == (k in SCANS),
                "Incompatible source verification " + k)
        r["check"] = source_mode(k)
        r["study"] = catalog[k]["study"]
    comparisons = {}
    for key in sorted(IDS):
        for version in (lead, a, b, final):
            validate_code(version[key])
        x, y, z = a[key], b[key], final[key]
        require(all(k.startswith(key[:3] + "-") for k in z["evidence"].split()), "Outside question " + key)
        require(audit[key]["verdict"] in {"confirmed", "minor", "material"}, "Audit outcome " + key)
        require(coding(lead[key]) == coding(z) or audit[key]["verdict"] == "material", "Untracked change " + key)
        comparisons[key] = {**sheet[key], **z, **appraisal[key],
                            "lead": "/".join(coding(lead[key])), "reader_a": "/".join(coding(x)),
                            "reader_b": "/".join(coding(y)), "audit": audit[key]["verdict"],
                            "agreement": coding(x) == coding(y), "prospective": prospective(z)}
    controls = index(rows("controls", "protocol"), "id")
    require(len(controls) == 5 and all(comparisons[k]["design"] == c["expected"]
            for k, c in controls.items()), "A frozen design control failed")
    agreement = {f: sum(a[k][f] == b[k][f] for k in IDS) for f in FIELDS}
    agreement["all"] = sum(r["agreement"] for r in comparisons.values())
    return comparisons, evidence, agreement, audit, controls


def continuity(catalog, comparisons):
    baseline = {r["Entry"] + "." + r["Link"]: r for r in rows("links.csv")}
    parents = {p[0]: p for p in proposals()}
    require(len(baseline) == 39 and len(parents) == 42, "Proposal counts")
    flagged = {r["Entry"] + "." + r["Link"]: r["Question"] for r in rows("link_questions.csv")}
    require(len(flagged) == 16 and set(flagged) == {k for k, r in baseline.items() if r["Review"]},
            "Review queue coverage")
    answers = index(rows("flags"), "proposal", flagged)
    independent = index(rows("secondary-reader"), "proposal", parents)
    first = rows("components")
    amendments = rows("additions")
    pieces = defaultdict(list)
    keys, compared = set(), set()
    for phase, data in (("first", first), ("reconciliation", amendments)):
        for row in data:
            k, part, q = row["proposal"], row["part"], row["primary"]
            require((k, part) not in keys and k in parents, f"Invalid part {k} {part}")
            keys.add((k, part))
            validate_code(row)
            refs = set(row["records"].split())
            require(refs <= catalog.keys() and all(r.startswith(k[:3] + "-") for r in refs),
                    "Invalid observation for " + k)
            if q != "-":
                require(q not in compared and q[:3] == k[:3] and coding(row) == coding(comparisons[q])
                        and set(comparisons[q]["evidence"].split()) <= refs, "Primary mapping " + q)
                compared.add(q)
            row["phase"] = phase
            row["studies"] = " · ".join(sorted({catalog[r]["study"] for r in refs}))
            pieces[k].append(row)
    require(compared == IDS - {"P01c"} and pieces.keys() == parents.keys(), "Missing comparison links")
    resolutions = index(rows("resolutions"), "proposal")
    conflicts = set()
    summary = []
    for k, (_, measurement, event, pointers) in parents.items():
        parts = pieces[k]
        original = baseline.get(k, {})
        initial = {r["design"] for r in parts if r["phase"] == "first"}
        reader = set(independent[k]["designs"].split(","))
        require(initial and reader <= set(DESIGNS), "Missing or invalid decision " + k)
        require({i.strip() for i in pointers.split(";") if i.strip()} <=
                {id_ for r in parts for id_ in r["records"].split()}, "Dropped source pointer " + k)
        if initial != reader:
            conflicts.add(k)
        reasons = resolutions.get(k, {})
        require((reasons.get("resolution") == "extend") == any(r["phase"] != "first" for r in parts),
                "Untracked amendment " + k)
        summary.append(dict(proposal=k, measurement=measurement, event=event, prior=original.get("Finding", "supplement"),
                            previous_kind=original.get("Kind", ""), previous_sources=pointers,
                            lead_designs=" ".join(sorted(initial)), reviewer_designs=" ".join(sorted(reader)),
                            agreement=initial == reader, designs=" ".join(sorted({r["design"] for r in parts})),
                            parts=len(parts), primary=" ".join(r["primary"] for r in parts if r["primary"] != "-"),
                            flagged=flagged.get(k, ""), response=answers.get(k, {}).get("response", ""),
                            residual=answers.get(k, {}).get("residual", ""), resolution=reasons.get("judgment", "")))
    require(resolutions.keys() == conflicts, "Unresolved independent proposal disagreement")
    return summary, [row for k in parents for row in pieces[k]]


def definitions(catalog):
    checks = index(rows("definitions"), "id", {f"{a}{n}" for a in "HC" for n in (1, 2, 3)})
    for k, r in checks.items():
        require(r["term"] in catalog[r["anchor"]]["term_ids"].split(), "Definition anchor " + k)
        for mode in ("valid", "reject"):
            obs = catalog[r[mode + "_record"]]
            require(obs["entry"] == k, "Wrong side-check source " + k)
            attribute = r[mode + "_attribute"]
            field = r["rule"]
            matches = attribute in obs["term_ids"].split() if field == "term" else obs[field] == attribute
            require(matches == (mode == "valid"), f"Definition substitution failed {k} {mode}")
    return checks


def screen(catalog):
    requests = index(rows("search", "protocol"), "entry", ENTRIES)
    run = index(json.loads((ROOT / "inputs/search.json").read_text(encoding="utf-8")), "entry", ENTRIES)
    hits = {}
    for group, r in run.items():
        require(r["params"] == dict(db="pubmed", term=requests[group]["query"], sort="relevance",
                                    retmax=10, retmode="json", datetype="pdat",
                                    mindate="1800/01/01", maxdate="2026/12/24"), "Search parameters " + group)
        require(len(set(r["screened_ids"])) == min(10, r["total"]) and not r["errors"], "Search count " + group)
        for pos, pid in enumerate(r["screened_ids"], 1):
            require(pid not in hits, "Cross-query PMID duplication needs reconciliation")
            hits[pid] = (group, pos)
    a, b = [index(rows(n), "pmid", hits) for n in ("screen-lead", "screen-independent")]
    amendments = index(rows("screen-reconciliation"), "pmid")
    extraction = index(rows("supplement"), "pmid")
    require(amendments.keys() <= hits.keys() and extraction.keys() <= hits.keys(), "Out-of-bounds hit")
    out = []
    for pid, (group, pos) in hits.items():
        left, right = a[pid], b[pid]
        require(left["entry"] == right["entry"] == group, "Wrong screen question " + pid)
        agree = left["decision"] == right["decision"]
        require(agree or pid in amendments, "Screen disagreement " + pid)
        revised = amendments.get(pid, {})
        final = revised.get("status", left["decision"])
        require(final in {"core", "linked", "boundary", "related", "exclude", "unresolved"}, "Screen code")
        if final in ("core", "linked", "boundary"):
            require(pid in extraction, "Missing search result " + pid)
        if pid in extraction:
            extra = extraction[pid]
            require(extra["status"] == final and extra["paired_to"] in catalog
                    and extra["paired_to"].startswith(group + "-") and https(extra["source"]),
                    "Supplemental extraction " + pid)
        out.append(dict(entry=group, rank=pos, pmid=pid, url="https://pubmed.ncbi.nlm.nih.gov/" + pid + "/",
                        lead=left["decision"], independent=right["decision"], agreement=agree,
                        status=final, overlap=left["overlap"], decision_basis=revised.get("reason", left["rationale"]),
                        independent_locator=right["locator"], extraction=pid in extraction))
    return run, out, extraction


def metric_gate(comparisons, evidence, agreement, screen_results):
    """Use integer cross-products. Equality at a prespecified boundary passes."""
    experimental = index(rows("experimental"), "id")
    require(experimental.keys() == {k for k, r in comparisons.items() if r["origin"] == "core"} | {"P04c"},
            "Experimental classification coverage")
    for k, r in experimental.items():
        require(r["record"] in comparisons[k]["evidence"].split()
                and r["level"] in {"dedicated", "nested"} and r["shared"] in {"yes", "no"}
                and (r["natural"] == "yes") == (comparisons[k]["design"] != "within"),
                "Experimental contrast " + k)
    candidates = [k for k, r in experimental.items() if not k.startswith("P06")
                  and r["level"] == "dedicated" and r["natural"] == "yes" and r["condition"] in {"yes", "partial"}]
    paired = [k for k, r in experimental.items() if r["natural"] == r["shared"] == r["condition"] == "yes"
              and prospective(comparisons[k])]
    access = Counter(r["access"] for r in evidence.values())
    material = [k for k, r in comparisons.items() if r["audit"] == "material"]
    n = len(comparisons)
    m = len(evidence)
    uncertain = sum(access[key] for key in ("abstract", "online", "indexed"))
    metrics = dict(n=n, empirical=m, design_counts=dict(Counter(r["design"] for r in comparisons.values())),
                   access=dict(access), limited=uncertain, agreement=agreement, material=material,
                   audits=dict(Counter(r["audit"] for r in comparisons.values())),
                   linked=[k for k, r in comparisons.items() if r["design"] == "linked"],
                   prospective=[k for k, r in comparisons.items() if prospective(r)],
                   formal_correlates=[k for k, r in comparisons.items() if r["analysis"] == "correlate"],
                   causal=[k for k, r in comparisons.items() if r["analysis"] in {"mediation", "isolated"}],
                   dedicated_candidates=candidates, prospective_dedicated=[k for k in paired if k in candidates],
                   prospective_including_nested=paired, search_counts=dict(Counter(r["status"] for r in screen_results)),
                   search_agreement=sum(r["agreement"] for r in screen_results),
                   search_n=len(screen_results),
                   core_screen={name: sum(r[name] == "core" for r in screen_results)
                                for name in ("lead", "independent")},
                   core_union=sum("core" in (r["lead"], r["independent"]) for r in screen_results),
                   core_common=sum(r["lead"] == r["independent"] == "core" for r in screen_results),
                   binary_agreement=sum((r["lead"] == "core") == (r["independent"] == "core")
                                        for r in screen_results),
                   omitted_design_agreement={
                       group: sum(r["reader_a"].split("/")[0] == r["reader_b"].split("/")[0]
                                  for k, r in comparisons.items() if k[:3] != group) for group in ENTRIES})
    # These checks are reached only after successful integrity validation and complete readings.
    status = {"integrity": "passed",
              "access": "passed" if 3 * access["abstract"] <= m else "failed",
              "experimental": "passed" if candidates else "failed",
              "repeatability": "passed" if n == 18 and agreement["design"] >= 15 and 5 * len(material) <= n else "failed",
              "clinical": "unevaluated"}
    # Post-reading sensitivity. The paper describes never-cases as comparators.
    conservative = {k: ({**row, "risk": "unclear"} if k == "P04c" else row)
                    for k, row in comparisons.items()}
    metrics["sensitivity"] = {
        "additional_material_rows_to_fail": max(0, n // 5 + 1 - len(material)),
        "annotated": [k for k, r in comparisons.items() if r["audit"] != "confirmed"],
        "if_p04c_unclear": [k for k, r in conservative.items() if prospective(r)],
        "strict_date_separation": [k for k, r in comparisons.items() if prospective(r) and k != "P05c"],
        "both_challenges": [k for k, r in conservative.items() if prospective(r) and k != "P05c"],
        "nested_with_verified_risk_sets": [k for k in paired if prospective(conservative[k])],
        "dedicated_exact_condition": [k for k in candidates if experimental[k]["condition"] == "yes"],
        "access_including_unarchived": "passed" if 3 * uncertain <= m else "failed",
    }
    metrics["checks"] = status
    metrics["decision"] = "limited validation" if set(status.values()) == {"passed"} else "hold expansion"
    return metrics, experimental


def build():
    frozen = check_freeze()
    catalog, terms, provisional, phrases, updates = inventory()
    checks = definitions(catalog)
    comparisons, evidence, agree, audit, controls = primary(catalog)
    parents, parts = continuity(catalog, comparisons)
    requests, screened, extra = screen(catalog)
    metrics, experiments = metric_gate(comparisons, evidence, agree, screened)
    calibration, retrieval = triage(screened)
    metrics["triage"] = retrieval
    prompts = index(rows("review-questions"), "id", comparisons)
    require(len({r["question"] for r in prompts.values()}) == len(comparisons),
            "Review prompts must be specific to each comparison")
    for key, row in prompts.items():
        links = row["additional_sources"]
        require(links == "-" or all(https(s) for s in links.split()), "Additional source " + key)
    post_review = rows("post-review")
    require({r["entry"] for r in post_review} == set(ENTRIES) and all(
            all(q in comparisons and q.startswith(r["entry"]) for q in r["comparisons"].split())
            and https(r["source"]) for r in post_review), "Post-reading review")
    condition = rows("condition-check")
    require(len(condition) == 2 and all(r["id"] == "P01c" and https(r["source"]) for r in condition),
            "Nested sensitivity check")
    metrics.update(frozen_utc=frozen, proposals=len(parents), parts=len(parts),
                   previous_n=sum(row["prior"] != "supplement" for row in parents),
                   previous_support=dict(Counter(row["designs"] for row in parents if row["prior"] == "supports")),
                   proposal_agreement=sum(row["agreement"] for row in parents),
                   flagged=sum(bool(row["flagged"]) for row in parents), controls=len(controls),
                   definition_checks=len(checks), first_hits=sum(r["total"] for r in requests.values()),
                   total_records=len(catalog), followups=len(updates),
                   original_hosts=dict(Counter(r["imposed"] for r in catalog.values()
                                               if r["entry"] in ENTRIES[:5] and r["arm"] == "HOST")))
    for k, record in catalog.items():
        record["fixed_comparisons"] = " ".join(q for q, r in comparisons.items() if k in r["evidence"].split())
        record["proposals"] = " ".join(sorted({r["proposal"] for r in parts if k in r["records"].split()}))
        record["use"] = ("definition check" if record["entry"] not in ENTRIES else
                         "specified comparison" if record["fixed_comparisons"] else
                         "continuity only" if record["proposals"] else "family context")
        record["fresh_access"] = evidence.get(k, {}).get("access", "")
        record["fresh_source"] = evidence.get(k, {}).get("source", "")
    return dict(metrics=metrics, comparisons=comparisons, experiments=experiments, evidence=evidence,
                entries=index(rows("entries"), "entry", ENTRIES), post_review=post_review, condition=condition,
                inventory=catalog, controls=controls, definitions=checks, parents=parents, parts=parts,
                checks=audit, terms=terms, glossary=provisional, mappings=phrases, followups=updates,
                requests=requests, screening=screened, supplement=extra, calibration=calibration, prompts=prompts)


def arithmetic(data):
    """Check published denominators and simple derived values. Never synthesize a clinical effect."""
    ev = data["evidence"]
    updates = data["followups"]
    tests = []

    def values(k, field, *tokens):
        content = (updates[k] if field == "finding" else ev[k])[field]
        for token in tokens:
            require(token in content, f"Transcription {k} {field} {token}")

    def calculate(label, result, expected, digits, interpretation):
        require(round(result, digits) == expected, "Calculation " + label)
        tests.append({"check": label, "calculated": f"{result:.{digits}f}", "interpretation": interpretation})

    values("P01-H1", "finding", "108", "120", "62", "58")
    values("P01-H2", "denominator", "62 of 63 vs 60 of 60")
    values("P01-P1", "estimate", "0.20 vs 0.50")
    calculate("P01 treated across periods", 62 + 58, 120, 0, "Different from 62 vs 60 in the initial comparison.")
    values("P02-H2", "estimate", "112/383 (29.2%) vs 32/386 (8.3%)", "20.9")
    values("P02-P3", "estimate", "1/383 vs 0/386")
    calculate("P02 crude difference in points", 100*(112/383 - 32/386), 20.953, 3,
              "The reported stratified estimate is 20.9. Its CI belongs to the adjusted analysis.")
    values("P03-H1", "estimate", "25.34 vs 33.33", "−7.99")
    values("P03-H1", "denominator", "44 vs 26")
    values("P03-P8", "estimate", "0/46 vs 2/26")
    calculate("P03 day 42 water loss", 25.34 - 33.33, -7.99, 2, "Lesional site, drug minus placebo in g/m²/h.")
    values("P04-H1", "denominator", "82 vs 76")
    values("P04-P1", "denominator", "870 vs 851", "1,633.1 vs 1,431.9")
    values("P04-P1", "estimate", "49 vs 135", "0.32")
    values("P04-P3", "finding", "922 vs 924", "49 vs 62", "2 vs 10", "1 vs 1")
    values("P04-P6", "finding", "454 vs 426", "226 vs 262", "190 vs 163")
    calculate("P04 immunogenicity subset", 82 + 76, 158, 0, "Month 2 concentration denominators.")
    calculate("P04 vaccine risk set", 922-49-2-1, 870, 0, "Also 454 + 226 + 190 by prophylaxis duration.")
    calculate("P04 placebo risk set", 924-62-10-1, 851, 0, "Also 426 + 262 + 163 by prophylaxis duration.")
    calculate("P04 observed incidence ratio", (49/1633.1)/(135/1431.9), .32, 2, "Checks the rounded estimate only.")
    calculate("P04 longer prophylaxis percentage", 100*(190+163)/(870+851), 20.5, 1, "Printed as 20.0%. Keep the discrepancy.")
    values("P04-H7", "estimate", "0.81 per unit")
    values("P04-P10", "estimate", "7/53 vs 19/58")
    values("P05-H1", "estimate", "6.6 vs 9.4")
    values("P05-P9", "estimate", "3.5 vs 2.5", "difference 1.1")
    calculate("P05 subtraction of rounded means", 3.5-2.5, 1.0, 1, "Does not replace the paired estimate of 1.1.")
    calculate("P05 standard period episodes per person", 134/41, 3.27, 2,
              "Unscaled totals do not reproduce the reported 3.5. The reason remains unresolved.")
    calculate("P05 high period upper bound among completers", 100/41, 2.44, 2,
              "Even all 100 episodes among 41 paired participants could not round to 2.5 without further adjustment.")
    values("P06-H2", "denominator", "14 vs 4")
    calculate("P06 baseline sample", 14 + 4, 18, 0, "Measured among 22 infected, with 4 symptomatic people missing.")
    annual = rows("finland")
    require([int(r["year"]) for r in annual] == list(range(2003, 2020)), "Finland years")
    values("P06-P1", "window", "2009–2019", "2003–2019")
    calculate("P06 Table 2 episodes", sum(int(r["episodes"]) for r in annual),
              294, 0, "2003–2019. The standardized ratio uses 2009–2019.")
    calculate("P06 Table 2 follow-up years", sum(int(r["follow_up_years"]) for r in annual),
              32437, 0, "The paper also reports 37,175 years with functioning grafts. Comparability unresolved.")
    recent = [r for r in annual if int(r["year"]) >= 2009]
    for key, expected in [("episodes", 280), ("follow_up_years", 24019)]:
        calculate("P06 2009–2019 " + key.replace("_", " "), sum(int(r[key]) for r in recent), expected,
                  0, "Derived window total only. This cannot supply the expected count for the standardized ratio.")
    calculate("C1 proven or probable percentage", 100*19/250, 7.6, 1, "The denominator excludes seven untreated participants.")
    values("C2-O5", "finding", "276/1091", "86/1089")
    calculate("C2 episodes", 350 + 103, 453, 0, "Repeat episodes count.")
    calculate("C2 affected people", 276 + 86, 362, 0, "One contribution per person.")
    calculate("C2 placebo percentage", 100*276/1091, 25.3, 1, "Companion report says 24%.")
    calculate("C2 active percentage", 100*86/1089, 7.9, 1, "Companion report says 9%.")
    calculate("C2 crude placebo rate", 100*350/2515, 13.9, 1, "Table 2 reports 14.1 after adjustment for clustering.")
    return tests


def triage_action(row):
    s, r, j = (row[field] for field in ("scope", "response", "joint"))
    require(s in {"yes", "no", "unclear"}, "Review scope")
    if s == "no":
        require((r, j) == ("na", "na"), "Out-of-scope record has a classification")
        return "set aside"
    require(r in {"controlled", "none", "possible", "unclear"} and j in {"yes", "none", "possible", "unclear"},
            "Triage response or joint code")
    if s == "yes" and (r == "controlled" or j == "yes"):
        return "priority"
    if s == "unclear" or {r, j} & {"possible", "unclear"}:
        return "retrieve to decide"
    return "set aside"


def triage(screened):
    frozen_file = ROOT / "protocol/triage-lock.json"
    require(digest(frozen_file) == "e1f1d4545d44da8c68008382dd960f3ac66c38877dde102d8f9a8563825bea65",
            "Modified triage lock")
    require(digest(ROOT / "inputs/triage.sha256") ==
            "db5cf95c42aaeb0662ace4576ef5acd130e453a8dea0b6a60a5553f25721af36",
            "Modified calibration readings")
    frozen = json.loads(frozen_file.read_text(encoding="utf-8"))
    for name, expected in {**frozen["sha256"], **hashes("inputs/triage.sha256")}.items():
        require(digest(ROOT / name) == expected, "Calibration input changed " + name)
    pmids = [hit["pmid"] for hit in screened]
    a, b = [index(rows("triage-" + letter), "pmid", pmids) for letter in "ab"]
    out = []
    anchors = {r["pmid"] for r in screened if r["status"] in ("core", "linked")}
    chosen = [set(), set()]
    for hit in screened:
        pid = hit["pmid"]
        r = dict(entry=hit["entry"], pmid=pid, url=hit["url"], earlier=hit["status"], known=pid in anchors)
        for i, version in enumerate((a, b)):
            item = version[pid]
            require(r["entry"] == item["entry"], "Wrong triage assignment")
            prefix = "ab"[i] + "_"
            for field in ("scope", "response", "joint", "reason"):
                r[prefix+field] = item[field]
            action = triage_action(item)
            r[prefix+"action"] = action
            if action != "set aside":
                chosen[i].add(pid)
        r["agreement"] = r["a_action"] == r["b_action"]
        r["check_full_text"] = pid in chosen[0] or pid in chosen[1]
        out.append(r)
    both, either = chosen[0] & chosen[1], chosen[0] | chosen[1]
    stats = dict(utc=frozen["utc"], n=len(out), known=len(anchors),
                 fields={f:sum(r["a_"+f] == r["b_"+f] for r in out)
                         for f in ("scope", "response", "joint", "action")},
                 jointly_in_scope=sum(r["a_scope"] == r["b_scope"] == "yes" for r in out),
                 binary=len(out) - len(chosen[0] ^ chosen[1]), both=len(both), either=len(either),
                 neither=len(out)-len(either), missed=sorted(anchors-either), missed_if_both=sorted(anchors-both),
                 selected=[len(c) for c in chosen], reader_misses=[sorted(anchors-c) for c in chosen],
                 priority=[sum(r[p + "_action"] == "priority" for r in out) for p in ("a", "b")])
    return out, stats
