"""Verify the dated atlas snapshot, or refresh its checksums after a reviewed rebuild."""

import argparse
import hashlib
import sys
from pathlib import Path

EDITION = Path(__file__).resolve().parents[1]
ROOT = EDITION.parent
LOCK = EDITION / "SHA256SUMS"

# The atlas reads these inherited records directly. The earlier projects keep
# their own release decisions and do not otherwise form part of this snapshot.
INHERITED = (
    "AGENTS.md",
    ".codex/agents/atlas_steward.toml",
    "research/BLUEPRINT.md",
    "research/PLAN.md",
    "research/pilot/data/term_sources.csv",
    "research/pilot/data/terms.csv",
    "research/pilot-v2/inputs/glossary.tsv",
    "research/pilot-v2/results/evidence.csv",
    "research/pilot-v2/results/inventory.csv",
    "research/pilot-v3/protocol/claims.tsv",
    "research/pilot-v3/inputs/final/results.tsv",
    "research/pilot-v3/inputs/final/links.tsv",
)
PATTERNS = ("*.md", "data/*.json", "data/*.tsv", "web/*.html", "web/*.css",
            "web/*.js", "tools/*.py", "tools/*.js")


def snapshot():
    paths = {ROOT / path for path in INHERITED}
    paths.update((ROOT / "README.md", EDITION / "index.html",
                  EDITION / "overview.svg", EDITION / "network.svg", EDITION / "network.graphml",
                  ROOT / "output/pdf/IKHIS-immune-network.pdf",
                  ROOT / "output/pdf/IKHIS-human-immune-atlas.pdf"))
    for pattern in PATTERNS:
        paths.update(p for p in EDITION.glob(pattern) if not p.name.startswith("."))
    for path in sorted(paths):
        digest = hashlib.sha256()
        with path.open("rb") as source:
            for block in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(block)
        yield f"{digest.hexdigest()}  {path.relative_to(ROOT).as_posix()}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace SHA256SUMS with current checksums")
    args = parser.parse_args()
    try:
        lines = list(snapshot())
        raw = "".join(lines).encode("utf-8")
        if args.write:
            LOCK.write_bytes(raw)
        else:
            previous = LOCK.read_bytes()
            if previous != raw:
                differing = set(previous.decode("utf-8").splitlines(keepends=True)) ^ set(lines)
                names = sorted({line.partition("  ")[2].strip() for line in differing})
                sys.exit("Atlas differs from SHA256SUMS. Check the manifest and files:\n" +
                         "\n".join(names))
    except (OSError, UnicodeError) as error:
        sys.exit(f"Cannot verify atlas snapshot: {error}")
    print(f"{'Recorded' if args.write else 'Verified'} {len(lines)} files in immune-atlas/SHA256SUMS")


if __name__ == "__main__":
    main()
