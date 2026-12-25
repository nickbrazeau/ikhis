# P02 source audit

Audit date 2026-12-24 (UTC). I checked 16 records and added 1, so the file now holds 17. Six are confirmed, 1 is corrected with a material change and 10 are corrected with minor changes. None is disputed and none is unverifiable. Every headline value, interval and quote was found in a snapshot of its stated source, with arms in the stated order. No swapped arm, wrong unit or wrong denominator was found in a headline number. The most important finding is an omission, not an error: the Swedish register study that the draft listed as "no observation record" prints its own C. difficile counts for ulcerative colitis in the text (5 vedolizumab and 2 anti-TNF treatment episodes). The draft had sent this to "Open questions" as something a person must open. It is now record P02-P9. The one material correction is in P02-H4: the draft read the abstract sentence "Anti-CT IgA results were similar" as "serum IgA was similar between groups". The sentence can equally mean that IgA followed the IgG pattern. Three sibling results were added because they temper the reading: the subgroup hazard ratio of 0.63 in P02-P5, the crude rate ratios in P02-P6, and the two posted non-serious infection terms in P02-P3. Seven of the nine bottom-line observations rest on an abstract, alone or with a registry record, and four on an abstract alone.

Snapshots are under `research/pilot/.cache/sources/`. Line numbers refer to `abstract.txt`, `record.txt` or `fulltext.txt` in the folder named.

## Records

| Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note |
|---|---|---|---|---|
| P02-H1 | corrected (population, measurement, citation, limits) MINOR | PMID34144047, line 12 (Methods) and line 14 (Results) | population: "moderately to severely active ... (double-blind, double-dummy); colonic biopsies" -> says these words are from the trial abstract PMID 31553834 and that the histology abstract names no biopsy site. measurement: "in colonic biopsies" removed. citation: title given in full. limits: adjustment of the differences not stated | All 4 percentages, 2 differences, 2 intervals and 2 P values exact. Differences equal the subtraction of the printed percentages (9.4, 9.5) |
| P02-H2 | corrected (population, measurement, citation, result, uncertainty, limits) MINOR | PMID34144047, line 14; registry flow NCT02497469 lines 34 to 36 | Same population, measurement and citation changes as H1. result: composite sibling added (Geboes 25.6% vs 6.7%; RHI 30.5% vs 14.5%). limits: printed RHI percentages differ by 17.7, abstract prints 17.6 | Values exact. Completion counts 217 of 386 and 270 of 385 exact |
| P02-H3 | corrected (result) MINOR | PMID31553834, line 15; NCT02497469 lines 61 to 69 | result: "difference 11.9 percentage points" -> labelled as the registry's "Adjusted Difference" (Cochran-Mantel-Haenszel, stratified); crude 12.0 added as derived | Abstract and registry agree on 39.7, 27.7, 11.9, 5.3 to 18.5. P is <0.001 in the abstract and 0.0005 in the registry. Group intervals exact |
| P02-H4 | corrected (limits, result, uncertainty) MATERIAL | PMID24763133, line 13 (Design) and line 15 (Results); NCT01981616 lines 52 to 60 | limits: "serum IgA was similar between groups" -> the IgA sentence can be read two ways and the abstract does not settle it. result: IgA sentence quoted and marked ambiguous. uncertainty: registry non-inferiority framing (15% margin) added | Headline values unchanged and exact: 52 (82.5%) vs 60 (96.8%), difference -14.2 (-24.6 to -3.9), analysed 63 and 62. Material only for the IgA statement, which is not used in the entry prose |
| P02-H5 | confirmed | PMID24763133, lines 13 and 15; NCT01981616 lines 42 to 50 and line 73 | None | 54 (88.5%) vs 56 (90.3%), -1.8 (-12.7 to 9.1), per protocol 61 and 62, geometric means 129.6 and 114.4 all exact. Prespecified primary end point |
| P02-H6 | corrected (limits, uncertainty) MINOR | PMC7944518, line 16 (abstract n), line 50 (67 patients, 33 controls), line 60 (47 and 10 for flow), line 120, line 127, line 137, line 142 | limits: "the two treatment groups differed at baseline (... higher mucosal CD4 T cells in the vedolizumab group)" -> the CD4 comparison was with controls, not between treatment groups. uncertainty: P thresholds for CD4 T cells in the text added | Result statements match the text. Effect sizes are in image figures |
| P02-H7 | corrected (n, result, limits) MINOR | PMC11140591, line 28 (quote), line 32 (T cells), line 247 (Fig. 1 legend), lines 73 and 77 (cohorts 2 and 3), line 115 | n: analysed counts from the Fig. 1B legend added (untreated or pre-treatment 40, vedolizumab 22, TNF inhibitor 11). result: the TNF-inhibitor comparison labelled cross-sectional; cohort 3 labelled as Leuven. limits: 10 vs 11 TNF-inhibitor patients between text and legend | "Eleven of the 12" exact. The draft table gave the enrolled counts (56, 10, 17) as if they were the analysed tissue counts |
| P02-P1 | confirmed | PMID42897030, lines 11, 13 and 15 | None | 22 and 8 people, 10.89 and 15.09, IDR 0.71 (p = 0.427), HR 0.95 (0.41 to 2.22, p = 0.907) exact. Recomputed: 22/202 = 10.89, 8/53 = 15.09, ratio 0.72 against 0.71 printed |
| P02-P2 | confirmed | PMID42897030, lines 11 and 15 | None | 33 and 8, 16.34 and 15.09, IDR 1.07 (p = 0.841), HR 1.40 (0.62 to 3.19, p = 0.417) exact. Recomputed: 33/202 = 16.34, ratio 1.08 against 1.07 printed |
| P02-P3 | confirmed | NCT02497469 record.txt lines 83 to 85, 108 to 117, 151 and 153; exclusion 11 on line 20; MedDRA 21.0 and "systematic assessment" in record.json | None | EG000 is adalimumab and EG001 is vedolizumab, as the record says. All 10 serious infection rows and both non-serious infection rows exact. The quote joins two adjacent rows of the snapshot |
| P02-P4 | confirmed | PMID31553834, line 15, last sentence | None | 23.4 and 34.6, 1.6 and 2.2, vedolizumab first. Events, not people. No interval |
| P02-P5 | corrected (result, uncertainty, limits) MINOR | PMC9898464, lines 51, 56, 84, 89, 91, 93; Table 1 lines 134 to 135, 152, 173; Table 2 lines 184 to 190 | result and uncertainty: siblings added (subgroup without earlier CDI, HR 0.63, 0.10 to 3.98; severe CDI 2.8 vs 10.2, P = 0.18; hospitalization 5.6 vs 21.3, P = 0.042). limits: the 749 of 805 restriction is stated before both models; 11 severe CDIs in total | Nothing was wrong. 5.6 vs 37.9, 0.17 (0.04 to 0.71), 0.33 (0.05 to 2.03), 0.10 (0.01 to 0.76), 5.95 (2.93 to 12.09), 2 vs 41 people, 1,436 patient-years all exact |
| P02-P6 | corrected (result, uncertainty, timing, limits) MINOR | PMC8384969, line 88 (quote and 71.6%), line 86 ("pre-planned"), Table 2 lines 160 to 162, Table 3 line 171, Table 1 line 140, line 58 | result and uncertainty: crude rate ratios added (0.70, 0.46 to 1.05; 0.37, 0.16 to 0.74; 1.11, 0.63 to 1.88). timing: end of follow-up and mean follow-up added. limits: patients could contribute to both exposure groups | Adjusted ratios, rates, n and person-years exact. Crude and adjusted results differ in which interval excludes 1 |
| P02-P7 | corrected (limits) MINOR | PMC5531223, Table 4 line 213 (header lines 188 to 190), Table 5 line 230, line 242, Table 6 line 266, footnote line 218 | limits: people randomised to placebo who later had open-label vedolizumab count in both groups; abstract dates (May 2009 to June 2013) against Methods (from 2 May 2007) | 0 and 18 patients, 0.0 (0.0 to 3.7) and 0.9 (0.5 to 1.3), serious 0 and 7, 0.3 (0.1 to 0.6), HR 1.99 (1.16 to 3.42) exact. Unit is patients with an event per 100 person-years |
| P02-P8 | corrected (population, result, uncertainty) MINOR | PMC13066211, lines 46, 51, 59, 61, 133; Table 2 lines 124 to 126; Table 3 lines 137 to 140; limitations line 165 | population: admission setting, Mayo endoscopic score 3 in 85.5% and earlier CDI in 23.6% added. result: third predictor (EBV-DNA, 4.416, 1.26 to 15.80) added | Table 3 columns are vedolizumab then infliximab, as the record has them. 17/49, 14/61, 15/49, 11/61, P = 0.174 and 0.123 exact. Proportions of tested people, not rates |
| P02-P9 | confirmed (record added at audit) | PMC11608631, line 21 (abstract), lines 142 and 144 (ulcerative colitis results), lines 60 and 65 (exposure, outcome) | New record | 647 vs 647 treatment episodes; C. difficile 5 vs 2 episodes; serious infection 39 vs 30 episodes, 3.74 vs 3.42 per 100 person-years, HR 0.80 (0.47 to 1.36) and 2.03 (0.65 to 6.32). Unit is the episode |
| P02-C1 | corrected (timing, measurement) MINOR | PMID19319128, lines 11 and 13 | timing: "Stool at enrolment" -> not stated in the abstract. measurement: culture with 16S confirmation stated | 8.2 and 1.0%, P = 0.02, 64 and 58, no episode in 6 months exact |

