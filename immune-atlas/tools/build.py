"""Build the offline IKHIS edition using the Python standard library."""

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import immune_network  # noqa: E402
import diagram  # noqa: E402
import experiments  # noqa: E402
import cytokines  # noqa: E402
import cells  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT.parent / "research"
ARMS = ("HOST", "PATHOGEN", "CONTEXT")
POPULATIONS = ("Prenatal tissue", "Pregnancy or postpartum", "Infants and toddlers",
               "Children and adolescents", "Adults", "Older adults")
DETAILS = ("locator", "outcome", "contrast", "denominator", "window",
           "estimate", "uncertainty", "qualification", "study")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def curated(name):
    return json.loads(read(ROOT / "data" / f"{name}.json"))


def table(path):
    with (RESEARCH / path).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t" if path.endswith(".tsv") else ","))


def index(rows, field="id"):
    result = {}
    for row in rows:
        key = row[field]
        require(re.fullmatch(r"[A-Za-z0-9.-]+", key), f"Invalid identifier {key!r}")
        require(key not in result, f"Duplicate {field} {key}")
        result[key] = row
    return result


def families():
    result = []
    for line in read(RESEARCH / "BLUEPRINT.md").splitlines():
        if re.match(r"\| F\d\d · ", line):
            label, capability, examples, distinction = map(str.strip, line.strip("|").split("|"))
            key, name = label.split(" · ")
            result.append(dict(id=key, name=name, capability=capability,
                               examples=examples, distinction=distinction))
    branches = curated("family_branches")
    require(result and [f["id"] for f in result] == list(branches),
            "Blueprint and the function branches must agree on family identifiers and order")
    for f in result:
        f["branches"] = branches[f["id"]]
    return result


# External labels are cross-references. They never change the local definition.
ONTOLOGIES = {
    "CL": ("Cell Ontology", "https://obofoundry.org/ontology/cl.html"),
    "UBERON": ("Uberon", "https://obofoundry.org/ontology/uberon.html"),
    "GO": ("Gene Ontology Consortium", "https://geneontology.org/docs/go-citation-policy/"),
    "UniProtKB": ("UniProt Consortium", "https://www.uniprot.org/help/license"),
    "HGNC": ("HGNC", "https://www.genenames.org/"),
    "MONDO": ("Mondo Disease Ontology", "https://mondo.monarchinitiative.org/pages/download/"),
    "RxNorm": ("RxNorm", "https://www.nlm.nih.gov/research/umls/rxnorm/docs/termsofservice.html"),
}


def external_id(identifier):
    db, _, key = identifier.partition(":")
    require(db in ONTOLOGIES, f"Unknown identifier system {db}")
    if db == "RxNorm":
        require(re.fullmatch("[1-9][0-9]*", key), f"Invalid RxCUI {identifier}")
        return f"https://rxnav.nlm.nih.gov/REST/rxcui/{key}/properties.json"
    if db == "HGNC":
        require(re.fullmatch("[1-9][0-9]*", key), f"Invalid HGNC identifier {identifier}")
        return "https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/" + identifier
    if db == "UniProtKB":
        require(re.fullmatch("[A-Z0-9]{6}([A-Z0-9]{4})?", key), f"Invalid accession {identifier}")
        return f"https://www.uniprot.org/uniprotkb/{key}/entry"
    require(re.fullmatch("[0-9]{7}", key), f"Invalid ontology identifier {identifier}")
    if db == "GO":
        return "https://www.ebi.ac.uk/QuickGO/term/" + identifier
    return f"https://purl.obolibrary.org/obo/{db}_{key}"


def add_mappings(terms):
    vocab = index(terms)
    for t in terms:
        t["mappings"] = []
    for item in table(str(ROOT / "data/mappings.tsv")):
        key = item.pop("term")
        require(key in vocab, f"Unmatched term {key}")
        item["url"] = external_id(item["identifier"])
        for field in ("note", "paired"):
            if item[field] == "-":
                item[field] = ""
        vocab[key]["mappings"].append(item)


def validate_mappings(t):
    ids = set()
    pairs = {"Encoding gene": "Human protein", "Example gene": "Example protein",
             "Subunit gene": "Protein subunit", "Precursor gene": "Precursor protein"}
    pairs.update({v: k for k, v in pairs.items()})
    all_refs = {m["identifier"]: m for m in t["mappings"]}
    for r in t["mappings"]:
        code = r["identifier"]
        db = code.split(":")[0]
        require(code not in ids, f"{t['id']} repeats mapping {code}")
        ids.add(code)
        require(external_id(code) == r["url"], f"{t['id']} mismatched identifier URL")
        start = {"cell or cell state": {"CL"}, "tissue or compartment": {"UBERON", "GO"},
                 "molecule or complex": {"GO", "HGNC", "UniProtKB"}, "function": {"GO"},
                 "immune state": {"MONDO"}, "perturbation": {"RxNorm"}}
        require(db in start.get(t["type"], set()), f"{t['id']} invalid identifier type")
        relations = {"UniProtKB": {"Human protein", "Example protein", "Protein subunit", "Precursor protein"},
                     "HGNC": {"Encoding gene", "Example gene", "Subunit gene", "Precursor gene"}, "RxNorm": {"Ingredient"},
                     "MONDO": {"Concept", "Broader category", "Example"}}
        allowed = relations.get(db, {"Concept", "Example", "Related process", "Related structure",
                                     "Broader category"})
        require(r["relation"] in allowed, f"{t['id']} invalid mapping relation")
        nonempty(dict(r, id=t["id"]), ("label", "basis", "checked"))
        require(re.fullmatch(r"20\d\d-\d\d-\d\d", r["checked"]), f"{code} missing retrieval date")
        if r["relation"] not in ("Concept", "Human protein", "Encoding gene"):
            require(bool(r["note"]), f"{t['id']} missing mapping qualification")
        if r["relation"] in pairs:
            other = all_refs.get(r.get("paired"))
            require(other and other.get("paired") == code and
                    other["relation"] == pairs[r["relation"]],
                    f"{t['id']} gene and protein references must be paired")
        else:
            require(not r.get("paired"), f"{t['id']} unexpected identifier pair")


def vocabulary_credit():
    return [{"id": key, "name": title, "url": url} for key, (title, url) in ONTOLOGIES.items()]


def dictionary():
    wording = defaultdict(list)
    for row in table("pilot/data/term_sources.csv"):
        wording[row["term_id"]].append(row["raised_term"])
    terms = []
    for row in table("pilot/data/terms.csv"):
        key = row["term_id"]
        # Legacy prompts often name several distinctions side by side.
        # Retain their provenance without turning every heading into synonyms.
        headings = sorted(set(wording[key]))
        terms.append(dict(id=key, label=row["label"], type=row["type"],
                          definition=row["definition"], apart=row["keep_apart_from"],
                          parent=row["parent"], wording=row["source_wording"],
                          aliases=[], source_headings=headings, origin="First dictionary"))
    require(not (set(wording) - set(index(terms))), "Unmatched source wording")
    for row in table("pilot-v2/inputs/glossary.tsv"):
        terms.append(dict(id=row["term_id"], label=row["label"], type="study distinction",
                          definition=row["definition"], apart=row["keep_apart_from"],
                          aliases=[], origin="Second dictionary"))
    terms.extend(dict(row, origin="Atlas draft") for row in curated("terms"))
    by_key = index(terms)
    # Keep the immutable pilot dictionary. Record the original values behind
    # every local reinterpretation so the current hierarchy is reversible.
    for key, revision in index(curated("term_revisions")).items():
        term = by_key.get(key)
        fields = revision.keys() - {"id"}
        require(term and term["origin"] == "First dictionary" and fields and
                fields <= {"parent", "definition", "apart"}, f"Invalid term revision {key}")
        term["previous"] = {field: term[field] for field in sorted(fields)}
        term.update(revision)
    for key, words in curated("search_terms").items():
        require(key in by_key, f"Unknown search term {key}")
        t = by_key[key]
        t["aliases"] = list(dict.fromkeys(t["aliases"] + [
            a for a in words if a.casefold() != t["label"].casefold()]))
    for t in terms:
        if t.get("source_headings"):
            common = {v.casefold() for v in [t["label"], *t["aliases"]]}
            t["source_headings"] = [v for v in t["source_headings"] if v.casefold() not in common]
    add_mappings(terms)
    return sorted(terms, key=lambda row: (row["label"].casefold(), row["id"]))


def annotations(name, fields, key):
    """Read a keyed table. A dash explicitly marks an inapplicable or unavailable field."""
    rows = table(str(ROOT / 'data' / (name + '.tsv')))
    cols = [key, *fields]
    for r in rows:
        require(list(r) == cols and all(isinstance(r[c], str) and r[c].strip()
                                       for c in cols), f"Malformed row in {name}: {r.get(key)}")
        for c in fields:
            if r[c] == "-":
                r[c] = ""
    return index(rows, key)


def trial_register(key):
    """Derive an external link from a validated public registration number."""
    if re.fullmatch(r"NCT[0-9]{8}", key):
        return "ClinicalTrials.gov", f"https://clinicaltrials.gov/study/{key}"
    if re.fullmatch(r"ISRCTN[0-9]{8}", key):
        return "ISRCTN", f"https://www.isrctn.com/{key}"
    if re.fullmatch(r"EUDRACT-[0-9]{4}-[0-9]{6}-[0-9]{2}", key):
        number = key.removeprefix("EUDRACT-")
        return "EU Clinical Trials Register", f"https://www.clinicaltrialsregister.eu/ctr-search/search?query={number}"
    if re.fullmatch(r"DRKS[0-9]{8}", key):
        return "German Clinical Trials Register", f"https://drks.de/search/de/trial/{key}/details"
    raise ValueError(f"Invalid trial identifier {key}")


def registry_results(key):
    """Only results pages supply evidence. A registration alone is metadata."""
    trial_register(key)
    if key.startswith("NCT"):
        return f"https://clinicaltrials.gov/study/{key}?tab=results"
    if key.startswith("EUDRACT-"):
        number = key.removeprefix("EUDRACT-")
        return f"https://www.clinicaltrialsregister.eu/ctr-search/trial/{number}/results"
    raise ValueError(f"No results page defined for {key}")


def enrich(observations, studies, fields):
    context = annotations("context", fields, "observation")
    for o in observations:
        if o.get("screen") and o["id"] not in context:
            context[o["id"]] = dict.fromkeys(fields, "") | {
                "experiment": "Cell or tissue assay", "site": "Blood or serum", "readout": "Gene expression"}
    profiles = annotations("source_context", ("population_groups", "population_basis",
                           "study_setting", "age_headings", "registrations"), "source")
    regs = annotations("registrations", ("name", "eligibility", "sites"), "id")
    require(set(context) == set(index(observations)), "Incomplete observation context")
    require(set(profiles) == set(index(studies)), "Incomplete source context")
    for row in observations:
        row["context"] = {k: context[row["id"]][k] for k in fields if context[row["id"]][k]}
    for row in studies:
        profile = profiles[row["id"]]
        for col in ("population_groups", "age_headings"):
            row[col] = profile[col].split("|") if profile[col] else []
        for col in ("population_basis", "study_setting"):
            row[col] = profile[col]
        row["registrations"] = profile["registrations"].split()
    for key, r in regs.items():
        r["register"], r["url"] = trial_register(key)
    return list(regs.values())


def validate_context(data, entries, obs, sources, terms):
    fields = data["context_fields"]
    sides = {
        "HOST": {"site", "experiment", "readout"},
        "CONTEXT": {"site", "readout"},
        "PATHOGEN": {"site", "endpoint", "ascertainment", "etiology", "frame", "comparison"},
    }
    endpoints = {
        "HOST": {"host measurement"},
        "PATHOGEN": {"clinical event"},
        "CONTEXT": {"host measurement", "clinical event", "design or analysis term"},
    }
    require(set(fields) == set.union(*sides.values()), "Unknown context fields")
    for k, rule in fields.items():
        require(rule["name"] and rule["meaning"] and rule["values"] and
                len(rule["values"]) == len(set(rule["values"])), f"Malformed context field {k}")
    for i, row in obs.items():
        ctx = row["context"]
        require(set(ctx) == sides[row["arm"]], f"{i} context inconsistent with arm")
        for k, v in ctx.items():
            require(v in fields[k]["values"], f"{i} invalid context value {k}={v}")
        kinds = {terms[t]["type"] for t in row["terms"]}
        require(kinds & endpoints[row["arm"]], f"{i} missing direct outcome or design definition")
    regs = index(data["registrations"])
    for k, r in regs.items():
        require((r["register"], r["url"]) == trial_register(k),
                f"Invalid trial identifier {k}")
        nonempty(r, ("name",))
    studies = {o["study"] for o in obs.values()}
    for row in obs.values():
        if "includes" in row:
            references(row, "includes", studies)
    referenced = set()
    for k, s in sources.items():
        references(s, "registrations", regs, required=False)
        referenced.update(s["registrations"])
        if k.startswith("FDA-"):
            match = re.fullmatch(r"FDA-([0-9]{6})-(MedR|IntegratedR)", k)
            require(match and s["access"] == "Regulatory review" and s.get("catalog_note")
                    and s["registrations"] and re.fullmatch(r"[0-9]{4}", s.get("year", "")),
                    f"{k} incomplete FDA review record")
            application, kind = match.groups()
            suffix = "s0000_MedR" if kind == "MedR" else "Orig1s000IntegratedR"
            require(s["url"] == "https://www.accessdata.fda.gov/drugsatfda_docs/nda/"
                    f"{s['year']}/{application}{suffix}.pdf", f"{k} inconsistent FDA review link")
        elif k.startswith("DIMDI-"):
            # German clinical study reports can be public even when the EU
            # registration has no results page. Preserve the document ID.
            document = k.removeprefix("DIMDI-").replace(".", "_")
            require(re.fullmatch(r"O-[A-Z0-9_]+(?:-[A-Z0-9]+)+", document)
                    and s["access"] == "Clinical study report" and s.get("catalog_note")
                    and any(ref.startswith("EUDRACT-") for ref in s["registrations"])
                    and s["url"] == f"https://portal.dimdi.de/data/ctr/{document}.pdf",
                    f"{k} inconsistent German clinical study report")
        elif re.fullmatch(r"DNB-[0-9]{9}[0-9X]", k):
            require(s["access"] == "Doctoral dissertation" and s.get("catalog_note") and
                    s["url"] == f"https://d-nb.info/{k[4:]}/34",
                    f"{k} inconsistent German National Library record")
        elif k.startswith("PII-"):
            # A published meeting abstract can have a publisher item identifier
            # and a DOI without a separate PubMed record. Keep its access explicit.
            require(re.fullmatch(r"PII-S[0-9]{15}[0-9X]", k) and s["access"] == "Abstract"
                    and s.get("catalog_note") and s.get("reading") and s.get("year")
                    and s.get("doi", "").lower().startswith("10.1016/s")
                    and re.sub(r"[()-]", "", s["doi"].split("/", 1)[1]).upper() == k[4:]
                    and s["url"] == "https://linkinghub.elsevier.com/retrieve/pii/" + k[4:],
                    f"{k} inconsistent meeting abstract record")
        else:
            require(k.isdigit() or k in s["registrations"], f"{k} missing registry link to itself")
        references(s, "population_groups", POPULATIONS, required=False)
        valid = ("Study description", "Registry baseline") if s["population_groups"] else ("",)
        require(s["population_basis"] in valid, f"{k} inconsistent age provenance")
        if s.get("includes"):
            references(s, "includes", studies)
    require(referenced == set(regs), "Unreferenced registry")
    for r in index(data["review"]).values():
        nonempty(r, ("title", "reason", "resolve"))
        require(r["status"] == "Withheld" and r["source"] not in sources and r["entry"] in entries,
                f"{r['id']} invalid withheld source")
        require(r["url"] == f"https://pubmed.ncbi.nlm.nih.gov/{r['source']}/", "Mismatched review link")
        for k in ("url", "notice_url"):
            if r.get(k):
                safe_url(r[k])


FOLLOWUP = ("Earlier measurement", "Updated measurement", "Among later cases")
LIMITS = ("Illness before testing", "During illness", "Uncertain order", "Group results only")


def timing_summary(rows):
    counts = Counter(row["timing"] for row in rows)
    return (f"Of {len(rows)} comparisons, {counts['Earlier measurement']} use an earlier measurement, "
            f"{counts['Among later cases']} focus on people who later became cases and "
            f"{counts['Updated measurement']} update measurements during follow-up. "
            "An updated measurement can fall on the day of the event. "
            f"Another {counts['Group results only']} report group results only. "
            "The rest involve illness before or during testing, or unclear timing.")


def followup_index(data):
    questions, evidence = defaultdict(list), defaultdict(list)
    for row in data["followup"]:
        for key in row["questions"]:
            questions[key].append(row["id"])
        for key in (row["measurement"], row["clinical"]):
            evidence[key].append(row["id"])
    return questions, evidence


def validate_followup(data, entries, obs):
    rows = index(data["followup"])
    categories = data["edition"]["timing"]
    require(tuple(categories) == FOLLOWUP + LIMITS, "Unrecognized sequence of timing labels")
    supported, pairs = set(), set()
    for k, row in rows.items():
        nonempty(row, ("name", "sequence", "finding", "limit", "timing", "measurement", "clinical"))
        references(row, "questions", entries)
        a, b = row["measurement"], row["clinical"]
        require(a in obs and b in obs and obs[a]["arm"] in ("HOST", "CONTEXT")
                and obs[b]["arm"] == "PATHOGEN", f"{k} invalid follow-up observations")
        require(obs[a]["study"] == obs[b]["study"], f"{k} follow-up spans different studies")
        require((a, b) not in pairs, f"{k} repeats a follow-up comparison")
        pairs.add((a, b))
        require(row["timing"] in categories, f"{k} unknown timing")
        expected = {""} if row["timing"] == "Group results only" else {a, b}
        require(row.get("association") in expected, f"{k} missing or inconsistent association")
        expected_pages = {q for q, entry in entries.items() if {a, b} <= set(entry["observations"])}
        require(set(row["questions"]) <= expected_pages, f"{k} pair not in question")
        require(set(row["questions"]) == expected_pages, f"{k} missing timing links")
        for q in row["questions"]:
            if row["timing"] in FOLLOWUP and obs[a]["arm"] == "HOST":
                supported.add(q)
    for k, q in entries.items():
        if q["link"] == "Individual follow-up":
            require(k in supported, f"{k} needs an earlier host measurement and individual follow-up")


TOPIC_ROLES = (
    "Reported finding", "Part of a broader result", "Course during or after illness",
    "Defines comparison groups", "Case or testing criterion", "Starting clinical context",
)


def topic_index(data):
    by_record, by_term = defaultdict(dict), {}
    for topic in data["topics"]:
        for role, rows in topic["uses"].items():
            for k in rows:
                by_record[k][topic["id"]] = role
        for term in topic["terms"]:
            by_term[term] = topic["id"]
    return by_record, by_term


def validate_topics(data, obs, terms):
    clinical = {k: r for k, r in obs.items() if r["arm"] == "PATHOGEN"}
    topics = index(data["topics"])
    expected = {t for r in clinical.values() for t in r["terms"]
                if terms[t]["type"] in {"organism or syndrome", "clinical event"}}
    placed = set()
    for key, topic in topics.items():
        nonempty(topic, ("name", "group", "reading"))
        references(topic, "terms", expected)
        references(topic, "related", topics)
        require(key not in topic["related"], f"{key} cannot be related to itself")
        tags = set(topic["terms"])
        require(not placed & tags, f"{key} duplicates a clinical term")
        placed.update(tags)
        matching = {k for k, r in clinical.items() if tags.intersection(r["terms"])}
        tagged = set()
        for role, rows in topic["uses"].items():
            require(role in TOPIC_ROLES, f"{key} invalid clinical role {role}")
            references(dict(id=key, rows=rows), "rows", matching)
            require(not tagged.intersection(rows), f"{key} multiple roles for one result")
            tagged.update(rows)
        require(matching == tagged, f"{key} missing clinical roles {sorted(matching - tagged)}")
    require(placed == expected, f"Missing clinical term placements {sorted(expected - placed)}")
    require(set(topic_index(data)[0]) == set(clinical), "Some clinical observations have no topic")


