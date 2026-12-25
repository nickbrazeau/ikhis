# Targeted search for experimental evidence

The [six fixed searches](../protocol/search.tsv) returned 35 listings. The ten-per-query limit produced 29 distinct records. Six unscreened records were in P01. The search used relevance order with a publication date ceiling of 24 December 2026. It cannot establish absence or completeness.

[Search snapshot](../inputs/search.json) · [First screen](../inputs/screen-lead.tsv) · [Independent screen](../inputs/screen-independent.tsv) · [Access note](../inputs/screen-independent-note.md) · [All dispositions](screening.csv)

Two machine screens agreed exactly on 19/29 labels. The four experimental candidates from the lead screen also met the second reader’s definition. The second reader also included two skin studies, two immune-recovery reports and a controlled assay within a vaccine trial. Three other disagreements concerned which neighboring reports to retain as background, and two concerned insufficient information.

Classifying only core versus other yields 24/29 agreement. The readers marked 4 and 9 reports core. Only 4/9 reports called core by either were called core by both. This overlap is especially sensitive to the treatment of nested measurements. Neither statistic assesses the full eligibility rule.

After reconciliation four reports entered the experimental set. Two known trials qualified through the individual-link rule. Both readers initially labeled the V212-001 report related because the exposure was a vaccine. The independent eligibility route for a person-level analysis keeps it. Four boundary cases remain visible. Two records could not be resolved. Five provide background and twelve were excluded. These are **reports**, with possible overlap.

| Question | Returned | Read | Core | Known linked | Boundary | Unresolved |
| --- | --- | --- | --- | --- | --- | --- |
| P01 | 16 | 10 | 2 | 0 | 0 | 0 |
| P02 | 7 | 7 | 2 | 0 | 0 | 0 |
| P03 | 3 | 3 | 0 | 0 | 2 | 1 |
| P04 | 7 | 7 | 0 | 2 | 2 | 0 |
| P05 | 1 | 1 | 0 | 0 | 0 | 1 |
| P06 | 1 | 1 | 0 | 0 | 0 | 0 |

## What changed

P01 and P02 now each have experimental comparisons in a clinical condition represented on the natural-event side. The P02 treatment-response analysis has a different clinical endpoint. No new report here connects a controlled response to later natural infection in the same people. Counting physical stress and antigen-specific recovery more broadly adds no such comparison. P04c already appears in the fixed set and is counted only once.

## Abstract calibration

After the first screen a [separate calibration](../protocol/TRIAGE.md) tested two fresh machine readers using the same 29 titles and abstracts, with no access to the original decisions. Two records had no indexed abstract. The [lock](../protocol/triage-lock.json) fixes this later exercise. It uses known examples and asks which reports to retrieve. It cannot establish improvement in final eligibility or performance in new material.

| Decision | Exact agreement |
| --- | --- |
| Scope | 29/29 |
| Functional contrast | 28/29 |
| Individual clinical analysis | 29/29 |
| Priority, retrieve to decide or set aside | 28/29 |
| Retrieve vs set aside | 28/29 |

These counts include joint exclusions and missing abstracts. Both readers judged 17 records in scope. They selected 15 and 14 for retrieval, respectively, with 14 in common. Retrieval on either reader’s request would send 15/29 to full text and retain 6/6 known eligible reports. Requiring both would lose 1 of those reports. This check cannot estimate sensitivity because the remaining articles were not exhaustively assessed.

