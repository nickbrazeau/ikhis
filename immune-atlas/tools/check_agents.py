"""Verify the ingredient concordance against a local copy of Supplementary Table 2."""

import argparse
import hashlib
import io
import runpy
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

build = runpy.run_path(str(Path(__file__).with_name("build.py")))


def name_rows(raw):
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(io.BytesIO(raw)) as book:
        strings = ET.fromstring(book.read("xl/sharedStrings.xml"))
        shared = ["".join(t.text or "" for t in s.iter(ns + "t")) for s in strings]
        sheet = ET.fromstring(book.read("xl/worksheets/sheet1.xml"))
        for cell in sheet.iter(ns + "c"):
            address = cell.attrib["r"]
            if not address.startswith("B") or not address[1:].isdigit() or int(address[1:]) < 4:
                continue
            value = cell.findtext(ns + "v")
            if value:
                name = shared[int(value)] if cell.get("t") == "s" else value
                yield unicodedata.normalize("NFKC", name.strip()).casefold(), int(address[1:])


def check(raw, data):
    scope = data["edition"]["agents"]
    require = build["require"]
    require(hashlib.sha256(raw).hexdigest() == scope["sha256"], "Reference workbook changed")
    rows = list(name_rows(raw))
    names = dict(rows)
    require(len(names) == len(rows) == scope["count"], "Check the source name column")
    terms = build["index"](data["terms"])
    for item in data["interventions"]:
        expected = names.get(build["agent_name"](terms[item["id"]]))
        require(item.get("reference_row") == expected, f"Reference mismatch for {item['id']}")
    return len(build["agent_matches"](data)), len(names)


if __name__ == "__main__":
    atlas = build["collection"]()
    parser = argparse.ArgumentParser(description=__doc__, epilog=atlas["edition"]["agents"]["url"])
    parser.add_argument("workbook", type=Path)
    matched, total = check(parser.parse_args().workbook.read_bytes(), atlas)
    print(f"Verified {matched} distinct agent matches across {total} source names.")
