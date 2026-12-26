# Amendment 1 to the third pilot

**25 to 26 December 2026 UTC** · Applies to [claims.tsv](claims.tsv) and [search.tsv](search.tsv) as committed in `5e5bb05` · **Settled by agents, before any of the pilot's searches was run**

> **Bottom line.** Codex's questions and searches left out rules that the [method](../../triangulation/README.md) asks for before anyone reads results. NFB asked for agents to do the reviewing and arbitrating, and they settled the missing rules. This file records what they decided and why. The six questions haven't changed, and the original searches stay on file. NFB hasn't checked the individual decisions.

## Who decided

| When (UTC, on 25 December 2026 unless another date is given) | Who | What |
|---|---|---|
| 14:01 | Codex drafted, Claude committed | The questions and searches |
| By 15:44 | Claude | A first version of these rules, for NFB to approve. Committed at 17:11 (`87f19f3`) |
| 17:04 | NFB | Asked for agents to act as the reviewers and arbitrators, with no further questions |
| 17:13 to 17:46 | Three reviewers, working separately: statistics, evidence synthesis and clinical outcomes | Reviewed the open choices |
| 17:13 to 17:46 | A fourth agent | Rewrote the searches |
| 17:46 to 18:04 | A fifth agent, as arbitrator | Made the decisions in sections 1 to 5, except the search changes noted in section 3 |
| 18:39 to 20:29 | Three more reviewers, agents who practised on invented studies, and a second arbitrator | Checked the files and the program. The second arbitrator settled what they found, the search changes and section 8 |
| 20:50 to 04:40 on 26 December | More reviewers and practice agents, and a third and a fourth arbitrator | Checked everything again and practised on two more sets of invented studies. The two arbitrators settled what they found, including the last table in section 8 |

[RULINGS.md](RULINGS.md) has the arbitrators' decisions in full, with the reviewers' objections. This file summarises them.

Nobody showed the panel which options Claude had proposed. That first version was in the same project while they worked, but the logs show that none of them opened it. The final ranges still match it everywhere except F06, where it had 0.90 to 1.11. That includes the two choices where the arbitrator overruled all three reviewers. Every member runs on the same model as Claude, so they may share its blind spots.

## 1. When an effect counts as negligible