**The one disagreement** · [The colitis abstract](https://pubmed.ncbi.nlm.nih.gov/30131801/) mentions ex vivo analysis without reporting the relevant functional comparison. One reader marked it unclear, the other found no described contrast. [Figure 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC6090141/) supplies the patient comparison and a null result. Retrieve unresolved functional studies.

**A shared limitation** · Both readers prioritized [V212-001](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336559/) and flagged a possible joint analysis. Both also treated the vaccine placebo comparison as a control for a functional readout. Keep the eligibility route through the clinical model, without inferring a separately controlled laboratory experiment. Similarly, the second [colitis report](https://pubmed.ncbi.nlm.nih.gov/38352118/) was prioritized by both because the abstract leaves the origin of samples unclear. The deeper review identified healthy donors for that experiment.

[Both readings and computed actions](triage.csv) · [Reader A note](../inputs/triage-a-note.md) · [Reader B note](../inputs/triage-b-note.md)

## Extracts

The two clinical correlates reuse their original result IDs. Selected background reports are shown to make near misses explicit. The paired ID points to the relevant comparison or reused evidence, without assuming shared participants.

### [33259599](https://ashpublications.org/bloodadvances/article/4/23/5888/474276/Metabolic-abnormalities-in-G6PC3-deficient-human) · core · P01-P1

**Directed migration after count recovery** · One child vs healthy reference samples. More than 50% lower in patient samples. Repeated experiments cannot supply a population interval.

Prior infections in a single case do not connect the result to subsequent clinical events. The trial is separate. Source location · Results and Fig 2A–B, indexed journal text

### [1370419](https://pubmed.ncbi.nlm.nih.gov/1370419/) · core · P01-P1

**Directed migration across five conditions** · Treated congenital cases, n unstated. Lower responses reported. No contrast estimate, interval or fully specified reference in the abstract.

Possible overlap with P01-H6. The clinical trial is separate. Excluding this weaker abstract leaves a P01 experiment. Source location · Abstract, initial findings

### [30131801](https://pmc.ncbi.nlm.nih.gov/articles/PMC6090141/) · core · P02-P1

**Ex vivo drug vs isotype control, four cytokine measures** · Seven people with ulcerative colitis. No detectable induction reported. Graphical errors, no verified interval for the contrast.

The separate healthy-donor comparison is ineligible. Clinical infection is from a different study. Source location · Results, Fig 4B

### [32293299](https://pmc.ncbi.nlm.nih.gov/articles/PMC7158080/) · core · P02-P1

**Change in cell adhesion by later drug response** · 21 people with ulcerative colitis, 12 responders and 9 nonresponders. Larger reduction among responders, AUROC 0.80. 95% CI 0.60–0.99 for discrimination of treatment response.

Treatment benefit is the linked endpoint. The separate clinical cohort supplies no individual infection analysis for this assay. Source location · Results, Fig 2d–e

### [41611123](https://eprints.whiterose.ac.uk/id/eprint/237357/7/1-s2.0-S1081120626000281-main.pdf) · boundary · P03-P7

**Lesional water loss at rest and after physical stress** · 23 children with dermatitis and 18 healthy volunteers enrolled, exact paired n unverified. Means 55.1 and 67.1 g/m²/h. Dispersion 5.5 and 6.0, abstract labels basal value SD but results and figure indicate SE. No paired interval.

Nested physical comparison from the P03-H7 family. No individual infection prediction. The paediatric clinical pool is separate. Source location · Results and Fig 1, baseline water loss

### [39855345](https://doi.org/10.1016/j.jaad.2024.11.079) · boundary · P03-P3

**Water loss on stressed lesional vs healthy skin** · 26 patients and 26 matched healthy volunteers enrolled. The independent screen reports higher water loss. Quantitative journal contrast unverified by lead. No shared estimate inferred from the registry change score.

Already represented by P03-H10. A group difference after stress cannot identify the within-person response to stress. The clinical pool is separate. Source location · Fig 1 per secondary reader, study independently matched to NCT04447417

### [17850592](https://pubmed.ncbi.nlm.nih.gov/17850592/) · boundary · P04-P1

**Specific response before therapy across antigens** · Six myeloma patients. Three of six with a VZV-specific TNF response. No interval in abstract.

No same-person zoster comparison reported. A reference stimulus contrast was not established. Source location · Abstract, baseline cellular response

### [12180110](https://pubmed.ncbi.nlm.nih.gov/12180110/) · boundary · P04-P1

**Specific response before therapy and one year after transplant** · Five breast cancer patients. Four of five then five of five with a VZV-specific TNF response. No interval in abstract.

Recovery over time in another disease. No same-person zoster comparison reported. Source location · Abstract, baseline and one-year outcomes

### [32665955](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336559/) · linked · P04-H6

**Time-varying titre** · Reuse P04-H6. See P04-H6. See P04-H6.

Same clinical correlate as P04b, with selected participants. No new result credited. Source location · Table 5, auto-HSCT

### [12097537](https://www.nejm.org/doi/full/10.1056/NEJMoa013441) · linked · P04-H7

**Control-normalized proliferation in the vaccine trial** · Reuse P04-H7. See P04-H7. See P04-H7.

Same clinical correlate as P04c. The ratio compares the experimental response with a matched assay control and precedes zoster. No new result credited. Source location · Immunity assessment and time-dependent analysis

### [2423668](https://pubmed.ncbi.nlm.nih.gov/2423668/) · unresolved · P05-P2

**In vitro antibody production, control unclear** · Eight children in series, assay n unclear. Reduced production described. No interval in abstract.

Respiratory history in a selected clinical series. Prospective comparison and controlled assay unverified. Source location · Abstract, additional findings

### [13680325](https://pubmed.ncbi.nlm.nih.gov/13680325/) · related · P04-P1

**Proliferation over time and zoster follow-up** · Nine vaccine recipients. One event among nine. P = .12 for the immune change, no contrast interval.

One uncontrolled series. No individual association between the outcomes reported. Source location · Abstract, immunogenicity and follow-up

### [26555352](https://pubmed.ncbi.nlm.nih.gov/26555352/) · related · P06-P1

**Baseline serum IL-6 to IL-2 ratio and later seroconversion** · 155 solid organ recipients. Adjusted odds ratio 1.06 per 10 units. 95% CI 1.02–1.10.

Vaccine seroconversion is distinct from natural infection. A serum ratio differs from the cellular readout. Source location · Abstract, adjusted model
