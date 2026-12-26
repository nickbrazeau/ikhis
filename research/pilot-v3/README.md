# Third pilot · Do different methods agree?

**26 December 2026 UTC** · [Six answers](results/RESULTS.md) · [Search all 690 decisions](results/evidence.html) · [Questions](protocol/claims.tsv) · [Rules](protocol/AMENDMENT-1.md)

> **Different methods agreed on two of the three questions that could be tested.** Both findings depended on at least one study read only as an abstract. The pilot allowed up to six such studies. There were 11 among the 18 selected. **Keep expansion on hold.**

## What the studies support

| Question | Finding | What limits the inference |
|---|---|---|
| [F01 · RSV admission in infancy](results/RESULTS.md#f01) | The [trial](https://pubmed.ncbi.nlm.nih.gov/38157500/) and [US surveillance study](https://pubmed.ncbi.nlm.nih.gov/41428480/) agreed on fewer first-season RSV admissions with nirsevimab. | Both reports were available only as abstracts. A third study left laboratory confirmation unclear. |
| [F02 · Febrile neutropenia](results/RESULTS.md#f02) | The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4381099/) and [chart review](https://pubmed.ncbi.nlm.nih.gov/26387577/) agreed on fewer cases with primary G-CSF support during docetaxel and cyclophosphamide for breast cancer. | The chart review was available only as an abstract. The exact size of the reduction and the comparability of case definitions remain uncertain. |
| [F03 · Booster response on methotrexate](results/RESULTS.md#f03) | One qualifying trial found higher binding antibody levels after a temporary interruption. | One comparison measured neutralization. Another covered the primary series. The antibody result cannot establish clinical protection. |
| [F04 · Serology during dialysis](results/RESULTS.md#f04) | Two studies using the same method found that higher antibody levels preceded fewer documented breakthrough infections. | This is replication. In the third study, the timing of sampling relative to infection remained uncertain. |
| [F05 · Influenza vaccination in adults with HIV](results/RESULTS.md#f05) | Unresolved. Two reports suggested fewer cases among vaccine recipients. | One left case confirmation unclear. The other did not specify the formulation and case window. |
| [F06 · CMV disease after transplantation](results/RESULTS.md#f06) | One study addressed the question. Its interval allowed both lower and higher disease risk after a reactive test. | The other comparisons used a broader outcome or evaluated a testing policy. |

## What counts as agreement?

Only F01, F02 and F05 had studies that could compare methods at screening. Across all 18 pairs, two converged, one replicated a finding using the same method, seven were unresolved and eight addressed different questions.

[Five studies](inputs/final/links.tsv) related a measurement to an event in the same people. Only F04a and F06a clearly documented both prior measurement and a complete group at risk. None established that the measurement explained a treatment effect.

**Sensitivity.** We repeated the analysis without the five studies the reviewers already knew and, separately, without the 11 available only as abstracts. Neither analysis retained a converging pair. In each check too little comparable evidence remained. Neither check showed a reversal.

**Scope.** F01 includes infants without a pre-existing immune alteration. When we omitted F01 as a separate scope check, two of the remaining five questions could compare methods. One converged (F02). The original count includes F01.

## Where it stands

| Step | Who did it and what was saved |
|---|---|
| Rules | Agents settled the [amendment](protocol/AMENDMENT-1.md) and [reading guide](protocol/READING.md). The [13-file lock](protocol/lock.json) at 04:48 UTC remains unchanged. |
| Search | After the four reviewers [recorded prior knowledge](inputs/recall.tsv), the Codex coordinator ran [17 distinct searches for 18 slots](inputs/searches.tsv) once at 13:01 UTC. |
| Selection | One Codex screener [assessed every record](inputs/screening.tsv). The program picked [18 studies](inputs/to-read.tsv) by slot, family and size, with 20 related reports. |
| Reading | Separate Codex agents [A](inputs/reader-a/) and [B](inputs/reader-b/) assessed every study and pair without seeing screening judgments or each other’s tables. |
| Arbitration | A fourth Codex agent saved independent decisions before seeing the readings, checked agreements and disagreements against sources and [logged the changes](inputs/final/changes.tsv). |
| Other reports | The same screener checked [252 reports](inputs/contrary.tsv), including all 20 companion reports, without seeing labels. Of 247 available abstracts, 34 gave usable intervals. None triggered a contradiction. |
| Report | The program assigned labels. The arbitrator wrote [six conclusions](inputs/conclusions.tsv) and reviewed the generated report. The coordinator checked the tables, recorded the [stage locks](inputs/frozen.json) and generated both views. |
| Human review | Pending. NFB has not reviewed the individual decisions. Expansion remains on hold. |

**Four of five [repeatability checks](results/RESULTS.md#was-the-reading-repeatable) passed.** The readers agreed on 17 of 18 direct-evidence codes and 17 of 18 pair labels, including all six pairs eligible to compare methods. Arbitration materially changed three study judgments and one pair judgment. Access fell short.

The four reviewing agents worked in separate contexts using the same model. Each recalled a likely result for every question before searching. Agreement can reflect shared mistakes. We locked the rules locally in Git. This targeted search had no public preregistration and cannot serve as a test on unseen evidence.

## Coverage and limits

- **Search.** The search covered publications through 25 December 2026 with records created in PubMed by 24 December. It returned 798 hits before deduplication and [690 distinct PMIDs](inputs/to-screen.tsv). None matched the 121 distinct IDs in the [first pilot](../pilot/data/observations.csv), [sixth entry](../pilot/data/supplement/P06.observations.csv), [second supplement](../pilot-v2/inputs/supplement.tsv) or [earlier screen](../pilot-v2/inputs/search.json). Different reports may still share people.
- **Selection.** Of 270 reports in 216 families that fit a search slot, the screener identified 71 with the target comparison. Three had an unknown size and ranked as 1. Four slots had no remaining study with the target comparison. The rules kept the top remaining study in each with size 0. Six others supplied only a wider total. F04b used the abstract’s 3,202 even though the body says 3,152. Screening counts cannot be added to estimate a total population.
- **Other intervals.** Only 29 of 71 other F01 reports and one of 25 other F02 reports supplied applicable 95% limits. Three F01 reports gave Bayesian credible intervals, two with uncertain first-season coverage. The screener flagged an ambiguous reference group in [one F04 abstract](https://pubmed.ncbi.nlm.nih.gov/35104884/).
- **Access.** Fifteen of the 38 reports on the reading list had readable full text, including seven selected studies. The [digest list](inputs/snapshots.sha256) covers 690 search records, three correction notices with citation details only, 159 PMC responses and four registry records. Of the PMC responses, 25 had only front matter. Article text stays outside Git.

## Reproduce the checks

Use Python 3.10 or later from the repository root. The first three commands check the saved work offline. The HTML index works as a local file. Only its external article links require internet access.

```sh
python3 -I research/pilot-v3/tools/pilot.py
python3 -I research/pilot-v3/tools/evidence.py
python3 -I research/pilot-v3/tools/check_sources.py
python3 -I research/pilot-v3/tools/test_pilot.py
python3 -I research/pilot-v3/tools/test_evidence.py
python3 -I research/pilot-v3/tools/test_check_sources.py
```

To regenerate both views, run the first two commands in order with `--write`. If the original local source cache is present, add `--cache` to the third command to verify all 1,712 file digests. The analysis uses the frozen search and tables. A new search would require the [amendment procedure](protocol/AMENDMENT-1.md#9-changing-the-rules-later).
