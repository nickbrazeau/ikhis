# P04 adjudication

Adjudicated 2026-12-24 (UTC). The independent reading's SHA-256 is 87e1823ea5e392decdb0fc89408e0d9fe9750e56dcaf847a1087f56a439b10cd and matches readings/SHA256SUMS. What is known: in ZOE-HSCT the randomized recombinant vaccine raised gE-specific CD4 T-cell and antibody responses in sub-cohorts and reduced confirmed zoster by about two thirds, and an independent trial of an inactivated vaccine found the same for zoster. What is not shown: that a measured response accounts for protection in individual recipients. The level stays L4 by kind of evidence, because V212-001 reported a correlate-of-protection model for antibody in autologous transplant recipients. That model's finding is recorded as inconclusive, and the reading's L2 is the first row of the link table. The audit made no material correction. Its six minor corrections, two unverifiable verdicts and one new record were all checked and stand, with two refinements (P04-P1 and P04-H2). The comparison found 8 differences of fact, 27 of coverage (16 in the log table, 11 not imported) and 3 of judgement. Eight records were changed and six added: P04-H9, P04-H10, P04-H11, P04-P11, P04-C2 and P04-C3. Reading both arms adds evidence but does not narrow either single-arm claim. The validator shows no problems for P04: 25 records, all cited, all quotes exact, no untraced sentence. Two limits of this adjudication: the template prose is 2255 words against a budget of about 2000, and one recursive grep listed the file name of the P04 draft (its content was not read).

## Auditor corrections checked

The audit called none of its corrections material. All nine changed or added records were checked anyway.

| Obs | Auditor's change | Confirmed or reversed | Evidence |
|---|---|---|---|
| P04-P1 | Minor. One-decimal rates re-anchored to the label; registry wording for case confirmation; person-years and three draft statements marked unverified | Confirmed. Refined: the person-years are no longer unverified, because the six disease rows of the companion table sum to them | Label (URL_6dbdf14ab061), lines 1413, 1453 and 1456; PMC6618796 line 54; PMC8828160 Table 2, lines 188 to 193 |
| P04-P3 | Unverifiable. Exclusion split, per-arm doses and all-vaccinated IRR exist only in fetch-tool text | Confirmed. Quote replaced by a verbatim abstract sentence so that the record no longer carries text from no snapshot | PMC6618796 line 54; PMC8828160 line 105; validator baseline reported the old quote missing |
| P04-P4 | Minor. IRR 0.11 to 0.1; hospitalization and rates marked unverified; label PHN efficacy added | Confirmed | PMC6618796 line 54 (IRR 0.1; 0.00 to 0.78); label line 1496 (89.3%; 22.5 to 99.8) |
| P04-P5 | Minor. The cohort behind 172 cases is not named | Confirmed. The n field now quotes the source's own description | PMC9669262 lines 21, 100 and 121 |
| P04-P6 | Unverifiable. Strata and IRRs exist only in fetch-tool text | Confirmed. Quote replaced by the registry exclusion criterion | NCT01610414 record line 29; PMC8828160 line 211 |
| P04-P9 | Minor. Broader registry inclusion criterion added | Confirmed | NCT01229267 record lines 26 and 36; PMID29856344 abstract |
| P04-H2 | Minor. All-ages 93% relabelled as derived (39 of 42), "not printed in any snapshot" | Confirmed as arithmetic. Refined: 92.9% is printed in the sponsor's overview and 93% (80.0 to 99.0) in the meta-analysis | PMC8828160 line 154; PMC8827627 line 147; PMC11588208 line 125 |
| P04-H6 | Minor. Time-varying covariate and interaction P = .049 added; V212-011 results moved out | Confirmed | PMC7336559 lines 179 to 181 and footnotes b and d, line 187 |
| P04-H8 | New record for V212-011 | Confirmed | PMC7336559 lines 184 to 186; Table 4 |

Flags for the adjudicator, in the audit's order.

