# IKHIS · The human immune network

**[Open the network](index.html)** · [One-page poster](../output/pdf/IKHIS-immune-network.pdf) · [Vector diagram](network.svg) · [GraphML](network.graphml)

![Illustrated overview of connections among fourteen families of human immunity.](overview.svg)

Download [index.html](index.html) and open it locally. The map, definitions and human evidence work offline. Only external reading links need a connection. The full diagram contains 152 links between families. The overview highlights 21 of them.

The [family review](FAMILIES.md) explains why **cell traffic**, **signal exchange** and **systemic responses** have separate regions. The [function table](COVERAGE.md#functions) lists all 36 branches and 82 functions. In the reader, choose **Evidence → Coverage** to locate functions by the evidence on their links.

## Reading the map

- **Overview** shows all fourteen families. Select an illustration to zoom to a region or select a line to see its exact endpoints. A family name above the diagram opens its concepts and comparisons.
- **Full network** shows every biological concept and labeled link. Drag to move. Scroll, pinch or use the zoom buttons. Hover over a connection or focus it with the keyboard to trace both endpoints. The fit button frames the selection. Select a concept to highlight its neighbors or a connection to read the explanation. Switch between the close-up and **On map** for context.
- **Experiments** opens the [comparison index](index.html#network/experiments). Select a family, setting, comparison type or link role. The null and inconclusive filter keeps comparisons with an unclear result and marks only links to those outcomes. Select a comparison for both groups and its full set of outcomes. Choose **On map** to see just the supported links for that comparison.
- **Paths** traces one example per family. Each step follows an existing link in the direction shown on the diagram. Select a step for its evidence or choose **Compare two results** to see a pair on that path. Expand the list of open steps to see where the control or the relevant measurement is missing.
- **Search** finds family names, concepts, aliases, relationships, questions, outcomes and publication identifiers. Press `/` to search, the arrow keys to pan, `+` or `−` to zoom, `Home` for the overview and `Escape` to close a selection. The browser’s Back button retraces selected items.
- **Evidence** opens the study index. Choose **View in the network** on a question, result, source, term or chapter to return to its diagram.

### What the symbols mean

Each concept has one home region for navigation. A color identifies that region. A function can act in several places. Filled labels identify functions. Outlined labels have a cell, molecule or tissue symbol. The main sheet includes all 82 functions, 58 cells or cell states, 124 molecules or complexes and 46 tissues or compartments in the current dictionary.

| Mark | Count | How to read it |
|---|---:|---|
| Arrow | 242 | Read the verb from the subject to the object. An action can involve intermediate steps. |
| Bar | 15 | The subject can restrain the activity shown at the bar. |
| Open circle at the end of a line | 235 | Read the label for a location, a class, a component or another contextual relationship. |
| Dashed line with a square | 33 | The label describes something measured or compared in a study. |

A crossing has no meaning unless the two lines end on a labeled concept. The diagram represents selected relationships. It makes no claim about the effect of following an entire path or the absence of an undrawn connection.

### Experimental evidence beside a link

The [experimental guide](EXPERIMENTS.md) connects **310 HOST results** to **210 comparisons** across all fourteen families. The 148 source records include 146 articles and two registry records. Of the 310 results, 220 stand alone and 90 also appear in existing questions. Each result retains one record even when it helps interpret several links.

Edition 0.6.0 adds 45 comparisons across all fourteen families, placing 44 earlier results and 16 new HOST measurements on the map. Compare [speed and direction](index.html#network/experiment/track-motion) or the [timing of iron changes](index.html#network/experiment/hepcidin-iron). [Six functions](COVERAGE.md#unmapped) explain why the closest measurements leave their arrows untested.

The marks beside the **label** tell you what investigators did. The symbol at the **end of the line** tells you how to read the relationship.

| Beside the label | Links on the full map | Meaning |
|---|---:|---|
| Diamond | 71 | **Input varied.** Investigators changed the named input and recorded a relevant response. |
| Hollow circle | 168 more | **Response measured.** The study assessed the response or feature. It may have changed a different input. |
| No marker | 71 with related measurements only | **Related readout.** A nearby measurement helps interpretation without testing the stated relationship. |
| No marker | 215 other links | No comparison has been assigned to this link in the guide. Background reading and study tags can still be available. |

One link may have different roles in different studies. The full sheet gives priority to the diamond. Choosing a comparison shows only its own roles. The [surface and soluble BCMA comparison](EXPERIMENTS.md#bcma-compartments) shows why the measured subset matters. The [shuffled clone labels](EXPERIMENTS.md#clone-fates) supply a model reference and receive no marker.

The guide groups 147 comparisons with controls, 34 with earlier measurements, 28 between groups, sites or cell subsets and one with a model reference. A control can be a parallel cell condition, a paired control or an assigned group. The design label specifies random allocation for 55 comparisons. These counts describe contrasts, and a trial can supply several. The **Null or inconclusive** filter includes 45 comparisons. An unclear difference or undetected response leaves uncertainty about equivalence. Markers describe what was examined. They convey no effect size, certainty or clinical benefit.

### Comparing results on a link

On 168 links, **Compare results** offers two or more measurements. Choose a result on either side or select **Swap results**. The study’s reference group stays with its estimate. Compare the denominators, time windows and sample types before interpreting a difference. Results with a common source or overlapping participants can describe the same experiment.

- [Airway clearance](index.html#compare/bronchial-load-beat,bronchial-load-speed?link=site.cilia~fn.clear-surfaces&step=F02/3) pairs beat frequency with transport speed in the same cultures.
- [B-cell selection](index.html#compare/flu-clone-count,flu-largest?link=cell.b~fn.select-clones&step=F06/1) separates size at a visit from growth in relative frequency since baseline. Both provide context for selection.
- [Immune memory](index.html#compare/menc-crm-tt,menc-tt-control?link=cell.memory-b~fn.recall-b&step=F10/1) shows how the same 34 children can contribute to two comparisons in different roles.

The [fourteen paths](index.html#network/paths) contain 43 steps and share one link. On **35 of 42 distinct links**, a controlled comparison varied the input (12) or measured the response (23 more). Both the control and the measurement must come from the same comparison on that link. On the original 38 links, the count was 12 in 0.4.0 and 33 in both 0.5.0 and 0.6.0. **With control** applies to the step, even when the two selected results come from other designs.

The [seven remaining steps](EXPERIMENTS.md#steps-without-a-controlled-input-or-response) include three with related measurements only (urate and the inflammasome, peptide display and T-cell priming, B cells and clonal selection). Three have measurements from other designs (selection and differentiation, perforin and target killing, IL-6 and hepcidin). The step from mediator release to interferon beta has no experimental mapping. The gaps describe this collection. They cannot establish that a study is absent from the literature.

### Where the human studies fit

Each of the 286 question diagrams branches to a selected HOST result and a selected PATHOGEN result. The source appears beneath each result. Branches meet when the source identifier is the same. A shared paper alone cannot establish individual follow-up. Select either result for the original population, comparison, timing, uncertainty and source location.

The [relationship table](data/network_links.tsv) gives the subject, object, relationship type, short label, explanation and reading links. A reading key names a [background source](data/network_reading.tsv). A key starting with `@` names a related [human question](ATLAS.md). At least one observation in that question must tag an endpoint. A study may address only one concept, and even a record tagged with both concepts may never have tested the relationship. The viewer distinguishes these cases and provides direct links to the tagged results.

### Graph data

[GraphML](network.graphml) includes all 1,251 dictionary terms, 14 families, 286 questions, 210 experimental comparisons, 2,199 observations and 969 source records. Filter edges by `relation` to select the desired view.

| Relation | Meaning |
|---|---|
| `action`, `restraint`, `context`, `observation` | The 525 labeled links on the main sheet. The `paths` field gives family and step where applicable. |
| `index`, `annotation` | A dictionary parent, family membership, a question’s topic or a term tagged on a result. |
| `measurement` | An `experiment.` vertex points to a `result.` vertex. The caption gives the direction for the condition relative to its reference. |
| `cross_reference` | A reading suggestion from a comparison to a related question. The question’s participants and outcomes can differ. |
| `evidence`, `source` | A question points to a result. A result points to the report containing it. |
| `comparison` | The featured HOST result is listed first for reading. Use the label and description to assess timing. An illness can predate testing. |

On each biological link, `input_varied`, `response_measured` and `related_readout` list the applicable experiment vertex IDs. Parse `evidence_links` as JSON to recover the result IDs and scope of each match. A single comparison can include several results with different implications for that link. The `controlled_role` field restricts the role to controlled comparisons. The `path_examples` JSON records the paired result IDs and the question for a guided step.

The combined graph has 4,929 vertices and 20,993 links. The 310 concepts on the main sheet form a single connected group when direction is ignored. The export retains 21 terms with no tagged observation, including 15 with no links. In the viewer, **Export** saves the poster as SVG, the full catalog as JSON or either of two CSVs. **Relationships** lists the 525 links, comparison IDs by role, `controlled_role` and `path_steps`. **Experiment links** has 758 rows, one per comparison, result and link combination. The `path_steps` column names every placement of that link. `path_examples` names paths that feature the specific result on it. Join `result_id` to `id` in the **Evidence** CSV. Use `experiment_id` to group results and keep the existing `experiment` field for the study type. Count distinct IDs before summarizing observations or publications.

To open just the diagram in R with igraph, run this from the repository root.

```r
library(igraph)
atlas <- read_graph("immune-atlas/network.graphml", format = "graphml")
drawn <- c("action", "restraint", "context", "observation")
network <- subgraph_from_edges(atlas, E(atlas)[relation %in% drawn], delete.vertices = TRUE)
stopifnot(vcount(network) == 310, ecount(network) == 525, is_connected(network, mode = "weak"))
```

## Evidence edition 0.6.0 · 29 December 2026

[Study questions](ATLAS.md) · [Evidence reference PDF](../output/pdf/IKHIS-human-immune-atlas.pdf) · [Dictionary](DICTIONARY.md) · [Coverage](COVERAGE.md) · [Blueprint](../research/BLUEPRINT.md)

## Try a question

In [severe chronic neutropenia](ATLAS.md#neutrophil-supply), the trial measured blood counts and recorded infection-related events. The event definition included fever. The groups contributed different lengths of follow-up. A treatment comparison can show a shift in both outcomes while leaving open whether the people with the largest early count gains experienced the fewest events. Compare that design with an [earlier measurement followed by an outcome in the same people](ATLAS.md#cd4-landmark).

| Start with | What to look for |
|---|---|
| [210 human comparisons](EXPERIMENTS.md) | Identify the reference, measurement and direction. Use the map to separate a varied input from a measured feature or neighboring result. |
| [14 function families and 286 questions](ATLAS.md) | Read the family chapter, then the two selected results. Check how the proposed explanation could change. |
| [14 worked comparisons](SYNTHESIS.md) | Compare study designs, shared sources of error, competing explanations and what remains when one source of evidence is removed. |
| [Measurements](MEASURES.md) and [tissues](TISSUES.md) | Distinguish a circulating cell count, a response in sampled tissue and a functional test. |
| [97 clinical readings](CLINICAL.md) and [63 outcome topics](EVENTS.md) | Start with an infection, test result, complication or recovery. Identify whether the finding was measured directly or included in a broader outcome. |
| [129 clinical settings](SETTINGS.md) and [35 immune disorders](CONDITIONS.md) | Look up the population at risk, clinical definition and method of finding cases. The disorder guide contains selected examples in each of the 11 IUIS groups. |
| [157 interventions](INTERVENTIONS.md) | Distinguish treatments being compared from background therapy and interventions used to measure a response. |
| [162 follow-up comparisons](FOLLOWUP.md) | Trace who was measured, when an event occurred and whether the study linked those records within individuals. |
| [Dictionary](DICTIONARY.md) and [observation ledger](EVIDENCE.md) | Check the definition and original wording. Open the result for its actual denominator, units, time window, estimate, uncertainty and source location. |
| [Source register](SOURCES.md) and [coverage](COVERAGE.md) | Check reading depth, overlapping reports, registrations, correction notices and remaining gaps. |

## How the evidence fits together

The [blueprint](../research/BLUEPRINT.md) organizes the atlas by immune function. Each observation has one role. A single study can contribute to both arms.

- **HOST** records human immune measurements. Some studies assign a therapy or a challenge, some use laboratory assays and others observe people over time. The design determines what can be concluded from a change.
- **PATHOGEN** records naturally occurring events during treatment or in people with inborn or acquired changes in immunity. Exposure can be natural even in a randomized treatment trial. Detection, illness, complications and recovery require different denominators.
- **Context** includes supporting findings such as an unperturbed tissue comparison or a flare without a defined infection.

The edition contains **2,199 distinct observations** (1,138 HOST, 933 PATHOGEN, 128 context), **969 source records** and **1,251 terms**. A result can appear in several questions. Several reports can describe one study, and study labels alone cannot establish independent cohorts. The 178 charts illustrate selected comparisons. Compare values within a chart and read the accompanying uncertainty.

All 286 questions include both arms. The main connection is a shared trial in 119 questions, a shared cohort in 47, separate studies in 42, related observations in 38, individual follow-up in 33 and overlapping trials in seven. A question can include additional comparisons. The highlighted pair has its own description of how the results relate.

The [timing guide](FOLLOWUP.md) distinguishes 53 comparisons with earlier measurements, 13 restricted to later cases and five that update the measurement during follow-up. An updated value can fall on the day of the event. Another 48 comparisons report only group results. The rest involve illness before or during testing, or uncertain timing. Timing alone cannot establish a causal mechanism.

## What this edition can support

This is a **descriptive collection of selected public human research**. It has no systematic-search denominator. The [coverage report](COVERAGE.md) gives family and question counts and identifies evidence drawn from trial safety reporting, cohorts of diagnosed cases and abstracts. An abstract may omit information available in the paper. A paper with detailed results for one endpoint can still have an abstract-only reading for another. Check the reading basis on the individual observation.

The [evidence review](VERIFICATION.md) revisits all 245 observations supported only by abstracts in v0.2.0. We checked 75 in articles or author manuscripts and 153 against additional material. The remaining 17 still depend on abstracts, including one result in the [marrow egress comparison](ATLAS.md#marrow-egress). A later [regulatory cell percentage](EVIDENCE.md#df-il2-share) falls outside the original review, bringing the total to 18 abstract-only observations. Excerpts, theses, trial registries and reviews can clarify a result while leaving some estimates or intervals available only in the abstract. A plain language summary from the same authors can check internal consistency. It supplies no independent replication. Evidence access and certainty are separate judgments.

Open **Coverage** to inspect the results by arm or family. Use **Review of v0.2.0** in the observation filters for the fixed set. The CSV includes the current access label, a `recheck` category for that set and a `corroboration` field where a later check supplements preserved pilot wording. When only some findings in a report have supporting material, the source register names the specific result IDs next to each link. The reader and CSV omit checks that apply only to other results. A link marked **Study context only** cannot verify an outcome. Blank review fields mean that the record falls outside the original check. The [original record list](data/evidence_baseline.json) and [comparison notes](data/evidence_notes.json) feed the reader, Markdown and print editions.

We clarified three of the five original correction warnings. The other two remain unresolved, as does a later warning for [CASCADE](SOURCES.md#34256031). The [source register](SOURCES.md#withheld) also lists two reports withheld pending clarification. Independent human clinical and methods review remains pending. The worked comparisons are retrospective. The edition provides no individual risk predictions or treatment recommendations. See [IDSA guidance](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) for the agents it covers.

## Continuity with the pilots

The [historical index](INVENTORY.md) accounts for all 160 earlier records, including definitions, exercises and records mapped to current observations. The [crosswalk](data/crosswalk.json) supplies context and specific terms for the 24 [previously extracted comparisons](../research/pilot-v2/results/evidence.csv). The builder retains their estimates, uncertainty, qualifications and source locations. The [third pilot index](PILOT.md) traces the 18 prespecified evidence slots. The [second](../research/pilot-v2/README.md) and [third](../research/pilot-v3/README.md) pilots keep their original review decisions.

## Editing the atlas

The [Atlas Steward brief](../.codex/agents/atlas_steward.toml) defines the independent read-only review. Follow the [project instructions](../AGENTS.md) at the start of substantive work and again on the rebuilt edition. The steward reports gaps and checks previous findings. The author makes changes. Independent human review remains separate.

Edit the inputs and regenerate the diagrams, reader, guides and PDFs together. Check for an existing result before adding a record. Reuse its identifier when only the interpretation changes. Give a distinct endpoint or time window its own record. Preserve uncertainty, discrepancies and study overlap.

| Inputs | Contents |
|---|---|
| [Map regions](data/network_regions.tsv), [concepts](data/network_nodes.tsv), [overview](data/network_overview.tsv) | Family colors, short labels, positions and the selection of cross-family links. |
| [Links](data/network_links.tsv), [reading](data/network_reading.tsv), [paths](data/network_paths.tsv), [paired examples](data/network_path_examples.tsv) | Relationship descriptions, references, ordered paths and two distinct measurements on one link per path. |
| [Experiments](data/experiments.json) | One comparison from one source record with its condition, reference and HOST outcomes. Each link names only the relevant outcomes, their role and a short explanation. Optional `see_also` links do not change the question or its denominator. |
| [Edition](data/edition.json), [chapters](data/chapters.json), [branches](data/family_branches.json), [questions](data/entries.json), [selected comparisons](data/comparisons.json), [synthesis](data/synthesis.json) | Scope, family chapters, results linked to each question, paired readings and interpretation. |
| [Observations](data/observations.json), [study details](data/studies.json), [registrations](data/registrations.tsv), [source context](data/source_context.tsv), [held reports](data/review.json) | Study, population, result, provenance and limitations. An observation can override its source’s default reading basis. |
| [Observation context](data/context.tsv), [fields](data/context_fields.json), [clinical guide](data/clinical.json), [topics](data/events.json), [timing](data/followup.json) | Observation-level filters, clinical routes and comparisons over time. |
| [Settings](data/settings.json), [disorders](data/disorders.json), [interventions](data/interventions.json) | The clinical population and the role of each diagnosis or intervention. |
| [Definitions](data/terms.json), [changes to inherited definitions](data/term_revisions.json), [search terms](data/search_terms.json), [mappings](data/mappings.tsv) | Local terms, alternative wording and qualified links to reference vocabularies. Search expressions can include narrower examples. |
| [Prior observations](data/crosswalk.json), [inventory readings](data/inventory_review.json), [third pilot readings](data/pilot_review.json), [plots](data/plots.json) | Links to earlier records and values for selected charts. |

## Rebuild offline

Run from the repository root with Python 3.10 or newer. The reader, Markdown checks and tests use the standard library.

```sh
python3 -I immune-atlas/tools/build.py
python3 -I immune-atlas/tools/test_atlas.py
python3 -I immune-atlas/tools/test_network.py
python3 -I immune-atlas/tools/lock.py
```

The default [build](tools/build.py) compares generated files with the checkout. Use `python3 -I immune-atlas/tools/build.py --write` to regenerate them. Use `--export` followed by a new file path to save the joined catalog as JSON. For browser diagnostics, run `python3 -I immune-atlas/tools/reader_check.py /tmp/ikhis-check.html` with an unused path, then open that file locally. Use `python3 -I immune-atlas/tools/reader_check.py --network /tmp/ikhis-map-check.html` for the diagram checks. The first line of each test file reports the result.

The [poster builder](tools/print_network.py) requires `rsvg-convert` from librsvg. Run `python3 -I immune-atlas/tools/print_network.py --write` to build the single sheet or `--check` to reproduce it. Supply `--converter` with the executable path if needed. This rendering used librsvg 2.60.0, Cairo 1.18.4, Arial and Georgia. The SVG is the renderer-independent master.

The [evidence print builder](tools/print_atlas.py) also needs ReportLab and DejaVu Sans and Serif in regular and bold. The reference build used Python 3.12 and ReportLab 4.4.10. Supply `--font-dir` if needed. Use `python3 -I immune-atlas/tools/print_atlas.py` to write the PDF, or add `--check` to compare it byte for byte. A change in fonts or rendering dependencies can change those bytes.

The [checksum manifest](SHA256SUMS) covers edition inputs, the steward brief and project instructions, inherited source tables, tools, documentation, generated views and both PDFs. Verify it with the [lock checker](tools/lock.py) or `shasum -a 256 -c immune-atlas/SHA256SUMS`. Only regenerate the manifest with `--write` after reviewing changes and rebuilding all views. Checks establish reproducibility and internal consistency. Clinical interpretation requires separate review.

The optional [agent name check](tools/check_agents.py) takes the original [IDSA Supplementary Table 2](https://www.idsociety.org/globalassets/idsa/practice-guidelines/immunomod/supplementary-table-2.xlsx) as a local workbook. [Edition metadata](data/edition.json) records the expected checksum. The comparison checks ingredient names and does not transfer a clinical judgment.

<a id="reference-vocabularies"></a>
## Reference vocabularies

The [terminology links](data/mappings.tsv) contain source identifiers and labels with IKHIS scope notes. **Concept** means that the external record names the intended biological concept. **Broader category** leaves out at least one distinction. **Example** names a more specific case. **Related process** and **Related structure** point to a useful part of the biology. A gene identifier names the encoding gene, while a protein accession identifies a reviewed human protein record. Neither determines the assay result. Relationships reflect this edition’s interpretation.

Labels and identifiers are credited to the [Cell Ontology](https://obofoundry.org/ontology/cl.html) (22 December 2026), [Uberon](https://obofoundry.org/ontology/uberon.html) (5 November 2026), [Gene Ontology Consortium](https://geneontology.org/docs/go-citation-policy/) (26 July 2026, checked in [QuickGO](https://www.ebi.ac.uk/QuickGO/)), [UniProt Consortium](https://www.uniprot.org/help/license) and [HGNC](https://www.genenames.org/) via UniProtKB cross-references. The mapping table records the source release or basis and the date checked. Additional checks on 29 December 2026 used the Cell Ontology (13 November 2026) and Uberon via OLS, QuickGO and reviewed UniProtKB records with HGNC cross-references. See each source for terms of reuse, including [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where applicable. Local definitions and qualifications are separate from external labels.

Mondo identifiers and labels come from the [Mondo Disease Ontology](https://mondo.monarchinitiative.org/pages/download/) (1 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/docs/termsofservice.html) data (7 December 2026) come from the US National Library of Medicine, part of the National Institutes of Health, Department of Health and Human Services. NLM bears no responsibility for IKHIS and does not endorse or recommend it or any other product.