Arm and family checks. Every record follows METHOD section 1 on the result, with one point for the adjudicator on H6 and H7 (see flags). VARSITY carries one family string in H1, H2, H3, P3 and P4. The vaccine trial carries one string in H4 and H5. No two populations share a string, except that H7 mentions a Leuven cohort inside a record whose string says Mount Sinai; this is now stated in the record.

## Prose and table fixes

| Where | Before | After | Why |
|---|---|---|---|
| Bottom line, HOST | "more histologic remission than adalimumab at week 52 (Geboes index, 29.2% vs 8.3%)" | "(exploratory end point, abstract only; Geboes index, 29.2% vs 8.3%)" | Prose was stronger than record H2 |
| Bottom line, PATHOGEN | "The cohort counted both endpoints" | "One retrospective cohort, read at abstract level, counted both endpoints" | The cohort was not identified; access level |
| Bottom line, INTEGRATION | "numerically fewer infections of any kind (... no interval)" | "a numerically lower rate of infection of any kind (... no interval or test)" | P4 is an event rate, not a count |
| HOST prose, sentence 1 | "VARSITY randomized 769 adults ... [P02-H1]" | "769 adults ... were randomized and treated ... [P02-H3]" | The registry shows 386 and 385 started; 769 is the treated set. H3 holds that n |
| HOST prose and H3 row | "difference 11.9 points" | "stratified difference 11.9 points" | Registry calls it an adjusted difference |
| HOST prose, vaccine | "In 127 healthy adults" | "In a trial that randomized 127 healthy adults" | 125 were analysed for H4 and 123 for H5 |
| HOST prose, H7 | "fell in 11 of 12 people ..., a change not seen with TNF inhibitors" | "fell in 11 of 12 people ...; in a cross-sectional comparison with untreated patients they were lower with vedolizumab but not with TNF inhibitors" | The TNF-inhibitor result is cross-sectional, not paired |
| HOST table, H2 | No composite | Composite of histologic plus endoscopic improvement added | Sibling in the same abstract |
| HOST table, H7, n and result | "vedolizumab 56, TNF inhibitor 10, untreated 17" | Enrolled counts and analysed counts both given; result labelled cross-sectional | Analysed denominators differ from enrolled ones |
| PATHOGEN prose, VARSITY registry | No non-serious terms | Nasopharyngitis 30/386 vs 27/383 and upper respiratory tract infection 17/386 vs 20/383 added, with P3 row | Sibling to P4 from the same trial |
| PATHOGEN prose and P5 row | "0.17 ... unadjusted and 0.33 ... after weighting" | Adds "0.63 (0.10 to 3.98) in the subgroup with no earlier CDI" | Sibling that moves further toward no difference |
| PATHOGEN prose, P8, and P8 row | "In 110 tested patients" | "In 110 tested patients seen at a hospital admission, most with severe endoscopic activity" | Population of record P8 |
| PATHOGEN prose, P6, and P6 row | "associated with fewer serious infections (hazard ratio 0.54 ...)" | "a lower hazard of serious infection (adjusted hazard ratio 0.54 ...; crude rate ratio 0.70, 0.46 to 1.05)" | Hazard, not count; adjusted labelled; crude sibling |
| PATHOGEN prose and table | No Swedish register result | Sentence and row for P02-P9 | Result was in a snapshot and on topic |
| Specificity signature | "(Karlqvist 2024)" with no record | Cites [P02-P9]; adds that the registers give C. difficile counts only | Traceability |
| Contrary evidence, bullet 1 | "found no difference in serious infection in UC" | Adds HR 0.80 (0.47 to 1.36) for the first 1.1 years and the 5 and 2 episodes, with [P02-P9] | Result statement had no record |
| Expert assessment, mycobacterial row | "p.62; p.64 to p.66" | Adds "(vedolizumab row on p.66)" | Locator precision |
| Study families, Karlqvist row | "no observation record" | "PATHOGEN P9; contrary evidence" | New record |
| Dictionary, incidence density | "people with a first event per 100 person-years" | "patients with the event per 100 person-years, as printed; the abstract does not say whether only first events count" | The abstract does not define it |
| Open questions, Wyant and Karlqvist rows | IgA results; "C. difficile counts by treatment episode" | The two readings of the IgA sentence; coding of the episodes of P9 and the number of people | The counts are in the text; the open point changed |
| Audit trail, sources table | Karlqvist "Text only" | "P9" | New record |
| Audit trail, claims 1 and 2 | "confirmed" | "corrected" | See draft-claim table check |

