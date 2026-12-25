# P02 adjudication

Adjudicated 2026-12-24 (UTC). The entry now rests on 22 observation records: 8 were corrected and 5 were added at adjudication. The auditor's one material correction (P02-H4, the IgA sentence) was confirmed at the source and nothing was reversed. The SHA-256 of the independent reading is 7038234f0c8b3732317adb91e7cfbccad850065af38480e0d1f33f8bca73ad07 and matches `readings/SHA256SUMS`. The drafter and the independent reader both gave L2+D. The adjudicated level is L3+D, because two cohorts relate a disease-activity score taken before the event to later events in the same people with the full risk set [P02-P10, P02-P12], and section 4 gives a level for the kind of evidence that exists, whatever the test showed. Neither test supports a link, and under a narrower reading of L3 the level stays L2+D. The two readings differed on 21 points: 8 of fact, 9 of coverage and 4 of judgement. Reading both arms adds evidence and does not change the claim. The validator shows no problem for P02: 22 of 22 quotes exact, 22 of 22 records cited, no untraced sentence. The template sections hold about 2,115 words of prose. The post-audit entry and records are preserved in `.cache/stages/post-audit/`.

## Auditor corrections checked

The audit report calls one correction material. It is listed first. The other rows record that the minor corrections and the added record were also re-read.

| Obs | Auditor's change | Confirmed or reversed | Evidence |
|---|---|---|---|
| P02-H4 (material) | limits and result: "serum IgA was similar between groups" replaced by a statement that the IgA sentence can be read two ways. uncertainty: the registry's non-inferiority framing added | Confirmed | PMID24763133 abstract.txt line 15: "Anti-CT IgA results were similar" follows the sentence that IgG was higher with placebo, and gives no numbers. NCT01981616 record.txt lines 52 to 60: the oral-vaccine outcome is posted as a proportion with a 15% margin, and no IgA result is posted. The entry prose uses the responder proportion only |
| P02-P9 (record added at audit) | New record: C. difficile in 5 vs 2 treatment episodes; serious infection hazard ratio 0.80 (0.47 to 1.36) to 1.1 years | Confirmed | PMC11608631 fulltext.txt lines 142 and 144 |
| P02-H1, H2, H3, H6, H7, P5, P6, P7, P8, C1 (minor) | As listed in the audit report | Confirmed, none reversed | Each record re-read at the lines the audit report gives |
| P02-H5, P1, P2, P3, P4 (no change at audit) | None | Confirmed | Same |

Flags for the adjudicator, in the auditor's order.

| Flag | Disposition |
|---|---|
| 1. P02-H4, IgA | Confirmed as ambiguous. The entry relies on neither reading. Listed for the human adjudicator (item 9) |
| 2. P02-P9 outside the bottom line | Now part of the +D reasoning and of link row 4. Not in the Bottom line: seven episodes, no statistic, and the unit is the episode |
| 3. +D rests on two crude results | +D kept on a restated basis: one unadjusted interval excludes no difference [P02-P5], three listings count more C. difficile on vedolizumab [P02-P8, P02-P9, P02-P3], and no adjusted interval excludes no difference [P02-P1, P02-P5]. Named below as a choice the method does not settle |
| 4. "Severe CDI" listed as reduced | The signature now says "lower, with an interval excluding no difference" and adds that the estimate rests on 11 events with a crude log-rank P of 0.18 [P02-P5] |
| 5. P02-P6, crude against adjusted | The signature now says which of the crude and adjusted intervals excludes 1 for all serious infections and for extra-intestinal ones |
| 6. VARSITY outcomes not in the entry | Clinical remission and corticosteroid-free remission added to P02-H3, the HOST prose and the HOST table |
| 7. P02-P4 against P02-P3 | Both now sit in one Bottom line sentence and in link rows 2 and 3. Row 3 says that the two posted infection terms affected similar numbers of people. Units differ (events and people) |
| 8. L2 for VARSITY | Kept as a kind of evidence, with finding "inconclusive" and low certainty. Listed for the human adjudicator (item 4) |
| 9. Arm of H6 and H7 | Kept as HOST by result type. The prose now says "non-randomized" and uses no causal verb. Neither record is used for the level. Listed for the human adjudicator (item 8) |
| 10. Chen 2024 | Confirmed at PMC11515399 fulltext.txt line 227. Kept as text, no record |
| 11. Direction of the hazard ratios in P02-P1 and P02-P2 | Still inferred from the title and the crude ratio. Stated in both records and in Open questions |
| 12. Kirchgesner 2022 | Imported as P02-P11 |
| 13. Overlapping units | Stated in the limits of P02-P6, P02-P7 and P02-P9. P02-P9 now gives the people behind the episodes for the whole matched cohort. Listed for the human adjudicator (item 10) |

