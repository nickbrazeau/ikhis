# Result ledger

These 24 results come from the 18 specified comparisons. A source may supply more than one result. Linked estimates have only one record when the marker and outcome belong to the same model. A missing analysis adds no empirical result. The local check column reports what can be verified against the private cache with the source option.

[Six questions](QUESTIONS.md) · [Download all fields](evidence.csv) · [Derived checks](arithmetic.csv)

## P01-H2

**Median blood neutrophil count** · 6.10 vs 0.21 ×10⁹/L · P ≤ .001. Ranges 0.03–19.44 vs 0.00–1.55.

| Field | Reading |
| --- | --- |
| Contrast | Immediate treatment vs observation |
| Denominator | 62 of 63 vs 60 of 60 assigned |
| Time | 5 vs 4 months |
| Qualification | Weekly medians contribute. One post-assignment exclusion. Subsequent treatment in 58 controls is a repeat period. |
| Access | online · journal online or indexed, manual review only |
| Study | [DALE1993-SCN-RCT](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/) · Table 2, A and B, Methods |
| Used in | [P01a](QUESTIONS.md#p01) |

## P01-P1

**Median monthly infection-related events** · 0.20 vs 0.50 events per month · P ≤ .001. No contrast interval.

| Field | Reading |
| --- | --- |
| Contrast | Immediate treatment vs observation |
| Denominator | 62 vs 60 people |
| Time | 5 vs 4 months |
| Qualification | Secondary trial outcome. Diaries and records include fever. A ratio of these medians would not estimate an individual risk ratio. |
| Access | online · journal online or indexed, manual review only |
| Study | [DALE1993-SCN-RCT](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/) · Clinical measurements and Table 4, A and B |
| Used in | [P01a](QUESTIONS.md#p01) · [P01c](QUESTIONS.md#p01) |

## P01-P6

**Sepsis death by response subgroup** · 5% vs 18% · 95% CIs 0–12% and 7–28%. No contrast interval.

| Field | Reading |
| --- | --- |
| Contrast | Higher count with lower dose vs lower count with higher dose |
| Denominator | 374 in registry, subgroup sizes unspecified |
| Time | Count over months 6–18, dose at month 6, cumulative incidence at 15 years |
| Qualification | The dose model starts at month 6. The updated subgroup time origin is uncertain and the text and legend differ on the boundary. Competing events and transplant censoring matter. |
| Access | article · local text landmarks |
| Study | [SCNIR](https://pmc.ncbi.nlm.nih.gov/articles/PMC2906693/) · Statistical methods, Results and Figure 2 |
| Used in | [P01b](QUESTIONS.md#p01) |

## P01-H6

**Directed cell migration** · About 50% of control migration · No interval or test in abstract.

| Field | Reading |
| --- | --- |
| Contrast | Treated congenital subgroup vs healthy controls |
| Denominator | Five patients studied, assay and control denominators unspecified |
| Time | After treatment, visit time unclear |
| Qualification | The experimental outcome is cell function. It cannot substitute for the blood count or a clinical event. |
| Access | abstract · local text landmarks |
| Study | [ROESLER1991-SCN-FUNCTION](https://pubmed.ncbi.nlm.nih.gov/1704852/) · Abstract, migration comparison |
| Used in | [P01c](QUESTIONS.md#p01) |

## P02-H2

**Week 52 histologic remission, Geboes score below 2** · 112/383 (29.2%) vs 32/386 (8.3%). Stratified difference 20.9 percentage points. · 95% CI 15.6–26.2 points. Nominal P < .0001.

| Field | Reading |
| --- | --- |
| Contrast | Vedolizumab vs adalimumab |
| Denominator | 383 vs 386 treated participants |
| Time | Week 52 |
| Qualification | Prespecified exploratory outcome. Cochran–Mantel–Haenszel analysis adjusts for prior anti-TNF and concurrent oral corticosteroids. Missing status counted as nonresponse. Crude subtraction gives 20.953 points. |
| Access | indexed · journal online or indexed, manual review only |
| Study | [VARSITY](https://www.gastrojournal.org/article/S0016508521031267/pdf#page=15) · Statistical analysis, histologic remission and Figure 1B |
| Used in | [P02a](QUESTIONS.md#p02) · [P02b](QUESTIONS.md#p02) |

## P02-P1

**Incident clinical C. difficile infection** · 22 vs 8 cases. Adjusted hazard ratio 0.95. · 95% CI 0.41–2.22. P = .907.

| Field | Reading |
| --- | --- |
| Contrast | Vedolizumab vs anti-TNF class |
| Denominator | 156 vs 58 baseline-negative patients, 202 vs 53 person-years |
| Time | Treatment initiated November 2020 to October 2024, follow-up through 1 February 2025 |
| Qualification | Positive toxigenic NAAT plus ≥3 loose stools in 24 hours, with laxative use and other enteric infections excluded. Primary model weighted for baseline covariates. Positivity regardless of symptoms was secondary. Unequal follow-up and sparse events. |
| Access | indexed · indexed journal methods, local abstract checks adjusted result |
| Study | [Huang J 2026 cohort](https://www.dldjournalonline.com/article/S1590-8658%2826%2900988-6/fulltext) · Methods §§2.1, 2.4 and 2.6, Table 2 and Fig 3A |
| Used in | [P02a](QUESTIONS.md#p02) |

## P02-P3

**Serious event coded C. difficile infection** · 1/383 vs 0/386 people · No interval posted.

| Field | Reading |
| --- | --- |
| Contrast | Vedolizumab vs adalimumab |
| Denominator | 383 vs 386 treated participants |
| Time | First treatment through up to 68 weeks |
| Qualification | The order is reversed from the registry display. The colitis term also lists 1/383 vs 0/386. Overlap is unknown. The other-event threshold does not apply to this serious event. |
| Access | registry · local registry fields |
| Study | [VARSITY](https://clinicaltrials.gov/study/NCT02497469?tab=results) · Serious events, infection term, EG001 then EG000 |
| Used in | [P02b](QUESTIONS.md#p02) |

## P02-P12

**Serious infection of any type** · Adjusted hazard ratio 0.96 · 95% CI 0.82–1.12. P = .56.

| Field | Reading |
| --- | --- |
| Contrast | Baseline activity score as modeled |
| Denominator | 1,114 participants, 59 with serious infection |
| Time | Phase 3 safety follow-up after baseline |
| Qualification | Table 1 identifies partial Mayo. Table 6 says Mayo and does not specify the increment. This is a baseline clinical proxy, distinct from tissue response. |
| Access | article · local text landmarks |
| Study | [GEMINI programme](https://pmc.ncbi.nlm.nih.gov/articles/PMC5531223/) · Statistical analysis, Tables 1 and 6, ulcerative colitis |
| Used in | [P02c](QUESTIONS.md#p02) |

## P03-H1

**Lesional transepidermal water loss** · 25.34 vs 33.33 g/m²/h. Difference −7.99 g/m²/h. · 95% CI −15.25 to −0.73. Nominal P = .032.

| Field | Reading |
| --- | --- |
| Contrast | Dupilumab minus placebo |
| Denominator | 44 vs 26 with evaluable follow-up at any visit |
| Time | Day 42, randomized phase |
| Qualification | Multiple secondary visits. Day-specific observed denominators are unavailable. Intervening visits did not show consistent differences. |
| Access | registry · local registry fields |
| Study | [ADRN-09](https://clinicaltrials.gov/study/NCT03389893?tab=results) · Secondary basal water loss, Day 42 Lesional, mixed model |
| Used in | [P03a](QUESTIONS.md#p03) · [P03b](QUESTIONS.md#p03) · [P03c](QUESTIONS.md#p03) |

## P03-P3

**At least one adjudicated non-herpetic skin infection** · 113 vs 122 affected people. Rates 14.527 vs 26.563 per 100 patient-years. Reported ratio 0.55. · 95% CI 0.42–0.71. P < .001.

| Field | Reading |
| --- | --- |
| Contrast | Pooled dupilumab vs placebo |
| Denominator | Six contributing trials. Endpoint-specific person-time unverified |
| Time | Trial treatment periods, 12–52 weeks |
| Qualification | Table 1 note d excludes R668-AD-1117. The ratio of 0.44 concerns a separate coded group. Keep recurrent episodes separate. |
| Access | article · local text landmarks |
| Study | [Adult seven-trial pool](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/) · Table 1, adjudicated row, note d |
| Used in | [P03a](QUESTIONS.md#p03) |

## P03-P8

**Participants with a furuncle** · 0/46 vs 2/26 people · Counts only.

| Field | Reading |
| --- | --- |
| Contrast | Dupilumab-first vs placebo-first |
| Denominator | 46 vs 26 in safety groups |
| Time | Up to 182 days |
| Qualification | Includes open-label follow-up. Exact event dates unavailable. Other events have a 5% reporting threshold. |
| Access | registry · local registry fields |
| Study | [ADRN-09](https://clinicaltrials.gov/study/NCT03389893?tab=results) · Other adverse events, furuncle, EG000 then EG001 |
| Used in | [P03b](QUESTIONS.md#p03) · [P03c](QUESTIONS.md#p03) |

## P04-H1

**Geometric mean anti-gE antibody concentration** · 12,753.2 vs 443.8 mIU/mL · 95% CIs 7,973.0–20,399.4 and 330.8–595.4.

| Field | Reading |
| --- | --- |
| Contrast | Recombinant vaccine vs placebo |
| Denominator | 82 vs 76 in the month-specific immune subset |
| Time | Month 2 |
| Qualification | Intervals are group-specific. The primary efficacy population is larger. |
| Access | registry · local registry fields |
| Study | [ZOE-HSCT](https://clinicaltrials.gov/study/NCT01610414?tab=results) · Secondary anti-gE concentrations, Month 2 class and denominators |
| Used in | [P04a](QUESTIONS.md#p04) |

## P04-P1

**First confirmed zoster** · 49 vs 135 cases. Incidence rate ratio 0.32. · 95% CI 0.22–0.44. P < .001.

| Field | Reading |
| --- | --- |
| Contrast | Recombinant vaccine vs placebo |
| Denominator | 870 vs 851 people, 1,633.1 vs 1,431.9 person-years |
| Time | Median 21 months at risk from one month after dose two |
| Qualification | The registry confirms the case counts. The primary analysis excludes early cases and some randomized participants. The broader vaccinated analysis is separate. |
| Access | online · journal online, local registry checks n and cases |
| Study | [ZOE-HSCT](https://jamanetwork.com/journals/jama/fullarticle/2737683) · Primary endpoint and Table 2, modified vaccinated cohort |
| Used in | [P04a](QUESTIONS.md#p04) |

## P04-H6

**Confirmed zoster by time-updated antibody titre** · Adjusted hazard ratio 1.037 · 95% CI 0.90–1.20. P = .613.

| Field | Reading |
| --- | --- |
| Contrast | V212-001, per natural-log unit of gpELISA, across arms |
| Denominator | Per-protocol subgroup, exact Cox denominator and event count unspecified |
| Time | Time-varying measurements before events |
| Qualification | Separate treatment interaction P = .049. Completion and medication exclusions restrict the cohort. The analysis is exploratory. The vaccine differs from ZOE-HSCT. |
| Access | article · local text landmarks |
| Study | [V212-001](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336559/) · Statistical analyses and Table 5, auto-HSCT, notes b and d |
| Used in | [P04b](QUESTIONS.md#p04) |

## P04-H7

**Zoster by pre-event CD4 proliferation index** · Reported relative risk 0.81 per unit in a time-varying Cox model · 95% CI 0.69–0.95. P = .008.

| Field | Reading |
| --- | --- |
| Contrast | Hata trial, per unit of stimulation index, both arms |
| Denominator | 111 transplanted, all cases and contemporaneous noncases described, exact model n unavailable |
| Time | Serial pre-event observations through 12 months |
| Qualification | Post-event values excluded. Whether later cases entered earlier risk sets is unclear. Thresholds were exploratory. Two cases preceded transplantation. A post-transplant-only estimate is unverified. The index was not randomized. |
| Access | indexed · journal online or indexed, manual review only |
| Study | [Hata 2002](https://www.nejm.org/doi/full/10.1056/NEJMoa013441) · Statistical Analysis, p 27, proliferation and zoster results, pp 30–31 |
| Used in | [P04c](QUESTIONS.md#p04) |

## P04-P10

**Zoster by assignment in Hata trial** · 7/53 vs 19/58 people · P = .01. No interval for this comparison in abstract.

| Field | Reading |
| --- | --- |
| Contrast | Inactivated vaccine vs no vaccine |
| Denominator | 53 vs 58 transplanted of 119 enrolled |
| Time | Through 12 months including events before transplantation |
| Qualification | Two control cases occurred before transplantation. Excluding both gives 7/53 vs 17/56 (13% vs 30%, P = .02). The comparison by immunologic index is a different estimate. |
| Access | indexed · journal online or indexed, manual review only |
| Study | [Hata 2002](https://www.nejm.org/doi/full/10.1056/NEJMoa013441) · Results, clinical zoster and exclusions |
| Used in | [P04c](QUESTIONS.md#p04) |

## P05-H1

**Mean trough IgG** · 6.6 vs 9.4 g/L · SD 1.6 vs 2.7. P = .001. No paired interval.

| Field | Reading |
| --- | --- |
| Contrast | Standard vs higher replacement period |
| Denominator | 43 entered treatment, 41 completed both periods, table omits visit-specific n |
| Time | Month 9 of each period |
| Qualification | The printed month 9 row resolves the visit. The discussion cites 6.5 without designating the same visit. |
| Access | scan · scan inspected visually, checksum only |
| Study | [DUTCH-IVIG-DOSE](https://upcommons.upc.edu/bitstreams/df1430dc-f65c-4636-a59e-b70b691aa428/download#page=111) · Eijkhout Table 4, p 170, month 9, total IgG |
| Used in | [P05a](QUESTIONS.md#p05) |

## P05-P9

**Mean immunodeficiency-related infections per patient** · 3.5 vs 2.5 infections per patient. Reported paired difference 1.1. · 95% CI 0.4–1.8. P = .004.

| Field | Reading |
| --- | --- |
| Contrast | Standard vs higher replacement period, difference standard minus higher |
| Denominator | 41 paired, period totals include 41 vs 43 |
| Time | Two planned nine-month periods with intervening washout |
| Qualification | The article lists 134 vs 100 eligible episodes and 37/41 vs 36/43 people affected. Even 134/41 gives 3.27, not the published 3.5. Derivation unresolved. Retain the reported paired difference and flag it for review. |
| Access | scan · scan inspected visually, checksum only |
| Study | [DUTCH-IVIG-DOSE](https://upcommons.upc.edu/bitstreams/df1430dc-f65c-4636-a59e-b70b691aa428/download#page=111) · Eijkhout Table 1 including paired footnote, p 169 |
| Used in | [P05a](QUESTIONS.md#p05) |

## P05-P7

**Bacterial infection episodes in chronic lymphocytic leukemia** · 23 vs 42 episodes · P = .01. No interval in abstract.

| Field | Reading |
| --- | --- |
| Contrast | Immunoglobulin vs placebo |
| Denominator | 84 randomized, group sizes absent from abstract |
| Time | One year |
| Qualification | Completers have different totals. No post-assignment arm-specific serum result in the accessible abstract. |
| Access | abstract · local text landmarks |
| Study | [CLL-IVIG-1988](https://pubmed.ncbi.nlm.nih.gov/2901668/) · Abstract, full study period |
| Used in | [P05b](QUESTIONS.md#p05) |

## P05-P6

**First pretreatment blood culture** · Cause-specific hazard ratio 1.61 · 95% CI 1.19–2.19. P < .001.

| Field | Reading |
| --- | --- |
| Contrast | Low baseline IgA vs normal or high |
| Denominator | 1,204 complete cases from 2,905 people |
| Time | Start at later of diagnosis and immunoglobulin measurement, through first event or censoring |
| Qualification | A culture draw is a care-use proxy regardless of positivity. The complete cases differ from those with missing data. Same-day ordering is unknown. |
| Access | article · local text landmarks |
| Study | [DANISH-CLL-REGISTRY](https://haematologica.org/article/view/8535) · Methods, Tables 1 and 2A |
| Used in | [P05c](QUESTIONS.md#p05) |

## P06-H2

**Pre-illness blood-cell IL-1β response by later symptom status** · Higher response in the later symptomatic group · Authors report a significant comparison. No contrast interval in text.

| Field | Reading |
| --- | --- |
| Contrast | Symptomatic vs asymptomatic among infected volunteers |
| Denominator | 14 vs 4 with a baseline assay |
| Time | Baseline, symptoms during the first six days |
| Qualification | Several other readouts did not separate groups. The Fig 1c–d caption labels 22 symptomatic. Results give 22 infected, 18 symptomatic and 4 asymptomatic. Use the measured 14 plus 4 in Fig 6a. No digitized values. |
| Access | article · local text landmarks |
| Study | [FLU27](https://pmc.ncbi.nlm.nih.gov/articles/PMC13375583/) · Results and Figure 6a–b |
| Used in | [P06a](QUESTIONS.md#p06) · [P06b](QUESTIONS.md#p06) |

## P06-P1

**Laboratory-confirmed influenza in Finnish surveillance** · Standardized incidence ratio 5.1 · 95% CI 4.5–5.7. P < .001.

| Field | Reading |
| --- | --- |
| Contrast | Kidney transplant recipients vs general population, age and sex standardized |
| Denominator | National registers. 294 episodes in 277 people in the longer window. |
| Time | Standardized comparison 2009–2019. Episode total 2003–2019. |
| Qualification | The paper describes 3,904 as recipients and as transplants in different sections. Annual follow-up in Table 2 sums to 32,437 years vs 37,175 reported overall. Ascertainment can affect detection. |
| Access | online · journal online or indexed, manual review only |
| Study | [FI-KT](https://onlinelibrary.wiley.com/doi/full/10.1111/ajt.16421) · Results, Table 2 and Figure 2 |
| Used in | [P06b](QUESTIONS.md#p06) |

## P06-C2

**Discrimination of bacterial illness severity at presentation** · Area under the ROC curve 0.68 · 95% CI 0.64–0.73.

| Field | Reading |
| --- | --- |
| Contrast | Severe vs non-severe disease |
| Denominator | 17 datasets, 828 bacterial cases and 467 healthy controls in source collection |
| Time | Clinical presentation |
| Qualification | The healthy controls are not the non-severe group. The full collection size is not a single prospective risk set. |
| Access | article · local text landmarks |
| Study | [SOM](https://pmc.ncbi.nlm.nih.gov/articles/PMC13109016/) · Results, Figure 1A–C |
| Used in | [P06c](QUESTIONS.md#p06) |

## P06-P3

**Outcomes after hospital admission with influenza** · No statistically significant outcome difference reported · No effect interval or arm-specific event counts in abstract.

| Field | Reading |
| --- | --- |
| Contrast | Transplant recipients vs other admitted patients |
| Denominator | 17 vs 49 people |
| Time | Hospital episode, exact follow-up unavailable |
| Qualification | People were already hospitalized. The abstract reports no corresponding blood score. No equivalence conclusion. |
| Access | abstract · local text landmarks |
| Study | [INPATIENT2011](https://pubmed.ncbi.nlm.nih.gov/21577178/) · Abstract, Methods and Results |
| Used in | [P06c](QUESTIONS.md#p06) |
