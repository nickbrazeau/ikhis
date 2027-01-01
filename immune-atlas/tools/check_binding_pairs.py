"""Check the aggregate paired readings of the G001 Figure 7 binding tables.

Run with local mature_spr.feather and igl_spr.feather paths, in that order.
Only the optional check needs pyarrow. No individual rows are emitted.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path

SAMPLED = "3177cb1b41cc358e891f7bb5ec9c2d4ed5fc7cc2b35bca5dc8eba055a3994fce"
INFERRED = "fbb1275e20f7fd44552fe5dd0b4d09fd616a5fa741381571f604a3637998fe0c"
FIELDS = ("cellid", "PubID", "weeks_post", "Specimen_Type", "is_vrc01_class",
          "is_igl", "publish_analyte", "KD_fix")
LIMIT = 1e-4  # molar. A pair at this limit on both sides has unknown direction.


def require(ok, message):
    if not ok:
        raise ValueError(message)


def table(path, expected):
    from pyarrow import feather
    require(hashlib.sha256(path.read_bytes()).hexdigest() == expected,
            f"{path} differs from the published table")
    return feather.read_table(path, columns=list(FIELDS)).to_pylist()


def node_rows(rows, inferred):
    out = {}
    for r in rows:
        if r["publish_analyte"] != "GT8" or r["Specimen_Type"] != "FNA":
            continue
        key = r["cellid"]
        require(key and key not in out, "Missing or duplicate cell key")
        require(r["PubID"] and r["weeks_post"] in (3, 11) and
                isinstance(r["is_vrc01_class"], bool) and r["is_igl"] is inferred,
                "Missing participant or unexpected group")
        kd = r["KD_fix"]
        require(isinstance(kd, (int, float)) and math.isfinite(kd) and 0 < kd <= LIMIT,
                "Invalid or uncapped dissociation constant")
        out[key] = r
    return out


def summarize(samples, references):
    measured = node_rows(samples, False)
    inferred = node_rows(references, True)
    require(inferred.keys() <= measured.keys(), "Unmatched precursor reference")
    groups = {}
    for week in (3, 11):
        for member in (True, False):
            pool = {k for k, r in measured.items()
                    if r["weeks_post"] == week and r["is_vrc01_class"] == member}
            pairs = pool & inferred.keys()
            counts = Counter()
            for key in pairs:
                sample, ref = measured[key], inferred[key]
                require(all(sample[q] == ref[q] for q in
                            ("PubID", "weeks_post", "is_vrc01_class")),
                        "Pair crossed a participant, visit or receptor class")
                a, b = sample["KD_fix"], ref["KD_fix"]
                counts["sample_limit"] += a == LIMIT
                counts["ref_limit"] += b == LIMIT
                if a == b:
                    counts["unresolved" if a == LIMIT else "equal"] += 1
                else:
                    counts["stronger" if a < b else "weaker"] += 1
            groups[week, member] = (
                len(pool), len({measured[k]["PubID"] for k in pool}),
                len(pairs), len({measured[k]["PubID"] for k in pairs}),
                counts["stronger"], counts["weaker"], counts["unresolved"], counts["equal"],
                counts["sample_limit"], counts["ref_limit"])
    return groups, len({r["PubID"] for r in measured.values()}), len({r["PubID"] for r in inferred.values()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sampled", type=Path)
    parser.add_argument("inferred", type=Path)
    args = parser.parse_args()
    groups, total, matched = summarize(table(args.sampled, SAMPLED), table(args.inferred, INFERRED))
    require((total, matched) == (16, 11), "Distinct participant counts changed")
    expected = {
        (3, True): (24, 6, 5, 3, 2, 3, 0, 0, 0, 0),
        (3, False): (24, 11, 6, 5, 4, 0, 2, 0, 2, 5),
        (11, True): (18, 3, 0, 0, 0, 0, 0, 0, 0, 0),
        (11, False): (22, 10, 5, 4, 5, 0, 0, 0, 0, 4),
    }
    require(groups == expected, "Check the paired counts, censoring and direction")
    path = Path(__file__).resolve().parents[1] / "data" / "observations.json"
    obs = {o["id"]: o for o in json.loads(path.read_text(encoding="utf-8"))}
    for group, suffix in [((3, True), "class"), ((3, False), "other"), ((11, False), "late")]:
        n, donors, m, people_in_group, up, down, unresolved, *_ = groups[group]
        row = obs["node-kd-" + suffix]
        require(f"{m} matched pairs from {people_in_group} participant IDs out of {n} "
                f"sampled forms from {donors} participants" in row["denominator"] and
                f"16 of the 88 node measurements from {total} participants had a match. "
                f"The 16 pairs came from {matched} participants." in row["denominator"] and
                f"{up} of {m} bound more strongly" in row["estimate"] and
                (not down or f"{down} of {m} bound more weakly" in row["estimate"]) and
                (not unresolved or f"{unresolved} pairs were unresolved" in row["estimate"]),
                f"Result and counts disagree for {suffix}")
    print("Verified 16 matched pairs from 88 node measurements, covering 11 of 16 participants.")


if __name__ == "__main__":
    main()
