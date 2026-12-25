#!/usr/bin/env python3
"""Mechanical checks on the IKHIS pilot.

    python -I validate_pilot.py PILOT_DIR [--write | --offline] [--trace]

Checks
  1. Every observation record has the fields of METHOD.md section 6.
  2. Observation ids are unique and carry their file's prefix.
  3. Every entry has the template's front matter and sections, and every
     observation id cited in the prose exists (and the reverse).
  4. Every verbatim quote is looked up in the cached source snapshots:
       exact      each passage occurs in one rendering of the stated source
                  after whitespace and CD superscript markup normalization
       elsewhere  the quote occurs, but in a snapshot of another source
       numbers    not found as a string, but every number in it occurs in
                  a snapshot of the stated source (typical for table rows)
       missing    neither
       no-snapshot  the stated source has no snapshot in the cache
  5. Quoted dictionary phrases must match a cited source file directly.
  6. Observation quotes are 40 words at most, and the two check bundles cite every
     observation record they own.
  7. Counts prose sentences that state a result number (a decimal, a
     percentage, "a of b", "a vs b") with no observation id in the same
     sentence. --trace lists them. Sections from "Expert assessment" on are
     skipped, because they cite pages and searches.
With --write, publish the CSV and JSON report only after the checks pass.
--offline checks the structure and saved CSV fields without consulting the
local cache or replacing the saved source-check results.

A pass here means the text is traceable. It does not mean the reading is right.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import pathlib
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

FIELDS = [
    "obs_id", "arm", "design", "study_family", "source", "access", "locator", "population", "n",
    "perturbation_or_immune_state", "comparator", "measurement_or_case_definition", "timing",
    "result", "uncertainty", "quote", "limits", "verification",
]
SOURCE_FIELDS = ["citation", "pmid", "pmcid", "doi", "registry_id"]
ARMS = {"HOST", "PATHOGEN", "CONTEXT"}
VERIFICATION = ("unverified", "confirmed", "corrected", "disputed", "unverifiable")
SECTIONS = [
    "## Bottom line", "## The function", "## HOST", "## PATHOGEN", "### Specificity signature",
    "## INTEGRATION", "## Contrary or complicating evidence", "## Expert assessment", "## Study families",
    "## Dictionary terms raised", "## Open questions and pending checks", "## Audit trail",
]
FRONT = ["id", "title", "function", "family", "setting", "start_arm", "linkage", "link_summary", "status", "date"]
OBS_REF = re.compile(r"\b([A-Z]\d{1,2}-[A-Z]{0,2}\d{1,2}[a-z]?)\b")
# A number that is almost always a reported result: a decimal, a percentage, or "a of b" / "a vs b".
RESULT_NUM = re.compile(r"\d+\.\d+|\d+(?:\.\d+)?\s?%|\b\d+ (?:of|vs|versus) \d+\b")
TRACED_UNTIL = "\n## Expert assessment"  # sections after this cite pages and searches, not observations


def untraced_sentences(text: str) -> list[str]:
    """Prose sentences that state a result number without an observation ID in the same sentence."""
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S).split(TRACED_UNTIL)[0]
    out = []
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith(("|", "#", ">")):
            continue
        for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z\[(\"“*])", line):
            if RESULT_NUM.search(sentence) and not OBS_REF.search(sentence):
                out.append(sentence)
    return out


def norm(text: str) -> str:
    # Preserve case, punctuation, inequalities, signs, units and word boundaries.
    # Keep a printed hyphen across a PDF line break (e.g. time-\nlimited).
    text = re.sub(r"(?<=[a-z])-\n\s*(?=[a-z])", "-", text or "")
    # In JATS exports CD14^+ and CD14+ express the same superscript marker.
    text = re.sub(r"(CD[0-9]+)\^\+", r"\1+", unicodedata.normalize("NFC", text or ""))
    return " ".join(text.split())


def numbers(text: str) -> list[str]:
    text = unicodedata.normalize("NFKC", text or "").replace(",", "")
    return re.findall(r"\d+(?:\.\d+)?", text)


def load_snapshots(cache: pathlib.Path) -> dict[str, dict]:
    snaps: dict[str, dict] = {}
    for path in sorted(cache.rglob("*.txt")):
        raw = path.read_text(encoding="utf-8", errors="ignore")
        key = path.parent.name if path.parent.name != "idsa" else "IDSA:" + path.stem
        entry = snaps.setdefault(key, {"texts": [], "nums": set(), "paths": []})
        entry["texts"].append(norm(raw))
        entry["nums"].update(numbers(raw))
        entry["paths"].append(str(path))
    # The unrendered ESM table is inside an archived DOCX. Read the text
    # in place so downloaded files and the original article remain unchanged.
    extra = cache / "sources/URL_2ba9704dd39f/supplementaryFiles"
    if extra.exists():
        with zipfile.ZipFile(extra) as archive:
            raw = archive.read("40257_2019_445_MOESM2_ESM.docx")
        with zipfile.ZipFile(io.BytesIO(raw)) as document:
            doc = ET.fromstring(document.read("word/document.xml"))
        cells = [norm("".join(x.itertext())) for x in doc.findall(".//{*}tbl")[1].findall(".//{*}tc")]
        snaps["PMC6533236-ESM-E2"] = {"texts": cells, "nums": set(), "paths": [str(extra)]}
    return snaps


def stated_keys(obs: dict, manifest: dict) -> set[str]:
    src = obs.get("source") or {}
    keys: set[str] = set()
    pmid = re.sub(r"\D", "", str(src.get("pmid") or ""))
    pmcid = str(src.get("pmcid") or "").upper().strip()
    reg = str(src.get("registry_id") or "").upper()
    if pmid:
        keys.add("PMID" + pmid)
    if pmcid:
        keys.add(pmcid if pmcid.startswith("PMC") else "PMC" + pmcid)
    keys.update(re.findall(r"NCT\d{8}", reg))
    blob = json.dumps(src).lower() + " " + str(obs.get("locator", "")).lower() + " " + str(obs.get("access", "")).lower()
    if "idsa" in blob:
        for name in ("introduction", "viral", "fungal", "mycobacterial"):
            if name in blob:
                keys.update(k for k in manifest if k.startswith("IDSA:") and name in k)
        if not any(k.startswith("IDSA:") for k in keys):
            keys.update(k for k in manifest if k.startswith("IDSA:"))
    # Opaque download URLs for the WHO handle and two journal PDFs.
    # Require an identifier or an exact URL rather than a shared domain.
    if "10665/376612" in blob:
        keys.add("URL_41b03194eb08")
    journal_urls = {"15642668": "URL_bdcd3725b83d", "29519862": "URL_229a50abc046"}
    if pmid in journal_urls:
        keys.add(journal_urls[pmid])
    set_ids = re.findall(r"\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b", blob)
    for key, rec in manifest.items():
        if rec.get("pmid") and "PMID" + str(rec["pmid"]) in keys:
            keys.add(key)
        if rec.get("pmcid") and str(rec["pmcid"]).upper() in keys:
            keys.add(key)
        url = str(rec.get("url") or "")
        if rec.get("kind") == "url" and url and not key.startswith("IDSA:"):
            if url.lower() in blob or any(uid in url.lower() for uid in set_ids):
                keys.add(pathlib.Path(rec.get("raw_path", "")).parent.name)
    return keys


def passage_in(quote: str, text: str) -> bool:
    """A literal fragment must not split a word or a signed/decimal number."""
    if not quote:
        return False
    start = text.find(quote)
    while start >= 0:
        end = start + len(quote)
        left = text[start - 1] if start else ""
        right = text[end:end + 1]
        cut_left = quote[0].isalnum() and left.isalnum()
        cut_right = quote[-1].isalnum() and right.isalnum()
        if quote[0].isdigit() and left:
            cut_left |= left in ".-+−" or (left == "," and start > 1 and text[start - 2].isdigit())
        if quote[-1].isdigit() and right:
            cut_right |= right in ".," and text[end + 1:end + 2].isdigit()
        if not cut_left and not cut_right:
            return True
        start = text.find(quote, start + 1)
    return False


def check_quote(obs: dict, snaps: dict, manifest: dict) -> tuple[str, str]:
    quote = obs.get("quote") or ""
    if len(norm(quote)) < 8:
        return "missing", "no usable quote"
    keys = stated_keys(obs, manifest)
    have = sorted(keys & snaps.keys())
    target = norm(quote)
    hits = [k for k, s in snaps.items() if any(passage_in(target, t) for t in s["texts"])]
    if any(k in keys for k in hits):
        return "exact", ",".join(k for k in hits if k in keys)
    # A quote may join passages with [...]: every passage must then be found in one stated snapshot.
    parts = [norm(x) for x in re.split(r"\[\s*(?:\.\.\.|…)\s*\]", quote)]
    if len(parts) > 1 and all(parts):
        whole = [k for k in have if any(all(passage_in(x, text) for x in parts) for text in snaps[k]["texts"])]
        if whole:
            return "exact", ",".join(whole) + " (joined passages)"
    if hits:
        return "elsewhere", ",".join(hits[:4])
    if not have:
        return "no-snapshot", ",".join(sorted(keys)) or "no source id"
    nums = numbers(quote)
    if nums and any(all(n in snaps[k]["nums"] for n in nums) for k in have):
        return "numbers", ",".join(have)
    return "missing", ",".join(have)


def check_wordings(pilot, records, snaps, manifest, problems):
    """Locate quotations in the cited primary text, including separately named sources."""
    matched = {}
    inputs = {}
    with (pilot / "data/terms.csv").open(newline="", encoding="utf-8") as f:
        for term in csv.DictReader(f):
            tid = term["term_id"]
            if term["source_wording"]:
                inputs[tid] = term["source_wording"]
            for v, variant in enumerate(term["source_wording"].split(" | "), 1):
                ids = set(OBS_REF.findall(variant))
                if not ids <= records.keys():
                    problems.append(f"{tid}: unknown wording citation {sorted(ids - records.keys())}")
                    continue
                if variant.count('"') % 2:
                    problems.append(f"{tid}: unmatched double quote in source wording")
                if not snaps:
                    continue
                cited = [records[i] for i in ids]
                keys = set().union(*(stated_keys(r, manifest) for r in cited))
                if "WHO malaria terminology" in variant:
                    keys = {"URL_add1b708dbb8"}
                if tid == "da.idsa-theoretical-risk":
                    keys = {"URL_06b0deb2909a"}
                if "WHO web page on asymptomatic TB" in variant:
                    keys = {"URL_b02ba6d15320"}
                if "P03-P5" in ids and "ESM Table E2" in variant:
                    keys = {"PMC6533236-ESM-E2"}
                for n, quote in enumerate(re.findall(r'"([^"]+)"', variant), 1):
                    q = norm(quote)
                    found = sorted(k for k in keys & snaps.keys()
                                   if any(passage_in(q, t) for t in snaps[k]["texts"]))
                    if found:
                        matched[f"{tid}/{v}/{n}"] = found
                    else:
                        problems.append(f"{tid}: cannot trace quoted wording {quote!r}")
    digest = hashlib.sha256(json.dumps(inputs, sort_keys=True).encode("utf-8")).hexdigest()
    return matched, digest


def front_matter(text: str) -> dict:
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    data = {}
    if match:
        for line in match.group(1).splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                data[key.strip()] = value.split("#", 1)[0].strip()
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot", type=pathlib.Path, nargs="?", default=pathlib.Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--offline", action="store_true")
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    pilot = args.pilot.resolve()
    cache = pilot / ".cache"
    manifest_path = cache / "sources" / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if not args.offline and manifest_path.exists() else {}
    snaps = load_snapshots(cache) if not args.offline and cache.exists() else {}
    if not args.offline and not snaps:
        parser.error("no local source snapshots. Use --offline for structural checks only")
    problems: list[str] = []
    rows: list[dict] = []
    all_ids: dict[str, str] = {}
    by_id = {}
    for path in sorted((pilot / "data").glob("*.observations.json")):
        prefix = path.name.split(".")[0]
        try:
            records = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            problems.append(f"{path.name}: invalid JSON ({err})")
            continue
        if not isinstance(records, list):
            problems.append(f"{path.name}: top level is not an array")
            continue
        for obs in records:
            if not isinstance(obs, dict):
                problems.append(f"{path.name}: record is not an object")
                continue
            oid = str(obs.get("obs_id", "?"))
            for field in FIELDS:
                if field not in obs:
                    problems.append(f"{oid}: missing field {field}")
            src = obs.get("source") if isinstance(obs.get("source"), dict) else {}
            for field in SOURCE_FIELDS:
                if field not in src:
                    problems.append(f"{oid}: source.{field} missing")
            pattern = (rf"{prefix}[1-3]-O[1-9]\d*" if prefix in ("H", "C")
                       else rf"{prefix}-[HPC][1-9]\d*")
            if not re.fullmatch(pattern, oid):
                problems.append(f"{path.name}: invalid observation id {oid}")
            if oid in all_ids:
                problems.append(f"{oid}: duplicate id (also in {all_ids[oid]})")
            all_ids[oid] = path.name
            by_id[oid] = obs
            if obs.get("arm") not in ARMS:
                problems.append(f"{oid}: arm is {obs.get('arm')!r}")
            elif prefix not in ("H", "C") and not oid.startswith(prefix + "-" + obs["arm"][0]):
                problems.append(f"{oid}: arm differs from id")
            if re.split(r"[ :(]", str(obs.get("verification", "")), maxsplit=1)[0] not in VERIFICATION:
                problems.append(f"{oid}: verification is {obs.get('verification')!r}")
            for field in ("locator", "result", "study_family", "access", "quote"):
                if not str(obs.get(field) or "").strip():
                    problems.append(f"{oid}: empty {field}")
            if len(str(obs.get("quote", "")).split()) > 40:
                problems.append(f"{oid}: quote is longer than 40 words")
            status, where = ("not checked", "") if args.offline else check_quote(obs, snaps, manifest)
            rows.append({
                "file": prefix, "obs_id": oid, "arm": obs.get("arm", ""), "design": obs.get("design", ""),
                "study_family": obs.get("study_family", ""), "citation": src.get("citation", ""),
                "pmid": src.get("pmid", ""), "pmcid": src.get("pmcid", ""), "doi": src.get("doi", ""),
                "registry_id": src.get("registry_id", ""), "access": obs.get("access", ""),
                "locator": obs.get("locator", ""), "population": obs.get("population", ""), "n": obs.get("n", ""),
                "perturbation_or_immune_state": obs.get("perturbation_or_immune_state", ""),
                "comparator": obs.get("comparator", ""),
                "measurement_or_case_definition": obs.get("measurement_or_case_definition", ""),
                "timing": obs.get("timing", ""), "result": obs.get("result", ""),
                "uncertainty": obs.get("uncertainty", ""), "quote": obs.get("quote", ""),
                "limits": obs.get("limits", ""), "verification": obs.get("verification", ""),
                "quote_check": status, "quote_found_in": where,
            })
    wording_sources, wording_digest = check_wordings(pilot, by_id, snaps, manifest, problems)
    if not args.offline:
        print(f"quoted dictionary strings located in sources: {len(wording_sources)}")
    entry_report = []
    for path in sorted((pilot / "entries").glob("P*.md")):
        text = path.read_text(encoding="utf-8")
        fm = front_matter(text)
        for key in FRONT:
            if not fm.get(key):
                problems.append(f"{path.name}: front matter lacks {key}")
        last = -1
        for section in SECTIONS:
            pos = text.find("\n" + section)
            if pos < 0:
                problems.append(f"{path.name}: section missing: {section}")
            elif pos < last:
                problems.append(f"{path.name}: section out of order: {section}")
            else:
                last = pos
        eid = fm.get("id", path.name[:3])
        if eid != path.name.split("-")[0] or not any(i.startswith(eid + "-") for i in all_ids):
            problems.append(f"{path.name}: no matching records or incorrect entry id")
        cited = {m for m in OBS_REF.findall(text) if m.startswith(eid + "-")}
        known = {i for i in all_ids if i.startswith(eid + "-")}
        for oid in sorted(cited - known):
            problems.append(f"{path.name}: cites {oid}, which has no observation record")
        for oid in sorted(known - cited):
            problems.append(f"{path.name}: observation {oid} is never cited in the entry")
        body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
        prose = [ln for ln in body.splitlines() if ln.strip() and not ln.lstrip().startswith(("|", "#"))]
        entry_report.append({
            "entry": eid, "file": path.name, "linkage": fm.get("linkage", ""), "status": fm.get("status", ""),
            "observations": len(known), "cited": len(cited & known),
            "prose_words": sum(len(ln.split()) for ln in prose),
            "untraced": untraced_sentences(text),
        })
    for path in sorted((pilot / "checks").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        letter = "H" if path.name.startswith("host") else "C"
        own = re.compile(rf"^{letter}\d{{1,2}}-")
        cited = {m for m in OBS_REF.findall(text) if own.match(m)}
        known = {i for i in all_ids if own.match(i)}
        for oid in sorted(cited - known):
            problems.append(f"{path.name}: cites {oid}, which has no observation record")
        for oid in sorted(known - cited):
            problems.append(f"{path.name}: observation {oid} is never cited in the bundle")
        prose = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith(("|", "#"))]
        entry_report.append({
            "entry": letter, "file": path.name, "linkage": "n/a", "status": "check bundle",
            "observations": len(known), "cited": len(cited & known),
            "prose_words": sum(len(ln.split()) for ln in prose),
            "untraced": [],
        })
    files = [r["entry"] for r in entry_report]
    if not rows or len(files) != len(set(files)) or set(files) != {r["file"] for r in rows}:
        problems.append("entries, bundles and observation files must correspond one to one")
    if args.offline:
        with (pilot / "data/observations.csv").open(newline="", encoding="utf-8") as handle:
            saved = list(csv.DictReader(handle))
        def fields(record):
            return {k: str(v) for k, v in record.items() if k not in ("quote_check", "quote_found_in")}
        if list(map(fields, saved)) != list(map(fields, rows)):
            problems.append("saved observations.csv differs from observation JSON")
        if any(r.get("quote_check") != "exact" or not r.get("quote_found_in") for r in saved):
            problems.append("saved source checks missing or incomplete")
        report = json.loads((pilot / "data/validation_report.json").read_text(encoding="utf-8"))
        if (report.get("dictionary_input_sha256") != wording_digest
                or report.get("dictionary_quotes") != len(report.get("dictionary_sources", {}))):
            problems.append("dictionary source wording differs from saved checks")
        if (report.get("observations") != len(saved) or report.get("quote_check") != {"exact": len(saved)}
                or report.get("weak_quotes") or report.get("problems") or report.get("entries") != entry_report):
            problems.append("stale validation_report.json. Rebuild with local sources")
    tally: dict[str, int] = {}
    for row in rows:
        tally[row["quote_check"]] = tally.get(row["quote_check"], 0) + 1
    verif: dict[str, int] = {}
    for row in rows:
        key = re.split(r"[ :(]", str(row["verification"]), maxsplit=1)[0]
        verif[key] = verif.get(key, 0) + 1
    print(f"observations: {len(rows)} in {len({r['file'] for r in rows})} files | quote check: {tally} | verification: {verif}")
    for item in entry_report:
        print(f"  {item['entry']}: linkage {item['linkage']:<6} status {item['status']:<28} obs {item['observations']:>2} cited {item['cited']:>2} prose words {item['prose_words']}")
    by_file: dict[str, dict[str, int]] = {}
    for row in rows:
        key = re.split(r"[ :(]", str(row["verification"]), maxsplit=1)[0]
        by_file.setdefault(row["file"], {}).setdefault(key, 0)
        by_file[row["file"]][key] += 1
    if args.offline and (report.get("verification") != verif or report.get("verification_by_file") != by_file):
        problems.append("saved verdict counts disagree with observations")
    for name, counts in sorted(by_file.items()):
        print(f"  {name}: verification {counts}")
    for item in entry_report:
        if item["untraced"]:
            print(f"  {item['entry']}: {len(item['untraced'])} prose sentence(s) state a result number without an observation ID")
            if args.trace:
                for sentence in item["untraced"]:
                    print(f"      · {sentence[:220]}")
    weak = [r for r in rows if r["quote_check"] in ("missing", "elsewhere", "numbers", "no-snapshot")]
    for row in weak:
        print(f"  QUOTE {row['quote_check']:<9} {row['obs_id']:<10} stated source snapshots: {row['quote_found_in']} | {row['quote'][:110]!r}")
    print(f"problems: {len(problems)}")
    for line in problems:
        print("  - " + line)
    if problems or weak or any(r["untraced"] for r in entry_report):
        return 1
    if args.write:
        out = pilot / "data" / "observations.csv"
        with out.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else ["obs_id"])
            writer.writeheader()
            writer.writerows(rows)
        report = {"observations": len(rows), "quote_check": tally, "dictionary_quotes": len(wording_sources),
                  "dictionary_sources": wording_sources, "dictionary_input_sha256": wording_digest,
                  "verification": verif,
                  "verification_by_file": by_file,
                  "entries": entry_report, "problems": problems,
                  "weak_quotes": [{k: r[k] for k in ("obs_id", "quote_check", "quote_found_in", "quote")} for r in weak]}
        (pilot / "data" / "validation_report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
        print(f"wrote {out} and validation_report.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
