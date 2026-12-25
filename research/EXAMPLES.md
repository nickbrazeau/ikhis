# What an IKHIS entry would let a reader say

**Worked examples · 23 December 2026 · Illustrations for review**

For the current six questions, start with the [first review guide](FIRST_REVIEW.md). The examples below are a reference collection for the [review protocol](PROTOCOL.md).

[Transplantation](#influenza-after-transplantation) · [Linked cohorts](#1-an-immune-measurement-and-follow-up-in-one-cohort) · [Influenza trials](#2-influenza-across-two-multiple-sclerosis-trials) · [Immune disorders](#3-inborn-and-acquired-immune-disorders) · [Illness first](#starting-with-a-respiratory-illness) · [Skin](#4-skin-colonization-and-clinical-infection) · [Challenges and assays](#5-human-challenge-and-primary-cell-assays) · [Dictionary](#sample-dictionary-entries)

These are readings of published aggregate results. They have not undergone duplicate extraction or independent adjudication. No individual records were linked, and no estimates were pooled or fitted here. The comparison is always in the order stated. A hazard ratio compares event rates over time among those still at risk. It cannot be substituted for an absolute probability.

## Influenza after transplantation

**The dictionary entry.** In [STOP-FLU](https://pmc.ncbi.nlm.nih.gov/articles/PMC10810716/), the authors defined *vaccine response* as at least a fourfold rise from baseline in a hemagglutination-inhibition antibody titre to at least one vaccine strain at day 28. *Seroprotection* was a separate study-defined titre threshold. The clinical endpoint was *PCR-confirmed influenza by day 180*, including subclinical infection. Each is a legitimate measurement. They answer three different questions.

**The atlas entry.** The trial randomized 619 adult solid organ transplant recipients. Of these, 616 received their assigned vaccine and 598 contributed to the per-protocol comparisons below. Vaccination was assigned. Influenza exposure occurred naturally. The trial compares vaccine formulations among transplant recipients. It cannot isolate the effect of transplantation or a particular immunomodulator.

| Readout | Standard | MF59-adjuvanted | High-dose |
|---|---|---|---|
| Arm 1 · Antibody response at day 28 | 84/198 (42%) | 122/205 (60%) | 129/195 (66%) |
| Arm 2 · PCR-confirmed influenza by day 180 | 11/198 (6%) | 11/205 (5%) | 13/195 (7%) |

Sources are the [primary result](https://pubmed.ncbi.nlm.nih.gov/37584344/) and the [full report, Outcomes and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10810716/). Percentages reflect the authors' rounding.

**Entering from the host.** The enhanced formulations increased the proportion meeting the trial's laboratory criterion. The 35 clinical and subclinical infections observed across all groups give limited precision for distinguishing clinical effects. No clinical equivalence conclusion follows.

**Entering from the pathogen.** Investigators reported 23 of 35 infections detected only by surveillance. The outcome includes people without clinical illness. The aggregate table does not show the overlap between day-28 responders and cases or whether each event followed the measurement. To assess the marker, look for an analysis relating pre-event titres to subsequent infections in people still at risk. The randomized comparison establishes a contrast between assigned vaccines, while the post-vaccination marker itself was not randomized.

**How the dictionary should link it.** Cross-reference the infecting organism, clinical setting and antibody assay separately. A search for influenza can also surface the [multiple sclerosis trials below](#2-influenza-across-two-multiple-sclerosis-trials). Those trials use different case definitions and comparators.

## 1. An immune measurement and follow-up in one cohort

**Question.** Does a smaller vaccine antibody response explain a difference in subsequent infection between treatment groups?

**Short answer.** The CLARITY IBD studies show a difference in measured responses and in recorded breakthrough infection. Whether a particular antibody assay predicts infection depends on which analysis one reads. The studies leave open how much of the treatment difference is mediated by antibodies.

In the UK CLARITY IBD cohort, investigators studied people with inflammatory bowel disease receiving infliximab or vedolizumab. Treatment was observational. Vaccination provides an identifiable immune stimulus. This makes the response relevant to Arm 1 without making treatment assignment or vaccination timing random. [Study methods and figures](https://pmc.ncbi.nlm.nih.gov/articles/PMC9757903/) · [Published abstract](https://pubmed.ncbi.nlm.nih.gov/36481043/)

| Observation | What was measured | Reading |
|---|---|---|
| Arm 1 · Serum response | In the three-dose analysis, 1,288 participants without identified prior infection at sampling had serum collected 14–70 days after dose three. Neutralizing antibody responses were lower in the infliximab group across the assays reported in Figure 1. | A measured serum function at a defined visit. The interval from vaccination varies. |
| Arm 2 · Breakthrough infection | A positive PCR test more than 14 days after dose three defined the event. The investigators reported 119/871 (13.7%) on infliximab and 29/417 (7.0%) on vedolizumab. | These are observed fractions over study follow-up. Neither fraction is a universal annual risk. |
| Treatment comparison · Figure 5A | The adjusted hazard ratio for infliximab versus vedolizumab was 1.71 (95% CI 1.08–2.71) in the 1,288-person analysis. | This estimates a treatment-group association. It does not quantify mediation. |
| Marker comparison · Figure 5B | The model relating neutralizing titres to time to infection used the 148 people who experienced a breakthrough. | It addresses timing among selected cases. People who stayed infection-free contribute no information to this model. |

**Why the distinction matters.** Suppose the question is who will become infected. The people who remain uninfected are essential to answering it. Conditioning on infection changes the question and may induce selection bias. A reader also needs to know when each person became eligible for follow-up relative to the blood draw. The study used time from dose three and excluded prior infection at sampling. A new prediction analysis would need to account for the interval before measurement.

**Evidence that complicates the story.** An [earlier two-dose CLARITY analysis, results near Figure 6](https://www.nature.com/articles/s41467-022-28517-z) found lower binding antibody concentrations among people who subsequently had a positive PCR test. The text reports an odds comparison per tenfold increase in concentration, while the statistical methods describe linear regression. Retain the reported direction and check the model and subset before reusing the estimate. A [later analysis during the Omicron period](https://pubmed.ncbi.nlm.nih.gov/35902214/) reported a treatment-group difference that did not track the third-dose binding antibody measurement. Binding and neutralization answer different assay questions. Vaccine history, follow-up and calendar period also differ. File the reports under one study family until actual overlap is resolved. Do not count three independent confirmations.

### Two multiple sclerosis studies show why timing matters

**Check the time origin.** In the Italian [CovaXiMS cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC9069178/), the Delta-period model included people at risk with censoring. Table 3 reports an adjusted hazard ratio of 0.51 (95% CI 0.38–0.69) per tenfold increase in antibody level. The [abstract](https://pubmed.ncbi.nlm.nih.gov/35526306/) gives 0.57 for that period. A separate time-dependent analysis of extended follow-up in Table 4 also reports 0.57. That model covers a different question and does not resolve the discrepancy.

The [published paper, pp. 2–5 and 7](https://iris.unito.it/bitstream/2318/1887819/1/breakthrough_Sormani_2022.pdf) also gives different counts for post-dose-two blood assessment in the summary (1,508) and Results (1,551). Follow-up started at dose two. Blood assessment was scheduled for about four weeks later, yet the earliest recorded breakthrough was on day 18. Check which participants contributed to the model and the order of their events and measurements. A schedule alone cannot establish that every observation preceded infection. Keep the association descriptive pending clarification.

**Check how the marker was chosen.** A [separate cohort of 120 people with multiple sclerosis, Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9747147/), recorded 25 participants with breakthrough COVID-19. In the logistic analysis, cases contributed their last antibody value before infection. People without infection contributed their mean across all visits. The authors found an inverse association, but the measurement rule depended on the eventual outcome. A clinician at a common starting visit would not yet know which value to use. Retain the published comparison separately from estimates using an aligned baseline or a common rule for updating measurements.

**Remaining explanations.** Underlying disease activity, other therapies, previous unrecognized infection, exposure opportunity, testing practices and unmeasured immunity could influence both the apparent association and its transport. A correlate of risk requires less evidence than a validated surrogate for clinical efficacy. [Vaccine-correlate framework](https://pubmed.ncbi.nlm.nih.gov/17922394/)

## 2. Influenza across two multiple sclerosis trials

**Question.** If a treatment attenuates a vaccine response, can one use that measurement to explain clinical influenza in a different trial?

**Short answer.** These reports provide relevant observations in distinct populations. They do not establish an individual protection threshold.

| Evidence | What to enter | What to keep separate |
|---|---|---|
| Arm 1 · [VELOCE, Table 2 and Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7843152/) | People with relapsing multiple sclerosis were randomized to ocrelizumab or control (interferon beta or no disease-modifying therapy). The influenza comparison involved the OCR2 subgroup and controls. At four weeks, the proportions meeting the study's seroprotection criterion ranged from 55.6–80.0% and 75.0–97.0%, respectively, across five strains. | These are ranges across strains. They are neither confidence intervals nor probabilities of avoiding illness. The [trial design](https://pubmed.ncbi.nlm.nih.gov/32727835/) allocated 35 people to OCR2 and 34 to control. Confirm evaluable denominators per strain before using counts. |
| Arm 2 · [ORATORIO, safety results](https://www.nejm.org/doi/full/10.1056/NEJMoa1606468) and [CADTH, Table 23](https://www.ncbi.nlm.nih.gov/books/NBK533357/table/cl3.tab19/) | In primary progressive multiple sclerosis, the safety population had influenza recorded for 56/486 (11.5%) receiving ocrelizumab and 21/239 (8.8%) receiving placebo during the controlled trial. | Use the exposed safety groups. The trial randomized 732 people, used event-driven follow-up with a planned minimum treatment period of 120 weeks, and reported influenza as an adverse event. Laboratory confirmation is unverified here. |
| Expert context · [IDSA viral manuscript, pp. 71–72, reference 114 and Table 5](https://www.idsociety.org/globalassets/idsa/practice-guidelines/immunomod/idsa-immunomod-viral-paper-12.22.2026.pdf#page=71) | The panel discusses limited comparative respiratory data and cites ORATORIO. Record that dependency. Consult the [drug dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) for a current agent-specific assessment. | The guidance and the CADTH table do not supply two additional trial populations. A category for this exact drug–outcome pair was not transcribed from the dashboard. |

**What would change the reading?** A prospective report measuring vaccine response before follow-up and using a specified influenza case definition in the same at-risk population would address the missing link. A study of severe infections of all causes would address a different endpoint.

## 3. Inborn and acquired immune disorders

**Question.** How much can infection histories teach us about the contribution of antibodies to human health?

The following three studies answer different parts of the question. Their common theme is humoral immunity. They do not describe interchangeable populations.

| Setting | Evidence in the paper | Permissible conclusion |
|---|---|---|
| Inborn · [USIDNET study of X-linked agammaglobulinemia, infection history and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10354121/) | Among 240 registry patients, 222 had a reported infection history. The registry recorded 1,054 infections. [The paper also reports](https://pubmed.ncbi.nlm.nih.gov/37219739/) that 221 were receiving IgG replacement. | There is substantial recorded morbidity. The fraction with a history is conditional on ascertainment and follow-up. Treatment status at registry entry cannot be assigned retrospectively to every episode. |
| Acquired · [Danish cohort before treatment of chronic lymphocytic leukemia, Methods, Figure 1 and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6029543/) | In 2,905 patients, the one-year cumulative incidence of a first blood culture before treatment or death was 12%. Sampling served as a proxy for suspected severe infection. A complete-data model in 1,204 patients associated low IgA with that endpoint (cause-specific hazard ratio 1.61, 95% CI 1.19–2.19). | The outcome includes cultures regardless of their result. The cohort informs background risk before treatment. It cannot establish a culture-positive infection rate or a pathogen-specific effect of IgA. |
| Acquired with an intervention · [Randomized immunoglobulin replacement trial, main results](https://pubmed.ncbi.nlm.nih.gov/2901668/) | Among 84 selected patients with chronic lymphocytic leukemia, the authors reported 23 bacterial infection episodes with replacement versus 42 with placebo over a planned year. They reported no significant difference in nonbacterial infection. | Replacement changed a clinical outcome in this selected historical setting. The numbers count episodes. The nonbacterial finding does not establish equivalence. |

**Interpretation.** The randomized contrast strengthens the case that antibody replacement can affect bacterial infection burden in the trial population. It does not isolate the role of IgA, explain all infections reported in the registry, or make a modern rate estimate transportable across eras. These are Arm 2 observations because the outcome is naturally acquired infection, including when treatment was assigned experimentally. A matched Arm 1 functional measurement remains an explicit gap for this comparison.

**Dictionary consequence.** Attach treatment, prevention and follow-up to the relevant period. Distinguish a clinical diagnosis, molecular confirmation, a biochemical finding and the timing of each. First event, recurrent episode and people ever affected need different fields.

### Starting with a respiratory illness

**Reader question.** In people with common variable immunodeficiency (CVID), how often was a respiratory exacerbation linked to a detected virus? Can a measured vaccine response explain who became ill?

1. **Start with the symptoms.** In a [UK study of CVID, Methods and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7185402/), 69 people completed 90 days of diaries. The investigators counted 170 episodes meeting the symptom definition. A person could contribute more than once.
2. **Find the microbiology denominator.** In a separate investigation in that paper, 41 people contributed swabs during 54 symptomatic episodes. A virus was detected in 30 of those 54 episodes (Figure 5). Applying 56% to all 170 diary episodes would assume that the sampled events represented the diary events. The published counts do not establish that. Nor do they compare incidence with the general population.
3. **Look back to the host.** A [separate influenza vaccination study in CVID](https://pubmed.ncbi.nlm.nih.gov/32330665/) found that blood markers of antibody-producing cells and T-cell responses often differed. This helps define what an immune response might mean. The paper concerns one vaccine, while the clinical study counted respiratory exacerbations of varied cause. There is no demonstrated person-level connection between them.

**Entry conclusion.** Viral detection was common in the sampled episodes. The evidence here cannot attribute a particular person's symptoms to a measured immune response. To revisit the question, look for a report with pre-illness measurements, a matching case definition, participants who stayed well and comparable surveillance. Record replacement therapy and pre-existing lung disease during that period.

## 4. Skin colonization and clinical infection

**Question.** Does a change in the skin microbiome during treatment show that people experience fewer skin infections?

**Short answer.** The microbiome and clinical outcomes warrant separate observations. The trial evidence also shows why the anatomical site matters.

- **Arm 1, host response.** In a [54-person randomized study](https://pubmed.ncbi.nlm.nih.gov/30194992/) of moderate-to-severe atopic dermatitis, investigators measured changes in lesional skin RNA over 16 weeks of dupilumab or placebo. The treated skin expression profile shifted toward the nonlesional profile. This measures tissue response. Barrier function requires its own assessment.
- **Related microbiology.** A [skin swab analysis](https://pubmed.ncbi.nlm.nih.gov/31252032/) reported reduced abundance of *Staphylococcus aureus* during treatment. The [EXPLORE trial record](https://clinicaltrials.gov/study/NCT01979016) links both publications. Count one trial family and retain the assay-specific subsets. A swab measures organism abundance, which can change without clinical infection.
- **Arm 1, a functional test.** A [different trial, ADRN09, Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC10716365/), analyzed 71 adults and measured water loss through the skin. The authors describe a modest reduction in basal water loss from lesional skin at six weeks with dupilumab. Early differences varied by visit and the groups differed at baseline. This is closer to the physical barrier function in question than an RNA profile. It still does not establish how a future infection was prevented.
- **Arm 2, clinical outcomes.** A [pooled analysis of seven randomized trials in 2,932 adults](https://pmc.ncbi.nlm.nih.gov/articles/PMC6533236/) examined infections during treatment. Table 1 compares the combined dupilumab groups with placebo, using exposure-adjusted counts of patients with at least one event.

| Table 1 outcome | Reported ratio (95% CI) | What the grouping changes |
|---|---|---|
| Any infection | 1.00 (0.89–1.12) | The overall result is compatible with modest differences in either direction. |
| Nonherpetic skin and soft tissue infection, coded category | 0.44 (0.29–0.66) | A narrower category shows fewer affected patients relative to exposure time. |
| Adjudicated nonherpetic skin infections | 0.55 (0.42–0.71) | An alternative case definition in the same pool changes the magnitude. |

These comparisons share people. They use a different counting unit from the recurrent event rates in the abstract. The seven-trial analysis does not identify which individuals experienced both a microbiome change and a clinical event. Clinical infection codes also do not establish the causative organism. Changes in disease control, barrier integrity, co-treatment and detection remain plausible explanations. Reconcile all component trial identifiers before pooling this publication with any other report.

**A testable interpretation.** Improved skin barrier function could contribute to fewer local infections. That explanation would be strengthened by evidence that an improvement in a direct barrier measurement precedes a lower incidence of the same clinical outcome within a comparable population. Examine disease activity and co-treatment as alternative explanations. If the association appears only for a billing category, depends on one visit or occurs before the functional change, narrow the claim. The current reports leave the mechanism open.

## 5. Human challenge and primary-cell assays

**Question.** What can a host-response entry say when there is no corresponding clinical comparison in an altered immune state?

| Arm 1 observation | Scope of the finding | What remains open |
|---|---|---|
| [Controlled adult RSV challenge](https://pubmed.ncbi.nlm.nih.gov/25977264/) | The investigators measured serum and nasal antibodies before challenge. Associations with acquiring infection differed from findings on illness among those infected. | Keep the compartments and the full exposed population separate from the infected subset. Both analyses concern imposed exposure and belong to Arm 1. An absence of statistical significance within cases is inconclusive. |
| [Influenza challenge with paired cell studies](https://pubmed.ncbi.nlm.nih.gov/42387215/) | In 27 selected volunteers, the study linked baseline cell responsiveness, local and systemic measurements and subsequent symptoms. Stronger early responses accompanied symptoms as well as later cellular activation. | Symptom groups were defined after exposure. Their difference cannot establish that a larger response is universally beneficial or harmful. |
| [Influenza vaccination in common variable immunodeficiency](https://pubmed.ncbi.nlm.nih.gov/32330665/) | Investigators compared blood markers of the antibody-producing cell response and T cell responses, including an ex vivo recall assay. The readouts diverged in many participants. | An inborn disorder can be part of a host experiment. A cellular response cannot substitute for measured protection or follow-up. |
| [Proud et al., human rhinovirus challenge](https://pubmed.ncbi.nlm.nih.gov/18658112/) | The investigators reported no detectable expression change at the early nasal sampling point and widespread transcriptional change at the later one. The comparison included sham controls. | The early result is assay- and time-specific. The later response alone cannot establish that it protected participants. Separate the natural-infection and cell-culture observations in the same paper. |
| [Kang et al., human blood cell study](https://www.nature.com/articles/nbt.4042) | The stimulated and control peripheral blood mononuclear cell samples from eight people with lupus support comparisons of cell-type-specific transcription. | Donors determine the biological replication. The assay does not directly observe clinical infection, secreted protein or a tissue-resident response. |
| [Human Functional Genomics Project, 200FG](https://www.nature.com/articles/nm.4139) | The study measured cytokine production in stimulated human blood cells from 197 participants. This adds a protein readout and interindividual variation. | A secreted signal in a mixed cell preparation cannot by itself identify its cellular source or predict clinical outcome. |

A useful entry can end here. Mark the clinical link as **unresolved in the reviewed evidence**. A complete literature search would be needed to claim a broader evidence gap.

## Sample dictionary entries

Each headword identifies a biological concept. The linked atlas entries describe particular findings. Identifiers below are suggested mappings checked on 23 December 2026. Record the vocabulary release and study-specific definition before releasing a mapping.

### Plasmablast

**Cell type.** An activated B cell that secretes antibodies. The name maps to the [Cell Ontology term CL:0000980](https://amigo.geneontology.org/amigo/term/CL%3A0000980). Keep the study's own cell-identification criteria. The related [plasma cell term CL:0000786](https://amigo.geneontology.org/amigo/term/CL%3A0000786) has a separate identifier.

**When reading a result.** A count, fraction among B cells and change from baseline have different denominators. A circulating plasmablast response provides evidence about a cellular response at a visit. To report the concentration, specificity or activity of circulating antibodies, find the corresponding assay.

**In the atlas.** The [CVID vaccination study](https://pubmed.ncbi.nlm.nih.gov/32330665/) used an increase in plasmablasts at one week to identify a humoral response. [STOP-FLU](#influenza-after-transplantation) used a change in serum titre at four weeks. A search for *humoral response* should retrieve both with their definitions visible. They cannot share a single response threshold.

### Skin barrier function

**Function.** The ability of skin to limit passage across its surface. [Skin epidermis, UBERON:0001003](https://amigo.geneontology.org/amigo/term/UBERON%3A0001003), is one anatomical component of [skin, UBERON:0002097](https://amigo.geneontology.org/amigo/term/UBERON%3A0002097). The [Gene Ontology term GO:0061436](https://amigo.geneontology.org/amigo/term/GO%3A0061436) refers to establishment of the barrier. Map it as a related process. A measurement of current function is a different concept.

**When reading a result.** [Transepidermal water loss (TEWL)](https://pubmed.ncbi.nlm.nih.gov/30348333/) measures the passage of water through skin per unit area and time. Record site, lesion status, units, conditions, baseline and visit. Water loss informs the permeability question. It does not directly measure defense against infection.

**In the atlas.** The [skin example](#4-skin-colonization-and-clinical-infection) connects a functional measurement with RNA profiles, swab findings and trial outcomes. A reader searching for *skin infection* should see the clinical events first, then these related measurements and the unresolved explanation.

### Recurrent respiratory infections

**Clinical phenotype.** The [Human Phenotype Ontology term HP:0002205](https://www.ncbi.nlm.nih.gov/medgen/812812) describes a history of repeated respiratory infections. Preserve the source's recurrence definition, period, diagnostic basis and anatomical detail. A label alone supplies no observed event rate or organism.

**In the atlas.** The [CVID diary study](#starting-with-a-respiratory-illness) describes respiratory exacerbations. Treat these events as related to the phenotype. The diary criterion alone does not establish that a participant had multiple confirmed infections. A search by phenotype can include the study if it explains that distinction.

## How to read these examples

| Proposed inference | Disposition | Why |
|---|---|---|
| The host measurement and the infection outcome came from the same named cohort. | Show the linkage with its analysis population. | CLARITY demonstrates that different models within a paper can use different denominators. |
| Two reports from the same trial replicate each other. | Reject independence. | EXPLORE measured distinct outcomes in one trial family. |
| A blood culture was drawn, so a particular organism caused disease. | Reject attribution. | The Danish endpoint was a sampling decision. |
| A responsive gene program was observed, so infection protection improved. | Leave open. | The measured layer and clinical endpoint differ. |
| No eligible clinical source was found in a targeted search, so there is no risk. | Reject the conclusion. | A gap in retrieval has no clinical direction. |

[Blueprint](BLUEPRINT.md) · [Review protocol](PROTOCOL.md) · [Source review](SOURCE_REVIEW.md)
