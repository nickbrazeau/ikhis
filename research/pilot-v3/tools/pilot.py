#!/usr/bin/env python3
"""Check the third pilot against its locked rules and write its report.

  python3 -I research/pilot-v3/tools/pilot.py             check every table so far and name the next step
  python3 -I research/pilot-v3/tools/pilot.py --freeze    lock the tables of the step just finished
  python3 -I research/pilot-v3/tools/pilot.py --write     write results/RESULTS.md

The screener, the readers and the arbitrator make every judgment. This program picks the largest
study for each slot, works out each pair's label from their judgments, and repeats each answer with
studies, methods or ranges changed.
"""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import hashlib
import importlib.util
from itertools import combinations, count
import json
import math
from pathlib import Path
from statistics import NormalDist
import sys

sys.dont_write_bytecode = True
HOME = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("method", HOME.parent / "triangulation/check.py")
method = importlib.util.module_from_spec(spec)
spec.loader.exec_module(method)
require, index = method.require, method.index

# Files outside protocol/ that also decide the result. They are locked with it.
SHARED = ("tools/pilot.py", "tools/search.py", "../triangulation/README.md", "../triangulation/check.py",
          "../pilot-v2/protocol/READING.md", "../pilot-v2/protocol/METHOD.md")
FIELDS = {
    "recall": "who utc question recalled",
    "searches": "slot query run_utc hits read_as warnings",
    "to-screen": "question pmid found_by",
    "screening": "question pmid found_by slots family approach people reason",
    "to-read": "slot family pmid also",
    "results": "slot pmid access known compared fits approach error pull measure flip estimate low high p_under_05 "
               "corrected_low corrected_high control_risk locator",
    "links": "slot measurement event design order risk analysis locator reason",
    "pairs": "left right data bias reason",
    "changes": "item weight reason",
    "contrary": "question pmid measure flip low high reason",
    "conclusions": "question statement rival would_change",
}
NUMBERS = "measure flip estimate low high p_under_05 corrected_low corrected_high control_risk".split()
MAIN, CORRECTED = ("estimate", "low", "high"), ("", "corrected_low", "corrected_high")
CODES = {
    "recalled": "yes no", "access": "full abstract registry none", "known": "yes no", "fits": "yes no unclear",
    "approach": "random nonrandom test-negative before-after marker other", "pull": "toward away unclear",
    "measure": "RR HR IRR OR VE GMR other", "flip": "yes no", "p_under_05": "yes no na",
    "design": "within context linked group separate unpaired gap",
    "data": "independent shared unknown", "bias": "distinct shared unknown", "weight": "minor material open",
}
READERS = ("reader-a", "reader-b")
PEOPLE = ("screener", *READERS, "arbitrator")
STAGES = {
    "search": ("recall", "searches", "to-screen"),
    "screening": ("screening", "to-read"),
    "reading": tuple(f"{who}/{kind}" for who in READERS for kind in ("results", "links", "pairs")),
    "arbitration": ("final/results", "final/links", "final/pairs", "final/changes"),
    "contrary evidence": ("contrary",),
}
SCALES = {"risk ratio": {"RR", "HR", "IRR", "OR", "VE", "other"}, "ratio of geometric means": {"GMR", "other"},
          "direction only": set(CODES["measure"].split())}
Z = NormalDist().inv_cdf(0.975)


# Reading the tables

def read(path):
    name = f"{path.parent.name}/{path.name}"
    try:
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
            names, data = reader.fieldnames, list(reader)
    except (UnicodeDecodeError, csv.Error) as problem:
        raise ValueError(f"{name} is not plain text saved as UTF-8: {problem}") from None
    require(names, f"{name} is empty. It needs at least its header line")
    for n, row in enumerate(data, 2):
        require(None not in row and all(v and v.strip() for v in row.values()), f"{name} line {n}: blank or extra field. Write na when nothing applies")
    return names, [{k: v.strip() for k, v in row.items()} for row in data]


def table(path, kind):
    names, data = read(path)
    require(names == FIELDS[kind].split(), f"{path.parent.name}/{path.name}: the columns should be {FIELDS[kind]}")
    return data


def write_table(path, kind, data):
    path.parent.mkdir(exist_ok=True)
    names = FIELDS[kind].split()
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.writelines("\t".join(str(v) for v in row) + "\n" for row in [names, *([r[k] for k in names] for r in data)])


def complete(name, found, wanted, what):
    """Stop unless a table has one row for each thing it should list, and say which rows are wrong."""
    counts, wrong = Counter(found), []
    for problem, keys in (("is missing", wanted - counts.keys()), ("doesn't need", counts.keys() - wanted), ("repeats", {k for k, n in counts.items() if n > 1})):
        if keys:
            wrong.append(f"{problem} {', '.join(sorted(keys)[:10])}" + (f" and {len(keys) - 10} more" if len(keys) > 10 else ""))
    require(not wrong, f"{name} needs one row for each {what}. It {' and '.join(wrong)}")


def coded(row, where, *names):
    for name in names:
        require(row[name] in CODES[name].split(), f"{where}: {name} cannot be {row[name]}. Use one of: {CODES[name]}")


def moment(text, where):
    try:
        value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError(f"{where}: {text} is not a date and time") from None
    require(value.tzinfo is not None, f"{where}: {text} needs a time zone, such as Z for UTC")
    return value


def number(text, where):
    if text == "na":
        return None
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise ValueError(f"{where}: {text} is not a number. Leave out units and percent signs, use a plain minus sign and "
                         "decimal point, and write na if there is no number") from None
    require(value.is_finite(), f"{where}: {text} is not a number")
    require(not value or -6 <= value.adjusted() <= 6, f"{where}: {text} is too large or too small to be right. Check it, or write na")
    return value


# The locked protocol

def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()  # git changes Windows line endings


def hashes(root):
    own = [f.name for f in sorted((root / "protocol").iterdir()) if f.suffix in (".md", ".tsv")]
    return {f"protocol/{name}": digest(root / "protocol" / name) for name in own} | {name: digest(HOME / name) for name in SHARED}


def differing(old, new):
    return sorted(name for name in old.keys() | new.keys() if old.get(name) != new.get(name))


def next_amendment(locked):
    """The next free name for an amendment, going by the files in the last lock."""
    return next(name for n in count(2) if (name := f"protocol/AMENDMENT-{n}.md") not in locked)


def check_lock(root):
    """Every lock so far, oldest first. The newest one has to match the files."""
    locks = json.loads((root / "protocol/lock.json").read_text(encoding="utf-8"))
    changed = differing(locks[-1]["sha256"], hashes(root))
    require(not changed, f"Changed since the rules were locked: {', '.join(changed)}. Restore the files, or explain the "
                         f"change in a new file such as {next_amendment(locks[-1]['sha256'])} and lock again")
    return locks