## Level

| Who | Level |
|---|---|
| Drafter (front matter before adjudication) | L2+D |
| Independent reader | L2+D |
| Adjudicated | L3+D |

The two readers agree with each other. The adjudicated base level differs from both.

Reason. Section 4 defines L3 as "In the same people, a measurement taken before the event is related to later events, with a risk set that includes those who stayed well". Two families in this setting did that. In the Li 2025 cohort, Mayo activity before vedolizumab was set against later positive C. difficile tests: 0 of 14 people in remission and 23 of 188 with active UC became positive, and the odds ratios by grade, pooled with Crohn's disease, were 3.029 (0.610 to 15.043), 3.807 (0.950 to 15.261) and 3.025 (0.314 to 29.108) [P02-P10]. In the GEMINI programme, the baseline Mayo score was set against later serious infection of any kind: hazard ratio 0.96 (0.82 to 1.12) [P02-P12]. Neither supports a link. Neither measurement is tissue healing on treatment, and neither event is clinical C. difficile infection. L2 exists in VARSITY [P02-H2, P02-H3, P02-P3, P02-P4]. L4 is not earned. The +D is kept for C. difficile infection [P02-P5, P02-P8, P02-P9, P02-P3, P02-P1].

Choices that section 4 did not settle.

| # | Choice | Adopted | Effect of the other option |
|---|---|---|---|
| 1 | Must the L3 measurement be the HOST readout that the perturbation changed (here histology or endoscopy on treatment), or may it be any measurement of the function taken before the event (here a Mayo score at baseline)? Section 4 says "a measurement". Evidence rule 7(c) says "the measurement", which in context is the one of 7(a) | Any measurement of the function counts | Level L2+D |
| 2 | Does a test that was null or imprecise earn the level? | Yes. The level names the kind of evidence, and the link table carries the finding | Level L2+D |
| 3 | Do detection (a positive test, mostly without symptoms) and "serious infection of any kind" count as events for an entry centred on C. difficile infection? | Yes in kind. The link table keeps them apart | Level L2+D |
| 4 | Must an L3 analysis be specific to UC? The Li 2025 odds ratios pool UC and Crohn's disease. Only 0 of 14 vs 23 of 188 is UC-only, and it has no test | The pooled model counts, with low certainty | L3 would rest on the GEMINI row alone |
| 5 | What are "comparable results" that "disagree"? Options: different directions and published conclusions; adjusted intervals that exclude each other; the same case definition required | The loose reading: one unadjusted interval excludes no difference and three listings point the other way | No +D under the strict reading, since no two adjusted intervals exclude each other |
| 6 | Does VARSITY earn L2 for C. difficile with two serious terms, possibly one person, and an all-infection rate without an interval? | Yes in kind, finding inconclusive | C. difficile link is L1; L2 would hold for infection of any kind only |
| 7 | Is a trial of drug vs placebo or drug vs drug "an intervention that manipulates the measured function specifically" (L4)? | No. Both drugs change immune defence as well as inflammation, and L2 already names drug trials | L4, which would make L2 and L4 the same thing for any drug entry |
| 8 | Which families are inside the setting? | UC on either drug, including placebo-controlled GEMINI. The healthy-volunteer vaccine trial enters as L1 only. Mixed-IBD cohorts without a UC estimate are not counted | Counting mixed-IBD cohorts would add two null comparisons and no new level |
| 9 | Are P02-H6 and P02-H7 HOST results when the drug was chosen by treating physicians? | HOST by result type. Not used for the level | No effect on the level |

