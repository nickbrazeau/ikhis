# IKHIS pilot method

**Version 0.2 · 2026-12-24 UTC · Original review of P01–P05 and six checks**

*Sections 1 to 8 are version 0.1, as the drafting agents and the independent readers used them. Sections 9 and 10 were added after drafting and before verification. After the final checks the description of the files was brought into line with what the files hold: two front-matter keys, the header of the Study families table, the id scheme of the check bundles and one status value. No rule was changed.*

This is the method actually used for the five pilot entries that were written (P01 to P05) and the six side checks. The original runs for P06 stopped before they produced a draft. The method keeps the evidence rules of [`../PROTOCOL.md`](../PROTOCOL.md) and changes four things: entries are structured, every number is tied to a recorded observation, the strength of the link between the arms has a named level, and second reading is done by a blind machine reader with an adversarial verifier. Human adjudication is still pending for every entry.

> **Execution note · 25 December 2026 UTC.** The [later source readings](verification/source-update.md) amend the current entry text and clarify one link’s observation window. The original observation records, levels and verdicts remain available for reproducing the evaluation. The [supplementary P06 assessment](entries/supplement/P06-early-inflammatory-coordination.md) uses the two-arm distinction and records its own sources and limitations. It did not pass through the original review stages. Neither follow-up changes the thresholds or original study count. The [rebuild instructions](README.md#reproduce-the-pilot) describe the additional text and consistency checks.

## 1. The two arms

| | HOST arm · artificial experiment | PATHOGEN arm · natural experiment |
|---|---|---|
| Question | What changes in a person, tissue or human cell preparation after a defined perturbation that investigators imposed? | Which clinical infections occur, in whom and compared with whom, when immunity is altered by therapy, an inborn error or an acquired condition? |
| Perturbation | Drug, vaccine, controlled human challenge, ex vivo stimulation | Exposure to infection happens naturally. The immune alteration is the drug, the gene or the disease |
| Result | A change in a named readout, in a named cell or tissue, at a named time | A clinical event with its case definition, the people or person-time at risk and the comparator |

**Classify each result, never each paper.** In a randomized drug trial, the drug's effect on a laboratory or tissue measurement is a HOST result. Infections that participants acquired naturally during follow-up are PATHOGEN results, even though the drug was assigned. In a controlled human challenge, both the response and the illness after the assigned exposure are HOST results. Background studies that define a term or a population are tagged CONTEXT.

**Integration** asks how convincingly the two sets of observations explain each other. The answer is a level on the ladder in section 4 and a written reason.

## 2. Scope

Published human evidence only: clinical outcomes, host-side measurements, study design and statistics. Record what was measured in people or in human samples. Do not record how any infectious agent is produced, modified, cultured, dosed or administered. For a challenge study, the design label "controlled human challenge with *organism*" is enough. No treatment advice.

## 3. Evidence rules

1. **One observation is one reported result.** It names the population or preparation, the contrast, the measurement or case definition, the time, the estimate, its uncertainty and the exact place in the source (table, figure or section), with a short verbatim quote that contains the number.
2. **No number without a source read in this review.** A number enters an entry only if it was read in a snapshot or tool result. A number carried over from the earlier draft that cannot be checked is kept and marked `unverified (draft claim)`.
3. **Say how the source was read.** `full text`, `abstract only`, `registry record`, `label`, `guidance manuscript` or `secondary restatement`.
4. **The unit of replication is an independent population.** Reports of one trial or cohort form one study family: the article, its registry record, companion papers, pooled analyses, product labels and guidance that cites it. A family counts once.
5. **Keep units apart.** People, episodes, person-time, samples and cells are different denominators. Keep the order of every contrast.
6. **Keep events apart.** Detection or colonization, clinical infection and organism-confirmed infection are different. So are a first event, a recurrence and a reactivation, and so are a composite outcome and a specific one. Never assign an organism from a syndrome.
7. **Four questions, four answers.** (a) Did the perturbation change the measurement? (b) Did it change clinical events? (c) In the same people, was the measurement taken before the event related to later events? (d) Does the measurement explain the clinical effect? Answers to (a) and (b) never settle (c) or (d).
8. **Missing is not zero.** Distinguish not assessed, assessed but not reported, below a reporting threshold, inaccessible, and zero events over a known denominator.
9. **Expert guidance is cited, never inferred.** An IDSA or IUIS statement is quoted with its page and date. If a pairing is not covered, write "outside the scope of the current release". Guidance that cites a trial is not a second population.

## 4. Linkage ladder

| Level | What exists | Wording it allows |
|---|---|---|
| **L0** | One arm only. State whether the other arm was searched | "The study observed…" |
| **L1** | Separate populations address related concepts. No shared participants | "The findings are compatible with…" |
| **L2** | One study family reports the perturbation's effect on the host measurement and on clinical events, at group level | "The assigned intervention changed both…" |
| **L3** | In the same people, a measurement taken before the event is related to later events, with a risk set that includes those who stayed well | "The marker was associated with later events…" |
| **L4** | A mechanism was tested: formal mediation or correlate-of-protection analysis, or an intervention that manipulates the measured function specifically | "The study estimated the contribution of…" |

Add **+D** when comparable results disagree. A level describes what kind of evidence exists. It is not a quality score: an L3 association can be badly biased and an L2 trial can be very sound.

## 5. Entry template

Entries live in `entries/Pnn-slug.md`. Every number in the prose is followed by its observation ID in square brackets.

```markdown
---
id: P01
title: <short title>
function: <verb + object>
family: <F01–F12 from ../BLUEPRINT.md>
family_secondary: <optional second family, F01–F12>
setting: <population; tissue or compartment>
start_arm: HOST | PATHOGEN
linkage: L0 | L1 | L2 | L3 | L4 (append +D for discordance)
link_summary: <one item for each link the Bottom line cites, in link-table order, as "Kind finding: host measurement -> clinical event (study family)", separated by "; ">
status: machine-drafted | source-audited | machine-verified | human-adjudicated
date: 2026-12-24
---

# P01 · <title>

## Bottom line
- **HOST.** <one or two sentences with the key number and unit>
- **PATHOGEN.** <one or two sentences with the key number and unit>
- **INTEGRATION (Lx).** <how far the arms explain each other, and what is not shown>

## The function
<3–6 sentences: the capability in plain language, what counts as a direct measurement and what is a proxy, neighbouring concepts to keep apart>

## HOST: what changes under a defined perturbation
<short prose, then a table>
| Obs | Study family | Design | Who or what, n | Perturbation vs comparator | Measurement, time | Result (uncertainty) | Locator | Access |

## PATHOGEN: what happens clinically when the function is altered
<short prose, then the same table>
### Specificity signature
<which infection types, sites or organisms the sources report as increased or reduced, which they report as unchanged, and which are not reported. Use the sources' wording and resolution.>

## INTEGRATION: how convincingly do the arms explain each other?
- **Level and reason.**
- **Each arm read alone.** HOST alone supports: "…" · PATHOGEN alone supports: "…"
- **The sentence that changes when both are read.** Before: "…" After: "…" Type: added evidence | narrower claim | conflict | no change
- **Alternative explanations.** <at least two, concrete>
- **What would move this up one level.** <the specific missing analysis or study>

## Contrary or complicating evidence
## Expert assessment
## Study families
| Study family | Trial or registry ID | Reports | Role | Independence note |
## Dictionary terms raised
| Term | Definition as the source uses it | Keep apart from |
## Open questions and pending checks
## Audit trail
<search log; sources read with access level; table checking each claim of the earlier draft: Claim | confirmed / corrected / unverified / not found | Evidence and locator>
```

## 6. Observation records

One JSON array per entry in `data/Pnn.observations.json`. Fields:

| Field | Content |
|---|---|
| `obs_id` | In entries: `P01-H1`, `P01-P1`, `P01-C1` (H host, P pathogen, C context). In check bundles: `H2-O3`, `C3-O4` (H or C names the bundle and its check number, O the observation; the arm is in the `arm` field) |
| `arm` | `HOST`, `PATHOGEN` or `CONTEXT` |
| `design` | randomized trial, crossover, cohort, registry, controlled human challenge, ex vivo assay, pooled analysis, case series |
| `study_family` | local family ID, same string for every report of one population |
| `source` | object with `citation`, `pmid`, `pmcid`, `doi`, `registry_id` (empty string when absent) |
| `access` | how the source was read (rule 3) |
| `locator` | table, figure or section |
| `population` | who or what, with the immune state and how it was established |
| `n` | people or preparations analysed, as reported, with the unit |
| `perturbation_or_immune_state` | the imposed perturbation (HOST) or the immune alteration (PATHOGEN) |
| `comparator` | the actual reference |
| `measurement_or_case_definition` | readout and layer, or the event definition and how it was ascertained |
| `timing` | time origin and window |
| `result` | the result in the source's contrast order, with units |
| `uncertainty` | interval, range or P value as reported, or why none |
| `quote` | verbatim words from the source containing the number, 40 words at most |
| `limits` | the main limitation for this result |
| `verification` | `unverified`, `confirmed`, `corrected`, `disputed` or `unverifiable (source blocked)` |

## 7. Reading the sources

Use `tools/fetch_source.py` to snapshot sources into `.cache/sources/` (local, not committed). It uses NCBI E-utilities, the Europe PMC API and the ClinicalTrials.gov API. Web pages that refuse automated reading are not worked around. Such a source is read at abstract level and listed under "Open questions and pending checks" with the table or figure a person needs to open. The IDSA 2026 guidance manuscripts are in `.cache/idsa/` as text with page markers.

## 8. Three readers

| Role | Sees | Produces |
|---|---|---|
| Extractor | Sources, this method, the claims of the earlier draft | Entry and observation records |
| Independent reader | Sources and a neutral question only. Not the earlier draft, not the entry | A dated reading in `readings/` |
| Verifier | Entry, observation records, independent reading, sources | Claim-by-claim verdicts in `verification/`, corrections in the entry and a reconciliation log |

The readers are instances of one language model, so their agreement is weaker evidence than agreement between people. An entry is `machine-verified` at most until a person with clinical and immunological expertise adjudicates it.

## 9. Verification

*Added 2026-12-24 UTC, after the drafts were written and before any verifier ran. Sections 1 to 8 are unchanged from version 0.1. This section is for the verifier, which works in two passes. Both passes may correct the entry and its records, and every change is logged with the text before and after.*

**Pass 1, source audit.** For each observation record, find the result in the snapshot at the stated place and check the value, unit, denominator, order of the contrast, time point, analysis population and quote. Then trace every number in the entry to a record. For each observation cited in the bottom line, list the sibling results in the same source (other time points, definitions, populations or models) and say how the reported one was chosen. The report is `verification/<ID>-source-audit.md`.

| Verdict | Meaning |
|---|---|
| `confirmed` | Every part of the record was found at the stated place in a snapshot of the stated source, and the quote is verbatim. For an abstract-only source this means it matches the abstract |
| `corrected (<fields>)` | Something was wrong or imprecise and was fixed from the source. *Material* if a reader would take away a different number, unit, denominator, direction, population, time point or design. *Minor* otherwise |
| `disputed (<why>)` | The source can be read two ways, or two reports of one study disagree, and the snapshot does not settle it |
| `unverifiable (<why>)` | No snapshot contains the result: the source is blocked, the text came through a tool that paraphrases, or the data are in a figure |

**Pass 2, adjudication.** The adjudicator compares the audited entry with the independent reading, whose hash was recorded before any comparison. It settles factual differences at the source, imports additions that have a source, and states differences of judgement for the human adjudicator with both positions. It fixes the linkage level under section 4 as written and records any choice that section 4 does not settle. It answers four signalling questions for each bottom-line observation, fills the link table of section 10, appends `## Reconciliation log` to the entry and sets the status to `machine-verified`. The report is `verification/<ID>-adjudication.md`.

Four signalling questions, each answered yes, partly, no or cannot tell, with a reason:

1. Is the comparison protected from confounding by indication? (Randomized, or the immune state was not a clinician's choice.)
2. Were events found in the same way and with the same intensity in the groups compared?
3. Was everyone at risk counted from a defined starting point, with no selection on survival or response?
4. Was this the prespecified result, or one of several that could have been reported?

## 10. Link table (trial of a revised ladder)

Drafting showed that one level per entry hides two things. An entry holds several links of different kinds, and a link that was tested is not thereby supported. The adjudicator adds a table under INTEGRATION with one row per link between a named host measurement and a named clinical event.

| Link | Host measurement | Clinical event | Study family | Kind | Finding | Key numbers | Certainty |
|---|---|---|---|---|---|---|---|

- **Kind.** `L1` separate populations. `L2` one study family, group level. `L3` same people, measurement before the event, full risk set. `L4m` formal mediation or correlate-of-protection model. `L4r` an intervention that restores or removes the function itself, compared with no such intervention.
- **Finding.** `supports`, `against`, `inconclusive` (tested, but too imprecise or too biased to say), `not reported` (data collected, analysis unpublished) or `not tested`.
- **Certainty.** `high`, `moderate` or `low`, from the four signalling questions and the precision of the estimate. For an `L4r` row, say what else the intervention changes besides the named function.

The front-matter `linkage` stays the section 4 level so the three readers can be compared.
