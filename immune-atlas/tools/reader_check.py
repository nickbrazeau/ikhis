"""Generate a self-testing local copy of the reader without altering the edition."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402


def diagnostic():
    page = build.offline(build.validate(build.collection()))
    assertion = build.read(Path(__file__).with_suffix(".js"))
    return page.replace("<body>", '<body><p role="status" id="test-report">Running reader checks…</p>').replace(
        "</body>", f"<script>\n{assertion}\n</script>\n</body>")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="unused .html path for the diagnostic edition")
    out = parser.parse_args().output
    if out.suffix.lower() != ".html":
        parser.error("Use a new HTML file for the diagnostic edition.")
    page = diagnostic()
    with out.open("x", encoding="utf-8") as fp:
        fp.write(page)
    print("Open the diagnostic edition locally. The first line displays the test result.")
    print(out.resolve())


if __name__ == "__main__":
    main()
