#!/usr/bin/env python3
"""Run the locked searches once and save which records PubMed returns.

  python3 -I research/pilot-v3/tools/search.py

Writes inputs/searches.tsv, one row per slot, and inputs/to-screen.tsv, one row per record and
question, then locks both. It saves record numbers only, never titles or results. It stops if the
rules are not locked, if the recall table is missing or if the searches have already been run.
"""
import argparse
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import sys
import time
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("pilot", Path(__file__).with_name("pilot.py"))
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)
require = pilot.require

URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
SETTINGS = dict(db="pubmed", retmode="json", retmax=9999)
# Published by 25 December 2026, and in PubMed by the day before, the last one fully loaded when the
# searches were settled. The second date keeps the set the same on later days. Typed into the search
# because PubMed ignores an end date sent on its own.
DATES = "1800:2026/12/25[dp] AND 1800:2026/12/24[crdt]"


def run(query):
    data = urllib.parse.urlencode(SETTINGS | {"term": f"({query}) AND {DATES}"}).encode()
    for attempt in range(4):
        time.sleep(0.5 + 3 * attempt)  # NCBI allows three requests a second
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, data), timeout=60) as reply:
                found = json.load(reply)["esearchresult"]
            break
        except (OSError, ValueError, KeyError) as problem:
            error = problem
    else:
        raise ValueError(f"PubMed did not answer: {error}")
    require("ERROR" not in found, f"PubMed rejected the query: {found.get('ERROR')}")
    require(int(found["count"]) == len(found["idlist"]), f"Got {len(found['idlist'])} of {found['count']} records")
    return found


def warnings(found):
    """Words PubMed says it could not find or ignored."""
    notes = [f"{key}: {', '.join(value)}" for part in ("errorlist", "warninglist") for key, value in found.get(part, {}).items() if value]
    return " ".join("; ".join(notes).split()) or "na"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=pilot.HOME, help="folder with protocol/ (default: this pilot)")
    root = parser.parse_args().root.resolve()
    p, inputs = pilot.protocol(root), root / "inputs"
    step = pilot.progress(p)[0]
    require("tools/search.py" in step, f"Not the time to search. Next is step {step}")
    require(not (inputs / "searches.tsv").exists() and not (inputs / "to-screen.tsv").exists(),
            "A table from an earlier search is still there. Delete inputs/searches.tsv and inputs/to-screen.tsv, then search again")
    done, runs, records = {}, [], {}
    for slot in p["slots"]:
        query = p["searches"][slot]["query"]
        if query not in done:  # two slots can share a search
            done[query] = datetime.now(timezone.utc).isoformat(timespec="seconds"), run(query)
        now, found = done[query]
        for pmid in found["idlist"]:
            records.setdefault((slot[:-1], pmid), []).append(slot)
        runs.append(dict(slot=slot, query=query, run_utc=now, hits=found["count"], read_as=" ".join(found.get("querytranslation", "na").split()), warnings=warnings(found)))
        print(f"{slot}: {found['count']} records. PubMed's warnings: {runs[-1]['warnings']}", flush=True)
    ordered = sorted(records.items(), key=lambda item: (item[0][0], int(item[0][1])))
    pilot.write_table(inputs / "to-screen.tsv", "to-screen", [dict(question=q, pmid=pmid, found_by=" ".join(slots)) for (q, pmid), slots in ordered])
    pilot.write_table(inputs / "searches.tsv", "searches", runs)
    pilot.freeze(p, "search")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as problem:
        sys.exit(f"Stopped: {problem}")
