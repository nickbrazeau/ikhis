# Six worked triangulation assessments

**IKHIS 2.1 · 25 December 2026 UTC · Retrospective examples, pending human review**

[Method](README.md) · [Blank review](REVIEW.md) · [Earlier readings](../pilot-v2/results/QUESTIONS.md) · [Source ledger](../pilot-v2/results/EVIDENCE.md)

Each example asks one narrower question chosen after the rerun. The direct designs describe the original comparisons, which may address different claims. The original timing and risk-set labels are provisional for [P04c and P05c](../pilot-v2/results/SENSITIVITY.md). Follow the result IDs for denominators, source locations and limits.

A **target** result estimates the specified contrast, however uncertain. A **related** result is a plausible second test screened for compatibility. **Context** supplies a different part of the explanation. These roles are specific to the question and do not change the original arm or design labels. Each result has one row even when several comparisons reuse it.

These examples cover the 24 results in the 18 fixed comparisons. They do not reassess all 160 archived observations or the wider literature. No new independent review or search was performed.

**No claim has two comparable tests in this set.** A missing test leaves the claim open. It supplies no evidence against an effect.

| Claim | Question type | Target results | Other candidate results | Comparison |
|---|---|---|---|---|
| [T01](#t01) | Mediation | None | None | Insufficient evidence |
| [T02](#t02) | Clinical effect | [P02-P1](../pilot-v2/results/EVIDENCE.md#p02-p1) | [P02-P3](../pilot-v2/results/EVIDENCE.md#p02-p3) | Different questions |
| [T03](#t03) | Marker association | None | None | Insufficient evidence |
| [T04](#t04) | Marker association | [P04-H7](../pilot-v2/results/EVIDENCE.md#p04-h7) | [P04-H6](../pilot-v2/results/EVIDENCE.md#p04-h6) | Different questions |
| [T05](#t05) | Clinical effect | [P05-P9](../pilot-v2/results/EVIDENCE.md#p05-p9) | [P05-P7](../pilot-v2/results/EVIDENCE.md#p05-p7) | Different questions |
| [T06](#t06) | Within-HOST association | [P06-H2](../pilot-v2/results/EVIDENCE.md#p06-h2) | None | Insufficient evidence |

## T01

**In severe chronic neutropenia, how much of the group difference in median monthly infection-related events during initial filgrastim treatment versus observation is mediated by the blood neutrophil count?**

**Direct linkage** · The trial did not relate each person’s count to later composite events. The registry linked a different combination of predictors and a different outcome.

**Triangulation** · Insufficient evidence. The trial reports two group contrasts over unequal windows of five and four months. The registry studies a joint dose and response category, and migration measures another function. None separates a count-mediated effect.

**Alternative explanation** · Other effects of assignment or differences in event recording could move the group summaries together. A defensible estimate separating the count pathway from other effects could distinguish these explanations.

**Sensitivity** · Removing the trial removes both group contrasts. Removing the registry or migration study leaves the same missing pathway estimate. Restricting the composite to confirmed infections would require another analysis.

[Original P01 comparisons](../pilot-v2/results/QUESTIONS.md#p01)

- **P01a** · group · Median blood neutrophil count → Monthly infection-related events
- **P01b** · linked, association, order unclear, risk set unclear · Blood count response and dose subgroup → Sepsis death
- **P01c** · separate · Ex vivo migration relative to controls → Monthly infection-related events

| Result and study | Role and approach | Fit to this claim | Potential bias and direction |
|---|---|---|---|
| [P01-H2](../pilot-v2/results/EVIDENCE.md#p01-h2) · DALE1993-SCN-RCT | **context** · Randomized group comparison | The trial reports a blood-count difference by group. | One exclusion and unequal windows may change the summary in either direction. |
| [P01-P1](../pilot-v2/results/EVIDENCE.md#p01-p1) · DALE1993-SCN-RCT | **context** · Randomized group comparison | The trial also reports an event difference by group. | More intensive observation in either arm could increase recorded events there. Fever alone could qualify. |
| [P01-P6](../pilot-v2/results/EVIDENCE.md#p01-p6) · SCNIR | **context** · Registry subgroups | Dose and count are grouped together. The outcome is death from sepsis over a different period. | Selection into a response subgroup and uncertain time origin can distort the difference in either direction. |
| [P01-H6](../pilot-v2/results/EVIDENCE.md#p01-h6) · ROESLER1991-SCN-FUNCTION | **context** · Ex vivo comparison | Migration against healthy controls measures a different capability. | Patient selection and unreported assay denominators leave the direction of bias uncertain. |

## T02

**In baseline-negative patients with ulcerative colitis, is the hazard of incident clinical C. difficile infection lower after starting vedolizumab than after starting an anti-TNF agent?**

**Direct linkage** · The clinical comparison needs no biopsy measurement. No individual analysis linked biopsy response to subsequent clinical infection. The linked safety analysis concerns baseline activity.

**Triangulation** · Different questions. The cohort followed patients from initiation to a common cutoff, with unequal time observed. Its interval allows lower and higher hazards. The trial reports a serious coded event with a single comparator. Histology and baseline disease activity address separate questions.

**Alternative explanation** · Differences in treatment selection, time observed and diagnostic testing could account for an apparent difference. A precise compatible estimate with the same active comparator and surveillance could rule out a meaningful benefit or harm.

**Sensitivity** · Excluding the cohort leaves no estimate of this contrast. Excluding the coded endpoint or safety programme leaves the imprecise cohort result. Narrowing to a single comparator changes the question.

[Original P02 comparisons](../pilot-v2/results/QUESTIONS.md#p02)

- **P02a** · separate · Week 52 Geboes histologic remission → Clinical C. difficile infection in the Huang cohort
- **P02b** · group · Week 52 Geboes histologic remission → Serious adverse event coded Clostridium difficile infection
- **P02c** · linked, association, order before, risk set complete · Baseline clinical activity score → Serious infection of any type

| Result and study | Role and approach | Fit to this claim | Potential bias and direction |
|---|---|---|---|
| [P02-H2](../pilot-v2/results/EVIDENCE.md#p02-h2) · VARSITY | **context** · Randomized group comparison | Histologic remission is a tissue outcome. | Missing visits counted as nonresponse can lower remission more in the arm with more missing data. |
| [P02-P1](../pilot-v2/results/EVIDENCE.md#p02-p1) · Huang J 2026 cohort | **target** · Weighted clinical cohort | The cohort reports the specified clinical definition, comparator and time-to-event model. | More testing in either group could raise its observed hazard. Residual treatment selection could move the contrast either way. |
| [P02-P3](../pilot-v2/results/EVIDENCE.md#p02-p3) · VARSITY | **related** · Randomized trial safety report | Serious coded events through 68 weeks and a single drug comparator differ from the target. | Serious-event coding can omit less severe events. The relative effect of that omission is uncertain. |
| [P02-P12](../pilot-v2/results/EVIDENCE.md#p02-p12) · GEMINI programme | **context** · Safety cohort model | The predictor is baseline activity and the endpoint includes serious infections of any type. | Variation in the score definition and adjustment can shift the estimate either way. |

**Candidate estimates in their original order**

- [P02-P1](../pilot-v2/results/EVIDENCE.md#p02-p1) · Vedolizumab vs anti-TNF class · 22 vs 8 cases. Adjusted hazard ratio 0.95. 95% CI 0.41–2.22. P = .907.
- [P02-P3](../pilot-v2/results/EVIDENCE.md#p02-p3) · Vedolizumab vs adalimumab · 1/383 vs 0/386 people. No interval posted.

**Different questions** · [P02-P1](../pilot-v2/results/EVIDENCE.md#p02-p1) and [P02-P3](../pilot-v2/results/EVIDENCE.md#p02-p3). A serious adverse-event code is narrower than incident clinical disease, follow-up differs and the class comparison changes to a single drug. The rare event tally cannot resolve the wide cohort interval.

## T03

**Among adults with atopic dermatitis still under observation at day 42, does lower individual lesional water loss at that visit predict a lower risk of an adjudicated non-herpetic skin infection after day 42 through day 182?**

**Direct linkage** · No individual marker–event analysis was located. The registry summarized an event by group without the dates needed for the proposed comparison.

**Triangulation** · Insufficient evidence. The water-loss contrast and pooled infection contrast concern different outcomes. The same-trial event listing lacks event sequence and uses a narrower definition. No joint estimate was located.

**Alternative explanation** · Treatment could affect the readout and the event through different aspects of disease control. A joint estimate in a defined day-42 risk set could separate a prognostic association from parallel arm averages.

**Sensitivity** · Removing either trial source loses one part of the comparison. The [randomized phase ends at day 42](https://pmc.ncbi.nlm.nih.gov/articles/PMC10716365/#F1). Restricting to it leaves no later observation window. The association remains unknown.

[Original P03 comparisons](../pilot-v2/results/QUESTIONS.md#p03)

- **P03a** · separate · Day 42 lesional basal water loss → Adjudicated non-herpetic skin infection in adult trial pool
- **P03b** · group · Day 42 lesional basal water loss → Furuncle adverse event
- **P03c** · gap · Early lesional water loss as individual predictor → Subsequent clinical skin infection in those individuals

| Result and study | Role and approach | Fit to this claim | Potential bias and direction |
|---|---|---|---|
| [P03-H1](../pilot-v2/results/EVIDENCE.md#p03-h1) · ADRN-09 | **context** · Randomized group comparison | The day-42 contrast compares treatment groups without identifying later cases. | Selecting one of several visits could exaggerate a difference. The day-specific denominator is unclear. |
| [P03-P3](../pilot-v2/results/EVIDENCE.md#p03-p3) · Adult seven-trial pool | **context** · Pooled randomized trials | The pool estimates a treatment contrast without pairing events to the day-42 readout. | Differences in follow-up and missing endpoint-specific person-time make the direction uncertain. |
| [P03-P8](../pilot-v2/results/EVIDENCE.md#p03-p8) · ADRN-09 | **context** · Trial safety report | The listing spans the open-label phase and gives no sequence relative to day 42. | Exposure changes could dilute the initial contrast. Event timing and reporting thresholds limit interpretation. |

## T04

**In the setting of autologous transplantation and an inactivated vaccine trial, is a higher pre-event CD4 proliferation index associated with less zoster per unit of the index over 12 months?**

**Direct linkage** · P04c relates the measured index to events in the same people. The pre-event readings are documented. Whether future cases contributed as controls at earlier times remains unclear.

**Triangulation** · Different questions. One model reports this association. The antibody analysis in a different vaccine trial cannot corroborate or contradict the proliferation estimate. A difference by vaccine assignment tests another claim.

**Alternative explanation** · Selection of controls and differences in recovery may affect both the index and later events. Rechecking whether future cases were eligible controls at earlier times could weaken the prospective interpretation.

**Sensitivity** · Removing Hata removes the only index analysis. Removing either other vaccine trial leaves it unchanged. Under stricter risk-set criteria the individual analysis remains, but its prospective classification is unresolved.

[Original P04 comparisons](../pilot-v2/results/QUESTIONS.md#p04)

- **P04a** · group · Month 2 anti-gE concentration → First confirmed zoster in primary efficacy population
- **P04b** · linked, correlate, order before, risk set selected · Time-varying gpELISA titre → Confirmed zoster
- **P04c** · linked, correlate, order before, risk set complete · CD4 proliferation stimulation index → Zoster in monitored participants

| Result and study | Role and approach | Fit to this claim | Potential bias and direction |
|---|---|---|---|
| [P04-H1](../pilot-v2/results/EVIDENCE.md#p04-h1) · ZOE-HSCT | **context** · Trial immune subset | Month-two antibody concentration supplies a separate group contrast. | Selection into the measured subset could change group means in either direction. |
| [P04-P1](../pilot-v2/results/EVIDENCE.md#p04-p1) · ZOE-HSCT | **context** · Randomized efficacy analysis | The first-event rate compares assignment groups in the same family as the antibody subset. | Early-case exclusions can alter the comparison in either direction. |
| [P04-H6](../pilot-v2/results/EVIDENCE.md#p04-h6) · V212-001 | **related** · Time-varying correlate model | Another vaccine and an antibody titre replace the proliferation index. | Conditioning on completion and medication restrictions can select a systematically different risk set in either direction. |
| [P04-H7](../pilot-v2/results/EVIDENCE.md#p04-h7) · Hata 2002 | **target** · Time-varying correlate model | The reported model uses the pre-event index. Its exact risk set remains under review. | Excluding future cases from earlier risk sets could distort the association. The direction depends on their earlier measurements. |
| [P04-P10](../pilot-v2/results/EVIDENCE.md#p04-p10) · Hata 2002 | **context** · Randomized group comparison | The assignment comparison is from the index study. It provides no second marker model. | Pre-transplant events in controls can increase the apparent separation relative to a later start. |

**Candidate estimates in their original order**

- [P04-H6](../pilot-v2/results/EVIDENCE.md#p04-h6) · V212-001, per natural-log unit of gpELISA, across arms · Adjusted hazard ratio 1.037. 95% CI 0.90–1.20. P = .613.
- [P04-H7](../pilot-v2/results/EVIDENCE.md#p04-h7) · Hata trial, per unit of stimulation index, both arms · Reported relative risk 0.81 per unit in a time-varying Cox model. 95% CI 0.69–0.95. P = .008.

**Different questions** · [P04-H6](../pilot-v2/results/EVIDENCE.md#p04-h6) and [P04-H7](../pilot-v2/results/EVIDENCE.md#p04-h7). Both analyses use serial measurements, but the assays, vaccines and selected populations differ. An imprecise titre estimate does not contradict an index association. Both could also reflect selection into monitoring.

## T05

**Among people receiving immunoglobulin for primary antibody deficiency, is the mean infection count per person lower in a higher-dose period than in a standard-dose period over nine months each?**

**Direct linkage** · The paired periods identify a dose comparison within people. They do not pair each person’s measured trough with subsequent events. P05c concerns a culture draw and same-day order is uncertain.

**Triangulation** · Different questions. The reported paired contrast addresses the question. The episode totals do not reproduce the published means by simple division. Another replacement trial compares treatment with placebo. Neither comparison identifies a trough-mediated effect.

**Alternative explanation** · Period effects, carryover or differences in episode accounting could alter the paired comparison. Reconciliation of counts with the paired analysis could change the estimated magnitude or its interpretation.

**Sensitivity** · Removing the crossover leaves no dose-period contrast. Removing the other trial or the culture proxy leaves the arithmetic question open. Replacing episode counts with people affected changes the unit.

[Original P05 comparisons](../pilot-v2/results/QUESTIONS.md#p05)

- **P05a** · group · Trough serum IgG → Infections per patient by period
- **P05b** · unpaired · Measured post-assignment serum IgG by randomized arm → Bacterial infection episodes
- **P05c** · linked, association, order before, risk set complete · Low baseline IgA → First blood culture before treatment

| Result and study | Role and approach | Fit to this claim | Potential bias and direction |
|---|---|---|---|
| [P05-H1](../pilot-v2/results/EVIDENCE.md#p05-h1) · DUTCH-IVIG-DOSE | **context** · Crossover laboratory comparison | Month-nine trough values compare periods without linking levels to events in individuals. | Missing visit-specific denominators leave the direction of selection unclear. |
| [P05-P9](../pilot-v2/results/EVIDENCE.md#p05-p9) · DUTCH-IVIG-DOSE | **target** · Randomized crossover | The reported paired difference is standard minus higher. A positive difference favors fewer episodes in the higher period. | Carryover and unresolved episode arithmetic could alter the size of the difference in either direction. |
| [P05-P7](../pilot-v2/results/EVIDENCE.md#p05-p7) · CLL-IVIG-1988 | **related** · Parallel randomized trial | This study compares replacement with placebo in a different condition and reports total episodes for a year. | Group sizes are unavailable in the abstract. Unequal time contributed can inflate totals in the longer-observed arm. |
| [P05-P6](../pilot-v2/results/EVIDENCE.md#p05-p6) · DANISH-CLL-REGISTRY | **context** · Registry cohort | The predictor is baseline IgA and the endpoint is a culture draw regardless of positivity. | More testing may raise the measured hazard without a corresponding change in clinical events. |

**Candidate estimates in their original order**

- [P05-P9](../pilot-v2/results/EVIDENCE.md#p05-p9) · Standard vs higher replacement period, difference standard minus higher · 3.5 vs 2.5 infections per patient. Reported paired difference 1.1. 95% CI 0.4–1.8. P = .004.
- [P05-P7](../pilot-v2/results/EVIDENCE.md#p05-p7) · Immunoglobulin vs placebo · 23 vs 42 episodes. P = .01. No interval in abstract.

**Different questions** · [P05-P9](../pilot-v2/results/EVIDENCE.md#p05-p9) and [P05-P7](../pilot-v2/results/EVIDENCE.md#p05-p7). Similar directions cannot align a paired dose contrast in one condition with replacement versus placebo in another. Episode totals and paired means have different denominators.

## T06

**Among infected volunteers with a baseline assay in a controlled influenza study, is the baseline blood-cell response higher in those with symptoms than in those without during the first six days?**

**Direct linkage** · P06a relates baseline measurements to subsequent symptoms in a selected group. It supplies no link to a naturally observed event in another population.

**Triangulation** · Insufficient evidence. The symptom comparison is within HOST. Clinical surveillance counts detections in another population. Scores at presentation and hospital outcomes cannot test this baseline comparison.

**Alternative explanation** · Selection into the infected and measured subset could produce a difference that does not extend to other participants. A compatible comparison that accounts for missing assays could challenge the selected-group contrast.

**Sensitivity** · Removing the volunteer study removes the only baseline assay. Removing the surveillance and hospital reports changes no part of it. Requiring a natural event leaves no such pairing.

[Original P06 comparisons](../pilot-v2/results/QUESTIONS.md#p06)

- **P06a** · within, association, order before, risk set selected · Baseline cell response → Symptom classification among infected volunteers
- **P06b** · separate · Baseline cell response in volunteers → Registry-detected influenza in Finnish kidney recipients
- **P06c** · context · Blood severity score at presentation → Clinical outcomes in hospitalized influenza patients

| Result and study | Role and approach | Fit to this claim | Potential bias and direction |
|---|---|---|---|
| [P06-H2](../pilot-v2/results/EVIDENCE.md#p06-h2) · FLU27 | **target** · Selected volunteer comparison | Baseline values are grouped by subsequent symptoms among infected volunteers with measurements. | Conditioning on infection and measurement can distort the contrast either way. Several readouts were examined. |
| [P06-P1](../pilot-v2/results/EVIDENCE.md#p06-p1) · FI-KT | **context** · Standardized surveillance | The registry counts detections in transplant recipients without a baseline assay. | More intensive surveillance could raise the observed detection ratio. |
| [P06-C2](../pilot-v2/results/EVIDENCE.md#p06-c2) · SOM | **context** · Pooled discrimination analysis | The severity score was assessed at presentation for another condition. | Differences in case mix may increase or decrease discrimination. |
| [P06-P3](../pilot-v2/results/EVIDENCE.md#p06-p3) · INPATIENT2011 | **context** · Hospital comparison | The comparison starts at admission and has no corresponding score or baseline readout. | Selection at hospitalization can shift the contrast in either direction. Abstract-only reporting limits verification. |

**Candidate estimates in their original order**

- [P06-H2](../pilot-v2/results/EVIDENCE.md#p06-h2) · Symptomatic vs asymptomatic among infected volunteers · Higher response in the later symptomatic group. Authors report a significant comparison. No contrast interval in text.