## Signalling questions

Answers for the 11 observations cited in the Bottom line. For HOST laboratory results, question 2 asks whether the measurement was made the same way and at the same times, and question 3 whether everyone assigned was analysed.

| Obs | Q1 | Q2 | Q3 | Q4 | Reason |
|---|---|---|---|---|---|
| P02-H2 | yes | yes | cannot tell | partly | Randomized and double-blind, same two indices at the same weeks. The abstract gives no denominators or rule for missing biopsies, and more adalimumab participants left early. Exploratory end point; one of two indices and two time points |
| P02-H3 | yes | yes | yes | yes | Randomized; full analysis set of 383 and 386; second outcome in the prespecified testing order |
| P02-H4 | yes | yes | partly | partly | Randomized against placebo. 63 and 62 of 64 and 63 were analysed. Secondary end point, framed as non-inferiority, with different response definitions in abstract and registry |
| P02-H5 | yes | yes | partly | yes | Randomized against placebo. Per-protocol set of 61 and 62; no all-randomized analysis posted. Prespecified primary end point |
| P02-P1 | no | cannot tell | partly | cannot tell | Drug chosen by clinicians; the model's covariates are not in the abstract. Testing rule not stated. A negative baseline test defines entry, but the time origin is not given. No protocol |
| P02-P2 | no | cannot tell | partly | cannot tell | As P02-P1. A positive test without a symptom rule depends directly on who was tested |
| P02-P5 | no | partly | partly | partly | Drug chosen by clinicians and the anti-TNF group was sicker. Testing followed symptoms in both groups, and the definition needs a prescription. Counted from the first dose, but the weighted model used 749 of 805 people. Several estimates were reported |
| P02-P10 | partly | partly | no | partly | Disease activity is not a clinician's choice, but what travels with it is unadjusted. Tests were scheduled and also done on suspicion. People who stopped within 14 weeks for insufficient efficacy were excluded. Activity was one of many univariate factors |
| P02-P4 | yes | yes | partly | cannot tell | Randomized, double-blind and double-dummy, so reporting rules were the same. More adalimumab participants stopped early and the rates count events, not people. The abstract does not say whether this safety summary was prespecified |
| P02-P3 | yes | partly | partly | partly | Randomized. Finding C. difficile depends on stool testing, and worsening colitis was reported more often with adalimumab. Time at risk differs by arm. Two terms picked from a long listing; non-serious events hidden below a 5% threshold |
| P02-P8 | no | no | no | partly | Drug chosen by clinicians, unadjusted. Only tested patients at a hospital admission, and testing was not done at every admission. No defined start or person-time. The only drug comparison in the paper |

## Wording fixes

Five overclaims, one alignment with the "associated with" rule, and three underclaims.

