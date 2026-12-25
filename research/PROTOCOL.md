# How to review an immune function

**Manual review protocol · 2.1 · 25 December 2026 UTC · Working draft, unregistered**

[Triangulation method](triangulation/README.md) · [Independent claim review](triangulation/REVIEW.md) · [Worked examples](triangulation/PILOT.md)

[Working plan](PLAN.md) · [Opening cases](FIRST_REVIEW.md) · [Connection rules](#how-to-judge-a-connection) · [Extraction record](#what-to-record) · [Blank entry](#a-blank-entry-for-manual-review) · [Quality checks](#quality-checks-before-a-software-decision) · [Optional study](#optional-vaccination-study)

> **The unit of review is a question about one capability in a human setting.** The unit of extraction is one result. The unit of replication is an independent biological population. Keeping those units distinct lets one paper answer several questions without manufacturing replication.

## Before searching

For each of the [six opening questions](FIRST_REVIEW.md), write one sentence about the function and one about the clinical event. Identify the starting arm, population, comparison, tissue or setting, time origin, observable outcome, proposed explanation and a competing explanation. State what a contrary finding would look like. Separate definitions from predictions. Give each distinct claim an ID. Before comparing results, record the anticipated approaches, likely biases and predictions under the proposed and rival explanations on the [claim sheet](triangulation/REVIEW.md). Date amendments and keep the previous wording.

**The pilot is a targeted design exercise.** Start with the named studies. For each question check the original report, supplements and registration where available, look for companion analyses and at least one plausible source of conflicting evidence. Record how far the search reached and what was deferred. Do not select examples for significance or force a match between arms. For a later systematic review, prespecify complete searches, eligibility, stopping rules and independent screening before collecting results.

### Two independent routes into the literature

| Route | Start with | Include when | Retain separately |
|---|---|---|---|
| HOST | Function, experimental readout, human preparation or tissue, and study design | A defined perturbation and a measurement with a stated comparator or baseline can be identified in humans or human material | Unperturbed tissue references, cell lines and engineered preparations with their actual identity, computational predictions, nonhuman context |
| PATHOGEN | Clinical event, site, organism if established, altered immune state and source of follow-up | The relevant state predates the outcome or is an established underlying condition. A treatment cohort, inborn disorder or acquired dysfunction supplies clinical context. | General surveillance, unspecified immune state, post-diagnosis biomarkers and case descriptions without a population denominator |

Use PubMed and Europe PMC for both routes. Locate trial records and supplements for both where relevant. For HOST, check [ImmPort](https://www.immport.org/shared/home), GEO or other study deposits for assay and donor definitions. For PATHOGEN, check the [IDSA guidance](https://www.idsociety.org/practice-guideline/immunomodulators/), [IUIS classifications](https://iuis.org/committees/iei/), published registry analyses and primary clinical comparisons. The [source review](SOURCE_REVIEW.md) details access boundaries.

Search each route without requiring a result from the other. Record the exact queries, date, database, version, language or full-text limits, records found and exclusions. For the first reading, describe the reported finding without imposing the explanation preferred by the other arm. A study with an inadequate comparator may support a description. A study of severity among cases can answer a progression question. Neither supplies a comparative estimate of acquisition.

### Establish study identity

Group by recruitment, trial or registry identifier, sites, dates, inclusion criteria and descriptions of shared participants. Link reports, preprints, corrections, accession records and pooled analyses to those groups. Label known, partial, absent and uncertain overlap. Never sum partially overlapping populations without a defensible partition. Two reports can use the same participants and different analysis subsets. See [Cochrane on data collection and multiple reports](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05).

A clinic registry or a dataset snapshot supplies evidence only for what it documents. Inherited cause, genotype, phenotype, treatment state and timing of diagnosis deserve distinct fields. A drug trial in people with an underlying disorder can legitimately have several clinical contexts, with one observation retained once.

## How to judge a connection

**Separate the comparisons first.** Suppose treatment was assigned, an immune change was measured and infections were counted. The evidence may address the effect of treatment on the measurement, the effect of treatment on clinical events, the relationship of the measurement to later events, or the contribution of that measurement to the treatment effect. Make a separate statement for each. The first two estimates cannot determine the last two.

| What is actually available | Wording justified if the result is sound | Check before going further |
|---|---|---|
| A response or an event in one arm | “The study observed…” State the measured outcome and setting. | Was the other arm searched? Is the missing information a measurement, a report or a comparison? |
| Separate groups or studies address related concepts | “The findings are compatible with…” Give the proposed explanation and the mismatch. | Do case definition, biological function, tissue, exposure, timing and population align? Which sources of bias differ? |
| One intervention has group results for both outcomes | “The assigned intervention affected both outcomes…” Name the contrasts, uncertainty and analysis populations. | Were the participants or visits actually linked in an analysis? Could there be another route from treatment to outcome? |
| Same people contribute a pre-event measurement and follow-up with a valid comparison | “The marker was associated with subsequent events…” Give the reported effect and interval, including a null or imprecise result. | Did the analysis represent people at risk, including those who remained well or appropriately sampled controls? Was the measurement defined without knowledge of the later event? |
| A study explicitly tests a mechanism | “The study estimated the contribution of…” Specify the method and assumptions. | Examine temporal order, mediator and outcome confounding, measurement, selection, competing explanations and sensitivity analyses. |
| Comparable findings diverge | “The studies disagree about…” State the precise point of conflict. | Check whether a changed population, treatment era, event definition, timing or precision explains it. Retain unexplained differences. |

These are types of evidence. They can coexist. A directly linked association can be badly biased. A separate randomized comparison can answer a treatment question well without measuring any mediator. Use [AGReMA](https://pubmed.ncbi.nlm.nih.gov/34546296/) to check how a mediation analysis was reported. Reporting quality alone does not establish causal validity.

### Two judgments about integration

Keep the HOST and PATHOGEN conclusions separate. Add **both** of the following judgments for each claim, including when the evidence is insufficient.

1. **Direct linkage.** Use the [2.0 reading rules](pilot-v2/protocol/READING.md) to identify the measurement–event comparison, design, timing, risk set and analysis. Show any individual estimate with uncertainty. Separate controlled symptoms from natural outcomes, and clinical measurements from measured experimental responses. Distinguish an association from a test of mediation.
2. **Triangulation.** Apply the [2.1 comparison rules](triangulation/README.md) across designs within or between arms. Identify at least two approaches to the same target with independent data and plausibly unrelated major biases. State how each bias might move the estimate and whether a common error could explain agreement. Check population, comparator, units, outcome, exposure duration and time at risk before comparing effects. Keep related questions, replication, dependence and lack of precision explicit.

Record the strongest contrary evidence. Remove each family and method in turn and repeat the assessment without proxies and disputed assumptions. Write the narrowest claim that survives. A convergence judgment cannot supply an unmeasured individual association, settle uncertain timing or establish mediation. Avoid a combined confidence score. The [six examples](triangulation/PILOT.md) illustrate the distinction using previously reviewed material.

**Clinical authority.** For an immunomodulator, check the [IDSA dashboard](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) for the exact agent and outcome. Record the dated judgment and qualifications, or explicitly record unchecked, inaccessible or outside scope. Keep the panel's assessment prominent and distinct from primary observations and the new interpretation. An unchecked card has no inferred rating. Trace shared citations and flag unresolved disagreements for clinical review. Do not treat the guidance as independent replication of the studies it cites. See the [IDSA source notes](SOURCE_REVIEW.md#idsa-is-the-expert-authority-for-covered-immunomodulators).

## What to record

Use a short written entry for the reader and an extraction record for every supporting observation. A single source may contribute to several observations. Keep each reported result intact even if it cuts against the proposed interpretation.

| Part of the record | Minimum information | Error prevented |
|---|---|---|
| Function and definition | Narrow capability, broader family, original wording, term mapping, direct readout or proxy, scope of the claim | Mistaking a cell or measurement for the entire function |
| Source and study family | Title, persistent identifier, study or trial ID, version, retrieval date, method of access, reuse terms to check, precise table, figure or paragraph, corrections, predecessor and overlapping reports | Treating the article, its registry and its reanalysis as three studies |
| Study design | Arm for this result, who assigned the treatment and stimulus, how infection occurred, sampling strategy, recruitment years and sites, actual control group, eligibility and exclusions | Confusing treatment randomization with random exposure to infection |
| People or specimens | Disease, immune status and evidence for it, age, relevant demographics, prior immunity, tissue and preparation, cell identity and state, biological unit, people eligible, assayed, analyzed and lost | Treating cells, swabs or records as people |
| Perturbation and exposure | Original intervention label, ingredient, class, background treatment, sequence of events, duration, concurrent prevention or replacement, timing of immune diagnosis | Treating an inherited disorder as identical to short-term therapy |
| Host measurement | Readout and biological layer, assay, unit, baseline or reference, transformation, limit of detection, time origin, replication, whether measured or inferred | Inferring protein activity from RNA, or cell counts from relative transcript abundance |
| Infection outcome | Syndrome, site, organism and identification method, case definition, detection schedule, incident or recurrent event, reactivation, severity, follow-up, competing events and censoring | Equating carriage with disease or a coded syndrome with a proven pathogen |
| Result | Original statement, contrast order, numerator, denominator and unit, effect scale, point and interval, precision or unavailable reason, covariates, multiplicity, analysis subset, planned or exploratory | Applying an estimate to the wrong risk set |
| Relationship | Same individuals, partial overlap, distinct populations or unknown, whether the measurement preceded the outcome, shared raw data, cited studies, shared analytic source, reason for or against comparison | Counting dependent evidence as replication |
| Claim and approach | Claim ID, target contrast, rival, result IDs, design, applicability, main sources of bias, expected direction or reason unknown | Combining answers to different questions |
| Triangulation | Pairwise fit, shared people and errors, predictions, precision, contradictory evidence, sensitivity to removing a family or method, conclusion and rationale | Treating parallel results or a second publication as independent support |
| Expert judgment | Organization, version or check date, agent and clinical scope, wording or permitted short label, direct or theoretical basis, citations, limitations and conflict status | Replacing expert guidance with a report count or converting it into a numerical incidence |
| Review | Extractor, second reading, unresolved disagreements, decision and rationale, review date, change history and reason for the next review | Silent promotion or overwrite |

Retain the original term whenever a mapping is approximate. Record whether the new term is exact, broader, narrower, related or unresolved. The [source review](SOURCE_REVIEW.md#what-to-standardize) suggests reference vocabularies. For a cell, function and clinical phenotype, see the [sample dictionary entries](EXAMPLES.md#sample-dictionary-entries). Do not include identifiable case narratives, patient-level sequences or clinical records in the published dictionary.

### Terms that merit their own entries

| Term | Working definition for this review | Neighboring concept to keep separate |
|---|---|---|
| Perturbation | An imposed stimulus, treatment or defined change in immune state, with timing and assignment recorded | The outcome subsequently measured |
| Immune response | A change from a stated baseline or comparison in an observed immune variable | A single post-exposure level without a reference |
| Immune function | A biological capability, such as antibody production or tissue repair | A molecular signature thought to reflect it |
| Clinical infection | An event meeting the source's clinical definition, with diagnostic certainty specified | Colonization, a test order or pathogen detection without symptoms |
| Documented acquisition | A new detection after a specified at-risk start under a stated surveillance scheme | Severe disease conditional on already being infected |
| Reactivation | An event classified by the study as renewed activity of a pre-existing infection | Incident acquisition, recurrence without documented mechanism or a new positive test alone |
| Correlate of risk | A marker associated with a later outcome in a defined population | A causal mediator, validated surrogate or individual decision threshold |
| Inborn error of immunity | Disorder classified with its clinical and, when available, genetic basis | Secondary dysfunction, an acquired phenocopy or an isolated gene label |
| Independent replication | A separate biological population addressing a compatible question without reuse of the original observations | Reanalysis, extra visits, additional assays or evidence synthesis |
| Triangulation | Comparing distinct approaches to the same claim whose main biases are plausibly unrelated | Repeating one approach, reporting two outcomes or combining two arms by default |

**Adaptive immunity.** Keep the donor and specimen context, tissue, time, repertoire type, bulk or single-cell basis, chain pairing status, repertoire definition, assay platform, evidence for antigen recognition and HLA context where reported. Clone expansion, experimentally measured binding, functional response and protection are four distinct observations. Tool output alone is insufficient for the next claim.

**Missingness needs an explanation.** Distinguish never assessed, assessed but unreported, below reporting threshold, below assay detection, unavailable under access terms, unresolved on review and zero events observed over a known denominator and interval. A nonsignificant result may be too imprecise to be informative. Preserve the interval. [Why two nonsignificant results do not establish absence](https://pubmed.ncbi.nlm.nih.gov/38739437/).

### A blank entry for manual review

The original [printable plan](../output/pdf/IKHIS-plan.pdf) includes short fillable sheets on pages 7 and 8. Supplement them with the [2.1 claim sheet](triangulation/REVIEW.md). Retain the [evidence record](#what-to-record) and the original wording for every additional result.

> **Question and terms** — Which function in which population and setting? Which arm did we read first? Which outcome and competing explanation did we specify in advance?
>
> **Host evidence** — Who or what was compared, in which tissue, when, and with what measured result and uncertainty?
>
> **Clinical evidence** — What immune alteration preceded the event? How was it detected, who was at risk, and what was the comparator?
>
> **Expert reading** — What does the dated IDSA card say for this exact pairing, if applicable? What is the source of the underlying judgment?
>
> **Direct linkage** — How did participants and time periods overlap? What was estimated for individuals, with what risk set and time order?
>
> **Triangulation** — Which independent methods tested this exact claim? What could bias each estimate, could one error explain both, and what changes when each source is removed?
>
> **Conclusion and limits** — What can be said in one sentence after each arm alone? Which sentence changed after reading both? What other explanation remains? What evidence would change the answer?
>
> **Audit trail** — Which paper locations, supporting datasets and independent reviews justify this wording? What is still pending? Who will check for updates, when and why?
>
> **Reverse lookup** — Which terms take a reader from an event back to the function and from a measurement to the event? If the function is unassigned, what evidence would justify linking it?

## Quality checks before a software decision

**Independent reading.** Calibrate on the first two [opening questions](FIRST_REVIEW.md). Review the remaining four independently before comparing interpretations. A later evaluation of reader performance uses new study families. Reconcile discrepancies against original reports and preserve disagreements that require a clinical or methodological adjudicator. Before comparing with IDSA, write down the primary study's finding. Then consult the relevant card and manuscript. The two readings can reveal differences in scope without claiming independent validation.

| Question | Main threats | Checks |
|---|---|---|
| Did the human preparation respond? | Donor imbalance, technical replication, composition, batch, baseline drift and multiple testing | Check paired or sham controls, unit of replication, assay-specific positive and negative controls and whether the reported uncertainty respects donors. [Single-cell benchmarking](https://pubmed.ncbi.nlm.nih.gov/35880426/) |
| Does the marker track later infection? | Selection into the assayed sample, variable timing, prior infection, differential testing and loss to follow-up | Inspect the risk set, prespecified time origin, missing data and precision. Use [QUIPS domains](https://pubmed.ncbi.nlm.nih.gov/23420236/) for prognostic studies. |
| What was the treatment comparison? | Randomization deviations, confounding by indication, switching, unequal follow-up and differential surveillance | Assess the specific result with [RoB 2](https://www.riskofbias.info/welcome/rob-2-0-tool) for randomized comparisons or an appropriate dated [ROBINS-I](https://www.riskofbias.info/welcome/robins-i-v2) version for nonrandomized intervention comparisons. A negative control needs a defensible bias model. [Negative controls in epidemiology](https://pubmed.ncbi.nlm.nih.gov/20335814/) |
| What does the registry describe? | Referral, survivorship, diagnostic delay, incomplete person-time, prophylaxis and replacement | Check diagnostic criteria and treatment era, report missing follow-up and avoid absolute population risk without a defensible denominator. |
| Does the interpretation hold across studies? | Overlapping cohorts, duplicate databases, prior knowledge reused to generate predictions, changes in case definition | Identify independent populations, repeat the reading without derivative reports and ask whether a conclusion changes when proxy outcomes are excluded. |

**Report evidence quality by dimension.** Give a short judgment on design, outcome validity, timing, precision, replication, applicability and dependence. Explain the limiting dimension. Use direct measurement, clinical association, expert assessment and proposed explanation as distinct statement types. A large study with an ambiguous endpoint remains ambiguous.

### A practical decision test

**Later evaluation.** The six pilot cases train the reviewers and test navigation. Use the following separate design to assess whether presenting both arms helps readers interpret evidence more accurately.

1. **Set aside cases in advance.** For a descriptive reader exercise, reserve 12 unseen questions from distinct study families if available. Include host-only records, clinical-only records, linked cohorts and tempting mismatches. Choose questions by design, blind to the direction of the result. If the evidence pool is smaller, report the available number and the missing designs. Twelve gives room for several distinct failure modes. It is not a power calculation.
2. **Create a reference reading.** A clinical and a methods reviewer independently read the source reports. Agree on defensible answers, including “insufficient information,” before either presentation is scored. Freeze the target claims, both integration judgments, source versions, overlap groups, major biases and rubric. Include, where available, an individual association with no corroboration, a treatment effect supported without a joint analysis, a shared source, a replication and a mismatch. Keep artificial controls separate.
3. **Compare equal evidence.** Counterbalance the two-arm entry and a publication-by-publication summary across readers and cases. Keep the sources, numbers, allowed time and questions identical. A reader should see only one format for a given case. Ask for the clinical endpoint, comparator, risk set, temporal order, independence, strongest defensible claim and exact supporting passage.
4. **Count mistakes as well as successes.** Separately score invented and missed individual links, false and missed convergence, and unsupported mediation. For each error show the number of eligible opportunities, readers, cases and uncertainty. Report unresolved answers, passage retrieval and time separately. Other critical errors include a wrong denominator, an invented drug-specific rating or a proxy presented as confirmed infection. Calibrate any later confirmatory sample at the study-family and reader levels.
5. **Use the results.** Require every published quantitative claim to trace to its source and every unresolved critical error to be corrected or withheld. If the paired format repeatedly leads readers to overinterpret, revise it and retest with fresh families. If it only improves navigation, describe a retrieval resource. If linked evidence is scarce, publish that finding and keep one-arm entries available. A small pilot can guide a software decision without supporting a superiority claim.

## Keeping it current

For each entry record an owner, review date, version, sources checked and changes since the previous reading. Revisit on an IDSA card or manuscript revision, a new IUIS classification, a correction or retraction, or a new independent cohort with a better endpoint. A scheduled quarterly literature check and an annual scope audit are proposals for NFB. Preserve earlier conclusions, the reason for an amendment and links to affected entries. No recurring process has been started.

## Optional vaccination study

Among people with inflammatory bowel disease or multiple sclerosis receiving immunomodulatory therapy, what association did investigators estimate between a measured antibody response after SARS-CoV-2 vaccination and subsequent laboratory-confirmed infection?

This is an optional example of a focused evidence review after the initial collection. It preserves the earlier study idea and its proposed search window. Update and document the cutoff before using it. It does not define eligibility for the rest of the atlas.

**What counts as the answer?** A published estimate for the marker, on its stated scale, in people at risk after measurement. Preserve the comparator, assay, time origin, uncertainty and adjustment set. A comparison of drugs with no marker in the model answers a different question. A model restricted to cases can inform timing among cases. It cannot directly estimate who develops an infection.

### Set the frame before reviewing outcomes

1. **Specify the population and clock.** Include original human cohorts with documented immunomodulatory treatment and vaccination. Require at least a post-vaccination antibody assessment or follow-up for infection. Reserve the association question for longitudinal studies. Propose reports first made public from 1 January 2020 through 23 December 2026, including online-first articles. Separate adult, pediatric and inseparable mixed populations. Preserve vaccine course, prior infection, calendar period, follow-up and whether treatment changed. Retain healthy comparators as comparators.
2. **Run two searches independently.** Start with the common population and vaccine terms below. Add the measurement terms in one search and the clinical terms in another. Search PubMed, Europe PMC and trial registrations. Supplement with references and citing papers, IDSA evidence tables, study acronyms and linked accession records. Adapt syntax by source, avoid language restrictions, document any translation or access failures, and update the upper date at the next review.
3. **Build families before counting.** Link publications, supplements, trials and deposits by trial identifier, recruiting centers, dates, inclusion criteria and participant descriptions. Record which participants and time windows are shared. A pooled paper linked to several trials is a report about those trials. Keep it separate if the individual populations cannot be disentangled. Treat uncertain overlap conservatively and show the sensitivity to separating uncertain families.
4. **Screen at two levels.** Include eligible cohorts even when they report only one arm. Classify each reported contrast within each cohort. Index case reports and selected series as descriptive signals outside the comparative denominator. Retain reviews, ineligible studies, inaccessible full texts and duplicate reports in a disposition log with reasons.
5. **Find the missing half.** For each family, look for companion papers, protocols, prespecified endpoints and registry results, including outcomes that never appeared in the article. Log the last search and distinguish absent measurement, unavailable result, threshold suppression and unresolved status. Do not require a positive result.

| Proposed search block | Concepts to combine with OR |
|---|---|
| Condition | inflammatory bowel disease, Crohn disease, ulcerative colitis, multiple sclerosis |
| Vaccination | COVID-19 vaccination, SARS-CoV-2 vaccine, COVID-19 booster |
| Host measurement | antibody, immunogenicity, serology, seroconversion, neutralization, neutralisation, humoral response |
| Clinical surveillance | breakthrough, incident infection, reinfection, COVID-19 outcome, hospitalization, hospitalisation, follow-up |

Combine condition AND vaccination AND either the host or clinical block, using subject headings and title/abstract terms. Assess immunomodulator exposure during screening because it can be absent from an abstract. Record the exact strings, engine and date, retrieval counts, deduplication, screening decisions and full-text exclusions before claiming completeness. The search blocks are proposals. Use [PRISMA-ScR](https://pubmed.ncbi.nlm.nih.gov/30178033/) for the evidence map and [PRISMA-S](https://pubmed.ncbi.nlm.nih.gov/33499930/) for reporting searches.

### Decide which question a result answers

| Result | Main analysis | Companion description |
|---|---|---|
| People at risk have measured pre-event antibodies and subsequent infection ascertainment | Extract the reported marker–infection association. Flag samples collected after follow-up began and inspect any delayed entry or landmark handling. | Record follow-up losses, detection and testing practices, competing events and protection against severe disease as separate outcomes. |
| Different exposure groups have antibody summaries and infection counts | Show group contrasts separately. | Never correlate group averages to make an individual-level claim. |
| The marker model includes only participants with infection | Exclude from the population risk question. | Describe the conditional timing or severity analysis and possible selection bias. |
| Infection recorded only as a symptom, billing code, sampling decision or unspecified adverse event | Exclude from the lab-confirmed endpoint. | Preserve the actual outcome. An administrative proxy may still be valuable for a different question. |
| Response-only or outcome-only cohort | Include in coverage. | State what would be needed to connect the arms. |
| Guideline, curated database, pooled review or model output | Trace to the underlying studies. | Keep the synthesis or prediction visible as such. |

Define the main follow-up origin as the first eligible immune measurement after the specified vaccine course, among those still at risk. Distinguish studies that start at vaccination and account for delayed assessment from those that do not. Preserve the authors' analysis even if it is ineligible for the main question. A new infection, reinfection, admission among all at risk and admission conditional on infection each need their own denominator.

**Could the marker have been defined at the time?** Require the same measurement rule for people who later become infected and those who do not. Record when specimens were collected, which visits entered the summary and which events had already occurred. Keep time-updated analyses separate and require each update to use only information already available. If membership of the analysis set, the effect scale or the time ordering is disputed, retain the exact source locations and label the comparison unresolved. The [two multiple sclerosis examples](EXAMPLES.md#two-multiple-sclerosis-studies-show-why-timing-matters) illustrate these checks.

For treatment-effect questions, write down the hypothetical comparison before interpreting the estimate. Prefer comparable indications, aligned treatment start and follow-up, new users and a credible active comparator where appropriate. Record prior disease activity, comorbidity, previous treatment, concurrent steroids, vaccination, prophylaxis, exposure opportunity, calendar era, care access, testing and informative loss. Separate pretreatment confounders from post-treatment variables that might mediate the effect. [New-user designs](https://pubmed.ncbi.nlm.nih.gov/39586646/) and [target trial principles](https://pubmed.ncbi.nlm.nih.gov/34090982/) explain why alignment matters.

### Report two results

Apply both [integration judgments](#two-judgments-about-integration) to the scientific findings. For a marker association, a study reporting only a treatment effect cannot serve as its second test. If treatment effects are also of interest, give that question a separate claim ID and consider all eligible designs, including studies with no marker. Keep the original coverage denominators.

**Scientific findings.** Tabulate the direction, magnitude, units and uncertainty of each eligible association. Separate binding from functional assays, exposure groups, sampling intervals and clinical endpoints. A hazard ratio per tenfold higher marker cannot be combined directly with a risk ratio for crossing a threshold. Report precise nulls, imprecision and discordance. Establish a meaningful equivalence margin for a particular endpoint before asserting equivalence. No pooled estimate or predictive model is planned for this optional review.

**Coverage findings.** Let H be the eligible cohort families with a host measurement and C those with a clinical outcome. Report H only, C only and both, with the union counted once. Within the intersection, distinguish shared cohorts, demonstrated individual linkage, valid temporal order and a reported full-risk-set association. Show the number reaching the last step over the union and over each starting set. List the reason for every loss. Count each family once per defined question, even when several outcomes are described. Unresolved records stay visible outside the verified counts. These fractions describe the dated search frame. They say nothing about the fraction of all human immune functions understood.

If no families answer the marker question, publish the evidence gaps and the two separate summaries. If compatible studies disagree, compare their definitions and possible biases before proposing a mechanism. If there are enough independent families to justify quantitative synthesis, write and register a new analysis plan before examining any held-out results.

[Working plan](PLAN.md) · [Blueprint](BLUEPRINT.md) · [Worked examples](EXAMPLES.md) · [Source review](SOURCE_REVIEW.md)