| Flag | Decision |
|---|---|
| 1. L4 rests on one exploratory model | L4 kept by kind of evidence. The finding is "inconclusive" in link 2, and the interaction is in the Bottom line |
| 2. Registry and label intervals differ in the second decimal | Kept as not disputed. A companion abstract prints 68.2% (55.6% to 77.5%), which agrees with the registry [P04-P1]. Listed for the human adjudicator |
| 3. Arm of P04-H6 and P04-H8 | Stay HOST as drafted. Named as a choice the method does not settle |
| 4. Abstract-only bottom-line observations | P04-P1 and P04-P9. Their bottom-line numbers are also in the registry records and, for P04-P1, the label. P04-H7, cited in the Bottom line at adjudication, is abstract only and the sentence says so |
| 5. Humoral response rates of 57.7% and 71.4% | Imported as P04-H9. The HOST bottom line now gives the all-ages rate of 67.1%, and the HOST-alone sentence says "about two thirds" |
| 6. The cellular L3 rests on thin evidence | Links 5 and 7 are rated low certainty; link 5 is inconclusive. The Bottom line now states the Hata 2002 association with its limit (abstract only) |
| 7. The range "91.9 to 95.6" mixes cohorts | Removed. Row P04-P3 now says the cohort is not named |
| 8. JAMA PDF checks | Still open. Listed in Open questions and for the human adjudicator |
| 9. Two quotes missing | Fixed by replacing both quotes with text from snapshots. All quotes are now exact |

## Level

| | Level | Reason given |
|---|---|---|
| Drafter | L4 | A formal correlate-of-protection model exists in V212-001, for antibody |
| Independent reader | L2 | "L2 for the named trial"; L3-type evidence only through two other trial families; a reader rating the function across all vaccines "could reasonably say L3" |
| Adjudicated | L4, no +D | Section 4 ranks by the kind of evidence that exists for the function in the setting, whatever the test showed. The setting is adults after autologous transplantation, and V212-001 is in it |

The base level differs between the two readers. The difference is one of judgement about the method, not about the facts. Both read the same table of Boeckh 2020.

Choices that section 4 did not settle.

1. **What "setting" bounds.** The entry's setting line names a population. With that reading V212-001 and Hata 2002 count and the level is L4. If the setting is the index trial or vaccine, the level is L2.
2. **Whether an exploratory model counts as formal.** The authors title it a correlate-of-protection analysis and say the numbers "precluded a robust analysis". It was counted.
3. **Whether a test that did not support the link earns the level.** It was counted, as the task and "a level describes what kind of evidence exists" require. The level then says nothing about what was found.
4. **One level for several markers.** L4 exists for antibody only. T-cell readouts have L3 evidence: descriptive counts in V212-001 and a risk relation in Hata 2002 that was read only as an abstract. The index vaccine has L2. The maximum was taken.
5. **Whether a vaccine is an intervention that manipulates the function specifically.** It was treated as the HOST perturbation, so its effect on zoster is L2. Otherwise every randomized vaccine trial with an immune readout would be L4 and L2 would be empty.
6. **What "comparable results" means for +D.** Only results on the same link within autologous transplantation were compared, and none disagree. Two other readings would give L4+D. First, if other populations count: the same inactivated vaccine in haematological malignancy (V212-011, where the cellular marker was related to zoster but efficacy was not shown), or the recombinant vaccine after allogeneic transplantation (Hall 2026). Second, if links of one kind with different findings count: links 1 and 4 are both L2 in ZOE-HSCT, one "supports" and one "against". They were not treated as comparable, because link 1 is the whole-trial contrast and link 4 a post hoc contrast between diseases.
7. **Whether descriptive means by later case status are L3.** V212-001 reports spot counts in later cases and non-cases with no model. This was counted as L3 evidence that is inconclusive. An abstract-only risk statement (Hata 2002) was also counted.
8. **"Measurement taken before the event" and a time-varying covariate.** The V212-001 titres precede zoster. But only 4 vaccinated later cases had a titre after the last dose, so for most later cases the covariate held a value from before the last dose, and possibly from before the transplant.
9. **Whether a post hoc subgroup contrast is a link.** The B-cell lymphoma contrast of response and efficacy was entered as an L2 link (link 4).
10. **Section 10 boundaries.** No rule separates "against" from "inconclusive" for a null estimate from an underpowered model, and "certainty" has no defined value for a "not reported" row.
11. **Where L3 ends and L4m begins.** Hata 2002 relates a stimulation index to zoster risk and reports a protective threshold (abstract only). Both readers and the adjudicator classed it L3, because the abstract shows no model of the vaccine effect with and without the marker. If any regression of risk on a marker measured after vaccination is a correlate-of-protection analysis, link 7 would be L4m with the finding "supports". The level would not change.