def setting_index(data):
    """One location per clinical record, with any number of dictionary paths."""
    by_record, by_term = {}, defaultdict(list)
    for p in data["settings"]:
        for k in p["observations"]:
            by_record[k] = p["id"]
        for k in p["terms"]:
            by_term[k].append(p["id"])
    return by_record, by_term


def setting_groups(data):
    groups = defaultdict(list)
    for p in data["settings"]:
        groups[p["group"]].append(p)
    return groups


def validate_settings(data, obs, terms):
    expected = {k for k, o in obs.items() if o["arm"] == "PATHOGEN"}
    placed = set()
    for key, p in index(data["settings"]).items():
        nonempty(p, ("name", "group", "who", "comparison", "limit"))
        references(p, "observations", expected)
        references(p, "terms", terms)
        rows = p["observations"]
        require(not placed.intersection(rows), f"{key} duplicates a clinical placement")
        placed.update(rows)
        direct = {t for k in rows for t in obs[k]["terms"]}
        require(set(p["terms"]) <= direct, f"{key} links an unsupported clinical term")
    require(placed == expected, f"Missing clinical placements {sorted(expected - placed)}")


DISORDER_SCOPE = {
    "Named condition": "The study names the condition. Diagnostic criteria can still vary.",
    "Clinical group": "The study label can include several forms or molecular diagnoses.",
    "Overlapping population": "The study population and the classification entry match only in part.",
}


def disorder_terms(data):
    return {r["term"]: group for group in data["disorders"] for r in group["topics"]}


def validate_disorders(data, obs, terms):
    """Check classification links without inferring diagnoses from related events."""
    groups = index(data["disorders"])
    require(list(groups) == [f"iuis-{i:02}" for i in range(1, 12)], "Expected 11 IUIS 2026 tables")
    ref = index(data["edition"]["references"]).get("iuis-2026", {})
    require(ref.get("url") == "https://doi.org/10.70962/jhi.20260225", "Missing 2026 IUIS reference")
    placed = set()
    for i, (k, g) in enumerate(groups.items(), 1):
        nonempty(g, ("name", "reading"))
        require(g["table"] == i and g["topics"], f"{k} missing or misplaced table")
        for item in g["topics"]:
            t = item["term"]
            nonempty(dict(item, id=t), ("note", "relation", "host", "clinical"))
            require(t not in placed and terms.get(t, {}).get("type") == "immune state",
                    f"{k} invalid or duplicate condition {t}")
            require(item["relation"] in DISORDER_SCOPE, f"{t} invalid classification scope")
            for key, arm in (("host", "HOST"), ("clinical", "PATHOGEN")):
                row = obs.get(item[key], {})
                require(row.get("arm") == arm and t in row["terms"],
                        f"{k} needs direct {arm} evidence for {t}")
            placed.add(t)


def agent_name(term):
    """Compare the ingredient, while retaining route-specific entries in the atlas."""
    label = term["label"].split(" (", 1)[0].casefold()
    return re.sub(r"^(oral |topical )", "", label)


def agent_matches(data):
    return {r["reference_row"] for r in data["interventions"] if "reference_row" in r}


def validate_interventions(data, obs, terms):
    """An intervention can be a shared exposure or a probe, even in a randomized trial."""
    items = index(data["interventions"])
    indexed = defaultdict(set)
    for o in obs.values():
        for k in o["terms"]:
            if terms[k]["type"] == "perturbation":
                indexed[k].add(o["arm"])
    require(set(indexed) == set(items), "Missing or unindexed intervention")
    ref = data["edition"]["agents"]
    require(ref["count"] == 234 and re.fullmatch("[a-f0-9]{64}", ref["sha256"])
            and ref["url"].startswith("https://www.idsociety.org/"), "Invalid IDSA source")
    names, rows = {}, {}
    for k, item in items.items():
        nonempty(item, ("group", "note"))
        require("host" in item or "clinical" in item, f"No study result for {k}")
        for key, arm in (("host", "HOST"), ("clinical", "PATHOGEN")):
            role = key + "_role"
            require((key in item) == (role in item) == (arm in indexed[k]),
                    f"{k} inconsistent {arm} intervention coverage")
            if key in item:
                o = obs.get(item[key], {})
                require(o.get("arm") == arm and k in o["terms"], f"{k} invalid {arm} selection")
                require(item[role] in ref["roles"], f"{k} invalid role for {arm}")
        if "reference_row" in item:
            row, name = item["reference_row"], agent_name(terms[k])
            require(type(row) is int and 4 <= row <= 357, f"{k} invalid IDSA location")
            require(names.setdefault(row, name) == name and rows.setdefault(name, row) == row,
                    f"{k} inconsistent agent names")


def earlier_pilot():
    """Keep the six historical questions in their own identifier namespace."""
    claims = index(table("pilot-v3/protocol/claims.tsv"))
    results = index(table("pilot-v3/inputs/final/results.tsv"), "slot")
    links = index(table("pilot-v3/inputs/final/links.tsv"), "slot")
    reviewed = index(curated("pilot_review"))
    expected = {f"F{n:02}{suffix}" for n in range(1, 7) for suffix in "abc"}
    require(claims.keys() == {k[:-1] for k in expected} and
            results.keys() == links.keys() == reviewed.keys() == expected,
            "Pilot must cover six questions with three comparisons each")
    labels = {"unpaired": "Unpaired", "group": "Group comparison", "linked": "Individual data"}
    rows = []
    for k in sorted(expected):
        claim, result, evidence = claims[k[:-1]], results[k], links[k]
        require(result["pmid"] == reviewed[k]["pmid"], f"{k} pilot source changed")
        rows.append(dict(**reviewed[k], topic=claim["function"], target=claim["target"],
                         fits=result["fits"], access=result["access"], design=evidence["design"],
                         linkage=labels[evidence["design"]], order=evidence["order"],
                         risk=evidence["risk"], analysis=evidence["analysis"],
                         measurement=evidence["measurement"], event=evidence["event"],
                         reason=evidence["reason"]))
    return rows


def validate_pilot(rows, obs, sources):
    require(rows == earlier_pilot(), "Earlier pilot decisions or mappings changed")
    require(len({r["observation"] for r in rows}) == len(rows), "Duplicate pilot destination")
    for item in rows:
        nonempty(item, ("pmid", "note", "observation", "reason", "target"))
        oid = item["observation"]
        require(oid in obs, f"{item['id']} missing pilot destination")
        source = sources[obs[oid]["source"]]
        # Exactly one slot moves from its preprint to the published analysis.
        if item["id"] == "F04a":
            require(item["pmid"] == "34671782" and source["id"] == "34904856" and
                    source.get("notice_url") == "https://pubmed.ncbi.nlm.nih.gov/34671782/",
                    "Preprint must point to its journal update and back")
        else:
            require(source["id"] == item["pmid"], f"{item['id']} wrong pilot source")


CLINICAL_LIMITS = {
    "trial": "The clinical arm here consists of trial adverse events. Check who reported them and when monitoring began.",
    "safety": "The clinical arm here consists of safety reports. Detection and reporting can vary across sources.",
    "course": "Clinical follow-up here starts with diagnosed cases. It cannot estimate who developed the initial illness.",
}


def clinical_limit(rows):
    clinical = [o["context"] for o in rows if o["arm"] == "PATHOGEN"]
    if not clinical:
        return ""
    methods = {c["ascertainment"] for c in clinical}
    if methods == {"Trial adverse event"}:
        return "trial"
    if methods <= {"Trial adverse event", "Spontaneous or safety reports"}:
        return "safety"
    if all(c["frame"] == "Course in diagnosed cases" for c in clinical):
        return "course"
    return ""


def reading_notes(items, obs, studies, by_arm):
    """Summarize the support attached to this reading, including reused observations."""
    rows = [obs[i] for i in items["observations"]]
    notes = []
    if by_arm:
        limited = [arm for arm in ("HOST", "PATHOGEN")
                   if {o["access"] for o in rows if o["arm"] == arm} == {"Abstract"}]
        items["abstract_arms"] = limited
        if limited:
            subject = "Both arms rely" if len(limited) == 2 else limited[0] + " relies"
            notes.append(subject + " on abstracts alone for this question.")
    elif rows and all(o["access"] == "Abstract" for o in rows):
        notes.append("This comparison draws on abstracts alone.")
    items["clinical_limit"] = clinical_limit(rows)
    if items["clinical_limit"]:
        notes.append(CLINICAL_LIMITS[items["clinical_limit"]])
    pending = sorted({o["source"] for o in rows if studies[o["source"]].get("pending_correction")})
    if pending:
        notes.append("The scope of a published correction remains unverified for "
                     + ", ".join("PMID " + k for k in pending) + ".")
    items["source_limit"] = " ".join(notes)


def study_group(o, sources):
    # Some reports contain both pooled estimates and single-trial measurements.
    return {o["study"], *o.get("includes", sources[o["source"]].get("includes", []))}


def pair_index(followup):
    return {(r["measurement"], r["clinical"]): r for r in followup}


def pair_details(q, pair, obs, sources, timelines):
    """Resolve this pair independently of the relationship across the full question."""
    k = q["id"]
    require(pair.get("id") == k, f"{k} mismatched comparison")
    nonempty(pair, ("host", "clinical", "reading", "change"))
    h, c = pair["host"], pair["clinical"]
    for oid, arm in ((h, "HOST"), (c, "PATHOGEN")):
        require(oid in q["observations"] and oid in obs and obs[oid]["arm"] == arm,
                f"{k} comparison needs its own {arm} observation")
    rows = obs[h], obs[c]
    a, b = [sources[o["source"]] for o in rows]
    trace = timelines.get((h, c))
    if trace:
        require(k in trace["questions"], f"{k} missing selected pair timeline")
        relation = trace["timing"]
    elif obs[h]["study"] == obs[c]["study"]:
        relation = "Same study"
    elif study_group(obs[h], sources) & study_group(obs[c], sources):
        relation = "Overlapping studies"
    elif a["id"] == b["id"]:
        relation = "Same report"
    elif set(a["registrations"]) & set(b["registrations"]):
        relation = "Shared registration"
    else:
        relation = "Different study labels"
    if q["link"] == "Individual follow-up":
        require(relation in FOLLOWUP, f"{k} select a pair with individual follow-up")
    return dict(relation=relation, trace=trace["id"] if trace else "",
                abstract_arms=[o["arm"] for o in rows if o["access"] == "Abstract"],
                corrections=sorted({s["id"] for s in (a, b) if s.get("pending_correction")}))


def attach_comparisons(entries, obs, sources, followup):
    pairs = index(curated("comparisons"))
    require(list(pairs) == [q["id"] for q in entries], "One selected comparison per question in atlas order")
    timelines = pair_index(followup)
    for q in entries:
        pair = pairs[q["id"]]
        require(set(pair) == {"id", "host", "clinical", "reading", "change"},
                f"{q['id']} store only the selected records and editorial reading")
        q["focus"] = dict(pair, **pair_details(q, pair, obs, sources, timelines))


def validate_comparisons(entries, obs, sources, followup):
    timelines = pair_index(followup)
    for k, q in entries.items():
        pair = q.get("focus")
        require(isinstance(pair, dict), f"{k} missing selected comparison")
        for name, value in pair_details(q, pair, obs, sources, timelines).items():
            require(pair.get(name) == value, f"{k} stale comparison {name}")


def validate_synthesis(data, entries, obs, families):
    readings, traces = index(data["synthesis"]), index(data["followup"])
    require(list(readings) == list(families), "One worked comparison per family in chapter order")
    for k, row in readings.items():
        nonempty(row, ("title", "entry", "question", "answer", "host", "clinical", "comparison",
                       "judgment", "bias", "without", "change"))
        require(row["entry"] in entries and entries[row["entry"]]["family"] == k,
                f"{k} worked comparison belongs to another family")
        require(row["judgment"] in ("Different questions", "Dependent", "Insufficient evidence",
                                    "Shared bias", "Inconclusive", "Unresolved", "Replication only"),
                f"{k} invalid comparison limit")
        references(row, "observations", entries[row["entry"]]["observations"])
        references(row, "followup", traces)
        require({"HOST", "PATHOGEN"} <= {obs[i]["arm"] for i in row["observations"]},
                f"{k} worked comparison needs both arms")
        for trace in row["followup"]:
            pair = traces[trace]
            require(row["entry"] in pair["questions"] and
                    {pair["measurement"], pair["clinical"]} <= set(row["observations"]),
                    f"{k} mismatched follow-up {trace}")
        if row["judgment"] == "Dependent":
            labels = Counter(obs[i]["study"] for i in row["observations"])
            require(max(labels.values()) >= 2, f"{k} missing shared study")


REVIEW_LABELS = dict(article="Article or author manuscript",
                     additional="Additional material", abstract="Abstract only")
ARTICLE_ACCESS = {"Article and tables", "Article results and figures", "Article results",
                  "Author manuscript"}


def check_evidence_links(sources, obs):
    """Scope checks where part of a report is still known only from its abstract."""
    by_source = defaultdict(set)
    for key, row in obs.items():
        by_source[row["source"]].add(key)
    for source, rows in by_source.items():
        checks = sources[source].get("checks", [])
        reviewed = {k for k in rows if obs[k]["access"] != "Abstract"}
        if reviewed == rows and not any("results" in c for c in checks):
            continue
        supported = set()
        for check in checks:
            require("results" in check, f"{source} needs a result list for each check")
            references(dict(check, id=source), "results", rows, required=False)
            supported.update(check["results"])
        require(supported == reviewed, f"{source} checks do not match result access for "
                f"{', '.join(sorted(supported ^ reviewed))}")


def evidence_review(data):
    """Revisit the same estimates and highlighted pairs, even as new evidence is added."""
    baseline = curated("evidence_baseline")
    notes = curated("evidence_notes")
    entries = index(data["entries"])
    obs = index(data["observations"])
    sources = index(data["studies"])
    withheld = {r["source"]: r for r in data["review"]}
    records = {}
    for source, ids in baseline["abstracts"].items():
        for key in ids:
            require(key not in records and key in obs and obs[key]["source"] == source,
                    f"{key} missing or reassigned baseline result")
            row = obs[key]
            if row["access"] == "Abstract":
                records[key] = "abstract"
                continue
            src = sources[source]
            require(src.get("reading") or src.get("checks"), f"{key} missing corroborating reference")
            require(row.get("corroboration") or not re.fullmatch(
                r"abstract([, ]+results)?[.]?", row["locator"].strip(), re.I),
                f"{key} needs a location beyond the abstract")
            if row.get("prior") == key:
                nonempty(row, ("corroboration",))
            if row["access"] in ARTICLE_ACCESS:
                require(src["access"] in ARTICLE_ACCESS and src.get("reading"),
                        f"{key} needs an article-level source and reading link")
                records[key] = "article"
            else:
                records[key] = "additional"

    check_evidence_links(sources, obs)
    require(notes.keys() == baseline["highlights"].keys(), "Incomplete highlighted pair review")
    pairs = []
    for key, ids in baseline["highlights"].items():
        pair = entries[key]["focus"]
        require(ids == [pair["host"], pair["clinical"]], f"{key} replaced baseline comparison")
        initial = [k for k in ids if k in records]
        require(initial and notes[key].strip(), f"{key} missing original limitation or review")
        pairs.append(dict(id=key, original=initial, remaining=[k for k in initial
                          if records[k] == "abstract"], note=notes[key]))
    families = []
    for family in data["families"]:
        ids = {k for q in entries.values() if q["family"] == family["id"]
               for k in q["observations"] if k in records}
        counts = Counter(records[k] for k in ids)
        families.append(dict(id=family["id"], total=len(ids),
                             **{key: counts[key] for key in REVIEW_LABELS}))

    notices = []
    for source, ids in baseline["corrections"].items():
        require(source in sources and all(k in obs and obs[k]["source"] == source for k in ids),
                f"{source} changed observations under correction review")
        nonempty(sources[source], ("notice_url", "notice"))
        status = "Scope unresolved" if sources[source].get("pending_correction") else "Scope checked"
        notices.append(dict(source=source, status=status, records=ids))
    for key, source in baseline["withheld"].items():
        require((source in sources) != (source in withheld), f"{key} missing correction disposition")
        if source in sources:
            nonempty(sources[source], ("notice_url", "notice"))
            require(not sources[source].get("pending_correction"), f"{key} unresolved reinstatement")
        elif key != withheld[source]["id"]:
            raise ValueError(f"{key} changed withheld record")
        notices.append(dict(source=source, status="Restored" if source in sources else "Withheld",
                            records=[k for k, row in obs.items() if row["source"] == source]))

    # New warnings belong in the current review, outside the frozen cohort of notices.
    original_sources = {row["source"] for row in notices}
    later_notices = []
    for source, study in sorted(sources.items()):
        if study.get("pending_correction") and source not in original_sources:
            nonempty(study, ("notice_url", "notice"))
            later_notices.append(dict(source=source, status="Later warning",
                                      records=[k for k, o in obs.items() if o["source"] == source]))

    counts = Counter(records.values())
    return dict(edition=baseline["edition"], commit=baseline["commit"], records=records,
                labels=REVIEW_LABELS.copy(), pairs=pairs, families=families, notices=notices,
                later_notices=later_notices, counts={key: counts[key] for key in REVIEW_LABELS})


