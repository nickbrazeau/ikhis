# IKHIS · The human immune network

**[Open the interactive network](https://nicholasbrazeau.com/ikhis/)** · **[One-page poster](output/pdf/IKHIS-immune-network.pdf)** · [Scalable diagram](immune-atlas/network.svg) · [GraphML](immune-atlas/network.graphml)

The atlas connects **574 immune concepts** through **1,186 labeled relationships** across **14 families**. Choose a family to zoom in, select a line to read what it means, or follow one of fourteen paths from a biological process to a human study.

[![Fourteen illustrated immune families connected by 21 examples from the full network.](immune-atlas/overview.svg)](immune-atlas/network.svg)

Download [index.html](immune-atlas/index.html) and open it in a browser. The entire map, dictionary and evidence index travel in that one file. Choose **Full network** to see the whole diagram. **Paths** walks through one example per family, including airway clearance, T-cell priming and the return of an antibody response. A sequence of arrows cannot establish a clinical effect on its own.

The [family review](immune-atlas/FAMILIES.md) explains the changes. Try three different questions about a signal. [Which cell responds?](https://nicholasbrazeau.com/ikhis/#network/path/F13) [Which cells move?](https://nicholasbrazeau.com/ikhis/#network/path/F04) [What changes in the circulation?](https://nicholasbrazeau.com/ikhis/#network/path/F14)

## Find a cell or function

Open **[Cells](https://nicholasbrazeau.com/ikhis/#network/cells)** or the [cell and function guide](immune-atlas/CELLS.md). The atlas has **118 cells and cell states, 110 functions and 227 measured links between them**. Select a cell to see one human comparison and its limits. Select a linked function to find the other cell populations studied. Each link shows what changed, what investigators measured and what they used for comparison.

Try [microglia and engulfment](https://nicholasbrazeau.com/ikhis/#network/cells?pick=cell.microglia). In the same experiment, the amount of myelin label detected per cell and the fraction of cells with detectable uptake gave different answers. For [intestinal tuft cells](https://nicholasbrazeau.com/ikhis/#network/cells?pick=cell.tuft), compare the combination of IL-4 and IL-13 with the separate IL-25 result.

All 118 cells have a measured link. Two study-defined populations have [RNA evidence only](https://nicholasbrazeau.com/ikhis/#network/cells?filter=RNA+screen+only). [Thirteen functions](https://nicholasbrazeau.com/ikhis/#network/cells?view=functions&filter=No+measured+cell+link) have comparisons at other levels, such as serum activity and recovery in people. The guide leaves their cellular attribution open.

**[Cells → Links](https://nicholasbrazeau.com/ikhis/#network/cells?view=links)** shows the evidence for each relationship. Of the [25 gaps in v0.10](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=v0.10+gaps), [19 gained a controlled comparison](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=New+since+v0.10). **221 of 227 links** now have a control. The [six remaining gaps](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=No+control) concern liver macrophages, Tc17 and Tc22 cells, and two IgM memory B-cell populations. Open any row for the earlier example, the result checked and the [reason for its status](immune-atlas/CELLS.md#gaps).

### Where does a result repeat?

The [replication review](immune-atlas/CELLS.md#replication) compares controlled reports on **36 links**. It covers 71 distinct pairs of results. Only one pair established agreement in direction in demonstrably separate participants. In [two randomized marrow transplant trials](https://nicholasbrazeau.com/ikhis/#compare/marrow-anc,marrow-tunis-anc?link=cell.neutrophil~fn.maintain-neutrophil-supply), neutrophil counts recovered earlier with filgrastim than with placebo. The schedules and outcome definitions differed.

Compare [two inconclusive cord blood trials](https://nicholasbrazeau.com/ikhis/#compare/cord-neutrophils,cord-france-anc?link=cell.hspc~fn.maintain-neutrophil-supply), [IL-9 results from separate collections](https://nicholasbrazeau.com/ikhis/#compare/th9-stanford-neutral,th9-australia-neutral?link=cell.th9~fn.release-mediators) or [two reports using shared thymus samples](https://nicholasbrazeau.com/ikhis/#compare/thymus-specific-output,thymus-ixazomib?link=cell.llpc~fn.persist). Each comparison identifies the measured outcome and what is known about participant overlap.

One [related outcome](https://nicholasbrazeau.com/ikhis/#compare/eoe-treet,eoe-kids-high?link=cell.eosinophil~fn.recruit-cells-into-tissue) illustrates the boundary. In two age groups, more participants reached the esophageal biopsy threshold with dupilumab than with placebo. The trials measured tissue eosinophil burden. Neither tracked cells entering tissue, so this pair stays outside the 71.

## Cytokines and related signals

Open **[Cytokines](https://nicholasbrazeau.com/ikhis/#network/cytokines)** to compare 90 stimuli across 12 blood-cell populations in the [Human Cytokine Dictionary](immune-atlas/CYTOKINES.md). Choose a cell to see the authors’ RNA result after 24 hours, then follow the links to the experiment and the main map. Try [IL-22](https://nicholasbrazeau.com/ikhis/#network/cytokines?signal=mol.il22). None of the twelve blood populations met the study’s strong-response criterion. A [separate experiment in a human colon model](immune-atlas/EXPERIMENTS.md#colon-signal-flux) addressed a different question.

The [196-entry molecule index](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=index) distinguishes what investigators added, which transcripts they reported and which names appeared only on their reference list. [Other human studies](immune-atlas/CYTOKINES.md#other-studies) cover 47 of those 49 reference-only names. **IFNA13 and CCL3L3** still lack a separate gene-specific comparison here.

## Human experiments on the map

Choose **Experiments** in the [reader](https://nicholasbrazeau.com/ikhis/#network/experiments) or browse the [study guide](immune-atlas/EXPERIMENTS.md). It connects **687 comparisons** to **990 human measurements** from 429 source records across all fourteen families. A diamond beside a label means investigators varied an input. A hollow circle means they measured a response. A related measurement alone earns neither mark.

Try [how airways move mucus](https://nicholasbrazeau.com/ikhis/#network/path/F02). Choose **Compare two results** to see how often the cilia beat and how fast the mucus moved in the same cultures. On [the B-cell path](https://nicholasbrazeau.com/ikhis/#network/path/F06), compare the largest clone with the clones that grew in relative frequency. Each pair includes the reference group, sample size, uncertainty and a route back to the diagram.

**All 42 distinct steps** on the [fourteen paths](https://nicholasbrazeau.com/ikhis/#network/paths) now have a controlled comparison for at least one part of the step. The [experimental review](immune-atlas/EXPERIMENTAL_REVIEW.md) traces the seven previously open steps and the six functions that lacked a comparison on any adjoining link.

Across [all fourteen families](immune-atlas/EXPERIMENTAL_REVIEW.md#families), **276 of 279 action and restraint arrows** have a controlled comparison. Investigators [varied the named input on 127](https://nicholasbrazeau.com/ikhis/#network/experiments?review=inputs) and [measured a response on another 149](https://nicholasbrazeau.com/ikhis/#network/experiments?review=responses). A measurement on one arrow cannot establish a whole pathway.

[Show the three open questions on the map](https://nicholasbrazeau.com/ikhis/#network/experiments?review=other) or [read the evidence](immune-atlas/EXPERIMENTAL_REVIEW.md#other). The remaining comparisons concern precursors entering the thymus from marrow, liver macrophages clearing immune complexes and prostaglandin E₂ acting in the hypothalamus. In each case, the atlas records a measurement and identifies what a control would need to resolve.

## Evidence behind the map · 0.11.0 · 1 January 2027

[Study questions](immune-atlas/ATLAS.md) · [Dictionary](immune-atlas/DICTIONARY.md) · [Evidence reference PDF](output/pdf/IKHIS-human-immune-atlas.pdf) · [Map key, scope and rebuild](immune-atlas/README.md)

The [14 function families](research/BLUEPRINT.md#the-first-function-map) cover **286 questions**. Each puts a measured human response beside a clinical observation. The [worked comparisons](immune-atlas/SYNTHESIS.md) examine one question per family. The [follow-up guide](immune-atlas/FOLLOWUP.md) shows when a study actually linked a measurement and an outcome in the same people.

The [coverage report](immune-atlas/COVERAGE.md) accounts for 2,859 observations, 1,230 source records and 1,561 dictionary terms. Edition 0.11.0 adds 64 HOST observations, 44 comparisons and 28 source records. All 286 questions and their clinical readings remain. A report can contribute to several questions. The same participants can appear in multiple reports.

The [evidence review](immune-atlas/VERIFICATION.md) follows the 245 observations that relied on abstracts in edition 0.2.0. We checked 75 in articles or author manuscripts. Additional material supports 153 more, sometimes only part of a result. The remaining 17 and 15 later observations still rely on abstracts. The [limited access list](immune-atlas/EXPERIMENTAL_REVIEW.md#limited) identifies two arrows whose current labels depend on an abstract or a supporting account. The [fever comparison](https://nicholasbrazeau.com/ikhis/#network/site.hypothalamus~fn.fever) shows why access matters. The full article describes a time course. Only a conference abstract was available for the comparison with saline.

| Start with | Example |
|---|---|
| [A cell and its functions](immune-atlas/CELLS.md) | Compare [early and late stages of B-cell development](https://nicholasbrazeau.com/ikhis/#network/cells?pick=fn.b-development) and see how the result depends on the stage and day examined. |
| [A human experiment](immune-atlas/EXPERIMENTS.md) | Check the control and the result for [APRIL alone](immune-atlas/EXPERIMENTS.md#april-alone) and [APRIL in a mixture](immune-atlas/EXPERIMENTS.md#april-mixture). |
| [An immune function](immune-atlas/ATLAS.md) | [Circulating neutrophils](immune-atlas/ATLAS.md#neutrophil-supply) connects two outcomes from the same trial. |
| [A tissue or cell](immune-atlas/TISSUES.md) | [Liver and marrow](immune-atlas/TISSUES.md#f01) separates developmental observations from adult anatomy. |
| [A clinical observation](immune-atlas/CLINICAL.md) | [Diarrhea during treatment](immune-atlas/ATLAS.md#gut-regulation) distinguishes a positive test from clinical illness. |
| [A clinical setting](immune-atlas/SETTINGS.md) | Browse [immune disorders](immune-atlas/CONDITIONS.md), [interventions](immune-atlas/INTERVENTIONS.md) or [infections and outcomes](immune-atlas/EVENTS.md) and follow each observation back to its population. |
| [A measurement](immune-atlas/MEASURES.md) | [Immune memory and functional recovery](immune-atlas/ATLAS.md#clinical-recovery) have different denominators among people who survive illness. |
| [A report](immune-atlas/SOURCES.md) | Check the [observation ledger](immune-atlas/EVIDENCE.md) for the comparison, time window, uncertainty and qualifications. |

**Review status** · The collection summarizes selected public human studies. Some observations rely on abstracts alone. The [source register](immune-atlas/SOURCES.md) records the depth of reading, corrections and reports withheld pending clarification. Independent clinical and methods review remains open. The earlier pilots keep their own review decisions.

| Perspective | Question |
|---|---|
| HOST · Artificial experiment | What changes in a person, tissue or human cell preparation after a defined perturbation? |
| PATHOGEN · Natural experiment | Which clinical infections occur during immunomodulatory therapy or with an inborn or acquired alteration of immunity? |
| Integration | Was a measurement linked to an outcome in the same people? Do independent methods with different sources of bias support the same claim? |

## Earlier review method · 2.1 · 25 December 2026 UTC

**[Read the triangulation protocol](research/triangulation/README.md)** · [Use the independent review sheet](research/triangulation/REVIEW.md) · [Inspect the six examples](research/triangulation/PILOT.md) · [Executive review](research/EXECUTIVE_REVIEW_2026-12-25.md) ([PDF](output/pdf/IKHIS-executive-review-2026-12-25.pdf))

Review each claim twice. First establish what the study tested in individuals. Then ask whether other approaches address the same question with different likely errors. Independent evidence for a treatment effect can be useful even when no study measures the proposed mediator. Evidence for the mediator requires a separate assessment.

The examples revisit the fixed pilot material. They introduce no new clinical findings or independent readings. The original pilot decisions and review requirements still apply to those claims.

## Third pilot, chosen for triangulation · 26 December 2026 UTC

**[Read the six findings](research/pilot-v3/README.md)** · [Full report](research/pilot-v3/results/RESULTS.md) · [Search all 690 screening decisions](research/pilot-v3/results/evidence.html) · [Rules](research/pilot-v3/protocol/AMENDMENT-1.md)

Three of six questions had studies suitable for comparing methods. Different methods agreed on fewer RSV admissions in infants who received nirsevimab and fewer cases of febrile neutropenia with primary G-CSF support during docetaxel and cyclophosphamide treatment for breast cancer. The influenza vaccination question in adults with HIV remained unresolved.

**Pilot decision · Hold.** The two machine readers agreed on 17 of 18 pair labels, but 11 studies were available only as abstracts, above the limit of six. Neither finding retained enough comparable evidence after excluding those studies or after excluding studies the reviewers already knew. Clinical review is pending.

## Revised six-question pilot · 25 December 2026 UTC

**[Read the rerun](research/pilot-v2/README.md)** · [Open the searchable atlas](research/pilot-v2/results/atlas.html) · [Read the six answers](research/pilot-v2/results/QUESTIONS.md) · [Inspect the evidence](research/pilot-v2/results/EVIDENCE.md)

**Pilot decision · Hold.** Two independent machine readers agreed on 17 of 18 specified comparison designs. Five comparisons relate a measurement to an outcome in the same people. One vaccine study links a controlled cell response to subsequent zoster, with an unresolved risk-set question. None established that changing the measured response explained the clinical outcome.

The [revised method](research/pilot-v2/METHODS.md) distinguishes study exposure, laboratory comparison and outcome timing. The [sensitivity checks](research/pilot-v2/results/SENSITIVITY.md) show which conclusions change under stricter readings. The [clinical review guide](research/pilot-v2/REVIEW.md) records what remains open. All six questions received independent machine readings.

## First pilot and supplement · Historical results

**[Read the pilot](research/pilot/README.md)** · [Browse the index](research/pilot/INDEX.md) · [Look up a term](research/pilot/DICTIONARY.md) · [Explore the links](research/pilot/figures/links.html)

Five entries completed the original machine review, with 147 observations across those entries and six checks. Reviewers labeled 11 of 39 proposed connections supportive under the earlier rules. Seven of those 11 cited a record from each arm. The separate [sixth assessment](research/pilot/entries/supplement/P06-early-inflammatory-coordination.md) added 13 records. The [comparison register](research/pilot-v2/results/CONTINUITY.md) traces all 42 proposals into the rerun.

| Start here | Use it to |
|---|---|
| [Critical evaluation](research/pilot/CRITIQUE.md) | See which parts of the original approach held up and where it needs revision. |
| [Primary source checks](research/pilot/verification/source-update.md) | Trace corrected trial denominators, time windows and remaining discrepancies. |
| [Human review list](research/pilot/verification/review-list.md) | Review disputed judgments and the assumptions behind each proposed explanation. |
| [Rebuild and tests](research/pilot/README.md#reproduce-the-pilot) | Regenerate the index, dictionary, tables and interactive figure locally. |

These are research findings pending clinical review. The pilot offers no clinical recommendations. The [IDSA Immunomodulators Infection Risk Dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) remains the expert authority for covered agent–infection questions.

## Working plan and original materials

**[Read the working plan](research/PLAN.md)** · [Eight-page plan and fillable review sheets](output/pdf/IKHIS-plan.pdf) · [Start from an event or a measurement](research/FIRST_REVIEW.md#starting-from-an-event-or-a-measurement)

The opening collection covered neutrophil supply, intestinal inflammation, skin barrier function, immune recall, antibody function and early inflammatory responses. It included clinical definition checks for fungal, parasitic and mycobacterial disease. Respiratory studies are one part of that range.

**Manual review.** The original plan PDF contains two examples on pages 4 and 5 and reading sheets on pages 7 and 8. Use the [current protocol](research/PROTOCOL.md#what-to-record) and [claim review sheet](research/triangulation/REVIEW.md) for new readings.

| Document | Use it to |
|---|---|
| [Scientific blueprint and function map](research/BLUEPRINT.md) | Define the atlas, navigate the current function families and measure coverage. |
| [Opening questions and study guide](research/FIRST_REVIEW.md) | Calibrate on two worked cases and plan four more, with primary sources and unresolved questions. |
| [Independent reading sheet](research/READER.md) | Give reviewers the next four questions and source links without the draft interpretations. |
| [Manual review protocol](research/PROTOCOL.md) | Record results, evaluate a connection, use the [blank entry](research/PROTOCOL.md#a-blank-entry-for-manual-review) and check quality. |
| [Atlas Steward](.codex/agents/atlas_steward.toml) | [Project instructions](AGENTS.md) require this independent, read-only review at the start and end of substantive atlas work. The steward checks scope, evidence and how the diagram represents each result. |
| [Source review](research/SOURCE_REVIEW.md) | Choose a clinical, experimental or reference source and check where evidence overlaps. |
| [Earlier worked examples](research/EXAMPLES.md) | Inspect published human studies and [sample dictionary entries](research/EXAMPLES.md#sample-dictionary-entries). |

The [23 December research brief](output/pdf/IKHIS-research-brief.pdf) records the earlier vaccine-centered proposal. That study is now [optional](research/PROTOCOL.md#optional-vaccination-study).

## Preserved work

| Collection | Contents |
|---|---|
| [Earlier atlas](atlas/README.md) | [Release 0.2.0](atlas/reports/RELEASE_0.2.0.md), [candidate 0.3.0 awaiting independent review](atlas/reports/CANDIDATE_0.3.0.md) and [reproduction notes](atlas/RUNNING.md). |
| [Earlier data dictionary](data_dictionary/README.md) | The [file and study catalog](data_dictionary/reports/DATA_DICTIONARY.md), including [HR-VILAGE](https://huggingface.co/datasets/xuejun72/HR-VILAGE-3K3M) and original study records. It distinguishes data products, access routes and variable definitions. |

The new research plan leaves these historical records and their review status intact. The original [HR-VILAGE paper](https://doi.org/10.48550/arXiv.2505.14725) and [author repository](https://github.com/XuejunSun98/HR-VILAGE-3K3M) describe the harmonized resource.

The atlas moved into its own directory on 14 September 2026. Its Git history remains at the IKHIS root. Run historical atlas commands from `atlas/` using the [original instructions](atlas/RUNNING.md).
