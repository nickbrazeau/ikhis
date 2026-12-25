# Critical evaluation of the IKHIS restart plan

**Keep the function-first atlas and its two perspectives. Change the way claims earn support.** The earlier [working plan](../PLAN.md) asks a useful question. What does a measured human response tell us about an infection seen in clinical care? The [pilot](README.md) shows why each answer needs a named comparison, an explicit denominator and a separate judgment about whether the data explain an outcome.

The clearest example is [P04](entries/P04-immune-recall-after-transplant.md). One vaccine trial found immune responses and fewer zoster cases at group level. Another trial, studying a different vaccine, tested a potential antibody correlate and gave an inconclusive result. An entry-wide L4 tells the reader that a formal test exists somewhere in the setting. It gives no indication which vaccine was tested, what the test found or how plausible the proposed explanation is.

## What the earlier plan got right

- **Start with human function.** The [blueprint](../BLUEPRINT.md) makes both directions of inquiry possible. An unexplained clinical outcome remains searchable even if its underlying function is unclear.
- **Separate four different questions.** Did the intervention change a measurement? Did it change clinical events? Was an earlier measurement associated with a later event in the same people? Did that measurement explain the effect? These questions survive the pilot. The last two require distinct evidence.
- **Count populations carefully.** A label, a trial report and a registry record may all describe one group of participants. Even named study families can overlap. An event, a person, a sample and a year of follow-up carry different information.
- **Keep a missing result visible.** Definitions, ascertainment and reporting thresholds matter. For example, a registry that publishes only events above a threshold can omit a particular infection even if cases occurred.
- **Make integration testable.** The original plan asked which sentence changed after the other arm was read. The test revealed a real disagreement over what counts as narrowing a claim. Keep the comparison exercise for evaluating the method. A required change in every entry would encourage overstatement.

## What the pilot exposed

| Problem in the earlier approach | Pilot evidence | Recommended revision |
|---|---|---|
| Too much depended on prose and several review forms | The [protocol](../PROTOCOL.md) lists what to capture. It left the identifiers, storage and consistency checks to the reader. The pilot used 18 fields, yet 29 of the 42 corrections called minor touched the limits field. | Give related outcomes, subgroup denominators, derivations and missing data their own places. Store each estimate once and generate the summary tables. |
| A selective result can stand for an entire paper | Auditors added 12 observations. Ten separated numbers already in the prose or another record. Two supplied information the drafts had omitted. | Record all relevant comparisons in a family, with reasons for excluding alternatives. Identify the prespecified outcome and label exploratory analyses. |
| Access and verification are easily conflated | Originally two records, P04-P3 and P04-P6, contained numbers absent from the locally cited passages. Both could pass a quote search. The [later source check](verification/source-update.md#p04) recovered the publisher’s tables and found a separate discrepancy. | Store the locator for each number. Track access, text matching, interpretation and subsequent corrections separately. |
| One level compresses several different judgments | The two initial readers agreed on base levels for four of five entries. The adjudicator rated three above both readers after the instructions changed. Recheckers questioned the kind or finding of 16/39 rows. | Use a row per comparison. Show design, direction, certainty, competing explanations and overlap. Define which results are comparable before assigning a conflict. |
| The experimental arm was undersampled | In P01–P05, 42/45 HOST records concern drugs or vaccines. The one ex vivo experiment enters no link. Five P04 links use cell readouts after vaccination. | Track the perturbation separately from the assay. Select future cases from experimental evidence as well as clinical events. |
| The meaning of a dictionary term could depend on the study | The [dictionary](DICTIONARY.md) now maps 127 source phrases through 156 mappings. Twenty-three phrases require more than one meaning. “Serious infection” can denote a hospitalization, a regulatory category or a specific study definition. | Define each meaning independently of effect estimates. Retain the authors’ wording and give readers links to every use. |
| A technically correct title can hide the answer | A short summary helps, but the full entries still mix results, source audit and reviewer debate. In the first lookup exercise one question required a detour and two concerned material outside the collection. | Put the strongest sentence from each arm, its limits and its evidence first. Keep the review history accessible separately. Test the revised navigation with new readers. |
| Several disciplines were expected to review the work | Source auditing, blind reading and rechecking each caught issues. Of 202 adjudicator changes, 32 needed corrections. Clinical-immunology review remains outstanding. | Use automated checks for text, units, identifiers and arithmetic. Ask a clinical reviewer to assess case definitions, outcome timing, comparability and attribution. |
| The route from a pilot to a broad atlas was unclear | The [original plan](../PLAN.md#what-to-report-at-the-end) gave evaluation questions but few thresholds for abandoning a format. The pilot crossed its correction threshold. Automated workflow usage cannot estimate human time. | Freeze a revised rubric before the next readings. Record human minutes per stage, retain a negative control and decide explicitly which errors preclude expansion. |

## Did integration add anything?

The answer depends on how the readers interpreted the starting sentence. The independent reader judged four entries narrower after combining the arms. With stricter instructions, the adjudicator classified all five as additional evidence only. The new instruction required a claim that a single arm could defend but that the other arm showed to be wrong or too broad. Some original “before” sentences were already too strong.

Using the adjudicator as verifier triggers the [pilot fallback](EXPECTATIONS.md). The recommendation is to keep linked tables for HOST measurements and clinical events, identify explicit gaps and let a short interpretation explain what changes. The pilot cannot establish whether readers make better decisions with this format. That would require testing comparable cases with different readers, the [separate comparison](../PROTOCOL.md#a-practical-decision-test) proposed in the plan.

Two lists help focus review. Four supported links cite only clinical records in the key numbers column. The recheckers also questioned four supported classifications. The lists overlap only in part.

| Concern | Links |
|---|---|
| No explicit HOST citation | P01 #5, P05 #1, #2 and #6 |
| Kind or finding questioned at recheck | P01 #5, P03 #1, P04 #7 and P05 #6 |

See the [link data](data/links.csv) and [questions for each of the 16 links](verification/review-list.md#link-questions), with pointers to the individual rechecks. A clinical report can include a relevant marker. An absent HOST citation alone does not settle the validity of the interpretation.

## Limits of this evaluation

The original methods and product reviews examined the repository overview, [plan](../PLAN.md), [blueprint](../BLUEPRINT.md), [protocol](../PROTOCOL.md), [opening questions](../FIRST_REVIEW.md), [reading sheet](../READER.md), [source review](../SOURCE_REVIEW.md) and [worked examples](../EXAMPLES.md). Their reports are in the [review data](data/verification_results.json). The earlier PDFs were not evaluated for visual design. The initial clinical-immunology review stopped without a report.

The cases were deliberately selected. Searches were targeted. The [sixth case](entries/supplement/P06-early-inflammatory-coordination.md) is a later supplementary assessment. Shared machine models, changes to the rubric, incomplete source access and the lack of clinical adjudication limit every conclusion about review quality. The pilot cannot establish general accuracy, comprehensive coverage, or whether a biological mechanism is correct.

[Results and decision rules](README.md#3-decision-rules-and-results) · [Primary source checks](verification/source-update.md) · [Review priorities](verification/review-list.md)
