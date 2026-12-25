# IKHIS · Human immune function pilot

**Keep the two ways into the atlas. Evaluate each connection separately.** Across five entries, machine reviewers found support for **11 of 39 proposed links**. Seven of those 11 cite observations from both arms. The rest rely on clinical records that may include a treatment assignment or a marker. No link received high certainty. None of these counts measures clinical effectiveness.

All six opening questions now have an assessment. The first five completed the original machine review. [P06](entries/supplement/P06-early-inflammatory-coordination.md) was written separately after that run stopped. It illustrates a gap between symptoms measured in a controlled experiment and outcomes captured by clinical surveillance. **No entry has human adjudication.** This is a research pilot based on targeted searches.

[Browse the index](INDEX.md) · [Look up a term](DICTIONARY.md) · [Explore the 39 links](figures/links.html) · [Read the critique](CRITIQUE.md) · [Review the evidence](verification/review-list.md)

## 1. How to use this pilot

Start with a function, an experimental measurement or a clinical event in the [index](INDEX.md). The **HOST** arm describes what changed after a defined intervention in people or human cells. The **PATHOGEN** arm describes clinical infections in people with altered immunity. A study can contribute to both. **CONTEXT** records define populations, terms or relevant background.

The two most useful questions to ask of a link are *who provided the measurement* and *who was counted for the clinical outcome*. A trial can change both outcomes at the group level without showing that the measurement explains the benefit in an individual.

