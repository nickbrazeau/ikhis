# Triangulation in IKHIS

**Method 2.1 · 25 December 2026 UTC · Working protocol, pending human evaluation**

[Review sheet](REVIEW.md) · [Six worked examples](PILOT.md) · [Full protocol](../PROTOCOL.md) · [Frozen 2.0 reading rules](../pilot-v2/protocol/READING.md)

> **Give two answers for each claim.** Did anyone relate the measurement to the event in the same people? Separately, do different methods with different sources of bias point to the same answer? Either question may have an answer when the other remains open.

HOST and PATHOGEN describe where an observation came from. They tell us little about independence. A single trial can supply both arms. Two clinical designs can help triangulate a treatment effect even if neither includes a laboratory measurement. Keep the conclusions from each arm visible.

## 1. Specify the claim before comparing results

Give each claim an ID and one sentence with a population, setting, intervention or marker, reference, outcome definition, unit, effect measure, time origin, exposure duration and follow-up. Name the direction of interest and a credible rival explanation. Specify what evidence could distinguish them. Record who has already seen the results. Mark any later change as an amendment and retain the original.

| Question | What would address it? | Common overstatement |
|---|---|---|
| Does an intervention change the readout? | A contrast on the specified measurement at the relevant visit | Treating a change in the readout as clinical benefit |
| Does an intervention change the event rate? | A comparative clinical estimate with the right denominator and time at risk | Attributing the difference to one component of the intervention |
| Does the marker predict later events? | A joint analysis of marker and outcome with defensible timing and sampling | Inferring individual risk from two group means |
| Does the marker mediate the effect? | An identified pathway-specific comparison, with assumptions and alternatives examined | Treating any combination of the first three answers as mediation |

Split these into separate claims even if one article reports them all. Use “agreement on an association” for a descriptive or prognostic target. Reserve causal language for a causal question whose assumptions can be defended. A study of a different link in a proposed chain can make an explanation more plausible or rule out a simple story. Explain how, and keep that contribution separate from a second test of the same claim.

**When the arms measure different things**, write down the assumption that connects them. For example, a blood count and a functional assay would have to track the same capability over the relevant range before one could stand in for the other. State what independent evidence supports that assumption, the prediction each design makes under the shared explanation and its rival, and what remains if the assumption fails. If the rival predicts both findings equally well, report the complementary observations and the unresolved distinction.

## 2. Record the direct evidence

Keep the [2.0 design, order, risk set and analysis](../pilot-v2/protocol/READING.md) for each specified measurement–event comparison. Identify the exact analysis that pairs people and outcomes, if any. Give the estimate and uncertainty. Say whether the event was naturally observed, a proxy or part of an assigned challenge. Record selection, timing ambiguities and which exclusions change the interpretation.

A linked analysis can be retrospective, selected or inconclusive. A prospective association requires a documented earlier measurement and a justified risk set. A claim about an experimental response and natural illness additionally requires both in the analysis. Convergence elsewhere never changes these fields.

## 3. Map each approach to the claim

Before comparing effect directions, use the [review sheet](REVIEW.md) to record the design and its limitations.

1. **Identify the underlying evidence.** Group reports, registrations, follow-ups, corrections, overlapping pools and subsamples by recruitment and shared data. Check calendar, sites and eligibility. A review, guideline or second reader can clarify a result without contributing another population. Trace shared control groups, outcome definitions, laboratory pipelines and adjustment models even across different populations.
2. **Check fit.** For each result, record exactly which claim it addresses. Preserve the original reference, denominator, unit, scale, estimate and interval. Align direction explicitly. Justify any translation across settings, measures, duration or follow-up and specify what agreement would look like on each scale. A proxy needs a defensible mapping to the target. If a difference changes the question, give the result its own claim.
3. **Predict the main errors.** For each design, identify the mechanism that could distort its estimate and the expected direction relative to the stated contrast. Explain when the direction is unknown. Consider confounding, selection, ascertainment, measurement error, attrition, reporting and timing. Write down a plausible bias that could generate agreement across designs. Two distinct design names alone give no protection against that error.
4. **Look for contrary evidence.** Log negative, missing, inaccessible and imprecise results separately. Identify the strongest challenge to the preferred interpretation. Record where a search or source limitation could change the judgment.

## 4. Compare approaches and report the reason

Apply the following questions in order to **each pair of candidate approaches**. Retain failed comparisons and their reasons. Stop at the first applicable limitation. A comparison can still be useful when it fails a condition.

| Question | If the condition fails |
|---|---|
| Are there two proposed tests? | **Insufficient evidence.** State whether zero or one directly addresses the target. |
| Do they address the same underlying question with justified timing, contrasts and units? | **Different questions** for a documented mismatch. **Unresolved** if the mapping cannot be verified. |
| Are the populations and inputs demonstrably independent? | **Dependent** for shared evidence. **Unresolved** for unknown overlap. |
| Do the approaches differ in how they identify the effect? | **Replication only** for the same approach in independent populations. Describe whether the results replicate. |
| Are the dominant sources of bias plausibly unrelated? | **Shared bias** if one credible process can account for both results. **Unresolved** if the relationship is unclear. |
| Can the estimates discriminate between the proposed explanations? | **Inconclusive** if precision, missing information or sensitivity to assumptions prevents a judgment. |

