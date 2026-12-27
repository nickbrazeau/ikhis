"""Build the offline IKHIS edition using the Python standard library."""

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT.parent / "research"
ARMS = ("HOST", "PATHOGEN", "CONTEXT")
DETAILS = ("locator", "outcome", "contrast", "denominator", "window",
           "estimate", "uncertainty", "qualification", "study")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def curated(name):
    return json.loads(read(ROOT / "data" / f"{name}.json"))


def table(path):
    with (RESEARCH / path).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t" if path.endswith(".tsv") else ","))


def index(rows, field="id"):
    result = {}
    for row in rows:
        key = row[field]
        require(re.fullmatch(r"[A-Za-z0-9.-]+", key), f"Invalid identifier {key!r}")
        require(key not in result, f"Duplicate {field} {key}")
        result[key] = row
    return result


def families():
    result = []
    for line in read(RESEARCH / "BLUEPRINT.md").splitlines():
        if re.match(r"\| F\d\d · ", line):
            label, capability, examples, distinction = map(str.strip, line.strip("|").split("|"))
            key, name = label.split(" · ")
            result.append(dict(id=key, name=name, capability=capability,
                               examples=examples, distinction=distinction))
    require([f["id"] for f in result] == [f"F{n:02}" for n in range(1, 13)],
            "Blueprint family table changed. Check the mapping before rebuilding.")
    return result


def dictionary():
    wording = defaultdict(list)
    for row in table("pilot/data/term_sources.csv"):
        wording[row["term_id"]].append(row["raised_term"])
    terms = []
    for row in table("pilot/data/terms.csv"):
        key = row["term_id"]
        aliases = sorted({a for a in wording[key] if a.casefold() != row["label"].casefold()})
        terms.append(dict(id=key, label=row["label"], type=row["type"],
                          definition=row["definition"], apart=row["keep_apart_from"],
                          parent=row["parent"], wording=row["source_wording"],
                          aliases=aliases, origin="First dictionary"))
    require(not (set(wording) - set(index(terms))), "Unmatched source wording")
    for row in table("pilot-v2/inputs/glossary.tsv"):
        terms.append(dict(id=row["term_id"], label=row["label"], type="study distinction",
                          definition=row["definition"], apart=row["keep_apart_from"],
                          aliases=[], origin="Second dictionary"))
    terms.extend(dict(row, origin="Atlas draft") for row in curated("terms"))
    by_key = index(terms)
    for key, words in curated("search_terms").items():
        require(key in by_key, f"Unknown search term {key}")
        t = by_key[key]
        t["aliases"] = list(dict.fromkeys(t["aliases"] + words))
    return sorted(terms, key=lambda row: (row["label"].casefold(), row["id"]))


def annotations(name, fields, key):
    """Read a keyed table. A dash explicitly marks an inapplicable or unavailable field."""
    rows = table(str(ROOT / 'data' / (name + '.tsv')))
    cols = [key, *fields]
    for r in rows:
        require(list(r) == cols and all(isinstance(r[c], str) and r[c].strip()
                                       for c in cols), f"Malformed row in {name}: {r.get(key)}")
        for c in fields:
            if r[c] == "-":
                r[c] = ""
    return index(rows, key)


def enrich(observations, studies, fields):
    context = annotations("context", fields, "observation")
    profiles = annotations("source_context", ("population_groups", "population_basis",
                           "study_setting", "age_headings", "registrations"), "source")
    regs = annotations("registrations", ("name", "eligibility", "sites"), "id")
    require(set(context) == set(index(observations)), "Incomplete observation context")
    require(set(profiles) == set(index(studies)), "Incomplete source context")
    for row in observations:
        row["context"] = {k: context[row["id"]][k] for k in fields if context[row["id"]][k]}
    for row in studies:
        profile = profiles[row["id"]]
        for col in ("population_groups", "age_headings"):
            row[col] = profile[col].split("|") if profile[col] else []
        for col in ("population_basis", "study_setting"):
            row[col] = profile[col]
        row["registrations"] = profile["registrations"].split()
    for key, r in regs.items():
        r["url"] = f"https://clinicaltrials.gov/study/{key}"
    return list(regs.values())


