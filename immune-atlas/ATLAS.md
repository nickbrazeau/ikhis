# IKHIS · Human immune atlas

**Research draft · 2026-12-27 · v0.2.0**

[Overview](README.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Dictionary](DICTIONARY.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

45 questions across 12 families · 170 observations · 104 source records · 407 terms

Read each question from either side. **HOST** covers defined perturbations in people, tissues and cells. **PATHOGEN** covers clinical events during altered immunity, including detection, progression and recovery. Supporting context stays separate. Follow the measurement links to study limits and primary sources.

Of the 104 source records, 56 rely on abstracts alone. Shared study populations and repeat observations cannot count as independent replications.

| Function | Questions |
|---|---|
| F01 · Renewal | [Circulating neutrophils](#neutrophil-supply) · [Cell turnover](#cell-turnover) · [CD4 recovery and clinical benefit](#cd4-restoration) · [Marrow release and circulating supply](#marrow-release) · [Supply during chemotherapy](#chemotherapy-recovery) · [New T cells in infancy](#infant-reconstitution) |
| F02 · Interfaces | [Skin permeability](#skin-barrier) · [Airway clearance](#airway-clearance) · [Intestinal injury during treatment](#gut-injury) · [Ciliary transport](#ciliary-transport) · [Carriage and clinical disease](#skin-carriage) · [Antibodies at a mucosal surface](#surface-antibodies) |
| F03 · Sensing | [Sensing a change in temperature](#cold-sensing) · [Blood responses in critical illness](#blood-responsiveness) · [Responses after tissue injury](#surgery-response) · [Urate and sterile inflammation](#urate-form) · [Inherited inflammatory flares](#periodic-fevers) · [Early signals after vaccination](#adjuvant-response) |
| F04 · Coordination | [Early inflammatory signals](#early-signals) · [Recruitment into tissue](#cell-recruitment) · [Cell-specific signal reception](#interferon-response) · [Local signals and cell arrival](#local-signals) · [Lymphocytes in circulation](#circulating-lymphocytes) · [Rapid shifts in blood cells](#short-redistribution) · [Persistence in skin](#resident-cells) · [Immune cells in the colon](#gut-trafficking) |
| F05 · Presentation | [Antigen display and recognition](#antigen-display) · [Responses to oral and injected antigens](#gut-vaccines) |
| F06 · Selection | [Selection in a lymph node](#b-cell-selection) |
| F07 · Extracellular clearance | [Removal of dying cells](#clearing-debris) · [Immune complex handling](#complex-clearance) |
| F08 · Cellular control | [Natural killer cell recovery](#nk-recovery) · [Cell response and later disease](#transplant-response) |
| F09 · Antibody function | [Replacement antibodies](#replacement) · [Responses in antibody deficiency](#antibody-response) · [Antibody responses during therapy](#treatment-antibodies) · [Passive antibody in infancy](#infant-antibody) |
| F10 · Memory | [Recall after transplantation](#zoster-recall) · [Persistence in blood](#b-cell-memory) · [Vaccination in adults living with HIV](#influenza-hiv) |
| F11 · Regulation | [Intestinal inflammation](#gut-regulation) · [Control of inflammatory flares](#fever-control) · [Inflammation during preventive care](#inflammation-followup) |
| F12 · Recovery | [Wound repair](#wound-repair) · [Recovery after illness](#clinical-recovery) |

## How the observations connect

- **Individual follow-up** — A test in a person precedes that person’s clinical follow-up. Selection and confounding can still affect the association.
- **Shared trial** — At least one trial contributed both a measurement and clinical events. The groups and follow-up periods may differ.
- **Separate studies** — Different studies address related questions. No identity of individual participants is assumed.
- **Related observations** — A shared topic motivates a comparison. The settings or outcomes differ too much for a combined estimate.
- **HOST only** — The collection has a human experiment for this question and no corresponding clinical record.
- **Clinical only** — The collection has clinical follow-up for this question and no corresponding host experiment.
- **Shared cohort** — At least one cohort measured a response to a defined intervention and observed clinical events. Treatment choice, timing and subgroup selection can differ.

<a id="f01"></a>
## F01 · Renewal

**Supply and maintain immune cells**

Keep distinct — cell production, survival, movement and measured abundance.

<a id="neutrophil-supply"></a>
### Circulating neutrophils

**Does a higher neutrophil count tell us how often people become ill?**

**HOST** — In severe chronic neutropenia, immediate filgrastim raised the circulating neutrophil count relative to observation. A separate study measured how well the cells moved.

Evidence · [Median blood neutrophil count](EVIDENCE.md#p01-h2) · [Directed cell migration](EVIDENCE.md#p01-h6)

**PATHOGEN** — The same randomized trial recorded fewer infection-related events with filgrastim. Its definition included fever. A longer registry study asked about death from sepsis in congenital disease.

Evidence · [Median monthly infection-related events](EVIDENCE.md#p01-p1) · [Sepsis death by response subgroup](EVIDENCE.md#p01-p6)

**Shared trial** — Randomization links the treatment to changes in both the blood count and the burden of illness. The migration assay asks whether the recovered cells can perform a particular task.

**Limits** — The trial did not isolate how much of the clinical difference was explained by the count. The later registry grouped people by treatment response, which can also reflect disease severity.

Dictionary · [Maintain the supply of circulating neutrophils](DICTIONARY.md#fn.maintain-neutrophil-supply) · [Neutrophil](DICTIONARY.md#cell.neutrophil) · [Blood absolute neutrophil count](DICTIONARY.md#hm.absolute-neutrophil-count)

Related questions · [Recruitment into tissue](#cell-recruitment) · [Cell turnover](#cell-turnover)

<a id="cell-turnover"></a>
### Cell turnover

**How long do cells stay in the circulation?**

**HOST** — Human tracer studies produced different estimates for neutrophil turnover. One reported a 5.4-day average lifespan. A later analysis estimated a half-life of about 19 hours. Another study recorded the order in which monocyte subsets returned after inflammation.

Evidence · [Mean time in circulation](EVIDENCE.md#turnover-mean) · [Blood neutrophil half-life](EVIDENCE.md#turnover-half) · [Order of monocyte return after a temporary fall](EVIDENCE.md#monocyte-return) · [Disappearance and estimated replacement of circulating neutrophils](EVIDENCE.md#lad2-kinetics) · [Neutrophil recruitment into a skin test site](EVIDENCE.md#lad2-skin)

**PATHOGEN** — No clinical follow-up in this entry links a measured residence time to subsequent illness.

**HOST only** — An isotope label provides a time signal. Estimating a lifespan requires assumptions about the size of the precursor pool and the delay before cells enter blood.

**Limits** — Mean lifespan and half-life are different quantities. Part of the later work reanalyzed earlier data. The monocyte study concerns another cell lineage and a response to perturbation.

Dictionary · [Cell turnover](DICTIONARY.md#read.turnover) · [Neutrophil](DICTIONARY.md#cell.neutrophil) · [Monocyte](DICTIONARY.md#cell.monocyte) · [Peripheral blood](DICTIONARY.md#site.blood)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [Recruitment into tissue](#cell-recruitment)

<a id="cd4-restoration"></a>
### CD4 recovery and clinical benefit

**Does increasing the number of CD4 cells necessarily improve clinical outcomes?**

**HOST** — Two randomized trials increased circulating CD4 counts with interleukin-2 alongside antiretroviral therapy. The average differences were 53 cells/µL in SILCAAT and 159 cells/µL in ESPRIT.

Evidence · [Average CD4 count difference in SILCAAT](EVIDENCE.md#silcaat-cd4) · [Average CD4 count difference in ESPRIT](EVIDENCE.md#esprit-cd4)

**PATHOGEN** — Neither trial established a reduction in the primary outcome of opportunistic disease or death. The hazard ratios were 0.91 and 0.94. The separate illness results were also imprecise.

Evidence · [Opportunistic disease or death in SILCAAT](EVIDENCE.md#silcaat-events) · [Opportunistic disease alone in SILCAAT](EVIDENCE.md#silcaat-illness) · [Opportunistic disease or death in ESPRIT](EVIDENCE.md#esprit-events) · [Opportunistic disease alone in ESPRIT](EVIDENCE.md#esprit-illness)

**Shared trial** — A count can describe prognosis and still fail to predict the clinical effect of an intervention that raises it. These two trial populations appear together in one publication.

**Limits** — The treatment could change cell composition, function or other clinical processes alongside the count. The study does not settle whether CD4 recovery by a different route has the same consequences.

Dictionary · [Rebuild a lymphocyte population](DICTIONARY.md#fn.rebuild-lymphocytes) · [CD4 T cell](DICTIONARY.md#cell.cd4) · [Absolute CD4 T-cell count](DICTIONARY.md#read.cd4) · [Established HIV infection](DICTIONARY.md#state.hiv) · [Interleukin-2 as a treatment](DICTIONARY.md#drug.il2) · [Opportunistic disease](DICTIONARY.md#event.oi)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [New T cells in infancy](#infant-reconstitution) · [Vaccination in adults living with HIV](#influenza-hiv)

<a id="marrow-release"></a>
### Marrow release and circulating supply

**Does spending more time above a blood-count threshold translate into less illness?**

**HOST** — In WHIM syndrome, treatment increased the time that both neutrophil and lymphocyte counts exceeded study thresholds. These are repeated measures of circulating availability.

Evidence · [Daily time above the neutrophil threshold](EVIDENCE.md#whim-count) · [Daily time above the lymphocyte threshold](EVIDENCE.md#whim-lymph)

**PATHOGEN** — The same trial reported fewer annualized infection episodes. Its total infection score had an interval spanning no difference.

Evidence · [Annualized infection rate](EVIDENCE.md#whim-episodes) · [Total infection score](EVIDENCE.md#whim-score)

**Shared trial** — Cell availability can change through movement out of marrow. Comparing a rate with a severity-weighted score also shows how the definition of illness changes the answer.

**Limits** — Both cell counts changed, so the trial cannot assign any clinical effect to either one alone. The secondary infection comparisons were nominal after an earlier test failed in the prespecified sequence.

Dictionary · [Release cells from marrow](DICTIONARY.md#fn.release-marrow) · [Time above a cell-count threshold](DICTIONARY.md#read.time-threshold) · [WHIM syndrome](DICTIONARY.md#is.whim-syndrome) · [Mavorixafor (CXCR4 antagonist)](DICTIONARY.md#pt.mavorixafor)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [Recruitment into tissue](#cell-recruitment)

<a id="chemotherapy-recovery"></a>
### Supply during chemotherapy

**How much of a clinical endpoint is already defined by the blood count?**

**HOST** — In a breast cancer trial, seven people receiving pegfilgrastim and all 173 receiving placebo developed severe neutropenia at least once.

Evidence · [At least one grade 4 neutropenia episode](EVIDENCE.md#tc-grade4)

**PATHOGEN** — The trial also recorded fewer people with fever during neutropenia and fewer related hospital admissions. It did not require identification of an organism.

Evidence · [At least one episode of fever with neutropenia](EVIDENCE.md#tc-febrile) · [Admission associated with febrile neutropenia](EVIDENCE.md#tc-admit)

**Shared trial** — The clinical definition includes the laboratory measurement. Preventing a low count can therefore change the number who meet the syndrome definition even if the frequency of fever alone is unknown.

**Limits** — The comparison applies to one regimen, case definition and analysis population. The three outcomes share patients. They cannot be counted as three replications.

Dictionary · [Maintain the supply of circulating neutrophils](DICTIONARY.md#fn.maintain-neutrophil-supply) · [Solid tumour on chemotherapy](DICTIONARY.md#is.solid-tumour-on-chemotherapy) · [Febrile neutropenia](DICTIONARY.md#event.fn) · [Pegfilgrastim](DICTIONARY.md#drug.pegfilgrastim)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [CD4 recovery and clinical benefit](#cd4-restoration)

<a id="infant-reconstitution"></a>
### New T cells in infancy

**How do newborn screening, graft recovery and survival differ?**

**HOST** — A California screening program identified 50 infants with severe combined immunodeficiency. In a separate transplant cohort, investigators measured both how many T cells returned and how broad a receptor repertoire they carried.

Evidence · [CD4 recovery following transplantation](EVIDENCE.md#scid-rebuild)

**PATHOGEN** — Children without active infection at transplantation had better two-year survival than children undergoing transplantation with an infection. This comparison begins before the recovery measurements.

Evidence · [Survival according to infection status at transplantation](EVIDENCE.md#scid-survival)

Supporting context · [Identification of severe combined immunodeficiency at birth](EVIDENCE.md#trec-screen) · [Receptor repertoire breadth and survival without repeat transplant](EVIDENCE.md#scid-diversity)

**Shared cohort** — Screening detects a production signal at birth. Count and receptor breadth describe different aspects of reconstitution. The clinical comparison illustrates how illness before treatment can shape the later population.

**Limits** — A later count cannot explain who was infected at transplant. The two cohorts may overlap, and treatment assignment in the recovery analysis was observational. The shared evidence here comes from one transplant cohort.

Dictionary · [Maintain a diverse repertoire](DICTIONARY.md#fn.maintain-repertoire) · [Rebuild a lymphocyte population](DICTIONARY.md#fn.rebuild-lymphocytes) · [T-cell receptor excision circles](DICTIONARY.md#read.trec) · [Severe combined immunodeficiency](DICTIONARY.md#state.scid) · [Receptor repertoire breadth](DICTIONARY.md#read.repertoire)

Related questions · [CD4 recovery and clinical benefit](#cd4-restoration) · [Cell response and later disease](#transplant-response)


<a id="f02"></a>
## F02 · Interfaces

**Maintain physical and chemical barriers**

Keep distinct — physical integrity, local secretions, colonization and disease.

<a id="skin-barrier"></a>
### Skin permeability

**Does less water loss through skin explain fewer skin infections?**

**HOST** — In atopic dermatitis, lesional skin lost less water with dupilumab than with placebo at day 42. The estimated difference was −7.99 g/m²/h. Differences varied across visits.

Evidence · [Lesional transepidermal water loss](EVIDENCE.md#p03-h1)

**PATHOGEN** — The same trial listed two people with boils, both in the placebo-first group. A separate pooled analysis found a lower rate of adjudicated non-herpetic skin infection with dupilumab.

Evidence · [Participants with a furuncle](EVIDENCE.md#p03-p8) · [At least one adjudicated non-herpetic skin infection](EVIDENCE.md#p03-p3)

**Shared trial** — Water loss measures one property of the skin barrier. The pooled trials give a clearer estimate of clinical events than the individual trial’s adverse event list.

**Limits** — Exact dates of the boils are unavailable and follow-up included open treatment. Improvement in the underlying dermatitis could affect both measurements. The pooled result cannot identify water loss as the explanation.

Dictionary · [Maintain the skin barrier](DICTIONARY.md#fn.maintain-skin-barrier) · [Skin](DICTIONARY.md#site.skin) · [Basal transepidermal water loss](DICTIONARY.md#hm.tewl-basal)

Related questions · [Wound repair](#wound-repair) · [Recruitment into tissue](#cell-recruitment) · [Carriage and clinical disease](#skin-carriage)

<a id="airway-clearance"></a>
### Airway clearance

**How do mucus transport, a positive swab and a respiratory flare differ?**

**HOST** — In a small randomized cystic fibrosis study, one-hour mucus clearance was 14% versus 7% under two pretreatments. Both groups received hypertonic saline.

Evidence · [One-hour mucus clearance](EVIDENCE.md#airway-transport)

**PATHOGEN** — A separate study found respiratory viruses in 86 of 193 routine samples from 19 young children. A longer trial in older participants counted pulmonary exacerbations, with a different comparator.

Evidence · [Respiratory viral detection on routine sampling](EVIDENCE.md#airway-swabs)

Supporting context · [Proportion free of pulmonary exacerbation](EVIDENCE.md#airway-flare)

**Separate studies** — The transport assay measures movement along an airway surface. Repeated swabs reveal detection, while flare criteria capture a change in clinical condition.

**Limits** — The designs differ in age, comparison and time. A positive sample can occur without symptoms. A flare may have several causes. Cystic fibrosis is included here for its inherited barrier physiology.

Dictionary · [Mucus clearance](DICTIONARY.md#read.mucus) · [Respiratory tract](DICTIONARY.md#site.airway) · [Cystic fibrosis](DICTIONARY.md#state.cf) · [Laboratory detection](DICTIONARY.md#read.detection) · [Respiratory exacerbation](DICTIONARY.md#event.exacerbation)

Related questions · [Responses in antibody deficiency](#antibody-response) · [Recovery after illness](#clinical-recovery) · [Ciliary transport](#ciliary-transport) · [Antibodies at a mucosal surface](#surface-antibodies)

<a id="gut-injury"></a>
### Intestinal injury during treatment

**Does a marker of intestinal injury explain bloodstream infections after treatment?**

**HOST** — After intensive conditioning, plasma citrulline fell and then partly recovered. The marker reflects one aspect of small intestinal epithelial function.

Evidence · [Citrulline trajectory during intensive treatment](EVIDENCE.md#gut-citrulline)

**PATHOGEN** — In the same small cohort, ten of 20 people with fever had bacteremia. A larger study counted events by catheter episode and separately classified infections associated with mucosal injury.

Evidence · [Bacteremia during fever after conditioning](EVIDENCE.md#gut-bloodstream) · [Laboratory-confirmed bloodstream infection by episode](EVIDENCE.md#bsi-class)

Supporting context · [Regimen-level correlation with bloodstream infection](EVIDENCE.md#bsi-duration)

**Shared cohort** — Both reports connect an epithelial marker with clinical illness. One compares people around the time of fever. The other also compares average patterns across treatment regimens.

**Limits** — These studies cannot distinguish barrier injury from other consequences of treatment, prove the route of infection or establish a prospective threshold. Patients and investigators may overlap across reports.

Dictionary · [Maintain the intestinal barrier](DICTIONARY.md#fn.maintain-intestinal-barrier) · [Plasma citrulline](DICTIONARY.md#read.citrulline) · [Small intestinal absorptive epithelium](DICTIONARY.md#site.enterocyte) · [Bloodstream infection](DICTIONARY.md#event.bsi)

Related questions · [Intestinal inflammation](#gut-regulation) · [Supply during chemotherapy](#chemotherapy-recovery)

<a id="ciliary-transport"></a>
### Ciliary transport

**How do abnormal transport and recurrent respiratory symptoms relate?**

**HOST** — A tracer test classified transport in 239 people referred for suspected ciliary disease. A quarter had a result suggesting dysfunction, and about a tenth had an inconclusive result.

Evidence · [Pulmonary clearance findings during a diagnostic tracer test](EVIDENCE.md#cilia-function)

**PATHOGEN** — A separate trial in confirmed primary ciliary dyskinesia measured the frequency of respiratory exacerbations. The treatment groups had different rates over six months.

Evidence · [Respiratory exacerbations in confirmed ciliary disease](EVIDENCE.md#cilia-exacerbations)

**Separate studies** — The first study evaluates a physical function in a diagnostic population. The trial shows that illness frequency can change even when the underlying inherited disorder remains.

**Limits** — A referral does not establish a diagnosis. The trial did not establish that transport improved or that the frequency of flares measured the number of new infections.

Dictionary · [Move material along a surface](DICTIONARY.md#fn.clear-surfaces) · [Primary ciliary dyskinesia](DICTIONARY.md#state.pcd) · [Motile airway cilia](DICTIONARY.md#site.cilia) · [Mucus clearance](DICTIONARY.md#read.mucus) · [Respiratory exacerbation](DICTIONARY.md#event.exacerbation)

Related questions · [Airway clearance](#airway-clearance) · [Responses in antibody deficiency](#antibody-response)

<a id="skin-carriage"></a>
### Carriage and clinical disease

**Does a skin swab count as a skin infection?**

**HOST** — The surface organism was detected in all participants in one dermatitis report. The study measured a change in abundance at day 28. That result measures the skin surface.

Evidence · [Surface Staphylococcus aureus abundance](EVIDENCE.md#dermatitis-burden)

**PATHOGEN** — The same trial listed boils as adverse events. In a separate preschool trial, 10 vs 19 children had adjudicated non-herpetic skin infections. The estimate for all infections was less conclusive.

Evidence · [Participants with a furuncle](EVIDENCE.md#p03-p8) · [Children with a non-herpetic skin infection](EVIDENCE.md#child-skin-infections) · [Children with treatment-emergent infections of any type](EVIDENCE.md#child-all-infections) · [At least one adjudicated non-herpetic skin infection](EVIDENCE.md#p03-p3)

Supporting context · [Presence of S. aureus on skin at enrollment](EVIDENCE.md#dermatitis-carriage)

**Shared trial** — Colonization, a change in quantity, a coded boil and a clinically assessed skin infection have distinct meanings. An analysis of all infections can obscure a specific clinical pattern.

**Limits** — Individual swab values were not paired here with later diagnoses. Disease control and concomitant skin care could influence both endpoints. Different ages and follow-up periods limit direct comparisons.

Dictionary · [Maintain the skin barrier](DICTIONARY.md#fn.maintain-skin-barrier) · [Skin](DICTIONARY.md#site.skin) · [Staphylococcus aureus](DICTIONARY.md#og.staphylococcus-aureus) · [Colonization or carriage](DICTIONARY.md#ev.colonization-or-carriage) · [Adjudicated skin infection](DICTIONARY.md#ev.skin-infection-adjudicated)

Related questions · [Skin permeability](#skin-barrier) · [Recruitment into tissue](#cell-recruitment)

<a id="surface-antibodies"></a>
### Antibodies at a mucosal surface

**What can a local antibody tell us about later detection?**

**HOST** — Salivary IgA changed after vaccination in Japan. A separate Swedish cohort measured mucosal antibodies at enrollment after three doses and before repeated screening.

Evidence · [Salivary IgA binding the whole spike protein](EVIDENCE.md#saliva-iga) · [Mucosal antibody after vaccination](EVIDENCE.md#community-iga)

**PATHOGEN** — In Sweden, the upper quarter of mucosal IgA had a lower subsequent rate of PCR detection. A serum IgG analysis from the same program had the same point estimate but a different interval.

Evidence · [Subsequent PCR detection by baseline mucosal IgA](EVIDENCE.md#community-followup) · [PCR detection by baseline serum IgG](EVIDENCE.md#community-serum)

**Individual follow-up** — The Swedish measurements precede the outcome in the same individuals. The Japanese series helps interpret sampling time. A binding measurement can depend on both the chosen antigen and prior exposure.

**Limits** — The analyses do not establish a protective cutoff, distinguish every source of mucosal antibody or show that raising the measured concentration prevents illness. Prior infection is an important alternative explanation.

Dictionary · [Provide antibody at a mucosal surface](DICTIONARY.md#fn.local-antibody) · [Saliva](DICTIONARY.md#site.saliva) · [Respiratory tract](DICTIONARY.md#site.airway) · [Immunoglobulin A](DICTIONARY.md#mol.iga) · [Immunoglobulin G](DICTIONARY.md#mol.igg) · [Laboratory detection](DICTIONARY.md#read.detection)

Related questions · [Airway clearance](#airway-clearance) · [Responses in antibody deficiency](#antibody-response)


<a id="f03"></a>
## F03 · Sensing

**Detect changes in the tissue environment**

Keep distinct — presence of a sensor, evidence of recognition and the downstream response.

<a id="cold-sensing"></a>
### Sensing a change in temperature

**Can an environmental change produce an inflammatory signal without infection?**

**HOST** — After cold exposure, people with familial cold autoinflammatory syndrome developed rash, fever and joint pain. Skin and blood gave different IL-1 signals. A separate monocyte assay distinguished early protein release from transcription.

Evidence · [Onset of symptoms after cold exposure](EVIDENCE.md#cold-symptoms) · [Interleukin-1 signal across compartments](EVIDENCE.md#cold-sites) · [Early release of interleukin-1β](EVIDENCE.md#cold-secretion)

**PATHOGEN** — A broader treatment cohort with cryopyrin-associated periodic syndromes recorded infection adverse events during follow-up. It did not classify those events by an individual cold response.

Evidence · [Infection adverse events](EVIDENCE.md#caps-followup)

**Related observations** — The challenge gives a concrete example of fever following a noninfectious trigger. It also shows why the compartment and type of cytokine measurement matter.

**Limits** — The clinical series spans several phenotypes and has no untreated comparison. It cannot tell whether the cold response predicts infection. The cell study measures a downstream response to the stimulus.

Dictionary · [Familial cold autoinflammatory syndrome](DICTIONARY.md#state.fcas) · [Cryopyrin-associated periodic syndromes](DICTIONARY.md#state.caps) · [Interleukin-1](DICTIONARY.md#mol.il1) · [Interleukin-1β](DICTIONARY.md#mol.il1b) · [Monocyte](DICTIONARY.md#cell.monocyte)

Related questions · [Control of inflammatory flares](#fever-control) · [Early inflammatory signals](#early-signals)

<a id="blood-responsiveness"></a>
### Blood responses in critical illness

**Can an early test of blood cell responsiveness distinguish patients who develop a second infection?**

**HOST** — Blood from critically ill patients released less cytokine than blood from healthy controls. Within two sick cohorts, early output showed little separation by subsequent infection.

Evidence · [TNF-α released by blood cells following a microbial signal](EVIDENCE.md#sepsis-output) · [Stimulated production of TNF-α, IL-1β and IL-6](EVIDENCE.md#icu-output)

**PATHOGEN** — One cohort required a new antibiotic course. The other reported infections acquired during intensive care. Each linked early samples to follow-up.

Evidence · [Physician-diagnosed infection requiring a new antibiotic course lasting at least five days](EVIDENCE.md#sepsis-secondary) · [Acquisition of an infection during intensive care](EVIDENCE.md#icu-secondary)

Supporting context · [Monocyte HLA-DR abundance at the first sample](EVIDENCE.md#sepsis-dr) · [Change in monocyte HLA-DR from the first to the second visit](EVIDENCE.md#sepsis-dr-change)

**Individual follow-up** — A comparison with healthy controls and a comparison among people in intensive care ask different questions. The second bears directly on discrimination.

**Limits** — Few events, uneven sampling and overlapping follow-up limit interpretation of serial changes. Neither study establishes equivalence or a diagnostic threshold.

Dictionary · [Respond to a microbial signal](DICTIONARY.md#fn.sense-microbial) · [Stimulated cytokine output](DICTIONARY.md#read.challenge-output) · [Critical illness](DICTIONARY.md#state.icu) · [Secondary infection during acute care](DICTIONARY.md#event.secondary) · [HLA-DR](DICTIONARY.md#mol.hladr)

Related questions · [Early inflammatory signals](#early-signals) · [Antigen display and recognition](#antigen-display)

<a id="surgery-response"></a>
### Responses after tissue injury

**Do circulating cells change in parallel after lung surgery?**

**HOST** — Over two days stimulated monocyte TNF output rose while neutrophil particle uptake fell slightly. The assays sample different cells and activities.

Evidence · [Stimulated monocyte TNF release normalized to protein content](EVIDENCE.md#resection-tnf) · [Share of tested neutrophils ingesting at least two particles](EVIDENCE.md#resection-uptake) · [Stimulated monocyte IL-6 release normalized to protein by later pneumonia status](EVIDENCE.md#resection-il6)

**PATHOGEN** — The study compared early responses with pneumonia criteria at 72 hours. Stimulated IL-6 was higher in the group that met the definition.

Evidence · [New radiographic infiltrates together with at least two ancillary clinical, laboratory or culture findings](EVIDENCE.md#resection-pneumonia)

**Individual follow-up** — A single label such as immune suppression obscures the different directions of change even in the same surgical cohort.

**Limits** — The comparisons cannot separate tissue damage from other effects of surgery or incipient illness. The clinical definition also captures some noninfectious inflammation.

Dictionary · [Respond to a sterile tissue signal](DICTIONARY.md#fn.sense-injury) · [Respond to a microbial signal](DICTIONARY.md#fn.sense-microbial) · [Engulfment of apoptotic material](DICTIONARY.md#read.uptake) · [Pneumonia](DICTIONARY.md#og.pneumonia)

Related questions · [Blood responses in critical illness](#blood-responsiveness) · [Removal of dying cells](#clearing-debris) · [Wound repair](#wound-repair)

<a id="urate-form"></a>
### Urate and sterile inflammation

**Does the response to urate depend on its physical form and on the history of the cells?**

**HOST** — Whole blood responded to crystals. Studies of prior exposure to soluble urate disagree about a later response. A trial of downstream IL-1β blockade recorded fewer people with a flare than the active comparator.

Evidence · [Release of inflammatory proteins according to the physical state of urate](EVIDENCE.md#urate-protein) · [Cytokine output on subsequent stimulation](EVIDENCE.md#urate-history) · [IL-1β release and inflammasome measurements](EVIDENCE.md#urate-monocytes) · [Participants reporting at least one new gout flare](EVIDENCE.md#gout-recurrence)

**PATHOGEN** — The gout trial also recorded infectious adverse events over a longer interval. Participants in the cell experiments were separate.

Evidence · [Participants with at least one infectious adverse event](EVIDENCE.md#gout-infection)

**Shared trial** — The cell studies distinguish the immediate stimulus from a change in responsiveness. The clinical study tests inflammation downstream of recognition.

**Limits** — Neither the flare comparison nor infection reporting settles the discordance over soluble urate. Cell preparation, exposure history and which protein was measured differ.

Dictionary · [Respond to a sterile tissue signal](DICTIONARY.md#fn.sense-injury) · [Urate](DICTIONARY.md#mol.urate) · [Gout](DICTIONARY.md#state.gout) · [Inflammasome](DICTIONARY.md#mol.inflammasome) · [Interleukin-1β](DICTIONARY.md#mol.il1b)

Related questions · [Sensing a change in temperature](#cold-sensing) · [Control of inflammatory flares](#fever-control)

<a id="periodic-fevers"></a>
### Inherited inflammatory flares

**How does control of recurrent fever differ from the occurrence of infection during treatment?**

**HOST** — Three genetically defined groups had higher complete-response proportions with IL-1β blockade than with placebo. The endpoint combined clinical control, a protein measurement and time without another flare.

Evidence · [Resolution of the initial flare without a new flare during the randomized period](EVIDENCE.md#fmf-control) · [Resolution of the initial flare without a new flare during the randomized period](EVIDENCE.md#mkd-control) · [Resolution of the initial flare without a new flare during the randomized period](EVIDENCE.md#traps-control) · [Flare counts during longer observation](EVIDENCE.md#fmf-extension)

**PATHOGEN** — The publication reported infections per treated patient-year. The familial Mediterranean fever extension adds later observation of many of the same people.

Evidence · [Infections and serious infections during active treatment](EVIDENCE.md#fmf-infections) · [Infections and serious infections during active treatment](EVIDENCE.md#mkd-infections) · [Infections and serious infections during active treatment](EVIDENCE.md#traps-infections) · [Investigator-reported serious infection events](EVIDENCE.md#fmf-extension-infection)

**Shared trial** — An inherited tendency to recurrent inflammation can be studied separately from infection episodes. A downstream response to treatment does not identify the initiating signal.

**Limits** — The registry and publication describe one trial. Their P values differ slightly. Randomized efficacy, safety during exposure and a selected extension cannot be substituted for one another.

Dictionary · [Familial Mediterranean fever](DICTIONARY.md#state.fmf) · [Mevalonate kinase deficiency](DICTIONARY.md#state.mkd) · [TNF receptor-associated periodic syndrome](DICTIONARY.md#state.traps) · [Canakinumab](DICTIONARY.md#drug.canakinumab) · [Interleukin-1β](DICTIONARY.md#mol.il1b) · [C-reactive protein](DICTIONARY.md#mol.crp)

Related questions · [Sensing a change in temperature](#cold-sensing) · [Urate and sterile inflammation](#urate-form) · [Control of inflammatory flares](#fever-control)

<a id="adjuvant-response"></a>
### Early signals after vaccination

**What does the response to a first immunization add to interpretation of a second?**

**HOST** — Transient inflammatory signals appeared after vaccination across formulations. A model of the second response changed when the first adaptive response was included.

Evidence · [Serum IL-6 and TNF-α fold changes](EVIDENCE.md#adjuvant-signal) · [Association of early inflammatory measurements with later antigen-specific responses](EVIDENCE.md#adjuvant-repeat)

**PATHOGEN** — This comparison followed immune measurements. It did not establish a relation to incident hepatitis B.

**HOST only** — A strong early signal and a strong final response in the same person may both reflect the response already established at the first visit.

**Limits** — Serum sampling gives a systemic view. The trial cannot isolate one sensor, and changes in model associations do not identify a causal pathway.

Dictionary · [Adjust a response on repeated exposure](DICTIONARY.md#fn.distinguish-repeated) · [Adjuvant response](DICTIONARY.md#read.adjuvant) · [Hepatitis B vaccine](DICTIONARY.md#pt.hepatitis-b-vaccine) · [Tumor necrosis factor](DICTIONARY.md#mol.tnf) · [Interleukin-6](DICTIONARY.md#mol.il6)

Related questions · [Early inflammatory signals](#early-signals) · [Responses to oral and injected antigens](#gut-vaccines) · [Selection in a lymph node](#b-cell-selection)


<a id="f04"></a>
## F04 · Coordination

**Communicate and position immune responses**

Keep distinct — rna, secreted protein, recipient activity and movement between compartments.

<a id="early-signals"></a>
### Early inflammatory signals

**Does a blood-cell response before illness distinguish who later has symptoms?**

**HOST** — Among infected influenza challenge volunteers with a baseline assay, the 14 who developed symptoms showed a stronger IL-1β response than the four without symptoms.

Evidence · [Pre-illness blood-cell IL-1β response by later symptom status](EVIDENCE.md#p06-h2) · [Serum IL-6 and TNF-α fold changes](EVIDENCE.md#adjuvant-signal)

**PATHOGEN** — Finnish surveillance counted laboratory-confirmed influenza after kidney transplantation. A separate study followed people already hospitalized with influenza. Neither report evaluated this pre-illness assay.

Evidence · [Laboratory-confirmed influenza in Finnish surveillance](EVIDENCE.md#p06-p1) · [Outcomes after hospital admission with influenza](EVIDENCE.md#p06-p3)

Supporting context · [Discrimination of bacterial illness severity at presentation](EVIDENCE.md#p06-c2)

**Separate studies** — The challenge compares symptoms conditional on infection. The registry counts detected episodes in a population at risk. The inpatient comparison begins after two additional events, illness and admission.

**Limits** — Different testing practices, care settings and selection into admission can change these comparisons. A blood signature measured during bacterial illness also has a different time origin.

Dictionary · [Coordinate an early inflammatory response](DICTIONARY.md#v2.early-response) · [Interleukin-1β](DICTIONARY.md#mol.il1b) · [Influenza](DICTIONARY.md#event.influenza)

Related questions · [Sensing a change in temperature](#cold-sensing) · [Cell response and later disease](#transplant-response) · [Recovery after illness](#clinical-recovery) · [Early signals after vaccination](#adjuvant-response)

<a id="cell-recruitment"></a>
### Recruitment into tissue

**What does a blood count reveal about cells arriving at a skin injury?**

**HOST** — In healthy adults, neutrophils decreased between two skin samples. A patient with type II adhesion deficiency had very low recruitment into skin despite rapid estimated turnover in blood.

Evidence · [Local neutrophil numbers over time](EVIDENCE.md#skin-neutrophils) · [Local monocyte and macrophage numbers](EVIDENCE.md#skin-monocytes) · [Directed cell migration](EVIDENCE.md#p01-h6) · [Neutrophil recruitment into a skin test site](EVIDENCE.md#lad2-skin) · [Disappearance and estimated replacement of circulating neutrophils](EVIDENCE.md#lad2-kinetics)

**PATHOGEN** — Egyptian and Indian referral series describe skin and respiratory disease in type I adhesion deficiency. The Indian table separates skin infections from other features. The Egyptian skin category mixes infection with other lesions.

Evidence · [Reported skin infections within a broader category of skin and soft tissue disease](EVIDENCE.md#lad-skin) · [Recurrent or unresolved pneumonia](EVIDENCE.md#lad-pneumonia) · [Patients recorded with skin infections](EVIDENCE.md#lad-india-skin) · [Lower respiratory tract infection](EVIDENCE.md#lad-india-chest)

Supporting context · [Persistent neutrophilia](EVIDENCE.md#lad-count)

**Separate studies** — Blood abundance, movement in an assay and the number of cells present in a tissue are three separate observations. Each answers a different part of the recruitment question.

**Limits** — The paired turnover and migration measurements are from one person with type II disease. Neither series of people with type I disease establishes the same relation or a standardized incidence.

Dictionary · [Recruit cells into tissue](DICTIONARY.md#fn.recruit-cells-into-tissue) · [Neutrophil](DICTIONARY.md#cell.neutrophil) · [Skin](DICTIONARY.md#site.skin) · [Leukocyte adhesion deficiency type I](DICTIONARY.md#state.lad)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [Wound repair](#wound-repair) · [Cell turnover](#cell-turnover) · [Local signals and cell arrival](#local-signals) · [Persistence in skin](#resident-cells)

<a id="interferon-response"></a>
### Cell-specific signal reception

**Which parts of a blood-cell response are shared across cell types?**

**HOST** — After the same interferon-β stimulus, one gene cluster increased across leukocyte groups and another increased only in myeloid cells. The paired comparison involved eight donors with lupus.

Evidence · [Shared transcriptional response across cell types](EVIDENCE.md#interferon-shared) · [Transcriptional response restricted to myeloid cells](EVIDENCE.md#interferon-restricted)

**PATHOGEN** — The Swedish registry also indexed under clearance counted hospital admissions for infection in lupus. It did not measure these donor-specific cellular responses.

Evidence · [Hospitalization for infection during follow-up](EVIDENCE.md#lupus-admission) · [First admission for serious infection](EVIDENCE.md#lupus-adjustment)

**Related observations** — A shared stimulus can produce both a common and a cell-specific transcriptional response. Patient-level outcomes have a different unit of analysis.

**Limits** — The number of measured cells cannot increase the number of independent donors. Pooling, cell assignment and the single time point affect interpretation. The registry cannot identify which response mattered for illness.

Dictionary · [Respond to a type I interferon signal](DICTIONARY.md#fn.respond-to-type-i-interferon) · [Ex vivo stimulation with interferon beta](DICTIONARY.md#pt.ex-vivo-interferon-beta) · [Single-cell RNA expression](DICTIONARY.md#hm.single-cell-rna-expression) · [Systemic lupus erythematosus](DICTIONARY.md#is.systemic-lupus-erythematosus)

Related questions · [Early inflammatory signals](#early-signals) · [Removal of dying cells](#clearing-debris)

<a id="local-signals"></a>
### Local signals and cell arrival

**Does finding a cell in inflamed skin show that it directly sensed the initiating signal?**

**HOST** — Eotaxin exposure was followed by multiple cell types in skin. Neutrophil receptor detection and a cell response test gave different answers. A CCL5 study found different early kinetics despite similar late numbers.

Evidence · [Cells appearing in skin after local chemokine exposure](EVIDENCE.md#skin-eotaxin) · [Neutrophil responsiveness in a separate cell test](EVIDENCE.md#skin-eotaxin-receptor) · [Time course of eosinophil accumulation](EVIDENCE.md#skin-ccl5)

**PATHOGEN** — Neither human challenge measured subsequent infection. These experiments address recruitment at an exposed skin site.

**HOST only** — The intact tissue and the isolated response give different information about direct and indirect recruitment. Sampling time also changes the apparent contrast.

**Limits** — The studies used different signals. Responses in allergic skin cannot define whole-body traffic or a clinical infection risk.

Dictionary · [Recruit cells in response to a local signal](DICTIONARY.md#fn.respond-chemokine) · [Chemokine](DICTIONARY.md#mol.chemokine) · [Eosinophil](DICTIONARY.md#cell.eosinophil) · [Neutrophil](DICTIONARY.md#cell.neutrophil) · [Skin](DICTIONARY.md#site.skin)

Related questions · [Recruitment into tissue](#cell-recruitment) · [Skin permeability](#skin-barrier)

<a id="circulating-lymphocytes"></a>
### Lymphocytes in circulation

**What does a large decline in blood lymphocytes mean during treatment that changes circulation?**

**HOST** — Mean circulating counts fell quickly during treatment in INFORMS. Separate follow-up after withdrawal documented substantial recovery.

Evidence · [Absolute lymphocyte count](EVIDENCE.md#informs-count) · [Circulating lymphocyte recovery](EVIDENCE.md#fingolimod-return)

**PATHOGEN** — In the progressive-disease trial, the two groups had similar crude rates. A synthesis including that trial estimated higher risk across a wider set of comparisons.

Evidence · [All reported infection events](EVIDENCE.md#informs-all) · [Respiratory infections during follow-up](EVIDENCE.md#informs-respiratory) · [Odds of reported infection by systemic corticosteroid use](EVIDENCE.md#informs-steroids) · [Relative risk of infection across randomized trials](EVIDENCE.md#fingolimod-synthesis)

**Shared trial** — Blood abundance, person-time rates in one trial and pooled risks across multiple trials answer different questions. The pooled result makes the scope of the single trial especially important.

**Limits** — Treatment interruption, co-therapy, differing comparators and marked variation across trials limit generalization. The pooled paper contributes no independent confirmation of INFORMS.

Dictionary · [Move cells between blood and tissues](DICTIONARY.md#fn.circulate) · [Fingolimod](DICTIONARY.md#drug.fingolimod) · [Multiple sclerosis](DICTIONARY.md#state.ms) · [Peripheral blood](DICTIONARY.md#site.blood)

Related questions · [Cell turnover](#cell-turnover) · [Antibody responses during therapy](#treatment-antibodies) · [Recruitment into tissue](#cell-recruitment)

<a id="short-redistribution"></a>
### Rapid shifts in blood cells

**How quickly can an ordinary physiological change alter the cells found in blood?**

**HOST** — Several lymphocyte counts rose over a single exercise visit. A monocyte subset then decreased during recovery. The time origins of these estimates differ.

Evidence · [Immediate changes in circulating cell counts](EVIDENCE.md#exercise-lymphocytes) · [Change in the CD16-positive CD14-dim monocyte subset during recovery](EVIDENCE.md#exercise-monocytes)

**PATHOGEN** — No clinical infection follow-up was reported for this comparison.

**HOST only** — Recent activity can change the apparent composition of a blood sample on a much shorter timescale than replenishment studies usually address.

**Limits** — Eight participants with spinal cord injury cannot define a universal time course. The destination and origin of the cells were not tracked.

Dictionary · [Move cells between blood and tissues](DICTIONARY.md#fn.circulate) · [Peripheral blood](DICTIONARY.md#site.blood) · [Natural killer cell](DICTIONARY.md#cell.nk) · [Monocyte](DICTIONARY.md#cell.monocyte)

Related questions · [Lymphocytes in circulation](#circulating-lymphocytes) · [Cell turnover](#cell-turnover)

<a id="resident-cells"></a>
### Persistence in skin

**Do blood cells describe the T cells that remain in skin after systemic treatment?**

**HOST** — Skin biopsies showed persisting T cells after marked changes in blood. In a different setting, donor and recipient identity allowed investigators to trace cell origin after transplant.

Evidence · [Remaining skin lymphocytes when circulating T cells were undetectable](EVIDENCE.md#skin-remains) · [Persistence of T cells of recipient origin](EVIDENCE.md#skin-origin)

**PATHOGEN** — The lymphoma series described one probable pneumonia death and reported no CMV reactivation. It lacked an untreated comparison of skin outcomes.

Evidence · [Serious infectious complications during observation](EVIDENCE.md#skin-series-infection)

**Shared cohort** — The paired compartments establish a discrepancy that blood alone would miss. Transplant chimerism gives additional evidence of persistence.

**Limits** — The clinical history cannot quantify protection by resident cells. Prophylaxis, the underlying malignancy and earlier treatment all matter.

Dictionary · [Tissue-resident memory T cell](DICTIONARY.md#cell.trm) · [Skin](DICTIONARY.md#site.skin) · [Peripheral blood](DICTIONARY.md#site.blood) · [Alemtuzumab](DICTIONARY.md#drug.alemtuzumab) · [After hematopoietic cell transplantation](DICTIONARY.md#state.hct) · [Retain and organize cells at a site](DICTIONARY.md#fn.retain-and-organize-cells-at-a-site)

Related questions · [Recruitment into tissue](#cell-recruitment) · [Lymphocytes in circulation](#circulating-lymphocytes) · [Skin permeability](#skin-barrier)

<a id="gut-trafficking"></a>
### Immune cells in the colon

**When cell adhesion is altered, which tissue measurements change together?**

**HOST** — The proportion of integrin-positive cells shifted among mucosal T cells and showed little change among plasma cells. A matched biopsy study found a difference in dendritic cell frequency.

Evidence · [Share of mucosal CD4 and CD8 T cells expressing α4β7](EVIDENCE.md#gut-integrin-t) · [Share of mucosal plasma cells expressing α4β7](EVIDENCE.md#gut-integrin-plasma) · [Frequency of CD1c-positive CD14-negative dendritic cells](EVIDENCE.md#gut-dendritic)

**PATHOGEN** — A separate ulcerative colitis cohort compared symptomatic C. difficile infection during two treatments. The adjusted estimate had substantial uncertainty.

Evidence · [Incident clinical C. difficile infection](EVIDENCE.md#p02-p1)

**Separate studies** — The studies distinguish a drug binding its target, the composition of a tissue and a clinical event. Changes in one cell population need not extend to its neighbors.

**Limits** — Different cohorts contributed the tissue and clinical outcomes. Selection by response and use of percentages preclude a direct estimate of cell traffic.

Dictionary · [Move cells between blood and tissues](DICTIONARY.md#fn.circulate) · [Integrin](DICTIONARY.md#mol.integrin) · [Intestinal mucosa](DICTIONARY.md#site.intestine) · [Dendritic cell](DICTIONARY.md#cell.dc) · [Vedolizumab (anti-α4β7 integrin)](DICTIONARY.md#pt.vedolizumab)

Related questions · [Responses to oral and injected antigens](#gut-vaccines) · [Antigen display and recognition](#antigen-display) · [Intestinal inflammation](#gut-regulation)


<a id="f05"></a>
## F05 · Presentation

**Capture, process and present antigen**

Keep distinct — abundance of machinery, displayed material and functional recognition.

<a id="antigen-display"></a>
### Antigen display and recognition

**Which intestinal cells display a peptide, and which activate a T cell?**

**HOST** — In tissue from three people with untreated celiac disease, fractions enriched for dendritic cells elicited stronger T-cell responses than those enriched for macrophages. A separate study found B cells and plasma cells were the most abundant cells displaying the particular peptide–HLA complex it tested.

Evidence · [Activation of gluten-reactive T cells](EVIDENCE.md#gut-activation)

**PATHOGEN** — In a separate multicenter series of inherited MHC class II deficiency, 29 of 35 patients had a history of pneumonia. The history describes a syndrome across a selected group.

Evidence · [History of pneumonia](EVIDENCE.md#mhc-pneumonia)

Supporting context · [Detection of a specific gluten peptide–HLA complex](EVIDENCE.md#gut-display) · [MHC class II expression on intestinal plasma cells](EVIDENCE.md#gut-machinery)

**Related observations** — The two gut findings can coexist. Expressing presentation machinery, carrying a specific peptide and activating another cell require different measurements.

**Limits** — The clinical series concerns a systemic disorder and a different organ. It cannot assign pneumonia to a particular gut cell or resolve which cell is most effective in living tissue.

Dictionary · [Functional antigen presentation](DICTIONARY.md#read.presentation) · [Intestinal mucosa](DICTIONARY.md#site.intestine) · [MHC class II](DICTIONARY.md#mol.mhcii) · [Dendritic cell](DICTIONARY.md#cell.dc) · [Plasma cell](DICTIONARY.md#cell.plasma) · [MHC class II deficiency](DICTIONARY.md#state.mhc-def)

Related questions · [Selection in a lymph node](#b-cell-selection) · [Intestinal inflammation](#gut-regulation)

<a id="gut-vaccines"></a>
### Responses to oral and injected antigens

**Can two vaccine probes localize where an immune response changed?**

**HOST** — Healthy volunteers in one randomized trial received two different vaccine probes. The between-group difference in serum response was larger for the oral vaccine criterion than for the injected vaccine criterion.

Evidence · [More than fourfold increase in antibody to cholera toxin after oral vaccination](EVIDENCE.md#gut-oral) · [Anti-HBs antibody at or above 10 IU/L after injected hepatitis B vaccination](EVIDENCE.md#gut-injected)

**PATHOGEN** — A separate ulcerative colitis cohort compared symptomatic C. difficile infection during biologic treatment. That case definition required both a positive test and symptoms.

Evidence · [Incident clinical C. difficile infection](EVIDENCE.md#p02-p1)

**Related observations** — The vaccine trial distinguishes two downstream responses affected by how an antigen was encountered. It measured serum antibodies, leaving the actual presenting cells and site of recognition unresolved.

**Limits** — The probes differ in route, antigen and response definition. The clinical cohort had a different underlying condition, treatment history and endpoint. Its clinical results cannot validate either probe.

Dictionary · [Vedolizumab (anti-α4β7 integrin)](DICTIONARY.md#pt.vedolizumab) · [Oral cholera vaccine](DICTIONARY.md#pt.oral-cholera-vaccine) · [Hepatitis B vaccine](DICTIONARY.md#pt.hepatitis-b-vaccine) · [Intestinal mucosa](DICTIONARY.md#site.intestine)

Related questions · [Antigen display and recognition](#antigen-display) · [Intestinal inflammation](#gut-regulation) · [Antibody responses during therapy](#treatment-antibodies) · [Immune cells in the colon](#gut-trafficking)


<a id="f06"></a>
## F06 · Selection

**Select, expand and differentiate responding cells**

Keep distinct — relative frequency, absolute expansion, lineage and specificity.

<a id="b-cell-selection"></a>
### Selection in a lymph node

**How much of a lymph-node response can we see in blood?**

**HOST** — After influenza vaccination, helper T-cell activation differed between the draining and opposite nodes. In another study the share of responding B-cell clones also seen among early blood plasmablasts ranged from 12% to 88%.

Evidence · [Activation of follicular helper T cells](EVIDENCE.md#node-tfh) · [Detection of vaccine-binding germinal center B cells](EVIDENCE.md#node-binding) · [Shared clones between node B cells and early circulating plasmablasts](EVIDENCE.md#node-overlap) · [Persistence of antigen-specific germinal center B cells](EVIDENCE.md#node-persistence) · [Antibody binding within a persisting clonal lineage](EVIDENCE.md#node-affinity)

**PATHOGEN** — No infection follow-up in these records links a sampled clone or the duration of a node response to later illness.

**HOST only** — Serial node sampling captures local persistence and changes in binding within selected lineages. An early blood sample captures only part of that history.

**Limits** — Sparse tissue samples can miss clones. The reports may share participants. Antigen binding and maturation of selected lineages cannot establish clinical protection.

Dictionary · [Draining lymph node](DICTIONARY.md#site.node) · [Germinal center](DICTIONARY.md#site.gc) · [B cell](DICTIONARY.md#cell.b) · [Follicular helper T cell](DICTIONARY.md#cell.tfh) · [Plasmablast](DICTIONARY.md#cell.plasmablast) · [Clonal overlap](DICTIONARY.md#read.clone)

Related questions · [Responses in antibody deficiency](#antibody-response) · [Persistence in blood](#b-cell-memory) · [Antigen display and recognition](#antigen-display)


<a id="f07"></a>
## F07 · Extracellular clearance

**Mark, ingest and clear extracellular material**

Keep distinct — binding, deposition, uptake and completed clearance.

<a id="clearing-debris"></a>
### Removal of dying cells

**How much of a macrophage uptake result depends on the surrounding serum?**

**HOST** — One lupus study found less uptake of dying cells when healthy macrophages were tested in patient serum. Another found lower uptake by patient-derived cells even in a serum-free assay.

Evidence · [Uptake of apoptotic cells by macrophage origin](EVIDENCE.md#uptake-cells) · [Uptake of apoptotic cells by serum source](EVIDENCE.md#uptake-serum) · [Engulfment of apoptotic material in a serum-free assay](EVIDENCE.md#uptake-without-serum)

**PATHOGEN** — In a Swedish registry, people with newly diagnosed lupus experienced more hospitalizations for infection than general population comparators. The registry did not measure uptake.

Evidence · [Hospitalization for infection during follow-up](EVIDENCE.md#lupus-admission)

**Related observations** — The serum comparison shows that the extracellular environment can influence the assay. The second study leaves room for differences retained by the cells in a selected patient group.

**Limits** — The studies used different target material, preparations and disease states. Hospital contact, medications and underlying disease can influence clinical outcomes. These observations do not identify a route from debris uptake to infection.

Dictionary · [Macrophage](DICTIONARY.md#cell.macrophage) · [Engulfment of apoptotic material](DICTIONARY.md#read.uptake) · [Complement](DICTIONARY.md#mol.complement) · [Systemic lupus erythematosus](DICTIONARY.md#is.systemic-lupus-erythematosus)

Related questions · [Immune complex handling](#complex-clearance)

<a id="complex-clearance"></a>
### Immune complex handling

**Where does material go when it disappears from blood?**

**HOST** — In one human tracer study of lupus, model complexes left blood faster while splenic retention was lower. Another study saw similar early clearance in both groups but lower retention in the liver in lupus at one hour.

Evidence · [Initial half-time of circulating model immune complexes](EVIDENCE.md#complex-blood) · [Splenic uptake and retention of model complexes](EVIDENCE.md#complex-spleen) · [Liver signal retained relative to the peak](EVIDENCE.md#complex-liver)

**PATHOGEN** — The same Swedish registry indexed under dying-cell removal also examined recurrent serious infection. Its recurrence analysis describes repeat events in a different population from the tracer studies.

Evidence · [Hospitalization for infection during follow-up](EVIDENCE.md#lupus-admission) · [Recurrent serious infection](EVIDENCE.md#lupus-recurrence)

**Related observations** — A blood curve describes disappearance from one compartment. Organ imaging adds a second observation about where the tracer goes and how long it stays.

**Limits** — The tracer preparations differ. Early clearance estimates are not interchangeable, and retention cannot establish final degradation. The clinical records cannot attribute an event to this process.

Dictionary · [Immune complex handling](DICTIONARY.md#read.complex) · [Peripheral blood](DICTIONARY.md#site.blood) · [Liver](DICTIONARY.md#site.liver) · [Spleen](DICTIONARY.md#site.spleen) · [Systemic lupus erythematosus](DICTIONARY.md#is.systemic-lupus-erythematosus)

Related questions · [Removal of dying cells](#clearing-debris)


<a id="f08"></a>
## F08 · Cellular control

**Recognize and remove abnormal cells**

Keep distinct — expression of effector molecules, measured activity and tissue outcome.

<a id="nk-recovery"></a>
### Natural killer cell recovery

**When has natural killer cell function returned after a transplant?**

**HOST** — After marrow transplantation, the time course of measured killing depended on the laboratory target. A later study found that release of granules and production of interferon-γ could recover differently.

Evidence · [Time course of natural killer cell activity](EVIDENCE.md#nk-lysis) · [Release of cytotoxic granules after transplantation](EVIDENCE.md#nk-release) · [Target-induced interferon-γ production](EVIDENCE.md#nk-cytokine)

**PATHOGEN** — Across four US centers, 415 of 444 allogeneic transplant procedures were followed by a recorded infection. There were 431 people, some contributing more than one transplant.

Evidence · [At least one infection recorded after transplantation](EVIDENCE.md#graft-infection)

**Separate studies** — Recovery depends on the activity being measured. A broad clinical infection count spans many processes that an individual cell assay cannot capture.

**Limits** — These cohorts differ by era, graft type, preventive care and follow-up. They lack a common pre-event measurement and a matched clinical endpoint.

Dictionary · [Natural killer cell](DICTIONARY.md#cell.nk) · [Target cell lysis](DICTIONARY.md#read.lysis) · [Degranulation](DICTIONARY.md#read.degranulation) · [Interferon-γ](DICTIONARY.md#mol.ifng) · [State after allogeneic stem cell transplantation](DICTIONARY.md#is.after-allogeneic-hsct)

Related questions · [Cell response and later disease](#transplant-response) · [Recall after transplantation](#zoster-recall)

<a id="transplant-response"></a>
### Cell response and later disease

**Did a blood-cell assay distinguish later CMV disease after kidney transplantation?**

**HOST** — The proportion of positive cytomegalovirus (CMV) blood tests rose over successive visits. At week 28, 7.7% of tests were positive across the two prophylaxis groups.

Evidence · [Positive CMV-specific blood assay over time](EVIDENCE.md#cmv-reactivity)

**PATHOGEN** — Among 460 recipients eligible for later follow-up, investigators recorded disease in 4 of 32 with reactive tests, 66 of 377 with nonreactive tests and 14 of 51 with indeterminate tests.

Evidence · [Investigator-reported CMV disease after the week 28 assay](EVIDENCE.md#cmv-disease)

**Individual follow-up** — These measurements and events came from the same individuals in a defined order. The crude comparison of reactive and nonreactive groups was imprecise. The data leave substantially different associations possible.

**Limits** — The blood test measures cytokine release. It does not directly measure target-cell removal. Assignment to preventive therapy was randomized, assay status was observational, and earlier disease changed eligibility.

Dictionary · [Kidney transplant recipient](DICTIONARY.md#state.kidney) · [Cytomegalovirus](DICTIONARY.md#og.cytomegalovirus) · [CMV-specific interferon release assay](DICTIONARY.md#read.cmv) · [Cytomegalovirus disease](DICTIONARY.md#event.cmv)

Related questions · [Natural killer cell recovery](#nk-recovery) · [Recall after transplantation](#zoster-recall) · [Recovery after illness](#clinical-recovery)


<a id="f09"></a>
## F09 · Antibody function

**Produce and deploy antibodies**

Keep distinct — endogenous production, passive replacement, binding and measured function.

<a id="replacement"></a>
### Replacement antibodies

**What changes when immunoglobulin is supplied from outside the body?**

**HOST** — In a crossover trial in primary hypogammaglobulinemia, mean trough IgG was 6.6 g/L in the standard replacement period and 9.4 g/L in the higher replacement period.

Evidence · [Mean trough IgG](EVIDENCE.md#p05-h1)

**PATHOGEN** — The trial reported 1.1 fewer infections per patient in the higher period. A separate leukemia trial counted bacterial episodes. A registry used the first blood culture order, even when no organism grew.

Evidence · [Mean immunodeficiency-related infections per patient](EVIDENCE.md#p05-p9) · [Bacterial infection episodes in chronic lymphocytic leukemia](EVIDENCE.md#p05-p7) · [First pretreatment blood culture](EVIDENCE.md#p05-p6)

**Shared trial** — The crossover connects passive supply and clinical events within a trial. It does not show that recipients recovered the ability to make antibodies or that a particular concentration explained the clinical difference.

**Limits** — The published paired estimate and the crude episode totals cannot be fully reconciled from the report. The leukemia evidence concerns an acquired disorder and different event definitions.

Dictionary · [Produce and deploy antibodies](DICTIONARY.md#fn.produce-and-deploy-antibodies) · [Immunoglobulin (IgG) replacement](DICTIONARY.md#pt.immunoglobulin-replacement) · [Immunoglobulin G](DICTIONARY.md#mol.igg)

Related questions · [Responses in antibody deficiency](#antibody-response) · [Antibody responses during therapy](#treatment-antibodies) · [Passive antibody in infancy](#infant-antibody)

<a id="antibody-response"></a>
### Responses in antibody deficiency

**Can a cellular vaccine response coexist with a weak serum response?**

**HOST** — After influenza vaccination, one of eight participants with common variable immunodeficiency (CVID) met the serum response criterion. Seven of eight had vaccine-responsive T-cell frequencies described as similar to controls.

Evidence · [Serum response to at least one influenza vaccine strain](EVIDENCE.md#cvid-serology) · [Frequency of vaccine-responsive T cells producing cytokines](EVIDENCE.md#cvid-tcells) · [Rise in circulating plasmablasts](EVIDENCE.md#cvid-blasts)

**PATHOGEN** — Separate diary data in CVID distinguished 170 respiratory flares from 76 antibiotic-treated flares. A household study in broader primary antibody deficiency compared viral detection on scheduled swabs.

Evidence · [Respiratory exacerbations recorded in diaries](EVIDENCE.md#cvid-diary) · [Viral detection on scheduled nasal sampling](EVIDENCE.md#pad-swabs)

**Separate studies** — The assays show that different components can respond differently in one group. Clinical surveillance shows how much the observed burden depends on the definition and frequency of testing.

**Limits** — These are small vaccine samples and separate clinical cohorts. Group counts do not identify each person’s joint test results. Respiratory symptoms and repeated detection cannot establish influenza vaccine efficacy.

Dictionary · [Common variable immunodeficiency](DICTIONARY.md#is.common-variable-immunodeficiency) · [Plasmablast](DICTIONARY.md#cell.plasmablast) · [T cell](DICTIONARY.md#cell.t) · [Hemagglutination inhibition](DICTIONARY.md#read.hai)

Related questions · [Replacement antibodies](#replacement) · [Selection in a lymph node](#b-cell-selection) · [Persistence in blood](#b-cell-memory) · [Airway clearance](#airway-clearance)

<a id="treatment-antibodies"></a>
### Antibody responses during therapy

**How do responses to specific vaccines relate to overall immunoglobulin levels?**

**HOST** — In VELOCE, a smaller fraction of participants receiving ocrelizumab met response criteria to tetanus toxoid and pneumococcal vaccination than in the comparison group. The criteria differed by vaccine.

Evidence · [Response to tetanus toxoid vaccination](EVIDENCE.md#ms-toxoid) · [Response to at least five pneumococcal vaccine serotypes](EVIDENCE.md#ms-polysaccharide)

**PATHOGEN** — A separate clinic cohort recorded 21 serious infections and detected no association with developing low immunoglobulin levels. A pooled follow-up described both affected people and recurrent events.

Evidence · [Serious infection requiring emergency care or admission](EVIDENCE.md#ms-ig) · [Participants and episodes of serious infection excluding COVID-19](EVIDENCE.md#ms-serious)

**Separate studies** — The trial tested the capacity to respond to a particular antigen. Total immunoglobulin concentration, vaccine-specific changes and emergency care are different measurements.

**Limits** — The cohort comparison was imprecisely reported. The pooled treated group has no concurrent untreated comparator in this analysis. No individual vaccine response was linked to a later event here.

Dictionary · [Ocrelizumab](DICTIONARY.md#drug.ocrelizumab) · [Multiple sclerosis](DICTIONARY.md#state.ms) · [B cell](DICTIONARY.md#cell.b) · [Antibody](DICTIONARY.md#mol.antibody)

Related questions · [Replacement antibodies](#replacement) · [Responses in antibody deficiency](#antibody-response)

<a id="infant-antibody"></a>
### Passive antibody in infancy

**How does serum neutralizing activity relate to RSV admissions?**

**HOST** — After passive immunization, serum neutralizing activity against respiratory syncytial virus (RSV) remained above baseline at successive visits. This includes supplied antibody.

Evidence · [Serum RSV neutralizing antibody relative to baseline](EVIDENCE.md#rsv-neutralization)

**PATHOGEN** — A separate trial counted 11 versus 60 RSV-associated admissions. US clinical surveillance also estimated fewer admissions among immunized infants, using a different comparison.

Evidence · [Hospital admission for RSV-associated lower respiratory tract infection](EVIDENCE.md#rsv-admissions) · [RSV-associated hospital admission in surveillance data](EVIDENCE.md#rsv-surveillance)

**Separate studies** — The experiments show that measurable activity persists. The clinical comparisons address hospital admission in the first season. The two sources do not define an individual protective threshold.

**Limits** — The serum series and admission trial used different populations. The trial publication and registry counts differ. Selection into testing affects surveillance. Both admission estimates here rely on abstracts.

Dictionary · [Nirsevimab](DICTIONARY.md#drug.nirsevimab) · [Respiratory syncytial virus](DICTIONARY.md#event.rsv) · [Serum neutralizing activity](DICTIONARY.md#read.neutralization)

Related questions · [Replacement antibodies](#replacement) · [Responses in antibody deficiency](#antibody-response)


<a id="f10"></a>
## F10 · Memory

**Maintain and recall a response**

Keep distinct — a response at one visit, persistence, recall and clinical protection.

<a id="zoster-recall"></a>
### Recall after transplantation

**Does a vaccine response explain protection against shingles?**

**HOST** — After autologous transplantation, a randomized recombinant vaccine trial found higher month-two binding antibody concentrations in an immune substudy. Other studies used cellular proliferation or serial antibody measurements.

Evidence · [Geometric mean anti-gE antibody concentration](EVIDENCE.md#p04-h1) · [Zoster by pre-event CD4 proliferation index](EVIDENCE.md#p04-h7) · [Confirmed zoster by time-updated antibody titre](EVIDENCE.md#p04-h6)

**PATHOGEN** — The primary efficacy analysis recorded 49 versus 135 first confirmed zoster cases with vaccine and placebo. Earlier trials used different vaccines and follow-up windows.

Evidence · [First confirmed zoster](EVIDENCE.md#p04-p1) · [Zoster by assignment in Hata trial](EVIDENCE.md#p04-p10)

**Shared trial** — The randomized trial establishes a group difference in both measurements. A separate analysis linked pre-event cell proliferation to later disease, raising an individual-level question.

**Limits** — The immune substudy and efficacy population differ. The proliferation analysis has unresolved risk-set selection. Another antibody model was consistent with no association. No assay here explains the vaccine effect on its own.

Dictionary · [Recall a previously encountered antigen](DICTIONARY.md#fn.recall-antigen) · [Varicella-zoster virus](DICTIONARY.md#og.varicella-zoster-virus) · [State after autologous stem cell transplantation](DICTIONARY.md#is.after-autologous-hsct)

Related questions · [Cell response and later disease](#transplant-response) · [Persistence in blood](#b-cell-memory)

<a id="b-cell-memory"></a>
### Persistence in blood

**What does a later memory B-cell measurement add to an early response?**

**HOST** — One study of common variable immunodeficiency (CVID) measured a plasmablast rise at one week. Another followed antigen-specific memory B cells to 16 weeks. A separate node study in volunteers measured ongoing selection in tissue.

Evidence · [Rise in circulating plasmablasts](EVIDENCE.md#cvid-blasts) · [Influenza-specific memory B-cell responses in blood](EVIDENCE.md#cvid-memory) · [Persistence of antigen-specific germinal center B cells](EVIDENCE.md#node-persistence)

**PATHOGEN** — The CVID diary cohort counted symptomatic episodes. Its records do not link late memory-cell results to a later influenza diagnosis.

Evidence · [Respiratory exacerbations recorded in diaries](EVIDENCE.md#cvid-diary)

**Separate studies** — The studies distinguish an early wave of responding cells from persistence of a measurable response. A node sample and a circulating memory B-cell assay also interrogate different populations.

**Limits** — The three experiments involve different participants and cell types. A low blood signal cannot rule out tissue memory. The diary population provides no direct test of whether the later response predicts illness.

Dictionary · [Memory B cell](DICTIONARY.md#cell.memory-b) · [Plasmablast](DICTIONARY.md#cell.plasmablast) · [Antibody-secreting cell ELISpot](DICTIONARY.md#read.elispot) · [Common variable immunodeficiency](DICTIONARY.md#is.common-variable-immunodeficiency)

Related questions · [Selection in a lymph node](#b-cell-selection) · [Responses in antibody deficiency](#antibody-response) · [Recall after transplantation](#zoster-recall)

<a id="influenza-hiv"></a>
### Vaccination in adults living with HIV

**How do vaccine responses and confirmed influenza illness compare in one trial?**

**HOST** — In a Johannesburg trial, roughly half to three fifths of vaccine recipients in an immune substudy met the seroconversion criterion, depending on the vaccine component.

Evidence · [Seroconversion by hemagglutination inhibition](EVIDENCE.md#hiv-hai)

**PATHOGEN** — The parent trial measured confirmed influenza at illness visits. Estimated efficacy was 75.5%, with a wide 95% confidence interval from 9.2% to 95.6%.

Evidence · [Laboratory-confirmed influenza illness](EVIDENCE.md#hiv-flu)

**Shared trial** — One assignment gives group-level evidence on a serum response and on illness. The laboratory endpoint does not separate a first response from recall of prior exposure.

**Limits** — The trial included people with different treatment histories. The available summary does not link each participant’s serum response to a later event. This study alone cannot resolve the broader question of effectiveness across settings.

Dictionary · [Established HIV infection](DICTIONARY.md#state.hiv) · [Seasonal influenza vaccine](DICTIONARY.md#pt.influenza-vaccine) · [Influenza](DICTIONARY.md#event.influenza) · [Hemagglutination inhibition](DICTIONARY.md#read.hai)

Related questions · [Early inflammatory signals](#early-signals) · [Responses in antibody deficiency](#antibody-response) · [Inflammation during preventive care](#inflammation-followup)


<a id="f11"></a>
## F11 · Regulation

**Set limits on immune activation**

Keep distinct — control of inflammation, immune tolerance to an antigen and control of infection.

<a id="gut-regulation"></a>
### Intestinal inflammation

**Does better tissue remission tell us who develops a clinical intestinal infection?**

**HOST** — In the VARSITY trial in ulcerative colitis, 29.2% receiving vedolizumab and 8.3% receiving adalimumab met the histologic remission criterion at week 52.

Evidence · [Week 52 histologic remission, Geboes score below 2](EVIDENCE.md#p02-h2)

**PATHOGEN** — VARSITY listed one serious C. difficile infection versus none. A separate ulcerative colitis cohort recorded 33 vs 8 patients with a positive test and 22 vs 8 with clinical infection requiring diarrhea. Both comparisons used the same 156 vs 58 patients.

Evidence · [Serious event coded C. difficile infection](EVIDENCE.md#p02-p3) · [Incident clinical C. difficile infection](EVIDENCE.md#p02-p1) · [Positive C. difficile nucleic acid test regardless of symptoms](EVIDENCE.md#uc-detection) · [Serious infection of any type](EVIDENCE.md#p02-p12)

**Shared trial** — In the cohort, the adjusted hazard ratio was 1.40 for any positive test and 0.95 for symptomatic infection. Changing the definition changes the estimate. The two analyses share patients and events.

**Limits** — The trial events were sparse and the cohort used a broader anti-TNF comparison group. Both confidence intervals include 1. Neither analysis establishes that histologic remission explains the infection outcome.

Dictionary · [Regulate intestinal inflammation](DICTIONARY.md#fn.regulate-intestinal-inflammation) · [Intestinal mucosa](DICTIONARY.md#site.intestine) · [Clostridioides difficile](DICTIONARY.md#og.clostridioides-difficile) · [Vedolizumab (anti-α4β7 integrin)](DICTIONARY.md#pt.vedolizumab)

Related questions · [Antigen display and recognition](#antigen-display) · [Responses to oral and injected antigens](#gut-vaccines) · [Inflammation during preventive care](#inflammation-followup) · [Intestinal injury during treatment](#gut-injury)

<a id="fever-control"></a>
### Control of inflammatory flares

**Can a trial separate inflammatory flares from suspected infections?**

**HOST** — Among initial responders with cryopyrin-associated periodic syndromes, none of 15 continuing canakinumab had an inflammatory flare during randomized withdrawal. Thirteen of 16 assigned placebo did.

Evidence · [Recurrence of inflammatory disease activity](EVIDENCE.md#caps-activity)

**PATHOGEN** — The authors reported more suspected infections in the continuation group. The abstract omits the event counts. A separate, longer study reported adverse events across a wider treated population.

Evidence · [Suspected infection during the randomized period](EVIDENCE.md#caps-suspected) · [Infection adverse events](EVIDENCE.md#caps-followup)

**Shared trial** — Counting flares and suspected infections separately preserves an important clinical distinction. The randomized comparison begins after a complete initial response.

**Limits** — Relapse could end follow-up in the randomized period. Infection confirmation and group-specific person-time are unclear, and prior participants may reappear in the longer study.

Dictionary · [Cryopyrin-associated periodic syndromes](DICTIONARY.md#state.caps) · [Canakinumab](DICTIONARY.md#drug.canakinumab) · [Randomized withdrawal](DICTIONARY.md#read.withdrawal)

Related questions · [Sensing a change in temperature](#cold-sensing) · [Early inflammatory signals](#early-signals) · [Inherited inflammatory flares](#periodic-fevers) · [Urate and sterile inflammation](#urate-form)

<a id="inflammation-followup"></a>
### Inflammation during preventive care

**Do circulating inflammatory markers explain a difference in malaria episodes?**

**HOST** — In a substudy of adults with HIV in Uganda, the primary plasma marker did not clearly differ between groups at one year. A separate longitudinal model suggested a difference in IL-6.

Evidence · [Plasma lipopolysaccharide at month 12](EVIDENCE.md#costop-primary) · [Plasma interleukin-6 during follow-up](EVIDENCE.md#costop-inflammation)

**PATHOGEN** — The parent trial recorded 453 episodes of clinical malaria in 362 people. Fever and blood microscopy were both required. Episode rates differed between the randomized groups.

Evidence · [Clinical malaria episodes with fever and microscopy evidence](EVIDENCE.md#costop-malaria)

**Shared trial** — Shared treatment assignment connects these reports. The host substudy asks about inflammation. The clinical analysis includes recurrent illness and a much larger population.

**Limits** — The prevention strategy can affect clinical events independently of the biomarkers. No analysis here tests whether the marker in a given person preceded or mediated a later event.

Dictionary · [HIV infection on antiretroviral therapy](DICTIONARY.md#is.treated-hiv-infection) · [Co-trimoxazole prophylaxis](DICTIONARY.md#pt.cotrimoxazole-prophylaxis) · [Clinical malaria (fever plus parasitaemia)](DICTIONARY.md#ev.clinical-malaria) · [Interleukin-6](DICTIONARY.md#mol.il6)

Related questions · [Intestinal inflammation](#gut-regulation) · [Vaccination in adults living with HIV](#influenza-hiv)


<a id="f12"></a>
## F12 · Recovery

**Limit damage and restore tissue function**

Keep distinct — falling inflammatory markers, reduced infection burden and functional recovery.

<a id="wound-repair"></a>
### Wound repair

**How do tissue state and time to wound closure relate?**

**HOST** — In paired samples, oral mucosa already expressed some wound-associated genes before injury. A separate matched study found longer healing times in caregivers than in controls. Another measured changing cell counts after a sterile skin injury.

Evidence · [Expression of wound-related genes across tissues](EVIDENCE.md#wound-program) · [Time to the study-defined skin healing endpoint](EVIDENCE.md#wound-time) · [Local neutrophil numbers over time](EVIDENCE.md#skin-neutrophils)

**PATHOGEN** — Children with leukocyte adhesion deficiency had reports of poorly healing ulcers with skin infection. This records a clinical presentation without standardized time to closure.

Evidence · [Reported skin infections within a broader category of skin and soft tissue disease](EVIDENCE.md#lad-skin)

**Related observations** — Baseline gene expression, inflammatory cell counts and the time until a wound meets a healing criterion describe different parts of repair.

**Limits** — The studies differ in tissue, age, wound type and selection. They cannot determine whether a molecular change or a cell count caused the observed difference in healing time.

Dictionary · [Wound repair](DICTIONARY.md#read.repair) · [Skin](DICTIONARY.md#site.skin) · [Oral mucosa](DICTIONARY.md#site.mouth)

Related questions · [Recruitment into tissue](#cell-recruitment) · [Skin permeability](#skin-barrier) · [Recovery after illness](#clinical-recovery)

<a id="clinical-recovery"></a>
### Recovery after illness

**Who has regained previous function three months after COVID-19?**

**HOST** — No controlled host assay here measures tissue repair in the kidney transplant recipients whose recovery was recorded.

**PATHOGEN** — In a European registry, 82.3% were alive at three months. Among survivors, physicians reported that 83.3% had regained prior function. A separate comparison counted ongoing respiratory symptoms in recovering recipients and transplant controls.

Evidence · [Survival three months after COVID-19](EVIDENCE.md#recovery-survival) · [Return to previous functional status as assessed by physicians](EVIDENCE.md#recovery-function) · [Ongoing respiratory symptoms](EVIDENCE.md#recovery-symptoms)

**Clinical only** — Survival determines who can contribute a later functional assessment. The respiratory symptom endpoint answers a narrower question than the overall physician rating.

**Limits** — The two percentages use different denominators. The studies do not identify which immune processes explain recovery. These early-pandemic cohorts cannot describe all later settings.

Dictionary · [Functional recovery](DICTIONARY.md#read.recovery) · [Kidney transplant recipient](DICTIONARY.md#state.kidney) · [COVID-19](DICTIONARY.md#event.covid)

Related questions · [Wound repair](#wound-repair) · [Early inflammatory signals](#early-signals) · [Cell response and later disease](#transplant-response)
