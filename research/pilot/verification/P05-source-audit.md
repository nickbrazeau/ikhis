# P05 source audit

Audited 2026-12-24 (UTC) against the cached snapshots. The entry started with 16 records and ends with 18. Of these, 12 are confirmed, 1 corrected (material), 5 corrected (minor), 0 disputed and 0 unverifiable. Two records were added from snapshots: P05-P11 and P05-H7. Every number in the main results held at digit level, and no arm or contrast order was swapped. The most important finding is a sibling the draft left out. The abstract of the mRNA vaccine study says T-cell responses were "defective in 30% of CVID" (P05-H7). So the draft's reading that CVID T cells "did not increase" (a group median, P = 0.151, in 26 patients, not 34) is not the whole result: most CVID patients may have had a T-cell response. Second, the CLL odds ratio of 0.52 in Contrary evidence was cited to a record that holds only IgG levels. It now has its own record (P05-P11). Third, the HR 31.91 for starting replacement was given a "previous month" window that the source does not state, and it belongs to the full cohort of 6217, not to the 524 regular users (P05-P8, material). Only one bottom-line record rests on an abstract alone (P05-P7, Gale 1988). The validator shows no P05 problems, and all 18 quotes are found verbatim.

## Records

| Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note |
|---|---|---|---|---|
| P05-P1 | corrected (measurement_or_case_definition, limits); minor | PMC10354121 fulltext.txt l.21 (abstract), l.46 (49 centres, 2006 legacy data excluded), l.48 (pathogens reviewed), Table 1 l.66-92, l.96 (BTK 229), l.107 (222, 1054, prevalences), l.144 (OR 1.2 "[005, 11.0]", "at some point"), l.146 (HR 0.11, N 180 vs 11), l.190 (20.4%, "almost 40%", 46.2%, 42.1%, 22.5%, "four times") | "No organism confirmation" -> "Methods state that pathogens identified were reviewed, but organisms are not reported with the infection counts". Limits: added the Results wording on pneumonia "more commonly noted before diagnosis" (a ranking) next to the Discussion's 20.4% vs almost 40% | All values match. 222/240 = 92.5% checked |
| P05-P2 | confirmed | PMID21365217 abstract.txt | none | Abstract only. 21% and 24%, the <400 mg/dL exception and the multivariable phenotypes match |
| P05-P3 | confirmed | PMC7185402 l.52 (all on replacement), l.57 (90 days, Dec 2014 to Feb 2015), l.110 and Table II l.113-145 (69 of 134, 6210 days, trough 9.0, 45 (65), 37 (57.81)), l.150 (170, 0.82, 75/0.36, 95/0.46, 9 none), l.186 (2.87 vs 1.71, P = .02; 2.46 vs 2.63, P = .75), l.202 and l.207 (54 swabs from 41, 30 (56%), 18 (33%); 43 sputum from 34, 14 (33%)) | none | 0.82 is printed by the source as a mean. 170/(69 x 3) = 0.82 checks. The abstract says 76 treated exacerbations; l.162 explains 76 as days on which antibiotics began (the TE definition), not the 75 TSEs |
| P05-P4 | confirmed | PMC7112312 l.44 (2 XLA, 10 CVID, trough > 5 g/L, no prophylaxis), Table I l.47-62 (bronchiectasis in all 12), l.69 (Feb 2006 to Mar 2007), l.125 (35 (54%), 39 (60%) of 65), l.173 (21 (32%); 7 patients 8 or more weeks), l.182 (2 hospitalized with pneumonia), l.184 (6 of 11 spouses, 12 episodes), l.186 (4.4, 2.6-6.1; 2.7, 1.3-4.2) | none | Paired t test as stated |
| P05-P5 | corrected (limits); minor | PMC6652801 l.12 (abstract), l.43 (primary outcome), l.47 (IgG < 7 g/l, > 16 years), l.74 and Table 1 l.77-98 (96 and 85.1 months; pneumonia 2/0/8/5; bronchiectasis 0/0/12/8), l.111 (4 (6.6%) vs 13 (21.3%), p = 0.022), l.116-118 (who the five are), l.126 (3/59, 19/61), l.192 (10/55, 20/48), l.223 (139 months; no severe infection apart from cholecystitis) | Limits: added who the five are (one symptomatic, with recurrent chest infections), the Introduction's count of "four", and the Discussion's statement on severe infections | 4/59 = 6.8%; 4/61 = 6.6%. The printed 6.6% looks like the wrong denominator, as the record already said |
| P05-P6 | corrected (timing, uncertainty); minor | URL_229a50abc046/59048.txt (haematologica publisher PDF) l.41-63 (methods), Table 1 l.66-91, l.99-132 (2905, 1204, 662/482/95, 12% at one year, 65 (9.8%)), l.133-156 (univariable Ps; HR 1.61), Table 2A l.279, 2B l.289 | Timing: added "whichever came last". Uncertainty: the paper prints the HR interval as "95 % cumulative incidence (CI; 1.19-2.19)", and its Table 2 footnote also expands CI as cumulative incidence; noted, read as a confidence interval | Values unchanged. IgG is absent from Table 2, as the record says |
| P05-P7 | confirmed | PMID2901668 abstract.txt | none | Abstract only. 84, 23 vs 42 (P = 0.01), 14 vs 36 (P = 0.001), P = 0.026, non-bacterial no significant difference |
| P05-P8 | corrected (result, uncertainty); MATERIAL | PMC12597636 l.60 (IV only, no SCIg), l.62 (regular use definition), l.69 (serious infection definition), l.150 (Andersen-Gill, prior-month covariates), l.157, l.176 (6217, 753, 524), l.187 (HR 31.91 "In the full CLL cohort"), l.189 (0.056 vs 0.038; HR 1.30), l.203 (selection) | "A serious infection in the previous month and starting replacement: hazard ratio 31.91" -> "In the full CLL cohort of 6217, serious infection and starting replacement: hazard ratio 31.91; the time window for this covariate is not stated in the text". HR 1.30 labelled as the Andersen-Gill model | The rates and HR 1.30 were right. The 31.91 window and population were not |
| P05-P9 | confirmed | PMID11487483 abstract.txt | none | Abstract only. Quote verbatim with one [...] |
| P05-P10 | confirmed | PMID20675197 abstract.txt | none | Abstract only. 0.113 vs 0.023 is "5-fold" in the source |
| P05-P11 (new) | confirmed | PMC11372570 l.261 (Results), Table 5 l.264-296 (CLL 3 mo, n = 196, All infections 0.52 (0.38-0.71); severe 0.48 (0.35-0.67)), l.61 (GEE logistic) | added | Number was in Contrary evidence citing P05-H6 |
| P05-H1 | confirmed | PMID11487483 abstract.txt | none | No values in the abstract, as the record says |
| P05-H2 | corrected (result, limits); minor | PMC8527979 l.57 (two doses, T0 and seven days after dose two), l.92 (replacement continued in all), l.94 (34 not previously infected; 26 CVID in cellular assays), Table 1 l.108-141 (IgG OD 0.15 and 0.12; SFU per 10^6 cells; XLA 0.041 and 0.937; CVID 0.151 and 0.001), l.143 (7/34, 20.6%, one IgG only), l.150, l.181 (text P = 0.0001) | Unit "SFU" -> "SFU per 10^6 cells". CVID T-cell values tied to the 26 tested. Limits: points to the abstract's "defective in 30% of CVID" (P05-H7) | The n field already said 26; the entry table did not |
| P05-H3 | confirmed | PMID32330665 abstract.txt | none | Abstract only. No counts |
| P05-H4 | confirmed | PMC8287634 l.20-26 (abstract), l.48 (2013 to 2016), l.60 (sampled before each infusion), l.87, l.92-97 (definitions), l.153 (23, 79.3%), l.193 (14/29; one by MOPA), l.206 (10/28, 3/28), l.208 (6; 60% vs 17; 94.4%, p = 0.04), l.213 (20/28, 8/28), l.223, l.228 (p = 0.02) | none | 6/10 = 60% and 17/18 = 94.4% check, so the record's reading of the p = 0.04 line is right |
| P05-H5 | confirmed | PMC6652801 l.12, l.55, l.57, l.59, l.135, Table 2 l.138-163 and footnote *** (p = 0.382) | none | The p = 0.382 compares the 9/33 and 1/8 cells, as the record says |
| P05-H6 | corrected (limits); minor | PMC11372570 l.56 (IgG < 500 mg/dL), l.168 (259, 6.5%, median 2 administrations), l.219, Table 4 l.222-256 (N = 96; 342.5 (214.0-409.5); 494.0 (385.0-586.0); 82 (85.4); 63 (65.6)), l.393 (sponsor) | Limits: "a PATHOGEN result ... not recorded separately" -> "recorded as P05-P11" | Values unchanged |
| P05-H7 (new) | confirmed | PMC8527979 l.20-21 (abstract, Results) | added | Sibling of P05-H2 that changes the CVID T-cell reading |