def validate_context(data, entries, obs, sources, terms):
    fields = data["context_fields"]
    sides = {
        "HOST": {"site", "experiment", "readout"},
        "CONTEXT": {"site", "readout"},
        "PATHOGEN": {"site", "endpoint", "ascertainment", "etiology", "frame", "comparison"},
    }
    require(set(fields) == set.union(*sides.values()), "Unknown context fields")
    for k, rule in fields.items():
        require(rule["name"] and rule["meaning"] and rule["values"] and
                len(rule["values"]) == len(set(rule["values"])), f"Malformed context field {k}")
    for i, row in obs.items():
        ctx = row["context"]
        require(set(ctx) == sides[row["arm"]], f"{i} context inconsistent with arm")
        for k, v in ctx.items():
            require(v in fields[k]["values"], f"{i} invalid context value {k}={v}")
        if row["arm"] == "PATHOGEN":
            require(any(terms[t]["type"] in ("clinical event", "organism or syndrome")
                        for t in row["terms"]), f"{i} lacks an event or organism term")
    regs = index(data["registrations"])
    for k, r in regs.items():
        require(re.fullmatch(r"NCT[0-9]{8}", k) and r["url"] == f"https://clinicaltrials.gov/study/{k}",
                f"Invalid trial identifier {k}")
        nonempty(r, ("name",))
    groups = {"Pregnancy or postpartum", "Infants and toddlers", "Children and adolescents",
              "Adults", "Older adults"}
    studies = {o["study"] for o in obs.values()}
    referenced = set()
    for k, s in sources.items():
        references(s, "registrations", regs, required=False)
        referenced.update(s["registrations"])
        require(k.isdigit() or k in s["registrations"], f"{k} missing registry link to itself")
        references(s, "population_groups", groups, required=False)
        valid = ("Study description", "Registry baseline") if s["population_groups"] else ("",)
        require(s["population_basis"] in valid, f"{k} inconsistent age provenance")
        if s.get("includes"):
            references(s, "includes", studies)
    require(referenced == set(regs), "Unreferenced registry")
    for r in index(data["review"]).values():
        nonempty(r, ("title", "reason", "resolve"))
        require(r["status"] == "Withheld" and r["source"] not in sources and r["entry"] in entries,
                f"{r['id']} invalid withheld source")
        require(r["url"] == f"https://pubmed.ncbi.nlm.nih.gov/{r['source']}/", "Mismatched review link")
        for k in ("url", "notice_url"):
            if r.get(k):
                safe_url(r[k])


def collection():
    inventory = index(table("pilot-v2/results/inventory.csv"), "obs_id")
    evidence = index(table("pilot-v2/results/evidence.csv"), "obs_id")
    crosswalk = index(curated("crosswalk"))
    require(crosswalk.keys() == evidence.keys(), "Crosswalk must cover every prior comparison")
    observations = []
    for key, mapping in crosswalk.items():
        prior, checked = inventory[key], evidence[key]
        # The later evidence extraction takes precedence over the initial inventory.
        # In particular, the original P01-H2 source pointed to an unrelated paper.
        require(prior["study"] == checked["study"], f"{key} has conflicting study names")
        obs = {field: checked[field] for field in DETAILS}
        obs.update(mapping, arm=prior["arm"], prior=key)
        # Inventory tags can cover several outcomes in one paper. Use only the
        # curated terms for this result. Retain the older tags in history below.
        observations.append(obs)
    observations.extend(curated("observations"))
    # Pointers for looking up older definitions, deliberately outside the evidence set.
    history = []
    for key, row in inventory.items():
        checked = evidence.get(key)
        link = (checked["source"] if checked else row["amendment_url"] or row["source"])
        location = (checked["locator"] if checked else row["locator"])
        history.append(dict(id=key, study=row["study"], arm=row["arm"], use=row["use"],
                            measure=row["measure"], unit=row["unit"], scope=row["scope"],
                            terms=row["term_ids"].split(), url=link, locator=location,
                            amendment=row["amendment"], limit=row["amendment_limit"]))
    studies = curated("studies")
    sources = index(studies)
    for o in observations:
        o.setdefault("access", sources[o["source"]]["access"])
    fields = curated("context_fields")
    regs = enrich(observations, studies, fields)
    return dict(context_fields=fields, registrations=regs, review=curated("review"),
                edition=curated("edition"), families=families(), entries=curated("entries"),
                observations=observations, studies=studies,
                terms=dictionary(), history=history, plots=curated("plots"))


def nonempty(row, fields):
    for name in fields:
        value = row.get(name)
        require(isinstance(value, str) and value.strip(), f"{row['id']} missing {name}")


def references(row, field, allowed, required=True):
    ids = row[field]
    require(isinstance(ids, list) and (ids or not required), f"{row['id']} missing {field}")
    require(len(ids) == len(set(ids)), f"{row['id']} duplicates a {field} reference")
    for key in ids:
        require(key in allowed, f"{row['id']} unknown {field} reference {key}")