Each question has three slots, a, b and c, each for one study of a given kind. Two methods can [agree that an effect is negligible](../../triangulation/README.md#4-compare-approaches-and-report-the-reason) only if both results fall inside a range set beforehand. This pilot uses the whole 95% interval. [ranges.tsv](ranges.tsv) holds the same values for the program.

| Question | Compared as | Range | Why | Did the reviewers agree? |
|---|---|---|---|---|
| F01 · RSV admission in infants | Risk ratio | 0.90 to 1.11 | A wider range could call 19% fewer admissions negligible. For vaccine trials, WHO suggests [tighter limits](https://cdn.who.int/media/docs/default-source/prequal/vaccines/who-trs-1004-web-annex-9.pdf) for infants and severe disease. | **No.** All three chose 0.80 to 1.25 |
| F02 · Febrile neutropenia | Risk ratio | 0.90 to 1.11 | At 200 cases per 1,000 patients, 0.80 to 1.25 would let 40 fewer or 50 more cases pass as negligible. This range allows about 20 either way. | Yes |
| F03 · Antibody level after a booster | Ratio of geometric means | 0.67 to 1.50 | FDA applies [this test](https://www.fda.gov/files/vaccines,%20blood%20&%20biologics/published/Guidance-for-Industry--Clinical-Data-Needed-to-Support-the-Licensure-of-Seasonal-Inactivated-Influenza-Vaccines.pdf) to antibody levels when it compares lots of an influenza vaccine. | Yes |
| F04 · Antibody level and later infection | Direction only | None | `claims.tsv` lets each study keep its own antibody categories, so no single range would mean the same thing in all of them. | Not asked |
| F05 · Influenza in adults with HIV | Risk ratio | 0.90 to 1.11 | One slot may hold an outbreak. If 200 per 1,000 fall ill, 0.80 to 1.25 could hide 40 to 50 cases per 1,000. | **No.** All three chose 0.80 to 1.25 |
| F06 · CMV disease after transplant | Risk ratio | 0.80 to 1.25 | This question asks how well a test sorts people. The range matches likelihood ratios (how far a result shifts the odds of disease) of about 0.7 to 1.4, and [teaching guidance](https://elentra.healthsci.queensu.ca/assets/modules/LR-module/significant_likelihood_ratio_values.html) calls 0.5 to 2 small. | Yes, though two said that having no range might be more candid |

**The two overruled choices.** All three reviewers wanted 0.80 to 1.25 for both questions, for different reasons. The report shows both questions under both ranges.

| Question | What the reviewers said | What the arbitrator answered |
|---|---|---|
| F01 | [GRADE's guide](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-14) of 0.75 to 1.25, the small numbers per 1,000, and the 69,000 or more infants that a tight range needs | Cochrane calls that guide "very rough". It marks an effect worth noticing, not the edge of a negligible one. [European guidance](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf) says a small study doesn't justify a wider range |
| F05 | A [WHO panel](https://pmc.ncbi.nlm.nih.gov/articles/PMC11369964/) on influenza drugs set 30 cases per 1,000 as the smallest important difference for people at high risk. FDA gives 40 to 45% as an example of how high the lower limit of influenza vaccine effectiveness should be. Two of the three also wanted a cap on cases per 1,000 | Those figures say when an effect is worth having, not when it is close to nil. At 50 cases per 1,000, the WHO figure would dismiss a vaccine that halves influenza |

**These cut-offs are judgments.** Only F03's range comes from published guidance, and that was written for influenza vaccine. The ranges are also hard to meet:

| Question | The fewest people a trial or cohort needs, in two equal groups |
|---|---|
| F01 | About 140,000 infants at 10 admissions per 1,000, or 70,000 at 20 |
| F02 | About 5,600 patients at 200 cases per 1,000 |
| F05 | About 27,000 people at 50 cases per 1,000 |

A test-negative study, such as the one F01b asks for, needs far fewer: about 5,600 people at best. In F06, no pair is expected to be able to earn the label, because F06a and F06b use the same method and F06c asks a different question.

## 2. How a pair gets its label

The [reading guide](READING.md#how-a-pair-gets-its-label) lists the order. The program applies it, so nobody chooses a label. The reviewers pointed out these gaps and suggested rules, and the arbitrator chose between them.

| Rule | Why |
|---|---|
| Both limits, as printed, must lie strictly between the two ends of the range | It leaves nothing to rounding |
| An interval inside the range counts as negligible even if it excludes 1 | The label is about size. European guidance [accepts this case](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf) and says that if it looks wrong, the range was wrong |
| One result per study: the authors' main one, chosen by a [fixed order](READING.md#which-result-to-use) | Two careful readers could otherwise test different numbers from the same paper |
| Odds, hazard and rate ratios are used as printed | They are never closer to 1 than the risk ratio if the hazard ratio is steady, so they can't make an effect look smaller than it is. Two reviewers would have converted some of them to risk ratios |
| The labels are tried in order, and the first that fits is used | The method doesn't give an order, and one pair could otherwise be both "for" and "negligible" |
| Two results conflict if the 95% interval for one divided by the other excludes 1, or if they exclude 1 on opposite sides | The first is a [standard test](https://pmc.ncbi.nlm.nih.gov/articles/PMC1125071/), but it can miss a pair whose intervals are lopsided |
| A study whose main error pulls toward no effect can't support "negligible" unless a corrected analysis also lies inside the range | Study flaws tend to [create false equivalence](https://www.govinfo.gov/content/pkg/FR-1998-09-16/html/98-24754.htm) |
| Two methods differ only if they are in different [groups](READING.md#method-groups) | Readers could otherwise split on what counts as the same method |
| The report says what a negligible result rules out, never "no effect". It also names studies too small to show one | A narrow interval still allows some change |

**Two questions aren't expected to converge.** Going by their aims, every pair in F04 and F06 uses the same method or asks a different question, so they can only show whether a result repeats. The program decides from the screener's table, and leaves out of the count any question without two methods to compare. Nine pairs should be able to compare two methods: all three in F01, F02a with each of the others, F03a with each of the others, and F05b with each of the others.

## 3. How studies are chosen

**Read the largest study that fits each slot.** Size can be checked without using results, and it usually gives the narrowest interval. The [screening rules](READING.md#screening) cover ties, overlapping patients and closed papers. The three reviewers agreed.

**New searches replace the original ones.** [search-amended.tsv](search-amended.tsv) lists the changes to each search. The first arbitrator ruled only that the trial names should go. The searching agent made the other changes, including the five new aims, for the reasons in this table. The second arbitrator approved them before any search was run.

| Problem in the original searches | Slots |
|---|---|
| Named a trial | F01a required HARMONIE. F03b and F03c excluded VROOM |
| Limited to a place | F01b, F01c, F02c, and F04c in its aim |
| Limited to certain years, or to words such as 2021 or Delta | F01b, F04b, F04c, F05b, F05c |
| Required a word the question doesn't, or excluded a group it doesn't | F02a, F02b, F04b, F05a, F05c, F06b |
| Missed common spellings and word endings | All 18 |

- Each new search includes everything its original would find.
- F04b and F04c now share one search. It runs once and is screened for both slots.
- Five aims changed to match: F01b, F01c and F04c no longer name a place, F02b no longer names one drug, and F02c no longer asks for a community setting.
- The search covers records published by 25 December 2026 that were in PubMed by the day before.

## 4. When the reading counts as repeatable

| Check | Pass mark with 18 studies and 18 pairs |
|---|---|
| Readers give the same code for how the measurement was linked to the event (`design` in `links.tsv`) | At least 15 |
| Readers give the same pair label | At least 15 |
| Studies materially changed or still disputed after arbitration | At most 3 |
| Pairs materially changed or still disputed after arbitration | At most 3 |
| Studies read only as an abstract, or not at all | At most 6 |

The arbitrator checks every study and pair, including those where the readers agree. [METHOD.md](../../pilot-v2/protocol/METHOD.md) defines a material correction in item 6.

With fewer studies or pairs, five sixths rounds up, and one fifth and one third round down. The report prints every count. It also shows label agreement on the pairs that can compare two methods, but those are too few for a pass mark of their own.

If any mark is missed or can't be evaluated, the reading is "not yet repeatable". The next step is then to revise the rules, not to expand. [CONSORT's guidance on pilot trials](https://pmc.ncbi.nlm.nih.gov/articles/PMC5154046) also treats such marks as guides and not strict thresholds.

## 5. Contrary evidence

Reading only the largest study could miss one that disagrees. After the labels are fixed, the screener checks the abstract of every other report that fits. The program adds "contrary evidence not read in full" to a label if one of them has a 95% interval that contradicts it:

- For or against: the interval is on the other side of 1, or wholly inside the negligible range.
- Negligible: the interval is wholly outside the range.

## 6. Telling each prediction from its rival

`claims.tsv` names a rival explanation for each question, but not the evidence that would separate it from the prediction. Claude added this. The panel didn't review it.

| Question | What would tell them apart |
|---|---|
| F01 | Admissions for other respiratory illness, and how often admitted infants were tested for RSV. A change in admission or testing practice would show up in one or both. |
| F02 | Whether both groups had the same fever and blood-count rules, visit schedule and baseline risk. The rival needs at least one of these to differ. |
| F03 | Antibody level, infection history and health before the booster. The rival needs these to differ between the groups. |
| F04 | Whether the link holds among people of similar health who were vaccinated at about the same time and tested on the same schedule. The rival predicts that it would fade. |
| F05 | Whether everyone with symptoms was tested, and whether other respiratory illness also fell among vaccinated people. The rival predicts uneven testing or a similar fall. |
| F06 | Whether clinicians knew the test result, and whether the link holds among people with similar lymphocyte counts. The rival predicts that it would fade once these are accounted for. |

## 7. Who already knew results

These rules were not set blind. No search for this pilot had been run when they were settled, but several of the people and agents involved already knew something.

| Who | What they knew beforehand |
|---|---|
| Codex | Knew of at least two trials, because its searches name them. It left no record of whether it knew their results |
| Claude | Recognised both trials, and recalled the general direction of at least one likely study for each question |
| The first three reviewers and the first arbitrator | Each recalled the direction of a likely study for all six questions |
| The agent who rewrote the searches, the later arbitrators, and the agents who checked the files or practised with them | Not recorded |
| NFB | Not stated |

To limit the effect, the screener, both readers and the arbitrator each record what they recall before the search. Both readers and the arbitrator mark the studies they already knew, and the report repeats each answer without them. An agent may recognise most of these studies, so this pilot can't count as a test on unseen cases.

## 8. Details added while writing and testing the program

The first arbitrator's decisions left these points open. The second arbitrator approved or settled those in this table.

| Detail | Why |
|---|---|
| If a reader can't tell which way a study's main error pulls, it is treated as if it pulled toward no effect | The method asks for a check before claiming agreement when the direction is unknown |
| If a trial's main error is that people didn't keep to their group, an analysis of only those who did counts as a corrected one | It deals with the mixing that hides an effect. The main result still has to lie inside the range too |
| A P value below 0.05 counts as excluding 1 only if there is no 95% interval | The interval says more, and the two can disagree through rounding |
| Medians, ordinary means, geometric means without 95% limits and percentages without group sizes become a ratio without limits | They can show a direction but not a precise size |
| An interval at another level is turned into a 95% one | The range is tested with 95% intervals |
| A ratio printed the other way round is turned round first, without rounding, and then compared with the range | The ranges follow the question's order |
| A study is too small if its interval is at least as wide as the whole range | The ruling's 1.23, 1.56 and 2.24 are rounded. An interval of 0.901 to 1.109 fits the range but would have failed them |
| For F04, two results conflict only if they exclude 1 on opposite sides | Their antibody categories differ, so their sizes can't be compared |
| People and inputs count as independent only if the reports show it. A method group of other leaves a pair Unresolved | The method asks for "demonstrably independent" populations and leaves unknown overlap Unresolved |
| One converging pair is enough for a question's answer. One discordant pair overrides it, and two different converging labels make it [Mixed](READING.md#how-a-question-gets-its-answer) | The method asks for one summary for each claim with contrary results beside it, but gives no rule. The report lists every other pair |
| A study that was read can also contradict a label, unless it helps carry that label, and the report then says so. A P value counts here if there is no interval | The method says that a credible conflicting result rules out an unqualified answer |
| A question whose answer has such a note, or a point still in dispute, isn't counted as converged | The same |
| If a group has no events, or everyone in it has one, the calculator adds a half to each count | It is the usual correction. If a group has no events, there would be no interval without it |
| If only one of two studies reports the risk in its comparison group, the report uses it for both when it counts cases per 1,000 | It affects only that sentence, never a label |
| Retracted reports don't fit any slot | Their results can't be relied on |
| A study that doesn't make the question's own comparison can fill a slot with size 0, if nothing larger is left | The ruling counts such a study as zero and doesn't rule it out. Some aims, such as F06c's, ask for one |
| If the size for the question's own comparison isn't given, a number that covers more people counts, or 1 if there is no number | Writing 0 would say that the study doesn't make the comparison |

**Added in a third round.** More agents practised with the files on two more sets of invented studies, and two reviewers checked the files again. A third arbitrator settled what they found, two other agents checked its changes, and a fourth arbitrator settled the rest. This round also reworded three rows above (the corrected analysis, the medians and the missing size) and the one on conflicting results in section 2.

| Detail | Why |
|---|---|
| A study fits only if it matches the question's `target` as well as its `alignment`. In F01, admission with laboratory-confirmed RSV is enough. An age that the report leaves out doesn't make the fit unclear | Only the `target` names the comparison group in F02 and F05, and the one-year window in F06. F01's `alignment` asks for less than its `target`. A report on adults may not say so |
| Reports from one trial, cohort or database share a name whatever their dates, and so do reports that cover the same place over overlapping dates. A hospital isn't the same place as the region or country it is in. The screener opens a paper if its people could also be in another record. One database also counts as shared data | The method traces shared inputs even across different people, and an abstract may not mention them. If a hospital counted as its whole country, one study could keep every other study from there out of the question. The readers still mark such a pair unknown |
| A trial isn't a cohort. A comparison within a trial by what people actually took, or by a test result, can be one | What counts is how the groups were formed, not what the study is called |
| A study doesn't need more than one center to fit F06a, a whole population to fit F01c, clinic records to fit F02b or F02c, or the word efficacy to fit F05a. F06b takes only studies of one kind of organ | The questions don't ask for the first four, and size should decide. Without the last, F06b would ask for the same as F06a |
| If one paper reports two studies that both fit the earlier slot, the larger one counts. The readers use the one that the screener named | Size decides everywhere else too. By their own rule, the readers would use the study with the most people, which may not be the one that the screener judged |
| A trial that counts only those who kept to their group is still random. If a report doesn't say how its groups were formed, the method is nonrandom | Chance still chose the group of everyone who is counted, but nobody can assume it if the report doesn't say so |
| An earlier comparison group makes the method before-after only if the date alone decided who was treated. Otherwise it is nonrandom | If patients or doctors chose the treatment, the study has the weakness of any other nonrandom comparison, whatever its dates |
| If the main result isn't a ratio or effectiveness with a two-sided 95% interval, the reader works out a ratio from the counts, person-time or means. Outside a trial, an unadjusted result never replaces an adjusted one. A sensitivity analysis is never the main result. No number is read off a graph or worked out from a standard deviation or P value. A one-sided P value counts below 0.025 | Two careful readers could otherwise enter different numbers from the same paper. On one side, 0.025 is as strict as 0.05 on two |
| A ratio of geometric means keeps its limits even if the question's range is a risk ratio, but its measure is then other | It can show a direction, but it can't be compared with that range |
| A corrected analysis can't be the main result again | The same numbers entered twice could otherwise make a negligible label possible |
| If nothing shows which group a ratio puts first, the question's order is assumed. A ratio that `--to-95` turned into a 95% interval keeps its printed order, so the reader still says if it has to be turned round | The result would otherwise be lost. The reader has to say so, and the arbitrator checks it. The calculator can't tell which group comes first |
| If effectiveness and both its limits are 1% or less, the program can ask for a ratio instead. It refuses a number of 10 million or more, or below a millionth | It can't tell a small percentage from a fraction typed by mistake, and no result here can be that large or that small |
| If neither the report nor the questions file names a likely error, the reader uses the usual weakness of the method group. Which way an error pulls is judged against the effect that the question predicts | Every study needs an error to compare. Its direction can then be judged before seeing the result, and the questions file describes errors in the same way |
| An error is shared if it could explain both results, by pushing them the same way if they agree or apart if they don't. For example, healthier people in the same group of both studies count as one error, however they got there. In opposite groups, they count as two | The method calls a pair Shared bias if one process can account for both results, and says that two methods biased in opposite directions can be informative. Healthier people may choose a treatment in one study and be the ones who keep to it in another, which tilts both in the same way |
| `design` is linked only if a report relates the measurement to the event in the study's own people, and gap only if nobody could read the study. In a case-control sample, the risk set is complete if the comparison people were still at risk | The second pilot's rules leave these cases open, and the practice readers had to guess |
| `access` is about the report whose result was used | A study can have a second report that is only an abstract |
| If only a study's title could be read, the study counts as not read, whatever the title suggests. The screener still judges the record by its title | A title isn't enough to check what was compared, and the study's codes already keep its pairs from converging. The screener only decides what to read |
| A point that the arbitrator and both readers call unclear or unknown isn't in dispute | Nobody disagrees about it, and the label rules already allow for it. A few such points could otherwise make the reading count as not repeatable |
| In a What-if row, a method group of other isn't counted as a method that was lost | It never counted as a different one |
| In step 6, a report about two studies counts once, for the study judged at screening. For a study of size 0, no interval is entered | The tables have one row for each record, and a study of size 0 doesn't make the question's own comparison |

## 9. Changing the rules later

The program stops if a locked file changes. It locks every `.md` and `.tsv` file in this folder, `pilot.py`, `search.py`, the triangulation method and its checker, and the second pilot's METHOD.md and READING.md.

**To change a rule,** write a new file such as `AMENDMENT-2.md` that says what changed and why, then lock again with `--lock` and a short reason. The report lists every later lock and the files that changed. If `ranges.tsv` changes in any way after the first search, even in its wording, no answer in the report can be "negligible".

**To correct a locked table,** explain the mistake in a new file and lock again in the same way. Then correct the table and run `--freeze`, followed by any later step that it affects.

**To search again,** lock again in the same way first, then delete both search tables and run `search.py`.

Move `conclusions.tsv` out of `inputs/` before you lock again, because the answers may change. In step 7, the arbitrator checks it against the new ones. Every earlier lock stays on file, with the time of the first search, and the report says which steps were locked again and which files changed.

The hold on expanding the atlas beyond the pilots stays in place, whatever this pilot finds.
