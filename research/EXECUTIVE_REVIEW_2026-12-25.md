# IKHIS | Executive review

**NFB · 25 December 2026 · Six-question pilot, revision 2.0**

> **Continue validation and hold expansion.** IKHIS can show a reader exactly where evidence for an immune mechanism runs out. That is a promising research product. Its value now depends on whether readers using it make fewer consequential mistakes than readers given the same facts in a conventional summary. That comparison has yet to be run.

[Two-page brief](../output/pdf/IKHIS-executive-review-2026-12-25.pdf) · [Search the atlas](pilot-v2/results/atlas.html) · [Six answers](pilot-v2/results/QUESTIONS.md) · [Clinical review guide](pilot-v2/REVIEW.md)

## Where the project stands

The [restart plan](PLAN.md) asks what a human immune function contributes to health. The HOST perspective records what changed under a defined exposure. The PATHOGEN perspective records naturally occurring events in people with altered immunity. A shared study, a change in group averages, an individual association and an explanation of treatment benefit require different evidence. **Making those distinctions visible is the strongest achievement to date.**

| Work | What exists | What it establishes |
|---|---|---|
| Earlier resources | [Atlas release 0.2.0](../atlas/reports/RELEASE_0.2.0.md), [candidate 0.3.0](../atlas/reports/CANDIDATE_0.3.0.md) and [study catalogue](../data_dictionary/README.md) | Reusable identifiers, source locations and historical work. The candidate awaits its own review. No prior model validation carries over. |
| [First pilot](pilot/README.md) | Five reviewed entries and one supplement. Reviewers labeled 11 of 39 original proposals supportive. | The first task exposed a real ambiguity. Readers disagreed on whether integration changed a conclusion, and instructions changed during adjudication. The 48 corrections or disputes in 118 records measure editorial work and disagreement. |
| [Revised pilot](pilot-v2/README.md) | Six questions, 18 specified comparisons, 24 distinct results. All 42 prior and supplemental proposals are traced to 87 component judgments. | Readers can consistently classify these selected designs. No starting pair linked an experimentally measured response to a natural event in the same people. No comparison established a causal explanation. |
| [Searchable resource](pilot-v2/METHODS.md) | 160 observations, including 25 definition checks. The dictionary has 282 archived terms and 10 provisional labels. | It supports lookup from either perspective. The collection contains repeated results and overlapping studies. Neither the record count nor the term count estimates coverage. |

