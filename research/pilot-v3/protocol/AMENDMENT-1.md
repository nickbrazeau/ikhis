# Amendment 1 to the third pilot

**25 December 2026 UTC** · Applies to [claims.tsv](claims.tsv) and [search.tsv](search.tsv) as committed in `5e5bb05` · **Proposed, awaiting NFB's approval**

> **Bottom line.** Codex's questions and searches left out three things the [method](../../triangulation/README.md) asks for before results are read: an effect measure, the evidence that would tell each prediction from its rival, and a record of who had already seen results. They also set no range for a negligible effect, which made that conclusion unavailable. This amendment adds all four and leaves the two original files unchanged. NFB needs to approve it before anyone reads a search result, abstract or report.

## 1. Effect measures and negligible ranges

Two approaches can [converge on a negligible effect](../../triangulation/README.md#4-compare-approaches-and-report-the-reason) only if both estimates and their uncertainty fall inside a justified range set beforehand. This pilot uses the whole 95% interval.

| Question | Effect measure | Negligible range | Basis |
|---|---|---|---|
| F01 · RSV admission in infants | Risk ratio | 0.90 to 1.11 | Event rule, below |
| F02 · Febrile neutropenia | Risk ratio | 0.90 to 1.11 | Event rule |
| F03 · Antibody level after a booster | Ratio of geometric means | 0.67 to 1.50 | FDA guidance says the whole 95% interval [should fall within 0.67 and 1.5](https://www.fda.gov/files/vaccines,%20blood%20&%20biologics/published/Guidance-for-Industry--Clinical-Data-Needed-to-Support-the-Licensure-of-Seasonal-Inactivated-Influenza-Vaccines.pdf) when lots of an influenza vaccine are compared. Using that range for COVID-19 antibody is a judgment for NFB to confirm. |
| F04 · Antibody level and later infection on dialysis | Direction only | None | `claims.tsv` lets each study keep its own antibody categories, for direction only. No single range would mean the same thing across them. |
| F05 · Influenza in adults with HIV | Risk ratio | 0.90 to 1.11 | Event rule |
| F06 · CMV disease after transplant | Risk ratio | 0.90 to 1.11 | Event rule |

[ranges.tsv](ranges.tsv) holds the same values for scripts.

**Event rule.** [GRADE's 2011 guidance](https://pubmed.ncbi.nlm.nih.gov/21839614/) suggests a risk ratio under 0.75 or over 1.25 as a rough guide to an effect that matters. The proposed range is much tighter, because dismissing a real effect is a worse mistake here than leaving the question open. The 0.90 limit is a judgment for NFB to confirm, not a published standard. The upper limit is its reciprocal. This amendment didn't search for an agreed negligible range for each outcome. If NFB knows of one, it should replace this rule.

**What it costs.** A narrow range needs a large study.

| Range | Fewest events that could fit | Events for an 80% chance of fitting when there is truly no effect |
|---|---|---|
| 0.90 to 1.11 (proposed) | About 1,400 | About 3,800 |
| 0.80 to 1.25 | About 310 | About 840 |

These are approximate totals for one study, before rounding, with equal groups and uncommon events. Common events need fewer. Uneven groups and test-negative studies need more. A smaller study can still show a clear effect.

**Using the ranges.** These rules decide only whether the negligible conclusion is available. Section 4 of the method decides everything else, in its usual order. If these rules don't settle a case, the negligible conclusion is unavailable.

- **Both intervals have to be inside.** They still count as negligible if they exclude 1 or differ from each other.
- **Limits:** convert to a ratio first, with the groups in the order `claims.tsv` gives. Then round to two decimals, with 5 rounding up. A limit equal to a bound is inside.
- **Bias:** the conclusion is unavailable if either report shows a bias that could have moved its interval into the range, from either side. Note a bias that is only possible, but don't count it.
- **One estimate per study:** by assignment for a trial, and the authors' main adjusted estimate otherwise. Calculate a missing ratio or 95% interval from the report's own numbers where possible.
- **Effectiveness:** convert it as 1 minus effectiveness. The range 0.90 to 1.11 is an effectiveness of −11% to 10%.
- **Hazard ratios and first-event rate ratios:** use them as reported. If the report shows the effect changing during follow-up, the conclusion is unavailable.
- **Odds ratios:** an interval inside the range is enough, because the risk ratio is closer to 1. Otherwise, convert both limits with the comparison group's risk, p, from the same study: OR ÷ (1 − p + p × OR).
- **Odds ratios to leave unconverted:** those from test-negative studies, and from case-control studies that draw controls from people still at risk. They already estimate a ratio directly. If a test-negative report shows that the product changed the other illnesses tested for, the conclusion is unavailable.
- **F03:** use geometric means only. The conclusion is unavailable if a report gives only medians, or doesn't show that readings beyond the assay's limits were too few to matter. The range is about antibody level and says nothing about protection from infection.
- **F04:** with no range set, an interval that includes 1 can't count against the claim, however narrow it is.
- **Review sheet:** enter the range on the "Meaningful bounds" line of the [review sheet](../../triangulation/REVIEW.md), labelled as the negligible range. For F04, enter "unavailable".

**Known limit.** [GRADE's 2022 guidance](https://pubmed.ncbi.nlm.nih.gov/35934265/) makes absolute effects the primary criterion. Those need a baseline risk for each setting, which this amendment does not set.

## 2. Telling each prediction from its rival

`claims.tsv` names a rival explanation for each question, but not the evidence that would separate it from the prediction.

| Question | What would tell them apart |
|---|---|
| F01 | Admissions for other respiratory illness, and how often admitted infants were tested for RSV. A change in admission or testing practice would show up in one or both. |
| F02 | Whether both groups had the same fever and blood-count rules, visit schedule and baseline risk. The rival needs at least one of these to differ. |
| F03 | Antibody level, infection history and health before the booster. The rival needs these to differ between the groups. |
| F04 | Whether the link holds among people of similar health who were vaccinated at about the same time and tested on the same schedule. The rival predicts that it would fade. |
| F05 | Whether everyone with symptoms was tested, and whether other respiratory illness also fell among vaccinated people. The rival predicts uneven testing or a similar fall. |
| F06 | Whether clinicians knew the test result, and whether the link holds among people with similar lymphocyte counts. The rival predicts that it would fade once these are accounted for. |

## 3. Who had already seen results

The method asks for [this record](../../triangulation/README.md#1-specify-the-claim-before-comparing-results) with each question. When this was written, the run records showed no search for this pilot, and no results had been saved.

| Who | Role | What they knew beforehand |
|---|---|---|
| Codex | Drafted the questions and searches on 25 December 2026. The commit message gives the date but not who drafted them. | Knew of at least two trials, because its searches name them. It left no record of whether it knew their results. |
| Claude | Committed those two files and proposed this amendment | Recognised both trials. Recalls the general direction of at least one likely study for each of the six questions. Those studies aren't named here, so that this record doesn't steer the screening. Opened no report for this pilot. |
| NFB | Approves this amendment | To be filled in by NFB before approving |

Twelve of the 18 searches show a sign of prior knowledge:

| Sign | Searches |
|---|---|
| Names a trial | F01a requires HARMONIE. F03b and F03c exclude VROOM, which leaves F03a to find it. |
| Names a country or region | F01b, F01c, F02c, and F04c in its aim only |
| Limits the publication years | F01b, F04b, F05b, F05c. The question's 2021 time frame partly explains F04b. |
| Excludes a group the question doesn't | F05a drops titles that mention pregnancy |

Naming a trial shows that Codex knew of it. The other limits could be aimed at known studies or be ordinary narrowing, and the file doesn't say which. The other six searches show no sign, which doesn't prove they were written blind.

**To limit the effect on the pilot:**

1. Each reader completes the prior-knowledge line on the [review sheet](../../triangulation/REVIEW.md) before reading any search result.
2. Run all 18 searches, then the ten in [search-repeat.tsv](search-repeat.tsv). Those repeat the limited searches without their limits, so that no study is chosen or missed because of one.
3. Screen every record from both sets by the same rule. Keep it if it meets the `target` and `alignment` columns in `claims.tsv`. If the `alignment` column calls it separate, keep it under a different question. Log why each of the others was dropped.
4. After screening, Claude, NFB and each reader mark every kept study whose result they already knew. HARMONIE and VROOM are marked from the start.
5. Report each conclusion with and without the marked studies and every report derived from them. If only one method is left, say that triangulation is lost and describe the remaining estimate. If none is left, record insufficient evidence.

An AI reader may recognise most of these studies, so this pilot can't count as a test on unseen cases.

## 4. Approval

NFB approves this amendment by answering the three choices below. Record the answers here, update section 1 and `ranges.tsv` to match, and set `status` to `approved` with the UTC time.

| Choice | Proposed | Alternative | NFB's answer |
|---|---|---|---|
| 1. Range for events (F01, F02, F05, F06) | 0.90 to 1.11 | 0.80 to 1.25. Easier to meet, but it could call a cut of nearly 20% or a rise of nearly 25% negligible. | |
| 2. Range for antibody level (F03) | 0.67 to 1.50 | A tighter range, such as 0.80 to 1.25. The proposed one could call a 1.4-fold gain negligible. | |
| 3. An interval inside the range that excludes 1 | Negligible | An effect in that direction. This would remove the risks described in the first two rows. | |

If approval, or any later change to section 1, comes after someone has read a search result, abstract or report for a question, the negligible conclusion is unavailable for that question. Any negligible conclusion must also say that Claude proposed the ranges while recalling the direction of some results.

Approval lets reading start on these six questions. It doesn't lift the hold on expanding the atlas beyond the pilots.
