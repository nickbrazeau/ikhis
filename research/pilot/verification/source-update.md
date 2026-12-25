# Source follow-up · 25 December 2026 UTC

**Two original comparisons are clearer.** The neutrophil trial reports the immediate and delayed treatment groups separately. The zoster trial reports both the primary cohort and the larger vaccinated cohort. Neither paper establishes that a specific measured immune response mediated the clinical result.

This note covers all eight [flags in the original index](../INDEX.md) and three related records. Join [the follow-up table](../data/source_updates.csv) to [the original observations](../data/observations.csv) by `obs_id`. The original verification labels describe the previous review. Current entries incorporate the corrections. There was no new blind review or clinical sign-off.

## P01

[Entry](../entries/P01-neutrophil-supply.md) · [Primary report, Dale et al., Blood 1993](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/) · [Original source audit](P01-source-audit.md)

The earlier machine-readable copy contained front matter. This follow-up read the indexed article text and tables. The six questions marked unverified in the original plan check were items 3, 4, 5, 7, 8 and 10. The report supports the following reading.

| Trial group | Analysis population | Window | Median ANC, ×10⁹/L | Median events per month | Median days with events per month |
|---|---|---|---|---|---|
| A · Immediate treatment | 62 of 63 assigned | 5 months | 6.10 | 0.20 | 3.40 |
| B · Observation | 60 of 60 assigned | 4 months | 0.21 | 0.50 | 6.63 |
| B-X · Subsequent treatment | 58 from B | 5 months | 8.67 | 0.33 | 2.86 |

- **P01-H1 and H2, Methods, Results and Table 2.** One person assigned to A was ineligible. Two in B did not go on to treatment, but their observation data contributed. The 120 treated participants combine A and B-X. Of those 120, 108 met the complete response criterion. The 6.10 vs 0.21 contrast compares A with B and excludes one randomized person. The reported ranges are 0.03–19.44 and 0.00–1.55. The count analysis used weekly medians. B-X overlaps B and cannot count as another trial.
- **P01-H4, Table 3.** There were 88 paired marrow differential counts. The individual columns used 77, 82 and 88 observations. The result is a within-person comparison.
- **P01-P1, Methods and Table 4.** The outcome combined fever and several clinical syndromes. Ascertainment drew on participant diaries and clinical records. The A to B comparisons of ANC and monthly event frequency each carry P ≤ .001. Neither table gives a confidence interval for the difference in medians. The abstract’s broader statement of significance is compatible with this result. The duration is a separate column. The electronic versions render its footnote symbols inconsistently, so no stronger P value is assigned to duration here.

**Reading limit.** Verify the count-unit typography and duration footnote against the printed tables before publication. Treat the monthly figures as medians. They cannot establish the fraction of people protected or how much of the effect is attributable to the blood count. The adverse-event terms in the product label describe different endpoints.

## P04