| Before | After | Rule |
|---|---|---|
| "a modified Mayo score of 11 or more predicted CDI (odds ratio 3.56) [P02-P8]" | "CDI was more frequent with a modified Mayo score of 11 or more at the same admission (odds ratio 3.56), but that score contains stool frequency, and a Mayo endoscopic score of 3 was as common without CDI (84.5%) as with it (88.5%) [P02-P8]" | Overclaim. No time order, so no "predicted". The sibling that points the other way is reported |
| "Reduced: ... "extra-intestinal serious infections", although that adjusted interval includes 1 (0.41, 0.15 to 1.12) [P02-P6]; ... "severe CDI" (weighted hazard ratio 0.10, 95% CI 0.01 to 0.76) and unadjusted "CDI" [P02-P5]" | "Lower, with an interval excluding no difference. ... Crude "extra-intestinal serious infections" (rate ratio 0.37, 95% CI 0.16 to 0.74); the adjusted interval includes 1 (0.41, 0.15 to 1.12) [P02-P6]. Unadjusted "CDI" (0.17, 0.04 to 0.71), and weighted "severe CDI" (0.10, 0.01 to 0.76) from 11 events with a crude log-rank P of 0.18 [P02-P5]" | Overclaim. An estimate whose interval includes no difference is not called a reduction; no causal word for cohort contrasts |
| "vedolizumab but not anti-TNF therapy reduced the α4β7-positive share of mucosal T cells at weeks 14 and 46, and both drugs reduced mucosal CD8 T cells and plasma cells [P02-H6]" | "In non-randomized patients with UC, the α4β7-positive share of mucosal T cells was lower at weeks 14 and 46 than before vedolizumab, and mucosal CD8 T cells and plasma cells were lower after either drug [P02-H6]" | Overclaim. A causal verb only for a randomized comparison |
| "That is the direction expected if lower mucosal immune induction [P02-H4, P02-H7] outweighed healing [P02-H2]." | "That direction is compatible with lower mucosal immune induction [P02-H4, P02-H7] outweighing healing [P02-H2], and equally with longer exposure on vedolizumab [P02-P7]." | Overclaim. "Compatible with" for L1; the rival explanation is named |
| "Vedolizumab heals more tissue than adalimumab, and lowers the response to an oral antigen and the naive lymphocytes in gut mucosa." | "Vedolizumab gives more histologic remission than adalimumab and, in healthy volunteers, lowers the response to an oral antigen." | Overclaim. The naive-lymphocyte result is a before-after change without randomization |
| "vedolizumab was associated with a lower hazard of serious infection (adjusted hazard ratio 0.54, 95% CI 0.35 to 0.83 ...)" | "the adjusted hazard ratio with vedolizumab vs TNF antagonists was 0.54 (95% CI 0.35 to 0.83) for serious infection" | Alignment. "Associated with" is kept for person-level relations between a measurement and a later event |
| "One retrospective cohort, read at abstract level, counted both endpoints separately in 214 people with negative baseline tests [P02-P1]. ... Neither differed significantly." | "C. difficile infection has not been shown to differ between vedolizumab and anti-TNF therapy in UC: adjusted hazard ratios were 0.95 (95% CI 0.41 to 2.22) in a cohort of 214 read as an abstract [P02-P1] and 0.33 (0.05 to 2.03) in a cohort of 805 [P02-P5]." | Underclaim. The Bottom line leads with what is known; a second cohort was available |
| "In VARSITY, vedolizumab gave more histologic remission than adalimumab at week 52 (exploratory end point, abstract only; Geboes index, 29.2% vs 8.3%)" | "In one randomized trial, vedolizumab gave more histologic remission than adalimumab at week 52 (Geboes index 29.2% vs 8.3%; exploratory end point, read as an abstract)" | Underclaim. The finding and its design come first, the limit after |
| "No study relates healing to later C. difficile in the same people." | "One cohort relates disease activity before vedolizumab to later positive tests in the same people (0 of 14 in remission vs 23 of 188 active); its odds ratios, which pool Crohn's disease, have intervals that include no relation [P02-P10]. No study relates healing on treatment to later C. difficile" | Underclaim. A link that was tested is reported as tested; not tested is kept apart from tested and null |

## Imports and corrections

