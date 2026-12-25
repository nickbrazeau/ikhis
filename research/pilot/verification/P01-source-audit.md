# P01 source audit

Audit date 2026-12-24 (UTC). I checked 16 records. Eleven are confirmed, four are corrected (all minor) and one is disputed. None is unverifiable and no records were added. Every value, interval and quote was found at its stated place in a snapshot. The main finding is about P01-H2, the only randomized count contrast. The restatement compares "filgrastim-treated vs observed for 4 months". It does not say whether the treated group is the immediate arm over the same 4 months or all 120 treated patients, including the observation arm after crossover. The Bottom line had presented it as a clean randomized contrast. The second finding is that the Bottom line overstated two things. It attached P < .05 to antibiotic time, which the abstract does not do. It also said a poor count response "preceded" sepsis deaths, but the source does not establish that order. Both are reworded.

## Records

| Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note |
|---|---|---|---|---|
| P01-H1 | confirmed | PMID8490166/abstract.txt, abstract sentences 5 and 6; 90% of 120 in URL_8c6b3babbb01 supplement p.28, line 2894 | None | The abstract is the only route; the PMC4120868 body is withheld |
| P01-H2 | disputed (filgrastim group may be randomized arm or all treated) | URL_8c6b3babbb01/520_2017_3854_MOESM1_ESM.pdf.txt, Online Resource 8, p.28, lines 2867 to 2892; arm sizes and doses on p.11 and p.12, lines 823 to 867 | design, timing: "randomized between-group contrast; the 4-month randomized period" -> contrast as worded in the source, with the filgrastim window not stated. uncertainty: ">16-fold ... do not describe the same quantity or one is misprinted" -> ">16-fold" does not conflict with a ratio of about 29. limits: both readings added | The values 6.10 (0.03 to 19.44) vs 0.21 (0.00 to 1.55), P ≤ 0.001 are exact. The dispute is which population sits in the filgrastim group |
| P01-H3 | confirmed | URL_e22f803a1d43 label text, section 14.5, lines 451 to 461 and 468 | None | Primary ("main") efficacy endpoint of Study 7 |
| P01-H4 | confirmed | PMID8490166/abstract.txt sentence 7; PMC5380401/fulltext.txt line 72 (Treatment) | None | |
| P01-H5 | confirmed | PMC9278291/fulltext.txt Table 3, lines 139 to 166; enrollment line 82 | None | All 6 before medians, 6 after medians, 6 doses and 6 durations checked |
| P01-H6 | confirmed | PMID1704852/abstract.txt | None | |
| P01-H7 | corrected (uncertainty, limits) MINOR | PMC4484407/fulltext.txt line 31 (Results); Table 2 footnote line 159; line 23 | uncertainty: added ANC vs idiopathic neutropenia, 0.45 × 10^9/L, P > 0.05. limits: added that the Table 2 footnote says 15 of 23 SCN patients were on G-CSF, while the text says 14 of the 15 previously diagnosed | The quote and the main values are exact |
| P01-P1 | confirmed | PMID8490166/abstract.txt sentence 8 | None | P < .05 attaches to "infection-related events", not to antibiotic time (see prose fixes) |
| P01-P2 | corrected (timing) MINOR | Label section 14.5, lines 462 to 468 | "The 4-month randomized period" -> "Comparison between patients randomized to 4 months of observation and patients receiving filgrastim; window for the filgrastim group not stated" | The label compares "patients receiving NEUPOGEN", not "the immediate arm" |
| P01-P3 | corrected (comparator, limits) MINOR | Label section 6.1, line 317 | comparator: "(the 4-month observation period)" -> as the label words it, "patients receiving no NEUPOGEN", period not stated. limits: Dale 2018 supplement p.28 calls the trial AEs exposure-adjusted, after vs before filgrastim | |
| P01-P4 | confirmed | PMID34340247/abstract.txt | None | Derived rates 302/1913 = 0.158, 957/1913 = 0.500, 754/1913 = 0.394 per person-year, correctly labelled as derived |
| P01-P5 | confirmed | PMC5777346/fulltext.txt, paragraph "Figure 1A summarizes data for 356 patients"; case definition in paragraph 2 | None | Counts are episodes. The text gives no person-time and no hazard ratio |
| P01-P6 | corrected (timing, uncertainty, limits) MINOR | PMC2906693/fulltext.txt, Methods (time scale, Cox from month 6) and Results paragraphs 1 to 4; Figure 2 legend | timing: "Follow-up from month 6 onward" was stated for all analyses -> applies to the Cox models only; time scale is years on G-CSF; the two-group start is not stated. uncertainty: Rosenberg 2006 sibling added. limits: the text and the Figure 2 legend define the groups slightly differently | 18% (7 to 28), 5% (0 to 12), 0.81%/yr (0.56 to 1.16), 10% (6 to 14), 1.25 (1.00 to 1.56), P = 0.053 and 0.039 are all exact |
| P01-P7 | confirmed | PMC9278291/fulltext.txt line 182; Table 6 line 251; Table 1 footnote line 97 | None | Derived 36/16 213 = 2.2 per 1000 patient-years is correct |
| P01-P8 | confirmed | PMID15642668/abstract.txt, Results | None | |
| P01-P9 | confirmed | PMC3223588/fulltext.txt line 112; Tables I to III, lines 92 to 144; definitions line 53 | None | ANC values 0.9, 0.5, 0.2, 1.5 and 5.7 for the 5 patients with periodontitis are checked against Table I |

