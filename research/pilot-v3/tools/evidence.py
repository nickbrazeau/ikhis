#!/usr/bin/env python3
"""Render a local, searchable view of the checked third pilot. No network or new labels."""
import argparse
from html import escape
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pilot

ROOT = HERE.parent
TARGET = ROOT / "results/evidence.html"


def pubmed(number):
    pilot.require(number.isascii() and number.isdigit(), "Expected a PubMed ID")
    return (f'<a href="https://pubmed.ncbi.nlm.nih.gov/{number}/" target="_blank" '
            f'rel="noreferrer">PMID {number}</a>')


def note(title, text):
    return f'<p><b>{escape(title)}</b> {escape(text)}</p>'


def correction(final, item):
    row = final["changes"].get(item)
    if not row:
        return ""
    return f'<aside>{note("Arbitration · " + row["weight"], row["reason"])}</aside>'


def study(slot, listing, final, readers):
    r, link = final["results"][slot], final["links"][slot]
    also = " · ".join(pubmed(i) for i in listing["also"].split() if i != "na")
    code = link["design"]
    if link["analysis"] != "none":
        code += f' · {link["analysis"]} · order {link["order"]} · risk set {link["risk"]}'
    aligned = "Outside the target comparison" if r["fits"] == "no" else pilot.show(r)
    printed = ""
    if r["estimate"] != "na":
        unit = "%" if r["measure"] == "VE" else ""
        printed = f'{r["measure"]} {r["estimate"]}{unit}'
        if r["low"] != "na":
            printed += f' ({r["low"]}{unit} to {r["high"]}{unit})'
        if r["flip"] == "yes":
            printed += " · groups reversed for the aligned ratio"
    by_reader = " · ".join(f'{name} {who["links"][slot]["design"]}' for name, who in zip(("A", "B"), readers))
    return "".join([
        f'<details id="{slot}" class="study"><summary><span>{slot} · {escape(listing["family"])}</span>',
        f'<small>{escape(r["approach"])} · fit {r["fits"]} · {escape(r["access"])}</small></summary>',
        '<div class="body">', pubmed(listing["pmid"]),
        f'<p>Related reports that may share data or participants<br>{also}</p>' if also else "",
        note("Comparison", r["compared"]), note("Recorded estimate", printed) if printed else "",
        note("Ratio in the question’s order", aligned),
        note("Source", r["locator"]), note("Main concern", r["error"]),
        note("Measurement", link["measurement"]), note("Event", link["event"]),
        note("Direct evidence", code), note("Initial design codes", by_reader),
        note("Reason", link["reason"]), note("Location", link["locator"]),
        correction(final, slot), '</div></details>'
    ])


def question(q, p, answers, words, reading_list, readers, final, known):
    claim, conclusion = p["claims"][q], words[q]
    parts = [f'<details class="question" id="{q}"><summary><span>{q} · {escape(claim["function"])}</span>',
             f'<strong>{escape(answers[q])}</strong></summary><div class="body">',
             f'<h3>{escape(claim["target"])}</h3>', note("Prediction", claim["prediction"]),
             note("Reading", conclusion["statement"]), note("Rival explanation", conclusion["rival"]),
             note("What would change the answer", conclusion["would_change"]),
             note("Measurement and event", claim["bridge"]), '<h4>Selected studies</h4>',
             '<p class="muted">Ratios follow the question’s order. Parentheses show 95% limits when available. '
             'VE is expressed as a percentage. The aligned ratio equals one minus that percentage divided by 100.</p>']
    for slot in p["slots"]:
        if slot[:-1] == q:
            if slot in reading_list:
                parts.append(study(slot, reading_list[slot], final, readers))
            else:
                parts.append(note(slot, "No eligible study remained for this slot."))
    parts.append('<h4>Pair decisions</h4>')
    if not any(pair[0][:-1] == q for pair in final["pairs"]):
        parts.append('<p>Fewer than two studies were selected.</p>')
    for pair, row in sorted(final["pairs"].items()):
        if pair[0][:-1] != q:
            continue
        title = " × ".join(pair)
        initial = " · ".join(f'{name} {pilot.shown(who["pairs"][pair])}' for name, who in zip(("A", "B"), readers))
        parts += [f'<div class="pair">{note(title, pilot.shown(row))}', note("Initial readings", initial),
                  note("Data and possible bias", f'Data {row["data"]} · bias {row["bias"]}'),
                  note("Why", row["reason"]), correction(final, " ".join(pair)), '</div>']
    parts.append('<details class="checks"><summary>How sensitive is the answer?</summary>')
    for name, answer in pilot.sensitivity(p, final, q, reading_list, known):
        parts.append(note(name, answer))
    parts += ['</details>', f'<a class="jump" data-filter="{q}" href="#records">Browse all {q} records ↓</a>',
              '</div></details>']
    return "".join(parts)


