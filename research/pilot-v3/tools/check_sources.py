#!/usr/bin/env python3
"""Describe overlap with older pilots and check snapshot coverage without changing selection."""

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pilot

FILES = {"PMID": {"source.xml", "abstract.txt"}, "PMC": {"source.xml", "fulltext.txt"},
         "NCT": {"record.json", "record.txt"}}


def earlier_pmids(research):
    ids = set()
    for name in ("pilot/data/observations.csv", "pilot/data/supplement/P06.observations.csv",
                 "pilot-v2/inputs/supplement.tsv"):
        with (research / name).open(encoding="utf-8-sig", newline="") as f:
            rows = csv.DictReader(f, delimiter="\t" if name.endswith(".tsv") else ",")
            ids.update(row["pmid"] for row in rows if row["pmid"])
    for run in json.loads((research / "pilot-v2/inputs/search.json").read_text(encoding="utf-8")):
        ids.update(run["screened_ids"])
    pilot.require(all(re.fullmatch("[0-9]+", i) for i in ids), "Check the earlier pilot IDs")
    return ids


def snapshots(root, current, verify):
    """The digest list is public. Raw responses and their text stay in the local cache."""
    files = defaultdict(set)
    lines = (root / "inputs/snapshots.sha256").read_text(encoding="ascii").splitlines()
    for line in lines:
        match = re.fullmatch(r"([a-f0-9]{64})  \.cache/(PMID|PMC|NCT)([0-9]+)/([a-z.]+)", line)
        pilot.require(match, f"Invalid digest entry {line!r}")
        digest, kind, number, leaf = match.groups()
        group = files[kind, number]
        pilot.require(leaf in FILES[kind] and leaf not in group, f"Unexpected file for {kind}{number}: {leaf}")
        group.add(leaf)
        if verify:
            path = root / ".cache" / (kind + number) / leaf
            pilot.require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Changed snapshot {path}")
    for (kind, number), group in files.items():
        pilot.require(group == FILES[kind], f"Incomplete snapshot for {kind}{number}")
    missing = current - {number for kind, number in files if kind == "PMID"}
    pilot.require(not missing, f"Missing PubMed snapshots for {sorted(missing)}")
    return Counter(kind for kind, _ in files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", action="store_true", help="also verify local files against the saved SHA-256 digests")
    args = parser.parse_args()
    p = pilot.protocol(pilot.HOME)
    pilot.require(pilot.frozen(p, "search"), "The search has not been frozen")
    _, listed = pilot.check_searches(p)
    current = {number for _, number in listed}
    prior = earlier_pmids(pilot.HOME.parent)
    overlap = current & prior
    print(f"{len(current)} retrieved PMIDs, {len(prior)} earlier PMIDs, {len(overlap)} in both.")
    if overlap:
        print("Shared PMIDs:", ", ".join(sorted(overlap)))
    print("This compares reports by ID. Different reports can still share participants.")
    counts = snapshots(pilot.HOME, current, args.cache)
    print("Verified local snapshots" if args.cache else "Checked the digest list only", dict(counts))


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError) as error:
        sys.exit(f"Stopped: {error}")