## Prose and table fixes

| Where | Before | After | Why |
|---|---|---|---|
| Bottom line, HOST | "6.10 × 10^9 cells/L with filgrastim and 0.21 ... (P ≤ 0.001, secondary restatement)" | "in 'filgrastim-treated' patients ... whether the treated group is the randomized arm alone is not stated" | P01-H2 disputed |
| Bottom line, HOST | "108 patients had a median count" | "108 of the 120 treated patients" | Denominator from the same abstract sentence pair |
| Bottom line, PATHOGEN | "about 50% fewer infection-related events and almost 70% less antibiotic time with filgrastim (P < .05, abstract only)" | P < .05 attached to infection-related events only | The abstract puts the P value on "Infection-related events were significantly decreased" |
| Bottom line, PATHOGEN | "Untreated French patients ... had 302 severe infections in 1913 person-years" | "French patients ... had 302 severe infectious events in 1913 person-years without G-CSF" | The person-time is the period without G-CSF, not a group of untreated patients; the counts are events |
| Bottom line, PATHOGEN | "concentrated in untreated patients" | "in patients not receiving G-CSF" | Source wording (P01-P8) |
| Bottom line, INTEGRATION | "a poor early count response despite a high dose preceded more sepsis deaths (18% versus 5% at 15 years, intervals overlapping)" | "patients with a poor count response over months 6 to 18 despite a high dose had more sepsis deaths than good responders on a lower dose (18% versus 5% at 15 years on G-CSF, intervals overlapping, no test reported)" | The record does not establish that the count window closed before the deaths, and the comparator was missing |
| HOST prose | "...with the median counts quoted above [P01-H2]" | adds "it does not say whether the treated group includes the observation arm after crossover" | P01-H2 |
| HOST prose and H7 row | ANC 1.05 vs 0.25 | adds "against idiopathic neutropenia, 0.45 × 10^9/L, not significant" | Sibling in the same sentence of the source |
| H2 table row | "between-group contrast"; "4-month period"; ">16-fold ... ratio about 29" | marked disputed; filgrastim window not stated; ratio "does not conflict" | P01-H2 |
| PATHOGEN prose | "antibiotic time by almost 70% (P < .05)" | P value attached to infection-related events; "no P value given for antibiotic time" | Abstract wording |
| PATHOGEN prose | "Each was lower" | "The incidence of each was lower" | Label wording: "The incidence for each of these 5 clinical parameters was lower" |
| PATHOGEN prose | "fungal infections made up 1% of documented episodes" | "in the abstract's list of pathogens from microbiologically documented episodes, fungal infections 'accounted for 1%'" | The abstract does not give the denominator for the 1% |
| PATHOGEN prose | "18 severe infections" | "18 episodes of severe infection" | Unit is episodes |
| PATHOGEN prose | "sepsis death occurred at 0.81% per year and reached 10% at 15 years" | "the annual hazard of sepsis death was 0.81% and its cumulative incidence reached 10% at 15 years on G-CSF" | A hazard and a cumulative incidence are different quantities |
| P1, P2, P3, P6 table rows | see entry | P value scope; comparator and window wording; "no test reported" and an unclear start of follow-up | Records corrected |
| Specificity signature | "accounted for 1%" in untreated ELANE-related neutropenia | "of pathogens ... in a report whose event counts are for time without G-CSF" | Same as above |
| Expert assessment, IDSA introduction row 3 | locator "p.9 to p.10" | "p.9" | The whole quote is on page 9 (introduction .txt, lines 302 to 306) |
| Expert assessment, IDSA fungal row | "fungal infections were 1% of documented episodes" | "'accounted for 1%' in the abstract's pathogen list" | Same as above |
| Expert assessment, Fioredda row | "double-counting", "re-analyses" | "double‐counting", "re‐analyses" (U+2010 as in the source) | Verbatim characters |
| Open questions | Dale 1993 Table 2 and Rosenberg rows | added the H2 population question; added that the 2006 abstract gives the less-responsive group as 29% of SCN patients | |
| Audit trail, claim 6 | confirmed | confirmed, with the note that the groups compared are disputed (P01-H2) | |