## Signalling questions

Asked of each observation cited in the Bottom line. For HOST results, question 2 is about measurement and question 3 about who was analysed.

| Obs | Q1 | Q2 | Q3 | Q4 | Reason |
|---|---|---|---|---|---|
| P04-H2 | yes | yes | no | partly | Randomized, same assay and visits in both groups. Only 114 of 1846 were in the cohort and 42 vaccine recipients had a result (from the intervals). Descriptive end points; the all-ages rate is printed only in secondary sources |
| P04-H1 | yes | yes | no | partly | Randomized, same assay and visits. 158 of 1846, from designated centres. A registered secondary outcome; the month 2 value is the peak of five time points |
| P04-H9 | yes | yes | no | partly | Randomized, same assay. 82 vaccine recipients, 26 and 56 by age (from the intervals). The response definition is prespecified; the all-ages rate is from secondary sources |
| P04-H4 | partly | yes | partly | no | The vaccine was randomized but the contrast between diseases was not. Efficacy cohort, about 226 of 237 with a result. Post hoc |
| P04-H3 | yes | yes | no | yes | A count of analysis populations. It documents the selection: immunogenicity cohorts are per-protocol sets from designated centres |
| P04-P1 | yes | partly | partly | yes | Randomized, observer-blind, masked confirmation. Injection-site reactions in 86% vs 10% could reveal the group. The modified cohort leaves out 52 and 73 and follow-up stops at relapse treatment. Prespecified primary end point |
| P04-P9 | yes | yes | partly | yes | Randomized, double-blind. Confirmation by PCR or by adjudication by a masked clinical committee (abstract). Injection-site events 29% vs 7%. 51 excluded from the efficacy population; 44% and 39% discontinued. Prespecified primary end point |
| P04-P7 | partly | partly | partly | no | Vaccine randomized within each disease, but the comparison across diseases is not. Ascertainment and cohort as for P04-P1. Post hoc, six subgroups |
| P04-H6 | no | yes | no | no | The marker was not assigned and the model has no adjustment for immunosuppression after randomization. Same assay in both arms. Per-protocol set; 102 of 374 vaccine recipients had a titre about 28 days after the last dose. Exploratory |
| P04-H7 | partly | cannot tell | cannot tell | cannot tell | Abstract only. The vaccine was randomized against no vaccine, but the relation of the index to risk is not randomized, and recovery after transplantation could raise the index and lower risk. Open trial; the same four time points are named for both groups. The number with an assay result, the model and whether the thresholds were prespecified are not in the abstract |

## Wording fixes

Ten over-claims and four under-claims were fixed.