## Sibling results

| Obs | Siblings in the source | Basis for the one reported | Changes the reading? |
|---|---|---|---|
| P02-H2 | Same abstract. Week 52 RHI 37.6% vs 19.9% (17.6, 11.3 to 23.8). Week 14 Geboes 16.7% vs 7.3% (9.4, 4.9 to 13.9) and RHI 25.6% vs 16.1% (9.5, 3.8 to 15.2). Composite at week 52: Geboes 25.6% vs 6.7%, RHI 30.5% vs 14.5%. Minimal histologic disease activity "similar", no numbers. Subgroups by prior anti-TNF, no numbers | Drafter's choice among 2 indices and 2 time points. It is the largest of the four differences. All are exploratory | No for direction: all four intervals exclude 0. Yes for size: the range is 9.4 to 20.9 points. All four are in the table |
| P02-H3 | No other time point or definition in abstract or registry. Other outcomes of the same trial: clinical remission 31.3% vs 22.5% (8.8, 2.5 to 15.0), the primary; corticosteroid-free remission 12.6% vs 21.8% (-9.3, -18.9 to 0.4) in 111 vs 119 people on corticosteroids at baseline | Prespecified, second in the hierarchical order | No for endoscopy. The corticosteroid-free result points the other way and is not in the entry (flag 6) |
| P02-H4 | Geometric mean anti-CT IgG, placebo vs vedolizumab: 9210.08 vs 3007.8 at day 74 and 11629.3 vs 1575.4 at day 32. IgA "similar", no numbers. Registry gives the same proportion with its interval | Prespecified secondary end point; the only responder proportion | Not for the proportion. The IgA sentence could, and cannot be settled here |
| P02-H5 | Registry geometric mean anti-HBs, vedolizumab vs placebo: day 18 2.5 vs 1.3; day 32 2.3 vs 1.6; day 60 16.3 vs 15.2; day 74 129.6 vs 114.4. No all-randomized analysis is posted | Prespecified primary end point, per protocol | No |
| P02-P1 | Same abstract. Density 10.89 vs 15.09 per 100 person-years; crude ratio 0.71 (p = 0.427); adjusted HR 0.95 (0.41 to 2.22). Biologic-naive sensitivity analysis "consistent", no numbers | Counts and the adjusted model; these and the crude ratio are all the abstract gives | No. Crude and adjusted both include no difference. Both are in the table |
| P02-P2 | Density 16.34 vs 15.09; crude ratio 1.07 (p = 0.841); adjusted HR 1.40 (0.62 to 3.19) | Same | No |
| P02-P4 | Abstract: serious infection 1.6 vs 2.2 events per 100 patient-years. Registry, people affected, adalimumab vs vedolizumab: nasopharyngitis 30/386 vs 27/383; upper respiratory tract infection 17/386 vs 20/383; no row for infections overall | The only infection rates in the abstract | Partly. The gap in event rates is not visible in the two infection terms the registry posts. Units differ (events against people). Added to the prose and the P3 row |
| P02-P5 | Weighted HR 0.33 (0.05 to 2.03), which is the abstract's headline. Subgroup without earlier CDI 0.63 (0.10 to 3.98). Severe CDI 2.8 vs 10.2 per 1000 patient-years (P = 0.18), weighted HR 0.10 (0.01 to 0.76). Hospitalization 5.6 vs 21.3 (P = 0.042) | Drafter's choice. The bottom line uses the crude result and says "crude" | Yes, in part. The paper's own adjusted and subgroup estimates include no difference. The subgroup estimate was missing and is now in the record, the prose and the table |
| P02-P8 | Positivity 34.7% vs 23% (P = 0.174). Onset within 3 months: 9/15 vs 10/11. The drug is not in the multivariable model | The only comparison between drugs; crude | No |

