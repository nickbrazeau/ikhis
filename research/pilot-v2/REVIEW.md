# Clinical review of the six-question pilot

**Status** · Human review is outstanding. The evidence records are public aggregate reports. The review concerns interpretation of study results and the wording of a research atlas. No individual-level data or clinical recommendations are needed.

## Review without seeing the ratings

Use a copy of the [blank worksheet](results/clinical-review-template.csv), the [question sheet](protocol/questions.tsv) and [rubric](protocol/READING.md). The first 18 worksheet rows are the fixed comparisons. The next 16 revisit previously flagged proposals. Some cover the same study. Dotted IDs identify proposals and lettered IDs identify fixed comparisons.

For an independent first reading, share only the blank worksheet, question sheet, reading rules and sources. The prompts draw attention to potential problems, so this review is masked to the ratings but guided by prior findings. Preserve the first decisions before consulting the rest of this page. Keep a completed copy separately because rebuilding can overwrite the generated worksheet.

1. Record reviewer expertise, conflicts, date and actual minutes. Leave unknown times blank.
2. Check the measurement, case definition, numerator, denominator and estimate with uncertainty against the named source. Identify which people could contribute to both endpoints and over which period.
3. Record when follow-up starts, who remains eligible, and whether the measurement precedes the qualifying outcome. Note exclusions related to future infection, survival or treatment.
4. Code design, order, risk and analysis using the rubric for each fixed comparison. Use the free-text fields to explain the strongest defensible statement. If a prior proposal spans multiple comparisons, record each separately with its proposal ID.
5. Use **accept**, **revise**, **unresolved** or **out of scope** for each disposition. For a change, supply the corrected wording and an exact location in the source. Distinguish an unavailable detail from an observed zero.

## Priority questions for reconciliation

| Priority | Check | Why the answer matters |
|---|---|---|
| P04c | [Hata, methods and pp. 30–31](https://www.nejm.org/doi/full/10.1056/NEJMoa013441). Could future cases enter earlier risk sets? Which people and which events contributed to the time-dependent model? | The only prospective experimental link under the initial reading depends on this. Avoid describing the estimate as confined to events after transplantation. |
| P05a | [Eijkhout, printed pp. 167–170, Tables 1 and 4](https://upcommons.upc.edu/bitstreams/df1430dc-f65c-4636-a59e-b70b691aa428/download#page=110). What produces the paired period means? | The paper reports a difference of 1.1 infections (95% CI 0.4–1.8) among 41 paired participants. The raw totals cannot reproduce the means by simple division. Carry-over was tested but residual carry-over cannot be excluded. |
| P05c | [Danish registry, methods and figure legend](https://haematologica.org/article/view/8535). What is time zero for the adjusted cohort? Could a culture and IgA measurement occur on the same date? | A culture order is a proxy for suspected infection. The adjusted model uses 1,204 complete cases of 2,905 people. A stricter time rule removes it from the prospective set. |
| P01b and P01c | [Updated registry](https://pmc.ncbi.nlm.nih.gov/articles/PMC2906693/), [earlier registry](https://pmc.ncbi.nlm.nih.gov/articles/PMC1895804/) and [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/). Does the update retain the earlier landmark? Do the congenital strata and assay study refer to comparable disease? | Requiring later response measurements can exclude early deaths. A narrower diagnosis does not establish equivalent controls or participant overlap. |
| P02a and P02b | [VARSITY analysis](https://els-jbs-prod-cdn.jbs.elsevierhealth.com/article/S0016-5085%2821%2903126-7/fulltext), [registry](https://clinicaltrials.gov/study/NCT02497469?tab=results) and [clinical cohort §2.4](https://www.dldjournalonline.com/article/S1590-8658%2826%2900988-6/fulltext). Which event terms could overlap? How complete was symptom ascertainment? | The exploratory biopsy analysis counts missing results as nonresponse. Two rare safety terms could concern the same participant. A clinical diagnosis requires more than positivity. |
| P03a and P03b | [Trial registry](https://clinicaltrials.gov/study/NCT03389893?tab=results) and [adult pool, Table 1 note d](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/). Are the relevant observation windows and exposure denominators available? | The trial’s water-loss and safety denominators differ. Only six of seven trials in the pool supplied adjudicated skin infections. |
| P06a and P06b | [Volunteer study, Figs 1 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13375583/) and [Finnish study, Table 2](https://onlinelibrary.wiley.com/doi/full/10.1111/ajt.16421). Verify symptom groups, repeated detections, exposure time and admissions. | Eighteen people had a baseline measurement in the comparison. The registry reports separate windows for detections, standardized incidence and admissions. |

The [full register](results/CONTINUITY.md) includes every earlier flagged question, its provisional answer and the remaining check. The [machine review](results/READINGS.md) and [sensitivity report](results/SENSITIVITY.md) are available for reconciliation after independent reading.

## Decision after review

A material disagreement changes the clinical interpretation through population, measurement, comparator, event, time, denominator, effect or attribution. Retain the exact original reading, correction, source and reviewer rationale. Count each affected fixed comparison once. Recheck the decision against the [local criteria](protocol/METHOD.md#decision-before-expansion). A clean review would justify planning a separate validation sample. It would not validate scaling on its own.

The screening calibration suggests retrieving a candidate when either reader requests it and then checking three distinctions at full text. Confirm who contributed the functional sample, what was compared within the assay, and whether a marker was related to an individual natural outcome. A null estimate qualifies for review. No new sample was opened.