| Before | After | Rule |
|---|---|---|
| "Confirmed zoster occurred at 30.0 vs 94.3 per 1000 person-years with vaccine vs placebo" | "The recombinant vaccine reduced confirmed zoster: 30.0 vs 94.3 per 1000 person-years" | Under-claim. A causal verb fits a randomized comparison of the thing named |
| Bottom line led with "One formal correlate analysis exists, in the independent V212-001 trial and for antibody only" | "In ZOE-HSCT the assigned vaccine changed both the gE-specific responses and zoster at group level" | Under-claim. Lead with what is known, then the limit |
| "is followed by large, lasting gE-specific CD4 T-cell responses, and by antibody responses except in B-cell lymphoma" | "induced a gE-specific CD4 T-cell response in about nine of ten tested recipients and a 4-fold antibody rise in about two thirds, but in few with B-cell lymphoma" | Over-claim on antibody: 57.7% and 71.4% met the definition [P04-H9]. Under-claim on the verb: the comparison is randomized |
| "Antibody did not track protection." | "Link 4 does not exclude a partial role for antibody ... the intervals overlap" | Group-level contrast with overlapping intervals |
| "No study shows that a measured T-cell response accounts for the fall in zoster." (the only Bottom line statement on T cells) | "A higher CD4 proliferation index was associated with lower zoster risk in an earlier open trial (abstract only) [P04-H7], but no study shows that a T-cell response accounts for the fall in zoster" | Under-claim. An L3 association exists (link 7), so it is stated first with its limit; "associated with" is allowed where an L3 analysis exists |
| "antibody did not account for protection" | "found no association with later zoster ... but is inconclusive" | A tested link is not thereby refuted; imprecise kept apart from absent |
| "antibody titre was unrelated to later zoster ... and adjusting for it left the vaccine effect unchanged" | Link 2, inconclusive, with the interaction and the counts of titres | Same |
| "found no lower zoster frequency after two doses" (Hall 2026) | "19 of 263 (7.2%) ... and 7 of 70 (10.0%) with none: RR 0.90 (95% CI 0.75 to 1.07), an interval that includes no difference" | An interval that includes no difference is neither a reduction nor proof of none |
| "although the vaccine did not reduce zoster (HR 0.833, 0.59 to 1.18)" | "efficacy 16.8% (95% CI -17.8 to 41.3), an interval that includes no effect" | Same |
| "In solid tumour patients it was unrelated (HR 1.011, 0.63 to 1.61)" | "the estimate was null and imprecise" | Same |
| "Antiviral prophylaxis lowers the event rate directly." | "Antiviral prophylaxis is a co-intervention that was not assigned." | Causal verb only for a randomized comparison read here |
| "Unvaccinated recipients developed zoster at 91.9 to 95.6 per 1000 person-years ... two vaccines each removed about two thirds of cases" | "The recombinant vaccine reduced confirmed zoster by about two thirds in a randomized trial, and an inactivated vaccine did the same in an independent trial" | Populations kept apart: the range pooled an unnamed cohort with another trial's efficacy population |
| "the vaccine also induced trained immunity in monocytes" | "trained immunity in monocytes was reported after this vaccine in immunocompetent adults" | A result from another population is not stated as a finding in this setting |

Two further changes are not wording fixes. The statement that the ZOE-HSCT authors attribute rising placebo responses to subclinical reactivation was removed, because it rested on fetch-tool text; Wilson 1992 [P04-H11] now carries the point. The before-sentence of the two-arm comparison was replaced, as described in the last section.

## Imports and corrections

| Obs | What | Evidence |
|---|---|---|
| P04-P1 | corrected (access, locator, n, comparator, limits; adjudication). Person-years 1633.1 and 1431.9 are sums of printed rows. Placebo had neither antigen nor adjuvant. Limits add injection-site reactions 86% vs 10%, the 52 and 73 left out, and the interval in a companion abstract | PMC8828160 lines 64 and 188 to 193; PMC6618796 line 54; PMID31394276 abstract; PMC11588208 line 125 |
| P04-P3 | unverifiable verdict kept; quote replaced by a verbatim abstract sentence; result adds 52 and 73 by subtraction and says the cohort behind 172 cases is not named | PMC6618796 line 54; PMC8828160 line 105; PMC9669262 lines 100 and 121 |
| P04-P5 | corrected (n; adjudication). The source's own description of who was analysed | PMC9669262 line 100 |
| P04-P6 | unverifiable verdict kept; quote replaced by the registry exclusion criterion | NCT01610414 record line 29; PMC8828160 line 211 |
| P04-H2 | corrected (result, uncertainty, access, locator, limits; adjudication). All-ages rate 92.9% is printed; placebo 0.0% at 1 month and flat medians; the authors' graft-memory hypothesis; their statement on frequencies against immunocompetent adults | PMC8827627 line 147; PMC11588208 line 125; PMC8828160 lines 154, 164, 200 and 207 |
| P04-H4 | corrected (n; adjudication). The exact interval implies 32 responders of 226 | PMC8828160 line 159; Clopper-Pearson recomputed |
| P04-H6 | corrected (n, result, uncertainty, limits; adjudication). Baseline counts and titres by later zoster; fold changes; how few later cases had a titre after the last dose; the abstract's "not statistically correlated" | PMC7336559 lines 26, 69, 145 to 147, 161 to 163, 179 to 181, 187 and 203 |
| P04-H8 | corrected (result, uncertainty, access, locator, limits; adjudication). Fold-rise ratios; antibody model in solid tumour patients; efficacy from the primary report | PMC7336559 lines 21, 127, 180, 181 and 184 to 186; PMID31399378 abstract |
| P04-H9 | new, confirmed. Humoral response rate by age and overall | PMC8828160 line 149; PMC8827627 line 126; PMC11588208 line 125 |
| P04-H10 | new, confirmed. Phase 1/2 trial in 121 recipients; abstract without numbers, response rates from a secondary restatement | PMC4327150 line 13; PMC11588208 line 124 |
| P04-H11 | new, confirmed. Proliferation to VZV after day 100 by earlier reactivation | PMID1309369 abstract |
| P04-P11 | new, confirmed. Allogeneic cohort, two doses vs none | PMID41167523 abstract |
| P04-C2 | new, confirmed. Response rates in immunocompetent adults with the same definitions | PMC5946839 lines 21, 124 and 140 |
| P04-C3 | new, confirmed. Naive and memory origin of gE-specific clonotypes in immunocompetent adults | PMC10688978 line 45 |

