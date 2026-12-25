---
id: P06
title: Coordinating an early inflammatory response
function: Coordinate early inflammatory responses across blood and airway
family: F04
setting: Experimental influenza in healthy adults and clinical surveillance after transplantation
start_arm: HOST
linkage: L0
link_summary: "L0 unresolved for the same pre-illness cell measurement and a naturally occurring clinical outcome"
status: machine-drafted
date: 2026-12-25
---

# P06 · Coordinating an early inflammatory response

**Can a blood cell response measured before illness explain who develops symptoms in clinical care?**

In a controlled influenza study, certain responses were stronger in volunteers who later reported symptoms. The baseline comparison included **14 symptomatic and 4 asymptomatic participants**, all of whom became infected [P06-H2]. It cannot tell us who would become infected. The clinical studies below measured different outcomes and did not report the same pre-illness cell measurement [P06-P1–P4].

**Status** · Supplementary reading for [question 6](../../../FIRST_REVIEW.md#6-coordinating-an-early-inflammatory-response). The initial drafting run stopped. This new assessment has no independent reading, adjudication or human sign-off. Its [13 observations](../../data/supplement/P06.observations.csv) stay outside the [original pilot](../../README.md) and its decision rules. The provisional L0 applies to this specific comparison. No evidence of equivalence or harm is implied.

## Start with the experimental observation

[Papargyris et al., Nature Medicine, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13375583/) followed healthy adults aged 18–55. The investigators imposed the exposure. They classified infection and symptoms afterward. Both outcomes belong to the HOST arm, even though the symptom diary describes illness.

| Analysis | Who contributed | What the study found | Where to verify |
|---|---|---|---|
| P06-H1 · Follow-up | 30 participants. Three excluded for co-infection or seroconversion before exposure. | Of 27 analysed, 22 met the infection criterion and 5 did not. Among those 22, 18 met the symptom threshold and 4 did not. | Opening Results, Fig. 1a, Methods |
| P06-H2 · Baseline cell response | 14 who later had symptoms and 4 who did not, all infected | The group later reporting symptoms had a higher IL-1β response in a mixed blood cell assay. The paper reports a significant comparison. Several other proteins showed no significant difference. | Fig. 6a–b, two-sided Mann–Whitney tests |
| P06-H3 · Circulating and local proteins | Groups of 18, 4 and 5, with availability varying by visit | Major inflammatory proteins showed little evidence of baseline separation. Several plasma responses appeared earlier and were larger with symptoms. Nasal differences were less consistent. | Fig. 3a–d and Extended Data Fig. 2 |
| P06-H4 · Later cell activation | Paired observations for 19 on day 3 and 16 on day 4 | Several early blood measurements correlated with natural killer and CD8 T-cell markers on day 7. Activation alone cannot distinguish recovery from injury. | Fig. 4e,j, Spearman correlations |
| P06-H5 · Repeat cell measurements | Baseline 11 vs 3, day 14 10 vs 3 in the repeat comparison | The direction of the IL-1β difference persisted in the smaller comparison. The later sample also reflects the intervening illness. | Fig. 6e–f |

**The two groups of 18 differ.** Eighteen infected volunteers met the symptom criterion [P06-H1]. The baseline assay comparison also used 18 people, including four without symptoms [P06-H2]. The assay estimates a group difference conditional on infection. The plotted effects and intervals have not been digitized. A small comparison with multiple readouts warrants caution.

The study required at least two consecutive positive PCR samples for infection. Its symptom definition combined a modified Jackson score of at least six over the first six days with either self-reported illness or nasal discharge on at least three consecutive days [P06-H1]. A positive result, crossing the symptom threshold and sustaining tissue injury are distinct events. No direct measure of tissue injury enters this comparison.

### Two checks on interpretation

- **Change the denominator.** [Bagga et al., 2015](https://pubmed.ncbi.nlm.nih.gov/25977264/) found that higher baseline serum and nasal antibody measures were associated with less detected RSV infection. Among those infected, they reported no significant protective association [P06-H6]. The abstract gives neither group sizes nor intervals. This is a different immune measurement.
- **Change the observation time.** [Proud et al., 2008](https://pubmed.ncbi.nlm.nih.gov/18658112/) included a sham group. The authors detected no early expression change at eight hours and reported 11,887 altered nasal transcripts at 48 hours [P06-H7]. The abstract omits the participant denominator and exact model contrast. The count is of transcripts.

## Start with a clinical event

In the PATHOGEN arm, transplantation preceded naturally occurring infection. Each report uses a different population at risk. None isolates the contribution of one immunomodulator.

| Clinical question | Observations and uncertainty | Interpretation |
|---|---|---|
| How often did surveillance identify influenza? | [Helanterä et al., Finland](https://doi.org/10.1111/ajt.16421), abstract and Table 2. In a cohort of 3,904 kidney recipients, surveillance identified 294 episodes in 277 people in 2003–2019. Standardized incidence ratio versus the general population 5.1 (95% CI 4.5–5.7) [P06-P1]. | Diagnosis depends on presentation and testing. The overall cohort follow-up includes other calendar years. |
| How many admissions were coded for influenza? | Same Finnish population, Table 4. There were 166 admissions in 152 recipients in 2003–2018 with influenza as a main or secondary diagnosis [P06-P2]. | Different time window and definition. Dividing 166 by 294 would give a misleading admission probability. |
| Once hospitalized, how did clinical outcomes differ? | [Minnema et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21577178/), abstract. Among 17 solid organ recipients and 49 other hospitalized patients with confirmed pandemic influenza, the authors detected no statistically significant outcome difference [P06-P3]. | Small groups with differences in smoking and asthma. No interval in the abstract. Admission has already occurred. |
| What did routine care capture across respiratory viruses? | [Mombelli et al., 2021](https://pubmed.ncbi.nlm.nih.gov/33131188/), abstract. In 3,294 Swiss transplant recipients, 696 respiratory viral infections were diagnosed. The admission rate was 17.9 per 1,000 patient-years (95% CI 15.7–20.5) [P06-P4]. | Multiple viruses and no general-population comparator for this rate. |

**What the severity score adds.** [Ganesan et al., Immunity, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC13109016/) used 12,026 blood samples from 68 cohorts [P06-C1]. The score tracked baseline risk factors in some datasets. In a separate bacterial illness analysis, discrimination of severe from non-severe disease had an AUROC of 0.68 (95% CI 0.64–0.73, Fig. 1c) [P06-C2]. Samples across datasets do not form a cohort of people followed from a common baseline to incident influenza. This is context.

**Expert guidance.** The [IDSA viral manuscript of 22 December 2026, p. 70](https://www.idsociety.org/globalassets/idsa/practice-guidelines/immunomod/idsa-immunomod-viral-paper-12.22.2026.pdf#page=70) describes clinical syndromes as “characteristic, albeit nonspecific” and discusses variation in testing. Retain the diagnostic method. This assessment makes no drug-specific judgment. Use the [IDSA dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) for covered drug–infection pairs.

## What changes when the arms are read together?

| Proposed link | Records | Decision |
|---|---|---|
| Baseline cell response and later symptoms among infected volunteers | H1, H2 | Within HOST only. Later symptoms defined the comparison groups. |
| The same pre-illness response and naturally occurring symptomatic infection | H2, P1–P3 | **Unresolved.** The clinical studies lack a matching measurement and the controlled study lacks a clinical comparison. |
| Blood signature at presentation and later illness severity | C1, C2, P3 | Different measurement and population. No estimate of acquiring infection. |

Reading from HOST, the strongest sentence remains that an earlier cell measurement differed by later symptom status in the measured subset. Reading from clinical care, higher detection in surveillance can coexist with an inconclusive comparison after admission. Differences in access to testing, admission thresholds and clinical care could affect both observations. A stronger inflammatory readout could reflect symptoms, recovery or both. The studies do not show that increasing it would improve an outcome.

A clinical comparison would address the unanswered question if it reported the same pre-illness measurement, a defined immune state, comparable outcome ascertainment and a population that included people who remained well. Hospital-only series cannot supply that denominator. The broader relation between symptoms and hospitalization is useful for indexing, but shared disease names alone do not support a cross-arm mechanism.

## Dictionary and review record

| Term | Meaning here | Keep separate |
|---|---|---|
| Baseline cell responsiveness | Response of cells collected before the participant’s exposure, measured outside the body | Protein concentration already in circulation |
| Laboratory detection | An observation meeting the study’s test definition | All biological acquisitions, including unobserved infections |
| Symptomatic fraction among infected people | Symptom cases divided by those meeting the infection rule | Fraction among all enrolled people |
| Hospitalization with influenza | An admission with a qualifying diagnosis | New infection, admission because of influenza, severity among hospitalized patients |
| Signature at presentation | A score computed from a sample obtained around clinical presentation | A pre-illness measurement |

**Scope on 25 December 2026 UTC.** Targeted PubMed, Europe PMC and journal searches covered the assigned influenza, RSV, rhinovirus and blood-signature papers, plus *laboratory-confirmed influenza kidney transplant general population*, *hospitalized influenza transplant controls* and *respiratory viral infections solid organ transplant cohort*. The [record table](../../data/supplement/P06.observations.csv) gives source identifiers, access, locators, caveats and short search anchors. The Finnish counts come from indexed publisher Results. The local abstract checks the ratio only. The paired panels in the first paper count once. The two Finnish outcomes also count once. Overlap with the multi-cohort paper has not been ruled out and contributes no replication credit.

**Pending review.** Verify the plotted effects and missing samples, recover the denominators and exact comparisons in the abstract-only studies, and review the clinical evidence for comparability. The search was selective. A missing match in these reports does not establish a gap in all published evidence.

[Back to pilot results](../../README.md) · [Index](../../INDEX.md) · [Dictionary](../../DICTIONARY.md)