def before_locking(root):
    """Conclusions belong to the answers they were written for."""
    require(not (root / "inputs/conclusions.tsv").exists(), "Move conclusions.tsv out of inputs/ first, because the answers may change. In step 7 the arbitrator "
                                                            "checks it against the new ones")


def lock(root, reason):
    path = root / "protocol/lock.json"
    locks = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    now = hashes(root)
    if locks:
        added = now.keys() - locks[-1]["sha256"].keys()
        require(any(name.startswith("protocol/AMENDMENT") for name in added),
                f"The rules are already locked. To change them, explain the change in a new file such as {next_amendment(locks[-1]['sha256'])} first")
    before_locking(root)
    locks.append({"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "reason": reason, "sha256": now})
    path.write_text(json.dumps(locks, indent=2) + "\n", encoding="utf-8")


def rules(root):
    claims, searches, ranges = (index(read(root / f"protocol/{name}.tsv")[1], key) for name, key in
                                (("claims", "id"), ("search-amended", "slot"), ("ranges", "id")))
    require(set(ranges) == set(claims) == {slot[:-1] for slot in searches}, "The questions, searches and ranges do not match")
    for q, r in ranges.items():
        require(r["scale"] in SCALES and r["predicted"] in ("below 1", "above 1"), f"ranges.tsv {q}: unknown scale or direction")
        r["bounds"], r["other"] = (None if r[k] == "na" else tuple(Decimal(v) for v in r[k].split(" to "))
                                   for k in ("range", "other_range"))
    return dict(root=root, claims=claims, searches=searches, slots=sorted(searches), ranges=ranges)


def protocol(root):
    return rules(root) | {"locks": check_lock(root)}


# One study

def as_ratio(row, names=MAIN, where=""):
    """Printed numbers as ratios, with the groups in the question's order."""
    est, low, high = (number(row.get(name, "na"), f"{where} {name}") for name in names)
    if row["measure"] == "VE":
        est, low, high = (None if v is None else 1 - v / 100 for v in (est, high, low))
    if row["flip"] == "yes":
        require(0 not in (est, low, high), f"{where}: a ratio of 0 cannot be turned round. Use --counts, or write na for the estimate and both limits")
        est, low, high = (None if v is None else 1 / v for v in (est, high, low))
    return est, low, high


def check_numbers(row, where, names=MAIN):
    if row["measure"] == "VE":
        require(row["flip"] == "no", f"{where}: effectiveness is never turned round, so write no in flip")
        printed = [v for name in names if (v := number(row.get(name, "na"), f"{where} {name}")) is not None]
        require(not any(printed) or max(printed) > 1 or (max(printed) <= 0 and printed[0] < -1),
                f"{where}: effectiveness is in percent. Write 24, not 0.24. If these are percentages, record them as a ratio: 1% is an RR of 0.99")
    est, low, high = as_ratio(row, names, where)
    require((low is None) == (high is None), f"{where}: give both limits or neither")
    require(all(v is None or v >= 0 for v in (est, low, high)), f"{where}: a ratio cannot be negative")
    require(low is None or low <= high, f"{where}: the lower limit is above the upper limit")
    require(None in (est, low) or low <= est <= high, f"{where}: the estimate lies outside its own limits")


def check_result(row, scale, where):
    coded(row, where, "access", "known", "fits", "approach", "pull")
    require(row["access"] != "none" or (row["fits"], row["estimate"]) == ("unclear", "na"), f"{where}: if access is none, write unclear in fits and na for the numbers")
    if row["fits"] == "no":
        require(all(row[name] == "na" for name in NUMBERS), f"{where}: a study that does not fit takes na from measure to control_risk")
        return
    coded(row, where, "measure", "flip", "p_under_05")
    require(row["measure"] in SCALES[scale], f"{where}: this question needs a {scale}, so {row['measure']} belongs to another question")
    check_numbers(row, where)
    check_numbers(row, f"{where} corrected analysis", CORRECTED)
    require(row["pull"] in ("toward", "unclear") or row["corrected_low"] == "na", f"{where}: if pull is away, write na in corrected_low and corrected_high")
    require(row["low"] == "na" or row["estimate"] != "na", f"{where}: limits without an estimate")
    require((row["low"] == "na") == (row["p_under_05"] != "na"), f"{where}: p_under_05 is yes or no if there is no interval, and na if there is one")
    risk = number(row["control_risk"], f"{where} control_risk")
    require(risk is None or 0 < risk < 1, f"{where}: control_risk is a fraction between 0 and 1. Write na if nobody had the event")


def inside(low, high, bounds):
    return None not in (low, high, bounds) and bounds[0] < low and high < bounds[1]


def side(row):
    """The side of 1 a study is clearly on. A P value stands in only when there is no interval."""
    est, low, high = as_ratio(row)
    if low is None:
        low = high = est if row.get("p_under_05") == "yes" else None
    return None if low is None else "below 1" if high < 1 else "above 1" if low > 1 else None


def not_negligible(row, setting):
    """Why a study cannot support a negligible effect, or nothing if it can."""
    if setting["bounds"] is None:
        return "no range was set in time"
    if row["measure"] in ("other", "na"):
        return "its result is not on the scale of the range"
    _, low, high = as_ratio(row)
    if not inside(low, high, setting["bounds"]):
        return "it has no 95% interval" if low is None else "its interval is not inside the range"
    if row["pull"] != "away" and not inside(*as_ratio(row, CORRECTED)[1:], setting["bounds"]):
        return "its main error could hide an effect, and no analysis that deals with that error lies inside the range"
    return ""


def too_small(row, setting):
    """Is the interval too wide to fit inside the range wherever it sits?"""
    _, low, high = as_ratio(row)
    bounds = setting["bounds"]
    return None not in (low, bounds) and high * bounds[0] >= low * bounds[1]


def contradicts(row, label, setting):
    """Does a study's own result rule out this label?"""
    _, low, high = as_ratio(row)
    bounds = setting["bounds"]
    if label.endswith("negligible effect"):
        return low is not None and (high <= bounds[0] or low >= bounds[1])
    expected = setting["predicted"] if label == "Convergent for" else {"below 1": "above 1", "above 1": "below 1"}[setting["predicted"]]
    return side(row) not in (None, expected) or inside(low, high, bounds)


# Two studies

def from_means(mean1, low1, high1, mean2, low2, high2):
    """The ratio of two independent results and its 95% interval, worked out on the log scale."""
    require(0 < low1 <= mean1 <= high1 and 0 < low2 <= mean2 <= high2, "Give each result and its 95% limits, all above 0")
    half = math.hypot(math.log(high1 / low1), math.log(high2 / low2)) / 2
    ratio = mean1 / mean2
    return ratio, ratio * math.exp(-half), ratio * math.exp(half)


def compare(left, right, setting):
    """The first result divided by the second, or nothing if they cannot be divided."""
    numbers = as_ratio(left) + as_ratio(right)
    if setting["scale"] == "direction only" or "other" in (left["measure"], right["measure"]) or None in numbers or min(numbers) <= 0:
        return None
    return from_means(*map(float, numbers))


def pattern(left, right, setting):
    """What two results show together. The first answer that fits is the one used."""
    if not any(not_negligible(row, setting) for row in (left, right)):
        return "negligible"
    sides = side(left), side(right)
    if sides[0] and sides[0] == sides[1]:
        return "for" if sides[0] == setting["predicted"] else "against"
    ratio = compare(left, right, setting)
    if (ratio and not ratio[1] <= 1 <= ratio[2]) or (all(sides) and sides[0] != sides[1]):
        return "discordant"
    return "inconclusive"


def judge(pair, left, right, setting):
    """The pair's label, with the method's questions asked in order, and what the numbers alone show."""
    fits, groups = {left["fits"], right["fits"]}, {left["approach"], right["approach"]}
    answers = {"fit": "different" if "no" in fits else "unknown" if "unclear" in fits else "same", "data": pair["data"],
               "methods": "unknown" if "other" in groups else "same" if len(groups) == 1 else "distinct", "bias": pair["bias"]}
    found, stopped = pattern(left, right, setting), False
    for name, passed, _ in method.RULES:
        answers[name] = "na" if stopped else answers[name]
        stopped = stopped or answers[name] != passed
    answers["pattern"] = "na" if stopped else found
    return {"label": method.decision(answers, prior_bounds=setting["bounds"] is not None), "found": found}


def shown(row):
    """A pair's label for the report. Two studies with one method can still agree or not, so say which."""
    return f"{row['label']} ({row['found']})" if row["label"] == "Replication only" else row["label"]


# Searching and choosing

def check_recall(p):
    data = table(p["root"] / "inputs/recall.tsv", "recall")
    for row in data:
        coded(row, "recall.tsv", "recalled")
    complete("recall.tsv", (f"{r['who']} {r['question']}" for r in data), {f"{who} {q}" for who in PEOPLE for q in p["claims"]}, "person and question")
    latest = max(moment(r["utc"], "recall.tsv") for r in data)
    require(latest <= datetime.now(timezone.utc), "recall.tsv: a time is still to come. Write when each row was filled in, in UTC")
    return data, latest


def check_searches(p):
    runs = index(table(p["root"] / "inputs/searches.tsv", "searches"), "slot")
    require(set(runs) == set(p["slots"]), f"searches.tsv needs one row for each of the {len(p['slots'])} slots")
    listed = {(r["question"], r["pmid"]): r["found_by"] for r in table(p["root"] / "inputs/to-screen.tsv", "to-screen")}
    for slot, run in runs.items():
        found = sum(slot in names.split() for names in listed.values())
        require(run["hits"] == str(found), f"{slot}: the search found {run['hits']} records, but to-screen.tsv lists {found}")
    return runs, listed


def check_screening(p, listed):
    data, names = table(p["root"] / "inputs/screening.tsv", "screening"), {}
    complete("screening.tsv", (f"{r['question']} {r['pmid']}" for r in data), {" ".join(key) for key in listed}, "record in to-screen.tsv")
    for row in data:
        where = f"screening.tsv, {row['question']} {row['pmid']}"
        require(row["found_by"] == listed[row["question"], row["pmid"]], f"{where}: copy found_by from to-screen.tsv without changing it")
        if row["slots"] == "na":
            require(all(row[k] == "na" for k in ("family", "approach", "people")), f"{where}: it fits no slot, so write na in family, approach and people")
            continue
        coded(row, where, "approach")
        first = names.setdefault(" ".join(row["family"].casefold().split()), row["family"])
        require(row["family"].casefold() not in ("na", "n/a", "none", "unknown"), f"{where}: give the study a name in family. Reports that share people share the name")
        require(row["family"] == first, f"{where}: {row['family']} and {first} look like one study. Spell the name one way")
        require(set(row["slots"].split()) <= set(row["found_by"].split()), f"{where}: it can only fill a slot whose search found it")
        require(row["people"].isdigit(), f"{where}: people is a whole number without commas. Write 0 if it doesn't make the question's comparison")
    return data


def pick(p, screening):
    """The largest study that fits each slot, in order. Nobody's data fills two slots of one question."""
    chosen = {}
    for slot in p["slots"]:
        used = {row["family"] for s, row in chosen.items() if s[:-1] == slot[:-1]}
        options = [r for r in screening if slot in r["slots"].split() and r["family"] not in used]
        if options:
            chosen[slot] = min(options, key=lambda r: (-int(r["people"]), int(r["pmid"])))
    return chosen


def pairs_of(p, slots):
    return [pair for q in p["claims"] for pair in combinations([s for s in sorted(slots) if s[:-1] == q], 2)]


def comparable(p, chosen):
    """Pairs that can compare two methods, going by the screener's table."""
    return [pair for pair in pairs_of(p, chosen) if all(int(chosen[s]["people"]) for s in pair)
            and "other" not in (groups := {chosen[s]["approach"] for s in pair}) and len(groups) == 2]


def unread(chosen, screening):
    taken = {(slot[:-1], row["pmid"]) for slot, row in chosen.items()}
    return [r for r in screening if r["slots"] != "na" and (r["question"], r["pmid"]) not in taken]


# Reading

def check_link(row, where):
    coded(row, where, "design")
    linked = row["design"] in ("linked", "within")
    for key, choices in (("order", "before after unclear" if linked else "na"), ("risk", "complete selected unclear" if linked else "na"),
                         ("analysis", "association correlate mediation isolated" if linked else "none")):
        require(row[key] in choices.split(), f"{where}: with design {row['design']}, {key} should be one of: {choices}")


def reading(p, name, chosen):
    """Load one person's three tables and work out the label of every pair."""
    results, links, pairs = (table(p["root"] / f"inputs/{name}/{kind}.tsv", kind) for kind in ("results", "links", "pairs"))
    for kind, data in (("results", results), ("links", links)):
        complete(f"{name}/{kind}.tsv", (r["slot"] for r in data), set(chosen), "study in to-read.tsv")
    keys = [tuple(sorted((r["left"], r["right"]))) for r in pairs]
    complete(f"{name}/pairs.tsv", map(" ".join, keys), set(map(" ".join, pairs_of(p, chosen))), "pair of studies within a question")
    results, links, pairs = index(results, "slot"), index(links, "slot"), dict(zip(keys, pairs))
    for slot in chosen:
        where, pmid = f"{name}/results.tsv {slot}", chosen[slot]["pmid"]
        require(results[slot]["pmid"] == pmid, f"{where}: the reading list says PMID {pmid}, not {results[slot]['pmid']}. "
                                               "Unless that is only a typing error, redo this study's rows in every table")
        check_result(results[slot], p["ranges"][slot[:-1]]["scale"], where)
        check_link(links[slot], f"{name}/links.tsv {slot}")
    for (a, b), row in pairs.items():
        coded(row, f"{name}/pairs.tsv {a} {b}", "data", "bias")
        row |= judge(row, results[a], results[b], p["ranges"][a[:-1]])
    return dict(results=results, links=links, pairs=pairs)


def differences(one, other):
    """Every study or pair where two versions differ, and where."""
    def same(name, a, b):
        return a == b or (name in NUMBERS and name not in CODES and number(a, name) == number(b, name))
    found = {}
    for kind, names in (("results", ["fits", "approach", "pull", *NUMBERS[:-1]]), ("links", ["design", "order", "risk", "analysis"])):
        for slot, row in one[kind].items():
            found.setdefault(slot, []).extend(n for n in names if not same(n, row[n], other[kind][slot][n]))
    for pair, row in one["pairs"].items():
        found[" ".join(pair)] = [n for n in ("data", "bias", "label") if row[n] != other["pairs"][pair][n]]
    return {item: names for item, names in sorted(found.items()) if names}


def settle(p, readers, chosen):
    """The arbitrator's version, with the reason for each change and the points still in dispute."""
    final, changes = reading(p, "final", chosen), {}
    for c in table(p["root"] / "inputs/final/changes.tsv", "changes"):
        coded(c, f"changes.tsv, {c['item']}", "weight")
        item = " ".join(sorted(c["item"].split()))
        require(item not in changes and item in {*chosen, *map(" ".join, final["pairs"])}, "changes.tsv: use each study or pair once, such as F01a or F01a F01b")
        changes[item] = c
    differ = {(item, name) for reader in readers for item, names in differences(reader, final).items() for name in names}
    needed = {item for item, _ in differ}
    agreed = {" ".join(pair) for pair, row in final["pairs"].items() if "unknown" in (row["data"], row["bias"])} - needed
    agreed |= {s for s in chosen if all(t["results"][s]["access"] == "none" for t in (*readers, final))}
    closed = sorted(item for item in agreed & changes.keys() if changes[item]["weight"] == "open")
    require(not closed, f"changes.tsv: don't write open for {', '.join(closed)}. You and both readers call the same point unclear or unknown, so it isn't a dispute")
    require(needed <= changes.keys(), f"changes.tsv has no reason for {', '.join(sorted(needed - changes.keys()))}")
    minor = {item for item, c in changes.items() if c["weight"] == "minor"}
    require(minor <= needed, f"changes.tsv lists {', '.join(sorted(minor - needed))} as minor, but nothing that needs a row differs there. "
                             "Only a material correction or an open dispute can stay")
    relabelled = sorted(item for item in minor if (item, "label") in differ)
    require(not relabelled, f"changes.tsv: a changed pair label is never minor. Write material or open for {', '.join(relabelled)}")
    return final | dict(changes=changes, open=sorted(item for item, c in changes.items() if c["weight"] == "open"), contrary=[])


# Answers

def short(value):
    """Two decimals, or as many as it takes not to print 1 for a number that isn't 1, or 0 for one that isn't 0."""
    for places in range(2, 28):
        text = value.quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP)
        if text == value or text not in (0, 1):
            break
    return text


def show(row):
    est, low, high = as_ratio(row)
    if est is None:
        return "no estimate"
    return f"{short(est)} " + (f"({short(low)} to {short(high)})" if low is not None else f"(no interval{', P below 0.05' if row['p_under_05'] == 'yes' else ''})")


def answer(final, question, setting, without=()):
    """One answer for a question, with a note for whatever speaks against it. Nothing is counted or pooled."""
    results = final["results"]
    fitting = [s for s in sorted(results) if s[:-1] == question and results[s]["fits"] != "no"]
    kept = [s for s in fitting if s not in without]
    before, after = ({results[s]["approach"] for s in group} for group in (fitting, kept))
    judged = {pair: judge(final["pairs"][pair], *(results[s] for s in pair), setting) for pair in combinations(kept, 2)}
    labels = list(dict.fromkeys(map(shown, judged.values())))
    converged, notes = [x for x in labels if x.startswith("Convergent")], []
    if len(before - {"other"}) > len(after) == 1 and after != {"other"}:  # other never counted as a method
        text = "One method left, so no triangulation. " + "; ".join(f"{s} {show(results[s])}" for s in kept)
    elif len(kept) < 2:
        verb = "is left" if without else "addresses the question"
        text = "Insufficient evidence. " + (f"Only {kept[0]} {verb}: {show(results[kept[0]])}" if kept else f"No study {verb}")
    elif "Discordant" in labels:
        text = "Discordant"
    elif len(converged) != 1:
        text = "Mixed: " + " / ".join(converged) if converged else " / ".join(labels)
    else:
        text = converged[0]
        carriers = {s for pair, found in judged.items() if found["label"] == text for s in pair}
        against = [s for s in kept if s not in carriers and contradicts(results[s], text, setting)]
        unread = [r["pmid"] for r in final["contrary"] if r["question"] == question and contradicts(r, text, setting)]
        notes += [f"but contradicted by {' and '.join(against)}"] if against else []
        notes += [f"contrary evidence not read in full (PMID {', '.join(unread)})"] if unread else []
    disputed = [item for item in final["open"] if item.startswith(question) and not set(item.split()) & set(without)]
    notes += [f"still in dispute ({'; '.join(disputed)})"] if disputed else []
    return ", ".join([text, *notes])


def answers(p, final):
    return {q: answer(final, q, setting) for q, setting in p["ranges"].items()}


def speaks_against(row, text, setting):
    """Does another report contradict the answer, and how? Only an answer that converged and a 95% interval can show it."""
    label = text.split(",")[0]
    if not label.startswith("Convergent"):
        return "Doesn't apply"
    if row["low"] == "na":
        return "Can't tell"
    if not contradicts(row, label, setting):
        return "No"
    return "Yes, it lies " + ("outside the negligible range" if label.endswith("negligible effect") else
                              "inside the negligible range" if inside(*as_ratio(row)[1:], setting["bounds"]) else "on the other side of 1")


def sensitivity(p, final, question, chosen, known):
    setting, results = p["ranges"][question], final["results"]
    used = [s for s in sorted(results) if s[:-1] == question and results[s]["fits"] != "no"]
    out = [(f"Without {s} ({chosen[s]['family']})", {s}) for s in used]
    out += [(f"Without the method: {m}", {s for s in used if results[s]["approach"] == m}) for m in dict.fromkeys(results[s]["approach"] for s in used)]
    out += [("Without studies someone knew before", {s for s in used if s in known}),
            ("Without studies read only as an abstract, or not at all", {s for s in used if results[s]["access"] in ("abstract", "none")})]
    rows = [(name, answer(final, question, setting, drop) if drop else "Nothing to leave out") for name, drop in out]
    if setting["other"]:
        rows.append((f"With the range the reviewers preferred, {setting['other_range']}",
                     answer(final, question, setting | {"bounds": setting["bounds"] and setting["other"]})))
    return rows


def pass_marks(readers, final, able):
    """The checks set beforehand. Five sixths rounds up, and the other limits round down."""
    studies, pairs = list(final["results"]), list(final["pairs"])
    (a, b), n, m = readers, len(studies), len(pairs)
    design = sum(a["links"][s]["design"] == b["links"][s]["design"] for s in studies)
    same = {k for k in pairs if a["pairs"][k]["label"] == b["pairs"][k]["label"]}
    changed = {item for item, c in final["changes"].items() if c["weight"] != "minor"}
    abstracts = sum(final["results"][s]["access"] in ("abstract", "none") for s in studies)

    def least(count, total):
        limit = -(-5 * total // 6)
        return f"{count} of {total}", f"At least {limit}", ("Passed" if count >= limit else "Missed") if total else "Not evaluated"

    def most(count, total, part):
        return f"{count} of {total}", f"At most {total // part}", ("Passed" if count <= total // part else "Missed") if total else "Not evaluated"
    return [("Readers gave the same direct-evidence code", *least(design, n)), ("Readers gave the same pair label", *least(len(same), m)),
            ("Studies materially changed or still disputed", *most(len(changed & set(studies)), n, 5)),
            ("Pairs materially changed or still disputed", *most(len(changed - set(studies)), m, 5)),
            ("Studies read only as an abstract, or not at all", *most(abstracts, n, 3)),
            ("Same label, on pairs that can compare two methods", f"{len(same & set(able))} of {len(able)}", "No pass mark, too few pairs", "Shown only"),
            ("Clinical review by a person", "None recorded", "Needed before the method counts as validated", "Not evaluated")]


# The report

def grid(head, body):
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return lines + ["| " + " | ".join(str(c).replace("|", "\\|") for c in row) + " |" for row in body] + [""]


def rules_out(left, right, setting):
    """The largest change that two negligible results still allow, in the words the rules ask for."""
    rows = [([v for names in (MAIN, CORRECTED) for v in as_ratio(r, names)[1:] if v is not None], number(r["control_risk"], "control_risk")) for r in (left, right)]
    risks = [risk for _, risk in rows if risk is not None]
    per_1000 = setting["scale"] == "risk ratio" and risks
    scale = [1000 * (risk if risk is not None else max(risks)) if per_1000 else 100 for _, risk in rows]
    down = max(0, math.ceil(max(k * (1 - min(limits)) for k, (limits, _) in zip(scale, rows))))
    up = max(0, math.ceil(max(k * (max(limits) - 1) for k, (limits, _) in zip(scale, rows))))
    return "both studies rule out more than " + (f"{down} fewer or {up} more cases per 1,000 people" if per_1000 else f"{down}% lower or {up}% higher")


def details(pair, row, final, setting):
    """What the numbers in one pair show, in one line."""
    results = [final["results"][s] for s in pair]
    if any(r["fits"] == "no" for r in results):
        return "Not compared"
    notes = [f"{s} {show(r)}" for s, r in zip(pair, results)]
    ratio = compare(*results, setting)
    if ratio:
        notes.append("first divided by second {} ({} to {})".format(*(short(Decimal(v)) for v in ratio)))
        if row["found"] in ("for", "against") and not ratio[1] <= 1 <= ratio[2]:
            notes.append("they agree on the direction but not on the size")
    if any(pattern(*results, setting | {"bounds": bounds}) == "negligible" for bounds in (setting["bounds"], setting["bounds"] and setting["other"])):
        notes += [f"{s} is {'below' if est < 1 else 'above' if est > 1 else 'exactly'} 1" for s, r in zip(pair, results) for est in as_ratio(r)[:1]]
        notes.append(rules_out(*results, setting))
    elif all(inside(*as_ratio(r)[1:], setting["bounds"]) for r in results):
        notes += [f"{s} cannot support a negligible effect because {why}" for s, r in zip(pair, results) if (why := not_negligible(r, setting))]
    return "; ".join(notes)


def listed(names):
    return " and ".join(filter(None, (", ".join(names[:-1]), names[-1])))


def people(row):
    return f"{int(row['people']):,}" if int(row["people"]) else "None for this comparison"


def when(entry):
    return f"{moment(entry['utc'], 'lock.json'):%d %B %Y, %H:%M} UTC"


def bottom_line(p, found, able, marks):
    """What the methods showed, then whether the reading can be repeated. Leaves out what doesn't apply."""
    ways = {"Convergent for": "for the prediction", "Convergent against": "against the prediction", "Convergent on a negligible effect": "on a negligible effect"}
    tested = [q for q in p["claims"] if any(a[:-1] == q for a, _ in able)]
    clean = [f"{q} {ways[found[q]]}" for q in tested if found[q] in ways]
    marred = [q for q in tested if found[q].startswith("Convergent") and found[q] not in ways]
    split = [q for q in p["claims"] if found[q].startswith(("Discordant", "Mixed"))]
    others = [q for q in p["claims"] if q not in tested]
    missed, unsure = ([m[0] for m in marks[:5] if m[3] == outcome] for outcome in ("Missed", "Not evaluated"))
    return " ".join(filter(None, (
        f"Different methods converged on {len(clean)} of {len(tested)} question{'s' if len(tested) != 1 else ''}{f' ({listed(clean)})' if clean else ''}."
        if tested else "No question had two studies that could compare methods.",
        split and f"Results conflict or are mixed on {listed(split)}.",
        marred and f"{listed(marred)} converged{' too' if clean else ''}, but contrary evidence or an open dispute keeps {'them' if len(marred) > 1 else 'it'} out of the count.",
        tested and others and f"The screener found no two studies that could compare methods for {listed(others)}, so the count leaves {'them' if len(others) > 1 else 'it'} out.",
        "The reading is not yet repeatable, so the next step is to revise the rules." if missed or unsure else "The reading met its repeatability marks.",
        missed and f"Missed: {'; '.join(missed)}.", unsure and f"Not evaluated: {'; '.join(unsure)}.",
        "No clinician has reviewed it, so expansion stays on hold.")))


def render(p, recall, runs, screening, chosen, readers, final, words):
    results, able, found = final["results"], comparable(p, chosen), answers(p, final)
    known = {s for s in results for r in (*readers, final) if r["results"][s]["known"] == "yes"}
    marks = pass_marks(readers, final, able)
    out = ["# Results of the third pilot", "",
           f"**Rules locked {when(p['locks'][0])}** · [Rules](../protocol/AMENDMENT-1.md) · [Reading guide](../protocol/READING.md) · [Who filled each role](../README.md#where-it-stands) · Written by `tools/pilot.py`", "",
           f"> **Bottom line.** {bottom_line(p, found, able, marks)}", "",
           "[What each answer means](../protocol/READING.md#how-a-question-gets-its-answer). For and against refer to the prediction under each question.", ""]
    body = []
    for q in p["claims"]:
        mine = [(" and ".join(k), row) for k, row in sorted(final["pairs"].items()) if k[0][:-1] == q]
        carry = "Discordant" if found[q].startswith("Discordant") else "Convergent"
        linked = [s for s, row in sorted(final["links"].items()) if s[:-1] == q and row["design"] == "linked"]
        body.append((f"[{q}](#{q.lower()})", p["claims"][q]["function"], found[q], words[q]["statement"],
                     "; ".join(k for k, row in mine if row["label"].startswith(carry)) or "None",
                     "; ".join(f"{k}: {shown(row)}" for k, row in mine if not row["label"].startswith(carry)) or "None", ", ".join(linked) or "None"))
    out += grid(("Question", "Function", "Do different methods agree?", "What the studies show", "Pairs that carry the answer", "Other pairs",
                 "Studies that linked the measurement to the event in the same people"), body)
    out += ["## Was the reading repeatable?", ""] + grid(("Check", "Result", "Pass mark", "Outcome"), marks)
    out += ["Agreement between readers shows that the rules can be repeated. It does not show that the answers are right.", ""]
    body = [(item, c["weight"], c["reason"]) for item, c in final["changes"].items() if c["weight"] != "minor"]
    out += ["## What the arbitrator changed or left open", ""] + (grid(("Study or pair", "Weight", "Reason"), body) if body else ["Nothing material.", ""])
    for q, claim in p["claims"].items():
        out += question_section(p, q, claim, found[q], words[q], screening, chosen, final, known)
    out += ["## Other reports that fit", "", "The screener checked only their abstracts. Only a 95% interval can contradict an answer, and only if that answer converged.", ""]
    abstracts, same = {(r["question"], r["pmid"]): r for r in final["contrary"]}, {(slot[:-1], row["family"]): slot for slot, row in chosen.items()}
    body = [(q, r["pmid"], r["family"] + (f" (shares people or data with {same[q, r['family']]})" if (q, r["family"]) in same else ""), people(r), abstract["reason"],
             "None given" if abstract["low"] == "na" else "{} to {}".format(*map(short, as_ratio(abstract)[1:])), speaks_against(abstract, found[q], p["ranges"][q]))
            for r in unread(chosen, screening) for q in [r["question"]] for abstract in [abstracts[q, r["pmid"]]]]
    head = ("Question", "PMID", "Study", "People", "What its abstract reports", "95% interval as a ratio, in the question's order", "Contradicts the answer?")
    out += grid(head, body) if body else ["None.", ""]
    out += ["## Who already recalled a likely result", ""]
    out += grid(("Question", "Answered yes before the search"),
                [(q, ", ".join(r["who"] for r in recall if r["question"] == q and r["recalled"] == "yes") or "Nobody") for q in p["claims"]])
    out += ["## Limits", "", "- The searches are narrow. This is not a systematic review.",
            "- Neither the rules nor the reading was blind. Compare each answer with the row that leaves out studies someone knew before."]
    out += [f"- PubMed changed or ignored part of the {slot} search: {run['warnings']}" for slot, run in sorted(runs.items()) if run["warnings"] != "na"]
    out += [f"- The rules were locked again on {when(new)}: {new['reason'].rstrip('.')}. Files changed: {', '.join(differing(old['sha256'], new['sha256']))}"
            for old, new in zip(p["locks"], p["locks"][1:])]
    out += [f"- The {stage} tables were locked again on {when(new)}. Files changed: {', '.join(differing(old['sha256'], new['sha256']))}"
            for stage, past in history(p["root"]).items() for old, new in zip(past, past[1:])]
    if any(r["range"] != "na" and r["bounds"] is None for r in p["ranges"].values()):
        out.append("- The negligible ranges were set or changed after the first search, so no answer could be a negligible effect.")
    return "\n".join(out) + "\n"


def question_section(p, q, claim, text, words, screening, chosen, final, known):
    setting, results = p["ranges"][q], final["results"]
    slots = [s for s in p["slots"] if s[:-1] == q]
    filled = [s for s in slots if s in chosen]
    records = [r for r in screening if r["question"] == q]
    fitting = [r for r in records if r["slots"] != "na"]
    pulls = dict(toward="This would make the effect look smaller than it is", away="This would make the effect look bigger than it is",
                 unclear="Which way this pushes the result is unclear")
    out = [f"## {q}", "", f"**{claim['target']}**", "", f"**Prediction** · {claim['prediction']} A ratio {setting['predicted']} supports it.", "", f"**Answer** · {text}. {words['statement']}", "",
           f"**Strongest rival** · {words['rival']}", "", f"**What would change this** · {words['would_change']}", "",
           f"**Negligible range** · {'None' if setting['range'] == 'na' else setting['range']}. {setting['must_say']}", "",
           f"**Studies** · The searches found {len(records)} records, and {len(fitting)} fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)", ""]
    if not filled:
        return out + ["No study fits this question's slots.", ""]

    def numbers(r):
        if "na" in (r["measure"], r["estimate"]):
            return "None"
        return f"{r['measure']} {r['estimate']}" + (", no interval" if r["low"] == "na" else f" ({r['low']} to {r['high']})")

    def error(r):
        _, low, high = as_ratio(r, CORRECTED)
        return f"{r['error'].rstrip('.')}. {pulls[r['pull']]}" + ("" if low is None else f". Corrected analysis: {short(low)} to {short(high)}")
    out += grid(("Study", "People at screening", "What it compared", "Fits the question?", "Method", "Result used", "As a ratio, in the question's order", "Main error", "Known before?",
                 "How much was read, and where the numbers are"),
                [(f"{s} · {chosen[s]['family']} (PMID {chosen[s]['pmid']})", people(chosen[s]), r["compared"], r["fits"], r["approach"], numbers(r),
                  "na" if r["measure"] == "na" else show(r), error(r), "yes" if s in known else "no", f"{r['access']}: {r['locator']}") for s, r in ((s, results[s]) for s in filled)])
    small = [s for s in filled if results[s]["fits"] != "no" and too_small(results[s], setting)]
    out += [f"- {s} is empty. " + ("Every study that fits it shares people or data with another slot." if any(s in r["slots"].split() for r in fitting) else "No study fits it.")
            for s in slots if s not in filled]
    out += [f"- Studies too small to show a negligible effect: {', '.join(small)}."] if small else []
    out += ([""] if out[-1] else []) + [f"**Direct evidence** · {claim['bridge']} [What the codes mean](../../pilot-v2/protocol/READING.md)", ""]
    out += grid(("Study", "Measurement and event", "Direct evidence", "Reason"),
                [(s, f"{r['measurement']} → {r['event']}", r["design"] if r["analysis"] == "none" else
                  f"{r['design']}, {r['analysis']}, order {r['order']}, risk set {r['risk']}", r["reason"]) for s, r in ((s, final["links"][s]) for s in filled)])
    mine = [(k, row) for k, row in sorted(final["pairs"].items()) if k[0][:-1] == q]
    if mine:
        out += grid(("Pair", "Label", "What the numbers show", "Reason"),
                    [(" and ".join(k), shown(row), details(k, row, final, setting), row["reason"]) for k, row in mine])
    return out + grid(("What if?", "Answer"), sensitivity(p, final, q, chosen, known))


# Steps

def history(root):
    """Every time a step was locked, oldest first."""
    path = root / "inputs/frozen.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def frozen(p, stage):
    """Is this step locked? Stops if one of its tables changed afterwards, unless the rules were locked again since."""
    past = history(p["root"]).get(stage)
    if not past:
        return False
    files = {name: p["root"] / f"inputs/{name}.tsv" for name in past[-1]["sha256"]}
    changed = differing(past[-1]["sha256"], {name: digest(path) for name, path in files.items() if path.exists()})
    if changed and moment(p["locks"][-1]["utc"], "lock.json") > moment(past[-1]["utc"], "frozen.json"):
        return False
    require(not changed, f"Changed after being locked: {', '.join(changed)}. Restore the files, or explain the correction in a new file such as "
                         f"{next_amendment(p['locks'][-1]['sha256'])}, run --lock and then --freeze")
    return True


def freeze(p, stage):
    """Lock one step's tables and say which files they are. Earlier locks of the same step stay on file."""
    inputs = p["root"] / "inputs"
    if stage == "screening":
        screening = table(inputs / "screening.tsv", "screening")
        (inputs / "to-read.tsv").unlink(missing_ok=True)
        write_table(inputs / "to-read.tsv", "to-read", [
            dict(slot=slot, family=r["family"], pmid=r["pmid"], also=" ".join(
                x["pmid"] for x in screening if (x["question"], x["family"]) == (slot[:-1], r["family"]) and x["pmid"] != r["pmid"]) or "na")
            for slot, r in pick(p, screening).items()])
    record = history(p["root"])
    record.setdefault(stage, []).append({"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                         "sha256": {name: digest(inputs / f"{name}.tsv") for name in STAGES[stage]}})
    (inputs / "frozen.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return [f"inputs/{name}.tsv" for name in STAGES[stage]]


def check_contrary(p, rest):
    data, sizes = table(p["root"] / "inputs/contrary.tsv", "contrary"), {(r["question"], r["pmid"]): int(r["people"]) for r in rest}
    complete("contrary.tsv", (f"{r['question']} {r['pmid']}" for r in data), {f"{r['question']} {r['pmid']}" for r in rest}, "other report that fits")
    for row in data:
        where = f"contrary.tsv, {row['question']} {row['pmid']}"
        if {row[name] for name in ("measure", "flip", "low", "high")} != {"na"}:
            require(sizes[row["question"], row["pmid"]], f"{where}: its size is 0 in screening.tsv, so write na in measure, flip, low and high")
            require(row["low"] != "na", f"{where}: write na in measure, flip, low and high if the abstract gives no 95% interval")
            coded(row, where, "measure", "flip")
            require(row["measure"] in SCALES[p["ranges"][row["question"]]["scale"]], f"{where}: {row['measure']} belongs to another question")
            check_numbers(row, where)
    return data


def progress(p):
    """Check every table so far. Returns the next step, the stage that is ready to lock, and the report."""
    inputs = p["root"] / "inputs"

    def missing(*names):
        return [f"{name}.tsv" for name in names if not (inputs / f"{name}.tsv").exists()]
    for stage in STAGES:
        frozen(p, stage)  # stops here if a locked table was changed or deleted, whichever step it belongs to
    if missing("recall"):
        return "1. Recall. The screener, both readers and the arbitrator fill in inputs/recall.tsv", None, None
    recall, recalled = check_recall(p)
    searched = frozen(p, "search")
    if missing("searches", "to-screen"):
        return "2. Search. Run tools/search.py", None, None
    runs, listed = check_searches(p)
    if new := [slot for slot, run in runs.items() if run["query"] != p["searches"][slot]["query"]]:
        return f"2. Search. The query for {', '.join(new)} is new. Delete inputs/searches.tsv and inputs/to-screen.tsv, then run tools/search.py", None, None
    first = min(moment(utc, "The first search") for utc in [r["run_utc"] for r in runs.values()] + [x["utc"] for x in history(p["root"]).get("search", [])])
    require(recalled <= first, "recall.tsv has to be filled in before the first search")
    before = [x for x in p["locks"] if moment(x["utc"], "lock.json") < first]
    if not before or before[-1]["sha256"]["protocol/ranges.tsv"] != p["locks"][-1]["sha256"]["protocol/ranges.tsv"]:
        for setting in p["ranges"].values():
            setting["bounds"] = None
    if not searched:
        return "2. Search. Run --freeze to lock what it found", "search", None
    if missing("screening"):
        return "3. Screen. The screener fills in inputs/screening.tsv from inputs/to-screen.tsv", None, None
    screening = check_screening(p, listed)
    chosen = pick(p, screening)
    if not frozen(p, "screening"):
        return "3. Screen. The screening passes. Run --freeze to lock it and write the reading list", "screening", None
    fixed, readers, status = frozen(p, "reading"), [], ""
    for who in READERS:
        gone = missing(*(f"{who}/{kind}" for kind in ("results", "links", "pairs")))
        try:
            require(not gone, f"{who}: still missing {', '.join(gone)}")
            readers.append(reading(p, who, chosen))
            status += f"\n  {who}: all three tables pass"
        except ValueError as problem:
            status += f"\n  {problem}"
    if len(readers) < 2:
        return f"4. Read. Each reader fills in three tables:{status}", None, None
    if not fixed:
        return f"4. Read. When both readers say that they have finished, run --freeze to lock their tables:{status}", "reading", None
    if gone := missing(*STAGES["arbitration"]):
        lines = "".join(f"\n  {item}: {', '.join(names)}" for item, names in differences(*readers).items()) or " nothing"
        return (f"5. Arbitrate. The arbitrator checks every study and pair against the source. Still missing: {', '.join(gone)}. "
                f"Tell the arbitrator the rest only after they have settled their own answers. In codes, numbers and labels, the readers differ on:{lines}"), None, None
    final = settle(p, readers, chosen)
    if not frozen(p, "arbitration"):
        return "5. Arbitrate. The settled tables pass. Run --freeze to lock them", "arbitration", None
    rest = unread(chosen, screening)
    if missing("contrary"):
        return ("6. Contrary evidence. " + (f"The screener checks the abstracts of the {len(rest)} other reports that fit, and fills in inputs/contrary.tsv"
                                            if rest else "No other report fits, so save inputs/contrary.tsv with only its header line")), None, None
    final["contrary"] = check_contrary(p, rest)
    if not frozen(p, "contrary evidence"):
        return "6. Contrary evidence. The table passes. Run --freeze to lock it before the answers are shown", "contrary evidence", None
    if missing("conclusions"):
        lines = "".join(f"\n  {q}: {text}" + "".join(f"\n    {' and '.join(k)}: {shown(row)}. {details(k, row, final, p['ranges'][q])}"
                                                    for k, row in sorted(final["pairs"].items()) if k[0][:-1] == q) for q, text in answers(p, final).items())
        return f"7. Report. The arbitrator fills in inputs/conclusions.tsv to go with these answers and pairs:{lines}", None, None
    words = table(inputs / "conclusions.tsv", "conclusions")
    complete("conclusions.tsv", (r["question"] for r in words), set(p["claims"]), "question")
    require(not any("no effect" in row["statement"].lower() for row in words), "conclusions.tsv: say what the studies rule out, never 'no effect'")
    return "7. Report. Run --write", None, render(p, recall, runs, screening, chosen, readers, final, index(words, "question"))


# Calculators

def spread(ratio, error):
    """A ratio with its 95% interval, from its standard error on the log scale."""
    return ratio, ratio * math.exp(-Z * error), ratio * math.exp(Z * error)


def from_counts(events1, n1, events2, n2):
    """Risk ratio, from people followed for the event. Adds a half to each cell if one is empty, the usual correction."""
    require(0 <= events1 <= n1 > 0 and 0 <= events2 <= n2 > 0, "Each group needs people, and no more events than people")
    require(0 < events1 + events2 < n1 + n2, "Somebody has to have the event, and somebody has to escape it")
    if 0 in (events1, events2, n1 - events1, n2 - events2):
        events1, n1, events2, n2 = events1 + 0.5, n1 + 1, events2 + 0.5, n2 + 1
    return spread((events1 / n1) / (events2 / n2), math.sqrt(1 / events1 - 1 / n1 + 1 / events2 - 1 / n2))


def from_odds(cases1, others1, cases2, others2):
    """Odds ratio, from people chosen by whether they had the event. Adds a half to each cell if one is empty."""
    cells = cases1, others1, cases2, others2
    require(min(cells) >= 0 and all((cases1 + others1, cases2 + others2, cases1 + cases2, others1 + others2)), "Give the people with and without the event in each group")
    a, b, c, d = (n + 0.5 for n in cells) if 0 in cells else cells
    return spread(a * d / (b * c), math.sqrt(1 / a + 1 / b + 1 / c + 1 / d))


def from_rates(events1, time1, events2, time2):
    """Rate ratio, from events and person-time. Adds a half to both counts if one is 0."""
    require(min(events1, events2) >= 0 and max(events1, events2) > 0 and min(time1, time2) > 0, "Give the events and person-time of each group. Somebody has to have the event")
    if 0 in (events1, events2):
        events1, events2 = events1 + 0.5, events2 + 0.5
    return spread((events1 / time1) / (events2 / time2), math.sqrt(1 / events1 + 1 / events2))


def to_95(level, estimate, low, high):
    """Turn another interval for a ratio, such as 90%, into a 95% interval."""
    require(50 <= level < 100 and 0 < low <= estimate <= high, "Give the level in percent, then a ratio and its limits, all above 0")
    stretch = Z / NormalDist().inv_cdf(0.5 + level / 200)
    return estimate, estimate * (low / estimate) ** stretch, estimate * (high / estimate) ** stretch


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=HOME, help="folder with protocol/ and inputs/ (default: this pilot)")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--lock", metavar="REASON", help="lock the rules, or lock them again after a new amendment")
    action.add_argument("--freeze", action="store_true", help="lock the tables of the step just finished")
    action.add_argument("--write", action="store_true", help="write results/RESULTS.md")
    action.add_argument("--counts", nargs=4, type=int, metavar=("EVENTS1", "PEOPLE1", "EVENTS2", "PEOPLE2"), help="risk ratio and 95%% interval")
    action.add_argument("--odds", nargs=4, type=int, metavar=("CASES1", "OTHERS1", "CASES2", "OTHERS2"), help="odds ratio and 95%% interval")
    action.add_argument("--rates", nargs=4, type=float, metavar=("EVENTS1", "TIME1", "EVENTS2", "TIME2"), help="rate ratio and 95%% interval")
    action.add_argument("--means", nargs=6, type=float, metavar=("MEAN1", "LOW1", "HIGH1", "MEAN2", "LOW2", "HIGH2"),
                        help="ratio of two geometric means and 95%% interval")
    action.add_argument("--to-95", nargs=4, type=float, metavar=("LEVEL", "ESTIMATE", "LOW", "HIGH"), help="95%% interval from another level")
    args = parser.parse_args()
    for calculate, numbers in ((from_counts, args.counts), (from_odds, args.odds), (from_rates, args.rates), (from_means, args.means), (to_95, args.to_95)):
        if numbers:
            print("{:.3f} ({:.3f} to {:.3f})".format(*calculate(*numbers)))
            return
    root = args.root.resolve()
    if args.lock:
        rules(root)
        lock(root, args.lock)
    p = protocol(root)
    step, stage, text = progress(p)
    if args.freeze:
        require(stage, f"Nothing is ready to lock. Next is step {step}")
        before_locking(root)
        print(f"Locked {', '.join(freeze(p, stage))}")
        step, stage, text = progress(protocol(root))
    target = root / "results/RESULTS.md"
    if args.write:
        require(text, f"The report is not ready. Next is step {step}")
        target.parent.mkdir(exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(f"Rules locked {moment(p['locks'][-1]['utc'], 'lock.json'):%Y-%m-%d %H:%M} UTC and unchanged. "
          f"{len(p['claims'])} questions, {len(p['slots'])} slots.")
    if text and target.exists():
        require(target.read_text(encoding="utf-8") == text, "results/RESULTS.md does not match the tables. Run --write")
        print("The report matches the tables: results/RESULTS.md")
    else:
        print(f"Next step: {step}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as problem:
        sys.exit(f"Stopped: {problem}")
