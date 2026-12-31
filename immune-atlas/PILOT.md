# IKHIS · Six earlier research questions

**Research draft · 2026-12-31 · v0.10.0**

[Overview](README.md) · [Experiments](EXPERIMENTS.md) · [Cells](CELLS.md) · [Cytokines](CYTOKINES.md) · [Worked comparisons](SYNTHESIS.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Clinical outcomes](EVENTS.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · [Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Evidence review](VERIFICATION.md) · [Earlier records](INVENTORY.md) · [Six-question pilot](PILOT.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

The [triangulation pilot](../research/pilot-v3/results/RESULTS.md) compared three reports for each of six prespecified questions. Its F codes identify pilot questions and do not correspond to the atlas family numbers. These are links to current evidence, with no additional observations counted.

Fit concerns the pilot’s specific comparison. Linkage concerns whether the measurement and event could be related in the original analysis. Individual data may still lack clear timing or follow-up. An unpaired report can still answer a different atlas question. See the [pilot rules](../research/pilot-v3/protocol/READING.md), [earlier extractions](../research/pilot-v3/inputs/final/results.tsv) and [original linkage decisions](../research/pilot-v3/inputs/final/links.tsv).

## Pilot F01 · Passive antibody protection

In infants entering their first RSV season, does nirsevimab versus no infant RSV antibody reduce the chance of hospital admission for laboratory-confirmed RSV lower respiratory illness during that season?

<a id="f01a"></a>
### Pilot F01a · Hospital admission for RSV-associated lower respiratory tract infection

[Original PMID 38157500](https://pubmed.ncbi.nlm.nih.gov/38157500/) · Earlier access · abstract · Fit · yes · Unpaired

**Earlier decision** · The trial records treatment and hospitalizations without a measured infant antibody level.

**Current reading** · Keep first-season admissions separate from the smaller set of very severe cases and the second-season report. The assigned exposure was passive antibody.

[rsv-admissions](EVIDENCE.md#rsv-admissions) · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Infancy and the next season](ATLAS.md#infant-seasons)

<a id="f01b"></a>
### Pilot F01b · RSV-associated hospital admission in surveillance data

[Original PMID 41428480](https://pubmed.ncbi.nlm.nih.gov/41428480/) · Earlier access · abstract · Fit · yes · Unpaired

**Earlier decision** · Receipt and time since receipt do not measure antibody exposure. The earlier season supplies no measurements for this cohort.

**Current reading** · The surveillance comparison selects infants who were tested. Its effectiveness estimate uses a different sampling frame from a randomized admission risk.

[rsv-surveillance](EVIDENCE.md#rsv-surveillance) · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Infancy and the next season](ATLAS.md#infant-seasons)

<a id="f01c"></a>
### Pilot F01c · Hospitalization attributed to lower respiratory illness with RSV

[Original PMID 39998305](https://pubmed.ncbi.nlm.nih.gov/39998305/) · Earlier access · abstract · Fit · unclear · Unpaired

**Earlier decision** · The administrative comparisons do not report a measured antibody concentration.

**Current reading** · The record linkage analysis reports admissions in a matched national cohort. Its case identification differs from the trial’s requirement for a positive laboratory test.

[snds-rsv](EVIDENCE.md#snds-rsv) · [Infancy and the next season](ATLAS.md#infant-seasons)

## Pilot F02 · Neutrophil support

During adjuvant or neoadjuvant docetaxel plus cyclophosphamide for breast cancer, does primary G-CSF support versus no primary support reduce the proportion of patients with febrile neutropenia over the course?

<a id="f02a"></a>
### Pilot F02a · At least one episode of fever with neutropenia

[Original PMID 25576433](https://pubmed.ncbi.nlm.nih.gov/25576433/) · Earlier access · full · Fit · yes · Group comparison

**Earlier decision** · The arms report grade 4 neutropenia in 7/173 versus 173/173 and febrile neutropenia in 2/173 versus 119/173. No separate person-level analysis relates prior counts to events. A low count defines the syndrome.

**Current reading** · Compare the fever endpoint with the neutrophil result from the same trial. Treatment assignment links the two group summaries. Individual mediation was not tested.

[tc-febrile](EVIDENCE.md#tc-febrile) · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery) · [Counting fever during neutropenia](ATLAS.md#fever-comparators)

<a id="f02b"></a>
### Pilot F02b · Fever during neutropenia in a regimen subgroup

[Original PMID 31832822](https://pubmed.ncbi.nlm.nih.gov/31832822/) · Earlier access · abstract · Fit · unclear · Unpaired

**Earlier decision** · The report compares prophylaxis groups on a syndrome without an independent neutrophil measurement.

**Current reading** · The clinical series used two forms of support. Its separate admission measure describes patients who already developed fever.

[tc-hk-fever](EVIDENCE.md#tc-hk-fever) · [Counting fever during neutropenia](ATLAS.md#fever-comparators)

<a id="f02c"></a>
### Pilot F02c · Patients with a recorded episode by preventive care group

[Original PMID 26387577](https://pubmed.ncbi.nlm.nih.gov/26387577/) · Earlier access · abstract · Fit · yes · Unpaired

**Earlier decision** · The syndrome is recorded by treatment. The abstract gives no independent count outcome.

**Current reading** · The chart review compares recorded support strategies. Selection of patients for preventive care differs from random assignment in the trial.

[tc-charts](EVIDENCE.md#tc-charts) · [Counting fever during neutropenia](ATLAS.md#fever-comparators)

## Pilot F03 · Vaccine response under immunomodulation

In adults receiving methotrexate for inflammatory disease, is a temporary interruption around a COVID-19 booster versus continuation associated with higher spike-binding antibody levels two to eight weeks later?

<a id="f03a"></a>
### Pilot F03a · Antibody binding after a booster

[Original PMID 38267107](https://pubmed.ncbi.nlm.nih.gov/38267107/) · Earlier access · abstract · Fit · yes · Unpaired

**Earlier decision** · The reports compare titres by assignment and consider prior infection. They do not link these measurements to later documented infection.

**Current reading** · The final paper separates randomized groups from available specimens. The atlas also records infection surveillance from the same trial. There is no analysis here of illness by individual four-week titer.

[vroom-binding](EVIDENCE.md#vroom-binding) · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response)

<a id="f03b"></a>
### Pilot F03b · Serum neutralization after a third vaccination

[Original PMID 36216410](https://pubmed.ncbi.nlm.nih.gov/36216410/) · Earlier access · full · Fit · no · Unpaired

**Earlier decision** · The binding result concerns a primary series. No post-booster binding level is compared with later infection.

**Current reading** · Neutralization and retrospective reporting of treatment interruption differ from a randomized contrast of binding levels.

[berlin-activity](EVIDENCE.md#berlin-activity) · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response)

<a id="f03c"></a>
### Pilot F03c · Study-defined IgG seroconversion after primary vaccination

[Original PMID 35193873](https://pubmed.ncbi.nlm.nih.gov/35193873/) · Earlier access · abstract · Fit · no · Unpaired

**Earlier decision** · The immunogenicity comparison ends before the booster and supplies no corresponding clinical follow-up.

**Current reading** · Primary vaccination, a binding threshold and post-assignment exclusions distinguish this trial from the booster trial. The neutralization endpoint uses the same selected subset.

[rheum-conversion](EVIDENCE.md#rheum-conversion) · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response)

## Pilot F04 · Serologic follow-up during dialysis

In adults receiving maintenance dialysis after a primary COVID-19 vaccine series in 2021, are higher pre-event spike-binding antibodies associated with fewer subsequent documented breakthrough infections before Omicron predominance?

<a id="f04a"></a>
### Pilot F04a · Recorded COVID-19 in relation to the last antibody result before diagnosis

[Original PMID 34671782](https://pubmed.ncbi.nlm.nih.gov/34671782/) · Earlier access · full · Fit · yes · Individual data

**Earlier decision** · Lower titres went with higher odds. Samples preceded diagnosis by a median 21 days. At each case time controls were alive, receiving dialysis and still free of infection.

**Current reading** · The pilot used the preprint. The published analysis revisits the same 56 cases, separates the two lower antibody categories and changes adjustment. Keep the earlier odds ratio with the preprint.

[renal-care-matched](EVIDENCE.md#renal-care-matched) · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance)

<a id="f04b"></a>
### Pilot F04b · COVID-19 diagnoses by prior antibody category

[Original PMID 36462570](https://pubmed.ncbi.nlm.nih.gov/36462570/) · Earlier access · full · Fit · yes · Individual data

**Earlier decision** · Lower titres predicted more recorded infections. Eligible values were 7–45 days before diagnosis or the last undetectable measurement. Time at risk is reported, but repeated counts and the rule assigning noncase time to each level cannot be verified.

**Current reading** · The clinical record distinguishes a diagnosis from a severe composite. The event rate and the model comparison have different units.

[dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup)

<a id="f04c"></a>
### Pilot F04c · PCR detection by antibody category after vaccination

[Original PMID 36105885](https://pubmed.ncbi.nlm.nih.gov/36105885/) · Earlier access · full · Fit · unclear · Individual data

**Earlier decision** · The cohort included vaccinees who remained event-free. Observation could begin before sampling. The two highest groups had lower hazards, while the first adjusted comparison allowed effects in either direction.

**Current reading** · Repeated surveillance adds clinical context. The timing of individual blood samples relative to detection remains a limit on interpretation.

[imperial-levels](EVIDENCE.md#imperial-levels) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance)

## Pilot F05 · Seasonal vaccine protection in treated and untreated HIV

In adults living with HIV, does inactivated seasonal influenza vaccination versus placebo or no vaccination reduce symptomatic laboratory-confirmed influenza over one season?

<a id="f05a"></a>
### Pilot F05a · Doubling of hemagglutination inhibition titer from baseline

[Original PMID 21512577](https://pubmed.ncbi.nlm.nih.gov/21512577/) · Earlier access · full · Fit · no · Unpaired

**Earlier decision** · Only symptom reports are described by arm. Confirmed cases lack matching arm counts, the economic report models illness and the vitamin D report gives only response outcomes.

**Current reading** · The paper describes three active schedules. It reports six confirmed cases across schedules. The trial registration differs from the article on the comparison and enrollment.

[canada-hai](EVIDENCE.md#canada-hai) · [Influenza schedules and illness](ATLAS.md#influenza-comparators)

<a id="f05b"></a>
### Pilot F05b · Influenza illness by receipt of vaccine

[Original PMID 15905732](https://pubmed.ncbi.nlm.nih.gov/15905732/) · Earlier access · abstract · Fit · unclear · Unpaired

**Earlier decision** · Illness is reported by vaccination status but antibody response by baseline antibody and CD4 strata among vaccinees. The abstract gives neither matching group results nor an independent clinical confirmation method.

**Current reading** · The illness comparison uses observed vaccination status. The antibody results use baseline strata within vaccinees. Confirmation and follow-up details remain unclear.

[uptake-illness](EVIDENCE.md#uptake-illness) · [Influenza schedules and illness](ATLAS.md#influenza-comparators)

<a id="f05c"></a>
### Pilot F05c · Symptomatic influenza confirmed by the laboratory

[Original PMID 10498559](https://pubmed.ncbi.nlm.nih.gov/10498559/) · Earlier access · abstract · Fit · unclear · Unpaired

**Earlier decision** · Respiratory illness prompted viral testing. The abstract reports events by arm without antibody results or a person-level link.

**Current reading** · The paper reports zero confirmed cases in the vaccine arm. The atlas preserves the published efficacy interval. The pilot calculated a separate corrected estimate.

[clinic-influenza](EVIDENCE.md#clinic-influenza) · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv) · [Influenza schedules and illness](ATLAS.md#influenza-comparators)

## Pilot F06 · Cellular response after transplantation

In adult solid-organ transplant recipients near the end of antiviral prophylaxis, does a reactive commercial QuantiFERON-CMV result versus a nonreactive result predict fewer later clinical CMV disease events within the first year after transplant?

<a id="f06a"></a>
### Pilot F06a · Investigator-reported CMV disease after the week 28 assay

[Original PMID 41321121](https://pubmed.ncbi.nlm.nih.gov/41321121/) · Earlier access · full · Fit · yes · Individual data

**Earlier decision** · Among recipients still disease-free at week 28, disease occurred in 4/32 reactive and 66/377 nonreactive patients. The interval allows differences in either direction. Of 586 participants, 119 lacked week 28 results.

**Current reading** · Reactivity preceded the later disease assessment. Retain the indeterminate group and distinguish investigator reports from committee-confirmed events.

[cmv-disease](EVIDENCE.md#cmv-disease) · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs) · [Cell response and later disease](ATLAS.md#transplant-response) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

<a id="f06b"></a>
### Pilot F06b · Reported CMV disease under a biopsy or blood antigen criterion

[Original PMID 37988247](https://pubmed.ncbi.nlm.nih.gov/37988247/) · Earlier access · abstract · Fit · no · Individual data

**Earlier decision** · Day 90 reactivity was associated with the broader reported endpoint (P=0.027). No direction, ordering of cases, clinical-only analysis or risk set at testing is given.

**Current reading** · A blood antigen criterion alone could satisfy this outcome. The abstract gives no order of test and event, no contrast direction and no clinical-only estimate.

[lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)

<a id="f06c"></a>
### Pilot F06c · CMV infection in the transplanted lung

[Original PMID 30247316](https://pubmed.ncbi.nlm.nih.gov/30247316/) · Earlier access · abstract · Fit · no · Unpaired

**Earlier decision** · Among recipients who stopped prophylaxis at five months, fewer reactive patients developed viraemia. Neither report gives the clinical disease comparison.

**Current reading** · The allocation concerned a prevention strategy. The trial and its 32-person substudy distinguish blood and lung detection. Neither supplies the prespecified comparison of clinical disease.

[lung-strategy](EVIDENCE.md#lung-strategy) · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)
