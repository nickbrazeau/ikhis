"""Render the validated diagram on one large, searchable vector sheet."""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
from datetime import date

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import diagram  # noqa: E402

POSTER = build.ROOT.parent / "output/pdf/IKHIS-immune-network.pdf"


def render(data, converter):
    raw = diagram.poster(data).encode("utf-8")
    if (build.ROOT / "network.svg").read_bytes() != raw:
        sys.exit("Rebuild network.svg with build.py --write first.")
    days = (date.fromisoformat(data["edition"]["date"]) - date(1970, 1, 1)).days
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(days * 86400))
    return subprocess.run([converter, "--format=pdf"], input=raw, stdout=subprocess.PIPE,
                          check=True, env=env).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="replace the vector sheet")
    mode.add_argument("--check", action="store_true", help="compare a new rendering with the saved file")
    parser.add_argument("--converter", default=shutil.which("rsvg-convert"),
                        help="path to rsvg-convert from librsvg")
    args = parser.parse_args()
    if not args.converter:
        parser.error("Install librsvg or set --converter /path/to/rsvg-convert")
    pdf = render(build.validate(build.collection()), args.converter)
    if not pdf.startswith(b"%PDF-") or b"/Subtype /Image" in pdf:
        sys.exit("The poster did not render as a vector PDF.")
    if args.write:
        POSTER.parent.mkdir(parents=True, exist_ok=True)
        POSTER.write_bytes(pdf)
    elif not POSTER.exists() or POSTER.read_bytes() != pdf:
        sys.exit("Rendering differs. Check the input, renderer version and installed fonts.")
    print("Wrote" if args.write else "Verified", POSTER.name, hashlib.sha256(pdf).hexdigest())


if __name__ == "__main__":
    main()