Six records carry "corrected (...; adjudication)". P04-P3 and P04-P6 keep "unverifiable", because their main numbers are still in no snapshot. Records P04-P2, P04-P4, P04-P7 to P04-P10, P04-C1, P04-H1, P04-H3, P04-H5 and P04-H7 were not changed. Six snapshots were added to the shared cache with tools/fetch_source.py: PMID30247601, PMID41348857, PMID37788096, PMID12739062, PMID39041035 and PMID31394276, with the PMC full text where PMC released it.

HOST design types (step 9).

| Obs | Design type |
|---|---|
| P04-H1, P04-H2, P04-H4, P04-H5, P04-H7, P04-H9, P04-H10 | vaccine response in vivo (P04-H2, P04-H5 and P04-H7 read out by an ex vivo assay) |
| P04-H3 | other: analysis populations, no measurement |
| P04-H6, P04-H8 | other: a vaccine response related to later natural zoster in the same people |
| P04-H11 | natural history laboratory measurement |

## Does reading both arms change anything

Judgement: added evidence only.

A careful reader of the HOST evidence alone would claim that the vaccine induced gE-specific CD4 T-cell responses in about nine of ten tested recipients and a 4-fold antibody rise in about two thirds, but in few with B-cell lymphoma [P04-H2] [P04-H9] [P04-H4]. A careful reader of the PATHOGEN evidence alone would claim that the vaccine reduced confirmed zoster by about two thirds [P04-P1]. Neither claim is shown to be wrong or too broad by the other arm.

Reading both arms adds three things that neither arm holds alone.

1. A vaccine antibody response was not needed for a substantial effect: efficacy was 60.46% (95% CI 31.02 to 78.16) in B-cell lymphoma, where 14.2% made one [P04-P7] [P04-H4].
2. Across trials, CD4 response rates of 92.9% and 93.3% went with efficacy of 68.17% and 97.2% [P04-H2] [P04-C2] [P04-P1] [P04-C1]. This is compatible with a response rate that does not set the size of protection. It is a cross-trial contrast (L1).
3. The person-level relation is unreported for this vaccine [P04-H3] and inconclusive for antibody in V212-001 [P04-H6].

Each of these sharpens a caveat that the single arms already carry: a response rate is not protection, and no correlate is established. None forces either arm's claim to shrink. The drafter called the change a narrower claim, but its before-sentence ("The vaccine restores T-cell recall to VZV, and that is why zoster falls") was a claim that neither arm supports alone. The independent reader called the main change added evidence and a second change a narrower claim, on the word "robust" in the authors' own conclusion. That second change rests on the cross-trial contrast in point 2 and is kept as link 8. The difference is listed for the human adjudicator.
