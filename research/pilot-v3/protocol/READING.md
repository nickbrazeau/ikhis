# Reading guide for the third pilot

[Questions](claims.tsv) · [Searches](search-amended.tsv) · [Ranges](ranges.tsv) · [Why the rules are what they are](AMENDMENT-1.md) · [Method](../../triangulation/README.md)

> **Bottom line.** Seven steps lead from the locked rules to a report. At any point, the coordinator can run this to check every table so far and see the next step:

```sh
python3 -I research/pilot-v3/tools/pilot.py
```

Nobody else runs it, apart from its [calculators](#calculators), because it shows the readers' mistakes and differences, and the answers. The coordinator passes each message to the person it concerns. Run every command from the top folder of the project.

## Roles

Give each role to a different agent or person.

| Role | Limit |
|---|---|
| Coordinator | Judges nothing |
| Screener | Doesn't see the readers' tables, `final/` or any label |
| Reader A, Reader B | Don't see `screening.tsv`, `final/` or each other's tables |
| Arbitrator | Hasn't screened or read |

Use published, group-level results only. Never fill a gap from memory. If a source or a tool refuses, say what is missing in `locator` or `reason`, and carry on without working around it.

## The seven steps

Tables go in `research/pilot-v3/inputs/` as plain text with tabs between columns, a header line (even with nothing to list) and one line per row. Use the column names below in the same order, and write `na` where nothing applies.

| Step | Who | What to do | Table |
|---|---|---|---|
| 1. Recall | Screener, both readers, arbitrator | Before any search, say for each question whether you already recall which way a likely study came out. Yes or no only | `recall.tsv` |
| 2. Search | Coordinator | Run `python3 -I research/pilot-v3/tools/search.py`, which also locks its tables | `searches.tsv`, `to-screen.tsv` |
| 3. Screen | Screener | Judge every record ([how](#screening)) | `screening.tsv` |
| 4. Read | Reader A, Reader B | Read each study on the reading list ([how](#reading)) | `reader-a/` and `reader-b/`, each with `results.tsv`, `links.tsv` and `pairs.tsv` |
| 5. Arbitrate | Arbitrator | Settle every study and pair against the source ([how](#arbitrating)) | `final/`, with the same three tables and `changes.tsv` |
| 6. Contrary evidence | Screener | Check the abstract of every other report that fits ([how](#contrary-evidence)) | `contrary.tsv` |
| 7. Report | Arbitrator, coordinator | The coordinator passes on the answers and pairs, and the arbitrator writes one conclusion for each question ([how](#conclusions)). The coordinator runs `pilot.py --write`. The arbitrator then reads `results/RESULTS.md` and corrects any conclusion that claims more than it shows, and the coordinator writes it again | `conclusions.tsv` |

Once everybody in step 3, 4, 5 or 6 has finished, the coordinator runs `pilot.py --freeze`, which locks that step's tables. After step 3, it also picks the studies and writes the reading list, `to-read.tsv`. Don't edit a locked table. The arbitrator's tables correct a reader's mistake. For any other mistake, follow [section 9 of the amendment](AMENDMENT-1.md#9-changing-the-rules-later).

**`recall.tsv`** · `who` (screener, reader-a, reader-b or arbitrator), `utc` (such as 2026-12-26T09:00:00Z), `question`, `recalled` (yes or no).

**To get a record or a paper**, use [fetch_source.py](../../pilot/tools/fetch_source.py) with one or more PubMed, PMC or NCT numbers, not web addresses:

```sh
python3 -I research/pilot/tools/fetch_source.py --cache research/pilot-v3/.cache NUMBER
```

It saves the abstract, and the full paper if a route allows automated reading. Use that folder, because git ignores it and publishers' text must stay out of the project.

## Screening

Each question has three slots, a, b and c, each for one study of the kind that its `aim` describes in the [searches file](search-amended.tsv). Judge each record from its title and any abstract. Open the paper only if they leave the design, the comparison or the size unclear, or if its people could also be in another record.

A record fits a slot if all of these are true:

- That slot's search found it.
- It is a report of a primary study in people. Reviews, comments, protocols without results and retracted reports don't fit.
- It studies the treatment or marker in the question's `target`, in the people named there, and it is the kind of study that the `aim` asks for.

Read the aim broadly. The words pragmatic, population, multicenter, provider, clinical, efficacy, independent, alternate and another setting don't rule a study out, and neither does a detail that the report leaves out. Organ-specific (one kind of organ) does. A cohort follows people over the same period, and chance didn't form its groups. So a trial or a before-and-after study isn't a cohort. But a case-control sample taken from one is, and so is a comparison within a trial by what people actually took or by a test result.

**The question's own comparison** is the one in its `target`: those people, that comparison, that outcome and that time window, within what `alignment` allows. In F01, admission with laboratory-confirmed RSV is enough, even if the report doesn't mention the lower airways. A study can fit a slot even if it doesn't make that comparison, but then its size is 0. Don't let a result, or a closed paper, affect whether a study fits or how big it is.

| Column | Write |
|---|---|
| `question`, `pmid`, `found_by` | Copied from `to-screen.tsv`. Keep every record |
| `slots` | Every slot it fits, with spaces between them. If it fits none, write na from `slots` to `people`. If one paper reports two separate studies, judge only the one that fits the earlier slot or, if both do, the larger, and name it in `family` |
| `family` | One short name for the study. The readers will see it, so leave out the design, size and result. Reports that share any patients get the same name, even if they are different studies. If they don't say, use one name only if they name the same trial, cohort or database, even over different dates, or cover the same place (not one inside the other) over overlapping dates. Otherwise give them different names, such as by adding a year |
| `approach` | One of the [method groups](#method-groups) |
| `people` | Write 0 if the study doesn't make the question's own comparison, even if it gives no number. Otherwise, write how many people were analysed for that comparison and outcome, all groups together. Use the abstract's number, or the paper's if the abstract doesn't give one. Count each person once, not admissions, tests or years of follow-up. If the only number covers more people than were analysed, use it and write "total only" in `reason`. If there is no number, write 1 and say so |
| `reason` | One short reason |

The program then picks the largest study for slots a, b and c, in that order. A tie goes to the lower PubMed number, and size 0 is picked only if nothing larger is left. Patients or data already used for a question can't fill another of its slots. A pick is never swapped, even if its paper is closed or reading shows that it doesn't fit.

## Reading

Read every study on the list (if a paper covers two, the one named in `family`), and the reports in its `also` column. Those may be other studies that share patients with it, so use only what they say about this study's own people. Take the result from the report in the `pmid` column. If that one leaves it out, use another report of the study and give its PubMed number in `locator`. Fill in all three tables even if a study doesn't fit.

### `results.tsv`, one row for each study

First choose the result ([how](#which-result-to-use)) and fill in the columns up to `pull`. Only then copy the numbers.

| Column | Write |
|---|---|
| `slot`, `pmid` | From the reading list |
| `access` | full, abstract, registry or none: the most you could read of the report whose result you used |
| `known` | yes if you knew this study's result before the pilot, otherwise no |
| `compared` | One line, in the question's order: who was compared with whom, on what outcome, over what time |
| `fits` | Does it estimate [the question's own comparison](#screening), as set out in `target` and `alignment` in the [questions file](claims.tsv)? Write no if it doesn't, or if it uses something that `alignment` keeps separate. Write unclear if the report leaves open a point, other than age, that could decide this, and otherwise yes. A rate, hazard or odds of the same event still fits |
| `approach` | One of the [method groups](#method-groups) |
| `error` | The main likely error and why it would arise. Start from the limits that the report names, then the `leading_bias` column in the questions file. If neither helps, name the usual weakness of its method group, such as other changes over time for before-after. If the study doesn't fit, judge its own comparison |
| `pull` | Would that error make the effect in the question's `prediction` look smaller than it is (toward) or bigger (away)? If you can't tell, write unclear |
| `measure` | One of the [measures](#measures) |
| `flip` | yes if the numbers you copied compare the groups in the opposite order to the question or rule 6, otherwise no. Copy them as printed and the program turns them round. If neither the text nor the counts show the order, assume the question's and say so in `locator`. Always no for effectiveness, a ratio you divided yourself and any calculator's answer, except that `--to-95` keeps the printed order |
| `estimate`, `low`, `high` | The [chosen result](#which-result-to-use) and its 95% limits as printed, without units or percent signs |
| `p_under_05` | If `low` and `high` are na, is a P value below 0.05 (0.025 if one-sided) printed for this comparison? yes or no. Otherwise na |
| `corrected_low`, `corrected_high` | If `pull` is toward or unclear: the 95% limits of another reported analysis that deals with that error, on the same measure and in the same order. An analysis of only those who kept to their group counts only if the error is that people didn't. Otherwise na |
| `control_risk` | How often the event happened in the group that the question names second, as a fraction such as 0.0826. na if it isn't reported, if nobody in that group had the event, or if people were chosen by whether they had it (test-negative and case-control studies) |
| `locator` | The table, figure, section or page each number came from, and the number of people in each group. Add any numbers you typed into a calculator, and anything you couldn't read. If `fits` is no, say where the report shows that |

- **If `fits` is no,** write na from `measure` to `control_risk`.
- **If a study fits, or may fit, but gives no number you can use,** leave `fits` as it is. Write other in `measure`, no in `flip`, yes or no in `p_under_05`, and na for the numbers.
- **If you could read no more than a study's title,** write none in `access`, unclear in `fits` and `pull`, other in `approach` and `measure`, no in `flip` and `p_under_05`, and na for the numbers, whatever the title suggests. Its `design` is gap, and `data` and `bias` are unknown in all its pairs. Where words are needed, write "Not read" and why.

### Which result to use

1. Take the authors' main result for the question's own comparison, outcome and time window. In a trial, that means people compared as they were assigned. Elsewhere, it means the most fully adjusted result that isn't a sensitivity analysis. If a trial reports only those who kept to their group, use that and say so in `compared`.
2. If several are left, take the one with the most people, then the one reported first, starting with the abstract. Don't pool groups that the authors kept apart.
3. Copy odds, hazard and rate ratios as printed. Don't convert them.
4. If that result isn't a ratio or effectiveness with a two-sided 95% interval, work one out with a [calculator](#calculators) if you can. Do this even if the report prints a ratio for another analysis, and also if a ratio is 0 or effectiveness is 100%. But outside a trial, don't replace an adjusted result with an unadjusted one. If a ratio still lacks a limit, write na for both.
5. If it is given only as medians, ordinary means, geometric means without 95% limits or percentages without group sizes, divide the first group's by the second's, to three decimals. Record the measure as `other`, without limits. Never measure a number off a graph, or work out limits from a standard deviation or P value.
6. If a study compares marker levels between people who had the event and people who didn't, put those who had it first. Below 1 then means that a higher level went with fewer events.

### Calculators

Group 1 is the group that the question names first, except under rule 6.

| If the report gives | Use | Record as |
|---|---|---|
| People with the event, out of everyone followed | `--counts EVENTS1 PEOPLE1 EVENTS2 PEOPLE2` | RR |
| People chosen by whether they had the event, as in a test-negative or case-control study | `--odds CASES1 OTHERS1 CASES2 OTHERS2` | OR |
| Events and person-time | `--rates EVENTS1 TIME1 EVENTS2 TIME2` | IRR |
| Geometric means with 95% limits | `--means MEAN1 LOW1 HIGH1 MEAN2 LOW2 HIGH2` | GMR |
| A ratio with an interval that isn't 95% | `--to-95 LEVEL ESTIMATE LOW HIGH` | The same measure |

```sh
python3 -I research/pilot-v3/tools/pilot.py --counts 12 300 25 310
```

Turn percentages into whole people first. If means are on a log scale, undo that first and type six decimals: 2.50 on a log10 scale is 316.227766. `--to-95` takes ratios only, so turn effectiveness into a ratio first and record it as RR: 69% becomes 0.31, and its two limits change places.

### Method groups

Judge the two groups of people whose result you record, not what the study is called. If the study doesn't make the question's own comparison, judge its main one.

| Group | Use it when |
|---|---|
| random | Chance decided which of the two groups people were in, including a programme that started in random order and a trial that counts only those who kept to their group |
| test-negative | Everyone was tested for the same illness, and those who tested positive are compared with those who tested negative |
| before-after | A setting is compared before and after a change, or whole places that have started a programme are compared with places that haven't yet. An earlier comparison group fits only if the date alone decided who was treated |
| marker | People with different marker or test results are followed to a later outcome, including in a case-control sample or inside a trial |
| nonrandom | Any other comparison of groups that were treated differently without chance deciding, or where the report doesn't say how they were formed. That includes a case-control sample, people in a trial compared by what they actually took, and treated and untreated people over the same period of a rollout |
| other | None of these. It can't count as a different method |

### Measures

| Measure | Use it for |
|---|---|
| RR, HR, IRR, OR | Risk, hazard, rate and odds ratios |
| VE | Effectiveness, or any other reduction, in percent: 24, not 0.24. Write a positive number if the group that the question names first had fewer events and a negative one if it had more, whatever sign is printed |
| GMR | A ratio of geometric means. Turn other forms and their limits into one first: 40% lower is 0.60, and a difference of 0.25 between log10 means is 1.778. If the question's [range](ranges.tsv) is a risk ratio, write other and keep the limits |
| other | Any other ratio, such as a ratio of medians, or no usable number. It can't support a negligible effect |

### `links.tsv`, one row for each study

This records whether anyone related the measurement to the event in the same people. The `bridge` column of the questions file names both.

| Column | Write |
|---|---|
| `slot` | From the reading list |
| `measurement`, `event` | What was measured and what happened. Say so if one wasn't reported |
| `design`, `order`, `risk`, `analysis` | Codes from the [second pilot's reading rules](../../pilot-v2/protocol/READING.md). Use within only for challenge studies. Use linked only if a report relates the two in the study's own people, even if it found no link. Use gap only for a study you couldn't read. Unless `design` is linked or within, `order` and `risk` are na and `analysis` is none. In a case-control sample, `risk` is complete if the comparison people were drawn from those still at risk |
| `locator`, `reason` | Where to find it, and one short reason for the design code. For linked, say what the report found |

### `pairs.tsv`, one row for each pair of studies within a question

| Column | Write |
|---|---|
| `left`, `right` | The two slots |
| `data` | Are the people and the inputs separate? Write shared if any people are the same, or any input such as a control group, a database (even over different dates) or a set of samples. Write independent if the reports show that they are separate, for example by naming different countries, hospitals, databases or dates. Otherwise write unknown, such as when one place could lie inside the other |
| `bias` | Could one credible error explain both results, by pushing them the same way if they agree or apart if they don't? If so, write shared. Write unknown if you can't tell, and otherwise distinct. For example, healthier people in the same group of both studies count as one error, however they got there. In opposite groups, they count as two |
| `reason` | Why, in one or two sentences. Name the shared data or error if there is one |

## How a pair gets its label

The program asks these questions in order and stops at the first answer that settles the label.

| Question | Label |
|---|---|
| 1. Do both studies fit the question? | If one doesn't, **Different questions**. If one is unclear, **Unresolved** |
| 2. Are the people and inputs separate? | If shared, **Dependent**. If unknown, **Unresolved** |
| 3. Are the methods in different groups? | If the same, **Replication only**. If either is other, **Unresolved** |
| 4. Are the main errors unrelated? | If shared, **Shared bias**. If unknown, **Unresolved** |
| 5. Do both 95% intervals lie strictly inside the [negligible range](ranges.tsv), and is neither study's error able to hide an effect? | **Convergent on a negligible effect** |
| 6. Do both exclude 1 on the same side? | **Convergent for** the prediction, or **against** it |
| 7. Do they exclude 1 on opposite sides, or does the 95% interval for one result divided by the other exclude 1? | **Discordant** |
| 8. Anything else | **Inconclusive** |

A study's error can hide an effect if `pull` is toward or unclear and no corrected analysis lies inside the range. A P value below 0.05 counts as excluding 1 only when there is no interval. In F04, and if either measure is other, only opposite sides count in question 7.

## How a question gets its answer

The program leaves out studies with no in `fits`, then uses the first line that applies.

| If | The answer is |
|---|---|
| Fewer than two studies are left | **Insufficient evidence** |
| Any pair is discordant | **Discordant**, whatever the other pairs show |
| Converging pairs have different labels | **Mixed** |
| At least one pair converges | That pair's label |
| No pair converges | Every label among the pairs |

Replication only is followed by what the two results show: for, against, negligible, discordant or inconclusive. "One method left" in a What-if row means that nothing is left to compare it with.

A note follows the answer if another study that was read [contradicts](AMENDMENT-1.md#5-contrary-evidence) it, if the abstract of [another report](#contrary-evidence) does, or if a point is still in dispute. The headline counts the questions that converge without a note, out of those where the screener's table has a pair that can compare two methods.

## Arbitrating

Read each paper on the reading list, and the reports in `also`, and settle your own answers before you open the readers' tables. Check every study and pair, including those where the readers agree. Then write `changes.tsv` and the settled version of all three tables in full. In `access` and `known`, answer for yourself.

**`changes.tsv`** · One row for each study or pair where a code, a number or the label differs from either reader's. Add a row for any other material correction and for any point still in dispute. A difference only in wording, `access`, `known` or `control_risk` needs no row, and a point that you and both readers call unclear or unknown isn't a dispute.

| Column | Write |
|---|---|
| `item` | The slot, or both slots with a space between them |
| `weight` | material if the correction changes what the result means, as [METHOD.md](../../pilot-v2/protocol/METHOD.md) defines it in item 6. open if the sources can't settle a point that could change a [label](#how-a-pair-gets-its-label). In that case, write unclear or unknown for it in the settled table, if the column allows it. minor otherwise, but never for a changed pair label |
| `reason` | What settled it, with the table or page |

## Contrary evidence

Write one row for every record in `screening.tsv` that fits a slot but isn't in the `pmid` column of the reading list. That includes the reports in its `also` column. Read the abstract only.

**`contrary.tsv`** · `question`, `pmid`, then `measure`, `flip`, `low` and `high` for the question's own comparison and outcome, as in `results.tsv`. Copy the interval even if it covers only some of the people, and say so in `reason`. If the report covers two studies, copy the one you judged at screening and give the other in `reason`. Write na in all four if you gave it size 0, or if the abstract prints no 95% interval for that comparison, and don't work one out. `reason` says in one sentence what the abstract reports.

## Conclusions

**`conclusions.tsv`** · One row for each question.

| Column | Write |
|---|---|
| `question` | F01 to F06 |
| `statement` | One sentence that covers every label and note in the answer and claims no more. It may say what each study found. For a negligible effect, say what the studies rule out, in the words the program prints with the answers. Never write "no effect" |
| `rival` | The strongest other explanation that is left or, if the studies disagree, the likeliest reason why. Consider the question's `rival`. Put what is left first. [Section 6 of the amendment](AMENDMENT-1.md#6-telling-each-prediction-from-its-rival) says what would tell it apart |
| `would_change` | What new evidence would most likely change the answer, and to what |
