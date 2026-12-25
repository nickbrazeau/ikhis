# P04 source audit

Audited 2026-12-24 (UTC) against the cached snapshots. The draft had 18 records; the audit added 1 (P04-H8), so 19 records are final. Verdicts: 11 confirmed, 6 corrected (all minor), 0 disputed, 2 unverifiable. No number was wrong in a snapshot. The main problem is provenance. The drafter read the ZOE-HSCT article (Bastidas 2019, JAMA) through a fetch tool, and PMC releases only its front matter. A retry through the allowed APIs gave the same result. Every number seen only on that journal page is now marked unverified: the all-vaccinated IRR of 0.36, the 2 and 12 exclusion split, the hospitalization hazard ratio of 0.15, all antiviral prophylaxis strata and IRRs, person-years, and the "not powered" and "no serology" statements. Two numbers were re-anchored to snapshots. The one-decimal rates 30.0 and 94.3 are in the Shingrix label, Table 8. The bottom-line all-ages T-cell response rate of 93% can be derived from the age-group rates in Stadtmauer 2021 and is now labelled as derived. One traceability fault was fixed: V212-011 results (solid tumour and haematological malignancy, a different trial) were cited under the V212-001 record P04-H6. They now have their own record, P04-H8. A sibling result in P04-H6, the treatment-by-response interaction P = .049, was added to the Bottom line and the table, because it qualifies the claim that adjusting for antibody "did not change the vaccine effect".

## Records

| Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note |
|---|---|---|---|---|
| P04-P1 | corrected (minor) | PMC6618796 fulltext.txt line 54 (abstract: 49 and 135, 30 and 94, IRR 0.32, 0.22 to 0.44); NCT01610414 record.txt lines 75 to 83 (870, 851, 49, 135, VE 68.17, 55.56 to 77.53); label URL_6dbdf14ab061 lines 1409 to 1456 (Table 8: 30.0, 94.3; 68.2, 55.5 to 77.6; censoring footnote) | Access "Table 2 full text via WebFetch" -> label Table 8; locator adds label Table 8; person-years 1633.1 and 1431.9 marked unverified (fetch-tool text); case confirmation "PCR or, if not possible, by a blinded committee" -> registry wording "either by PCR or by the HZ Ascertainment Committee"; minimization "6 factors" marked unverified; "no pretransplant serology" and "beyond the second year" marked unverified | Label and registry give slightly different VE intervals (55.5 to 77.6 vs 55.56 to 77.53). Both are in limits. Not disputed: second decimal of a secondary expression; see flags |
| P04-P2 | confirmed | Label lines 1408 to 1409 (83.7%, 16.3%, median 21 months, range 0 to 49.4) | none | |
| P04-P3 | unverifiable (exclusion split and all-vaccinated IRR only via fetch tool) | Verifiable parts: PMC6618796 line 44 (922, 924) and line 54 (1846, 1735, 1366); PMC8828160 line 105 (1721; 870, 851); PMC9669262 line 121 (172 cases, 95.6); NCT01610414 lines 5, 261, 268 to 269 (1877; 932, 933, 3; deaths 118 and 124) | Result split into verified and unverified parts; access and locator rewritten; quote kept but marked in limits as fetch-tool text | The quote is not in any snapshot (validator: QUOTE missing). Per-arm second doses 873 and 862, completion 694 and 672, vaccine-arm 70 cases, 34.7, IRR 0.36 (0.27 to 0.48), VE 63.7% are not in any snapshot |
| P04-P4 | corrected (minor) | PMC6618796 line 54 (1 vs 9, IRR 0.1, 0.00 to 0.78; 3 vs 13, 0.22, 0.04 to 0.81; 892.0 vs 6275.0, HR 0.62, 0.42 to 0.89); NCT01610414 lines 85 to 110; label line 1496 | IRR 0.11 -> 0.1 (abstract; 0.11 only in fetch-tool text); rates per 1000 person-years and hospitalization HR 0.15 (0.03 to 0.68) marked unverified; access adds label; label PHN VE 89.3% (22.5 to 99.8) added to uncertainty | Hospitalization cannot be verified here |
| P04-P5 | corrected (minor) | PMC9669262 lines 21, 121 (95.6, 84.9, 99.3, 172), Table 2 lines 152, 169 (29, 16.9%; 160, 93.0%), Table 3 line 196 (167, 97.1%), line 202 (Twenty hospitalized), line 240 and Table 6 line 246 (30 days, 22 to 36; 21.8%; 64 censored) | n: "the count of the total vaccinated cohort, 924 placebo recipients" -> Curran does not name the cohort; 172 exceeds the 135 mTVC cases (reviewer's reading) | The TVC attribution rested on fetch-tool text |
| P04-P6 | unverifiable (prophylaxis strata and IRRs only via fetch tool) | Only the eligibility rule: NCT01610414 line 29. Stadtmauer 2021 line 211 restates "similar" efficacy with none and up to 60 days, no numbers | Limits rewritten; quote kept but marked as fetch-tool text | Validator: QUOTE missing. All counts, percentages, means, medians and IRRs need the article PDF |
| P04-P7 | confirmed | PMC8828160 Table 2 lines 188 to 193; Results line 182 | none | |
| P04-P8 | confirmed | NCT01610414 lines 268 to 269, 378 to 473 (serious events, infections), 645 to 654 (other events, 5% threshold, no infection term) | none | |
| P04-P9 | corrected (minor) | PMID29856344 abstract (42 of 538, 32·9; 113 of 535, 91·9; 63·8%, 48·4 to 74·6; 249 and 220 discontinued; 51 excluded); NCT01229267 lines 26, 36, 61 to 99 | Population adds the broader registry inclusion criterion (varicella, antibodies or long residence in an endemic country); limits: "Entry required prior varicella or seropositivity, which ZOE-HSCT did not record" -> ZOE-HSCT had no such registry criterion | "did not record" rested on fetch-tool text |
| P04-P10 | confirmed | PMID12097537 abstract, Results | none | |
| P04-C1 | confirmed | PMID25916341 abstract, Results; label line 1041 (Study 1 excluded immunocompromised) | none | |
| P04-H1 | confirmed | NCT01610414 lines 112 to 123 | none | Month mapping is supported by Stadtmauer line 149 (12523.4 and 12861.3 at 1 M post-dose two). The inferred 38 evaluable at 24 months reproduces 3 of 13 and 14 of 25 (exact intervals, recomputed) |
| P04-H2 | corrected (minor) | PMC8828160 line 154 (rates, medians, IQRs), line 174 (19.1, 55.1, 69.0, 79.6), Table 1 lines 120 to 121 (20 and 39), line 57 (sub-cohort centres), line 200 (CD4 count caveat) | All-ages 93% and 71% relabelled from "journal page via WebFetch" to derived: 39 of 42 and 17 of 24, from 14 of 14, 25 of 28, 7 of 7, 10 of 17 (Clopper-Pearson recomputed); access and locator drop the journal page | |
| P04-H3 | confirmed | PMC8828160 line 105 (quote), lines 78, 85, 87, 89, Table 1 | none | |
| P04-H4 | confirmed | PMC8828160 lines 159, 164, 213; Table 1 lines 131 to 133 | none | 24-month NHBCL denominator 7 recomputed (5 of 7) |
| P04-H5 | confirmed | PMC7336559 Table 1 lines 99 to 102, Table 2 lines 120 to 123, line 114 (quote), line 203 (37 of 188, 39 of 182) | none | |
| P04-H6 | corrected (minor) | PMC7336559 Table 3 lines 145 to 147, Table 4 lines 161 to 163, Table 5 lines 179 to 181 and footnotes b and d, lines 76 to 78, 203 | Timing adds that the Cox model used titre as a time-varying covariate (footnote d); V212-011 results moved from limits to new record P04-H8; limits add interaction P = .049 | |
| P04-H7 | confirmed | PMID12097537 abstract, Results | none | |
| P04-H8 | confirmed (new record) | PMC7336559 Table 5 lines 184 to 186; Table 4 lines 166, 170; line 60 (HM arm stopped for futility); line 199 | Added. Study family V212-011 (NCT01254630) | The numbers were in the draft prose under P04-H6 |

## Prose and table fixes

| Where | Before | After | Why |
|---|---|---|---|
| Bottom line, HOST | "vaccination raised anti-gE antibody from 762.8 to 12753.2 mIU/mL" | geometric mean concentration in the humoral sub-cohort, before vaccination to 1 month after dose 2, with placebo 555.0 and 443.8 | Quantity, population and time point were not named |
| Bottom line, HOST | "93% of tested vaccine recipients had a gE-specific CD4 T-cell response" | 100% (18 to 49) and 89.3% (50 or older), about 39 of 42 (93%) by the reviewer's arithmetic | 93% is not printed in any snapshot |
| Bottom line, HOST | "T cells were measured in 114 of 1846" | "T-cell results were analysed for 114 of 1846" | 114 is the according-to-protocol cohort at 1 month after dose 2, not everyone sampled |
| Bottom line, PATHOGEN | "found 32.9 vs 91.9" | adds "per 1000 person-years (efficacy 63.8%, 95% CI 48.4 to 74.6)" | Unit missing |
| Bottom line, INTEGRATION | "titre did not predict zoster (HR 1.037) and did not change the vaccine effect (HR 0.360 and 0.364)" | log titre not associated (HR 1.037, 0.90 to 1.20); vaccine HR 0.360 without and 0.364 with adjustment, although interaction P = .049 | Interval added; a sibling qualifies "did not change" |
| HOST prose, para 1 | "later only in sub-cohorts ... 158 people for antibody and 114 of those for T cells" | the according-to-protocol cohorts at 1 month after dose 2 held 158 and 114 | 158 and 114 are analysis cohorts, not sub-cohort sizes |
| HOST prose, para 2 and 3 | "Anti-gE concentration"; "fold rise was 2.02"; "fell to 0.34 of the pre-transplant value" | geometric mean; "about 28 days after the last dose the estimated fold rise"; "estimated ... value before dose 1, which preceded the transplant" | Quantity and time point |
| H2 table row | "all ages 93% and 71%"; "Bastidas 2019, Results"; "full text via WebFetch" | "39 of 42 (93%) and 17 of 24 (71%), derived by the reviewer"; Stadtmauer only; "all-ages rates derived" | Provenance |
| H6 table row | no interaction; "Marker about 28 days" | adds interaction P = .049 and the time-varying covariate | Sibling; model description |
| HOST table | no V212-011 row | new P04-H8 row | Different population had no record |
| PATHOGEN prose, para 1 | "left out 111 ..., 2 ... and 12 ... [P04-P3]"; "failing that, by a blinded committee" | 125 left out, 111 for no second dose (by subtraction), split of 2 and 12 unverified (fetch-tool text); "by a Clinical Evaluation Committee" | Fetch-only numbers; the snapshots do not say "if not possible" or "blinded" |
| PATHOGEN prose, para 2 | "In all 1846 vaccinated the IRR was 0.36"; "The hazard ratio for hospitalization was 0.15 ... not powered" | both marked unverified (fetch-tool text) | Fetch-only |
| PATHOGEN prose, para 4 | prophylaxis 52.2%, 50.1%, IRR 0.27, 0.28 stated as findings | marked unverified (fetch-tool text); adds that Stadtmauer says only "similar" | Fetch-only |
| P1, P3, P4, P6 table rows | locators and access citing WebFetch; IRR 0.11 | label Table 8; verified and unverified parts separated; IRR 0.1 | Provenance; abstract value |
| Specificity signature | hospitalizations listed as reduced; >60 days as not different; "collected no pre-transplant VZV serology" | each marked unverified (fetch-tool text); registry fact kept: no varicella or serology entry criterion | Fetch-only |
| INTEGRATION, level and reason | "spot counts were 30.2 ... and 68.7 ..., with overlapping intervals" | geometric mean counts per 10^6 cells in 11 and 91 people, overlapping 90% intervals | Unit, n and interval level |
| INTEGRATION, alternative (3) | prophylaxis "differed slightly between arms" | "by fetch-tool text only (unverified)" | Forced by P04-P6 verdict |
| Contrary evidence | "(label section 14.4)"; V212-011 HRs cited as [P04-H6] | label section named by heading; V212-011 cited as [P04-H8] with intervals; new bullet on interaction P = .049 [P04-H6] | Validator read "14.4" as a result; study family; sibling |
| Study families, V212-011 | "No observation record" | "(P04-H8)"; its own family | New record |
| Dictionary, confirmed herpes zoster | "PCR or, if not possible, by a blinded committee" | registry wording | Fetch-only wording |
| Open questions; Audit trail sources | P1 rates "read through a fetch tool"; Bastidas used for "H2 all-ages rates"; label used for P2 only | person-years only; retry noted; label also for P1 and P4; Boeckh also for H8 | Provenance |

## Sibling results

| Obs | Siblings in the source | Basis for the one reported | Changes the reading? |
|---|---|---|---|
| P04-H1 | Registry: Month 1 1844.2 vs 556.6; Month 13 3183.8 vs 503.6; Month 25 2819.0 vs 527.0. Stadtmauer by age: GMC 12523.4 and 12861.3 at 1 M post-dose two, 1492.5 and 4025.0 at 24 M; humoral response rate 57.7% (36.9 to 76.6) and 71.4% (57.8 to 82.7) at 1 M, 23.1% (5.0 to 53.8) and 56.0% (34.9 to 75.6) at 24 M; placebo 22.2% or lower | Drafter's choice: peak (Month 2) against Month 0 of a registry secondary outcome | Partly. The GMC rise is large, but only 57.7% and 71.4% met the 4-fold response definition, and 23.1% of 18 to 49 year olds at 24 months. Month 25 is already in the prose. Not added as a record; flagged |
| P04-H2 | 24-month rates 100% (59.0 to 100) and 58.8% (32.9 to 81.6); medians at each time; placebo 20.0% or lower; by disease 87.5% (myeloma) to 100% at 1 M, 69.2% and 71.4% at 24 M (P04-H4) | Protocol-defined age subgroups are the only printed rates; the all-ages figure is derived | No. The 24-month decline is in the table |
| P04-H3 | None. Cohort sizes only (1846, 1721, 158, 114) | Only report of the analysis populations | No |
| P04-P1 | Label age strata: 18 to 49, 9 of 213 vs 29 of 212, 21.5 vs 76.0, VE 71.8% (38.7 to 88.3); 50 or older, 40 of 657 vs 106 of 639, 33.0 vs 100.9, VE 67.3% (52.6 to 77.9). Disease subgroups in P04-P7. All-vaccinated IRR 0.36 only in fetch-tool text (P04-P3). Label VE 68.2 (55.5 to 77.6) vs registry 68.17 (55.56 to 77.53) | Prespecified primary end point in the prespecified efficacy cohort | No |
| P04-P9 | Registry, per 1000 person-years: postherpetic neuralgia 2.349 vs 14.636, VE 0.837 (0.446 to 0.952); complications 9.397 vs 35.777, VE 0.735 (0.498 to 0.860); moderate to severe pain 14.878 vs 49.601, VE 0.695 (0.490 to 0.818). High-antigen lot excluded from efficacy | Prespecified primary end point; only efficacy result in the abstract | No |
| P04-H6 | Treatment-by-response interaction P = .049 (Table 5 footnote b). Antibody GMFR 1.62 (n = 4) vs 2.15 (n = 97) and cellular GMFR 1.34 (n = 9) vs 3.19 (n = 89) by later zoster. Placebo 108.0 vs 105.4 and 5.9 vs 11.7. Same model in V212-011 (P04-H8) | Only formal model in transplant recipients; exploratory; authors say numbers "precluded a robust analysis" | Yes, partly. The interaction qualifies "did not change the vaccine effect". Added to the Bottom line, the H6 table row and Contrary evidence. V212-011 results now have record P04-H8 |

## Draft-claim table check

All four rows in the Audit trail are marked confirmed, and each is supported by the locator it gives.

1. Confirmed herpes zoster as the event. The abstract sentence "The primary end point was occurrence of confirmed herpes zoster cases." is verbatim (PMC6618796 line 49). The registry primary outcome (line 14) gives PCR or the HZ Ascertainment Committee. The label split is at line 1409.
2. Vaccination randomized within a transplant population. Registry eligibility (line 29) and arms; abstract Design (line 39). Supported.
3. Overlapping but differently defined populations. Stadtmauer line 105, Table 1, and Methods lines 87 and 89. Supported.
4. The correlate assessment is "not reported here". Both quoted phrases are verbatim at Stadtmauer lines 78 and 87. Supported.

The Expert assessment quotes were checked against the IDSA viral manuscript (idsa-immunomod-viral-paper-12.22.2026.txt). Pages 8, 12, 13 and 36 carry the quoted words. On page 36 the text has a line-break hyphen ("cell- mediated"). Reference 31 (Marra 2024) is on page 78. The manuscript does not cite Bastidas, Winston, Hata or the V212 or ZOE trial names.

## Cannot be verified here

| Obs | What a person needs to open |
|---|---|
| P04-P3 | Bastidas 2019 (JAMA) PDF: Results "Study Population", Figure 1 and its footnote, and Table 2 total vaccinated cohort rows. These hold the 2 and 12 exclusions, per-arm second doses and completion, vaccine-arm 70 cases, 34.7 per 1000 person-years, IRR 0.36 (0.27 to 0.48), VE 63.7% (51.8 to 72.9) |
| P04-P6 | Bastidas 2019 PDF: Table 1 row "Actual duration of antiviral prophylaxis" with footnotes; Results "Exploratory and Post Hoc End Points"; Supplement eTable 4 (more than 60 days) |
| P04-P4 (part) | Bastidas 2019 PDF: Results, hospitalization rates and HR 0.15 (0.03 to 0.68); rates per 1000 person-years for neuralgia and complications; the Limitations sentence on power |
| P04-P1 (part) | Bastidas 2019 PDF, Table 2: person-years 1633.1 and 1431.9 |

## Flags for the adjudicator

1. The front-matter linkage L4 rests on P04-H6: one exploratory Cox model. The authors say the small number eligible "precluded a robust analysis". The treatment-by-response interaction was P = .049. The INTEGRATION sentence "adjusting for it left the vaccine effect unchanged" is numerically true (0.360 and 0.364) but does not mention the interaction. I added the interaction to the Bottom line and Contrary evidence and did not change the INTEGRATION reasoning.
2. The registry (68.17%, 55.56 to 77.53) and the label (68.2%, 55.5 to 77.6) give different intervals for the ZOE-HSCT primary vaccine efficacy, and no stated reason explains it. I kept P04-P1 as corrected, not disputed, because the difference is in the second decimal and the bottom-line IRR and rates agree across abstract, registry and label. A strict reading of the rule would make it disputed.
3. Arm of P04-H6 and P04-H8. They relate a host measurement to naturally acquired later zoster. METHOD section 1 could read them as HOST, PATHOGEN or a link row. They stay HOST as drafted.
4. For bottom_line_abstract_only I counted P04-P1 and P04-P9. In each case the article was read only as an abstract, but the bottom-line numbers are also in the registry record (and, for P1, the label).
5. The P04-H1 sibling: only 57.7% and 71.4% of vaccine recipients by age group met the 4-fold humoral response definition at 1 month. That is close to the 69.6% floor used to contrast B-cell lymphoma. The HOST-alone sentence "antibody responses except in B-cell lymphoma" may read too strongly.
6. The cellular readout's L3 rests on P04-H6 descriptive counts (11 later cases) and on the Hata 2002 abstract (P04-H7). The model, risk set and timing of the stimulation index cannot be seen there.
7. Curran 2022 does not name the cohort behind its 172 placebo cases and 95.6 per 1000 person-years. The PATHOGEN-alone range "91.9 to 95.6" mixes this unnamed cohort with V212-001's efficacy population.
8. Much of the draft's ZOE-HSCT detail came from a journal page read through WebFetch. A person with the JAMA PDF should check the four rows above before human adjudication.
9. Validator: P04 shows no untraced prose sentences. Two quotes are reported missing, P04-P3 and P04-P6. Both came through the fetch tool and are explained above. The final run reports "problems: 0".
