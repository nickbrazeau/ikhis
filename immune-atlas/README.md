# IKHIS · Human immune atlas

**Research edition 0.3.0 · 28 December 2026**
[Offline reader](index.html) · [Print edition](../output/pdf/IKHIS-human-immune-atlas.pdf) · [Atlas](ATLAS.md) · [Dictionary](DICTIONARY.md) · [Coverage](COVERAGE.md) · [Blueprint](../research/BLUEPRINT.md)

**What does an immune function contribute in a particular human setting?** Start with an experimental measurement or a clinical observation. Each of the 286 questions brings the two together, explains where the comparison breaks down and identifies evidence that could change the interpretation.

Download [index.html](index.html) and open the file locally. It contains the data, search, filters, charts and side-by-side comparisons. Only the links to outside sources require internet access. Export a filtered set of observations as CSV, or use **Coverage** for the complete CSV and JSON catalog. The [PDF](../output/pdf/IKHIS-human-immune-atlas.pdf) includes bookmarks and internal links. The Markdown guides below open directly on GitHub.

## Try a question

In [severe chronic neutropenia](ATLAS.md#neutrophil-supply), the trial measured blood counts and recorded infection-related events. The event definition included fever. The groups contributed different lengths of follow-up. A treatment comparison can show a shift in both outcomes while leaving open whether the people with the largest early count gains experienced the fewest events. Compare that design with an [earlier measurement followed by an outcome in the same people](ATLAS.md#cd4-landmark).

| Start with | What to look for |
|---|---|
| [12 function families and 286 questions](ATLAS.md) | Read the family chapter, then the two selected results. Check how the proposed explanation could change. |
| [12 worked comparisons](SYNTHESIS.md) | Compare study designs, shared sources of error, competing explanations and what remains when one source of evidence is removed. |
| [Measurements](MEASURES.md) and [tissues](TISSUES.md) | Distinguish a circulating cell count, a response in sampled tissue and a functional test. |
| [97 clinical readings](CLINICAL.md) and [63 outcome topics](EVENTS.md) | Start with an infection, test result, complication or recovery. Identify whether the finding was measured directly or included in a broader outcome. |
| [129 clinical settings](SETTINGS.md) and [35 immune disorders](CONDITIONS.md) | Look up the population at risk, clinical definition and method of finding cases. The disorder guide contains selected examples in each of the 11 IUIS groups. |
| [153 interventions](INTERVENTIONS.md) | Distinguish treatments being compared from background therapy and interventions used to measure a response. |
| [161 follow-up comparisons](FOLLOWUP.md) | Trace who was measured, when an event occurred and whether the study linked those records within individuals. |
| [Dictionary](DICTIONARY.md) and [observation ledger](EVIDENCE.md) | Check the definition and original wording. Open the result for its actual denominator, units, time window, estimate, uncertainty and source location. |
| [Source register](SOURCES.md) and [coverage](COVERAGE.md) | Check reading depth, overlapping reports, registrations, correction notices and remaining gaps. |

## How the evidence fits together

The [blueprint](../research/BLUEPRINT.md) organizes the atlas by immune function. Each observation has one role. A single study can contribute to both arms.

- **HOST** records responses to defined experimental changes or probes in people, tissues and human cell preparations. Assigned therapy, controlled challenge and laboratory assays have different interpretations.
- **PATHOGEN** records naturally occurring events during treatment or in people with inborn or acquired changes in immunity. Exposure can be natural even in a randomized treatment trial. Detection, illness, complications and recovery require different denominators.
- **Context** includes supporting findings such as an unperturbed tissue comparison or a flare without a defined infection.

The edition contains **1,973 distinct observations** (912 HOST, 933 PATHOGEN, 128 context), **887 source records** and **1,148 terms**. A result can appear in several questions. Several reports can describe one study, and study labels alone cannot establish independent cohorts. The 141 charts illustrate selected comparisons. Compare values within a chart and read the accompanying uncertainty.

All 286 questions include both arms. The main connection is a shared trial in 119 questions, a shared cohort in 47, separate studies in 42, related observations in 38, individual follow-up in 33 and overlapping trials in seven. A question can include additional comparisons. The highlighted pair has its own description of how the results relate.

The [timing guide](FOLLOWUP.md) distinguishes 53 comparisons with earlier measurements, 13 restricted to later cases and five that update the measurement during follow-up. An updated value can fall on the day of the event. Another 47 comparisons report only group results. The rest involve illness before or during testing, or uncertain timing. Timing alone cannot establish a causal mechanism.

## What this edition can support

This is a **descriptive collection of selected public human research**. It has no systematic-search denominator. The [coverage report](COVERAGE.md) gives family and question counts and identifies evidence drawn from trial safety reporting, cohorts of diagnosed cases and abstracts. An abstract may omit information available in the paper. A paper with detailed results for one endpoint can still have an abstract-only reading for another. Check the reading basis on the individual observation.

The [evidence review](VERIFICATION.md) revisits all 245 observations supported only by abstracts in v0.2.0. We checked 75 in articles or author manuscripts and 153 against additional material. The remaining 17 still depend on abstracts, including one result in the [marrow egress comparison](ATLAS.md#marrow-egress). Excerpts, theses, trial registries and reviews can clarify a result while leaving some estimates or intervals available only in the abstract. A plain language summary from the same authors can check internal consistency. It supplies no independent replication. Evidence access and certainty are separate judgments.

Open **Coverage** to inspect the results by arm or family. Use **Review of v0.2.0** in the observation filters for the fixed set. The CSV includes the current access label, a `recheck` category for that set and a `corroboration` field where a later check supplements preserved pilot wording. When only some findings in a report have supporting material, the source register names the specific result IDs next to each link. The reader and CSV omit checks that apply only to other results. A link marked **Study context only** cannot verify an outcome. Blank review fields mean that the record falls outside the original check. The [original record list](data/evidence_baseline.json) and [comparison notes](data/evidence_notes.json) feed the reader, Markdown and print editions.

We clarified three of the five original correction warnings. The other two remain unresolved, as does a later warning for [CASCADE](SOURCES.md#34256031). The [source register](SOURCES.md#withheld) also lists two reports withheld pending clarification. Independent human clinical and methods review remains pending. The worked comparisons are retrospective. The edition provides no individual risk predictions or treatment recommendations. See [IDSA guidance](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) for the agents it covers.

## Continuity with the pilots

The [historical index](INVENTORY.md) accounts for all 160 earlier records, including definitions, exercises and records mapped to current observations. The [crosswalk](data/crosswalk.json) supplies context and specific terms for the 24 [previously extracted comparisons](../research/pilot-v2/results/evidence.csv). The builder retains their estimates, uncertainty, qualifications and source locations. The [third pilot index](PILOT.md) traces the 18 prespecified evidence slots. The [second](../research/pilot-v2/README.md) and [third](../research/pilot-v3/README.md) pilots keep their original review decisions.

## Editing the atlas

Edit the inputs and regenerate the reader, guides and PDF together. Check for an existing result before adding a record. Reuse its identifier when only the interpretation changes. Give a distinct endpoint or time window its own record. Preserve uncertainty, discrepancies and study overlap.

| Inputs | Contents |
|---|---|
| [Edition](data/edition.json), [chapters](data/chapters.json), [questions](data/entries.json), [selected comparisons](data/comparisons.json), [synthesis](data/synthesis.json) | Scope, family chapters, results linked to each question, paired readings and interpretation. |
| [Observations](data/observations.json), [study details](data/studies.json), [registrations](data/registrations.tsv), [source context](data/source_context.tsv), [held reports](data/review.json) | Study, population, result, provenance and limitations. An observation can override its source’s default reading basis. |
| [Observation context](data/context.tsv), [fields](data/context_fields.json), [clinical guide](data/clinical.json), [topics](data/events.json), [timing](data/followup.json) | Observation-level filters, clinical routes and comparisons over time. |
| [Settings](data/settings.json), [disorders](data/disorders.json), [interventions](data/interventions.json) | The clinical population and the role of each diagnosis or intervention. |
| [Definitions](data/terms.json), [search terms](data/search_terms.json), [mappings](data/mappings.tsv) | Local terms, alternative wording and qualified links to reference vocabularies. Search expressions can include narrower examples. |
| [Prior observations](data/crosswalk.json), [inventory readings](data/inventory_review.json), [third pilot readings](data/pilot_review.json), [plots](data/plots.json) | Links to earlier records and values for selected charts. |

## Rebuild offline

Run from the repository root with Python 3.10 or newer. The reader, Markdown checks and tests use the standard library.

```sh
python3 -I immune-atlas/tools/build.py
python3 -I immune-atlas/tools/test_atlas.py
python3 -I immune-atlas/tools/lock.py
```

The default [build](tools/build.py) compares generated files with the checkout. Use `python3 -I immune-atlas/tools/build.py --write` to regenerate them. Use `--export` followed by a new file path to save the joined catalog as JSON. For browser diagnostics, run `python3 -I immune-atlas/tools/reader_check.py /tmp/ikhis-check.html` with an unused path, then open that file locally. The first line reports the result.

The [print builder](tools/print_atlas.py) also needs ReportLab and DejaVu Sans and Serif in regular and bold. The reference build used Python 3.12 and ReportLab 4.4.10. Supply `--font-dir` if needed. Use `python3 -I immune-atlas/tools/print_atlas.py` to write the PDF, or add `--check` to compare it byte for byte. A change in fonts or rendering dependencies can change those bytes.

The [checksum manifest](SHA256SUMS) covers edition inputs, inherited source tables, tools, documentation, generated views and the PDF. Verify it with the [lock checker](tools/lock.py) or `shasum -a 256 -c immune-atlas/SHA256SUMS`. Only regenerate the manifest with `--write` after reviewing changes and rebuilding all views. Checks establish reproducibility and internal consistency. Clinical interpretation requires separate review.

The optional [agent name check](tools/check_agents.py) takes the original [IDSA Supplementary Table 2](https://www.idsociety.org/globalassets/idsa/practice-guidelines/immunomod/supplementary-table-2.xlsx) as a local workbook. [Edition metadata](data/edition.json) records the expected checksum. The comparison checks ingredient names and does not transfer a clinical judgment.

<a id="reference-vocabularies"></a>
## Reference vocabularies

The [terminology links](data/mappings.tsv) contain source identifiers and labels with IKHIS scope notes. **Concept** means that the external record names the intended biological concept. **Broader category** leaves out at least one distinction. **Example** names a more specific case. **Related process** and **Related structure** point to a useful part of the biology. A gene identifier names the encoding gene, while a protein accession identifies a reviewed human protein record. Neither determines the assay result. Relationships reflect this edition’s interpretation.

Labels and identifiers are credited to the [Cell Ontology](https://obofoundry.org/ontology/cl.html) (22 December 2026), [Uberon](https://obofoundry.org/ontology/uberon.html) (5 November 2026), [Gene Ontology Consortium](https://geneontology.org/docs/go-citation-policy/) (26 July 2026, checked in [QuickGO](https://www.ebi.ac.uk/QuickGO/)), [UniProt Consortium](https://www.uniprot.org/help/license) and [HGNC](https://www.genenames.org/) via UniProtKB cross-references. The mapping table records the source release or basis and the date checked. See each source for terms of reuse, including [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where applicable. Local definitions and qualifications are separate from external labels.

Mondo identifiers and labels come from the [Mondo Disease Ontology](https://mondo.monarchinitiative.org/pages/download/) (1 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/docs/termsofservice.html) data (7 December 2026) come from the US National Library of Medicine, part of the National Institutes of Health, Department of Health and Human Services. NLM bears no responsibility for IKHIS and does not endorse or recommend it or any other product.