def collection():
    inventory = index(table("pilot-v2/results/inventory.csv"), "obs_id")
    evidence = index(table("pilot-v2/results/evidence.csv"), "obs_id")
    crosswalk = index(curated("crosswalk"))
    require(crosswalk.keys() == evidence.keys(), "Crosswalk must cover every prior comparison")
    observations = []
    for key, mapping in crosswalk.items():
        prior, checked = inventory[key], evidence[key]
        # The later evidence extraction takes precedence over the initial inventory.
        # In particular, the original P01-H2 source pointed to an unrelated paper.
        require(prior["study"] == checked["study"], f"{key} has conflicting study names")
        obs = {field: checked[field] for field in DETAILS}
        obs.update(mapping, arm=prior["arm"], prior=key)
        # Inventory tags can cover several outcomes in one paper. Use only the
        # curated terms for this result. Retain the older tags in history below.
        observations.append(obs)
    observations.extend(curated("observations"))
    net = immune_network.collection()
    screen = cytokines.collection()
    cytokines.assign(screen, net, observations)
    # Each earlier record is linked to current evidence or retained for reference.
    review = index(curated("inventory_review"))
    require(review.keys() <= inventory.keys(), "Unknown historical reference")
    current = defaultdict(list)
    for obs in observations:
        if obs.get("prior"):
            current[obs["prior"]].append(obs["id"])
    history = []
    for key, row in inventory.items():
        checked = evidence.get(key)
        link = (checked["source"] if checked else row["amendment_url"] or row["source"])
        location = (checked["locator"] if checked else row["locator"])
        # Prefer the corrected source in the earlier review over a superseded citation.
        cited = set(re.findall(r"\b(?:NCT\d{8}|PMC\d+)\b", link))
        cited.update(re.findall(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", link))
        original = set(re.findall(r"\b(?:NCT\d{8}|PMC\d+)\b", row["identifiers"]))
        original.update(re.findall(r"\bPMID\s+(\d+)\b", row["identifiers"]))
        replaced = row["amendment"] and cited and not cited & original
        identifiers = sorted(cited if replaced else cited | original)
        history.append(dict(id=key, study=row["study"], arm=row["arm"], use=row["use"],
                            identifiers=identifiers, current=current[key], reference=review.get(key),
                            measure=row["measure"], unit=row["unit"], scope=row["scope"],
                            terms=row["term_ids"].split(), url=link, locator=location,
                            amendment=row["amendment"], limit=row["amendment_limit"]))
    studies = curated("studies")
    sources = index(studies)
    baseline = {k for ids in curated("evidence_baseline")["abstracts"].values() for k in ids}
    for o in observations:
        access = sources[o["source"]]["access"]
        # A reviewed source can still contain an estimate found only in its abstract.
        if o["id"] in baseline and access != "Abstract":
            require("access" in o, f"{o['id']} requires an explicit observation access label")
        o.setdefault("access", access)
    fields = curated("context_fields")
    regs = enrich(observations, studies, fields)
    chapters = curated("chapters")
    entries = curated("entries")
    lookup = index(observations)
    followup = curated("followup")
    attach_comparisons(entries, lookup, sources, followup)
    for q in entries:
        reading_notes(q, lookup, sources, by_arm=True)
    for chapter in chapters:
        for section in chapter["sections"]:
            reading_notes(section, lookup, sources, by_arm=False)
    data = dict(vocabularies=vocabulary_credit(), synthesis=curated("synthesis"),
                chapters=chapters, clinical=curated("clinical"), context_fields=fields,
                registrations=regs, review=curated("review"), followup=followup,
                topics=curated("events"), settings=curated("settings"), disorders=curated("disorders"),
                interventions=curated("interventions"),
                edition=dict(curated("edition"), earlier=list(FOLLOWUP), timing_summary=timing_summary(followup)),
                families=families(), entries=entries,
                observations=observations, studies=studies,
                terms=dictionary(), history=history, pilot=earlier_pilot(), plots=curated("plots"))
    data["network"] = net
    data["cytokines"] = screen
    data["cell_index"] = cells.collection(data)
    data["cell_evidence"] = cells.evidence(data, curated("cell_baseline"))
    data["experiment_coverage"] = experiments.coverage(data, lookup)
    data["function_coverage"] = experiments.function_coverage(data["network"])
    data["experimental_review"] = experiments.review(data["network"], curated("experimental_baseline"),
                                                       lookup, curated("experimental_questions"))
    data["verification"] = evidence_review(data)
    return data


def nonempty(row, fields):
    for name in fields:
        value = row.get(name)
        require(isinstance(value, str) and value.strip(), f"{row['id']} missing {name}")


def references(row, field, allowed, required=True):
    ids = row[field]
    require(isinstance(ids, list) and (ids or not required), f"{row['id']} missing {field}")
    require(len(ids) == len(set(ids)), f"{row['id']} duplicates a {field} reference")
    for key in ids:
        require(key in allowed, f"{row['id']} unknown {field} reference {key}")


def safe_url(url):
    parts = urlparse(url)
    require(parts.scheme == "https" and parts.hostname and not re.search(r'[\s<>"\x00]', url),
            f"Expected an HTTPS citation, got {url!r}")


def validate(data):
    fam, entries, obs, sources, terms, history = (
        index(data[k]) for k in ("families", "entries", "observations", "studies", "terms", "history"))
    safe_url(data["edition"]["guidance"])
    # The coverage tables use one exact value for abstract-only access.
    for record in (*sources.values(), *obs.values()):
        access = record.get("access", "")
        if re.fullmatch(r"abstract(?:[- ]only)?", access.strip(), re.I):
            require(access == "Abstract", f"{record['id']} use Abstract for abstract-only access")
    for guide in index(data["edition"]["references"]).values():
        nonempty(guide, ("title", "date", "role"))
        safe_url(guide["url"])
    for t in terms.values():
        nonempty(t, ("label", "type", "definition"))
        validate_mappings(t)
        if t.get("parent"):
            require(t["parent"] in terms or t["parent"] in fam, f"{t['id']} unknown parent")
        seen = set()
        p = t
        while p:
            require(p["id"] not in seen, f"{t['id']} circular definition hierarchy")
            seen.add(p["id"])
            p = terms.get(p.get("parent"))
    linked_obs = defaultdict(list)
    for o in obs.values():
        if o.get("prior"):
            linked_obs[o["prior"]].append(o["id"])
    for h in history.values():
        references(h, "terms", terms)
        safe_url(h["url"])
        k = h["id"]
        require(h["current"] == linked_obs[k], f"{k} inconsistent inventory links")
        ref = h["reference"]
        require(bool(h["current"]) != bool(ref), f"{k} must have one inventory disposition")
        if ref:
            nonempty(ref, ("id", "role", "reason", "entry"))
            require(ref["entry"] in entries and k == ref["id"], f"{k} invalid reference question")
            require(ref["role"] in ("Guidance", "Product label", "Case definition"),
                    f"{k} unexpected inventory role")
    for k, s in sources.items():
        nonempty(s, ("title", "access", "author", "journal", "url"))
        if k.isdigit():
            require(s["url"] == f"https://pubmed.ncbi.nlm.nih.gov/{k}/", f"Wrong PMID for {k}")
            nonempty(s, ("year",))
        elif k.startswith(("DIMDI-", "FDA-", "PII-")):
            nonempty(s, ("year",))
        elif k.startswith("DNB-"):
            require(re.fullmatch(r"DNB-[0-9]{9}[0-9X]", k) and s.get("year"),
                    f"Invalid dissertation identifier or missing date for {k}")
        else:
            require(s["url"] == registry_results(k) and s["access"] == "Registry results",
                    f"Wrong registry for {k}")
        for field in ("url", "reading", "notice_url"):
            if s.get(field):
                safe_url(s[field])
        if "pending_correction" in s:
            require(s["pending_correction"] is True and s.get("notice"),
                    f"{k} needs a note explaining an unresolved correction")
        seen = set()
        for check in s.get("checks", []):
            nonempty(dict(check, id=k), ("label", "url"))
            safe_url(check["url"])
            require(check["url"] not in seen and check["url"] != s["url"],
                    f"{k} repeats a verification link")
            seen.add(check["url"])
    for k, o in obs.items():
        nonempty(o, DETAILS + ("design", "setting", "population", "compartment", "role", "source", "access"))
        require(o["arm"] in ARMS, f"{k} unknown arm")
        require(o["source"] in sources, f"{k} unknown source")
        references(o, "terms", terms)
        if "prior" in o:
            require(o["prior"] in history, f"{k} unknown inventory record")
            s = sources[o["source"]]
            require({s["id"], s["pmc"]} & set(history[o["prior"]]["identifiers"]),
                    f"{k} earlier record points to an unrelated source")
            if k == o["prior"]:
                require(history[k]["url"] in (s.get("reading"), s["url"]),
                        f"{k} previous extraction points to a different paper")
    for key, plot in data["plots"].items():
        require(key in obs and plot.get("label"), f"Invalid plot {key}")
        groups = plot["groups"]
        require(2 <= len(groups) == len(plot["values"]) and len(set(groups)) == len(groups)
                and all(g.strip() for g in groups), f"{key} needs one value per distinct group")
        estimates = re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", obs[key]["estimate"])
        for value in plot["values"]:
            require(value in estimates, f"{key} plotted value or order disagrees with estimate")
            estimates = estimates[estimates.index(value) + 1:]
        top = max(float(v.replace(",", "")) for v in plot["values"])
        require(top > 0, f"{key} empty plot")
        require("%" not in plot["label"] or top <= 100, f"{key} outside percentage scale")
    require({o["source"] for o in obs.values()} == set(sources), "Unreferenced study")
    require({e["family"] for e in entries.values()} == set(fam), "Family coverage mismatch")
    used = set()
    for k, e in entries.items():
        nonempty(e, ("name", "question", "host", "clinical", "reading", "boundary"))
        references(e, "observations", obs)
        references(e, "terms", terms)
        references(e, "related", entries, required=False)
        require(any(terms[i]["type"] == "function" and terms[i].get("parent") == e["family"]
                    for i in e["terms"]), f"{k} lacks a function from its family")
        if "scope_note" in e:
            nonempty(e, ("scope_note",))
        require(k not in e["related"], f"{k} related to itself")
        used.update(e["observations"])
        studies = {arm: {obs[i]["study"] for i in e["observations"] if obs[i]["arm"] == arm}
                   for arm in ARMS}
        kind = e["link"]
        require(kind in data["edition"]["links"], f"{k} unknown relationship")
        require(bool(studies["HOST"]) == (kind != "Clinical only") and
                bool(studies["PATHOGEN"]) == (kind != "HOST only"), f"{k} wrong arms")
        overlap = studies["HOST"] & studies["PATHOGEN"]
        if kind in ("Shared trial", "Shared cohort", "Individual follow-up"):
            require(overlap, f"{k} lacks a shared study")
        if kind == "Overlapping trials":
            # Pooled safety reports can extend an efficacy trial, or combine
            # several. A common source topic alone cannot establish overlap.
            _, reused = shared_labels(e, obs, sources)
            require(reused, f"{k} lacks a documented trial overlap")
        if kind == "Separate studies":
            require(not overlap, f"{k} has overlapping studies")
    validate_context(data, entries, obs, sources, terms)
    validate_pilot(data["pilot"], obs, sources)
    validate_followup(data, entries, obs)
    validate_comparisons(entries, obs, sources, data["followup"])
    for k, item in entries.items():
        if "paired_with" in item:
            partner = item["paired_with"]
            require(partner in item["related"] and entries[partner].get("paired_with") == k and
                    all(item["focus"][field] == entries[partner]["focus"][field]
                        for field in ("host", "clinical")), f"{k} incorrect shared comparison")
    validate_synthesis(data, entries, obs, fam)
    validate_settings(data, obs, terms)
    validate_topics(data, obs, terms)
    validate_disorders(data, obs, terms)
    validate_interventions(data, obs, terms)
    for route in index(data["clinical"]).values():
        nonempty(route, ("name", "entry", "start", "reading"))
        require(route["entry"] in entries, f"{route['id']} unknown clinical question")
        references(route, "observations", entries[route["entry"]]["observations"])
        arms = [obs[key]["arm"] for key in route["observations"]]
        require(arms[0] == "PATHOGEN" and "HOST" in arms, f"{route['id']} clinical route lacks both arms")
    chapters = index(data["chapters"])
    require(set(chapters) == set(fam), "Each family needs its own chapter")
    for k, chapter in chapters.items():
        nonempty(chapter, ("title", "lead", "start", "across", "open"))
        require(chapter["start"] in entries and entries[chapter["start"]]["family"] == k,
                f"{k} missing starting question")
        require(chapter["across"] in entries and entries[chapter["across"]]["family"] != k,
                f"{k} missing connection to another family")
        pool = {i for q in entries.values() if q["family"] == k for i in q["observations"]}
        covered = set()
        panel = tissue_section(chapter)
        info = dict(panel["anatomy"], id=k)
        nonempty(info, ("place", "question", "limit"))
        require(info["question"] in entries and entries[info["question"]]["family"] == k,
                f"{k} tissue reading must link to a question in this family")
        references(info, "terms", terms)
        require(any(terms[i]["type"] == "tissue or compartment" for i in info["terms"]),
                f"{k} missing tissue reference")
        for section in chapter["sections"]:
            item = dict(section, id=k)
            nonempty(item, ("heading", "text"))
            references(item, "observations", pool)
            covered.update(obs[i]["arm"] for i in item["observations"])
        require({"HOST", "PATHOGEN"} <= covered, f"{k} chapter must cite both arms")
        observed_terms = {t for i in panel["observations"] for t in obs[i]["terms"]}
        require(set(info["terms"]) <= observed_terms, f"{k} tissue terms need a cited observation")
    require(data["verification"] == evidence_review(data), "Stale evidence review")
    immune_network.validate(data)
    cytokines.validate(data)
    require(data["cell_index"] == cells.collection(data), "Stale cell and function index")
    require(data["cell_evidence"] == cells.evidence(data, curated("cell_baseline")), "Stale cell link evidence")
    require(data["experiment_coverage"] == experiments.coverage(data, obs), "Stale experimental coverage")
    require(data["function_coverage"] == experiments.function_coverage(data["network"]), "Stale function coverage")
    baseline = curated("experimental_baseline")
    require(data["experimental_review"] == experiments.review(data["network"], baseline, obs,
                                                               curated("experimental_questions")),
            "Stale experimental review")
    historical = baseline["functions"]
    require({t["id"] for t in terms.values() if "measurement" in t} == historical.keys(),
            "Account for each previously unmapped function")
    comparisons = index(data["network"]["experiments"])
    for k, previous in historical.items():
        note = terms[k]["measurement"]
        require(k in data["function_coverage"] and note.get("question") == previous["question"] and
                k in entries.get(note["question"], {}).get("terms", []) and note.get("reason", "").strip(),
                f"Keep the original question and state the measurement limit for {k}")
        example = comparisons.get(note.get("experiment"))
        require(example and any(k in (b["source"], b["target"]) and b["fit"] != "Related readout"
                                for b in example["links"]), f"No input or response on a link for {k}")
    for k, row in data["function_coverage"].items():
        gap = terms[k].get("gap")
        if sum(row.values()) == row["unmapped"]:
            require(gap and gap.get("reason", "").strip() and
                    k in entries.get(gap.get("question"), {}).get("terms", []),
                    f"{k} needs an explanation linked to a question about the function")
        else:
            require(not gap, f"{k} has a mapped comparison. Revisit the gap note")
    used.update(r["observation"] for x in data["network"]["experiments"] for r in x["results"])
    require(used == set(obs), f"Unmatched observations {sorted(set(obs) - used)}")
    return data


def tissue_section(chapter):
    sections = [s for s in chapter["sections"] if "anatomy" in s]
    require(len(sections) == 1, f"{chapter['id']} needs exactly one tissue reading")
    return sections[0]


def linked(data):
    """Reverse indexes use references, never copies of an observation."""
    obs_entries, term_obs, term_entries, history = (defaultdict(list) for _ in range(4))
    for e in data["entries"]:
        for key in e["observations"]:
            obs_entries[key].append(e["id"])
        for t in e["terms"]:
            term_entries[t].append(e["id"])
    for o in data["observations"]:
        for t in o["terms"]:
            term_obs[t].append(o["id"])
    for row in data["history"]:
        for t in row["terms"]:
            history[t].append(row["id"])
    return obs_entries, term_obs, term_entries, history


def md(value):
    return (value.replace("\n", " ").replace("&", "&amp;").replace("<", "&lt;")
            .replace("[", r"\[").replace("]", r"\]").replace("|", r"\|").replace("*", r"\*"))


def start(data, title):
    info = data["edition"]
    return [f"# {title}", "",
            f"**{info['status']} · {info['date']} · v{info['version']}**", "",
            "[Overview](README.md) · [Experiments](EXPERIMENTS.md) · [Cells](CELLS.md) · [Cytokines](CYTOKINES.md) · [Worked comparisons](SYNTHESIS.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · "
            "[Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · "
            "[Clinical outcomes](EVENTS.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · "
            "[Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · "
            "[Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Evidence review](VERIFICATION.md) · "
            "[Earlier records](INVENTORY.md) · "
            "[Six-question pilot](PILOT.md) · [Offline edition](index.html)", "",
            "Selected human studies. Independent clinical review is pending. "
            "This edition is for research and education.", ""]


def anchor(key):
    return f'<a id="{key.lower()}"></a>'


def link(path, key, label):
    return f"[{md(label)}]({path}#{key.lower()})"


def joinlinks(path, ids, items, label):
    return " · ".join(link(path, k, items[k][label]) for k in ids)


def article_address(src, *, compact=False):
    key = src["id"]
    text = f"PMID {key}" if key.isdigit() else key
    parts = [f"[{text}]({src['url']})"]
    if compact:
        return parts[0]  # DOI and reviewed copies are one click away in the source index.
    if src.get("doi"):
        parts.append(f"[DOI](https://doi.org/{quote(src['doi'], safe='/.:_-')})")
    if src.get("pmc"):
        parts.append(f"[PMC](https://pmc.ncbi.nlm.nih.gov/articles/{src['pmc']}/)")
    if src.get("reading") and "pmc.ncbi.nlm.nih.gov" not in src["reading"]:
        parts.append(f"[Reviewed copy]({src['reading']})")
    return " · ".join(parts)


def source_index(data, obs, studies):
    """Index publication, registration and population independently."""
    source_obs, study_sources, registration_sources = (defaultdict(list) for _ in range(3))
    for key, o in obs.items():
        source_obs[o["source"]].append(key)
        if o["source"] not in study_sources[o["study"]]:
            study_sources[o["study"]].append(o["source"])
    for key, source in studies.items():
        for reg in source["registrations"]:
            registration_sources[reg].append(key)
    return source_obs, study_sources, registration_sources


def check_label(check):
    if "results" not in check:
        return check["label"]
    scope = ", ".join(check["results"]) or "Study context only"
    return check["label"] + " · " + scope


def source_notice(src, observation=None):
    out = []
    if src.get("notice"):
        label = f"[Source notice]({src['notice_url']})" if src.get("notice_url") else "Source note"
        if src.get("pending_correction"):
            label = "**Correction scope unresolved** · " + label
        out += [f"> {label} · {md(src['notice'])}", ""]
    if src.get("catalog_note"):
        out += ["> Catalog note · " + md(src["catalog_note"]), ""]
    checks = [c for c in src.get("checks", [])
              if not observation or not c.get("results") or observation in c["results"]]
    if checks:
        out += ["> Checked against · " + " · ".join(
            f"[{md(check_label(c))}]({c['url']})" for c in checks), ""]
    return out


def sources_md(data, obs, studies):
    source_obs, study_sources, registration_sources = source_index(data, obs, studies)
    regs = index(data["registrations"])
    out = start(data, "IKHIS · Sources and shared populations")
    out += ["[Reports](#reports) · [Shared study labels](#shared) · "
            "[Trial registrations](#registrations) · [Correction checks](#pending) · [Withheld reports](#withheld)", "",
            "Each report has one entry. A report may describe several trials. Multiple reports "
            "may follow the same people. A registration identifies a study record and may link "
            "to multiple reports, including substudies and analyses of selected participants.", "",
            "Age groups refer to the report or registry baseline. PubMed age headings are "
            "indexing terms. Eligibility and locations listed by a registry describe its scope. "
            "None identifies the size of a particular subgroup. A missing field means that "
            "detail was unavailable or was not extracted.", "", anchor("shared"),
            "## Reports with a shared study label", "",
            "These identifiers connect reports in this edition. They do not guarantee identical "
            "participants. Other overlap may exist. Some pooled reports identify component "
            "studies separately in their report records.", "",
            "| Study label | Source records |", "|---|---|"]
    for label, keys in sorted(study_sources.items()):
        if len(keys) > 1:
            out.append(f"| {md(label)} | {joinlinks('', keys, studies, 'id')} |")
    out += ["", anchor("reports"), "## Reports", ""]
    for k in sorted(studies, key=lambda i: (studies[i]["author"].casefold(), studies[i]["year"], i)):
        s = studies[k]
        out += [anchor(k), f"### {md(s['author'])} {s['year']} · {k}".replace("  ·", " ·"), "",
                f"**{md(s['title'])}**", "",
                f"{md(s['journal'])} · {article_address(s)} · {md(s['access'])}", ""]
        out += source_notice(s)
        groups = defaultdict(list)
        for i in source_obs[k]:
            groups[obs[i]["study"]].append(i)
        for study, ids in groups.items():
            out += [f"- Study · {md(study)} · " + joinlinks("EVIDENCE.md", ids, obs, "outcome")]
        if s.get("includes"):
            out += ["- Overlap identified with · " + md(" · ".join(s["includes"]))]
        if s["population_groups"]:
            out += ["- Participant groups · " + md(", ".join(s["population_groups"])) +
                    " (" + md(s["population_basis"].lower()) + ")"]
        if s["study_setting"]:
            out += ["- Reported setting · " + md(s["study_setting"])]
        if s["age_headings"]:
            out += ["- PubMed age headings · " + md(" · ".join(s["age_headings"]))]
        if s["registrations"]:
            out += ["- Registered studies · " + " · ".join(
                link("", "reg-" + r, r) for r in s["registrations"])]
        out.append("")
    out += [anchor("registrations"), "## Trial registrations", "",
            "A registration contributes evidence only when a specific result in the ledger "
            "cites that registry record. Other links provide context.", ""]
    for k, reg in regs.items():
        out += [anchor("reg-" + k), f"### [{k}]({reg['url']}) · {md(reg['name'])}", "",
                "- Register · " + md(reg["register"])]
        if reg["eligibility"]:
            out += ["- Age eligibility · " + md(reg["eligibility"])]
        if reg["sites"]:
            out += ["- Registry location summary · " + md(reg["sites"])]
        out += ["- Linked reports · " + joinlinks("", registration_sources[k], studies, "id"), ""]
    out += [anchor("pending"), "## Reports with an unresolved correction", "",
            "The cited report remains in the edition with a warning. A check against a later "
            "account of the same patients adds no independent participants. Follow each note "
            "for the result retained, the reason and the limits of verification.", ""]
    for k, s in studies.items():
        if s.get("pending_correction"):
            out.append("- " + link("", k, s["author"] + " " + s["year"]) + " · " + md(s["notice"]))
    out += ["", anchor("withheld"), "## Withheld reports", "",
            "Excluded from the evidence and source totals.", ""]
    for r in data["review"]:
        out += [f"### [{md(r['title'])}]({r['url']})", "", md(r["reason"]), "",
                md(r["resolve"]), "", f"[Notice]({r['notice_url']}) · " +
                link("ATLAS.md", r["entry"], index(data["entries"])[r["entry"]]["name"]), ""]
    return out


def clinical_md(data, questions, obs, terms, obs_entries, term_obs):
    primary = {k: v for k, v in obs.items() if v["arm"] == "PATHOGEN"}
    out = start(data, "IKHIS · Clinical index")
    out += ["[Examples](#cases) · [Organisms and syndromes](#organisms) · [Event definitions](#events) · "
            "[Immune states](#states) · [Interventions](#interventions) · [All clinical observations](#clinical)", "",
            "Browse [infections and clinical outcomes](EVENTS.md) to see the role each topic plays in a study. "
            "Begin with the event, its definition and the people under observation. "
            "Ask when the immune state was documented. Follow the link to the host measurement "
            "only after checking who contributed to each comparison.", ""]
    for r in data["edition"]["references"]:
        out += [f"[{md(r['title'])}]({r['url']}) · {md(r['date'])}. {md(r['role'])}", ""]
    out += [anchor("cases"), "## Starting from a clinical event", ""]
    for route in data["clinical"]:
        out += ["- " + link("", route["id"], route["name"])]
    for route in data["clinical"]:
        q = questions[route["entry"]]
        out += ["", anchor(route["id"]), "### " + md(route["name"]), "", md(route["start"]), ""]
        for arm, label in [("PATHOGEN", "Clinical observation"), ("CONTEXT", "Supporting context"),
                           ("HOST", "Host measurement")]:
            ids = [i for i in route["observations"] if obs[i]["arm"] == arm]
            if ids:
                out += ["**" + label + "** · " + joinlinks("EVIDENCE.md", ids, obs, "outcome"), ""]
        out += [md(route["reading"]), "", "Return to function · " + link("ATLAS.md", q["id"], q["question"])]
    for key, heading, kind in [("organisms", "Organisms and syndromes", "organism or syndrome"),
                               ("events", "Event definitions", "clinical event"),
                               ("states", "Immune states", "immune state"),
                               ("interventions", "Interventions and probes", "perturbation")]:
        out += ["", anchor(key), "## " + heading, "",
                "Terms explicitly attached to clinical observations. They can identify the study "
                "population, comparator or outcome. A term alone does not establish causation.", "",
                "| Dictionary | Clinical records | Related questions |", "|---|---|---|"]
        for t, term in terms.items():
            if term["type"] != kind:
                continue
            ids = [i for i in term_obs[t] if i in primary]
            if ids:
                qids = dict.fromkeys(q for i in ids for q in obs_entries[i])
                out += ["| " + link("DICTIONARY.md", t, term["label"]) + " | " +
                        joinlinks("EVIDENCE.md", ids, obs, "id") + " | " +
                        joinlinks("ATLAS.md", qids, questions, "name") + " |"]
    out += ["", anchor("clinical"), "## All clinical observations", "",
            "Each result appears once below under its main endpoint. The evidence ledger "
            "provides the original comparator, denominator, study period and uncertainty.", ""]
    endpoints = defaultdict(list)
    for k, o in primary.items():
        endpoints[o["context"]["endpoint"]].append(k)
    for label in sorted(endpoints):
        out += ["- " + link("", slug(label), label) + f" ({len(endpoints[label])})"]
    for label, keys in sorted(endpoints.items()):
        out += ["", anchor(slug(label)), "### " + label, "",
                "| Observed event | Population | Ascertainment | Question |", "|---|---|---|---|"]
        for k in sorted(keys, key=lambda key: primary[key]["outcome"].casefold()):
            o = primary[k]
            out += ["| " + link("EVIDENCE.md", k, o["outcome"]) + " | " + md(o["population"]) +
                    " | " + md(o["context"]["ascertainment"]) + " | " +
                    joinlinks("ATLAS.md", obs_entries[k], questions, "name") + " |"]
    return out


def slug(label):
    return "category-" + re.sub("[^a-z0-9]+", "-", label.casefold()).strip("-")

def measurements_md(data, obs, studies, terms):
    """Index each outcome once, including those used by several questions."""
    out = start(data, "IKHIS · Measurements and clinical endpoints")
    out += ["Choose a type of measurement or event. Each row links to the full comparison, "
            "its population, timing, estimate and limitations. Study populations can recur "
            "across rows. Similar labels do not establish comparable assays or case definitions.", "",
            "The first column identifies the outcome and its source. The next columns describe "
            "the design and compartment. Terms in the last column link to definitions.", ""]
    blocks = []
    for arm in ARMS:
        key = "endpoint" if arm == "PATHOGEN" else "readout"
        groups = defaultdict(list)
        for oid, o in obs.items():
            if o["arm"] == arm:
                groups[o["context"][key]].append(oid)
        out += [f"**{arm}** · " + md(data["context_fields"][key]["meaning"]), ""]
        for label in sorted(groups):
            ids = groups[label]
            ref = slug(arm + "-" + label)
            out += ["- " + link("", ref, f"{label} ({len(ids)})")]
            blocks.append((ref, arm, label, ids))
        out += [""]
    out += [anchor("fields"), "## Context definitions", ""]
    for field in data["context_fields"].values():
        out += [f"- **{md(field['name'])}** — {md(field['meaning'])}"]
    out += [""]
    for ref, arm, label, ids in blocks:
        out += [anchor(ref), f"## {arm} · {md(label)}", "",
                "| Measurement and report | Design and setting | Site and observation | Dictionary |",
                "|---|---|---|---|"]
        for oid in sorted(ids, key=lambda i: (obs[i]["context"]["site"], obs[i]["outcome"].casefold(), i)):
            o = obs[oid]
            ctx, s = o["context"], studies[o["source"]]
            if arm == "PATHOGEN":
                design = [ctx["frame"], ctx["comparison"]]
                detail = [ctx["ascertainment"], ctx["etiology"]]
            else:
                design = [ctx["experiment"]] if arm == "HOST" else []
                detail = [o["role"]]
            source = link("SOURCES.md", s["id"], f"{s['author']} {s['year']}".strip())
            out += ["| " + anchor(oid) + link("EVIDENCE.md", oid, o["outcome"]) + " · " + source +
                    " | " + md(" · ".join([o["setting"], *design])) +
                    " | " + md(" · ".join([ctx["site"], *detail])) +
                    " | " + joinlinks("DICTIONARY.md", o["terms"], terms, "label") + " |"]
        out += ["", "[All measurements](MEASURES.md) · [Context definitions](#fields)", ""]
    return out


def family_results(family, data):
    """Union by result ID. An experiment can stand alone or reuse an indexed result."""
    questions = {k for q in data["entries"] if q["family"] == family for k in q["observations"]}
    measurements = {r["observation"] for x in data["network"]["experiments"] if x["family"] == family
                    for r in x["results"]}
    return questions | measurements


def family_sources(family, data, obs, studies):
    """One report per family even if several comparisons cite it."""
    keys = {obs[i]["source"] for i in family_results(family, data)}
    return [s for k, s in studies.items() if k in keys]


def population_counts(reports):
    """Groups overlap. A missing age or location is counted separately."""
    return [len(reports), *(sum(g in s["population_groups"] for s in reports) for g in POPULATIONS),
            sum(not s["population_groups"] for s in reports), sum(not s["study_setting"] for s in reports)]


def population_table(data, questions, obs, studies):
    out = [anchor("family-populations"), "## Who contributed to each family", "",
           "Count each source once per family. A report can describe several participant groups. "
           "A trial age limit or a PubMed heading does not establish who took part. The two "
           "missing columns count reports for which this edition lacks that description. "
           "They do not establish that a paper omitted it.", "",
           "| Family | Reports | " + " | ".join(POPULATIONS) + " | Group missing | Location missing |",
           "|---|" + "---:|" * (len(POPULATIONS) + 3)]
    for f in data["families"]:
        reports = family_sources(f["id"], data, obs, studies)
        out += ["| " + link("TISSUES.md", f["id"], f["name"]) + " | "
                + " | ".join(map(str, population_counts(reports))) + " |"]
    out += ["| All distinct reports | " + " | ".join(map(str, population_counts(list(studies.values())))) + " |",
            "", "Use [Sources](SOURCES.md) to check the population and location of a report. "
            "The [offline reader](index.html) can filter sources by family, participant group "
            "and location. Counts describe the scope of a report. An individual analysis may "
            "cover a smaller subset.", ""]
    return out


def verification_md(data, questions, obs, studies):
    v = data["verification"]
    records, pairs, labels = v["records"], v["pairs"], v["labels"]
    counts = v["counts"]
    later = [link("EVIDENCE.md", k, o["outcome"]) for k, o in obs.items()
             if k not in records and o["access"] == "Abstract"]
    out = start(data, "IKHIS · Evidence review")
    out += [f"The [v{v['edition']} baseline](data/evidence_baseline.json) fixes the original "
            f"observations, highlighted comparisons and correction notices at commit `{v['commit']}`. "
            "New results cannot replace an earlier estimate in these counts.", "",
            f"Of {len(records)} observations previously supported by abstracts alone, "
            f"{counts['article']} were checked in an article or author manuscript and "
            f"{counts['additional']} have additional material. "
            f"Abstracts alone support the other {counts['abstract']}.", "",
            *(["**Abstract-only results outside this baseline** · " + " · ".join(later), ""] if later else []),
            "Additional material includes individual tables, excerpts, registry results, author theses, "
            "meeting reports, regulatory assessments, reviews and plain language summaries. "
            "An author’s summary can check internal consistency. It supplies no independent replication. "
            "The linked record identifies what "
            "each source supports. Some exact estimates or intervals in this group appear only in the "
            "abstract. A denominator or baseline table alone cannot confirm an effect. "
            "These categories describe access. Study design, precision, potential bias and clinical "
            "relevance still require judgment.", "",
            "[Highlighted pairs](#highlights) · [Corrections](#notices) · " +
            " · ".join(link("", k, label) for k, label in labels.items()), "",
            "## Original observations by family", "",
            "The original observations are grouped by the current families. Within each family "
            "an observation counts once. An observation can inform several families.", "",
            "| Family | Baseline | Article or manuscript | Additional material | Abstract only |",
            "|---|---:|---:|---:|---:|"]
    families = index(data["families"])
    for row in v["families"]:
        key = row["id"]
        out += ["| " + link("ATLAS.md", key, families[key]["name"]) +
                f" | {row['total']} | {row['article']} | {row['additional']} | {row['abstract']} |"]
    out += [f"| **All distinct** | {len(records)} | {counts['article']} | {counts['additional']} "
            f"| {counts['abstract']} |", "", anchor("highlights"), "## Highlighted comparisons", "",
            f"The same {len(pairs)} pairs had {sum(len(r['original']) for r in pairs)} "
            f"abstract-only results. Abstracts remain the sole source for {sum(len(r['remaining']) for r in pairs)} "
            f"of those results across {sum(bool(r['remaining']) for r in pairs)} of the {len(pairs)} pairs. "
            "A change in source access cannot establish a link between people in different studies.", "",
            "| Original question | Results that relied on abstracts and their current support | Interpretation |",
            "|---|---|---|"]
    for row in pairs:
        key = row["id"]
        results = " · ".join(link("EVIDENCE.md", k, obs[k]["arm"]) + " — " + labels[records[k]]
                             for k in row["original"])
        out += ["| " + link("ATLAS.md", key, questions[key]["name"]) +
                f" | {results} | {md(row['note'])} |"]
    out += ["", anchor("notices"), "## Correction notices", "",
            "The original review includes reports with warnings and reports withheld in the earlier edition. "
            "Later warnings identify additional reports whose correction scope is unresolved. "
            "They do not change the original counts. "
            "The source entry gives the relevant notice and supporting references.", "",
            "| Report | Current status | Review |", "|---|---|---|"]
    withheld = {r["source"]: r for r in data["review"]}
    for row in v["notices"] + v["later_notices"]:
        key = row["source"]
        if key in withheld:
            label = link("SOURCES.md", "withheld", "PMID " + key)
            note = withheld[key]["reason"]
        else:
            label = link("SOURCES.md", key, "PMID " + key)
            note = studies[key]["notice"]
        out += [f"| {label} | {row['status']} | {md(note)} |"]
    for grade, label in labels.items():
        out += ["", anchor(grade), f"## {label} · {counts[grade]}", "",
                "| Observation | Arm | Outcome | Source | Material supporting this result |",
                "|---|---|---|---|---|"]
        for key in sorted(k for k, status in records.items() if status == grade):
            row = obs[key]
            src = studies[row["source"]]
            out += ["| " + link("EVIDENCE.md", key, key) +
                    f" | {row['arm']} | {md(row['outcome'])} | " +
                    link("SOURCES.md", src["id"], (src["author"] + " " + src["year"]).strip()) +
                    " | " + md(row["access"]) + " |"]
    return out


def experiment_review_md(data, questions, obs, studies, terms):
    """Show the same denominators and a traceable example for each reviewed link."""
    review = data["experimental_review"]
    net = data["network"]
    nodes, comparisons = index(net["nodes"]), index(net["experiments"])
    edges = {e["source"] + "~" + e["target"]: e for e in net["links"]}
    arrows = {k: r for k, r in review["links"].items() if r["arrow"]}
    paths = {k: r for k, r in review["links"].items() if r["step"]}
    old = "v" + review["edition"]
    out = start(data, "IKHIS · Experimental evidence on the diagram")
    out += [f"Follow the same {len(arrows)} action and restraint arrows, {len(paths)} distinct path steps "
            f"and {len(review['functions'])} previously unmapped functions from "
            f"[{old}](https://github.com/nickbrazeau/ikhis/tree/{review['commit']}/immune-atlas). "
            "The [frozen list](data/experimental_baseline.json) preserves the earlier assignments. "
            "The path and arrow lists overlap. Count each separately.", "",
            "[Families](#families) · [Functions](#functions) · [Path steps](#steps) · "
            "[Other designs](#other) · [Limited access](#limited) · "
            "[Previously unmapped arrows](#unmapped) · [Previously related only](#related) · "
            "[Other original arrows](#remaining) · [Added arrows](#added)", "",
            "The unit is a directed link. A **controlled input** means the study varied the named input and "
            "measured a relevant response. A **controlled response** can follow a different intervention. "
            "Both require a control in that same comparison. A response can include a null result. "
            "Other designs include time courses and group comparisons. None of these counts establishes "
            "the direction or mechanism of an arrow.", "",
            f"| Links in {old} | Total | Controlled input | Controlled response | Other design | Related only | Unmapped |",
            "|---|---:|---:|---:|---:|---:|---:|"]
    levels = ("controlled input", "controlled response", "other design", "related only", "unmapped")
    for label, group in [("All arrows", arrows), *[(v.capitalize(), {k: r for k, r in arrows.items()
                          if r["was"] == v}) for v in levels], ("All path steps", paths)]:
        counts = Counter(r["now"] for r in group.values())
        out.append(f"| {label} | {len(group)} | " + " | ".join(str(counts[v]) for v in levels) + " |")
    added = list(review["introduced"].items())
    current = arrows | review["introduced"]
    out += ["", f"The [additional {len(added)} arrows](#added) bring the map to "
            f"{len(arrows) + len(added)} action and restraint arrows. All historical counts here "
            f"use the same {old} set throughout.", "",
            anchor("families"), "## Which arrows have controls in each family?", "",
            "Each arrow counts once, in the family where it starts. The first three numbers follow the "
            f"original arrows from {old}. The last three columns include the additions. An experiment "
            "can contribute evidence to arrows in several families.", "",
            "| Starting family | Original arrows | With control then | With control now on original arrows "
            "| Added arrows | All arrows | Controlled input | Controlled response | Still without a control |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for reg in sorted(net["regions"], key=lambda r: r["id"]):
        fid = reg["id"]
        group = {k: r for k, r in current.items() if nodes[edges[k]["source"]]["family"] == fid}
        original = [r for k, r in group.items() if k in arrows]
        prior = sum(r["was"].startswith("controlled") for r in original)
        updated = sum(r["now"].startswith("controlled") for r in original)
        now = Counter(r["now"] for r in group.values())
        ni, nr = now["controlled input"], now["controlled response"]
        missing = [f"[{md(nodes[edges[k]['source']]['name'])} → {md(nodes[edges[k]['target']]['name'])}]"
                   f"(index.html#network/{k})" for k, r in group.items() if r["open_question"]]
        remaining = " · ".join(missing) or "—"
        out.append(f"| [{fid} · {md(reg['title'])}](index.html#network/region/{fid}) | {len(original)} | "
                   f"{prior} | {updated} | {len(group)-len(original)} | {len(group)} | {ni} | {nr} | {remaining} |")
    out += ["", anchor("functions"), "## What changed for the functions", "",
            "Each example measures one feature of a link touching the function. Read the earlier question "
            "alongside the new finding to see which parts remain open.", ""]
    for k, previous in review["functions"].items():
        note = terms[k]["measurement"]
        x = comparisons[note["experiment"]]
        q = questions[note["question"]]
        out += [f"### [{md(terms[k]['label'])}](index.html#network/{k})", "",
                link("ATLAS.md", q["id"], q["name"]) + " · " + md(previous["reason"]), "",
                link("EXPERIMENTS.md", x["id"], x["title"]) + " · " + x["design"] + ". " + md(note["reason"]), ""]
    out += ["Each table gives one comparison in the current category. Examples with article or registry "
            "results come first, then file order breaks ties. Open the map link for all "
            "comparisons or a result for its denominator, timing, uncertainty and source location. "
            "The same result may explain several links.", ""]

    def table_of_links(anchor_id, title, items, description=""):
        out.extend([anchor(anchor_id), "## " + title, ""])
        if description:
            out.extend([description, ""])
        if not items:
            out.extend(["No links in this group.", ""])
            return
        heading = "First edition" if anchor_id == "added" else old
        out.extend([f"| Map link | {heading} | Current | Comparison and design | Result and source | Scope |",
                    "|---|---|---|---|---|---|"])
        for key, row in items:
            a, b = key.split("~")
            label = f"{nodes[a]['name']} · {edges[key]['verb']} · {nodes[b]['name']}"
            prior = row.get("was") or ("v" + row["edition"] if anchor_id == "added" else "—")
            cells = [f"[{md(label)}](index.html#network/{key})", prior, row["now"]]
            if row["example"]:
                x = comparisons[row["example"]]
                binding = next(v for v in x["links"] if (v["source"], v["target"]) == (a, b))
                result_ids = binding["observations"]
                src = studies[obs[result_ids[0]]["source"]]
                results = [link("EVIDENCE.md", k, obs[k]["outcome"]) + " (" + md(obs[k]["access"]) + ")"
                           for k in result_ids]
                results.append(link("SOURCES.md", src["id"], f"{src['author']} {src['year']}"))
                cells.extend([link("EXPERIMENTS.md", x["id"], x["title"]) + " · " + x["design"],
                              " · ".join(results), md(binding["scope"])])
            else:
                cells.extend(["—", "—", "No mapped comparison."])
            if anchor_id == "other" and row["open_question"]:
                cells[-1] += " **Open question** · " + md(row["open_question"])
            out.append("| " + " | ".join(cells) + " |")
        out.append("")

    table_of_links("added", "Arrows added after the baseline", added,
                   "Each of these links first appeared after the frozen comparison set. "
                   "The edition column records when it entered the map.")
    table_of_links("steps", "Path steps that previously lacked a controlled input or response",
                   [(k, r) for k, r in paths.items() if not r["was"].startswith("controlled")])
    table_of_links("other", "Arrows still without a controlled input or response",
                   [(k, r) for k, r in current.items() if not r["now"].startswith("controlled")])
    limited = [(k, r) for k, r in current.items() if r["limited"]]
    table_of_links("limited", "Arrows with limited access to the original evidence", limited,
                   "For these arrows every result supporting the current category relies on an abstract, "
                   "excerpt or supporting account. A full paper about a time course cannot supply missing "
                   "details of a controlled comparison. Open each map link to see all designs.")
    for name, title, categories in [
            ("unmapped", "Previously unmapped arrows", {"unmapped"}),
            ("related", "Arrows previously supported by related measurements alone", {"related only"}),
            ("remaining", "Arrows that already had an input or response", set(levels[:3]))]:
        table_of_links(name, title, [(k, r) for k, r in arrows.items() if r["was"] in categories])
    return out


def function_coverage_md(data, questions, obs):
    rows = data["function_coverage"]
    terms = index(data["terms"])
    names = {r["id"]: r["name"] for r in data["network"]["nodes"]}
    qualifiers = ("varied", "response", "other", "related", "unmapped")
    tally = Counter(next(key for key in qualifiers if r[key]) for r in rows.values())
    earlier = {questions[k]["family"] for trace in data["followup"] if trace["timing"] in FOLLOWUP
               and obs[trace["measurement"]]["arm"] == "HOST" for k in trace["questions"]}
    limits = [f"{label} · {tally[k]}" for k, label in (
        ("other", "Other designs only"), ("related", "Related measurements only"),
        ("unmapped", "No mapped comparison")) if tally[k]]
    rest = " · ".join(limits) + ". " if limits else ""
    out = ["", anchor("functions"), "## Where experiments meet the diagram", "",
           "The [cell guide](CELLS.md) lists the specific populations linked to each function.", "",
           f"Of {len(rows)} functions, **{tally['varied'] + tally['response']}** touch a link with a varied input "
           f"or measured response in a controlled comparison. {rest}Follow a function to see which endpoint was measured. "
           "A count here cannot establish the entire function or exclude evidence elsewhere.", "",
           "Each row counts incoming and outgoing links once, in column order. **Varied** and **Response** "
           "require a control in the same comparison as the input or response. **Other** covers the same roles "
           "with a different comparator. **Related** means only an adjacent readout is available. **Unmapped** "
           "includes links with background reading alone. A link between two functions appears in both rows. "
           "Use the [family review](FAMILIES.md) to see why boundaries changed.", "",
           "| Family | Branch | Function | Varied | Response | Other | Related | Unmapped |",
           "|---|---|---|---:|---:|---:|---:|---:|"]
    for f in data["families"]:
        fid = f["id"]
        for b in f["branches"]:
            for k in b["functions"]:
                counts = " | ".join(str(rows[k][key]) for key in qualifiers)
                out.append(f"| [{fid}](index.html#network/region/{fid}) | {md(b['title'])} | "
                           f"[{md(names[k])}](index.html#network/{k}) | {counts} |")
    gaps = {k: terms[k]["gap"] for k in rows if terms[k].get("gap")}
    out += ["", anchor("unmapped"), "### What the closest studies leave open", ""]
    if gaps:
        for k, note in gaps.items():
            q = questions[note["question"]]
            out += [f"- **{md(names[k])}** · " + md(note["reason"]) + " " +
                    link("ATLAS.md", q["id"], q["name"])]
    else:
        out += ["Every function has a comparison on a connected link. "
                "[See the previously unmapped functions and their limits](EXPERIMENTAL_REVIEW.md#functions)."]
    for k, row in rows.items():
        if not row["varied"] and not row["response"] and terms[k].get("measurement"):
            note = terms[k]["measurement"]
            out += ["", "**" + link("ATLAS.md", note["question"], names[k]) + "** · " + md(note["reason"]) + " " +
                    link("EXPERIMENTS.md", note["experiment"], "Read the comparison")]
    out += ["", "### Do measurements precede clinical events?", "",
            f"Questions in {len(earlier)} of {len(data['families'])} families include a HOST measurement "
            "classified as earlier, updated during follow-up or examined among later cases. "
            "These categories answer different questions. Updated measurements can include the day of the event. "
            "See [timing and participant linkage](FOLLOWUP.md)."]
    gaps = [link("ATLAS.md", f["id"], f["name"]) for f in data["families"] if f["id"] not in earlier]
    if gaps:
        out += ["", "No such HOST comparison is indexed under " + " or ".join(gaps) + "."]
    return out


def cell_coverage_md(data):
    audit = data["cell_evidence"]
    stats = cells.counts(data)
    route = "index.html#network/cells?view=links"
    return ["", "### Controls on cell and function links", "",
            f"The [cell index](CELLS.md#controls) follows {stats['total']} measured links. "
            f"{stats['controlled']} have a controlled comparison. "
            f"[{stats['new']} gained one]({route}&filter=New+controls) since v{audit['edition']}. "
            f"Of the [{stats['gaps']} gaps in v{audit['review']['edition']}](CELLS.md#gaps), "
            f"{stats['gained']} gained a controlled comparison and "
            f"[{stats['open']} lack a control]({route}&filter=No+control) in this edition.", "",
            f"[{stats['single']} have a single report]({route}&filter=One+report) across all designs. "
            f"[{stats['multiple']} have more than one controlled report]({route}&filter=Multiple+controlled+reports). "
            "Reports can share participants, even with different study IDs. "
            f"[Check the {stats['distinct']} distinct result pairs](CELLS.md#replication).", ""]


def coverage_md(data, questions, obs, studies, terms, obs_entries, term_obs, term_entries):
    out = start(data, "IKHIS · Coverage and open questions")
    out += ["## Reading these counts", "",
            "The denominator is this dated edition, a purposive selection of public human "
            "studies. The number of eligible studies worldwide is unknown. Each family counts "
            "its own distinct observations and reports across questions and experiments. A HOST result "
            "can belong to an experiment alone. Shared records can appear in several "
            "families. Counts of reports, registrations and study labels cannot measure the "
            "number of independent populations.", "",
            "The last column counts individual results supported only by an abstract. "
            "See the [evidence review](VERIFICATION.md) for the original set and subsequent checks.", "",
            "| Family | Questions | Both arms | HOST | PATHOGEN | Context | Reports | Abstract-only observations |",
            "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for f in data["families"]:
        qs = [q for q in questions.values() if q["family"] == f["id"]]
        ids = family_results(f["id"], data)
        srcs = {obs[i]["source"] for i in ids}
        counts = Counter(obs[i]["arm"] for i in ids)
        both = sum(q["link"] not in ("HOST only", "Clinical only") for q in qs)
        out += ["| " + link("ATLAS.md", f["id"], f["name"]) + " | " +
                " | ".join(map(str, (len(qs), both, *(counts[a] for a in ARMS), len(srcs),
                                     sum(obs[i]["access"] == "Abstract" for i in ids)))) + " |"]
    summary = data["experiment_coverage"][-1]
    out += ["", anchor("experiments"), "## What the experimental comparisons cover", "",
            f"The [guide](EXPERIMENTS.md) follows {summary['results']} HOST results. "
            f"{summary['standalone']} appear only in experiments and "
            f"{summary['results'] - summary['standalone']} also appear in questions. "
            "Each comparison has one family. An article, registry result or marked link can appear in several families.", "",
            "Controlled includes paired and parallel controls as well as assigned groups. "
            "Unclear counts comparisons with at least one null or inconclusive result. "
            "These columns can overlap. Marked links have a varied input or measured response in that selection. "
            "A related measurement alone earns no marker.", "",
            "| Family | Comparisons | Controlled | Unclear | HOST results | Source records | Marked links |",
            "|---|---:|---:|---:|---:|---:|---:|"]
    families = index(data["families"])
    for r in data["experiment_coverage"]:
        fid = r["family"]
        label = link("EXPERIMENTS.md", fid, families[fid]["name"]) if fid else "All distinct"
        cells = [str(r[k]) for k in ("comparisons", "controlled", "unclear", "results", "reports", "marked")]
        out += ["| " + " | ".join([label, *cells]) + " |"]
    roles = experiments.path_roles(data["network"])
    out += ["", "The [experimental review](EXPERIMENTAL_REVIEW.md) follows the action and restraint arrows "
            "from the earlier edition and [lists those lacking a controlled input or response](EXPERIMENTAL_REVIEW.md#other).",
            "", f"On the [{len(data['network']['paths'])} reading paths](EXPERIMENTS.md#paths), {sum(map(bool, roles.values()))} "
            f"of {len(roles)} distinct steps have a varied input or a measured response in a controlled comparison.",
            *cell_coverage_md(data), *function_coverage_md(data, questions, obs),
            "", anchor("clinical-scope"), "## What was observed clinically?", "",
            "These lists flag questions for which all clinical observations share a limitation. "
            "A mixed collection can still include adverse events or outcomes after diagnosis. "
            "Check [individual outcome roles](EVENTS.md) and [the sequence of measurements](FOLLOWUP.md)."]
    for key, title in (("trial", "Trial adverse events only"),
                       ("safety", "Safety reporting beyond the trial tables"),
                       ("course", "Follow-up of diagnosed cases only")):
        subset = [q for q in questions.values() if q["clinical_limit"] == key]
        out += ["", f"### {title} · {len(subset)}", "", CLINICAL_LIMITS[key], ""]
        out += [f"- {q['family']} · " + link("ATLAS.md", q["id"], q["name"]) for q in subset]
    pairs = [q["focus"] for q in questions.values()]
    distinct = len({(r["host"], r["clinical"]) for r in pairs})
    out += ["", anchor("pairs"), "## Two results in detail", "",
            f"The {len(pairs)} readings use {distinct} distinct pairs. A pair can illustrate more than one question. "
            "These are editorial selections. The rest of a question can draw on other studies with a different "
            "relationship. A study label alone cannot establish a person-level association or independence.", "",
            "| Relationship in the selected pair | Questions |", "|---|---:|"]
    out += [f"| {label} | {count} |" for label, count in Counter(r["relation"] for r in pairs).most_common()]
    out += ["", f"At least one result relies on an abstract alone in {sum(bool(r['abstract_arms']) for r in pairs)} "
            f"of the {len(pairs)} selections. "
            f"{sum(bool(r['corrections']) for r in pairs)} include a report with an unresolved correction. "
            "The table lists selections with either limitation.", "",
            "| Question | Abstract only | Correction scope unresolved |", "|---|---|---|"]
    for r in pairs:
        if r["abstract_arms"] or r["corrections"]:
            out += ["| " + link("ATLAS.md", r["id"], questions[r["id"]]["name"]) +
                    " | " + (" · ".join(r["abstract_arms"]) or "—") +
                    " | " + (" · ".join(link("SOURCES.md", key, "PMID " + key)
                                         for key in r["corrections"]) or "—") + " |"]
    abstract = [q for q in questions.values() if q["abstract_arms"]]
    mixed = sum(any(obs[k]["access"] == "Abstract" for k in q["observations"])
                for q in questions.values())
    out += ["", anchor("abstract-arms"), "## How much depends on abstracts?", "",
            f"{mixed} of {len(questions)} questions include at least one observation read only in an abstract. "
            f"The other {len(questions) - mixed} have a source beyond the abstract for every observation.", ""]
    if abstract:
        out += [f"In {len(abstract)} questions, at least one arm draws entirely on abstracts. "
                f"Both arms do so in {sum(len(q['abstract_arms']) == 2 for q in abstract)} questions.", "",
                "| Family | Question | Arm supported by abstracts alone |", "|---|---|---|"]
    else:
        out += ["Every question has evidence beyond the abstract in each arm. The two highlighted results "
                "can still include an abstract-only observation. A table, figure, results excerpt or registry "
                "record can support a finding even when the full article was unavailable."]
    for q in abstract:
        out += ["| " + q["family"] + " | " + link("ATLAS.md", q["id"], q["name"]) +
                " | " + " and ".join(q["abstract_arms"]) + " |"]
    ref = data["edition"]["agents"]
    rows = data["interventions"]
    n = len(agent_matches(data))
    out += ["", "## Treatments, probes and other interventions", "",
            f"Of {len(rows)} [indexed interventions](INTERVENTIONS.md), "
            f"{sum('host' in r and 'clinical' in r for r in rows)} have both arms, "
            f"{sum('clinical' not in r for r in rows)} have HOST only and "
            f"{sum('host' not in r for r in rows)} have PATHOGEN only. "
            f"Ingredient names match {n} of {ref['count']} entries in the IDSA reference table. "
            "These counts measure name coverage. A group comparison can involve several drugs at once.", "",
            "| Role in selected result | HOST | PATHOGEN |", "|---|---:|---:|"]
    for name in ref["roles"]:
        counts = [str(sum(r.get(arm + "_role") == name for r in rows)) for arm in ("host", "clinical")]
        out.append("| " + md(name) + " | " + " | ".join(counts) + " |")
    out += [""] + population_table(data, questions, obs, studies)
    out += ["## What connects the two arms", "",
            "Each question has one main relationship. A question may also contain contextual "
            "or contrasting reports with different participants. See [shared study labels]"
            "(SOURCES.md#shared) and the measurement-specific records for details.", "",
            "| Relationship | Questions | Scope |", "|---|---:|---|"]
    kinds = Counter(q["link"] for q in questions.values())
    for k, v in data["edition"]["links"].items():
        out += [f"| {k} | {kinds[k]} | {md(v)} |"]
    out += ["", "## Where the comparison remains open", "",
            "A clinical observation and an experiment can illuminate the same function without "
            "testing the same explanation. These questions use only related observations or "
            "lack one arm. Each link opens the full comparison.", ""]
    for k, q in questions.items():
        if q["link"] in ("Related observations", "HOST only", "Clinical only"):
            field = {"HOST only": "clinical", "Clinical only": "host"}.get(q["link"], "boundary")
            out += ["- " + link("ATLAS.md", k, q["name"]) + " — " + md(q[field])]
    out += ["", "## Observation context", "",
            "These labels describe one main feature per observation. Counts within a field "
            "sum to the number of applicable observations. The evidence text takes precedence "
            "over the short labels.", ""]
    for field, desc in {"setting": {"name": "Study population",
                                   "meaning": "The main clinical or experimental setting."},
                        **data["context_fields"]}.items():
        rows = defaultdict(Counter)
        for o in obs.values():
            value = o["setting"] if field == "setting" else o["context"].get(field)
            if value:
                rows[value][o["arm"]] += 1
        out += ["### " + desc["name"], "", desc["meaning"], "",
                "| Category | HOST | PATHOGEN | Context |", "|---|---:|---:|---:|"]
        for label, values in sorted(rows.items()):
            out += ["| " + md(label) + " | " + " | ".join(str(values[a]) for a in ARMS) + " |"]
        out += [""]
    out += ["## Population coverage", "",
            "Counts below refer to reports. A report can cover several groups. Neither a "
            "PubMed age heading nor a trial’s eligibility limits supply observed subgroup data.", ""]
    for field, label in [("population_groups", "Participant descriptions"), ("study_setting", "Study locations")]:
        counts = Counter()
        for s in studies.values():
            groups = s[field] if isinstance(s[field], list) else [s[field]] if s[field] else []
            counts.update(groups or ["Unspecified in this extraction"])
        out += ["### " + label, "", "| Description | Reports |", "|---|---:|"]
        for k, n in sorted(counts.items()):
            out += [f"| {md(k)} | {n} |"]
        out.append("")
    out += ["## Reading depth", "",
            "A report can contain results read at different levels. The observation record "
            "specifies how each result was read. [Source notes](SOURCES.md) describe discrepancies "
            "and [withheld reports](SOURCES.md#withheld) remain outside these totals.", "",
            "| Material used | Source records | Observations |", "|---|---:|---:|"]
    src = Counter(r["access"] for r in studies.values())
    reads = Counter(r["access"] for r in obs.values())
    for label in sorted(set(src) | set(reads)):
        out += [f"| {md(label)} | {src[label]} | {reads[label]} |"]
    out += ["", "## Dictionary coverage", "",
            "A definition may serve as a reference without a corresponding record. Counts "
            "of directly tagged terms exclude matches by alias, ancestry and historic inventory.", "",
            "| Term type | All terms | On a question or observation |", "|---|---:|---:|"]
    for kind in sorted({t["type"] for t in terms.values()}):
        group = [k for k, t in terms.items() if t["type"] == kind]
        used = sum(bool(term_obs[k] or term_entries[k]) for k in group)
        out += [f"| {kind.capitalize()} | {len(group)} | {used} |"]
    out += ["", "## What a missing value means", "",
            "- An observed zero belongs to a defined denominator and observation period.",
            "- A reporting threshold can hide a count. An unlisted event cannot be assigned zero.",
            "- A missing sample leaves the assay result unknown. A negative result requires a test.",
            "- An unreported interval cannot establish precision. A nonsignificant finding alone "
            "cannot establish equivalence.",
            "- A withheld report has a recorded reason. The collection has no universal screening "
            "log for studies outside its scope.",
            "- A question with observations from both arms may still lack a direct individual link. "
            "Earlier assessments of causal claims retain their [original status](../research/pilot-v3/README.md)."]
    return out


def tissues_md(data, questions, obs, studies, terms, term_obs):
    """Browse from anatomy to the original sample, its denominator and its source."""
    families = index(data["families"])
    out = start(data, "IKHIS · Cells and tissues")
    out += ["Find a tissue, then check who supplied it, which observations were paired "
            "and what was actually measured. Counts of cells, sections and people are "
            "different units. A map of tissue composition is supporting context unless "
            "the comparison tests a defined change.", "",
            "[All tissue terms](#places) · [All cell types](#cells) · [Measurements](MEASURES.md)", "",
            "| Tissue | Function | Question |", "|---|---|---|"]
    for ch in data["chapters"]:
        k, panel = ch["id"], tissue_section(ch)
        info = panel["anatomy"]
        out.append("| " + link("", k, info["place"]) + " | " +
                   link("ATLAS.md", k, families[k]["name"]) + " | " +
                   md(panel["heading"]) + " |")
    for ch in data["chapters"]:
        k, panel = ch["id"], tissue_section(ch)
        info = panel["anatomy"]
        out += ["", anchor(k), "## " + md(info["place"]), "",
                "**" + md(panel["heading"]) + "**", "", md(panel["text"]), "",
                joinlinks("DICTIONARY.md", info["terms"], terms, "label"), "",
                "| Observation | Specimen and comparison | Who contributed | Report |",
                "|---|---|---|---|"]
        for oid in panel["observations"]:
            o = obs[oid]
            s = studies[o["source"]]
            out.append("| " + o["arm"] + " · " + link("EVIDENCE.md", oid, o["outcome"]) +
                       " | " + md(o["compartment"]) + " · " + md(o["contrast"]) +
                       " | " + md(o["denominator"]) + " | " +
                       link("SOURCES.md", s["id"], s["author"] + " " + s["year"]) + " |")
        q = questions[info["question"]]
        out += ["", md(info["limit"]), "",
                "Continue with " + link("ATLAS.md", q["id"], q["question"]), ""]
    for key, name, kind in (("places", "All tissue terms", "tissue or compartment"),
                             ("cells", "All cell types", "cell or cell state")):
        out += ["", anchor(key), "## " + name, "",
                "Each count includes observations directly tagged with the term. "
                "A record may have several tags. The count can include background context "
                "or a clinical site and does not necessarily mean a biopsy was taken.", "",
                "| Dictionary term | HOST | PATHOGEN | Context |", "|---|---:|---:|---:|"]
        for i, t in terms.items():
            if t["type"] != kind:
                continue
            counts = Counter(obs[oid]["arm"] for oid in term_obs[i])
            out.append("| " + link("DICTIONARY.md", i, t["label"]) + " | " +
                       " | ".join(str(counts[a]) for a in ARMS) + " |")
    return out


def shared_labels(q, obs, studies):
    """Show which study actually contributed to both sides of a question."""
    direct = {arm: {obs[i]["study"] for i in q["observations"] if obs[i]["arm"] == arm}
              for arm in ("HOST", "PATHOGEN")}
    # The same trial can appear on its own and in an overlapping report.
    rows = {arm: [obs[i] for i in q["observations"] if obs[i]["arm"] == arm] for arm in direct}
    pooled = {label for a in rows["HOST"] for b in rows["PATHOGEN"] if a["study"] != b["study"]
              for label in study_group(a, studies) & study_group(b, studies)}
    return sorted(direct["HOST"] & direct["PATHOGEN"]), sorted(pooled)


def interventions_md(data, obs, terms, term_obs):
    out = start(data, "IKHIS · Treatments, vaccines and other interventions")
    items = data["interventions"]
    both = sum("host" in r and "clinical" in r for r in items)
    ref = data["edition"]["agents"]
    n = len(agent_matches(data))
    out += [f"Start with one of {len(items)} interventions. {both} have results from both arms. "
            "Each entry explains one selected observation per available arm. Follow the dictionary link "
            "for every indexed result. A missing arm describes the contents of this edition.", "",
            "## What changed in the study?", ""]
    out.extend(f"- **{md(k)}** — {md(v)}" for k, v in ref["roles"].items())
    out += ["", "These labels describe the highlighted results only. Two results can come from different "
            "people, indications and study designs. The same observation can inform several entries.", "",
            "## Coverage against a clinical reference", "",
            f"The atlas has named entries matching **{n} of {ref['count']} agents** in "
            f"[{md(ref['source'])}]({ref['url']}) (XLSX, checked {ref['accessed']}). "
            f"The other {ref['count'] - n} names have no separate matched entry. "
            "A name match counts once across routes. A single ingredient cannot stand for a combination "
            "product or an entire drug class. Many probes, procedures and treatments here lie outside this list.", "",
            f"[IDSA guidance]({data['edition']['guidance']}) includes agent-specific assessments. "
            "The row links below identify names in the classification table. They carry no risk grade, "
            "recommendation or assertion about a particular route or indication.", "",
            "## Find an intervention", ""]
    groups = defaultdict(list)
    for r in items:
        groups[r["group"]].append(r)
    for g, members in groups.items():
        names = [link("", "tx-" + r["id"], terms[r["id"]]["label"]) for r in members]
        out += [f"- **{md(g)}** — " + " · ".join(names)]
    profiles = index(data["settings"])
    placements, _ = setting_index(data)
    for g, members in groups.items():
        out += ["", f"## {md(g)}", ""]
        for r in members:
            k = r["id"]
            counts = Counter(obs[j]["arm"] for j in term_obs[k])
            out += [anchor("tx-" + k), "### " + md(terms[k]["label"]), "", md(r["note"]), ""]
            for key, arm in (("host", "HOST"), ("clinical", "PATHOGEN")):
                if key not in r:
                    out.append(f"- **{arm}** · No directly indexed observation in this edition.")
                    continue
                o = obs[r[key]]
                out.append(f"- **{arm}** · {md(r[key + '_role'])} · " +
                           link("EVIDENCE.md", o["id"], o["outcome"]) + " · " + md(o["study"]))
                out.append(f"  - {md(o['population'])} · {md(o['contrast'])}")
            if "clinical" in r:
                p = placements[r["clinical"]]
                out.append("- Population · " + link("SETTINGS.md", p, profiles[p]["name"]))
            if "reference_row" in r:
                out.append(f"- IDSA · Supplementary Table 2, row {r['reference_row']} (ingredient name)")
            out += ["", link("DICTIONARY.md", k, "All indexed observations") +
                    f" · {counts['HOST']} HOST · {counts['PATHOGEN']} PATHOGEN · {counts['CONTEXT']} context", ""]
    return out


def disorders_md(data, obs, terms, term_obs):
    out = start(data, "IKHIS · Inborn immune disorders and acquired phenocopies")
    ref = index(data["edition"]["references"])["iuis-2026"]
    out += [f"These {len(disorder_terms(data))} selected topics follow the 11 tables of the "
            f"[2026 IUIS classification]({ref['url']}). Each pair gives two starting points. "
            "A shared condition does not imply that the same participants contributed both records. "
            "Open the dictionary term for every directly indexed result.", "",
            "Table 10 now covers chromosomal anomalies. Phenocopies moved from table 10 in "
            "the 2024 classification to table 11. The atlas indexes 22q11.2 deletion once, "
            "under table 10. This is a reading guide, with no diagnostic criteria or risk scores.", ""]
    for relation, meaning in DISORDER_SCOPE.items():
        out += [f"- **{relation}** — {md(meaning)}"]
    out += ["", "| IUIS table | Selected topics in this edition |", "|---|---|"]
    for g in data["disorders"]:
        topics = [link("", "dx-" + r["term"], terms[r["term"]]["label"]) for r in g["topics"]]
        out.append(f"| {g['table']} · {link('', g['id'], g['name'])} | {' · '.join(topics)} |")
    out.append("")
    placements, _ = setting_index(data)
    profiles = index(data["settings"])
    for g in data["disorders"]:
        out += [anchor(g["id"]), f"## {g['table']} · {md(g['name'])}", "", md(g["reading"]), ""]
        for item in g["topics"]:
            t = item["term"]
            a, b = item["host"], item["clinical"]
            counts = Counter(obs[k]["arm"] for k in term_obs[t])
            profile = placements[b]
            out += [anchor("dx-" + t), "### " + md(terms[t]["label"]), "",
                    f"*{item['relation']}* · " + md(item["note"]), "",
                    "- HOST · " + link("EVIDENCE.md", a, obs[a]["outcome"]) + " · " + md(obs[a]["study"]),
                    "- PATHOGEN · " + link("EVIDENCE.md", b, obs[b]["outcome"]) + " · " + md(obs[b]["study"]),
                    "- Population · " + link("SETTINGS.md", profile, profiles[profile]["name"]), "",
                    link("DICTIONARY.md", t, "All indexed observations") +
                    f" · {counts['HOST']} HOST · {counts['PATHOGEN']} PATHOGEN · {counts['CONTEXT']} context", ""]
    return out


def topics_md(data, questions, obs, terms, obs_entries):
    topics = index(data["topics"])
    groups = defaultdict(list)
    for t in topics.values():
        groups[t["group"]].append(t)
    out = start(data, "IKHIS · Infections and clinical outcomes")
    out += ["Start with an organism, a presentation or a clinical outcome. Read the role of the topic "
            "alongside what the study counted. A diagnosis may identify who entered a study, define a "
            "comparison or contribute to a larger result. A combined effect does not apply separately "
            "to each component.", "",
            "Each clinical observation can appear in several topics. Counts describe records, not "
            "people, independent studies or comparative risks. Follow the result for its denominator, "
            "time window, uncertainty and source. Follow the question to read the HOST measurements.", ""]
    for group, items in groups.items():
        out += ["### " + md(group), "", " · ".join(link("", item["id"], item["name"])
                                                  for item in items), ""]
    for k, t in topics.items():
        out += [anchor(k), "## " + md(t["name"]), "", md(t["reading"]), "",
                "Definitions · " + joinlinks("DICTIONARY.md", t["terms"], terms, "label"), "",
                "Related · " + joinlinks("", t["related"], topics, "name"), ""]
        for role, ids in t["uses"].items():
            out += [f"### {role} · {len(ids)}", ""]
            for i in ids:
                o = obs[i]
                tags = [u for u in t["terms"] if u in o["terms"]]
                out += [f"- **{md(o['study'])}** · " + link("EVIDENCE.md", i, o["outcome"]) +
                        " · " + md(o["context"]["ascertainment"]),
                        "  - Matched · " + joinlinks("DICTIONARY.md", tags, terms, "label"),
                        "  - Both arms · " + joinlinks("ATLAS.md", obs_entries[i], questions, "name")]
            out.append("")
    return out


def settings_md(data, questions, obs, terms, obs_entries):
    out = start(data, "IKHIS · Clinical settings")
    groups = setting_groups(data)
    out += [f"The {len(data['settings'])} profiles below describe how participants entered each study, "
            "which comparisons the study supports and what remains uncertain. Each clinical observation "
            "has one primary location here. Patients can have several conditions and a study can appear in "
            "multiple profiles. Totals count observations, not distinct people or independent studies.", "",
            "Use the [clinical examples](CLINICAL.md) to work back from an event or the "
            "[follow-up guide](FOLLOWUP.md) to check whether a measurement preceded it.", ""]
    for group, profiles in groups.items():
        out += [f"## {md(group)}", "",
                " · ".join(link("", p["id"], p["name"]) for p in profiles), ""]
    for group, profiles in groups.items():
        out += [f"## {md(group)} · Study populations", ""]
        for p in profiles:
            records = p["observations"]
            qids = list(dict.fromkeys(k for o in records for k in obs_entries[o]))
            out += [anchor(p["id"]), f"### {md(p['name'])}", "",
                    md(p["who"]), "", "**Comparison** — " + md(p["comparison"]), "",
                    "**Limits** — " + md(p["limit"]), "",
                    "Dictionary · " + joinlinks("DICTIONARY.md", p["terms"], terms, "label"), "",
                    "Questions · " + joinlinks("ATLAS.md", qids, questions, "name"), ""]
            for k in records:
                out += [f"- {md(obs[k]['study'])} · " + link("EVIDENCE.md", k, obs[k]["outcome"])]
            out.append("")
    return out


def synthesis_md(data, questions, obs, studies):
    families = index(data["families"])
    pairs = index(data["followup"])
    out = start(data, f"IKHIS · {len(data['synthesis'])} worked comparisons")
    out += ["One comparison per family examines how far a particular inference can travel. "
            "The labels explain why the component results cannot count as independent tests of a claim. "
            "These retrospective readings cover selected contrasts. Formal pairwise assessment "
            "under the [triangulation protocol](../research/triangulation/README.md) remains open.", "",
            "**Different questions** means the groups, timing, measurements or events differ in a way "
            "that matters to the conclusion. **Dependent** means the comparisons reuse participants "
            "or observations. Either limitation prevents treating the results as independent tests "
            "of the same claim.", "", "| Family | Question | Limit |", "|---|---|---|"]
    for r in data["synthesis"]:
        k = r["id"]
        out += ["| " + link("ATLAS.md", k, families[k]["name"]) + " | " +
                link("", k, r["question"]) + " | " + r["judgment"] + " |"]
    for r in data["synthesis"]:
        k = r["id"]
        out += ["", anchor(k), f"## {k} · {md(r['title'])}", "", "**" + md(r["question"]) + "**", "",
                md(r["answer"]), ""]
        for label, key in (("HOST", "host"), ("PATHOGEN", "clinical"), (r["judgment"], "comparison"),
                           ("Other explanations", "bias"), ("What survives removal", "without"),
                           ("What would change the reading", "change")):
            out += [f"**{label}** — " + md(r[key]), ""]
        out += ["**Follow-up** · " + joinlinks("FOLLOWUP.md", r["followup"], pairs, "name"), "",
                "| Arm | Observation | Study | Source |", "|---|---|---|---|"]
        for i in r["observations"]:
            o = obs[i]
            out += ["| " + o["arm"] + " | " + link("EVIDENCE.md", i, o["outcome"]) + " | " +
                    md(o["study"]) + " | " + link("SOURCES.md", o["source"], o["source"]) +
                    " · " + md(o["access"]) + " |"]
        out += ["", "Related question · " + link("ATLAS.md", r["entry"], questions[r["entry"]]["question"]), ""]
    return out


def followup_md(data, questions, obs):
    out = start(data, "IKHIS · From measurement to follow-up")
    rows = data["followup"]
    out += [data["edition"]["timing_summary"] + " One study can contribute several comparisons.", "",
            "The association link identifies the result that reports the relationship. The accompanying "
            "record can describe the larger study population. The date of detection may follow the start "
            "of illness. A temporal association alone cannot establish causation.", ""]
    for kind, description in data["edition"]["timing"].items():
        group = [r for r in rows if r["timing"] == kind]
        out += [f"## {kind} · {len(group)}", "", description, "",
                " · ".join(link("", r["id"], r["name"]) for r in group), ""]
    for r in rows:
        a, b = r["measurement"], r["clinical"]
        out += [anchor(r["id"]), f"### {md(r['name'])}", "",
                f"**{r['timing']}** · {md(obs[a]['study'])}", "",
                "**Who and when** — " + md(r["sequence"]), "",
                "**Finding** — " + md(r["finding"]), "", "**Limits** — " + md(r["limit"]), ""]
        for key in (a, b):
            o = obs[key]
            label = " · Association reported here" if r["association"] == key else ""
            out += ["- " + o["arm"] + " · " + link("EVIDENCE.md", key, o["outcome"]) + label]
        out += ["", "Questions · " + joinlinks("ATLAS.md", r["questions"], questions, "name"), ""]
    return out


def pilot_md(data, questions, obs, obs_entries):
    out = start(data, "IKHIS · Six earlier research questions")
    out += ["The [triangulation pilot](../research/pilot-v3/results/RESULTS.md) compared three "
            "reports for each of six prespecified questions. Its F codes identify pilot questions "
            "and do not correspond to the atlas family numbers. These are links to current "
            "evidence, with no additional observations counted.", "",
            "Fit concerns the pilot’s specific comparison. Linkage concerns whether the measurement "
            "and event could be related in the original analysis. Individual data may still lack "
            "clear timing or follow-up. An unpaired report can still answer a different atlas question. "
            "See the [pilot rules](../research/pilot-v3/protocol/READING.md), "
            "[earlier extractions](../research/pilot-v3/inputs/final/results.tsv) and "
            "[original linkage decisions](../research/pilot-v3/inputs/final/links.tsv).", ""]
    for r in data["pilot"]:
        key, pmid, oid = r["id"], r["pmid"], r["observation"]
        if key.endswith("a"):
            out += [f"## Pilot {key[:-1]} · {md(r['topic'])}", "", md(r["target"]), ""]
        out += [anchor(key), f"### Pilot {key} · {md(obs[oid]['outcome'])}", "",
                f"[Original PMID {pmid}](https://pubmed.ncbi.nlm.nih.gov/{pmid}/) · "
                f"Earlier access · {r['access']} · Fit · {r['fits']} · {r['linkage']}", "",
                f"**Earlier decision** · {md(r['reason'])}", "",
                f"**Current reading** · {md(r['note'])}", "",
                link("EVIDENCE.md", oid, oid) + " · " +
                joinlinks("ATLAS.md", obs_entries[oid], questions, "name"), ""]
    return out


def inventory_md(data, questions, obs):
    rows = data["history"]
    current = [h for h in rows if h["current"]]
    grouped = Counter(h["reference"]["role"] for h in rows if h["reference"])
    out = start(data, "IKHIS · From the pilot to the current observations")
    out += [f"Of {len(rows)} earlier records, {len(current)} link to observations in this edition. "
            f"The remaining {len(rows) - len(current)} supply definitions, guidance or label context. "
            "Each record has one disposition. The [earlier inventory](../research/pilot-v2/results/inventory.csv) "
            "and its [source checks](../research/pilot/verification/source-update.md) remain available.", "",
            "A link identifies the earlier item that prompted a reading. The current record can split a "
            "study into distinct outcomes, use a more appropriate source from the same trial, or change "
            "the arm assigned to a result. See each result for the current source, population and limitations. "
            "The earlier inventory adds no independent participants to the atlas.", "",
            "## Reference material", "", " · ".join(f"{k} ({v})" for k, v in sorted(grouped.items())), ""]
    for h in rows:
        ref = h["reference"]
        if not ref:
            continue
        out += [anchor(h["id"]), f"### {h['id']} · {md(h['measure'])}", "",
                f"[{ref['role']}]({h['url']}) · " +
                link("ATLAS.md", ref["entry"], questions[ref["entry"]]["name"]), "",
                md(ref["reason"]), ""]
    out += ["## Revisited records", "",
            "The left column identifies the earlier source and arm. The right column links to the current "
            "observations. A change in the arm can reflect a narrower definition of the measurement.", ""]
    for group in sorted({h["id"].split("-")[0] for h in current}):
        out += ["### " + group, "", "| Earlier record | Earlier measurement | Current observations |",
                "|---|---|---|"]
        for h in current:
            if h["id"].split("-")[0] != group:
                continue
            k = h["id"]
            refs = [link("EVIDENCE.md", oid, obs[oid]["arm"] + " · " + obs[oid]["outcome"])
                    for oid in h["current"]]
            out += [f"| {anchor(k)}[{k}]({h['url']}) · {h['arm']} | {md(h['measure'])} | "
                    + "<br>".join(refs) + " |"]
        out += [""]
    out += ["## Earlier source amendments", "",
            "These are dated checks from the pilot. Use the current ledger for subsequent readings.", ""]
    for h in rows:
        if h["amendment"]:
            out += [link("", h["id"], h["id"]) + " · " + md(h["amendment"]), ""]
    return out


def paths_md(net, nodes, links):
    roles = experiments.path_roles(net)
    markers = experiments.markers(net)
    counts = Counter(roles.values())
    out = ["", anchor("paths"), f"## {len(net['paths'])} paths through the evidence", "",
           f"Across {len(roles)} distinct steps, controlled comparisons varied an input on {counts['Input varied']} "
           f"and measured a response on {counts['Response measured']} more. A step shared by two paths counts "
           "once in these totals. Controls apply to individual comparisons. A path is a guide to reading the "
           "network and cannot establish a combined effect.", "",
           "| Path | Steps with controls | Open two results | What to look for |", "|---|---:|---|---|"]
    for p in experiments.path_readings(net):
        fid = p["id"]
        url = (f"index.html#compare/{p['first']},{p['second']}?link={p['source']}~{p['target']}"
               f"&step={fid}/{p['step']}")
        out.append(f"| [{fid} · {md(p['title'])}](index.html#network/path/{fid}) | "
                   f"{p['controlled']} of {p['total']} | [{md(p['question'])}]({url}) | {md(p['reading'])} |")
    out += ["", anchor("steps-without-a-controlled-input-or-response"), "### Steps without a controlled input or response", "",
            "A related measurement alone cannot test the step, even when it has a control. "
            "Other designs include measurements over time and comparisons between groups.", ""]
    if all(roles.values()):
        out += ["Every current step has a controlled input or response. "
                "[Check the previously open steps](EXPERIMENTAL_REVIEW.md#steps)."]
    for (a, b), role in roles.items():
        if not role:
            label = f"{nodes[a]['name']} · {links[a, b]['verb']} · {nodes[b]['name']}"
            fit = markers.get((a, b))
            reason = ("No mapped comparison" if not fit else "Related measurement only"
                      if fit == "Related readout" else f"{fit} in another design")
            out.append(f"- [{md(label)}](index.html#network/{a}~{b}) · {reason}")
    return out


def cells_md(data, obs, studies, terms):
    """Print a two-way directory while preserving each map link's direction."""
    guide = data["cell_index"]
    net = data["network"]
    comparisons, nodes = (index(net[k]) for k in ("experiments", "nodes"))
    cell_ids = [k for k in guide if k.startswith("cell.")]
    functions = [k for k in guide if k.startswith("fn.")]
    n = sum(bool(guide[k]["pairs"]) for k in functions)
    link_count = sum(len(guide[k]["pairs"]) for k in cell_ids)
    screen = [link("CELLS.md", k, terms[k]["label"]) for k in cell_ids if guide[k]["screen_only"]]
    out = start(data, "IKHIS · Cells and functions")
    out += [f"**{len(cell_ids)} cell populations and states · {len(functions)} functions · "
            f"{link_count} measured links between them**", "",
            "[Start with a cell](#cells) · [Start with a function](#functions) · "
            "[Check the controls on each link](#controls) · "
            "[Track the gaps](#gaps) · [Check replication](#replication) · "
            "[Explore the interactive map](index.html#network/cells)", "",
            "Each entry starts with one human comparison. Follow the result for its comparator, denominator, "
            "timing and uncertainty. The last column lists every cell–function link with an input varied "
            "or a response measured in a HOST comparison. A study may contribute to multiple entries. "
            "The groups are navigation aids. Cell labels can overlap.", "",
            f"All {len(cell_ids)} cell entries have at least one such link. "
            f"For {', '.join(screen)}, mapped comparisons come only from the "
            "[Human Cytokine Dictionary](CYTOKINES.md). The readout is RNA in a mixed culture. "
            "Keep its NKT label distinct from invariant NKT cells and its CD16 label distinct from "
            "monocyte subsets defined by surface proteins.", "",
            f"For {n} functions, a study links the function with a specific cell on the map. "
            f"The other {len(functions)-n} entries give a comparison at a different level. "
            "A cell can supply a signal, respond to it or be a target. A measured relationship alone "
            "cannot establish which cell caused a tissue or patient outcome.", ""]
    for section, title, keys in (("cells", "Start with a cell", cell_ids),
                                 ("functions", "Start with a function", functions)):
        out += [anchor(section), "## " + title, ""]
        groups = defaultdict(list)
        for k in keys:
            groups[guide[k]["group"]].append(k)
        for group, members in groups.items():
            out += [f"### {md(group)}", "",
                    "| Map entry | Example and comparator | What this link measures | "
                    + ("Connected functions" if section == "cells" else "Connected cells") + " |",
                    "|---|---|---|---|"]
            for k in members:
                row = guide[k]
                o = obs[row["observation"]]
                x = comparisons[row["experiment"]]
                src = studies[o["source"]]
                binding = next(b for b in x["links"] if b["source"]+"~"+b["target"] == row["pair"])
                label = f"[{md(terms[k]['label'])}](index.html#network/cells?pick={k})"
                record = link("EVIDENCE.md", o["id"], o["outcome"])
                source = link("SOURCES.md", src["id"], f"{src['author']} {src['year']}")
                partner = f"[{md(nodes[row['partner']]['name'])}](index.html#network/{row['pair']})"
                links = []
                for pair in row["pairs"]:
                    other = next(t for t in pair.split("~") if t != k)
                    links.append(f"[{md(nodes[other]['name'])}](#{other})")
                note = " · **RNA screen only**" if row["screen_only"] else ""
                out.append(f"| {anchor(k)}{label}{note} | {record} · {md(o['contrast'])} · {source} · "
                           f"{link('EXPERIMENTS.md', x['id'], x['group'])} | {partner} · {md(binding['scope'])} | "
                           + (" · ".join(links) or "No measured cell link") + " |")
            out.append("")
    audit = data["cell_evidence"]
    stats = cells.counts(data)
    route = "index.html#network/cells?view=links"
    out += [anchor("controls"), "## Controls on individual links", "",
            f"**{stats['controlled']} of {stats['total']} measured links have a control.** "
            f"[{stats['new']} gained a control]({route}&filter=New+controls) since "
            f"[v{audit['edition']}](https://github.com/nickbrazeau/ikhis/tree/{audit['commit']}/immune-atlas). "
            f"[{stats['open']} still lack one]({route}&filter=No+control). "
            f"{stats['single']} have a single report across all designs. "
            f"{stats['multiple']} have multiple controlled reports.", "",
            "Each row counts only measurements attached to this cell and function. A study can measure "
            "the response while changing a different input. A control can yield an inconclusive result. "
            "Counts are reports / study IDs. A registry and a paper can share an ID. Different IDs can "
            "include the same people. Neither count establishes replication.", ""]
    previous = audit["review"]
    version = "v" + previous["edition"].removesuffix(".0")
    out += [anchor("gaps"), "### What changed on the open links?", "",
            f"[{version}](https://github.com/nickbrazeau/ikhis/tree/{previous['commit']}/immune-atlas) "
            f"had [{stats['gaps']} links without a control]({route}&filter={version}+gaps). "
            f"[{stats['gained']} now have a controlled response]({route}&filter=New+since+{version}). "
            "A change in a related population or a different outcome cannot close a gap. "
            "Each row links the original example and a result used in the review.", "",
            "| Cell and function | Current control | Earlier example | Result checked | What the comparison establishes |",
            "|---|---|---|---|---|"]

    def title(row):
        return md(f"{nodes[row['cell']]['name']} · {nodes[row['function']]['name']}")

    def cite(oid):
        s = studies[obs[oid]["source"]]
        return link("EVIDENCE.md", oid, f"{s['author']} {s['year']}".strip())

    for pair, r in sorted(audit["links"].items(), key=lambda kv: (bool(kv[1]["role"]), title(kv[1]))):
        if not (gap := r["gap"]):
            continue
        result = gap["focus"] if r["role"] else r["example"]
        url = f"{route}&filter={version}+gaps&pick={r['cell']}&via={r['function']}&result={result}"
        label = "Related readout" if gap["fit"] == "Related readout" else "Uncontrolled"
        detail = "" if r["role"] else f" · {label}"
        out.append(f"| [{title(r)}]({url}) | {r['role'] or '**Still open**'} | {cite(gap['example'])} "
                   f"| {cite(gap['focus'])}{detail} | {md(gap['note'])} |")
    out += ["", anchor("replication"), "### Do the controlled reports agree?", "",
            f"On each of the [{stats['multiple']} links with multiple controlled reports]"
            f"({route}&filter=Multiple+controlled+reports), one result from each report represents "
            "each possible report pair. "
            f"The {stats['reviews']} comparisons use {stats['distinct']} distinct pairs of results. "
            "Some support two links. Each pair appears once below, with a link to each side-by-side view. "
            "Different pairs can reuse a report or participants. Ratings apply only to these outcomes, "
            "comparators and populations. Agreement in direction does not establish a common effect size.", ""]
    previous_label = None
    for group in cells.review_pairs(data):
        c = group[0][1]
        label = c["assessment"]
        if label != previous_label:
            out += ["", f"#### [{md(label)}]({route}&filter={quote(label)}) · {stats['assessments'][label]}", "",
                    md(audit["assessments"][label]), "",
                    "| Compare on the map | Results | What was tested | Evidence about participants |",
                    "|---|---|---|---|"]
            previous_label = label
        urls = [f"[{title(audit['links'][key])}](index.html#compare/{row['first']},{row['second']}?link={key})"
                for key, row in group]
        notes = " ".join(dict.fromkeys(md(row["note"]) for key, row in group))
        out.append(f"| {' · '.join(urls)} | {cite(c['first'])} · {cite(c['second'])} | {notes} | {md(c['sampling'])} |")
    if nearby := cells.related_pairs(data):
        out += ["", anchor("related-outcomes"), "#### Agreement on a related outcome", "",
                "These comparisons sit outside the counts above. The reports agree on a different outcome "
                "from the process shown on the link.", ""]
        for key, c in nearby:
            url = f"index.html#compare/{c['first']},{c['second']}?link={key}"
            out += [f"[{title(audit['links'][key])}]({url}) · {cite(c['first'])} · {cite(c['second'])}", "",
                    f"{md(c['note'])} {md(c['sampling'])}", ""]
    out += ["", "### All measured links by family", ""]
    groups = defaultdict(list)
    for pair, r in audit["links"].items():
        groups[guide[r["function"]]["group"]].append((pair, r))
    for group, rows in sorted(groups.items()):
        out += [f"### {md(group)}", "",
                f"| Cell and function | v{audit['edition']} | Current control | All | Controlled | Example result |",
                "|---|---|---|---|---|---|"]
        for pair, r in sorted(rows, key=lambda item: (nodes[item[1]["function"]]["name"],
                                                       nodes[item[1]["cell"]]["name"])):
            label = f"{nodes[r['cell']]['name']} · {nodes[r['function']]['name']}"
            url = f"{route}&pick={r['cell']}&via={r['function']}&result={r['example']}"
            before = (r["prior"]["role"] or "No control") if r["prior"] else "New link"
            current = r["role"] or "**No control**"
            o = obs[r["example"]]
            out.append(f"| [{md(label)}]({url}) | {before} | {current} | {len(r['reports'])} / "
                       f"{len(r['studies'])} | {len(r['controlled'])} / {len(r['controlled_studies'])} | "
                       f"{link('EVIDENCE.md', o['id'], o['outcome'])} |")
        out.append("")
    return out


def cytokines_md(data):
    sc = data["cytokines"]
    names = {n["id"]: n["name"] for n in data["network"]["nodes"]}
    profiles = {p["stimulus"]: p for p in sc["profiles"]}
    targets = Counter(r["target"] for r in sc["rna"])
    route = "index.html#network/cytokines"
    out = start(data, "Cytokines and related signals")
    out += [f"[Explore the grid]({route}) · [Find an RNA measurement]({route}?view=rna) · "
            f"[Look up a molecule]({route}?view=index) · [Outside the screen](#other-studies)", "",
            "The [49 names listed only for reference](index.html#network/cytokines?view=index&call=listed) "
            "in the blood study include 47 with other human comparisons in this atlas. "
            "Two genes remain unresolved. The [ten additional names](index.html#network/cytokines?view=index&call=other) "
            "come from separate literature. Each link leads back to the same immune network.", "",
            "In one human blood-cell screen, 53 of 90 stimuli met the authors’ strong RNA criterion "
            "in at least one of twelve populations. Eleven met it in all twelve. The other 37 stimuli "
            "met it in none. These counts describe this assay. They do not measure potency or clinical risk.", "",
            "The authors compared mixed peripheral blood mononuclear cells from 12 healthy donors with PBS "
            "controls after 24 hours. They aggregated RNA by donor, population and condition. The same donors "
            "contributed to multiple comparisons. Individual cell counts are not independent samples.", "",
            "## Ways to read the map", "",
            "- [IL-4 and IL-13](EXPERIMENTS.md#hcd-type2-similarity) had similar RNA patterns in CD14 monocytes. "
            "Across populations, IL-4 met the criterion in twelve and IL-13 in four. Breadth and similarity address different questions.",
            "- [IL-22](EXPERIMENTS.md#hcd-il22) had no strong population here. "
            "[A separate colon model](EXPERIMENTS.md#colon-signal-flux) measured epithelial signaling and permeability.",
            "- For IL-38, compare [early RNA](EXPERIMENTS.md#il38-skin-rna) and "
            "[later protein release](EXPERIMENTS.md#il38-skin-protein) in different skin-cell studies. "
            "The blood screen did not supply IL-38.",
            "- [IL-17A/F](EXPERIMENTS.md#il17af-skin-subsets) was studied as an assembled heterodimer in human keratinocytes. "
            "The blood screen supplied [IL-17A](EXPERIMENTS.md#hcd-il17) and [IL-17F](EXPERIMENTS.md#hcd-il17f) separately.",
            "- [XCL1 and XCL2](EXPERIMENTS.md#xc-calcium) triggered a calcium signal in a human cell line. "
            "The [dendritic cell study](EXPERIMENTS.md#xcl1-dendritic) measured migration after XCL1 exposure.", "",
            "## All 90 inputs", "",
            "A filled dot marks a strong Table 4 response and an open circle a result below that criterion. "
            "The total counts populations. Table 3 gives a separate unsigned score that summarizes changes "
            "in RNA abundance. The classifier comes directly from Table 4. "
            "Table 3 also includes pDCs. The authors omitted these, plasmablasts, granulocytes and innate "
            "lymphoid cells from the twelve-population analysis. The grid joins columns by name.", "",
            cytokines.DISPUTE, "",
            "The input opens its network profile and the count opens the HOST comparison. "
            "On the wall map, a single example illustrates each input. We chose a population meeting the "
            "criterion where possible. Use this complete grid to assess breadth. "
            "Study groups follow Table 2. Receptor gene annotations give context only. "
            "For example, the screen places TSLP alongside common gamma chain cytokines but lists CRLF2 and IL7R for it.", "",
            "| Input | " + " | ".join(link("DICTIONARY.md", c["term"], c["short"]) for c in sc["cells"]) +
            " | Of 12 | Group |", "|---|" + ":---:|" * 13 + "---|"]
    for k, p in profiles.items():
        dots = " | ".join("●" if v["strong"] else "○" for v in p["values"])
        count = link("EXPERIMENTS.md", p["experiment"], str(p["count"]))
        name = md(names[k]) + (" (see note)" if p["note"] else "")
        out.append(f'| [{name}]({route}?signal={k}) | {dots} | {count} | {md(p["group"])} |')
    out += ["", "## Which molecules were added or measured?", "",
            "The reference list contains 183 entries. The RNA table adds three distinct labels, C3, C5 and IL-32. "
            "The corresponding inputs were the fragments C3a and C5a and the specific isoform IL-32 beta. "
            "The authors report 3,162 RNA rows across 85 output labels. Of those rows, 925 are upregulated, "
            "416 downregulated and 1,821 assigned neither direction. Neither differs from an unreported pair. "
            "A dash below means the source has no separate entry in that role.", "",
            "Gene-level changes cannot identify release, protein processing or assembly of a multi-chain cytokine. "
            "C4A and C4B follow the gene symbols in Table 6. The source labels C4a and C4b are ambiguous about cleavage.", "",
            "Other tests count distinct HOST comparisons with the molecule at a measured endpoint or as an input. "
            "They exclude this screen, related readouts and untested links. A comparison can involve several molecules.", "",
            "| Map | Study label | Gene symbols | Table 6 row | Added | Table 8 rows | Other tests |",
            "|---|---|---|---:|---|---:|---:|"]
    for t in sc["terms"]:
        k = t["term"]
        rows = f'[{targets[k]}]({route}?view=rna&target={k})' if k in targets else "—"
        added = f'[Yes]({route}?signal={k})' if k in profiles else "—"
        n = len(sc["comparisons"][k])
        tests = f'[{n}]({route}?view=index&signal={k})' if n else "—"
        out.append(f'| [{md(names[k])}](index.html#network/{k}) | {md(t["name"])} | '
                   f'{t["genes"].replace(",", ", ")} | {t["row"]} | {added} | {rows} | {tests} |')
    out += ["", anchor("other-studies"), "## Beyond the blood screen", "",
            "The experiments below come from other publications. Where several inputs share a paper or "
            "a control group, follow the linked comparison to see the unit of analysis.", "",
            "### Names outside the preprint tables", "",
            "| Map | Gene symbols | Interpretation | HOST comparisons |", "|---|---|---|---|"]
    experiments_by_id = index(data["network"]["experiments"])
    studies, observations = index(data["studies"]), index(data["observations"])

    def studies_for(k):
        refs = []
        for key in sc["comparisons"][k]:
            x = experiments_by_id[key]
            study = studies[observations[x["results"][0]["observation"]]["source"]]
            refs.append(link("EXPERIMENTS.md", key, f'{study["author"]} {study["year"]} · {x["title"]}'))
        return " · ".join(refs)

    for t in sc["other"]:
        k = t["term"]
        out.append(f'| [{md(names[k])}](index.html#network/{k}) | {t["genes"].replace(",", ", ")} | '
                   f'{md(t["scope"])} | {studies_for(k) or "Historical name only"} |')
    out += ["", "### Studies of the 49 reference-only names", "",
            "The [two unresolved genes](" + route + "?view=index&call=gap) stay separate from related "
            "measurements. IFNA1 and IFNA13 have the same mature protein. CCL3L1 and CCL3L3 also encode "
            "identical proteins. A [separate donor comparison](EXPERIMENTS.md#ccl4l-groups) distinguishes "
            "CCL4L splice groups by their RNA fractions. It cannot resolve individual protein products. "
            "See [Hillyer et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3442264/) and "
            "[Shostakovich-Koretskaya et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2929972/).", "",
            "| Map | Gene symbols | Other HOST comparisons |", "|---|---|---|"]
    for t in sc["terms"]:
        k = t["term"]
        if k not in profiles and k not in targets:
            out.append(f'| [{md(names[k])}](index.html#network/{k}) | {t["genes"]} | '
                       f'{studies_for(k) or "No gene-specific comparison"} |')
    out += ["", anchor("source-and-reuse"), "## Source and reuse", "", sc["credit"], "",
            f'[Preprint](https://doi.org/{sc["doi"]}) · [Workbook]({sc["url"]}) · '
            f'[Source record](SOURCES.md#{sc["source"]}) · [Dataset terms, CC BY-NC 4.0]({sc["license"]})', "",
            "The authors specify separate terms for the dataset and the manuscript. The manuscript carries "
            "[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). The atlas supplies original "
            "summaries and diagrams. The workbook is external. See [verification instructions](README.md#cytokine-screen).", "",
            "Workbook SHA-256 " + chr(96) + sc["sha256"] + chr(96), ""]
    return out


def experiments_md(data, obs, studies):
    net = data["network"]
    items = net["experiments"]
    questions = index(data["entries"])
    nodes, regions = (index(net[k]) for k in ("nodes", "regions"))
    links = {(e["source"], e["target"]): e for e in net["links"]}
    outcomes = [obs[r["observation"]] for x in items for r in x["results"]]
    roles = Counter(experiments.markers(net).values())
    out = start(data, "IKHIS · Human experiments on the map")
    out += [f"**{len(items)} comparisons · {len(outcomes)} HOST results · "
            f"{len({o['source'] for o in outcomes})} source records**", "",
            "Each comparison specifies the condition and its reference. A single report can supply several "
            "measurements or comparisons. Multiple links to a measurement reuse that result. "
            "The counts do not measure independence or certainty.", "",
            "The [cytokine grid](CYTOKINES.md) shows one study with 90 stimuli compared with PBS. "
            "Threshold met means at least one of twelve populations met the authors’ RNA criterion. "
            "Below threshold means none did. Both categories describe response breadth. "
            "An individual transcript can still change in a population below this criterion.", "",
            "Read higher and lower relative to the reference. Earlier and faster refer to timing. "
            "A mixed result varies by outcome, time or subgroup. A response can be present in both groups. "
            "An undetected response or a difference that is unclear does not establish equivalence.", "",
            "**Controlled** includes parallel cell conditions, paired controls and assigned groups. "
            "Only the randomized label specifies random allocation. **Over time** uses an earlier measurement, "
            "including estimates within a single trial arm. **Group comparison** uses populations, cell subsets, "
            "sites or target systems. **Model reference** compares an observation to a calculated expectation.", "",
            "## How each comparison relates to an arrow", ""]
    for label, meaning in experiments.FITS.items():
        out += [f"- **{label}** · {meaning}"]
    out += ["", f"The chart marks {roles['Input varied']} links with a varied input and "
            f"{roles['Response measured']} further links with a measured response. "
            f"Another {roles['Related readout']} have related measurements only. A link can have several roles "
            "across studies. An unmarked link can have background references or tagged results. "
            "See [coverage by family](COVERAGE.md#experiments) for articles, registry results, null results and marked links. "
            "Follow the [guided paths](#paths) to read two results side by side. "
            "[Compare the evidence by arrow with the previous edition](EXPERIMENTAL_REVIEW.md).", "",
            "| Family | Comparisons | Controlled | HOST results |",
            "|---|---:|---:|---:|"]
    for fid, reg in sorted(regions.items()):
        xs = [x for x in items if x["family"] == fid]
        out.append(f'| {link("", fid, reg["title"])} | {len(xs)} | '
                   f'{sum(x["group"] == "Controlled" for x in xs)} | {sum(len(x["results"]) for x in xs)} |')
    out += paths_md(net, nodes, links)
    for fid, reg in sorted(regions.items()):
        out += ["", anchor(fid), f"## {fid} · {reg['title']}", ""]
        for x in (x for x in items if x["family"] == fid):
            records = [obs[r["observation"]] for r in x["results"]]
            first = records[0]
            s = studies[first["source"]]
            out += [anchor(x["id"]), "### " + md(x["title"]), "",
                    f"[Open on the network](index.html#network/experiment/{x['id']}) · "
                    f"{x['system']} · {x['group']} · {x['design']}", "",
                    f"**Condition** · {md(x['change'])}", "",
                    f"**Reference** · {md(x['reference'])}", "",
                    link("SOURCES.md", s["id"], f"{s['author']} {s['year']}") + " · " + article_address(s),
                    ""]
            out += source_notice(s)
            for r, o in zip(x["results"], records):
                out += [f"**{r['direction']}** · " + link("EVIDENCE.md", o["id"], o["outcome"]), "",
                        md(o["estimate"]) + " " + md(o["uncertainty"]), "",
                        f"- {md(o['population'])} · {md(o['compartment'])}",
                        f"- {md(o['denominator'])} · {md(o['window'])}",
                        f"- {md(o['qualification'])}",
                        f"- {md(o['access'])} · {md(o['locator'])}", ""]
                if o.get("corroboration"):
                    out += ["**Subsequent check** · " + md(o["corroboration"]), ""]
            for b in x["links"]:
                a, z = b["source"], b["target"]
                e = links[a, z]
                label = " · ".join((nodes[a]["name"], e["verb"], nodes[z]["name"]))
                out += [f"- **{b['fit']}** · [{md(label)}](index.html#network/{a}~{z}) · "
                        f"{md(b['scope'])} " + joinlinks("EVIDENCE.md", b["observations"], obs, "id")]
            if x.get("see_also"):
                out += ["", "Related questions · " + joinlinks("ATLAS.md", x["see_also"], questions, "name")]
            out += ["", link("", fid, "Back to " + reg["title"]) + " · [All experiments](EXPERIMENTS.md)", ""]
    return out


def markdown(data):
    chapters = index(data["chapters"])
    syntheses = index(data["synthesis"])
    questions, obs, studies, terms = (index(data[key]) for key in
                                     ("entries", "observations", "studies", "terms"))
    obs_entries, term_obs, term_entries, history = linked(data)
    counts = Counter(r["arm"] for r in obs.values())
    access = Counter(r["access"] for r in studies.values())
    profiles = index(data["settings"])
    by_record, by_term = setting_index(data)
    topics = index(data["topics"])
    topic_obs, topic_terms = topic_index(data)
    interventions = index(data["interventions"])
    disorders_by_term = disorder_terms(data)
    followups = index(data["followup"])
    trace_questions, trace_evidence = followup_index(data)
    contrasts = {r["observation"]: x for x in data["network"]["experiments"] for r in x["results"]}
    atlas = start(data, "IKHIS · Human immune atlas")
    atlas += [
        f"{len(questions)} questions across {len(data['families'])} families · "
        f"{len(obs)} observations · {len(studies)} source records · {len(terms)} terms", "",
        "Read each question from either side. **HOST** covers defined perturbations in "
        "people, tissues and cells. **PATHOGEN** covers clinical events during altered "
        "immunity, including detection, progression and recovery. Supporting context "
        "stays separate. Follow the measurement links to study limits and primary sources.", "",
        f"Of the {len(studies)} source records, {access['Abstract']} rely on abstracts alone. "
        "Shared study populations and repeat observations cannot count as independent replications.", "",
        "Each question highlights two results. The relationship beside them refers to that pair alone. "
        "A shared study does not establish individual follow-up. [Check the selected pairs](COVERAGE.md#pairs).", "",
        "[Explore the full diagram](index.html#network) · [Family decisions](FAMILIES.md) · "
        "[Experimental coverage by function](COVERAGE.md#functions)", "",
        "| Function | Questions |", "|---|---|"]
    for f in data["families"]:
        ids = [k for k, q in questions.items() if q["family"] == f["id"]]
        atlas.append("| " + link("", f["id"], f["id"] + " · " + f["name"]) + " | " +
                     joinlinks("", ids, questions, "name") + " |")
    atlas += ["", "## How the observations connect", ""]
    for name, note in data["edition"]["links"].items():
        atlas.append(f"- **{name}** — {note}")
    for f in data["families"]:
        atlas += ["", anchor(f["id"]), f"## {f['id']} · {f['name']}", "",
                  f"**{f['capability']}**", "", f"Keep distinct — {f['distinction']}.", ""]
        ch = chapters[f["id"]]
        worked = syntheses[f["id"]]
        worked_link = "Worked comparison · " + link("SYNTHESIS.md", f["id"], worked["title"])
        atlas += [f"[Explore {f['id']} in the network](index.html#network/region/{f['id']}) · "
                  + link("EXPERIMENTS.md", f["id"], "Experimental comparisons"), ""]
        for branch in f["branches"]:
            atlas += ["**" + md(branch["title"]) + "** · " + md(branch["reading"]), "",
                      joinlinks("DICTIONARY.md", branch["functions"], terms, "label"), ""]
        atlas += ["### " + md(ch["title"]), "", md(ch["lead"]), "", worked_link, ""]
        for section in ch["sections"]:
            atlas += ["**" + md(section["heading"]) + "**", "", md(section["text"]), "",
                      "Read the comparisons · " +
                      joinlinks("EVIDENCE.md", section["observations"], obs, "outcome"), ""]
            if section["source_limit"]:
                atlas += ["> " + md(section["source_limit"]), ""]
            if "anatomy" in section:
                atlas += ["Tissue guide · " + link("TISSUES.md", ch["id"], section["anatomy"]["place"]), ""]
        atlas += ["**Open question** — " + md(ch["open"]), "",
                  "Start here · " + link("", ch["start"], questions[ch["start"]]["name"]) +
                  " · Across families · " + link("", ch["across"], questions[ch["across"]]["name"]), ""]
        for k, q in questions.items():
            if q["family"] != f["id"]:
                continue
            atlas += [anchor(k), f"### {q['name']}", "", f"**{q['question']}**", ""]
            if q.get("scope_note"):
                atlas += [md(q["scope_note"]), ""]
            if q.get("paired_with"):
                partner = q["paired_with"]
                atlas += ["The same two featured results also appear in " +
                          link("", partner, questions[partner]["name"]) +
                          ". The surrounding studies and interpretation differ.", ""]
            for arm, field in zip(ARMS, ("host", "clinical", None)):
                matches = [i for i in q["observations"] if obs[i]["arm"] == arm]
                if field:
                    atlas += [f"**{arm}** — {q[field]}", ""]
                if matches:
                    prefix = "Supporting context" if not field else "Evidence"
                    atlas += [prefix + " · " + joinlinks("EVIDENCE.md", matches, obs, "outcome"), ""]
            r = q["focus"]
            relation = link("FOLLOWUP.md", r["trace"], r["relation"]) if r["trace"] else r["relation"]
            atlas += ["**Two results in detail** · " + relation, ""]
            for oid in (r["host"], r["clinical"]):
                row = obs[oid]
                src = studies[row["source"]]
                atlas += ["- **" + row["arm"] + "** · " + link("EVIDENCE.md", oid, row["outcome"]) +
                          " · " + link("SOURCES.md", src["id"], f"{src['author']} {src['year']}".strip()) +
                          " · " + md(row["access"])]
            atlas += ["", md(r["reading"]), "", "**What would change this reading?** " + md(r["change"]), ""]
            if q["source_limit"]:
                atlas += ["> " + md(q["source_limit"]), ""]
            if worked["entry"] == k:
                atlas += [worked_link, ""]
            examples = {contrasts[i]["id"]: contrasts[i] for i in q["observations"] if i in contrasts}
            examples.update((x["id"], x) for x in data["network"]["experiments"] if k in x.get("see_also", []))
            if examples:
                atlas += ["Related HOST comparisons · " + joinlinks("EXPERIMENTS.md", examples, examples, "title"),
                          "", "Each experiment has its own participants, reference and limits.", ""]
            common, reused = shared_labels(q, obs, studies)
            if common:
                atlas += ["Shared study labels · " + md(" · ".join(common)), ""]
            if reused:
                atlas += ["Study overlap · " + md(" · ".join(reused)), ""]
            if k in trace_questions:
                atlas += ["Follow-up · " + joinlinks("FOLLOWUP.md", trace_questions[k], followups, "name"), ""]
            atlas += [f"**{q['link']}** — {q['reading']}", "", f"**Limits** — {q['boundary']}", "",
                      "Dictionary · " + joinlinks("DICTIONARY.md", q["terms"], terms, "label"), "",
                      "Related questions · " + joinlinks("", q["related"], questions, "name"), "",
                      link("", f["id"], "Back to " + f["name"]) + " · [All questions](ATLAS.md)", ""]
    pilot = {r["observation"]: r for r in data["pilot"]}
    ledger = start(data, "IKHIS · Observation ledger")
    ledger += [" · ".join(f"{counts[a]} {a}" for a in ARMS), "",
               "The clinical context, event definition and denominator belong to the result. "
               "An abstract-only record may omit details available in the full paper. "
               "Estimates retain the order of the stated comparison.", "",
               f"[IDSA expert guidance for covered immunomodulators]({data['edition']['guidance']}) "
               "is separate from these study summaries.", ""]
    for arm in ARMS:
        ledger += [f"## {arm}", ""]
        for k, o in obs.items():
            if o["arm"] != arm:
                continue
            src = studies[o["source"]]
            ledger += [anchor(k), f"### {k} · {md(o['outcome'])}", "",
                       f"**{md(o['estimate'])}** {md(o['uncertainty'])}", "",
                       f"- {md(o['design'])} · {md(o['population'])} · {md(o['compartment'])}",
                       "- Index · " + md(" · ".join([o["setting"], *o["context"].values()])),
                       f"- Comparison — {md(o['contrast'])}", f"- Denominator — {md(o['denominator'])}",
                       f"- Window — {md(o['window'])}", f"- Limits — {md(o['qualification'])}", "",
                       link("SOURCES.md", src["id"], f"{src['author']} {src['year']}".strip()) +
                       " · " + md(o["study"]) + " · " + article_address(src, compact=True), "",
                       f"{md(o['access'])} · {md(o['locator'])}", ""]
            if o.get("corroboration"):
                ledger += ["**Subsequent check** · " + md(o["corroboration"]), ""]
            if k in contrasts:
                x = contrasts[k]
                ledger += [link("EXPERIMENTS.md", x["id"], "Experimental comparison · " + x["title"]), ""]
            ledger += source_notice(src, o["id"])
            if k in by_record:
                key = by_record[k]
                ledger += ["Clinical setting · " + link("SETTINGS.md", key, profiles[key]["name"]), ""]
            for tag, role in topic_obs[k].items():
                ledger += [link("EVENTS.md", tag, topics[tag]["name"]) + " · " + role, ""]
            if k in trace_evidence:
                ledger += ["Follow-up · " + joinlinks("FOLLOWUP.md", trace_evidence[k], followups, "name"), ""]
            if k in pilot:
                slot = pilot[k]["id"]
                ledger += [link("PILOT.md", slot, "Triangulation pilot · " + slot), ""]
            if o.get("prior"):
                ledger += [link("INVENTORY.md", o["prior"], "Earlier record · " + o["prior"]), ""]
            if obs_entries[k]:
                ledger += ["Questions · " + joinlinks("ATLAS.md", obs_entries[k], questions, "name"), ""]
            ledger += [link("MEASURES.md", k, "Measurement index and dictionary terms"), ""]
    book = start(data, "IKHIS · Dictionary")
    book += ["An entry can have a definition before it has a study in this collection. "
             "Older record identifiers link to the [inventory review](INVENTORY.md). "
             "Use the offline edition to search selected source wording and inspect those records. "
             "Earlier review headings preserve the prompts used in the first dictionary. Some name "
             "several concepts together. The reader indexes only the selected aliases as alternative names.", ""]
    book += ["## How to read the external references", "",
             "A concept link identifies the intended biological concept. A broader category "
             "includes other meanings. An example is one part of a wider term. Related processes "
             "and structures provide context. Protein records and the genes that encode them "
             "are indexed separately. None of these links asserts that a study measured the "
             "whole concept or establishes a clinical effect. A Mondo entry can cover more than one "
             "clinical setting. An RxNorm identifier names the ingredient independently of its product "
             "or administration schedule.", "",
             data["edition"]["terminology"], "",
             "Identifier and label credits · " + " · ".join(
                 f"[{r['name']}]({r['url']})" for r in data["vocabularies"]), "",
             "Release or record basis is shown with each link. Gene symbols and identifiers "
             "follow the human UniProtKB cross-references. The scope labels and comments are "
             "IKHIS interpretations. [Attribution and scope](README.md#reference-vocabularies).", ""]
    for k, t in terms.items():
        if k == "fn.limit-damage":
            book += [anchor("fn.limit-injury")]
        book += [anchor(k), f"### {md(t['label'])}", "",
                 f"*{t['type'].capitalize()} · {t['origin']}* · `{k}`", "", md(t["definition"]), ""]
        if k in data["cell_index"]:
            book += [link("CELLS.md", k, "Cells and functions") + " · "
                     f"[Explore measured links](index.html#network/cells?pick={k})", ""]
        if k in data["function_coverage"]:
            book += [f"[View this function](index.html#network/{k}) · "
                     "[Compare coverage](COVERAGE.md#functions)", ""]
        if t.get("gap"):
            case = questions[t["gap"]["question"]]
            book += ["**Open measurement** · " + md(t["gap"]["reason"]) + " " +
                     link("ATLAS.md", case["id"], case["name"]), ""]
        if t.get("measurement"):
            note = t["measurement"]
            case = questions[note["question"]]
            book += [link("EXPERIMENTS.md", note["experiment"], "What changed") + " · " +
                     md(note["reason"]) + " " + link("ATLAS.md", case["id"], case["name"]), ""]
        if k == "fn.limit-damage":
            book += ["The earlier entry `fn.limit-injury` combined this question with "
                     "[restraint of activation](#fn.limit-activation). "
                     "Each requires its own measurements.", ""]
        prior = t.get("previous", {})
        if "parent" in prior:
            book += ["Earlier family · " + md(prior["parent"]), ""]
        if "definition" in prior:
            book += ["Earlier definition · " + md(prior["definition"]), ""]
        if t["apart"]:
            book += ["**Distinguish** — " + md(t["apart"]), ""]
        if t.get("aliases"):
            book += ["Also indexed under · " + md(" · ".join(t["aliases"])), ""]
        if t.get("source_headings"):
            book += ["Earlier review headings · " + md(" · ".join(t["source_headings"])), ""]
        if t.get("wording"):
            book += ["Source wording · " + md(t["wording"]), ""]
        if t.get("parent"):
            parent = t["parent"]
            target = link("", parent, terms[parent]["label"]) if parent in terms else link("ATLAS.md", parent, parent)
            book += ["Broader concept · " + target, ""]
        if t["mappings"]:
            for r in t["mappings"]:
                text = (f"- {r['relation']} · [{r['identifier']}]({r['url']}) · {md(r['label'])} "
                        f"({md(r['basis'])}, checked {r['checked']})")
                if r["paired"]:
                    text += " · paired with " + md(r["paired"])
                book += [text + (" · " + md(r["note"]) if r["note"] else "")]
            book.append("")
        if k in interventions:
            book += ["Study comparisons · " + link("INTERVENTIONS.md", "tx-" + k, interventions[k]["group"]), ""]
        if k in topic_terms:
            dest = topic_terms[k]
            book += ["Clinical outcomes · " + link("EVENTS.md", dest, topics[dest]["name"]), ""]
        if k in disorders_by_term:
            group = disorders_by_term[k]
            book += ["IUIS 2026 · " + link("CONDITIONS.md", "dx-" + k, group["name"]), ""]
        if k in by_term:
            book += ["Clinical settings · " + joinlinks("SETTINGS.md", by_term[k], profiles, "name"), ""]
        if term_entries[k]:
            book += ["Questions · " + joinlinks("ATLAS.md", term_entries[k], questions, "name"), ""]
        if term_obs[k]:
            book += ["Evidence · " + joinlinks("EVIDENCE.md", term_obs[k], obs, "id"), ""]
        if history[k]:
            book += ["Prior inventory · " + ", ".join(link("INVENTORY.md", rs, rs) for rs in history[k]), ""]
    ledgers = {
        "CELLS.md": cells_md(data, obs, studies, terms),
        "CYTOKINES.md": cytokines_md(data),
        "EXPERIMENTS.md": experiments_md(data, obs, studies),
        "EXPERIMENTAL_REVIEW.md": experiment_review_md(data, questions, obs, studies, terms),
        "ATLAS.md": atlas, "EVIDENCE.md": ledger, "DICTIONARY.md": book,
        "MEASURES.md": measurements_md(data, obs, studies, terms),
        "TISSUES.md": tissues_md(data, questions, obs, studies, terms, term_obs),
        "SOURCES.md": sources_md(data, obs, studies),
        "INVENTORY.md": inventory_md(data, questions, obs),
        "PILOT.md": pilot_md(data, questions, obs, obs_entries),
        "FOLLOWUP.md": followup_md(data, questions, obs),
        "SYNTHESIS.md": synthesis_md(data, questions, obs, studies),
        "CONDITIONS.md": disorders_md(data, obs, terms, term_obs),
        "INTERVENTIONS.md": interventions_md(data, obs, terms, term_obs),
        "EVENTS.md": topics_md(data, questions, obs, terms, obs_entries),
        "SETTINGS.md": settings_md(data, questions, obs, terms, obs_entries),
        "CLINICAL.md": clinical_md(data, questions, obs, terms, obs_entries, term_obs),
        "VERIFICATION.md": verification_md(data, questions, obs, studies),
        "COVERAGE.md": coverage_md(data, questions, obs, studies, terms, obs_entries, term_obs, term_entries),
    }
    return {name: "\n".join(lines).rstrip() + "\n" for name, lines in ledgers.items()}


def offline(data, sheet=None):
    html = read(ROOT / "web/index.html")
    encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    scripts = ("app.js", "guides.js", "references.js", "explore.js", "experiments.js",
               "cytokines.js", "cells.js", "focus.js", "network.js", "navigation.js")
    javascript = "\n".join(read(ROOT / "web" / name) for name in scripts)
    style = "\n".join(read(ROOT / "web" / name)
                      for name in ("style.css", "network.css", "experiments.css", "cytokines.css", "cells.css"))
    for marker, body in (("STYLE", style), ("NETWORK", diagram.templates(data, sheet or diagram.poster(data))),
                         ("SCRIPT", javascript), ("CATALOG", encoded)):
        token = f"/*{marker}*/"
        require(html.count(token) == 1, f"Missing or duplicate {token}")
        html = html.replace(token, body)
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace generated editions")
    parser.add_argument("--export", type=Path, help="also write the joined JSON catalog here")
    args = parser.parse_args()
    data = validate(collection())
    sheet = diagram.poster(data)
    files = {**markdown(data), "index.html": offline(data, sheet), "network.svg": sheet,
             "overview.svg": diagram.overview_sheet(data),
             "network.graphml": immune_network.graphml(data)}
    stale = []
    for file, content in files.items():
        path = ROOT / file
        raw = content.encode("utf-8")
        if args.write:
            path.write_bytes(raw)
        elif not path.exists() or path.read_bytes() != raw:
            stale.append(file)
    if stale:
        sys.exit("Missing or outdated: " + ", ".join(stale) + ". Rebuild with --write.")
    if args.export:
        with args.export.open("x", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.write("\n")
    print("IKHIS", data["edition"]["version"], "·",
          ", ".join(f"{len(v)} {k}" for k, v in data.items() if isinstance(v, list) and k != "experiment_coverage"),
          "·", len(data["network"]["experiments"]), "experimental comparisons",
          "·", len(data["verification"]["records"]), "original observations reviewed")


if __name__ == "__main__":
    main()