For pairs that pass, record one of the following judgments and show the supporting contrasts.

- **Convergent for** or **convergent against** the specified claim. The informative estimates support the same conclusion after considering their likely biases. Explain why a shared error or alternative pathway is unlikely to account for it.
- **Convergent on a negligible effect.** Both estimates and their uncertainty fall inside a justified range specified before reading results. An interval crossing the null is insufficient. Leave this option unavailable if there was no prior range.
- **Discordant.** Comparable, sufficiently precise estimates support incompatible answers after alignment, or a direct test supports the difference. Examine timing, effect modification, ascertainment and bias. A difference in statistical significance alone cannot establish conflict.

Do not require identical numerical estimates across methods. Compare plausible magnitudes as well as directions where the scales allow it. Two methods biased in opposite directions can be particularly informative. Unknown direction requires an explanation and a sensitivity argument before claiming convergence.

**For more than two approaches**, inspect every candidate pair. Summarize once per claim and identify the independent approaches carrying the conclusion. Show any contrary or unresolved comparable evidence alongside it. A credible incompatible result prevents an unqualified convergence judgment. Explain why an imprecise or indirect result limits the conclusion. Never choose a favorable subset, count significant findings, sum confidence points or automatically pool effects.

**Test the conclusion.** Reassess after removing each study family and each method in turn, excluding proxies and uncertain overlap, and changing each disputed assumption. If a removal leaves one method, label the loss of triangulation and describe the remaining estimate. Preserve disagreements about dependence and bias. State the narrowest conclusion that survives and the observation that would change it.

## 5. Two examples of the distinction

**Illustration with invented data.** Consider a reminder service and 30-day attendance. A randomized offer and a rollout at an administrative cutoff in an independent population target the same local effect of offering the service. Assume comparable participants close to the cutoff, the same follow-up and independent attendance records.

| Approach | Estimated attendance difference and 95% interval | Leading concern and prediction |
|---|---|---|
| Randomized offer | +6 percentage points (+3 to +9) | If participation records are lost disproportionately for nonattenders in the offer group, the apparent increase is too large. Check records for all randomized people. |
| Rollout at a cutoff | +5 percentage points (+2 to +8) | A simultaneous reduction in appointment capacity on the eligible side could mask some increase. Check concurrent policy changes and continuity at the cutoff. |

If checks make material distortion unlikely, the findings could converge on improved attendance. Neither study measured the proposed intermediate step of understanding the reminder. That pathway remains open. A shared change in attendance coding could undermine convergence. A second randomized offer alone would assess replication. Replacing the second estimate with +5 (−9 to +19) would leave the comparison inconclusive.

**The converse occurs in the pilot.** [P04c](../pilot-v2/results/QUESTIONS.md#p04) contains an individual analysis with a sampling question. Another trial uses a different immune readout and vaccine. That result cannot confirm or contradict the first marker association without an argument connecting the contrasts. See the [case assessment](PILOT.md#t04).

## Review and provenance

A clinician and a methods reviewer each save an independent, dated reading before reconciliation. Keep original decisions, source locations, declared conflicts, prior exposure, time spent and reasons for changes. Report agreement separately for direct design, fit, independence, bias and conclusion. Repeatability among automated readers does not establish clinical validity. The [planned evaluation](../PROTOCOL.md#a-practical-decision-test) uses unseen study families.

This revision follows [Lawlor, Tilling and Davey Smith](https://pmc.ncbi.nlm.nih.gov/articles/PMC5841843/) on a shared causal question, timing and different sources of bias. IKHIS makes a conservative additional choice for its independent-evidence label. Analyses reusing participants remain sensitivity evidence even when the analytic methods differ. The labels and sensitivity checks above are project conventions. See also Cochrane on [multiple reports](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05) and [the limitations of significance counting](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-12), and [AGReMA](https://jamanetwork.com/journals/jama/fullarticle/2784353) for reporting mediation analyses. Reporting an analysis does not verify its identifying assumptions.

The [worked examples](PILOT.md) are retrospective applications to existing material. The [original method and lock](../pilot-v2/protocol/METHOD.md) still govern the original rerun. No new case was opened, no human assessment was imputed and expansion remains on hold.

## Reproduce the worked examples

Run the following from the repository root with Python 3.10 or later. All three commands use the standard library and work offline. See the [pilot reproduction notes](../pilot-v2/METHODS.md) for optional source checks.

```sh
python3 -I research/pilot-v2/tools/rebuild.py
python3 -I research/triangulation/check.py
python3 -I research/triangulation/test_check.py
```

[Claims](claims.tsv) records the targets, competing explanations, direct readings and sensitivity judgments. [Lines](lines.tsv) maps all 24 results to their roles and potential biases. [Pairs](pairs.tsv) records every pair of proposed tests within a claim, including near matches. The fields follow the decision order in section 4. A failed condition ends the comparison and later fields take `na`. No negligible-effect range was prespecified for these examples.

The checker validates coverage, cross-references and the internal consistency of recorded decisions. It cannot verify an inferred direction of bias, establish independence from different study names or decide whether an effect is meaningful. The synthetic tests exercise the rules separately from the six examples. After an intentional annotation change, use `python3 -I research/triangulation/check.py --write` to refresh only the worked examples. Preserve the old reading and document the reason for revision.