def safe_url(url):
    parts = urlparse(url)
    require(parts.scheme == "https" and parts.hostname and not re.search(r'[\s<>"\x00]', url),
            f"Expected an HTTPS citation, got {url!r}")


def validate(data):
    fam, entries, obs, sources, terms, history = (
        index(data[k]) for k in ("families", "entries", "observations", "studies", "terms", "history"))
    safe_url(data["edition"]["guidance"])
    for t in terms.values():
        nonempty(t, ("label", "type", "definition"))
        if t.get("parent"):
            require(t["parent"] in terms or t["parent"] in fam, f"{t['id']} unknown parent")
        seen = set()
        p = t
        while p:
            require(p["id"] not in seen, f"{t['id']} circular definition hierarchy")
            seen.add(p["id"])
            p = terms.get(p.get("parent"))
    for h in history.values():
        references(h, "terms", terms)
        safe_url(h["url"])
    for k, s in sources.items():
        nonempty(s, ("title", "access", "author", "journal", "url"))
        if k.isdigit():
            require(s["url"] == f"https://pubmed.ncbi.nlm.nih.gov/{k}/", f"Wrong PMID for {k}")
            nonempty(s, ("year",))
        else:
            require(re.fullmatch("NCT[0-9]{8}", k) and
                    s["url"] == f"https://clinicaltrials.gov/study/{k}?tab=results",
                    f"Wrong registry for {k}")
        for field in ("url", "reading", "notice_url"):
            if s.get(field):
                safe_url(s[field])
    for k, o in obs.items():
        nonempty(o, DETAILS + ("design", "setting", "population", "compartment", "role", "source", "access"))
        require(o["arm"] in ARMS, f"{k} unknown arm")
        require(o["source"] in sources, f"{k} unknown source")
        references(o, "terms", terms)
        if "prior" in o:
            require(o["prior"] in history, f"{k} unknown inventory record")
            if k == o["prior"]:
                s = sources[o["source"]]
                require(history[k]["url"] in (s.get("reading"), s["url"]),
                        f"{k} previous extraction points to a different paper")
    for key, plot in data["plots"].items():
        require(key in obs and plot.get("label"), f"Invalid plot {key}")
        require(len(plot["groups"]) == len(plot["values"]) == 2, f"{key} expects two groups")
        estimates = re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", obs[key]["estimate"])
        for value in plot["values"]:
            require(value in estimates, f"{key} plotted value or order disagrees with estimate")
            estimates = estimates[estimates.index(value) + 1:]
        require(any(float(v.replace(",", "")) > 0 for v in plot["values"]), f"{key} empty plot")
    require({o["source"] for o in obs.values()} == set(sources), "Unreferenced study")
    require({e["family"] for e in entries.values()} == set(fam), "Family coverage mismatch")
    used = set()
    for k, e in entries.items():
        nonempty(e, ("name", "question", "host", "clinical", "reading", "boundary"))
        references(e, "observations", obs)
        references(e, "terms", terms)
        references(e, "related", entries, required=False)
        require(any(terms[i]["type"] == "function" and terms[i].get("parent") == e["family"]
                    for i in e["terms"]), f"{k} lacks a function from its family")
        require(k not in e["related"], f"{k} related to itself")
        used.update(e["observations"])
        studies = {arm: {obs[i]["study"] for i in e["observations"] if obs[i]["arm"] == arm}
                   for arm in ARMS}
        kind = e["link"]
        require(kind in data["edition"]["links"], f"{k} unknown relationship")
        require(bool(studies["HOST"]) == (kind != "Clinical only") and
                bool(studies["PATHOGEN"]) == (kind != "HOST only"), f"{k} wrong arms")
        overlap = studies["HOST"] & studies["PATHOGEN"]
        if kind in ("Shared trial", "Shared cohort", "Individual follow-up"):
            require(overlap, f"{k} lacks a shared study")
        if kind == "Overlapping trials":
            # Pooled safety reports can extend an efficacy trial, or combine
            # several. A common source topic alone cannot establish overlap.
            member_studies = {study for i in e["observations"]
                              if obs[i]["arm"] == "PATHOGEN"
                              for study in sources[obs[i]["source"]].get("includes", [])}
            require(member_studies & studies["HOST"], f"{k} lacks a documented trial overlap")
        if kind == "Separate studies":
            require(not overlap, f"{k} has overlapping studies")
    require(used == set(obs), f"Unmatched observations {sorted(set(obs) - used)}")
    validate_context(data, entries, obs, sources, terms)
    return data


