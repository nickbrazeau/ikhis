# How the answer changes under stricter readings

The fixed 18 comparisons and initial reader outputs stay unchanged. The dedicated-experiment and access checks follow the [plan](../protocol/METHOD.md). The other restrictions below were examined during reconciliation. They are sensitivity analyses on known cases.

## Three different questions about timing

Linked means a report studied a measurement and outcome in the same people. A prospective association additionally requires the measurement to precede the event in an eligible risk set. This describes the sequence being analyzed. Retrospective records can sometimes establish that sequence.

| Reading | Qualifying comparison IDs | Count out of 18 | Interpretation |
| --- | --- | --- | --- |
| Frozen reading | P02c, P04c, P05c | 3 | Use the monitored cohort and the recorded clinical time origin. |
| Require explicit evidence about future cases | P02c, P05c | 2 | P04c risk-set membership becomes unclear. |
| Require distinct calendar dates | P02c, P04c | 2 | P05c same-day ordering becomes unclear. |
| Apply both restrictions | P02c | 1 | Retain only the baseline clinical activity score. |

The remaining P02c model uses a baseline clinical score and is inconclusive. P05c concerns a decision to order a blood culture. Neither one tests an experimentally elicited response. The known P04b time-varying analysis remains selected. P01b has uncertain entry and timing.

## What counts as an experiment

| ID | Exposure | Comparison | Natural event | Shared people | Interpretation |
| --- | --- | --- | --- | --- | --- |
| P01c | dedicated | Ex vivo migration relative to reference samples | yes | no | Comparable disease setting under the broad rule. The clinical trial is broader, the control differs and the measure is function rather than count. |
| P04c | nested | Proliferation index measured relative to a control within each assay | yes | yes | The clinical model uses this controlled response in both vaccine arms. A pre-event index need not be a change from the participant’s own baseline. Retain vaccine as the trial exposure. |
| P06a | dedicated | Baseline mixed-cell response and symptoms after assigned exposure | no | yes | The follow-up symptoms are an experimental outcome and the measured group is selected. |
| P06b | dedicated | Same response beside routine surveillance | yes | no | Recipients and healthy volunteers differ. The registry does not measure the volunteer assay. |

The broad condition test passes for P01c. Requiring identical eligibility and controls eliminates that comparison. The only time-ordered individual experimental association is P04c if controlled responses nested in vaccine studies are included. It falls out when membership of each risk set must be verified. No dedicated experiment satisfies the stricter prospective rule. None of the readings establishes mediation.

**Why P04c is provisional** · The [Hata paper](https://www.nejm.org/doi/full/10.1056/NEJMoa013441) uses pre-event values and describes contemporaneous controls. Its results refer to participants who never developed zoster. Whether later cases served as earlier controls is unclear. The continuous estimate is retained. No threshold is proposed. The sensitivity analysis excluding two pretransplant cases concerns assignment. We could not verify an index estimate restricted to post-transplant cases.

## A closer comparison for P01

The [Dale trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/) also reports these subgroups. Values are medians in immediate treatment vs observation order, for five and four months respectively. Neither subgroup is a replication. The narrower diagnosis is nested within the congenital group. There is no reported between-group interval here.

| Group | People | Blood count | Monthly composite |
| --- | --- | --- | --- |
| Congenital neutropenia | 31 vs 29 | 3.45 vs 0.15 ×10⁹/L | 0.20 vs 0.70 |
| Kostmann syndrome subset | 20 vs 16 | 3.08 vs 0.07 ×10⁹/L | 0.40 vs 0.82 |

This narrows the population difference with [the separate migration study](https://pubmed.ncbi.nlm.nih.gov/1704852/). That study used healthy controls and has no verified participant link to the trial. The [supplementary search](SEARCH.md) supplies additional comparisons in P01 and P02.

## Source access and audit

3 of 24 results (12.5%) depend on abstracts. Counting unarchived online tables and indexed passages raises this to 11/24 (45.8%), above the plan’s one-third cutoff. This is an audit of local verifiability. Neither percentage grades clinical evidence. Two additional results use a locally available scan whose identity can be verified automatically but which requires visual inspection.

The first auditor identified 1 material correction (P04c), 5 minor issues and 12 confirmations. Counting all annotations gives 6/18 rows, including issues that did not change interpretation. The repeatability result in the main table applies to this initial independent audit and remains provisional until clinical reconciliation.

**When the repeatability decision would change** · At most 3 of 18 comparisons can have material corrections or unresolved factual disputes under the 20% rule. If clinical review identifies 3 more affected comparisons, the rule fails. For example, counting the P03a numerator correction, the P05a period discrepancy and the P05c timing uncertainty alongside P04c would yield 4/18 (22.2%). This illustrates the cutoff. It does not adjudicate those issues. Check the full list below and count each comparison once.

## Reconciliation review

A separate machine reviewer had access to the decisions across all six questions. This check was unmasked and is excluded from agreement estimates. The table groups follow-up actions by question. The additional analysis of the P02 adjusted effect came from the arithmetic check.

| Source | Question | Disposition |
| --- | --- | --- |
| [P01a P01c](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/#T4) | The trial’s composite was secondary. Does restricting it to congenital disease improve the match? | Record both nested strata in the separate condition check. Controls still differ. No individual link added. |
| [P02a P02b](https://clinicaltrials.gov/study/NCT02497469?tab=results) | Why does direct subtraction differ from the published estimate, and can two coded terms be added? | Use the stratified difference. Both serious terms report the same counts with uncertain overlap. Keep them apart. |
| [P03a P03c](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/) | The clinical ledger put the number of affected people in the denominator field. | Place the 113 and 122 affected people with the estimate. Endpoint-specific follow-up remains unverified. Exclude one trial lacking adjudication. Stressed non-lesional skin is a separate comparison. |
| [P04c](https://www.nejm.org/doi/full/10.1056/NEJMoa013441) | Could people who developed zoster subsequently be in earlier risk sets? | Keep the prespecified coding and rerun with unclear membership. Distinguish two pre-transplant events from the vaccine sensitivity analysis. Avoid a post-transplant-only marker claim. |
| [P05a](https://upcommons.upc.edu/bitstreams/df1430dc-f65c-4636-a59e-b70b691aa428/download#page=111) | Eligible totals divided by 41 do not reproduce the reported means. | The authors report a paired test but we could not derive the means from totals. Preserve the published result with an unresolved arithmetic flag. |
| [P05c](https://haematologica.org/article/view/8535) | The methods allow same-day measurement and first culture. | Repeat with strict date separation. Identify the effect as the adjusted IgA estimate in a complete-case analysis of a care-use proxy. |
| [P06a](https://pmc.ncbi.nlm.nih.gov/articles/PMC13375583/) | A caption differs from Results on the symptomatic denominator. | Use the 14 and 4 measured participants in Fig 6a. Keep the infection and symptom counts separate. |
| [P06b](https://onlinelibrary.wiley.com/doi/full/10.1111/ajt.16421) | The surveillance counts and standardized ratio have different calendar windows. | Show both calendar sums and flag differences in follow-up totals. Neither total provides the age- and sex-specific expected count. |

[Calculations](arithmetic.csv) · [Finnish annual data](../inputs/finland.tsv) · [Definition checks](READINGS.md)
