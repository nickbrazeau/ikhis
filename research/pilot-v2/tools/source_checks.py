"""Offline checks for the additional readings. Human interpretation stays in the ledger."""
import hashlib
import json
from pathlib import Path
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT.parent / "pilot/.cache"
# Substrings check landmarks only. An anchor is never an assessment of interpretation.
ANCHORS = {
    "P01-P6": ("sources/PMC2906693/fulltext.txt", "5% (95% CI: 0 – 12%) for sepsis death",
               "18% (95% CI: 7 – 28%)"),
    "P01-H6": ("sources/PMID1704852/abstract.txt", "approximately 50% in all patients tested"),
    "P02-P1": ("sources/PMID42897030/abstract.txt", "0.95 (95 % CI: 0.41-2.22, p = 0.907)"),
    "P02-P12": ("sources/PMC5531223/fulltext.txt", "UC phase 3 population | n=1114 | n=59",
                "0.96 (0.82 to 1.12) | 0.56"),
    "P03-P3": ("sources/PMC6533236/fulltext.txt", "122 (26.563)", "113 (14.527)", "0.55 (0.42, 0.71)"),
    "P04-H6": ("sources/PMC7336559/fulltext.txt", "1.037 (0.90–1.20) | .613",
               "did not have HZ before blood sampling", "1.34 (0.63–2.87)", "1.62 (0.47–5.58)"),
    "P05-P7": ("sources/PMID2901668/abstract.txt", "23 vs. 42", "P = 0.01"),
    "P05-P6": ("sources/URL_229a50abc046/59048.txt", "1.61 1.19 2.19", "blood culture"),
    "P06-H2": ("sources/PMC13375583/fulltext.txt", "symptomatic (n = 14) and asymptomatic (n = 4)"),
    "P06-C2": ("sources/PMC13109016/fulltext.txt", "0.68 (95% CI: 0.64-0.73"),
    "P06-P3": ("supplement/PMID21577178/abstract.txt", "Seventeen SOT recipients and 49 controls"),
}
OTHER = {
    "P03-H4": ("sources/PMC10716365/fulltext.txt", "approximately 7.5-fold"),
    "C2-O5": ("sources/PMC6312229/fulltext.txt", "1091 PLC", "1089 CTX",
              "276 (25.3%) 350 events", "86 (7.9%) 103 events"),
    "C2-O2": ("sources/PMC4732005/fulltext.txt", "350 | 2515 | 14.1",
              "adjusted for clustering of multiple episodes within participant"),
    "30131801": ("sources/PMC6090141/fulltext.txt", "ulcerative colitis (UC) [(B), n = 7]"),
    "32293299": ("pubmed-v2/PMC7158080.txt", "responders (n = 12) vs. non-responders (n = 9)",
                 "0.80 (95% CI 0.60–0.99"),
}
SCANS = {"P05-H1", "P05-P9"}
REGISTRY = {"P02-P3": "NCT02497469", "P03-H1": "NCT03389893",
            "P03-P8": "NCT03389893", "P04-H1": "NCT01610414"}
SCAN_FILE = "pubmed-v2/eijkhout.pdf"
SCAN_HASH = "2059b05cb9efef15f0671e77216113b1c64756c8db2de97ebbc05bab0f9cfc4e"


