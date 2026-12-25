"""Write human-readable and machine-readable views from the same reconciled ledger."""
import csv
from io import StringIO
import json
from pathlib import Path

from analysis import ENTRIES

TEMPLATES = Path(__file__).resolve().parent / "templates"
LABEL = dict(group="Corresponding groups", linked="Same people", separate="Different samples",
             gap="Analysis missing", context="Context only", unpaired="Measurement missing",
             within="Within HOST")


def table(items):
    data = list(items)
    stream = StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(data[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    return stream.getvalue()


def json_text(data):
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def mdcell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def mdtable(header, data):
    body = [header, ["---"] * len(header), *data]
    return "\n".join("| " + " | ".join(map(mdcell, r)) + " |" for r in body)


def extra_sources(review):
    return [] if review["additional_sources"] == "-" else review["additional_sources"].split()


def source_label(url):
    if "pubmed.ncbi.nlm.nih.gov" in url:
        return "PMID " + url.rstrip("/").split("/")[-1]
    return url.rstrip("/").split("/")[-1]


def results(d):
    lines = ["# Six questions about human immune function",
             "The first comparison in each section is the starting question. The two alternatives test "
             "how a change of source, measurement or analysis affects the answer. Each result appears "
             "once in the [evidence ledger](EVIDENCE.md). The design label concerns the specified pair.",
             "[Pilot decision](../README.md) · [Reading rules](../protocol/READING.md) · [Independent readings](READINGS.md)"]
    lines.append(" · ".join(f"[{d['entries'][k]['function']}](#{k.lower()})" for k in ENTRIES))
    for key in ENTRIES:
        e = d["entries"][key]
        lines.extend([f"## {key}", f"### {e['question']}", f"**HOST** · {e['host']}",
                      f"**PATHOGEN** · {e['clinical']}", f"**Interpretation** · {e['answer']} {e['limit']}"])
        for suffix in "abc":
            k = key+suffix
            r = d["comparisons"][k]
            designs = LABEL[r["design"]]
            if r["analysis"] != "none":
                timing = "before under the same-day assumption" if k == "P05c" else r["order"]
                risk = "provisionally complete" if k == "P04c" else r["risk"]
                designs += " · " + r["analysis"] + " · timing " + timing + " · risk set " + risk
            refs = [f"[{obs}](EVIDENCE.md#{obs.lower()})" for obs in r["evidence"].split()]
            refs.extend(f"[{source_label(url)}]({url})" for url in extra_sources(d["prompts"][k]))
            lines.extend([f"#### {r['id']} · {r['measurement']} → {r['event']}",
                          f"**{designs}** · {r['population']}",
                          r["result"] + " " + r["reconciliation"],
                          f"Individual comparison · {r['individual_result']}. {r['alternative']}",
                          "Source records · " + " · ".join(refs)])
        lines.append(f"**Clinical review** · {e['review']}")
    return "\n\n".join(lines) + "\n"


def evidence(d):
    lines = ["# Result ledger", "These 24 results come from the 18 specified comparisons. A source may supply "
             "more than one result. Linked estimates have only one record when the marker and outcome "
             "belong to the same model. A missing analysis adds no empirical result. The local check column "
             "reports what can be verified against the private cache with the source option.",
             "[Six questions](QUESTIONS.md) · [Download all fields](evidence.csv) · [Derived checks](arithmetic.csv)"]
    for k, r in d["evidence"].items():
        links = " · ".join(f"[{q}](QUESTIONS.md#{q[:3].lower()})" for q in d["inventory"][k]["fixed_comparisons"].split())
        lines.extend([f"## {k}", f"**{r['outcome']}** · {r['estimate']} · {r['uncertainty']}",
                      mdtable(["Field", "Reading"], [
                          ["Contrast", r["contrast"]], ["Denominator", r["denominator"]], ["Time", r["window"]],
                          ["Qualification", r["qualification"]], ["Access", r["access"] + " · " + r["check"]],
                          ["Study", f"[{r['study']}]({r['source']}) · {r['locator']}"], ["Used in", links]])])
    return "\n\n".join(lines) + "\n"


def reading_report(d):
    m = d["metrics"]
    lines = ["# Reproducibility of the readings",
             "Two independent machine readers received the same [questions](../protocol/questions.tsv), "
             "[rubric](../protocol/READING.md) and source locations without the controls, earlier ratings "
             "or one another’s answers. These were separate sessions using the same model. Recognition of "
             "the articles, shared material and correlated errors remain possible. The lead knew the earlier pilot.",
             f"Agreement was {m['agreement']['design']}/18 for design and {m['agreement']['all']}/18 for "
             "the complete four-field code. No reads were missing. Timing, risk set and analysis matched "
             "on all 18 including rows where these fields were inapplicable. Dropping one function at a "
             "time gives 14/15 to 15/15 design matches. These dependent, selected comparisons do not "
             "estimate accuracy on a new sample.",
             "Original machine readings · [lead](../inputs/lead.tsv) · [reader A](../inputs/reader-a.tsv) · "
             "[reader B](../inputs/reader-b.tsv) · [A access note](../inputs/reader-a-note.md) · "
             "[B access note](../inputs/reader-b-note.md) · [checksums](../inputs/readings.sha256)",
             mdtable(["ID", "Reader A", "Reader B", "Resolved design", "Source audit"], [
                 [k, r["reader_a"].split("/")[0], r["reader_b"].split("/")[0],
                  r["design"], r["audit"]] for k, r in d["comparisons"].items()]),
             "**P06c** · One reader preferred separate samples and the other context. "
             "The earlier context rule applies because the bacterial severity score was outside the "
             "specified influenza population. Either reading leaves the clinical inference unchanged.",
             "## Separate source audit",
             "A third machine reviewer checked the lead reading across all 18. The audit found one material "
             "issue, five minor issues and twelve confirmations. The material change affects chronology, "
             "risk-set assessment and the analysis type in P04c. The design remained linked. A clinical "
             "reviewer has yet to assess the adequacy of the model. The older 48/118 editing-or-dispute "
             "measure has a different unit and definition.",
             "[Audit and locators](../inputs/source-audit.tsv) · [Scope](../inputs/source-audit-note.md) · "
             "[Field-by-field resolution](comparisons.csv)",
             mdtable(["ID", "Audit", "Resolution"], [[k, r["audit"], r["reconciliation"]]
                     for k, r in d["comparisons"].items() if r["audit"] != "confirmed"]),
             "## Frozen controls",
             mdtable(["ID", "Expected", "Final", "Purpose"], [[k, v["expected"], d["comparisons"][k]["design"], v["rationale"]]
                     for k, v in d["controls"].items()]),
             "## Definition tests",
             "Each test accepts the recorded meaning and rejects the specified substitution. "
             "They test how the stored definitions are used. They do not constitute independent clinical validation.",
             mdtable(["Check", "Evidence", "Rejected substitution"], [
                 [k, r["evidence"], r["invalid"]] for k, r in d["definitions"].items()]),
             "[Inputs and attributes](../inputs/definitions.tsv) · [Source inventory](inventory.csv) · [Calculations](arithmetic.csv)"]
    return "\n\n".join(lines) + "\n"


def continuity(d):
    parents = d["parents"]
    parts = d["parts"]
    lines = ["# What became of the earlier proposals",
             f"The first pilot proposed 39 connections and the supplement added three questions. "
             f"They are preserved below with {len(parts)} component judgments. Splitting a proposal "
             "changes the number of decisions, never the number of independent studies. "
             "P01c is the added assay comparison in the fixed set.",
             "[All parent decisions](proposals.csv) · [Component records](components.csv) · "
             "[Independent review](../inputs/secondary-reader.tsv) · [Review scope](../inputs/secondary-reader-note.md)",
             "## Previous support judgments",
             "The former rating combined different types of support. The new columns distinguish "
             "the study design from what the comparison can explain. A linked component can be retrospective, "
             "selected, clinically measured or inconclusive. None of these labels is a causal score.",
             mdtable(["Proposal", "Previous kind", "Designs now", "Primary ID"], [
                 [r["proposal"], r["previous_kind"], r["designs"].replace(" ", " + "), r["primary"] or "—"]
                 for r in parents if r["prior"] == "supports"]),
             "## Independent repeat reading",
             f"Exact agreement on the set of design codes for each parent was {d['metrics']['proposal_agreement']}/42 "
             "before reconciliation. This exercise used shared source extracts stripped of ratings. "
             "The reviewer could inspect original reports. It measures repeatability of classification "
             "under shared inputs. The original 85 component readings are preserved. Two linked analyses "
             "were recovered in [V212-001 Tables 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336559/).",
             mdtable(["ID", "Lead", "Reader", "Disposition"], [
                 [r["proposal"], r["lead_designs"], r["reviewer_designs"], r["resolution"]]
                 for r in parents if not r["agreement"]]),
             "## Component decisions",
             "The records column links back to the [observation inventory](inventory.csv). A pointer "
             "for a gap identifies the material inspected. A gap does not establish absence from the literature."]
    for row in parents:
        k = row["proposal"]
        lines.extend([f"### {k} · {row['measurement']}", f"{row['event']} · Earlier finding **{row['prior']}**",
                      mdtable(["Comparison", "Design", "Reason", "Records"], [
                          [r["measurement"] + " → " + r["event"],
                           r["design"] + (f" · {r['order']} · {r['risk']}" if r["order"] != "na" else ""),
                           r["reason"], r["records"]] for r in parts if r["proposal"] == k])])
        if row["flagged"]:
            lines.extend([f"**Flagged question** · {row['flagged']}", row["response"] + " " + row["residual"]])
    return "\n\n".join(lines) + "\n"


def screening(d):
    m = d["metrics"]
    rows = d["screening"]
    lines = ["# Targeted search for experimental evidence",
             f"The [six fixed searches](../protocol/search.tsv) returned {m['first_hits']} listings. "
             f"The ten-per-query limit produced {m['search_n']} distinct records. Six unscreened records "
             "were in P01. The search used relevance order with a publication date ceiling of 24 December 2026. "
             "It cannot establish absence or completeness.",
             "[Search snapshot](../inputs/search.json) · [First screen](../inputs/screen-lead.tsv) · "
             "[Independent screen](../inputs/screen-independent.tsv) · [Access note](../inputs/screen-independent-note.md) · "
             "[All dispositions](screening.csv)",
             f"Two machine screens agreed exactly on {m['search_agreement']}/{m['search_n']} labels. "
             "The four experimental candidates from the lead screen also met the second reader’s definition. The second "
             "reader also included two skin studies, two immune-recovery reports and a controlled "
             "assay within a vaccine trial. Three other disagreements concerned which neighboring "
             "reports to retain as background, and two concerned insufficient information.",
             f"Classifying only core versus other yields {m['binary_agreement']}/{m['search_n']} agreement. "
             f"The readers marked {m['core_screen']['lead']} and {m['core_screen']['independent']} reports core. "
             f"Only {m['core_common']}/{m['core_union']} reports called core by either were called core by both. "
             "This overlap is especially sensitive to the treatment of nested measurements. "
             "Neither statistic assesses the full eligibility rule.",
             "After reconciliation four reports entered the experimental set. Two known trials qualified "
             "through the individual-link rule. Both readers initially labeled the V212-001 report related because "
             "the exposure was a vaccine. The independent eligibility route for a person-level analysis "
             "keeps it. Four boundary cases remain visible. Two records could not be resolved. Five "
             "provide background and twelve were excluded. These are **reports**, with possible overlap.",
             mdtable(["Question", "Returned", "Read", "Core", "Known linked", "Boundary", "Unresolved"], [
                 [k, s["total"], len(s["screened_ids"]), *[sum(r["entry"] == k and r["status"] == category for r in rows)
                  for category in ("core", "linked", "boundary", "unresolved")]] for k, s in d["requests"].items()]),
             "## What changed",
             "P01 and P02 now each have experimental comparisons in a clinical condition represented on "
             "the natural-event side. The P02 treatment-response analysis has a different clinical endpoint. "
             "No new report here connects a controlled response to later natural infection in the same people. "
             "Counting physical stress and antigen-specific recovery more broadly adds no such comparison. "
             "P04c already appears in the fixed set and is counted only once.",
             "## Abstract calibration",
             calibration(d),
             "## Extracts",
             "The two clinical correlates reuse their original result IDs. Selected background reports "
             "are shown to make near misses explicit. The paired ID points to the relevant comparison "
             "or reused evidence, without assuming shared participants."]
    for r in d["supplement"].values():
        lines.extend([f"### [{r['pmid']}]({r['source']}) · {r['status']} · {r['paired_to']}",
                      f"**{r['contrast']}** · {r['denominator']}. {r['estimate']}. {r['uncertainty']}.",
                      f"{r['relationship']} Source location · {r['locator']}"])
    return "\n\n".join(lines).replace(".. ", ". ").replace("..\n", ".\n") + "\n"


def review_template(d):
    prompts = []
    for k, row in d["comparisons"].items():
        review = d["prompts"][k]
        links = [d["evidence"][r]["source"] for r in row["evidence"].split()]
        links.extend(extra_sources(review))
        prompts.append(dict(id=k, measurement=row["measurement"], outcome=row["event"],
                            question=review["question"], sources=" ".join(dict.fromkeys(links))))
    for r in d["parents"]:
        if r["flagged"]:
            prompts.append(dict(id=r["proposal"], measurement=r["measurement"], outcome=r["event"],
                                question=r["residual"], sources=" ".join(dict.fromkeys(
                                    d["inventory"][k]["fresh_source"] or d["inventory"][k]["source"]
                                    for part in d["parts"] if part["proposal"] == r["proposal"]
                                    for k in part["records"].split()))))
    fields = ["reviewer", "expertise", "conflicts", "date", "minutes", "design", "order", "risk", "analysis",
              "case_definition", "comparability", "numerator", "denominator", "estimate_and_uncertainty",
              "timing", "risk_set", "attribution", "disposition", "corrected_text", "source_locator"]
    return table([{**r, **dict.fromkeys(fields, "")} for r in prompts])


def report_files(data, checks):
    files = {"atlas.html": explorer(data), "comparison-map.html": comparison_chart(data), "summary.json": json_text(data["metrics"]),
             "SENSITIVITY.md": sensitivity(data), "QUESTIONS.md": results(data),
             "EVIDENCE.md": evidence(data), "READINGS.md": reading_report(data),
             "CONTINUITY.md": continuity(data), "SEARCH.md": screening(data),
             "arithmetic.csv": table(checks), "clinical-review-template.csv": review_template(data)}
    for name, key in [("inventory", "inventory"), ("evidence", "evidence"), ("comparisons", "comparisons"),
                      ("components", "parts"), ("proposals", "parents"), ("screening", "screening"), ("triage", "calibration")]:
        dataset = data[key]
        files[name+".csv"] = table(dataset.values() if isinstance(dataset, dict) else dataset)
    return files


def explorer(d):
    parents = {r["proposal"]: {**r, "parts": [p for p in d["parts"] if p["proposal"] == r["proposal"]]}
               for r in d["parents"]}
    payload = {key: d[key] for key in ("entries", "comparisons", "evidence", "experiments", "inventory", "mappings")}
    payload["additional"] = {k: [{"url": url, "label": source_label(url)} for url in extra_sources(item)]
                             for k, item in d["prompts"].items()}
    payload.update(terms={**d["terms"], **d["glossary"]}, parents=parents, labels=LABEL)
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = (TEMPLATES / "atlas.html").read_text(encoding="utf-8")
    return template.replace("__SCRIPT__", (TEMPLATES / "atlas.js").read_text(encoding="utf-8")).replace("__DATA__", encoded)


def sensitivity(d):
    m, s = d["metrics"], d["metrics"]["sensitivity"]
    tests = [("Frozen reading", m["prospective"], "Use the monitored cohort and the recorded clinical time origin."),
             ("Require explicit evidence about future cases", s["if_p04c_unclear"], "P04c risk-set membership becomes unclear."),
             ("Require distinct calendar dates", s["strict_date_separation"], "P05c same-day ordering becomes unclear."),
             ("Apply both restrictions", s["both_challenges"], "Retain only the baseline clinical activity score.")]
    lines = ["# How the answer changes under stricter readings",
             "The fixed 18 comparisons and initial reader outputs stay unchanged. The dedicated-experiment "
             "and access checks follow the [plan](../protocol/METHOD.md). The other restrictions below "
             "were examined during reconciliation. They are sensitivity analyses on known cases.",
             "## Three different questions about timing",
             "Linked means a report studied a measurement and outcome in the same people. A prospective "
             "association additionally requires the measurement to precede the event in an eligible risk set. "
             "This describes the sequence being analyzed. Retrospective records can sometimes establish that sequence.",
             mdtable(["Reading", "Qualifying comparison IDs", "Count out of 18", "Interpretation"], [
                 [label, ", ".join(ids) or "None", len(ids), note] for label, ids, note in tests]),
             "The remaining P02c model uses a baseline clinical score and is inconclusive. P05c concerns "
             "a decision to order a blood culture. Neither one tests an experimentally elicited response. "
             "The known P04b time-varying analysis remains selected. P01b has uncertain entry and timing.",
             "## What counts as an experiment",
             mdtable(["ID", "Exposure", "Comparison", "Natural event", "Shared people", "Interpretation"],
                     [[k, r["level"], r["test"], r["natural"], r["shared"], r["judgment"]]
                      for k, r in d["experiments"].items()]),
             "The broad condition test passes for P01c. Requiring identical eligibility and controls "
             "eliminates that comparison. The only time-ordered individual experimental association is "
             "P04c if controlled responses nested in vaccine studies are included. It falls out when "
             "membership of each risk set must be verified. No dedicated experiment satisfies the "
             "stricter prospective rule. None of the readings establishes mediation.",
             "**Why P04c is provisional** · The [Hata paper](https://www.nejm.org/doi/full/10.1056/NEJMoa013441) "
             "uses pre-event values and describes contemporaneous controls. Its results refer to participants "
             "who never developed zoster. Whether later cases served as earlier controls is unclear. The "
             "continuous estimate is retained. No threshold is proposed. The sensitivity analysis excluding "
             "two pretransplant cases concerns assignment. We could not verify an index estimate restricted "
             "to post-transplant cases.",
             "## A closer comparison for P01",
             "The [Dale trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/) also reports these "
             "subgroups. Values are medians in immediate treatment vs observation order, for five and "
             "four months respectively. Neither subgroup is a replication. The narrower diagnosis is "
             "nested within the congenital group. There is no reported between-group interval here.",
             mdtable(["Group", "People", "Blood count", "Monthly composite"], [
                 [r["population"], r["denominator"], r["neutrophils"], r["monthly_composite"]] for r in d["condition"]]),
             "This narrows the population difference with [the separate migration study](https://pubmed.ncbi.nlm.nih.gov/1704852/). "
             "That study used healthy controls and has no verified participant link to the trial. "
             "The [supplementary search](SEARCH.md) supplies additional comparisons in P01 and P02.",
             "## Source access and audit",
             f"{m['access']['abstract']} of {m['empirical']} results ({100*m['access']['abstract']/m['empirical']:.1f}%) depend on abstracts. "
             f"Counting unarchived online tables and indexed passages raises this to {m['limited']}/{m['empirical']} "
             f"({100*m['limited']/m['empirical']:.1f}%), above the plan’s one-third cutoff. This is an audit of "
             "local verifiability. Neither percentage grades clinical evidence. Two additional results use a "
             "locally available scan whose identity can be verified automatically but which requires visual inspection.",
             f"The first auditor identified {m['audits']['material']} material correction (P04c), "
             f"{m['audits']['minor']} minor issues and {m['audits']['confirmed']} confirmations. "
             f"Counting all annotations gives {len(s['annotated'])}/{m['n']} rows, including issues "
             "that did not change interpretation. The repeatability result in the main table applies "
             "to this initial independent audit and remains provisional until clinical reconciliation.",
             f"**When the repeatability decision would change** · At most {m['n']//5} of {m['n']} comparisons "
             f"can have material corrections or unresolved factual disputes under the 20% rule. If clinical "
             f"review identifies {s['additional_material_rows_to_fail']} more affected comparisons, the rule fails. "
             "For example, counting the P03a numerator correction, the P05a period discrepancy and the P05c "
             "timing uncertainty alongside P04c would yield 4/18 (22.2%). This illustrates the cutoff. "
             "It does not adjudicate those issues. Check the full list below and count each comparison once.",
             "## Reconciliation review",
             "A separate machine reviewer had access to the decisions across all six questions. This check "
             "was unmasked and is excluded from agreement estimates. The table groups follow-up actions "
             "by question. The additional analysis of the P02 adjusted effect came from the arithmetic check.",
             mdtable(["Source", "Question", "Disposition"], [
                 [f"[{r['comparisons']}]({r['source']})", r["issue"], r["disposition"]] for r in d["post_review"]]),
             "[Calculations](arithmetic.csv) · [Finnish annual data](../inputs/finland.tsv) · [Definition checks](READINGS.md)"]
    return "\n\n".join(lines) + "\n"


def comparison_chart(data):
    from html import escape
    metrics = data["metrics"]
    labels = {**LABEL, "separate": "Separate", "group": "By group", "unpaired": "Unpaired",
              "gap": "Missing test", "context": "Context"}
    grid = []
    for entry in ENTRIES:
        name = escape(data["entries"][entry]["function"])
        grid.append(f'<div class="fn">{name}</div>')
        for suffix in "abc":
            key = entry + suffix
            r = data["comparisons"][key]
            label = labels[r["design"]] + ("*" if key == "P04c" else "")
            title = escape(key + " · " + r["measurement"] + " · " + r["event"])
            grid.append(f'<div class="label {r["design"]}" title="{title}">{label}</div>')
    series = [("Comparison design", metrics["agreement"]["design"], metrics["n"]),
              ("Earlier proposals", metrics["proposal_agreement"], metrics["proposals"]),
              ("Search classification", metrics["search_agreement"], metrics["search_n"])]
    bars = [f'<div class="row"><span>{name}</span><div class="bar"><div style="width:{a/b*100:.2f}%"></div>'
            f'</div><span class="num">{a}/{b}</span></div>' for name, a, b in series]
    page = (TEMPLATES / "map.html").read_text(encoding="utf-8")
    return page.replace("__GRID__", "\n".join(grid)).replace("__BARS__", "\n".join(bars))


def calibration(d):
    c = d["metrics"]["triage"]
    fields = c["fields"]
    first, second = c["selected"]
    lines = ["After the first screen a [separate calibration](../protocol/TRIAGE.md) tested two fresh "
             "machine readers using the same 29 titles and abstracts, with no access to the original "
             "decisions. Two records had no indexed abstract. The [lock](../protocol/triage-lock.json) "
             "fixes this later exercise. It uses known examples and asks which reports to retrieve. "
             "It cannot establish improvement in final eligibility or performance in new material.",
             mdtable(["Decision", "Exact agreement"], [
                 ["Scope", f"{fields['scope']}/{c['n']}"], ["Functional contrast", f"{fields['response']}/{c['n']}"],
                 ["Individual clinical analysis", f"{fields['joint']}/{c['n']}"],
                 ["Priority, retrieve to decide or set aside", f"{fields['action']}/{c['n']}"],
                 ["Retrieve vs set aside", f"{c['binary']}/{c['n']}"]]),
             f"These counts include joint exclusions and missing abstracts. Both readers judged "
             f"{c['jointly_in_scope']} records in scope. They selected {first} and {second} for retrieval, "
             f"respectively, with {c['both']} in common. Retrieval on either reader’s request would send "
             f"{c['either']}/{c['n']} to full text and retain {c['known']-len(c['missed'])}/{c['known']} known "
             f"eligible reports. Requiring both would lose {len(c['missed_if_both'])} of those reports. "
             "This check cannot estimate sensitivity because the remaining articles were not exhaustively assessed.",
             "**The one disagreement** · [The colitis abstract](https://pubmed.ncbi.nlm.nih.gov/30131801/) "
             "mentions ex vivo analysis without reporting the relevant functional comparison. One reader "
             "marked it unclear, the other found no described contrast. [Figure 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC6090141/) "
             "supplies the patient comparison and a null result. Retrieve unresolved functional studies.",
             "**A shared limitation** · Both readers prioritized [V212-001](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336559/) "
             "and flagged a possible joint analysis. Both also treated the vaccine placebo comparison as a "
             "control for a functional readout. Keep the eligibility route through the clinical model, "
             "without inferring a separately controlled laboratory experiment. Similarly, the second "
             "[colitis report](https://pubmed.ncbi.nlm.nih.gov/38352118/) was prioritized by both "
             "because the abstract leaves the origin of samples unclear. The deeper review identified "
             "healthy donors for that experiment.",
             "[Both readings and computed actions](triage.csv) · [Reader A note](../inputs/triage-a-note.md) · "
             "[Reader B note](../inputs/triage-b-note.md)"]
    return "\n\n".join(lines)