The validator still lists one sentence with no observation ID: "The earlier draft's medians of 0.20 and 0.50 events per month are unverified (draft claim)." It is kept on purpose, as METHOD rule 2 requires. No snapshot contains these numbers. The validator reports 0 problems and finds all 16 P01 quotes verbatim.

## Sibling results

| Obs | Siblings in the source | Basis for the one reported | Changes the reading? |
|---|---|---|---|
| P01-H2 | Same cell: ">16-fold increase in ANC for filgrastim-treated vs untreated pts, P ≤ 0.001"; "90% of 120 filgrastim-treated pts achieved ANC of 1.5x109 cells/L" | The only numerical between-group count result in any snapshot. Drafter's choice | No new record needed. But which population the treated median describes is unsettled, so the contrast may not be randomized (flag 1) |
| P01-H1 | Label: 112 of 123 complete or partial responders (P01-H3, a different response definition and denominator); supplement: 90% of 120 | The only count result in the abstract | No |
| P01-H4 | Dale and Bolyard 2017 review: significant increases in post-mitotic marrow neutrophils, in the post-mitotic to mitotic ratio and in the myeloid to erythroid ratio, with no numbers | The only marrow statement in the abstract | No |
| P01-P1 | Supplement p.28: "~50% reductions ... P < 0.05", "~70% reduction in duration of antibiotic use" with no P value; low median incidence and duration of hospitalization, no contrast; survival NR. Label: 5 parameters lower in each of 3 diagnoses (P01-P2) | The only clinical result in the abstract | No. It does confirm that the P value covers only the infection-related events |
| P01-P4 | Same abstract: 957 mild and 754 oral events; risk factors (ANC < 200/mm3, lymphocytes > 3000/mm3, subtype, p.Gly214Arg, first year of life) with no estimates; G-CSF gave "lower ratios" of events per period, less protective above 10 µg/kg/day; permanent consequences in 33% | Drafter's choice (severe events) | No |
| P01-P6 | Same paper: MDS/AML 15% (4 to 25) vs 34% (21 to 47) in the same groups; whole cohort MDS/AML 22% at 15 years; earlier dose P = 0.039. Rosenberg 2006 abstract (same cohort, shorter follow-up): sepsis death 14% vs 4% at 10 years, less-responsive group 29% of SCN patients, 0.9% per year and 8% at 10 years. The two intermediate groups are not reported in either | The paper's own two-group comparison. It is not prespecified as primary: the paper's focus is MDS/AML | No. The direction and size agree across both reports. Now recorded in the P01-P6 uncertainty field |
| P01-P8 | Same abstract: 13 MDS/AL cases; cumulative MDS/AL 2.7% at 10 years and 8.1% at 20 years. No person-time on or off G-CSF | The only infection result in the abstract | No |
| P01-H6 | Same abstract: spontaneous motility decreased in one patient; abnormal nuclear morphology; monocyte oxidant production not limited | The only quantified result | No |
| P01-H7 | Same paragraph: ANC vs idiopathic neutropenia 0.45 × 10^9/L, P > 0.05. ELISA: SCN 0 ng/ml vs AIN 505 and IN 415, P < 0.001. Before and after transplant: 0% to 68%. G-CSF-refractory SCN had ANC < 0.2 | Drafter's choice (immunoblot) | No. The ANC sibling is now in the record and the entry |
| P01-P9 | Same paper: genotype vs periodontitis or edentulism, P = 0.025 (Spearman); ANC did not differ by genotype (P = 0.116); pro-LL-37 and α-defensin did not differ by genotype; the cyclic neutropenia patient was healthy | The headline tally | No |

