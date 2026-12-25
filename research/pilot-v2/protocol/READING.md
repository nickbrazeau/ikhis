# Reading a comparison in the IKHIS pilot

**Revision 2.0 · 25 December 2026 UTC** · One set of rules for every reader. [Question sheet](questions.tsv)

Read the assigned source locations before looking at any other reader’s decisions. Use published aggregate human outcomes. Do not describe procedures involving infectious material, infer unmeasured susceptibility, or make treatment recommendations.

## Unit of analysis

One row concerns one named measurement and one named event for a specified population, contrast, and time window. Split a second population, assay, event definition, or analysis set into another row. Record the clinical result even where no paired measurement is available. Preserve secondary, null and contradictory findings. A synthetic example tests logic only.

1. Trace the study, people or samples, comparator in the order reported, time origin, risk set, estimate with units, and precision or its absence. Give the page, table, figure, registry field or abstract section for the numbers. Distinguish numbers read directly from calculations. Use the specified analysis window and flag overlapping people or missing data.
2. **HOST** is an imposed perturbation with an observed response. Code the imposed contrast separately from the readout. A human challenge or a response to a controlled ex vivo stimulus qualifies for the core experimental set. A drug or vaccine contrast goes in its own category, even if the response was measured using a cell assay. A direct perturbation within that assay can supply its own row if the study actually compares it. A baseline value or a routine-care exposure alone is observational. Symptoms following assigned exposure stay within HOST.
3. **PATHOGEN** requires a naturally occurring clinical event or an explicitly labeled proxy in people with altered immunity. Distinguish detection, syndrome, adjudicated disease, care use and death. A clinical cohort can also measure a baseline marker. A treatment assignment does not count as measuring its proposed mediator.
4. Give the strongest design for the **specified comparison only** using the table in order. The code describes the evidence available even when the direction is unclear. Use a named assignment or population to establish shared membership. Similar names and article co-location are insufficient. With different or unverified populations never infer a joint distribution.

| Code | Apply when |
|---|---|
| within | Both endpoints follow or belong to a controlled exposure study, with no naturally occurring outcome in this comparison. Includes baseline measurements grouped by later challenge symptoms. |
| context | The proposed comparison involves only contextual material, a clinical decision instead of an infection or proxy, or an unrelated population outside the stated scope. |
| linked | A report explicitly relates the measured marker to the outcome in the same people, even when retrospective, selected or inconclusive. A clinical marker can qualify without an imposed HOST experiment. |
| group | Both measurements and events are reported for corresponding comparison groups in one family. Nested subsets are allowed. Retain different windows and any crossover. A missing individual analysis never upgrades this code. |
| separate | Different or unverified populations supply distinct empirical results on both sides. Overlap in a pooled report alone does not establish corresponding groups. |
| unpaired | At least one relevant result exists, but the specified measurement, event, or corresponding comparison is missing. Includes an assignment with no marker result. |
| gap | The question specifically asks for an unreported analysis or missing test and no such result is located. Search limits must remain visible. |

## Additional decisions

- **Order** is `before`, `unclear`, `after` or `na`. Code it for linked comparisons and within-HOST associations. Require a documented measurement before each qualifying event or a correctly updated risk interval. A visit before the end of follow-up is insufficient.
- **Risk set** is `complete`, `selected`, `unclear` or `na`. A defined analytic cohort with eligible people who remained event-free can qualify. Record missing observations. Conditioning on later infection, survival or future treatment makes a set selected. A valid nested design needs its sampling justification. For other designs use `na` for both order and risk.
- **Analysis** is `none`, `association`, `correlate`, `mediation` or `isolated`. Use association for ordinary individual comparisons, including retrospective groups. Correlate requires an explicit statistical correlate-of-protection analysis. Mark mediation only for an identified indirect effect or equivalent decomposition of the proposed pathway. Isolated requires a contrast isolating the measured function with competing changes controlled. Assigning a multi-effect treatment or replacing a product alone does not satisfy this condition. A test can be inconclusive.
- **Interpretation** separates direction of the individual estimate from the two marginal results. Never infer the former from the latter. A confidence interval crossing the null allows both directions, not equivalence or opposition. Label a reported direction with no contrast interval as limited. Marginal intervals are not an interval on the contrast. Do not reconstruct a rate ratio from medians. Report exploratory, proxy, subgroup, multiplicity and ascertainment limits alongside results.
- A **prospective association** requires linked evidence, before and complete. A cross-arm association further requires an experimentally measured response and a naturally occurring event in that analysis. A **causal explanation** additionally requires an informative mediation or isolated-function analysis, identified assumptions and review of alternative pathways. A correlate never suffices on its own.
- A **conflict** requires comparable populations, reference, exposure, measurement, case definition, analysis unit, time window and adjustment strategy. Require incompatible precise estimates or a direct test of difference. Otherwise preserve both results as unresolved or different questions. Count trial reports, follow-ups and overlapping pools once per population for replication. Never pool these pilot cases.

## Record the reading

Return tab-separated rows with these fields, one per question in the assigned set. Use a single line per row. Keep the two results short. Where a result is absent say what was unavailable. For an abstract, identify that access limit. Do not copy study prose.

```text
id	design	order	risk	analysis	measurement	event	locator	reason
```

Describe any prior exposure to ratings, sources that could not be checked and the date separately. A second machine reading can test repeatability. Clinical review, timing and conflicts of interest require separate records.