def linked(data):
    """Reverse indexes use references, never copies of an observation."""
    obs_entries, term_obs, term_entries, history = (defaultdict(list) for _ in range(4))
    for e in data["entries"]:
        for key in e["observations"]:
            obs_entries[key].append(e["id"])
        for t in e["terms"]:
            term_entries[t].append(e["id"])
    for o in data["observations"]:
        for t in o["terms"]:
            term_obs[t].append(o["id"])
    for row in data["history"]:
        for t in row["terms"]:
            history[t].append(row["id"])
    return obs_entries, term_obs, term_entries, history


def md(value):
    return (value.replace("\n", " ").replace("&", "&amp;").replace("<", "&lt;")
            .replace("[", r"\[").replace("]", r"\]").replace("|", r"\|").replace("*", r"\*"))


def start(data, title):
    info = data["edition"]
    return [f"# {title}", "",
            f"**{info['status']} · {info['date']} · v{info['version']}**", "",
            "[Overview](README.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · "
            "[Dictionary](DICTIONARY.md) · [Offline edition](index.html)", "",
            "Selected human studies. Independent clinical review is pending. "
            "This edition is for research and education.", ""]


def anchor(key):
    return f'<a id="{key.lower()}"></a>'


def link(path, key, label):
    return f"[{md(label)}]({path}#{key.lower()})"


def joinlinks(path, ids, items, label):
    return " · ".join(link(path, k, items[k][label]) for k in ids)


def article_address(src):
    key = src["id"]
    text = f"PMID {key}" if key.isdigit() else key
    parts = [f"[{text}]({src['url']})"]
    if src.get("doi"):
        parts.append(f"[DOI](https://doi.org/{src['doi']})")
    if src.get("pmc"):
        parts.append(f"[PMC](https://pmc.ncbi.nlm.nih.gov/articles/{src['pmc']}/)")
    if src.get("reading") and "pmc.ncbi.nlm.nih.gov" not in src["reading"]:
        parts.append(f"[Reviewed copy]({src['reading']})")
    return " · ".join(parts)