## Draft-claim table check

| Claim | Verdict in entry | Check |
|---|---|---|
| 1 | Was confirmed. Now corrected | The abstract (PMID 42897030, lines 11 to 15) supports 214 people, negative baseline tests and two separate endpoints. It says "CDI" and never "clinical infection". The row's own note already said so, and the verdict now agrees with it |
| 2 | Was confirmed. Now corrected | Both ratios and intervals match line 15. The first is for "CDI", not stated to be clinical. The abstract does not state the reference group; vedolizumab against anti-TNF is inferred from the title |
| 3 | confirmed | Line 15: "156 received VDZ (202 PY) and 58 anti-TNF (53 PY)", 22 and 8, 33 and 8. Supported |
| 4 | confirmed | PMID 31553834, line 15. Supported. The registry has no infection rate |
| 5 | confirmed | PMID 34144047, line 14. Supported |
| 6 | confirmed | PMID 34144047, line 12. Supported |

Expert assessment. Every quoted IDSA statement in the 12 table rows was found verbatim on the page cited. The vedolizumab row of mycobacterial Table 6 is on p.66; the table starts on p.64. Reference 265 of the viral manuscript is Ng 2018 and reference 58 is Dalal 2023, cited for CMV with TNF inhibitors on p.16. "difficile" occurs only in disclosure text (introduction p.21, mycobacterial p.51).

Statements without a number that were checked against snapshots: Kirchgesner 2022 (abstract: UC hazard ratio 0.68, 0.50 to 0.93; 0.59, 0.39 to 0.90 after excluding gastrointestinal infections), Zeissig 2019 (abstract), Boden 2024 (abstract of the full-text snapshot), Chen 2024 (line 227), Ng 2018 (line 117), Huang TC 2025 (line 174). All are supported as worded.