## Prose and table fixes

| Where | Before | After | Why |
|---|---|---|---|
| Bottom line, HOST | "In sera from patients mostly on replacement, 14 of 29 met a binding-antibody threshold for pneumococcal serotypes and 1 of 29 the opsonophagocytic threshold" | "Before a pneumococcal conjugate vaccine, in sera from patients mostly on replacement, 14 of 29 met the binding-antibody threshold for at least five serotypes and 1 of 29 the opsonophagocytic threshold" | Time point (baseline) and definition (five or more serotypes) missing |
| Bottom line, PATHOGEN | "respiratory episodes continued at 0.82 per patient month" | "symptom-defined respiratory exacerbations continued at a mean of 0.82 per patient month" | The source gives a mean of symptom-defined events |
| HOST prose, CVID | "and T cells did not increase (P = 0.151) [P05-H2]" | "and in the 26 tested the median T-cell count did not increase (P = 0.151) [P05-H2]. The abstract of the same paper states that T-cell responses were defective in 30% of CVID patients, with no denominator [P05-H7]." | Denominator; sibling result |
| HOST prose, CVID | "After a pneumococcal conjugate vaccine, 10 of 28" | "One month after a pneumococcal conjugate vaccine, 10 of 28" | Time point |
| HOST prose, concentration | "with 23 of 29 patients on replacement, 14 met" | "at baseline, with 23 of 29 patients on replacement, 14 met" | Time point |
| HOST table, P05-H2 | "6 XLA, 34 CVID (not previously infected), 28 controls"; "SFU" | adds "cellular assays in 26 CVID"; "SFU per 10^6 cells"; CVID T cells "(26 tested)" | Unit and denominator |
| HOST table | none | new row P05-H7 | Added record |
| PATHOGEN prose and table, P05-P2 | "found no lower trough"; "Trough not lower" | "found no significantly lower trough"; "Trough not significantly lower" | Source says "did not have significant lower" |
| PATHOGEN table, P05-P3 | "170 exacerbations, 0.82 per patient month" | "170 exacerbations, mean 0.82 per patient month" | Mean |
| PATHOGEN table | none | new row P05-P11 | Added record |
| Specificity, increased or reduced | none | row "Infections and severe infections by diagnosis code; lower odds after than before a first dose, CLL; P05-P11" | Added record |
| Specificity, not different | "Trough IgG not lower" | "Trough IgG not significantly lower" | As above |
| Specificity, not reported | "No organism confirmation in the registry" | "Not reported with the infection counts in the registry" | Methods say pathogens were reviewed |
| INTEGRATION, alternatives table | "A serious infection in the previous month raised the hazard of starting replacement (HR 31.91 ...)" | "In the full cohort, a serious infection raised the hazard of starting replacement (HR 31.91 ...)" | Forced by corrected P05-P8 |
| Contrary evidence | "A US registry found lower odds of infection after than before starting replacement (odds ratio 0.52, 95% CI 0.38 to 0.71) [P05-H6]" | "... in the 3 months after than in the 3 months before starting replacement, in 196 patients (odds ratio 0.52, 95% CI 0.38 to 0.71) [P05-P11]" | Number had no record; time window and n |
| Contrary evidence | "Low IgG alone did not predict infection in these five." | "The authors report no severe infection in them apart from one cholecystitis. One of the five was a symptomatic patient with recurrent chest infections who declined replacement [P05-P5]." | Stronger than the source; one of the five had recurrent chest infections |
| Contrary evidence | "not increased after mRNA vaccine [P05-H2]" | "After mRNA vaccine the group median did not increase [P05-H2], while the same paper's abstract states that responses were defective in 30% of CVID patients [P05-H7]" | Sibling result |
| Dictionary, hypogammaglobulinaemia | "IgG <6.1 g/L in the Danish cohort [P05-P6]" | "\"low\" IgG, <6.1 g/L, in the Danish cohort, which does not use the word [P05-P6]" | Term as the source uses it |
| Study families | MGB-RPDR-CLL-NHL "HOST, CLL [P05-H6]"; Salinas "[P05-H2]" | adds [P05-P11] and [P05-H7] | Added records |
| Audit trail, sources | Salinas "P05-H2"; Soumerai "P05-H6" | "P05-H2, P05-H7"; "P05-H6, P05-P11" | Added records |

