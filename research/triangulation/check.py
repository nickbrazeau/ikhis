#!/usr/bin/env python3
"""Validate the retrospective annotation and render it without editing pilot 2.0."""
import argparse
import csv
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
PILOT = HERE.parent / "pilot-v2"
FIELDS = {
    "claims": "claim entry kind target rival challenge reading sensitivity direct",
    "lines": "claim obs_id role approach fit bias",
    "pairs": "claim left right fit data methods bias pattern reason",
}

# A reviewer supplies every decision. Stop at the first failed condition.
RULES = (
    ("fit", "same", {"different": "Different questions", "unknown": "Unresolved"}),
    ("data", "independent", {"shared": "Dependent", "unknown": "Unresolved"}),
    ("methods", "distinct", {"same": "Replication only", "unknown": "Unresolved"}),
    ("bias", "distinct", {"shared": "Shared bias", "unknown": "Unresolved"}),
)
PATTERNS = {"for": "Convergent for", "against": "Convergent against",
            "negligible": "Convergent on a negligible effect",
            "discordant": "Discordant", "inconclusive": "Inconclusive"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        table = csv.DictReader(f, delimiter="\t" if path.suffix == ".tsv" else ",")
        if path.stem in FIELDS:
            require(table.fieldnames == FIELDS[path.stem].split(), f"Bad header in {path.name}")
        data = list(table)
    for n, row in enumerate(data, 2):
        require(None not in row and all(v and v.strip() for v in row.values()),
                f"Missing or extra field in {path.name} row {n}")
    return data


def index(items, field):
    keyed = {item[field]: item for item in items}
    require(len(items) == len(keyed), f"Duplicate {field}")
    return keyed


def decision(pair, *, prior_bounds=False):
    """Check the supplied pair judgment. No voting or automatic claim promotion."""
    stopped = None
    for field, passed, blockers in RULES:
        value = pair[field]
        if stopped:
            require(value == "na", f"Stop after {stopped}, found {field}={value}")
        elif value != passed:
            require(value in blockers, f"Unexpected {field}={value}")
            stopped = blockers[value]
    pattern = pair["pattern"]
    if stopped:
        require(pattern == "na", f"Effect judgment after {stopped}")
        return stopped
    require(pattern in PATTERNS, "Missing or invalid effect judgment")
    require(pattern != "negligible" or prior_bounds, "No prior bounds for negligible effect")
    return PATTERNS[pattern]


def validate(claims, lines, pairs, evidence, comparisons):
    """The worked exercise is deliberately limited to the six original questions."""
    cases = index(claims, "claim")
    results = index(lines, "obs_id")
    assigned = {oid for row in comparisons for oid in row["evidence"].split()}
    expected = {f"P{i:02}{letter}" for i in range(1, 7) for letter in "abc"}
    require(len(cases) == 6 and set(index(comparisons, "id")) == expected and len(assigned) == 24,
            "Unexpected exercise scope")
    require(set(assigned) == set(results) == set(evidence), "Missing or extra evidence")
    require({c["entry"] for c in claims} == {r["id"][:3] for r in comparisons},
            "Every entry needs one claim")
    for line in lines:
        key, oid = line["claim"], line["obs_id"]
        require(key in cases and oid.startswith(cases[key]["entry"] + "-"),
                f"Wrong claim for {oid}")
        require(line["role"] in {"target", "related", "context"}, f"Bad role for {oid}")

    needed = set()
    for key in cases:
        candidates = sorted(oid for oid, line in results.items()
                            if line["claim"] == key and line["role"] != "context")
        needed.update((key, a, b) for a, b in combinations(candidates, 2))
    for pair in pairs:
        a, b = sorted([pair["left"], pair["right"]])
        key = (pair["claim"], a, b)
        require(key in needed, f"Duplicate or unexpected comparison {key}")
        needed.remove(key)
        if "related" in (results[a]["role"], results[b]["role"]):
            require(pair["fit"] in {"different", "unknown"}, f"Unjustified target match {key}")
        else:
            require(pair["fit"] == "same", f"Inconsistent target mapping {key}")
        if evidence[a]["study"] == evidence[b]["study"]:
            require(pair["data"] != "independent", f"Shared study family {key}")
        if results[a]["approach"] == results[b]["approach"]:
            require(pair["methods"] != "distinct", f"Repeated method {key}")
        decision(pair)
    require(not needed, f"Unreviewed pairs {sorted(needed)}")


def link(oid):
    return f"[{oid}](../pilot-v2/results/EVIDENCE.md#{oid.lower()})"


def pair_summary(screens):
    """Show distinct judgments, including dissent. This is not a pooled inference."""
    return " / ".join(dict.fromkeys(decision(p) for p in screens)) or "Insufficient evidence"


def render(claims, lines, pairs, evidence, comparisons):
    validate(claims, lines, pairs, evidence, comparisons)
    out = [
        "# Six worked triangulation assessments", "",
        "**IKHIS 2.1 · 25 December 2026 UTC · Retrospective examples, pending human review**", "",
        "[Method](README.md) · [Blank review](REVIEW.md) · [Earlier readings](../pilot-v2/results/QUESTIONS.md) · [Source ledger](../pilot-v2/results/EVIDENCE.md)", "",
        "Each example asks one narrower question chosen after the rerun. The direct designs describe the original comparisons, which may address different claims. The original timing and risk-set labels are provisional for [P04c and P05c](../pilot-v2/results/SENSITIVITY.md). Follow the result IDs for denominators, source locations and limits.", "",
        "A **target** result estimates the specified contrast, however uncertain. A **related** result is a plausible second test screened for compatibility. **Context** supplies a different part of the explanation. These roles are specific to the question and do not change the original arm or design labels. Each result has one row even when several comparisons reuse it.", "",
        "These examples cover the 24 results in the 18 fixed comparisons. They do not reassess all 160 archived observations or the wider literature. No new independent review or search was performed.", "",
    ]
    if all(decision(p) == "Different questions" for p in pairs):
        out.extend(["**No claim has two comparable tests in this set.** A missing test leaves the claim open. It supplies no evidence against an effect.", ""])
    out.extend([
        "| Claim | Question type | Target results | Other candidate results | Comparison |",
        "|---|---|---|---|---|",
    ])
    sections = []
    for c in claims:
        key, entry = c["claim"], c["entry"]
        subset = [line for line in lines if line["claim"] == key]
        screens = [p for p in pairs if p["claim"] == key]
        targets, related = [", ".join(link(x["obs_id"]) for x in subset if x["role"] == role)
                            or "None" for role in ("target", "related")]
        out.append(f"| [{key}](#{key.lower()}) | {c['kind']} | {targets} | {related} | {pair_summary(screens)} |")
        sections.extend(["", f"## {key}", "", f"**{c['target']}**", "",
                         f"**Direct linkage** · {c['direct']}", "",
                         f"**Triangulation** · {pair_summary(screens)}. {c['reading']}", "",
                         f"**Alternative explanation** · {c['rival']} {c['challenge']}", "",
                         f"**Sensitivity** · {c['sensitivity']}", "",
                         f"[Original {entry} comparisons](../pilot-v2/results/QUESTIONS.md#{entry.lower()})", ""])
        for row in comparisons:
            if row["id"].startswith(entry):
                fields = [row["design"]]
                if row["analysis"] != "none":
                    fields += [row["analysis"], "order " + row["order"], "risk set " + row["risk"]]
                sections.append(f"- **{row['id']}** · {', '.join(fields)} · {row['measurement']} → {row['event']}")
        sections.extend(["", "| Result and study | Role and approach | Fit to this claim | Potential bias and direction |",
                         "|---|---|---|---|"])
        for line in subset:
            oid = line["obs_id"]
            sections.append(f"| {link(oid)} · {evidence[oid]['study']} | **{line['role']}** · {line['approach']} | {line['fit']} | {line['bias']} |")
        if any(line["role"] != "context" for line in subset):
            sections.extend(["", "**Candidate estimates in their original order**", ""])
            for line in subset:
                if line["role"] == "context":
                    continue
                oid = line["obs_id"]
                source = evidence[oid]
                estimate = source["estimate"].rstrip(".")
                sections.append(f"- {link(oid)} · {source['contrast']} · {estimate}. {source['uncertainty']}")
        for p in screens:
            sections.extend(["", f"**{decision(p)}** · {link(p['left'])} and {link(p['right'])}. {p['reason']}"])
    return "\n".join(out + sections) + "\n"


def inputs():
    return ([rows(HERE / f"{name}.tsv") for name in FIELDS] +
            [index(rows(PILOT / "results/evidence.csv"), "obs_id"),
             rows(PILOT / "results/comparisons.csv")])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate PILOT.md only")
    args = parser.parse_args()
    try:
        content = render(*inputs()).encode()
        target = HERE / "PILOT.md"
        if args.write:
            target.write_bytes(content)
        require(target.read_bytes() == content, "PILOT.md is stale. Inspect inputs and use --write.")
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
    print("Checked 6 claims, 18 original comparisons, 24 source results and all candidate pairs.")


if __name__ == "__main__":
    main()