## Draft-claim table check

| Claim | Entry's verdict | Check |
|---|---|---|
| 1. 123 randomized | confirmed | Supported. Abstract sentences 2 and 3. Label section 6.1, line 312: "123 patients were randomized" |
| 2. 63 and 60 | confirmed | Supported as a secondary restatement. Supplement p.28, lines 2872 to 2874, and p.11, lines 828 to 830 |
| 3. 62 after one withdrawal | unverified | Correct. No snapshot gives 62 |
| 4. 58 later treated | unverified | Correct |
| 5. Five and four months | unverified | Correct. The supplement gives "observed for 4 months" (p.28) and "≤4 months" (p.11). Five months is in no snapshot |
| 6. 6.10 vs 0.21 | confirmed | The values are supported (p.28, lines 2884 to 2886). I added a note that the groups compared are disputed (P01-H2) |
| 7. 0.20 vs 0.50 per month | unverified | Correct. No snapshot contains them |
| 8. Both at P ≤ 0.001 | unverified | Correct. The ANC P ≤ 0.001 is restated. The infection P is "< .05" in both the abstract and the supplement |
| 9. Marrow maturation | confirmed | Supported at abstract level. Table 3 and the paired subset were not checked, as the row says |
| 10. Composite from diaries | unverified | Correct |

## Cannot be verified here

No record is unverifiable. These open items stay with the person who reads the article body:

| Obs | What a person needs to open |
|---|---|
| P01-H2 | Dale 1993, Blood 81:2496, Table 2 and Methods: whether the filgrastim median is the immediate arm over 4 months or all treated patients, and the numbers analysed |
| P01-P1 | Dale 1993, Table 4 and Methods: event definitions, counts, and the P value for antibiotic duration |
| P01-P6 | Rosenberg 2010, Figure 2 (image) and Rosenberg 2006 full text: group sizes, and whether follow-up for the two-group comparison starts after month 18 |
| P01-P5 | Dale 2017 NEJM letter, Figure 1B (image): hazard ratio and person-time |

## Flags for the adjudicator

1. **P01-H2 population.** If "filgrastim-treated" pools the 60 crossover patients, the 6.10 vs 0.21 contrast is not randomized. The INTEGRATION claim that assignment changed the count then rests on the abstract's direction-only statement ("an increase in circulating neutrophils"). I did not change the L2 or L3 reasoning.
2. **INTEGRATION, "The sentence that changes" (After).** It still says "a poor count response at high dose preceded more sepsis deaths". The record does not establish that order. I reworded the Bottom line but left this section alone under my role limits.
3. **The L3 basis (P01-P6).** The groups are defined jointly by dose and count. No test of the difference is reported, and the start of follow-up relative to month 18 is not stated. Whether this meets "measurement taken before the event" in section 4 is a judgement.
4. **Arm classification.** P01-H5 is a before and after registry summary under G-CSF chosen by clinicians. P01-H7 is a cross-sectional comparison between diagnoses. Section 1 defines HOST as a perturbation that investigators imposed, so both may fit better as CONTEXT. I did not change them.
5. **Study families.** Dale 2022 says SCNIR's original cohort is the trial's participants, so DALE1993-SCN-RCT and SCNIR share people. Within SCNIR, Rosenberg 2010 (374 SCN patients, international) and Dale 2022 (US patients only) are overlapping but different populations under one string. In SWEDEN-SCN, Ye 2015 says 15 of its 23 SCN patients were described before (its reference 17), so it likely overlaps Ye 2011.
6. **P01-P3 comparator.** The label compares "NEUPOGEN patients" with "patients receiving no NEUPOGEN". The supplement describes the trial's AE comparison as after versus before filgrastim. The excess of respiratory and urinary infections may therefore reflect a before and after contrast with more treated person-time.
7. **Untraced draft numbers.** The sentence on 0.20 and 0.50 events per month stays, marked unverified (draft claim) under rule 2. The validator lists it.
8. **Donadieu 2011.** That review says the randomized study involved 36 patients (PMC3127744, line 591). Every other source says 123. This is already recorded in the entry. It does not touch any record.
