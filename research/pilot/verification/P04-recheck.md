# P04 recheck

Rechecked 2026-12-24 (UTC) against the snapshots in `.cache/sources/` and `.cache/idsa/`. I compared the entry and records with the post-audit stage and checked each change the adjudicator made at the source. That covered 6 added records, 8 changed records (34 changed fields) and the changed or added numbers and quotes in the entry, link table and Reconciliation log included. I grouped these into 46 items, listed below. Values, units, denominators, contrast order, time points, analysis populations and quotes held for almost all of them. The adjudicator's arithmetic checks out: the person-year sums are 1633.1 and 1431.9, and the exact intervals give 32 of 226, 39 of 42, 15 of 26, 40 of 56, 3 of 13, 14 of 25 and 55 of 82. Four of the adjudicator's changes were wrong and are fixed: one wrong order of events (P04-H11), and three wordings that said more than the sources (the Bottom line correlate sentence, "antibody response not needed", "this is a boost"). One older inconsistency was fixed in Study families, and the reason in link 4 was made explicit. One record changed verdict (P04-H11, corrected; recheck). No Kind, Finding or front-matter level was changed. Seven matters of judgement are listed below. The validator shows no problems for P04: 25 records, all cited, all quotes exact.

## Changes checked

| What changed | Checked against | Verdict | Fix |
|---|---|---|---|
| P04-P1 n: person-years 1633.1 and 1431.9 as sums of six disease rows; cases 49 and 135; people 870 and 851 | PMC8828160 Table 2, lines 188 to 193; PMC11588208 Table 2, line 125 (1633, 1432) | confirmed (sums recomputed; rates 30.0 and 94.3 reproduce) | none |
| P04-P1 comparator: placebo of sucrose in saline, no antigen or adjuvant; registry "saline solution" | PMC8828160 line 64; NCT01610414 record lines 10 and 42 | confirmed | none |
| P04-P1 limits: injection-site reactions 86% vs 10%; 52 and 73 left out; censoring at relapse treatment; Curran 2019 68.2% (55.6% to 77.5%) | PMC6618796 line 54; label footnote line 1413; PMID31394276 abstract | confirmed | none |
| P04-P3 result and quote: 52 vaccine and 73 placebo by subtraction; Curran 2022 cohort not named; new quote from the abstract | PMC6618796 line 54 (verbatim); PMC8828160 line 105; PMC9669262 lines 21, 100, 121 | confirmed; verdict unverifiable kept for fetch-tool numbers | none |
| P04-P5 n: "all participants from the placebo groups of the three studies with a confirmed episode of HZ" | PMC9669262 line 100 | confirmed | none |
| P04-P6 quote replaced by registry exclusion criterion; access and locator | NCT01610414 record line 29; PMC8828160 line 211 ("similar") | confirmed; unverifiable kept | none |
| P04-H2 result: all-ages 92.9% (Dagnew 2021); 93% (80.0 to 99.0) vs 0% (0.0 to 8.6) (Marra 2024); placebo 0.0% across diseases at 1 month; medians near baseline | PMC8827627 line 147; PMC11588208 line 125; PMC8828160 lines 154, 164 | confirmed; 39 of 42 gives 80.5 to 98.5 (recomputed) | none |
| P04-H2 limits: graft-memory hypothesis; frequencies higher than in immunocompetent adults; low CD4 count | PMC8828160 lines 200, 207 | confirmed | none |
| P04-H4 n: 32 responders of 226 | PMC8828160 line 159; Clopper-Pearson 14.16% (9.9 to 19.4); 225 and 227 do not fit | confirmed | none |
| P04-H6 n and result: before dose 1, 28 and 346 (placebo 75 and 309); GMT 81.3 vs 109.2, 138.3 vs 108.3; cellular baseline 9 and 119, 20 and 109; fold changes 1.34 vs 3.19, 0.22 vs 0.61, 1.62 vs 2.15, 0.71 vs 1.02; 102 of 374 | PMC7336559 Table 3 lines 145 to 147, Table 4 | confirmed, every value and 90% interval | none |
| P04-H6 uncertainty and limits: interaction by likelihood ratio test; samples after dose 3; abstract "were not statistically correlated" | PMC7336559 lines 26, 69, 78, 187, 203 | confirmed; "mostly before the last dose" is labelled as inference | none |
| P04-H8: antibody HR 0.957 (0.78 to 1.18), P = .6796; adjusted vaccine HR 0.378 (0.23 to 0.63); fold-rise 2.35 (1.81 to 3.05) and 2.10 (1.69 to 2.62); efficacy 63.6% (97.5% CI 36.4 to 79.1) and 16.8% (-17.8 to 41.3) | PMC7336559 lines 21, 127, 180, 181; PMID31399378 abstract | confirmed | none |
| New P04-H9 (humoral response by age; 67.1% all ages; GMC by age; 82.4% seropositive) | PMC8828160 line 149; PMC8827627 lines 93, 126 (humoral ATP cohort is a subset); PMC11588208 line 125; Table 1 (26 and 56) | confirmed; quote verbatim | none |
| New P04-H10 (phase 1/2, 121 people; Marra restatement 72.5%, 73.3%, 77.0% vs 0.0%; 100%, 87.6%, 76.0% vs 20.8%) | PMC4327150 abstract; PMC11588208 Table 2 header and line 124 | confirmed; quote verbatim with ellipsis | none |
| New P04-H11 (Wilson 1992) | PMID1309369 abstract | corrected: "had had subclinical or clinical reactivation" puts reactivation before the assay, which the abstract does not state ("had subclinical or clinical VZV reactivation") | record result and limits; entry HOST prose and table row; verification "corrected (result, limits; recheck)" |
| New P04-P11 (Hall 2026: 445; 19 of 263, 7 of 70; RR 0.90, 0.75 to 1.07, P = .22) | PMID41167523 abstract | confirmed | none |
| New P04-C2 (Cunningham 2018: 93.3% vs 0%; 97.8% vs 2.0%; 24.6-fold; 1457, 1479, 212, 218; definitions) | PMC5946839 lines 21, 57, 65, 79 to 81, 98 to 100, 124, 140, 148 | confirmed | none |
| New P04-C3 (Laing 2023: ratio 2.04 vs 0.56, P = 0.04; 10 and 5; selection for proliferation) | PMC10688978 lines 31, 45, 77, 145 | confirmed. Caveat kept in mind: "naive" includes clonotypes matched to both pools; the paper's sensitivity analysis confirmed the result | none |
| Entry row P04-C1: 7698 vaccine, 6 cases, 0.3; efficacy 97.2% (93.7 to 99.0) | PMID25916341 abstract; record unchanged and already held these values | confirmed | none |
| Entry row P04-H7: "correlated with greater than 93 percent protection" | PMID12097537 abstract | confirmed | none |
| Bottom line HOST: 92.9%, 0.0%, 12753.2 vs 443.8, 67.1%, 14.2%, 158 and 114 of 1846 | records H2, H1, H9, H4, H3 | confirmed | none |
| Bottom line PATHOGEN: 30.0 vs 94.3, IRR 0.32 (0.22 to 0.44), 68.17%; 32.9 vs 91.9, 63.8% (48.4 to 74.6) | records P1, P9 | confirmed | none |
| Bottom line INTEGRATION: 60.46% (31.02 to 78.16); HR 1.037 (0.90 to 1.20); P = .049; 4 later cases | records P7, H4, H6 | numbers confirmed. Wording corrected: "The one formal correlate model" leaves out V212-011 (P04-H8) and the live-vaccine models (Gilbert 2014, 2018), which are formal models in other populations | added "in autologous transplant recipients" |
| The function: "recall and a first response" added | wording only | confirmed | none |
| HOST prose: 762.8, 12753.2, 2819.0, placebo 556.6 or lower | record H1 (555.0, 556.6, 443.8, 503.6, 527.0) | confirmed | none |
| HOST prose: "At least 82.4% were seropositive before vaccination, so this is a boost" | PMC8828160 line 149 | corrected: up to 17.6% may have been seronegative, so the claim holds for most participants, not all | "so for most this is a boost" |
| HOST prose: 57.7%, 71.4%, 23.1%, 56.0%; placebo medians near baseline; 100% in at most 16 people; phase 1/2 direction | PMC8828160 lines 149, 154, 164, Table 1; PMC4327150 | confirmed | none |
| HOST prose: recall paragraph (55.1% after dose 1; ratio 2.04 vs 0.56) | PMC8828160 lines 174, 207; PMC10688978 line 45 | confirmed | none |
| PATHOGEN prose: efficacy cohort definition; 52 and 73; 172 cases, 95.6, 20 hospitalized; 9.1 context; prophylaxis paragraph | label line 1413; PMC8828160 line 105; PMC9669262; records P5, C1, P6 | confirmed | none |
| PATHOGEN table rows P1, P3, P5, P6 | records as above | confirmed | none |
| Specificity signature: counts 1 vs 9 and 3 vs 13 added; fetch-tool items removed from "not different"; [P04-P9] cited for the ZOE-HSCT registry criterion | PMC6618796 line 54; NCT01610414 eligibility (no varicella criterion); P04-P9 limits hold the statement | confirmed; lists kept apart; nothing under "not different" is unreported | none |
| Level and reason (L4, no +D) | PMC7336559 Table 5 title ("as a Correlate of Protection") | confirmed as the section 4 reading; judgement listed below | none |
| Link 1 (L2 supports) | records H2, H1, P1 | confirmed | none |
| Link 2 (L4m inconclusive): 1.037 (0.90 to 1.20); 0.360, 0.364; P = .049; 4 and 14 vs 28 and 75 | PMC7336559 Tables 3 and 5 | confirmed; interval includes no effect, so inconclusive fits | none |
| Link 3 (L4m not reported) | PMC8828160 Methods "Assessments" ("not reported here") | confirmed | none |
| Link 4 (L2 against): 14.2% (9.9 to 19.4), 32 of 226; 60.46% (31.02 to 78.16); 72.35% (54.76 to 83.71) | PMC8828160 lines 159, 188, 189 | numbers confirmed. The row's reason did not say why overlapping efficacy intervals still allow "against", and "antibody response" was looser than the data: B-cell lymphoma GMCs still rose, though by less than 2-fold (line 159) | reason made explicit (lower efficacy limit 31.02% above response upper limit 19.4%) and restricted to a 4-fold response |
| Link 5 (L3 inconclusive): 30.2 (12.7 to 71.7), 68.7 (48.9 to 96.5), 5.9 vs 11.7, 0.22 (0.12 to 0.39) vs 0.61 (0.44 to 0.85) | PMC7336559 Table 4 | confirmed | none |
| Link 6 (L2 supports): 5.41 (3.60 to 8.12), 2.02 (1.53 to 2.67); 32.9 vs 91.9, 63.8% (48.4 to 74.6) | PMC7336559 abstract and Table 2; record P9 | confirmed | none |
| Link 7 (L3 supports): Hata quotes; 7 of 53 vs 19 of 58 | PMID12097537 abstract | confirmed | none |
| Link 8 (L1 against): 92.9% vs 93.3%; 68.17% (55.56 to 77.53) vs 97.2% (93.7 to 99.0) | records H2, C2, P1, C1 | confirmed. CD4 subset is ZOE-50 only, which matches the ZOE-50 efficacy | none |
| Each arm read alone; before and after sentence | records H2, H9, H4, P1, P9, P7, C1, C2 | numbers confirmed. "A vaccine antibody response was not needed" said more than the data, for the reason given under link 4 | "A 4-fold antibody response was not needed ... where 14.2% reached one" |
| Alternative explanations (unblinding, reconstitution, adjuvant, Johnson 2025, prophylaxis) | PMC6618796 line 54; PMC7336559 Table 2; PMC8828160 line 154; PMC12694829 title and line 27 | confirmed | none |
| Contrary bullets (overlap of efficacy intervals; pre-dose-1 titres in opposite directions with overlapping intervals; "precluded a robust analysis"; V212-011 HM and STMc; link 8 authors' statement; Gilbert "did not predict VE"; Hall 2026) | PMC8828160 lines 188, 189, 200; PMC7336559 Tables 3 to 5 and Discussion; PMC4215071 Results; PMC6151089 abstract; PMID41167523 | confirmed | none |
| Expert assessment: Marra 2024 pools seven RCTs including ZOE-HSCT and the phase 1/2 trial; "there is no correlate of protection for HZ"; IDSA pages 23 to 24 brentuximab "despite antiviral prophylaxis" | PMC11588208 lines 31, 79, 106, 270, 271; IDSA viral manuscript lines 563 to 592 | confirmed | none |
| Study families, Dictionary, Open questions, Audit trail rows added | snapshots named in each row; manifest entries for PMID30247601, 41348857, 37788096, 12739062, 39041035, 31394276, 31399377 | confirmed | none |
| Reconciliation log items 1 to 27, Not imported (11) and counts (8 fact, 27 coverage, 3 judgement) | line locators spot-checked: PMC7336559 lines 69, 78, 145 to 147, 179 to 181, 187, 203; PMC8828160 lines 64, 105, 149, 154, 159, 174, 188 to 193, 207; PMC8827627 lines 112, 126, 147; NCT01229267 line 36; PMID29856344 Findings; PMC12694829 line 40 | confirmed; counts match the table | none |

## Consistency

| Check | Result | Fix |
|---|---|---|
| Every Bottom line number carries an observation ID and equals its record | Yes, all 29 numeric values (9 HOST, 11 PATHOGEN, 9 INTEGRATION) | none |
| Front-matter linkage, Bottom line level and "Level and reason" agree | L4 in all three | none |
| link_summary matches link-table rows | Its three items match rows 1, 2 and 3 in Kind, Finding, measurement, event and family | none |
| Each Kind fits its definition | Rows 1, 4, 6 L2 (one family, group level); 2 L4m (Table 5 titled a correlate-of-protection analysis); 3 L4m planned, unreported; 5, 7 L3; 8 L1. Rows 5 and 7 rest on the measurement coming before the event, which is only implied (see concerns) | none |
| Each Finding fits its numbers | Row 2: interval includes no effect, inconclusive. Row 5: overlapping 90% intervals, no model, inconclusive. Row 4: "against" with overlapping efficacy intervals did not say why | link 4 reason made explicit |
| Specificity signature keeps three lists apart; nothing "not different" is really unreported | Yes. The fetch-tool prophylaxis item was already removed | none |
| Internal contradiction between sections | Study families called V212-001 the "only family with a reported analysis of responses against later zoster", but link 7 (Hata 2002) and P04-H11 also relate a response to zoster or reactivation | reworded to "the only family with a correlate-of-protection model of responses against later zoster in autologous transplant recipients" |
| Status, sections and order | machine-verified; every section of METHOD section 5 is present and in order; Specificity signature under PATHOGEN; Reconciliation log last | none |
| Validator | `problems: 0`; P04 25 records, 25 cited, quotes exact; verification corrected 9, confirmed 14, unverifiable 2 | none |

Owner reading of the Bottom line and INTEGRATION (step 4). Fixed: (1) "The one formal correlate model" read as if no other model exists anywhere; now limited to autologous transplant recipients. (2) "A vaccine antibody response was not needed" could be read as "antibody is not needed"; the data show only that a 4-fold response was not needed, and lymphoma GMCs still rose. Not changed, listed: (3) the HOST bullet sets 67.1% (according-to-protocol sub-cohort, figure printed only in secondary sources) beside 14.2% (efficacy cohort); both cohorts are named, but a reader may compare them as like with like. (4) "L4" in the INTEGRATION heading may read as strong evidence, but the index vaccine has only L2 evidence and the one L4m test is inconclusive. "Level and reason" says this; the Bottom line does not. (5) The V212-001 model is called inconclusive even though its HR interval per log unit (0.90 to 1.20) is fairly narrow. The reason is which titres entered the model. The sentence gives the count of 4, but not that most covariate values may date from before the last dose.

## Remaining concerns

- **Measurement before the event in links 5 and 7.** Boeckh 2020 groups people by "confirmed HZ during the trial". The text says "subsequently developed HZ", but no case is dated against the visit about 28 days after dose 4. Hata 2002 is read as an abstract only. L3 requires the measurement to come before the event. Both rows say so in part. Left as a judgement for the human adjudicator.
- **Finding of link 7.** It is "supports" on an abstract with no interval, event count or model. "Inconclusive" is defensible. Left as judgement.
- **Finding of link 8.** "Against" rests on a cross-trial contrast with different age, follow-up and baseline risk. The adjudicator already lists this.
- **Front-matter level L4.** It depends on how "setting" and "formal" are read, as the adjudicator states. Not changed.
- **67.1% as a sub-cohort figure.** Dagnew 2021 says "entire study population". That its humoral ATP cohort was the auto-HSCT subset (line 93), and the width of Marra's interval, support reading it as 55 of 82. The figure is not printed in the primary report.
- **"0.0% of placebo recipients" in the Bottom line.** It comes from "0.0% across underlying diseases at 1 M post-dose 2" (Stadtmauer 2021) and Marra's 0% (0.0 to 8.6). The age-cohort sentence says "20.0% or lower across age cohorts and time points". The two agree only if the 0.0% holds for the whole cell-mediated sub-cohort at 1 month, which the text implies but does not state.
- **Fetch-tool numbers.** P04-P3, P04-P4 and P04-P6 still carry numbers seen only through a fetch tool, marked unverified. The JAMA PDF checks in Open questions remain for a person.