def markdown(data):
    questions, obs, studies, terms = (index(data[key]) for key in
                                     ("entries", "observations", "studies", "terms"))
    obs_entries, term_obs, term_entries, history = linked(data)
    counts = Counter(r["arm"] for r in obs.values())
    access = Counter(r["access"] for r in studies.values())
    atlas = start(data, "IKHIS · Human immune atlas")
    atlas += [
        f"{len(questions)} questions across {len(data['families'])} families · "
        f"{len(obs)} observations · {len(studies)} source records · {len(terms)} terms", "",
        "Read each question from either side. **HOST** covers defined perturbations in "
        "people, tissues and cells. **PATHOGEN** covers clinical events during altered "
        "immunity, including detection, progression and recovery. Supporting context "
        "stays separate. Follow the measurement links to study limits and primary sources.", "",
        f"Of the {len(studies)} source records, {access['Abstract']} rely on abstracts alone. "
        "Shared study populations and repeat observations cannot count as independent replications.", "",
        "| Function | Questions |", "|---|---|"]
    for f in data["families"]:
        ids = [k for k, q in questions.items() if q["family"] == f["id"]]
        atlas.append(f"| {f['id']} · {f['name']} | {joinlinks('', ids, questions, 'name')} |")
    atlas += ["", "## How the observations connect", ""]
    for name, note in data["edition"]["links"].items():
        atlas.append(f"- **{name}** — {note}")
    for f in data["families"]:
        atlas += ["", anchor(f["id"]), f"## {f['id']} · {f['name']}", "",
                  f"**{f['capability']}**", "", f"Keep distinct — {f['distinction'].lower()}.", ""]
        for k, q in questions.items():
            if q["family"] != f["id"]:
                continue
            atlas += [anchor(k), f"### {q['name']}", "", f"**{q['question']}**", ""]
            for arm, field in zip(ARMS, ("host", "clinical", None)):
                matches = [i for i in q["observations"] if obs[i]["arm"] == arm]
                if field:
                    atlas += [f"**{arm}** — {q[field]}", ""]
                if matches:
                    prefix = "Supporting context" if not field else "Evidence"
                    atlas += [prefix + " · " + joinlinks("EVIDENCE.md", matches, obs, "outcome"), ""]
            atlas += [f"**{q['link']}** — {q['reading']}", "", f"**Limits** — {q['boundary']}", "",
                      "Dictionary · " + joinlinks("DICTIONARY.md", q["terms"], terms, "label"), "",
                      "Related questions · " + joinlinks("", q["related"], questions, "name"), ""]
    ledger = start(data, "IKHIS · Observation ledger")
    ledger += [" · ".join(f"{counts[a]} {a}" for a in ARMS), "",
               "The clinical context, event definition and denominator belong to the result. "
               "An abstract-only record may omit details available in the full paper. "
               "Estimates retain the order of the stated comparison.", "",
               f"[IDSA expert guidance for covered immunomodulators]({data['edition']['guidance']}) "
               "is separate from these study summaries.", ""]
    for arm in ARMS:
        ledger += [f"## {arm}", ""]
        for k, o in obs.items():
            if o["arm"] != arm:
                continue
            src = studies[o["source"]]
            ledger += [anchor(k), f"### {k} · {md(o['outcome'])}", "",
                       f"**{md(o['estimate'])}** {md(o['uncertainty'])}", "",
                       f"- {o['design']} · {md(o['population'])} · {md(o['compartment'])}",
                       f"- Comparison — {md(o['contrast'])}", f"- Denominator — {md(o['denominator'])}",
                       f"- Window — {md(o['window'])}", f"- Limits — {md(o['qualification'])}", "",
                       f"{md(src['author'])} {src['year']} · *{md(src['title'])}* · {src['journal']}", "",
                       f"{article_address(src)} · {o['access']} · {md(o['locator'])}", ""]
            if src.get("notice"):
                label = f"[Correction]({src['notice_url']})" if src.get("notice_url") else "Correction"
                ledger += [f"> {label} · {src['notice']}", ""]
            ledger += ["Questions · " + joinlinks("ATLAS.md", obs_entries[k], questions, "name"), "",
                       "Terms · " + joinlinks("DICTIONARY.md", o["terms"], terms, "label"), ""]
    book = start(data, "IKHIS · Dictionary")
    book += ["An entry can have a definition before it has a study in this collection. "
             "Older record identifiers refer to the [prior inventory](../research/pilot-v2/results/inventory.csv). "
             "Use the offline edition to search the source wording and inspect those records.", ""]
    for k, t in terms.items():
        book += [anchor(k), f"### {md(t['label'])}", "",
                 f"*{t['type'].capitalize()} · {t['origin']}* · `{k}`", "", md(t["definition"]), ""]
        if t["apart"]:
            book += ["**Distinguish** — " + md(t["apart"]), ""]
        if t.get("aliases"):
            book += ["Also indexed under · " + md(" · ".join(t["aliases"])), ""]
        if t.get("wording"):
            book += ["Source wording · " + md(t["wording"]), ""]
        if t.get("parent"):
            parent = t["parent"]
            target = link("", parent, terms[parent]["label"]) if parent in terms else link("ATLAS.md", parent, parent)
            book += ["Broader concept · " + target, ""]
        if term_entries[k]:
            book += ["Questions · " + joinlinks("ATLAS.md", term_entries[k], questions, "name"), ""]
        if term_obs[k]:
            book += ["Evidence · " + joinlinks("EVIDENCE.md", term_obs[k], obs, "id"), ""]
        if history[k]:
            book += ["Prior inventory · " + ", ".join(history[k]), ""]
    return {filename: "\n".join(lines).rstrip() + "\n" for filename, lines in
            (("ATLAS.md", atlas), ("EVIDENCE.md", ledger), ("DICTIONARY.md", book))}


def offline(data):
    html = read(ROOT / "web/index.html")
    encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    for marker, body in (("STYLE", read(ROOT / "web/style.css")),
                         ("SCRIPT", read(ROOT / "web/app.js")), ("CATALOG", encoded)):
        token = f"/*{marker}*/"
        require(html.count(token) == 1, f"Missing or duplicate {token}")
        html = html.replace(token, body)
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace generated editions")
    parser.add_argument("--export", type=Path, help="also write the joined JSON catalog here")
    args = parser.parse_args()
    data = validate(collection())
    files = {**markdown(data), "index.html": offline(data)}
    stale = []
    for file, content in files.items():
        path = ROOT / file
        raw = content.encode("utf-8")
        if args.write:
            path.write_bytes(raw)
        elif not path.exists() or path.read_bytes() != raw:
            stale.append(file)
    if stale:
        sys.exit("Missing or outdated: " + ", ".join(stale) + ". Rebuild with --write.")
    if args.export:
        with args.export.open("x", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.write("\n")
    print("IKHIS", data["edition"]["version"], "·",
          ", ".join(f"{len(v)} {k}" for k, v in data.items() if k != "edition"))


if __name__ == "__main__":
    main()