| If you want to… | Open |
|---|---|
| Follow a claim back to the research | [Entry records](data/observations.csv) and the [dated corrections](data/source_updates.csv), joined by `obs_id` |
| Inspect a proposed explanation | [Link table](data/links.csv) and the corresponding numbered row under **Integration** in the entry |
| Distinguish several meanings of a phrase | [Dictionary](DICTIONARY.md), [source phrases](data/term_sources.csv) and [record tags](data/observation_tags.csv) |
| Check a number from the evaluation | [Generated scoreboard](data/pilot_summary.md), [method](METHOD.md) and [expectations](EXPECTATIONS.md) |
| See what changed since review | [Source follow-up](verification/source-update.md), [vocabulary log](verification/vocabulary-check.md) and [final checks](verification/final-checks.md) |
| Assess the sixth case | [Separate reading](entries/supplement/P06-early-inflammatory-coordination.md), [study list](INDEX.md#supplementary-studies), [provisional terms](DICTIONARY.md#supplementary-glossary) and [records](data/supplement/P06.observations.csv) |

The original data contain **147 observations**. Of these, 122 belong to the five entries and 25 to six checks. There are 58 HOST, 75 PATHOGEN and 14 CONTEXT records. The 13 supplementary observations belong to a separate review stage. The 11 follow-up rows annotate existing records.

## 2. The entries at a glance

| Entry | Start with the measurement or event | What reading both arms shows | Supported links |
|---|---|---|---:|
| [P01 · Neutrophil supply](entries/P01-neutrophil-supply.md) | Blood count or infection-related events in severe chronic neutropenia | The same randomized comparison found higher counts and fewer monthly events. The composite includes fever. How much of the change was due to the count alone remains uncertain. [Primary table check](verification/source-update.md#p01) | 3/8 |
| [P02 · Intestinal inflammation](entries/P02-intestinal-immune-regulation.md) | Tissue remission or *C. difficile* infection | Trial evidence for histologic remission and observational comparisons of infection use different populations and endpoints. The infection estimates do not establish a corresponding benefit. | 0/8 |
| [P03 · Skin barrier](entries/P03-skin-barrier.md) | Skin water loss or reported skin infections | Lower water loss and fewer non-herpetic skin infections were reported in different trials. There is no direct estimate linking those outcomes in the same people. | 1/7 |
| [P04 · Immune recall](entries/P04-immune-recall-after-transplant.md) | Antibody and cell responses or zoster after autologous transplantation | Vaccination changed immune readouts and zoster incidence. Benefits in a subgroup with a low antibody response caution against using antibody alone as an explanation. A formal correlate analysis concerned another vaccine and was inconclusive. [Primary table check](verification/source-update.md#p04) | 3/8 |
| [P05 · Antibody function](entries/P05-antibody-function.md) | Donor immunoglobulin or recurrent bacterial infections | Counting episodes can give a different answer from counting people with at least one episode. Replacement trials leave the contribution of a person’s own production unresolved. | 4/8 |
| [P06 · Early inflammatory response](entries/supplement/P06-early-inflammatory-coordination.md) | Baseline cell response, symptoms or clinical surveillance | The baseline assay compared 14 later symptomatic and four asymptomatic participants, all infected. Neither admissions nor registry detections in other populations establish that link. | Separate assessment |

**Six checks tested whether the dictionary carries the right distinctions.** The [HOST checks](checks/host-measurement-checks.md) distinguish donors from cells, mixed blood samples from cell-specific results, and early inflammation from resolution. The [clinical checks](checks/clinical-definition-checks.md) cover fungal case definitions, recurrent malaria episodes and terminology for mycobacterial disease. These checks have no cross-arm ratings.

### Reading the link table

The original [method](METHOD.md#4-linkage-ladder) classified designs from L0 (one arm) through L1 (different populations), L2 (a study family reporting both group results), L3 (an earlier measurement related to later events in the same people) and L4 (a mechanism tested). The link table distinguishes a formal mediation or correlate model, L4m, from a targeted intervention, L4r. The latter requires judgment about what else the intervention changes. The suffix **+D** marks a disagreement considered comparable by the reviewer. The **base level** omits this suffix.

| Original finding | Links | With a citation to each arm |
|---|---:|---:|
| Supports | 11 | 7 |
| Inconclusive | 16 | 10 |
| Against | 5 | 4 |
| Not reported | 4 | 2 |
| Not tested | 3 | 0 |
| **Total** | **39** | **23** |

Of the 11 supported rows, four had moderate certainty and seven low. In the [figure](figures/links.html), choose **Citations → Both arms** to inspect those 23 links, or **PATHOGEN only** to find the four supported rows with no HOST citation. The figure groups the last two finding categories as **No result**. A missing result says nothing about the direction of an effect. Thirteen rows omit a HOST citation in the key numbers column. Four rows list no observation ID there. See the [scoreboard](data/pilot_summary.md#which-records-does-a-link-cite) for the counting rule. Multiple links can come from one study.

## 3. Decision rules and results

The original method asked whether adding the second arm changed the strongest defensible sentence from the first. Only a narrower claim or an exposed conflict counted as a change. The independent machine reader found narrowing in four cases. The adjudicator judged that each limitation was already visible within an arm. The adjudicator received stricter instructions **after the first readings were available**. This disagreement makes the value of integration an open question.

| Test in the [original rules](EXPECTATIONS.md) | What happened | Consequence for the next round |
|---|---|---|
| 1 · Both readers put either positive control below L2 | Neither. P01 received L3 from both and P05 L4+D from both. | The controls passed. Add a negative control to test whether the method rejects a weak connection. |
| 2 · At most two of six entries narrow a claim or expose a conflict | **Triggered** using the adjudicator as verifier, 0/5. Even a sixth success would leave the count below the cutoff. The independent reading gave 4/5 under a different interpretation. | Keep two cross-referenced catalogues and a table of links and gaps. Remove the requirement to manufacture a changed sentence. |
| 3 · No challenge or ex vivo result outside P06 reaches a clinical link | **Triggered by study design.** One such observation among 45 HOST records, no links. If cell assays after vaccination count by readout, five links qualify and three have support. | Start the next selection with experimental measurements. Label the intervention design and the measurement technique separately. |
| 4a · More than one in five observations corrected or disputed | **Triggered.** Auditors corrected or disputed 48/118 (41%). Among drafted records alone the figure was 47/106 (44%). | Revise the record and extraction instructions before scaling. |
| 4b · More than two disagreements on entry level | Two of five with +D included. One of five on base level. A sixth review could change this decision. | Report provisional agreement. The adjudicator moved three entries above both readers on the base level. |
| 5 · More than a third of bottom-line records rest on an abstract alone | 15/51 (29%) using only the abstract, 20/51 (39%) including those backed by a label or registry record. The earlier audit counted 13/35 (37%) before subsequent edits. | Report the access route for each estimate and retain provisional conclusions where details matter. [Later checks](verification/source-update.md#what-this-changes-in-the-pilot) address four of these records. |

The session log places the hash of [EXPECTATIONS.md](EXPECTATIONS.md) at 03:19 UTC on 24 December 2026, after drafting and independent reading began, before the orchestrator reported reading the results. One reading had already been produced. The log is external to this repository. This was a local timestamped exercise with no public preregistration. The [original expected levels](data/expected_levels.csv), [drafts](drafts/) and [independent readings](readings/) are preserved.

## 4. How reliable is the record?

**A located quotation establishes traceability. Its meaning still requires review.** The original drafts had 104 of 106 quotes traceable to local copies. Two P04 quotes were replaced with text from accessible sources that did not contain every disputed number. Today all 147 quotations match, including 30 joined passages, yet the original verdicts remain 81 confirmed, 60 corrected, four disputed and two unverifiable. Read the [new primary checks](verification/source-update.md) before interpreting those labels.

| Stage | What it found |
|---|---|
| Source audit | 106 drafted records plus 12 additions. Auditors classified 68 as confirmed, 42 with minor corrections, two with material corrections, four disputed and two unverifiable. Some “minor” edits affected the population or numerical result. The 41% is an editing and dispute rate. |
| Independent reading | Among 32 factual differences, adjudicators sided with the independent reading in 16, the audited entry in five and both in nine, with two unsettled. They also recorded 79 differences in coverage and 23 of judgment. |
| Recheck | Of 202 adjudicator changes, 32 needed correction (16%). Of the 29 records added at that stage, 26 were confirmed as written. Those 29 additions bring the total to 147. |
| Dictionary | 282 terms, of which 264 are tagged on at least one record. 263 have a list of distinctions to preserve. There are 156 mappings for 127 phrases raised in entries and checks. **23 phrases have multiple meanings.** For example, “serious infection” can mean hospitalization, an adverse-event category or a study-defined outcome. |
| Lookup exercise | Before the final changes, nine of 12 questions had a direct answer, one required a detour and two lacked an answer. The exercise has not been repeated with a new reader. |
| Final editing | The correction pass applied 153 decisions across the entries and vocabulary. Reviewers accepted 108 of 111 grouped verdicts. The three flagged passages were subsequently corrected. [Full log](verification/final-checks.md) |

Of 42 claims in the earlier plan, the original audit confirmed 33, clarified wording in three and left six unchecked. All six concerned one trial. The [P01 follow-up](verification/source-update.md#p01) found the participant flow and tables and records the remaining qualifications. These checks improve source coverage without amounting to a second clinical review.

## 5. What to change before expanding

1. **Keep the function as the starting point.** On each page, lead with the measurement, the clinical event and the strongest connection that the evidence supports. Let readers who start with either arm find the other.
2. **Rate one comparison at a time.** Record the population, study family, time window, denominator, effect, uncertainty and overlap. Give the evidence design, finding and certainty separate fields. An entry-wide maximum can hide an inconclusive test, as in P04.
3. **Make disagreements inspectable.** Define when outcomes, comparators and populations are comparable. Retain both estimates where that decision is uncertain. The rechecks identified [16 links whose kind or finding was debatable](verification/review-list.md#link-questions), including four originally labeled supported.
4. **Distinguish study design from assay.** In the five reviewed entries, 24 HOST observations measured drug effects, 18 vaccine responses, two laboratory measurements without an imposed perturbation and one an ex vivo assay. The pilot captured 12 further experimental observations in side checks. The lack of experimental links is partly a selection result.
5. **Use independent review where it can change a decision.** Have readers classify each link before seeing its proposed rating. Use the same written rules for both and record disagreements before adjudication. The [critique](CRITIQUE.md) explains what the pilot tested and what remains untested.

## 6. Decisions for review

The [review list](verification/review-list.md) prioritizes decisions and preserves 53 original adjudication questions and 45 recheck concerns. They overlap. Start with P01 and P05 treatment specificity, the definition of a comparable result in P02 and P03, and the order of measurements and cases in P04. P06 needs its first independent reading.

My recommendation is to count challenge studies and experimental human-cell assays as the core HOST set. Retain drug and vaccine responses as separately searchable evidence. This preserves NFB’s original scope of “artificial immune perturbations through challenge studies and cell culture/assay challenges” while keeping useful comparisons available. The [IDSA dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) remains the expert authority for covered immunomodulator–infection pairs.

The [source request list](data/sources_needed.csv) contains 64 historical requests, including duplicates and papers accessed later. It is not a current count of inaccessible studies. The most consequential remaining checks are the clinical-event definitions in P02, the analysis denominators in P03, the detailed zoster supplement in P04, and the denominators and infection definitions in the antibody trials in P05. Use the current “Open questions” table in each entry.

## 7. How it was made

The original machine workflow assigned drafting, independent reading, source audit, adjudication and rechecking to separate contexts. Most stages used the same model family. The clinical-immunology critique and the first P06 drafting and reading attempts returned no result. Two interrupted audits were rerun. The public archive uses numbered runs in the original journal order and omits provider request IDs. The [verification archive](data/verification_results.json) and [workflow scripts](tools/workflows/) document the stages. Automated readers cannot substitute for clinical adjudication.

<details>
<summary>Original workflow usage</summary>

| Stage | Agent tokens | Rounded run-minutes |
|---|---:|---:|
| Critiques | 771,369 | 25 |
| Drafting | 1,554,497 | 149 |
| Independent readings | 1,590,456 | 40 |
| Source audits | 2,769,203 | 73 |
| Adjudication and recheck | 2,592,523 | 229 |
| Vocabulary | 409,553 | 93 |
| Final checks | 2,159,309 | 46 |
| Correction pass | 2,148,557 | 69 |
| **Total** | **13,995,467** | **724** |

These are the earlier workflow meter totals. Runs overlapped. Summed run-minutes do not measure elapsed time, cost or human effort. They exclude orchestration and the 25 December continuation.

</details>

## Reproduce the pilot

From the repository root, use Python 3.9 or later and R with `jsonlite` and `knitr`. The following commands are read-only for the pilot.

```sh
python3 -I research/pilot/tools/rebuild.py
python3 -I research/pilot/tools/test_pilot.py
```

The first checks both expectation files, 19 archived files, identifiers, record agreement, dictionary references and the supplementary rows. It rebuilds seven reader files in a temporary directory and compares the bytes. The second runs regression tests on disposable copies. Neither needs the source cache or network.

With the original local source snapshots, run `python3 -I research/pilot/tools/rebuild.py --sources`. This also rebuilds the two validation outputs, checks all 147 original quotations and 86 quoted dictionary fragments directly against their cited source files, and locates the 13 short P06 anchors. It preserves comparison signs, case and units. It allows normalized whitespace, a narrow superscript conversion and joined fragments in one source file. A P06 anchor locates text only. The journal and indexed-page checks in the [source update](verification/source-update.md) still require reading the linked passages.

Use `--write` to refresh generated views after an intentional edit. Use `--sources --write` when the observation records or their validation report need updating. Raw source copies remain local and are excluded from version control. The rebuild checks the saved tables and views without rerunning the original model judgments.
