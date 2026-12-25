# IKHIS · Six-question pilot

**Hold expansion.** Readers could usually agree on what a specified study comparison showed. They had much more trouble deciding which search results counted as experiments. No starting pair showed that a measured response explained an infection outcome. The strongest individual association came from a different vaccine study, and its risk set needs clinical review.

[Open the searchable atlas](results/atlas.html) · [Read the six questions](results/QUESTIONS.md) · [Inspect the results and sources](results/EVIDENCE.md) · [See the sensitivity analyses](results/SENSITIVITY.md) · [Review the methods](protocol/METHOD.md)

**25 December 2026 UTC · Revision 2.0** · Retrospective pilot on familiar examples. All six questions received fresh independent machine readings. No human clinical review has been recorded. These results are for research use.

## What changed

The earlier pilot let a broad judgment of support cover several different questions. This version records the exposure separately from the assay and assigns each comparison a design, time order, risk set and analysis. A treatment effect, a marker association and a demonstrated explanation are separate conclusions. A challenge symptom stays with the experimental response. A test order, detection, clinical syndrome and hospital admission keep their own meanings.

| Function | What the two perspectives show | What remains open |
|---|---|---|
| [Neutrophil supply](results/QUESTIONS.md#p01) | Filgrastim increased circulating counts. The trial also recorded fewer monthly infection-related events, including fever. | The assigned treatment changed several functions. A separate migration study used different controls. |
| [Intestinal inflammation](results/QUESTIONS.md#p02) | Histologic remission differed between randomized groups. The separate clinical infection estimate was imprecise. | No recovered comparison relates an individual biopsy response to subsequent clinical infection. |
| [Skin barrier](results/QUESTIONS.md#p03) | A day-42 water-loss result and the adjudicated infection result came from different studies. | The small trial’s adverse-event listing does not establish which patients improved before an event. |
| [Immune recall](results/QUESTIONS.md#p04) | One vaccine trial reports group results. A second has an inconclusive titre model. A third relates a higher proliferation score to less subsequent zoster. | The third study’s risk-set membership is uncertain. These different products and measures cannot establish mediation or replication. |
| [Antibody function](results/QUESTIONS.md#p05) | The Dutch crossover trial reports higher trough IgG and fewer infections in the higher replacement period. | Its episode totals do not reproduce the published means. The paired treatment result cannot identify an individual trough effect. |
| [Early inflammation](results/QUESTIONS.md#p06) | Volunteers’ baseline response differed by symptom status among those infected and measured. The clinical registry addresses detection in transplant recipients. | Symptoms after assigned exposure cannot establish acquisition risk. The clinical study lacks the volunteer assay. |

## What the independent readings establish

Two independent machine readers applied the [same rules](protocol/READING.md) to [18 fixed comparisons](protocol/questions.tsv), three per function. Each row marked **a** is the starting pair. The six starting pairs yielded three group comparisons, two comparisons across separate samples and one association entirely within HOST. Across all 18, five reports or analyses relate measurements and outcomes in the same people. Those five include clinical baseline variables and selected samples.

| Exercise | Exact matches before reconciliation | Interpretation |
|---|---:|---|
| [Fixed comparisons](results/READINGS.md) | 17/18 | The same 17 matched on all four fields. The sole disagreement concerned whether a bacterial severity score was external evidence or context for influenza. Both readings leave that link unsupported. |
| [Earlier proposals](results/CONTINUITY.md) | 36/42 | Readers classified shared extracts. The 39 original proposals and three supplemental questions resolve to 87 component judgments. They do not represent 87 independent studies. |
| [PubMed screening](results/SEARCH.md) | 19/29 | The two readers selected four and nine core experimental reports. Only four of the nine selected by either reader were common to both. Eligibility for a linked analysis also needs its own check. |

**Follow-up calibration** · Two fresh readers used the [three-field title and abstract screen](protocol/TRIAGE.md). They agreed on 28/29 retrieval decisions. Checking a full text when either reader requested it would retain all six previously identified eligible reports while retrieving 15/29. Requiring both would lose a relevant null result. This [calibration](results/SEARCH.md#abstract-calibration) used familiar records and a different task. It cannot establish an improvement from 19/29 to 28/29.

The reviewers were separate instances of the same model and shared source material. Agreement measures repeatability on these examples. It cannot establish clinical accuracy. The source auditor found **one material correction and five minor issues in 18** initial lead readings. A further unmasked review identified additional qualifications, including the Dutch arithmetic and skin numerator field. The [review record](results/SENSITIVITY.md#reconciliation-review) keeps them separate. The original 48/118 edit-or-dispute measure used a different unit.

## The result that depends on the rule

In [Hata et al.](https://www.nejm.org/doi/full/10.1056/NEJMoa013441), a pre-event proliferation index was associated with subsequent zoster in a time-dependent model. The authors report a relative risk of **0.81 per index unit** (95% CI 0.69–0.95). This uses a controlled laboratory response within a vaccine trial. It is distinct from the recombinant vaccine trial in the starting question.

Three of the five same-person analyses meet the pilot’s initial timing and risk-set rule. Two use observational markers. Hata is the only one using a directly controlled functional response. The paper’s description of participants who never developed zoster leaves open whether people who developed it later could serve as earlier controls. **Requiring verified membership removes that one experimental comparison.** Requiring separate dates also removes the blood-culture proxy. The remaining baseline clinical score has an interval spanning the null. No comparison estimated an identified mediated effect.

## Decision before expansion

| Frozen check | Result | Qualification |
|---|---|---|
| Integrity | Passed for the final records | 147 original observations, 13 supplemental observations and 11 updates accounted for. Five controls and six paired definition tests passed. Unresolved source discrepancies remain labeled. |
| Access | Passed under the abstract-only rule | 3/24 distinct results rely solely on abstracts. Counting eight unarchived journal readings as limited gives 11/24, above the one-third threshold. Two locally stored scan readings require visual review. |
| Experimental coverage | Passed for a comparable condition | The separate migration result and the clinical trial overlap in congenital neutropenia. No dedicated experiment supplies a verified same-person prospective result across arms. |
| Repeatability | Passed in the initial audit | 17/18 design matches, no missing readings and one material correction. Three additional material disputes would put the total above 20%. Screening agreement was weaker. |
| Clinical interpretation | **Unevaluated** | Human review time, adjudication and conflict disclosures are unknown. The operating thresholds are local choices. |

**Next step within this pilot** · Use the [clinical review guide](REVIEW.md) and a copy of the [blank review sheet](results/clinical-review-template.csv) to resolve the open clinical judgments. For future retrieval, keep each reader’s request and check the study exposure, assay control and individual clinical analysis separately at full text. A future test would need fresh examples and a new lock. No additional functions or scale-up were started.

## Trace the work

- [Design and reproduction notes](METHODS.md) · [Local protocol lock](protocol/lock.json) · [Frozen initial readings](inputs/readings.sha256)
- [All 160 observations](results/inventory.csv) · [All 18 resolved comparisons](results/comparisons.csv) · [24 result records](results/evidence.csv) · [Quantitative checks](results/arithmetic.csv)
- [Design map](results/comparison-map.html) · [16 prior flags and dispositions](inputs/flags.tsv) · [Additional experimental evidence](inputs/supplement.tsv) · [Prior pilot](../pilot/README.md)

The [IDSA Immunomodulators Infection Risk Dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) remains the clinical authority for covered agent–infection pairs. No clinical risk categories or treatment recommendations were created here.
