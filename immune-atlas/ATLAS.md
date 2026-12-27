# IKHIS · Human immune atlas

**Research draft · 2026-12-26 · v0.1.0**

[Overview](README.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Dictionary](DICTIONARY.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

27 questions across 12 families · 91 observations · 67 source records · 356 terms

Read each question from either side. **HOST** covers defined perturbations in people, tissues and cells. **PATHOGEN** covers clinical events during altered immunity, including detection, progression and recovery. Supporting context stays separate. Follow the measurement links to study limits and primary sources.

Of the 67 source records, 42 rely on abstracts alone. Shared study populations and repeat observations cannot count as independent replications.

| Function | Questions |
|---|---|
| F01 · Renewal | [Circulating neutrophils](#neutrophil-supply) · [Cell turnover](#cell-turnover) |
| F02 · Interfaces | [Skin permeability](#skin-barrier) · [Airway clearance](#airway-clearance) |
| F03 · Sensing | [Sensing a change in temperature](#cold-sensing) |
| F04 · Coordination | [Early inflammatory signals](#early-signals) · [Recruitment into tissue](#cell-recruitment) · [Cell-specific signal reception](#interferon-response) |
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

Evidence · [Mean time in circulation](EVIDENCE.md#turnover-mean) · [Blood neutrophil half-life](EVIDENCE.md#turnover-half) · [Order of monocyte return after a temporary fall](EVIDENCE.md#monocyte-return)

**PATHOGEN** — No clinical follow-up in this entry links a measured residence time to subsequent illness.

**HOST only** — An isotope label provides a time signal. Estimating a lifespan requires assumptions about the size of the precursor pool and the delay before cells enter blood.

**Limits** — Mean lifespan and half-life are different quantities. Part of the later work reanalyzed earlier data. The monocyte study concerns another cell lineage and a response to perturbation.

Dictionary · [Cell turnover](DICTIONARY.md#read.turnover) · [Neutrophil](DICTIONARY.md#cell.neutrophil) · [Monocyte](DICTIONARY.md#cell.monocyte) · [Peripheral blood](DICTIONARY.md#site.blood)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [Recruitment into tissue](#cell-recruitment)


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

Related questions · [Wound repair](#wound-repair) · [Recruitment into tissue](#cell-recruitment)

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

Related questions · [Responses in antibody deficiency](#antibody-response) · [Recovery after illness](#clinical-recovery)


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


<a id="f04"></a>
## F04 · Coordination

**Communicate and position immune responses**

Keep distinct — rna, secreted protein, recipient activity and movement between compartments.

<a id="early-signals"></a>
### Early inflammatory signals

**Does a blood-cell response before illness distinguish who later has symptoms?**

**HOST** — Among infected influenza challenge volunteers with a baseline assay, the 14 who developed symptoms showed a stronger IL-1β response than the four without symptoms.

Evidence · [Pre-illness blood-cell IL-1β response by later symptom status](EVIDENCE.md#p06-h2)

**PATHOGEN** — Finnish surveillance counted laboratory-confirmed influenza after kidney transplantation. A separate study followed people already hospitalized with influenza. Neither report evaluated this pre-illness assay.

Evidence · [Laboratory-confirmed influenza in Finnish surveillance](EVIDENCE.md#p06-p1) · [Outcomes after hospital admission with influenza](EVIDENCE.md#p06-p3)

Supporting context · [Discrimination of bacterial illness severity at presentation](EVIDENCE.md#p06-c2)

**Separate studies** — The challenge compares symptoms conditional on infection. The registry counts detected episodes in a population at risk. The inpatient comparison begins after two additional events, illness and admission.

**Limits** — Different testing practices, care settings and selection into admission can change these comparisons. A blood signature measured during bacterial illness also has a different time origin.

Dictionary · [Coordinate an early inflammatory response](DICTIONARY.md#v2.early-response) · [Interleukin-1β](DICTIONARY.md#mol.il1b) · [Influenza](DICTIONARY.md#event.influenza)

Related questions · [Sensing a change in temperature](#cold-sensing) · [Cell response and later disease](#transplant-response) · [Recovery after illness](#clinical-recovery)

<a id="cell-recruitment"></a>
### Recruitment into tissue

**What does a blood count reveal about cells arriving at a skin injury?**

**HOST** — Paired skin samples in healthy adults had fewer neutrophils at 72 hours than at 24 hours. The combined monocyte and macrophage count was relatively stable. A separate cell assay measured directed movement.

Evidence · [Local neutrophil numbers over time](EVIDENCE.md#skin-neutrophils) · [Local monocyte and macrophage numbers](EVIDENCE.md#skin-monocytes) · [Directed cell migration](EVIDENCE.md#p01-h6)

**PATHOGEN** — In a pediatric series of leukocyte adhesion deficiency, high blood neutrophil counts coexisted with frequent reports of skin infection and poor ulcer healing.

Evidence · [Skin and soft tissue infections with poor ulcer healing](EVIDENCE.md#lad-skin)

Supporting context · [Persistent neutrophilia](EVIDENCE.md#lad-count)

**Separate studies** — Blood abundance, movement in an assay and the number of cells present in a tissue are three separate observations. Each answers a different part of the recruitment question.

**Limits** — The children did not undergo the volunteer skin study. Falling tissue counts can reflect less arrival, more loss or both. The clinical series gives no standardized wound denominator.

Dictionary · [Recruit cells into tissue](DICTIONARY.md#fn.recruit-cells-into-tissue) · [Neutrophil](DICTIONARY.md#cell.neutrophil) · [Skin](DICTIONARY.md#site.skin) · [Leukocyte adhesion deficiency type I](DICTIONARY.md#state.lad)

Related questions · [Circulating neutrophils](#neutrophil-supply) · [Wound repair](#wound-repair)

<a id="interferon-response"></a>
### Cell-specific signal reception

**Which parts of a blood-cell response are shared across cell types?**

**HOST** — After the same interferon-β stimulus, one gene cluster increased across leukocyte groups and another increased only in myeloid cells. The paired comparison involved eight donors with lupus.

Evidence · [Shared transcriptional response across cell types](EVIDENCE.md#interferon-shared) · [Transcriptional response restricted to myeloid cells](EVIDENCE.md#interferon-restricted)

**PATHOGEN** — The Swedish registry also indexed under clearance counted hospital admissions for infection in lupus. It did not measure these donor-specific cellular responses.

Evidence · [Hospitalization for infection during follow-up](EVIDENCE.md#lupus-admission)

**Related observations** — A shared stimulus can produce both a common and a cell-specific transcriptional response. Patient-level outcomes have a different unit of analysis.

**Limits** — The number of measured cells cannot increase the number of independent donors. Pooling, cell assignment and the single time point affect interpretation. The registry cannot identify which response mattered for illness.

Dictionary · [Respond to a type I interferon signal](DICTIONARY.md#fn.respond-to-type-i-interferon) · [Ex vivo stimulation with interferon beta](DICTIONARY.md#pt.ex-vivo-interferon-beta) · [Single-cell RNA expression](DICTIONARY.md#hm.single-cell-rna-expression) · [Systemic lupus erythematosus](DICTIONARY.md#is.systemic-lupus-erythematosus)

Related questions · [Early inflammatory signals](#early-signals) · [Removal of dying cells](#clearing-debris)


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

Related questions · [Antigen display and recognition](#antigen-display) · [Intestinal inflammation](#gut-regulation) · [Antibody responses during therapy](#treatment-antibodies)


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

Related questions · [Antigen display and recognition](#antigen-display) · [Responses to oral and injected antigens](#gut-vaccines) · [Inflammation during preventive care](#inflammation-followup)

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

Related questions · [Sensing a change in temperature](#cold-sensing) · [Early inflammatory signals](#early-signals)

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

Evidence · [Skin and soft tissue infections with poor ulcer healing](EVIDENCE.md#lad-skin)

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