def check(test, label):
    if not test:
        raise ValueError("Source mismatch for " + label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def one(items, attribute, value):
    selected = [x for x in items if x.get(attribute) == value]
    check(len(selected) == 1, f"{attribute} {value}")
    return selected[0]


def check_registry(records):
    def pair(rows, keys, groups=("OG000", "OG001")):
        return [tuple(one(rows, "groupId", group)[k] for k in keys) for group in groups]

    def outcome(trial, title):
        measures = records[trial]["outcomeMeasuresModule"]["outcomeMeasures"]
        return one(measures, "title", title)

    def denoms(block):
        return pair(one(block["denoms"], "units", "Participants")["counts"], ["value"])

    def event(trial, kind, term, groups, drugs, expected):
        adverse = records[trial]["adverseEventsModule"]
        for group, drug in zip(groups, drugs):
            check(one(adverse["eventGroups"], "id", group)["title"].startswith(drug), term + " arm")
        values = one(adverse[kind], "term", term)["stats"]
        check(pair(values, ["numAffected", "numAtRisk"], groups) == expected, term + " people")

    for term in ("Clostridium difficile infection", "Clostridium difficile colitis"):
        event("NCT02497469", "seriousEvents", term, ("EG001", "EG000"),
              ("Vedolizumab", "Adalimumab"), [(1, 383), (0, 386)])
    event("NCT03389893", "otherEvents", "Furuncle", ("EG000", "EG001"),
          ("Dupilumab", "Placebo"), [(0, 46), (2, 26)])
    measures = records["NCT03389893"]["outcomeMeasuresModule"]["outcomeMeasures"]
    abundance = one([m for m in measures if m["type"] == "SECONDARY"], "title",
                    "Staphylococcus Aureus Abundance on Lesional Skin, Dupilumab+Open Label Extension "
                    "and Follow-Up Versus Placebo+Open Label Extension and Follow-Up")
    ratio = one(abundance["analyses"], "groupDescription", "Day 3")
    check(ratio["paramType"] == "Geometric Mean Ratio" and ratio["paramValue"] == "0.28",
          "day 3 abundance comparison")
    flow = records["NCT01610414"]["participantFlowModule"]["periods"][0]["milestones"]
    started = one(flow, "type", "STARTED")["achievements"]
    check(pair(started, ["numSubjects"], ("FG000", "FG001")) == [("922",), ("924",)], "vaccinated arms")
    tewl = outcome("NCT03389893", "Transepidermal Water Loss (TEWL) of Non-lesional and Lesional Skin, "
                   "Dupilumab+Open Label Extension and Follow-Up Versus Placebo+Open Label Extension and Follow-Up")
    check(denoms(tewl) == [("44",), ("26",)], "evaluable participants")
    visit = one(tewl["classes"], "title", "Day 42 - Lesional")
    check(pair(visit["categories"][0]["measurements"], ["value"]) == [("25.34",), ("33.33",)],
          "lesional means")
    comparison = one(tewl["analyses"], "groupDescription", "Day 42, Lesional")
    check([comparison[k] for k in ["groupIds", "paramValue", "ciLowerLimit", "ciUpperLimit", "pValue"]]
          == [["OG000", "OG001"], "-7.99", "-15.25", "-0.73", "0.032"], "lesional contrast")
    titer = outcome("NCT01610414", "Antigen-glycoprotein E (gE) Antibody Concentrations in a Sub-cohort of Subjects")
    month = one(titer["classes"], "title", "Anti-gE, Month 2")
    check(denoms(month) == [("82",), ("76",)], "month 2 cohort")
    check(pair(month["categories"][0]["measurements"], ["value", "lowerLimit", "upperLimit"])
          == [("12753.2", "7973.0", "20399.4"), ("443.8", "330.8", "595.4")], "month 2 antibody")
    efficacy = outcome("NCT01610414", "Number of Subjects With Confirmed Herpes Zoster (HZ) Episode")
    check(denoms(efficacy) == [("870",), ("851",)], "efficacy cohort")
    for block in (titer, efficacy):
        check(one(block["groups"], "id", "OG000")["title"].startswith("GSK1437173A"), "vaccine arm")
        check(one(block["groups"], "id", "OG001")["title"].startswith("Placebo"), "placebo arm")
    check(pair(efficacy["classes"][0]["categories"][0]["measurements"], ["value"])
          == [("49",), ("135",)], "zoster cases")


def registry_files():
    return {trial: "sources/" + trial + "/record.json" for trial in sorted(set(REGISTRY.values()))}


def source_mode(key):
    if key == "P02-P1":
        return "indexed journal methods, local abstract checks adjusted result"
    if key in ANCHORS:
        return "local text landmarks"
    if key in REGISTRY:
        return "local registry fields"
    if key in SCANS:
        return "scan inspected visually, checksum only"
    if key == "P04-P1":
        return "journal online, local registry checks n and cases"
    return "journal online or indexed, manual review only"


def audit_cache(manifest, pmids):
    def normalize(s):
        return " ".join(unicodedata.normalize("NFKC", s).casefold().split())

    for key, (file, *anchors) in {**ANCHORS, **OTHER}.items():
        content = normalize((CACHE / file).read_text(encoding="utf-8"))
        for anchor in anchors:
            check(normalize(anchor) in content, key + " landmark " + anchor)
    for pmid in pmids:
        first = (CACHE / f"pubmed-v2/{pmid}.txt").read_text(encoding="utf-8").splitlines()[0]
        check(first == pmid, f"PubMed {pmid}")
    check(digest(CACHE / SCAN_FILE) == SCAN_HASH, "Dutch article scan")
    data = {trial: json.loads((CACHE / file).read_text(encoding="utf-8")) for trial, file in registry_files().items()}
    check(data["NCT01610414"]["protocolSection"]["designModule"]["enrollmentInfo"]["count"] == 1877,
          "registry enrollment")
    check_registry({trial: block["resultsSection"] for trial, block in data.items()})
    required = ({x[0] for x in [*ANCHORS.values(), *OTHER.values()]} | set(registry_files().values())
                | {SCAN_FILE} | {f"pubmed-v2/{p}.txt" for p in pmids})
    check(required <= set(manifest), "missing file in source manifest")
    for name, expected in manifest.items():
        check(digest(CACHE / name) == expected, name)
    print(f"Verified {len(manifest)} local files, 11 result passages, 4 registry results, "
          "the efficacy cohort and cases, and scan identity.")