## Sibling results

| Obs | Siblings in the source | Basis for the one reported | Changes the reading? |
|---|---|---|---|
| P05-H2 | XLA anti-Spike IgG OD median 0.15 before, 0.12 after (P > 0.999). CVID: 8 of 34 made IgG (7 IgG and IgA, 1 IgG only); responder IgG median 5.88 vs controls 13.10 OD ratio (P < 0.0001). 7 previously infected CVID: IgG boosted in 6 of 7 (abstract). CVID T cells vs controls after vaccination P = 0.0001 (text) or 0.001 (Table 1). Abstract: T-cell responses "defective in 30% of CVID"; "All but one patient with XLA responded by specific T-cell only". Controls: T cells 2.5 to 115 SFU per 10^6 cells | Drafter's choice: the results text for antibody and the group-median T-cell result. The abstract's per-patient T-cell statement was not used | Yes for CVID T cells. The group median did not rise, but by the abstract about 70% responded. Added as P05-H7 and cited in HOST prose and Contrary evidence. The INTEGRATION alternatives row still reads "T cells did not increase after mRNA vaccination in CVID"; see flags |
| P05-H4 | Baseline: 14/29 ELISA vs 1/29 MOPA. Month 1: global responders 10/28 vs 3/28; globally protected 20/28 (71.4%) vs 8/28 (28.6%). Month 6: 18/27 (66.7%) vs 13/27 (48.2%). Month 12: 14/25 (56.0%) vs 8/24 (33.3%) | Drafter's choice: baseline, the time point that shows donor IgG with low function. All time points are in the abstract | Partly. The gap between binding and functional protection narrows at 6 months (66.7% vs 48.2%). It does not reverse the binding-without-function reading. No new record |
| P05-P7 | Completers: 14 vs 36 bacterial infections (P = 0.001). Time to first serious bacterial infection longer with immunoglobulin (P = 0.026). Non-bacterial: no significant difference, no counts | First result in the abstract; all randomized | No |
| P05-P3 | Treated 75 (0.36 per patient month) and untreated 95 (0.46) symptomatic exacerbations; 9 patients had none. The abstract counts "76 exacerbations treated by antibiotics" (health-care-use definition; l.162 counts 76 days on which antibiotics began). With vs without prophylaxis 2.87 vs 1.71 (P = .02). With vs without bronchiectasis 2.46 vs 2.63 (P = .75) | The primary symptom-based definition and the overall count, which is also in the abstract | No |

