#!/usr/bin/env python3
"""Check the archived IKHIS pilot and reproduce its reader views in a temporary copy.

By default no files are changed and no local source cache is required.
--sources repeats quotation and P06 anchor searches using the local snapshots.
--write publishes generated files only after the entire build succeeds.
"""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
INPUTS = {
    "EXPECTATIONS.md": "dfc18181c27b001c86822ee20a4161bdc2324ec8cf7e3f7f79c532ba88021689",
    "data/expected_levels.csv": "1a84c034cef84587d80e4c158ef402aefb2556d3491ea21b99efaf13b01f35b1",
}
VIEWS = ("INDEX.md", "DICTIONARY.md", "data/pilot_summary.md", "data/links.csv",
         "data/sources_needed.csv", "verification/review-list.md", "figures/links.html")
REPORTS = ("data/observations.csv", "data/validation_report.json")


def require(test, message):
    if not test:
        raise ValueError(message)


def archives(root):
    expected = dict(INPUTS)
    for folder in ("drafts", "readings"):
        base = root / folder
        names = set()
        for line in (base / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            digest, name = line.split(maxsplit=1)
            require(Path(name).name == name and name not in names, f"Invalid archive name {name}")
            names.add(name)
            expected[f"{folder}/{name}"] = digest
        actual = {p.name for p in base.iterdir() if p.suffix in (".md", ".json")}
        require(names == actual and names, f"{folder} differs from its manifest")
    for name, digest in expected.items():
        require(hashlib.sha256((root / name).read_bytes()).hexdigest() == digest,
                f"{name} differs from the archive")
    print(f"Matched {len(expected) - len(INPUTS)} archived files and both expectation files.", flush=True)


def records(root, path):
    with (root / "data" / path).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ids = {r["obs_id"] for r in rows}
    require(rows and len(ids) == len(rows) and all(ids), f"{path} has missing or duplicate IDs")
    return {r["obs_id"]: r for r in rows}


def check_followup(root, sources):
    main = records(root, "observations.csv")
    updates = records(root, "source_updates.csv")
    require(updates.keys() <= main.keys(), "Unknown observation in source updates")
    for key, row in updates.items():
        require(row["url"].startswith("https://") and row["locator"] and row["finding"],
                f"{key} needs a source and finding")
    extra = records(root, "supplement/P06.observations.csv")
    page = (root / "entries/supplement/P06-early-inflammatory-coordination.md").read_text(encoding="utf-8")
    cited = set(re.findall(r"\bP06-[HPC][0-9]+\b", page))
    require(cited == extra.keys() and not cited.intersection(main), "P06 record and citation sets disagree")
    for key, row in extra.items():
        require(re.fullmatch(r"P06-[HPC][1-9]\d*", key) and all(row.values())
                and row["arm"] == {"H": "HOST", "P": "PATHOGEN", "C": "CONTEXT"}[key[4]],
                f"{key} has missing information or an invalid arm")
        name = Path(row["source_file"])
        require(not name.is_absolute() and ".." not in name.parts and name.suffix == ".txt",
                f"Invalid source path for {key}")
        if sources:
            saved = (root / ".cache" / name).read_text(encoding="utf-8")
            require(row["source_anchor"] in saved and row["pmid"] in saved,
                    f"{key} source anchor or PMID missing")
    print(f"Checked {len(updates)} source updates and {len(extra)} separate P06 records"
          + (" including local text anchors." if sources else " without source matching."), flush=True)


def run(root, *command):
    subprocess.run(command, cwd=root, check=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--sources", action="store_true", help="check against the local source cache")
    cli.add_argument("--write", action="store_true", help="publish views after a successful build")
    args = cli.parse_args()
    archives(ROOT)
    if args.sources:
        require((ROOT / ".cache/sources/manifest.json").is_file(), "Local source cache required")
    with tempfile.TemporaryDirectory(prefix="ikhis-rebuild-") as tmp:
        root = Path(tmp) / "pilot"
        shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".cache", "__pycache__", ".DS_Store"))
        if args.sources:
            (root / ".cache").symlink_to(ROOT / ".cache", target_is_directory=True)
        outputs = VIEWS + (REPORTS if args.sources else ())
        for name in outputs:
            (root / name).unlink(missing_ok=True)
            (root / name).parent.mkdir(parents=True, exist_ok=True)
        run(root, sys.executable, "-I", "tools/validate_pilot.py", ".", "--trace",
            "--write" if args.sources else "--offline")
        check_followup(root, args.sources)
        run(root, "Rscript", "--vanilla", "tools/pilot_summary.R", ".")
        run(root, "Rscript", "--vanilla", "tools/build_index.R", ".")
        run(root, sys.executable, "-I", "tools/make_links_chart.py", ".", "figures/links.html")
        changed = []
        for name in outputs:
            generated = (root / name).read_bytes()
            require(generated, f"Empty output {name}")
            if not (ROOT / name).is_file() or (ROOT / name).read_bytes() != generated:
                changed.append(name)
        if changed and not args.write:
            raise ValueError("Rebuilt files differ: " + ", ".join(changed))
        for name in changed:
            (ROOT / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / name, ROOT / name)
        print(f"Rebuilt {len(outputs)} files. Updated {len(changed)}. "
              + ("Source text checked." if args.sources else "Saved quotation results retained."))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as problem:
        sys.exit(f"Pilot check failed: {problem}")
