# IKHIS · Human immune atlas

**Research draft 0.1.0 · 26 December 2026**
[Read the questions](ATLAS.md) · [Dictionary](DICTIONARY.md) · [Evidence ledger](EVIDENCE.md) · [Offline browser](index.html) · [Blueprint](../research/BLUEPRINT.md)

What does a human immune function contribute in a particular setting? Each question places a measured response beside clinical observations and explains how far those records can be read together.

Open [index.html](index.html) locally for the searchable edition. If viewing the repository on GitHub, download the HTML file first. The file contains the data, styles and code. Only the external source links require internet access. Choose **Coverage** to see open questions or download the joined catalog as JSON or the observations as CSV.

## Ways in

| Start with | Follow the evidence |
|---|---|
| A function | [Circulating neutrophils](ATLAS.md#neutrophil-supply) connects a trial’s count and event outcomes. Follow [recruitment](ATLAS.md#cell-recruitment) to see what the blood count misses. |
| A clinical event | [C. difficile test positivity](DICTIONARY.md#ev.c-difficile-test-positivity) and [clinical infection](DICTIONARY.md#ev.c-difficile-infection) lead to two analyses of the same cohort. |
| An immune alteration | [Antibody deficiency](ATLAS.md#antibody-response) brings together a vaccine probe, a symptom diary and surveillance. [Antibody responses during therapy](ATLAS.md#treatment-antibodies) raises a related question in a different population. |
| A measurement | [CMV-specific assay](ATLAS.md#transplant-response) follows a test forward to disease in the same people. [Lymph-node selection](ATLAS.md#b-cell-selection) has no matching clinical follow-up in this collection. |
| A clinical course | [Recovery after illness](ATLAS.md#clinical-recovery) begins with diagnosed cases. The denominator changes when the question shifts from survival to return of function. |

**HOST** records defined experimental changes or probes in people, tissues and human cell preparations. **PATHOGEN** records events occurring during a documented immune state or intervention, including detection, illness, complications and recovery. A drug can be assigned at random while infection exposure occurs naturally. **Context** holds supporting observations such as a biopsy comparison without an imposed perturbation or a flare without an infection definition.

## What the first edition covers

| Unit | Count | Interpretation |
|---|---:|---|
| Function families | 12 | The original [physiology index](../research/BLUEPRINT.md#the-first-function-map). Coverage within each family is selective. |
| Questions | 27 | 24 have observations in both arms, two have HOST evidence only and one has clinical evidence only. |
| Distinct observations | 91 | 51 HOST, 35 PATHOGEN and five context records. A record can appear under multiple questions. |
| Source records | 67 | 64 indexed publications and three trial registry records. Several reports can describe the same people. |
| Dictionary terms | 356 | 282 earlier terms, 10 second-pilot distinctions and 64 additions. Search labels and source wording do not create additional terms. |
| Historical index | 160 | Prior measurements, case definitions and exercises retained for lookup. These add no observations to the count above. |

One principal comparison uses individual follow-up. Eight use outcomes from a shared trial, eight compare separate studies and seven describe a more limited connection. Three questions have a missing arm. These categories describe the main question in each entry. They are not grades of evidence. Additional observations inside an entry can have other relationships.

**Reading limits.** The collection is a curated starting set. It has no systematic-search denominator. Independent human clinical review is pending. Forty-two source records rely on abstracts alone. At the individual observation level, 57 readings rely on abstracts, including a secondary outcome from a paper with another result previously read in more detail. Corrections and unresolved discrepancies are displayed alongside the relevant evidence. For example, the correction to the [intestinal cell study](EVIDENCE.md#gut-activation) replaced two images of tissue staining. Its functional comparison came from a separate figure. A missing field in an abstract says nothing about what the full article contains.

The browser displays 14 selected two-group comparisons. Bars start at zero. Percentages use a 0–100 scale. Other charts use the larger observed value as the local maximum. Compare groups within a chart. Open the observation for units, time, denominators, uncertainty and study limitations.

For agent-specific clinical guidance, use the [IDSA immunomodulator infection risk dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) where it covers the question. The study summaries are for research and education. They do not supply treatment or prevention recommendations.

## Sources and continuity

The six earlier topics return as working entries. The [crosswalk](data/crosswalk.json) assigns study context and narrower term references to each of the 24 [previously extracted comparisons](../research/pilot-v2/results/evidence.csv). The builder preserves their estimates, uncertainty, qualifications and source locations. In particular, the later extraction corrects the original source for P01-H2. Historical tags can cover multiple findings from one article. The current term links are specific to each measured outcome.

The other 67 observation records include new readings and narrower readings of some previously indexed material. Study identifiers connect reports from the same trial where known. Distinct identifiers never guarantee independent participants. The source index gives the citation and reading basis. The reviewed material varies by record, including registry tables, earlier extractions and indexed abstracts. Original articles and participant data are not distributed here.

The [first dictionary](../research/pilot/data/terms.csv), [source wording](../research/pilot/data/term_sources.csv), [second glossary](../research/pilot-v2/inputs/glossary.tsv) and [earlier inventory](../research/pilot-v2/results/inventory.csv) remain intact. The [third pilot](../research/pilot-v3/README.md) remains a separate review. Its findings and holds stand. This edition reuses selected observations for description and does not change the status of earlier claims.

## Editing the atlas

Edit the inputs below. The builder regenerates the three Markdown views and the standalone HTML.

| File | Contents |
|---|---|
| [entries.json](data/entries.json) | One question, family, relationship, observation identifiers, term identifiers, interpretation, limitations and related entries. |
| [observations.json](data/observations.json) | Study, arm, setting, population, tissue, readout, comparison, denominator, window, result, uncertainty, limitation and locator. Use `prior` where a record revisits a historical observation. |
| [studies.json](data/studies.json) | Primary source metadata. Use a PMID or a registry identifier. Set `access` on a specific observation if its reading differs from the source default. |
| [terms.json](data/terms.json) · [search_terms.json](data/search_terms.json) | Added definitions and distinctions, plus search expressions for inherited terms. Search expressions include narrower examples and are not ontology equivalences. |
| [plots.json](data/plots.json) | Optional values and labels in the order of the recorded comparison. Keep the uncertainty and full comparison in the underlying observation. |
| [edition.json](data/edition.json) | Version, review status, external guidance and relationship descriptions. |

To add a result, check for an existing study and observation first. Reuse the observation identifier if only its interpretation changes. Give a different endpoint or time window its own record. Link it to the relevant question and describe what the reader can and cannot infer. Where a comparison is unavailable, state why and keep the missing side visible. Add a new dictionary term only when an existing definition would blur a meaningful distinction.

## Rebuild offline

From the repository root, with Python 3.10 or newer and no third-party packages, run

```sh
python3 -I immune-atlas/tools/build.py --write
python3 -I immune-atlas/tools/build.py
python3 -I immune-atlas/tools/test_atlas.py
```

The default build checks for stale files without changing them. To write the same joined data as the HTML catalog, use `python3 -I immune-atlas/tools/build.py --export /tmp/ikhis-catalog.json` with a new destination. The [builder](tools/build.py) checks identifiers, nonempty fields, source links, group values, arm availability, shared study identifiers and cross-references. These checks establish internal consistency. Scientific interpretation still requires review.

<a id="reference-vocabularies"></a>
## Reference vocabularies

The [terminology links](data/mappings.tsv) contain source identifiers and labels with IKHIS scope notes. **Concept** means that the external record names the intended biological concept. **Broader category** leaves out at least one distinction. **Example** names a more specific case. **Related process** and **Related structure** point to a useful part of the biology. A gene identifier names the encoding gene, while a protein accession identifies a reviewed human protein record. Neither determines the assay result. Relationships reflect this edition’s interpretation.

Labels and identifiers are credited to the [Cell Ontology](https://obofoundry.org/ontology/cl.html) (22 December 2026), [Uberon](https://obofoundry.org/ontology/uberon.html) (5 November 2026), [Gene Ontology Consortium](https://geneontology.org/docs/go-citation-policy/) (26 July 2026, checked in [QuickGO](https://www.ebi.ac.uk/QuickGO/)), [UniProt Consortium](https://www.uniprot.org/help/license) and [HGNC](https://www.genenames.org/) via UniProtKB cross-references. The mapping table records the source release or basis and the date checked. See each source for terms of reuse, including [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where applicable. Local definitions and qualifications are separate from external labels.
