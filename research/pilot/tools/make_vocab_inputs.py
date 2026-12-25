#!/usr/bin/env python3
"""Build two compact reading files for the vocabulary curator.

Usage: python3 -I make_vocab_inputs.py PILOT_DIR OUT_DIR

Writes
  OUT_DIR/raised_terms.md          every "Dictionary terms raised" table, labelled by where it was raised
  OUT_DIR/observations_compact.md  one short block per observation record

Nothing is interpreted here: rows and fields are copied, and long fields are cut at a word limit.
"""
import glob
import json
import os
import re
import sys


def cut(text, limit):
    words = str(text or "").split()
    if len(words) <= limit:
        return " ".join(words)
    return " ".join(words[:limit]) + " [...]"


def front_matter(lines):
    out = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            if ":" in line:
                key, value = line.split(":", 1)
                out[key.strip()] = value.strip()
    return out


def table_after(lines, start):
    """Return the table rows that follow line index `start` (a heading), up to the next heading."""
    rows = []
    for line in lines[start + 1:]:
        if line.startswith("#"):
            break
        if line.strip().startswith("|"):
            rows.append(line.rstrip("\n"))
    return rows


def section_text(lines, start):
    out = []
    for line in lines[start + 1:]:
        if line.startswith("#"):
            break
        if line.strip():
            out.append(line.strip())
    return " ".join(out)


def main():
    pilot, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)

    raised = ["# Terms raised by the entries and the checks",
              "",
              "Copied mechanically from every \"Dictionary terms raised\" table. The first cell of each row is the raised term.",
              ""]
    n_rows = 0
    for path in sorted(glob.glob(os.path.join(pilot, "entries", "P0*.md"))):
        lines = open(path, encoding="utf-8").read().split("\n")
        fm = front_matter(lines)
        source = fm.get("id", os.path.basename(path)[:3])
        raised.append("## %s (entry)" % source)
        raised.append("- function: %s" % fm.get("function", ""))
        raised.append("- family: %s" % fm.get("family", ""))
        raised.append("- setting: %s" % fm.get("setting", ""))
        raised.append("")
        for i, line in enumerate(lines):
            if re.match(r"^#{2,3}\s+Dictionary terms raised", line):
                rows = table_after(lines, i)
                raised.extend(rows)
                n_rows += max(0, len(rows) - 2)
        raised.append("")
    for path in sorted(glob.glob(os.path.join(pilot, "checks", "*.md"))):
        lines = open(path, encoding="utf-8").read().split("\n")
        current = None
        for i, line in enumerate(lines):
            m = re.match(r"^##\s+([HC]\d)\b(.*)", line)
            if m:
                current = m.group(1)
                raised.append("## %s (check)%s" % (current, m.group(2)))
                continue
            if current and re.match(r"^###\s+Function family informed", line):
                raised.append("- function family informed: %s" % cut(section_text(lines, i), 90))
                raised.append("")
            if current and re.match(r"^###\s+Dictionary terms raised", line):
                rows = table_after(lines, i)
                raised.extend(rows)
                n_rows += max(0, len(rows) - 2)
                raised.append("")
    open(os.path.join(out_dir, "raised_terms.md"), "w", encoding="utf-8").write("\n".join(raised) + "\n")

    compact = ["# Observation records, compact",
               "",
               "Copied mechanically from data/*.observations.json. Long fields are cut at a word limit and end with [...]. "
               "Open the record itself when a block is not enough.",
               ""]
    n_obs = 0
    for path in sorted(glob.glob(os.path.join(pilot, "data", "*.observations.json"))):
        records = json.load(open(path, encoding="utf-8"))
        compact.append("## %s (%d records)" % (os.path.basename(path), len(records)))
        compact.append("")
        for r in records:
            n_obs += 1
            compact.append("### %s · %s" % (r.get("obs_id"), r.get("arm")))
            compact.append("- design: %s" % cut(r.get("design"), 35))
            compact.append("- study family: %s" % cut(r.get("study_family"), 20))
            compact.append("- population: %s" % cut(r.get("population"), 45))
            compact.append("- perturbation or immune state: %s" % cut(r.get("perturbation_or_immune_state"), 55))
            compact.append("- comparator: %s" % cut(r.get("comparator"), 30))
            compact.append("- measurement or case definition: %s" % cut(r.get("measurement_or_case_definition"), 60))
            compact.append("- result: %s" % cut(r.get("result"), 45))
            compact.append("")
    open(os.path.join(out_dir, "observations_compact.md"), "w", encoding="utf-8").write("\n".join(compact) + "\n")
    print("raised term rows: %d | observations: %d" % (n_rows, n_obs))
    for name in ("raised_terms.md", "observations_compact.md"):
        p = os.path.join(out_dir, name)
        print("%s: %d words" % (p, len(open(p, encoding="utf-8").read().split())))


if __name__ == "__main__":
    main()
