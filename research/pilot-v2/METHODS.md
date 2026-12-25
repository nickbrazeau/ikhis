# How to read and reproduce revision 2.0

**Scope** · The unit is one specified measurement and one specified outcome in a population, comparison and time window. The pilot is a retrospective test of a reading method on six selected questions. It cannot estimate coverage of the immune system, prevalence of evidence in the literature or predictive performance in new patients.

[Decision](README.md) · [Locked plan](protocol/METHOD.md) · [Reader rubric](protocol/READING.md) · [Question sheet](protocol/questions.tsv) · [Controls](protocol/controls.tsv)

## Reading a record

1. Name the immune function. Identify the intervention, any nested assay contrast and the measured response separately. A serum level recorded in care is observational. A vaccine study can also report a separately controlled cell response.
2. Ascertain the natural event and count the right unit. Keep laboratory detection, a clinical syndrome, adjudication, use of care, hospitalization and death distinct. A natural outcome may occur during a trial. An outcome of a controlled exposure stays in HOST.
3. Trace the study family, denominators, calendar or risk intervals and publication overlap. The presence of two results in one article does not establish a joint analysis. Lack of a marker estimate leaves the clinical result intact.
4. Apply the [ordered rules](protocol/READING.md). Use the design for the named comparison alone. Record the individual direction, uncertainty and competing explanations separately. Different diagnoses, treatment groups, measures, outcome definitions, windows, units or adjustments can explain apparent disagreement. No pair in this rerun warrants a direct conflict claim.
5. Report contrasts using the published denominator and adjustment. Keep any arithmetic derived from counts separate. A reported zero, an inconclusive interval, an absent analysis and an inaccessible detail have different meanings.
6. For a proposed explanation, look for a pathway-specific effect, the assumptions needed to identify it and the competing paths considered. A statistical correlate can be useful on its own. None of the six questions yielded an identified mediation effect or an isolated-function intervention.

## How to use the two views

Open [the offline atlas](results/atlas.html) in a browser. Start from a measurement or an outcome, then open **Evidence and limits**. Follow an observation ID to its study, terms and earlier proposals. The four collections search independently. Use a study name, record ID, registry ID, PMID or term. Reset clears the current filters.

- Try **IgA** and open P05c. A blood culture being drawn is a care-use proxy. Switching to **Outcome first** preserves the open evidence.
- Try **TEWL** and compare the adult pooled endpoint with the furuncle listing in the smaller study. Opening P03c shows what was searched for a missing individual analysis.
- In **Dictionary**, search for **serious infection**. Related wording can map to different concepts. Labels identify a term discussed in a record, even if the source excludes that term from its primary endpoint.
- In **Earlier proposals**, open P04.6. Its two treatment-group comparisons and two selected case comparisons belong to one trial.

The tabular alternatives are [comparisons](results/comparisons.csv), [observations](results/inventory.csv), [earlier proposals](results/proposals.csv) and [components](results/components.csv). Study IDs refer to the original [147 observations](../pilot/data/observations.csv) and [13 supplemental records](../pilot/data/supplement/P06.observations.csv). Their original classifications and text are preserved. Use the [source updates](../pilot/data/source_updates.csv) and [new ledger](results/EVIDENCE.md) when an earlier limitation has been resolved.

## What is counted

| Quantity | Unit and limits |
|---|---|
| 18 | Fixed comparisons across six functions, with three per function. The starting pair is marked a. All 18 were double read. |
| 24 | Distinct result records behind those comparisons. A joint model contributes one result. Reusing the same observation in another comparison adds no result. A gap adds no observation. These are not 24 independent trials. |
| 42 | Earlier proposals, including three supplemental questions. Compare the **set** of designs for each parent before reconciliation. The 87 parts include two added from the same trial after independent review. |
| 160 | Historical observations, including 25 definition-check observations. Of the 135 others, 24 contribute to the fixed questions, 53 only to the earlier proposals and 58 supply family context. The source updates amend 11 observations without adding to this count. |
| 282 + 10 | The [archived terms](../pilot/data/terms.csv) and [provisional P06 labels](inputs/glossary.tsv). The [156 mappings](../pilot/data/term_sources.csv) refer to 127 source–phrase pairs, 126 distinct strings. “Inter-individual variability” occurs in two contexts. |
| 29 | Records read in the fixed [PubMed search](results/SEARCH.md). The [separate extraction](inputs/supplement.tsv) includes candidates, selected boundary cases and two previously known clinical analyses. It is outside the 24-result denominator. |