| Obs | What | Evidence |
|---|---|---|
| P02-P10 | Added. Li 2025 cohort: 23 of 202 people with UC positive under scheduled testing, 18 without symptoms and 5 with CDI; baseline remission 0 of 14 vs active 23 of 188; pooled odds ratios by activity grade | PMC11837063 fulltext.txt lines 65, 67, 72, 113, 162, 164 and 180; Tables 1 to 3 |
| P02-P11 | Added. Kirchgesner 2022: UC hazard ratio for serious infection 0.68 (0.50 to 0.93); 0.59 (0.39 to 0.90) after excluding gastrointestinal infections | PMID33387667 abstract.txt, Results |
| P02-P12 | Added by the adjudicator; neither reader reported it. GEMINI Table 6: baseline Mayo score and later serious infection, hazard ratio 0.96 (0.82 to 1.12), p = 0.56 | PMC5531223 fulltext.txt lines 256 and 267 |
| P02-C2 | Added. Definitions of CDI and positivity in the companion Crohn's disease paper from the same hospital | PMC12909749 fulltext.txt lines 82 and 87 |
| P02-C3 | Added. Allegretti 2026: organism detected in 13 of 121 outpatients at colonoscopy, 5 of 61 with UC; endoscopic score P = 0.741 | PMC13757683 fulltext.txt lines 58 and 108 |
| P02-H3 | Corrected (result, uncertainty). Clinical remission 31.3% vs 22.5% and corticosteroid-free remission 12.6% vs 21.8% added as siblings | PMID31553834 abstract.txt, Results; NCT02497469 record.txt lines 59 and 79 |
| P02-P1, P02-P2 | Corrected (population, limits). Affiliations from the PubMed record; companion definitions marked as an inference; possible overlap with Li 2025 | PMID42897030 source.xml, affiliations; PMC12909749 line 87; PMC11837063 line 65 |
| P02-P3 | Corrected (result, limits). Worsening colitis, adalimumab vs vedolizumab: serious 25/386 vs 19/383; non-serious 42/386 vs 26/383; serious diarrhoea 0/386 vs 2/383 | NCT02497469 record.txt lines 95, 98 and 150 |
| P02-P5 | Corrected (result, limits). 17 of 43 people with CDI had earlier CDI; four Table 1 rows do not fit the stated denominators; testing was led by symptoms | PMC9898464 fulltext.txt lines 91, 118 and 169 |
| P02-P7 | Corrected (timing, result, uncertainty, limits). Median exposure 378 vs 99 days; Table 4 rows for any infection, abdominal and gastrointestinal infections, and gastroenteritis | PMC5531223 fulltext.txt lines 141, 146, 191, 194 and 195 |
| P02-P8 | Corrected (result, uncertainty, limits). Mayo endoscopic score 3 in 88.5% vs 84.5% with and without CDI (P = 1.000); 5 of 26 infections recurrent; the activity score shares stool frequency with the case definition | PMC13066211 fulltext.txt lines 99, 100, 125 and 148 |
| P02-P9 | Corrected (n). 1,335 vedolizumab episodes from 1,221 people and 1,335 anti-TNF episodes from 1,180 people in the whole matched cohort | PMC11608631 fulltext.txt line 92 |

Coverage items left out are listed in the entry under "Not imported". Four abstracts were snapshotted at adjudication (PMID 35934286, 27802155, 35758181, 31765471).

## Does reading both arms change anything

Judgement: added evidence only.

- Claim before, from the PATHOGEN arm alone: "C. difficile infection and test positivity have not been shown to differ between vedolizumab and anti-TNF therapy in UC."
- Claim after: the same sentence, "although one randomized trial shows more histologic remission with vedolizumab than adalimumab; whether healing on treatment is followed by fewer C. difficile events has not been tested in the same people."
- Observations behind it: P02-H2, P02-P1, P02-P5, P02-P3, P02-P4, P02-P10.

Reasons.

1. A careful reader of the HOST arm alone would claim more histologic remission with vedolizumab [P02-H2] and a lower response to an oral antigen in healthy volunteers [P02-H4]. That reader makes no claim about infection, so the PATHOGEN arm has nothing to correct.
2. A careful reader of the PATHOGEN arm alone would claim that no difference in C. difficile has been shown, with wide intervals [P02-P1, P02-P5]. The HOST arm does not show that claim to be wrong or too broad.
3. The drafter's "before" sentence ("should cause fewer enteric infections") was an inference that no HOST observation supports. A sentence nobody was entitled to cannot be narrowed.
4. The independent reader's change was a caution against reading the cohort null as the drugs acting alike on the gut. The interval of 0.41 to 2.22 already implies that caution [P02-P1].
5. What the second arm adds is evidence: the size of the healing difference, the co-reporting of healing and infections in one trial [P02-P3, P02-P4], and one tested same-people link that did not support a relation [P02-P10].

Both readers typed their change as a narrower claim. The difference is on the list for the human adjudicator (item 3).