## Draft-claim table check

All seven rows are supported by the locators they give.

| Row | Marked | Check |
|---|---|---|
| 1. USIDNET XLA | confirmed | 222 (92.5%), 1054 at l.107; IgG therapy 221 (92) in Table 1; "at some point" at l.144. Holds |
| 2. Danish CLL | confirmed | "12% after one year" on page e301; 2905 and 1204 in Table 1; IgA 1.61, 1.19, 2.19 in Table 2A. Holds. The claim's "before treatment or death" is the paper's competing-risks setup, not its wording |
| 3. CLL trial | confirmed (abstract only) | Abstract matches |
| 4. UK CVID | confirmed | 69 of 134 at l.110; 170 at l.150; 54 swabs from 41 at l.202; 30 (56%). Holds |
| 5. CVID influenza | confirmed (abstract only) | Abstract matches |
| 6. NZHS vaccine | confirmed | Abstract wording at l.12; p = 0.382 in the Table 2 footnote. Holds |
| 7. Italian cohort | confirmed (abstract only) | Abstract matches |

Expert assessment: every quoted statement was found on the stated page. Introduction page 10 and page 6; viral pages 22 ("long-tasting" as printed), 65 and 66; fungal page 50; Introduction page 11 names the fourth manuscript on bacterial and parasitic infections. No released manuscript mentions immunoglobulin replacement or an IgG threshold. "Hypogammaglobulinemia" appears only in the viral manuscript, on page 22 and in reference 103. IUIS: "predominantly antibody deficiencies (Table 3; 3 subtables)", the Table 3 title, the XLA row and the CVID row are verbatim in PMC12829761. NCT05645107: the registry record says RECRUITING, with no posted results.