The earlier HOST labels in P01 through P05 describe 42 of 45 records as drug or vaccine related. The [new classification](inputs/classification.tsv) uses the actual study contrast. Six routine measurements move to observational status, giving 36 records under a defined drug or vaccine contrast, eight observational records and one dedicated laboratory response. The 36 include two readouts from one combined drug and vaccine study. Repeated findings from a study are not replications. Twelve experimental definition records and the clinical substudy measuring blood markers do not repair the coverage gap.

## Independence, access and timing

The lead had already seen the first pilot. The [local lock](protocol/lock.json) records the protocol, controls, queries and archived input digests before the new readings. It is a local integrity check. There was no public preregistration, external validation, or human adjudication. Do not treat a machine run time as a measure of reviewer effort.

Two independent machine readers received source locations and the same original rubric without previous ratings. A separate reviewer checked the lead extraction. A third exercise used the [masked packet generator](tools/packet.py) to assess earlier classifications from shared excerpts. The [two search screens](results/screening.csv) used the bounded results list. An unmasked review then checked the reconciled six-question interpretation. All used the same model family. Raw readings and amendments are kept separately. Agreement is based on initial codes before discussion. The [post-review record](inputs/post-review.tsv) and [sensitivity checks](results/SENSITIVITY.md) expose the remaining disputes.

The [later calibration](protocol/TRIAGE.md) tests only the decision to obtain more evidence from a title and abstract. It was locked after the original screen. Both readers saw the same 29 citation records without prior decisions. This cannot be compared directly with eligibility judgments based on richer source material. A positive screen is a request for review. It does not create an atlas entry. See the [calibration lock](protocol/triage-lock.json), [initial decisions](results/triage.csv) and [retrieval results](results/SEARCH.md#abstract-calibration).

## Local commands

From the repository root, use Python 3.10 or later. The default build and tests use only the standard library and need no credentials, external services or article downloads.

```sh
python3 -I research/pilot-v2/tools/rebuild.py
python3 -I research/pilot-v2/tools/test_pilot_v2.py
```

The build checks the local lock and frozen readings, computes the tables and compares their bytes with the saved files. Use `--write` only to refresh generated views in `results/`. Copy the blank review template outside that directory before recording decisions. Each run leaves the historical pilot and all review inputs intact.

The stronger local source check requires the [first pilot environment](../pilot/README.md#reproduce-the-pilot), including R and its dependencies, and the original ignored snapshots. It also checks the [additional file hashes](inputs/cache.sha256).

```sh
python3 -I research/pilot-v2/tools/rebuild.py --sources
python3 -I research/pilot/tools/test_pilot.py
```

- The first pilot checks the text of 147 quoted observations, 86 dictionary passages and 13 supplementary anchors. Its 11 follow-up annotations are checked for structure and preserved by hash. Some refer to material available only online.
- The additional check matches 11 result passages, four structured registry results, registry case counts and enrollment, extra landmarks and the identity of the scan. The 52 file digests include 29 search records. The count refers to files, not articles.
- Eight primary results rely on online or indexed journal tables or passages without the relevant full local text. The colitis cohort moved from abstract-only to indexed after retrieving the [journal methods and Fig 3A](https://www.dldjournalonline.com/article/S1590-8658%2826%2900988-6/fulltext). The abstract still verifies the estimate locally. The scan covers two more results and needs visual inspection. A text or checksum match does not validate a clinical judgment.
- The optional interactive tests use Node 20 or newer and jsdom 26 available on the Node module path. Run `node research/pilot-v2/tools/test_atlas.cjs`. The distributed atlas itself has no external library dependency.
- [Search replay](tools/search.py) accepts an external NCBI Entrez helper and a **new** output path. [Abstract retrieval](tools/abstracts.py) renders citations from Europe PMC for the saved IDs. Search rankings, citation text and online records may change. The [saved query responses](inputs/search.json) are the fixed comparison set.

All release files are local research material. The work does not authorize redistribution of the article snapshots or establish patient-level linkage between publications.
