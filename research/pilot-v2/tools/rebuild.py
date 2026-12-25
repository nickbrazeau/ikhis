#!/usr/bin/env python3
"""Recompute the six-question pilot without network access. Default is read-only."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis import ROOT, arithmetic, build, hashes, require
from reports import report_files
from source_checks import audit_cache


def outputs(data):
    files = report_files(data, arithmetic(data))
    payload = {name: text.encode("utf-8") for name, text in files.items()}
    manifest = "".join(f"{hashlib.sha256(raw).hexdigest()}  {name}\n"
                       for name, raw in sorted(payload.items()))
    payload["SHA256SUMS"] = manifest.encode("utf-8")
    return payload


def reconcile(payload, write=False):
    results = ROOT / "results"
    changed = [k for k, v in payload.items()
               if not (results / k).is_file() or (results / k).read_bytes() != v]
    if write:
        results.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=results) as stage:
            for name in changed:
                (Path(stage)/name).write_bytes(payload[name])
            for name in changed:
                (Path(stage)/name).replace(results/name)
    else:
        require(not changed, "Stale or missing views " + ", ".join(changed) + ". Regenerate with --write.")
    print(f"{len(payload)} outputs checked. {len(changed)} updated.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true", help="repeat baseline and new local source checks")
    parser.add_argument("--write", action="store_true", help="update only the generated files in results")
    args = parser.parse_args()
    data = build()
    payload = outputs(data)
    if args.sources:
        subprocess.run([sys.executable, "-I", str(ROOT.parent / "pilot/tools/rebuild.py"), "--sources"],
                       check=True)
        audit_cache(hashes("inputs/cache.sha256"), [r["pmid"] for r in data["screening"]])
    reconcile(payload, args.write)
    stats = data["metrics"]
    print(f"{stats['n']} comparisons from {stats['empirical']} results, "
          f"{stats['proposals']} prior proposals, {stats['total_records']} observations.")
    print(f"Decision = {stats['decision']}. Clinical assessment = {stats['checks']['clinical']}.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as err:
        sys.exit(str(err))
