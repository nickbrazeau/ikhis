# Results of the third pilot

**Rules locked 26 December 2026, 04:48 UTC** · [Rules](../protocol/AMENDMENT-1.md) · [Reading guide](../protocol/READING.md) · [Who filled each role](../README.md#where-it-stands) · Written by `tools/pilot.py`

> **Bottom line.** Different methods converged on 2 of 3 questions (F01 for the prediction and F02 for the prediction). The screener found no two studies that could compare methods for F03, F04 and F06, so the count leaves them out. The reading is not yet repeatable, so the next step is to revise the rules. Missed: Studies read only as an abstract, or not at all. No clinician has reviewed it, so expansion stays on hold.

[What each answer means](../protocol/READING.md#how-a-question-gets-its-answer). For and against refer to the prediction under each question.

| Question | Function | Do different methods agree? | What the studies show | Pairs that carry the answer | Other pairs | Studies that linked the measurement to the event in the same people |
|---|---|---|---|---|---|---|
| [F01](#f01) | Passive antibody protection | Convergent for | A European trial and a US test-negative study both support fewer first-season admissions for laboratory-confirmed RSV with nirsevimab, while the French cohort abstract reported a smaller reduction without specifying laboratory confirmation. | F01a and F01b | F01a and F01c: Unresolved; F01b and F01c: Unresolved | None |
| [F02](#f02) | Neutrophil support | Convergent for | A Japanese trial and a Canadian chart review both found a lower risk of febrile neutropenia with primary G-CSF during docetaxel plus cyclophosphamide for breast cancer, while the Hong Kong abstract left treatment intent and cycle coverage unclear. | F02a and F02c | F02a and F02b: Unresolved; F02b and F02c: Unresolved | None |
| [F03](#f03) | Vaccine response under immunomodulation | Insufficient evidence. Only F03a addresses the question: 2.08 (1.59 to 2.70) | Four weeks after a COVID-19 booster, VROOM found roughly double the geometric mean spike-binding antibody level with a two-week methotrexate pause versus continuation, but the other studies assessed neutralization or primary-series responses. | None | F03a and F03b: Different questions; F03a and F03c: Different questions; F03b and F03c: Different questions | None |
| [F04](#f04) | Serologic follow-up during dialysis | Replication only (for) / Unresolved | Two US dialysis cohorts using the same method linked higher spike-binding antibody levels to fewer documented breakthroughs before Omicron predominated, but the London comparisons remain unresolved because it is unclear whether each blood sample preceded infection. | None | F04a and F04b: Replication only (for); F04a and F04c: Unresolved; F04b and F04c: Unresolved | F04a, F04b, F04c |
| [F05](#f05) | Seasonal vaccine protection in treated and untreated HIV | Unresolved | Two studies reported lower influenza risk in vaccinated adults with HIV, but the comparison remains unresolved given missing details on follow-up, case confirmation in the cohort and vaccine type in the placebo trial. | None | F05a and F05b: Different questions; F05a and F05c: Different questions; F05b and F05c: Unresolved | None |
| [F06](#f06) | Cellular response after transplantation | Insufficient evidence. Only F06a addresses the question: 0.71 (0.28 to 1.83) | Only the kidney study compared clinical CMV disease through week 52 by QuantiFERON-CMV status at the planned end of prophylaxis, and its interval allowed either lower or higher risk with a reactive result. | None | F06a and F06b: Different questions; F06a and F06c: Different questions; F06b and F06c: Different questions | F06a, F06b |

## Was the reading repeatable?

| Check | Result | Pass mark | Outcome |
|---|---|---|---|
| Readers gave the same direct-evidence code | 17 of 18 | At least 15 | Passed |
| Readers gave the same pair label | 17 of 18 | At least 15 | Passed |
| Studies materially changed or still disputed | 3 of 18 | At most 3 | Passed |
| Pairs materially changed or still disputed | 1 of 18 | At most 3 | Passed |
| Studies read only as an abstract, or not at all | 11 of 18 | At most 6 | Missed |
| Same label, on pairs that can compare two methods | 6 of 6 | No pass mark, too few pairs | Shown only |
| Clinical review by a person | None recorded | Needed before the method counts as validated | Not evaluated |

Agreement between readers shows that the rules can be repeated. It does not show that the answers are right.

## What the arbitrator changed or left open

| Study or pair | Weight | Reason |
|---|---|---|
| F04b | material | PMID 36462570, Statistical Analyses and Table 4, reports at-risk days but does not explain how repeated titres determine noncase time. The table lists 12783 contributions against 3152 tested in Results. The association is documented, but a complete risk set at measurement cannot be verified. |
| F05b | material | PMID 15905732, abstract, compares illness by vaccination status but antibody responses within vaccinees by prior antibody and CD4 count. No corresponding clinical comparison by those strata or antibody results for unvaccinated patients support paired group evidence. |
| F06b | material | PMID 37988247, abstract Methods, permits antigenemia alone to meet its disease definition. Results give no clinical-only contrast, so the P value does not apply to the target. Serostatus and longer prophylaxis could shift the observed comparison in opposite directions. |
| F06a F06b | material | PMID 41321121, Outcomes and Table 2A, reports clinical disease after the test. PMID 37988247, abstract Methods, accepts antigenemia without a clinical requirement. This endpoint difference makes the pair answer different questions. |

## F01

**In infants entering their first RSV season, does nirsevimab versus no infant RSV antibody reduce the chance of hospital admission for laboratory-confirmed RSV lower respiratory illness during that season?**

**Prediction** · Lower admission frequency. A ratio below 1 supports it.

**Answer** · Convergent for. A European trial and a US test-negative study both support fewer first-season admissions for laboratory-confirmed RSV with nirsevimab, while the French cohort abstract reported a smaller reduction without specifying laboratory confirmation.

**Strongest rival** · Knowing an infant received nirsevimab could influence admission or testing in the open trial. In US surveillance, access to prophylaxis could also mean better outpatient care.

**What would change this** · An independent blinded trial with uniform RSV testing and similar rates of other respiratory admissions would conflict with US surveillance if its 95% interval included equal RSV admission risks and excluded relative changes larger than 10%.

**Negligible range** · 0.90 to 1.11. A trial or cohort with two equal groups needs roughly 70,000 infants at 20 admissions per 1,000, or 140,000 at 10, to fit this range, so it will rarely be met. A test-negative study needs far fewer.

**Studies** · The searches found 151 records, and 74 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)

| Study | People at screening | What it compared | Fits the question? | Method | Result used | As a ratio, in the question's order | Main error | Known before? | How much was read, and where the numbers are |
|---|---|---|---|---|---|---|---|---|---|
| F01a · HARMONIE (PMID 38157500) | 8,058 | Infants aged ≤12 months, born at ≥29 weeks in France, Germany or the UK, assigned one dose of nirsevimab or no prophylaxis. Admission with a positive RSV test through the first season. | yes | random | VE 83.2 (67.8 to 92.0) | 0.17 (0.08 to 0.32) | Open allocation could make clinicians less inclined to admit or test an infant they believed protected. This would make the effect look bigger than it is | yes | abstract: PMID 38157500, Abstract Methods and Results, 11/4037 versus 60/4021. NCT05437510 participant flow records 4015/4038 versus 1/4019 treated. Its seasonal primary outcome gives 11 versus 64 admissions and 84.04% efficacy. Kept the published seasonal analysis. PMID 40379431 Methods and Findings confirm open assignment but report a 180-day outcome. Neither article body nor correction 40639882 was available. |
| F01b · NVSN (PMID 41428480) | 5,029 | US infants under eight months on October 1, 2024 or born later, with versus without recorded nirsevimab. Molecularly confirmed RSV hospitalizations compared with test-negative illness through April 2025. | yes | test-negative | VE 81 (71 to 87) | 0.19 (0.13 to 0.29) | Access to prevention could also mean earlier outpatient care that averts an RSV admission. Systematic testing after presentation cannot remove this difference. This would make the effect look bigger than it is | no | abstract: PMID 41428480, Abstract Design, Exposures, Outcomes and Results, adjusted odds-based effectiveness for admission. The 5029 are all enrolled children. The abstract omits subgroup sizes and handling of other prophylaxis. No article body or text of figure correction 41770556. PMIDs 38457312 and 39652359 concern 2023–24, with correction 39714815 unavailable. |
| F01c · French national health data (PMID 39998305) | 82,474 | Infants born in France from February to September 2023 receiving nirsevimab versus contemporaneous matched unimmunized infants. Recorded RSV lower respiratory admissions during September 2023–January 2024. | unclear | nonrandom | VE 65 (61 to 69) | 0.35 (0.31 to 0.39) | Within matched deprivation areas families with better access to prophylaxis may also have earlier outpatient care that averts admission. This would make the effect look bigger than it is | no | abstract: PMID 39998305, Abstract Methods and Results, 342/41237 versus 992/41237, median follow-up 118 days, propensity-weighted conditional Cox analysis. Article body unavailable. Laboratory confirmation unspecified. Related studies concern maternal vaccination (41428474, 42107385), dual exposure (42149577), pneumococcal disease (42480569), year-long outcomes (42573985) or palivizumab (43142739). Only 42149577 had a body. Its coding rules concern different infants. |

- Studies too small to show a negligible effect: F01a, F01b, F01c.

**Direct evidence** · Measured passive antibody exposure or serum antibody versus a natural admission. Administration alone is not a readout. [What the codes mean](../../pilot-v2/protocol/READING.md)

| Study | Measurement and event | Direct evidence | Reason |
|---|---|---|---|
| F01a | Nirsevimab assignment and uptake only → First-season admission with positive RSV test | unpaired | The trial records treatment and hospitalizations without a measured infant antibody level. |
| F01b | Receipt of nirsevimab only → Admission with molecularly confirmed RSV | unpaired | Receipt and time since receipt do not measure antibody exposure. The earlier season supplies no measurements for this cohort. |
| F01c | Receipt of nirsevimab only → Recorded admission for RSV lower respiratory illness | unpaired | The administrative comparisons do not report a measured antibody concentration. |

| Pair | Label | What the numbers show | Reason |
|---|---|---|---|
| F01a and F01b | Convergent for | F01a 0.17 (0.08 to 0.32); F01b 0.19 (0.13 to 0.29); first divided by second 0.88 (0.40 to 1.97) | The European trial and US surveillance used separate people and sites. Assignment limits selection by access, while systematic testing of children with respiratory illness in surveillance limits the selective RSV testing possible in the open trial. |
| F01a and F01c | Unresolved | F01a 0.17 (0.08 to 0.32); F01c 0.35 (0.31 to 0.39); first divided by second 0.48 (0.24 to 0.97); they agree on the direction but not on the size | The trial included France and enrolled through February 28, 2023. The national cohort allowed French births from February 6, so overlap is possible and belief in protection could reduce RSV testing or admission in both. |
| F01b and F01c | Unresolved | F01b 0.19 (0.13 to 0.29); F01c 0.35 (0.31 to 0.39); first divided by second 0.54 (0.36 to 0.82); they agree on the direction but not on the size | The US network and French national records cover separate populations. Better access to care could increase uptake and lower the chance of a severe RSV admission in both. |

| What if? | Answer |
|---|---|
| Without F01a (HARMONIE) | Unresolved |
| Without F01b (NVSN) | Unresolved |
| Without F01c (French national health data) | Convergent for |
| Without the method: random | Unresolved |
| Without the method: test-negative | Unresolved |
| Without the method: nonrandom | Convergent for |
| Without studies someone knew before | Unresolved |
| Without studies read only as an abstract, or not at all | Insufficient evidence. No study is left |
| With the range the reviewers preferred, 0.80 to 1.25 | Convergent for |

## F02

**During adjuvant or neoadjuvant docetaxel plus cyclophosphamide for breast cancer, does primary G-CSF support versus no primary support reduce the proportion of patients with febrile neutropenia over the course?**

**Prediction** · Lower patient-level risk of febrile neutropenia. A ratio below 1 supports it.

**Answer** · Convergent for. A Japanese trial and a Canadian chart review both found a lower risk of febrile neutropenia with primary G-CSF during docetaxel plus cyclophosphamide for breast cancer, while the Hong Kong abstract left treatment intent and cycle coverage unclear.

**Strongest rival** · Patients selected for support may differ in baseline risk or monitoring. Random assignment and identical fever and blood-count rules in the trial limit those explanations.

**What would change this** · An independent cohort with similar baseline risks, identical visit schedules and common fever and blood-count criteria would conflict with the trial if its entire 95% interval indicated higher risk with primary G-CSF over the full course.

**Negligible range** · 0.90 to 1.11. A study needs at least 5,600 patients to fit this range at 200 cases per 1,000, so it will probably not be met.

**Studies** · The searches found 154 records, and 28 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)

| Study | People at screening | What it compared | Fits the question? | Method | Result used | As a ratio, in the question's order | Main error | Known before? | How much was read, and where the numbers are |
|---|---|---|---|---|---|---|---|---|---|
| F02a · Kosaka 2015 (PMID 25576433) | 346 | Japanese women with breast cancer treated as assigned with pegfilgrastim 3.6 mg on day 2 of each cycle or placebo during 4–6 adjuvant or neoadjuvant docetaxel and cyclophosphamide cycles. Any neutrophil count <500/µL with axillary temperature ≥37.5°C the same or next day counted. | yes | random | RR 0.017 (0.004 to 0.067) | 0.02 (0.004 to 0.07) | Investigators excluded more patients from the active arm after assignment, with unknown effects on baseline risk. Both groups had the same blinded fever and blood-count checks. Which way this pushes the result is unclear | yes | full: PMID 25576433, Table 2, all-cycle full analysis set, --counts 2 173 119 173. The Patients section reports 177 and 174 assigned, with four and one excluded. Three patients who received excess doses remained in the analysis. Procedures permitted rescue after the first event. Figure images and supplementary tables unavailable. |
| F02b · Hong Kong 2014 (PMID 31832822) | 3,916 | Hong Kong breast cancer patients on docetaxel and cyclophosphamide with four or five days of primary G-CSF versus none, comparing patient-level febrile neutropenia in 2014–16. Treatment intent and cycle coverage unspecified. | unclear | nonrandom | OR 0.31, no interval | 0.31 (no interval, P below 0.05) | Clinicians could preferentially offer support to patients with greater baseline risk of febrile neutropenia. This would make the effect look smaller than it is | no | abstract: PMID 31832822, Abstract Methods and Results, first regimen-specific contrast 7.95% versus 21.69%, P<0.001. Seven days is separate (5.33%, OR 0.20). The 3916 span five regimens, so group sizes cannot rank the two contrasts. Article body, case definition, agent, adjustment and interval unavailable. |
| F02c · Yu 2008 (PMID 26387577) | 265 | Breast cancer patients on adjuvant docetaxel and cyclophosphamide with primary G-CSF alone versus no primary prophylaxis, comparing any febrile neutropenia over treatment in 2008–12. | yes | nonrandom | RR 0.033 (0.008 to 0.137) | 0.03 (0.01 to 0.14) | Higher baseline risk may prompt primary support. The chart review does not report adjustment for that selection. This would make the effect look smaller than it is | no | abstract: PMID 26387577, Abstract chart review and results, unadjusted --counts 2 192 23 73. The three named groups including 53 on antibiotics account for 318 of 340, with 22 unaccounted for. Canadian setting supported by PubMed indexing and affiliations. No article body, agent, duration or case threshold available. |

- Studies too small to show a negligible effect: F02a, F02c.

**Direct evidence** · Measured neutrophil outcome versus febrile neutropenia. A count embedded in the endpoint cannot independently explain it. [What the codes mean](../../pilot-v2/protocol/READING.md)

| Study | Measurement and event | Direct evidence | Reason |
|---|---|---|---|
| F02a | Grade 4 neutropenia across cycles and first-cycle absolute neutrophil counts → Protocol-defined febrile neutropenia across cycles | group | The arms report grade 4 neutropenia in 7/173 versus 173/173 and febrile neutropenia in 2/173 versus 119/173. No separate person-level analysis relates prior counts to events. A low count defines the syndrome. |
| F02b | No separate neutrophil result reported → Febrile neutropenia by regimen and prophylaxis duration | unpaired | The report compares prophylaxis groups on a syndrome without an independent neutrophil measurement. |
| F02c | No separate neutrophil result reported → Febrile neutropenia on adjuvant treatment | unpaired | The syndrome is recorded by treatment. The abstract gives no independent count outcome. |

| Pair | Label | What the numbers show | Reason |
|---|---|---|---|
| F02a and F02b | Unresolved | F02a 0.02 (0.004 to 0.07); F02b 0.31 (no interval, P below 0.05) | The Japanese trial and Hong Kong pharmacy cohort are separate. Blinding, randomization and common surveillance in Japan limit the preferential prescribing and uneven case detection possible in routine care. |
| F02a and F02c | Convergent for | F02a 0.02 (0.004 to 0.07); F02c 0.03 (0.01 to 0.14); first divided by second 0.52 (0.07 to 3.81) | The Japanese trial and Canadian chart review used different patients and records. The trial used blinded monitoring and random assignment, limiting the selection and detection problems of clinical records. |
| F02b and F02c | Unresolved | F02b 0.31 (no interval, P below 0.05); F02c 0.03 (0.01 to 0.14) | Hong Kong dispensing records and earlier Canadian charts are separate. If clinicians check fevers and counts more readily in patients without support, both cohorts can overstate protection. |

| What if? | Answer |
|---|---|
| Without F02a (Kosaka 2015) | One method left, so no triangulation. F02b 0.31 (no interval, P below 0.05); F02c 0.03 (0.01 to 0.14) |
| Without F02b (Hong Kong 2014) | Convergent for |
| Without F02c (Yu 2008) | Unresolved |
| Without the method: random | One method left, so no triangulation. F02b 0.31 (no interval, P below 0.05); F02c 0.03 (0.01 to 0.14) |
| Without the method: nonrandom | One method left, so no triangulation. F02a 0.02 (0.004 to 0.07) |
| Without studies someone knew before | One method left, so no triangulation. F02b 0.31 (no interval, P below 0.05); F02c 0.03 (0.01 to 0.14) |
| Without studies read only as an abstract, or not at all | One method left, so no triangulation. F02a 0.02 (0.004 to 0.07) |

## F03

**In adults receiving methotrexate for inflammatory disease, is a temporary interruption around a COVID-19 booster versus continuation associated with higher spike-binding antibody levels two to eight weeks later?**

**Prediction** · Higher group binding-antibody concentration. A ratio above 1 supports it.

**Answer** · Insufficient evidence. Only F03a addresses the question: 2.08 (1.59 to 2.70). Four weeks after a COVID-19 booster, VROOM found roughly double the geometric mean spike-binding antibody level with a two-week methotrexate pause versus continuation, but the other studies assessed neutralization or primary-series responses.

**Strongest rival** · Early stopping for benefit may have inflated the estimate. Random assignment limits selection of healthier patients, and the antibody result alone cannot establish protection from infection.

**What would change this** · An independent cohort could support agreement across methods if patients who paused methotrexate had clearly higher binding antibody levels measured two to eight weeks after the booster despite similar baseline levels, infection histories and disease activity.

**Negligible range** · 0.67 to 1.50. The range is about antibody level and says nothing about protection. A study that reports only medians cannot fit it.

**Studies** · The searches found 36 records, and 9 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)

| Study | People at screening | What it compared | Fits the question? | Method | Result used | As a ratio, in the question's order | Main error | Known before? | How much was read, and where the numbers are |
|---|---|---|---|---|---|---|---|---|---|
| F03a · VROOM (PMID 38267107) | 383 | UK adults with inflammatory disease assigned to pause methotrexate for two weeks immediately after a COVID-19 booster or to continue, comparing masked Elecsys S1-RBD binding titres at four weeks. | yes | random | GMR 2.08 (1.59 to 2.70) | 2.08 (1.59 to 2.70) | Recruitment stopped after a planned interim analysis crossed the efficacy boundary. A chance overestimate can prompt early stopping. Reported adherence in that analysis was high. This would make the effect look bigger than it is | yes | abstract: PMID 38267107, Abstract Method and Finding, all 191 versus 192 assigned, week 4 geometric means 25413 versus 12326 U/mL. The results in PMID 40327760 agree. PMID 35772416 Outcomes, Statistical analysis and Table 2 give the assay, stopping rule and interim model for 127 per arm. Full-cohort model details and both later article bodies unavailable. |
| F03b · VACCIMMUN (PMID 36216410) | None for this comparison | German rheumatology patients who reported a variable methotrexate pause around an mRNA booster versus continuation. Serum neutralization at four and twelve weeks. | no | nonrandom | None | na | Disease activity was not recorded systematically. People healthy enough to choose a pause may have had stronger responses at baseline. This would make the effect look bigger than it is | no | full: PMID 36216410, Methods, Table 2 and Results on discontinuation, 26 pausing and 24 continuing. Figure 3 caption gives neutralization alone. Discussion describes a different cohort in PMID 35288376, with binding after the primary series only (Results, Effect of MTX-hold and age). Images and supplements unavailable. |
| F03c · CoronavRheum (PMID 35193873) | None for this comparison | Adults with stable rheumatoid arthritis assigned to hold methotrexate for two weeks after each primary CoronaVac dose versus maintenance, comparing day 69 S1/S2 IgG and neutralization in the restricted immunogenicity set. | no | random | None | na | Excluding people who flared and did not pause twice may select healthier responders into the remaining pause group. This would make the effect look bigger than it is | no | abstract: PMID 35193873, Abstract Methods and Results, 138 randomized, 60 versus 69 in the safety set and 37 versus 55 for day 69 immunogenicity. NCT04754698 Arms places the booster six months after the primary series. The report describes random assignment to methotrexate interruption within the broader nonrandomized registry. No article body or registry results. |

**Direct evidence** · Post-booster binding antibody versus subsequent documented natural infection. A response effect cannot establish clinical protection. [What the codes mean](../../pilot-v2/protocol/READING.md)

| Study | Measurement and event | Direct evidence | Reason |
|---|---|---|---|
| F03a | Week 4 post-booster S1-RBD binding titre → No subsequent infection comparison located | unpaired | The reports compare titres by assignment and consider prior infection. They do not link these measurements to later documented infection. |
| F03b | Post-booster neutralization only → A later infection was an exclusion | unpaired | The binding result concerns a primary series. No post-booster binding level is compared with later infection. |
| F03c | Primary-series S1/S2 IgG only → COVID-19 exclusions, no subsequent infection outcome | unpaired | The immunogenicity comparison ends before the booster and supplies no corresponding clinical follow-up. |

| Pair | Label | What the numbers show | Reason |
|---|---|---|---|
| F03a and F03b | Different questions | Not compared | The UK trial and German cohort were separate. Stopping a trial early for benefit differs from patients choosing a pause when their disease is better controlled. |
| F03a and F03c | Different questions | Not compared | The UK booster and Brazilian primary series used separate patients. The UK analysis retained assigned groups while the Brazilian analysis excluded participants after flares, so selection on tolerating the pause is specific to the latter. |
| F03b and F03c | Different questions | Not compared | The German and Brazilian cohorts are separate. Healthier participants could be more likely both to choose a pause in Germany and to complete both pauses without disqualifying flares in Brazil. |

| What if? | Answer |
|---|---|
| Without F03a (VROOM) | Insufficient evidence. No study is left |
| Without the method: random | Insufficient evidence. No study is left |
| Without studies someone knew before | Insufficient evidence. No study is left |
| Without studies read only as an abstract, or not at all | Insufficient evidence. No study is left |

## F04

**In adults receiving maintenance dialysis after a primary COVID-19 vaccine series in 2021, are higher pre-event spike-binding antibodies associated with fewer subsequent documented breakthrough infections before Omicron predominance?**

**Prediction** · Inverse prognostic association. A ratio below 1 supports it.

**Answer** · Replication only (for) / Unresolved. Two US dialysis cohorts using the same method linked higher spike-binding antibody levels to fewer documented breakthroughs before Omicron predominated, but the London comparisons remain unresolved because it is unclear whether each blood sample preceded infection.

**Strongest rival** · Frailer patients may have weaker responses and more opportunities for diagnosis. It was also unclear how one US provider counted patients at risk across repeated tests.

**What would change this** · If each London sample preceded the infection it was used to predict, both pairs involving London would count as inconclusive replications because the first adjusted interval allows either direction. Matching health, vaccination dates and testing schedules would help assess bias.

**Negligible range** · None. Each study keeps its own antibody categories, so no single range would mean the same thing in all of them.

**Studies** · The searches found 217 records, and 123 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)

| Study | People at screening | What it compared | Fits the question? | Method | Result used | As a ratio, in the question's order | Main error | Known before? | How much was read, and where the numbers are |
|---|---|---|---|---|---|---|---|---|---|
| F04a · US Renal Care (PMID 34671782) | 336 | US Renal Care dialysis patients after primary vaccination, most recent pre-event RBD IgG index ≥23 versus <23, comparing documented breakthroughs through September 14, 2021 in matched risk sets. | yes | marker | OR 9.80 (2.94 to 32.76) | 0.10 (0.03 to 0.34) | Symptom-triggered testing and clinical records may miss more mild infections in healthier high responders, exaggerating the inverse association. This would make the effect look bigger than it is | yes | full: PMID 34671782, Selected preprint, Abstract Results and Table 3, first expressly pre-event contrast <23 versus ≥23. The 60-day peak may overlap early events. Statistical Analysis and Figure 2 caption give a median 21-day lag and matching by age, sex and vaccination month with adjustment for diabetes. Among 2563 vaccinated, 56 cases and 280 control selections, no category sizes. PMID 34904856 abstract splits the low group and adds region. PMIDs 35313586 and 35973733 concern Omicron. Images and supplement unavailable. |
| F04b · Dialysis Clinic Inc (PMID 36462570) | 3,202 | Fully vaccinated Dialysis Clinic Inc patients with anti-spike index ≥10 versus <1, comparing documented infections through December 18, 2021. Titres were measured 7–45 days before diagnosis or taken from the last undetectable result. | yes | marker | OR 2.41 (1.46 to 3.98) | 0.41 (0.25 to 0.68) | Testing at symptoms, exposures and extra healthcare visits can preferentially detect infection in frailer low responders despite adjustment for comorbidity. This would make the effect look bigger than it is | no | full: PMID 36462570, Table 4, largest adjusted contrast <1 versus ≥10, 55 versus 39 diagnoses in 164908 versus 293817 person-days. Reported N 2515 versus 7042. Table total 12783 exceeds 3152 tested in Results and 3202 in the abstract. Text gives 67 below 1. Used the table OR, with no defensible unique control denominator. Related PMIDs 36993760 and 37786901 infer missed cases from titre rises. Figure image and supplement unavailable. |
| F04c · Imperial College (PMID 36105885) | 1,021 | London haemodialysis patients with anti-spike IgG of 121–652 versus 7.1–120 BAU/mL after dose two. First positive PCR on weekly surveillance through November 30, 2021 or dose three. Sampling before every event is unverified. | unclear | marker | HR 0.79 (0.41 to 1.50) | 0.79 (0.41 to 1.50) | Previous infection raised titres and predicted fewer subsequent infections. Incomplete adjustment could inflate the apparent protection of higher titres despite weekly screening. This would make the effect look bigger than it is | no | full: PMID 36105885, Results, Correlation and Figure 5b caption, first adjusted category contrast. Table 2 gives 49 infections in 1021 vaccinees overall. Group sizes and adjustment variables unavailable. Levels 3 and 4 had HRs 0.30 and 0.08. Binary detection HR 0.70 lacks stated adjustment. Methods and Results give risk after day 14 and median sample day 41. Figures and supplement unavailable. |

**Direct evidence** · Personal vaccine serology versus later detected infection. Confirm who was at risk when measured. [What the codes mean](../../pilot-v2/protocol/READING.md)

| Study | Measurement and event | Direct evidence | Reason |
|---|---|---|---|
| F04a | Most recent pre-breakthrough RBD IgG index → Documented COVID-19 after primary vaccination | linked, association, order before, risk set complete | Lower titres went with higher odds. Samples preceded diagnosis by a median 21 days. At each case time controls were alive, receiving dialysis and still free of infection. |
| F04b | Last eligible anti-spike IgG before diagnosis → Documented breakthrough COVID-19 | linked, association, order before, risk set unclear | Lower titres predicted more recorded infections. Eligible values were 7–45 days before diagnosis or the last undetectable measurement. Time at risk is reported, but repeated counts and the rule assigning noncase time to each level cannot be verified. |
| F04c | Spike-binding IgG after two doses → First positive surveillance PCR after day 14 | linked, association, order unclear, risk set complete | The cohort included vaccinees who remained event-free. Observation could begin before sampling. The two highest groups had lower hazards, while the first adjusted comparison allowed effects in either direction. |

| Pair | Label | What the numbers show | Reason |
|---|---|---|---|
| F04a and F04b | Replication only (for) | F04a 0.10 (0.03 to 0.34); F04b 0.41 (0.25 to 0.68) | US Renal Care and Dialysis Clinic Inc use separate patient records and laboratories. Symptoms and healthcare contact could prompt more testing in less healthy low responders at both providers. |
| F04a and F04c | Unresolved | F04a 0.10 (0.03 to 0.34); F04c 0.79 (0.41 to 1.50) | The US provider and London units use separate data. Prior infection could both raise measured antibody and protect against another recorded infection in either cohort. |
| F04b and F04c | Unresolved | F04b 0.41 (0.25 to 0.68); F04c 0.79 (0.41 to 1.50) | The US and London providers are separate. Frailty or immunosuppression can predict both a weaker response and subsequent infection in both cohorts despite different testing schedules. |

| What if? | Answer |
|---|---|
| Without F04a (US Renal Care) | Unresolved |
| Without F04b (Dialysis Clinic Inc) | Unresolved |
| Without F04c (Imperial College) | Replication only (for) |
| Without the method: marker | Insufficient evidence. No study is left |
| Without studies someone knew before | Unresolved |
| Without studies read only as an abstract, or not at all | Nothing to leave out |

## F05

**In adults living with HIV, does inactivated seasonal influenza vaccination versus placebo or no vaccination reduce symptomatic laboratory-confirmed influenza over one season?**

**Prediction** · Fewer symptomatic confirmed cases. A ratio below 1 supports it.

**Answer** · Unresolved. Two studies reported lower influenza risk in vaccinated adults with HIV, but the comparison remains unresolved given missing details on follow-up, case confirmation in the cohort and vaccine type in the placebo trial.

**Strongest rival** · Milder illness among vaccinees could reduce presentation for testing in both studies. The Canadian trial compared vaccine schedules and had no unvaccinated arm.

**What would change this** · Confirming that both studies assessed inactivated vaccine against laboratory-confirmed illness over one season would still leave a shared risk of missed cases. Active symptom checks, testing everyone with symptoms and no similar decline in other respiratory illness could support agreement across methods.

**Negligible range** · 0.90 to 1.11. A trial or cohort with two equal groups needs about 27,000 people to fit this range at 50 cases per 1,000, so it will rarely be met.

**Studies** · The searches found 108 records, and 23 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)

| Study | People at screening | What it compared | Fits the question? | Method | Result used | As a ratio, in the question's order | Main error | Known before? | How much was read, and where the numbers are |
|---|---|---|---|---|---|---|---|---|---|
| F05a · NCT00764998 (PMID 21512577) | None for this comparison | Canadian adults with HIV (89% on antiretrovirals, median CD4 470/µL, 84% vaccinated the prior year) assigned two standard or two double doses versus one standard dose of trivalent inactivated vaccine. Week 8 titre doubling was primary, with symptomatic influenza tracked over 20 weeks in 2008–09. | no | random | None | na | The titre criterion lacked validation in people with HIV. Low circulation and reliance on symptomatic patients presenting for testing limited clinical comparisons. Which way this pushes the result is unclear | no | full: PMID 21512577, Vaccine, Dosing and Immunogenicity Testing, Table 1 and Study Population, 100 and 104 versus 94 assigned. All arms received active vaccine by design, 297 received dose one. NCT00764998 lists placebo and 285 enrolled. PMID 22162988 Methods mentions placebo only after an active first dose. Neither supplies an unvaccinated arm. Figures, supplements and registry results unavailable. |
| F05b · Yamanaka (PMID 15905732) | 328 | People with HIV receiving trivalent subunit vaccine in November–December 2002 versus no vaccine, comparing influenza illness. The report includes treated and untreated patients and stratifies immune responses by baseline antibody and CD4 count. | unclear | nonrandom | RR 0.29 (0.14 to 0.55) | 0.29 (0.14 to 0.55) | Healthier or better supported patients may be more likely to be vaccinated and less likely to develop or report illness. This would make the effect look bigger than it is | no | abstract: PMID 15905732, Abstract vaccination and illness results, 16/262 versus 14/66 and printed RR, adjustment unspecified. No article body, diagnostic criteria, follow-up end date or clinical breakdown by antiretroviral treatment available. |
| F05c · Tasker military clinic (PMID 10498559) | 102 | Military clinic patients with HIV assigned influenza vaccine versus saline, comparing symptomatic laboratory-confirmed influenza. Immune follow-up lasted three months, but the case window and vaccine formulation are unspecified. | unclear | random | RR 0.041 (0.002 to 0.678) | 0.04 (0.002 to 0.68) | Only respiratory illness prompting presentation led to confirmatory testing. Vaccinated people with milder symptoms could present less often even in a blinded trial. This would make the effect look bigger than it is | yes | abstract: PMID 10498559, Abstract Intervention, Measurements and Results. Published efficacy 100% (95% CI 73–100). Applied the zero-cell rule, --counts 0 55 10 47. No article body, vaccine type, explicit season, baseline immune results or antiretroviral status available. |

- Studies too small to show a negligible effect: F05b, F05c.

**Direct evidence** · Measured vaccine antibody response versus natural symptomatic laboratory-confirmed influenza. Check if a clinical case was defined by that same antibody measure. [What the codes mean](../../pilot-v2/protocol/READING.md)

| Study | Measurement and event | Direct evidence | Reason |
|---|---|---|---|
| F05a | Haemagglutination inhibition responses by vaccine schedule → Six symptomatic PCR-confirmed influenza cases pooled across schedules | unpaired | Only symptom reports are described by arm. Confirmed cases lack matching arm counts, the economic report models illness and the vitamin D report gives only response outcomes. |
| F05b | Vaccinee antibody responses by prior antibody and CD4 count → Influenza illness by vaccination status, confirmation unclear | unpaired | Illness is reported by vaccination status but antibody response by baseline antibody and CD4 strata among vaccinees. The abstract gives neither matching group results nor an independent clinical confirmation method. |
| F05c | Antibody titres scheduled at baseline and months 1 and 3, results missing → Symptomatic laboratory-confirmed influenza | unpaired | Respiratory illness prompted viral testing. The abstract reports events by arm without antibody results or a person-level link. |

| Pair | Label | What the numbers show | Reason |
|---|---|---|---|
| F05a and F05b | Different questions | Not compared | The Canadian trial and earlier Japanese cohort were separate. The trial pools confirmed cases across vaccine schedules and the cohort omits how cases were confirmed, so any shared effect of missed cases is uncertain. |
| F05a and F05c | Different questions | Not compared | The Canadian trial and earlier US military trial used separate participants. Both required presentation for testing, but the Canadian trial gives no confirmed case comparison by schedule to establish a common direction of error. |
| F05b and F05c | Unresolved | F05b 0.29 (0.14 to 0.55); F05c 0.04 (0.002 to 0.68); first divided by second 7.07 (0.35 to 140.97) | The 2002 vaccination cohort and earlier military trial were separate. Milder symptoms could go unreported more often among vaccinees in either study. The cohort does not state how it confirmed illness. |

| What if? | Answer |
|---|---|
| Without F05b (Yamanaka) | One method left, so no triangulation. F05c 0.04 (0.002 to 0.68) |
| Without F05c (Tasker military clinic) | One method left, so no triangulation. F05b 0.29 (0.14 to 0.55) |
| Without the method: nonrandom | One method left, so no triangulation. F05c 0.04 (0.002 to 0.68) |
| Without the method: random | One method left, so no triangulation. F05b 0.29 (0.14 to 0.55) |
| Without studies someone knew before | One method left, so no triangulation. F05b 0.29 (0.14 to 0.55) |
| Without studies read only as an abstract, or not at all | Insufficient evidence. No study is left |
| With the range the reviewers preferred, 0.80 to 1.25 | Unresolved |

## F06

**In adult solid-organ transplant recipients near the end of antiviral prophylaxis, does a reactive commercial QuantiFERON-CMV result versus a nonreactive result predict fewer later clinical CMV disease events within the first year after transplant?**

**Prediction** · Lower frequency of subsequent clinical disease. A ratio below 1 supports it.

**Answer** · Insufficient evidence. Only F06a addresses the question: 0.71 (0.28 to 1.83). Only the kidney study compared clinical CMV disease through week 52 by QuantiFERON-CMV status at the planned end of prophylaxis, and its interval allowed either lower or higher risk with a reactive result.

**Strongest rival** · Prior viral exposure and immune recovery could influence both reactivity and disease even though clinicians did not see the test result. One lung study allowed antigenemia alone to count as disease and the other compared prevention strategies for graft infection.

**What would change this** · An independent cohort could compare first-year clinical disease after testing at the end of prophylaxis, with clinicians blinded to results, similar lymphocyte counts and indeterminate tests kept separate. A similar estimate and interval would yield inconclusive replication within the same method.

**Negligible range** · 0.80 to 1.25. No pair is expected to be able to earn a negligible label with these slots, because F06a and F06b use the same method and F06c asks a different question.

**Studies** · The searches found 24 records, and 13 fit a slot. For each slot, the program picked the largest study left, whatever its result. [Every record and the reason](../inputs/screening.tsv)

| Study | People at screening | What it compared | Fits the question? | Method | Result used | As a ratio, in the question's order | Main error | Known before? | How much was read, and where the numbers are |
|---|---|---|---|---|---|---|---|---|---|
| F06a · NCT03443869 (PMID 41321121) | 409 | Adult donor-positive, recipient-negative kidney recipients without earlier CMV disease. Reactive versus nonreactive QuantiFERON-CMV at week 28, the planned end of prophylaxis, and subsequent investigator-reported disease through week 52. Indeterminates separate. | yes | marker | RR 0.714 (0.278 to 1.832) | 0.71 (0.28 to 1.83) | Prophylaxis arm, early discontinuation and prior viral detection could influence both reactivity and later risk. The direction of their combined effect is uncertain. Clinicians did not see the assay result. Which way this pushes the result is unclear | no | full: PMID 41321121, Table 2A, both prophylaxis arms, --counts 4 32 66 377. The week 28 analysis excludes 7 earlier cases from 467 tested and separates 14/51 indeterminates. Committee confirmation gives --counts 3 32 44 377, RR 0.803 (0.264–2.443), addressing case classification only. NCT03443869 compares the drugs. Figures and supplement unavailable. |
| F06b · Campos 2023 (PMID 37988247) | 38 | Lung recipients with reactive versus other day 90 QuantiFERON-CMV results and first-year disease defined by biopsy or antigenemia. Prophylaxis ended at three months for seropositive recipients and six for donor-positive, recipient-negative patients. | no | marker | None | na | The longer course coincided with lower reactivity. Ongoing prevention and higher underlying risk in that group could act in opposite directions. Which way this pushes the result is unclear | no | abstract: PMID 37988247, Abstract Methods and Results. The disease definition permits a pp65 antigenemia threshold alone. Eleven of 38 had the study endpoint. P=0.027 concerns this broader outcome without direction. The adjusted OR predicts reactivity. Article body, day 90 group sizes, event order, handling of indeterminates and clinical-only comparison unavailable. |
| F06c · Westall lung (PMID 30247316) | None for this comparison | Lung recipients assigned QuantiFERON-CMV-guided prophylaxis for 5–11 months versus five fixed months, comparing allograft infection through month 18. | no | random | None | na | The nested report notes variable sampling and additional investigations when symptoms arose. Unequal detection of allograft infection across policies could alter the contrast. Which way this pushes the result is unclear | no | abstract: PMID 30247316, Abstract Methods and Results, 118 randomized 1:2 to fixed versus guided treatment. Exact arm sizes and article body unavailable. The 80 who stopped at five months are compared on viraemia only. PMID 37313314 Study Population, Results and Figure 2 caption cover replication in 32 trial recipients over 18 months, combining indeterminate and negative. Figure images unavailable. |

- Studies too small to show a negligible effect: F06a.

**Direct evidence** · Controlled diagnostic readout versus subsequent clinical disease. A randomized testing strategy is a separate question. [What the codes mean](../../pilot-v2/protocol/READING.md)

| Study | Measurement and event | Direct evidence | Reason |
|---|---|---|---|
| F06a | Masked week 28 QuantiFERON-CMV → Investigator-reported disease in weeks 28–52 | linked, association, order before, risk set complete | Among recipients still disease-free at week 28, disease occurred in 4/32 reactive and 66/377 nonreactive patients. The interval allows differences in either direction. Of 586 participants, 119 lacked week 28 results. |
| F06b | Day 90 QuantiFERON-CMV → Investigator-defined CMV disease including antigenemia | linked, association, order unclear, risk set unclear | Day 90 reactivity was associated with the broader reported endpoint (P=0.027). No direction, ordering of cases, clinical-only analysis or risk set at testing is given. |
| F06c | QuantiFERON-CMV around month five → Viraemia and allograft infection only | unpaired | Among recipients who stopped prophylaxis at five months, fewer reactive patients developed viraemia. Neither report gives the clinical disease comparison. |

| Pair | Label | What the numbers show | Reason |
|---|---|---|---|
| F06a and F06b | Different questions | Not compared | The kidney trial began in 2018 after the Brazilian lung cohort enrolled in 2015–16. Both associations could reflect general immune recovery, but the lung abstract gives no direction or separate clinical disease result. |
| F06a and F06c | Different questions | Not compared | The multinational kidney trial and Australian lung trial enrolled different groups. Prior prophylaxis and viral exposure can distort the kidney marker comparison, whereas the randomized lung strategy may be affected by variability in detecting allograft infection. |
| F06b and F06c | Different questions | Not compared | The Brazilian and Australian lung cohorts are separate. Both involve variable prophylaxis, but its association with the Brazilian disease comparison cannot be aligned with the randomized Australian strategy from these reports. |

| What if? | Answer |
|---|---|
| Without F06a (NCT03443869) | Insufficient evidence. No study is left |
| Without the method: marker | Insufficient evidence. No study is left |
| Without studies someone knew before | Nothing to leave out |
| Without studies read only as an abstract, or not at all | Nothing to leave out |

## Other reports that fit

The screener checked only their abstracts. Only a 95% interval can contradict an answer, and only if that answer converged.

| Question | PMID | Study | People | What its abstract reports | 95% interval as a ratio, in the question's order | Contradicts the answer? |
|---|---|---|---|---|---|---|
| F01 | 32726528 | MELODY and phase 2b | 1,453 | Preterm infants assigned nirsevimab had 78.4% fewer RSV lower respiratory admissions through 150 days than placebo recipients. | 0.10 to 0.48 | No |
| F01 | 35235726 | MELODY and phase 2b | 1,490 | Among infants born at 35 weeks or later, the 150-day admission efficacy estimate was 62.1% with an interval spanning zero. | 0.13 to 1.09 | No |
| F01 | 36634694 | MELODY and phase 2b | 2,350 | Pooled phase 2b and MELODY data show 77.3% fewer RSV admissions with weight-based dosing, while MEDLEY assessed drug exposure. | 0.10 to 0.50 | No |
| F01 | 38333937 | López-Lacort 2024 | 148 | Spanish screening and test-negative analyses report at least 70% protection against RSV-positive admissions without confidence limits. | None given | Can't tell |
| F01 | 38457312 | NVSN (shares people or data with F01b) | 699 | Early US surveillance estimated 90% effectiveness against RSV hospitalization in first-season infants. | 0.04 to 0.25 | No |
| F01 | 38675765 | Navarre 2023 | 1,177 | Navarre reported 88.7% effectiveness against PCR-confirmed RSV admissions among October–December births offered nirsevimab at birth. | 0.04 to 0.30 | No |
| F01 | 38701823 | NIRSE-GAL | 10,259 | Galicia estimated 82.0% effectiveness against RSV admissions for seasonal and catch-up infants combined, excluding the older high-risk group. | 0.10 to 0.34 | No |
| F01 | 38840301 | Paireau 2024 | None for this comparison | The French test-negative study covered severe RSV bronchiolitis only in pediatric intensive care. | None given | Can't tell |
| F01 | 38857952 | Catalonia | 26,525 | In Catalonia, the adjusted hazard ratio for RSV bronchiolitis admission was 0.124 after immunization. | 0.09 to 0.18 | No |
| F01 | 38899631 | Agüera 2024 | 234 | Three hospitals estimated 81.0% effectiveness against first-season RSV admission, with the analytic subset unclear because ineligible infants also enrolled. | 0.09 to 0.39 | No |
| F01 | 39220460 | Madrid 2023 | 33,859 | Madrid estimated 87.6% adjusted effectiveness against RSV hospitalization at 150 days. | 0.05 to 0.32 | No |
| F01 | 39314944 | Yale New Haven | None for this comparison | Yale reports hospitalization effectiveness in eligible infants overall without a separate first-season estimate. | None given | Can't tell |
| F01 | 39652359 | NVSN (shares people or data with F01b) | 1,616 | In the infant subset of the 2023–24 US surveillance population, nirsevimab effectiveness against RSV hospitalization was 93%. | 0.03 to 0.18 | No |
| F01 | 39656748 | MELODY and phase 2b | None for this comparison | MELODY assessed viral coinfections through day 511 and reported hospitalizations by infection type. | None given | Can't tell |
| F01 | 39726670 | Lille maternity | None for this comparison | Lille measured newborn uptake and post-treatment adverse events without an RSV admission comparison. | None given | Can't tell |
| F01 | 39823640 | Catalonia | 15,341 | Catalonia reported an adjusted RSV bronchiolitis admission hazard ratio of 0.26 for seasonal births, with catch-up births discussed separately. | 0.17 to 0.39 | No |
| F01 | 39893316 | NCT04743609 | 383 | The French emergency department study gives confidence limits for visits but only describes hospitalization protection qualitatively. | None given | Can't tell |
| F01 | 39916606 | Spain at birth | 2,697 | The Spanish at-birth study estimated 78% effectiveness against PCR-confirmed admission by intention to treat, versus 71% in the separate catch-up study. | 0.18 to 0.27 | No |
| F01 | 40006722 | NIRSEGRAND | None for this comparison | Andalusia compared respiratory support, intensive care and other complications in infants already hospitalized with RSV. | None given | Can't tell |
| F01 | 40063022 | Yale New Haven | None for this comparison | The Yale analysis reports lower RSV admission odds among immunized eligible infants without separating first-season infants. | None given | Can't tell |
| F01 | 40074179 | Wadia 2024 | 284 | Western Australia reports 88.2% effectiveness against confirmed admission overall, with high-risk second-season children eligible but their inclusion unspecified. | 0.05 to 0.27 | No |
| F01 | 40379431 | HARMONIE (shares people or data with F01a) | 8,057 | HARMONIE reported 82.7% efficacy against RSV lower respiratory admissions through 180 days versus standard care. | 0.09 to 0.32 | No |
| F01 | 40513593 | NIRSE-CL | None for this comparison | Chile identified admissions by diagnostic codes chosen using RSV testing in previous seasons. | None given | Can't tell |
| F01 | 40872923 | Salerno 2024 | 582 | Salerno reports fewer RSV infections relative to earlier seasons without confidence limits for admission by immunization status. | None given | Can't tell |
| F01 | 40879409 | Navarre 2023 | 2,699 | Navarre estimated 79.5% effectiveness against PCR-confirmed RSV admissions across two groups of newborns each followed through February. | 0.10 to 0.41 | No |
| F01 | 40946115 | Catalonia | 51,154 | Catalonia describes a first-season analysis but gives admission risk ratio limits only for the cumulative two-season outcome. | None given | Can't tell |
| F01 | 40991289 | Epic Cosmos | None for this comparison | No PubMed abstract was available for the Epic Cosmos report. | None given | Can't tell |
| F01 | 41040536 | VISION 2023 | 1 | In the hospitalization subset from six US health systems, the test-negative estimate was 98% effectiveness against RSV admission. | 0.01 to 0.05 | No |
| F01 | 41104899 | Alaska and Southwest | 165 | The test-negative study in American Indian and Alaska Native children reports 86.0% first-season effectiveness without limits. | None given | Can't tell |
| F01 | 41104905 | Fusco 2025 | 208 | The Italian emergency department sample gives 78% effectiveness for RSV admission without confidence limits. | None given | Can't tell |
| F01 | 41165546 | Foggia 2024 | 256 | Foggia estimated 72.5% effectiveness in the hospitalized test-negative subset, 81.6% in the cohort and 84.4% by screening. | 0.13 to 0.58 | No |
| F01 | 41220615 | Furgier 2025 | 1,270 | The French 2024–25 test-negative study estimated 84.9% adjusted effectiveness against RSV bronchiolitis admission. | 0.11 to 0.20 | No |
| F01 | 41264267 | Romagna | 13,624 | The Italian comparison by prophylaxis within birth month gave a hospitalization hazard ratio of 0.11, separate from the before-and-after estimate. | 0.06 to 0.21 | No |
| F01 | 41320971 | VigiRSV | None for this comparison | VigiRSV reports effectiveness against admission among eligible children under two without a distinct first-season analysis. | None given | Can't tell |
| F01 | 41348586 | Zambrano 2025 | None for this comparison | The US critical care study estimated protection against intensive care admission and respiratory failure only. | None given | Can't tell |
| F01 | 41362152 | Campos Mena 2025 | 559 | Spanish surveillance estimated 65.5% adjusted effectiveness against PCR-confirmed RSV hospitalization in the 2024–25 season. | 0.22 to 0.55 | No |
| F01 | 41428474 | French national health data (shares people or data with F01c) | None for this comparison | French registry data compare infant nirsevimab with maternal RSVpreF vaccination as the alternative protection. | None given | Can't tell |
| F01 | 41474100 | Zurich nursery | None for this comparison | Zurich recorded newborn immunization uptake before discharge without subsequent RSV admission outcomes. | None given | Can't tell |
| F01 | 41540305 | Ferrari 2026 | None for this comparison | The Italian emergency study compares seasons for RSV positivity and groups infected infants by prophylaxis for severity outcomes. | None given | Can't tell |
| F01 | 41540924 | FluCAN-PAEDS | 416 | Australian surveillance estimated 83.1% effectiveness in the subset under one year in two jurisdictions with universal programs. | 0.09 to 0.33 | No |
| F01 | 41788029 | Spain at birth | 1,620 | In healthy term infants, first-season effectiveness was 84% in the at-birth study and 78% in the separate catch-up study. | 0.12 to 0.21 | No |
| F01 | 41820965 | Lazio primary care | None for this comparison | Lazio primary care records cover admissions for clinically diagnosed bronchiolitis of any cause. | None given | Can't tell |
| F01 | 41853777 | Quebec NAAT | 1,583 | Quebec gives hospital effectiveness intervals across ages and by clinical risk, with only impact and number needed to immunize for newborns. | None given | Can't tell |
| F01 | 41902182 | Manzoni 2024 | None for this comparison | The 19 Italian centers report admission odds by pathogen for children under two without a separate first-season estimate. | None given | Can't tell |
| F01 | 42022153 | Beijing 2024 | 2,258 | The Beijing matched subset had estimated effectiveness of 83.3% against RSV admission with a Bayesian 95% credible interval. | 0.03 to 0.67 | No |
| F01 | 42043258 | Castagno 2024 | None for this comparison | The Italian emergency study reports odds of a positive RSV swab and compares admission numbers across seasons. | None given | Can't tell |
| F01 | 42087574 | Liguria 2024 | None for this comparison | Liguria gives a test-negative hospitalization estimate for children under two without separating first-season infants. | None given | Can't tell |
| F01 | 42089248 | Australian Capital Territory | None for this comparison | The Australian study compares hospitalization patterns across program periods and reports breakthrough infections among recipients. | None given | Can't tell |
| F01 | 42096044 | Berlin 2024 | None for this comparison | Berlin counted admissions across seasons and immunization among already hospitalized children. | None given | Can't tell |
| F01 | 42107385 | French national health data (shares people or data with F01c) | None for this comparison | The French six-month comparison of nirsevimab with maternal vaccination excludes infants who received neither intervention. | None given | Can't tell |
| F01 | 42149577 | French national health data (shares people or data with F01c) | None for this comparison | No PubMed abstract was available for this French national health data report. | None given | Can't tell |
| F01 | 42319655 | Medina Muñoz 2026 | None for this comparison | The primary care study compares all lower respiratory admissions across eras without confirmed RSV outcomes by individual receipt. | None given | Can't tell |
| F01 | 42336142 | Kimoto 2026 | None for this comparison | Japanese follow-up records five RSV hospitalizations among nirsevimab recipients without an untreated group. | None given | Can't tell |
| F01 | 42396301 | Yale New Haven | 1 | Yale reports a 95% credible interval for 77.2% hospitalization effectiveness at six months, with first-season status unclear for that time-specific analysis. | 0.12 to 0.40 | No |
| F01 | 42399582 | Madrid 2023 | None for this comparison | Madrid’s cost-benefit analysis reports utilization and financial returns without a separate RSV admission estimate. | None given | Can't tell |
| F01 | 42480569 | French national health data (shares people or data with F01c) | None for this comparison | The French analysis measures hospitalization for invasive pneumococcal disease after infant immunization. | None given | Can't tell |
| F01 | 42488228 | Inner Mongolia | 158 | The preterm cohort reports RSV readmissions only in the untreated group without confidence limits. | None given | Can't tell |
| F01 | 42560328 | Ahmed 2026 | None for this comparison | This primary care study estimates reductions in antibiotic prescribing during RSV admissions. | None given | Can't tell |
| F01 | 42562126 | Treston Republic of Ireland | 165 | Admission effectiveness was 90.7% for the Republic of Ireland subset receiving the nirsevimab program, while Northern Ireland assessed maternal vaccination. | 0.04 to 0.19 | No |
| F01 | 42573985 | French national health data (shares people or data with F01c) | None for this comparison | The French 2024 and 2023 cohorts both report full-year hospitalization outcomes, with additional second-year follow-up for 2023. | None given | Can't tell |
| F01 | 42654750 | Campania 2025 | 1,554 | The four Italian hospitals observed one confirmed RSV bronchiolitis case in each group without an admission interval. | None given | Can't tell |
| F01 | 42666909 | Spatuzzo 2024 | None for this comparison | Thirty Italian hospitals compared all-cause bronchiolitis admissions by season and examined immunization within hospitalized cases. | None given | Can't tell |
| F01 | 42734914 | SPRINT-KIDS | 843 | The Canadian test-negative study estimated 79% adjusted effectiveness in the hospitalization subset, with intensive care reported separately. | 0.13 to 0.34 | No |
| F01 | 42794209 | Western Sicily newborns | None for this comparison | The Sicilian newborn study reports RSV detection among tested infants while the separate Palermo study assesses coinfections during hospitalization. | None given | Can't tell |
| F01 | 42797813 | Auriti 2026 | 737 | The 88-center Italian study reports 78.3% adjusted effectiveness against RSV admission without confidence limits. | None given | Can't tell |
| F01 | 42925481 | Kaiser Northern California | 6,920 | In the matched term infant subset in California, nirsevimab versus no protection showed 73.8% admission effectiveness alongside a separate maternal vaccine comparison. | 0.10 to 0.67 | No |
| F01 | 43083805 | Udine | None for this comparison | Udine identified RSV admissions from discharge diagnoses and separately followed babies immunized in the preceding campaign. | None given | Can't tell |
| F01 | 43111486 | NIRSE-GAL | None for this comparison | The Galician study compares oxygen use and other clinical features among RSV admissions with and without breakthrough infection. | None given | Can't tell |
| F01 | 43142739 | French national health data (shares people or data with F01c) | None for this comparison | The French preterm study compares nirsevimab with palivizumab, both active treatments. | None given | Can't tell |
| F01 | 43147585 | Yale New Haven | 1 | Yale reports 78.2% admission effectiveness at six months with a 95% credible interval, without separating first-season infants in that estimate. | 0.12 to 0.38 | No |
| F01 | 43194397 | Shanghai | 4,824 | Shanghai reported 93.76% seasonal hospitalization effectiveness in the matched subset without specifying first-season status. | 0.01 to 0.47 | No |
| F02 | 19491086 | Okayama 2007 | None for this comparison | The Okayama study reports febrile neutropenia and need for G-CSF by age without a primary prophylaxis comparison. | None given | Can't tell |
| F02 | 20232087 | Chan 2006 | None for this comparison | The reported risk ratio compares febrile neutropenia only in the first cycle of TC. | None given | Can't tell |
| F02 | 21565521 | Freyer 2011 | None for this comparison | The French series in women over 70 reports overall toxicities and the percentage receiving prophylaxis separately. | None given | Can't tell |
| F02 | 21818673 | Roswell Park | None for this comparison | All Roswell Park patients received pegfilgrastim on day three, with eight febrile neutropenia cases. | None given | Can't tell |
| F02 | 24342730 | Wisconsin Oncology Network | None for this comparison | The dose-dense TC feasibility study used pegfilgrastim after every cycle in a single treatment group. | None given | Can't tell |
| F02 | 25330205 | Davidoff Center | None for this comparison | The Davidoff series reports 13 affected patients under planned day-eight and day-twelve support without a comparison group. | None given | Can't tell |
| F02 | 26939922 | Sulpher 2006 | None for this comparison | The prescribing study compares febrile neutropenia by era and pools antibiotic and growth factor prophylaxis. | None given | Can't tell |
| F02 | 27628549 | Yanai 2016 | None for this comparison | All seven TC recipients received pegfilgrastim, as did the separate FEC group. | None given | Can't tell |
| F02 | 27646945 | Agiro 2008 | None for this comparison | The claims analysis measures hospitalization for neutropenia, infection or fever within 21 days of starting TC. | None given | Can't tell |
| F02 | 28371190 | Chow 2004 | None for this comparison | The multinational TC analysis compares hematologic toxicity by ethnicity and reports G-CSF uptake in each group. | None given | Can't tell |
| F02 | 30099602 | REaCT-TC | None for this comparison | The feasibility trial pools first febrile events across the randomized ciprofloxacin and G-CSF groups. | None given | Can't tell |
| F02 | 32687266 | RECOVER | None for this comparison | The phase three trial compares eflapegrastim with pegfilgrastim for duration of severe neutropenia. | None given | Can't tell |
| F02 | 32761893 | Zardawi | None for this comparison | The review of secondary G-CSF reports only an overall TC febrile neutropenia rate across prophylaxis groups. | None given | Can't tell |
| F02 | 32827162 | Barrett pharmacokinetics | None for this comparison | The single-arm pharmacokinetic study and two active-comparator trials examine neutrophil counts during supported TC. | None given | Can't tell |
| F02 | 33146835 | Kimura 2020 | 205 | Adjuvant TC patients had febrile neutropenia rates of 5.0% with G-CSF and 41.1% without prophylaxis, with no interval. | None given | Can't tell |
| F02 | 33268733 | Nohara 2014 | 22 | The series gives TC febrile neutropenia counts overall and after excluding patients on prophylaxis without confidence limits. | None given | Can't tell |
| F02 | 33585350 | Jeon 2021 | 201 | The three-group study reports no febrile events on primary pegfilgrastim versus 15.7% without prophylaxis, with no interval. | None given | Can't tell |
| F02 | 33977742 | Zhang 2018 | None for this comparison | The Chinese TC study compares febrile neutropenia with two doses of primary pegfilgrastim. | None given | Can't tell |
| F02 | 34795128 | Kakogawa | None for this comparison | The postoperative series compares neutropenia across TC and EC regimens without a febrile outcome by prophylaxis. | None given | Can't tell |
| F02 | 34870568 | HIRA 2018 | None for this comparison | Korean claims identify factors associated with starting prophylactic G-CSF after the first TC cycle. | None given | Can't tell |
| F02 | 36261264 | Princess Margaret Hong Kong | 231 | Princess Margaret Hospital reported a febrile neutropenia risk ratio of 0.45 for primary G-CSF versus no primary support during adjuvant TC. | 0.25 to 0.81 | No |
| F02 | 36701846 | RECOVER | None for this comparison | Pooled RECOVER and ADVANCE results compare the duration of severe neutropenia between two active growth factors. | None given | Can't tell |
| F02 | 38194162 | NCT01648322 | None for this comparison | The dose-finding trial assigns active growth factors to all TC and TAC recipients and reports four febrile events overall. | None given | Can't tell |
| F02 | 39187320 | Nagoya Tokushukai | None for this comparison | The Nagoya analysis compares suspected COVID-19 symptoms across supported and unsupported chemotherapy cycles. | None given | Can't tell |
| F02 | 40964460 | Aichi Medical University | None for this comparison | The Aichi study reports a confidence interval for grade three or four neutrophil count decreases without a febrile neutropenia interval. | None given | Can't tell |
| F03 | 35288376 | VACCIMMUN (shares people or data with F03b) | None for this comparison | The methotrexate pause study reports neutralizing antibody responses after the second vaccine dose. | None given | Doesn't apply |
| F03 | 35772416 | VROOM (shares people or data with F03a) | 254 | The VROOM interim subset showed a geometric mean ratio of 2.19 for four-week anti-RBD titers with a two-week pause versus continuation. | 1.57 to 3.04 | Doesn't apply |
| F03 | 36320825 | MIVAC I | None for this comparison | MIVAC I paused methotrexate after both primary doses and MIVAC II after the second alone, with both assessing response after dose two. | None given | Doesn't apply |
| F03 | 38291047 | Martínez-Fleta 2024 | None for this comparison | The arthritis trial reports anti-RBD responses after holding methotrexate for one or two weeks after each dose without separate booster estimates. | None given | Doesn't apply |
| F03 | 39527783 | Isnardi 2024 | None for this comparison | No PubMed abstract was available for the Isnardi report. | None given | Doesn't apply |
| F03 | 40327760 | VROOM (shares people or data with F03a) | 383 | The 383-person VROOM report gives a four-week anti-RBD geometric mean ratio of 2.08 after a two-week interruption versus continuation. | 1.59 to 2.70 | Doesn't apply |
| F04 | 33824157 | Grupper | None for this comparison | The study links age and lymphocyte counts to low antibody levels about a month after dose two. | None given | Doesn't apply |
| F04 | 33918085 | Jahn | None for this comparison | The 72-person dialysis sample shows lower antibody responses in older patients two weeks after dose two. | None given | Doesn't apply |
| F04 | 33999200 | Simon 2021 | None for this comparison | The 21-day assessment compares spike titers in dialysis patients and controls and examines prior hepatitis B vaccine responses. | None given | Doesn't apply |
| F04 | 34031181 | Heidelberg 2021 | None for this comparison | Heidelberg compared anti-S1 and neutralizing antibodies in dialysis patients and healthy controls after each of two doses. | None given | Doesn't apply |
| F04 | 34112706 | Bertrand 2021 | None for this comparison | The investigators compared post-vaccination spike antibodies and T cells in dialysis and kidney transplant recipients. | None given | Doesn't apply |
| F04 | 34131023 | Rincon-Arevalo 2021 | None for this comparison | B-cell profiles and delayed anti-S1 responses were assessed in dialysis, transplant and control groups. | None given | Doesn't apply |
| F04 | 34174364 | Hospital Clínic Barcelona | None for this comparison | Barcelona measured antibody and CD4 responses three weeks after vaccination in three dialysis units. | None given | Doesn't apply |
| F04 | 34284044 | ROMANOV | None for this comparison | The study compares immune responses in dialysis patients with and without prior infection and in healthy volunteers. | None given | Doesn't apply |
| F04 | 34473256 | Sunnybrook | None for this comparison | Toronto reports two infections after dose two without comparing case risk across prior antibody levels. | None given | Doesn't apply |
| F04 | 34485347 | Heidelberg 2021 | None for this comparison | The dual-center study compares antibody levels after infection alone, vaccination alone and both. | None given | Doesn't apply |
| F04 | 34569677 | SEHA Kidney Care | 270 | The Sinopharm study reports seroconversion and case fatality without an interval for breakthrough infection by antibody level. | None given | Doesn't apply |
| F04 | 34603700 | LMU Munich | None for this comparison | The outpatient dialysis study relates prior infection and immunosuppression to spike levels three to six weeks after vaccination. | None given | Doesn't apply |
| F04 | 34603701 | Giot 2021 | None for this comparison | The 90-patient study compares neutralizing antibodies among early and late responders without subsequent infection results. | None given | Doesn't apply |
| F04 | 34610031 | Bachelet 2021 | None for this comparison | The vaccination campaign analysis identifies predictors of seroconversion and extreme RBD titers after two or three doses. | None given | Doesn't apply |
| F04 | 34666683 | Melin 2021 | None for this comparison | The 50-person study compares T-cell activity across spike antibody categories seven to fifteen weeks after vaccination. | None given | Doesn't apply |
| F04 | 34696238 | Heidelberg 2021 | None for this comparison | The 12-week study compares S1 antibodies and neutralization across two dialysis modalities and healthy controls. | None given | Doesn't apply |
| F04 | 34741418 | Murt hemodialysis | None for this comparison | The study compares two vaccine types and describes protection after seroconversion without infection risks by antibody group. | None given | Doesn't apply |
| F04 | 34904856 | US Renal Care (shares people or data with F04a) | 336 | The abstract mentions odds but labels the first comparison a rate ratio of 11.6 for RBD below 10 versus at least 23, excluding the middle group. | 0.03 to 0.29 | Doesn't apply |
| F04 | 34925359 | Vienna peritoneal | None for this comparison | The 39 patients on peritoneal dialysis had spike titers and side effects measured after each Moderna dose. | None given | Doesn't apply |
| F04 | 34978050 | Ionita 2021 | None for this comparison | Five centers compared antibodies after two mRNA vaccines by prior infection and comorbidity. | None given | Doesn't apply |
| F04 | 34988942 | COVIReD | None for this comparison | Higher antibody levels predicted fewer infections in the mixed renal and staff study without a dialysis-specific interval. | None given | Doesn't apply |
| F04 | 34989097 | Kuwait | 138 | The study reports seven post-vaccine cases among responders and nonresponders without a comparison interval. | None given | Doesn't apply |
| F04 | 34989454 | Murt peritoneal | None for this comparison | The dialysis modality study reports no infections during three months of follow-up after inactivated vaccination. | None given | Doesn't apply |
| F04 | 35004771 | Weigert 2021 | None for this comparison | The Portuguese cohort tracked antibody waning to day 180 and its relationship to early titers. | None given | Doesn't apply |
| F04 | 35011801 | Berar-Yanay | None for this comparison | The investigators compare six-month antibody persistence after vaccination and infection in dialysis patients and staff. | None given | Doesn't apply |
| F04 | 35056015 | Boedecker-Lips | None for this comparison | Six-month antibody and cellular responses were compared in dialysis patients, transplant recipients and controls. | None given | Doesn't apply |
| F04 | 35056453 | Affeldt | None for this comparison | The retrospective analysis reports vaccine-specific seroconversion rates in dialysis and transplant recipients. | None given | Doesn't apply |
| F04 | 35099023 | Kohmer | None for this comparison | Spike levels after two Pfizer doses and a Moderna booster were compared with neutralization thresholds. | None given | Doesn't apply |
| F04 | 35104884 | Boudhabhay | 53 | The printed infection OR of 0.046 is coded with <205 BAU/mL first, though cases had lower median titers and the reference group is unclear. | 3.45 to 500.00 | Doesn't apply |
| F04 | 35133533 | Shimoochiai Clinic | None for this comparison | The dialysis serology study examines age and smoking, while a separate hospital sample compares the severity of breakthrough illness. | None given | Doesn't apply |
| F04 | 35143540 | Bassi | None for this comparison | The study relates low antibody avidity to weaker neutralization and follows neutralization over time without an infection analysis. | None given | Doesn't apply |
| F04 | 35172312 | Meir Medical Center | None for this comparison | The optional third-dose study relates earlier IgG levels to booster response and nutritional markers. | None given | Doesn't apply |
| F04 | 35175577 | Meir Medical Center | 98 | Lower spike levels accompanied Delta breakthrough infections, but the confidence interval addresses all-cause mortality. | None given | Doesn't apply |
| F04 | 35203113 | Hannover CoCo | None for this comparison | The German follow-up compares serum, saliva and cellular responses at three and sixteen weeks after dose two. | None given | Doesn't apply |
| F04 | 35214797 | Taipei N202106049 | None for this comparison | The AstraZeneca cohort examines delayed RBD response, age and B-cell differences between responders and nonresponders. | None given | Doesn't apply |
| F04 | 35313586 | US Renal Care (shares people or data with F04a) | None for this comparison | December RBD measurements were linked to subsequent infection during the Omicron surge. | None given | Doesn't apply |
| F04 | 35318291 | DiaCoVAb | None for this comparison | The study reports delayed IgG responses after two doses and higher seropositivity after a booster. | None given | Doesn't apply |
| F04 | 35327438 | Kwiatkowska | 281 | The Polish study reports predictors of vaccine response and mortality without an interval for infection by earlier antibody level. | None given | Doesn't apply |
| F04 | 35335065 | Biedunkiewicz | None for this comparison | One protocol tracks six-month spike antibody waning and another examines the response to a third dose. | None given | Doesn't apply |
| F04 | 35371449 | Hospital Clínic Barcelona | None for this comparison | No PubMed abstract was available for this Barcelona report. | None given | Doesn't apply |
| F04 | 35373105 | NCT04743947 | None for this comparison | The study compares IgG and neutralizing antibody levels after two doses across three kidney health groups. | None given | Doesn't apply |
| F04 | 35438849 | Aoun | None for this comparison | Two vaccinated patients developed COVID-19 within five months without an infection comparison by earlier titer. | None given | Doesn't apply |
| F04 | 35455248 | Salford Royal | None for this comparison | Salford reports Delta and Omicron infections separately as case counts without an earlier antibody comparison for Delta. | None given | Doesn't apply |
| F04 | 35455353 | LMU Munich | None for this comparison | Six dialysis centers report spike antibody decline over six months and its association with earlier titers. | None given | Doesn't apply |
| F04 | 35582560 | Bai | None for this comparison | The study compares antibody responses to inactivated vaccines and reports no dialysis patient infections through week three. | None given | Doesn't apply |
| F04 | 35632450 | Simon 2021 | None for this comparison | A third-dose assessment compares antibody and T-cell responses according to response to the initial two doses. | None given | Doesn't apply |
| F04 | 35683580 | Tillmann | None for this comparison | The repeated-dose analysis reports predictors of vaccine nonresponse and separately describes Omicron breakthrough cases. | None given | Doesn't apply |
| F04 | 35746567 | Prasithsirikul | None for this comparison | The investigators compare spike IgG after ChAdOx1 vaccination with levels after recovery over three months. | None given | Doesn't apply |
| F04 | 35746575 | Herman-Edelstein | None for this comparison | The study reports booster responses against Delta and Omicron and infection trends after a second booster. | None given | Doesn't apply |
| F04 | 35850101 | Meir and Shaare Zedek | None for this comparison | The 106-patient study compares infections by receipt of three versus four doses without an antibody-based risk comparison. | None given | Doesn't apply |
| F04 | 35888612 | Cappuccilli | None for this comparison | In previously infected dialysis and transplant patients, peak antibody response occurred three months after dose two. | None given | Doesn't apply |
| F04 | 35962641 | Alirezaei | None for this comparison | The Sinopharm cohort reports seroconversion by previous COVID-19 history in 90 hemodialysis patients. | None given | Doesn't apply |
| F04 | 35973733 | US Renal Care (shares people or data with F04a) | None for this comparison | The nationwide RBD analysis covers documented infections only during Omicron predominance. | None given | Doesn't apply |
| F04 | 35999964 | Dimitrov hemodialysis | None for this comparison | The 851-patient hemodialysis study reports antibody threshold attainment after two different mRNA vaccines. | None given | Doesn't apply |
| F04 | 36011725 | NephroCare Portugal | None for this comparison | The Portuguese network compares spike antibody levels after vaccination with levels six months after recovery. | None given | Doesn't apply |
| F04 | 36016216 | COVIIMP | None for this comparison | A fourth-dose study relates breakthrough cases to earlier Omicron neutralization capacity. | None given | Doesn't apply |
| F04 | 36147708 | SENCOVAC | None for this comparison | The analysis identifies prior breakthrough infection and booster timing as predictors of nine-month titers. | None given | Doesn't apply |
| F04 | 36152219 | Laham | None for this comparison | The Argentine schedule comparison assumes protection at an RBD threshold without reporting subsequent illness. | None given | Doesn't apply |
| F04 | 36210878 | Virginia Dialysis | None for this comparison | Virginia modeled monthly antibody decline and projected ten-month levels without an infection outcome. | None given | Doesn't apply |
| F04 | 36277581 | Patnaik | None for this comparison | The Indian third-wave study reports an interval for overall infection frequency only and no association with baseline seropositivity. | None given | Doesn't apply |
| F04 | 36298603 | SENCOVAC | None for this comparison | The SENCOVAC peritoneal dialysis analysis links prior titers to later titers and describes two mild COVID-19 cases. | None given | Doesn't apply |
| F04 | 36337280 | Melin 2021 | None for this comparison | The study follows 40 participants through dose three for spike antibodies and cellular reactivity. | None given | Doesn't apply |
| F04 | 36351730 | Fukushima 2021-116 | None for this comparison | Fukushima compared S1 titers and neutralization in dialysis patients and matched community residents. | None given | Doesn't apply |
| F04 | 36376790 | Wakai | None for this comparison | The Japanese follow-up defines an event as falling below an assumed antibody threshold without measuring infections. | None given | Doesn't apply |
| F04 | 36603567 | Mirioglu | None for this comparison | The vaccine comparison describes five breakthrough infections without separating them by earlier RBD response. | None given | Doesn't apply |
| F04 | 36711520 | Chang Illinois | None for this comparison | The Illinois study reports cellular predictors of post-vaccine spike IgG and its persistence at six months. | None given | Doesn't apply |
| F04 | 36809164 | Ling | None for this comparison | Taiwanese follow-up after two AstraZeneca doses compares RBD levels with neutralization of three virus variants. | None given | Doesn't apply |
| F04 | 36843062 | Bhadauria | None for this comparison | The Covishield study examines antibody increases in patients with symptomatic, asymptomatic or no prior infection. | None given | Doesn't apply |
| F04 | 36846515 | UMIN000047032 | None for this comparison | The Japanese study compares vaccinated dialysis patients with health workers and identifies factors associated with low antibody titers. | None given | Doesn't apply |
| F04 | 36851137 | Fukushima 2021-116 | None for this comparison | The 58-patient study tracks S1 antibody and neutralization peaks after two different third-dose products. | None given | Doesn't apply |
| F04 | 36993760 | Dialysis Clinic Inc (shares people or data with F04b) | None for this comparison | Monthly antibody rises identified possible undiagnosed infections in two-dose and three-dose groups. | None given | Doesn't apply |
| F04 | 37042666 | Bnaya | None for this comparison | The reported infection odds ratio compares hemodialysis with peritoneal dialysis despite similar antibody responses. | None given | Doesn't apply |
| F04 | 37111331 | Gonzalez-Perez | None for this comparison | Antibody and cellular responses were compared with healthy volunteers three months after doses two and three. | None given | Doesn't apply |
| F04 | 37112627 | Narongkiatikhun | None for this comparison | The study compares day-28 seroconversion after three CoronaVac and AstraZeneca vaccine combinations. | None given | Doesn't apply |
| F04 | 37366653 | Croatian centers | None for this comparison | The dialysis study reports infection odds by dialysis duration and survival by serologic response without a separate spike-binding risk estimate. | None given | Doesn't apply |
| F04 | 37376510 | Vienna peritoneal | None for this comparison | The peritoneal dialysis follow-up reports eight Omicron infections and predictors of post-booster antibody levels. | None given | Doesn't apply |
| F04 | 37427909 | Bonell | None for this comparison | The 57-patient study describes milder infections after dose three without comparing infection risk by prior titers. | None given | Doesn't apply |
| F04 | 37514977 | Taipei N202106049 | None for this comparison | Age- and sex-matched vaccine groups were compared on RBD seroconversion at several thresholds. | None given | Doesn't apply |
| F04 | 37515030 | Toda booster | None for this comparison | Investigators measured antibodies three weeks after breakthrough infection or booster immunization. | None given | Doesn't apply |
| F04 | 37515067 | He | None for this comparison | Monthly RBD measurements tracked response by infection history and two incident cases were reported without earlier titer comparisons. | None given | Doesn't apply |
| F04 | 37568385 | Werzowa | None for this comparison | The 110-patient study compares earlier antibody levels in patients with and without Omicron-era infections. | None given | Doesn't apply |
| F04 | 37718617 | CoviDial | 121 | CoviDial reports lower month-three titers among 15 subsequent cases with P values but no comparison interval. | None given | Doesn't apply |
| F04 | 37766105 | Ovcar | None for this comparison | After a bivalent booster, the study reports neutralization of Omicron BA.5 and eleven infections over six months. | None given | Doesn't apply |
| F04 | 37770324 | Chen | None for this comparison | The cohort reports Omicron-era infection by vaccination status and mortality by RBD antibody category. | None given | Doesn't apply |
| F04 | 37773791 | Choi | None for this comparison | The Korean study follows antibody persistence for a year after vaccination and examines the effect of a third dose. | None given | Doesn't apply |
| F04 | 37779449 | Duarte | None for this comparison | The Portuguese study identifies comorbidity, sex and catheter use as predictors of weak vaccine response. | None given | Doesn't apply |
| F04 | 37786901 | Dialysis Clinic Inc (shares people or data with F04b) | None for this comparison | The national provider analysis uses antibody increases to identify missed infections after two and three doses. | None given | Doesn't apply |
| F04 | 37847518 | BOOST KIDNEY | None for this comparison | The Toronto kidney trial reports infection hazards by randomized booster product across patients with and without dialysis. | None given | Doesn't apply |
| F04 | 37896987 | Joo | None for this comparison | The study compares three and four doses and describes lower prior antibody levels in four severe cases. | None given | Doesn't apply |
| F04 | 38035061 | Cheng Taiwan | None for this comparison | Taiwan’s extended-interval study measures seroconversion after a Moderna booster following two AstraZeneca doses. | None given | Doesn't apply |
| F04 | 38082556 | Benning | None for this comparison | The 42-person dialysis study examines the effects of infection history on responses to a fifth bivalent vaccine dose. | None given | Doesn't apply |
| F04 | 38326340 | Bronder | None for this comparison | Dialysis and matched controls underwent immune testing before and shortly after an Omicron BA.4/5 vaccine. | None given | Doesn't apply |
| F04 | 38357484 | Virginia Dialysis | None for this comparison | Post-booster infection was examined as a cause of changing antibody levels in the monthly follow-up series. | None given | Doesn't apply |
| F04 | 38400119 | Baralić | None for this comparison | The peritoneal dialysis study tracks serum and effluent IgG and describes reinfection among unvaccinated patients. | None given | Doesn't apply |
| F04 | 38497683 | Amari | None for this comparison | Five measurements compare antibody levels around the third vaccine dose with those in age- and sex-matched controls. | None given | Doesn't apply |
| F04 | 38543942 | COVIIMP | None for this comparison | The fifth-dose analysis compares Omicron neutralization after adapted vaccination and breakthrough infection. | None given | Doesn't apply |
| F04 | 38656290 | Chang Illinois | None for this comparison | The investigators link cellular markers and early spike IgG to antibody responses six months later. | None given | Doesn't apply |
| F04 | 38681012 | Madras Medical College | None for this comparison | The Madras cohort reports seroconversion in initially antibody-negative patients after Covaxin or Covishield. | None given | Doesn't apply |
| F04 | 38700302 | Balwani | None for this comparison | Among 50 patients receiving Covishield, prior infection predicted higher antibody levels after dose two. | None given | Doesn't apply |
| F04 | 38872127 | De Bouver | None for this comparison | The multicenter study compares antibodies following infection and vaccination in dialysis, transplant and control groups. | None given | Doesn't apply |
| F04 | 39048466 | Mai | None for this comparison | The study evaluates immunity after BA.5 infection and risk factors for later XBB reinfection. | None given | Doesn't apply |
| F04 | 39055736 | Monash Health | None for this comparison | The mixed kidney cohort links breakthrough illness to changes in antibodies between doses without a dialysis-specific risk estimate. | None given | Doesn't apply |
| F04 | 39066376 | Benning | None for this comparison | The bivalent vaccine follow-up describes 13 breakthrough cases among 40 recipients over a year. | None given | Doesn't apply |
| F04 | 39066439 | Dia-Vacc | None for this comparison | Dia-Vacc relates prior infection to antibody decline from two to nine months after vaccination. | None given | Doesn't apply |
| F04 | 39238641 | Fukushima 2021-116 | None for this comparison | In 28 hemodialysis patients, the study tracked the rise and timing of peak IgG after dose four. | None given | Doesn't apply |
| F04 | 39397907 | Hangzhou | None for this comparison | Hangzhou measured RBD antibody levels after infection in 2023 and grouped patients by prior vaccination. | None given | Doesn't apply |
| F04 | 39460317 | Claude Galien Hospital | None for this comparison | The 117-patient study identifies three clinical profiles with differing anti-spike responses to vaccination. | None given | Doesn't apply |
| F04 | 39482652 | Dimitrov peritoneal | None for this comparison | The 88-person peritoneal dialysis cohort links dialysis dose to the likelihood of adequate antibody responses. | None given | Doesn't apply |
| F04 | 39608249 | Gemander | None for this comparison | The study compares clinical predictors of vaccine response in dialysis recipients with and without prior infection. | None given | Doesn't apply |
| F04 | 39704990 | Claude Galien Hospital | None for this comparison | No PubMed abstract was available for this Claude Galien Hospital report. | None given | Doesn't apply |
| F04 | 39771974 | INCORT | None for this comparison | The Dominican study reports antibody patterns by vaccine, renal treatment and infection history. | None given | Doesn't apply |
| F04 | 39819737 | Hannover CoCo | None for this comparison | The German dialysis study compares response to hepatitis B and COVID-19 vaccines in 64 participants. | None given | Doesn't apply |
| F04 | 39852786 | Wall | None for this comparison | The investigators assess spike antibody function by vaccine platform and prior infection in dialysis patients and controls. | None given | Doesn't apply |
| F04 | 39990910 | Karaba | None for this comparison | The community dialysis cohort compares cellular and antibody responses during the Omicron period with healthy controls. | None given | Doesn't apply |
| F04 | 40654016 | Malaya Medical Centre | None for this comparison | The Malaya study examines seroconversion, cellular responses and associated clinical factors in kidney patients. | None given | Doesn't apply |
| F04 | 40908164 | Ling | None for this comparison | The four-dose study compares RBD titers and variant neutralization according to the product used for dose three. | None given | Doesn't apply |
| F04 | 40955097 | Far Eastern Memorial | None for this comparison | The 498-patient cohort tracks antibody persistence after repeated vaccination and breakthrough infection. | None given | Doesn't apply |
| F04 | 41012138 | Colavita | None for this comparison | The study links earlier titers to infections after dose three through May 2022 without separating pre-Omicron risk. | None given | Doesn't apply |
| F04 | 41012168 | INCORT | None for this comparison | The study models vaccine antibody responses in relation to prior SARS-CoV-2 and seasonal coronavirus exposure. | None given | Doesn't apply |
| F04 | 42819460 | Ling | None for this comparison | The bivalent vaccine study compares antibody and cellular responses through three months against those of matched healthy adults. | None given | Doesn't apply |
| F05 | 8940228 | Glesby | None for this comparison | The 42-person saline-controlled trial reports HIV viral load and CD4 changes after vaccination. | None given | Doesn't apply |
| F05 | 9682356 | Tasker 1998 | None for this comparison | The 47-person placebo trial follows HIV RNA and CD4 percentages for three months after influenza vaccination. | None given | Doesn't apply |
| F05 | 11360221 | New York residential facility | None for this comparison | The residential outbreak report gives subgroup effectiveness for influenza-like illness without a separate laboratory-confirmed comparison. | None given | Doesn't apply |
| F05 | 15929703 | Ranieri | 150 | The study reports influenza in 13.3% with both vaccines and 61.6% without vaccination, with no interval or confirmation method. | None given | Doesn't apply |
| F05 | 16104444 | Gabutti | None for this comparison | The 37-person trial compares seroconversion after conventional and MF59-adjuvanted subunit vaccines. | None given | Doesn't apply |
| F05 | 18003811 | Durando | None for this comparison | The 2005–06 trial measured antibody and cellular responses to Fluad and Agrippal without an unvaccinated group. | None given | Doesn't apply |
| F05 | 21795458 | Viganò | None for this comparison | Young participants all received seasonal vaccine while the trial varied the number of pandemic vaccine doses. | None given | Doesn't apply |
| F05 | 21872629 | Cooper ORS | None for this comparison | This report gives the incidence of oculorespiratory syndrome after influenza vaccination. | None given | Doesn't apply |
| F05 | 22162988 | NCT00764998 (shares people or data with F05a) | None for this comparison | The Canadian economic analysis models influenza-like illness for three dosing schedules and prior practice. | None given | Doesn't apply |
| F05 | 22180525 | NCT00764998 (shares people or data with F05a) | None for this comparison | The 2008–09 trial analysis relates vitamin D supplementation to antibody responses in vaccine recipients. | None given | Doesn't apply |
| F05 | 22832261 | Ansaldi | None for this comparison | The 54-person trial compares antibody responses to intradermal low-dose and intramuscular standard-dose vaccines. | None given | Doesn't apply |
| F05 | 23277897 | NCT01262846 | None for this comparison | The Philadelphia trial compared seroprotection after two trivalent dose levels without measuring clinical influenza. | None given | Doesn't apply |
| F05 | 26431466 | Seo | None for this comparison | The three-hospital trial reports one-month antibody and cellular responses to three influenza vaccine formulations. | None given | Doesn't apply |
| F05 | 26486702 | NCT01538940 | None for this comparison | The Bangkok trial measured seroconversion after standard-dose intradermal or intramuscular vaccine. | None given | Doesn't apply |
| F05 | 26810556 | San Diego VA | None for this comparison | San Diego compared early with late vaccination across multiple seasons using a mixed influenza and influenza-like illness outcome. | None given | Doesn't apply |
| F05 | 27129426 | NCT01205581 | None for this comparison | The pediatric and young adult trial reports serologic responses to high versus standard doses in the HIV and cancer groups. | None given | Doesn't apply |
| F05 | 31911146 | NCT01527825 | None for this comparison | The Soweto pregnancy trial compares maternal seroconversion across three active seasonal schedules. | None given | Doesn't apply |
| F05 | 35514992 | MatFlu HIV | None for this comparison | The MatFlu analysis assesses antibody functions in pregnant women with and without HIV, with clinical protection discussed as background. | None given | Doesn't apply |
| F05 | 38526550 | NCT02707692 | None for this comparison | The placebo-controlled crossover trial measured changes in HIV reservoirs after influenza and pneumococcal vaccination. | None given | Doesn't apply |
| F05 | 42753388 | TCTR20230501002 | None for this comparison | The quadrivalent vaccine trial gives odds ratios for seroprotection across dose levels without clinical influenza outcomes. | None given | Doesn't apply |
| F06 | 19422346 | Kumar 2009 | 108 | Symptomatic CMV occurred in 2 of 38 responders and 16 of 70 nonresponders, with a P value but no interval. | None given | Doesn't apply |
| F06 | 23196955 | NCT00817908 | 112 | The D+/R− cohort reports 12-month disease by test result and gives intervals only for predictive values. | None given | Doesn't apply |
| F06 | 27496465 | Tarasewicz 2016 | None for this comparison | The kidney study compares indeterminate tests with pooled reactive and nonreactive results, largely after infection treatment. | None given | Doesn't apply |
| F06 | 29305542 | Chiereghin 2018 | None for this comparison | The heart study reports infection after an indeterminate result and disease in patients with indeterminate tests. | None given | Doesn't apply |
| F06 | 29809312 | Sood 2018 | None for this comparison | The liver cohort reports a month-six association with late CMV including infection, without a separate end-of-prophylaxis disease comparison. | None given | Doesn't apply |
| F06 | 29945729 | Western Australia | 54 | Both Western Australian transplant recipients with CMV disease tested negative, with no interval given and a separate validation in blood donors. | None given | Doesn't apply |
| F06 | 31889538 | Andreani 2020 | None for this comparison | Kidney recipients underwent predictive testing at the onset of viremia after prophylaxis ended. | None given | Doesn't apply |
| F06 | 34228099 | NCT03123627 | None for this comparison | The kidney trial compares disease after immune-guided versus fixed-duration prophylaxis, without separate disease risks by test result. | None given | Doesn't apply |
| F06 | 37313314 | Westall lung (shares people or data with F06c) | None for this comparison | The lung transplant study relates assay results to viral replication in blood and lung samples. | None given | Doesn't apply |
| F06 | 39160648 | Solera 2024 | 50 | Seropositive recipients had no CMV disease, and the reported hazard ratio concerns viremia. | None given | Doesn't apply |

## Who already recalled a likely result

| Question | Answered yes before the search |
|---|---|
| F01 | screener, reader-a, reader-b, arbitrator |
| F02 | screener, reader-a, reader-b, arbitrator |
| F03 | screener, reader-a, reader-b, arbitrator |
| F04 | screener, reader-a, reader-b, arbitrator |
| F05 | screener, reader-a, reader-b, arbitrator |
| F06 | screener, reader-a, reader-b, arbitrator |

## Limits

- The searches are narrow. This is not a systematic review.
- Neither the rules nor the reading was blind. Compare each answer with the row that leaves out studies someone knew before.