## Cannot be verified here

No record is unverifiable. Six records rest on abstracts only: P05-P2, P05-P7, P05-P9, P05-P10, P05-H1 and P05-H3. H1 and P9 come from one trial. All six are confirmed against the abstract. The full texts would add:

| Obs | What a person needs to open |
|---|---|
| P05-P7 | Gale 1988 NEJM: patients per arm, infection definitions, non-bacterial counts |
| P05-P9, P05-H1 | Eijkhout 2001 Ann Intern Med: trough IgG table, diagnoses, infection types, carry-over test |
| P05-P2 | Quinti 2011 J Clin Immunol: trough-by-pneumonia table and models |
| P05-P10 | Orange 2010 Clin Immunol: included-study table, meta-regression and heterogeneity |
| P05-H3 | Friedmann 2020 JACI Pract: group sizes and responder counts |
| P05-P8 | Supplemental Table 3 (time window of the serious-infection covariate for HR 31.91) |
| P05-H7 | Salinas 2021 Table S1/S2 or Figure 2: the denominator and responder definition behind "defective in 30%" |

## Flags for the adjudicator

1. CVID T-cell response after mRNA vaccine. The INTEGRATION alternatives row "T-cell abnormalities in CVID" says "T cells did not increase after mRNA vaccination in CVID". That is the group median (P05-H2). The abstract of the same paper says responses were defective in 30% (P05-H7). I did not change the INTEGRATION reasoning. Decide whether the row should cite P05-H7 and soften the contrast with P05-H3.
2. P05-P5, contrary bullet. I replaced "Low IgG alone did not predict infection in these five" because it was stronger than the source and one of the five was symptomatic with recurrent chest infections. Check whether the five-patient result still belongs under contrary evidence as worded.
3. P05-P8. HR 31.91 comes from a model in the full cohort with time-varying covariates (supplemental Table 3, not opened). Its window is unknown. The confounding-by-indication argument in the alternatives table still holds, but it rests on a less specific number.
4. P05-P11 is a new PATHOGEN record in the MGB-RPDR-CLL-NHL family. That family is now in both arms (H6 and P11), like NZHS and DUTCH-IVIG-DOSE. The link table may need a row for CLL own-IgG-on-replacement and infection at group level, before and after, with regression to the mean.
5. P05-P1. The Results text says pneumonia "was more commonly noted before diagnosis", and the Discussion gives 20.4% before and "almost 40%" after. I read the first as a ranking. The specificity table lists pneumonia as more prevalent after diagnosis. Fig. 1 is an image and Supplemental Table 2 was not opened, so a person should confirm.
6. P05-P6. The paper labels the HR interval "95 % cumulative incidence". I read it as a confidence interval.
7. Linkage L4+D. It rests on two randomized trials read at abstract level (P05-P7, P05-P9). The record facts hold, but neither trial reports measured antibody activity. This is for the level decision, which I did not change.
