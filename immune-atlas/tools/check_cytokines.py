"""Verify the local factual extracts against an unmodified supplementary workbook.

The normal build remains offline and uses only the standard library. This
optional check takes a local file and requires openpyxl. It writes nothing.
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cytokines as cy  # noqa: E402


def rounded(x):
    cy.check(type(x) in (float, int), f"expected a number, found {x!r}")
    return float(f"{x:.6g}")


def verify(path):
    import openpyxl

    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    cy.check(digest.hexdigest() == cy.DIGEST, "workbook changed. Review the source version before updating.")
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        def rows(sheet):
            return [r for r in book[sheet].iter_rows(values_only=True) if r[0] is not None]

        screen = cy.collection()
        terms = {r["term"]: r for r in screen["terms"]}
        cells = {c["term"]: c["label"] for c in screen["cells"]}
        ref = rows("6.all_cytokines")
        for i, r in enumerate(ref[1:], 2):
            t = screen["terms"][i-2]
            cy.check((str(i), *r[:1], r[1].strip().replace(", ", ","), *r[2:4]) ==
                     tuple(t[k] for k in ("row", "name", "genes", "group", "subgroup")), f"Table 6 row {i}")
        conditions = rows("2.cytokine_screen")
        magnitudes = rows("3.response_magnitudes")
        flags = rows("4.strong_impact")
        cy.check(len(conditions) == len(magnitudes) == len(flags) == len(screen["profiles"]) + 1 == 91
                 and len(ref) == 184, "unexpected sheet length")
        cy.check(set(filter(None, flags[0][1:])) == set(cells.values()) and
                 set(filter(None, magnitudes[0][1:])) == set(cells.values()) | {"pDC"}, "population mismatch")
        for s in screen["profiles"]:
            i = s["row"]
            t = terms[s["stimulus"]]
            cy.check(conditions[i-1][:4] == (t["name"], t["genes"].replace(",", ", "), s["group"],
                     "; ".join(", ".join(g) for g in s["receptors"]) or None), f"Table 2 row {i}")
            cy.check(magnitudes[i-1][0] == flags[i-1][0] == t["name"], f"row alignment at {i}")
            for v in s["values"]:
                c = cells[v["cell"]]
                # The pDC column in Table 3 shifts all subsequent numeric offsets.
                cy.check(rounded(magnitudes[i-1][magnitudes[0].index(c)]) == v["magnitude"] and
                         flags[i-1][flags[0].index(c)] is v["strong"], f"Tables 3 and 4, row {i} / {c}")
        rna = rows("8.cytokine-cytokine-crosstalk")
        cy.check(len(rna) == len(screen["rna"]) + 1 == 3163, "unexpected Table 8 length")
        for r in screen["rna"]:
            i = r["row"]
            a = rna[i-1]
            values = [rounded(float(v)) for v in re.findall(r"float64\(([^)]+)\)", a[4])]
            cy.check((a[0], a[1], a[2], rounded(a[3]), values, rounded(a[5]), a[6]) ==
                     (cells[r["cell"]], terms[r["stimulus"]]["name"], terms[r["target"]]["name"],
                      r["adjusted_p"], r["subunit_log2fc"], r["log2fc"], r["classification"]),
                     f"Table 8 row {i}")
    finally:
        book.close()
    print("Verified the workbook, 183 reference rows, 90 stimuli, 1,080 paired scores and calls, "
          "and 3,162 RNA rows.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path, help=cy.BOOK)
    verify(parser.parse_args().workbook)