I would position IKHIS as a way to check a specific inference against its sources. [ImmPort](https://docs.immport.org/) provides access to immunology study data. [IDSA](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) provides an expert resource on immunomodulator-associated infections. The case for IKHIS rests on whether a researcher can judge which explanations those data support. This positioning remains a hypothesis about reader needs.

## What the earlier support labels mean

I re-counted the [original proposals](pilot-v2/results/proposals.csv) against the [reconciled components](pilot-v2/results/components.csv). Each proposal counts once if any one component meets all requirements in that row. This is a retrospective audit of the same 11 proposals. The rows answer progressively narrower questions. They do not estimate a change in accuracy.

| Requirement | Proposals | Which ones qualify |
|---|---:|---|
| Originally labeled supportive | 11 | Original five entries only |
| Measurement and outcome analyzed in the same people | 5 | P01.5, P04.6, P04.7, P05.2, P05.6 |
| Also measured before the event in a cohort initially classified as eligible | 2 | P04.7 and P05.6 |
| Also used a controlled functional response | 1 | P04.7, an assay nested in a vaccine trial |
| Also verified who could serve as a control at each event time | 0 | P04.7 remains uncertain under this stricter rule |

Two details explain the drop. [The vaccine report](https://www.nejm.org/doi/pdf/10.1056/NEJMoa013441?articleTools=true#page=6) describes a pre-event association. Its wording leaves unclear whether people who became cases later could serve as controls earlier. [The registry report](https://haematologica.org/article/view/8535) counted a blood culture being drawn, regardless of the result. That is a care decision. The order of events recorded on the same date is unresolved. Both reports remain informative within these limits.

**The separate 18-comparison exercise** includes five same-person analyses. Three meet the initial timing rule. Applying both [stricter checks](pilot-v2/results/SENSITIVITY.md) leaves one, P02c, a [baseline clinical score with an inconclusive estimate](https://pmc.ncbi.nlm.nih.gov/articles/PMC5531223/#GUTJNL2015311079TB6). It involved no experimental response. These selected cases cannot establish how often stronger evidence exists elsewhere.

## Where the method needs a second question

**A direct link and convergence across studies deserve separate judgments.** Requiring measurements in the same people is a useful safeguard when asking whether an individual response preceded an outcome. Using that requirement as the sole measure of scientific value would discard much of what makes two perspectives useful.

For each proposed connection, record two answers. Did a study test the individual relationship? Separately, do independent studies address the same narrowly defined question using designs with different likely biases? [Lawlor and colleagues](https://pubmed.ncbi.nlm.nih.gov/28108528/) describe the logic of such triangulation. State the shared claim, what could bias each estimate and whether the biases could explain agreement. Allow an explicit “different questions” judgment.

For example, [P01](pilot-v2/results/QUESTIONS.md#p01) places cell counts beside a separate measurement of cell migration. That pairing helps distinguish quantity from function. The different measures and controls prevent treating those studies as independent confirmations of one causal pathway. A useful dictionary can earn its value by helping readers see precisely that boundary.

## What could change the decision

| Issue | Evidence and consequence |
|---|---|
| Experimental breadth | Of [52 HOST records](pilot-v2/results/inventory.csv) in the six entries, 36 concern therapy or vaccination, eight have no imposed exposure and eight concern challenge or ex vivo studies. Seven of those eight belong to P06. Only two distinct dedicated experimental records enter the fixed comparisons. The broader coverage rule passes on a partial match in P01. Comparable diagnoses alone cannot establish shared participants. |
| Reader reliability | [Two masked machine readers](pilot-v2/results/READINGS.md) agreed on 17/18 designs and 12/13 outside the five controls. Only six rows required an applicable timing and risk-set judgment. Both readers used the same model family. Agreement on these codes does not certify the underlying numbers, definitions or conclusions. |
| Study selection | [Initial screeners](pilot-v2/results/SEARCH.md) agreed on 19/29 classifications. Only four of nine experimental candidates selected by either reader were common to both. The later abstract exercise would retrieve 15/29 and preserve six known eligible reports. It used familiar records, measured a different task and left the yield among exclusions unknown. |
| Source verification | Three of 24 results rest on abstracts. Including eight online or indexed readings without equivalent local text raises limited access to 11/24, above the pilot’s one-third threshold. In the [Dutch crossover trial, Table 1](https://upcommons.upc.edu/bitstreams/df1430dc-f65c-4636-a59e-b70b691aa428/download#page=111), 134 episodes divided by 41 participants give 3.27 versus the reported 3.5. The [calculation](pilot-v2/results/arithmetic.csv) warrants clarification. It does not supersede the reported paired estimate. |
| Validation and upkeep | The [local lock](pilot-v2/protocol/METHOD.md) documents known cases. The [review worksheet](pilot-v2/results/clinical-review-template.csv) has 18 fixed comparisons and 16 earlier flags, with no human decisions or times recorded. The original 60 person-hours were a planning assumption. Update cost remains unknown. |

## The next investment

1. **Preserve the work privately.** The local revival branch is at `8c9100d`. Its committed tree lacks both pilots. The [public GitHub repository](https://github.com/nickbrazeau/ikhis) is unarchived and its default README still describes the earlier work. Save a reviewed, versioned snapshot of the methods, eligible data and outputs. Keep restricted article copies separate and test restoration outside this checkout.
2. **Resolve the current clinical questions.** Have a clinician and a methods reviewer read independently before reconciliation. Begin with the vaccine risk set, the registry proxy and the crossover arithmetic. Verify the [skin outcome denominators](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/) and resolve or explicitly withhold disputed claims. Record minutes, conflicts and reasons. The initial source audit found one material correction. Three more distinct material disputes would exceed the local 20% limit. The [current code](pilot-v2/tools/analysis.py) records clinical status as unevaluated. A completed worksheet needs a separate reconciliation step.
3. **Test the value of integration.** Use the [planned 12 unseen study families](PROTOCOL.md#a-practical-decision-test) if available. Freeze an independent reference answer for each. Compare the linked presentation with the same facts organized by publication. Give both versions the same definitions, numbers, citations and time limit so that better extraction alone cannot explain a difference. Give each reader only one format per case and balance formats across readers. Include true links, unmatched pairs and one-sided evidence. Count consequential errors first, then complete answers, retrieval time and the cost of updating one entry.
4. **Let the result determine the product.** Fewer major errors without missed real links would justify a larger evaluation. Faster lookup alone supports a dictionary and evidence index. Persistent overinterpretation favors separate views with explicit gaps. Twelve cases would guide design and would not establish superiority. Defer broad extraction, prediction and network modeling.

The independent reading proposal draws on [Cochrane’s guidance on study reports and duplicate extraction](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05). [AGReMA](https://jamanetwork.com/journals/jama/fullarticle/2784353) informs the distinction between an association and an identified mediated effect. This pilot is a targeted review of aggregate publications.

**Verification on 25 December 2026.** I reproduced all 19 revised outputs without changes, checked the local source files and output checksums, and ran 22 revised and 16 earlier tests plus the offline navigation checks. I recalculated the nested proposal counts and HOST distribution from the saved tables. These checks establish local reproducibility. I did not perform a new literature screen, clinical adjudication or test on unseen cases.