[Entry](../entries/P04-immune-recall-after-transplant.md) · [Bastidas et al., JAMA 2019](https://jamanetwork.com/journals/jama/fullarticle/2737683) · [Registry NCT01610414](https://clinicaltrials.gov/study/NCT01610414?tab=results) · [Original source audit](P04-source-audit.md)

The follow-up checked the journal text, the publisher’s Figure 1 and Table 1 images, Table 2 and the saved registry record. Vaccine appears first throughout. Intervals are 95% confidence intervals.

| Analysis of first confirmed zoster | People | Cases | Person-years | Rate per 1,000 person-years | Incidence rate ratio |
|---|---|---|---|---|---|
| P04-P1 · Primary, modified vaccinated cohort | 870 vs 851 | 49 vs 135 | 1,633.1 vs 1,431.9 | 30.0 vs 94.3 | 0.32 (0.22–0.44) |
| P04-P3 · All who received a first dose | 922 vs 924 | 70 vs 172 | 2,017.5 vs 1,798.8 | 34.7 vs 95.6 | 0.36 (0.27–0.48) |

**Flow.** Figure 1 starts with 1,868 enrolled and 1,865 randomized (932 vs 933). The registry enrollment field says 1,877. Its flow table agrees with the journal on 1,846 vaccinated. Ten vs nine randomized participants did not receive the first dose. Among those who did, 49 vs 62 missed the second dose, two vs ten developed early zoster and one in each group received the incorrect product. Subtracting these exclusions gives the primary cohort. The nine-person enrollment discrepancy remains open. The all-vaccinated cohort also excludes some randomized participants.

**P04-P1 reporting limits.** The authors report no pretransplant varicella-zoster serology and describe long-term protection beyond year two as unassessed. The Results also contain a post hoc estimate for that later period, HR 0.79 (0.23–2.72). The paper supplies an imprecise exploratory estimate and cannot settle durability. Its allocation procedure balanced age, diagnosis, planned maintenance treatment, anticipated prophylaxis duration, centre and sex.

**P04-P4 secondary outcomes.** The narrative gives a neuralgia incidence rate ratio of 0.11 (0.00–0.78), rounded to 0.1 in the abstract. Zoster-related hospitalization rates were 1.1 vs 7.1 per 1,000 person-years. The reported effect is a **hazard ratio** of 0.15 (0.03–0.68). The authors caution that the study was underpowered for complications and hospitalizations. These outcomes depend on the occurrence of zoster.

**P04-P6 prophylaxis.** Table 1 footnotes b and c include antivirals active against this virus even if given to prevent another infection. Mean and median durations apply to recipients of prophylaxis. Actual duration from one month after dose two defines the post hoc groups.

| Duration | People | Vaccine vs placebo incidence rate ratio |
|---|---|---|
| None | 454 vs 426 | 0.27 (0.17–0.43) |
| 1–60 days | 226 vs 262 | 0.28 (0.12–0.56) |
| Over 60 days | 190 vs 163 | Main text reports no significant difference. Exact estimate awaits eTable 4. |

The groups sum to 870 and 851. The 353 participants in the last row represent 20.5% of 1,721 by calculation. The Results print 20.0%. Keep the discrepancy visible. Duration was observed after randomization. These estimates cannot answer what assigning a particular duration would do.

## Three other disputed records

| Record | What can be checked | Action |
|---|---|---|
| [P03-H4](../entries/P03-skin-barrier.md) | [Registry](https://clinicaltrials.gov/study/NCT03389893?tab=results) day-three ratio 0.28. [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10716365/) describes roughly 7.5-fold separation in a passage discussing two assays. | Keep both readings and compare the same assay, scale and model before reconciling. |
| [P03-P3](../entries/P03-skin-barrier.md) | [Pooled report, Table 1 note d](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/) excludes one unavailable trial for this outcome. Similar implied follow-up across the event-rate rows in Table E3 prompted concern over denominator coverage. | The mismatch is inferred. Confirm endpoint-specific person-time. Do not extend the inference to the table of people experiencing at least one event. |
| [C2-O5](../checks/clinical-definition-checks.md) | [Trial report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6312229/) gives 276/1,091 and 86/1,089 in placebo then active order, or 25.3% and 7.9%. [Malaria report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4732005/) gives 24% and 9%. | Preserve both reports of one trial. Resolve populations, dates and first-episode counts before harmonizing. An episode rate and a first-event hazard answer different questions. |

## What this changes in the pilot

The original audit of 42 earlier claims remains 33 confirmed, three wording changes and six unchecked. Those six now have supporting primary text, with the qualifications above. The [scoreboard](../data/pilot_summary.md) preserves original access labels. Four of the 20 abstract-led bottom-line records now have a primary-paper check here (P01-H1, H4, P1 and P04-P1). If those four are counted as upgraded, 16 of 51 would remain abstract-led and 12 of 51 would rely on an abstract alone. That is a sensitivity analysis. Indexed passages have different reproducibility from archived copies. Reviewers have not rerated the evidence.

[Review questions](review-list.md) · [Pilot results](../README.md)
