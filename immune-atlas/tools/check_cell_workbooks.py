"""Reproduce the IKHIS readings of Koftori S1 Data and Serroukh Figure 1.

Usage: python3 -I immune-atlas/tools/check_cell_workbooks.py koftori.xlsx cd4.xlsx
Requires openpyxl only for this optional check. No participant rows are exported.
"""
import argparse
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
import hashlib
import json
from pathlib import Path
from statistics import mean, median

DATA = Path(__file__).resolve().parents[1] / "data"
KOFTORI = "561cc5248d7693b5fb314299578ff6d2d6f9cd0b741357bc21a0921ce87d48d5"
SERROUKH = "aa50720683df5c51a1250e656e7d0462243cfb9197ab23d90410f38edaa7daeb"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sheet(path, digest, name):
    from openpyxl import load_workbook
    require(hashlib.sha256(path.read_bytes()).hexdigest() == digest,
            f"{path} differs from the cited supplement. Check its version.")
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        return list(book[name].values)
    finally:
        book.close()


def retention(rows):
    """Index the divided fraction that retained the starting phenotype."""
    require(rows[0] == ("Phenotype day 0", "Phenotype day 7", "Value", "DonorID",
                        "Condition", "Division"), "Koftori worksheet columns changed")
    states = {"CD95hi": "Tscmhi", "CD95int": "Tscmint", "Tcm": "Tcm"}
    values = defaultdict(dict)
    for start, end, raw, donor, arm, division in rows[1:]:
        if division != "div" or start not in states or end != states[start]:
            continue
        require(donor and arm and isinstance(raw, (float, int)) and 0 <= raw <= 100,
                "Missing donor, arm or percentage")
        value = Decimal(str(raw))
        group = values[start, arm]
        # One identical TCR IL715 row repeats in the intermediate subset.
        require(donor not in group or group[donor] == value,
                "Conflicting values for a donor in one condition")
        group[donor] = value
    return values


def paired(exposed, reference):
    shared = exposed.keys() & reference.keys()
    require(shared, "No donor IDs in common")
    diffs = [exposed[key] - reference[key] for key in shared]
    return (len(shared), median(exposed[k] for k in shared),
            median(reference[k] for k in shared), median(diffs))


def summaries(koftori, serroukh):
    values = retention(koftori)
    for arm, prefix in (("IL715 NA", "stem-pair"), ("IL15 NA", "stem-il15"), ("IL2 NA", "stem-il2")):
        for start, suffix in (("CD95int", "int"), ("Tcm", "central")):
            a, b = len(values["CD95hi", arm]), len(values[start, arm])
            yield prefix + "-" + suffix, "denominator", f"S1 Data has {a} and {b} distinct donor IDs in the two gates, respectively."
    for arm, ref, prefix in (("IL715 NA", "IL15 NA", "retention-il7"),
                             ("TCR IL715", "IL715 NA", "retention-tcr")):
        for start, suffix in (("CD95hi", "high"), ("CD95int", "int"), ("Tcm", "central")):
            n, a, b, diff = paired(values[start, arm], values[start, ref])
            a, b, diff = (v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) for v in (a, b, diff))
            yield prefix + "-" + suffix, "estimate", (
                f"Among {n} matched donor IDs, median retention was {a:g}% versus {b:g}%. "
                f"The median within-donor difference was {diff:g} percentage points.")
    require(serroukh[24][7] == "CTX CD4" and serroukh[24][13] == "CD4 CD28- + ConA"
            and serroukh[27][0] == "20/1" and serroukh[27][15] == "ND", "Check Figure 1f labels")
    exposed, reference = serroukh[27][13:15], serroukh[27][7:10]
    yield "cd4-inhibitor-caspase", "estimate", (
        f"At the highest ratio shown, the available values averaged {mean(exposed):.2f}% with "
        f"pretreatment and {mean(reference):.2f}% without it.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("koftori", type=Path)
    parser.add_argument("serroukh", type=Path)
    args = parser.parse_args()
    observations = {r["id"]: r for r in json.loads((DATA / "observations.json").read_text(encoding="utf-8"))}
    checks = list(summaries(sheet(args.koftori, KOFTORI, "Fig2ABCD"),
                            sheet(args.serroukh, SERROUKH, "Figure 1")))
    for key, field, text in checks:
        require(text in observations[key][field], f"{key} differs from the worksheet. Expected {text}")
    print(f"Verified {len(checks)} cell comparison extracts in two supplements.")


if __name__ == "__main__":
    main()
