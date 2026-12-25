# IKHIS | Six questions for the first review

**Source guide and draft readings · 24 December 2026 UTC · For calibration**

[Plan](PLAN.md) · [Function map](BLUEPRINT.md#the-first-function-map) · [Integration rules](PROTOCOL.md#how-to-judge-a-connection) · [Blank entry](PROTOCOL.md#a-blank-entry-for-manual-review)

> **Use the first two entries to train the reviewers.** For the other four, give each reviewer the [independent reading sheet](READER.md) before showing the suggested interpretations below. These are deliberately chosen examples. None should serve as independent validation of the atlas.

The six entries are work assignments. The observations below come from published aggregate results and are provisional. Full extraction, independent review and a search for contrary evidence remain part of the proposed work. A paper can contribute several results. A cohort can appear in several papers. The clinical index also keeps [observations awaiting a functional interpretation](#clinical-definitions-to-test-in-the-same-round).

## Starting from an event or a measurement

Use either column to reach the same question. A link identifies a question worth investigating. It carries no judgment about causation. The last row tests what happens when an appropriate clinical comparison has yet to be found.

| Start with an event | Start with a measurement | Distinction to check |
|---|---|---|
| [Fever or a reported infection-related episode](#1-maintaining-neutrophil-supply) | [Circulating neutrophil count](#1-maintaining-neutrophil-supply) | Episodes per month, people affected and organism-confirmed infections |
| [Intestinal infection or a positive stool test](#2-regulating-intestinal-inflammation) | [Histologic remission](#2-regulating-intestinal-inflammation) | Case definition and the actual therapy comparison |
| [Adjudicated skin infection](#3-maintaining-the-skin-barrier) | [Water loss through skin](#3-maintaining-the-skin-barrier) | Local disease, colonization and a physical property of the skin |
| [Shingles after transplantation](#4-recalling-an-antigen-after-transplantation) | [Post-vaccination antibody or cellular response](#4-recalling-an-antigen-after-transplantation) | Reactivation, initial acquisition and a marker of recall |
| [Recurrent episodes during clinical follow-up](#5-maintaining-antibody-function) | [Antibody level during replacement](#5-maintaining-antibody-function) | A person's own response, passive replacement and measured activity |
| [Symptoms after an assigned challenge](#6-coordinating-an-early-inflammatory-response) | [Blood cell response in the same volunteers](#6-coordinating-an-early-inflammatory-response) | Both results enter HOST. Search separately for naturally occurring illness. |

## 1. Maintaining neutrophil supply

**HOST first · F01 · Blood and marrow · Severe chronic neutropenia**

**Question.** When a treatment increased circulating neutrophil counts, what clinical change did the study establish? In reverse, what does the trial's term *infection-related event* tell us about immune function?

**Start with one study family.** [Dale et al., Blood, 1993](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/) randomized 123 participants with idiopathic, cyclic or congenital neutropenia. There were 63 assigned to immediate filgrastim and 60 to initial observation. One immediately assigned participant was withdrawn for ineligibility. The initial comparison uses 62 and 60. Later, 58 of the original observation group contributed treated follow-up. Count these 58 only once as people. Preserve the different observation periods.

| Observation | Immediate treatment, group A | Initial observation, group B | Source and limit |
|---|---|---|---|
| Time represented | Five months | Four months | Study design and table notes. Clinical events are reported per month. |
| HOST · Median absolute neutrophil count | 6.10 × 10⁹ cells/L | 0.21 × 10⁹ cells/L | Table 2. The study summarizes repeated counts. The count is an abundance measure. |
| PATHOGEN · Median number of infection-related events per month | 0.20 | 0.50 | Table 4. These are medians of event frequency. They cannot be read as percentages of people infected. |

The ranges in Table 2 are observed minima and maxima. The tables mark differences for these two comparisons at *P* ≤ 0.001. They provide no confidence interval for the difference in medians. Preserve the original comparisons. Do not divide the medians to estimate a causal rate ratio.

**Starting from the host.** The higher circulating counts support a response to the assigned treatment. The paper also reports changes in marrow maturation in the subset with paired samples (Table 3). That separate result adds evidence about production. Neither is a direct test of the performance of each neutrophil.

**Starting from clinical events.** The composite included fever and several clinical syndromes recorded from diaries and medical records. The group receiving treatment had fewer reported infection-related events per month by the study measure. The event definition cannot establish a count of microbiologically confirmed infections.

**What changes when the arms meet?** The trial supports a clinical benefit on this broad outcome alongside a hematologic response in the studied population. A count increase alone could not establish the clinical result. The two summaries still leave open how much of that benefit was mediated through counts. They do not identify the infection risk of a particular organism.

**Review task.** Reconcile assignment, treatment and analysis populations from Results and Tables 1–4. Separate the initial randomized comparison from the later within-person comparison. Check ascertainment during unequal observation periods and whether a separate analysis tested the proposed mediator. Keep the three clinical categories visible when judging applicability. [Indexed report](https://pubmed.ncbi.nlm.nih.gov/8490166/).

## 2. Regulating intestinal inflammation

**PATHOGEN first · F11 · Intestinal mucosa · Ulcerative colitis**

**Question.** When a report describes *Clostridioides difficile* in people receiving immunomodulators, did investigators count test positivity or clinical infection? Can the treatment's effect on mucosal inflammation explain the difference?

| Starting source | What it contributes | What to verify |
|---|---|---|
| [Comparative clinical cohort](https://pubmed.ncbi.nlm.nih.gov/42897030/) | Among 214 people with negative baseline tests, investigators reported clinical infection and nucleic acid positivity separately. For vedolizumab versus anti-TNF therapy, the reported adjusted hazard ratios were 0.95 (95% CI 0.41–2.22) for clinical infection and 1.40 (0.62–3.19) for positivity. | Abstract-level lead. Obtain the full case definition, reasons for testing, treatment history and adjustment set. Both intervals are wide. Neither equivalence nor opposite effects are established. |
| [VARSITY randomized comparison](https://pubmed.ncbi.nlm.nih.gov/31553834/) | The trial compared two specific agents, vedolizumab and adalimumab, reported endoscopic outcomes at week 52 and described exposure-adjusted infection event rates. | An overall safety outcome cannot be relabelled as a specific enteric infection. The active comparator is a particular agent. |
| [VARSITY histology report](https://pubmed.ncbi.nlm.nih.gov/34144047/) | The same trial used two histologic indices at weeks 14 and 52 as exploratory tissue endpoints. At week 14, 16.7% versus 7.3% met the Geboes criterion for remission. The reported difference was 9.4 percentage points (95% CI 4.9–13.9). | Link the report to VARSITY. Verify which participants contributed biopsies and whether each time point preceded any event under consideration. |

**Read back from the cases.** In the retrospective cohort, the authors counted 22 people with their infection endpoint and 33 with positive tests among 156 receiving vedolizumab (202 person-years). In the anti-TNF group the corresponding counts were eight and eight among 58 people (53 person-years). These are two outcomes within each group. The abstract does not give a cross-tabulation. Equal counts need not identify the same people, and the additional positive tests cannot all be classified as asymptomatic carriage from these totals. [Cohort abstract, Results](https://pubmed.ncbi.nlm.nih.gov/42897030/).

**What changes when the arms meet?** The randomized trial helps narrow the proposed function to control of inflammation in intestinal tissue. The cohort offers two distinct clinical endpoints. The populations, comparators and outcomes differ. Neither the direction of the treatment contrast nor the shared disease label demonstrates that tissue improvement changed the incidence of this infection.

**Review task.** Keep a positive test, a clinical episode, histologic activity and a broad safety event as four dictionary concepts. Look for evidence on testing frequency and changes in underlying disease activity. Both could affect the number of documented episodes. Consult the [IDSA dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) separately for each exact agent and covered outcome. No specific rating is assumed here.

## 3. Maintaining the skin barrier

**HOST first · F02 · Skin · Atopic dermatitis**

**Start.** The [ADRN09 randomized trial, Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC10716365/) measured transepidermal water loss. Check lesion status, baseline imbalance and which visits were randomized. The clinical question concerns protection against skin disease. The measurement addresses a physical property of the barrier.

**Read in reverse.** The [pooled analysis of seven trials, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/) compares patients with at least one event per unit of exposure. In the combined dupilumab versus placebo comparison, the reported ratio was 1.00 (95% CI 0.89–1.12) for any infection and 0.55 (0.42–0.71) for adjudicated nonherpetic skin infection. Those estimates share patients. Do not substitute the abstract's recurrent event rates for Table 1.

**Review task.** Reconcile the component trial IDs with ADRN09 and the [other skin reports](EXAMPLES.md#4-skin-colonization-and-clinical-infection). Look for an analysis in which a change in barrier function preceded the specific clinical outcome in the same people. Until that is established, retain the local clinical finding and the physical measurement separately. Better control of the underlying skin disease is an alternative explanation.

## 4. Recalling an antigen after transplantation

**PATHOGEN first · F10 · Acquired immune alteration · Autologous stem cell transplantation**

**Start.** In the [ZOE-HSCT efficacy report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618796/), the clinical event was confirmed herpes zoster. Keep clinical reactivation separate from first acquisition. The study randomized vaccination within a transplant population. The trial does not estimate the effect of transplantation itself.

**Read in reverse.** The [immunology report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8828160/) describes antibody and cellular responses in overlapping but differently defined analysis populations. It explicitly distinguishes the results presented from a separate assessment of correlates of protection.

**Review task.** Draw the participant flow for the primary efficacy population and each immune subset. Distinguish a response at a visit, persistence over follow-up and a demonstrated relationship with later cases. Check for a separate publication of that relationship. These two reports support evidence on the assigned vaccine and on measured immune responses. A particular marker's contribution to the clinical result requires a separate analysis.

## 5. Maintaining antibody function

**PATHOGEN first · F09 · Inborn and acquired conditions examined separately**

**Start.** The [multicenter prospective study of primary antibody deficiencies](https://pubmed.ncbi.nlm.nih.gov/21365217/) followed patients with two different diagnoses. The [longitudinal CVID study](https://pubmed.ncbi.nlm.nih.gov/20471071/) related infection histories to immunoglobulin replacement. Recover episode definitions, the time on replacement, prior clinical history and the timing of the laboratory sample. An earlier infection may itself have changed subsequent treatment. Keep analyses within each diagnosis and treatment period.

**Read in reverse.** The [CVID vaccine study](https://pubmed.ncbi.nlm.nih.gov/32330665/) measured cellular responses after a planned stimulus. The [New Zealand natural history study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6652801/) reported weak correspondence between responses to vaccination and symptoms or prognosis in a broader population with primary hypogammaglobulinemia. This is a reason to investigate what the marker measures. Symptoms at presentation and future confirmed infections differ.

**Review task.** Distinguish endogenous production, concentration while receiving replacement and directly measured antibody activity. None can silently substitute for another. Use the [randomized historical trial in chronic lymphocytic leukemia](https://pubmed.ncbi.nlm.nih.gov/2901668/) as a separate acquired-dysfunction comparison. It counted episodes. The trial cannot establish a universal protective concentration in primary antibody disorders.

## 6. Coordinating an early inflammatory response

**HOST first · F04 · Paired blood cell and human challenge measurements**

**Start.** A [controlled human influenza study](https://pubmed.ncbi.nlm.nih.gov/42387215/) reported cell responsiveness before challenge, local and systemic responses and later symptoms among 27 volunteers. The cell assay, challenge and subsequent symptoms belong to HOST. The subset defined by later illness was not assigned at baseline.

**Read in reverse.** Is there a clinical comparison in a defined altered immune state with appropriately timed measurements and a compatible outcome? Search this separately. A [multi-cohort study of illness severity](https://pubmed.ncbi.nlm.nih.gov/40532705/) provides context for interpreting blood signatures. Severity after diagnosis cannot by itself answer a question about becoming infected.

**Review task.** Keep pre-existing state, induced change and injury separate. State which clinical events could count under the second arm. An acceptable answer here is a well-defined HOST observation with an unresolved clinical connection. Do not infer that a larger response is necessarily beneficial.

## HOST measurements to test in the same round

Check one reported result for each row. The purpose is to test whether the dictionary preserves the biological unit and the measurement layer, even when the other arm is unavailable.

| Experimental starting point | Source | Question the dictionary must answer |
|---|---|---|
| A paired primary-cell response | [Kang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5784859/) | Can a reader recover the donor count and the paired comparison behind a cell-specific RNA result? Keep the number of measured cells separate from the number of people. |
| Secreted proteins in a mixed sample | [200FG human functional genomics study](https://www.nature.com/articles/nm.4139) | The investigators profiled cytokine production in blood cell samples from 197 people. What is known about the source cell, and what would be inferred? Preserve between-person variation and study population. |
| A noninfectious human challenge | [Time course of inflammation in human skin](https://pubmed.ncbi.nlm.nih.gov/20421472/) | Can the record distinguish an early response from later resolution in the sampled tissue? A single visit can miss those differences. A response in a skin model cannot be labelled clinical protection. |

## Clinical definitions to test in the same round

These are three tests of the clinical index. Retain the original outcome wording and the population that contributed to it. None requires a preferred molecular explanation.

| Clinical starting point | Source check | Question the dictionary must answer |
|---|---|---|
| Fungal disease in transplant recipients | [Randomized prophylaxis study](https://pubmed.ncbi.nlm.nih.gov/27394404/) and [EORTC/MSGERC research definitions](https://pubmed.ncbi.nlm.nih.gov/31802125/) | The study's primary endpoint combined proven and probable infection. A broader secondary endpoint also included possible cases. Which definition and version did the study actually use? Avoid retroactive reclassification and note if the host characteristic under study enters the case definition. |
| Parasitic disease during treated HIV infection | [Ugandan COSTOP malaria study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4732005/), [immunology substudy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336573/) and [WHO terminology](https://www.who.int/publications/i/item/9789240119345) | The clinical study required fever and a positive blood slide and accounted for repeat episodes. Distinguish an episode, a person and a detection without illness. What did the trial randomize? Antimicrobial prevention can change the event rate directly. A parallel biomarker result cannot establish immune mediation. |
| Mycobacterial disease | [WHO terminology](https://tbksp.who.int/en/node/3014) and the [IDSA guidance](https://www.idsociety.org/practice-guideline/immunomodulators/) | Can the entry preserve clinical diagnosis and bacteriological confirmation separately? Which wording was used for infection, disease or reactivation? This is a definition check only. No patient cohort or agent-specific risk estimate is implied. |

## What to bring to the first review meeting

- For each question, the starting evidence and the strongest defensible sentence from each arm. Include any finding that weakens the preferred interpretation.
- One row per original result with the precise location, analysis population and uncertainty. Label abstract-only findings. Keep overlapping populations and dependent reviews visible.
- The sentence that changed when the other arm was read, the reason for the change and a plausible alternative explanation. If it stayed the same, say why.
- One decision per uncertainty. Correct a factual discrepancy, split an ambiguous term, seek a missing comparison, or leave an interpretation open.

All study links above are discovery or calibration material. Reading the linked passages has not established systematic coverage, independent adjudication or a clinical recommendation.