## Cannot be verified here

No record is unverifiable. These points need a person to open a source.

| Obs | What a person needs to open |
|---|---|
| P02-H4 | Wyant 2015 full text, antibody results: does "Anti-CT IgA results were similar" mean similar to IgG or similar between groups |
| P02-H1, P02-H2 | Peyrin-Biroulet 2021 full text: denominators at weeks 14 and 52, handling of missing biopsies, whether differences are adjusted |
| P02-P1, P02-P2 | Huang J 2026 full text: definition of CDI, testing rule, reference group of the hazard ratios |
| P02-P3, P02-P4 | Sands 2019 full text and supplement; registry protocol PDF: all C. difficile events by arm, patient-years, whether the two serious terms are one person |
| P02-H6, P02-H7 | Figures 2 and 4 of Veny 2021; Fig. 1 of Canales-Herrerias 2024: effect sizes |
| P02-P9 | Karlqvist 2024 Table 3 (image) and Supplementary Table 10: site-specific hazard ratios in UC; coding of the C. difficile episodes |

## Flags for the adjudicator

1. **P02-H4, IgA.** The abstract sentence is ambiguous. The draft's limits field used the "similar between groups" reading to say serum antibody is a weak proxy. Do not rely on either reading.
2. **P02-P9 is new and sits outside the bottom line.** It is a third comparison of C. difficile in UC (5 vs 2 treatment episodes, hospital admissions, no statistic). Decide whether the bottom line or the +D reasoning should mention it. I did not change either.
3. **The +D rests on two crude results.** P02-P5's own weighted estimate (0.33, 0.05 to 2.03) and subgroup estimate (0.63, 0.10 to 3.98) include no difference, and P02-P8 is a proportion of tested patients at a hospital admission, 23.6% of whom had earlier CDI. Whether these count as "comparable results" that "disagree" under METHOD section 4 is a judgement.
4. **Specificity signature lists "severe CDI" as reduced.** The weighted HR is 0.10 (0.01 to 0.76), but there were 11 severe CDIs in total, the crude log-rank P is 0.18, the count by group is not printed, and the abstract and Methods give different severity thresholds.
5. **P02-P6, crude against adjusted.** All serious infections: crude 0.70 (0.46 to 1.05), adjusted 0.54 (0.35 to 0.83). Extra-intestinal: crude 0.37 (0.16 to 0.74), adjusted 0.41 (0.15 to 1.12). The entry lists both under "reduced".
6. **VARSITY outcomes not in the entry.** Corticosteroid-free remission was numerically lower with vedolizumab (12.6% vs 21.8%; -9.3, -18.9 to 0.4). The HOST bottom line reports tissue outcomes only.
7. **P02-P4 against P02-P3.** Event rates of infection differ (23.4 vs 34.6 per 100 patient-years) while the two posted infection terms affect similar numbers of people. The units differ and the registry posts only terms above 5%.
8. **L2 for VARSITY.** The infection side of the only L2 family is an abstract sentence with no interval (P02-P4) and two serious C. difficile terms, 0 vs 1 each, possibly in one person (P02-P3).
9. **Arm of H6 and H7.** Both are HOST by result type. The drug was chosen by treating physicians, not imposed by investigators, which METHOD section 1 names for the HOST arm.
10. **Chen 2024.** The meta-analysis gives a UC risk ratio of 0.15 (0.04 to 0.63) for "610 UC patients". By my arithmetic the crude counts of P02-P5, 2/195 against 41/610, give 0.15. This supports the entry's statement that the subgroup rests on P02-P5. No record was made.
11. **Direction of the hazard ratios in P02-P1 and P02-P2** is inferred from the title, as the records say.
12. **Kirchgesner 2022** has usable UC numbers in its abstract and no record. A record would add a second claims population for serious infection.
13. **Units that overlap.** In P02-P6 and P02-P7 a person can appear in both comparison groups. In P02-P9 a person can contribute more than one episode.