def record(row, selected, related, other, answers, p):
    q, pmid = row["question"], row["pmid"]
    key = q, pmid
    if key in selected:
        role, slot = "Selected", selected[key]
    elif key in related:
        role, slot = "Related", related[key]
    elif row["slots"] == "na":
        role, slot = "Excluded", None
    else:
        role, slot = "Other eligible", None
    parts = [f'<article data-q="{q}" data-role="{role}"><div>',
             f'<a class="back" href="#{slot or q}">{slot or q} ↑</a> · {pubmed(pmid)}',
             f'<small>{role} · found by {escape(row["found_by"])}</small></div><div>']
    if role != "Excluded":
        count = "Size unavailable (ranked as 1)" if row["people"] == "1" else pilot.people(row)
        parts.append(f'<b>{escape(row["family"])}</b> · {escape(row["approach"])} · '
                     f'{escape(count)} at screening · fits {escape(row["slots"])}')
    parts.append(f'<p>{escape(row["reason"])}</p>')
    if key in other:
        r = other[key]
        parts.append(note("Abstract check", r["reason"]))
        if r["low"] != "na":
            _, lo, hi = pilot.as_ratio(r)
            parts.append(note("95% limits as a ratio", f"{pilot.short(lo)} to {pilot.short(hi)}"))
        parts.append(note("Contradicts a convergent answer?", pilot.speaks_against(r, answers[q], p["ranges"][q])))
    return "".join(parts) + "</div></article>"


def render():
    p = pilot.protocol(ROOT)
    _, _, report = pilot.progress(p)
    pilot.require(report and (ROOT / "results/RESULTS.md").read_text(encoding="utf-8") == report,
                  "First generate and verify RESULTS.md with pilot.py")
    _, listed = pilot.check_searches(p)
    screening = pilot.check_screening(p, listed)
    chosen = pilot.pick(p, screening)
    readers = [pilot.reading(p, who, chosen) for who in pilot.READERS]
    final = pilot.settle(p, readers, chosen)
    final["contrary"] = pilot.check_contrary(p, pilot.unread(chosen, screening))
    other = {(r["question"], r["pmid"]): r for r in final["contrary"]}
    read = pilot.index(pilot.table(ROOT / "inputs/to-read.tsv", "to-read"), "slot")
    words = pilot.index(pilot.table(ROOT / "inputs/conclusions.tsv", "conclusions"), "question")
    selected = {(s[:-1], r["pmid"]): s for s, r in read.items()}
    related = {(s[:-1], i): s for s, r in read.items() for i in r["also"].split() if i != "na"}
    known = {s for s in read for r in (*readers, final) if r["results"][s]["known"] == "yes"}
    answers, able = pilot.answers(p, final), pilot.comparable(p, chosen)
    marks = pilot.pass_marks(readers, final, able)
    values = {
        "headline": escape(pilot.bottom_line(p, answers, able, marks)),
        "studies": str(len(chosen)), "records": str(len(screening)), "pairs": str(len(final["pairs"])),
        "checks": "".join('<tr>' + "".join(f'<td>{escape(cell)}</td>' for cell in r) + '</tr>' for r in marks),
        "questions": "\n".join(question(q, p, answers, words, read, readers, final, known) for q in p["claims"]),
        "options": "".join(f'<option value="{q}">{q} · {escape(c["function"])}</option>' for q, c in p["claims"].items()),
        "rows": "\n".join(record(r, selected, related, other, answers, p) for r in screening),
    }
    html = (HERE / "evidence.template.html").read_text(encoding="utf-8")
    for tag, text in values.items():
        html = html.replace("{{" + tag + "}}", text)
    return html


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the offline index after the report is checked")
    args = parser.parse_args()
    try:
        html = render()
        if args.write:
            TARGET.write_text(html, encoding="utf-8")
        pilot.require(TARGET.read_text(encoding="utf-8") == html, "Index differs from checked data. Run evidence.py --write")
    except (OSError, KeyError, ValueError) as e:
        sys.exit(f"Stopped: {e}")
    print("The offline index matches the checked report and source tables.")
