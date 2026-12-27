# IKHIS · Observation ledger

**Research draft · 2026-12-27 · v0.2.0**

[Overview](README.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

373 HOST · 305 PATHOGEN · 77 CONTEXT

The clinical context, event definition and denominator belong to the result. An abstract-only record may omit details available in the full paper. Estimates retain the order of the stated comparison.

[IDSA expert guidance for covered immunomodulators](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) is separate from these study summaries.

## HOST

<a id="p01-h2"></a>
### P01-H2 · Median blood neutrophil count

**6.10 vs 0.21 ×10⁹/L** P ≤ .001. Ranges 0.03–19.44 vs 0.00–1.55.

- Randomized treatment · Severe chronic neutropenia, filgrastim trial · Peripheral blood
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Immediate treatment vs observation
- Denominator — 62 of 63 vs 60 of 60 assigned
- Window — 5 vs 4 months
- Limits — Weekly medians contribute. One post-assignment exclusion. Subsequent treatment in 58 controls is a repeat period.

[Dale 1993](SOURCES.md#8490166) · DALE1993-SCN-RCT · [PMID 8490166](https://pubmed.ncbi.nlm.nih.gov/8490166/)

Prior full-text extraction · Table 2, A and B, Methods

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply)

[Measurement index and dictionary terms](MEASURES.md#p01-h2)

<a id="p01-h6"></a>
### P01-H6 · Directed cell migration

**About 50% of control migration** No interval or test in abstract.

- Patient cell assay · Congenital neutropenia after treatment · Blood neutrophils
- Index · Inborn disorder · Cell or tissue assay · Movement or uptake · Blood or serum
- Comparison — Treated congenital subgroup vs healthy controls
- Denominator — Five patients studied, assay and control denominators unspecified
- Window — After treatment, visit time unclear
- Limits — The experimental outcome is cell function. It cannot substitute for the blood count or a clinical event.

[Roesler 1991](SOURCES.md#1704852) · ROESLER1991-SCN-FUNCTION · [PMID 1704852](https://pubmed.ncbi.nlm.nih.gov/1704852/)

Abstract · Abstract, migration comparison

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply) · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#p01-h6)

<a id="p02-h2"></a>
### P02-H2 · Week 52 histologic remission, Geboes score below 2

**112/383 (29.2%) vs 32/386 (8.3%). Stratified difference 20.9 percentage points.** 95% CI 15.6–26.2 points. Nominal P &lt; .0001.

- Randomized active comparator · Ulcerative colitis in VARSITY · Colon biopsy
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Tissue structure · Intestine
- Comparison — Vedolizumab vs adalimumab
- Denominator — 383 vs 386 treated participants
- Window — Week 52
- Limits — Prespecified exploratory outcome. Cochran–Mantel–Haenszel analysis adjusts for prior anti-TNF and concurrent oral corticosteroids. Missing status counted as nonresponse. Crude subtraction gives 20.953 points.

[Peyrin-Biroulet 2021](SOURCES.md#34144047) · VARSITY · [PMID 34144047](https://pubmed.ncbi.nlm.nih.gov/34144047/)

Prior indexed extraction · Statistical analysis, histologic remission and Figure 1B

Questions · [Intestinal inflammation](ATLAS.md#gut-regulation)

[Measurement index and dictionary terms](MEASURES.md#p02-h2)

<a id="p03-h1"></a>
### P03-H1 · Lesional transepidermal water loss

**25.34 vs 33.33 g/m²/h. Difference −7.99 g/m²/h.** 95% CI −15.25 to −0.73. Nominal P = .032.

- Randomized treatment · Atopic dermatitis in ADRN-09 · Lesional skin
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Organ function · Skin
- Comparison — Dupilumab minus placebo
- Denominator — 44 vs 26 with evaluable follow-up at any visit
- Window — Day 42, randomized phase
- Limits — Multiple secondary visits. Day-specific observed denominators are unavailable. Intervening visits did not show consistent differences.

[ADRN-09](SOURCES.md#nct03389893) · ADRN-09 · [NCT03389893](https://clinicaltrials.gov/study/NCT03389893?tab=results)

Registry results · Secondary basal water loss, Day 42 Lesional, mixed model

Questions · [Skin permeability](ATLAS.md#skin-barrier)

[Measurement index and dictionary terms](MEASURES.md#p03-h1)

<a id="p04-h1"></a>
### P04-H1 · Geometric mean anti-gE antibody concentration

**12,753.2 vs 443.8 mIU/mL** 95% CIs 7,973.0–20,399.4 and 330.8–595.4.

- Randomized vaccine probe · Autologous stem cell transplant recipients in ZOE-HSCT · Serum
- Index · Acquired dysfunction · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Recombinant vaccine vs placebo
- Denominator — 82 vs 76 in the month-specific immune subset
- Window — Month 2
- Limits — Intervals are group-specific. The primary efficacy population is larger.

[ZOE-HSCT](SOURCES.md#nct01610414) · ZOE-HSCT · [NCT01610414](https://clinicaltrials.gov/study/NCT01610414?tab=results)

Registry results · Secondary anti-gE concentrations, Month 2 class and denominators

Questions · [Recall after transplantation](ATLAS.md#zoster-recall)

[Measurement index and dictionary terms](MEASURES.md#p04-h1)

<a id="p04-h6"></a>
### P04-H6 · Confirmed zoster by time-updated antibody titre

**Adjusted hazard ratio 1.037** 95% CI 0.90–1.20. P = .613.

- Longitudinal marker analysis · Autologous transplant recipients, inactivated vaccine study · Serum and clinical follow-up
- Index · Acquired dysfunction · Response linked to later events · Clinical association · Blood or serum
- Comparison — V212-001, per natural-log unit of gpELISA, across arms
- Denominator — Per-protocol subgroup, exact Cox denominator and event count unspecified
- Window — Time-varying measurements before events
- Limits — Separate treatment interaction P = .049. Completion and medication exclusions restrict the cohort. The analysis is exploratory. The vaccine differs from ZOE-HSCT.

[Boeckh 2020](SOURCES.md#32665955) · V212-001 · [PMID 32665955](https://pubmed.ncbi.nlm.nih.gov/32665955/)

Prior full-text extraction · Statistical analyses and Table 5, auto-HSCT, notes b and d

Questions · [Recall after transplantation](ATLAS.md#zoster-recall)

[Measurement index and dictionary terms](MEASURES.md#p04-h6)

<a id="p04-h7"></a>
### P04-H7 · Zoster by pre-event CD4 proliferation index

**Reported relative risk 0.81 per unit in a time-varying Cox model** 95% CI 0.69–0.95. P = .008.

- Longitudinal marker analysis · Autologous transplant recipients in the Hata trial · Blood cells and clinical follow-up
- Index · Acquired dysfunction · Response linked to later events · Clinical association · Blood or serum
- Comparison — Hata trial, per unit of stimulation index, both arms
- Denominator — 111 transplanted, all cases and contemporaneous noncases described, exact model n unavailable
- Window — Serial pre-event observations through 12 months
- Limits — Post-event values excluded. Whether later cases entered earlier risk sets is unclear. Thresholds were exploratory. Two cases preceded transplantation. A post-transplant-only estimate is unverified. The index was not randomized.

[Hata 2002](SOURCES.md#12097537) · Hata 2002 · [PMID 12097537](https://pubmed.ncbi.nlm.nih.gov/12097537/)

Prior indexed extraction · Statistical Analysis, p 27, proliferation and zoster results, pp 30–31

Questions · [Recall after transplantation](ATLAS.md#zoster-recall)

[Measurement index and dictionary terms](MEASURES.md#p04-h7)

<a id="p05-h1"></a>
### P05-H1 · Mean trough IgG

**6.6 vs 9.4 g/L** SD 1.6 vs 2.7. P = .001. No paired interval.

- Randomized crossover · Primary hypogammaglobulinemia on immunoglobulin replacement · Serum
- Index · Inborn disorder · Passive antibody · Antibody amount or binding · Blood or serum
- Comparison — Standard vs higher replacement period
- Denominator — 43 entered treatment, 41 completed both periods, table omits visit-specific n
- Window — Month 9 of each period
- Limits — The printed month 9 row resolves the visit. The discussion cites 6.5 without designating the same visit.

[Eijkhout 2001](SOURCES.md#11487483) · DUTCH-IVIG-DOSE · [PMID 11487483](https://pubmed.ncbi.nlm.nih.gov/11487483/)

Prior full-text extraction · Eijkhout Table 4, p 170, month 9, total IgG

Questions · [Replacement antibodies](ATLAS.md#replacement)

[Measurement index and dictionary terms](MEASURES.md#p05-h1)

<a id="p06-h2"></a>
### P06-H2 · Pre-illness blood-cell IL-1β response by later symptom status

**Higher response in the later symptomatic group** Authors report a significant comparison. No contrast interval in text.

- Human challenge and cell assay · Volunteers with confirmed infection after influenza challenge · Blood cells
- Index · Healthy volunteers · Controlled human infection · Cellular activity · Blood or serum
- Comparison — Symptomatic vs asymptomatic among infected volunteers
- Denominator — 14 vs 4 with a baseline assay
- Window — Baseline, symptoms during the first six days
- Limits — Several other readouts did not separate groups. The Fig 1c–d caption labels 22 symptomatic. Results give 22 infected, 18 symptomatic and 4 asymptomatic. Use the measured 14 plus 4 in Fig 6a. No digitized values.

[Papargyris 2026](SOURCES.md#42387215) · FLU27 · [PMID 42387215](https://pubmed.ncbi.nlm.nih.gov/42387215/)

Prior full-text extraction · Results and Figure 6a–b

Questions · [Early inflammatory signals](ATLAS.md#early-signals)

[Measurement index and dictionary terms](MEASURES.md#p06-h2)

<a id="turnover-mean"></a>
### turnover-mean · Estimated mean time in circulation for each volunteer

**Median of five modeled mean lifespans, 5.41 days. The corresponding median half-life was 3.75 days.** Modeled lifespans ranged from 5.08 to 8.40 days across volunteers. This range describes variation between fits.

- Human tracer study · Humans studied during steady state · Circulating neutrophils
- Index · Healthy volunteers · Physiology or tracer study · Model or inferred quantity · Blood or serum
- Comparison — Stable isotope labeling interpreted with a turnover model
- Denominator — 5 healthy male volunteers
- Window — Longitudinal labeling and follow-up at steady state
- Limits — The two summaries describe different features of a fitted distribution. Later work revisited the pool sizes assumed in this model.

[Pillay 2010](SOURCES.md#20410504) · PMID-20410504 · [PMID 20410504](https://pubmed.ncbi.nlm.nih.gov/20410504/)

Article and tables · Table 1, individual fits and median. Figure 1C–D

Questions · [Cell turnover](ATLAS.md#cell-turnover)

[Measurement index and dictionary terms](MEASURES.md#turnover-mean)

<a id="turnover-half"></a>
### turnover-half · Blood neutrophil half-life

**Estimated mean blood half-life was 0.79 days (19 hours), with a median of 0.71 days. The estimated mean transit through marrow was 5.80 days.** Between-person SD for blood half-life 0.25 days (6 hours) and for marrow transit 0.42 days.

- Tracer study and reanalysis · Healthy adults in a new tracer study · Circulating neutrophils
- Index · Healthy volunteers · Physiology or tracer study · Model or inferred quantity · Blood or serum
- Comparison — Glucose tracer data interpreted with a model accounting for marrow precursors
- Denominator — 9 healthy adults aged 20–52 years, including the outlying estimate
- Window — Steady-state turnover inferred from serial blood measurements in the glucose series
- Limits — Half-life is a model parameter distinct from mean lifespan. Relative blood and marrow pool sizes affect the estimates. The separate water series and the reanalysis of older observations do not add participants to this estimate.

[Lahoz-Beneytez 2016](SOURCES.md#27136946) · PMID-27136946 · [PMID 27136946](https://pubmed.ncbi.nlm.nih.gov/27136946/)

Article and tables · Results, glucose series and Table 2

Questions · [Cell turnover](ATLAS.md#cell-turnover)

[Measurement index and dictionary terms](MEASURES.md#turnover-half)

<a id="monocyte-return"></a>
### monocyte-return · Order of monocyte return after a temporary fall

**Classical monocytes started to reappear by four hours. Intermediate and nonclassical cells returned later.** Figure 2C displays group means and standard errors. Three people contributed the post-challenge series.

- Human inflammatory challenge · Healthy volunteers in the human challenge component · Peripheral blood
- Index · Healthy volunteers · Noninfectious challenge · Cell abundance · Blood or serum
- Comparison — Counts over time compared with pre-challenge blood
- Denominator — Three volunteers in the serial count comparison. A separate steady-state tracer comparison used four volunteers.
- Window — Acute response with serial counts beginning within hours.
- Limits — Movement and maturation both affect counts. The separate animal lineage experiment is outside this record.

[Patel 2017](SOURCES.md#28606987) · PMID-28606987 · [PMID 28606987](https://pubmed.ncbi.nlm.nih.gov/28606987/)

Article and tables · Figure 2B–D and human results on sequential repopulation.

Questions · [Cell turnover](ATLAS.md#cell-turnover)

[Measurement index and dictionary terms](MEASURES.md#monocyte-return)

<a id="airway-transport"></a>
### airway-transport · One-hour mucus clearance

**Mean one-hour clearance was 14.0% versus 7.0%.** Standard errors 2.0 and 1.5 percentage points. P = .02.

- Randomized physiological study · People with cystic fibrosis · Lower airways
- Index · Inborn disorder · Assigned treatment or comparison · Organ function · Lung
- Comparison — Hypertonic saline after placebo vs after amiloride
- Denominator — 24 randomized (12 per group). The modified intention-to-treat analysis excluded one in the placebo arm and two in the amiloride arm.
- Window — Day 26, sustained effect measured at least eight hours after treatment
- Limits — Both groups received hypertonic saline. Three participants left the endpoint analysis because of adverse events. Tracer transport and clinical illness are separate outcomes.

[Donaldson 2006](SOURCES.md#16421365) · PMID-16421365 · [PMID 16421365](https://pubmed.ncbi.nlm.nih.gov/16421365/)

Article and tables · Results, Demographic characteristics, Table 1 and Figure 2C

Questions · [Airway clearance](ATLAS.md#airway-clearance)

[Measurement index and dictionary terms](MEASURES.md#airway-transport)

<a id="cold-symptoms"></a>
### cold-symptoms · Onset of symptoms after cold exposure

**Rash appeared at about one hour and joint pain and fever at about two hours in the untreated group. Fever did not develop in controls.** Descriptive timing in one family. No interval for a group contrast.

- Human cold challenge · Untreated people with familial cold autoinflammatory syndrome · Skin and systemic symptoms
- Index · Inborn disorder · Noninfectious challenge · Symptoms or reactivity · Whole person
- Comparison — Within participants after a noninfectious challenge
- Denominator — Four affected adults and three relatives as controls. Three affected adults returned for the subsequent treatment comparison.
- Window — Initial response and follow-up through the next morning
- Limits — The three returning participants had repeat measurements. The symptoms after a noninfectious trigger cannot serve as an infection case definition.

[Hoffman 2004](SOURCES.md#15541451) · PMID-15541451 · [PMID 15541451](https://pubmed.ncbi.nlm.nih.gov/15541451/)

Article results and figures · Participant table, Results and Figures 2–3

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing)

[Measurement index and dictionary terms](MEASURES.md#cold-symptoms)

<a id="cold-sites"></a>
### cold-sites · Interleukin-1 signal across compartments

**Lesional IL-1β transcript abundance rose more than 200-fold relative to baseline skin. Tissue staining showed local protein. Serum IL-1β stayed below detection.** Serum detection limit 2 ng/L. No paired interval extracted for the skin comparison.

- Human cold challenge · People with familial cold autoinflammatory syndrome · Affected skin and serum
- Index · Inborn disorder · Noninfectious challenge · Soluble marker · Blood with paired assessment
- Comparison — Affected skin and circulating levels after challenge
- Denominator — Four affected adults and three controls. The number of evaluable biopsies for each measurement is unclear.
- Window — Skin at baseline and rash onset, serial serum through the next morning
- Limits — The skin and circulating measurements differ in both material and timing. An undetectable blood concentration could coexist with a local response.

[Hoffman 2004](SOURCES.md#15541451) · PMID-15541451 · [PMID 15541451](https://pubmed.ncbi.nlm.nih.gov/15541451/)

Article results and figures · Results, cytokine comparison in serum and skin, Figures 5–7

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing)

[Measurement index and dictionary terms](MEASURES.md#cold-sites)

<a id="cold-secretion"></a>
### cold-secretion · Early release of interleukin-1β

**Patient cells released more IL-1β under the cooler condition. The early IL-1β transcript comparison showed no clear temperature difference in either group.** Paired P &lt; .05 for increased secretion in patient samples. No between-group interval extracted.

- Primary cell assay · Monocytes from patients with familial cold autoinflammatory syndrome and controls · Blood-derived monocytes
- Index · Inborn disorder · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Cooler vs reference conditions in patient and control cells
- Denominator — Study cohort of 10 affected adults and 11 controls. The figures specify n = 6 for secretion and n = 6–7 for transcripts.
- Window — Four-hour readout
- Limits — The paired comparisons do not establish an interaction between temperature and patient group. Detectable transcript at both temperatures does not establish an increase.

[Rosengren 2007](SOURCES.md#17320940) · PMID-17320940 · [PMID 17320940](https://pubmed.ncbi.nlm.nih.gov/17320940/)

Article results and figures · Participants and Figures 1A and 2A

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing)

[Measurement index and dictionary terms](MEASURES.md#cold-secretion)

<a id="caps-activity"></a>
### caps-activity · Recurrence of inflammatory disease activity

**0 of 15 vs 13 of 16 had a disease flare.** P &lt; .001. No contrast interval in abstract.

- Randomized withdrawal · Complete responders with cryopyrin-associated periodic syndromes in part 2 of the trial · Systemic disease activity
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Whole person
- Comparison — Continued canakinumab vs placebo after initial response
- Denominator — 15 vs 16 randomized responders, drawn from 35 initially treated
- Window — Part 2, up to 24 weeks
- Limits — This is a withdrawal comparison among responders. The study distinguished return of autoinflammation from suspected infection.

[Lachmann 2009](SOURCES.md#19494217) · PMID-19494217 · [PMID 19494217](https://pubmed.ncbi.nlm.nih.gov/19494217/)

Abstract · Abstract, part 2 disease flares

Questions · [Control of inflammatory flares](ATLAS.md#fever-control)

[Measurement index and dictionary terms](MEASURES.md#caps-activity)

<a id="skin-neutrophils"></a>
### skin-neutrophils · Local neutrophil numbers over time

**Neutrophils predominated at 24 hours and their absolute numbers declined by 72 hours.** Significant fall reported. No numeric estimate transcribed from the plots.

- Sterile skin challenge · Healthy male volunteers with paired skin samples · Skin blister fluid
- Index · Healthy volunteers · Noninfectious challenge · Cell abundance · Skin
- Comparison — Separate 24-hour and 72-hour samples from the same volunteer
- Denominator — 20 enrolled, 17 with both samples
- Window — 24 to 72 hours
- Limits — Cell numbers reflect arrival and loss. The paired samples come from two sites. This reuses the study previously indexed as H3-O2.

[Jenner 2014](SOURCES.md#24603711) · JENNER2014-UCL-CANTHARIDIN-BLISTER · [PMID 24603711](https://pubmed.ncbi.nlm.nih.gov/24603711/)

Article and tables · Results, resolution phase and figures 7–8. Earlier extraction H3-O2.

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment) · [Wound repair](ATLAS.md#wound-repair) · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

[Measurement index and dictionary terms](MEASURES.md#skin-neutrophils)

<a id="skin-monocytes"></a>
### skin-monocytes · Local monocyte and macrophage numbers

**There was no detectable change in monocyte and macrophage numbers despite a shift in their surface markers.** No contrast interval extracted.

- Sterile skin challenge · Healthy male volunteers with paired skin samples · Skin blister fluid
- Index · Healthy volunteers · Noninfectious challenge · Cell abundance · Skin
- Comparison — Separate early and later samples within the same volunteers
- Denominator — 17 paired participants from 20 enrolled
- Window — 24 to 72 hours
- Limits — Stable abundance can coexist with changes in cell state. The two cell populations were reported together.

[Jenner 2014](SOURCES.md#24603711) · JENNER2014-UCL-CANTHARIDIN-BLISTER · [PMID 24603711](https://pubmed.ncbi.nlm.nih.gov/24603711/)

Article and tables · Abstract, resolution phase and earlier H3-O2 extraction

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#skin-monocytes)

<a id="gut-activation"></a>
### gut-activation · Activation of gluten-reactive T cells

**The dendritic cell–enriched fractions elicited a stronger T-cell response than the macrophage-enriched fractions.** Three donors. No pooled contrast interval was available in the figure.

- Tissue and cell assay · Duodenal tissue from people with celiac disease, with a functional assay using untreated cases · Small intestinal mucosa
- Index · Disease cohort · Cell or tissue assay · Cellular activity · Intestine
- Comparison — Dendritic cell–enriched vs macrophage-enriched fractions from intestinal biopsies
- Denominator — Three people with untreated celiac disease supplied biopsy tissue for the functional comparison.
- Window — Ex vivo functional assessment after the biopsy challenge. A single final readout time was not extracted.
- Limits — The cell fractions were enriched and still contained other cells. The assay cannot rank every cell type displaying a peptide in intact tissue.

[Ráki 2006](SOURCES.md#16890596) · PMID-16890596 · [PMID 16890596](https://pubmed.ncbi.nlm.nih.gov/16890596/)

Article and figures · Figure 6B and accompanying results, with cell composition in Figure 5B.

> [Source notice](https://www.gastrojournal.org/article/S0016508506012315/pdf#page=13) · The journal replaced Figures 1 and 2, which show tissue staining. The functional comparison here appears in Figure 6. See Gastroenterology 132 (2007), pages 826–827.

Questions · [Antigen display and recognition](ATLAS.md#antigen-display)

[Measurement index and dictionary terms](MEASURES.md#gut-activation)

<a id="node-tfh"></a>
### node-tfh · CD38 signal on germinal center follicular helper T cells

**The median difference in helper-cell CD38 fluorescence between draining and opposite nodes was 481.5 at baseline and 3,797.5 on day 5.** Instrument signal in study units. No interval extracted.

- Human vaccine probe · Healthy volunteers receiving seasonal influenza vaccine · Axillary lymph nodes
- Index · Healthy volunteers · Vaccine probe · Cell state or expression · Lymph node
- Comparison — Draining vs opposite-side lymph nodes after the same vaccination
- Denominator — 22 volunteers in the analysis, 71 successful of 84 attempted biopsies. Paired subsets vary.
- Window — Five days after vaccination
- Limits — These are local marker measurements. A blood sample could miss a local response, and markers alone do not measure delivery of help to individual B cells.

[Law 2022](SOURCES.md#35028536) · PMID-35028536 · [PMID 35028536](https://pubmed.ncbi.nlm.nih.gov/35028536/)

Article and tables · Figure 3A and Results, CD38 expression

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-tfh)

<a id="node-binding"></a>
### node-binding · Detection of vaccine-binding germinal center B cells

**Three people had detectable vaccine-binding germinal center B cells over the early sampling course through week 9.** Descriptive result. No interval was extracted.

- Serial vaccine sampling · Participants receiving seasonal influenza vaccine · Draining lymph nodes
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Lymph node
- Comparison — Serial samples from draining nodes after vaccination
- Denominator — 8 enrolled. Seven supplied analyzable node samples.
- Window — From week 1 through week 9
- Limits — Sampling a small portion of a lymph node can miss a response. Non-detection cannot establish absence of the cells.

[Turner 2020](SOURCES.md#32866963) · QIV-2018-NODE · [PMID 32866963](https://pubmed.ncbi.nlm.nih.gov/32866963/)

Article and tables · Results, Figure 2 and extended data on aspirate quality

> Source note · Seven of eight volunteers contributed usable lymph node aspirates. The 2021 sequence reanalysis and 2024 extended follow-up use the same 2018 cohort.

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-binding)

<a id="node-overlap"></a>
### node-overlap · Shared clones between node B cells and early circulating plasmablasts

**88%, 78% and 12% of vaccine-binding node sequences were clonally related to early blood plasmablasts. Across all sampled node germinal center sequences the corresponding values were 27%, 58% and 7%.** Per-person descriptive proportions. Related sequences within a person are not independent.

- Serial vaccine sampling · Participants receiving seasonal influenza vaccine · Draining lymph nodes
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood with paired assessment
- Comparison — Vaccine-responsive lymph node clones compared with plasmablasts in blood
- Denominator — Three people with clonal analyses. The denominator within each was the sampled vaccine-binding germinal center sequences.
- Window — Early blood samples and serial node samples after vaccination
- Limits — Incomplete sampling of either compartment changes the observed overlap. A shared lineage does not establish where a particular cell traveled.

[Turner 2020](SOURCES.md#32866963) · QIV-2018-NODE · [PMID 32866963](https://pubmed.ncbi.nlm.nih.gov/32866963/)

Article and tables · Figure 3B and Extended Data Figure 3D

> Source note · Seven of eight volunteers contributed usable lymph node aspirates. The 2021 sequence reanalysis and 2024 extended follow-up use the same 2018 cohort.

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-overlap)

<a id="node-persistence"></a>
### node-persistence · Persistence of antigen-specific germinal center B cells

**Two of seven had persisting vaccine-specific cells, one detected at week 13 and the other at week 17.** Descriptive result. No interval was extracted.

- Longitudinal vaccine sampling · Participants in a seasonal influenza vaccination study · Draining lymph nodes
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Lymph node
- Comparison — Serial node samples in vaccine recipients
- Denominator — Seven evaluable of the same eight volunteers as the earlier report
- Window — At least 13 weeks after vaccination
- Limits — This extends follow-up of the earlier cohort. The same person can contribute multiple sampled visits, and a negative aspirate has limited sensitivity.

[McIntire 2024](SOURCES.md#38935072) · QIV-2018-NODE · [PMID 38935072](https://pubmed.ncbi.nlm.nih.gov/38935072/)

Article and tables · Figures 1D–E and 2A–B, participant follow-up

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Persistence in blood](ATLAS.md#b-cell-memory)

[Measurement index and dictionary terms](MEASURES.md#node-persistence)

<a id="node-affinity"></a>
### node-affinity · Antibody binding within a persisting clonal lineage

**Within this lineage the two later node antibodies showed greater relative binding to the vaccine antigen. One had the highest measured affinity.** A selected example. A broader comparison is linked separately.

- Longitudinal vaccine sampling · Participants in a seasonal influenza vaccination study · Draining lymph nodes
- Index · Healthy volunteers · Functional test on a sample · Antibody amount or binding · Lymph node
- Comparison — Antibodies derived from later vs earlier related lymph node B cells
- Denominator — One highlighted lineage from one participant, four antibodies in the comparison
- Window — Week 1 blood, week 2 and week 13 node samples
- Limits — A lineage chosen for characterization cannot estimate the frequency of affinity gains across the whole response.

[McIntire 2024](SOURCES.md#38935072) · QIV-2018-NODE · [PMID 38935072](https://pubmed.ncbi.nlm.nih.gov/38935072/)

Article and tables · Figure 3A–C

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-affinity)

<a id="uptake-cells"></a>
### uptake-cells · Uptake of apoptotic cells by macrophage origin

**The authors detected no difference in uptake by macrophage origin in pooled normal serum.** No contrast interval extracted.

- Primary cell assay · People with inactive systemic lupus erythematosus (SLE) and matched healthy controls · Blood-derived macrophages
- Index · Disease cohort · Cell or tissue assay · Movement or uptake · Blood or serum
- Comparison — Patient-derived versus control-derived macrophages under the same serum conditions
- Denominator — 16 patients with inactive lupus and 16 controls matched by age and sex
- Window — Ex vivo readout. Clinical follow-up was outside the assay.
- Limits — Failure to detect a difference in this setting does not establish equivalence or describe cells in active disease.

[Bijl 2006](SOURCES.md#15919679) · PMID-15919679 · [PMID 15919679](https://pubmed.ncbi.nlm.nih.gov/15919679/)

Article and tables · Table 1 and Figure 1A

Questions · [Removal of dying cells](ATLAS.md#clearing-debris)

[Measurement index and dictionary terms](MEASURES.md#uptake-cells)

<a id="uptake-serum"></a>
### uptake-serum · Uptake of apoptotic cells by serum source

**Uptake was lower with active-disease serum than with normal serum. The uptake index correlated with C1q, C3 and C4 concentrations. No such correlation was detected for factor B.** P &lt; .05 for each of the three reported active-disease comparisons. No interval extracted.

- Primary cell assay · People with systemic lupus erythematosus (SLE) and healthy controls · Blood-derived macrophages
- Index · Disease cohort · Cell or tissue assay · Movement or uptake · Blood or serum
- Comparison — Control macrophages in patient serum vs normal human serum
- Denominator — 20 other patients contributed paired active and inactive disease samples. There were 20 normal serum comparators.
- Window — Ex vivo readout with serum from active or inactive disease
- Limits — Several soluble factors vary with disease activity. Their correlations cannot identify one responsible component. The cell-origin comparison used other participants.

[Bijl 2006](SOURCES.md#15919679) · PMID-15919679 · [PMID 15919679](https://pubmed.ncbi.nlm.nih.gov/15919679/)

Article and tables · Table 2 and Figures 2–4, effect of serum

Questions · [Removal of dying cells](ATLAS.md#clearing-debris)

[Measurement index and dictionary terms](MEASURES.md#uptake-serum)

<a id="uptake-without-serum"></a>
### uptake-without-serum · Engulfment of apoptotic material in a serum-free assay

**Patient-derived macrophages engulfed less apoptotic material than control cells.** A significant difference is reported without a contrast interval in the abstract.

- Primary cell assay · Clinically quiet but serologically active lupus and healthy controls · Blood-derived macrophages
- Index · Disease cohort · Cell or tissue assay · Movement or uptake · Blood or serum
- Comparison — Patient-derived vs control-derived macrophages
- Denominator — 18 patients and 18 controls
- Window — Cross-sectional specimen collection. Assay duration absent from abstract.
- Limits — The population, cell preparation and target material differ from the earlier serum experiment. The comparison does not establish a fixed defect across all lupus states.

[Huang 2016](SOURCES.md#26692544) · PMID-26692544 · [PMID 26692544](https://pubmed.ncbi.nlm.nih.gov/26692544/)

Abstract · Abstract, results

Questions · [Removal of dying cells](ATLAS.md#clearing-debris)

[Measurement index and dictionary terms](MEASURES.md#uptake-without-serum)

<a id="complex-blood"></a>
### complex-blood · Initial half-time of circulating model immune complexes

**Median blood half-time was 2.15 vs 5.15 minutes. Median time to 90% of maximal liver uptake was 9.0 vs 16.0 minutes.** Blood half-time ranges 1.3–6.6 vs 3.6–14 minutes. P &lt; .002 for each group comparison.

- Human tracer study · People with lupus and healthy comparison participants · Blood and abdominal organs
- Index · Disease cohort · Physiology or tracer study · Model or inferred quantity · Blood with paired assessment
- Comparison — Lupus vs healthy comparison group
- Denominator — 10 adults with lupus and 12 adult controls. Two patients also had repeat studies.
- Window — First minutes after the tracer
- Limits — The early decline in blood coincided with liver uptake. Transfer to a second compartment does not establish destruction of the material.

[Davies 1992](SOURCES.md#1430231) · PMID-1430231 · [PMID 1430231](https://pubmed.ncbi.nlm.nih.gov/1430231/)

Article results and figures · Results and Figures 1–2, initial clearance and hepatic uptake

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

[Measurement index and dictionary terms](MEASURES.md#complex-blood)

<a id="complex-spleen"></a>
### complex-spleen · Splenic uptake and retention of model complexes

**Median uptake represented 9.03% vs 23.9% of injected tracer. At 24 hours the spleen retained 39% vs 65.5% of its own peak signal.** P &lt; .02 for initial uptake and P &lt; .002 for retention. Retention ranges 24–52% vs 58–73%.

- Human tracer study · People with lupus and healthy comparison participants · Blood and abdominal organs
- Index · Disease cohort · Physiology or tracer study · Movement or uptake · Spleen
- Comparison — Lupus vs healthy comparison group
- Denominator — 10 adults with lupus and 12 adult controls in the main comparison.
- Window — First-hour uptake and retention after 24 hours
- Limits — The first percentage uses injected tracer. The second uses each organ’s earlier maximum. Neither measures total-body degradation.

[Davies 1992](SOURCES.md#1430231) · PMID-1430231 · [PMID 1430231](https://pubmed.ncbi.nlm.nih.gov/1430231/)

Article results and figures · Results, splenic uptake and retention, Figure 7A–B

Questions · [Immune complex handling](ATLAS.md#complex-clearance) · [Splenic filtration](ATLAS.md#splenic-filter)

[Measurement index and dictionary terms](MEASURES.md#complex-spleen)

<a id="complex-liver"></a>
### complex-liver · Liver signal retained relative to the peak

**Liver activity fell to 56% vs 74% of its peak. Early blood clearance was similar between groups.** P = .0002 for the liver comparison. No interval in abstract.

- Human tracer study · People with active lupus and healthy comparison participants · Liver
- Index · Disease cohort · Physiology or tracer study · Movement or uptake · Liver
- Comparison — Active lupus vs healthy comparison group
- Denominator — 10 vs 12 participants
- Window — At one hour
- Limits — This study used a different model complex with limited complement fixation. Overlap of participants with the earlier tracer report is unknown.

[Davies 2002](SOURCES.md#11953981) · PMID-11953981 · [PMID 11953981](https://pubmed.ncbi.nlm.nih.gov/11953981/)

Abstract · Abstract, results

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

[Measurement index and dictionary terms](MEASURES.md#complex-liver)

<a id="nk-lysis"></a>
### nk-lysis · Time course of natural killer cell activity

**Activity on one target recovered at two to three weeks. On other targets activity peaked at four to six weeks and approached reference levels later.** Descriptive finding. The abstract gives no interval.

- Serial cell function assays · Recipients of matched allogeneic marrow transplants · Blood natural killer cells
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Repeated functional measures with different laboratory target cells
- Denominator — 7 transplant recipients
- Window — Weeks 2–14 after transplant
- Limits — The course depended on the target used. A small historical transplant series has limited relevance to contemporary regimens.

[Rooney 1986](SOURCES.md#3513817) · PMID-3513817 · [PMID 3513817](https://pubmed.ncbi.nlm.nih.gov/3513817/)

Abstract · Abstract, results

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery)

[Measurement index and dictionary terms](MEASURES.md#nk-lysis)

<a id="nk-release"></a>
### nk-release · Release of cytotoxic granules after transplantation

**Mean percentages expressing CD107a were 24% after T-cell-depleted grafts and 54% after cord blood grafts versus 40% in healthy donors. Results after T-cell-replete grafts were similar to donors.** SEM 3, 3 and 2 percentage points, respectively. P = .0009 and P = .004 for the two contrasts with donors.

- Post-transplant cell assays · Allogeneic transplant recipients across adult donor and cord blood graft settings · Blood natural killer cells
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Each transplant group compared with healthy donors
- Denominator — 46 adult-donor pairs (32 T-cell-replete and 14 T-cell-depleted grafts) and 10 cord blood recipients. Numbers tested at this visit were not extracted.
- Window — Three months after transplantation, within serial follow-up to six months
- Limits — Graft characteristics and accompanying therapy varied together. Granule release is an intermediate measure of cell activity.

[Foley 2011](SOURCES.md#21757615) · PMID-21757615 · [PMID 21757615](https://pubmed.ncbi.nlm.nih.gov/21757615/)

Article results and figures · Methods and Figure 2, top panels

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery)

[Measurement index and dictionary terms](MEASURES.md#nk-release)

<a id="nk-cytokine"></a>
### nk-cytokine · Target-induced interferon-γ production

**Mean percentages producing interferon-γ were 5% after T-cell-replete grafts, 2% after T-cell-depleted grafts and 2% after cord blood grafts versus 9% in donors.** SEM 1, 0.8, 0.5 and 1 percentage points, respectively. P = .005, .0003 and .001 versus donors.

- Post-transplant cell assays · Allogeneic transplant recipients across adult donor and cord blood graft settings · Blood natural killer cells
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Each transplant group compared with healthy donors
- Denominator — 46 adult-donor pairs (32 T-cell-replete and 14 T-cell-depleted grafts) and 10 cord blood recipients. Numbers tested at this visit were not extracted.
- Window — Three months after transplantation, within serial follow-up to six months
- Limits — These observations share participants with the degranulation comparison. Different readouts recover at different rates. Neither result directly measures clinical outcomes.

[Foley 2011](SOURCES.md#21757615) · PMID-21757615 · [PMID 21757615](https://pubmed.ncbi.nlm.nih.gov/21757615/)

Article results and figures · Methods and Figure 2, middle panels

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery)

[Measurement index and dictionary terms](MEASURES.md#nk-cytokine)

<a id="cmv-reactivity"></a>
### cmv-reactivity · Positive CMV-specific blood assay over time

**1.2%, 2.6%, 7.7% and 28.9% of tests were positive at the respective visits.** Descriptive finding. The abstract gives no interval.

- Serial immune assay in a trial · Adult kidney transplant recipients in the CMV prophylaxis trial NCT03443869 · Blood
- Index · Acquired dysfunction · Functional test on a sample · Response classification · Blood or serum
- Comparison — Serial proportions across the two prophylaxis groups combined
- Denominator — 601 received prophylaxis. Visit-specific denominators vary.
- Window — Transplant, weeks 12, 28 and 52
- Limits — These are visit-specific proportions. They cannot establish individual transitions. The week 28 population eligible for later disease analysis is smaller.

[Limaye 2026](SOURCES.md#41321121) · NCT03443869 · [PMID 41321121](https://pubmed.ncbi.nlm.nih.gov/41321121/)

Prior full-text extraction · Abstract, serial QFT-CMV results

Questions · [Cell response and later disease](ATLAS.md#transplant-response) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-reactivity)

<a id="cvid-serology"></a>
### cvid-serology · Serum response to at least one influenza vaccine strain

**1/8, 4/8 and 9/9 respectively met the antibody response criterion.** Descriptive finding. The abstract gives no interval.

- Seasonal vaccine probe · Common variable immunodeficiency (CVID), unclassified antibody deficiency and healthy controls · Serum
- Index · Inborn disorder · Vaccine probe · Antibody activity · Blood or serum
- Comparison — CVID vs unclassified antibody deficiency vs healthy controls
- Denominator — 8, 8 and 9 people respectively
- Window — Before vaccination and three weeks later, 2013–14 season
- Limits — This is a multi-antigen laboratory criterion in small groups. It does not count clinical influenza.

[Hanitsch 2016](SOURCES.md#27055021) · PMID-27055021 · [PMID 27055021](https://pubmed.ncbi.nlm.nih.gov/27055021/)

Abstract · Abstract, results

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response)

[Measurement index and dictionary terms](MEASURES.md#cvid-serology)

<a id="cvid-tcells"></a>
### cvid-tcells · Frequency of vaccine-responsive T cells producing cytokines

**7/8 with CVID and 6/8 with unclassified deficiency had responding cell frequencies described as similar to controls.** Descriptive finding. The abstract gives no interval.

- Vaccine probe and cell assay · Same CVID and unclassified antibody deficiency groups with healthy controls · Blood T cells
- Index · Inborn disorder · Vaccine probe · Cellular activity · Blood or serum
- Comparison — Patient groups compared with the healthy reference group
- Denominator — 8 with CVID, 8 with unclassified antibody deficiency and 9 controls
- Window — Seasonal vaccination study, three-week assessment
- Limits — The report gives group summaries. A cellular response alone cannot establish clinical protection or replace the serum assay.

[Hanitsch 2016](SOURCES.md#27055021) · PMID-27055021 · [PMID 27055021](https://pubmed.ncbi.nlm.nih.gov/27055021/)

Abstract · Abstract, results

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response)

[Measurement index and dictionary terms](MEASURES.md#cvid-tcells)

<a id="cvid-blasts"></a>
### cvid-blasts · Rise in circulating plasmablasts

**One participant with CVID and most controls showed a plasmablast response.** Descriptive finding. The abstract gives no interval.

- Seasonal vaccine probe · People with CVID and healthy controls · Blood plasmablasts
- Index · Inborn disorder · Vaccine probe · Cell abundance · Blood or serum
- Comparison — After vs before vaccination in CVID and healthy comparison groups
- Denominator — The abstract does not specify the sample size.
- Window — One week after vaccination, 2018–19 season
- Limits — The positive response criterion here is a change in cell numbers. It cannot be pooled with a serum antibody threshold.

[Friedmann 2020](SOURCES.md#32330665) · PMID-32330665 · [PMID 32330665](https://pubmed.ncbi.nlm.nih.gov/32330665/)

Abstract · Abstract, results

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Persistence in blood](ATLAS.md#b-cell-memory)

[Measurement index and dictionary terms](MEASURES.md#cvid-blasts)

<a id="cvid-memory"></a>
### cvid-memory · Influenza-specific IgG-secreting cells in a blood memory B-cell assay

**One participant with CVID had a detectable response at baseline, four at week 8 and one at week 16. All tested controls had a detectable response at each visit.** Within the CVID group neither interval showed a statistically clear change in frequency.

- Serial vaccine sampling · People with CVID and unaffected comparison participants · Blood memory B cells
- Index · Inborn disorder · Vaccine probe · Cellular activity · Blood or serum
- Comparison — CVID vs unaffected participants over serial visits
- Denominator — 11 patients and 9 controls enrolled. ELISpot included 8 per group at baseline and week 8, then 7 per group at week 16.
- Window — Baseline and weeks 8 and 16
- Limits — A zero group median can coexist with individual positive tests. The test measures a response after stimulation and does not count all memory cells in tissue.

[Zhan 2021](SOURCES.md#34988341) · PMID-34988341 · [PMID 34988341](https://pubmed.ncbi.nlm.nih.gov/34988341/)

Article and tables · Figure 4B, caption and accompanying results

Questions · [Persistence in blood](ATLAS.md#b-cell-memory)

[Measurement index and dictionary terms](MEASURES.md#cvid-memory)

<a id="ms-toxoid"></a>
### ms-toxoid · Response to tetanus toxoid vaccination

**A fourfold antibody rise occurred in 23.9% vs 54.5%. The reported difference was −30.7 percentage points.** 95% CI −50.5 to −10.8 points, presented here in ascending order.

- Randomized vaccine response study · People with relapsing multiple sclerosis in VELOCE · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Ocrelizumab vs interferon beta or no disease-modifying therapy
- Denominator — 16/67 vs 18/33 met the response criterion. All 68 vs 34 randomized participants completed the immunization period.
- Window — Eight weeks after vaccination
- Limits — The 100 evaluable responses differ from the 102 trial completers. High starting titers can affect a fold-rise criterion. Vaccination timing relative to assignment also differed.

[Bar-Or 2020](SOURCES.md#32727835) · NCT02545868 · [PMID 32727835](https://pubmed.ncbi.nlm.nih.gov/32727835/)

Article results and figures · Results, patient disposition and Figure 2B

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

[Measurement index and dictionary terms](MEASURES.md#ms-toxoid)

<a id="ms-polysaccharide"></a>
### ms-polysaccharide · Response to at least five pneumococcal vaccine serotypes

**71.6% vs 100% met this study criterion.** No interval extracted for this threshold.

- Randomized vaccine response study · People with relapsing multiple sclerosis in VELOCE · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Ocrelizumab vs interferon beta or no disease-modifying therapy
- Denominator — 68 vs 34 randomized. The results text gives percentages for the five-serotype threshold without separate evaluable counts.
- Window — Four weeks after polysaccharide vaccination
- Limits — The study used a rise in serotype-specific antibody by a factor of two or by more than 1 μg/mL. This response criterion differs from that for tetanus. The result does not measure clinical protection.

[Bar-Or 2020](SOURCES.md#32727835) · NCT02545868 · [PMID 32727835](https://pubmed.ncbi.nlm.nih.gov/32727835/)

Article results and figures · Results, pneumococcal response and Figure 3B legend

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

[Measurement index and dictionary terms](MEASURES.md#ms-polysaccharide)

<a id="wound-program"></a>
### wound-program · Expression of wound-related genes across tissues

**Some wound-associated patterns were present in oral tissue before injury. Relative to each site’s own baseline, 410 genes in oral mucosa and 1,473 in skin met the study change criterion on day 3. On day 6, the counts were 0 and 1,836.** Descriptive result. No interval was extracted.

- Paired human wound study · Healthy adults in a paired buccal mucosa and skin study · Oral mucosa and skin
- Index · Healthy volunteers · Noninfectious challenge · Gene expression · Multiple sites
- Comparison — Oral mucosa compared with skin from the same individuals
- Denominator — 30 volunteers in three study groups of ten. Sample availability differs by assay. Registry enrollment was 53 overall.
- Window — Baseline on day 1 with day 3 and day 6 follow-up biopsies in different groups
- Limits — Gene counts depend on the threshold for detectable change and on tissue composition. Zero genes meeting the cutoff does not mean that the tissue had finished healing.

[Iglesias-Bartolome 2018](SOURCES.md#30045979) · NCT01078467 · [PMID 30045979](https://pubmed.ncbi.nlm.nih.gov/30045979/)

Article and tables · Figures 1–2 and human paired biopsy study design

> [Source notice](https://clinicaltrials.gov/study/NCT01078467) · The human comparison describes 30 volunteers in three groups. The registered study lists 53 participants overall. Assay and visit counts differ. Only the human tissue comparisons are used.

Questions · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#wound-program)

<a id="wound-time"></a>
### wound-time · Time to the study-defined skin healing endpoint

**Mean time was 48.7 vs 39.3 days.** P &lt; .05. No contrast interval in abstract.

- Standardized wound with matched controls · Women caring for a relative with dementia and controls matched on age and family income · Skin
- Index · Mixed populations · Noninfectious challenge · Organ function · Skin
- Comparison — Caregivers vs matched controls
- Denominator — 13 women in each group
- Window — From biopsy until the study healing criterion was reached
- Limits — The wound was standardized. Caregiving was observational, and unmeasured differences could contribute. The endpoint used photographic and local assessments.

[Kiecolt-Glaser 1995](SOURCES.md#7475659) · PMID-7475659 · [PMID 7475659](https://pubmed.ncbi.nlm.nih.gov/7475659/)

Abstract · Abstract, results

Questions · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#wound-time)

<a id="gut-oral"></a>
### gut-oral · More than fourfold increase in antibody to cholera toxin after oral vaccination

**52/63 (82.5%) vs 60/62 (96.8%) met the response definition.** No interval for the contrast in the abstract.

- Randomized vaccine probe · Healthy volunteers in a vedolizumab study · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Vedolizumab vs placebo in healthy volunteers
- Denominator — 63 vs 62 analyzed, 127 randomized
- Window — Day 74
- Limits — This secondary endpoint measures serum antibody after an oral probe. A response in the intestinal lumen was not the endpoint.

[Wyant 2015](SOURCES.md#24763133) · NCT01981616 · [PMID 24763133](https://pubmed.ncbi.nlm.nih.gov/24763133/)

Abstract and prior registry extraction · Abstract, secondary outcome. Denominators from earlier P02-H4 review.

Questions · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines)

[Measurement index and dictionary terms](MEASURES.md#gut-oral)

<a id="gut-injected"></a>
### gut-injected · Anti-HBs antibody at or above 10 IU/L after injected hepatitis B vaccination

**54/61 (88.5%) vs 56/62 (90.3%) met the response definition.** Primary noninferiority endpoint. No contrast interval transcribed here.

- Randomized vaccine probe · The same healthy volunteer study of vedolizumab · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Vedolizumab vs placebo in healthy volunteers
- Denominator — 61 vs 62 per protocol, 127 randomized
- Window — Day 74
- Limits — A prespecified concentration threshold differs from the fold-change definition for the oral probe in this trial.

[Wyant 2015](SOURCES.md#24763133) · NCT01981616 · [PMID 24763133](https://pubmed.ncbi.nlm.nih.gov/24763133/)

Abstract and prior registry extraction · Abstract, primary outcome. Denominators from earlier P02-H5 review.

Questions · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines)

[Measurement index and dictionary terms](MEASURES.md#gut-injected)

<a id="costop-primary"></a>
### costop-primary · Plasma lipopolysaccharide at month 12

**1.17 vs 1.21 EU/mL for the primary marker.** P = .261. No contrast interval extracted.

- Randomized trial substudy · Ugandan adults with HIV on stable antiretroviral therapy in the COSTOP substudy · Plasma
- Index · Acquired dysfunction · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Continued cotrimoxazole vs placebo
- Denominator — 172 randomized in the substudy. 162 attended month 12, with marker-specific availability.
- Window — 12 months
- Limits — A circulating marker is an indirect measure of intestinal passage. The result does not establish equivalence or measure malaria-specific immunity.

[Kyosiimire-Lugemwa 2020](SOURCES.md#31714954) · COSTOP · [PMID 31714954](https://pubmed.ncbi.nlm.nih.gov/31714954/)

Prior full-text extraction · Table 2, primary outcome. Earlier extraction C2-O3.

Questions · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

[Measurement index and dictionary terms](MEASURES.md#costop-primary)

<a id="costop-inflammation"></a>
### costop-inflammation · Plasma interleukin-6 during follow-up

**The model estimated 0.70 pg/mL higher IL-6 after discontinuation.** P = .006 in that model. No confidence interval extracted.

- Randomized trial substudy · Ugandan adults with HIV on stable antiretroviral therapy in the COSTOP substudy · Plasma
- Index · Acquired dysfunction · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Placebo vs continuation, longitudinal model without time interaction
- Denominator — 172 in the substudy, with variable samples across visits
- Window — Baseline and months 3, 6 and 12
- Limits — The model with a time interaction gives a different interpretation. The text and table disagree on visit-specific P values. This secondary result needs review.

[Kyosiimire-Lugemwa 2020](SOURCES.md#31714954) · COSTOP · [PMID 31714954](https://pubmed.ncbi.nlm.nih.gov/31714954/)

Prior full-text extraction · Table 3, model without time interaction. Earlier extraction C2-O3.

Questions · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

[Measurement index and dictionary terms](MEASURES.md#costop-inflammation)

<a id="hiv-hai"></a>
### hiv-hai · Seroconversion by hemagglutination inhibition

**For the three vaccine components, response proportions were 52.6%, 60.8% and 53.6% vs 2.2%, 2.2% and 4.4%, respectively.** P &lt; .0001 as reported. No contrast intervals in abstract.

- Randomized vaccine substudy · Adults living with HIV in Johannesburg, with and without stable antiretroviral treatment · Serum
- Index · Acquired dysfunction · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Inactivated influenza vaccine vs saline
- Denominator — 506 randomized, 349 on stable antiretroviral therapy. Substudy size absent from abstract.
- Window — Post-vaccination visit. Exact day absent from abstract.
- Limits — The proportions are strain-specific, ordered H1N1, H3N2 and influenza B. Participants can contribute to multiple results.

[Madhi 2011](SOURCES.md#21148531) · NCT00757900 · [PMID 21148531](https://pubmed.ncbi.nlm.nih.gov/21148531/)

Abstract · Abstract, results

Questions · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv)

[Measurement index and dictionary terms](MEASURES.md#hiv-hai)

<a id="rsv-neutralization"></a>
### rsv-neutralization · Serum RSV neutralizing antibody relative to baseline

**In MELODY the geometric mean fold rises were 149, 51 and 7. In phase 2b the values were 94, 53 and 8 at the respective visits.** 95% CIs in MELODY 131–170, 46–56 and 6–8. In phase 2b 81–109, 46–62 and 7–10.

- Serum study in two infant trials · Preterm and term infants in a phase 2b study and MELODY · Serum
- Index · Passive immunization · Passive antibody · Antibody activity · Blood or serum
- Comparison — Nirsevimab recipients compared with their pre-treatment levels
- Denominator — Baseline sera from 1,402 MELODY infants and 741 phase 2b infants, including 929 and 498 assigned nirsevimab, respectively. Follow-up samples vary by visit.
- Window — Days 31, 151 and 361 in MELODY. The phase 2b first visit was day 91.
- Limits — These overall series include infants with intervening infections. The assay reads activity from both supplied antibody and any infant response. The first visits differ by two months.

[Wilkins 2023](SOURCES.md#37095249) · RSV-2B-MELODY · [PMID 37095249](https://pubmed.ncbi.nlm.nih.gov/37095249/)

Article and tables · Results, comparison of antibody profiles by RSV status, and Extended Data Figure 1

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/38649782/) · The correction addresses a phase 2b count in Figure 6a. The fold changes here come from the longitudinal serum results in the article.

Questions · [Passive antibody in infancy](ATLAS.md#infant-antibody)

[Measurement index and dictionary terms](MEASURES.md#rsv-neutralization)

<a id="interferon-shared"></a>
### interferon-shared · Shared transcriptional response across cell types

**The investigators reported a cluster of 401 genes with increased expression across the leukocyte groups.** Thresholded gene counts. No per-gene intervals transcribed.

- Paired primary cell study · Eight people with lupus contributing blood cells · Peripheral blood mononuclear cells
- Index · Disease cohort · Cell or tissue assay · Gene expression · Blood or serum
- Comparison — Interferon-β exposure vs paired unstimulated cells
- Denominator — 8 donors in each condition. Eight assigned cell types.
- Window — One six-hour time point
- Limits — A cell contributes a measurement nested in its donor. Pooling was linked to condition. A shared RNA response cannot establish secretion of a protein.

[Kang 2018](SOURCES.md#29227470) · KANG2018-SLE-PBMC-IFNB · [PMID 29227470](https://pubmed.ncbi.nlm.nih.gov/29227470/)

Prior full-text extraction · Results, cell-type response analysis and figure 3b. Earlier extraction H1-O3.

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response)

[Measurement index and dictionary terms](MEASURES.md#interferon-shared)

<a id="interferon-restricted"></a>
### interferon-restricted · Transcriptional response restricted to myeloid cells

**A different cluster of 767 genes increased only in the assigned myeloid cell groups.** Thresholded counts depend on the expression and significance criteria.

- Paired primary cell study · Eight people with lupus contributing blood cells · Peripheral blood mononuclear cells
- Index · Disease cohort · Cell or tissue assay · Gene expression · Blood or serum
- Comparison — Interferon-β exposure vs paired unstimulated cells in the same experiment
- Denominator — 8 donors in both conditions. Eight assigned cell types.
- Window — One six-hour time point
- Limits — The clusters come from one set of donors. Computational cell labels and unequal detection across cell types affect the apparent restriction.

[Kang 2018](SOURCES.md#29227470) · KANG2018-SLE-PBMC-IFNB · [PMID 29227470](https://pubmed.ncbi.nlm.nih.gov/29227470/)

Prior full-text extraction · Results, cell-type response analysis and figure 3b. Earlier extraction H1-O3.

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response)

[Measurement index and dictionary terms](MEASURES.md#interferon-restricted)

<a id="silcaat-cd4"></a>
### silcaat-cd4 · Average CD4 count difference in SILCAAT

**An average of 53 more CD4 cells/µL with added interleukin-2.** 95% CI 40–66 cells/µL.

- Randomized trial · Adults living with HIV in SILCAAT, median baseline CD4 count 202 cells/µL · Peripheral blood
- Index · Acquired dysfunction · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Interleukin-2 plus antiretroviral therapy vs antiretroviral therapy alone
- Denominator — 849 vs 846 participants assigned
- Window — Median follow-up 7.6 years
- Limits — The mean difference across follow-up is distinct from a change at a single visit.

[INSIGHT-ESPRIT 2009](SOURCES.md#19828532) · SILCAAT · [PMID 19828532](https://pubmed.ncbi.nlm.nih.gov/19828532/)

Article and tables · Results, CD4 cell count and Figure 1, SILCAAT

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#silcaat-cd4)

<a id="esprit-cd4"></a>
### esprit-cd4 · Average CD4 count difference in ESPRIT

**An average of 159 more CD4 cells/µL with added interleukin-2.** 95% CI 145–174 cells/µL.

- Randomized trial · Adults living with HIV in ESPRIT, median baseline CD4 count 457 cells/µL · Peripheral blood
- Index · Acquired dysfunction · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Interleukin-2 plus antiretroviral therapy vs antiretroviral therapy alone
- Denominator — 2,071 vs 2,040 participants assigned
- Window — Median follow-up 7.0 years
- Limits — The mean difference across follow-up is distinct from a change at a single visit.

[INSIGHT-ESPRIT 2009](SOURCES.md#19828532) · ESPRIT · [PMID 19828532](https://pubmed.ncbi.nlm.nih.gov/19828532/)

Article and tables · Results, CD4 cell count and Figure 1, ESPRIT

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#esprit-cd4)

<a id="whim-count"></a>
### whim-count · Daily time above the neutrophil threshold

**Adjusted mean 15.0 vs 2.8 hours above the study threshold. Reported contrast 12.3 hours.** 95% CI 7.2–17.4 hours. P &lt; .001.

- Randomized placebo-controlled trial · Adolescents and adults with WHIM syndrome · Peripheral blood
- Index · Inborn disorder · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Mavorixafor vs placebo
- Denominator — 14 vs 17 assigned
- Window — Repeated 24-hour assessments over 52 weeks
- Limits — The threshold was 500 neutrophils/µL. Duration above it cannot isolate the rate of new cell production.

[Badolato 2024](SOURCES.md#38643510) · NCT03995108 · [PMID 38643510](https://pubmed.ncbi.nlm.nih.gov/38643510/)

Article and tables · Table 2, overall TATANC, and methods

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

[Measurement index and dictionary terms](MEASURES.md#whim-count)

<a id="whim-lymph"></a>
### whim-lymph · Daily time above the lymphocyte threshold

**Adjusted mean 15.8 vs 4.6 hours. Reported contrast 11.3 hours.** 95% CI 7.5–15.0 hours. P &lt; .001.

- Randomized placebo-controlled trial · Adolescents and adults with WHIM syndrome · Peripheral blood
- Index · Inborn disorder · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Mavorixafor vs placebo
- Denominator — 14 vs 17 assigned
- Window — Repeated 24-hour assessments over 52 weeks
- Limits — This measure uses a different threshold, 1,000 lymphocytes/µL. Both cell types changed with the same treatment.

[Badolato 2024](SOURCES.md#38643510) · NCT03995108 · [PMID 38643510](https://pubmed.ncbi.nlm.nih.gov/38643510/)

Article and tables · Table 2, overall TATALC

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

[Measurement index and dictionary terms](MEASURES.md#whim-lymph)

<a id="tc-grade4"></a>
### tc-grade4 · At least one grade 4 neutropenia episode

**7/173 (4.0%) vs 173/173 (100%) met the count criterion.** P &lt; .001. No interval transcribed.

- Randomized placebo-controlled trial · Women receiving docetaxel and cyclophosphamide for breast cancer in Japan · Peripheral blood
- Index · Acquired dysfunction · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Pegfilgrastim vs placebo
- Denominator — 173 vs 173 analyzed from 177 vs 174 assigned
- Window — All observed chemotherapy cycles
- Limits — People are counted once across cycles. This laboratory endpoint also enters the clinical definition of febrile neutropenia.

[Kosaka 2015](SOURCES.md#25576433) · KOSAKA-TC · [PMID 25576433](https://pubmed.ncbi.nlm.nih.gov/25576433/)

Article and tables · Efficacy results immediately before Table 2 and Figure 2

Questions · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery)

[Measurement index and dictionary terms](MEASURES.md#tc-grade4)

<a id="scid-rebuild"></a>
### scid-rebuild · CD4 recovery following transplantation

**Median CD4 counts were 1,352 vs 855 cells/μL in recipients with vs without reduced-intensity or myeloablative conditioning.** P = .02. No interval for the difference extracted.

- Prospective clinical cohort · Children with severe combined immunodeficiency receiving allogeneic transplantation · Peripheral blood
- Index · Inborn disorder · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Reduced-intensity or myeloablative conditioning vs the study’s unconditioned group
- Denominator — 100 transplant recipients, including 68 with typical SCID. Number with evaluable one-year CD4 counts by group not extracted.
- Window — One year after transplants performed in 2010–2014
- Limits — Conditioning was observational. Other one-year measures, including naive T-cell levels and repertoire breadth, did not show the same comparison.

[Heimall 2017](SOURCES.md#29021228) · NCT01186913 · [PMID 29021228](https://pubmed.ncbi.nlm.nih.gov/29021228/)

Article and tables · Results, immune reconstitution and Figure 4D

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution)

[Measurement index and dictionary terms](MEASURES.md#scid-rebuild)

<a id="gut-citrulline"></a>
### gut-citrulline · Citrulline trajectory during intensive treatment

**Mean citrulline reached a low point around day 12 and had only partly recovered at discharge.** Descriptive result. No interval was extracted.

- Longitudinal treatment cohort · People receiving conditioning for an autologous blood stem cell transplant · Plasma
- Index · Acquired dysfunction · Treatment in clinical care · Soluble marker · Blood or serum
- Comparison — During conditioning vs preconditioning baseline
- Denominator — 29 transplant recipients
- Window — Serial sampling from before treatment through discharge
- Limits — The abstract’s concentration units require verification. The direction and timing are retained without transcribing a potentially misleading scale.

[Herbers 2008](SOURCES.md#18587437) · HERBERS-2008 · [PMID 18587437](https://pubmed.ncbi.nlm.nih.gov/18587437/)

Abstract · Abstract, serial measurements

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury)

[Measurement index and dictionary terms](MEASURES.md#gut-citrulline)

<a id="cilia-function"></a>
### cilia-function · Pulmonary clearance findings during a diagnostic tracer test

**57/239 tests suggested ciliary dysfunction, 25 were inconclusive and 157 were classified as normal or inconsistent with primary disease.** Descriptive result. No interval was extracted.

- Clinical physiology test · People aged 4 to 75 referred for evaluation of ciliary dysfunction · Lung
- Index · Disease cohort · Physiology or tracer study · Organ function · Lung
- Comparison — Distribution of transport test results in a referred population
- Denominator — 239 referred patients
- Window — Diagnostic assessment
- Limits — The first category includes primary or secondary dysfunction. A diagnostic referral series does not estimate disease prevalence.

[Munkholm 2015](SOURCES.md#26179226) · MUNKHOLM-PRMC · [PMID 26179226](https://pubmed.ncbi.nlm.nih.gov/26179226/)

Article and tables · Table 1, all age groups

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#cilia-function)

<a id="dermatitis-burden"></a>
### dermatitis-burden · Surface Staphylococcus aureus abundance

**The geometric mean ratio for the surface measurement was 0.033.** 95% CI 0.008–0.131. P &lt; .001.

- Randomized treatment · People with moderate or severe atopic dermatitis · Lesional skin
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Organism or burden · Skin
- Comparison — Dupilumab vs placebo
- Denominator — 45 vs 26 in the outcome population
- Window — Day 28 in the blinded period
- Limits — The surface assay is distinct from a clinical skin infection diagnosis. Other time points and laboratory methods use different estimates.

[ADRN-09](SOURCES.md#nct03389893) · ADRN-09 · [NCT03389893](https://clinicaltrials.gov/study/NCT03389893?tab=results)

Registry results · Primary outcome at day 28, ClinicalTrials.gov results and earlier P03-H4 extraction.

Questions · [Carriage and clinical disease](ATLAS.md#skin-carriage)

[Measurement index and dictionary terms](MEASURES.md#dermatitis-burden)

<a id="saliva-iga"></a>
### saliva-iga · Salivary IgA binding the whole spike protein

**Reported concentrations were 1.423 ng/mL at baseline and 2.938 ng/mL at week four.** Visit-specific 95% CIs 1.235–1.611 and 1.840–4.035. No paired contrast interval extracted.

- Serial vaccine study · Healthcare workers in Nagasaki following mRNA vaccination · Saliva
- Index · Healthy volunteers · Vaccine probe · Antibody amount or binding · Oral or salivary
- Comparison — After vaccination vs each participant’s baseline
- Denominator — 57 participants
- Window — Before vaccination and at weeks 1, 2 and 4, March–April 2021
- Limits — The IgA result depended on the antigen used. The same pattern was not seen with the S1 component alone.

[Ota 2024](SOURCES.md#38056502) · OTA-SALIVA · [PMID 38056502](https://pubmed.ncbi.nlm.nih.gov/38056502/)

Article and tables · Figure 1A–C and accompanying text

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies)

[Measurement index and dictionary terms](MEASURES.md#saliva-iga)

<a id="community-iga"></a>
### community-iga · Mucosal antibody after vaccination

**210/338 had detectable antigen-specific IgA. IgA levels were higher in those previously infected.** P &lt; .001 for the prior infection comparison.

- Prospective surveillance after vaccination · Healthcare workers after three vaccine doses in the Swedish COMMUNITY cohort · Mucosal samples
- Index · Vaccinated cohort · Vaccine probe · Antibody amount or binding · Airway
- Comparison — At enrollment, with comparison by prior infection history
- Denominator — 338 participants
- Window — January–February 2022, baseline and four weeks of screening
- Limits — No unvaccinated group. Post-vaccine measurements reflect several previous exposures. The assay cannot isolate the contribution of the most recent dose.

[Havervall 2022](SOURCES.md#36103621) · COMMUNITY-2022 · [PMID 36103621](https://pubmed.ncbi.nlm.nih.gov/36103621/)

Article and tables · Figure 1B and text on baseline detection

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies)

[Measurement index and dictionary terms](MEASURES.md#community-iga)

<a id="sepsis-output"></a>
### sepsis-output · TNF-α released by blood cells following a microbial signal

**Median 171 versus 266 pg/mL** IQR 76–400 versus 73–523 pg/mL. P = 0.42.

- Prospective observational cohort with serial blood sampling · Adults with severe sepsis in intensive care · Whole blood
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Patients without versus with a later secondary infection
- Denominator — 53 without and 19 with secondary infection had early output measurements
- Window — Days 1–2 after diagnosis
- Limits — The wide distributions overlap. Later measurements are available for fewer people and can follow the start of an infection.

[Drewry 2016](SOURCES.md#27760554) · DREWRY-SEPSIS · [PMID 27760554](https://pubmed.ncbi.nlm.nih.gov/27760554/)

Article and tables · Table 3, TNF-α, sample A

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness)

[Measurement index and dictionary terms](MEASURES.md#sepsis-output)

<a id="icu-output"></a>
### icu-output · Stimulated production of TNF-α, IL-1β and IL-6

**Patients had lower TNF-α, IL-1β and IL-6 release than healthy controls. Within the ICU, output showed no clear separation by later infection.** Figure 1 shows distributions. Only 10 patients developed the endpoint.

- Prospective cohort with an ex vivo test · Consecutive intensive care patients with evidence of systemic inflammation and matched healthy controls · Whole blood
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Critical illness versus healthy controls, then within intensive care by subsequent infection
- Denominator — 73 critically ill adults and 18 healthy controls matched on age and sex
- Window — First morning after admission
- Limits — Between-population differences do not establish discrimination between people with the same acute illness.

[van Vught 2015](SOURCES.md#25895151) · VAN-VUGHT-ICU · [PMID 25895151](https://pubmed.ncbi.nlm.nih.gov/25895151/)

Article and tables · Author thesis, chapter 4, Figure 1 and Table 1

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness)

[Measurement index and dictionary terms](MEASURES.md#icu-output)

<a id="resection-tnf"></a>
### resection-tnf · Stimulated monocyte TNF release normalized to protein content

**Median 39.2 versus 48.1 pg/mL per μg** IQR 25.8–49.6 versus 34.8–82.4. Overall time trend P = 0.028.

- Prospective perioperative study with prespecified pneumonia criteria · Adults undergoing elective lung resection · Blood monocytes
- Index · Disease cohort · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Before surgery versus 48 hours after surgery
- Denominator — 40 before surgery, 38 at 48 hours
- Window — Preoperative visit to 48 hours after resection
- Limits — The reported trend spans four samples. Surgery combines tissue injury, anesthesia, medication and changes in circulating cells.

[Jones 2014](SOURCES.md#25478189) · JONES-RESECTION · [PMID 25478189](https://pubmed.ncbi.nlm.nih.gov/25478189/)

Article and tables · Table 2, TNF row and footnote

Questions · [Responses after tissue injury](ATLAS.md#surgery-response)

[Measurement index and dictionary terms](MEASURES.md#resection-tnf)

<a id="resection-uptake"></a>
### resection-uptake · Share of tested neutrophils ingesting at least two particles

**Median 84% at baseline and 79% at 48 hours** IQR 73–91% versus 63–87%. Four-visit trend P = 0.047.

- Prospective perioperative study with prespecified pneumonia criteria · Adults undergoing elective lung resection · Blood neutrophils
- Index · Disease cohort · Cell or tissue assay · Movement or uptake · Blood or serum
- Comparison — Before surgery versus 48 hours after surgery
- Denominator — 40-person cohort. Visit-specific assay counts unclear.
- Window — Preoperative visit to 48 hours after resection
- Limits — The authors did not find evidence that uptake distinguished pneumonia groups. Ingestion leaves the fate of material inside cells unresolved.

[Jones 2014](SOURCES.md#25478189) · JONES-RESECTION · [PMID 25478189](https://pubmed.ncbi.nlm.nih.gov/25478189/)

Article and tables · Results, phagocytosis and pneumonia associations

Questions · [Responses after tissue injury](ATLAS.md#surgery-response)

[Measurement index and dictionary terms](MEASURES.md#resection-uptake)

<a id="resection-il6"></a>
### resection-il6 · Stimulated monocyte IL-6 release normalized to protein by later pneumonia status

**Median 525 versus 298 pg/mL per μg** IQR 347–823 versus 115–532. P = 0.040.

- Prospective perioperative study with prespecified pneumonia criteria · Adults undergoing elective lung resection · Blood monocytes
- Index · Disease cohort · Cell or tissue assay · Clinical association · Blood or serum
- Comparison — Subsequent pneumonia versus no pneumonia
- Denominator — 14 meeting and 26 not meeting the clinical definition in a 40-person cohort
- Window — 24 hours after resection
- Limits — An exploratory comparison among many markers. Lung changes might already have been underway at sampling.

[Jones 2014](SOURCES.md#25478189) · JONES-RESECTION · [PMID 25478189](https://pubmed.ncbi.nlm.nih.gov/25478189/)

Article and tables · Table 4A, monocyte IL-6 at 24 hours

Questions · [Responses after tissue injury](ATLAS.md#surgery-response)

[Measurement index and dictionary terms](MEASURES.md#resection-il6)

<a id="urate-protein"></a>
### urate-protein · Release of inflammatory proteins according to the physical state of urate

**The crystal comparison showed higher TNF-α and IL-8. Soluble urate showed no clear difference in the panel.** 95% CI for crystal minus control, 5 to 724 fg/mL for TNF-α and 1,008 to 2,092 fg/mL for IL-8. Adjusted P = 0.047 and 0.0002.

- Paired study of responses to soluble and crystalline urate · Healthy human blood donors · Whole blood
- Index · Healthy volunteers · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Crystalline urate or dissolved urate versus vehicle
- Denominator — 8 paired samples for protein release
- Window — Early response over hours
- Limits — IL-1β varied widely. This short whole-blood comparison does not test the effect of prolonged exposure on a later response.

[Brovold 2019](SOURCES.md#31324844) · PMID-31324844 · [PMID 31324844](https://pubmed.ncbi.nlm.nih.gov/31324844/)

Article and tables · Figure 4A–E and accompanying results

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Measurement index and dictionary terms](MEASURES.md#urate-protein)

<a id="urate-history"></a>
### urate-history · Cytokine output on subsequent stimulation

**The authors reported greater proinflammatory output and lower IL-1 receptor antagonist production following exposure.** No contrast interval reported in the abstract.

- Ex vivo comparison of responses after prior urate exposure · People with gout and healthy volunteers · Blood mononuclear cells
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Prior soluble urate exposure versus control in healthy donor cells
- Denominator — Sample count unavailable in abstract
- Window — A later response after prior exposure
- Limits — The study asks about a later response in separated cells. Differences in the physical state of urate across studies remain possible.

[Crișan 2016](SOURCES.md#25649144) · PMID-25649144 · [PMID 25649144](https://pubmed.ncbi.nlm.nih.gov/25649144/)

Abstract · Abstract, ex vivo comparison

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Measurement index and dictionary terms](MEASURES.md#urate-history)

<a id="urate-monocytes"></a>
### urate-monocytes · IL-1β release and inflammasome measurements

**The authors observed IL-1β release with precipitated urate. They saw no clear difference in monocyte IL-1β output by gout status.** No contrast interval reported in the abstract.

- Experimental study with a patient comparison · People with gout and healthy comparators · Blood monocytes
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Gout versus control. A separate experiment compared urate forms.
- Denominator — 15 people with gout and 16 healthy individuals in the patient comparison
- Window — At sampling and following ex vivo exposure
- Limits — The patient denominator does not specify how many donors contributed to each experimental contrast. The study also found no priming effect of prolonged soluble exposure.

[Alberts 2019](SOURCES.md#30824640) · PMID-30824640 · [PMID 30824640](https://pubmed.ncbi.nlm.nih.gov/30824640/)

Abstract · Abstract, patient and experimental results

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Measurement index and dictionary terms](MEASURES.md#urate-monocytes)

<a id="gout-recurrence"></a>
### gout-recurrence · Participants reporting at least one new gout flare

**15–27% across the six canakinumab arms versus 44% with colchicine** Reported odds ratios ranged from 0.22 to 0.47 across arms. This was a secondary endpoint.

- Double-blind randomized trial · Adults with gout starting allopurinol at 75 centers in 16 countries · Clinical joint symptoms
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Joint
- Comparison — Six canakinumab groups versus colchicine
- Denominator — 432 randomized across seven groups
- Window — First 16 weeks
- Limits — The range describes different groups. The trial studied inflammatory flares during treatment initiation and did not measure a change in crystal sensing.

[Schlesinger 2011](SOURCES.md#21540198) · NCT00819585 · [PMID 21540198](https://pubmed.ncbi.nlm.nih.gov/21540198/)

Article and tables · Table 2 and Results, secondary clinical outcomes

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Measurement index and dictionary terms](MEASURES.md#gout-recurrence)

<a id="fmf-control"></a>
### fmf-control · Resolution of the initial flare without a new flare during the randomized period

**61.29% versus 6.25%** Registry Fisher exact P &lt; 0.0001.

- Randomized double-blind treatment during a flare · Participants with genetically confirmed colchicine-resistant familial Mediterranean fever · Systemic symptoms and circulating protein
- Index · Inborn disorder · Assigned treatment or comparison · Multiple readouts · Whole person
- Comparison — Canakinumab versus placebo
- Denominator — 31 assigned to canakinumab and 32 to placebo
- Window — Randomized period to week 16
- Limits — The response combines physician assessment and C-reactive protein with freedom from further flares. Escalation analyses answer a different question.

[CLUSTER](SOURCES.md#nct02059291) · NCT02059291 · [NCT02059291](https://clinicaltrials.gov/study/NCT02059291?tab=results)

Registry results · Primary outcome, Epoch 2, FMF pair of groups

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#fmf-control)

<a id="mkd-control"></a>
### mkd-control · Resolution of the initial flare without a new flare during the randomized period

**35.14% versus 5.71%** Registry Fisher exact P = 0.0020.

- Randomized double-blind treatment during a flare · Participants with genetically confirmed mevalonate kinase deficiency · Systemic symptoms and circulating protein
- Index · Inborn disorder · Assigned treatment or comparison · Multiple readouts · Whole person
- Comparison — Canakinumab versus placebo
- Denominator — 37 assigned to canakinumab and 35 to placebo
- Window — Randomized period to week 16
- Limits — The response combines physician assessment and C-reactive protein with freedom from further flares. Escalation analyses answer a different question.

[CLUSTER](SOURCES.md#nct02059291) · NCT02059291 · [NCT02059291](https://clinicaltrials.gov/study/NCT02059291?tab=results)

Registry results · Primary outcome, Epoch 2, MKD pair of groups

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#mkd-control)

<a id="traps-control"></a>
### traps-control · Resolution of the initial flare without a new flare during the randomized period

**45.45% versus 8.33%** Registry Fisher exact P = 0.0050.

- Randomized double-blind treatment during a flare · Participants with genetically confirmed TNF receptor-associated periodic syndrome · Systemic symptoms and circulating protein
- Index · Inborn disorder · Assigned treatment or comparison · Multiple readouts · Whole person
- Comparison — Canakinumab versus placebo
- Denominator — 22 assigned to canakinumab and 24 to placebo
- Window — Randomized period to week 16
- Limits — The response combines physician assessment and C-reactive protein with freedom from further flares. Escalation analyses answer a different question.

[CLUSTER](SOURCES.md#nct02059291) · NCT02059291 · [NCT02059291](https://clinicaltrials.gov/study/NCT02059291?tab=results)

Registry results · Primary outcome, Epoch 2, TRAPS pair of groups

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#traps-control)

<a id="fmf-extension"></a>
### fmf-extension · Flare counts during longer observation

**35/60 (58.3%) had no flare and 23/60 (38.3%) had one flare.** Descriptive result. No interval was extracted.

- Open-label extension · Participants with colchicine-resistant familial Mediterranean fever continuing in CLUSTER · Clinical symptoms and blood markers
- Index · Immunomodulatory therapy · Treatment in clinical care · Multiple readouts · Whole person
- Comparison — Within the continuing cohort
- Denominator — 60 entered the extension, 57 completed it
- Window — 72-week extension following week 40
- Limits — Treatment changed over time. Absence of flares in this period is a different endpoint from the randomized definition.

[Ozen 2020](SOURCES.md#32571870) · NCT02059291 · [PMID 32571870](https://pubmed.ncbi.nlm.nih.gov/32571870/)

Article and tables · Results, efficacy in Epoch 4

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#fmf-extension)

<a id="adjuvant-signal"></a>
### adjuvant-signal · Serum IL-6 and TNF-α fold changes

**Across groups, IL-6 rose 1.6- to 4-fold and TNF-α rose 1.7- to 2-fold.** The ranges span formulations. They are not confidence intervals.

- Randomized phase II formulation trial with a nested response study · Healthy adults aged 18–45 without prior hepatitis B immunity · Serum
- Index · Healthy volunteers · Vaccine probe · Soluble marker · Blood or serum
- Comparison — Five adjuvant formulations with the same hepatitis B surface antigen
- Denominator — 291 in the per-protocol innate cohort across five groups, drawn from 713 vaccinated participants
- Window — One day after first vaccination relative to baseline
- Limits — These transient systemic changes cannot identify which cells or receptors initiated the response.

[Burny 2017](SOURCES.md#28855902) · NCT00805389 · [PMID 28855902](https://pubmed.ncbi.nlm.nih.gov/28855902/)

Article and tables · Table 1, Figure 3 and cytokine response text citing Figure S1B

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Early inflammatory signals](ATLAS.md#early-signals)

[Measurement index and dictionary terms](MEASURES.md#adjuvant-signal)

<a id="adjuvant-repeat"></a>
### adjuvant-repeat · Association of early inflammatory measurements with later antigen-specific responses

**A component of the response after dose two was associated with both antibody and CD4 responses. The association was no longer apparent after including adaptive responses to dose one.** P &lt; 0.001 for the second component before that adjustment. Earlier adaptive responses remained associated at P ≤ 0.04.

- Randomized phase II formulation trial with a nested response study · Healthy adults aged 18–45 without prior hepatitis B immunity · Blood T cells and serum proteins
- Index · Healthy volunteers · Vaccine probe · Model or inferred quantity · Blood or serum
- Comparison — Models with and without responses to the first dose
- Denominator — 256 with complete data for the clinical laboratory and serum models
- Window — Day 14 CD4 response, day 30 antibody, early signals after dose two and day 44 responses
- Limits — The analysis used multiple correlated markers. Adjustment for an intermediate response changes the question and cannot establish how an adjuvant works.

[Burny 2017](SOURCES.md#28855902) · NCT00805389 · [PMID 28855902](https://pubmed.ncbi.nlm.nih.gov/28855902/)

Article and tables · Figure 4B and following paragraph on Table S2

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#adjuvant-repeat)

<a id="lad2-skin"></a>
### lad2-skin · Neutrophil recruitment into a skin test site

**Less than 6% of the reference response** No contrast interval reported in the abstract.

- Single-patient functional and kinetic study · One person with type II leukocyte adhesion deficiency · Skin
- Index · Inborn disorder · Noninfectious challenge · Movement or uptake · Skin
- Comparison — Patient relative to study reference values
- Denominator — One patient and published comparison values
- Window — Skin recruitment assessment
- Limits — This single-patient demonstration concerns type II. It cannot quantify migration in the type I clinical series.

[Price 1994](SOURCES.md#8068953) · PMID-8068953 · [PMID 8068953](https://pubmed.ncbi.nlm.nih.gov/8068953/)

Abstract · Abstract, skin measurements

Questions · [Cell turnover](ATLAS.md#cell-turnover) · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#lad2-skin)

<a id="lad2-kinetics"></a>
### lad2-kinetics · Disappearance and estimated replacement of circulating neutrophils

**Estimated half-life 3.2 hours against a 7-hour reference. Estimated turnover was about eight times the reference.** No contrast interval reported in the abstract.

- Single-patient functional and kinetic study · One person with type II leukocyte adhesion deficiency · Circulating labeled neutrophils
- Index · Inborn disorder · Physiology or tracer study · Model or inferred quantity · Blood or serum
- Comparison — Patient relative to study reference values
- Denominator — One patient and published comparison values
- Window — Blood kinetic follow-up
- Limits — Disappearance of labeled cells is a kinetic observation. Compensation, distribution and survival may each contribute to the result.

[Price 1994](SOURCES.md#8068953) · PMID-8068953 · [PMID 8068953](https://pubmed.ncbi.nlm.nih.gov/8068953/)

Abstract · Abstract, kinetic study

Questions · [Cell turnover](ATLAS.md#cell-turnover) · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#lad2-kinetics)

<a id="skin-eotaxin"></a>
### skin-eotaxin · Cells appearing in skin after local chemokine exposure

**Eosinophils accumulated in both groups. Early neutrophil infiltration was also reported.** No contrast interval reported in the abstract.

- Controlled local challenge with serial skin biopsies · Volunteers with and without atopy · Skin
- Index · Mixed populations · Noninfectious challenge · Cell abundance · Skin
- Comparison — Two eotaxins with allergen and diluent controls
- Denominator — Participant count unavailable in abstract
- Window — Early and later skin response through 24 hours
- Limits — The mixed infiltrate can include indirectly recruited cells. The study did not measure infection.

[Menzies-Gow 2002](SOURCES.md#12193745) · PMID-12193745 · [PMID 12193745](https://pubmed.ncbi.nlm.nih.gov/12193745/)

Abstract · Abstract, biopsies

Questions · [Local signals and cell arrival](ATLAS.md#local-signals)

[Measurement index and dictionary terms](MEASURES.md#skin-eotaxin)

<a id="skin-eotaxin-receptor"></a>
### skin-eotaxin-receptor · Neutrophil responsiveness in a separate cell test

**Despite detectable surface CCR3 in blood, the investigators could not demonstrate a functional neutrophil response to eotaxin in vitro.** No contrast interval reported in the abstract.

- Controlled local challenge with serial skin biopsies · Volunteers with and without atopy · Blood neutrophils
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Surface detection and functional response to the same signal
- Denominator — Participant count unavailable in abstract
- Window — Cell assessment separate from the biopsy series
- Limits — The cell test lacks much of the tissue environment. A negative readout cannot rule out all direct effects in tissue.

[Menzies-Gow 2002](SOURCES.md#12193745) · PMID-12193745 · [PMID 12193745](https://pubmed.ncbi.nlm.nih.gov/12193745/)

Abstract · Abstract, functional comparison

Questions · [Local signals and cell arrival](ATLAS.md#local-signals)

[Measurement index and dictionary terms](MEASURES.md#skin-eotaxin-receptor)

<a id="skin-ccl5"></a>
### skin-ccl5 · Time course of eosinophil accumulation

**At 24 hours, 110 versus 113 eosinophils per mm². Recruitment was evident by 30 minutes in the allergic group and absent at the first two visits in the nonallergic group.** Reported spreads ±24 versus ±38. The abstract does not specify the spread statistic.

- Local challenge with biopsies at three times · Allergic and nonallergic participants · Skin
- Index · Mixed populations · Noninfectious challenge · Cell abundance · Skin
- Comparison — Nonallergic versus allergic participants after a local CCL5 signal
- Denominator — Group sizes unavailable in abstract
- Window — 30 minutes, 6 hours and 24 hours
- Limits — Similar late measurements obscure differences in onset. The response to one chemokine cannot be assigned to all such signals.

[Beck 1997](SOURCES.md#9300720) · PMID-9300720 · [PMID 9300720](https://pubmed.ncbi.nlm.nih.gov/9300720/)

Abstract · Abstract, timing and peak counts

Questions · [Local signals and cell arrival](ATLAS.md#local-signals)

[Measurement index and dictionary terms](MEASURES.md#skin-ccl5)

<a id="informs-count"></a>
### informs-count · Absolute lymphocyte count

**Mean count fell about 70% within two weeks and remained around 0.5 × 10⁹/L during treatment.** SD during treatment 0.3 × 10⁹/L.

- INFORMS randomized trial, secondary safety analysis of continuous dose and placebo groups · People with primary progressive multiple sclerosis at 148 centers in 18 countries · Peripheral blood
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Fingolimod relative to pretreatment count
- Denominator — 336 received the study dose throughout the analysis, 487 received placebo
- Window — First two weeks and during treatment
- Limits — This is a blood count under monitoring and treatment interruption rules. The study did not count the total lymphocyte pool.

[Fox 2019](SOURCES.md#31511330) · NCT00731692 · [PMID 31511330](https://pubmed.ncbi.nlm.nih.gov/31511330/)

Article and tables · Figure 1A and accompanying text

> Catalog note · The registry title describes an extension. This report identifies the same registration for INFORMS and provides the randomized core comparison. Keep its core and extension results separate.

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

[Measurement index and dictionary terms](MEASURES.md#informs-count)

<a id="fingolimod-return"></a>
### fingolimod-return · Circulating lymphocyte recovery

**Mean count exceeded the lower limit of normal in six to eight weeks and reached 80% of baseline by three months.** No contrast interval reported in the abstract.

- Pooled post-treatment follow-up · People with multiple sclerosis followed after fingolimod discontinuation · Blood
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell abundance · Blood or serum
- Comparison — After discontinuation relative to pretreatment baseline
- Denominator — 538 in the follow-up group. Counts at each visit unspecified.
- Window — Six to eight weeks and three months after discontinuation
- Limits — The follow-up group came from a different analysis. Crossing the reference limit and returning to personal baseline are distinct.

[Francis 2014](SOURCES.md#23950550) · FINGOLIMOD-FOLLOWUP · [PMID 23950550](https://pubmed.ncbi.nlm.nih.gov/23950550/)

Abstract · Abstract, group C and recovery

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

[Measurement index and dictionary terms](MEASURES.md#fingolimod-return)

<a id="exercise-lymphocytes"></a>
### exercise-lymphocytes · Immediate changes in circulating cell counts

**Mean increases of 19% in CD3 T cells, 24% in CD8 T cells and 63% in natural killer cells** SD 16%, 23% and 82%, respectively. Time-by-condition interactions P &lt; 0.05.

- Randomized crossover comparison of acute exercise with seated rest · People with spinal cord injury · Circulating leukocyte subsets
- Index · Disease cohort · Physiology or tracer study · Cell abundance · Blood or serum
- Comparison — Change across the exercise visit with a time-matched control visit
- Denominator — Eight participants completed both conditions.
- Window — Before, immediately after exercise and 90 minutes into recovery
- Limits — Changes are within the exercise visit. Mean natural killer counts were 191, 312 and 164 in the reported scale, vs 197, 157 and 223 during the seated visit. Counts alone cannot locate the tissue of origin.

[Jackson 2022](SOURCES.md#36158229) · PMID-36158229 · [PMID 36158229](https://pubmed.ncbi.nlm.nih.gov/36158229/)

Article and tables · Table 2, CD3, CD8 and natural killer cell rows, and abstract for percentage changes

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#exercise-lymphocytes)

<a id="exercise-monocytes"></a>
### exercise-monocytes · Change in the CD16-positive CD14-dim monocyte subset during recovery

**The mean individual change during recovery was −27%. In the table scale, group means at baseline, after exercise and in recovery were 12, 16 and 12.** SD of the percentage change 38%. Group SDs were 3, 4 and 5, respectively.

- Randomized crossover comparison of acute exercise with seated rest · People with spinal cord injury · Circulating leukocyte subsets
- Index · Disease cohort · Physiology or tracer study · Cell abundance · Blood or serum
- Comparison — Recovery compared with the immediate post-exercise value
- Denominator — Eight participants completed both conditions.
- Window — End of exercise to 90 minutes later
- Limits — Counts in the corresponding seated condition averaged 12, 10 and 14. The exercise group returned to its rounded baseline mean. A mean of individual changes differs from a change calculated from group means.

[Jackson 2022](SOURCES.md#36158229) · PMID-36158229 · [PMID 36158229](https://pubmed.ncbi.nlm.nih.gov/36158229/)

Article and tables · Table 2, nonclassical monocyte row, and abstract for percentage change

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#exercise-monocytes)

<a id="skin-remains"></a>
### skin-remains · Remaining skin lymphocytes when circulating T cells were undetectable

**Viable memory T cells remained in sampled skin, including both CD4 and CD8 cells, despite loss of detectable circulating T cells.** Descriptive result. No interval was extracted.

- Treated case series with paired tissue assessments · Patients with refractory leukemic cutaneous T-cell lymphoma · Blood and skin biopsies
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell abundance · Blood with paired assessment
- Comparison — Before and after alemtuzumab in the two compartments
- Denominator — 18 people in the treatment series. The tissue analyses used subsets.
- Window — After treatment, response-dependent treatment length
- Limits — Some skin cells expressed markers of regulatory T cells. Phenotype and survival in the sampled sites establish neither long-term behavior nor protection.

[Clark 2012](SOURCES.md#22261031) · CLARK-CTCL · [PMID 22261031](https://pubmed.ncbi.nlm.nih.gov/22261031/)

Article and figures · Figure 2A–C and results on remaining skin T cells

Questions · [Persistence in skin](ATLAS.md#resident-cells)

[Measurement index and dictionary terms](MEASURES.md#skin-remains)

<a id="skin-origin"></a>
### skin-origin · Persistence of T cells of recipient origin

**A subset of recipients retained host T cells in skin despite complete donor T-cell chimerism in blood. Persistence varied substantially among recipients.** No contrast interval reported in the abstract.

- Comparison of donor and host cell origin following transplantation · Recipients of allogeneic hematopoietic stem cell transplantation after intensive conditioning · Skin, blood and bone marrow
- Index · Acquired dysfunction · Reconstitution or replacement · Clonal composition · Multiple sites
- Comparison — Recipient and donor origin in skin relative to blood
- Denominator — 26 transplant recipients in the patient analysis
- Window — Long-term follow-up after transplantation
- Limits — The abstract supplies no fraction with persistence. Some cells showed potential to exit tissue. Origin is a different criterion from a marker profile.

[de Almeida 2022](SOURCES.md#35089814) · PMID-35089814 · [PMID 35089814](https://pubmed.ncbi.nlm.nih.gov/35089814/)

Abstract · Abstract, chimerism and persistence

Questions · [Persistence in skin](ATLAS.md#resident-cells)

[Measurement index and dictionary terms](MEASURES.md#skin-origin)

<a id="gut-integrin-t"></a>
### gut-integrin-t · Share of mucosal CD4 and CD8 T cells expressing α4β7

**The proportion decreased in both T-cell compartments at weeks 14 and 46 during vedolizumab. Anti-TNF treatment did not clearly change the corresponding CD8 proportion.** Figure 4 gives multiplicity-adjusted comparisons. No absolute magnitude transcribed.

- Longitudinal treatment cohort with intestinal biopsies · People with ulcerative colitis receiving vedolizumab or anti-TNF treatment · Colon
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell state or expression · Intestine
- Comparison — During treatment versus baseline by treatment group
- Denominator — 47 patients in the biopsy cell-analysis group and 10 controls. Longitudinal subsets vary.
- Window — Baseline and weeks 14 and 46
- Limits — A percentage within a cell population can change because the numerator or the denominator changed. It cannot locate cells that left the tissue.

[Veny 2021](SOURCES.md#32926095) · PMID-32926095 · [PMID 32926095](https://pubmed.ncbi.nlm.nih.gov/32926095/)

Article and tables · Figure 4A–B and preceding results

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking)

[Measurement index and dictionary terms](MEASURES.md#gut-integrin-t)

<a id="gut-integrin-plasma"></a>
### gut-integrin-plasma · Share of mucosal plasma cells expressing α4β7

**No clear change in the proportion during either treatment despite evidence of receptor occupancy.** Descriptive result. No interval was extracted.

- Longitudinal treatment cohort with intestinal biopsies · People with ulcerative colitis receiving vedolizumab or anti-TNF treatment · Colon
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell state or expression · Intestine
- Comparison — During treatment versus baseline by treatment group
- Denominator — 47 patients in the biopsy cell-analysis group and 10 controls. Longitudinal subsets vary.
- Window — Baseline and weeks 14 and 46
- Limits — Receptor occupancy and the number of cells entering the tissue are different quantities. Absence of a detectable change does not establish equivalence.

[Veny 2021](SOURCES.md#32926095) · PMID-32926095 · [PMID 32926095](https://pubmed.ncbi.nlm.nih.gov/32926095/)

Article and tables · Figures 1 and 4 and accompanying results

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking)

[Measurement index and dictionary terms](MEASURES.md#gut-integrin-plasma)

<a id="gut-dendritic"></a>
### gut-dendritic · Frequency of CD1c-positive CD14-negative dendritic cells

**Lower frequency among recipients overall. The difference was evident in the comparison of responders with controls.** P = 2 × 10⁻⁶ overall, 8 × 10⁻⁷ in responders and 0.26 in nonresponders.

- Cross-sectional comparison matched on biopsy location, inflammation and patient features · People with inflammatory bowel disease in a clinical biorepository · Colon
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell abundance · Intestine
- Comparison — Receiving vedolizumab versus matched controls at biopsy
- Denominator — 65 vedolizumab recipients and 65 matched comparators. Recipients included 45 classified as responding and 20 as nonresponding.
- Window — One biopsy period per case-control comparison
- Limits — Response classification depended on clinical course. Different P values across subgroups do not establish an interaction or explain the mechanism.

[Boden 2024](SOURCES.md#37837660) · PMID-37837660 · [PMID 37837660](https://pubmed.ncbi.nlm.nih.gov/37837660/)

Article and tables · Figure 3A and cohort 1 response definitions

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking)

[Measurement index and dictionary terms](MEASURES.md#gut-dendritic)

<a id="gluten-il2"></a>
### gluten-il2 · Plasma IL-2 after dietary re-exposure

**IL-2 rose in 12 of 14 people at four hours and returned close to baseline by day 6.** P = 0.0008 at four hours.

- Randomized blinded gluten challenge with two exposure groups · Adults with biopsy-proven celiac disease in remission on a gluten-free diet in Boston · Plasma
- Index · Disease cohort · Noninfectious challenge · Soluble marker · Blood or serum
- Comparison — Change from prechallenge values
- Denominator — 14 evaluable participants from 16 randomized, seven per group
- Window — Four hours after the first exposure
- Limits — Circulating cytokine cannot identify the presenting cell, and its timing differs from the cellular readout.

[Leonard 2021](SOURCES.md#33130104) · LEONARD-GLUTEN · [PMID 33130104](https://pubmed.ncbi.nlm.nih.gov/33130104/)

Article and tables · Figure 5 and Results, IL-2

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#gluten-il2)

<a id="gluten-tetramer"></a>
### gluten-tetramer · Circulating CD4 T cells recognizing selected gluten–HLA complexes

**The measured cells increased overall. Three of seven in the lower exposure group had a moderate rise. Two of seven in the higher group showed no rise.** Paired change overall P = 0.005. Higher group P = 0.016.

- Randomized blinded gluten challenge with two exposure groups · Adults with biopsy-proven celiac disease in remission on a gluten-free diet in Boston · Circulating T cells
- Index · Disease cohort · Noninfectious challenge · Cell abundance · Blood or serum
- Comparison — Change from prechallenge values
- Denominator — 14 evaluable participants from 16 randomized, seven per group
- Window — Day 6 compared with baseline
- Limits — The two higher-group participants without increases had HLA backgrounds that complicate interpretation of this particular reagent. This is a receptor-binding result.

[Leonard 2021](SOURCES.md#33130104) · LEONARD-GLUTEN · [PMID 33130104](https://pubmed.ncbi.nlm.nih.gov/33130104/)

Article and tables · Figure 3B and Table 1

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#gluten-tetramer)

<a id="gluten-villus"></a>
### gluten-villus · Villus height to crypt depth ratio

**Median ratios were 2.0 to 2.1 in the lower exposure group and 2.5 to 0.6 in the higher group.** Day 15 median 95% CIs 1.6–2.6 and 0.2–1.3.

- Randomized blinded gluten challenge with two exposure groups · Adults with biopsy-proven celiac disease in remission on a gluten-free diet in Boston · Duodenal biopsy
- Index · Disease cohort · Noninfectious challenge · Tissue structure · Intestine
- Comparison — Change from prechallenge values
- Denominator — 14 evaluable participants from 16 randomized, seven per group
- Window — Baseline to day 15
- Limits — A biopsy samples local structure at one time. The clinical trial did not measure subsequent rates of infection.

[Leonard 2021](SOURCES.md#33130104) · LEONARD-GLUTEN · [PMID 33130104](https://pubmed.ncbi.nlm.nih.gov/33130104/)

Article and tables · Results, histology, and Supplementary Table 4 as summarized in text

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#gluten-villus)

<a id="langerhans-recall"></a>
### langerhans-recall · T-cell proliferation in response to tetanus toxoid presented by epidermal cells

**Both cell groups supported proliferation. Responses with freshly isolated cells were slightly higher for this antigen.** No contrast interval reported in the abstract.

- Comparison of antigen processing and recall in human cells · Human epidermal samples and previously responsive T cells · Epidermal cells and responsive T cells
- Index · Human tissue samples · Cell or tissue assay · Cellular activity · Skin
- Comparison — Freshly isolated versus cultured Langerhans cells with intact recall antigen
- Denominator — Donor count unspecified in abstract
- Window — T-cell proliferation at six days
- Limits — A response to intact protein supports processing and presentation together. This design does not identify which processing step explains differences.

[Cohen 1992](SOURCES.md#1512470) · PMID-1512470 · [PMID 1512470](https://pubmed.ncbi.nlm.nih.gov/1512470/)

Abstract · Abstract, recall response comparison

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing) · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

[Measurement index and dictionary terms](MEASURES.md#langerhans-recall)

<a id="cross-skin"></a>
### cross-skin · Recognition of externally acquired protein by class I-restricted T cells

**Human skin dendritic cell populations differed in their ability to elicit the measured T-cell response.** Descriptive result. No interval was extracted.

- Functional comparison of dendritic cell populations · Human skin and blood donors · Skin dendritic cells and a CD8 T-cell readout
- Index · Human tissue samples · Cell or tissue assay · Cellular activity · Skin
- Comparison — Relative activity of human antigen-presenting cell populations
- Denominator — Donor subsets by comparison. No pooled participant denominator extracted.
- Window — At the functional assessment of sampled cells
- Limits — The comparison supports cross-presentation in the tested setting. Its readout integrates peptide display and T-cell response. Only the human cells contribute here.

[Haniffa 2012](SOURCES.md#22795876) · PMID-22795876 · [PMID 22795876](https://pubmed.ncbi.nlm.nih.gov/22795876/)

Article and tables · Figure 5A–C and accompanying results

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing)

[Measurement index and dictionary terms](MEASURES.md#cross-skin)

<a id="melanoma-recall"></a>
### melanoma-recall · Detectable tumor antigen-specific T-cell responses

**14 of 22 participants had a measurable T-cell response.** No contrast interval reported in the abstract.

- Phase I/II vaccine study · People with stage II–IV melanoma · Peripheral T cells
- Index · Disease cohort · Vaccine probe · Response classification · Blood or serum
- Comparison — Detectable response after immunization with a melanoma antigen
- Denominator — 22 participants
- Window — Post-vaccination immune assessment
- Limits — The paper also studied processing in experimental systems. This patient result alone does not identify the presenting cell, establish cross-presentation in a particular person or measure tumor control.

[Speiser 2010](SOURCES.md#20842051) · PMID-20842051 · [PMID 20842051](https://pubmed.ncbi.nlm.nih.gov/20842051/)

Abstract · Abstract, human phase I/II results

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing)

[Measurement index and dictionary terms](MEASURES.md#melanoma-recall)

<a id="mhc-recognition"></a>
### mhc-recognition · Response to dermal microvascular endothelial cells after stimulation

**The cells expressed HLA-DR following interferon-γ exposure and elicited class II-dependent proliferation of allogeneic CD4 cells.** No contrast interval reported in the abstract.

- Within-person comparison of cells from different tissues · Twin brothers with class II deficiency · Blood and skin-derived cells
- Index · Inborn disorder · Cell or tissue assay · Cellular activity · Blood with paired assessment
- Comparison — Expression across lineages and recognition of stimulated endothelial cells
- Denominator — Two brothers from one family
- Window — At sampling and cell response assessment
- Limits — Recognition across donors cannot establish the patients’ own responses to a particular microbial antigen or predict their clinical course.

[Wolf 2001](SOURCES.md#11703350) · PMID-11703350 · [PMID 11703350](https://pubmed.ncbi.nlm.nih.gov/11703350/)

Abstract · Abstract, endothelial cell comparison

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-recognition)

<a id="mhc-transplant"></a>
### mhc-transplant · Reappearance of HLA-DR on leukocytes after transplantation

**Expression recovered in all ten locally transplanted patients, at median 16 days.** Range 10–30 days.

- Retrospective cohort from 19 unrelated families · Patients with class II deficiency diagnosed in a single center in Türkiye · Circulating leukocytes
- Index · Inborn disorder · Reconstitution or replacement · Cell state or expression · Blood or serum
- Comparison — After transplantation relative to deficient expression
- Denominator — 10 transplanted at the reporting center, excluding one transplanted elsewhere
- Window — Early engraftment
- Limits — The report monitored lymphocytes and, where available, monocytes. Surface expression does not establish control of an ongoing infection.

[Haskologlu 2026](SOURCES.md#42099591) · HASKOGLU-MHCII · [PMID 42099591](https://pubmed.ncbi.nlm.nih.gov/42099591/)

Article and tables · Results following Table 4, engraftment and HLA-DR

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-transplant)

<a id="mhc-immunity"></a>
### mhc-immunity · CD4 recovery and vaccine responses in survivors

**Latest CD4 numbers remained lower than in disease controls. The authors described protective responses to tetanus and H. influenzae vaccines in survivors off replacement.** CD4 comparison P = 0.01. Antigen-specific assay denominators unavailable in abstract.

- Single-center historical transplant cohort · Children with class II deficiency receiving a first transplant in Newcastle, UK · Circulating lymphocytes and vaccine responses
- Index · Inborn disorder · Reconstitution or replacement · Multiple readouts · Blood or serum
- Comparison — Survivors versus other post-transplant disease controls for CD4 numbers, with vaccine responses in survivors
- Denominator — 25 transplanted. The latest CD4 comparison includes 14 survivors.
- Window — Transplants from 1995–2018, median follow-up 2.9 years
- Limits — Survivors contribute the later measurements. The antibody criteria do not specify how other aspects of cellular immunity recovered.

[Lum 2020](SOURCES.md#31932845) · LUM-MHCII · [PMID 31932845](https://pubmed.ncbi.nlm.nih.gov/31932845/)

Abstract · Abstract, long-term immune outcomes

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-immunity)

<a id="gm-expression"></a>
### gm-expression · Participants with normalization of monocyte HLA-DR

**19/19 versus 3/19 had normalization.** P &lt; 0.001.

- Multicenter randomized double-blind trial · Adults with severe sepsis or septic shock and repeatedly low monocyte HLA-DR · Blood monocytes
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Cell state or expression · Blood or serum
- Comparison — GM-CSF versus placebo
- Denominator — 19 per group
- Window — After an eight-day treatment period within 28 days of follow-up
- Limits — This was the marker selected for enrollment and follow-up. Normalization does not establish antigen-specific recognition or infection prevention.

[Meisel 2009](SOURCES.md#19590022) · NCT00252915 · [PMID 19590022](https://pubmed.ncbi.nlm.nih.gov/19590022/)

Abstract · Abstract, primary outcome

Questions · [Monocyte class II expression](ATLAS.md#monocyte-expression)

[Measurement index and dictionary terms](MEASURES.md#gm-expression)

<a id="gm-ventilation"></a>
### gm-ventilation · Duration of mechanical ventilation

**148 versus 207 hours** Reported spreads ±103 and ±58 hours. P = 0.04.

- Multicenter randomized double-blind trial · Adults with severe sepsis or septic shock and repeatedly low monocyte HLA-DR · Respiratory support
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Clinical course · Whole person
- Comparison — GM-CSF versus placebo
- Denominator — 19 per group
- Window — 28-day clinical follow-up
- Limits — Small trial and a secondary outcome. Ventilator duration depends on many aspects of critical care and survival.

[Meisel 2009](SOURCES.md#19590022) · NCT00252915 · [PMID 19590022](https://pubmed.ncbi.nlm.nih.gov/19590022/)

Abstract · Abstract, clinical outcomes

Questions · [Monocyte class II expression](ATLAS.md#monocyte-expression)

[Measurement index and dictionary terms](MEASURES.md#gm-ventilation)

<a id="abatacept-toxoid"></a>
### abatacept-toxoid · Geometric mean tetanus toxoid antibody concentration

**5.6, 7.8 and 9.3 U/mL respectively. Baseline values were 2.3, 2.3 and 1.6 U/mL.** Day 28 coefficients of variation 98%, 85% and 104%.

- Randomized open-label timing comparison · Healthy adults in a four-group study of vaccine timing · Serum
- Index · Healthy volunteers · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Vaccination two or eight weeks after a single abatacept exposure versus vaccine alone
- Denominator — 80 randomized. Day 28 titers available for 19, 19 and 20 in the three groups shown.
- Window — 28 days after vaccination
- Limits — The fourth study group received vaccine before treatment. This downstream antibody measurement integrates recall and secretion and has substantial between-person variation.

[Tay 2007](SOURCES.md#17425783) · TAY-ABATACEPT · [PMID 17425783](https://pubmed.ncbi.nlm.nih.gov/17425783/)

Article and tables · Table 3, groups C, D and A

Questions · [Costimulation and downstream response](ATLAS.md#costimulation)

[Measurement index and dictionary terms](MEASURES.md#abatacept-toxoid)

<a id="abatacept-threshold"></a>
### abatacept-threshold · Participants with at least a doubling of tetanus antibody

**At least 60% in each group reached the threshold. The untreated group reached 75%.** Descriptive result. No interval was extracted.

- Randomized open-label timing comparison · Healthy adults in a four-group study of vaccine timing · Serum
- Index · Healthy volunteers · Vaccine probe · Response classification · Blood or serum
- Comparison — All timing groups and control
- Denominator — 80 randomized across four groups with incomplete follow-up
- Window — 28 days after vaccination
- Limits — The threshold depends on baseline. Individual response proportions add different information from group mean concentrations.

[Tay 2007](SOURCES.md#17425783) · TAY-ABATACEPT · [PMID 17425783](https://pubmed.ncbi.nlm.nih.gov/17425783/)

Article and tables · Figure 2 and preceding text

Questions · [Costimulation and downstream response](ATLAS.md#costimulation)

[Measurement index and dictionary terms](MEASURES.md#abatacept-threshold)

<a id="node-yield"></a>
### node-yield · Follicular helper cells recovered in needle biopsies

**Across samples the median yield was 2,443 cells at baseline and 4,864 at day 5. Counts rose in draining nodes with no clear change in the proportion among CD4 cells.** Ranges 30–30,536 and 333–85,127.

- Longitudinal comparison with the opposite lymph node · Healthy adults receiving influenza vaccination · Sampled lymph node cells
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Lymph node
- Comparison — Baseline and day 5 in the draining node with the opposite node as a reference
- Denominator — 22 volunteers and 71 usable biopsies. Not all time points were paired.
- Window — Five days after vaccination
- Limits — Biopsy yield varies and cannot be interpreted as a count of all cells in a lymph node. Percentages and recovered cell numbers use different denominators.

[Law 2022](SOURCES.md#35028536) · PMID-35028536 · [PMID 35028536](https://pubmed.ncbi.nlm.nih.gov/35028536/)

Article and tables · Figure 2A–B and results on helper cell counts

Questions · [Organization of a follicle](ATLAS.md#follicular-contact) · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-yield)

<a id="node-b-yield"></a>
### node-b-yield · Germinal center B-cell yield in the two nodes

**Median yield across samples was 5,286 cells at baseline and 6,957 at day 5. At day 5 draining nodes had higher counts than opposite nodes.** No clear within-side change from baseline in either node. No paired interval extracted.

- Longitudinal comparison with the opposite lymph node · Healthy adults receiving influenza vaccination · Sampled lymph node cells
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Lymph node
- Comparison — Baseline and day 5 in the draining node with the opposite node as a reference
- Denominator — 22 volunteers and 71 usable biopsies. Not all time points were paired.
- Window — Five days after vaccination
- Limits — Comparing sides at one visit is different from comparing visits on one side. The separate cell counts cannot show contact.

[Law 2022](SOURCES.md#35028536) · PMID-35028536 · [PMID 35028536](https://pubmed.ncbi.nlm.nih.gov/35028536/)

Article and tables · Figure 2F–G and accompanying text

Questions · [Organization of a follicle](ATLAS.md#follicular-contact) · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-b-yield)

<a id="node-all-lineages"></a>
### node-all-lineages · Binding strength across lineages measured by half-maximal binding concentration

**Some lineages showed stronger later binding. The overall early–late comparison did not detect a clear difference.** Descriptive result. No interval was extracted.

- Within-lineage analysis of antibodies from serial samples · Two vaccinees with persistent germinal center lineages in the expanded influenza study · Draining lymph node
- Index · Healthy volunteers · Functional test on a sample · Antibody amount or binding · Lymph node
- Comparison — Early versus late antibodies from responding lineages
- Denominator — 13 clonal lineages from two participants
- Window — Weeks 1–4 versus 9–17
- Limits — These 13 lineages are nested within two people. Relative binding in this assay and a direct affinity measurement in a single lineage are distinct.

[McIntire 2024](SOURCES.md#38935072) · QIV-2018-NODE · [PMID 38935072](https://pubmed.ncbi.nlm.nih.gov/38935072/)

Article and tables · Results accompanying Figure S3E

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-all-lineages)

<a id="hiv-node-change"></a>
### hiv-node-change · Follicular helper T-cell frequency after vaccination

**In treated HIV, the mean follicular helper fraction of node CD4 cells was 1.54% before vaccination and 0.89% afterward. The blood comparison did not show the same decline.** The authors report a significant reduction in node frequency. No interval for the paired change extracted.

- Tissue imaging with paired vaccination follow-up · People with HIV receiving antiretroviral therapy and comparison volunteers · Lymph node and peripheral blood
- Index · Acquired dysfunction · Vaccine probe · Cell abundance · Blood with paired assessment
- Comparison — Before vs after vaccination in the node sample, with a separate blood comparison
- Denominator — Six people with treated HIV and four controls contributed the pre/post node comparison.
- Window — Before and 10–14 days after seasonal influenza vaccination
- Limits — A fraction may change even with a stable cell count. The baseline cross-sectional sample was larger. Neither measurement tracks movement of the same cells between tissues.

[Moysi 2018](SOURCES.md#29911996) · PMID-29911996 · [PMID 29911996](https://pubmed.ncbi.nlm.nih.gov/29911996/)

Article results and figures · Results accompanying Figure 6A–B, node comparisons

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

[Measurement index and dictionary terms](MEASURES.md#hiv-node-change)

<a id="tfr-igg"></a>
### tfr-igg · IgG secretion by B cells receiving helper T-cell support

**The addition of follicular regulatory cells lowered total IgG secretion in the human cell comparison.** Descriptive result. No interval was extracted.

- Imaging and functional analysis of human lymph node cells · People with and without HIV who provided lymph node tissue · Cells from lymph nodes
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Lymph node
- Comparison — Helper cells and B cells with versus without the regulatory population
- Denominator — 20 HIV-negative participants, 31 treated and 7 untreated people with HIV across the study. Assays used subsets.
- Window — At sampling and in cellular assays
- Limits — This measures the net response in a cell mixture. It cannot identify where regulation occurs in a patient.

[Mahlobo 2022](SOURCES.md#35778692) · PMID-35778692 · [PMID 35778692](https://pubmed.ncbi.nlm.nih.gov/35778692/)

Article and tables · Figure 2A–B

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

[Measurement index and dictionary terms](MEASURES.md#tfr-igg)

<a id="tcr-expansion"></a>
### tcr-expansion · Receptor sequences increasing in frequency after vaccination

**Approximately 600 to 1,700 responding sequences per donor by the study definition. The number meeting the expansion criterion peaked at day 15.** Descriptive result. No interval was extracted.

- Longitudinal receptor sequencing with repeated samples · Three pairs of identical twins aged 20–23 receiving yellow fever vaccination · Blood
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood or serum
- Comparison — Receptor frequencies relative to baseline
- Denominator — Six vaccinated adults
- Window — Predose sampling to day 15
- Limits — The definition selects large changes in relative abundance. The number detected depends on sequencing depth, background changes and the expansion rule.

[Pogorelyy 2018](SOURCES.md#30459272) · PMID-30459272 · [PMID 30459272](https://pubmed.ncbi.nlm.nih.gov/30459272/)

Article and tables · Figure 1B and Results, expanded clonotypes

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#tcr-expansion)

<a id="tcr-specificity"></a>
### tcr-specificity · Expanded sequences also supported by a response assay

**395 of 773 expanded clonotypes in one donor had support from at least one of three checks.** Descriptive result. No interval was extracted.

- Longitudinal receptor sequencing with repeated samples · Three pairs of identical twins aged 20–23 receiving yellow fever vaccination · Blood
- Index · Healthy volunteers · Vaccine probe · Cellular activity · Blood or serum
- Comparison — Agreement with at least one additional assay
- Denominator — 773 expanded clonotypes from the validation donor
- Window — Expansion to day 15 and independent assay comparison
- Limits — Lower-abundance sequences were less often validated. Unconfirmed sequences are an unresolved mixture. The counts cannot be treated as independent patients.

[Pogorelyy 2018](SOURCES.md#30459272) · PMID-30459272 · [PMID 30459272](https://pubmed.ncbi.nlm.nih.gov/30459272/)

Article and tables · Results, comparison of expanded and validated clonotypes

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#tcr-specificity)

<a id="tcr-contraction"></a>
### tcr-contraction · Overlap of the sets expanding and contracting

**74–97% of contracting sequences had expanded earlier, while 45–81% of expanded sequences were identified by later contraction.** Ranges across donors.

- Longitudinal receptor sequencing with repeated samples · Three pairs of identical twins aged 20–23 receiving yellow fever vaccination · Blood
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood or serum
- Comparison — Expanding versus contracting repertoires in both directions
- Denominator — Six vaccinated adults
- Window — Expansion to day 15 and contraction from day 15 to 45
- Limits — The numerator is an intersection, but the two reference sets have different sizes. Contraction does not establish loss of immune memory.

[Pogorelyy 2018](SOURCES.md#30459272) · PMID-30459272 · [PMID 30459272](https://pubmed.ncbi.nlm.nih.gov/30459272/)

Article and tables · Results, contraction analysis referring to Figure S11

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones) · [From effector to memory state](ATLAS.md#effector-memory)

[Measurement index and dictionary terms](MEASURES.md#tcr-contraction)

<a id="vz-diversity"></a>
### vz-diversity · Diversity of antigen-reactive receptor sequences

**The repertoire became more diverse after vaccination and remained so through day 28.** Descriptive result. No interval was extracted.

- Longitudinal recall study · Adults with a prior varicella response, including three identical twin pairs · Circulating CD4 T cells
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood or serum
- Comparison — Varicella-zoster virus-reactive repertoire before and after vaccination
- Denominator — Nine healthy volunteers
- Window — First month after vaccination
- Limits — This is a recall setting with pre-existing immunity. More diversity does not give the absolute number of responding cells or directly measure subsequent disease.

[Qi 2016](SOURCES.md#27030598) · PMID-27030598 · [PMID 27030598](https://pubmed.ncbi.nlm.nih.gov/27030598/)

Article and tables · Figure 5 and discussion of repertoire diversity

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#vz-diversity)

<a id="switch-test"></a>
### switch-test · Response to diagnostic immunization with a new antigen

**The authors reported weak antibody responses without the expected amplification or class switch in the immunized CD40 ligand, UNG and NEMO deficiency groups.** No contrast interval reported in the abstract.

- Cell phenotyping and human diagnostic immunization · People with genetically different antibody class-switch disorders · Blood B cells and serum
- Index · Inborn disorder · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Measured antibody response and class on re-exposure
- Denominator — Immunized subsets of three disorder groups. Counts unavailable in abstract.
- Window — Primary and repeat responses
- Limits — The AID phenotype result concerns a different group. Denominators for the immunization comparison are unavailable in the abstract.

[Renner 2021](SOURCES.md#33276124) · PMID-33276124 · [PMID 33276124](https://pubmed.ncbi.nlm.nih.gov/33276124/)

Abstract · Abstract, immunized groups

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#switch-test)

<a id="infant-thymus-count"></a>
### infant-thymus-count · Changes in circulating T cells and B cells

**After complete removal, CD4 and CD8 numbers declined by six months and remained reduced for three years. B-cell numbers did not show the same pattern.** No contrast interval reported in the abstract.

- Nonrandomized comparison with prospective immune follow-up · Infants undergoing surgery for congenital cardiac disease before three months of age · Peripheral blood
- Index · Acquired dysfunction · Treatment in clinical care · Cell abundance · Blood or serum
- Comparison — Complete, partial or no thymic removal at cardiac surgery
- Denominator — 17 with complete and 15 without thymectomy. Partial group size unclear in abstract.
- Window — Six months to three years after surgery
- Limits — Surgical indication and extent are related. Counts cannot show which receptor specificities were selected.

[Kurobe 2013](SOURCES.md#23312343) · PMID-23312343 · [PMID 23312343](https://pubmed.ncbi.nlm.nih.gov/23312343/)

Abstract · Abstract, cellular follow-up

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#infant-thymus-count)

<a id="infant-thymus-antibody"></a>
### infant-thymus-antibody · Vaccine antibody titers and broad T-cell proliferation

**The complete-removal group had lower measles and rubella IgG responses, while the general proliferation test showed no clear impairment.** No contrast interval reported in the abstract.

- Nonrandomized comparison with prospective immune follow-up · Infants undergoing surgery for congenital cardiac disease before three months of age · Peripheral blood
- Index · Acquired dysfunction · Vaccine probe · Multiple readouts · Blood or serum
- Comparison — Complete, partial or no thymic removal at cardiac surgery
- Denominator — 17 with complete and 15 without thymectomy. Partial group size unclear in abstract.
- Window — Six months to three years after surgery
- Limits — A broad proliferation test and an antigen-specific response can diverge. The abstract gives no individual-level linkage.

[Kurobe 2013](SOURCES.md#23312343) · PMID-23312343 · [PMID 23312343](https://pubmed.ncbi.nlm.nih.gov/23312343/)

Abstract · Abstract, vaccine and cellular testing

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#infant-thymus-antibody)

<a id="neonate-thymus-count"></a>
### neonate-thymus-count · Median change in lymphocyte count

**−0.8 versus +0.9 × 10³ cells/µL** P = 0.011.

- Retrospective comparison by surgical extent · Neonates having cardiac surgery by sternotomy in 2015–2024 · Blood
- Index · Acquired dysfunction · Treatment in clinical care · Cell abundance · Blood or serum
- Comparison — Total versus partial thymectomy
- Denominator — 78 with total and 27 with partial removal. Separate exploratory biomarker cohorts excluded here.
- Window — Recovery at six months
- Limits — The abstract does not specify how many had paired blood counts. Total lymphocytes include several cell types.

[Rojas 2026](SOURCES.md#42999988) · PMID-42999988 · [PMID 42999988](https://pubmed.ncbi.nlm.nih.gov/42999988/)

Abstract · Abstract, recovery at six months

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#neonate-thymus-count)

<a id="thymus-late"></a>
### thymus-late · T-cell receptor excision circles in adults and children

**Adult means 34 versus 79 copies/µL. Pediatric medians 9 versus 95 copies/µL.** Adult SDs 25 and 45. Pediatric IQRs 7–15 and 65–160. Multiplicity-adjusted P = 0.001 and P &lt; 0.0001.

- Cross-sectional assessment many years after cardiac surgery · People with thymectomy in the first year of life and age- and sex-matched controls · Blood
- Index · Acquired dysfunction · Treatment in clinical care · Model or inferred quantity · Blood or serum
- Comparison — Prior thymectomy versus matched controls within each age group
- Denominator — 20 adults with surgery and 20 controls, 16 children with surgery and 16 controls
- Window — Mean age 29.6 years in operated adults and 10.7 years in operated children
- Limits — These are separate age strata and different summary statistics. The design cannot show a trajectory from childhood to adulthood in one person.

[Pegler 2026](SOURCES.md#42842170) · PMID-42842170 · [PMID 42842170](https://pubmed.ncbi.nlm.nih.gov/42842170/)

Article and tables · Table 1 and Results on TREC concentrations

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#thymus-late)

<a id="graft-repertoire"></a>
### graft-repertoire · Early changes in T-cell receptor diversity

**All four showed a transient expansion of diversity at one month. In one person, shared sequences became less frequent over follow-up.** No contrast interval reported in the abstract.

- Longitudinal receptor repertoire study · Patients with severe combined immunodeficiency undergoing stem cell transplantation · Blood T cells
- Index · Inborn disorder · Reconstitution or replacement · Clonal composition · Blood or serum
- Comparison — Before and after transplantation
- Denominator — Four recipients, one with detailed clonotype analysis
- Window — Early follow-up including one month after transplantation
- Limits — Early expansion may include mature donor cells. The detailed clonal observation is from one person.

[Okamoto 2007](SOURCES.md#17374134) · PMID-17374134 · [PMID 17374134](https://pubmed.ncbi.nlm.nih.gov/17374134/)

Abstract · Abstract, serial and clonal analyses

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#graft-repertoire)

<a id="graft-late"></a>
### graft-late · Early thymic output in relation to long-term reconstitution

**8 had impaired and 11 had good late recovery. The impaired group already had poorer early recovery. The authors identified early excision-circle counts as informative.** No contrast interval reported in the abstract.

- Retrospective study of early and late immune assessments · Long-term survivors of allogeneic transplantation for severe combined immunodeficiency · Blood T cells
- Index · Inborn disorder · Reconstitution or replacement · Model or inferred quantity · Blood or serum
- Comparison — Early measurements grouped by long-term T-cell recovery
- Denominator — 19 recipients followed into a late assessment
- Window — Years 1–4 compared with years 5–32 after transplantation
- Limits — This long-term sample selects survivors. It does not validate a prospective threshold for prediction.

[Borghans 2006](SOURCES.md#16822903) · PMID-16822903 · [PMID 16822903](https://pubmed.ncbi.nlm.nih.gov/16822903/)

Abstract · Abstract, follow-up groups and TRECs

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution)

[Measurement index and dictionary terms](MEASURES.md#graft-late)

<a id="node-evolution"></a>
### node-evolution · Lineages with measurable changes in antibody sequences over time

**7.5% versus 3.0%. In the subset with at least a quarter of sequences from germinal centers, 3/8 met the criterion.** Descriptive result. No interval was extracted.

- Secondary analysis of previously sampled antibody lineages · Participants who contributed paired node and blood samples to the influenza study · Lymph node and blood
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood with paired assessment
- Comparison — Lineages with versus without a sampled germinal center member
- Denominator — 53 informative lineages with a germinal center sequence and 100 without
- Window — Serial samples after seasonal vaccination
- Limits — The subset of eight is nested in the larger group. Sampling affects both the chance of classifying a lineage and the chance of detecting a change. The test does not measure binding strength.

[Hoehn 2021](SOURCES.md#34787567) · QIV-2018-NODE · [PMID 34787567](https://pubmed.ncbi.nlm.nih.gov/34787567/)

Article and tables · Figure 3A and Results, influenza reanalysis

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#node-evolution)

<a id="tcell-memory-share"></a>
### tcell-memory-share · Detection of early responding clonotypes in later memory samples

**8,507 of 9,702 clonotypes (87.7%) were not detected in either memory subset at day 90. Larger early expansions were more likely to be detected later.** Descriptive pooled count. Different numbers of clones per person. No participant-level interval extracted.

- Longitudinal receptor analysis · Volunteers receiving yellow fever vaccination · Circulating CD8 T cells
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood or serum
- Comparison — Early effector response versus later memory compartment
- Denominator — Nine vaccine recipients in the early series. Six contributed later memory samples. Table 3 pools 9,702 early responding clonotypes across those six.
- Window — Through three months after vaccination
- Limits — Non-detection in a later blood sample can reflect sampling. The category breakdown differs between the table and text. A clone count is distinct from a count of surviving cells.

[DeWitt 2015](SOURCES.md#25653453) · PMID-25653453 · [PMID 25653453](https://pubmed.ncbi.nlm.nih.gov/25653453/)

Article and tables · Results, memory analysis, Table 3 total column and Figure 3

> Source note · The abstract gives a 5–6% summary. Table 3 and the results paragraph assign the same three percentages to different memory subsets. The entry therefore uses only the unambiguous count in neither subset. It makes no allocation to the separate subsets.

Questions · [From effector to memory state](ATLAS.md#effector-memory)

[Measurement index and dictionary terms](MEASURES.md#tcell-memory-share)

<a id="tcell-state"></a>
### tcell-state · Cell states within tracked T-cell clones

**Diversity declined in circulating memory samples. Individual clones favored different positions along a spectrum of memory states.** Diversity estimates use repeated subsamples of cells. Only four donors contributed to this series.

- Single-cell longitudinal study · Vaccinated human volunteers followed through acute and memory phases · Circulating CD8 T cells
- Index · Healthy volunteers · Vaccine probe · Cell state or expression · Blood or serum
- Comparison — States occupied by individual expanded clones over time
- Denominator — 4 healthy donors provided 4,778 antigen-specific CD8 T cells in this series.
- Window — Acute phase at days 10–30, early memory at days 90–150 and late memory from day 500
- Limits — A favored state need not be an irreversible fate. Other tissue compartments may retain different clones.

[Mold 2021](SOURCES.md#34038736) · PMID-34038736 · [PMID 34038736](https://pubmed.ncbi.nlm.nih.gov/34038736/)

Article and tables · Table 1, Figures 1C and 3C–D, longitudinal primary vaccination series

Questions · [From effector to memory state](ATLAS.md#effector-memory)

[Measurement index and dictionary terms](MEASURES.md#tcell-state)

<a id="mrna-node"></a>
### mrna-node · Spike-binding germinal center B cells

**All 14 had detectable cells after primary immunization. Eight of ten sampled at week 15 remained at or near their peak frequency.** Descriptive result. No interval was extracted.

- Serial tissue sampling after mRNA vaccination · Adults without prior SARS-CoV-2 infection in the node subgroup · Draining axillary lymph node
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Lymph node
- Comparison — Within-person time course after first and second immunization
- Denominator — 14 participants in the aspirate cohort. Ten provided a week 15 sample.
- Window — Weeks 3–15 after the initial vaccination
- Limits — The final denominator is the subset with a late aspirate. Antigen binding in a draining node does not measure the rate of subsequent infection.

[Turner 2021](SOURCES.md#34182569) · TURNER-MRNA-NODE · [PMID 34182569](https://pubmed.ncbi.nlm.nih.gov/34182569/)

Article and tables · Results, draining lymph node responses and Figure 2

Questions · [Vaccination in different immune states](ATLAS.md#node-immunization)

[Measurement index and dictionary terms](MEASURES.md#mrna-node)

<a id="graft-node"></a>
### graft-node · Vaccine-specific germinal center B cells in node samples

**Investigators reported markedly reduced germinal center responses in recipients, with no detectable vaccine-specific germinal center B-cell response in their sampled nodes.** Descriptive result. No interval was extracted.

- Prospective tissue and blood comparison · Kidney transplant recipients and comparison volunteers after mRNA immunization · Draining lymph node
- Index · Immunomodulatory therapy · Vaccine probe · Cell abundance · Lymph node
- Comparison — Kidney transplant recipients versus healthy comparators
- Denominator — 13 recipients enrolled and 10 included. Figure 4C–D has 3 and 7 recipients at the two visits and 13 healthy comparators.
- Window — Visits after the first and second immunizations
- Limits — Cells were harder to recover in recipients. The small subsets differ by visit, and one recipient had evidence of earlier infection.

[Lederer 2022](SOURCES.md#35202565) · LEDERER-NODE · [PMID 35202565](https://pubmed.ncbi.nlm.nih.gov/35202565/)

Article and tables · Figure 4C–D and sample counts in its legend

Questions · [Vaccination in different immune states](ATLAS.md#node-immunization)

[Measurement index and dictionary terms](MEASURES.md#graft-node)

<a id="hiv-node-vaccines"></a>
### hiv-node-vaccines · Spike-specific germinal center B-cell and helper responses

**Node responses were detected in both mRNA recipients and 1/6 sampled vector vaccine recipients. All nine vector vaccine recipients had detectable blood antibody.** Descriptive result. No interval was extracted.

- Longitudinal, nonrandomized vaccination study · People living with HIV receiving antiretroviral therapy · Blood and draining lymph node
- Index · Acquired dysfunction · Vaccine probe · Multiple readouts · Blood with paired assessment
- Comparison — Blood and node recognition by received vaccine
- Denominator — 11 participants. Two received an mRNA series, nine an adenovirus-vectored vaccine and six of the latter had evaluable node samples.
- Window — Serial visits before and after vaccination, including follow-up through three months in a subset
- Limits — Group size and selection preclude a vaccine comparison. A serum response can be observed even when a particular node sample lacks a measurable response.

[Quinn 2023](SOURCES.md#36779802) · QUINN-NODE · [PMID 36779802](https://pubmed.ncbi.nlm.nih.gov/36779802/)

Article and figures · Figures 1 and 4, paired blood and draining node results, and abstract for the nine blood responses

Questions · [Vaccination in different immune states](ATLAS.md#node-immunization)

[Measurement index and dictionary terms](MEASURES.md#hiv-node-vaccines)

<a id="nkr-antibody"></a>
### nkr-antibody · Vaccinated recipients meeting the study definition of response before breakthrough infection

**2,308 (70%) at the 5 BAU/mL criterion and 1,046 (32%) at 5,000 BAU/mL.** Descriptive result. No interval was extracted.

- National register with post-vaccination antibody follow-up · Adults with a functioning kidney graft at the start of the pandemic in Norway · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Classification using two different anti-RBD IgG thresholds
- Denominator — 3,607 recipients. 3,312 had at least one dose, 3,068 supplied post-vaccination samples.
- Window — February 2020 to November 2022. Median 44 days after the initial series for the first response assessment.
- Limits — The percentages use all vaccinated recipients, including some without a post-vaccination sample. The higher threshold identifies a nested group. Neither is a validated protective cut point here.

[Hovd 2023](SOURCES.md#37362086) · NORWAY-KTR-COVID · [PMID 37362086](https://pubmed.ncbi.nlm.nih.gov/37362086/)

Article and tables · Results, vaccination program and Figure 2

> Source note · The main results give 1,094 infections and 12,702 serum samples. The abstract gives 1,090 and 12,701 respectively. Both report 1,005 breakthrough infections.

Questions · [Vaccination in different immune states](ATLAS.md#node-immunization)

[Measurement index and dictionary terms](MEASURES.md#nkr-antibody)

<a id="dying-coat"></a>
### dying-coat · Deposition of a complement fragment on dying neutrophils

**61% of the apoptotic population in the illustrated comparison carried the C3 fragment. More than 90% of the subset with high staining for an apoptosis marker was coated.** Descriptive result. No interval was extracted.

- Functional cell comparison with multiple readouts · Human macrophages and apoptotic human blood cells · Blood-derived cells
- Index · Human tissue samples · Cell or tissue assay · Cell state or expression · Blood or serum
- Comparison — Dying versus other cells in the same comparison
- Denominator — Cell proportions in the illustrated human neutrophil comparison. Donor count not inferred.
- Window — At the cellular assessment
- Limits — The highly stained cells are a subset of the larger denominator. This panel does not give a donor prevalence or a frequency of successful uptake.

[Mevorach 1998](SOURCES.md#9858517) · PMID-9858517 · [PMID 9858517](https://pubmed.ncbi.nlm.nih.gov/9858517/)

Article and tables · Figure 3E and text on C3 fragment deposition

Questions · [Removal of dying cells](ATLAS.md#clearing-debris) · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Measurement index and dictionary terms](MEASURES.md#dying-coat)

<a id="dying-uptake"></a>
### dying-uptake · Macrophage uptake of dying human neutrophils or T cells

**The reported phagocytic index increased three- to fivefold in the normal serum comparison.** Descriptive result. No interval was extracted.

- Functional cell comparison with multiple readouts · Human macrophages and apoptotic human blood cells · Blood-derived cells
- Index · Human tissue samples · Cell or tissue assay · Movement or uptake · Blood or serum
- Comparison — With normal serum versus a serum-free comparison
- Denominator — Human target-cell comparisons in Figure 2
- Window — At the cellular assessment
- Limits — The index describes uptake in this cell system. Some other experiments in the paper used nonhuman cells and are excluded from this record.

[Mevorach 1998](SOURCES.md#9858517) · PMID-9858517 · [PMID 9858517](https://pubmed.ncbi.nlm.nih.gov/9858517/)

Article and tables · Figure 2 and paragraph describing neutrophils and T lymphocytes

Questions · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Measurement index and dictionary terms](MEASURES.md#dying-uptake)

<a id="complement-uptake"></a>
### complement-uptake · Phagocytosis of apoptotic material and contribution of classical pathway proteins

**Serum deficient in C1q, C4, C2 or C3 supported less uptake. The authors did not find a unique effect of C1q relative to the other classical components.** No contrast interval reported in the abstract.

- Functional comparison using patient-derived serum · Serum from people with defined complement deficiencies tested with human macrophages · Serum and a human cell system
- Index · Inborn disorder · Cell or tissue assay · Movement or uptake · Human cells or tissue
- Comparison — Complement-deficient serum and reference comparisons
- Denominator — Donor counts unavailable in the abstract
- Window — At the ex vivo assessment
- Limits — This comparison uses serum and a cell model. It cannot localize clinical manifestations to one pathway or account for all functions of C1q.

[Gullstrand 2009](SOURCES.md#19302245) · PMID-19302245 · [PMID 19302245](https://pubmed.ncbi.nlm.nih.gov/19302245/)

Abstract · Abstract, phagocytosis comparisons

Questions · [Removal of dying cells](ATLAS.md#clearing-debris) · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Measurement index and dictionary terms](MEASURES.md#complement-uptake)

<a id="dialysis-complex"></a>
### dialysis-complex · Terminal complex in plasma

**The mean reported C5b–9 signal rose from 100.0 to 414.5 on the study scale.** Standard errors 9.608 and 28.66. Paired time comparison P = 0.0037.

- Serial within-session comparison · People receiving maintenance hemodialysis · Plasma and serum
- Index · Acquired dysfunction · Treatment in clinical care · Soluble marker · Blood or serum
- Comparison — Beginning of dialysis versus 60 minutes into treatment
- Denominator — Five patients measured repeatedly
- Window — First hour of the observed session
- Limits — This reports the study scale. Soluble material in plasma does not show which surfaces participate or whether a membrane was damaged.

[Inoshita 2012](SOURCES.md#26019815) · PMID-26019815 · [PMID 26019815](https://pubmed.ncbi.nlm.nih.gov/26019815/)

Article and tables · Figure 1A and results, complex formation

Questions · [Complement during dialysis](ATLAS.md#complement-circulation)

[Measurement index and dictionary terms](MEASURES.md#dialysis-complex)

<a id="dialysis-capacity"></a>
### dialysis-capacity · Functional activity of three complement pathways

**The classical, alternative and lectin pathway assays followed different time courses during dialysis.** Descriptive result. No interval was extracted.

- Serial within-session comparison · People receiving maintenance hemodialysis · Plasma and serum
- Index · Acquired dysfunction · Functional test on a sample · Cellular activity · Blood or serum
- Comparison — Beginning of dialysis versus 60 minutes into treatment
- Denominator — Five patients measured repeatedly
- Window — First hour of the observed session
- Limits — The activity remaining in a serum sample can differ from the amount of a product already released in the circulation.

[Inoshita 2012](SOURCES.md#26019815) · PMID-26019815 · [PMID 26019815](https://pubmed.ncbi.nlm.nih.gov/26019815/)

Article and tables · Figure 1B

Questions · [Complement during dialysis](ATLAS.md#complement-circulation)

[Measurement index and dictionary terms](MEASURES.md#dialysis-capacity)

<a id="spleen-filter"></a>
### spleen-filter · Splenic retention of red cells with altered deformability

**Greater red cell surface area loss accompanied higher splenic retention. Observed retention spanned 18% to 96%.** Reported correlation between surface loss and retention r = .95, P &lt; .0001. No interval extracted.

- Ex vivo human organ study · Donated human spleens and red cells · Spleen
- Index · Human tissue samples · Cell or tissue assay · Movement or uptake · Spleen
- Comparison — Red cells differing in surface area relative to volume
- Denominator — Nine adult surgical donors aged 47–72. Figure 3B summarizes nine independent experiments.
- Window — Retention during passage through the organ
- Limits — The organ preparations allow several measurements from one donor. These observations address mechanical selection. They do not measure immune complex turnover or clinical resistance to disease.

[Safeukui 2012](SOURCES.md#22510876) · PMID-22510876 · [PMID 22510876](https://pubmed.ncbi.nlm.nih.gov/22510876/)

Article results and figures · Donor description and Results accompanying Figure 3 and supplemental Figure 2

Questions · [Splenic filtration](ATLAS.md#splenic-filter)

[Measurement index and dictionary terms](MEASURES.md#spleen-filter)

<a id="baby-change"></a>
### baby-change · Worsening of qualitative splenic tracer uptake

**19/70 (27%) versus 28/74 (38%) had a worse exit scan.** Difference −11 percentage points, CI −26 to 5. P = 0.21 as reported in the trial abstract.

- BABY HUG randomized double-blind trial · Infants aged 9–18 months with sickle cell anemia at 13 US centers · Splenic imaging
- Index · Inborn disorder · Assigned treatment or comparison · Movement or uptake · Spleen
- Comparison — Hydroxyurea versus placebo
- Denominator — 193 randomized, 70 and 74 with paired scans contributing to this endpoint
- Window — Two years of treatment
- Limits — The interval includes both little difference and appreciable benefit. Secondary blood and imaging metrics had different findings.

[Wang 2011](SOURCES.md#21571150) · NCT00006400 · [PMID 21571150](https://pubmed.ncbi.nlm.nih.gov/21571150/)

Article and tables · Table 2 and Results, primary endpoints

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen) · [Prevention at different ages](ATLAS.md#spleen-prevention)

[Measurement index and dictionary terms](MEASURES.md#baby-change)

<a id="pneumo-binding"></a>
### pneumo-binding · Serum antibody rise to the tested pneumococcal types

**26/30 (87%) showed a rise in the antibody assay.** No contrast interval reported in the abstract.

- Paired vaccination study · Children with and without splenectomy and healthy adults · Serum and a granulocyte activity readout
- Index · Mixed populations · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Before versus after pneumococcal vaccination
- Denominator — 30 participants across three groups
- Window — Post-vaccination sampling, interval unavailable in abstract
- Limits — The binding comparison covered several types, while the functional comparison highlighted one type. Individual concordance cannot be computed from the margins.

[Johansen 1982](SOURCES.md#7180463) · PMID-7180463 · [PMID 7180463](https://pubmed.ncbi.nlm.nih.gov/7180463/)

Abstract · Abstract, antibody measurement

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine)

[Measurement index and dictionary terms](MEASURES.md#pneumo-binding)

<a id="pneumo-functional"></a>
### pneumo-functional · Functional comparison using type 3

**The cohort showed increased opsonic activity in a granulocyte readout, but 9/30 had no rise. A different killing readout showed no clear change.** P &lt; 0.05 for the group change in the granulocyte readout.

- Paired vaccination study · Children with and without splenectomy and healthy adults · Serum and a granulocyte activity readout
- Index · Mixed populations · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Before versus after pneumococcal vaccination
- Denominator — 30 participants across three groups
- Window — Post-vaccination sampling, interval unavailable in abstract
- Limits — These historical assays use different endpoints and have limited precision within each subgroup.

[Johansen 1982](SOURCES.md#7180463) · PMID-7180463 · [PMID 7180463](https://pubmed.ncbi.nlm.nih.gov/7180463/)

Abstract · Abstract, functional comparisons

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine)

[Measurement index and dictionary terms](MEASURES.md#pneumo-functional)

<a id="capita-opsonic"></a>
### capita-opsonic · Functional titers and binding IgG for vaccine serotypes

**Both measures were higher for all 13 serotypes than baseline and placebo at each post-vaccination time in all three age categories.** At least 93.4% of samples collected at each time. No separate effect intervals in the abstract.

- CAPiTA nested immunogenicity study · Vaccine-naive adults aged 65 and older in the Netherlands, including an 80-plus stratum · Serum
- Index · Healthy volunteers · Vaccine probe · Antibody activity · Blood or serum
- Comparison — 13-valent pneumococcal conjugate vaccine versus placebo and baseline
- Denominator — 1,006 vaccine recipients and 1,005 controls
- Window — Before and 1, 12 and 24 months after vaccination
- Limits — The study was not powered for differences between age or comorbidity subgroups. These are group comparisons in a nested sample.

[van Deursen 2017](SOURCES.md#29017280) · NCT00744263 · [PMID 29017280](https://pubmed.ncbi.nlm.nih.gov/29017280/)

Abstract · Abstract, age groups and serotype-specific outcomes

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine)

[Measurement index and dictionary terms](MEASURES.md#capita-opsonic)

<a id="pnh-activity"></a>
### pnh-activity · Functional hemolytic activity during treatment

**184 samples (51%) met the study definition for undetectable activity. These samples were associated with lower LDH.** P = 0.002 for the LDH association.

- Serial clinical and functional monitoring · People with hemolytic paroxysmal nocturnal hemoglobinuria receiving eculizumab · Serum and blood markers
- Index · Immunomodulatory therapy · Functional test on a sample · Cellular activity · Blood or serum
- Comparison — Samples with activity below the study criterion versus those with measurable residual activity
- Denominator — 22 patients with multiple samples per person
- Window — Repeated visits from 2010 through 2012
- Limits — The denominator is serial samples. One person may contribute observations in both groups. The clinical consequence assessed was hemolysis.

[Peffault de Latour 2015](SOURCES.md#25477495) · PMID-25477495 · [PMID 25477495](https://pubmed.ncbi.nlm.nih.gov/25477495/)

Abstract · Abstract, serial functional results

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

[Measurement index and dictionary terms](MEASURES.md#pnh-activity)

<a id="pnh-stable"></a>
### pnh-stable · Hemoglobin stability without transfusion

**21/43 (49%) versus 0/44 (0%) achieved the endpoint.** P &lt; 0.001.

- Double-blind randomized phase III trial · Patients with paroxysmal nocturnal hemoglobinuria · Blood
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Organ function · Blood or serum
- Comparison — Eculizumab versus placebo
- Denominator — 43 and 44 randomized
- Window — 26 weeks
- Limits — The observed zero refers to this endpoint in a finite placebo group. Stability and transfusion decisions also depend on the trial definition.

[Hillmen 2006](SOURCES.md#16990386) · TRIUMPH-PNH · [PMID 16990386](https://pubmed.ncbi.nlm.nih.gov/16990386/)

Abstract · Abstract, primary outcomes

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

[Measurement index and dictionary terms](MEASURES.md#pnh-stable)

<a id="pnh-damage"></a>
### pnh-damage · Cumulative lactate dehydrogenase over follow-up

**Median area under the LDH curve was 85.8% lower in the active group.** P &lt; 0.001.

- Double-blind randomized phase III trial · Patients with paroxysmal nocturnal hemoglobinuria · Blood
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Eculizumab versus placebo
- Denominator — 43 and 44 randomized
- Window — 26 weeks
- Limits — A continuous marker of red cell damage and a transfusion-free response were measured in the same people. They are correlated outcomes.

[Hillmen 2006](SOURCES.md#16990386) · TRIUMPH-PNH · [PMID 16990386](https://pubmed.ncbi.nlm.nih.gov/16990386/)

Abstract · Abstract, intravascular hemolysis

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

[Measurement index and dictionary terms](MEASURES.md#pnh-damage)

<a id="cgd-function"></a>
### cgd-function · Phagocyte superoxide production during treatment

**The trial detected no significant change in the measured superoxide production.** No contrast interval reported in the abstract.

- Randomized double-blind trial · People with chronic granulomatous disease, median age 15 years · Phagocytes
- Index · Inborn disorder · Assigned treatment or comparison · Cellular activity · Blood or serum
- Comparison — Interferon gamma versus placebo
- Denominator — 128 randomized, 63 and 65 per group. Functional analysis size unspecified in abstract.
- Window — Up to one year
- Limits — The trial did not establish equivalence. A particular laboratory readout may miss other treatment effects.

[International Chronic Granulomatous Disease Cooperative Study Group 1991](SOURCES.md#1846940) · CGD-IFNG · [PMID 1846940](https://pubmed.ncbi.nlm.nih.gov/1846940/)

Abstract · Abstract, functional result

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

[Measurement index and dictionary terms](MEASURES.md#cgd-function)

<a id="cgd-residual"></a>
### cgd-residual · Residual oxidative activity and overall survival

**Higher residual activity was associated with longer survival in the continuous analysis.** Likelihood ratio P &lt; 0.001.

- Natural history study with functional testing · People with chronic granulomatous disease from 244 kindreds · Neutrophils and survival records
- Index · Inborn disorder · Response linked to later events · Clinical association · Blood or serum
- Comparison — Measured residual activity across participants
- Denominator — 287 participants overall, 227 in the exploratory survival model
- Window — Survival from birth to death or end of follow-up
- Limits — This observational analysis concerns a difference among people. It does not estimate the effect of changing the measurement through a treatment. Survival includes all causes.

[Kuhns 2010](SOURCES.md#21190454) · CGD-KUHNS · [PMID 21190454](https://pubmed.ncbi.nlm.nih.gov/21190454/)

Article and tables · Results, exploratory survival models and Figure 2A

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

[Measurement index and dictionary terms](MEASURES.md#cgd-residual)

<a id="hlh-release"></a>
### hlh-release · Granule release in different familial forms

**Resting NK-cell release was abnormal in 75/77 with familial types 3–5. Of those 77, 68 met the stricter definition. In type 2, 8/14 had normal release.** Counts by subgroup. A printed percentage for type 2 conflicts with its numerator. See the source note.

- Prospective diagnostic assessment · Patients referred for suspected hemophagocytic lymphohistiocytosis · Blood natural killer cells
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Functional readout by defined inherited subgroup
- Denominator — 494 patient samples tested at four European laboratories. Defined subgroups included 77 with familial types 3–5 and 14 with type 2.
- Window — At diagnostic evaluation
- Limits — Groups differ in the cellular step affected. These selected referrals cannot establish the prevalence of an abnormal test in the general population.

[Bryceson 2012](SOURCES.md#22294731) · PMID-22294731 · [PMID 22294731](https://pubmed.ncbi.nlm.nih.gov/22294731/)

Article results and figures · Results and Discussion, Figures 2A–C and 4A

> Source note · For familial type 2 the Results give 6 of 14 abnormal alongside 57%. Discussion gives 6 of 14 (43%), consistent with 8 normal in the abstract. Counts are retained.

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#hlh-release)

<a id="hlh-assays"></a>
### hlh-assays · Target-cell cytotoxicity, perforin abundance and CD107a response

**ROC areas were 0.690 for cytotoxicity, 0.971 for perforin and 0.860 for CD107a.** No interval for differences in discrimination extracted.

- Retrospective diagnostic comparison · Patients referred for HLH investigation · Cytotoxic lymphocyte assays
- Index · Mixed populations · Cell or tissue assay · Multiple readouts · Human cells or tissue
- Comparison — Each readout against the study’s corresponding biallelic genetic findings
- Denominator — 1,614 referrals. Reportable sets of 719 for cytotoxicity, 577 for perforin and 358 for CD107a. Only 276 had all three results.
- Window — At diagnostic assessment
- Limits — The three tests used different sets and genetic reference categories. The values cannot be read as a paired comparison in all referrals or as clinical event probabilities.

[Rubin 2017](SOURCES.md#28270454) · PMID-28270454 · [PMID 28270454](https://pubmed.ncbi.nlm.nih.gov/28270454/)

Article results and figures · Study sample and Results, Figures 2D, 3D and 4D

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#hlh-assays)

<a id="adcc-older"></a>
### adcc-older · Antibody-dependent effector readouts relative to hemagglutination inhibition

**Many participants had detectable cellular activity before vaccination despite low inhibition titers. Baseline cellular activity did not distinguish later inhibition responses.** No contrast interval reported in the abstract.

- Comparison of vaccine-response groups with multiple antibody function assays · Adults aged at least 65 selected by their response to seasonal influenza vaccination · Serum and cell-based readouts
- Index · Healthy volunteers · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Baseline and post-vaccination responses across strata of hemagglutination inhibition
- Denominator — Three response strata with 16–17 participants each
- Window — 2008–2009 influenza vaccination
- Limits — The groups were selected by the later inhibition response. Concordance of changes across assays is different from the value of a baseline predictor.

[Vanderven 2017](SOURCES.md#29106590) · PMID-29106590 · [PMID 29106590](https://pubmed.ncbi.nlm.nih.gov/29106590/)

Abstract · Abstract, response groups

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

[Measurement index and dictionary terms](MEASURES.md#adcc-older)

<a id="adcc-age"></a>
### adcc-age · Detectable antibody-dependent cellular activity by age

**11/31, 17/31 and 28/31 in order of increasing age band** No contrast interval reported in the abstract.

- Banked serum study by age · Children and adults sampled around the 2009 influenza pandemic · Serum and cell response
- Index · Mixed populations · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Ages 1–14, 15–45 and over 45
- Denominator — 31 per age band in the pre-pandemic comparison within a study of 182
- Window — Before the 2009 pandemic
- Limits — Age is also a marker of earlier exposures. Functional activity in stored sera alone provides no infection follow-up.

[Jegaskanda 2013](SOURCES.md#23812238) · PMID-23812238 · [PMID 23812238](https://pubmed.ncbi.nlm.nih.gov/23812238/)

Abstract · Abstract, pre-pandemic groups

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

[Measurement index and dictionary terms](MEASURES.md#adcc-age)

<a id="adcc-household-test"></a>
### adcc-household-test · Antibody-dependent natural killer cell response in baseline samples

**Several baseline responses differed between contacts with subsequent detection and those remaining test negative. Results varied by antigen.** Descriptive result. No interval was extracted.

- Prospective household study with response testing · Household contacts of people with influenza in Hong Kong · Blood and respiratory follow-up
- Index · Mixed populations · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Baseline response by subsequent infection and symptom history
- Denominator — Main comparison of 13 H1N1-positive, 29 H3N2-positive and 45 test-negative contacts
- Window — Enrollment at household case detection and follow-up
- Limits — This readout is activation of an effector cell. It does not directly observe target loss in the respiratory tract. The study also used additional archived sera for some comparisons.

[Valkenburg 2019](SOURCES.md#31763042) · HK-HOUSEHOLDS · [PMID 31763042](https://pubmed.ncbi.nlm.nih.gov/31763042/)

Article and tables · Table 1 and Figure 2, baseline responses

> Source note · The text accompanying Figure 4 gives a negative quantity labeled R². The atlas reports the stated direction and P value without reinterpreting that statistic.

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

[Measurement index and dictionary terms](MEASURES.md#adcc-household-test)

<a id="vitiligo-target"></a>
### vitiligo-target · Melanocyte loss and associated keratinocyte injury

**Patient-derived T cells were associated with melanocyte death and adjacent keratinocyte apoptosis in pigmented skin samples. The comparison in already depigmented tissue differed.** No contrast interval reported in the abstract.

- Patient tissue comparison · People with vitiligo providing skin and immune cells · Pigmented and depigmented skin
- Index · Disease cohort · Cell or tissue assay · Cellular activity · Skin
- Comparison — Tissue containing melanocytes compared with lesional tissue lacking them
- Denominator — Number of participants unavailable in abstract
- Window — During the tissue assessment
- Limits — The assay supports a local capacity for injury. The two tissue states can differ in several ways. It does not identify the mechanism of repigmentation during therapy.

[van den Boorn 2009](SOURCES.md#19242513) · PMID-19242513 · [PMID 19242513](https://pubmed.ncbi.nlm.nih.gov/19242513/)

Abstract · Abstract, autologous tissue results

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

[Measurement index and dictionary terms](MEASURES.md#vitiligo-target)

<a id="vitiligo-v1"></a>
### vitiligo-v1 · At least 75% improvement in the facial vitiligo score

**29.8% versus 7.4%. Relative risk 4.0.** 95% CI 1.9–8.4. P &lt; 0.001.

- TRuE-V1 randomized vehicle-controlled trial · Participants aged 12 and older with nonsegmental vitiligo in North America and Europe · Facial skin
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Skin
- Comparison — Topical ruxolitinib versus vehicle
- Denominator — 330 enrolled and included in efficacy analyses, 221 vs 109.
- Window — Week 24
- Limits — The primary analysis used multiple imputation for missing values. A change in facial pigmentation cannot identify the surviving cells or the effector mechanism.

[Rosmarin 2022](SOURCES.md#36260792) · NCT04052425 · [PMID 36260792](https://pubmed.ncbi.nlm.nih.gov/36260792/)

Article and tables · Statistical Analysis and Table 2, TRuE-V1 primary endpoint

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

[Measurement index and dictionary terms](MEASURES.md#vitiligo-v1)

<a id="vitiligo-v2"></a>
### vitiligo-v2 · At least 75% improvement in the facial vitiligo score

**30.9% versus 11.4%. Relative risk 2.7.** 95% CI 1.5–4.9. P &lt; 0.001.

- TRuE-V2 randomized vehicle-controlled trial · Participants aged 12 and older with nonsegmental vitiligo in North America and Europe · Facial skin
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Skin
- Comparison — Topical ruxolitinib versus vehicle
- Denominator — 344 enrolled. The efficacy analysis excluded 13 participants at one site over data quality concerns, leaving 222 vs 109.
- Window — Week 24
- Limits — The primary analysis used multiple imputation for missing values. A change in facial pigmentation cannot identify the surviving cells or the effector mechanism.

[Rosmarin 2022](SOURCES.md#36260792) · NCT04057573 · [PMID 36260792](https://pubmed.ncbi.nlm.nih.gov/36260792/)

Article and tables · Statistical Analysis and Table 2, TRuE-V2 primary endpoint

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

[Measurement index and dictionary terms](MEASURES.md#vitiligo-v2)

<a id="eliana-response"></a>
### eliana-response · Complete remission with or without full blood count recovery

**61/75 (81%) among infused participants versus 66% using all 92 enrolled. All 61 responders had undetectable residual disease at best response.** 95% CIs 71–89% and 56–76%.

- ELIANA single-arm multicenter study · Children and young adults with relapsed or refractory B-cell acute lymphoblastic leukemia · Leukemia response and marrow testing
- Index · Immunomodulatory therapy · Treatment in clinical care · Clinical course · Whole person
- Comparison — Remission among infused participants and among everyone enrolled
- Denominator — 92 enrolled and 75 infused in this analysis
- Window — Within three months of infusion
- Limits — The two percentages use overlapping denominators. Missing infusion can reflect clinical deterioration. A negative assay does not exclude later relapse.

[Maude 2018](SOURCES.md#29385370) · NCT02435849 · [PMID 29385370](https://pubmed.ncbi.nlm.nih.gov/29385370/)

Article and tables · Results, efficacy, updated analysis and Table S3 as summarized

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

[Measurement index and dictionary terms](MEASURES.md#eliana-response)

<a id="eliana-aplasia"></a>
### eliana-aplasia · Estimated persistence of B-cell aplasia among responders

**71% at 12 months and 59% at 24 months. Median time to recovery 35.3 months.** 95% CIs 57.4–81.5% and 43.2–71.2%. Median 95% CI 22.9 months to not estimable.

- Long-term follow-up of a single-arm trial · ELIANA recipients contributing to the three-year update · Peripheral B cells
- Index · Immunomodulatory therapy · Treatment in clinical care · Model or inferred quantity · Blood or serum
- Comparison — Time to return of detectable B cells following response
- Denominator — 79 infused in the updated population. Recovery analysis among responders.
- Window — 12 and 24 months after infusion
- Limits — These estimates are conditional on response. Return of circulating normal B cells and recurrence of leukemia are distinct events.

[Laetsch 2023](SOURCES.md#36399695) · NCT02435849 · [PMID 36399695](https://pubmed.ncbi.nlm.nih.gov/36399695/)

Article and tables · Results, B-cell recovery and Figure 2

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

[Measurement index and dictionary terms](MEASURES.md#eliana-aplasia)

<a id="eliana-relapse"></a>
### eliana-relapse · Leukemia relapse during longer follow-up

**33 of the 65 early responders experienced relapse.** Descriptive result. No interval was extracted.

- Long-term follow-up of a single-arm trial · ELIANA participants with extended follow-up including PAVO · Clinical and marrow follow-up
- Index · Immunomodulatory therapy · Treatment in clinical care · Clinical course · Whole person
- Comparison — Later relapse among early responders
- Denominator — 65 with a response within three months among 79 infused in the updated cohort
- Window — Median reported follow-up 79.4 months
- Limits — The later cutoff includes additional participants and selectively continued follow-up. This count is not a time-specific relapse probability.

[Grupp 2026](SOURCES.md#42525896) · NCT02435849 · [PMID 42525896](https://pubmed.ncbi.nlm.nih.gov/42525896/)

Article and tables · Results, patient disposition and efficacy

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

[Measurement index and dictionary terms](MEASURES.md#eliana-relapse)

<a id="transfer-frequency"></a>
### transfer-frequency · CMV-specific cellular responses after transfer

**Ten of the 17 CMV responders also showed an increase in CMV-specific T cells. The mean readout increased from 91.1 to 168 spot-forming cells per 400,000 input cells.** SEM 50.2 and 106.0, respectively. P = .015 for the comparison. The analysis count for the means was not separately extracted.

- Multicenter clinical study of transferred antigen-specific T cells · Stem cell recipients with severe infections persisting despite prior care · Blood and clinical assessment
- Index · Acquired dysfunction · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Before and after cellular therapy within the CMV cohort
- Denominator — 23 treated for CMV. Of 19 evaluable for response, 17 responded.
- Window — First six weeks of response assessment
- Limits — Clinical and laboratory changes did not always coincide. A rise in measured cells cannot by itself establish persistence of the transferred cells.

[Leen 2013](SOURCES.md#23610374) · NCT00711035 · [PMID 23610374](https://pubmed.ncbi.nlm.nih.gov/23610374/)

Article and tables · Results, CMV cohort, Table 2 and discussion of supplemental Figure 2

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

[Measurement index and dictionary terms](MEASURES.md#transfer-frequency)

<a id="matisse-transfer"></a>
### matisse-transfer · Ratio of newborn to maternal neutralizing titer for combined RSV subtypes

**Ratios were 0.32 for births less than 14 days after vaccination and 0.67 for births 14–29 days afterward. Most other subgroup estimates approached or exceeded one.** Reported maternal–newborn correlations for the individual subtypes were 0.89–0.90 across trial arms. Correlation describes a different property from transfer.

- Randomized placebo-controlled maternal immunization, final analysis · Pregnant participants and infants in the multinational MATISSE trial · Paired parent and newborn sera
- Index · Passive immunization · Vaccine probe · Antibody activity · Maternal and infant blood
- Comparison — By time between maternal vaccination and birth in vaccine recipients
- Denominator — Immunogenicity subsets of 7,420 randomized pregnant participants and 7,307 children. The paired sample sizes differ by subgroup.
- Window — At delivery and birth
- Limits — Time to delivery was not randomized. The subgroup comparison does not identify a clinical threshold or a scheduling rule.

[Simões 2025](SOURCES.md#39746212) · NCT04424316 · [PMID 39746212](https://pubmed.ncbi.nlm.nih.gov/39746212/)

Article and tables · Figure 4 and Results, transfer ratios

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Measurement index and dictionary terms](MEASURES.md#matisse-transfer)

<a id="matisse-maternal"></a>
### matisse-maternal · Maternal combined neutralizing titers relative to baseline

**Geometric mean fold increases ranged from 7.7 to 16.5 across vaccinated subgroups.** Range across subgroups. No single pooled interval extracted.

- Randomized placebo-controlled maternal immunization, final analysis · Pregnant participants and infants in the multinational MATISSE trial · Maternal serum
- Index · Passive immunization · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Maternal post-vaccination relative to baseline among vaccine recipients
- Denominator — Immunogenicity subsets of 7,420 randomized pregnant participants and 7,307 children. The paired sample sizes differ by subgroup.
- Window — Before vaccination and at delivery
- Limits — A large maternal response alone does not specify how much antibody reached the infant.

[Simões 2025](SOURCES.md#39746212) · NCT04424316 · [PMID 39746212](https://pubmed.ncbi.nlm.nih.gov/39746212/)

Article and tables · Figure 2 and subgroup results

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Measurement index and dictionary terms](MEASURES.md#matisse-maternal)

<a id="mali-titer"></a>
### mali-titer · Infant hemagglutination-inhibition antibody to the studied influenza A antigen

**Geometric mean titers fell by more than half by three months. At six months no clear between-group difference remained in the proportion with titers of at least 40.** Descriptive result. No interval was extracted.

- Randomized maternal vaccination with active comparator · Pregnant participants and infants in Bamako, Mali · Infant serum
- Index · Passive immunization · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Time after birth and maternal vaccine assignment
- Denominator — 180 parent–infant pairs in the immune subset, selected in part by infant illness
- Window — Birth to three and six months
- Limits — Part of the laboratory subset was selected by illness. Infant exposure or infection can itself contribute to a later antibody measurement.

[Tapia 2016](SOURCES.md#27261067) · NCT01430689 · [PMID 27261067](https://pubmed.ncbi.nlm.nih.gov/27261067/)

Article and tables · Figure 2 and accompanying results

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#mali-titer)

<a id="nepal-cord"></a>
### nepal-cord · Cord-to-maternal titer ratio by gestational timing group

**The investigators did not detect a clear difference in the transfer ratios between earlier and later groups.** Descriptive result. No interval was extracted.

- Secondary analysis of a randomized vaccination trial by gestational timing · Pregnant participants in two cohorts in rural Sarlahi, Nepal, and their infants · Cord blood and maternal blood
- Index · Passive immunization · Vaccine probe · Antibody activity · Maternal and infant blood
- Comparison — Earlier versus later maternal immunization within the trial
- Denominator — 208 parent–infant convenience pairs in the immune sampling component
- Window — Gestational weeks 17–25 versus 26–34, with samples around birth
- Limits — Maternal samples and cord blood were obtained at different times. The two cohorts differed in how timing was allocated, and vaccine formulations changed.

[Katz 2018](SOURCES.md#29452372) · NCT01034254 · [PMID 29452372](https://pubmed.ncbi.nlm.nih.gov/29452372/)

Article and tables · Table 2 and timing analysis

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#nepal-cord)

<a id="sa-titers"></a>
### sa-titers · Maternal response and newborn antibody titer

**The vaccinated group had higher maternal seroconversion and higher newborn inhibition titers.** No contrast interval reported in the abstract.

- Randomized double-blind comparison · South African participants without HIV in a maternal influenza vaccination trial · Maternal and newborn serum
- Index · Passive immunization · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Maternal influenza vaccination versus placebo
- Denominator — 2,116 pregnant participants without HIV. Immune subgroup size unavailable in the abstract.
- Window — One month after vaccination and at birth
- Limits — The report includes a second trial for participants with HIV. The infant outcome comparison here relates to the group without HIV.

[Madhi 2014](SOURCES.md#25184864) · NCT01306669 · [PMID 25184864](https://pubmed.ncbi.nlm.nih.gov/25184864/)

Abstract · Abstract, immunogenicity results

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#sa-titers)

<a id="pooled-flu-pair"></a>
### pooled-flu-pair · Antibody levels in infants and efficiency of transfer

**For each vaccine component over half of infants in the vaccinated groups met the study titer criterion. No clear difference in transfer efficiency was detected between groups.** Descriptive result. No interval was extracted.

- Pooled secondary immunogenicity analysis · Paired samples from South Africa and Mali · Paired maternal and infant sera
- Index · Passive immunization · Vaccine probe · Antibody activity · Maternal and infant blood
- Comparison — Maternal influenza vaccine versus trial-specific comparators
- Denominator — 367, 328 and 333 pairs for the three vaccine components, respectively
- Window — Maternal vaccination to birth
- Limits — A higher starting concentration can yield a higher infant value without a greater ratio. These are subsets of the two trials above and exclude the separate HIV trial.

[Amin 2020](SOURCES.md#32868130) · MALI-SA-PAIRS · [PMID 32868130](https://pubmed.ncbi.nlm.nih.gov/32868130/)

Article and tables · Results, immunogenicity and placental transfer, Figure 3

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#pooled-flu-pair)

<a id="dhaka-milk"></a>
### dhaka-milk · Geometric mean influenza-specific milk IgA concentration

**8.0 versus 2.3 EU/mL. Differences were also seen at birth and six weeks. At twelve months the comparison did not meet the multiplicity-adjusted criterion.** 95% CIs 4.2–15.0 and 1.6–3.5 at six months. Adjusted P = 0.04.

- Laboratory substudy of randomized maternal vaccination · Mothers in the randomized Mother’s Gift trial in Bangladesh · Milk
- Index · Passive immunization · Vaccine probe · Antibody amount or binding · Human milk
- Comparison — Maternal influenza vaccine versus pneumococcal vaccine
- Denominator — 30 versus 27 milk samples from 57 of the 340 trial participants
- Window — Six months postpartum
- Limits — Total IgA was similar between groups. Milk availability selected a small subset and the units are assay-specific.

[Schlaudecker 2013](SOURCES.md#23967126) · NCT00142389 · [PMID 23967126](https://pubmed.ncbi.nlm.nih.gov/23967126/)

Article and tables · Table 2 and Figure 2

Questions · [Antibody in human milk](ATLAS.md#milk-antibodies)

[Measurement index and dictionary terms](MEASURES.md#dhaka-milk)

<a id="dhaka-milk-activity"></a>
### dhaka-milk-activity · Milk neutralization geometric mean titer

**18.6 versus 15.9 at six months. A clearer difference was present at delivery.** 95% CIs 12.3–28.1 and 10.5–24.2 at six months. Unadjusted P = 0.55.

- Laboratory substudy of randomized maternal vaccination · Mothers in the randomized Mother’s Gift trial in Bangladesh · Milk
- Index · Passive immunization · Vaccine probe · Antibody activity · Human milk
- Comparison — Maternal influenza vaccine versus pneumococcal vaccine
- Denominator — 29 versus 27 milk specimens tested for activity
- Window — Six months postpartum
- Limits — A difference in binding does not require a detectable difference in this functional test. Precision is limited.

[Schlaudecker 2013](SOURCES.md#23967126) · NCT00142389 · [PMID 23967126](https://pubmed.ncbi.nlm.nih.gov/23967126/)

Article and tables · Table 2, neutralization rows

Questions · [Antibody in human milk](ATLAS.md#milk-antibodies)

[Measurement index and dictionary terms](MEASURES.md#dhaka-milk-activity)

<a id="sa-fc-activity"></a>
### sa-fc-activity · Antibody-dependent uptake and complement deposition by subsequent illness

**For A/H1N1 illness vs no influenza illness, median study scores were 149 vs 236 for uptake and 2 vs 25 for complement deposition.** IQRs 96–236 vs 140–356 for uptake and 1–3 vs 6–225 for deposition.

- Immune correlate analysis within randomized vaccination cohorts · Pregnant participants with and without HIV from the South African maternal vaccination program · Maternal plasma
- Index · Mixed populations · Vaccine probe · Antibody activity · Blood or serum
- Comparison — A/H1N1 illness versus no confirmed influenza illness
- Denominator — 138 vaccine and 145 placebo recipients. Among 23 illnesses, 11 were A/H1N1 and 12 were other influenza types or subtypes.
- Window — Enrollment in placebo recipients and one month after vaccination in vaccine recipients
- Limits — The groups were formed by observed illness. Figure 2 uses enrollment plasma in placebo recipients and month-one plasma in vaccine recipients. The readouts use different scales.

[Motsoeneng 2024](SOURCES.md#38743692) · SA-MATERNAL-FC · [PMID 38743692](https://pubmed.ncbi.nlm.nih.gov/38743692/)

Article and tables · Results, Table 1 and Figure 2A–B, antibody functions and confirmed illness

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#sa-fc-activity)

<a id="marrow-influenza"></a>
### marrow-influenza · Influenza-specific fraction of marrow IgG-secreting plasma cells

**The fraction rose from 0.8% at baseline to 1.9% at day 28. In participants with late samples, the group fraction returned near baseline.** IQR 0.52–1.3% at baseline and 1.2–2.9% at day 28. Late visits averaged 325 days (range 220–457).

- Prospective immunization study with serial marrow samples · Healthy adults receiving seasonal influenza vaccine between 2009 and 2018 · Bone marrow
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Bone marrow
- Comparison — After immunization versus pre-vaccination
- Denominator — 53 volunteers across 75 vaccination study visits or seasons. Some enrolled in more than one year.
- Window — Baseline, day 28 and later marrow sampling
- Limits — The late sample was a subset. Repeated seasons from the same person and a relative cell frequency require care when interpreting the change.

[Davis 2020](SOURCES.md#32792465) · EMORY-MARROW-FLU · [PMID 32792465](https://pubmed.ncbi.nlm.nih.gov/32792465/)

Article and tables · Figures 1B, 2A and 3A–B

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

[Measurement index and dictionary terms](MEASURES.md#marrow-influenza)

<a id="marrow-clones"></a>
### marrow-clones · Fate of clonotypes expanded in the blood antibody-secreting population

**14 of 15 selected clonotypes increased in marrow by day 28. Their representation then declined. At about one year, 11 of 14 remained numerically above baseline.** P = 0.0017 for the decline from day 28. The late comparison with baseline gave P = 0.068.

- Prospective immunization study with serial marrow samples · Healthy adults receiving seasonal influenza vaccine between 2009 and 2018 · Blood and marrow
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood with paired assessment
- Comparison — Representation among marrow IgG sequences over time
- Denominator — 15 influenza-specific clonotypes from four donors
- Window — Day 7 blood response and marrow at baseline, day 28 and approximately one year
- Limits — The clonotypes were selected for an early response. They are nested within four donors and do not constitute 15 independent participants.

[Davis 2020](SOURCES.md#32792465) · EMORY-MARROW-FLU · [PMID 32792465](https://pubmed.ncbi.nlm.nih.gov/32792465/)

Article and tables · Figure 4A and clonal results

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

[Measurement index and dictionary terms](MEASURES.md#marrow-clones)

<a id="marrow-varicella"></a>
### marrow-varicella · Varicella-zoster-specific plasma cells in marrow

**All 15 donors had detectable varicella-specific plasma cells, averaging 0.2% of marrow IgG-producing cells. Frequency correlated with serum antibody titer.** The authors note that three observations near the detection limit strongly influenced the correlation. No slope interval extracted.

- Cross-sectional study following childhood vaccination · Young adults vaccinated against varicella in childhood · Marrow and blood
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Bone marrow
- Comparison — Specific plasma cell detection and corresponding plasma antibody
- Denominator — 15 healthy young adults
- Window — Up to 20 years after childhood vaccination
- Limits — The proportion uses IgG-producing cells as the denominator. The sample cannot date individual cells or rule out later exposure.

[Eberhardt 2020](SOURCES.md#32321817) · PMID-32321817 · [PMID 32321817](https://pubmed.ncbi.nlm.nih.gov/32321817/)

Article results and figures · Results, bone marrow responses, Figure 2B–D and discussion of the correlation

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#marrow-varicella)

<a id="cart-b-loss"></a>
### cart-b-loss · Time to undetectable B cells

**B cells became undetectable in all 31 evaluated participants at a median of 7 days.** The table lists 1–33 days around the median, while the abstract lists 3–8.

- Prospective clinical cohort with immune follow-up · Children and young adults with acute lymphoblastic leukemia receiving CD19-directed cellular therapy · Blood
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell abundance · Blood or serum
- Comparison — After cell therapy relative to age norms and assay detection limits
- Denominator — 31 evaluable participants from 34 treated. Three early deaths precluded follow-up.
- Window — Median follow-up 7.1 months, range 0.5–42 months
- Limits — Only participants with follow-up contributed. Blood counts do not enumerate tissue plasma cells.

[Deyà-Martínez 2021](SOURCES.md#32801317) · BARCELONA-CART19 · [PMID 32801317](https://pubmed.ncbi.nlm.nih.gov/32801317/)

Article and tables · Table 1 and Figure 2a

> Source note · The abstract describes no severe infections. Table 1 note g describes two later infections as severe and the results describe two admissions. The table and narrative also disagree about one early respiratory virus. Only the common clinical categories are used here.

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

[Measurement index and dictionary terms](MEASURES.md#cart-b-loss)

<a id="cart-isotypes"></a>
### cart-isotypes · Loss of detectable IgM and IgA

**IgM became undetectable in 22 of 31 (71%) and IgA in 4 of 31 (12.9%). Median times in the respective subsets were 71 and 185 days.** IQR 41–99 and 11–308 days, respectively.

- Prospective clinical cohort with immune follow-up · Children and young adults with acute lymphoblastic leukemia receiving CD19-directed cellular therapy · Blood
- Index · Immunomodulatory therapy · Treatment in clinical care · Antibody amount or binding · Blood or serum
- Comparison — After cell therapy relative to age norms and assay detection limits
- Denominator — 31 evaluable participants from 34 treated. Three early deaths precluded follow-up.
- Window — Median follow-up 7.1 months, range 0.5–42 months
- Limits — Both isotypes could be below age norms while still detectable. Treatment duration, prior transplantation and replacement immunoglobulin complicate interpretation.

[Deyà-Martínez 2021](SOURCES.md#32801317) · BARCELONA-CART19 · [PMID 32801317](https://pubmed.ncbi.nlm.nih.gov/32801317/)

Article and tables · Table 1, immunoglobulin rows and Figure 2

> Source note · The abstract describes no severe infections. Table 1 note g describes two later infections as severe and the results describe two admissions. The table and narrative also disagree about one early respiratory virus. Only the common clinical categories are used here.

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

[Measurement index and dictionary terms](MEASURES.md#cart-isotypes)

<a id="cart-saliva"></a>
### cart-saliva · Detectable IgA in saliva

**Four of twelve participants had detectable salivary IgA.** Descriptive result. No interval was extracted.

- Prospective clinical cohort with immune follow-up · Children and young adults with acute lymphoblastic leukemia receiving CD19-directed cellular therapy · Saliva
- Index · Immunomodulatory therapy · Treatment in clinical care · Antibody amount or binding · Oral or salivary
- Comparison — Detection during treatment
- Denominator — 12 with saliva available
- Window — Saliva substudy during B-cell aplasia
- Limits — The table reports detectability while the abstract describes three as reaching its protection criterion. Neither count is a measured clinical outcome.

[Deyà-Martínez 2021](SOURCES.md#32801317) · BARCELONA-CART19 · [PMID 32801317](https://pubmed.ncbi.nlm.nih.gov/32801317/)

Article and tables · Table 1, salivary IgA

> Source note · The abstract describes no severe infections. Table 1 note g describes two later infections as severe and the results describe two admissions. The table and narrative also disagree about one early respiratory virus. Only the common clinical categories are used here.

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

[Measurement index and dictionary terms](MEASURES.md#cart-saliva)

<a id="cart-residual"></a>
### cart-residual · Persistence of marrow plasma cell markers during B-cell aplasia

**Marrow cells bearing the plasma cell marker persisted above the study detection limit in 4/4 adults and 4/12 children despite B-cell aplasia. One recipient had detectable cells through day 746.** Descriptive counts in small age groups. No interval for an age contrast extracted.

- Serial measurements after CD19-directed therapy · Children and adults with B-lineage malignancies receiving CTL019 · Marrow and serum
- Index · Immunomodulatory therapy · Treatment in clinical care · Multiple readouts · Blood with paired assessment
- Comparison — After treatment during B-cell aplasia
- Denominator — Four adults and 12 pediatric recipients with serial biopsy assessments. Separate blood antibody analyses.
- Window — Serial visits after therapy, with up to 746 days documented in the longest biopsy example
- Limits — Residual cells and detectable antibody need not represent the same specificities. Sampling time, underlying disease and assay sensitivity can affect detection. These numbers cannot establish an age effect.

[Bhoj 2016](SOURCES.md#27166358) · PMID-27166358 · [PMID 27166358](https://pubmed.ncbi.nlm.nih.gov/27166358/)

Article result excerpt · Results, marrow core biopsy comparison, Figure 3 and supplemental Table 2 discussion

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

[Measurement index and dictionary terms](MEASURES.md#cart-residual)

<a id="myeloma-challenge"></a>
### myeloma-challenge · Pneumococcal antibody response and subsequent clinical subgroup

**The authors used a rise below twofold to identify the subgroup reported to have the largest benefit from replacement.** No subgroup effect size or interaction test in the abstract.

- Randomized double-blind multicenter replacement trial with pretrial immunization · Adults with stable plateau-phase multiple myeloma · Blood
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Immunization response before trial therapy
- Denominator — 54 participants immunized before treatment out of 82 in the trial
- Window — Before assignment to one year of replacement or placebo
- Limits — This is a secondary analysis of the immunized subset. The report does not establish a treatment selection rule.

[Chapel 1994](SOURCES.md#7909099) · UK-MYELOMA-IVIG · [PMID 7909099](https://pubmed.ncbi.nlm.nih.gov/7909099/)

Abstract · Abstract, pretrial immunization results

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

[Measurement index and dictionary terms](MEASURES.md#myeloma-challenge)

<a id="ra-tetanus"></a>
### ra-tetanus · At least a fourfold rise in tetanus IgG

**39.1% versus 42.3%.** No contrast interval reported in the abstract.

- Controlled immunization study during treatment · People with active rheumatoid arthritis taking methotrexate · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Rituximab plus methotrexate versus methotrexate alone
- Denominator — 103 participants enrolled. Per-test denominators unavailable in the abstract.
- Window — Before and four weeks after each immunization
- Limits — A similar group percentage does not establish equivalent responses. Prior immunization and baseline antibody affect fold change.

[Bingham 2010](SOURCES.md#20039397) · PMID-20039397 · [PMID 20039397](https://pubmed.ncbi.nlm.nih.gov/20039397/)

Abstract · Abstract, primary endpoint

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

[Measurement index and dictionary terms](MEASURES.md#ra-tetanus)

<a id="ra-capsule"></a>
### ra-capsule · At least a twofold rise to one or more pneumococcal serotypes

**57% versus 82%.** No contrast interval reported in the abstract.

- Controlled immunization study during treatment · People with active rheumatoid arthritis taking methotrexate · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Rituximab plus methotrexate versus methotrexate alone
- Denominator — 103 participants enrolled. Per-test denominators unavailable in the abstract.
- Window — Before and four weeks after each immunization
- Limits — Response to at least one type does not measure the breadth of antibody coverage. A different threshold was used for tetanus.

[Bingham 2010](SOURCES.md#20039397) · PMID-20039397 · [PMID 20039397](https://pubmed.ncbi.nlm.nih.gov/20039397/)

Abstract · Abstract, pneumococcal results

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses)

[Measurement index and dictionary terms](MEASURES.md#ra-capsule)

<a id="ra-new"></a>
### ra-new · Detectable antibody to an unfamiliar protein antigen

**47% versus 93% had detectable IgG against keyhole limpet hemocyanin.** No contrast interval reported in the abstract.

- Controlled immunization study during treatment · People with active rheumatoid arthritis taking methotrexate · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Rituximab plus methotrexate versus methotrexate alone
- Denominator — 103 participants enrolled. Per-test denominators unavailable in the abstract.
- Window — Before and four weeks after each immunization
- Limits — The criterion here was detection, rather than a specified fold increase. The antigen is a research probe.

[Bingham 2010](SOURCES.md#20039397) · PMID-20039397 · [PMID 20039397](https://pubmed.ncbi.nlm.nih.gov/20039397/)

Abstract · Abstract, KLH response

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses)

[Measurement index and dictionary terms](MEASURES.md#ra-new)

<a id="rheum-challenge"></a>
### rheum-challenge · Post-vaccination response in the small tested subset

**Five of eight retested participants still had suboptimal or inadequate responses on both the pneumococcal and Haemophilus assessments.** Descriptive result. No interval was extracted.

- Retrospective longitudinal single-center cohort · Rituximab-treated patients with rheumatic diseases, including 507 with rheumatoid arthritis · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Post-vaccine response against study criteria
- Denominator — 29 selected for specific antibody testing after low IgG or serious infection. Eight were retested after vaccination.
- Window — Six weeks after the vaccine challenge
- Limits — The initial tests and repeat tests were selective. This comparison cannot establish individual protection or explain the cohort-wide infection rates.

[Md Yusof 2019](SOURCES.md#31131994) · LEEDS-RTX · [PMID 31131994](https://pubmed.ncbi.nlm.nih.gov/31131994/)

Article and tables · Specific antibody responses, Figure 2A–B

> Source note · The text gives 281 serious infections. The four IgG columns of Table 4 do not sum to that total. Each rate is shown as published. No overall rate is reconstructed from the columns.

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses)

[Measurement index and dictionary terms](MEASURES.md#rheum-challenge)

<a id="siga-response"></a>
### siga-response · Proportion meeting the study definition of inadequate antibody response

**18.6% with selective IgA deficiency and 81.3% with ataxia-telangiectasia.** P &lt; 0.001 across groups.

- Cross-sectional clinical comparison including a vaccine response test · Patients with selective IgA deficiency or ataxia-telangiectasia · Serum
- Index · Inborn disorder · Vaccine probe · Response classification · Blood or serum
- Comparison — Response after pneumococcal polysaccharide vaccination in the two referral groups
- Denominator — 43 with selective IgA deficiency and 32 with ataxia-telangiectasia
- Window — Before and three weeks after vaccination
- Limits — Both groups had clinical diagnoses. The percentages apply to referral samples and to this response definition.

[Khanmohammadi 2022](SOURCES.md#35135457) · PMID-35135457 · [PMID 35135457](https://pubmed.ncbi.nlm.nih.gov/35135457/)

Abstract · Abstract, results

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-response)

<a id="siga-igg2"></a>
### siga-igg2 · Antibody response across twelve pneumococcal serotypes

**Responses varied with IgG2. Ten patients with normal IgG2 also had a subnormal vaccine response.** P = 0.004 for the reported relation with IgG2.

- Clinical history and immunization survey · Children and adults with low IgA referred to an immunology clinic · Serum
- Index · Inborn disorder · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Variation in vaccine response by IgG2 concentration
- Denominator — 52 immunized among 127 clinic patients aged 2–67 years
- Window — After immunization, interval unspecified in abstract
- Limits — A subclass concentration does not describe the entire response to individual antigens.

[Edwards 2004](SOURCES.md#15093556) · PMID-15093556 · [PMID 15093556](https://pubmed.ncbi.nlm.nih.gov/15093556/)

Abstract · Abstract, results

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-igg2)

<a id="xla-response"></a>
### xla-response · Influenza-responsive CD4 T cells after immunization

**Both groups showed an increase, with the largest frequencies at the later visits. The authors described similar fold changes at each follow-up.** Descriptive result. No interval was extracted.

- Longitudinal influenza immunization study · Patients with X-linked agammaglobulinemia on immunoglobulin replacement and age-matched controls · Peripheral blood
- Index · Inborn disorder · Vaccine probe · Cellular activity · Blood or serum
- Comparison — Change after immunization relative to each group’s baseline
- Denominator — 12 patients and 23 controls enrolled
- Window — Pre-vaccine, one week and months 1, 3 and 6
- Limits — The small study was not an equivalence trial. A response in circulating cells cannot establish prevention of influenza.

[Liu 2012](SOURCES.md#22289994) · PMID-22289994 · [PMID 22289994](https://pubmed.ncbi.nlm.nih.gov/22289994/)

Article and tables · Figure 4b–c and accompanying text

Questions · [T cells and supplied antibodies](ATLAS.md#xla-followup)

[Measurement index and dictionary terms](MEASURES.md#xla-response)

<a id="myeloma-cohort-response"></a>
### myeloma-cohort-response · Specific antibody response in the immunized subgroup

**No IgG response was recorded for 38% after pneumococcal polysaccharide, 35% after tetanus and 60% after diphtheria immunization.** Descriptive percentages without contrast intervals. The table combines intermediate and poor responses.

- Prospective infection monitoring with immunization substudy · People with myeloma, predominantly in plateau phase · Serum
- Index · Acquired dysfunction · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Post-vaccination antibody responses and differences in background immunity
- Denominator — 41 of 102 participants were immunized. Forty contributed per antigen because the missed vaccinations differed by person.
- Window — Immediately before and four weeks after immunization
- Limits — The subgroup was selected for stable disease and willingness to participate. Prospective infection monitoring ended at immunization. The analysis of earlier illness includes retrospective records.

[Hargreaves 1995](SOURCES.md#7730490) · UK-MYELOMA-COHORT · [PMID 7730490](https://pubmed.ncbi.nlm.nih.gov/7730490/)

Article and tables · Methods, infection monitoring and immunization, Results and Table 4

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

[Measurement index and dictionary terms](MEASURES.md#myeloma-cohort-response)

<a id="alaska-35"></a>
### alaska-35 · Surface antibody still at least 10 mIU/mL

**53 of 112 (47.3%) met the criterion at this visit.** Descriptive result. No interval was extracted.

- Long-term follow-up with a booster substudy · Alaska Native participants who responded to the original vaccination series and did not participate at the 22- or 30-year visits · Serum
- Index · Healthy volunteers · Vaccine probe · Response classification · Blood or serum
- Comparison — Persistence relative to the study’s anti-HBs threshold
- Denominator — 112 initial responders in the group 1 analysis
- Window — 35 years after primary immunization in 1981–1982
- Limits — The denominator excludes people who took part in either of two earlier follow-ups. A later paper modeled the whole responder cohort.

[Bruce 2022](SOURCES.md#35320592) · ALASKA-HEPB · [PMID 35320592](https://pubmed.ncbi.nlm.nih.gov/35320592/)

Article and tables · Table 2, group 1

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39436230/) · A 2024 erratum is indexed at Hepatology 80, E90. Its text was unavailable for this reading. The year 35 subgroup values are from the posted article, pending a check against the correction.

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Measurement index and dictionary terms](MEASURES.md#alaska-35)

<a id="alaska-35-boost"></a>
### alaska-35-boost · Return to the surface antibody criterion following a booster

**28 of 38 (73.7%) reached the criterion.** Descriptive result. No interval was extracted.

- Long-term follow-up with a booster substudy · Alaska Native participants who responded to the original vaccination series and did not participate at the 22- or 30-year visits · Serum
- Index · Healthy volunteers · Vaccine probe · Response classification · Blood or serum
- Comparison — After boosting versus a subthreshold pre-booster result
- Denominator — 38 tested among 59 below the study threshold in group 1
- Window — Approximately 30 days after boosting at year 35
- Limits — Only 38 of the 59 below the threshold contributed to this booster comparison. Extrapolating to all 59 assumes that the nonparticipants would respond similarly.

[Bruce 2022](SOURCES.md#35320592) · ALASKA-HEPB · [PMID 35320592](https://pubmed.ncbi.nlm.nih.gov/35320592/)

Article and tables · Table 3 and group 1 projection

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39436230/) · A 2024 erratum is indexed at Hepatology 80, E90. Its text was unavailable for this reading. The year 35 subgroup values are from the posted article, pending a check against the correction.

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Measurement index and dictionary terms](MEASURES.md#alaska-35-boost)

<a id="alaska-41"></a>
### alaska-41 · Proportion estimated to retain antibody, with a separate estimate incorporating recall

**32% for circulating antibody alone. With an estimated additional 59 percentage points from recall, 91% met the composite serologic definition.** 95% CI 29–34% for circulating antibody. The composite combines a survival model and a booster substudy.

- Extended longitudinal cohort with booster subsamples and modeling · Children and adults who responded to hepatitis B vaccination in Alaska in 1981–1982 · Serum
- Index · Healthy volunteers · Vaccine probe · Model or inferred quantity · Blood or serum
- Comparison — Modeled proportion retaining anti-HBs of at least 10 mIU/mL since primary response
- Denominator — 1,351 initial responders among 1,630 who completed the series. 180 participants at the year 41 visit.
- Window — 41 years after vaccination
- Limits — The 91% is a population projection. It is neither a measured fraction of the 180 attendees nor a randomized vaccine efficacy estimate.

[Steinberg 2026](SOURCES.md#42319091) · ALASKA-HEPB · [PMID 42319091](https://pubmed.ncbi.nlm.nih.gov/42319091/)

Article and tables · Figures 2–3 and Methods, analysis of immune memory

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Measurement index and dictionary terms](MEASURES.md#alaska-41)

<a id="alaska-41-boost"></a>
### alaska-41-boost · Surface antibody at least 10 mIU/mL following boosting

**25 of 29 (86%) reached the criterion.** 95% CI 68–96%.

- Extended longitudinal cohort with booster subsamples and modeling · Children and adults who responded to hepatitis B vaccination in Alaska in 1981–1982 · Serum
- Index · Healthy volunteers · Vaccine probe · Response classification · Blood or serum
- Comparison — Post-booster result following low circulating antibody
- Denominator — 29 participants evaluated after boosting at year 41
- Window — Four weeks after the booster
- Limits — This small subset contributes to the composite estimate. Counting the estimate and these participants as independent information would duplicate evidence.

[Steinberg 2026](SOURCES.md#42319091) · ALASKA-HEPB · [PMID 42319091](https://pubmed.ncbi.nlm.nih.gov/42319091/)

Article and tables · Figure 3 and year 41 booster results

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Measurement index and dictionary terms](MEASURES.md#alaska-41-boost)

<a id="menc-child"></a>
### menc-child · Antibody activity, avidity and recall at age four

**Average antibody concentration and bactericidal titer had returned to pre-vaccine levels. Avidity remained elevated and both antibody and activity increased again one month after boosting.** No contrast interval reported in the abstract.

- Follow-up with a test immunization in childhood · Children primed against meningococcal group C in infancy in a UK vaccine study · Serum
- Index · Healthy volunteers · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Prior primary response versus late antibody, avidity and booster response
- Denominator — Children followed to age four. Analysis size unavailable in the abstract.
- Window — After infant immunization, at 13–16 months and age four
- Limits — The abstract discusses two formulations and separate booster ages. The age-four comparison cannot determine what happened between visits.

[Borrow 2002](SOURCES.md#12402208) · PMID-12402208 · [PMID 12402208](https://pubmed.ncbi.nlm.nih.gov/12402208/)

Abstract · Abstract, childhood persistence and boosting

Questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Measurement index and dictionary terms](MEASURES.md#menc-child)

<a id="menc-adolescent"></a>
### menc-adolescent · Serum bactericidal antibody before and after immunization

**75% met the study activity threshold at baseline. In the polysaccharide group the first detected increase in the geometric mean titer was on day 5.** No contrast interval reported in the abstract.

- Randomized comparison of two repeat immunizations · Previously vaccinated adolescents aged 13–15 years · Serum
- Index · Healthy volunteers · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Before and after repeat immunization, with conjugate and polysaccharide groups
- Denominator — 274 adolescents. Average of 3.7 years since their prior vaccination.
- Window — Baseline, two visits during days 2–7 and day 28
- Limits — Early sampling days varied among participants. The observation describes a group change and does not give a time of protection for an individual.

[Snape 2006](SOURCES.md#17083009) · PMID-17083009 · [PMID 17083009](https://pubmed.ncbi.nlm.nih.gov/17083009/)

Abstract · Abstract, results

Questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Measurement index and dictionary terms](MEASURES.md#menc-adolescent)

<a id="bee-primary"></a>
### bee-primary · Proportion reaching the anti-HBs criterion at the primary visit

**162/174 (93.1%), 168/169 (99.4%) and 133/165 (80.6%), respectively. Stratified differences versus the alum group were 12.5 and 18.4 percentage points.** 97.5% CIs 4.1–20.9 and 10.4–26.2 percentage points.

- BEe-HIVe randomized immunization trial, group A · Adults with treated HIV and prior nonresponse to hepatitis B vaccine at 41 sites in ten countries · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Two-dose CpG-adjuvanted, three-dose CpG-adjuvanted and three-dose alum-adjuvanted vaccine groups, respectively
- Denominator — 561 adults randomized. The three primary response analyses included 174, 169 and 165 participants.
- Window — Week 12 for the first group and week 28 for both three-dose groups
- Limits — The primary visits occurred at different times. The trial assessed antibody in people with a previous nonresponse and cannot establish clinical efficacy against incident disease.

[Marks 2025](SOURCES.md#39616603) · NCT04193189 · [PMID 39616603](https://pubmed.ncbi.nlm.nih.gov/39616603/)

Article and figures · Figure 2A and primary efficacy analysis

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#bee-primary)

<a id="bee-late"></a>
### bee-late · Proportion meeting the serum antibody criterion at the end of the study

**86.1%, 97.2% and 57.5%, respectively.** Group contrast intervals are displayed in the paper’s figure and were not extracted here.

- Prespecified secondary follow-up of a randomized trial · BEe-HIVe group A participants with HIV and prior vaccine nonresponse · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Two-dose CpG, three-dose CpG and three-dose alum groups, respectively
- Denominator — Published analysis counts of 173, 177 and 174 participants, respectively
- Window — Week 72, corresponding to 68 or 48 weeks after the final dose
- Limits — The publication and registry give different analysis counts. Their populations cannot be assumed identical.

[Marks 2025](SOURCES.md#40601334) · NCT04193189 · [PMID 40601334](https://pubmed.ncbi.nlm.nih.gov/40601334/)

Article results and figure legend · End-of-study report, results and Figure B

> [Source notice](https://clinicaltrials.gov/study/NCT04193189?tab=results) · At week 72, group A in the registry uses 159, 161 and 153 available observations, compared with 173, 177 and 174 in the paper. The second percentage differs by 0.3 percentage points. The exact handling of visit windows and missing measurements remains unresolved.

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#bee-late)

<a id="bee-registry"></a>
### bee-registry · Registry proportion with a seroprotection response in randomized group A

**86.1%, 96.9% and 57.5%, respectively.** Group-specific intervals are not supplied for group A in this outcome table.

- Registry results for the prespecified time point · Adults with treated HIV included in randomized group A · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Two-dose CpG, three-dose CpG and three-dose alum groups, respectively
- Denominator — 159, 161 and 153 participants with observed data for the week 72 visit
- Window — Week 72 available observations
- Limits — The separate group B result in the table is a different cohort. The registry’s available-visit counts are smaller than those reported in the paper.

[BEe-HIVe](SOURCES.md#nct04193189) · NCT04193189 · [NCT04193189](https://clinicaltrials.gov/study/NCT04193189?tab=results)

Registry results · Results, outcome 3, percentage with seroprotection response, week 72, first three groups

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#bee-registry)

<a id="mil-hbv-response"></a>
### mil-hbv-response · Participants reaching the study response criterion

**217 of 626 (34.7%) met the criterion.** Descriptive result. No interval was extracted.

- Longitudinal observational cohort with post-vaccination serum testing · US military HIV cohort participants without evidence of hepatitis B at initial assessment · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Initial anti-HBs at or above 10 IU/L versus below that criterion
- Denominator — 626 of 972 vaccinated participants with an initial antibody result
- Window — Three to nine months after last recorded vaccination
- Limits — This older cohort used available vaccination records and specimens, with incomplete courses possible. Calendar period and HIV treatment differ from the later randomized trial.

[Landrum 2010](SOURCES.md#19487908) · US-NHS-HBV · [PMID 19487908](https://pubmed.ncbi.nlm.nih.gov/19487908/)

Article and tables · Methods, vaccine response and Table 1 panel C

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#mil-hbv-response)

<a id="mmr-breadth"></a>
### mmr-breadth · Overall diversity of recognized antibody targets

**The diversity measure increased over the interval between samples.** Descriptive result. No interval was extracted.

- Longitudinal comparison group within an antibody repertoire study · Young children sampled before and after first measles, mumps and rubella vaccination · Plasma
- Index · Healthy volunteers · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — After the first MMR vaccination versus before vaccination
- Denominator — 33 paired samples from children
- Window — Paired visits in early childhood
- Limits — Antibody breadth normally increases during early childhood. This comparison cannot separate maturation and intervening exposures from the vaccine contribution.

[Mina 2019](SOURCES.md#31672891) · MMR-SERIES · [PMID 31672891](https://pubmed.ncbi.nlm.nih.gov/31672891/)

Article and tables · Figure 1 and section on the MMR vaccine cohort

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#mmr-breadth)

<a id="rtss-tcells"></a>
### rtss-tcells · Antigen-responsive CD4 memory subsets

**Both central and effector memory subsets contributed. The effector memory population included more IL-2- and TNF-producing responders to the malaria component in vaccinees than in controls.** Descriptive result. No interval was extracted.

- Nested immune analysis in the phase 3 malaria vaccine trial · Trial participants aged 5–17 months in Mozambique and Tanzania with no reported malaria in the selected follow-up period · Peripheral blood
- Index · Healthy volunteers · Vaccine probe · Cellular activity · Blood or serum
- Comparison — Malaria vaccination versus active comparator, accounting for baseline responses
- Denominator — 179 selected children, including 105 in the malaria vaccine group and 74 active controls
- Window — Before vaccination and about one month after the primary series
- Limits — The investigators selected children without detected malaria episodes during 18 months after the primary series. The immune subset cannot compare cases with children without malaria.

[Moncunill 2017](SOURCES.md#28878775) · NCT00866619 · [PMID 28878775](https://pubmed.ncbi.nlm.nih.gov/28878775/)

Article and tables · Study population and Figure 2A

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial) · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#rtss-tcells)

<a id="junju-mbc"></a>
### junju-mbc · Breadth of the memory B-cell response in an ex vivo assay

**55 of 90 children had no detectable response to the panel, 16 recognized one antigen, 7 recognized two and 12 recognized three or four.** Descriptive result. No interval was extracted.

- Immune sampling before a season of prospective weekly malaria surveillance · Kenyan children aged 1–12 years with prior clinical malaria in the Junju cohort · Peripheral blood
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Number of recognized antigens across a panel of six
- Denominator — 96 selected from 316 surveyed children. 90 had evaluable memory B-cell assays.
- Window — March 2016 before seasonal follow-up
- Limits — Six samples were excluded and two antigens could be evaluated in only 62 children. An unobserved response is not proof that no memory cells are present.

[Jahnmatz 2022](SOURCES.md#35355994) · JUNJU-2016 · [PMID 35355994](https://pubmed.ncbi.nlm.nih.gov/35355994/)

Article and tables · Figure 3D and Results, proportions responding by breadth

Questions · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort)

[Measurement index and dictionary terms](MEASURES.md#junju-mbc)

<a id="sps-recall"></a>
### sps-recall · Cell-mediated immunity and antibody following immunization

**At six weeks and one year, estimated increases over placebo were 85% and 42% for responder cell frequency, 120% and 60% for ELISpot and 78% and 20% for antibody. Cellular responses remained elevated at year three.** At six weeks both cellular responses were lower at age 70 or above than at 60–69 years (both P &lt; .001). Figure 3 shows 95% intervals.

- Randomized double-blind vaccine trial with serial immune sampling · Adults aged 60 or older in the two-site immunology substudy of the Shingles Prevention Study · Blood
- Index · Healthy volunteers · Vaccine probe · Multiple readouts · Blood or serum
- Comparison — Live zoster vaccine versus placebo
- Denominator — 1,395 at baseline in the immune substudy. Usable specimens varied by assay and visit.
- Window — Baseline, six weeks and years 1, 2 and 3
- Limits — These are adjusted increases over contemporaneous placebo, not percentages of people responding. Placebo ELISpot values drifted over time. Group patterns cannot assign protection to individual markers.

[Levin 2008](SOURCES.md#18419349) · SHINGLES-PREVENTION · [PMID 18419349](https://pubmed.ncbi.nlm.nih.gov/18419349/)

Article and tables · Table 2 and Figures 2–4, responses over time and by age

Questions · [Recall in older adults](ATLAS.md#zoster-age)

[Measurement index and dictionary terms](MEASURES.md#sps-recall)

<a id="pertussis-tonsil"></a>
### pertussis-tonsil · Resident-phenotype CD4 responses to pertussis antigens

**Tonsil contained more CD4 cells with a resident phenotype than blood. Within tonsil the whole-cell primed group had higher frequencies of responders producing IFN-γ or IL-17.** Descriptive result. No interval was extracted.

- Comparison of paired tissues with antigen-specific functional testing · Adults undergoing elective tonsillectomy with documented childhood priming histories · Tonsil and blood
- Index · Mixed populations · Cell or tissue assay · Cellular activity · Blood with paired assessment
- Comparison — Whole-cell versus acellular childhood priming
- Denominator — 20 adult surgical patients, 10 in each childhood vaccination group
- Window — Adult tissue sampling long after childhood vaccination
- Limits — The tissue comparison and the historical vaccine contrast have different designs. Tissue sampling at surgery selects a clinical population.

[McCarthy 2024](SOURCES.md#38290045) · PERTUSSIS-TONSIL · [PMID 38290045](https://pubmed.ncbi.nlm.nih.gov/38290045/)

Article and tables · Figure 2A–B and tonsil results

Questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

[Measurement index and dictionary terms](MEASURES.md#pertussis-tonsil)

<a id="pertussis-nasal"></a>
### pertussis-nasal · Nasal CD4 memory responses to pertussis antigens

**Responsive cells were detected in 80–90% of donors depending on the antigen. Frequencies producing IFN-γ or IL-17 were higher in the whole-cell primed group.** Descriptive result. No interval was extracted.

- Comparison of paired tissues with antigen-specific functional testing · Healthy adults with childhood vaccination histories · Nasal mucosa
- Index · Healthy volunteers · Cell or tissue assay · Cellular activity · Airway
- Comparison — Whole-cell versus acellular childhood priming
- Denominator — 20 adult nasal sample donors
- Window — 20–30 years after childhood vaccination
- Limits — This is a separate sample of healthy donors. Intervening exposures and age could affect results. No subsequent illness was ascertained here.

[McCarthy 2024](SOURCES.md#38290045) · PERTUSSIS-NASAL · [PMID 38290045](https://pubmed.ncbi.nlm.nih.gov/38290045/)

Article and tables · Figure 2C–D and nasal tissue results

Questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

[Measurement index and dictionary terms](MEASURES.md#pertussis-nasal)

<a id="flu-challenge-memory"></a>
### flu-challenge-memory · Influenza-responsive T cells in relation to symptoms after controlled exposure

**T-cell responses increased by day 7. Higher pre-existing CD4 responses were associated with milder illness. The same association was not observed for CD8 in this analysis.** No contrast interval reported in the abstract.

- Controlled human challenge with longitudinal immune observations · Healthy adult volunteers without detectable serum antibody to the study influenza strains · Blood and clinical surveillance
- Index · Healthy volunteers · Controlled human infection · Clinical association · Blood with paired assessment
- Comparison — Baseline response versus change after challenge and variation in subsequent symptoms
- Denominator — Selected volunteers, analysis size unavailable in abstract
- Window — Before exposure and through the first week
- Limits — Exposure was controlled but baseline immunity was not assigned. Participants were selected on their serum antibody status. This is an experimental illness outcome.

[Wilkinson 2012](SOURCES.md#22286307) · PMID-22286307 · [PMID 22286307](https://pubmed.ncbi.nlm.nih.gov/22286307/)

Abstract · Abstract, controlled exposure findings

Questions · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

[Measurement index and dictionary terms](MEASURES.md#flu-challenge-memory)

<a id="flu-watch-t"></a>
### flu-watch-t · Preseason influenza nucleoprotein-specific T-cell response

**730 of 1,703 baseline observations (43%) met the nucleoprotein response criterion.** Descriptive result. No interval was extracted.

- Prospective population cohort with baseline functional immune assessment · Community participants aged five years or older under influenza surveillance, including some with chronic illness · Blood
- Index · Community cohort · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Presence versus absence of an influenza-reactive response at baseline
- Denominator — 1,414 people contributing 1,703 baseline observation sets
- Window — Before seasonal surveillance, 2006–2010
- Limits — Participants could contribute at most one baseline response per season, including repeated participants across years.

[Hayward 2015](SOURCES.md#25844934) · FLU-WATCH · [PMID 25844934](https://pubmed.ncbi.nlm.nih.gov/25844934/)

Author manuscript · Manuscript, Results and Figure 1D

> Catalog note · The repository manuscript gives the numbers of people, observations across seasons, paired sera and illness reports separately. A person may contribute to more than one season.

Questions · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

[Measurement index and dictionary terms](MEASURES.md#flu-watch-t)

<a id="activate-immune"></a>
### activate-immune · Change in cytokine production after unrelated stimulation

**Several responses including TNF, IL-1β and IL-10 increased more after vaccination. An increase was not reported for IL-6.** Descriptive result. No interval was extracted.

- ACTIVATE randomized double-blind trial, interim report · Older adults receiving BCG or placebo at discharge from hospital in Greece · Peripheral blood
- Index · Disease cohort · Vaccine probe · Cellular activity · Blood or serum
- Comparison — BCG vaccination versus placebo
- Denominator — 57 in the immune subgroup, 26 vaccinated and 31 placebo recipients
- Window — Before vaccination and three months later
- Limits — Follow-up samples were missing for reasons including illness and death. The authors state that the subgroup was too small to evaluate a clinical correlate.

[Giamarellos-Bourboulis 2020](SOURCES.md#32941801) · NCT03296423 · [PMID 32941801](https://pubmed.ncbi.nlm.nih.gov/32941801/)

Article and tables · Figure 3A–E and cytokine analysis

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#activate-immune)

<a id="bcg-responses"></a>
### bcg-responses · IL-6 response of blood cells to influenza antigens

**Median IL-6 was 17,285 pg/mL after BCG versus 12,550 pg/mL after placebo.** IQR 10,626–30,667 versus 8,396–20,237 pg/mL. P = .04.

- Multicenter randomized placebo-controlled respiratory infection trial · Volunteers aged 60 or older during the COVID-19 pandemic · Blood
- Index · Healthy volunteers · Vaccine probe · Cellular activity · Blood or serum
- Comparison — BCG vaccination versus placebo
- Denominator — 105 of 2,014 randomized participants contributed to the subgroup, 50 in the BCG group and 55 in the placebo group.
- Window — Month 12, at the end of clinical follow-up
- Limits — One of several responses in a subgroup. A measurement at the end of follow-up cannot serve as a prospective marker for the preceding year.

[Moorlag 2022](SOURCES.md#35247264) · NCT04417335 · [PMID 35247264](https://pubmed.ncbi.nlm.nih.gov/35247264/)

Article and tables · Figure 3A and results, cytokine responses at month 12

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#bcg-responses)

<a id="trialnet-existing"></a>
### trialnet-existing · Pre-existing antibody titers after B-cell treatment

**The authors found no clear change over the year for tetanus, diphtheria, measles, mumps or rubella.** Descriptive result. No interval was extracted.

- Immunization substudy including participants who received the study course · Participants with recent-onset type 1 diabetes in a randomized anti-CD20 trial · Serum
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Antibody amount or binding · Blood or serum
- Comparison — Rituximab versus placebo
- Denominator — 75 participants in the report, 46 rituximab and 29 placebo. Subsets vary by assay.
- Window — Baseline to month 12
- Limits — The measurements precede the recall immunization. Persistence of already secreted antibody is distinct from a response to a new exposure.

[Pescovitz 2011](SOURCES.md#21908031) · TRIALNET-RTX · [PMID 21908031](https://pubmed.ncbi.nlm.nih.gov/21908031/)

Article and tables · Figure 1A–E and preceding results

Questions · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

[Measurement index and dictionary terms](MEASURES.md#trialnet-existing)

<a id="trialnet-recall"></a>
### trialnet-recall · Greater than twofold antibody rise after a booster during B-cell recovery

**67% versus 83% for tetanus and 69% versus 76% for diphtheria.** Between-group P = 0.25 and 0.77, respectively.

- Immunization substudy including participants who received the study course · Participants with recent-onset type 1 diabetes in a randomized anti-CD20 trial · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Rituximab versus placebo
- Denominator — 75 participants in the report, 46 rituximab and 29 placebo. Subsets vary by assay.
- Window — One month after the month 12 immunization
- Limits — These differences are imprecise. The trial did not establish equivalence of antibody concentrations or clinical outcomes.

[Pescovitz 2011](SOURCES.md#21908031) · TRIALNET-RTX · [PMID 21908031](https://pubmed.ncbi.nlm.nih.gov/21908031/)

Article and tables · Figure 1D–E and results, recall response

Questions · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

[Measurement index and dictionary terms](MEASURES.md#trialnet-recall)

<a id="trialnet-b-count"></a>
### trialnet-b-count · Total B-cell abundance and the later toxoid response

**A correlation between the CD19 count at month 12 and the subsequent antibody response was not detected.** P = 0.68 for tetanus and 0.64 for diphtheria.

- Immunization substudy including participants who received the study course · Participants with recent-onset type 1 diabetes in a randomized anti-CD20 trial · Blood and serum
- Index · Immunomodulatory therapy · Vaccine probe · Clinical association · Blood or serum
- Comparison — Individual cell count versus subsequent response
- Denominator — 75 participants in the report, 46 rituximab and 29 placebo. Subsets vary by assay.
- Window — Month 12 counts and week 56 response
- Limits — Absence of a detected correlation in a small substudy cannot rule out an association with particular subsets.

[Pescovitz 2011](SOURCES.md#21908031) · TRIALNET-RTX · [PMID 21908031](https://pubmed.ncbi.nlm.nih.gov/21908031/)

Article and tables · Results on B-lymphocyte subpopulations at 12 months

Questions · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

[Measurement index and dictionary terms](MEASURES.md#trialnet-b-count)

<a id="hct-recall-cells"></a>
### hct-recall-cells · Early increase in circulating tetanus-specific antibody-secreting cells

**15 of 23 recipients (65.2%) showed an increase. All evaluable healthy donors had an increase.** Descriptive result. No interval was extracted.

- Longitudinal revaccination study with healthy donor comparison · Recipients more than 180 days after allogeneic hematopoietic stem cell transplantation · Peripheral blood
- Index · Acquired dysfunction · Vaccine probe · Cell abundance · Blood or serum
- Comparison — Change after the first revaccination versus baseline
- Denominator — 27 enrolled recipients, 23 evaluable for the early tetanus cell response
- Window — Day 7 after the first immunization
- Limits — Assay availability differed by antigen. Cells present after transplantation need not originate from the recipient’s earlier immune memory.

[Winkler 2020](SOURCES.md#32519092) · ERLANGEN-HCT · [PMID 32519092](https://pubmed.ncbi.nlm.nih.gov/32519092/)

Article and tables · Figure 4C–D and preceding results

Questions · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

[Measurement index and dictionary terms](MEASURES.md#hct-recall-cells)

<a id="hct-recall-serum"></a>
### hct-recall-serum · Serum tetanus antibody response among evaluable transplant recipients

**13 of 18 (72%) at week 4 and 19 of 19 (100%) at week 52 met the response definition.** Descriptive result. No interval was extracted.

- Longitudinal revaccination study with healthy donor comparison · Recipients more than 180 days after allogeneic hematopoietic stem cell transplantation · Serum
- Index · Acquired dysfunction · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Change after the first revaccination versus baseline
- Denominator — 18 at week 4 and 19 at week 52
- Window — Four and 52 weeks after starting revaccination
- Limits — Missing visits mean these proportions are not a paired trajectory. Repeated immunizations occurred during follow-up.

[Winkler 2020](SOURCES.md#32519092) · ERLANGEN-HCT · [PMID 32519092](https://pubmed.ncbi.nlm.nih.gov/32519092/)

Article and tables · Table 2, tetanus responder row

Questions · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

[Measurement index and dictionary terms](MEASURES.md#hct-recall-serum)

<a id="hct-pneumococcus"></a>
### hct-pneumococcus · Serotype 1 pneumococcal response versus an absolute titer criterion

**At week 52, 13 of 19 (68%) were responders and 15 of 19 (79%) met the titer criterion.** Descriptive result. No interval was extracted.

- Longitudinal revaccination study with healthy donor comparison · Recipients more than 180 days after allogeneic hematopoietic stem cell transplantation · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Two response definitions in the same group
- Denominator — 19 transplant recipients tested at week 52
- Window — Week 52
- Limits — A person with a high pre-existing level might meet the titer criterion without a large rise. The study tested selected serotypes.

[Winkler 2020](SOURCES.md#32519092) · ERLANGEN-HCT · [PMID 32519092](https://pubmed.ncbi.nlm.nih.gov/32519092/)

Article and tables · Table 2, pneumococcus serotype 1 rows

Questions · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

[Measurement index and dictionary terms](MEASURES.md#hct-pneumococcus)

<a id="leap-serum"></a>
### leap-serum · Peanut-specific IgG4 over time

**IgG4 increased in both study groups, with a larger increase in the consumption group. The IgG4 to IgE ratio rose during the first 30 months in this group.** P &lt; 0.001 for the difference in IgG4 changes.

- Randomized early exposure versus avoidance, stratified by initial skin test · Infants with severe eczema, egg allergy or both enrolled in the UK LEAP trial · Serum
- Index · Disease cohort · Assigned treatment or comparison · Antibody amount or binding · Blood or serum
- Comparison — Early peanut consumption versus avoidance
- Denominator — 640 randomized infants, with sera available at different visits
- Window — Infancy to 60 months of age
- Limits — The ratio combines two changing quantities. The group-level antibody pattern cannot identify whether a particular child was clinically tolerant.

[Du Toit 2015](SOURCES.md#25705822) · NCT00329784 · [PMID 25705822](https://pubmed.ncbi.nlm.nih.gov/25705822/)

Article and tables · Figure 3B and longitudinal immunoglobulin results. See the corrected legend for units and ratio.

> [Source notice](https://www.nejm.org/doi/10.1056/NEJMx150044) · The journal corrected the units used in converting peanut-specific IgG4 and the expression for the IgG4 to IgE ratio in the Figure 3 legend. The atlas reports the direction of change. Clinical allergy counts in Figure 2 also agree with the registry.

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-serum)

<a id="leap-negative"></a>
### leap-negative · Peanut allergy at age five, initially skin-test negative

**5 of 267 (1.9%) versus 36 of 263 (13.7%). Absolute difference 11.8 percentage points in favor of the consumption group.** 95% CI 3.4–20.3 percentage points.

- Randomized early exposure versus avoidance, stratified by initial skin test · Infants with severe eczema, egg allergy or both enrolled in the UK LEAP trial · Clinical allergy assessment
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Early peanut consumption versus avoidance
- Denominator — 530 evaluated of 542 in the initially negative stratum
- Window — Age 60 months
- Limits — The protocol used supervised food challenges for most participants and an algorithm for others. The analysis concerns infants meeting trial eligibility criteria.

[Du Toit 2015](SOURCES.md#25705822) · NCT00329784 · [PMID 25705822](https://pubmed.ncbi.nlm.nih.gov/25705822/)

Article and tables · Figure 2 and Results, negative stratum. Counts checked against NCT00329784 outcome 1.

> [Source notice](https://www.nejm.org/doi/10.1056/NEJMx150044) · The journal corrected the units used in converting peanut-specific IgG4 and the expression for the IgG4 to IgE ratio in the Figure 3 legend. The atlas reports the direction of change. Clinical allergy counts in Figure 2 also agree with the registry.

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-negative)

<a id="leap-positive"></a>
### leap-positive · Peanut allergy at age five, initially skin-test positive within trial eligibility

**5 of 47 (10.6%) versus 18 of 51 (35.3%). Absolute difference 24.7 percentage points in favor of the consumption group.** 95% CI 4.9–43.3 percentage points.

- Randomized early exposure versus avoidance, stratified by initial skin test · Infants with severe eczema, egg allergy or both enrolled in the UK LEAP trial · Clinical allergy assessment
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Early peanut consumption versus avoidance
- Denominator — 98 evaluated in the initially positive stratum
- Window — Age 60 months
- Limits — This smaller subgroup included limited initial skin reactivity. The trial excluded infants with stronger baseline reactivity. The two strata do not constitute a formal test for interaction.

[Du Toit 2015](SOURCES.md#25705822) · NCT00329784 · [PMID 25705822](https://pubmed.ncbi.nlm.nih.gov/25705822/)

Article and tables · Figure 2 and Results, positive stratum. Counts checked against NCT00329784 outcome 1.

> [Source notice](https://www.nejm.org/doi/10.1056/NEJMx150044) · The journal corrected the units used in converting peanut-specific IgG4 and the expression for the IgG4 to IgE ratio in the Figure 3 legend. The atlas reports the direction of change. Clinical allergy counts in Figure 2 also agree with the registry.

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-positive)

<a id="leap-specificity"></a>
### leap-specificity · Change in IgG4 recognition of selected peanut epitopes

**Recognition expanded earlier with consumption, especially in initially sensitized children. The groups had similar levels on this panel by age five.** Descriptive result. No interval was extracted.

- Laboratory analysis of a per-protocol subset of the prevention trial · LEAP participants with samples for epitope-level analysis · Serum
- Index · Disease cohort · Assigned treatment or comparison · Antibody amount or binding · Blood or serum
- Comparison — Early peanut consumption versus avoidance
- Denominator — 341 children, 169 from the consumption group and 172 from the avoidance group
- Window — Four time points through age five
- Limits — A selected epitope panel and total peanut-specific IgG4 measure different properties. This analysis reuses a subset with adherence and sample requirements.

[Suarez-Farinas 2021](SOURCES.md#33592205) · NCT00329784 · [PMID 33592205](https://pubmed.ncbi.nlm.nih.gov/33592205/)

Article and tables · Figure 1, Figure E5 and accompanying analysis of selected epitopes

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-specificity)

<a id="leap-avoidance"></a>
### leap-avoidance · Peanut allergy after the avoidance year

**13 of 270 (4.8%) versus 52 of 280 (18.6%).** P &lt; 0.001.

- Follow-up of earlier randomized groups during a common avoidance period · Children returning from LEAP for LEAP-On · Clinical allergy assessment
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Original consumption versus original avoidance assignment
- Denominator — 550 participants with known outcome, 515 assessed by challenge
- Window — Age 72 months after a year of planned avoidance
- Limits — The two groups differed in adherence to avoidance. This is follow-up of the original trial with a new protocol, not a second independent randomization.

[Du Toit 2016](SOURCES.md#26942922) · NCT01366846 · [PMID 26942922](https://pubmed.ncbi.nlm.nih.gov/26942922/)

Article and tables · Figure 1 and outcome ascertainment. Counts checked against NCT01366846 outcome 2.

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-avoidance)

<a id="leap-teen"></a>
### leap-teen · Peanut allergy at the adolescent assessment

**11 of 251 (4.4%) versus 38 of 246 (15.4%).** P &lt; 0.001.

- Follow-up according to the original randomized exposure · Original LEAP participants returning for LEAP-Trio during adolescence · Clinical allergy assessment
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Original consumption versus original avoidance assignment
- Denominator — 497 of the original 640 with determinate outcomes, 400 assessed by challenge
- Window — Target visit at age 144 months
- Limits — Diet after the trial was chosen by families. Some participants were lost and 97 classifications came from other evidence. The additional family members in the registry are excluded.

[Du Toit 2024](SOURCES.md#38804779) · NCT03546413 · [PMID 38804779](https://pubmed.ncbi.nlm.nih.gov/38804779/)

Article and tables · Figure 1 and outcome ascertainment. Proportions checked against NCT03546413 outcome 1.

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-teen)

<a id="leap-other"></a>
### leap-other · Asthma diagnosis and broader allergic disease burden

**No clear difference in asthma diagnosis at the three visits or in combined allergic disease burden at months 60 and 72.** Descriptive result. No interval was extracted.

- Secondary analysis by original trial assignment · LEAP and LEAP-On participants evaluated for other allergic disease · Clinical follow-up
- Index · Disease cohort · Assigned treatment or comparison · Clinical course · Whole person
- Comparison — Original consumption versus avoidance groups
- Denominator — Original trial of 640 children with visit-specific follow-up
- Window — Assessments at 30, 60 and 72 months
- Limits — A secondary comparison with multiple outcomes. These data do not establish equivalence. The outcome definitions differ from the peanut challenge.

[du Toit 2018](SOURCES.md#29097103) · NCT00329784 · [PMID 29097103](https://pubmed.ncbi.nlm.nih.gov/29097103/)

Article and tables · Figures 1 and 7 and Table E1

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Measurement index and dictionary terms](MEASURES.md#leap-other)

<a id="palisade-challenge"></a>
### palisade-challenge · Participants tolerating the prespecified challenge threshold without dose-limiting symptoms

**250 of 372 (67.2%) versus 5 of 124 (4.0%). Difference 63.2 percentage points.** 95% CI 53.0–73.3 percentage points.

- Randomized placebo-controlled oral immunotherapy trial · Children and adolescents aged 4–17 years with established peanut allergy in PALISADE · Supervised food challenge
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Active treatment versus placebo
- Denominator — 496 participants aged 4–17 among 551 participants who received a study intervention
- Window — Trial exit after the treatment period
- Limits — The primary result applies to the pediatric age range during treatment. Efficacy was not demonstrated in the older participants. The endpoint cannot establish durable tolerance after stopping.

[PALISADE 2018](SOURCES.md#30449234) · NCT02635776 · [PMID 30449234](https://pubmed.ncbi.nlm.nih.gov/30449234/)

Abstract · Abstract, primary efficacy endpoint

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

[Measurement index and dictionary terms](MEASURES.md#palisade-challenge)

<a id="palisade-events"></a>
### palisade-events · Participants whose maximum adverse event severity was severe during treatment

**4.3% versus 0.8%.** No contrast interval reported in the abstract.

- Randomized placebo-controlled oral immunotherapy trial · Children and adolescents aged 4–17 years with established peanut allergy in PALISADE · Trial safety follow-up
- Index · Disease cohort · Assigned treatment or comparison · Clinical course · Whole person
- Comparison — Active treatment versus placebo
- Denominator — 496 participants aged 4–17 among 551 participants who received a study intervention
- Window — During treatment
- Limits — Severity grading differs from classification as a serious adverse event. Treatment-period adverse events differ from symptoms during the exit challenge.

[PALISADE 2018](SOURCES.md#30449234) · NCT02635776 · [PMID 30449234](https://pubmed.ncbi.nlm.nih.gov/30449234/)

Abstract · Abstract, intervention-period adverse events

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

[Measurement index and dictionary terms](MEASURES.md#palisade-events)

<a id="poised-early"></a>
### poised-early · Success at the study challenge threshold on treatment and after withdrawal

**51 of 60 (85%) versus 1 of 25 (4%) passed at week 104. At week 117, 21 of 60 (35%) versus 1 of 25 (4%) met the primary criterion.** Week 117 odds ratio 12.7, 95% CI 1.8–554.8.

- Randomized double-blind trial including withdrawal and continued treatment groups · Participants aged 7–55 years with challenge-confirmed peanut allergy in POISED · Supervised food challenge
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Immunotherapy followed by discontinuation versus placebo
- Denominator — 60 in the withdrawal group and 25 assigned placebo, within a trial of 120
- Window — At the end of initial treatment and 13 weeks after stopping
- Limits — The primary endpoint required success at both assessments. A single placebo success yields a very wide interval. The threshold differs from PALISADE.

[Chinthrajah 2019](SOURCES.md#31522849) · NCT02103270 · [PMID 31522849](https://pubmed.ncbi.nlm.nih.gov/31522849/)

Article and tables · Table 2, weeks 104 and 117. Week 117 counts checked against NCT02103270 outcome 1.

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/32771105/) · An indexed 2020 correction is linked. Its scope remains unresolved. The registry confirms the week 117 counts in the withdrawal and placebo groups.

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

[Measurement index and dictionary terms](MEASURES.md#poised-early)

<a id="poised-late"></a>
### poised-late · Success at study threshold a year after changing the maintenance plan

**13% after stopping versus 37% with continued lower exposure.** P = 0.010.

- Randomized double-blind trial including withdrawal and continued treatment groups · Participants aged 7–55 years with challenge-confirmed peanut allergy in POISED · Supervised food challenge
- Index · Disease cohort · Noninfectious challenge · Functional challenge outcome · Whole person
- Comparison — Stopping versus continued lower exposure after initial therapy
- Denominator — 60 assigned withdrawal and 35 assigned continued lower exposure
- Window — Week 156, a year after treatment changed
- Limits — The comparator here changes to a second active-treatment group. Participants had periodic study challenges. One year of follow-up cannot establish lifelong tolerance.

[Chinthrajah 2019](SOURCES.md#31522849) · NCT02103270 · [PMID 31522849](https://pubmed.ncbi.nlm.nih.gov/31522849/)

Article and tables · Figure 2 and Table 2, week 156

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/32771105/) · An indexed 2020 correction is linked. Its scope remains unresolved. The registry confirms the week 117 counts in the withdrawal and placebo groups.

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

[Measurement index and dictionary terms](MEASURES.md#poised-late)

<a id="poised-basophils"></a>
### poised-basophils · Baseline basophil activation and subsequent challenge response in the withdrawal group

**Activation was lower among those passing at week 117. Discrimination was modest with area under the ROC curve 0.68.** 95% CI 0.52–0.83.

- Randomized double-blind trial including withdrawal and continued treatment groups · Participants aged 7–55 years with challenge-confirmed peanut allergy in POISED · Blood linked to supervised challenge
- Index · Disease cohort · Cell or tissue assay · Clinical association · Blood with paired assessment
- Comparison — Those passing versus failing at week 117
- Denominator — Per-protocol subset of the 60 assigned to withdrawal
- Window — Pretreatment testing to week 117
- Limits — The analysis included participants who reached the assessment. It has no external validation in this comparison.

[Chinthrajah 2019](SOURCES.md#31522849) · NCT02103270 · [PMID 31522849](https://pubmed.ncbi.nlm.nih.gov/31522849/)

Article and tables · Figure 4 and accompanying biomarker analysis

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/32771105/) · An indexed 2020 correction is linked. Its scope remains unresolved. The registry confirms the week 117 counts in the withdrawal and placebo groups.

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

[Measurement index and dictionary terms](MEASURES.md#poised-basophils)

<a id="grass-nose"></a>
### grass-nose · Time-averaged nasal symptom score at year three

**4.73 versus 4.81. Adjusted difference −0.18.** 95% CI −1.25 to 0.90, P = 0.75.

- Three-arm randomized double-blind study of grass immunotherapy · Adults with moderate to severe seasonal allergic rhinitis in the GRASS trial · Nasal response after controlled allergen exposure
- Index · Disease cohort · Noninfectious challenge · Symptoms or reactivity · Airway
- Comparison — Sublingual immunotherapy versus placebo
- Denominator — 106 participants randomized, 92 completing the three-year assessment
- Window — Year 3 after two years of treatment and one year off treatment
- Limits — The score improved during treatment in year two. A nonsignificant year-three comparison does not establish equivalence or address longer courses.

[Scadding 2017](SOURCES.md#28196255) · NCT01335139 · [PMID 28196255](https://pubmed.ncbi.nlm.nih.gov/28196255/)

Article and tables · Table 2 and Figure 2

Questions · [Allergic responses across tissues](ATLAS.md#grass-pollen)

[Measurement index and dictionary terms](MEASURES.md#grass-nose)

<a id="grass-other"></a>
### grass-other · Allergen-specific IgG4 and allergen-induced skin reaction at year three

**Both active routes showed higher specific IgG4 and smaller early and late skin responses than placebo.** Descriptive result. No interval was extracted.

- Three-arm randomized double-blind study of grass immunotherapy · Adults with moderate to severe seasonal allergic rhinitis in the GRASS trial · Serum and skin
- Index · Disease cohort · Assigned treatment or comparison · Multiple readouts · Blood with paired assessment
- Comparison — Sublingual and subcutaneous immunotherapy each versus placebo
- Denominator — 106 participants randomized, 92 completing the three-year assessment
- Window — Year 3 after two years of treatment and one year off treatment
- Limits — These secondary outcomes and the prespecified nasal endpoint involve different tissues. The same participants contribute multiple readouts.

[Scadding 2017](SOURCES.md#28196255) · NCT01335139 · [PMID 28196255](https://pubmed.ncbi.nlm.nih.gov/28196255/)

Article and tables · Figure 4 and supplementary Tables 4 and 5

Questions · [Allergic responses across tissues](ATLAS.md#grass-pollen)

[Measurement index and dictionary terms](MEASURES.md#grass-other)

<a id="grass-inhibition"></a>
### grass-inhibition · Inhibition of allergen–IgE binding after withdrawal

**During discontinuation IgG1 and IgG4 approached pretreatment concentrations, but inhibitory activity and reported clinical improvement persisted.** No contrast interval reported in the abstract.

- Randomized double-blind discontinuation study · People with moderate to severe grass pollen rhinitis who had completed two years of immunotherapy · Serum and seasonal follow-up
- Index · Disease cohort · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Continued treatment versus discontinuation
- Denominator — 13 participants, 7 continuing active treatment and 6 receiving placebo injections
- Window — Baseline and years 2 and 4
- Limits — Only six participants discontinued. This selected group and a natural pollen season differ from a standardized nasal challenge in GRASS.

[James 2011](SOURCES.md#21281875) · PMID-21281875 · [PMID 21281875](https://pubmed.ncbi.nlm.nih.gov/21281875/)

Abstract · Abstract, immunologic and seasonal outcomes

Questions · [Allergic responses across tissues](ATLAS.md#grass-pollen)

[Measurement index and dictionary terms](MEASURES.md#grass-inhibition)

<a id="ipex-suppression"></a>
### ipex-suppression · Regulation of effector T-cell proliferation

**Two siblings retained some suppression of donor responder cells. Neither suppressed their own responder cells. A third child showed no suppression with either source of responder cells.** Descriptive result. No interval was extracted.

- Functional comparison of patient and donor cells · Children with IPEX syndrome and healthy donors · Blood-derived T cells
- Index · Inborn disorder · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Regulatory cell activity with donor or patient responder cells
- Denominator — Four children with IPEX. Three contributed fresh-cell results in Figure 4, including one pair of siblings.
- Window — At immune assessment
- Limits — The investigators could examine only one condition in the third child. The fourth child contributed to a separate cell-line analysis. Cell counts alone do not establish suppressive function.

[Bacchetta 2006](SOURCES.md#16741580) · PMID-16741580 · [PMID 16741580](https://pubmed.ncbi.nlm.nih.gov/16741580/)

Article results and figures · Results, suppression by freshly isolated cells and Figure 4A–B

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#ipex-suppression)

<a id="ipex-treatment"></a>
### ipex-treatment · Change in suppressive function during therapy

**The child showed partial recovery of suppression and improvement in gut tissue. Suppression remained lower than in healthy comparators in the additional series.** Nine repeat tests in the index case measure within-person change. The additional comparison involved four patients.

- Small longitudinal treatment series with functional immune assessment · Patients with IPEX treated with sirolimus · Blood and clinical histology
- Index · Inborn disorder · Treatment in clinical care · Cellular activity · Blood or serum
- Comparison — Regulatory cell function during treatment in relation to clinical and tissue response
- Denominator — One child followed serially and five other treated participants. Four of the latter had functional comparisons.
- Window — Index case tested repeatedly from two months to three years on therapy. Gut histology included a 26-month assessment.
- Limits — The two tissue and functional trajectories cannot establish causation. Concurrent care and the broader effects of treatment could contribute.

[Passerini 2020](SOURCES.md#31874182) · PMID-31874182 · [PMID 31874182](https://pubmed.ncbi.nlm.nih.gov/31874182/)

Article results and figures · Figures 1, 3D–E and 4D, index case and additional participants

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#ipex-treatment)

<a id="apeced-activity"></a>
### apeced-activity · Serum with detectable IL-22 neutralizing activity

**136 of 150 participants (91%) had detectable activity. The study distinguished binding from functional testing.** Descriptive result. No interval was extracted.

- Clinical survey including functional serum antibody testing · Multicenter APECED population in a study of immune function and clinical history · Serum
- Index · Inborn disorder · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Functional antibody activity in affected people and comparison sera
- Denominator — 150 participants tested in the IL-22 functional analysis from a larger survey of 162
- Window — At serum collection with clinical histories spanning multiple ages
- Limits — The assay is a property of serum at sampling. Its result cannot establish what occurred in a mucosal tissue at the onset of illness.

[Kisand 2010](SOURCES.md#20123959) · APECED-MULTICENTER · [PMID 20123959](https://pubmed.ncbi.nlm.nih.gov/20123959/)

Article and tables · Figure 2F and serum autoantibody results

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

[Measurement index and dictionary terms](MEASURES.md#apeced-activity)

<a id="psoriasis-skin"></a>
### psoriasis-skin · Movement of the lesion RNA profile toward nonlesional levels

**The authors reported 97% median improvement for initially elevated probes and 84% normalization for initially reduced probes.** Descriptive result. No interval was extracted.

- Phase 2a treatment study with paired skin sampling · Adults with plaque psoriasis studied at eight sites in four countries · Lesional and nonlesional skin
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Gene expression · Skin
- Comparison — Lesional expression after bimekizumab versus the pretreatment difference from nonlesional skin
- Denominator — 49 enrolled in the trial. Analysis units were 1,082 initially elevated and 1,201 initially reduced probe sets.
- Window — Baseline to week eight, before the randomized treatment schedules diverged
- Limits — Percent improvement is across expression features, not people with cleared skin. Whole skin includes keratinocytes and infiltrating leukocytes. Both future groups had active therapy at this point.

[Oliver 2022](SOURCES.md#34687214) · NCT03025542 · [PMID 34687214](https://pubmed.ncbi.nlm.nih.gov/34687214/)

Article and tables · Figure 5 and results on lesional expression

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

[Measurement index and dictionary terms](MEASURES.md#psoriasis-skin)

<a id="psoriasis-clear"></a>
### psoriasis-clear · Complete improvement in the psoriasis severity score

**230 of 373 (61.7%) versus 181 of 370 (48.9%). Adjusted difference 12.7 percentage points.** 95% CI 5.8–19.6 percentage points.

- Randomized active-comparator trial · Adults with moderate to severe plaque psoriasis in BE RADIANT · Skin examination
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Skin
- Comparison — Bimekizumab versus secukinumab
- Denominator — 373 versus 370 randomized participants
- Window — Week 16
- Limits — This is a clinical skin endpoint. The expression study involved a different population. Both groups received active treatment.

[Reich 2021](SOURCES.md#33891380) · NCT03536884 · [PMID 33891380](https://pubmed.ncbi.nlm.nih.gov/33891380/)

Abstract · Abstract, PASI 100 and registry NCT03536884 primary outcome

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

[Measurement index and dictionary terms](MEASURES.md#psoriasis-clear)

<a id="stage1-regulators"></a>
### stage1-regulators · Activated follicular helper, naive and regulatory CD4 T cells

**Activated follicular helper and regulatory cell frequencies declined during treatment. The naive fraction increased. Frequencies returned toward baseline a year after stopping.** P = 0.0067 for the reported regulatory cell change from baseline.

- Randomized placebo-controlled abatacept trial before dysglycemia · Children and adults at stage 1 of type 1 diabetes with islet autoantibodies · Peripheral blood
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Cell state or expression · Blood or serum
- Comparison — Abatacept versus placebo
- Denominator — Immune subset with complete sampling. Methods report 46 versus 48. Discussion reports 42 versus 47.
- Window — During one year of therapy and one year after withdrawal
- Limits — The paper gives different subset counts in the methods and discussion. Fractions do not establish cell loss or the net effect on regulation within pancreatic tissue.

[Russell 2023](SOURCES.md#36920087) · TRIALNET-STAGE1 · [PMID 36920087](https://pubmed.ncbi.nlm.nih.gov/36920087/)

Article and tables · Figure 3, immune analyses and limitations

> Source note · The methods describe complete samples for 46 and 48 participants. The limitations section gives 42 and 47 for the mechanistic substudy. The clinical endpoint used the randomized groups.

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Measurement index and dictionary terms](MEASURES.md#stage1-regulators)

<a id="stage1-progression"></a>
### stage1-progression · Progression to abnormal glucose tolerance or a type 1 diabetes diagnosis

**35 of 101 versus 46 of 111 met the composite endpoint. Hazard ratio 0.702.** 95% CI 0.452–1.09, P = 0.11.

- Randomized placebo-controlled abatacept trial before dysglycemia · Children and adults at stage 1 of type 1 diabetes with islet autoantibodies · Metabolic follow-up
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Clinical course · Whole person
- Comparison — Abatacept versus placebo
- Denominator — 101 versus 111 randomized participants
- Window — Median follow-up 36.9 months for glucose tolerance and 47.6 months for clinical diabetes
- Limits — The primary endpoint did not show a clear difference. Most events were abnormal glucose tolerance rather than a clinical diabetes diagnosis.

[Russell 2023](SOURCES.md#36920087) · TRIALNET-STAGE1 · [PMID 36920087](https://pubmed.ncbi.nlm.nih.gov/36920087/)

Article and tables · Figure 2A and primary endpoint results

> Source note · The methods describe complete samples for 46 and 48 participants. The limitations section gives 42 and 47 for the mechanistic substudy. The clinical endpoint used the randomized groups.

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Measurement index and dictionary terms](MEASURES.md#stage1-progression)

<a id="newdiabetes-cpeptide"></a>
### newdiabetes-cpeptide · Adjusted stimulated C-peptide over the two-hour test

**0.378 versus 0.238 nmol/L. Adjusted mean 59% higher with abatacept.** 95% CI for the relative increase 6.1–112%.

- Randomized double-blind treatment trial after clinical diagnosis · People aged 6–45 with recently diagnosed type 1 diabetes · Serum during a mixed-meal test
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Organ function · Blood or serum
- Comparison — Abatacept versus placebo
- Denominator — 73 versus 30 contributed to the two-year estimate from 112 randomized participants
- Window — Two years after treatment assignment
- Limits — This is residual secretion after diagnosis. It does not demonstrate prevention of diabetes or recovery to normal beta-cell function.

[Orban 2011](SOURCES.md#21719096) · NCT00505375 · [PMID 21719096](https://pubmed.ncbi.nlm.nih.gov/21719096/)

Article and tables · Primary analysis at two years and abstract denominators

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Measurement index and dictionary terms](MEASURES.md#newdiabetes-cpeptide)

<a id="newdiabetes-influenza"></a>
### newdiabetes-influenza · Antibody response to seasonal influenza immunization

**Both groups increased titers. The first-year adjusted responses to two influenza A components were lower with abatacept, with no clear difference in proportions meeting the titer criterion.** P = 0.02 for each first-year influenza A titer comparison.

- Immunization substudy with repeated serology · People with recent-onset type 1 diabetes in the same randomized trial · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Abatacept versus placebo during treatment
- Denominator — 105 of the 112 trial participants contributed immune data. Numbers varied by vaccine and season.
- Window — Before and four weeks after vaccination
- Limits — The magnitude and the threshold analyses estimate different quantities. These tests did not establish the incidence of clinical influenza.

[Weinberg 2013](SOURCES.md#23962535) · NCT00505375 · [PMID 23962535](https://pubmed.ncbi.nlm.nih.gov/23962535/)

Article and tables · Tables 2–3 and corresponding results

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Measurement index and dictionary terms](MEASURES.md#newdiabetes-influenza)

<a id="newdiabetes-tetanus"></a>
### newdiabetes-tetanus · Tetanus antibody after a booster

**All tested participants in both groups met the post-vaccination antibody criterion. Most already met it at baseline.** P = 0.06 for the comparison of antibody increases.

- Immunization substudy with repeated serology · People with recent-onset type 1 diabetes in the same randomized trial · Serum
- Index · Immunomodulatory therapy · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Abatacept versus placebo during treatment
- Denominator — 105 of the 112 trial participants contributed immune data. Numbers varied by vaccine and season.
- Window — Before and four weeks after a booster at the end of two years
- Limits — High starting values leave little room for improvement in the percentage above the cutoff. The test was given later than seasonal influenza immunization.

[Weinberg 2013](SOURCES.md#23962535) · NCT00505375 · [PMID 23962535](https://pubmed.ncbi.nlm.nih.gov/23962535/)

Article and tables · Table 4 and tetanus results

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Measurement index and dictionary terms](MEASURES.md#newdiabetes-tetanus)

<a id="ariaa-mri"></a>
### ariaa-mri · Improvement in MRI findings before clinical arthritis

**28 of 49 (57%) versus 15 of 49 (31%). Absolute difference 26.5 percentage points.** 95% CI 5.9–45.6 percentage points.

- Randomized placebo-controlled trial · Adults with joint pain, autoantibodies and subclinical joint inflammation on MRI · Magnetic resonance imaging of joints
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Tissue structure · Joint
- Comparison — Abatacept versus placebo
- Denominator — 49 versus 49 in the modified intention-to-treat analysis, from 100 randomized
- Window — Six months
- Limits — The trial selected people with subclinical imaging changes. Reduced inflammation on imaging differs from clinical disease prevention.

[Rech 2024](SOURCES.md#38364841) · ARIAA · [PMID 38364841](https://pubmed.ncbi.nlm.nih.gov/38364841/)

Abstract · Abstract, six-month primary outcome

Questions · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

[Measurement index and dictionary terms](MEASURES.md#ariaa-mri)

<a id="apippra-primary"></a>
### apippra-primary · Clinical synovitis in at least three joints or rheumatoid arthritis by study criteria

**By 12 months, 7 of 110 versus 30 of 103 met the primary endpoint. By 24 months, the totals were 27 versus 38. The difference in restricted mean time free of arthritis at 24 months was 99 days.** 95% CI 38–161 days at 24 months. P = .0016.

- Randomized double-blind multicenter trial · Adults with inflammatory joint pain and rheumatoid autoantibodies without prior clinical synovitis · Joint examination and disease assessment
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Clinical course · Joint
- Comparison — Abatacept versus placebo
- Denominator — 110 versus 103 randomized participants
- Window — Treatment for twelve months with follow-up to two years
- Limits — The 24-month totals include events during the first year. The mean difference is restricted to the follow-up period. A longer average time before an event does not establish permanent prevention.

[Cope 2024](SOURCES.md#38364839) · APIPPRA · [PMID 38364839](https://pubmed.ncbi.nlm.nih.gov/38364839/)

Article results and figures · Results, intention-to-treat analysis and Figure 2

Questions · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

[Measurement index and dictionary terms](MEASURES.md#apippra-primary)

<a id="apippra-alto"></a>
### apippra-alto · Difference in restricted mean time free of the expanded arthritis endpoint at four years

**Restricted mean time free of a primary event at four years was 34.0 versus 29.1 months. The reported difference was 4.9 months.** 95% CI 0.1–9.6 months. P = .044.

- Masked long-term follow-up of a randomized trial · Participants in the original APIPPRA trial, with additional ALTO observations when available · Clinical joint assessments and treatment records
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Model or inferred quantity · Joint
- Comparison — Prior abatacept versus prior placebo
- Denominator — 110 versus 103 in the primary analysis. Of these, 71 and 72 participated in extended follow-up.
- Window — Median 55 months from initial assignment, with an estimate at four years
- Limits — The endpoint now also included starting a disease-modifying drug. Fifty people without an earlier event were censored after the original trial. The two reports overlap, and their time differences cannot be added.

[Cope 2026](SOURCES.md#41576971) · APIPPRA · [PMID 41576971](https://pubmed.ncbi.nlm.nih.gov/41576971/)

Article results and figures · Results, Figure 1B, Figure 2A and four-year restricted mean analysis

> Catalog note · All 213 original participants contributed to the primary analysis. Of 70 people who did not re-enroll, 20 had already met the endpoint and 50 were censored after their original follow-up.

Questions · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

[Measurement index and dictionary terms](MEASURES.md#apippra-alto)

<a id="tb-controls"></a>
### tb-controls · Indeterminate interferon-gamma blood tests

**12 of 248 tests were indeterminate overall. Prednisolone use was associated with an adjusted odds ratio of 16.1 for an indeterminate result.** 95% CI 4.1–63.2.

- Prospective multicenter assessment of clinical screening tests · Patients with inflammatory bowel disease or rheumatic disease evaluated before anti-TNF treatment · Blood and skin
- Index · Immunomodulatory therapy · Functional test on a sample · Response classification · Blood or serum
- Comparison — Screening among patients with or without concurrent systemic prednisolone
- Denominator — 248 blood tests and 238 skin tests
- Window — Baseline assessment before biological treatment
- Limits — Few indeterminate tests produced a wide interval. Treatment was not randomized and could track disease activity. The outcome is an uninterpretable test.

[Bélard 2011](SOURCES.md#21319275) · PMID-21319275 · [PMID 21319275](https://pubmed.ncbi.nlm.nih.gov/21319275/)

Abstract · Abstract, control and indeterminate results

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

[Measurement index and dictionary terms](MEASURES.md#tb-controls)

<a id="tb-screens"></a>
### tb-screens · Positive blood and skin tests in the screening population

**7 of 248 blood tests and 54 of 238 skin tests were positive.** Descriptive result. No interval was extracted.

- Prospective multicenter assessment of clinical screening tests · Patients with inflammatory bowel disease or rheumatic disease evaluated before anti-TNF treatment · Blood and skin
- Index · Immunomodulatory therapy · Functional test on a sample · Response classification · Blood with paired assessment
- Comparison — Two tests with different analysis sets
- Denominator — 248 blood tests and 238 skin tests
- Window — Baseline assessment before biological treatment
- Limits — The marginal totals do not give the paired discordance table, test sensitivity or prevalence of active disease.

[Bélard 2011](SOURCES.md#21319275) · PMID-21319275 · [PMID 21319275](https://pubmed.ncbi.nlm.nih.gov/21319275/)

Abstract · Abstract, test yields

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

[Measurement index and dictionary terms](MEASURES.md#tb-screens)

<a id="tb-pair"></a>
### tb-pair · Agreement of blood and skin screening tests

**74.4% agreement, Cohen’s kappa 0.413. Agreement was lower in those receiving prednisolone.** No contrast interval reported in the abstract.

- Observational clinical cohort grouped by screening approach · Rheumatology patients beginning biological or targeted synthetic disease-modifying therapy · Blood and skin
- Index · Immunomodulatory therapy · Functional test on a sample · Response classification · Blood with paired assessment
- Comparison — Paired blood and skin tests within the dual-testing group
- Denominator — 217 patients, 121 tested by one method and 96 by two
- Window — Before targeted therapy
- Limits — Neither test is a reference standard for subsequent disease. Agreement also depends on the prevalence of positive tests.

[Tang 2020](SOURCES.md#32245912) · RHEUM-SCREEN · [PMID 32245912](https://pubmed.ncbi.nlm.nih.gov/32245912/)

Abstract · Abstract, paired result

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

[Measurement index and dictionary terms](MEASURES.md#tb-pair)

<a id="ipi-icos"></a>
### ipi-icos · CD4 cells with high ICOS expression

**The investigators observed increases in circulating and tumor-associated ICOS-high CD4 cells after therapy.** Descriptive result. No interval was extracted.

- Small clinical study with blood and surgical tissue monitoring · Adults with localized bladder cancer receiving preoperative ipilimumab · Blood and tumor tissue
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell state or expression · Blood with paired assessment
- Comparison — After therapy versus baseline or comparison tissue
- Denominator — 12 participants across two treatment cohorts. Surgical sample availability varied.
- Window — Preoperative treatment and surgery
- Limits — The two small cohorts differed in exposure. The separate retrospective melanoma analysis in the paper is excluded here. This study did not examine the gut immune response.

[Carthon 2010](SOURCES.md#20460488) · PMID-20460488 · [PMID 20460488](https://pubmed.ncbi.nlm.nih.gov/20460488/)

Article and tables · Figures 1–3, presurgical population

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#ipi-icos)

<a id="wound-cover"></a>
### wound-cover · Histological coverage of the oral wound surface

**Oral epithelium already covered nearly all of the wound surface at day 3. The underlying stroma was still healing. Coverage appeared later in skin.** Descriptive result. No interval was extracted.

- Within-person tissue comparison with staggered follow-up · Healthy adults with paired oral and cutaneous wounds · Buccal mucosa and skin
- Index · Healthy volunteers · Noninfectious challenge · Tissue structure · Multiple sites
- Comparison — Oral versus skin surface repair
- Denominator — 30 volunteers in the human biopsy study, with separate follow-up sampling groups
- Window — Day 3, about 48 hours after the initial biopsy
- Limits — Surface contraction, epithelial coverage and repair of deeper tissue are distinct. The descriptive comparison does not establish a generalized rate for all mucosa.

[Iglesias-Bartolome 2018](SOURCES.md#30045979) · NCT01078467 · [PMID 30045979](https://pubmed.ncbi.nlm.nih.gov/30045979/)

Article and tables · Figure 1C–E, paired human histology

> [Source notice](https://clinicaltrials.gov/study/NCT01078467) · The human comparison describes 30 volunteers in three groups. The registered study lists 53 participants overall. Assay and visit counts differ. Only the human tissue comparisons are used.

Questions · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#wound-cover)

<a id="wound-age-mouth"></a>
### wound-age-mouth · Change in oral wound area by age and sex

**Younger adults had smaller wounds from day 2 and more passed 90% closure on days 5–7. More men than women passed 90% closure on days 5 and 6.** Overall wound-size trajectories differed by age (P &lt; .001) and sex (P = .008).

- Prospective experimental wound study with serial imaging · Community volunteers aged 18–35 or 50–88 years · Oral hard palate
- Index · Healthy volunteers · Noninfectious challenge · Tissue structure · Oral or salivary
- Comparison — Older versus younger participants and comparison by sex
- Denominator — 119 younger and 93 older adults, including 85 men and 127 women
- Window — Daily observations for seven days
- Limits — Age and sex are observed characteristics. The study addressed a particular mucosal site, and the first week does not capture all late repair.

[Engeland 2006](SOURCES.md#17178961) · PMID-17178961 · [PMID 17178961](https://pubmed.ncbi.nlm.nih.gov/17178961/)

Article results and figures · Age and sex effects, Figures 1–2

Questions · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#wound-age-mouth)

<a id="wound-age-skin"></a>
### wound-age-skin · Time to epithelialization and connective tissue markers

**Epithelialization was delayed by 1.9 days in the older group. A separate measure of hydroxyproline accumulation showed no clear age difference.** No contrast interval reported in the abstract.

- Experimental human skin repair study with epithelial and connective tissue assessments · Healthy volunteers aged 18–55 and over 65 · Skin and subcutaneous tissue
- Index · Healthy volunteers · Noninfectious challenge · Tissue structure · Skin
- Comparison — Older compared with younger adults
- Denominator — Study group sizes unavailable in the abstract
- Window — Healing interval and separate tissue assessment at 14 days
- Limits — The connective tissue and surface experiments involved similar groups. Neither result measures subsequent wound strength or infection incidence.

[Holt 1992](SOURCES.md#1641768) · PMID-1641768 · [PMID 1641768](https://pubmed.ncbi.nlm.nih.gov/1641768/)

Abstract · Abstract, results

Questions · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#wound-age-skin)

<a id="skin-time-course"></a>
### skin-time-course · Timing of inflammatory cell accumulation

**The first group reached its highest sampled cell count at 24 hours and declined by 72 hours. In the second, total cells continued to increase through 72 hours.** Descriptive time courses. No interval for the difference in peak time extracted.

- Reanalysis of human skin inflammation with groups defined by response to aspirin · Healthy male volunteers in an experimental skin inflammation study · Skin blister fluid
- Index · Healthy volunteers · Noninfectious challenge · Multiple readouts · Skin
- Comparison — Profiles of earlier versus later resolution
- Denominator — 26 healthy men aged 25–50 in the original analysis. The aspirin-response groups numbered 16 and 10. Per-visit sample sizes were not extracted.
- Window — Through 72 hours after sterile injury
- Limits — Group assignment depended on the observed response to aspirin and baseline counts differed. A single late sample could reverse an earlier ranking. These patterns do not establish permanent subtypes.

[Morris 2010](SOURCES.md#20421472) · PMID-20421472 · [PMID 20421472](https://pubmed.ncbi.nlm.nih.gov/20421472/)

Article result excerpt · Results accompanying Figures 1 and 2A

Questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

[Measurement index and dictionary terms](MEASURES.md#skin-time-course)

<a id="skin-volume"></a>
### skin-volume · Local leukocyte accumulation and fluid volume

**The investigators reported less accumulation of polymorphonuclear cells and macrophages without a detectable change in fluid volume.** No contrast interval reported in the abstract.

- Human intervention study · Healthy male volunteers with experimental sterile skin inflammation · Skin blister fluid
- Index · Healthy volunteers · Assigned treatment or comparison · Multiple readouts · Skin
- Comparison — Aspirin exposure compared with the study control condition
- Denominator — Number of volunteers unavailable in abstract
- Window — During the acute local response
- Limits — Reduced accumulation can reflect altered recruitment or faster clearance. Only the human response is described. Recruitment overlap with related skin studies is possible.

[Morris 2009](SOURCES.md#19597002) · PMID-19597002 · [PMID 19597002](https://pubmed.ncbi.nlm.nih.gov/19597002/)

Abstract · Abstract, human skin observations

Questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

[Measurement index and dictionary terms](MEASURES.md#skin-volume)

<a id="skin-age-clearance"></a>
### skin-age-clearance · Association of phagocyte abundance with the subsequent fall in neutrophils

**Pearson r = 0.569 in younger adults and 0.342 in older adults.** P = 0.0071 and P = 0.1793 for separate within-group associations.

- Age comparison in a human sterile skin inflammation study · Healthy volunteers aged 18–40 and over 65 years · Skin blister fluid
- Index · Healthy volunteers · Noninfectious challenge · Clinical association · Skin
- Comparison — Number of mononuclear phagocytes at 24 hours versus subsequent change in neutrophils
- Denominator — 21 younger and 17 older participants contributed paired clearance data
- Window — 24 to 72 hours
- Limits — A difference in statistical significance is not a direct test of different correlations. A change in neutrophil number cannot specify the route of clearance.

[De Maeyer 2020](SOURCES.md#32251403) · AGE-RESOLUTION · [PMID 32251403](https://pubmed.ncbi.nlm.nih.gov/32251403/)

Article and tables · Figure 3A–B and reported correlations

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/32303726/) · The publisher corrected the spacing in an author’s name. The cited biological results are unchanged.

Questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

[Measurement index and dictionary terms](MEASURES.md#skin-age-clearance)

<a id="skin-age-uptake"></a>
### skin-age-uptake · Phagocytes associated with dying neutrophils and the fraction completing uptake

**About 60% of phagocytes from younger donors and 20% from older donors showed attachment or ingestion. Among associated cells, about 80% in each group showed internalization.** Descriptive result. No interval was extracted.

- Age comparison in a human sterile skin inflammation study · Healthy volunteers aged 18–40 and over 65 years · Skin-derived cells
- Index · Healthy volunteers · Cell or tissue assay · Movement or uptake · Skin
- Comparison — Younger versus older donors, then internalization conditional on attachment
- Denominator — Phagocytes from the 24-hour experimental skin sample. The participant count differs by panel.
- Window — Ex vivo analysis of the 24-hour sample
- Limits — The 80% refers to the cells that already interacted with a target. The assay separates attachment from ingestion and cannot quantify clearance in the intact tissue.

[De Maeyer 2020](SOURCES.md#32251403) · AGE-RESOLUTION · [PMID 32251403](https://pubmed.ncbi.nlm.nih.gov/32251403/)

Article and tables · Figure 3C–G and accompanying results

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/32303726/) · The publisher corrected the spacing in an author’s name. The cited biological results are unchanged.

Questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

[Measurement index and dictionary terms](MEASURES.md#skin-age-uptake)

<a id="pal-severe"></a>
### pal-severe · WHO grade 3 or 4 oral mucositis

**67 of 106 (63%) versus 104 of 106 (98%) developed severe oral mucositis.** P &lt; 0.001.

- Double-blind randomized trial of epithelial growth factor therapy · Patients with hematologic cancers receiving intensive chemotherapy, total-body irradiation and autologous transplantation · Oral mucosa
- Index · Acquired dysfunction · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Palifermin versus placebo
- Denominator — 214 randomized (107 per arm). 106 per arm received at least one dose and entered the analysis.
- Window — Daily assessment for 28 days after transplantation
- Limits — This trial included irradiation and chemotherapy. The result need not extend to conditioning with chemotherapy alone.

[Spielberger 2004](SOURCES.md#15602019) · PMID-15602019 · [PMID 15602019](https://pubmed.ncbi.nlm.nih.gov/15602019/)

Article and tables · Results, Patients and Table 2, WHO grade 3 or 4

> Catalog note · Table 1 describes the 212 treated participants. Two other randomized participants did not enter the safety and efficacy analysis.

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-severe)

<a id="pal-days"></a>
### pal-days · Days with severe mucositis across the treated population

**Median 3 versus 9 days.** Ranges 0–22 and 0–27 days, P &lt; 0.001.

- Double-blind randomized trial of epithelial growth factor therapy · Patients with hematologic cancers receiving intensive chemotherapy, total-body irradiation and autologous transplantation · Oral mucosa
- Index · Acquired dysfunction · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Palifermin versus placebo
- Denominator — 214 randomized (107 per arm). 106 per arm received at least one dose and entered the analysis.
- Window — Daily assessment for 28 days after transplantation
- Limits — Participants without severe mucositis contribute zero days. The study imputed missing scores and unresolved durations. Both the number of cases and their length affect this comparison.

[Spielberger 2004](SOURCES.md#15602019) · PMID-15602019 · [PMID 15602019](https://pubmed.ncbi.nlm.nih.gov/15602019/)

Article and tables · Table 2, all patients and Statistical Analysis, missing assessments

> Catalog note · Table 1 describes the 212 treated participants. Two other randomized participants did not enter the safety and efficacy analysis.

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-days)

<a id="pal-among"></a>
### pal-among · Days of severe illness among participants who developed severe mucositis

**Median 6 versus 9 days.** Ranges 1–22 and 1–27 days. P &lt; .001.

- Double-blind randomized trial of epithelial growth factor therapy · Patients with hematologic cancers receiving intensive chemotherapy, total-body irradiation and autologous transplantation · Oral mucosa
- Index · Acquired dysfunction · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Palifermin versus placebo
- Denominator — 67 versus 104 participants with severe injury among the 212 treated participants
- Window — Daily assessment for 28 days after transplantation
- Limits — Conditioning on a post-treatment event breaks the randomized comparison. These medians cannot establish how much faster the same patients would have healed.

[Spielberger 2004](SOURCES.md#15602019) · PMID-15602019 · [PMID 15602019](https://pubmed.ncbi.nlm.nih.gov/15602019/)

Article and tables · Table 2, patients with grade 3 or 4 mucositis and corresponding Results

> Catalog note · Table 1 describes the 212 treated participants. Two other randomized participants did not enter the safety and efficacy analysis.

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-among)

<a id="pal-myeloma"></a>
### pal-myeloma · Maximum mucositis severity and proportion with severe disease

**Severe disease in 38%, 24% and 37%, respectively. The study did not detect a clear difference in maximum severity.** No contrast interval reported in the abstract.

- Three-arm randomized comparison · Adults with multiple myeloma at 39 European centers receiving chemotherapy-only conditioning and autologous transplantation · Oral mucosa
- Index · Acquired dysfunction · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Two palifermin groups versus a common placebo group
- Denominator — 115 treated before and after conditioning, 109 treated before only and 57 assigned placebo
- Window — Peritransplant follow-up with mucositis grading
- Limits — Maximum severity and the proportion crossing a cutoff are different outcomes. The three groups are unequal in size and share one placebo comparison.

[Blijlevens 2013](SOURCES.md#23241739) · PMID-23241739 · [PMID 23241739](https://pubmed.ncbi.nlm.nih.gov/23241739/)

Abstract · Abstract, results

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-myeloma)

<a id="pal-sarcoma"></a>
### pal-sarcoma · Cumulative occurrence of moderate or worse oral mucositis

**44% versus 88%, a difference of −44 percentage points.** 95% CI −71 to −16 percentage points.

- Randomized double-blind trial with crossover allowed for severe mucositis · Patients receiving multicycle chemotherapy for sarcoma · Oral mucosa
- Index · Acquired dysfunction · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Palifermin versus placebo
- Denominator — 32 versus 16 in the response analysis, reconciled with the registry
- Window — Up to six blinded cycles
- Limits — The median number of blinded cycles differed, six versus two. Later open treatment and recognizable effects may compromise masking. The threshold includes moderate disease.

[Vadhan-Raj 2010](SOURCES.md#20855800) · NCT00267046 · [PMID 20855800](https://pubmed.ncbi.nlm.nih.gov/20855800/)

Abstract · Abstract, primary efficacy results and registry outcome 1

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-sarcoma)

<a id="pal-pain"></a>
### pal-pain · Median maximum mouth pain score on a scale from 0 to 10, higher worse

**1 versus 5.** Full ranges 0–7 and 0–10.

- Trial registry report of patient-reported outcomes · Participants in the randomized sarcoma treatment trial · Mouth pain
- Index · Acquired dysfunction · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Palifermin versus placebo
- Denominator — 32 versus 16 analyzed, out of 49 in the enrollment field
- Window — First two blinded chemotherapy cycles
- Limits — The assessment covers the first two cycles and a different outcome from clinician grading. The registry enrollment field exceeds the number analyzed by one.

[MD Anderson](SOURCES.md#nct00267046) · NCT00267046 · [NCT00267046](https://clinicaltrials.gov/study/NCT00267046?tab=results)

Registry results · Results, outcome 2, mouth pain row

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-pain)

<a id="uganda-walk"></a>
### uganda-walk · Change in incremental shuttle walk distance

**Mean changes were +49.3 m and −1.4 m. Adjusted between-group difference 54.36 m.** 95% CI 17.22–91.51 m.

- Randomized single-center trial with blinded outcome assessment · Adults in Uganda with post-tuberculosis lung disease · Exercise testing
- Index · Disease cohort · Rehabilitation or supportive care · Daily function or performance · Whole person
- Comparison — Pulmonary rehabilitation versus usual care
- Denominator — 114 randomized, 57 per group in the intention-to-treat comparison
- Window — At baseline and six weeks
- Limits — The adjusted model differs from simple subtraction of the two changes. The test measures whole-person capacity and follow-up was short.

[Katagira 2026](SOURCES.md#41796938) · ISRCTN18256843 · [PMID 41796938](https://pubmed.ncbi.nlm.nih.gov/41796938/)

Article and tables · Figure 2 and primary outcome table

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Measurement index and dictionary terms](MEASURES.md#uganda-walk)

<a id="uganda-symptoms"></a>
### uganda-symptoms · Change in respiratory health score on the COPD Assessment Test

**Adjusted between-group difference −3.6 points, favoring rehabilitation.** 95% CI −6.7 to −0.39.

- Randomized single-center trial with blinded outcome assessment · Adults in Uganda with post-tuberculosis lung disease · Patient questionnaire
- Index · Disease cohort · Rehabilitation or supportive care · Symptoms or reactivity · Whole person
- Comparison — Pulmonary rehabilitation versus usual care
- Denominator — Modified intention-to-treat secondary analysis from the trial of 114
- Window — At baseline and six weeks
- Limits — Lower scores indicate less impact. This modified intention-to-treat secondary analysis differs from the primary walk test and includes a questionnaire originally developed for another respiratory disease.

[Katagira 2026](SOURCES.md#41796938) · ISRCTN18256843 · [PMID 41796938](https://pubmed.ncbi.nlm.nih.gov/41796938/)

Article and tables · Secondary outcome table, CAT row

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Measurement index and dictionary terms](MEASURES.md#uganda-symptoms)

<a id="regain-three"></a>
### regain-three · PROMIS preference-based utility score, higher values indicating better health

**Adjusted mean difference 0.03 in favor of rehabilitation among 485 respondents.** 95% CI 0.01 to 0.05, P=0.02.

- REGAIN randomized trial · UK adults with post-COVID condition at least three months after hospital discharge for COVID-19 · Patient-reported health-related quality of life
- Index · Disease cohort · Rehabilitation or supportive care · Daily function or performance · Whole person
- Comparison — Supervised online group physical and mental health rehabilitation versus usual care
- Denominator — 585 randomized, 298 versus 287. At three months 237 versus 248 responded.
- Window — Three months after randomization
- Limits — The size of an important difference in this setting is uncertain. The intervention combined physical and mental health support.

[McGregor 2024](SOURCES.md#38325873) · ISRCTN11466448 · [PMID 38325873](https://pubmed.ncbi.nlm.nih.gov/38325873/)

Article and tables · Table 2, primary analysis at three months

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/38692662/) · The BMJ correction specifies adults with post-COVID condition at least three months after hospital discharge for COVID-19.

Questions · [Life after hospital discharge](ATLAS.md#covid-rehabilitation)

[Measurement index and dictionary terms](MEASURES.md#regain-three)

<a id="regain-later"></a>
### regain-later · PROMIS preference-based utility score at later visits

**Adjusted mean difference 0.02 at six months and 0.03 at twelve months.** 95% CI −0.003 to 0.05 at six months and 0.01 to 0.06 at twelve months.

- REGAIN randomized trial · UK adults with post-COVID condition at least three months after hospital discharge for COVID-19 · Patient-reported health-related quality of life
- Index · Disease cohort · Rehabilitation or supportive care · Daily function or performance · Whole person
- Comparison — Supervised online group physical and mental health rehabilitation versus usual care
- Denominator — 462 respondents at six months and 444 at twelve months out of 585 randomized
- Window — Six and twelve months after randomization
- Limits — Different people could respond at each visit. The six-month interval includes zero.

[McGregor 2024](SOURCES.md#38325873) · ISRCTN11466448 · [PMID 38325873](https://pubmed.ncbi.nlm.nih.gov/38325873/)

Article and tables · Table 2, six and twelve months

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/38692662/) · The BMJ correction specifies adults with post-COVID condition at least three months after hospital discharge for COVID-19.

Questions · [Life after hospital discharge](ATLAS.md#covid-rehabilitation)

[Measurement index and dictionary terms](MEASURES.md#regain-later)

<a id="metcovid-signals"></a>
### metcovid-signals · Between-group differences in circulating chemokines

**CXCL9 and CXCL10 were lower with methylprednisolone on day 7. The report found no clear group differences in the immune panel on day 14.** Descriptive result. No interval was extracted.

- Metcovid randomized trial, selected biomarker subset · Adults hospitalized with suspected COVID-19 in Manaus who completed assigned treatment and had no prior steroid use · Serum
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Methylprednisolone versus placebo
- Denominator — 101 in the analysis, 49 treated and 52 controls. Fewer samples at later visits.
- Window — Day 7 with a day 14 comparison
- Limits — Multiple signals were measured in selected participants. Loss of a detectable contrast at day 14 does not establish normalization.

[Mwangi 2023](SOURCES.md#37662953) · NCT04343729 · [PMID 37662953](https://pubmed.ncbi.nlm.nih.gov/37662953/)

Article and tables · Section 3.3, between-group chemokine comparisons

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#metcovid-signals)

<a id="metcovid-injury"></a>
### metcovid-injury · Circulating HMGB1

**Median 250.25 versus 117.31 ng/mL.** IQR 127.94–420.51 versus 74.29–250.25 ng/mL. Nominal P=0.0448 in Table 4.

- Metcovid randomized trial, selected biomarker subset · Adults hospitalized with suspected COVID-19 in Manaus who completed assigned treatment and had no prior steroid use · Serum
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Methylprednisolone versus placebo
- Denominator — 27 treated and 21 placebo recipients with samples
- Window — Day 7
- Limits — A small subset remained available. A circulating damage-associated protein does not localize tissue damage. Several markers were compared.

[Mwangi 2023](SOURCES.md#37662953) · NCT04343729 · [PMID 37662953](https://pubmed.ncbi.nlm.nih.gov/37662953/)

Article and tables · Table 4, HMGB1 on day 7

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#metcovid-injury)

<a id="step-proteins"></a>
### step-proteins · C-reactive protein and procalcitonin during treatment

**Mean CRP was 46% lower across days 3, 5 and 7. The difference was no longer clear at discharge after day 7. Procalcitonin did not show a consistent group difference.** P&lt;0.001 on each of days 3, 5 and 7 for CRP. P=0.548 at discharge.

- STEP randomized double-blind trial, biomarker analysis · Adults hospitalized with community-acquired pneumonia at seven Swiss hospitals · Blood
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Prednisone versus placebo alongside usual pneumonia care
- Denominator — 711 participants in the biomarker analysis, 356 versus 355. Visit counts varied.
- Window — Days 3, 5 and 7 and at discharge
- Limits — The day 7 procalcitonin comparison depended on the statistical test. The two proteins have different responses to treatment.

[Raess 2021](SOURCES.md#34031890) · NCT00973154 · [PMID 34031890](https://pubmed.ncbi.nlm.nih.gov/34031890/)

Article and tables · Table 2 and Figure 2A,D

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Measurement index and dictionary terms](MEASURES.md#step-proteins)

<a id="step-cells"></a>
### step-cells · Absolute circulating neutrophil count

**Counts were 33% higher on average across the post-baseline measurements.** P&lt;0.001 at each visit.

- STEP randomized double-blind trial, biomarker analysis · Adults hospitalized with community-acquired pneumonia at seven Swiss hospitals · Blood
- Index · Disease cohort · Assigned treatment or comparison · Cell abundance · Blood or serum
- Comparison — Prednisone versus placebo alongside usual pneumonia care
- Denominator — 711 participants in the biomarker analysis, 356 versus 355. Visit counts varied.
- Window — Days 3, 5 and 7 and at discharge
- Limits — An increase in circulating counts does not determine how many cells entered lung tissue or how well they functioned.

[Raess 2021](SOURCES.md#34031890) · NCT00973154 · [PMID 34031890](https://pubmed.ncbi.nlm.nih.gov/34031890/)

Article and tables · Table 2 and Figure 2C

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Measurement index and dictionary terms](MEASURES.md#step-cells)

<a id="sepsis-exercise"></a>
### sepsis-exercise · Change in circulating IL-10

**Mean change 1.8 versus 0.9 pg/mL. The authors did not identify clear contrasts for IL-6 or TNF-α.** Nominal P=0.04 for IL-10.

- Pilot randomized rehabilitation study · Critically ill adults with sepsis syndromes admitted to a general intensive care unit · Blood and physical assessment
- Index · Disease cohort · Rehabilitation or supportive care · Soluble marker · Blood or serum
- Comparison — Early physical rehabilitation versus standard care
- Denominator — 50 adults randomized. Endpoint-specific sample sizes are not stated in the abstract.
- Window — During acute care and at discharge
- Limits — Several secondary outcomes were examined in a small trial. The abstract does not give the exact biomarker sampling interval.

[Kayambu 2015](SOURCES.md#25851383) · PMID-25851383 · [PMID 25851383](https://pubmed.ncbi.nlm.nih.gov/25851383/)

Abstract · Abstract, secondary measures and main results

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

[Measurement index and dictionary terms](MEASURES.md#sepsis-exercise)

<a id="sepsis-physical"></a>
### sepsis-physical · Physical function assessed in acute care

**The performance score did not clearly separate groups. The authors also found no clear difference in strength.** No contrast interval reported in the abstract.

- Pilot randomized rehabilitation study · Critically ill adults with sepsis syndromes admitted to a general intensive care unit · Acute care assessment
- Index · Disease cohort · Rehabilitation or supportive care · Daily function or performance · Whole person
- Comparison — Early physical rehabilitation versus standard care
- Denominator — 50 adults randomized. Endpoint-specific sample sizes are not stated in the abstract.
- Window — Intensive care discharge
- Limits — Physical function and strength were distinct outcomes. Low precision is possible.

[Kayambu 2015](SOURCES.md#25851383) · PMID-25851383 · [PMID 25851383](https://pubmed.ncbi.nlm.nih.gov/25851383/)

Abstract · Abstract, results

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

[Measurement index and dictionary terms](MEASURES.md#sepsis-physical)

<a id="sepsis-reported"></a>
### sepsis-reported · SF-36 physical functioning score

**Mean score 81.8 versus 60.0, with higher scores indicating better function.** SD 22.2 versus 29.4, P=0.04.

- Pilot randomized rehabilitation study · Critically ill adults with sepsis syndromes admitted to a general intensive care unit · Patient report
- Index · Disease cohort · Rehabilitation or supportive care · Daily function or performance · Whole person
- Comparison — Early physical rehabilitation versus standard care
- Denominator — 50 adults randomized. Endpoint-specific sample sizes are not stated in the abstract.
- Window — Six months after hospital discharge
- Limits — Later self-reports and earlier performance tests differ in both timing and construct. The trial did not establish cytokine mediation.

[Kayambu 2015](SOURCES.md#25851383) · PMID-25851383 · [PMID 25851383](https://pubmed.ncbi.nlm.nih.gov/25851383/)

Abstract · Abstract, results

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

[Measurement index and dictionary terms](MEASURES.md#sepsis-reported)

<a id="smooth-primary"></a>
### smooth-primary · Change in the SF-36 mental component score

**Between-group difference in change 2.15 points in favor of coordinated care.** 95% CI −1.79 to 6.09, P=0.28.

- SMOOTH multicenter randomized trial · Adults surviving severe sepsis or septic shock in nine German intensive care units · Patient-reported mental health
- Index · Disease cohort · Rehabilitation or supportive care · Daily function or performance · Whole person
- Comparison — Coordinated care with case management and primary care support versus usual care
- Denominator — 291 randomized, 148 versus 143. 200 provided paired scores, 104 versus 96.
- Window — Baseline to six months after intensive care discharge
- Limits — The interval includes zero and the prespecified clinically meaningful difference of five points. The authors describe narrowing the primary outcome from physical and mental to mental health.

[Schmidt 2016](SOURCES.md#27367877) · ISRCTN61744782 · [PMID 27367877](https://pubmed.ncbi.nlm.nih.gov/27367877/)

Article and tables · Methods on primary outcome and results on paired scores

Questions · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

[Measurement index and dictionary terms](MEASURES.md#smooth-primary)

<a id="smooth-late"></a>
### smooth-late · Change in post-traumatic stress symptom score and mental health-related quality of life

**Mean symptom score change −0.7 versus 3.7 points. The study found no clear difference in mental health-related quality of life.** SD 12.1 versus 11.8. P=0.016 for the symptom comparison.

- Long-term follow-up of a randomized care program · Survivors in the SMOOTH trial assessed at two years · Patient-reported symptoms
- Index · Disease cohort · Rehabilitation or supportive care · Multiple readouts · Whole person
- Comparison — Coordinated care versus usual care
- Denominator — 186 of 291 completed follow-up, 98 versus 88
- Window — 24 months after intensive care discharge
- Limits — This was one of several outcomes in the surviving respondents from the same trial. A secondary symptom score cannot replace the original primary outcome.

[Schmidt 2020](SOURCES.md#31521666) · ISRCTN61744782 · [PMID 31521666](https://pubmed.ncbi.nlm.nih.gov/31521666/)

Abstract · Abstract, results

Questions · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

[Measurement index and dictionary terms](MEASURES.md#smooth-late)

<a id="meningitis-fluid"></a>
### meningitis-fluid · Change in cerebrospinal fluid glucose

**Mean increase 63% versus 40%. Other measured inflammatory indices changed similarly between groups.** P=0.008 for glucose.

- Randomized double-blind adjunctive treatment trial · Infants and children with acute bacterial meningitis in Switzerland · Cerebrospinal fluid
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Cerebrospinal fluid
- Comparison — Adjunctive dexamethasone versus placebo with antibiotics in both arms
- Denominator — 115 children, 60 versus 55
- Window — After 24 hours
- Limits — One indirect indicator differed among several measures. No hearing outcome can be read from the fluid measurement alone.

[Schaad 1993](SOURCES.md#8102428) · SWISS-MENINGITIS · [PMID 8102428](https://pubmed.ncbi.nlm.nih.gov/8102428/)

Abstract · Abstract, results

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

[Measurement index and dictionary terms](MEASURES.md#meningitis-fluid)

<a id="iron-markers"></a>
### iron-markers · Ferritin and hepcidin in the randomized groups

**Adjusted geometric means for ferritin were 101.0 vs 152.9 μg/L, and for hepcidin 45.8 vs 83.1 ng/mL.** No-iron to iron ratios and 95% CIs were 0.66 (0.51–0.85) for ferritin and 0.55 (0.41–0.74) for hepcidin.

- Randomized iron comparison across three enrollment groups · Children in Kampala with cerebral malaria, severe malarial anemia or community enrollment who met the study’s zinc protoporphyrin criterion · Blood
- Index · Mixed populations · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — No concurrent iron versus concurrent iron
- Denominator — Table 2 lists 68 children with cerebral malaria, 72 with severe malarial anemia and 35 community children in the assigned groups. Marker-specific counts may differ.
- Window — Day 28
- Limits — The adjusted results span malaria and community strata. Inflammation affects these markers. They do not directly measure red cell production.

[Cusick 2016](SOURCES.md#26843153) · NCT01093989 · [PMID 26843153](https://pubmed.ncbi.nlm.nih.gov/26843153/)

Article and tables · Tables 2–3, day 28 and pooled effect footnotes

> Catalog note · Table 3 reports adjusted geometric means for ferritin and hepcidin, although the abstract describes these values as medians. The hemoglobin contrast uses arithmetic means. Table 2 gives the group sizes for the descriptive comparison.

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#iron-markers)

<a id="iron-hgb"></a>
### iron-hgb · Hemoglobin concentration

**Adjusted arithmetic means 114.9 vs 113.4 g/L, a reported difference of 1.5 g/L.** 95% CI −3.5 to 6.5 g/L. Table 3 gives P = .73.

- Randomized iron comparison across three enrollment groups · Children in Kampala with cerebral malaria, severe malarial anemia or community enrollment who met the study’s zinc protoporphyrin criterion · Blood
- Index · Mixed populations · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — No concurrent iron versus concurrent iron
- Denominator — Table 2 lists 68 children with cerebral malaria, 72 with severe malarial anemia and 35 community children in the assigned groups. Marker-specific counts may differ.
- Window — Day 28
- Limits — The published interval spans differences in either direction. The pooled estimate cannot settle the size of the effect within severe malarial anemia alone.

[Cusick 2016](SOURCES.md#26843153) · NCT01093989 · [PMID 26843153](https://pubmed.ncbi.nlm.nih.gov/26843153/)

Article and tables · Tables 2–3, hemoglobin and treatment contrast footnotes

> Catalog note · Table 3 reports adjusted geometric means for ferritin and hepcidin, although the abstract describes these values as medians. The hemoglobin contrast uses arithmetic means. Table 2 gives the group sizes for the descriptive comparison.

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#iron-hgb)

<a id="pdmc-hgb"></a>
### pdmc-hgb · Mean hemoglobin concentration at follow-up

**Mean 11.0 g/dL in each group.** Descriptive result. No interval was extracted.

- Multicenter randomized placebo-controlled post-discharge trial · Children under five recently hospitalized for severe anemia in Kenya or Uganda, including both malarial and other causes · Blood at follow-up
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Post-discharge malaria chemoprevention versus placebo
- Denominator — 1,049 randomized, 524 versus 525. The main text does not give a visit-specific blood sample count.
- Window — Week 26
- Limits — Rounding can conceal small differences. A measurement at the end of follow-up cannot describe intervening anemia or people who died.

[Kwambai 2020](SOURCES.md#33264546) · NCT02671175 · [PMID 33264546](https://pubmed.ncbi.nlm.nih.gov/33264546/)

Article and tables · Results on nonsevere outcomes, citing Table S5

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#pdmc-hgb)

<a id="wash-early"></a>
### wash-early · Fecal neopterin concentration on a logarithmic scale

**At three months the differences versus control were −0.21 log nmol/L for nutrition and −0.20 for the combined program. The report describes similar reductions at 14 months.** 95% CIs −0.37 to −0.05 and −0.34 to −0.06 at three months.

- Biomarker substudy of a cluster-randomized trial · Children born into the WASH Benefits Bangladesh cluster trial, four selected arms in the biomarker study · Stool and gut function indicators
- Index · Mixed populations · Assigned treatment or comparison · Soluble marker · Fecal sample
- Comparison — Child nutrition support, with or without water, sanitation and hygiene support, versus control
- Denominator — 1,512 children assessed across four groups. Exact arm and visit counts are not given in the abstract.
- Window — Median ages 3 and 14 months
- Limits — This marker was one of several measured in a subset. Household assignment does not isolate a direct immune effect of a nutrient.

[Lin 2020](SOURCES.md#30963177) · NCT01590095 · [PMID 30963177](https://pubmed.ncbi.nlm.nih.gov/30963177/)

Abstract · Abstract, results

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

[Measurement index and dictionary terms](MEASURES.md#wash-early)

<a id="wash-late"></a>
### wash-late · Fecal myeloperoxidase and urinary lactulose measurements

**Myeloperoxidase was higher in the hygiene package and nutrition groups by 0.23–0.27 log ng/mL. Lactulose was higher with the hygiene package by 0.30 log mmol/L.** Lactulose difference 95% CI 0.07 to 0.53.

- Biomarker substudy of a cluster-randomized trial · Children born into the WASH Benefits Bangladesh cluster trial, four selected arms in the biomarker study · Stool and gut function indicators
- Index · Mixed populations · Assigned treatment or comparison · Multiple readouts · Intestine
- Comparison — Water, sanitation and hygiene package or nutrition alone versus control
- Denominator — 1,512 children assessed across four groups. Exact arm and visit counts are not given in the abstract.
- Window — Median age 28 months
- Limits — The hygiene package here includes water and sanitation. The earlier comparison concerned a different marker. A higher lactulose value alone does not determine the paired sugar ratio.

[Lin 2020](SOURCES.md#30963177) · NCT01590095 · [PMID 30963177](https://pubmed.ncbi.nlm.nih.gov/30963177/)

Abstract · Abstract, results

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth)

[Measurement index and dictionary terms](MEASURES.md#wash-late)

<a id="wash-growth"></a>
### wash-growth · Average difference in length-for-age z score versus control

**Nutrition 0.25, water, sanitation and hygiene 0.02, combined program 0.13.** Respective 95% CIs 0.15 to 0.36, −0.09 to 0.13 and 0.02 to 0.24.

- WASH Benefits Bangladesh, seven-arm cluster-randomized trial · Rural Bangladeshi households enrolled during pregnancy, with index children and other eligible young children in their compounds · Length for age
- Index · Mixed populations · Assigned treatment or comparison · Daily function or performance · Whole person
- Comparison — Nutrition, water with sanitation and hygiene, or their combination versus control
- Denominator — 4,584 index children across all seven groups
- Window — Year two, median age 22 months
- Limits — Length was measured in the index children. The diarrhea surveys also included other eligible children. The comparison with control does not test differences between all active arms.

[Luby 2018](SOURCES.md#29396217) · NCT01590095 · [PMID 29396217](https://pubmed.ncbi.nlm.nih.gov/29396217/)

Article and tables · Figure 3 and results on length for age

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

[Measurement index and dictionary terms](MEASURES.md#wash-growth)

<a id="thymus-new"></a>
### thymus-new · Naive T cells in peripheral blood

**Naive T cells increased from initially undetectable numbers and reached the highest reported values in year two.** Descriptive result. No interval was extracted.

- Pooled single-arm clinical studies · Children receiving thymus tissue implantation at one US center in a series of open-label studies · Peripheral blood
- Index · Inborn disorder · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Change from implantation during immune reconstitution
- Denominator — 105 treated, 95 in the treatment-naive congenital athymia efficacy analysis. The number with measurements varies by visit.
- Window — Through two years
- Limits — Later samples are available only for children who survived to those visits. A blood count does not measure all aspects of selection in the thymus.

[Markert 2022](SOURCES.md#34362576) · DUKE-ATHYMIA · [PMID 34362576](https://pubmed.ncbi.nlm.nih.gov/34362576/)

Article and tables · Figure 3E–F and results on T-cell development

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-new)

<a id="thymus-europe-counts"></a>
### thymus-europe-counts · Naive CD4 cells in blood

**Median 44 cells/μL at 12 months and 200 cells/μL at 24 months. T-cell receptor excision circles and naive cell counts were only weakly correlated.** Ranges 11–440 and 5–310 cells/μL, respectively.

- Single-center longitudinal case series · Children with complete DiGeorge syndrome treated in a European series · Peripheral blood
- Index · Inborn disorder · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Serial observations after thymus tissue implantation
- Denominator — 12 children received implants. Cell counts describe the subset alive with measurements at each visit.
- Window — 12 and 24 months after implantation
- Limits — Few children were observed and the ranges overlap. An increasing cell count does not establish age-normal function.

[Davies 2017](SOURCES.md#28400115) · EUROPE-ATHYMIA · [PMID 28400115](https://pubmed.ncbi.nlm.nih.gov/28400115/)

Article and tables · Figures 2–3, results on immune development and abstract for medians

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-europe-counts)

<a id="adult-rte"></a>
### adult-rte · Time for two T-cell phenotypes to return to baseline

**Absolute counts returned to baseline by nine months for recent thymic emigrants and twelve months for naive T cells. As fractions of CD4 cells the corresponding times were six and nine months.** Descriptive result. No interval was extracted.

- Longitudinal treatment cohort · People receiving autologous transplantation for progressive multiple sclerosis · Peripheral blood
- Index · Acquired dysfunction · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Recovery relative to the pre-transplant baseline
- Denominator — 13 recipients with serial sampling
- Window — First year after transplantation
- Limits — Total CD4 numbers remained below baseline. The same phenotype can look restored sooner if expressed as a share of a smaller pool.

[Cull 2017](SOURCES.md#28607754) · MS-CULL-AUTO · [PMID 28607754](https://pubmed.ncbi.nlm.nih.gov/28607754/)

Article and tables · Figures 1–2 and accompanying text on relative frequencies

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

[Measurement index and dictionary terms](MEASURES.md#adult-rte)

<a id="adult-thymus"></a>
### adult-thymus · Enlargement of previously involuted thymic tissue

**The authors reported enlargement in 63% of younger adults and none of the older adults. The average falls in lymphocyte counts were 45% and 49%, respectively.** No contrast interval reported in the abstract.

- Age-stratified longitudinal imaging study · Adults with cancer aged 18–49 or 70–91 undergoing chemotherapy · Thymic imaging and blood lymphocytes
- Index · Acquired dysfunction · Reconstitution or replacement · Tissue structure · Thymus
- Comparison — Younger versus older adults after treatment
- Denominator — 21 younger and 15 older adults
- Window — Around treatment completion and during recovery
- Limits — Age groups were not assigned. Cancer, therapy and follow-up can differ. Structural enlargement alone cannot quantify thymic export.

[Sfikakis 2005](SOURCES.md#15948899) · PMID-15948899 · [PMID 15948899](https://pubmed.ncbi.nlm.nih.gov/15948899/)

Abstract · Abstract, results

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

[Measurement index and dictionary terms](MEASURES.md#adult-thymus)

<a id="adult-thymus-markers"></a>
### adult-thymus-markers · Thymic enlargement and reconstitution of CD4 populations

**12 of 32 adults reached a thymic size index of at least 2 and seven reached at least 3. The maximum index tracked both naive CD4 counts and excision circle frequencies at two years.** Descriptive counts and correlations. No interval extracted.

- Longitudinal cohort with paired imaging and blood tests · Adults followed after autologous transplantation · Thymus and peripheral blood
- Index · Acquired dysfunction · Reconstitution or replacement · Multiple readouts · Blood with paired assessment
- Comparison — Change in thymus size in relation to lymphocyte recovery
- Denominator — 32 adults in the imaging series. Availability of paired blood tests varied.
- Window — Maximum imaging index in the first two years after transplantation and blood measurements at two years
- Limits — A later analysis of receptor representation used a smaller subset. Association among imaging, blood counts and molecular markers does not determine individual protection.

[Hakim 2005](SOURCES.md#15776111) · PMID-15776111 · [PMID 15776111](https://pubmed.ncbi.nlm.nih.gov/15776111/)

Article results and figures · Results, Figures 1–2 and 5–7

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

[Measurement index and dictionary terms](MEASURES.md#adult-thymus-markers)

<a id="adult-overlap"></a>
### adult-overlap · Overlap of effector memory CD4 receptor repertoires with the earlier sample

**Median overlap was 26% early and 15% at month 12. The investigators described extensive renewal of the naive repertoire.** No contrast interval reported in the abstract.

- Longitudinal receptor repertoire study · Adults receiving autologous transplantation for multiple sclerosis · Peripheral blood T cells
- Index · Acquired dysfunction · Reconstitution or replacement · Clonal composition · Blood or serum
- Comparison — Receptor repertoire before and after transplantation
- Denominator — 27 transplant recipients, with assay-specific subsets
- Window — Early follow-up and month 12
- Limits — Sampling depth, the definition of overlap and redistribution affect the detectable fraction. A shared receptor sequence does not identify a specific surviving cell.

[Ruder 2022](SOURCES.md#36322629) · MS-RUDER-AUTO · [PMID 36322629](https://pubmed.ncbi.nlm.nih.gov/36322629/)

Abstract · Abstract, results

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal) · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#adult-overlap)

<a id="saliva-flow"></a>
### saliva-flow · Salivary flow and reported mouth dryness

**At week 12, mean flow 60 minutes after treatment was 0.38 vs 0.17 mL/min. At the last available assessment, 61.3% vs 31.1% reported improvement in dry mouth.** Week 12 SDs 0.48 and 0.13 mL/min. P ≤ .001 for each comparison.

- Multicenter double-blind placebo-controlled trial · Patients with primary or secondary Sjögren syndrome and dryness · Saliva and patient-reported symptoms
- Index · Disease cohort · Assigned treatment or comparison · Multiple readouts · Oral or salivary
- Comparison — Higher-dose pilocarpine vs placebo in a three-arm trial
- Denominator — 373 adults at 17 sites. The higher-dose and placebo groups had 127 and 125 assigned.
- Window — Initial measurement through 12 weeks
- Limits — The symptom endpoint used the last available response. It need not fall on the same day as the week 12 flow measurement.

[Vivino 1999](SOURCES.md#9927101) · PMID-9927101 · [PMID 9927101](https://pubmed.ncbi.nlm.nih.gov/9927101/)

Article results and figures · Study population and efficacy, Figures 1–2

Questions · [Saliva and oral health](ATLAS.md#salivary-flow)

[Measurement index and dictionary terms](MEASURES.md#saliva-flow)

<a id="saliva-tears"></a>
### saliva-tears · Changes in flow of saliva and tears

**Both measurements improved more in the pilocarpine group. Self-reported improvement also favored that group.** P&lt;0.001 for each comparison. No size of the flow difference in the abstract.

- Randomized comparison with an active symptom treatment · People with Sjögren syndrome · Salivary and lacrimal secretion
- Index · Disease cohort · Assigned treatment or comparison · Organ function · Multiple sites
- Comparison — Pilocarpine versus artificial saliva
- Denominator — 72 participants
- Window — Twelve weeks
- Limits — Artificial saliva is a symptomatic comparator. The trial does not establish changes in oral infection rates.

[Cifuentes 2018](SOURCES.md#29432648) · PMID-29432648 · [PMID 29432648](https://pubmed.ncbi.nlm.nih.gov/29432648/)

Abstract · Abstract, results

Questions · [Saliva and oral health](ATLAS.md#salivary-flow)

[Measurement index and dictionary terms](MEASURES.md#saliva-tears)

<a id="cftr-sweat"></a>
### cftr-sweat · Mean difference in change in sweat chloride

**−41.8 mmol/L relative to placebo.** P&lt;0.001.

- Randomized placebo-controlled phase 3 trial · People aged at least 12 with cystic fibrosis and one F508del allele plus a minimal-function allele across 13 countries · Sweat ducts and respiratory function
- Index · Inborn disorder · Assigned treatment or comparison · Soluble marker · Skin
- Comparison — Elexacaftor, tezacaftor and ivacaftor versus placebo
- Denominator — 405 randomized, 403 treated in the analysis, 200 versus 203
- Window — Through week 24
- Limits — The measurement reflects channel function in sweat ducts. It does not directly measure airway surface hydration.

[Middleton 2019](SOURCES.md#31697873) · NCT03525444 · [PMID 31697873](https://pubmed.ncbi.nlm.nih.gov/31697873/)

Article and tables · Table 2 and Figure 2A

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#cftr-sweat)

<a id="cftr-volume"></a>
### cftr-volume · Mean difference in change in percent predicted forced expiratory volume in one second

**13.8 percentage points at week four and 14.3 through week 24.** P&lt;0.001 for each.

- Randomized placebo-controlled phase 3 trial · People aged at least 12 with cystic fibrosis and one F508del allele plus a minimal-function allele across 13 countries · Sweat ducts and respiratory function
- Index · Inborn disorder · Assigned treatment or comparison · Organ function · Lung
- Comparison — Elexacaftor, tezacaftor and ivacaftor versus placebo
- Denominator — 405 randomized, 403 treated in the analysis, 200 versus 203
- Window — Through week 24
- Limits — The primary comparison was made at week four. Airflow reflects several tissue and airway processes.

[Middleton 2019](SOURCES.md#31697873) · NCT03525444 · [PMID 31697873](https://pubmed.ncbi.nlm.nih.gov/31697873/)

Article and tables · Table 2 and Figure 1A

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#cftr-volume)

<a id="cftr-transport"></a>
### cftr-transport · Mean whole-lung mucociliary clearance over one hour and proportion of sputum solids

**Clearance increased from 14.8% to 22.8%. Modeled mean sputum solids fell from 3.4% to 2.2%.** P=0.0002 for clearance and P&lt;0.0001 for solids.

- Prospective before-and-after study · People aged at least 12 with cystic fibrosis starting triple CFTR modulation · Lung clearance and sputum characteristics
- Index · Inborn disorder · Treatment in clinical care · Movement or uptake · Lung
- Comparison — Before versus after initiation of triple modulation
- Denominator — 46 consented and 45 started treatment. There were 43 sputum providers at baseline and 23 afterward. These counts do not give the paired clearance denominator.
- Window — One month
- Limits — There was no concurrent control group. People unable to provide sputum afterward had better baseline lung function than continuing providers. Other physical properties changed less clearly.

[Donaldson 2024](SOURCES.md#37845149) · NCT04038047 · [PMID 37845149](https://pubmed.ncbi.nlm.nih.gov/37845149/)

Article and tables · Abstract, sections 3.1 and 3.3–3.4, Figure 1 and Table 3

> Source note · The abstract reports 44 enrolled. Section 3.1 reports 46 consented and 45 starting treatment. The sputum counts refer only to those able to provide a sample at each visit.

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#cftr-transport)

<a id="cftr-nasal"></a>
### cftr-nasal · Association with lung measurements, sweat chloride and respiratory quality of life

**Correlation with relative change in FEV₁ was −0.360 and in lung clearance index 0.628. For absolute change in sweat chloride it was 0.351 and for respiratory quality of life −0.237.** 95% CIs in order: −0.565 to −0.112, 0.318 to 0.817, 0.080 to 0.573 and −0.507 to 0.079.

- Paired primary nasal epithelial and clinical response study · People aged 5–62 with cystic fibrosis starting a CFTR modulator · Nasal epithelium and clinical follow-up
- Index · Inborn disorder · Cell or tissue assay · Clinical association · Airway
- Comparison — Association of measured epithelial response with change after therapy
- Denominator — 45 people, 58 treatment starts. Available pairs by endpoint were 58, 26, 50 and 41.
- Window — Baseline to within three months of treatment
- Limits — The direction depends on how current and clinical improvement are coded. Some people contributed multiple starts. The methods and table disagree on the correlation estimator.

[Ratjen 2025](SOURCES.md#40210411) · PMID-40210411 · [PMID 40210411](https://pubmed.ncbi.nlm.nih.gov/40210411/)

Article and tables · Results and Table 3, all participants, first response column

> Source note · Methods specify Spearman correlation. Table 3 is labeled Pearson. The atlas transcribes the table and leaves the estimator unresolved.

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#cftr-nasal)

<a id="mast-receptor"></a>
### mast-receptor · High-affinity IgE receptor staining, tryptase-positive cells and wheal response

**Receptor staining and the immediate skin response fell in treated participants. The investigators did not see a fall in the number of tryptase-positive cells.** No contrast interval reported in the abstract.

- Small longitudinal treatment study with untreated controls · People with allergic rhinitis in a serial skin study · Skin biopsy and immediate skin response
- Index · Disease cohort · Treatment in clinical care · Cell state or expression · Skin
- Comparison — Omalizumab versus untreated controls over time
- Denominator — Three treated and five untreated participants
- Window — Days 70 and 196 relative to baseline
- Limits — The small comparison distinguishes expression per tissue sample from a change in the number of recognizable mast cells. It cannot quantify an average clinical benefit.

[Beck 2004](SOURCES.md#15356552) · PMID-15356552 · [PMID 15356552](https://pubmed.ncbi.nlm.nih.gov/15356552/)

Abstract · Abstract, results

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

[Measurement index and dictionary terms](MEASURES.md#mast-receptor)

<a id="mast-return"></a>
### mast-return · Free IgE and immediate skin test reactivity

**Free IgE fell by 96–99% by day 98. Skin reactions diminished and then rose with falling treatment exposure. Both returned to baseline after cessation.** No contrast interval reported in the abstract.

- Open-label study with randomized initial schedules and subsequent withdrawal · People with perennial allergic rhinitis · Serum and skin
- Index · Disease cohort · Treatment in clinical care · Multiple readouts · Blood with paired assessment
- Comparison — During treatment, after reduction and after withdrawal of omalizumab
- Denominator — 40 participants at enrollment
- Window — Days 98, 322 and 378
- Limits — A reversible change during therapy does not establish durable tolerance. The endpoint here is an immediate skin test.

[Corren 2008](SOURCES.md#18269927) · PMID-18269927 · [PMID 18269927](https://pubmed.ncbi.nlm.nih.gov/18269927/)

Abstract · Abstract, results

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

[Measurement index and dictionary terms](MEASURES.md#mast-return)

<a id="mast-dermatitis"></a>
### mast-dermatitis · Immediate skin response and clinical disease activity

**Free IgE fell and a larger stimulus was needed for an immediate skin response. The authors reported no clear change in clinical disease measures.** No contrast interval reported in the abstract.

- Placebo-controlled intervention study · Patients with atopic dermatitis · Serum, skin and clinical dermatitis assessment
- Index · Disease cohort · Assigned treatment or comparison · Multiple readouts · Blood with paired assessment
- Comparison — Omalizumab versus placebo
- Denominator — 20 participants
- Window — 16 weeks
- Limits — A small study has limited precision. Eczema activity and a short-lived local reaction reflect different processes.

[Heil 2010](SOURCES.md#20678148) · PMID-20678148 · [PMID 20678148](https://pubmed.ncbi.nlm.nih.gov/20678148/)

Abstract · Abstract, results

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

[Measurement index and dictionary terms](MEASURES.md#mast-dermatitis)

<a id="mast-inducible"></a>
### mast-inducible · Skin mast cells, circulating tryptase and loss of an inducible skin response

**Skin mast cells and tryptase fell. During follow-up 19/20 had a negative test at least once (10/10 cold urticaria and 9/10 dermographism). At week 12 the counts were 8/10 and 7/10.** Small descriptive groups without a concurrent control.

- Open-label study of inducible urticaria · Participants with cold urticaria or symptomatic dermographism despite antihistamines · Skin mast cells, blood tryptase and clinical provocation test
- Index · Disease cohort · Treatment in clinical care · Multiple readouts · Blood with paired assessment
- Comparison — Within-person change after barzolvolimab
- Denominator — 21 in the safety set. Ten participants with each condition contributed to the response analysis.
- Window — Twelve-week follow-up
- Limits — The assessments were secondary to safety in a small open-label study. Reproducible physical triggers distinguish this setting from spontaneous urticaria.

[Terhorst-Molawi 2023](SOURCES.md#36385701) · PMID-36385701 · [PMID 36385701](https://pubmed.ncbi.nlm.nih.gov/36385701/)

Article results and figures · Table 1 and Figures 1–2, pharmacodynamics and provocation testing

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

[Measurement index and dictionary terms](MEASURES.md#mast-inducible)

<a id="mast-spontaneous"></a>
### mast-spontaneous · Serum tryptase and weekly urticaria activity

**Tryptase fell across treated groups. A score of six or less was reached by 71.4% versus 30.0%, and a score of zero by 57.1% versus 20.0%.** Descriptive result. No interval was extracted.

- Phase 1b randomized double-blind placebo-controlled study · Adults with chronic spontaneous urticaria despite antihistamines · Blood and symptom diary
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Multiple readouts · Blood with paired assessment
- Comparison — Barzolvolimab versus placebo
- Denominator — 35 participants pooled across active schedules versus 10 receiving placebo
- Window — Through week 12
- Limits — Response proportions pool treatment schedules in a small early trial. A serum result alone cannot distinguish a change in cell abundance from activation.

[Maurer 2025](SOURCES.md#40415544) · NCT04538794 · [PMID 40415544](https://pubmed.ncbi.nlm.nih.gov/40415544/)

Article and tables · Figures 1C–D and 2B

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

[Measurement index and dictionary terms](MEASURES.md#mast-spontaneous)

<a id="mast-phase2"></a>
### mast-phase2 · Difference in mean change in weekly urticaria activity score

**Differences of −6.60, −12.55 and −13.41 points for the three active schedules versus placebo.** Respective 95% CIs −10.71 to −2.49, −16.56 to −8.55 and −17.47 to −9.34.

- Phase 2 randomized double-blind dose-finding study · Adults with ongoing chronic spontaneous urticaria despite antihistamines · Symptom diary
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Whole person
- Comparison — Three barzolvolimab schedules in order of nominal amount versus the shared placebo group
- Denominator — 207 assigned across three active groups and placebo (53, 52, 51 and 51)
- Window — Baseline to week 12
- Limits — The three comparisons reuse one control group. Different schedules prevent a simple biological gradient from being inferred.

[Metz 2026](SOURCES.md#41747871) · NCT05368285 · [PMID 41747871](https://pubmed.ncbi.nlm.nih.gov/41747871/)

Abstract · Abstract, results

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

[Measurement index and dictionary terms](MEASURES.md#mast-phase2)

<a id="prose-surface"></a>
### prose-surface · IgE receptor alpha chain at the cell surface and in RNA

**Surface receptor expression on plasmacytoid dendritic cells fell during treatment. RNA for the same subunit showed no clear parallel change.** Descriptive result. No interval was extracted.

- Nested mechanistic study within a randomized trial · Children with allergic asthma at two US sites of the PROSE trial · Blood plasmacytoid dendritic cells and mononuclear cells
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Cell state or expression · Blood or serum
- Comparison — Participants before and after omalizumab with placebo as a comparison
- Denominator — 92 in the two-site blood study. Availability varied by measurement.
- Window — Before treatment and 12–16 weeks after initiation
- Limits — These are different biological layers. RNA abundance alone would not have captured the surface response.

[Gill 2018](SOURCES.md#28870461) · NCT01430403 · [PMID 28870461](https://pubmed.ncbi.nlm.nih.gov/28870461/)

Article and tables · Figure 2A and Table IV

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

[Measurement index and dictionary terms](MEASURES.md#prose-surface)

<a id="lilac-skin"></a>
### lilac-skin · Receptor localization, blood response genes and tissue inflammation

**Baseline lesional MxA was elevated in 6/7 treated participants and 3/4 controls. By week four, MxA had normalized in all but one of the six and none of the three. Blood response genes and lesional inflammation also declined.** Descriptive comparison in the baseline-high subset. No between-group interval extracted.

- First-in-human placebo-controlled randomized study · Participants with systemic lupus and active skin involvement in an early trial also enrolling healthy volunteers · Blood and lesional skin
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Multiple readouts · Blood with paired assessment
- Comparison — Litifilimab versus placebo in the lupus group
- Denominator — 11/12 participants with lupus had skin assessments, seven treated and four on placebo. Eight healthy volunteers contributed the skin reference range.
- Window — Baseline and week four in skin, separate blood assessments
- Limits — The cutaneous measure concerns a small subset. Blood expression, skin protein, leukocyte infiltration and clinical response have different denominators. Local staining cannot identify the only source of interferon.

[Furie 2019](SOURCES.md#30645203) · NCT02106897 · [PMID 30645203](https://pubmed.ncbi.nlm.nih.gov/30645203/)

Article results and figures · Results and Figures 5–6, lupus cohort and skin comparisons

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lilac-skin)

<a id="lilac-rna"></a>
### lilac-rna · Whole blood interferon gene score and circulating interferon alpha

**The ratio of geometric mean fold changes was 0.66 for the score and 0.22 for the protein.** Respective 95% CIs 0.48 to 0.89 and 0.11 to 0.44.

- Biomarker analysis within a randomized trial · Adults with systemic lupus in the principal LILAC part A groups who had a high baseline interferon signature and follow-up samples · Blood RNA and serum proteins
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Gene expression · Blood or serum
- Comparison — Principal litifilimab group versus placebo, comparing geometric mean fold changes from baseline
- Denominator — 94 with a high signature for the RNA comparison (49 versus 45) and 89 for serum interferon (48 versus 41)
- Window — Week 24
- Limits — These two ratios characterize different quantities. Results apply to the selected high-signature group. The article includes other biomarkers and a separate cutaneous lupus group.

[Furie 2025](SOURCES.md#40488251) · NCT02847598-A · [PMID 40488251](https://pubmed.ncbi.nlm.nih.gov/40488251/)

Article and tables · Table 1, part A, week 24

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lilac-rna)

<a id="lilac-joints"></a>
### lilac-joints · Change in active joint count

**Mean adjusted change −15.0 versus −11.6 joints. Difference −3.4.** 95% CI −6.7 to −0.2.

- Phase 2 randomized study · Adults with systemic lupus and joint involvement in LILAC, part A · Clinical joint examination
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Clinical course · Joint
- Comparison — Principal litifilimab group versus placebo
- Denominator — 132 randomized in part A. The primary analysis included 102 in the main comparison meeting the joint-count criteria.
- Window — Baseline through week 24
- Limits — Most secondary endpoints did not corroborate the primary result. Eligibility for this comparison differs from eligibility for the biomarker analysis.

[Furie 2022](SOURCES.md#36069871) · NCT02847598-A · [PMID 36069871](https://pubmed.ncbi.nlm.nih.gov/36069871/)

Abstract · Abstract, results

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lilac-joints)

<a id="cmv-action"></a>
### cmv-action · Positive cellular response as the recorded reason for stopping prophylaxis

**38/87 (43.7%) stopped because of a positive test. For 37 the planned period ended, and 12 stopped for other reasons.** Descriptive result. No interval was extracted.

- Open-label randomized noninferiority trial · Kidney or liver recipients at six Swiss centers with different prior CMV immune histories · Serial blood tests and treatment records
- Index · Acquired dysfunction · Functional test on a sample · Clinical decision or exposure · Blood or serum
- Comparison — Reasons for stopping within the immune monitoring arm
- Denominator — 87 recipients in the immune monitoring analysis
- Window — First year after transplantation
- Limits — This post hoc count records how often the result affected management. It is not the proportion of all participants capable of mounting a response.

[Manuel 2024](SOURCES.md#37738676) · NCT02538172 · [PMID 37738676](https://pubmed.ncbi.nlm.nih.gov/37738676/)

Article and tables · Results preceding Figure 4 and assay results by serostatus

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-action)

<a id="capsil-cells"></a>
### capsil-cells · Numbers of multifunctional CMV-responsive CD4 and CD8 cells

**Counts in both subsets were higher with the preemptive strategy at day 100. The CD8 difference persisted at months 6 and 12. The CD4 difference was less clear at those visits.** P&lt;0.001 at day 100 for both. P=0.005 and P=0.003 for later CD8 comparisons.

- CAPSIL randomized trial, longitudinal immune substudy · US liver recipients initially seronegative for CMV who received an organ from a seropositive donor · Blood
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Preemptive strategy versus routine prophylaxis
- Denominator — 152 of 205 randomized participants contributed samples at day 100, 73 versus 79
- Window — Day 100 and months 6 and 12
- Limits — Prior antigen exposure can differ between strategies. Cell counts in a subset cannot establish which aspect of the strategy affected disease.

[Zamora 2024](SOURCES.md#39099206) · NCT01552369 · [PMID 39099206](https://pubmed.ncbi.nlm.nih.gov/39099206/)

Article and tables · Figure 2 and results on polyfunctional T cells

Questions · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

[Measurement index and dictionary terms](MEASURES.md#capsil-cells)

<a id="capsil-marker"></a>
### capsil-marker · Association of the day 100 CD4 response with later CMV disease

**A higher versus lower polyfunctional CD4 response at the study-derived cutoff was associated with an adjusted hazard ratio of 0.18.** 95% CI 0.04 to 0.82.

- CAPSIL randomized trial, longitudinal immune substudy · US liver recipients initially seronegative for CMV who received an organ from a seropositive donor · Blood
- Index · Acquired dysfunction · Response linked to later events · Clinical association · Blood or serum
- Comparison — Within the sampled recipients by measured response, irrespective of assignment
- Denominator — Day 100 immune substudy of 152, with available measurements varying by marker
- Window — Day 100 to 12 months
- Limits — Investigators selected the cutoff using the outcome data. The prognostic contrast is observational, imprecise and in need of independent validation.

[Zamora 2024](SOURCES.md#39099206) · NCT01552369 · [PMID 39099206](https://pubmed.ncbi.nlm.nih.gov/39099206/)

Article and tables · Table 2, multivariable analysis of late disease

Questions · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

[Measurement index and dictionary terms](MEASURES.md#capsil-marker)

<a id="subclass-late"></a>
### subclass-late · Children meeting age-specific definitions at two time points

**19/20 met the initial response definition. At one year 8/20 had a deficient response.** Descriptive result. No interval was extracted.

- Prospective vaccine response study · Children aged 3–14 with recurrent respiratory illness under evaluation for impaired antibody responses · Serum antibody to ten pneumococcal serotypes
- Index · Disease cohort · Vaccine probe · Response classification · Blood or serum
- Comparison — Age-dependent response criteria after polysaccharide vaccination
- Denominator — 20 children
- Window — Day 45 and one year after immunization
- Limits — The two visit totals alone do not give every transition. The authors use age-specific criteria, which limit comparisons across studies.

[Quezada 2015](SOURCES.md#25498324) · PMID-25498324 · [PMID 25498324](https://pubmed.ncbi.nlm.nih.gov/25498324/)

Abstract · Abstract, results

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

[Measurement index and dictionary terms](MEASURES.md#subclass-late)

<a id="subclass-early"></a>
### subclass-early · Serologic response in children classified as clinically improved

**The clinical response group included 12 participants classified as having inadequate antibody responses.** Descriptive result. No interval was extracted.

- Uncontrolled follow-up after polysaccharide vaccination · Children and adolescents with recurrent upper respiratory illness and low pre-existing antipneumococcal immunity · Serum and clinical follow-up
- Index · Disease cohort · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Antibody response in relation to the clinical course
- Denominator — 72 participants. 45 previously received a conjugate vaccine.
- Window — Approximately one, three and six months after immunization
- Limits — The abstract does not give the complete cross-tabulation or the assay criteria. This overlap cannot yield a test-performance estimate.

[Estrada 2016](SOURCES.md#26517331) · PMID-26517331 · [PMID 26517331](https://pubmed.ncbi.nlm.nih.gov/26517331/)

Abstract · Abstract, results

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

[Measurement index and dictionary terms](MEASURES.md#subclass-early)

<a id="subclass-igg"></a>
### subclass-igg · Mean trough IgG while receiving replacement

**Mean 11.77 g/L.** 95% CI 10.8 to 12.7 g/L.

- Multicenter randomized crossover trial · Dutch participants with IgG subclass deficiency, impaired specific polysaccharide response or both and recurrent infection · Serum
- Index · Inborn disorder · Passive antibody · Antibody amount or binding · Blood or serum
- Comparison — Trough during the replacement period
- Denominator — 64 participants, 55 adults and nine children. 58 contributed replacement periods and 56 prophylaxis periods.
- Window — Two twelve-month periods with a three-month interval
- Limits — A pooled trough level during replacement cannot distinguish infused from endogenous antibodies. It is not a comparison of infection frequency.

[Smits 2021](SOURCES.md#33206257) · SMITS-CROSSOVER · [PMID 33206257](https://pubmed.ncbi.nlm.nih.gov/33206257/)

Article and tables · Results, baseline characteristics and serum immunoglobulins

> Source note · The abstract gives P=0.58 for the overall comparison. Table 2 gives P=0.56 in the intention-to-treat columns and P=0.58 in the per-protocol columns. The atlas labels the two analyses separately.

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

[Measurement index and dictionary terms](MEASURES.md#subclass-igg)

<a id="dialysis-passive"></a>
### dialysis-passive · Measured antibody positivity versus inferred vaccine response

**63% of vaccine recipients had detectable antibody. After allowance for possible passive transfer through transfusions, 50% were classified as responders.** No contrast interval reported in the abstract.

- Double-blind randomized placebo-controlled vaccine trial · US patients receiving hemodialysis in a historical trial · Serum antibodies
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Vaccinated group before and after accounting for passive antibody from transfusions
- Denominator — 1,311 trial participants. The abstract does not report separate arm denominators.
- Window — Following the vaccination series
- Limits — These are two classifications of the treated population, not separate randomized groups. Products and transfusion practices have changed since this trial.

[Stevens 1984](SOURCES.md#6235453) · PMID-6235453 · [PMID 6235453](https://pubmed.ncbi.nlm.nih.gov/6235453/)

Abstract · Abstract, immunogenicity results

Questions · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

[Measurement index and dictionary terms](MEASURES.md#dialysis-passive)

<a id="dialysis-as04"></a>
### dialysis-as04 · Proportion above the study seroprotection threshold

**74% versus 52% at month three, 91% versus 84% after the series, and 73% versus 52% at month 36.** No contrast interval reported in the abstract.

- Randomized open-label vaccine comparison · Participants older than 15 with advanced kidney disease before or during hemodialysis, without prior hepatitis B immunization or infection by study criteria · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — AS04-adjuvanted hepatitis B vaccine versus a standard recombinant comparator
- Denominator — Group sizes not given in the abstract
- Window — Month 3, series completion and month 36
- Limits — The formulations and antigen amounts differed. This is a serum criterion. Incident disease was not the endpoint reported here.

[Tong 2005](SOURCES.md#16221232) · PMID-16221232 · [PMID 16221232](https://pubmed.ncbi.nlm.nih.gov/16221232/)

Abstract · Abstract, results

Questions · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

[Measurement index and dictionary terms](MEASURES.md#dialysis-as04)

<a id="dialysis-as02"></a>
### dialysis-as02 · Proportions above two anti-HBs cutoffs in the long-term analysis

**89.5% versus 72.6% were at or above 10 mIU/mL. At or above 100 mIU/mL the corresponding values were 82.9% versus 35.5%.** No contrast interval reported in the abstract.

- Open international follow-up of a vaccine comparison · People at least 15 years old with advanced kidney disease before or during dialysis, mean age 65.6 years in the analysis cohort · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — AS02-adjuvanted versus AS04-adjuvanted immunization
- Denominator — 151 versus 149 in the original groups, 99 versus 80 returned and 76 versus 62 were in the long-term analysis
- Window — Month 36
- Limits — The choice of cutoff alters the separation between groups. Less than half of the original participants contributed to the specified analysis.

[Surquin 2011](SOURCES.md#21892006) · PMID-21892006 · [PMID 21892006](https://pubmed.ncbi.nlm.nih.gov/21892006/)

Abstract · Abstract, results

Questions · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

[Measurement index and dictionary terms](MEASURES.md#dialysis-as02)

<a id="dialysis-attrition"></a>
### dialysis-attrition · Anti-HBs at least 10 mIU/mL

**202/248 met the criterion after the series and 7/9 at month 72.** Descriptive result. No interval was extracted.

- Open nonrandomized follow-up across two schedules · People on long-term dialysis enrolled in a prospective vaccine study · Serum
- Index · Acquired dysfunction · Vaccine probe · Response classification · Blood or serum
- Comparison — Response after the primary series and at the final observed visit
- Denominator — 272 enrolled, 248 completed the schedule and nine contributed at month 72
- Window — Up to 72 months
- Limits — The final observation describes nine people. It cannot estimate six-year persistence in everyone who originally responded.

[Fabrizi 2020](SOURCES.md#32144074) · PMID-32144074 · [PMID 32144074](https://pubmed.ncbi.nlm.nih.gov/32144074/)

Abstract · Abstract, results

Questions · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

[Measurement index and dictionary terms](MEASURES.md#dialysis-attrition)

<a id="bela-donor"></a>
### bela-donor · Plasmablast formation in response to donor antigen

**Cells from both treatment groups formed plasmablasts. The reported proportions were 8.8% versus 13.1%.** P=0.10 for the between-group comparison.

- Randomized treatment cohort with primary human cell substudy · Kidney recipients randomized to belatacept-based or tacrolimus-based maintenance therapy in the Netherlands · Blood mononuclear cells
- Index · Immunomodulatory therapy · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Donor antigen responses in cells from belatacept versus tacrolimus recipients
- Denominator — 40 randomized recipients and their donors, with assay-specific subsets
- Window — About three months after transplantation
- Limits — The cells were obtained after combined immunosuppression. The paper also tested adding drugs to the assay, which is a different contrast.

[de Graav 2017](SOURCES.md#28620390) · EUDRACT-2012-003169-16 · [PMID 28620390](https://pubmed.ncbi.nlm.nih.gov/28620390/)

Article and tables · Figure 4B, donor response by assigned regimen

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

[Measurement index and dictionary terms](MEASURES.md#bela-donor)

<a id="bela-blasts"></a>
### bela-blasts · Frequency of total circulating plasmablasts

**Frequencies increased from 0.17% to 0.40% with belatacept and from 0.28% to 0.60% with tacrolimus by day ten.** Within-group P=0.006 and P=0.04 respectively.

- Prospective influenza immunization study during maintenance therapy · Adult kidney recipients in Barcelona and Toulouse at least a year after transplantation · Blood lymphocytes and serum
- Index · Immunomodulatory therapy · Vaccine probe · Cell abundance · Blood or serum
- Comparison — Belatacept versus tacrolimus regimens
- Denominator — 23 participants, 9 receiving belatacept and 14 tacrolimus. Available tests varied across visits.
- Window — Baseline to day 10
- Limits — Total plasmablasts include cells with other specificities. Two within-group tests do not test the difference in change between groups.

[Pernin 2022](SOURCES.md#35967428) · BELATACEPT-FLU · [PMID 35967428](https://pubmed.ncbi.nlm.nih.gov/35967428/)

Article and tables · Figure 3A and results on total plasmablasts

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39011046/) · The correction to Table 1 identifies the formulation received by three belatacept recipients as Vaxigrip. Vaccines and time since transplantation were not balanced between the small groups. Outcome assignments use the group names in the results text.

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

[Measurement index and dictionary terms](MEASURES.md#bela-blasts)

<a id="bela-memory"></a>
### bela-memory · Influenza hemagglutinin-binding memory B cells as a share of CD19-positive cells

**The groups did not clearly differ at baseline or the first two visits. At month three the reported frequencies were 0.27% versus 0.56%.** P=0.04 at month three.

- Prospective influenza immunization study during maintenance therapy · Adult kidney recipients in Barcelona and Toulouse at least a year after transplantation · Blood lymphocytes and serum
- Index · Immunomodulatory therapy · Vaccine probe · Cell abundance · Blood or serum
- Comparison — Belatacept versus tacrolimus regimens
- Denominator — 23 participants, 9 receiving belatacept and 14 tacrolimus. Available tests varied across visits.
- Window — Before immunization and at day 10, one month and three months
- Limits — The proportion does not measure total antigen-specific cell number. Multiple times and subsets were examined in a small cohort.

[Pernin 2022](SOURCES.md#35967428) · BELATACEPT-FLU · [PMID 35967428](https://pubmed.ncbi.nlm.nih.gov/35967428/)

Article and tables · Figure 3B and results on antigen-specific memory cells

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39011046/) · The correction to Table 1 identifies the formulation received by three belatacept recipients as Vaxigrip. Vaccines and time since transplantation were not balanced between the small groups. Outcome assignments use the group names in the results text.

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

[Measurement index and dictionary terms](MEASURES.md#bela-memory)

<a id="bela-serum"></a>
### bela-serum · Seroconversion to the H1N1 component

**No belatacept recipients met the seroconversion criterion during follow-up. The tacrolimus group had reported proportions of 50%, 63.6% and 63.6% at the three visits.** Descriptive result. No interval was extracted.

- Prospective influenza immunization study during maintenance therapy · Adult kidney recipients in Barcelona and Toulouse at least a year after transplantation · Blood lymphocytes and serum
- Index · Immunomodulatory therapy · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Belatacept versus tacrolimus regimens
- Denominator — 23 participants, 9 receiving belatacept and 14 tacrolimus. Available tests varied across visits.
- Window — Before immunization and at day 10, one month and three months
- Limits — The groups differed in the proportion above the seroprotection threshold before vaccination, 44.4% versus 84.6%. Recipients were not assigned to their regimen for this study.

[Pernin 2022](SOURCES.md#35967428) · BELATACEPT-FLU · [PMID 35967428](https://pubmed.ncbi.nlm.nih.gov/35967428/)

Article and tables · Figure 4A–C and text identifying the group order

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39011046/) · The correction to Table 1 identifies the formulation received by three belatacept recipients as Vaxigrip. Vaccines and time since transplantation were not balanced between the small groups. Outcome assignments use the group names in the results text.

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

[Measurement index and dictionary terms](MEASURES.md#bela-serum)

<a id="flu-age-activated"></a>
### flu-age-activated · Change in frequency of circulating helper-like cells expressing ICOS

**Mean increase 3.9 versus 1.7 percentage points. The overall frequency of the helper-like population did not clearly change.** P=0.028 for the activation contrast in the results text.

- Randomized vaccination comparison with blood sampling · Community-dwelling adults aged at least 65 in Nashville before the 2010–11 influenza season · Circulating helper-like T cells
- Index · Healthy volunteers · Vaccine probe · Cell state or expression · Blood or serum
- Comparison — High-dose versus standard-dose inactivated influenza vaccine
- Denominator — 50 older adults in the immune analysis
- Window — Baseline to day seven
- Limits — The activated fraction can change within a population of similar overall size. Blood cells do not directly demonstrate activity in a follicle.

[Pilkinton 2017](SOURCES.md#27919633) · NASHVILLE-2010-IIV · [PMID 27919633](https://pubmed.ncbi.nlm.nih.gov/27919633/)

Article and tables · Figure 2A and results on ICOS expression

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/27473306/) · This study and the 105-person vaccination report share a city, season, age range and vaccine comparison. They are grouped for dependence. Exact participant overlap has not been verified.

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-activated)

<a id="flu-age-plasma"></a>
### flu-age-plasma · Plasmablast rise and subsequent memory B-cell responses

**The rise in plasmablast frequency was larger at day seven with the higher antigen amount. IgG memory B cells increased in both groups at day 28 without a clear between-group difference.** Descriptive result. No interval was extracted.

- Randomized vaccination study with immune subgroups · Community adults 65 and over in Nashville enrolled before the 2010–11 season · Blood and serum
- Index · Healthy volunteers · Vaccine probe · Cell abundance · Blood or serum
- Comparison — High-dose versus standard-dose inactivated influenza vaccine
- Denominator — 105 randomized, 53 versus 52. Cellular analyses included subsets of 12–26 per group.
- Window — Days 7 and 28, with later antibody follow-up
- Limits — Different subsets contributed at each time. The day 28 memory assessment does not establish long-term maintenance.

[Kim 2016](SOURCES.md#27473306) · NASHVILLE-2010-IIV · [PMID 27473306](https://pubmed.ncbi.nlm.nih.gov/27473306/)

Article and tables · Table 1, Figure 2A and results on memory cells

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-plasma)

<a id="flu-age-persist"></a>
### flu-age-persist · Serum antibody responses at four weeks and one year

**The higher-antigen formulation produced larger antibody responses at day 28. The groups had similar responses at day 365.** Descriptive result. No interval was extracted.

- Randomized vaccination study with immune subgroups · Community adults 65 and over in Nashville enrolled before the 2010–11 season · Blood and serum
- Index · Healthy volunteers · Vaccine probe · Antibody activity · Blood or serum
- Comparison — High-dose versus standard-dose inactivated influenza vaccine
- Denominator — 105 randomized, 53 versus 52. Cellular analyses included subsets of 12–26 per group.
- Window — Days 28 and 365
- Limits — Later responses may also reflect intervening exposures. A failure to detect separation in this study is not a test of equivalence.

[Kim 2016](SOURCES.md#27473306) · NASHVILLE-2010-IIV · [PMID 27473306](https://pubmed.ncbi.nlm.nih.gov/27473306/)

Article and tables · Figure 1B and results on serum titers

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-persist)

<a id="flu-age-clones"></a>
### flu-age-clones · Shared hemagglutinin-specific T-cell receptor sequences

**In 10/15 paired samples, a pre-vaccination memory clonotype reappeared in the responding helper-like population. Recalled clones accounted for a median 25% of the day seven repertoire.** Descriptive result. No interval was extracted.

- Paired influenza immunization and receptor sequencing · Healthy UK adults aged 18–36 and 66–98 selected by HLA type in two seasonal vaccination cohorts · Peripheral blood
- Index · Healthy volunteers · Vaccine probe · Clonal composition · Blood or serum
- Comparison — Previously sampled memory CD4 clonotypes and circulating helper-like responses after immunization
- Denominator — 15 individuals with paired receptor data from two cohorts totaling 76
- Window — Before immunization and day seven
- Limits — Sequence sharing supports lineage continuity. It does not track an individual cell. Absence from a baseline sample can reflect incomplete sampling.

[Hill 2021](SOURCES.md#34726156) · UK-FLU-TFH · [PMID 34726156](https://pubmed.ncbi.nlm.nih.gov/34726156/)

Article and tables · Figure 3E–G and results on repertoire overlap

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-clones)

<a id="flu-age-serum"></a>
### flu-age-serum · Hemagglutination inhibition and proportion reaching the prespecified titer

**The higher-antigen vaccine group had higher titers and larger proportions reaching the titer criterion.** No contrast interval reported in the abstract.

- Randomized double-blind active-comparator trial · Adults aged at least 65 enrolled at 126 US and Canadian centers across the 2011–12 and 2012–13 seasons · Serum
- Index · Vaccinated cohort · Vaccine probe · Antibody activity · Blood or serum
- Comparison — High-dose versus standard-dose inactivated influenza vaccine
- Denominator — 31,989 enrolled, 15,991 versus 15,998. The abstract does not give a separate immune analysis count.
- Window — After immunization in each study season
- Limits — The immune analysis does not establish a person-level pathway from the earlier cellular observations to clinical protection.

[DiazGranados 2014](SOURCES.md#25119609) · NCT01427309 · [PMID 25119609](https://pubmed.ncbi.nlm.nih.gov/25119609/)

Abstract · Abstract, results

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-serum)

<a id="hae-protein"></a>
### hae-protein · Functional C1 inhibitor, C4 and swelling scores

**The investigators reported near-normal functional C1 inhibitor and C4 after replacement. Several site-specific daily swelling scores were lower during prevention.** No contrast interval reported in the abstract.

- Placebo-controlled studies of prevention and acute attacks · Patients with hereditary angioedema and reduced functional C1 inhibitor · Plasma and swelling symptoms
- Index · Inborn disorder · Reconstitution or replacement · Multiple readouts · Blood with paired assessment
- Comparison — C1 inhibitor replacement versus placebo
- Denominator — Six people in the prevention crossover study. The separate attack study counted infusions.
- Window — Two 17-day periods in the prevention comparison
- Limits — The abstract reports biochemical findings across the study report and symptoms for the prevention comparison. The small study cannot establish mediation by a measured protein.

[Waytes 1996](SOURCES.md#8628358) · PMID-8628358 · [PMID 8628358](https://pubmed.ncbi.nlm.nih.gov/8628358/)

Abstract · Abstract, results

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

[Measurement index and dictionary terms](MEASURES.md#hae-protein)

<a id="hae-attacks"></a>
### hae-attacks · Change in attack frequency relative to placebo periods

**Mean differences of −2.42 and −3.51 attacks per month in the two study comparisons.** 95% CIs −3.38 to −1.46 and −4.21 to −2.81, respectively.

- COMPACT randomized double-blind crossover trial · People with type I or II hereditary angioedema and frequent recent attacks · Clinical attack surveillance
- Index · Inborn disorder · Reconstitution or replacement · Symptoms or reactivity · Whole person
- Comparison — Two active replacement groups compared with their matched placebo periods
- Denominator — 90 randomized, 79 completed
- Window — Two treatment periods of 16 weeks
- Limits — Participants crossed between active and placebo periods. Treatment periods are dependent observations. The outcome is swelling.

[Longhurst 2017](SOURCES.md#28328347) · NCT01912456 · [PMID 28328347](https://pubmed.ncbi.nlm.nih.gov/28328347/)

Abstract · Abstract, results

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

[Measurement index and dictionary terms](MEASURES.md#hae-attacks)

<a id="hae-recombinant"></a>
### hae-recombinant · Mean attack count over four weeks

**Mean attack counts were 2.7 and 4.4 in the two active periods vs 7.2 with placebo. The reported mean differences were −4.4 and −2.8 attacks.** SDs 2.4, 3.2 and 3.6, respectively. P &lt; .0001 and P = .0004 for the two comparisons.

- Randomized crossover trial of recombinant C1 inhibitor · Patients with hereditary angioedema and repeated attacks · Clinical attack diary
- Index · Inborn disorder · Reconstitution or replacement · Symptoms or reactivity · Whole person
- Comparison — Two active treatment schedules versus placebo in the same crossover study
- Denominator — 32 randomized in the crossover, 26 completed
- Window — Four-week periods
- Limits — The two contrasts share participants. A four-week count should not be combined with a monthly rate across different trial designs.

[Riedl 2017](SOURCES.md#28754491) · NCT02247739 · [PMID 28754491](https://pubmed.ncbi.nlm.nih.gov/28754491/)

Article results · Table 1 and Results, intention-to-treat analysis of attack counts

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

[Measurement index and dictionary terms](MEASURES.md#hae-recombinant)

<a id="falciparum-creatinine"></a>
### falciparum-creatinine · Median proportional reduction in serum creatinine

**Median falls of 23% with acetaminophen and 14% in controls.** P = 0.043. The report gives distributions within groups.

- Open randomized adjunctive treatment trial · Patients with severe or moderately severe falciparum malaria at two hospitals in Bangladesh · Serum
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Acetaminophen versus no acetaminophen alongside antimalarial care
- Denominator — 62 participants randomized, 31 per group. The primary analysis used available 72-hour results.
- Window — Admission to 72 hours
- Limits — Deaths accounted for many missing values at 72 hours. A serum marker can change without demonstrating preserved tissue.

[Plewes 2018](SOURCES.md#29538635) · NCT01641289 · [PMID 29538635](https://pubmed.ncbi.nlm.nih.gov/29538635/)

Article and tables · Results, Outcomes, initial paragraph and statistical analysis

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#falciparum-creatinine)

<a id="knowlesi-creatinine"></a>
### knowlesi-creatinine · Mean reduction in creatinine from baseline

**Mean falls of 14.9% with acetaminophen and 14.6% in controls.** SDs 18.1 and 16.0 percentage points. P = 0.81 for the primary log-scale comparison.

- Open randomized adjunctive treatment trial (PACKNOW) · Malaysian patients aged 12–96 with knowlesi malaria of any severity · Serum
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Acetaminophen versus no acetaminophen alongside antimalarial care
- Denominator — 396 randomized. The primary analysis included 365 participants, 181 versus 184.
- Window — Enrollment to 72 hours
- Limits — The cohort included milder illness. Estimates restricted to subgroups with hemolysis address a different question.

[Cooper 2022](SOURCES.md#35180298) · NCT03056391 · [PMID 35180298](https://pubmed.ncbi.nlm.nih.gov/35180298/)

Article and tables · Figure 1, Results, primary outcome and Table 3, entire cohort

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#knowlesi-creatinine)

<a id="sepsis-oxidation"></a>
### sepsis-oxidation · Plasma F2-isoprostanes at the primary time point

**Median 30 pg/mL with acetaminophen and 36 pg/mL with placebo.** IQRs 24–41 and 25–80 pg/mL. P = 0.35 unadjusted, P = 0.21 adjusted for baseline.

- Double-blind randomized pilot · Critically ill adults with severe sepsis and detectable cell-free hemoglobin · Plasma
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Acetaminophen versus placebo
- Denominator — 45 randomized. Of 40 meeting the protocol definition, 31 provided day 3 plasma.
- Window — Study day 3
- Limits — An earlier contrast on day 2 had P = 0.047. The time points had different sample availability.

[Janz 2015](SOURCES.md#25474535) · NCT01739361 · [PMID 25474535](https://pubmed.ncbi.nlm.nih.gov/25474535/)

Article and tables · Results, Efficacy of Acetaminophen on Oxidative Injury and Figure 2

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#sepsis-oxidation)

<a id="sepsis-creatinine"></a>
### sepsis-creatinine · Serum creatinine as a secondary outcome

**Median 1.04 mg/dL with acetaminophen and 1.36 mg/dL with placebo. Adjusted coefficient −0.48 mg/dL.** 95% CI −0.86 to −0.10 for the coefficient adjusted for baseline creatinine.

- Double-blind randomized pilot · Critically ill adults with severe sepsis and detectable cell-free hemoglobin · Serum
- Index · Disease cohort · Assigned treatment or comparison · Soluble marker · Blood or serum
- Comparison — Acetaminophen versus placebo
- Denominator — 40 in the protocol population, 18 versus 22. The exact count for this clinical laboratory measurement was not specified in the paragraph.
- Window — Study day 3
- Limits — The placebo group had higher baseline creatinine. This secondary comparison in a selected pilot does not isolate the proposed oxidation pathway.

[Janz 2015](SOURCES.md#25474535) · NCT01739361 · [PMID 25474535](https://pubmed.ncbi.nlm.nih.gov/25474535/)

Article and tables · Results, serum creatinine paragraph and Figure 3

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#sepsis-creatinine)

<a id="renal-recall"></a>
### renal-recall · Blood T-cell response in convalescence on a defined antigen panel

**26 of 26 transplant recipients and 10 of 11 dialysis patients had cells responsive to at least six of nine antigen pools. Median reactive counts were 1.15 versus 1.11 cells/mm³.** IQRs 0.40–1.90 and 0.39–2.16 cells/mm³. P = 0.60 for the counts.

- Clinical follow-up with immune testing in a subset of survivors · People diagnosed with COVID-19 during 2020 after kidney transplantation or on dialysis · Peripheral blood
- Index · Acquired dysfunction · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Kidney transplant versus dialysis cohorts
- Denominator — 26 transplant recipients and 11 patients on dialysis who recovered and were tested
- Window — Mean 83 versus 97 days after symptom onset
- Limits — This measures reactivity in survivors after illness. A response cannot retrospectively explain survival or establish restored kidney function.

[Bertrand 2021](SOURCES.md#34805494) · PMID-34805494 · [PMID 34805494](https://pubmed.ncbi.nlm.nih.gov/34805494/)

Article and tables · Results, T-cell responses and Figure 2

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#renal-recall)

<a id="neutrophil-acute-turnover"></a>
### neutrophil-acute-turnover · Tracer-based estimate of turnover during illness

**The report describes increased early turnover, with estimates up to ten times normal. The blood tracer signal then plateaued in early convalescence.** No contrast interval reported in the abstract.

- Human tracer study during acute illness and convalescence · Patients with acute severe bacterial infection · Peripheral blood
- Index · Disease cohort · Physiology or tracer study · Model or inferred quantity · Blood or serum
- Comparison — Early illness and convalescence, with reference to normal turnover
- Denominator — Eight patients
- Window — Across acute illness and early convalescence
- Limits — The upper extreme is not the group mean. A plateau can suggest a change in marrow output but cannot directly show the production rate.

[Hansen 1978](SOURCES.md#717062) · PMID-717062 · [PMID 717062](https://pubmed.ncbi.nlm.nih.gov/717062/)

Abstract · Abstract, acute phase and convalescence

Questions · [Cell turnover](ATLAS.md#cell-turnover)

[Measurement index and dictionary terms](MEASURES.md#neutrophil-acute-turnover)

<a id="bronchial-epi"></a>
### bronchial-epi · Median neutrophil count in the bronchial epithelium

**4 at baseline, 8 on day 7 and 14 at week 6 per 0.1 mm² of epithelium.** Ranges 1–18, 1–46 and 2–47. Reported comparisons with baseline P = 0.032 and 0.005.

- Published human respiratory challenge study with serial bronchial assessments · Volunteers with chronic obstructive pulmonary disease (COPD) in a study including smoking and nonsmoking controls · Bronchial mucosa
- Index · Disease cohort · Controlled human infection · Cell abundance · Airway
- Comparison — After challenge versus the same group at baseline
- Denominator — 17 volunteers with COPD had baseline and day 7 measurements. Eleven contributed week 6 samples.
- Window — Baseline, day 7 and week 6
- Limits — Follow-up at six weeks involved a smaller group. A count reflects retention and loss as well as entry.

[Zhu 2020](SOURCES.md#32283204) · PMID-32283204 · [PMID 32283204](https://pubmed.ncbi.nlm.nih.gov/32283204/)

Article and tables · Table II, epithelial neutrophils and Figure 3A

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#bronchial-epi)

<a id="bronchial-sub"></a>
### bronchial-sub · Median eosinophil count beneath the bronchial epithelium

**11 at baseline and 72 on day 7 per mm² of subepithelium. The week 6 median was 23.** Ranges 0–87, 11–349 and 2–169. P = 0.0005 for day 7 versus baseline.

- Published human respiratory challenge study with serial bronchial assessments · Volunteers with chronic obstructive pulmonary disease (COPD) in a study including smoking and nonsmoking controls · Bronchial mucosa
- Index · Disease cohort · Controlled human infection · Cell abundance · Airway
- Comparison — After challenge versus the same group at baseline
- Denominator — 17 volunteers with COPD had baseline and day 7 measurements. Eleven contributed week 6 samples.
- Window — Baseline, day 7 and week 6
- Limits — The counted area and cell type differ from the epithelial neutrophil result. A fall in the group median need not mark resolution in each participant.

[Zhu 2020](SOURCES.md#32283204) · PMID-32283204 · [PMID 32283204](https://pubmed.ncbi.nlm.nih.gov/32283204/)

Article and tables · Table II, subepithelial EG2 positive cells and Figure 2A

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#bronchial-sub)

<a id="bronchial-symptoms"></a>
### bronchial-symptoms · Association of subepithelial eosinophil counts with peak breathlessness

**The reported correlation with peak breathlessness was 0.62.** P = 0.013. This was one of several exploratory correlations.

- Published human respiratory challenge study with serial bronchial assessments · Volunteers with chronic obstructive pulmonary disease (COPD) in a study including smoking and nonsmoking controls · Bronchial mucosa
- Index · Disease cohort · Controlled human infection · Symptoms or reactivity · Airway
- Comparison — After challenge versus the same group at baseline
- Denominator — COPD group of 17 at day 7. The text does not give a separate complete-pair count.
- Window — Day 7 tissue sample and peak symptom score during the observation period
- Limits — Symptoms followed a defined study exposure. Joint changes in cell density and symptoms cannot establish which one produced the other.

[Zhu 2020](SOURCES.md#32283204) · PMID-32283204 · [PMID 32283204](https://pubmed.ncbi.nlm.nih.gov/32283204/)

Article and tables · Figure 5B and corresponding paragraph

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#bronchial-symptoms)

<a id="influenza-secretion"></a>
### influenza-secretion · Appearance of antibody-secreting cells and serum activity

**Circulating antigen-specific antibody-secreting cells were evident on day 7 while serum hemagglutination inhibition was still undetectable. Class-switched antigen-specific B cells were identified by day 28.** No contrast interval reported in the abstract.

- Published human respiratory challenge with blood cell and serum follow-up · Healthy adult volunteers with initially negative serology in a controlled influenza study · Peripheral blood and serum
- Index · Healthy volunteers · Controlled human infection · Cell abundance · Blood or serum
- Comparison — Antibody-secreting cells compared with serum antibody activity over time
- Denominator — Previously seronegative adult participants. The indexed abstract gives no count for the cell comparison.
- Window — First month of follow-up
- Limits — These are different measurements with different limits of detection. Finding a circulating cell population cannot establish its eventual marrow residence.

[Huang 2014](SOURCES.md#24415790) · PMID-24415790 · [PMID 24415790](https://pubmed.ncbi.nlm.nih.gov/24415790/)

Abstract · Abstract, results

Questions · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

[Measurement index and dictionary terms](MEASURES.md#influenza-secretion)

<a id="rsv-challenge-illness"></a>
### rsv-challenge-illness · Laboratory detection and symptoms under assigned exposure

**34 of 61 had documented infection. Among those 34, 23 experienced a symptomatic cold.** No interval extracted for these proportions.

- Published human RSV challenge with longitudinal follow-up · Healthy adult volunteers followed during a controlled respiratory study · Respiratory testing and symptoms
- Index · Healthy volunteers · Controlled human infection · Symptoms or reactivity · Airway
- Comparison — Detected infection among all participants, then illness among those with detection
- Denominator — 61 participants in the study
- Window — Study follow-up and convalescence
- Limits — These are different denominators. Both observations followed assigned exposure and belong to the experimental arm.

[Habibi 2015](SOURCES.md#25730467) · PMID-25730467 · [PMID 25730467](https://pubmed.ncbi.nlm.nih.gov/25730467/)

Abstract · Abstract, main results

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#rsv-challenge-illness)

<a id="rsv-challenge-b"></a>
### rsv-challenge-b · Circulating antibody-secreting cells and class-specific memory

**The plasmablast response peaked around day 10. During convalescence the investigators could detect RSV-specific IgG memory in blood. IgA memory remained undetectable in the reported subset.** No between-isotype interval extracted.

- Published human RSV challenge with longitudinal follow-up · Healthy adult volunteers followed during a controlled respiratory study · Peripheral blood
- Index · Healthy volunteers · Controlled human infection · Cell state or expression · Blood or serum
- Comparison — Blood responses over time, separating antibody secretion from circulating memory
- Denominator — 61 volunteers. The IgA memory analysis shows 17 infected adults with adequate cellular responses. The denominators differ by readout.
- Window — Acute follow-up and assessment of memory at day 28
- Limits — The selection of assay responders narrows this comparison. Undetectable memory in blood does not cover tissue-resident cells or later visits.

[Habibi 2015](SOURCES.md#25730467) · PMID-25730467 · [PMID 25730467](https://pubmed.ncbi.nlm.nih.gov/25730467/)

Article results and figures · Results and Figures 4–5, including the Figure 5 restriction

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#rsv-challenge-b)

<a id="kilifi-activity"></a>
### kilifi-activity · Mean serum neutralizing activity on a log10 titer scale

**The reference value was 1.8, the mean at 0.5–0.9 months was 2.8 and the mean at 3.0–3.9 months was 2.0.** P &lt; 0.0001 and P = 0.052, respectively, versus the pre-exposure reference.

- Longitudinal functional antibody analysis in a selected cohort subset · Children in the Kilifi birth cohort in Kenya with serial samples across three RSV epidemics · Serum
- Index · Community cohort · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — After first infection versus pre-exposure reference samples
- Denominator — 28 of 635 children had sufficient samples for this series. Nine of the 28 had a confirmed secondary infection.
- Window — First four months after primary infection
- Limits — The defined functional assay is the experiment. Infection occurred naturally. The reference used samples from children older than five months, and the later comparison cannot prove a return to baseline.

[Sande 2013](SOURCES.md#23983183) · KILIFI-RSV · [PMID 23983183](https://pubmed.ncbi.nlm.nih.gov/23983183/)

Article and tables · Study population, Results and Figure 1

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#kilifi-activity)

<a id="kilifi-recall"></a>
### kilifi-recall · Neutralizing activity early in first and second infections

**Mean log10 titer 3.02 after a secondary infection versus 1.9 after a first infection.** P &lt; 0.0001. No contrast interval extracted.

- Longitudinal functional antibody analysis in a selected cohort subset · Children in the Kilifi birth cohort in Kenya with serial samples across three RSV epidemics · Serum
- Index · Community cohort · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Early samples from secondary versus primary episodes
- Denominator — 28 of 635 children had sufficient samples for this series. Nine of the 28 had a confirmed secondary infection.
- Window — First ten days after identification of an episode
- Limits — The participants were older by the second episode and had already been exposed. Samples were obtained after detection. The size of a future response cannot be inferred for an individual.

[Sande 2013](SOURCES.md#23983183) · KILIFI-RSV · [PMID 23983183](https://pubmed.ncbi.nlm.nih.gov/23983183/)

Article and tables · Results and Figure 2

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#kilifi-recall)

<a id="cftr-correlation"></a>
### cftr-correlation · Correlation of the change in lung clearance with changes in airflow and sweat chloride

**Spearman ρ = 0.05 with the change in percent predicted FEV1 and 0.20 with the change in sweat chloride.** P = .75 and .26, respectively. No correlation interval extracted.

- Prospective before-and-after study · People aged at least 12 with cystic fibrosis starting triple CFTR modulation · Lung and sweat
- Index · Inborn disorder · Treatment in clinical care · Clinical association · Lung
- Comparison — Within-person changes compared across participants
- Denominator — Participants with corresponding measurements in the PROMISE transport substudy. Pair counts were not given in the correlation paragraph.
- Window — One month
- Limits — Increases in the average values of two measures need not occur in parallel in each person. Small correlations with imprecise estimates do not establish independence.

[Donaldson 2024](SOURCES.md#37845149) · NCT04038047 · [PMID 37845149](https://pubmed.ncbi.nlm.nih.gov/37845149/)

Article and tables · Section 3.3, change in whole-lung clearance

> Source note · The abstract reports 44 enrolled. Section 3.1 reports 46 consented and 45 starting treatment. The sputum counts refer only to those able to provide a sample at each visit.

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#cftr-correlation)

<a id="cord-neutrophils"></a>
### cord-neutrophils · Cumulative incidence and time to neutrophil recovery

**Recovery was estimated at 88% versus 89%. Median time to recovery was 23 versus 21 days.** Group 95% CIs 82–94% and 83–95%. The reported comparison gave P = .29.

- Multicenter open-label randomized trial of cord blood transplantation · Children and young adults with hematologic cancers, ages 1.1–21.4 at transplantation · Circulating neutrophils
- Index · Acquired dysfunction · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Two cord blood units versus one
- Denominator — 111 versus 113 randomized. Of 224 assigned, 220 received a transplant.
- Window — After transplantation, with median follow-up of 26.9 months among survivors
- Limits — Recovery was a secondary outcome with competing events. Similar percentages do not establish equivalence. Platelet recovery showed a different pattern.

[Wagner 2014](SOURCES.md#25354103) · NCT00412360 · [PMID 25354103](https://pubmed.ncbi.nlm.nih.gov/25354103/)

Article and tables · Results, Hematopoietic recovery and Statistical analysis

> Catalog note · The randomized population numbered 224. The infection summary covers 220 transplant recipients. The article reports combined infection counts and describes the group comparison separately.

Questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood)

[Measurement index and dictionary terms](MEASURES.md#cord-neutrophils)

<a id="cord-lymphocytes"></a>
### cord-lymphocytes · Return of T, B and natural killer cells

**The investigators reported similar recovery of the three cell populations in the two groups.** Descriptive result. No interval was extracted.

- Multicenter open-label randomized trial of cord blood transplantation · Children and young adults with hematologic cancers, ages 1.1–21.4 at transplantation · Blood lymphocyte subsets
- Index · Acquired dysfunction · Reconstitution or replacement · Cell abundance · Blood or serum
- Comparison — Two cord blood units versus one
- Denominator — 111 versus 113 randomized. Of 224 assigned, 220 received a transplant.
- Window — Days 100, 180 and 365 after transplantation
- Limits — The report describes serial absolute counts. It does not establish that each population regained its former repertoire or function. Visit-specific sample sizes were not extracted.

[Wagner 2014](SOURCES.md#25354103) · NCT00412360 · [PMID 25354103](https://pubmed.ncbi.nlm.nih.gov/25354103/)

Article and tables · Results, Infections and immunologic recovery, summary referring to Table S2 and Figure S1

> Catalog note · The randomized population numbered 224. The infection summary covers 220 transplant recipients. The article reports combined infection counts and describes the group comparison separately.

Questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood)

[Measurement index and dictionary terms](MEASURES.md#cord-lymphocytes)

<a id="zinc-probes"></a>
### zinc-probes · Changes in urinary lactulose, mannitol and the paired ratio

**The authors found a greater decline in lactulose excretion with zinc in both illness groups. They reported similar changes in mannitol and in the lactulose-to-mannitol ratio.** No interval for this comparison in the abstract.

- Blinded randomized comparison during diarrheal illness · Children aged 3–24 months in Bangladesh with acute or persistent diarrhea · Urinary recovery of intestinal probes
- Index · Disease cohort · Assigned treatment or comparison · Organ function · Intestine
- Comparison — Zinc supplementation versus placebo
- Denominator — 111 children with acute diarrhea and 190 with persistent diarrhea. Arm-specific sample sizes are unavailable in the indexed abstract.
- Window — Two-week comparison
- Limits — The numerator and denominator reflect different aspects of intestinal handling. The abstract gives no direct measure of tissue closure or passage of organisms.

[Roy 1992](SOURCES.md#1432467) · DHAKA-PERMEABILITY · [PMID 1432467](https://pubmed.ncbi.nlm.nih.gov/1432467/)

Abstract · Truncated abstract, two-week results

> Catalog note · The indexed abstract is truncated. Its persistent-diarrhea population may overlap with that in the later morbidity report. Do not count them as necessarily independent trials.

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

[Measurement index and dictionary terms](MEASURES.md#zinc-probes)

<a id="mf-first"></a>
### mf-first · A/H1N1 hemagglutination inhibition after the first immunization

**Geometric mean titers were 483.55 versus 172.92.** Group 95% CIs 395.0–591.9 and 141.2–211.8.

- Randomized observer-blinded active-comparator trial · Children aged 6 months to under 6 years in a two-season trial in nine countries · Serum
- Index · Vaccinated cohort · Vaccine probe · Antibody activity · Blood or serum
- Comparison — MF59-adjuvanted quadrivalent versus nonadjuvanted seasonal influenza vaccine
- Denominator — 922 versus 866 previously unvaccinated children with evaluable antibody results
- Window — Day 29, after the first immunization
- Limits — This comparison uses one vaccine antigen and a subgroup with no previous vaccination. The groups include children who may have encountered influenza naturally.

[Seqirus](SOURCES.md#nct01964989) · NCT01964989 · [NCT01964989](https://clinicaltrials.gov/study/NCT01964989?tab=results)

Registry results · Results, outcome 9, vaccine-naive children, A/H1N1 day 29

> Catalog note · The registration and the report by Vesikari and colleagues (2018) describe the same trial. The efficacy set required follow-up after the final vaccination. The smaller antibody set required paired evaluable serum samples.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#mf-first)

<a id="mf-second"></a>
### mf-second · A/H1N1 hemagglutination inhibition after the second immunization

**Geometric mean titers were 1,065.19 versus 553.57.** Group 95% CIs 916.0–1,238.7 and 475.5–644.4.

- Randomized observer-blinded active-comparator trial · Children aged 6 months to under 6 years in a two-season trial in nine countries · Serum
- Index · Vaccinated cohort · Vaccine probe · Antibody activity · Blood or serum
- Comparison — MF59-adjuvanted quadrivalent versus nonadjuvanted seasonal influenza vaccine
- Denominator — 922 versus 866 previously unvaccinated children with evaluable antibody results
- Window — Day 50, after the second immunization
- Limits — The same subgroup also contributes to the first measurement. These are group summaries. The change in each child and its correlation with clinical events cannot be recovered from them.

[Seqirus](SOURCES.md#nct01964989) · NCT01964989 · [NCT01964989](https://clinicaltrials.gov/study/NCT01964989?tab=results)

Registry results · Results, outcome 9, vaccine-naive children, A/H1N1 day 50

> Catalog note · The registration and the report by Vesikari and colleagues (2018) describe the same trial. The efficacy set required follow-up after the final vaccination. The smaller antibody set required paired evaluable serum samples.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#mf-second)

<a id="mf-all"></a>
### mf-all · A/H1N1 antibody titers at the final postvaccination assessment

**Geometric mean titers were 996.40 versus 522.50. Adjusted ratio 1.91.** 95% CI for the ratio 1.8–2.0.

- Randomized observer-blinded active-comparator trial · Children aged 6 months to under 6 years in a two-season trial in nine countries · Serum
- Index · Vaccinated cohort · Vaccine probe · Antibody activity · Blood or serum
- Comparison — MF59-adjuvanted quadrivalent versus nonadjuvanted seasonal influenza vaccine
- Denominator — 1,481 versus 1,405 children in the immunogenicity analysis
- Window — Day 22 or 50 according to vaccination history
- Limits — The combined estimate includes previously vaccinated children. It cannot be compared with the vaccine-naive estimate as if the samples were independent.

[Seqirus](SOURCES.md#nct01964989) · NCT01964989 · [NCT01964989](https://clinicaltrials.gov/study/NCT01964989?tab=results)

Registry results · Results, outcome 8, A/H1N1 day 22 or 50 and first adjusted analysis

> Catalog note · The registration and the report by Vesikari and colleagues (2018) describe the same trial. The efficacy set required follow-up after the final vaccination. The smaller antibody set required paired evaluable serum samples.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#mf-all)

<a id="mepari-vaccine"></a>
### mepari-vaccine · Serum influenza antibodies, nasal IgA and blood-cell cytokine responses

**For all three antigens, 11/47 exercise participants, 12/51 meditation participants and 13/51 controls had a fourfold antibody rise. The study titer criterion was met for all three by 29/47, 28/51 and 31/51, respectively. No clear difference emerged in nasal IgA or blood-cell cytokines.** Across groups P = .96 for the fourfold rise and P = .76 for the titer criterion. No interval extracted.

- Influenza vaccine probe in a randomized exercise and meditation trial · Community volunteers aged 50 or older in the first MEPARI trial · Blood and nasal samples
- Index · Community cohort · Vaccine probe · Multiple readouts · Blood with paired assessment
- Comparison — Exercise or mindfulness training compared with waitlist control
- Denominator — 149 completers among 154 randomized. The group sizes refer to the combined antibody comparisons and may differ from other assay denominators.
- Window — Vaccination after six weeks, with samples before vaccination and 3 and 12 weeks later
- Limits — These are laboratory criteria. Small differences remain possible. The measurements do not cover every cause of respiratory symptoms.

[Hayney 2014](SOURCES.md#24096366) · NCT01057771 · [PMID 24096366](https://pubmed.ncbi.nlm.nih.gov/24096366/)

Article and tables · Tables 1–2, all three vaccine antigens and mucosal response

> Catalog note · The first MEPARI trial recruited 154 adults. This immune response report describes the same three group sizes as the 149 completers in the clinical report.

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#mepari-vaccine)

<a id="clarity-serology"></a>
### clarity-serology · Participants not meeting the antibody response criterion

**5.9% versus 1.3% did not seroconvert after two vaccinations.** P &lt; .0001. No interval for the difference was extracted.

- Prospective observational cohort with vaccination as a planned probe · People with inflammatory bowel disease receiving ongoing biologic therapy at 92 UK hospitals · Peripheral blood
- Index · Immunomodulatory therapy · Vaccine probe · Response classification · Blood or serum
- Comparison — Infliximab versus vedolizumab
- Denominator — 2,279 versus 1,031 previously uninfected participants with postvaccination antibody tests
- Window — Two to ten weeks after the second COVID-19 vaccination
- Limits — The study used a binding antibody criterion. Treatment choice and use of other immunomodulators differed between the two groups.

[Lin 2022](SOURCES.md#35296643) · CLARITY-IBD · [PMID 35296643](https://pubmed.ncbi.nlm.nih.gov/35296643/)

Article and tables · Results, Patient characteristics, Table 1 and seroconversion after the second dose

> Catalog note · The CLARITY IBD investigators analyzed the serum response, the paired cellular and serum response and clinical follow-up in different subsets. Treatment was not randomly assigned.

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

[Measurement index and dictionary terms](MEASURES.md#clarity-serology)

<a id="clarity-cell"></a>
### clarity-cell · Participants without a detectable peptide-specific T-cell response

**The investigators reported undetectable cellular responses in 19.6% versus 19.2%.** The comparison of response magnitudes did not show a clear group difference. No interval was extracted for the percentages.

- Prospective observational cohort with vaccination as a planned probe · People with inflammatory bowel disease receiving ongoing biologic therapy at 92 UK hospitals · Peripheral blood
- Index · Immunomodulatory therapy · Vaccine probe · Cellular activity · Blood or serum
- Comparison — Infliximab versus vedolizumab
- Denominator — Cellular testing subset. The article gives panel-specific denominators in Figure 3A. These percentages cannot use the larger antibody cohort.
- Window — Response after the two-dose vaccination series
- Limits — The assay supplied peptide fragments. It cannot show that a tissue cell processed an intact protein or identify a defect in that process. A negative blood result does not rule out responses elsewhere.

[Lin 2022](SOURCES.md#35296643) · CLARITY-IBD · [PMID 35296643](https://pubmed.ncbi.nlm.nih.gov/35296643/)

Article and tables · Results, T-cell responses and Figure 3A

> Catalog note · The CLARITY IBD investigators analyzed the serum response, the paired cellular and serum response and clinical follow-up in different subsets. Treatment was not randomly assigned.

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

[Measurement index and dictionary terms](MEASURES.md#clarity-cell)

<a id="clarity-both"></a>
### clarity-both · Participants with neither detectable antibody nor detectable cellular response

**3 of 67 (4.5%) after BNT162b2 and 1 of 56 (1.8%) after ChAdOx1 had neither response.** Descriptive result. No interval was extracted.

- Prospective observational cohort with vaccination as a planned probe · People with inflammatory bowel disease receiving ongoing biologic therapy at 92 UK hospitals · Peripheral blood
- Index · Immunomodulatory therapy · Vaccine probe · Multiple readouts · Blood or serum
- Comparison — BNT162b2 versus ChAdOx1 vaccination, across the two therapies
- Denominator — 67 versus 56 participants tested for both responses
- Window — Two to ten weeks after the second COVID-19 vaccination
- Limits — The grouping here is by vaccine platform. The study grouped the other comparisons by treatment. These small counts do not establish a difference between platforms or quantify later illness in these four people.

[Lin 2022](SOURCES.md#35296643) · CLARITY-IBD · [PMID 35296643](https://pubmed.ncbi.nlm.nih.gov/35296643/)

Article and tables · Results, Figures 3B and 4, paired responses after dose two

> Catalog note · The CLARITY IBD investigators analyzed the serum response, the paired cellular and serum response and clinical follow-up in different subsets. Treatment was not randomly assigned.

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

[Measurement index and dictionary terms](MEASURES.md#clarity-both)

<a id="pandemic-cells"></a>
### pandemic-cells · Phenotype of responding CD8 T cells in the pre-illness sample

**Investigators distinguished a population of CD8 T cells producing interferon gamma without detectable interleukin-2. They described an effector phenotype within this responding population.** No interval for this comparison in the abstract.

- Prospective cohort with pre-illness cellular assays · Healthy adult volunteers followed through the UK influenza pandemic waves · Peripheral blood
- Index · Community cohort · Cell or tissue assay · Cell state or expression · Blood or serum
- Comparison — Pre-existing cellular response in relation to symptoms during subsequent infection
- Denominator — 342 adults followed. The infected subset for this analysis is smaller and its size is not given in the abstract.
- Window — Baseline cellular testing before subsequent illness
- Limits — This is a phenotype within the responding sample. It does not trace the same clones through a previous vaccination or establish the distribution of the cells across tissues.

[Sridhar 2013](SOURCES.md#24056771) · UK-PANDEMIC-T-CELLS · [PMID 24056771](https://pubmed.ncbi.nlm.nih.gov/24056771/)

Abstract · Abstract, cellular response and phenotype

> Catalog note · The enrollment total is not the denominator for the correlation among infected participants. This prospective study and the Flu Watch study have distinct published enrollment descriptions.

Questions · [From effector to memory state](ATLAS.md#effector-memory)

[Measurement index and dictionary terms](MEASURES.md#pandemic-cells)

<a id="gbs-transfer"></a>
### gbs-transfer · Transfer of group B streptococcal antibodies at birth

**Reported transfer ratios ranged from 66% to 79% across the three serotypes.** No interval for this comparison in the abstract.

- Randomized trial of an investigational trivalent vaccine with infant follow-up · Pregnant trial participants and their infants · Maternal and cord blood
- Index · Vaccinated cohort · Vaccine probe · Antibody amount or binding · Maternal and infant blood
- Comparison — Trivalent maternal vaccine versus placebo
- Denominator — 86 pregnant participants, 51 versus 35. Paired specimen totals are not given in the abstract.
- Window — At delivery
- Limits — These are ratios of infant or cord to maternal concentrations. They do not describe the proportion of infants protected against illness.

[Donders 2016](SOURCES.md#26942345) · NCT01446289 · [PMID 26942345](https://pubmed.ncbi.nlm.nih.gov/26942345/)

Abstract · Abstract, primary outcome and transfer ratios

> Catalog note · The trivalent trial also supplied samples for the later functional analysis by Fabbrini and colleagues. The enrollment total does not give the number of paired specimens.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-transfer)

<a id="gbs-persistence"></a>
### gbs-persistence · Infant antibody concentrations relative to birth

**At three months, infant antibody concentrations were 22–25% of their levels at birth.** No interval for this comparison in the abstract.

- Randomized trial of an investigational trivalent vaccine with infant follow-up · Pregnant trial participants and their infants · Infant serum
- Index · Vaccinated cohort · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Concentration at three months relative to that at birth
- Denominator — 86 pregnant participants, 51 versus 35. Paired specimen totals are not given in the abstract.
- Window — Birth to three months
- Limits — These percentages compare two infant visits. They cannot be directly subtracted from maternal-to-infant transfer ratios.

[Donders 2016](SOURCES.md#26942345) · NCT01446289 · [PMID 26942345](https://pubmed.ncbi.nlm.nih.gov/26942345/)

Abstract · Abstract, results at three months

> Catalog note · The trivalent trial also supplied samples for the later functional analysis by Fabbrini and colleagues. The enrollment total does not give the number of paired specimens.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-persistence)

<a id="gbs-activity"></a>
### gbs-activity · Antibody-supported phagocyte activity in maternal and cord serum

**Functional activity was higher in both maternal and cord sera after vaccination. In cord samples, 31/31 vs 16/22 showed activity for at least one serotype, and 26/31 vs 2/22 for at least two.** Descriptive counts for overlapping outcomes. Serum availability determined inclusion.

- Exploratory functional analysis of human samples from a placebo-controlled study · Pregnant participants and newborns in the Belgian subset of the trivalent vaccine trial · Maternal and cord serum
- Index · Vaccinated cohort · Functional test on a sample · Antibody activity · Maternal and infant blood
- Comparison — Trivalent maternal vaccine versus placebo
- Denominator — 86 pregnant participants in the parent trial. The Belgian analysis included 33 vs 22 paired maternal samples and 31 vs 22 cord samples.
- Window — At delivery
- Limits — The assay includes a contribution from other components of the test. It cannot establish how many infant infections the vaccine prevented.

[Fabbrini 2018](SOURCES.md#29374589) · NCT01446289 · [PMID 29374589](https://pubmed.ncbi.nlm.nih.gov/29374589/)

Article and tables · Study population, Table 1 and Figure 1, human sera

> Catalog note · The human serum observations come from the trivalent trial. A separate animal experiment reported in the same article contributes no clinical evidence here.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-activity)

<a id="gbs-six"></a>
### gbs-six · Maternal response and transfer after a six-valent vaccine

**The trial found maternal responses to all six serotypes and transfer of antibody to infants. Reported transfer ratios spanned approximately 0.4–1.3.** Descriptive result. No interval was extracted.

- Phase 2 placebo-controlled maternal immunization trial · Pregnant participants in the second stage of a six-valent vaccine trial and their infants · Maternal and infant serum
- Index · Vaccinated cohort · Vaccine probe · Antibody amount or binding · Maternal and infant blood
- Comparison — Maternal vaccination versus placebo
- Denominator — 360 randomized, 40 per active formulation across six groups and 120 to placebo
- Window — At delivery and birth
- Limits — The range combines several formulations and targets. It cannot be interpreted as the efficacy of the trial vaccine against invasive disease.

[Madhi 2023](SOURCES.md#37467497) · NCT03765073 · [PMID 37467497](https://pubmed.ncbi.nlm.nih.gov/37467497/)

Article result excerpt · Figure 1, trial enrollment, and abstract, antibody transfer

> Catalog note · Only the six-valent vaccine component corresponds to NCT03765073. The same article reports separate surveillance in a related population. Its cases do not belong to the randomized groups.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-six)

<a id="granzyme-change"></a>
### granzyme-change · Granzyme B activity after seasonal vaccination

**Activity rose from the prevaccination visit to four weeks after vaccination.** Paired comparison P &lt; .0001. No interval was extracted.

- Prospective two-season vaccination cohort · Community adults aged 60–95 years in Connecticut · Peripheral blood cells
- Index · Vaccinated cohort · Vaccine probe · Cellular activity · Blood or serum
- Comparison — Four-week assessment versus the prevaccination visit
- Denominator — 239 seasonal enrollments. The text does not give the exact number of evaluable pairs for this test.
- Window — Four weeks after vaccination, before subsequent illness in the 2003–04 or 2004–05 season
- Limits — The readout summarizes enzyme activity in a mixture of cells. It does not count cells killing a target or measure a clinical effect.

[McElhaney 2009](SOURCES.md#19368783) · HARTFORD-FLU-2003 · [PMID 19368783](https://pubmed.ncbi.nlm.nih.gov/19368783/)

Article results and figures · Results, section 3.3 and Figure 1A

> Catalog note · The 239 enrollments include 63 repeat participants. Five illnesses began before the four-week assessment and were excluded from the prospective comparison.

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

[Measurement index and dictionary terms](MEASURES.md#granzyme-change)

<a id="four-season-titer"></a>
### four-season-titer · Four-week A/H3N2 hemagglutination inhibition titers

**Geometric means were 202 versus 123.** Group 95% CIs 177–232 and 108–139. P &lt; .001.

- Randomized vaccine trial permitting repeat enrollment and new assignment each season · Community-dwelling adults aged 65–97 years in the United States and Canada · Serum
- Index · Vaccinated cohort · Vaccine probe · Antibody activity · Blood or serum
- Comparison — Higher-dose versus standard-dose influenza vaccine
- Denominator — 246 people contributed 612 seasonal enrollments. The titer analysis excluded participants developing influenza in the relevant season.
- Window — Four weeks after vaccination across the 2014–15 through 2017–18 seasons
- Limits — The titer analysis excluded those who subsequently developed influenza. It cannot estimate how well this measurement distinguished people who later became ill.

[Loeb 2020](SOURCES.md#32500087) · NCT02297542 · [PMID 32500087](https://pubmed.ncbi.nlm.nih.gov/32500087/)

Article and tables · Table 2, week four, A/H3N2 row and footnote a

> Catalog note · The cohort comprised 246 distinct older adults contributing 106, 175, 174 and 157 seasonal enrollments. Both 2021 analyses by Verschoor and colleagues use this same study.

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

[Measurement index and dictionary terms](MEASURES.md#four-season-titer)

<a id="varicella-gmc"></a>
### varicella-gmc · Geometric mean varicella antibody concentration at two follow-up visits

**At year four, concentrations were 501.3 versus 272.7 mIU/mL. At year ten they were 471.3 versus 404.6 mIU/mL.** Group 95% CIs were 467.8–537.1 and 246.2–302.1 at year four, then 443.2–501.2 and 373.0–438.8 at year ten.

- Follow-up of a randomized study with separate persistence and illness populations · Children vaccinated at 12–22 months in a multicountry randomized trial · Serum
- Index · Vaccinated cohort · Vaccine probe · Antibody amount or binding · Blood or serum
- Comparison — Two varicella-containing doses versus one in the active groups
- Denominator — 1,342 versus 1,142 at year four, 1,169 versus 831 at year ten
- Window — Years four and ten after primary immunization
- Limits — Visit-specific criteria and available samples changed. The difference between two group means across visits need not equal the change within any child.

[GlaxoSmithKline](SOURCES.md#nct00226499) · NCT00226499 · [NCT00226499](https://clinicaltrials.gov/study/NCT00226499?tab=results)

Registry results · Registry results, Phase B, outcome 27, year four and ten rows

> Catalog note · Phase B of the randomized trial covers years two through ten. The antibody analysis population changes by visit. Analyses of the full program and its national subsets can include the same children. The main global publication is held separately because of a correction.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-gmc)

<a id="varicella-positive"></a>
### varicella-positive · Measurable antibody above the trial criterion at ten years

**1,164 of 1,169 versus 818 of 831 tested children met the antibody criterion.** Descriptive result. No interval was extracted.

- Follow-up of a randomized study with separate persistence and illness populations · Children vaccinated at 12–22 months in a multicountry randomized trial · Serum
- Index · Vaccinated cohort · Vaccine probe · Response classification · Blood or serum
- Comparison — Two varicella-containing doses versus one in the active groups
- Denominator — 1,169 versus 831 children in the year-ten analysis
- Window — Year ten
- Limits — Only children contributing to the year-ten persistence analysis are counted. A positive result at year ten cannot identify the cells that maintained it or the child’s antibody level at an earlier exposure.

[GlaxoSmithKline](SOURCES.md#nct00226499) · NCT00226499 · [NCT00226499](https://clinicaltrials.gov/study/NCT00226499?tab=results)

Registry results · Registry results, Phase B, outcome 28, year ten

> Catalog note · Phase B of the randomized trial covers years two through ten. The antibody analysis population changes by visit. Analyses of the full program and its national subsets can include the same children. The main global publication is held separately because of a correction.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-positive)

<a id="varicella-earlier"></a>
### varicella-earlier · Detectable serum antibody on long-term follow-up

**The authors reported measurable antibody through nine years in all participants they assessed.** No interval for this comparison in the abstract.

- Randomized vaccine study with annual clinical surveillance · Children aged 12 months to 12 years without a history of chickenpox at enrollment · Serum
- Index · Vaccinated cohort · Vaccine probe · Response classification · Blood or serum
- Comparison — Two varicella vaccine doses versus one
- Denominator — Approximately 2,000 randomized children. Exact counts at each annual visit are not in the abstract.
- Window — Annual antibody sampling over nine years
- Limits — The report does not show that every randomized child contributed a serum sample at every visit. Detectability gives no information about the source or rate of antibody production.

[Kuter 2004](SOURCES.md#14872179) · VARICELLA-1991 · [PMID 14872179](https://pubmed.ncbi.nlm.nih.gov/14872179/)

Abstract · Abstract, persistence finding

> Catalog note · This earlier randomized study used a different population from the European trial. The abstract describes enrollment approximately and omits the exact evaluable counts at each annual visit.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-earlier)

<a id="measles-before"></a>
### measles-before · Pre-illness neutralization and binding antibody detection

**All nine donors in the lower neutralization group had detectable activity by that test. Binding antibody was undetectable by the separate enzyme immunoassay in every clinical case.** Descriptive result. No interval was extracted.

- Functional testing of stored serum linked to outbreak follow-up · School blood donors whose samples predated a measles outbreak · Serum
- Index · Community cohort · Functional test on a sample · Antibody activity · Blood or serum
- Comparison — Neutralization compared with binding antibody detection in stored samples
- Denominator — 80 donors in the reported comparison, nine in the lower and 71 in the higher group
- Window — Before the school outbreak
- Limits — The methods use different detection criteria. A result below one assay’s limit cannot be treated as proof that no antibody activity was present.

[Chen 1990](SOURCES.md#2230231) · MEASLES-DONORS · [PMID 2230231](https://pubmed.ncbi.nlm.nih.gov/2230231/)

Abstract · Abstract, pre-exposure results by assay

> Catalog note · Donors supplied blood before the outbreak. The neutralization comparison, immune changes in paired samples and symptom history among noncases have different denominators.

Questions · [Antibody before and after illness](ATLAS.md#measles-paired)

[Measurement index and dictionary terms](MEASURES.md#measles-before)

<a id="il2-proliferation"></a>
### il2-proliferation · Proliferation of CD4 cells during an increase in circulating counts

**People receiving additional interleukin-2 showed lower measured CD4 proliferation. Counts rose for naive and recall memory phenotypes, with no corresponding increase reported for the effector memory phenotype.** No interval for this comparison in the abstract.

- Human treatment comparison with proliferation and phenotype measurements · People with HIV receiving antiretroviral therapy · Peripheral blood
- Index · Immunomodulatory therapy · Treatment in clinical care · Cellular activity · Blood or serum
- Comparison — Additional interleukin-2 versus antiretrovirals alone
- Denominator — Group sizes are unavailable in the abstract
- Window — During treatment, with paired observations also reported
- Limits — A count reflects the combined effects of cell division, survival and movement. A lower proliferation measurement cannot determine how much each process contributed.

[Sereti 2004](SOURCES.md#15090457) · IL2-EXPANSION · [PMID 15090457](https://pubmed.ncbi.nlm.nih.gov/15090457/)

Abstract · Abstract, proliferation and population results

Questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#il2-proliferation)

<a id="il2-selected"></a>
### il2-selected · Suppressive activity of an expanded naive-like population

**The study described approximately 25–50% suppression of the measured proliferative response despite prominent FOXP3 expression.** The percentages describe reported assay findings, not a confidence interval.

- Human sample analysis following treatment · People treated with interleukin-2 for HIV infection · Blood CD4 subsets
- Index · Immunomodulatory therapy · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Responder proliferation in the presence versus absence of the selected expanded subset
- Denominator — Seven donors in the Figure 5B suppression analysis
- Window — During the post-treatment cellular assessment
- Limits — The experiment focused on a subset. The authors reported weaker suppression than in the regulatory comparator. Marker expression does not specify the behavior of the entire expanded population.

[Sereti 2005](SOURCES.md#15937547) · IL2-PHENOTYPE · [PMID 15937547](https://pubmed.ncbi.nlm.nih.gov/15937547/)

Article result excerpt · Results, Figure 5B and abstract, functional interpretation

> Catalog note · Figure 5 distinguishes a proliferation assay with nine donors from a suppression comparison with seven. The article focuses on a selected naive-like subset.

Questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#il2-selected)

<a id="il2-marker"></a>
### il2-marker · Circulating CD4 cells expressing CD25

**Median proportions were 29.5% versus 16.6%. Corresponding counts were 167 versus 94 cells/µL.** P = .002 for proportions and .012 for counts. Proportion ranges 12.2–69.0% and 9.0–34.0%.

- Human treatment cohort with cellular comparisons · People with HIV receiving antiretroviral therapy with or without additional interleukin-2 · Circulating CD4 cells
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell state or expression · Blood or serum
- Comparison — Additional interleukin-2 versus antiretrovirals alone
- Denominator — 15 treated participants versus 20 controls in this phenotype comparison
- Window — Long-term treatment assessment
- Limits — The authors found distinct populations within the CD25-positive group. The marker alone cannot specify the function of each population or the cause of a change in the total count.

[Weiss 2010](SOURCES.md#20498045) · IL2-REGULATION · [PMID 20498045](https://pubmed.ncbi.nlm.nih.gov/20498045/)

Article results and figures · Results, Table 1 and initial phenotype comparison

> Catalog note · Thirty-one participants treated with interleukin-2 contributed to different analyses. The phenotyping and functional figures have separate sample sizes.

Questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#il2-marker)

<a id="il2-functional"></a>
### il2-functional · Effect of the expanded CD25-positive compartment on responder proliferation

**The broader cell fraction suppressed proliferation in the reported functional comparisons. Removing this fraction increased the measured response.** Descriptive result. No interval was extracted.

- Human treatment cohort with cellular comparisons · People with HIV receiving antiretroviral therapy with or without additional interleukin-2 · Circulating CD4 cells
- Index · Immunomodulatory therapy · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Responses measured with and without the broader CD25-positive fraction
- Denominator — The functional analysis involved samples from 13 treated participants. The individual panels used subsets.
- Window — Long-term treatment assessment
- Limits — The experiment assessed a mixture of phenotypes. It cannot attribute all suppression to the narrower naive-like population examined in another report.

[Weiss 2010](SOURCES.md#20498045) · IL2-REGULATION · [PMID 20498045](https://pubmed.ncbi.nlm.nih.gov/20498045/)

Article results and figures · Results, Figure 3C–D and functional comparison

> Catalog note · Thirty-one participants treated with interleukin-2 contributed to different analyses. The phenotyping and functional figures have separate sample sizes.

Questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#il2-functional)

<a id="ulcer-neutrophils"></a>
### ulcer-neutrophils · Extracellular trap readout in blood neutrophils

**The study reported a higher spontaneous readout but a lower inducible response in the ulcer group.** No interval for this comparison in the abstract.

- Clinical wound measurements and separate tests of circulating neutrophils · People with diabetic foot ulcers in the human component of the study · Blood neutrophils
- Index · Disease cohort · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Spontaneous and induced cellular responses in the study comparison
- Denominator — Human sample sizes are absent from the abstract
- Window — At cellular assessment during active ulceration
- Limits — A high resting measurement need not imply a larger response to a stimulus. The human comparison does not establish that modifying this process promotes healing.

[Fadini 2016](SOURCES.md#26740598) · DFU-HUMAN · [PMID 26740598](https://pubmed.ncbi.nlm.nih.gov/26740598/)

Abstract · Abstract, isolated human cells

> Catalog note · Only the human components of this mixed-species study are included. The clinical association, tissue measurements and cellular testing have different denominators. The abstract does not give their participant counts.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-neutrophils)

<a id="neonatal-display"></a>
### neonatal-display · Induced surface HLA-DR on three blood cell populations

**At three months the myeloid dendritic-cell measurement resembled the adult result. Monocytes and plasmacytoid dendritic cells had lower responses than adult controls.** The paper describes significant differences for the latter two populations. No interval extracted.

- Age-group comparison of responses to a standardized stimulus · Infants and adult controls in a Belgian study · Cord or peripheral blood and circulating antigen-presenting cells
- Index · Community cohort · Cell or tissue assay · Cell state or expression · Blood or serum
- Comparison — Infants at three months compared with adult controls after stimulation
- Denominator — For Figure 1, cord blood from 10 infants, samples from 10 at three months and 16 adult controls, plus later infant groups.
- Window — Birth through the first year with adult comparison
- Limits — A measurement on the surface of these cells does not show which fragments they present or whether a T cell responds. The age groups have unequal numbers.

[Nguyen 2010](SOURCES.md#20442853) · PMID-20442853 · [PMID 20442853](https://pubmed.ncbi.nlm.nih.gov/20442853/)

Article results and figures · Figure 1 and text on antigen-presenting cell phenotype

Questions · [Signals in early infancy](ATLAS.md#neonatal-response) · [Antigen display and recognition](ATLAS.md#antigen-display)

[Measurement index and dictionary terms](MEASURES.md#neonatal-display)

<a id="ureca-transcript"></a>
### ureca-transcript · Interferon-γ RNA response in cord blood cells

**The induced transcript response varied widely among newborns.** The text describes variation. No interval or clinical cutoff extracted.

- Birth cohort with a cord blood test and prospective follow-up · Infants at the St Louis site of the URECA cohort, most with parental allergic disease or asthma · Cord blood monocytes
- Index · Community cohort · Cell or tissue assay · Gene expression · Blood or serum
- Comparison — Variation among infants in the induced response relative to the unstimulated sample
- Denominator — 82 of 178 infants had samples sufficient for study entry. Figure 1 reports this transcript measurement for 66 infants.
- Window — At birth
- Limits — This measurement concerns RNA in a monocyte preparation. It cannot quantify the concentration of circulating protein in the infant.

[Sumino 2012](SOURCES.md#22460071) · URECA-STLOUIS · [PMID 22460071](https://pubmed.ncbi.nlm.nih.gov/22460071/)

Article results and figures · Results, Table 3 and Figure 1A

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

[Measurement index and dictionary terms](MEASURES.md#ureca-transcript)

<a id="neonatal-stimulus"></a>
### neonatal-stimulus · Stimulated IL-10 response by later dermatitis status

**Infants later classified with atopic dermatitis had approximately half the IL-10 response of the comparison group.** P = .001. No contrast interval in the abstract.

- Prospective cohort with neonatal immune measurements · Infants in a healthy birth cohort · Whole blood
- Index · Community cohort · Cell or tissue assay · Cellular activity · Blood or serum
- Comparison — Cell counts and stimulated cytokine measurements across later outcome groups
- Denominator — 291 infants with neonatal measurements
- Window — Blood at one month
- Limits — The association is with a dermatitis definition. It does not describe infection and cannot be transferred to a respiratory endpoint.

[Belderbos 2012](SOURCES.md#22092594) · PMID-22092594 · [PMID 22092594](https://pubmed.ncbi.nlm.nih.gov/22092594/)

Abstract · Abstract, Methods and Results

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

[Measurement index and dictionary terms](MEASURES.md#neonatal-stimulus)

<a id="dermal-lymphatic"></a>
### dermal-lymphatic · Dendritic cells inside lymphatic channels in a tissue assay

**Fewer than 1% were in lymphatic channels in fresh skin compared with more than 80% of dendritic cells in the field shown after culture. The investigators did not see macrophages inside those channels.** Descriptive result. No interval was extracted.

- Ex vivo skin study · Human skin obtained during breast surgery in adults aged 18–65 · Superficial and deep dermis
- Index · Human tissue samples · Cell or tissue assay · Movement or uptake · Skin
- Comparison — Fresh versus cultured skin
- Denominator — Dendritic cells in imaged fields. Figure 5 describes more than three experiments and donors without an exact count.
- Window — Fresh tissue compared with the later ex vivo sample
- Limits — These are field-level observations after tissue removal. They cannot quantify migration from intact skin into a living person’s lymph nodes.

[Wang 2014](SOURCES.md#24352044) · PMID-24352044 · [PMID 24352044](https://pubmed.ncbi.nlm.nih.gov/24352044/)

Article results and figures · Figure 5f–h, dermal cells in lymphatic vessels

Questions · [Local signals and cell arrival](ATLAS.md#local-signals)

[Measurement index and dictionary terms](MEASURES.md#dermal-lymphatic)

<a id="epidermal-division"></a>
### epidermal-division · Identity of resident T cells that divided

**Among dividing T cells, 96.7% were CD4 cells. A separate marker panel assigned 84.8% (SD 8 percentage points) of dividing cells a regulatory phenotype.** Mean CD4 fraction 96.7% with SD 2.7 percentage points. The regulatory marker panel used five experiments.

- Paired human cell assay · Human skin donors providing both resident T cells and Langerhans cells · Skin-derived cells
- Index · Human tissue samples · Cell or tissue assay · Cellular activity · Human cells or tissue
- Comparison — Skin T cells with and without Langerhans cells from the same donor
- Denominator — Four donors for the CD4 fraction in the proliferating group
- Window — Cell division assessed at day six
- Limits — This fraction describes the cells that divided. It is not the fraction of all resident T cells that divided. The assay does not identify an infection outcome.

[Seneschal 2012](SOURCES.md#22560445) · PMID-22560445 · [PMID 22560445](https://pubmed.ncbi.nlm.nih.gov/22560445/)

Article results and figures · Figures 2A–B and 3A–B

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation) · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#epidermal-division)

<a id="epidermal-trial"></a>
### epidermal-trial · Langerhans cells and inflammatory cells during assigned treatment

**Langerhans cell numbers were preserved with pimecrolimus and fell with the corticosteroid. Inflammatory dendritic cells and T cells declined with both active treatments.** No contrast interval reported in the abstract.

- Randomized, masked parallel-group biopsy study · Participants with atopic dermatitis assigned topical pimecrolimus, a corticosteroid or vehicle · Skin biopsies
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Cell abundance · Skin
- Comparison — Pimecrolimus, topical betamethasone valerate and vehicle
- Denominator — 22 participants in the clinical comparison. Healthy skin experiments were separate.
- Window — Baseline and samples during three weeks of treatment
- Limits — Counting retained cells does not establish preservation of their function. The small biopsy study is separate from the long-term infection trial.

[Hoetzenecker 2005](SOURCES.md#15940147) · PMID-15940147 · [PMID 15940147](https://pubmed.ncbi.nlm.nih.gov/15940147/)

Abstract · Abstract, randomized comparison and biopsy results

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#epidermal-trial)

<a id="epidermal-stain"></a>
### epidermal-stain · Epidermal CD1a-positive dendritic cells

**Numbers of stained cells increased while the inflammatory infiltrate became less dense.** No contrast interval reported in the abstract.

- Paired biopsy series · Patients with acute atopic dermatitis receiving topical pimecrolimus · Affected skin
- Index · Immunomodulatory therapy · Treatment in clinical care · Cell abundance · Skin
- Comparison — After treatment compared with baseline
- Denominator — 10 patients
- Window — Three weeks
- Limits — This comparison uses a marker-defined population and has no concurrent control. The change cannot be substituted for the Langerhans cell estimate in a different trial.

[Simon 2005](SOURCES.md#15932386) · PMID-15932386 · [PMID 15932386](https://pubmed.ncbi.nlm.nih.gov/15932386/)

Abstract · Abstract, Methods and Results

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#epidermal-stain)

<a id="petite-tetanus"></a>
### petite-tetanus · Tetanus antibody positivity at year five

**The registry reports 91.1% positive in the pimecrolimus group and 88.9% in the corticosteroid group at week 260.** Descriptive result. No interval was extracted.

- Open-label randomized treatment strategies · Infants with mild to moderate atopic dermatitis followed from enrollment in PETITE · Blood antibody
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Antibody amount or binding · Blood or serum
- Comparison — Pimecrolimus strategy with rescue corticosteroids versus a topical corticosteroid strategy
- Denominator — Immunology set of 383 and 391 children. The registry does not give the number tested for this specific visit.
- Window — Week 260
- Limits — This is a selected subset and an unrelated vaccine antigen. The percentage cannot be used to infer the function of cells in the skin.

[MEDA Pharma GmbH &amp; Co. KG](SOURCES.md#nct00120523) · NCT00120523 · [NCT00120523](https://clinicaltrials.gov/study/NCT00120523?tab=results)

Registry results · Primary outcome, Potential Effect on the Developing Immune System, Tetanus week 260

> Catalog note · The registry lists children affected by each event. A separate appraisal (PMID 28868633) discusses event comparisons in this same trial. A child may contribute more than one event. The immunology subset is smaller than the safety population.

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#petite-tetanus)

<a id="spleen-division"></a>
### spleen-division · B-cell proliferation according to tissue and subset

**The splenic marginal zone populations divided earlier in the reported comparison than memory populations outside that zone. Blood-derived cells also differed from splenic cells.** No interval extracted for this comparison.

- Ex vivo comparison of B-cell subsets · Individuals from birth through age 89 contributing spleen or blood specimens · Splenic marginal zone and other B-cell populations
- Index · Human tissue samples · Cell or tissue assay · Cellular activity · Multiple sites
- Comparison — Splenic marginal zone, other splenic and circulating B cells
- Denominator — Figure 1D reports two to five spleen samples and four or five blood samples per comparison.
- Window — Serial measurements during a short cell assay
- Limits — The functional assay used a small subset of samples. Proliferation in isolated cells cannot establish how effectively the organ removes material from blood.

[Kibler 2021](SOURCES.md#33538775) · PMID-33538775 · [PMID 33538775](https://pubmed.ncbi.nlm.nih.gov/33538775/)

Article results and figures · Figure 1C–E, activation and division

Questions · [Class switching and selection](ATLAS.md#switch-selection) · [Size and function of the spleen](ATLAS.md#infant-spleen)

[Measurement index and dictionary terms](MEASURES.md#spleen-division)

<a id="decidua-release"></a>
### decidua-release · Natural killer cell degranulation across pregnancy samples

**Release measured by CD107a was greater in both term tissue groups than in the first-trimester samples and was similar to the separate blood group.** The authors report significant differences by gestational group. No contrast interval extracted.

- Functional comparison in human cell preparations · First-trimester and term decidual samples, with blood samples from separate nonpregnant donors · Two decidual regions at term, early decidua and peripheral blood
- Index · Human tissue samples · Cell or tissue assay · Cellular activity · Decidua
- Comparison — First trimester versus the two regions at term and blood from other donors
- Denominator — Figure 3 reports six to 16 biological samples per group.
- Window — First trimester and term in different pregnancies
- Limits — A target response in a cell assay cannot establish clinical protection. Sample counts differ from the paired tissue regions and from the marker analysis.

[de Mendonça Vieira 2020](SOURCES.md#32376646) · PMID-32376646 · [PMID 32376646](https://pubmed.ncbi.nlm.nih.gov/32376646/)

Article results and figures · Figure 3 and text on cytolytic capacity

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#decidua-release)

<a id="marrow-antigen"></a>
### marrow-antigen · Specific antibody-secreting cells in marrow

**The CD19-negative, CD38-high, CD138-positive subset contained a mean of 0.6% measles- or mumps-specific cells among its IgG-secreting cells.** Range 0–1.8%. The contrast with another, sparsely recovered CD19-negative subset was inconclusive.

- Functional antibody secretion measurements in sorted marrow populations · Healthy adults aged 43–70 with high antibody titers to measles or mumps and no reported MMR vaccination · Bone marrow plasma-cell populations
- Index · Healthy volunteers · Functional test on a sample · Cellular activity · Bone marrow
- Comparison — Antigen-specific secretion as a fraction of IgG secretion within each marrow subset
- Denominator — 11 selected adults in the measles and mumps comparison
- Window — A marrow assessment years after presumed childhood exposure
- Limits — Selection for high serum titers limits generalization. The experiment identifies a source of secretion but cannot date the birth of individual cells.

[Halliley 2015](SOURCES.md#26187412) · PMID-26187412 · [PMID 26187412](https://pubmed.ncbi.nlm.nih.gov/26187412/)

Article results and figures · Figure 3a,c and Results on long-lived plasma cells

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#marrow-antigen)

<a id="marrow-repeat"></a>
### marrow-repeat · Repeated measles-specific secretion in one returning participant

**The measured frequencies in the same cell subset were 0.6% and 0.5% one year apart.** Descriptive result. No interval was extracted.

- Functional antibody secretion measurements in sorted marrow populations · Healthy adults aged 43–70 with high antibody titers to measles or mumps and no reported MMR vaccination · Bone marrow plasma-cell populations
- Index · Healthy volunteers · Functional test on a sample · Cellular activity · Bone marrow
- Comparison — Two assessments in the same participant
- Denominator — One returning participant from the marrow study
- Window — One year between assessments
- Limits — A repeated proportion in one participant cannot show that exactly the same plasma cells persisted or estimate persistence in the population.

[Halliley 2015](SOURCES.md#26187412) · PMID-26187412 · [PMID 26187412](https://pubmed.ncbi.nlm.nih.gov/26187412/)

Article results and figures · Figure 3c and accompanying Results

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#marrow-repeat)

<a id="infant-treg-activity"></a>
### infant-treg-activity · Cytokine response in cell mixtures from lymphoid tissue

**The response in pediatric lymph node cells increased when the CD25-positive fraction was absent. Adult lymph node cells responded similarly with or without this fraction.** No interval extracted for this comparison.

- Functional study in cells from donated tissue · Pediatric and older organ donors with several tissues available · Mesenteric nodes and spleen
- Index · Human tissue samples · Cell or tissue assay · Cellular activity · Lymph node
- Comparison — Response of the whole T-cell preparation compared with the preparation lacking the marker-defined fraction
- Denominator — Four pediatric and four adult samples for the cytokine comparison in Figure 4d
- Window — Short-term cellular response after tissue donation
- Limits — The functional comparison was small. Removing a marker-defined fraction can change more than one component of the cell mixture. It does not establish immune regulation throughout the body.

[Thome 2016](SOURCES.md#26657141) · PMID-26657141 · [PMID 26657141](https://pubmed.ncbi.nlm.nih.gov/26657141/)

Article results and figures · Figure 4d and Results on regulatory activity

> Catalog note · The pediatric tissue studies by Thome, Connors and Gray use related organ donation programs. Donor overlap has not been resolved. Preserve the denominators for each analysis.

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#infant-treg-activity)

<a id="human-wound-map"></a>
### human-wound-map · Cellular states at the wound margin over time

**The authors described changing macrophage and fibroblast contributions around migrating keratinocytes at successive stages of repair.** No interval extracted for this comparison.

- Serial sampling after defined sterile skin injury · Healthy volunteers in the Swedish acute skin wound series · Wound margins and intact skin
- Index · Healthy volunteers · Noninfectious challenge · Gene expression · Skin
- Comparison — Uninjured skin and tissue at different stages of repair in the same volunteers
- Denominator — Five volunteers in the acute series. Numbers of tissue sections and cells differ from the number of people.
- Window — Intact skin and days one, seven and 30
- Limits — The timing and positions of human cells support a sequence of events. The map alone cannot establish which cell is necessary for closure. Comparisons with chronic ulcers involve different people.

[Liu 2025](SOURCES.md#39729995) · PMID-39729995 · [PMID 39729995](https://pubmed.ncbi.nlm.nih.gov/39729995/)

Article result excerpt · Abstract, human wound sample collection section and GEO GSE241124 design

> Catalog note · The acute series is described in the human wound sample section and GEO GSE241124. The publication also includes comparisons with other wound populations and experimental models. Only the acute human series is represented here.

Questions · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#human-wound-map)

<a id="tractiss-response"></a>
### tractiss-response · At least 30% improvement in fatigue or oral dryness

**After multiple imputation, 39.8% vs 36.8% met the response criterion. Adjusted odds ratio 1.13. Complete-case counts were 24/61 vs 21/56.** 95% CI for the odds ratio 0.50–2.55.

- Multicenter randomized double-blind placebo-controlled trial · Adults with primary Sjögren disease, fatigue and oral dryness at 25 UK clinics · Patient-reported symptoms
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Response classification · Whole person
- Comparison — Rituximab vs placebo
- Denominator — All 133 randomized, 67 vs 66. Complete symptom responses available for 61 vs 56.
- Window — Week 48
- Limits — The interval allows both lower and higher response odds. Either symptom could qualify.

[Bowman 2017](SOURCES.md#28296257) · TRACTISS · [PMID 28296257](https://pubmed.ncbi.nlm.nih.gov/28296257/)

Article and tables · Published primary result and Results, primary endpoint in the author manuscript

> [Source notice](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.41484) · The journal correction (PMID 33460295) replaces the ESSDAI disease activity rows in Tables 1–3 and adds Sue H. Pavitt to the author list. Use the corrected disease activity values. The primary symptom, salivary flow and serious event rows are outside the correction.

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

[Measurement index and dictionary terms](MEASURES.md#tractiss-response)

<a id="tractiss-dryness"></a>
### tractiss-dryness · Reported oral dryness on a visual analogue scale

**Adjusted mean scores were 66.4 vs 70.5. Estimated difference −4.06 points.** 95% CI −12.01 to 3.89, P = .3157.

- Multicenter randomized double-blind placebo-controlled trial · Adults with primary Sjögren disease, fatigue and oral dryness at 25 UK clinics · Symptoms at the oral surface
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Symptoms or reactivity · Oral or salivary
- Comparison — Rituximab vs placebo
- Denominator — 67 assigned rituximab and 66 placebo. Model estimates use available repeated measurements.
- Window — Week 48
- Limits — Lower scores mean less dryness. The visit-specific mean differs from the prespecified responder outcome.

[Bowman 2017](SOURCES.md#28296257) · TRACTISS · [PMID 28296257](https://pubmed.ncbi.nlm.nih.gov/28296257/)

Article and tables · Table 2, Oral Dryness, week 48

> [Source notice](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.41484) · The journal correction (PMID 33460295) replaces the ESSDAI disease activity rows in Tables 1–3 and adds Sue H. Pavitt to the author list. Use the corrected disease activity values. The primary symptom, salivary flow and serious event rows are outside the correction.

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

[Measurement index and dictionary terms](MEASURES.md#tractiss-dryness)

<a id="tractiss-flow"></a>
### tractiss-flow · Unstimulated salivary flow

**Back-transformed means were 1.0 vs 0.6 mL over 15 minutes. The ratio was 1.71.** 95% CI 1.23–2.37, P = .0015. Interaction with time P = .066.

- Multicenter randomized double-blind placebo-controlled trial · Adults with primary Sjögren disease, fatigue and oral dryness at 25 UK clinics · Saliva
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Organ function · Oral or salivary
- Comparison — Rituximab vs placebo
- Denominator — 67 assigned rituximab and 66 placebo. Model estimates use available repeated measurements.
- Window — Week 48
- Limits — This secondary comparison was one of many. The authors describe maintained flow with treatment and a decline with placebo. Stimulated flow showed no clear benefit.

[Bowman 2017](SOURCES.md#28296257) · TRACTISS · [PMID 28296257](https://pubmed.ncbi.nlm.nih.gov/28296257/)

Article and tables · Table 2, unstimulated flow, Figure 2C and Discussion

> [Source notice](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.41484) · The journal correction (PMID 33460295) replaces the ESSDAI disease activity rows in Tables 1–3 and adds Sue H. Pavitt to the author list. Use the corrected disease activity values. The primary symptom, salivary flow and serious event rows are outside the correction.

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

[Measurement index and dictionary terms](MEASURES.md#tractiss-flow)

<a id="tractiss-systemic"></a>
### tractiss-systemic · Corrected systemic disease activity score

**The corrected modeled ESSDAI scores were 3.2 vs 4.0. Relative estimate 0.79 after back-transformation.** 95% CI 0.59–1.07, P = .1263.

- Multicenter randomized double-blind placebo-controlled trial · Adults with primary Sjögren disease, fatigue and oral dryness at 25 UK clinics · Clinical and laboratory domains
- Index · Immunomodulatory therapy · Assigned treatment or comparison · Multiple readouts · Whole person
- Comparison — Rituximab vs placebo
- Denominator — 67 assigned rituximab and 66 placebo. Model estimates use available repeated measurements.
- Window — Week 48
- Limits — Use the journal correction for this measure. Changes in systemic activity cannot be inferred from gland output alone.

[Bowman 2017](SOURCES.md#28296257) · TRACTISS · [PMID 28296257](https://pubmed.ncbi.nlm.nih.gov/28296257/)

Article and tables · 2020 correction, PMID 33460295, corrected Table 2, ESSDAI at week 48

> [Source notice](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.41484) · The journal correction (PMID 33460295) replaces the ESSDAI disease activity rows in Tables 1–3 and adds Sue H. Pavitt to the author list. Use the corrected disease activity values. The primary symptom, salivary flow and serious event rows are outside the correction.

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

[Measurement index and dictionary terms](MEASURES.md#tractiss-systemic)

## PATHOGEN

<a id="p01-p1"></a>
### P01-P1 · Median monthly infection-related events

**0.20 vs 0.50 events per month** P ≤ .001. No contrast interval.

- Randomized treatment follow-up · Severe chronic neutropenia, filgrastim trial · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Burden or frequency · Defined study endpoint · Broad infection grouping · Established immune alteration · Randomized groups
- Comparison — Immediate treatment vs observation
- Denominator — 62 vs 60 people
- Window — 5 vs 4 months
- Limits — Secondary trial outcome. Diaries and records include fever. A ratio of these medians would not estimate an individual risk ratio.

[Dale 1993](SOURCES.md#8490166) · DALE1993-SCN-RCT · [PMID 8490166](https://pubmed.ncbi.nlm.nih.gov/8490166/)

Prior full-text extraction · Clinical measurements and Table 4, A and B

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply)

[Measurement index and dictionary terms](MEASURES.md#p01-p1)

<a id="p01-p6"></a>
### P01-P6 · Sepsis death by response subgroup

**5% vs 18%** 95% CIs 0–12% and 7–28%. No contrast interval.

- Longitudinal registry · Severe congenital neutropenia receiving growth factor · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Death or survival · Records, registry or codes · Syndrome without specified cause · Earlier immune marker · Marker-defined groups
- Comparison — Higher count with lower dose vs lower count with higher dose
- Denominator — 374 in registry, subgroup sizes unspecified
- Window — Count over months 6–18, dose at month 6, cumulative incidence at 15 years
- Limits — The dose model starts at month 6. The updated subgroup time origin is uncertain and the text and legend differ on the boundary. Competing events and transplant censoring matter.

[Rosenberg 2010](SOURCES.md#20456363) · SCNIR · [PMID 20456363](https://pubmed.ncbi.nlm.nih.gov/20456363/)

Prior full-text extraction · Statistical methods, Results and Figure 2

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply)

[Measurement index and dictionary terms](MEASURES.md#p01-p6)

<a id="p02-p1"></a>
### P02-P1 · Incident clinical C. difficile infection

**22 vs 8 cases. Adjusted hazard ratio 0.95.** 95% CI 0.41–2.22. P = .907.

- Treatment cohort · Patients with ulcerative colitis and a negative baseline C. difficile test · Stool and clinical assessment
- Index · Immunomodulatory therapy · Intestine · New event · Clinical and laboratory criteria · Bacterial · Therapy or care strategy · Observational groups
- Comparison — Vedolizumab vs anti-TNF class
- Denominator — 156 vs 58 baseline-negative patients, 202 vs 53 person-years
- Window — Treatment initiated November 2020 to October 2024, follow-up through 1 February 2025
- Limits — Positive toxigenic NAAT plus ≥3 loose stools in 24 hours, with laxative use and other enteric infections excluded. Primary model weighted for baseline covariates. Positivity regardless of symptoms was secondary. Unequal follow-up and sparse events.

[Huang 2026](SOURCES.md#42897030) · Huang J 2026 cohort · [PMID 42897030](https://pubmed.ncbi.nlm.nih.gov/42897030/)

Prior indexed extraction · Methods §§2.1, 2.4 and 2.6, Table 2 and Fig 3A

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking) · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines) · [Intestinal inflammation](ATLAS.md#gut-regulation)

[Measurement index and dictionary terms](MEASURES.md#p02-p1)

<a id="p02-p3"></a>
### P02-P3 · Serious event coded C. difficile infection

**1/383 vs 0/386 people** No interval posted.

- Randomized treatment follow-up · Ulcerative colitis in VARSITY · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Bacterial · Therapy or care strategy · Randomized groups
- Comparison — Vedolizumab vs adalimumab
- Denominator — 383 vs 386 treated participants
- Window — First treatment through up to 68 weeks
- Limits — The order is reversed from the registry display. The colitis term also lists 1/383 vs 0/386. Overlap is unknown. The other-event threshold does not apply to this serious event.

[VARSITY](SOURCES.md#nct02497469) · VARSITY · [NCT02497469](https://clinicaltrials.gov/study/NCT02497469?tab=results)

Registry results · Serious events, infection term, EG001 then EG000

Questions · [Intestinal inflammation](ATLAS.md#gut-regulation)

[Measurement index and dictionary terms](MEASURES.md#p02-p3)

<a id="p02-p12"></a>
### P02-P12 · Serious infection of any type

**Adjusted hazard ratio 0.96** 95% CI 0.82–1.12. P = .56.

- Pooled safety analysis · Ulcerative colitis in the GEMINI safety programme · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Baseline activity score as modeled
- Denominator — 1,114 participants, 59 with serious infection
- Window — Phase 3 safety follow-up after baseline
- Limits — Table 1 identifies partial Mayo. Table 6 says Mayo and does not specify the increment. This is a baseline clinical proxy, distinct from tissue response.

[Colombel 2017](SOURCES.md#26893500) · GEMINI programme · [PMID 26893500](https://pubmed.ncbi.nlm.nih.gov/26893500/)

Prior full-text extraction · Statistical analysis, Tables 1 and 6, ulcerative colitis

Questions · [Intestinal inflammation](ATLAS.md#gut-regulation)

[Measurement index and dictionary terms](MEASURES.md#p02-p12)

<a id="p03-p3"></a>
### P03-P3 · At least one adjudicated non-herpetic skin infection

**113 vs 122 affected people. Rates 14.527 vs 26.563 per 100 patient-years. Reported ratio 0.55.** 95% CI 0.42–0.71. P &lt; .001.

- Pooled randomized trials · Adults with atopic dermatitis · Skin and clinical assessment
- Index · Immunomodulatory therapy · Skin · Any infection · Adjudicated outcome · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Pooled dupilumab vs placebo
- Denominator — Six contributing trials. Endpoint-specific person-time unverified
- Window — Trial treatment periods, 12–52 weeks
- Limits — Table 1 note d excludes R668-AD-1117. The ratio of 0.44 concerns a separate coded group. Keep recurrent episodes separate.

[Eichenfield 2019](SOURCES.md#31066001) · Adult seven-trial pool · [PMID 31066001](https://pubmed.ncbi.nlm.nih.gov/31066001/)

Prior full-text extraction · Table 1, adjudicated row, note d

Questions · [Skin permeability](ATLAS.md#skin-barrier) · [Carriage and clinical disease](ATLAS.md#skin-carriage)

[Measurement index and dictionary terms](MEASURES.md#p03-p3)

<a id="p03-p8"></a>
### P03-P8 · Participants with a furuncle

**0/46 vs 2/26 people** Counts only.

- Adverse event listing · Atopic dermatitis in ADRN-09 · Skin and clinical follow-up
- Index · Immunomodulatory therapy · Skin · Symptomatic illness · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Randomized start with extension
- Comparison — Dupilumab-first vs placebo-first
- Denominator — 46 vs 26 in safety groups
- Window — Up to 182 days
- Limits — Includes open-label follow-up. Exact event dates unavailable. Other events have a 5% reporting threshold.

[ADRN-09](SOURCES.md#nct03389893) · ADRN-09 · [NCT03389893](https://clinicaltrials.gov/study/NCT03389893?tab=results)

Registry results · Other adverse events, furuncle, EG000 then EG001

Questions · [Skin permeability](ATLAS.md#skin-barrier) · [Carriage and clinical disease](ATLAS.md#skin-carriage)

[Measurement index and dictionary terms](MEASURES.md#p03-p8)

<a id="p04-p1"></a>
### P04-P1 · First confirmed zoster

**49 vs 135 cases. Incidence rate ratio 0.32.** 95% CI 0.22–0.44. P &lt; .001.

- Randomized vaccine follow-up · Autologous stem cell transplant recipients in ZOE-HSCT · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Reactivation · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Recombinant vaccine vs placebo
- Denominator — 870 vs 851 people, 1,633.1 vs 1,431.9 person-years
- Window — Median 21 months at risk from one month after dose two
- Limits — The registry confirms the case counts. The primary analysis excludes early cases and some randomized participants. The broader vaccinated analysis is separate.

[Bastidas 2019](SOURCES.md#31287523) · ZOE-HSCT · [PMID 31287523](https://pubmed.ncbi.nlm.nih.gov/31287523/)

Prior full-text extraction · Primary endpoint and Table 2, modified vaccinated cohort

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/31454023/) · Correction to a figure axis. The figures here use the trial’s primary table and case counts.

Questions · [Recall after transplantation](ATLAS.md#zoster-recall)

[Measurement index and dictionary terms](MEASURES.md#p04-p1)

<a id="p04-p10"></a>
### P04-P10 · Zoster by assignment in Hata trial

**7/53 vs 19/58 people** P = .01. No interval for this comparison in abstract.

- Randomized vaccine follow-up · People undergoing autologous transplantation in the Hata trial · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Reactivation · Defined study endpoint · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Inactivated vaccine vs no vaccine
- Denominator — 53 vs 58 transplanted of 119 enrolled
- Window — Through 12 months including events before transplantation
- Limits — Two control cases occurred before transplantation. Excluding both gives 7/53 vs 17/56 (13% vs 30%, P = .02). The comparison by immunologic index is a different estimate.

[Hata 2002](SOURCES.md#12097537) · Hata 2002 · [PMID 12097537](https://pubmed.ncbi.nlm.nih.gov/12097537/)

Prior indexed extraction · Results, clinical zoster and exclusions

Questions · [Recall after transplantation](ATLAS.md#zoster-recall)

[Measurement index and dictionary terms](MEASURES.md#p04-p10)

<a id="p05-p9"></a>
### P05-P9 · Mean immunodeficiency-related infections per patient

**3.5 vs 2.5 infections per patient. Reported paired difference 1.1.** 95% CI 0.4–1.8. P = .004.

- Crossover follow-up · Primary hypogammaglobulinemia on immunoglobulin replacement · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Burden or frequency · Defined study endpoint · Broad infection grouping · Established immune alteration · Crossover periods
- Comparison — Standard vs higher replacement period, difference standard minus higher
- Denominator — 41 paired, period totals include 41 vs 43
- Window — Two planned nine-month periods with intervening washout
- Limits — The article lists 134 vs 100 eligible episodes and 37/41 vs 36/43 people affected. Even 134/41 gives 3.27, not the published 3.5. Derivation unresolved. Retain the reported paired difference and flag it for review.

[Eijkhout 2001](SOURCES.md#11487483) · DUTCH-IVIG-DOSE · [PMID 11487483](https://pubmed.ncbi.nlm.nih.gov/11487483/)

Prior full-text extraction · Eijkhout Table 1 including paired footnote, p 169

Questions · [Replacement antibodies](ATLAS.md#replacement)

[Measurement index and dictionary terms](MEASURES.md#p05-p9)

<a id="p05-p7"></a>
### P05-P7 · Bacterial infection episodes in chronic lymphocytic leukemia

**23 vs 42 episodes** P = .01. No interval in abstract.

- Randomized prophylaxis follow-up · People with chronic lymphocytic leukemia at increased infection risk · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Burden or frequency · Defined study endpoint · Bacterial · Assigned prevention or vaccine · Randomized groups
- Comparison — Immunoglobulin vs placebo
- Denominator — 84 randomized, group sizes absent from abstract
- Window — One year
- Limits — Completers have different totals. No post-assignment arm-specific serum result in the accessible abstract.

[Cooperative 1988](SOURCES.md#2901668) · CLL-IVIG-1988 · [PMID 2901668](https://pubmed.ncbi.nlm.nih.gov/2901668/)

Abstract · Abstract, full study period

Questions · [Replacement antibodies](ATLAS.md#replacement)

[Measurement index and dictionary terms](MEASURES.md#p05-p7)

<a id="p05-p6"></a>
### P05-P6 · First pretreatment blood culture

**Cause-specific hazard ratio 1.61** 95% CI 1.19–2.19. P &lt; .001.

- Registry cohort · Chronic lymphocytic leukemia before treatment · Serum and clinical records
- Index · Acquired dysfunction · Clinical follow-up · Indirect indicator · Records, registry or codes · No organism assigned · Earlier immune marker · Marker-defined groups
- Comparison — Low baseline IgA vs normal or high
- Denominator — 1,204 complete cases from 2,905 people
- Window — Start at later of diagnosis and immunoglobulin measurement, through first event or censoring
- Limits — A culture draw is a care-use proxy regardless of positivity. The complete cases differ from those with missing data. Same-day ordering is unknown.

[Andersen 2018](SOURCES.md#29519862) · DANISH-CLL-REGISTRY · [PMID 29519862](https://pubmed.ncbi.nlm.nih.gov/29519862/)

Prior full-text extraction · Methods, Tables 1 and 2A

> Catalog note · The journal title begins with “Incidence”. The PubMed and Europe PMC titles omit the first word. The title here follows the journal.

Questions · [Replacement antibodies](ATLAS.md#replacement)

[Measurement index and dictionary terms](MEASURES.md#p05-p6)

<a id="p06-p1"></a>
### P06-P1 · Laboratory-confirmed influenza in Finnish surveillance

**Standardized incidence ratio 5.1** 95% CI 4.5–5.7. P &lt; .001.

- National register linkage · Kidney transplant recipients in Finland · National surveillance
- Index · Acquired dysfunction · Clinical follow-up · Detection or carriage · Laboratory detection · Viral · Established immune alteration · Observational groups
- Comparison — Kidney transplant recipients vs general population, age and sex standardized
- Denominator — National registers. 294 episodes in 277 people in the longer window.
- Window — Standardized comparison 2009–2019. Episode total 2003–2019.
- Limits — The paper describes 3,904 as recipients and as transplants in different sections. Annual follow-up in Table 2 sums to 32,437 years vs 37,175 reported overall. Ascertainment can affect detection.

[Helanterä 2021](SOURCES.md#33252189) · FI-KT · [PMID 33252189](https://pubmed.ncbi.nlm.nih.gov/33252189/)

Prior full-text extraction · Results, Table 2 and Figure 2

Questions · [Early inflammatory signals](ATLAS.md#early-signals)

[Measurement index and dictionary terms](MEASURES.md#p06-p1)

<a id="p06-p3"></a>
### P06-P3 · Outcomes after hospital admission with influenza

**No statistically significant outcome difference reported** No effect interval or arm-specific event counts in abstract.

- Inpatient comparison · Hospitalized influenza cases in solid organ transplant recipients and comparison patients · Hospital records
- Index · Acquired dysfunction · Clinical follow-up · Course after diagnosis · Records, registry or codes · Viral · Course in diagnosed cases · Observational groups
- Comparison — Transplant recipients vs other admitted patients
- Denominator — 17 vs 49 people
- Window — Hospital episode, exact follow-up unavailable
- Limits — People were already hospitalized. The abstract reports no corresponding blood score. No equivalence conclusion.

[Minnema 2011](SOURCES.md#21577178) · INPATIENT2011 · [PMID 21577178](https://pubmed.ncbi.nlm.nih.gov/21577178/)

Abstract · Abstract, Methods and Results

Questions · [Early inflammatory signals](ATLAS.md#early-signals)

[Measurement index and dictionary terms](MEASURES.md#p06-p3)

<a id="airway-swabs"></a>
### airway-swabs · Respiratory viral detection on routine sampling

**86 of 193 samples (45%) tested positive for a respiratory virus.** Descriptive finding. The abstract gives no interval.

- Prospective surveillance · Infants and toddlers with cystic fibrosis in Copenhagen · Respiratory secretions
- Index · Inborn disorder · Airway · Detection or carriage · Laboratory detection · Viral · Established immune alteration · Descriptive follow-up
- Comparison — Repeated surveillance within the cohort, without an unaffected comparison group
- Denominator — 193 samples from 19 children
- Window — July 2019 to August 2020
- Limits — The unit is a sample. Repeat detections can occur in one child. The investigators found no correlation with respiratory symptoms or lung function in this small series.

[Cömert 2025](SOURCES.md#39739363) · PMID-39739363 · [PMID 39739363](https://pubmed.ncbi.nlm.nih.gov/39739363/)

Abstract · Abstract, results

Questions · [Airway clearance](ATLAS.md#airway-clearance)

[Measurement index and dictionary terms](MEASURES.md#airway-swabs)

<a id="caps-followup"></a>
### caps-followup · Infection adverse events

**Infections were reported in 65.7% of participants and were mostly mild or moderate.** Descriptive finding. The abstract gives no interval.

- Open-label extension study · Adults and children with cryopyrin-associated periodic syndromes receiving canakinumab · Adverse event follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Treated cohort without a concurrent comparator
- Denominator — 166 participants including previously treated patients
- Window — Up to two years, median treatment duration 414 days
- Limits — The cohort spans several phenotypes and may include people from earlier studies. A treated proportion does not estimate excess incidence.

[Kuemmerle-Deschner 2011](SOURCES.md#21859692) · PMID-21859692 · [PMID 21859692](https://pubmed.ncbi.nlm.nih.gov/21859692/)

Abstract · Abstract, results

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing) · [Control of inflammatory flares](ATLAS.md#fever-control)

[Measurement index and dictionary terms](MEASURES.md#caps-followup)

<a id="caps-suspected"></a>
### caps-suspected · Suspected infection during the randomized period

**The authors reported more suspected infection in the continuation group.** P = .03. No effect size or interval in abstract.

- Randomized withdrawal follow-up · The same randomized responder population with cryopyrin-associated periodic syndromes · Adverse event follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Continued canakinumab vs placebo
- Denominator — 15 vs 16 assigned. Event counts absent from abstract.
- Window — Part 2, up to 24 weeks or relapse
- Limits — Confirmation criteria and group-specific observation time are unavailable here. Earlier relapse could shorten the time under observation.

[Lachmann 2009](SOURCES.md#19494217) · PMID-19494217 · [PMID 19494217](https://pubmed.ncbi.nlm.nih.gov/19494217/)

Abstract · Abstract, part 2 safety findings

Questions · [Control of inflammatory flares](ATLAS.md#fever-control)

[Measurement index and dictionary terms](MEASURES.md#caps-suspected)

<a id="lad-skin"></a>
### lad-skin · Reported skin infections within a broader category of skin and soft tissue disease

**Skin and soft tissue disease was reported among the common presentations (85.3%). The category includes infections, ulcers, rashes and other lesions.** An infection-only numerator cannot be recovered from that grouped percentage.

- Pediatric case series · Egyptian children with leukocyte adhesion deficiency type I · Skin and soft tissue
- Index · Inborn disorder · Skin · Clinical history · Recorded clinical history · Syndrome without specified cause · Clinical history or selected cases · Selected cases
- Comparison — Documented presentations in a referred cohort without controls
- Denominator — 34 referred children
- Window — History at presentation and clinical follow-up
- Limits — The history includes skin infection and poor healing. Treating every lesion in the category as an infection would overcount events.

[Saad 2024](SOURCES.md#38578558) · PMID-38578558 · [PMID 38578558](https://pubmed.ncbi.nlm.nih.gov/38578558/)

Article and tables · Results preceding Table 1 and its clinical categories

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment) · [Wound repair](ATLAS.md#wound-repair)

[Measurement index and dictionary terms](MEASURES.md#lad-skin)

<a id="mhc-pneumonia"></a>
### mhc-pneumonia · History of pneumonia

**29 of 35 (82.9%) had pneumonia recorded.** Descriptive finding. The abstract gives no interval.

- Multicenter chart review · People with MHC class II deficiency at 12 centers in Türkiye · Respiratory history
- Index · Inborn disorder · Lung · Clinical history · Records, registry or codes · Syndrome without specified cause · Clinical history or selected cases · Selected cases
- Comparison — Clinical histories without a matched comparator
- Denominator — 35 patients
- Window — Retrospective history with variable observation time
- Limits — The history does not provide organisms, person-time at risk or the contribution of a specific type of antigen-presenting cell.

[Gulec Koksal 2024](SOURCES.md#38996837) · PMID-38996837 · [PMID 38996837](https://pubmed.ncbi.nlm.nih.gov/38996837/)

Abstract · Abstract, results

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-pneumonia)

<a id="lupus-admission"></a>
### lupus-admission · Hospitalization for infection during follow-up

**511/2,378 (21.5%) versus 716/11,774 (6.1%) had an admission for infection.** The unadjusted difference in rates was 30.1 per 1,000 person-years (95% CI 26.7–33.8). The proportions have a different denominator.

- National register cohort · Newly diagnosed lupus in Sweden and general population comparators · Hospital records
- Index · Disease cohort · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Disease cohort under follow-up · Observational groups
- Comparison — Incident lupus vs general population comparators
- Denominator — 2,378 people with newly recorded lupus and 11,774 population comparators
- Window — Median follow-up 6.2 versus 6.5 years, through 2016
- Limits — These are proportions during variable follow-up. Treatment, disease activity and healthcare contact can all differ between groups. No macrophage assay was linked.

[Simard 2021](SOURCES.md#34526357) · PMID-34526357 · [PMID 34526357](https://pubmed.ncbi.nlm.nih.gov/34526357/)

Article and tables · Table 2, overall serious infection and rate difference

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response) · [Removal of dying cells](ATLAS.md#clearing-debris) · [Immune complex handling](ATLAS.md#complex-clearance)

[Measurement index and dictionary terms](MEASURES.md#lupus-admission)

<a id="lupus-recurrence"></a>
### lupus-recurrence · Recurrent serious infection

**937 versus 936 total infection admissions. The fully adjusted recurrent-event hazard ratio was 2.22.** 95% CI 1.93–2.56.

- National register cohort · Newly diagnosed lupus in Sweden and general population comparators · Hospital records
- Index · Disease cohort · Clinical follow-up · Recurrence or reinfection · Records, registry or codes · Broad infection grouping · Disease cohort under follow-up · Observational groups
- Comparison — Incident lupus vs general population comparators in a recurrent-event model
- Denominator — 2,378 people with newly recorded lupus and 11,774 population comparators
- Window — Median follow-up 6.2 versus 6.5 years, through 2016
- Limits — A gap of at least 31 days between admissions defined a new event. A single individual can contribute many events. The same cohort contributed the first-event estimate.

[Simard 2021](SOURCES.md#34526357) · PMID-34526357 · [PMID 34526357](https://pubmed.ncbi.nlm.nih.gov/34526357/)

Article and tables · Methods, outcomes, and Results, recurrent infections

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

[Measurement index and dictionary terms](MEASURES.md#lupus-recurrence)

<a id="graft-infection"></a>
### graft-infection · At least one infection recorded after transplantation

**Infection followed 415 of 444 transplants (93% as reported).** Descriptive procedure-level proportion. No contrast interval.

- Prospective multicenter cohort · Allogeneic hematopoietic cell transplants at four US centers · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Any infection · Surveillance · Broad infection grouping · Established immune alteration · Descriptive follow-up
- Comparison — Transplant procedures followed without a nontransplant comparator
- Denominator — 444 transplants among 431 people
- Window — Enrollment 2006–2011. Median follow-up 413 days.
- Limits — Some people contributed more than one procedure. Preventive strategies varied across centers. This cohort did not pair these events with the above natural killer cell assays.

[Schuster 2017](SOURCES.md#28491889) · PMID-28491889 · [PMID 28491889](https://pubmed.ncbi.nlm.nih.gov/28491889/)

Article and tables · Results, enrollment, Table 1 note a and infection incidence

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery)

[Measurement index and dictionary terms](MEASURES.md#graft-infection)

<a id="cmv-disease"></a>
### cmv-disease · Investigator-reported CMV disease after the week 28 assay

**4/32 reactive, 66/377 nonreactive and 14/51 indeterminate participants developed disease.** Crude risk ratio for reactive vs nonreactive 0.71 (95% CI 0.28–1.83), calculated from counts in the prior review.

- Prospective marker follow-up · Kidney recipients with a week 28 assay and no earlier CMV disease in NCT03443869 · Blood test and clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Symptomatic illness · Clinical assessment · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Reactive vs nonreactive test at week 28, with indeterminate results retained separately
- Denominator — 460 eligible of 467 tested after 7 earlier cases were excluded
- Window — After week 28 through week 52
- Limits — The assay result was not randomized. Preventive therapy, prior viral detection and follow-up influence interpretation. The wide interval and indeterminate group preclude a reliable clinical rule.

[Limaye 2026](SOURCES.md#41321121) · NCT03443869 · [PMID 41321121](https://pubmed.ncbi.nlm.nih.gov/41321121/)

Prior full-text extraction · Table 2A, pooled arms. Calculation and exclusions in pilot-v3 results, F06a.

Questions · [Cell response and later disease](ATLAS.md#transplant-response) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-disease)

<a id="pad-swabs"></a>
### pad-swabs · Viral detection on scheduled nasal sampling

**Viral detection in 266 of 870 (30.6%) versus 87 of 626 (13.9%) swabs. Odds ratio 2.73.** 95% CI 2.09–3.57.

- Prospective household study · Adults with primary antibody deficiency and age-matched controls · Nasal swabs
- Index · Inborn disorder · Airway · Detection or carriage · Laboratory detection · Viral · Established immune alteration · Observational groups
- Comparison — Primary antibody deficiency vs age-matched controls
- Denominator — 44 patients and 42 controls enrolled. 41 patients provided 870 swabs and 38 controls provided 626 swabs.
- Window — Fortnightly sampling over 12 months
- Limits — The table uses a specimen-level comparison. Repeat measurements within people and shared households can make these more alike than independent samples. A positive swab need not imply illness.

[Ponsford 2021](SOURCES.md#32841749) · PMID-32841749 · [PMID 32841749](https://pubmed.ncbi.nlm.nih.gov/32841749/)

Article and tables · Table III, viral detection

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response)

[Measurement index and dictionary terms](MEASURES.md#pad-swabs)

<a id="ms-serious"></a>
### ms-serious · Participants and episodes of serious infection excluding COVID-19

**420 people (6.8%) experienced 583 serious infections. Recurrent serious infections affected 98 people. Hospitalization was recorded for 545 episodes.** Descriptive result. No interval was extracted.

- Pooled clinical trial follow-up · People with multiple sclerosis treated with ocrelizumab in 13 trials · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Pooled or reviewed reports · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Treated population without a concurrent untreated comparison in this analysis
- Denominator — 6,155 participants
- Window — Median treatment 3.7 years, maximum 13.9 years
- Limits — People and episodes have different denominators. The pooled studies may overlap with other ocrelizumab reports. No link to a specific vaccine test is shown.

[Derfuss 2024](SOURCES.md#39399100) · PMID-39399100 · [PMID 39399100](https://pubmed.ncbi.nlm.nih.gov/39399100/)

Article and tables · Results on serious infections, Figures 2 and 3

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

[Measurement index and dictionary terms](MEASURES.md#ms-serious)

<a id="ms-ig"></a>
### ms-ig · Serious infection requiring emergency care or admission

**The cohort recorded 21 serious infections in 17 people, a rate of 4.65 per 100 person-years.** 95% CI 3.03–7.13 per 100 person-years.

- Single-center chart review · People with multiple sclerosis receiving ocrelizumab in Québec City · Serum and clinical records
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Descriptive follow-up
- Comparison — Descriptive follow-up during ocrelizumab treatment
- Denominator — 266 people aged 19–70 years at first infusion
- Window — January 2017 to August 2021, average follow-up 2.05 years
- Limits — The same person could have more than one infection. A count of events divided by people would overstate the fraction affected. The laboratory subgroup excludes seven participants.

[Nobile 2024](SOURCES.md#38343112) · PMID-38343112 · [PMID 38343112](https://pubmed.ncbi.nlm.nih.gov/38343112/)

Article and tables · Results, Serious infections and Tables 1 and 3

> Catalog note · The article reports 21 infections among 17 people. Table 3 uses 259 patients in its immunoglobulin comparisons and counts 20 events among them. Its printed confidence interval for the low-IgG rate excludes the reported rate itself. That interval is withheld pending clarification.

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

[Measurement index and dictionary terms](MEASURES.md#ms-ig)

<a id="recovery-survival"></a>
### recovery-survival · Survival three months after COVID-19

**751 of 912 recipients were alive at three months (82.3%).** No survival interval extracted.

- European registry cohort · Adults with kidney transplants diagnosed with COVID-19 · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Death or survival · Records, registry or codes · Viral · Course in diagnosed cases · Descriptive follow-up
- Comparison — Whole diagnosed cohort across care settings
- Denominator — 912 kidney transplant recipients
- Window — Diagnosed February 2020 through January 2021, assessed at three months
- Limits — This result includes all disease severities represented in the registry. The subsequent recovery assessments concern survivors.

[Duivenvoorden 2022](SOURCES.md#35320154) · PMID-35320154 · [PMID 35320154](https://pubmed.ncbi.nlm.nih.gov/35320154/)

Article and tables · Results, three-month survival and Figure 3 participant flow

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#recovery-survival)

<a id="recovery-function"></a>
### recovery-function · Return to previous functional status as assessed by physicians

**Physicians judged 83.3% back to previous function. The proportions were 87.9% without hospitalization, 87.0% with ward care and 42.5% after intensive care.** No interval for the differences extracted. The percentages describe survivors with complete assessments.

- European registry cohort · Adults with kidney transplants diagnosed with COVID-19 · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Recovery or persistent effects · Clinical assessment · Viral · Course in diagnosed cases · Within-person change
- Comparison — Survivors compared with their own pre-illness status
- Denominator — 450 assessed among 751 survivors. Graft follow-up included 487, with 449 in both groups.
- Window — Within three months after COVID-19
- Limits — Patient selection for intensive care and for follow-up affects this comparison. Prior physical function, mental health and graft function are distinct outcomes.

[Duivenvoorden 2022](SOURCES.md#35320154) · PMID-35320154 · [PMID 35320154](https://pubmed.ncbi.nlm.nih.gov/35320154/)

Article and tables · Results, functional and mental health status at three months and Figure 3

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#recovery-function)

<a id="recovery-symptoms"></a>
### recovery-symptoms · Ongoing respiratory symptoms

**43/523 (8.2%) vs 4/421 (1.0%) had persistent respiratory symptoms.** P &lt; .001. No interval extracted for this comparison.

- Multicenter clinical comparison · Kidney transplant recipients recovering from COVID-19 and transplant controls in 29 centers · Respiratory symptoms
- Index · Acquired dysfunction · Airway · Recovery or persistent effects · Symptoms or diary · Viral · Course in diagnosed cases · Observational groups
- Comparison — Recipients recovering after COVID-19 vs transplant controls
- Denominator — 523 recipients after COVID-19 and 421 transplant controls. Of 1,006 initial records, 944 met inclusion criteria. Thirteen were excluded for missing third-month outcomes.
- Window — Three-month assessment
- Limits — The comparison concerns survivors of the acute period. The primary mortality result was inconclusive. Persistent symptoms alone cannot establish persistent infection.

[Oto 2022](SOURCES.md#35498893) · PMID-35498893 · [PMID 35498893](https://pubmed.ncbi.nlm.nih.gov/35498893/)

Article and tables · Figure 1, results and Table 2, ongoing respiratory symptoms

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#recovery-symptoms)

<a id="costop-malaria"></a>
### costop-malaria · Clinical malaria episodes with fever and microscopy evidence

**The episode rate ratio was 3.47.** 95% CI 2.74–4.39.

- Randomized prevention follow-up · Ugandan adults with HIV stable on antiretroviral therapy in COSTOP · Clinical assessment and blood microscopy
- Index · Acquired dysfunction · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Parasitic · Assigned prevention or vaccine · Randomized groups
- Comparison — Placebo vs continued cotrimoxazole
- Denominator — 2,180 randomized. 453 episodes in 362 participants.
- Window — Median follow-up 2.5 years
- Limits — Repeat episodes contribute to a rate. The case definition allowed recently reported fever. The trial evaluated prevention, and the intervention could alter episodes independently of measured host markers.

[Kasirye 2016](SOURCES.md#26558729) · COSTOP · [PMID 26558729](https://pubmed.ncbi.nlm.nih.gov/26558729/)

Prior full-text extraction · Methods, clinical malaria and recurrent events, and results. Earlier extraction C2-O1.

Questions · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

[Measurement index and dictionary terms](MEASURES.md#costop-malaria)

<a id="hiv-flu"></a>
### hiv-flu · Laboratory-confirmed influenza illness

**Reported efficacy against confirmed illness was 75.5%.** 95% CI 9.2%–95.6%.

- Randomized vaccine follow-up · Adults living with HIV in the Johannesburg vaccine trial · Symptom visits and respiratory samples
- Index · Acquired dysfunction · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Inactivated influenza vaccine vs saline
- Denominator — 506 randomized. Efficacy population counts absent from abstract.
- Window — Illness visits during the influenza season
- Limits — Surveillance depended on illness visits. The study mixed people with and without prior treatment. The wide interval and eligibility criteria limit generalization.

[Madhi 2011](SOURCES.md#21148531) · NCT00757900 · [PMID 21148531](https://pubmed.ncbi.nlm.nih.gov/21148531/)

Abstract · Abstract, results

Questions · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv)

[Measurement index and dictionary terms](MEASURES.md#hiv-flu)

<a id="rsv-admissions"></a>
### rsv-admissions · Hospital admission for RSV-associated lower respiratory tract infection

**11 of 4,037 (0.3%) versus 60 of 4,021 (1.5%) were admitted. Reported efficacy was 83.2% using incidence rates.** 95% CI 67.8–92.0%. P &lt; .001.

- Randomized clinical follow-up · Infants entering their first RSV season in France, Germany and the UK · Hospital records and respiratory testing
- Index · Passive immunization · Clinical follow-up · Health care use · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Nirsevimab vs standard care
- Denominator — 4,037 versus 4,021 randomized infants in the publication
- Window — First RSV season, 2022–23
- Limits — The estimate accounts for person-time. The registry lists 11 versus 64 admissions and different allocation totals. This record retains the published comparison.

[Drysdale 2023](SOURCES.md#38157500) · NCT05437510 · [PMID 38157500](https://pubmed.ncbi.nlm.nih.gov/38157500/)

Article and tables · Efficacy, primary endpoint and Figure 2, all randomized infants

> Catalog note · The article reports the 2022–23 season, with 8,058 randomized infants. The registry and publication have different totals and event counts. The registry is a second report of the trial, not a replication.

Questions · [Passive antibody in infancy](ATLAS.md#infant-antibody)

[Measurement index and dictionary terms](MEASURES.md#rsv-admissions)

<a id="rsv-surveillance"></a>
### rsv-surveillance · RSV-associated hospital admission in surveillance data

**Estimated effectiveness against RSV-associated hospitalization was 81%. Across all medically attended visits the estimate was 77%.** 95% CI 71%–87% for hospitalization and 69%–83% for any medically attended episode.

- Test-negative surveillance · US infants eligible for the nirsevimab analysis at seven pediatric centers · Hospital records and respiratory testing
- Index · Passive immunization · Clinical follow-up · Health care use · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Observational groups
- Comparison — Receipt vs nonreceipt of nirsevimab among age-eligible infants
- Denominator — Of 5,029 enrolled children, 1,765 entered the same-season nirsevimab analysis. Of these, 860 had a hospital encounter.
- Window — October 2024 through April 2025
- Limits — The 860 hospitalizations include test-positive and test-negative children. Care seeking, testing and eligibility affect this comparison. Maternal vaccination and prior-season analyses used other subsets.

[Moline 2026](SOURCES.md#41428480) · PMID-41428480 · [PMID 41428480](https://pubmed.ncbi.nlm.nih.gov/41428480/)

Article and tables · Results, same-season nirsevimab effectiveness, Table 2 and Figure 1

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/41770556/) · A correction addresses shading and an axis label in figure 2B. The estimate here comes from the abstract.

Questions · [Passive antibody in infancy](ATLAS.md#infant-antibody)

[Measurement index and dictionary terms](MEASURES.md#rsv-surveillance)

<a id="uc-detection"></a>
### uc-detection · Positive C. difficile nucleic acid test regardless of symptoms

**33 vs 8 patients with positive tests. Adjusted hazard ratio 1.40.** 95% CI 0.62–3.19. P = .417.

- Treatment cohort · Patients with ulcerative colitis and a negative baseline C. difficile test · Stool and clinical assessment
- Index · Immunomodulatory therapy · Fecal sample · Detection or carriage · Laboratory detection · Bacterial · Therapy or care strategy · Observational groups
- Comparison — Vedolizumab vs anti-TNF class
- Denominator — 156 vs 58 patients with negative baseline tests, 202 vs 53 person-years
- Window — Therapy initiated November 2020 to October 2024
- Limits — The same cohort supplied the clinical infection comparison. The outcomes can overlap. Treating them as independent groups or counting every positive test as symptomatic disease would misstate the findings.

[Huang 2026](SOURCES.md#42897030) · Huang J 2026 cohort · [PMID 42897030](https://pubmed.ncbi.nlm.nih.gov/42897030/)

Abstract · Abstract, results for nucleic acid positivity, secondary endpoint

Questions · [Intestinal inflammation](ATLAS.md#gut-regulation)

[Measurement index and dictionary terms](MEASURES.md#uc-detection)

<a id="silcaat-events"></a>
### silcaat-events · Opportunistic disease or death in SILCAAT

**110 vs 119 participants reached the endpoint. Hazard ratio 0.91.** 95% CI 0.70–1.18. P = .47.

- Randomized trial · Adults living with HIV in SILCAAT, median baseline CD4 count 202 cells/µL · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Interleukin-2 plus antiretroviral therapy vs antiretroviral therapy alone
- Denominator — 849 vs 846 participants assigned
- Window — Median follow-up 7.6 years
- Limits — Deaths from any cause enter the primary endpoint. The interval permits differences in either direction.

[INSIGHT-ESPRIT 2009](SOURCES.md#19828532) · SILCAAT · [PMID 19828532](https://pubmed.ncbi.nlm.nih.gov/19828532/)

Article and tables · Table 2, primary endpoint, SILCAAT

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration)

[Measurement index and dictionary terms](MEASURES.md#silcaat-events)

<a id="silcaat-illness"></a>
### silcaat-illness · Opportunistic disease alone in SILCAAT

**49 vs 66 participants had a qualifying illness. Hazard ratio 0.73.** 95% CI 0.51–1.06.

- Randomized trial · Adults living with HIV in SILCAAT, median baseline CD4 count 202 cells/µL · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Any infection · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Interleukin-2 plus antiretroviral therapy vs antiretroviral therapy alone
- Denominator — 849 vs 846 participants assigned
- Window — Median follow-up 7.6 years
- Limits — These illnesses already contribute to the composite. They do not form another independent trial.

[INSIGHT-ESPRIT 2009](SOURCES.md#19828532) · SILCAAT · [PMID 19828532](https://pubmed.ncbi.nlm.nih.gov/19828532/)

Article and tables · Table 2 and results for opportunistic disease, SILCAAT

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#silcaat-illness)

<a id="esprit-events"></a>
### esprit-events · Opportunistic disease or death in ESPRIT

**159 vs 165 participants reached the endpoint. Hazard ratio 0.94.** 95% CI 0.75–1.16. P = .55.

- Randomized trial · Adults living with HIV in ESPRIT, median baseline CD4 count 457 cells/µL · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Interleukin-2 plus antiretroviral therapy vs antiretroviral therapy alone
- Denominator — 2,071 vs 2,040 participants assigned
- Window — Median follow-up 7.0 years
- Limits — Deaths from any cause enter the primary endpoint. The interval permits differences in either direction.

[INSIGHT-ESPRIT 2009](SOURCES.md#19828532) · ESPRIT · [PMID 19828532](https://pubmed.ncbi.nlm.nih.gov/19828532/)

Article and tables · Table 2, primary endpoint, ESPRIT

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration)

[Measurement index and dictionary terms](MEASURES.md#esprit-events)

<a id="esprit-illness"></a>
### esprit-illness · Opportunistic disease alone in ESPRIT

**68 vs 63 participants had a qualifying illness. Hazard ratio 1.05.** 95% CI 0.75–1.48.

- Randomized trial · Adults living with HIV in ESPRIT, median baseline CD4 count 457 cells/µL · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Any infection · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Interleukin-2 plus antiretroviral therapy vs antiretroviral therapy alone
- Denominator — 2,071 vs 2,040 participants assigned
- Window — Median follow-up 7.0 years
- Limits — These illnesses already contribute to the composite. They do not form another independent trial.

[INSIGHT-ESPRIT 2009](SOURCES.md#19828532) · ESPRIT · [PMID 19828532](https://pubmed.ncbi.nlm.nih.gov/19828532/)

Article and tables · Table 2 and results for opportunistic disease, ESPRIT

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Measurement index and dictionary terms](MEASURES.md#esprit-illness)

<a id="whim-episodes"></a>
### whim-episodes · Annualized infection rate

**Adjusted means 1.7 vs 4.2 events per year. Rate ratio 0.4.** 95% CI 0.2–0.8. Nominal P = .007.

- Randomized placebo-controlled trial · Adolescents and adults with WHIM syndrome · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Burden or frequency · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Mavorixafor vs placebo
- Denominator — 14 vs 17 assigned
- Window — 52-week randomized period
- Limits — Testing of an earlier endpoint in the prespecified sequence was inconclusive. The nominal P value does not control the full set of comparisons.

[Badolato 2024](SOURCES.md#38643510) · NCT03995108 · [PMID 38643510](https://pubmed.ncbi.nlm.nih.gov/38643510/)

Article and tables · Table 2, annualized infection rate and notes

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

[Measurement index and dictionary terms](MEASURES.md#whim-episodes)

<a id="whim-score"></a>
### whim-score · Total infection score

**Adjusted means 7.4 vs 12.3. Reported difference −4.9.** 95% CI −12.6 to 2.9. Nominal P = .21.

- Randomized placebo-controlled trial · Adolescents and adults with WHIM syndrome · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Mavorixafor vs placebo
- Denominator — 14 vs 17 assigned
- Window — 52-week randomized period
- Limits — The score weights events differently from an episode count. It includes events from the same participants.

[Badolato 2024](SOURCES.md#38643510) · NCT03995108 · [PMID 38643510](https://pubmed.ncbi.nlm.nih.gov/38643510/)

Article and tables · Table 2, total infection score

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

[Measurement index and dictionary terms](MEASURES.md#whim-score)

<a id="tc-febrile"></a>
### tc-febrile · At least one episode of fever with neutropenia

**2/173 (1.2%) vs 119/173 (68.8%) met the study definition.** P &lt; .001. No published contrast interval transcribed.

- Randomized placebo-controlled trial · Women receiving docetaxel and cyclophosphamide for breast cancer in Japan · Blood counts and temperature
- Index · Acquired dysfunction · Clinical follow-up · Indirect indicator · Defined study endpoint · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Pegfilgrastim vs placebo
- Denominator — 173 vs 173 analyzed from 177 vs 174 assigned
- Window — All observed chemotherapy cycles
- Limits — The study required a low count with fever the same or next day. No microbiological confirmation was required. The analysis excluded five assigned patients.

[Kosaka 2015](SOURCES.md#25576433) · KOSAKA-TC · [PMID 25576433](https://pubmed.ncbi.nlm.nih.gov/25576433/)

Article and tables · Methods, case definition, and Table 2, full analysis set

Questions · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery)

[Measurement index and dictionary terms](MEASURES.md#tc-febrile)

<a id="tc-admit"></a>
### tc-admit · Admission associated with febrile neutropenia

**0/173 vs 12/173 (6.9%) required hospitalization for the syndrome.** P &lt; .001. A zero count does not imply zero underlying risk.

- Randomized placebo-controlled trial · Women receiving docetaxel and cyclophosphamide for breast cancer in Japan · Hospital records
- Index · Acquired dysfunction · Clinical follow-up · Health care use · Records, registry or codes · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Pegfilgrastim vs placebo
- Denominator — 173 vs 173 analyzed from 177 vs 174 assigned
- Window — All observed chemotherapy cycles
- Limits — Admission depends on local practice and illness severity. These people were included in the previous endpoint.

[Kosaka 2015](SOURCES.md#25576433) · KOSAKA-TC · [PMID 25576433](https://pubmed.ncbi.nlm.nih.gov/25576433/)

Article and tables · Table 2, hospitalizations

Questions · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery)

[Measurement index and dictionary terms](MEASURES.md#tc-admit)

<a id="scid-survival"></a>
### scid-survival · Survival according to infection status at transplantation

**Two-year survival was 95% vs 81%.** 95% CIs 84%–98% vs 64%–90%, P = .009.

- Prospective clinical cohort · Children with severe combined immunodeficiency receiving allogeneic transplantation · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Death or survival · Defined study endpoint · Broad infection grouping · Care after immune reconstitution · Observational groups
- Comparison — Free of infection vs active infection at transplantation
- Denominator — 100 recipients overall. Table 2 lists 37 with active infection among 98 after its specified exclusion. This count is separate from the survival analysis.
- Window — Two years from transplantation
- Limits — Active infection at transplantation differs from any history of infection. The later one-year cell count cannot explain earlier deaths. Treatment and illness severity can both affect recovery.

[Heimall 2017](SOURCES.md#29021228) · NCT01186913 · [PMID 29021228](https://pubmed.ncbi.nlm.nih.gov/29021228/)

Article and tables · Results, Table 2 with exclusion footnote and Figure 2A

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution)

[Measurement index and dictionary terms](MEASURES.md#scid-survival)

<a id="gut-bloodstream"></a>
### gut-bloodstream · Bacteremia during fever after conditioning

**Ten of the 20 febrile participants had bacteremia. Mean citrulline was lower in the group with bacteremia.** No contrast interval reported in the abstract.

- Longitudinal treatment cohort · People receiving conditioning for an autologous blood stem cell transplant · Clinical records, blood culture and plasma
- Index · Acquired dysfunction · Blood or serum · Symptomatic illness · Clinical and laboratory criteria · Bacterial · Therapy or care strategy · Descriptive follow-up
- Comparison — Febrile participants with vs without bacteremia
- Denominator — 20 with fever among 29 participants
- Window — During the treatment admission, near fever onset
- Limits — The marker was compared around fever. The blood result does not establish that the infection originated in the intestine or that injury preceded the event.

[Herbers 2008](SOURCES.md#18587437) · HERBERS-2008 · [PMID 18587437](https://pubmed.ncbi.nlm.nih.gov/18587437/)

Abstract · Abstract, fever and bacteremia comparison

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury)

[Measurement index and dictionary terms](MEASURES.md#gut-bloodstream)

<a id="bsi-class"></a>
### bsi-class · Laboratory-confirmed bloodstream infection by episode

**268/626 episodes (42.8%) had laboratory-confirmed infection. The mucosal injury category accounted for 179/626 (28.6%).** Descriptive result. No interval was extracted.

- Retrospective cohort · People receiving intensive hematology treatment or transplant conditioning · Blood and clinical records
- Index · Acquired dysfunction · Blood or serum · New event · Laboratory detection · No organism assigned · Therapy or care strategy · Observational groups
- Comparison — Episodes classified by treatment regimen
- Denominator — 626 central venous catheter episodes
- Window — During treatment-associated catheter episodes
- Limits — Catheter episodes can recur in one person. The infection classifications may overlap. Their names are surveillance categories and do not prove anatomical origin.

[de Mooij 2022](SOURCES.md#35661156) · DE-MOOIJ-2022 · [PMID 35661156](https://pubmed.ncbi.nlm.nih.gov/35661156/)

Abstract · Abstract, results

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury) · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#bsi-class)

<a id="child-all-infections"></a>
### child-all-infections · Children with treatment-emergent infections of any type

**35 vs 40 children had at least one infection. Exposure-adjusted rate ratio 0.75.** 95% CI 0.48–1.19. P = .223.

- Randomized treatment follow-up · Children aged six months to five years with moderate or severe atopic dermatitis · Clinical assessment
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Dupilumab vs placebo, both with topical corticosteroid therapy
- Denominator — 83 vs 79 children
- Window — 16 weeks
- Limits — The adjusted rate uses time to the first qualifying event. A crude fraction and a rate have different denominators.

[Paller 2024](SOURCES.md#38267692) · NCT03346434-B · [PMID 38267692](https://pubmed.ncbi.nlm.nih.gov/38267692/)

Article and tables · Table 1, total infections, treatment order reversed for consistency

Questions · [Carriage and clinical disease](ATLAS.md#skin-carriage)

[Measurement index and dictionary terms](MEASURES.md#child-all-infections)

<a id="child-skin-infections"></a>
### child-skin-infections · Children with a non-herpetic skin infection

**10 vs 19 children had at least one event. Exposure-adjusted rate ratio 0.46.** 95% CI 0.21–0.99. P = .047.

- Randomized treatment follow-up · Children aged six months to five years with moderate or severe atopic dermatitis · Skin and clinical assessment
- Index · Immunomodulatory therapy · Skin · Any infection · Adjudicated outcome · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Dupilumab vs placebo, both with topical corticosteroid therapy
- Denominator — 83 vs 79 children
- Window — 16 weeks
- Limits — This is one of several infection categories and is contained within total infections. It does not distinguish organisms on the skin at baseline.

[Paller 2024](SOURCES.md#38267692) · NCT03346434-B · [PMID 38267692](https://pubmed.ncbi.nlm.nih.gov/38267692/)

Article and tables · Table 1, adjudicated skin infections excluding herpes infections

Questions · [Carriage and clinical disease](ATLAS.md#skin-carriage)

[Measurement index and dictionary terms](MEASURES.md#child-skin-infections)

<a id="community-followup"></a>
### community-followup · Subsequent PCR detection by baseline mucosal IgA

**Reported relative risk 0.35.** 97.5% CI 0.11–0.91.

- Prospective surveillance after vaccination · Healthcare workers after three vaccine doses in the Swedish COMMUNITY cohort · Mucosal samples
- Index · Vaccinated cohort · Airway · Detection or carriage · Laboratory detection · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Upper quarter of baseline mucosal IgA vs the remainder
- Denominator — 338 participants
- Window — Four weeks after the enrollment sample
- Limits — The threshold was a cohort percentile. Prior infection, exposure and sampling can affect the association. This is a test outcome, distinct from symptomatic disease.

[Havervall 2022](SOURCES.md#36103621) · COMMUNITY-2022 · [PMID 36103621](https://pubmed.ncbi.nlm.nih.gov/36103621/)

Article and tables · Figure 1C and accompanying text

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies)

[Measurement index and dictionary terms](MEASURES.md#community-followup)

<a id="community-serum"></a>
### community-serum · PCR detection by baseline serum IgG

**60 of the 347 became positive. Adjusted relative risk 0.35.** 95% CI 0.14–0.71.

- Prospective surveillance after vaccination · Healthcare workers after three vaccine doses in the same Swedish screening program · Serum and respiratory testing
- Index · Vaccinated cohort · Blood with paired assessment · Detection or carriage · Laboratory detection · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Upper quarter of baseline serum IgG vs lower levels
- Denominator — 347 negative at entry from 368 enrolled. Upper quarter 87, remaining group 260.
- Window — Four weeks of screening, early 2022
- Limits — This serum analysis and the mucosal report share the screening program and use different denominators. The same point estimate does not make them independent confirmations.

[Marking 2023](SOURCES.md#36949041) · COMMUNITY-2022 · [PMID 36949041](https://pubmed.ncbi.nlm.nih.gov/36949041/)

Article and tables · Figure 1, flow of participants and Figure 3D, serum IgG comparison

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies)

[Measurement index and dictionary terms](MEASURES.md#community-serum)

<a id="sepsis-secondary"></a>
### sepsis-secondary · Physician-diagnosed infection requiring a new antibiotic course lasting at least five days

**22 of 83 (26.5%) developed a secondary infection. The lung was the recorded site for 9.** Median time to onset 9.4 days, IQR 5.5–19.0.

- Prospective observational cohort with serial blood sampling · Adults with severe sepsis in intensive care · Multiple clinical sites
- Index · Acquired dysfunction · Clinical follow-up · New event · Clinical assessment · Broad infection grouping · New event after illness · Descriptive follow-up
- Comparison — People meeting the definition within the cohort
- Denominator — 83 patients under observation
- Window — Days 3–30 after sepsis diagnosis
- Limits — Treatment and documentation contribute to the definition. Clinical follow-up includes people missing one of the early tests.

[Drewry 2016](SOURCES.md#27760554) · DREWRY-SEPSIS · [PMID 27760554](https://pubmed.ncbi.nlm.nih.gov/27760554/)

Article and tables · Methods, secondary outcome, and Results before Table 3

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Monocyte class II expression](ATLAS.md#monocyte-expression)

[Measurement index and dictionary terms](MEASURES.md#sepsis-secondary)

<a id="icu-secondary"></a>
### icu-secondary · Acquisition of an infection during intensive care

**10 of 73 patients developed an ICU-acquired infection. Median onset was 10 days after admission.** Onset IQR 8–13 days among cases. Median ICU stay was 22 days for cases and 3 days for the other patients.

- Prospective cohort with an ex vivo test · Consecutive intensive care patients with evidence of systemic inflammation and matched healthy controls · Any clinical site
- Index · Acquired dysfunction · Clinical follow-up · New event · Clinical assessment · Broad infection grouping · New event after illness · Descriptive follow-up
- Comparison — Occurrence within the patient group
- Denominator — 73 adults including 47 admitted with sepsis and 26 with noninfectious conditions
- Window — New infection more than 48 hours after ICU admission, during the ICU stay
- Limits — Longer stays allow more time to detect an event. A comparison of early measurements between these groups does not account for exposure time.

[van Vught 2015](SOURCES.md#25895151) · VAN-VUGHT-ICU · [PMID 25895151](https://pubmed.ncbi.nlm.nih.gov/25895151/)

Article and tables · Author thesis, chapter 4, Patients and ICU-acquired infections, Table 1

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness)

[Measurement index and dictionary terms](MEASURES.md#icu-secondary)

<a id="resection-pneumonia"></a>
### resection-pneumonia · New radiographic infiltrates together with at least two ancillary clinical, laboratory or culture findings

**14 of 40 (35%) met the study definition.** Descriptive result. No interval was extracted.

- Prospective perioperative study with prespecified pneumonia criteria · Adults undergoing elective lung resection · Lung
- Index · Disease cohort · Lung · New event · Defined study endpoint · Syndrome without specified cause · New event after illness · Descriptive follow-up
- Comparison — Cases within the surgical cohort
- Denominator — 40 operated patients
- Window — Chest imaging at 72 hours
- Limits — A positive culture was optional. Postoperative changes could also produce some of the findings.

[Jones 2014](SOURCES.md#25478189) · JONES-RESECTION · [PMID 25478189](https://pubmed.ncbi.nlm.nih.gov/25478189/)

Article and tables · Methods, definition of postoperative pneumonia, and Results preceding Table 4

Questions · [Responses after tissue injury](ATLAS.md#surgery-response)

[Measurement index and dictionary terms](MEASURES.md#resection-pneumonia)

<a id="gout-infection"></a>
### gout-infection · Participants with at least one infectious adverse event

**58/323 (18.0%) versus 13/108 (12.0%). Upper respiratory tract infections occurred in 12/323 and 4/108 (both 3.7%).** Descriptive result. No interval was extracted.

- Double-blind randomized trial · Adults with gout starting allopurinol at 75 centers in 16 countries · Multiple sites
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized regimens or strategies
- Comparison — All canakinumab groups combined versus colchicine
- Denominator — 431 treated participants in the safety set
- Window — 24 weeks
- Limits — The broad event category pools doses and diagnoses. Small counts and an active comparator limit safety inference.

[Schlesinger 2011](SOURCES.md#21540198) · NCT00819585 · [PMID 21540198](https://pubmed.ncbi.nlm.nih.gov/21540198/)

Article and tables · Safety results and Table 3

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Measurement index and dictionary terms](MEASURES.md#gout-infection)

<a id="fmf-infections"></a>
### fmf-infections · Infections and serious infections during active treatment

**173.3 infections and 6.6 serious infections per 100 patient-years** No interval shown for either exposure rate.

- Safety follow-up in a randomized trial with subsequent treatment changes · Participants with genetically confirmed colchicine-resistant familial Mediterranean fever · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Composite or mixed endpoints · Trial adverse event · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Events during canakinumab exposure
- Denominator — 45.6 patient-years of active treatment. 79 infections, 3 serious.
- Window — Trial epochs 2 and 3 combined
- Limits — A person can contribute several events. The placebo columns cover only the first randomized period. They cannot serve as the comparator for this cumulative rate.

[De Benedetti 2018](SOURCES.md#29768139) · NCT02059291 · [PMID 29768139](https://pubmed.ncbi.nlm.nih.gov/29768139/)

Article and tables · Table 2, cumulative canakinumab columns, infection rows

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#fmf-infections)

<a id="mkd-infections"></a>
### mkd-infections · Infections and serious infections during active treatment

**313.5 infections and 13.7 serious infections per 100 patient-years** No interval shown for either exposure rate.

- Safety follow-up in a randomized trial with subsequent treatment changes · Participants with genetically confirmed mevalonate kinase deficiency · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Composite or mixed endpoints · Trial adverse event · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Events during canakinumab exposure
- Denominator — 51.0 patient-years of active treatment. 160 infections, 7 serious.
- Window — Trial epochs 2 and 3 combined
- Limits — A person can contribute several events. The placebo columns cover only the first randomized period. They cannot serve as the comparator for this cumulative rate.

[De Benedetti 2018](SOURCES.md#29768139) · NCT02059291 · [PMID 29768139](https://pubmed.ncbi.nlm.nih.gov/29768139/)

Article and tables · Table 2, cumulative canakinumab columns, infection rows

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#mkd-infections)

<a id="traps-infections"></a>
### traps-infections · Infections and serious infections during active treatment

**148.0 infections and 0.0 serious infections per 100 patient-years** No interval shown for either exposure rate.

- Safety follow-up in a randomized trial with subsequent treatment changes · Participants with genetically confirmed TNF receptor-associated periodic syndrome · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Composite or mixed endpoints · Trial adverse event · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Events during canakinumab exposure
- Denominator — 39.2 patient-years of active treatment. 58 infections, 0 serious.
- Window — Trial epochs 2 and 3 combined
- Limits — A person can contribute several events. The placebo columns cover only the first randomized period. They cannot serve as the comparator for this cumulative rate. Zero serious events still allows a nonzero underlying rate.

[De Benedetti 2018](SOURCES.md#29768139) · NCT02059291 · [PMID 29768139](https://pubmed.ncbi.nlm.nih.gov/29768139/)

Article and tables · Table 2, cumulative canakinumab columns, infection rows

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#traps-infections)

<a id="fmf-extension-infection"></a>
### fmf-extension-infection · Investigator-reported serious infection events

**6 serious infections across 79.4 patient-years. Investigators reported no opportunistic infections.** Descriptive result. No interval was extracted.

- Open-label extension · Participants with colchicine-resistant familial Mediterranean fever continuing in CLUSTER · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Within the continuing cohort
- Denominator — 60 participants and 28,994 patient-days of exposure
- Window — 72-week extension following week 40
- Limits — The count refers to events. The same trial contributed the initial safety analysis, and there was no concurrent placebo comparison here.

[Ozen 2020](SOURCES.md#32571870) · NCT02059291 · [PMID 32571870](https://pubmed.ncbi.nlm.nih.gov/32571870/)

Article and tables · Table 2 and safety narrative

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

[Measurement index and dictionary terms](MEASURES.md#fmf-extension-infection)

<a id="lad-pneumonia"></a>
### lad-pneumonia · Recurrent or unresolved pneumonia

**41% of the children had a history of recurrent or unresolved pneumonia.** Descriptive result. No interval was extracted.

- Pediatric referral series · Egyptian children with type I leukocyte adhesion deficiency · Lung
- Index · Inborn disorder · Lung · Recurrence or reinfection · Recorded clinical history · Syndrome without specified cause · Clinical history or selected cases · Selected cases
- Comparison — Frequency of a syndrome within the referred cohort
- Denominator — 34 children
- Window — Clinical history among those assessed in 2009–2023
- Limits — The combined category cannot separate new episodes from continuing illness or specify an organism.

[Saad 2024](SOURCES.md#38578558) · PMID-38578558 · [PMID 38578558](https://pubmed.ncbi.nlm.nih.gov/38578558/)

Article and tables · Clinical findings preceding Table 1

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#lad-pneumonia)

<a id="lad-india-skin"></a>
### lad-india-skin · Patients recorded with skin infections

**55/106 (52%), 4/11 (36%) and 7/10 (70%) across groups** Descriptive result. No interval was extracted.

- Retrospective multicenter clinical series · People with type I leukocyte adhesion deficiency referred to centers in India · Skin
- Index · Inborn disorder · Skin · Clinical history · Records, registry or codes · Syndrome without specified cause · Clinical history or selected cases · Descriptive follow-up
- Comparison — Groups ordered by increasing neutrophil CD18 expression
- Denominator — 106, 11 and 10 patients across the three type I groups. Five patients with type III are excluded here.
- Window — Records from 1990–2020
- Limits — The higher-expression group is small. Age at referral and time available to develop skin disease differed. A proportion among referrals cannot estimate population incidence.

[Kambli 2020](SOURCES.md#33391282) · PMID-33391282 · [PMID 33391282](https://pubmed.ncbi.nlm.nih.gov/33391282/)

Article and tables · Methods, classification, and Table 1, skin infections

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#lad-india-skin)

<a id="lad-india-chest"></a>
### lad-india-chest · Lower respiratory tract infection

**43/106 (41%), 5/11 (45%) and 3/10 (30%) across groups** Descriptive result. No interval was extracted.

- Retrospective multicenter clinical series · People with type I leukocyte adhesion deficiency referred to centers in India · Lower respiratory tract
- Index · Inborn disorder · Lung · Clinical history · Records, registry or codes · Syndrome without specified cause · Clinical history or selected cases · Descriptive follow-up
- Comparison — Groups ordered by increasing neutrophil CD18 expression
- Denominator — 106, 11 and 10 patients across the three type I groups. Five patients with type III are excluded here.
- Window — Records from 1990–2020
- Limits — This category is broader than recurrent or unresolved pneumonia. The same person can appear under more than one clinical site.

[Kambli 2020](SOURCES.md#33391282) · PMID-33391282 · [PMID 33391282](https://pubmed.ncbi.nlm.nih.gov/33391282/)

Article and tables · Table 1, LRTI

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#lad-india-chest)

<a id="lupus-adjustment"></a>
### lupus-adjustment · First admission for serious infection

**Crude hazard ratio 4.08, declining to 2.13 after demographics, illness and care history, then 1.88 after prior medication use was included.** 95% CIs 3.65–4.58, 1.85–2.46 and 1.58–2.23 respectively.

- National register cohort · Newly diagnosed lupus in Sweden and general population comparators · Hospital admissions
- Index · Disease cohort · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Disease cohort under follow-up · Observational groups
- Comparison — Incident lupus versus population comparators with sequential covariate adjustment
- Denominator — 2,378 people with lupus and 11,774 comparators
- Window — Median follow-up 6.2 versus 6.5 years
- Limits — Adjustment for earlier treatment and prior illness changes the question. The attenuation cannot establish the fraction of risk attributable to medication.

[Simard 2021](SOURCES.md#34526357) · PMID-34526357 · [PMID 34526357](https://pubmed.ncbi.nlm.nih.gov/34526357/)

Article and tables · Table 2, crude and models 2 and 3

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response)

[Measurement index and dictionary terms](MEASURES.md#lupus-adjustment)

<a id="informs-all"></a>
### informs-all · All reported infection events

**53.6 versus 51.9 events per 100 patient-years** Descriptive rates in the continuous dose comparison. No equivalence margin specified.

- INFORMS randomized trial, secondary safety analysis of continuous dose and placebo groups · People with primary progressive multiple sclerosis at 148 centers in 18 countries · All reported sites
- Index · Immunomodulatory therapy · Clinical follow-up · Burden or frequency · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Fingolimod versus placebo
- Denominator — 908.1 and 1,423.5 patient-years in 336 and 487 participants
- Window — Median follow-up 3.1 versus 3.2 years
- Limits — Sustained very low counts led to interruptions. Exposure and ascertainment can differ over follow-up.

[Fox 2019](SOURCES.md#31511330) · NCT00731692 · [PMID 31511330](https://pubmed.ncbi.nlm.nih.gov/31511330/)

Article and tables · Figure 3 and accompanying results

> Catalog note · The registry title describes an extension. This report identifies the same registration for INFORMS and provides the randomized core comparison. Keep its core and extension results separate.

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

[Measurement index and dictionary terms](MEASURES.md#informs-all)

<a id="informs-respiratory"></a>
### informs-respiratory · Respiratory infections during follow-up

**16.4 versus 18.1 events per 100 patient-years** Descriptive result. No interval was extracted.

- INFORMS randomized trial, secondary safety analysis of continuous dose and placebo groups · People with primary progressive multiple sclerosis at 148 centers in 18 countries · Respiratory tract
- Index · Immunomodulatory therapy · Airway · Burden or frequency · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Fingolimod versus placebo
- Denominator — 908.1 and 1,423.5 patient-years
- Window — Median follow-up 3.1 versus 3.2 years
- Limits — This subset of the all-infection endpoint may include multiple events in one person. Rates do not represent the percentage affected.

[Fox 2019](SOURCES.md#31511330) · NCT00731692 · [PMID 31511330](https://pubmed.ncbi.nlm.nih.gov/31511330/)

Article and tables · Figure 3 and accompanying results

> Catalog note · The registry title describes an extension. This report identifies the same registration for INFORMS and provides the randomized core comparison. Keep its core and extension results separate.

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

[Measurement index and dictionary terms](MEASURES.md#informs-respiratory)

<a id="informs-steroids"></a>
### informs-steroids · Odds of reported infection by systemic corticosteroid use

**Odds ratio 1.76** 95% CI 1.22–2.53. P = 0.0024.

- INFORMS randomized trial, secondary safety analysis of continuous dose and placebo groups · People with primary progressive multiple sclerosis at 148 centers in 18 countries · All reported sites
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Observational groups
- Comparison — With versus without systemic corticosteroids, adjusting for assigned treatment
- Denominator — 823 in the two primary comparison groups. Complete model size unspecified here.
- Window — During trial follow-up
- Limits — Steroid use was not randomized. Indication, timing and other treatment differences may account for the association.

[Fox 2019](SOURCES.md#31511330) · NCT00731692 · [PMID 31511330](https://pubmed.ncbi.nlm.nih.gov/31511330/)

Article and tables · Results, logistic regression after Figure 3

> Catalog note · The registry title describes an extension. This report identifies the same registration for INFORMS and provides the randomized core comparison. Keep its core and extension results separate.

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

[Measurement index and dictionary terms](MEASURES.md#informs-steroids)

<a id="fingolimod-synthesis"></a>
### fingolimod-synthesis · Relative risk of infection across randomized trials

**Pooled risk ratio 1.16 for any infection and 1.49 for serious infection.** 95% CI 1.07–1.27 and 1.06–2.10. I² 81% and 0%, respectively.

- Published meta-analysis with trials overlapping the primary sources · People with multiple sclerosis across 12 randomized trials · All reported sites
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Pooled or reviewed reports · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Fingolimod versus placebo or active comparators
- Denominator — 12 trials. The results section lists 8,308 for this outcome and 8,448 enrolled overall.
- Window — Trial-specific follow-up
- Limits — The paper includes INFORMS and other trials, different exposure groups and active comparators. Infection totals differ between the enrollment description and outcome section. Do not add these counts to the trial.

[Zhao 2021](SOURCES.md#33763062) · SYNTHESIS-FINGOLIMOD-2021 · [PMID 33763062](https://pubmed.ncbi.nlm.nih.gov/33763062/)

Article and tables · Table 1 and Figure 2, overall and serious infections

> Source note · Includes the INFORMS trial. Participant totals differ between enrollment and the infection analysis. See the observation for scope.

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

[Measurement index and dictionary terms](MEASURES.md#fingolimod-synthesis)

<a id="skin-series-infection"></a>
### skin-series-infection · Serious infectious complications during observation

**One probable pneumonia death was described two months after starting therapy. Investigators reported no evidence of CMV reactivation.** Descriptive result. No interval was extracted.

- Treated case series with paired tissue assessments · Patients with refractory leukemic cutaneous T-cell lymphoma · Respiratory disease and clinical surveillance
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Recorded clinical history · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Events described in the treated group
- Denominator — 18 patients in the treatment series
- Window — Treatment and subsequent observation, without a common surveillance duration
- Limits — This patient had substantial prior lung disease. Participants received prophylaxis, and observation was neither randomized nor designed to measure protection by residual skin cells.

[Clark 2012](SOURCES.md#22261031) · CLARK-CTCL · [PMID 22261031](https://pubmed.ncbi.nlm.nih.gov/22261031/)

Article and figures · Clinical response and infections surrounding Table I

Questions · [Persistence in skin](ATLAS.md#resident-cells)

[Measurement index and dictionary terms](MEASURES.md#skin-series-infection)

<a id="celiac-register"></a>
### celiac-register · Infection coded during hospital-based care

**35.5 versus 25.7 per 1,000 person-years. Adjusted hazard ratio 1.29.** 95% CI 1.25–1.33. Admission-only adjusted hazard ratio 1.23 (95% CI 1.17–1.29).

- Nationwide matched register cohort · People with biopsy-defined celiac disease and population comparators in Sweden · Hospital inpatient and outpatient care
- Index · Disease cohort · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Disease cohort under follow-up · Observational groups
- Comparison — Celiac disease versus population comparators
- Denominator — 20,088 individuals with celiac disease and 80,152 comparators. 173,695 and 743,260 person-years.
- Window — Diagnoses from 2002–2017, follow-up through 2019
- Limits — Outpatient diagnoses contribute to the primary outcome. The national pathology and patient registers overlap the sampling frame of the earlier biopsy study.

[Röckert Tjernberg 2022](SOURCES.md#35973180) · SWEDEN-CELIAC-ESPRESSO · [PMID 35973180](https://pubmed.ncbi.nlm.nih.gov/35973180/)

Abstract · Abstract, methods and results

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#celiac-register)

<a id="celiac-healing"></a>
### celiac-healing · Recorded infection after the follow-up biopsy

**Infections were recorded in 24% vs 19%. The adjusted hazard ratio was 0.99. The two tables give 619 vs 597 events.** 95% CI 0.88–1.11, P = .85.

- Nationwide biopsy and register cohort · People with celiac disease, a repeat biopsy and no recorded infection before it, Sweden · Small intestine and patient register
- Index · Disease cohort · Clinical follow-up · New event · Records, registry or codes · Broad infection grouping · Earlier immune marker · Marker-defined groups
- Comparison — Persistent villous atrophy versus mucosal healing on repeat biopsy
- Denominator — 5,598 people without earlier registered infection, 45% with persistent atrophy.
- Window — Median follow-up 11.2 years with persistent atrophy and 7.9 years after healing
- Limits — The healing group count differs in the text (579). Median follow-up was longer with atrophy. Restriction to repeat biopsy and no earlier recorded infection selects a subgroup.

[Emilsson 2018](SOURCES.md#29435314) · SWEDEN-CELIAC-REBIOPSY · [PMID 29435314](https://pubmed.ncbi.nlm.nih.gov/29435314/)

Article and tables · Results, patient characteristics and risk by follow-up biopsy, Tables 1–2

> Source note · The narrative gives 579 infections after mucosal healing. Tables 1 and 2 give 597, consistent with the three follow-up strata in Table 2 (81, 230 and 286). The adjusted estimate is reported as published. No new rate was calculated from these counts.

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#celiac-healing)

<a id="mhc-initial"></a>
### mhc-initial · Pneumonia as an initial manifestation

**19/22 (86%) presented with pneumonia.** Descriptive result. No interval was extracted.

- Retrospective cohort from 19 unrelated families · Patients with class II deficiency diagnosed in a single center in Türkiye · Respiratory tract
- Index · Inborn disorder · Lung · Clinical history · Records, registry or codes · Syndrome without specified cause · Clinical history or selected cases · Descriptive follow-up
- Comparison — Frequency at presentation
- Denominator — 22 patients
- Window — Diagnosed from 2000–2019 with records through 2025
- Limits — The center may also have contributed to a national multicenter report. Do not sum the series. Presenting illness is a different outcome from post-transplant surveillance.

[Haskologlu 2026](SOURCES.md#42099591) · HASKOGLU-MHCII · [PMID 42099591](https://pubmed.ncbi.nlm.nih.gov/42099591/)

Article and tables · Table 1 and paragraph on initial manifestations

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-initial)

<a id="mhc-post-cmv"></a>
### mhc-post-cmv · CMV in blood after transplantation, by prior infection history

**7/10 had CMV viremia, including 5 reactivations and 2 primary infections. One patient with a prior history developed retinitis.** Descriptive result. No interval was extracted.

- Retrospective cohort from 19 unrelated families · Patients with class II deficiency diagnosed in a single center in Türkiye · Blood and ophthalmic clinical follow-up
- Index · Inborn disorder · Blood or serum · Detection or carriage · Laboratory detection · Viral · Care after immune reconstitution · Descriptive follow-up
- Comparison — Detection during post-transplant surveillance
- Denominator — 10 recipients transplanted at the center
- Window — Follow-up after transplantation
- Limits — The report does not align every event with the date of HLA-DR recovery. Viremia and disease in an organ require different evidence.

[Haskologlu 2026](SOURCES.md#42099591) · HASKOGLU-MHCII · [PMID 42099591](https://pubmed.ncbi.nlm.nih.gov/42099591/)

Article and tables · Table 4 and postoperative infection narrative

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-post-cmv)

<a id="mhc-survivors"></a>
### mhc-survivors · Significant infections at survivor follow-up

**The authors reported no significant infections among survivors.** No contrast interval reported in the abstract.

- Single-center historical transplant cohort · Children with class II deficiency receiving a first transplant in Newcastle, UK · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Broad infection grouping · Care after immune reconstitution · Selected cases
- Comparison — Within transplant survivors
- Denominator — Survivors of 25 first transplants. The abstract does not give a separate denominator for infection surveillance.
- Window — Transplants from 1995–2018, median follow-up 2.9 years
- Limits — This describes a selected later population. An absence at survivor review does not imply absence of infections during engraftment or among those who died.

[Lum 2020](SOURCES.md#31932845) · LUM-MHCII · [PMID 31932845](https://pubmed.ncbi.nlm.nih.gov/31932845/)

Abstract · Abstract, survivor follow-up

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-survivors)

<a id="grid-acquisition"></a>
### grid-acquisition · People with at least one ICU-acquired infection

**11% versus 11%** P = 1.000. No effect interval in the excerpt.

- Multicenter randomized double-blind trial stopped before recruitment target · Adults with severe sepsis or septic shock and low monocyte HLA-DR on day three · Intensive care
- Index · Immunomodulatory therapy · Clinical follow-up · New event · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — GM-CSF versus placebo
- Denominator — 54 assigned GM-CSF and 44 placebo across a trial conducted in 22 intensive care units.
- Window — At day 28 or intensive care discharge
- Limits — Recruitment reached about one fifth of the intended sample. Equal rounded percentages leave considerable uncertainty about the effect.

[Vacheron 2023](SOURCES.md#37267804) · GRID · [PMID 37267804](https://pubmed.ncbi.nlm.nih.gov/37267804/)

Article results and abstract · Results excerpt, Patients included, and Discussion. Percentages from the abstract.

Questions · [Monocyte class II expression](ATLAS.md#monocyte-expression)

[Measurement index and dictionary terms](MEASURES.md#grid-acquisition)

<a id="abatacept-admissions"></a>
### abatacept-admissions · First infection-related hospitalization during treatment

**36.7 versus 47.4 per 1,000 person-years. Hazard ratio 0.78.** 95% CI for the hazard ratio 0.64–0.95.

- Propensity-matched active-comparator cohort · US adults with rheumatoid arthritis initiating a biologic in a commercial claims database · Inpatient principal diagnosis
- Index · Immunomodulatory therapy · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Observational groups
- Comparison — Abatacept versus TNF inhibitor initiation
- Denominator — 11,248 matched pairs
- Window — 2006–2015, mean on-treatment follow-up 0.46 versus 0.41 years
- Limits — The estimate moved toward one with more permissive treatment-gap rules. Prior drug exposure and disease severity can differ even after matching.

[Chen 2020](SOURCES.md#30570833) · CHEN-MARKETSCAN · [PMID 30570833](https://pubmed.ncbi.nlm.nih.gov/30570833/)

Article and tables · Table 3, primary as-treated analysis

Questions · [Costimulation and downstream response](ATLAS.md#costimulation) · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

[Measurement index and dictionary terms](MEASURES.md#abatacept-admissions)

<a id="abatacept-comparators"></a>
### abatacept-comparators · Hospitalized infection by individual comparison drug

**Hazard ratios 0.63 versus infliximab, 0.78 versus adalimumab and 1.19 versus etanercept.** Respective 95% CIs 0.47–0.85, 0.57–1.06 and 0.92–1.53.

- Propensity-matched active-comparator cohort · US adults with rheumatoid arthritis initiating a biologic in a commercial claims database · Inpatient principal diagnosis
- Index · Immunomodulatory therapy · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Observational groups
- Comparison — Abatacept versus each of three TNF inhibitors
- Denominator — Three separately matched samples within the same claims study
- Window — On treatment in the 2006–2015 database
- Limits — The individual drug matches draw from a common database. Uncertainty intervals overlap and no randomized ranking is available.

[Chen 2020](SOURCES.md#30570833) · CHEN-MARKETSCAN · [PMID 30570833](https://pubmed.ncbi.nlm.nih.gov/30570833/)

Article and tables · Table 4, matched sensitivity comparisons

Questions · [Costimulation and downstream response](ATLAS.md#costimulation) · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

[Measurement index and dictionary terms](MEASURES.md#abatacept-comparators)

<a id="cd40-history"></a>
### cd40-history · Presenting respiratory infection and severe infection history

**17/40 presented with sinopulmonary infection, life-threatening in 10 of those 17. Across the recorded history 17/40 had 23 life-threatening infection episodes.** Descriptive counts. The follow-up window differs from the presentation window.

- Clinical and immunologic case series · People with genetically confirmed CD40 ligand deficiency in mainland China · Respiratory and other clinical sites
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Broad infection grouping · Clinical history or selected cases · Descriptive follow-up
- Comparison — Phenotypes within a diagnosed series
- Denominator — 40 genetically diagnosed patients
- Window — Presentation and subsequent recorded clinical history
- Limits — Initial presentation, number of people ever affected and total episodes answer three different questions. These counts cannot be added.

[Du 2019](SOURCES.md#31179555) · PMID-31179555 · [PMID 31179555](https://pubmed.ncbi.nlm.nih.gov/31179555/)

Article and tables · Tables 1–2 and Figure 2, presentation and later episodes

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#cd40-history)

<a id="xhigm-pneumocystis"></a>
### xhigm-pneumocystis · Pneumocystis as a presenting feature

**61 patients among 176 in the cohort had this presenting feature.** The article places 43% alongside 61/176. That percentage is incompatible with the full denominator.

- Multicenter retrospective natural history study · People in an international X-linked hyper-IgM cohort with and without transplantation · Clinical presentation
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Fungal · Clinical history or selected cases · Descriptive follow-up
- Comparison — Events within a referred population
- Denominator — 176 patients, 135 with a molecular diagnosis
- Window — Diagnoses between 1964 and 2013
- Limits — The percentage may refer to people with a documented infection. Retain the reported count and overall cohort size without assigning that percentage to the full cohort.

[de la Morena 2017](SOURCES.md#27697500) · XHIGM-176 · [PMID 27697500](https://pubmed.ncbi.nlm.nih.gov/27697500/)

Article and tables · Results, organ involvement at diagnosis

> Source note · The published count of 61 in 176 and adjacent percentage of 43% use inconsistent denominators. The entry preserves the count and explains the ambiguity.

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#xhigm-pneumocystis)

<a id="xhigm-parasite"></a>
### xhigm-parasite · Recorded identification of Cryptosporidium

**13/176 overall, including 8/36 with liver disease** Descriptive result. No interval was extracted.

- Multicenter retrospective natural history study · People in an international X-linked hyper-IgM cohort with and without transplantation · Clinical records including liver involvement
- Index · Inborn disorder · Clinical follow-up · Detection or carriage · Records, registry or codes · Parasitic · Clinical history or selected cases · Descriptive follow-up
- Comparison — Overall identification and the subgroup with liver disease
- Denominator — 176 patients, 135 with a molecular diagnosis
- Window — Diagnoses between 1964 and 2013
- Limits — The subgroup is contained in the full cohort. Detection methods and opportunities differed across calendar periods and the data do not attribute all liver disease to infection.

[de la Morena 2017](SOURCES.md#27697500) · XHIGM-176 · [PMID 27697500](https://pubmed.ncbi.nlm.nih.gov/27697500/)

Article and tables · Results, associated liver disease

> Source note · The published count of 61 in 176 and adjacent percentage of 43% use inconsistent denominators. The entry preserves the count and explains the ambiguity.

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#xhigm-parasite)

<a id="infant-thymus-admission"></a>
### infant-thymus-admission · Admissions associated with infectious diseases

**Hospitalization frequency increased in the complete-removal group. This was not reported for partial removal.** No contrast interval reported in the abstract.

- Nonrandomized comparison with prospective immune follow-up · Infants undergoing surgery for congenital cardiac disease before three months of age · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Health care use · Clinical assessment · Broad infection grouping · Established immune alteration · Observational groups
- Comparison — Complete, partial or no thymic removal at cardiac surgery
- Denominator — 17 with complete and 15 without thymectomy. Partial group size unclear in abstract.
- Window — Up to three years after surgery
- Limits — Event counts and group-specific person-time are unavailable in the abstract. Clinical care after surgery could influence hospitalization.

[Kurobe 2013](SOURCES.md#23312343) · PMID-23312343 · [PMID 23312343](https://pubmed.ncbi.nlm.nih.gov/23312343/)

Abstract · Abstract, hospitalization comparison

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#infant-thymus-admission)

<a id="neonate-thymus-illness"></a>
### neonate-thymus-illness · Patients with multiple recorded infections

**23/78 (30%) versus 2/27 (7%). Adjusted odds ratio 2.99.** Unadjusted P = 0.02. After adjustment for bypass duration and surgical era, 95% CI 0.82–15.85 and P = 0.10.

- Retrospective comparison by surgical extent · Neonates having cardiac surgery by sternotomy in 2015–2024 · Clinical records
- Index · Acquired dysfunction · Clinical follow-up · Recurrence or reinfection · Records, registry or codes · Broad infection grouping · Established immune alteration · Observational groups
- Comparison — Total versus partial thymectomy
- Denominator — 78 with total and 27 with partial removal. Separate exploratory biomarker cohorts excluded here.
- Window — Postoperative records. Exact infection observation period unspecified in the abstract.
- Limits — The comparator had two events. Surgical complexity and follow-up remain important, and the adjusted interval includes a wide range of effects.

[Rojas 2026](SOURCES.md#42999988) · PMID-42999988 · [PMID 42999988](https://pubmed.ncbi.nlm.nih.gov/42999988/)

Abstract · Abstract, adjusted infection analysis

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#neonate-thymus-illness)

<a id="nkr-breakthrough"></a>
### nkr-breakthrough · Documented SARS-CoV-2 infection after at least two vaccine doses

**1,005 breakthrough infections. No clear separation in acquisition across the modeled antibody thresholds.** Descriptive result. No interval was extracted.

- National register with post-vaccination antibody follow-up · Adults with a functioning kidney graft at the start of the pandemic in Norway · Infection registry and clinical testing
- Index · Immunomodulatory therapy · Clinical follow-up · New event · Records, registry or codes · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Acquisition according to response threshold
- Denominator — 3,607 people in the registry, 3,260 receiving at least two doses during observation
- Window — Through 11 November 2022 with changing vaccine coverage
- Limits — The paper gives 1,094 total infections in Results and 1,090 in the abstract. Both give 1,005 after two or more doses. Testing policy and exposure changed during follow-up.

[Hovd 2023](SOURCES.md#37362086) · NORWAY-KTR-COVID · [PMID 37362086](https://pubmed.ncbi.nlm.nih.gov/37362086/)

Article and tables · Results, infections, and Figure 2B

> Source note · The main results give 1,094 infections and 12,702 serum samples. The abstract gives 1,090 and 12,701 respectively. Both report 1,005 breakthrough infections.

Questions · [Vaccination in different immune states](ATLAS.md#node-immunization)

[Measurement index and dictionary terms](MEASURES.md#nkr-breakthrough)

<a id="nkr-mortality"></a>
### nkr-mortality · COVID-19-related mortality after documented infection by antibody response criterion

**Reported hazard ratio 1.71 at day 40 comparing the 5 with the 5,000 BAU/mL response criterion.** 95% CI 1.14–2.56. No clear contrast was seen at days 7, 14 or 21.

- National register with post-vaccination antibody follow-up · Adults with a functioning kidney graft at the start of the pandemic in Norway · Clinical register and serum
- Index · Immunomodulatory therapy · Clinical follow-up · Death or survival · Records, registry or codes · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Model-based comparison at two antibody criteria
- Denominator — Infected recipients in time-dependent response models. Threshold-specific risk sets vary.
- Window — 40 days after infection
- Limits — The comparison uses models with changing definitions of response. It is not a direct comparison of two exclusive antibody concentration bins. Conditioning on infection also changes the population.

[Hovd 2023](SOURCES.md#37362086) · NORWAY-KTR-COVID · [PMID 37362086](https://pubmed.ncbi.nlm.nih.gov/37362086/)

Article and tables · Figure 3, accompanying Results and interval in the abstract

> Source note · The main results give 1,094 infections and 12,702 serum samples. The abstract gives 1,090 and 12,701 respectively. Both report 1,005 breakthrough infections.

Questions · [Vaccination in different immune states](ATLAS.md#node-immunization)

[Measurement index and dictionary terms](MEASURES.md#nkr-mortality)

<a id="c1q-history"></a>
### c1q-history · Infection histories with or without lupus

**16 had both lupus and infection, 5 had infections without lupus and 4 had neither reported. Overall 36 had lupus.** No contrast interval reported in the abstract.

- Clinician survey with longitudinal case histories · People with C1q deficiency reported by treating clinicians internationally · Clinical history
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Broad infection grouping · Clinical history or selected cases · Descriptive follow-up
- Comparison — Co-occurrence of infection history and lupus
- Denominator — 45 people from 31 families, including 25 already published
- Window — Median 11 years of follow-up after diagnosis
- Limits — This clinician survey includes relatives and previously published cases. Case selection and ascertainment preclude population estimates.

[van Schaarenburg 2015](SOURCES.md#26119135) · PMID-26119135 · [PMID 26119135](https://pubmed.ncbi.nlm.nih.gov/26119135/)

Abstract · Abstract, case categories

Questions · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Measurement index and dictionary terms](MEASURES.md#c1q-history)

<a id="home-dialysis"></a>
### home-dialysis · Admissions attributable to infection

**Infections accounted for about 35.8% of all hospitalizations. The rate ratio of non-access to access-related infections was 1.7 to 1.** No contrast interval reported in the abstract.

- Retrospective hospital record review · People receiving home hemodialysis · Admissions across clinical sites
- Index · Acquired dysfunction · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Established immune alteration · Descriptive follow-up
- Comparison — Infection admissions by relationship to vascular access
- Denominator — 165 people. The published percentage uses admissions as the denominator.
- Window — July 2005 to August 2010, median follow-up five years
- Limits — This is a share of admissions in a home dialysis cohort. Underlying illness, route of access and care setting all matter.

[Bi 2015](SOURCES.md#26445218) · PMID-26445218 · [PMID 26445218](https://pubmed.ncbi.nlm.nih.gov/26445218/)

Abstract · Abstract, hospitalizations and access-related infections

Questions · [Complement during dialysis](ATLAS.md#complement-circulation)

[Measurement index and dictionary terms](MEASURES.md#home-dialysis)

<a id="asplenia-sepsis"></a>
### asplenia-sepsis · Standardized incidence of hospitalization for sepsis

**Standardized incidence ratio 5.7 overall, 3.4 following trauma and 18 following a hematologic malignancy.** Respective 95% CIs 5.6–6.0, 3.0–3.8 and 16–19.

- Population-based linkage of inpatient and cause-of-death registers · Patients undergoing splenectomy in the Swedish inpatient register · Hospital admissions
- Index · Acquired dysfunction · Clinical follow-up · Health care use · Records, registry or codes · Syndrome without specified cause · Established immune alteration · Observational groups
- Comparison — Observed admissions relative to expected numbers in the general population
- Denominator — 20,132 people after splenectomy
- Window — Splenectomies in 1970–2009 with subsequent follow-up
- Limits — Indication affects prognosis, co-treatment and comparison with the population. The between-indication difference cannot be assigned solely to splenectomy.

[Edgren 2014](SOURCES.md#24374533) · PMID-24374533 · [PMID 24374533](https://pubmed.ncbi.nlm.nih.gov/24374533/)

Abstract · Abstract, indication-specific estimates

Questions · [Splenic filtration](ATLAS.md#splenic-filter)

[Measurement index and dictionary terms](MEASURES.md#asplenia-sepsis)

<a id="asplenia-children"></a>
### asplenia-children · Hospital admission with sepsis after childhood splenectomy

**13/195 (7%) were admitted with sepsis, 1.8 per 100 person-years. Five of the 13 events occurred during the first year.** Rate 95% CI 1.0–3.1 per 100 person-years. Median time among events 224 days, IQR 109–606.

- Retrospective pediatric cohort · Children after splenectomy in a US military family claims database · Inpatient diagnoses
- Index · Acquired dysfunction · Clinical follow-up · Health care use · Records, registry or codes · Syndrome without specified cause · Established immune alteration · Descriptive follow-up
- Comparison — Sepsis admissions during observation after surgery
- Denominator — 195 children
- Window — Database years 2005–2014
- Limits — No unoperated comparison group. An event fraction in a selected claims cohort differs from a standardized incidence ratio.

[Madenci 2019](SOURCES.md#30029846) · PMID-30029846 · [PMID 30029846](https://pubmed.ncbi.nlm.nih.gov/30029846/)

Abstract · Abstract, sepsis events and timing

Questions · [Splenic filtration](ATLAS.md#splenic-filter)

[Measurement index and dictionary terms](MEASURES.md#asplenia-children)

<a id="baby-sepsis"></a>
### baby-sepsis · Episodes of sepsis or bacteremia

**3 versus 6 episodes during trial observation.** Descriptive result. No interval was extracted.

- BABY HUG randomized double-blind trial · Infants aged 9–18 months with sickle cell anemia at 13 US centers · Clinical and blood culture surveillance
- Index · Inborn disorder · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · No organism assigned · Therapy or care strategy · Randomized groups
- Comparison — Hydroxyurea versus placebo
- Denominator — 96 versus 97 infants in the trial groups
- Window — Two years of treatment
- Limits — Episodes can recur in an infant. The trial was designed around organ outcomes and has few such events. This count does not establish equivalent infection rates.

[Wang 2011](SOURCES.md#21571150) · NCT00006400 · [PMID 21571150](https://pubmed.ncbi.nlm.nih.gov/21571150/)

Article and tables · Results, adverse events and Table 4

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen)

[Measurement index and dictionary terms](MEASURES.md#baby-sepsis)

<a id="props-early"></a>
### props-early · Children with documented pneumococcal septicemia

**2/105 versus 13/110. The trial reported an 84% reduction in incidence.** P = 0.0025.

- Double-blind randomized prevention trial · Children under three years with sickle cell anemia · Bloodstream
- Index · Inborn disorder · Blood or serum · Serious or severe illness · Clinical and laboratory criteria · Bacterial · Assigned prevention or vaccine · Randomized groups
- Comparison — Penicillin versus placebo
- Denominator — 105 children assigned prevention and 110 placebo
- Window — Mean 15 months, stopped eight months early
- Limits — Early termination, age and historical background care matter. The study did not link individual spleen scans to benefit.

[Gaston 1986](SOURCES.md#3086721) · PROPS · [PMID 3086721](https://pubmed.ncbi.nlm.nih.gov/3086721/)

Abstract · Abstract, documented septicemia and early stopping

Questions · [Prevention at different ages](ATLAS.md#spleen-prevention)

[Measurement index and dictionary terms](MEASURES.md#props-early)

<a id="props-later"></a>
### props-later · Children with systemic pneumococcal infection

**2 (1.0%) versus 4 (2.0%). Relative risk 0.5.** 95% CI 0.1–2.7.

- Randomized double-blind continuation trial · Children with sickle cell anemia who had received earlier prophylaxis and vaccination at 18 US hospitals · Invasive clinical disease
- Index · Inborn disorder · Clinical follow-up · Serious or severe illness · Clinical and laboratory criteria · Bacterial · Assigned prevention or vaccine · Randomized groups
- Comparison — Continued penicillin versus placebo after prior prophylaxis
- Denominator — 400 randomized around their fifth birthday
- Window — Mean 3.2 years
- Limits — Only six events occurred. Earlier prevention and the older age of the children define a different population. The wide interval gives little precision.

[Falletta 1995](SOURCES.md#7472817) · PROPS-II · [PMID 7472817](https://pubmed.ncbi.nlm.nih.gov/7472817/)

Abstract · Abstract, study eligibility and systemic infections

Questions · [Prevention at different ages](ATLAS.md#spleen-prevention)

[Measurement index and dictionary terms](MEASURES.md#props-later)

<a id="capita-pneumonia"></a>
### capita-pneumonia · First episode of community-acquired pneumonia due to a vaccine serotype

**49 versus 90 people. Vaccine efficacy 45.6%.** 95.2% CI 21.8–62.5%.

- CAPiTA randomized double-blind trial · Community-dwelling adults aged at least 65 years in the Netherlands · Lower respiratory tract
- Index · Healthy volunteers · Lung · Symptomatic illness · Clinical and laboratory criteria · Bacterial · Assigned prevention or vaccine · Randomized groups
- Comparison — 13-valent conjugate vaccine versus placebo
- Denominator — 84,496 randomized. The reported counts use the per-protocol population.
- Window — Mean 3.97 years
- Limits — This is a serotype-specific endpoint. The published confidence level differs from the invasive-disease comparison.

[Bonten 2015](SOURCES.md#25785969) · NCT00744263 · [PMID 25785969](https://pubmed.ncbi.nlm.nih.gov/25785969/)

Abstract · Abstract, per-protocol results

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine)

[Measurement index and dictionary terms](MEASURES.md#capita-pneumonia)

<a id="capita-invasive"></a>
### capita-invasive · First vaccine-type invasive pneumococcal disease

**7 versus 28 people. Vaccine efficacy 75.0%.** 95% CI 41.4–90.8%.

- CAPiTA randomized double-blind trial · Community-dwelling adults aged at least 65 years in the Netherlands · Normally sterile sites
- Index · Healthy volunteers · Clinical follow-up · Serious or severe illness · Clinical and laboratory criteria · Bacterial · Assigned prevention or vaccine · Randomized groups
- Comparison — 13-valent conjugate vaccine versus placebo
- Denominator — 84,496 randomized. The reported counts use the per-protocol population.
- Window — Mean 3.97 years
- Limits — A vaccine-type invasive case may also meet a respiratory definition. The outcomes cannot be added.

[Bonten 2015](SOURCES.md#25785969) · NCT00744263 · [PMID 25785969](https://pubmed.ncbi.nlm.nih.gov/25785969/)

Abstract · Abstract, invasive disease

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine)

[Measurement index and dictionary terms](MEASURES.md#capita-invasive)

<a id="capita-all"></a>
### capita-all · Community-acquired pneumonia from any cause

**747 versus 787 people. Vaccine efficacy 5.1%.** 95% CI −5.1 to 14.2%.

- CAPiTA randomized double-blind trial · Community-dwelling adults aged at least 65 years in the Netherlands · Lower respiratory tract
- Index · Healthy volunteers · Lung · Symptomatic illness · Defined study endpoint · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — 13-valent conjugate vaccine versus placebo
- Denominator — 84,496 randomized. Modified intention-to-treat analysis.
- Window — Mean 3.97 years
- Limits — Both case definition and analysis population differ from the primary per-protocol comparison. The interval includes zero.

[Bonten 2015](SOURCES.md#25785969) · NCT00744263 · [PMID 25785969](https://pubmed.ncbi.nlm.nih.gov/25785969/)

Abstract · Abstract, modified intention-to-treat results

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine)

[Measurement index and dictionary terms](MEASURES.md#capita-all)

<a id="c5-us-history"></a>
### c5-us-history · Documented meningococcal disease during treatment

**16 cases with bloodstream involvement, including 6 with evidence of meningitis. Fourteen had a documented prior meningococcal vaccination.** The treated and vaccinated denominators are missing.

- Public health case review · US surveillance cases in eculizumab recipients from ten jurisdictions · Blood and central nervous system
- Index · Immunomodulatory therapy · Multiple sites · Clinical history · Clinical and laboratory criteria · Bacterial · Clinical history or selected cases · Selected cases
- Comparison — Clinical manifestations among reported cases
- Denominator — 16 reported cases. Total treated population unavailable.
- Window — 2008–2016
- Limits — The review included 10 people treated for PNH, five for atypical hemolytic uremic syndrome and one for another condition. It cannot estimate vaccine effectiveness.

[McNamara 2017](SOURCES.md#28704351) · US-C5-CASES · [PMID 28704351](https://pubmed.ncbi.nlm.nih.gov/28704351/)

Article and tables · Case investigation results, first table and vaccination history

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

[Measurement index and dictionary terms](MEASURES.md#c5-us-history)

<a id="c5-global"></a>
### c5-global · Reports of meningococcal infection during cumulative exposure

**7 clinical trial and 232 postmarketing cases, corresponding to 0.28 and 0.25 per 100 patient-years.** Descriptive result. No interval was extracted.

- Clinical trial and postmarketing pharmacovigilance · Eculizumab recipients across clinical indications in a global manufacturer safety database · Clinical safety reports
- Index · Immunomodulatory therapy · Clinical follow-up · Burden or frequency · Spontaneous or safety reports · Bacterial · Therapy or care strategy · Pooled or mixed designs
- Comparison — Cases separately within trial and postmarketing surveillance
- Denominator — 2,457 trial and 91,052 postmarketing patient-years
- Window — March 2007 to October 2024 for this product
- Limits — These are reporting rates. Reporting completeness and exposure estimates differ. Some cases may overlap national surveillance. No untreated or contemporaneous comparison is available here.

[Carrillo Infante 2025](SOURCES.md#40938812) · C5-GLOBAL-SAFETY · [PMID 40938812](https://pubmed.ncbi.nlm.nih.gov/40938812/)

Article and tables · Results, eculizumab exposure and cumulative rates before Table 1

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

[Measurement index and dictionary terms](MEASURES.md#c5-global)

<a id="cgd-serious"></a>
### cgd-serious · People with infection requiring hospitalization and parenteral antibiotics

**14/63 versus 30/65 had a serious infection.** P = 0.002 for people affected and P = 0.0006 for the primary time-to-first-event comparison.

- Randomized double-blind trial · People with chronic granulomatous disease, median age 15 years · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Serious or severe illness · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Interferon gamma versus placebo
- Denominator — 63 versus 65 randomized
- Window — Up to one year
- Limits — Hospital care and use of antibiotics contributed to the definition. The trial did not link individual assay changes to this benefit.

[International Chronic Granulomatous Disease Cooperative Study Group 1991](SOURCES.md#1846940) · CGD-IFNG · [PMID 1846940](https://pubmed.ncbi.nlm.nih.gov/1846940/)

Abstract · Abstract, primary endpoint and participant counts

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

[Measurement index and dictionary terms](MEASURES.md#cgd-serious)

<a id="cgd-repeats"></a>
### cgd-repeats · Total serious infections including repeat episodes

**20 versus 56 serious infections** P &lt; 0.0001.

- Randomized double-blind trial · People with chronic granulomatous disease, median age 15 years · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Burden or frequency · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Interferon gamma versus placebo
- Denominator — 63 versus 65 randomized, counting all episodes
- Window — Up to one year
- Limits — Episodes within one person can be correlated. These are the same trial groups as the first-event analysis.

[International Chronic Granulomatous Disease Cooperative Study Group 1991](SOURCES.md#1846940) · CGD-IFNG · [PMID 1846940](https://pubmed.ncbi.nlm.nih.gov/1846940/)

Abstract · Abstract, total episodes

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

[Measurement index and dictionary terms](MEASURES.md#cgd-repeats)

<a id="cgd-sites"></a>
### cgd-sites · Reported clinical sites of infection

**87% had a pulmonary infection, 48% had more than one and 32% had a liver abscess.** Descriptive result. No interval was extracted.

- Retrospective series restricted to selected infection categories · People with confirmed chronic granulomatous disease followed at one center · Respiratory tract and liver
- Index · Inborn disorder · Multiple sites · Clinical history · Recorded clinical history · Broad infection grouping · Clinical history or selected cases · Selected cases
- Comparison — Recorded histories within the cohort
- Denominator — 268 people with 2,571 patient-years of direct observation. Site percentages count people.
- Window — Clinical records from 1969 to 2012
- Limits — Individuals can contribute to both sites. Direct observation and total survival time from birth differ. Detailed microbiologic review covered selected categories. Overlap with the residual-function cohort is possible.

[Marciano 2015](SOURCES.md#25537876) · CGD-MARCIANO · [PMID 25537876](https://pubmed.ncbi.nlm.nih.gov/25537876/)

Article results · Results, cohort characteristics and sites of infection

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

[Measurement index and dictionary terms](MEASURES.md#cgd-sites)

<a id="hlh-concurrent"></a>
### hlh-concurrent · Clinical or laboratory signs of infection at presentation

**22/32 had infection evidence, including 13 considered familial cases.** No contrast interval reported in the abstract.

- Retrospective pediatric clinical study · Children with HLH including 16 with affected siblings · Presentation and laboratory evidence
- Index · Mixed populations · Clinical follow-up · Clinical history · Clinical assessment · Broad infection grouping · Clinical history or selected cases · Descriptive follow-up
- Comparison — Recorded infection evidence including familial cases
- Denominator — 32 children
- Window — At clinical presentation
- Limits — Family history was central to classification in this older series. Infection at presentation cannot distinguish inherited from acquired disease.

[Henter 1993](SOURCES.md#8391350) · PMID-8391350 · [PMID 8391350](https://pubmed.ncbi.nlm.nih.gov/8391350/)

Abstract · Abstract, family history and concurrent infections

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#hlh-concurrent)

<a id="hlh-timing"></a>
### hlh-timing · Identified infection at onset and significant illness during therapy

**An agent was documented in 5/18 at presentation. Significant infections occurred in 10/18 during treatment.** No contrast interval reported in the abstract.

- Retrospective pediatric chart review · Children classified with primary HLH · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Composite or mixed endpoints · Recorded clinical history · Broad infection grouping · Clinical history or selected cases · Descriptive follow-up
- Comparison — Infection documentation at presentation and during therapy
- Denominator — 18 children
- Window — 15-year series
- Limits — The two groups may overlap. Detection at presentation and clinically significant illness under treatment use different criteria and exposure times.

[Sung 2001](SOURCES.md#11595993) · PMID-11595993 · [PMID 11595993](https://pubmed.ncbi.nlm.nih.gov/11595993/)

Abstract · Abstract, timing of infection

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#hlh-timing)

<a id="hlh-fatal"></a>
### hlh-fatal · Fatal invasive infection among deaths

**Invasive infection was attributed as the cause in 8 of 12 deaths, including 6 attributed to invasive fungal infection.** Descriptive result. No interval was extracted.

- Retrospective pediatric chart review · Children classified with primary HLH · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Death or survival · Recorded clinical history · Broad infection grouping · Clinical history or selected cases · Selected cases
- Comparison — Causes among the children who died
- Denominator — 12 deaths among 18 patients
- Window — Terminal illness and autopsy records
- Limits — This fraction among deaths must not be applied to all children with HLH. Treatment and ascertainment changed over the period.

[Sung 2001](SOURCES.md#11595993) · PMID-11595993 · [PMID 11595993](https://pubmed.ncbi.nlm.nih.gov/11595993/)

Abstract · Abstract, cause of death

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#hlh-fatal)

<a id="adcc-household-symptoms"></a>
### adcc-household-symptoms · Peak symptom severity among contacts with confirmed influenza

**The authors describe an inverse association with baseline activity in the H1N1 subgroup. There was no clear corresponding finding for H3N2 or for shedding.** Reported P = 0.05 in the H1N1 comparison. The signed quantity labeled R² is ambiguous and is left untranscribed.

- Prospective household study with response testing · Household contacts of people with influenza in Hong Kong · Blood and respiratory follow-up
- Index · Mixed populations · Clinical follow-up · Course after diagnosis · Symptoms or diary · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Baseline activity versus later peak symptom score within subtype
- Denominator — 13 and 29 infected contacts in the two main subtype groups. Available symptom pairs may be fewer.
- Window — Enrollment at household case detection and follow-up
- Limits — This is a small exploratory comparison conditional on infection. Peak symptoms are distinct from the probability of acquisition.

[Valkenburg 2019](SOURCES.md#31763042) · HK-HOUSEHOLDS · [PMID 31763042](https://pubmed.ncbi.nlm.nih.gov/31763042/)

Article and tables · Figure 4A–D and accompanying text

> Source note · The text accompanying Figure 4 gives a negative quantity labeled R². The atlas reports the stated direction and P value without reinterpreting that statistic.

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

[Measurement index and dictionary terms](MEASURES.md#adcc-household-symptoms)

<a id="adcc-children"></a>
### adcc-children · Pre-existing antibody-dependent cellular activity in relation to clinical illness

**The authors found no association with protection from clinical illness. Detectable activity was more frequent among clinical than subclinical cases.** The abstract reports no interval for this comparison.

- Longitudinal serum and clinical analysis · Young children in an existing prospective cohort during the 2009 H1N1 pandemic · Serum and clinical follow-up
- Index · Mixed populations · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Clinical versus subclinical influenza
- Denominator — 34 confirmed symptomatic cases, 38 sampled seroconverters without confirmed symptomatic illness, and 35 sampled nonconverters
- Window — Pre-existing activity and subsequent pandemic influenza
- Limits — The groups were selected by outcome. Group counts cannot yield incidence in the original cohort. Activity also varied with age, and assay and exposure history differ from the adult study.

[Co 2014](SOURCES.md#25141276) · PMID-25141276 · [PMID 25141276](https://pubmed.ncbi.nlm.nih.gov/25141276/)

Article results and abstract · Results, surveillance groups and serum selection, and abstract for the clinical association

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

[Measurement index and dictionary terms](MEASURES.md#adcc-children)

<a id="vitiligo-nose"></a>
### vitiligo-nose · Nasopharyngitis reported during treatment

**46 (7.2%) and 7 (2.6%) affected, with exposure-adjusted rates of 5.3 in both groups per 100 person-years.** Rate 95% CIs 3.9–7.1 and 2.2–11.0 respectively.

- Pooled safety follow-up by exposure · Treated participants from TRuE-V1, TRuE-V2 and the extension · Upper airway
- Index · Immunomodulatory therapy · Airway · Symptomatic illness · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Pooled or mixed designs
- Comparison — During active cream versus vehicle exposure
- Denominator — 673 unique treated participants. 637 active and 270 vehicle exposures contributing 867.9 and 131.1 person-years.
- Window — Up to 104 weeks including extension
- Limits — A person can contribute to both exposure groups after switching. Clinical coding does not establish etiology. Unequal exposure times change the crude comparison.

[Rosmarin 2025](SOURCES.md#41125994) · TRUE-V-POOLED · [PMID 41125994](https://pubmed.ncbi.nlm.nih.gov/41125994/)

Article and tables · Table 1, nasopharyngitis

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

[Measurement index and dictionary terms](MEASURES.md#vitiligo-nose)

<a id="vitiligo-serious"></a>
### vitiligo-serious · Serious infections during treatment

**4 (0.6%) during active exposure versus none during vehicle exposure.** Exposure-adjusted rate 0.5 per 100 person-years (95% CI 0.1–1.2) during active treatment.

- Pooled safety follow-up by exposure · Treated participants from TRuE-V1, TRuE-V2 and the extension · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — During active cream versus vehicle exposure
- Denominator — 673 unique treated participants. 637 active and 270 vehicle exposures contributing 867.9 and 131.1 person-years.
- Window — Up to 104 weeks including extension
- Limits — Sparse events and unequal observation times limit precision. A zero in the shorter exposure group is not proof of a difference.

[Rosmarin 2025](SOURCES.md#41125994) · TRUE-V-POOLED · [PMID 41125994](https://pubmed.ncbi.nlm.nih.gov/41125994/)

Article and tables · Table 3, serious infection

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

[Measurement index and dictionary terms](MEASURES.md#vitiligo-serious)

<a id="eliana-early"></a>
### eliana-early · Participants with a reported infection in each interval

**49/137 (36%) in the first interval and 18/126 (14%) in the next. Grade 3 or 4 events affected 14% and 8% respectively.** Descriptive result. No interval was extracted.

- Pooled safety analysis of two single-arm trials · Children and young adults treated in the ELIANA and ENSIGN trials · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Patients with any infection by interval
- Denominator — 137 infused participants in the initial interval and 126 observed in the later interval
- Window — First four weeks and subsequent four weeks after infusion
- Limits — People can appear in both intervals. Treatment before infusion, prolonged cytopenias and relapse care also affect ascertainment.

[Levine 2021](SOURCES.md#34353848) · ELIANA-ENSIGN · [PMID 34353848](https://pubmed.ncbi.nlm.nih.gov/34353848/)

Article and tables · Table 3 and Results on infections

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

[Measurement index and dictionary terms](MEASURES.md#eliana-early)

<a id="eliana-late"></a>
### eliana-late · Grade 3 or 4 infections at least a year after infusion without leukemia relapse

**7/59 (12%) in the longer follow-up group** Descriptive result. No interval was extracted.

- Pooled safety analysis of two single-arm trials · Children and young adults treated in the ELIANA and ENSIGN trials · Multiple clinical sites
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Among people observed for at least a year
- Denominator — 59 with at least one year of follow-up
- Window — At least one year after infusion
- Limits — Only those under longer observation contribute. The proportion is not directly comparable with that of all early recipients.

[Levine 2021](SOURCES.md#34353848) · ELIANA-ENSIGN · [PMID 34353848](https://pubmed.ncbi.nlm.nih.gov/34353848/)

Article and tables · Results, infections after one year

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

[Measurement index and dictionary terms](MEASURES.md#eliana-late)

<a id="transfer-response"></a>
### transfer-response · Cumulative complete or partial clinical study response

**Six-week cumulative response estimate 74.0% overall and 73.9% in the CMV cohort.** 95% CIs 58.5–89.5% overall and 51.2–96.6% in the CMV group.

- Multicenter clinical study of transferred antigen-specific T cells · Stem cell recipients with severe infections persisting despite prior care · Blood and clinical assessment
- Index · Acquired dysfunction · Clinical follow-up · Response to treatment · Defined study endpoint · Viral · Course in diagnosed cases · One series or uncontrolled exposure
- Comparison — Change after cellular therapy in a single treated group
- Denominator — 50 treated among 82 screened. The CMV cohort had 23 treated, with 19 evaluable and 17 responses, including 9 complete and 8 partial.
- Window — First six weeks of response assessment
- Limits — The reported cumulative estimate includes the treated cohort. The simple fraction among 19 evaluable participants answers a different question. Concurrent care and spontaneous recovery cannot be separated.

[Leen 2013](SOURCES.md#23610374) · NCT00711035 · [PMID 23610374](https://pubmed.ncbi.nlm.nih.gov/23610374/)

Article and tables · Results, response by group, Figure 1 and Table 2

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

[Measurement index and dictionary terms](MEASURES.md#transfer-response)

<a id="cmv-treatment-use"></a>
### cmv-treatment-use · Need for CMV-directed medication

**17% versus 36% required medication. The authors reported no reduction in reactivation rates.** P = 0.01 for medication use.

- Phase II cellular therapy cohort with a contemporaneous comparison group · Recipients of allogeneic stem cell transplants at participating centers · Blood and treatment history
- Index · Acquired dysfunction · Clinical follow-up · Indirect indicator · Clinical assessment · Viral · Therapy or care strategy · Observational groups
- Comparison — Cell therapy cohort versus contemporaneous controls
- Denominator — 50 received cells. Size of the comparison population unavailable in the abstract.
- Window — After transplantation, with cell transfer starting later in follow-up
- Limits — Comparison groups were not randomized. Treatment use includes clinical decisions, and the clock for reactivation begins before the cellular intervention.

[Blyth 2013](SOURCES.md#23435462) · BLYTH-CMV · [PMID 23435462](https://pubmed.ncbi.nlm.nih.gov/23435462/)

Abstract · Abstract, comparison with contemporaneous controls

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

[Measurement index and dictionary terms](MEASURES.md#cmv-treatment-use)

<a id="cmv-transfer-timing"></a>
### cmv-transfer-timing · Timing of CMV reactivation in the cellular treatment group

**26 of 50 had reactivation after transplant. Only five reactivated after cell transfer.** Descriptive result. No interval was extracted.

- Phase II cellular therapy cohort with a contemporaneous comparison group · Recipients of allogeneic stem cell transplants at participating centers · Blood and treatment history
- Index · Acquired dysfunction · Blood or serum · Reactivation · Surveillance · Viral · Therapy or care strategy · Descriptive follow-up
- Comparison — After transplant with the subset occurring after cell transfer
- Denominator — 50 recipients of transferred cells
- Window — After transplantation, with cell transfer starting later in follow-up
- Limits — Counting all events after transplantation as post-treatment failures would put some events before treatment. Comparing these periods ignores selection and unequal time at risk.

[Blyth 2013](SOURCES.md#23435462) · BLYTH-CMV · [PMID 23435462](https://pubmed.ncbi.nlm.nih.gov/23435462/)

Abstract · Abstract, phase II cohort

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

[Measurement index and dictionary terms](MEASURES.md#cmv-transfer-timing)

<a id="cmv-clearance-first"></a>
### cmv-clearance-first · Confirmed clearance of CMV from blood

**190/273 (69.6%) versus 212/274 (77.4%). Adjusted difference −7.7 percentage points.** 95% CI −14.98 to −0.36. The lower bound missed the prespecified −7-point noninferiority criterion.

- AURORA randomized double-blind active-comparator trial · Hematopoietic cell recipients with a first asymptomatic CMV infection · Blood
- Index · Acquired dysfunction · Blood or serum · Persistence or clearance · Laboratory detection · Viral · Course in diagnosed cases · Randomized groups
- Comparison — Maribavir versus valganciclovir
- Denominator — 273 on maribavir and 274 on valganciclovir in the treated analysis
- Window — Primary endpoint at week 8
- Limits — This trial studied a first asymptomatic infection with antiviral treatment. It is not a comparison with cellular therapy.

[Papanicolaou 2024](SOURCES.md#38036487) · NCT02927067 · [PMID 38036487](https://pubmed.ncbi.nlm.nih.gov/38036487/)

Article and tables · Figure 3 and primary efficacy analysis

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39095060/) · The journal corrected the week 8 interval in Figure 4 for the composite outcome (−14.64 to 0.02). The primary blood-clearance interval comes from Figure 3. The composite record here uses the week 16 result.

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

[Measurement index and dictionary terms](MEASURES.md#cmv-clearance-first)

<a id="cmv-maintained"></a>
### cmv-maintained · Confirmed clearance maintained through follow-up without tissue-invasive disease

**52.7% versus 48.5%. Adjusted difference 4.4 percentage points.** 95% CI −3.91 to 12.76.

- AURORA randomized double-blind active-comparator trial · Hematopoietic cell recipients with a first asymptomatic CMV infection · Blood and clinical evaluation for tissue disease
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Viral · Course in diagnosed cases · Randomized groups
- Comparison — Maribavir versus valganciclovir
- Denominator — 273 on maribavir and 274 on valganciclovir in the treated analysis
- Window — Week 8 with maintenance through week 16
- Limits — The endpoint adds time and an organ disease criterion. It does not reverse the trial decision on the primary endpoint.

[Papanicolaou 2024](SOURCES.md#38036487) · NCT02927067 · [PMID 38036487](https://pubmed.ncbi.nlm.nih.gov/38036487/)

Article and tables · Figure 4 and key secondary endpoint

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/39095060/) · The journal corrected the week 8 interval in Figure 4 for the composite outcome (−14.64 to 0.02). The primary blood-clearance interval comes from Figure 3. The composite record here uses the week 16 result.

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

[Measurement index and dictionary terms](MEASURES.md#cmv-maintained)

<a id="matisse-severe-90"></a>
### matisse-severe-90 · Adjudicated severe medically attended RSV lower respiratory tract illness

**Estimated vaccine efficacy 82.4% in the final analysis.** 95% CI 57.5–93.9%.

- Randomized placebo-controlled maternal immunization, final analysis · Pregnant participants and infants in the multinational MATISSE trial · Infant lower respiratory tract
- Index · Passive immunization · Lung · Serious or severe illness · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal vaccine versus placebo
- Denominator — 3,585 and 3,563 infants in the final evaluable efficacy population
- Window — Birth through 90 days
- Limits — The 90-day observations are nested in the 180-day period. The final analysis uses different intervals from the prespecified primary analysis.

[Simões 2025](SOURCES.md#39746212) · NCT04424316 · [PMID 39746212](https://pubmed.ncbi.nlm.nih.gov/39746212/)

Article and tables · Figure 1A, final analysis and legend

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Measurement index and dictionary terms](MEASURES.md#matisse-severe-90)

<a id="matisse-severe-180"></a>
### matisse-severe-180 · Adjudicated severe medically attended RSV lower respiratory tract illness

**Estimated vaccine efficacy 70.0% in the final analysis.** 95% CI 50.6–82.5%.

- Randomized placebo-controlled maternal immunization, final analysis · Pregnant participants and infants in the multinational MATISSE trial · Infant lower respiratory tract
- Index · Passive immunization · Lung · Serious or severe illness · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal vaccine versus placebo
- Denominator — 3,585 and 3,563 infants in the final evaluable efficacy population
- Window — Birth through 180 days
- Limits — The 90-day observations are nested in the 180-day period. The final analysis uses different intervals from the prespecified primary analysis.

[Simões 2025](SOURCES.md#39746212) · NCT04424316 · [PMID 39746212](https://pubmed.ncbi.nlm.nih.gov/39746212/)

Article and tables · Figure 1A, final analysis and legend

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Measurement index and dictionary terms](MEASURES.md#matisse-severe-180)

<a id="matisse-primary"></a>
### matisse-primary · Medically attended RSV lower respiratory illness of any severity

**24 of 3,495 (0.7%) versus 56 of 3,480 (1.6%). Estimated efficacy 57.1%.** 99.5% CI 14.7–79.8%. The lower bound did not exceed the prespecified 20% threshold.

- Prespecified interim analysis of the same randomized trial · Infants born to participants in the MATISSE pregnancy trial · Infant lower respiratory tract
- Index · Passive immunization · Lung · Health care use · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal vaccine versus placebo
- Denominator — 3,495 versus 3,480 in the evaluable population, from 7,128 enrolled infants
- Window — Birth through 90 days
- Limits — The broader outcome includes severe cases. Using the later 95% interval to revise the original interim decision would change the test.

[Kampmann 2023](SOURCES.md#37018474) · NCT04424316 · [PMID 37018474](https://pubmed.ncbi.nlm.nih.gov/37018474/)

Article and tables · Interim analysis, Figure 2B, 90-day row and Statistical Analysis

> Catalog note · The interim analysis enrolled 7,128 infants and evaluated 6,975 in Figure 2. The later trial report updates the same cohort. Severe cases also contribute to the broader endpoint.

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Measurement index and dictionary terms](MEASURES.md#matisse-primary)

<a id="matisse-primary-severe"></a>
### matisse-primary-severe · Severe medically attended RSV lower respiratory tract illness

**6 of 3,495 (0.2%) versus 33 of 3,480 (0.9%). Estimated efficacy 81.8%.** 99.5% CI 40.6–96.3%. The lower bound exceeded the prespecified 20% threshold.

- Prespecified interim analysis of the same randomized trial · Infants born to participants in the MATISSE pregnancy trial · Infant lower respiratory tract
- Index · Passive immunization · Lung · Serious or severe illness · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal vaccine versus placebo
- Denominator — 3,495 versus 3,480 in the evaluable population, from 7,128 enrolled infants
- Window — Birth through 90 days
- Limits — These cases form a subset of the broader interim endpoint. A later analysis provides additional follow-up from this trial.

[Kampmann 2023](SOURCES.md#37018474) · NCT04424316 · [PMID 37018474](https://pubmed.ncbi.nlm.nih.gov/37018474/)

Article and tables · Interim analysis, Figure 2A, 90-day row and Statistical Analysis

> Catalog note · The interim analysis enrolled 7,128 infants and evaluated 6,975 in Figure 2. The later trial report updates the same cohort. Severe cases also contribute to the broader endpoint.

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Measurement index and dictionary terms](MEASURES.md#matisse-primary-severe)

<a id="mali-flu"></a>
### mali-flu · First laboratory-confirmed influenza illness in the infant

**52 versus 77 first episodes. Intention-to-treat vaccine efficacy 33.1%.** 95% CI 3.7–53.9%.

- Randomized maternal vaccination with active comparator · Pregnant participants and infants in Bamako, Mali · Infant respiratory surveillance
- Index · Passive immunization · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal influenza vaccination versus meningococcal vaccination
- Denominator — 2,064 versus 2,041 liveborn infants, with 1,797 and 1,793 completing follow-up
- Window — Birth to six months
- Limits — This estimate is for first episodes. Across the trial 131 of 5,279 influenza-like episodes were laboratory confirmed, including repeat episodes.

[Tapia 2016](SOURCES.md#27261067) · NCT01430689 · [PMID 27261067](https://pubmed.ncbi.nlm.nih.gov/27261067/)

Article and tables · Table 2 and preceding results

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#mali-flu)

<a id="mali-syndrome"></a>
### mali-syndrome · Influenza-like illness irrespective of laboratory confirmation

**Estimated efficacy 1%.** 95% CI −7.0 to 8.5%.

- Randomized maternal vaccination with active comparator · Pregnant participants and infants in Bamako, Mali · Infant symptom surveillance
- Index · Passive immunization · Airway · Symptomatic illness · Surveillance · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal influenza vaccination versus active comparator
- Denominator — Infant intention-to-treat population from 4,105 live births
- Window — Birth to six months
- Limits — The syndrome includes many potential causes. Failure to see an effect here cannot rule out the pathogen-specific result.

[Tapia 2016](SOURCES.md#27261067) · NCT01430689 · [PMID 27261067](https://pubmed.ncbi.nlm.nih.gov/27261067/)

Article and tables · Results following Table 2

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#mali-syndrome)

<a id="nepal-flu"></a>
### nepal-flu · Laboratory-confirmed infant influenza in each timing stratum

**Incidence rate ratio 0.73 for earlier vaccination versus placebo and 0.63 for later vaccination versus placebo.** 95% CIs 0.51–1.05 and 0.37–1.08.

- Secondary analysis of a randomized vaccination trial by gestational timing · Pregnant participants in two cohorts in rural Sarlahi, Nepal, and their infants · Infant respiratory follow-up
- Index · Passive immunization · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Vaccine versus placebo within each gestational age stratum
- Denominator — 3,693 enrolled women and 3,646 live births across both cohorts
- Window — Birth through 180 days
- Limits — Both comparisons use placebo within a stratum. The two ratios alone cannot establish a difference between timings.

[Katz 2018](SOURCES.md#29452372) · NCT01034254 · [PMID 29452372](https://pubmed.ncbi.nlm.nih.gov/29452372/)

Article and tables · Table 1 and Results, combined cohorts

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#nepal-flu)

<a id="sa-infant"></a>
### sa-infant · Laboratory-confirmed influenza in infants of mothers without HIV

**1.9% versus 3.6%. Estimated efficacy 48.8%.** 95% CI 11.6–70.4%.

- Randomized double-blind comparison · South African participants without HIV in a maternal influenza vaccination trial · Infant respiratory follow-up
- Index · Passive immunization · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal influenza vaccination versus placebo
- Denominator — Infants of the 2,116 participating women without HIV. Infant analysis count unavailable in abstract.
- Window — Birth to 24 weeks
- Limits — The attack rates describe a particular population and exposure period. They cannot establish the relative contribution of placental transfer and reduced exposure at home.

[Madhi 2014](SOURCES.md#25184864) · NCT01306669 · [PMID 25184864](https://pubmed.ncbi.nlm.nih.gov/25184864/)

Abstract · Abstract, infant attack rates

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#sa-infant)

<a id="sa-mothers-hiv"></a>
### sa-mothers-hiv · Laboratory-confirmed influenza during maternal follow-up

**7.0% versus 17.0%. Estimated efficacy 57.7%.** 95% CI 0.2–82.1%.

- Randomized double-blind comparison · Pregnant South African participants living with HIV · Maternal respiratory follow-up
- Index · Acquired dysfunction · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal influenza vaccination versus placebo
- Denominator — 194 pregnant participants with HIV
- Window — Following vaccination through 24 weeks after delivery
- Limits — The outcome occurred in the vaccinated adults. It cannot be used as an estimate for their infants.

[Madhi 2014](SOURCES.md#25184864) · NCT01306682 · [PMID 25184864](https://pubmed.ncbi.nlm.nih.gov/25184864/)

Abstract · Abstract, maternal attack rates in the second trial

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#sa-mothers-hiv)

<a id="cvid-viral"></a>
### cvid-viral · Respiratory viral detection during illness

**30 of 54 swabs (56%) contained one or more viruses. Rhinovirus was detected in 18.** Descriptive result. No interval was extracted.

- Prospective clinical sampling alongside a diary study · People with common variable immunodeficiency and acute respiratory symptoms at a UK clinic · Nasopharynx
- Index · Inborn disorder · Airway · Detection or carriage · Laboratory detection · Viral · Course in diagnosed cases · Descriptive follow-up
- Comparison — Microbial detections during symptomatic episodes without a healthy comparison
- Denominator — 54 swabs from 41 people
- Window — Sampling at acute presentation, with repeat episodes allowed
- Limits — The microbiological series has its own denominator. More than one virus could be detected, and some people contributed more than one episode.

[Sperlich 2018](SOURCES.md#28734862) · ROYAL-FREE-CVID · [PMID 28734862](https://pubmed.ncbi.nlm.nih.gov/28734862/)

Article and tables · Figure 5 and virology results

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Persistence in blood](ATLAS.md#b-cell-memory)

[Measurement index and dictionary terms](MEASURES.md#cvid-viral)

<a id="cvid-bacteria"></a>
### cvid-bacteria · Bacterial growth classified as pathogenic in expectorated sputum

**14 of 43 samples (33%) had a bacterial isolate meeting the study definition.** Descriptive result. No interval was extracted.

- Prospective clinical sampling alongside a diary study · People with common variable immunodeficiency and acute respiratory symptoms at a UK clinic · Sputum
- Index · Inborn disorder · Airway · Detection or carriage · Laboratory detection · Bacterial · Course in diagnosed cases · Descriptive follow-up
- Comparison — Microbial detections during symptomatic episodes without a healthy comparison
- Denominator — 43 samples from 34 people
- Window — Sampling at acute presentation, with repeat episodes allowed
- Limits — The ability to produce a sample selects participants. Colonization may explain a positive culture. This denominator differs from the swab series.

[Sperlich 2018](SOURCES.md#28734862) · ROYAL-FREE-CVID · [PMID 28734862](https://pubmed.ncbi.nlm.nih.gov/28734862/)

Article and tables · Figure 5 and bacteriology results

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Persistence in blood](ATLAS.md#b-cell-memory)

[Measurement index and dictionary terms](MEASURES.md#cvid-bacteria)

<a id="pad-bacteria"></a>
### pad-bacteria · Scheduled samples positive for bacteria

**279 of 870 (32.1%) versus 141 of 626 (22.5%). Odds ratio 1.62.** 95% CI 1.28–2.06.

- Prospective comparative surveillance · Adults with primary antibody deficiency on replacement and controls, including household pairs · Nasal swabs
- Index · Inborn disorder · Airway · Detection or carriage · Laboratory detection · Bacterial · Established immune alteration · Observational groups
- Comparison — Antibody deficiency versus controls
- Denominator — 870 swabs from 41 patients and 626 from 38 controls
- Window — Fortnightly for 52 weeks
- Limits — 109 and 30 samples, respectively, were positive for both virus and bacteria. A specimen can count toward both endpoints. Repeated detections may represent carriage.

[Ponsford 2021](SOURCES.md#32841749) · PMID-32841749 · [PMID 32841749](https://pubmed.ncbi.nlm.nih.gov/32841749/)

Article and tables · Table III, bacterial and dual detection

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response)

[Measurement index and dictionary terms](MEASURES.md#pad-bacteria)

<a id="dhaka-infant"></a>
### dhaka-infant · Laboratory-confirmed influenza in infants

**6 vs 16 laboratory-confirmed influenza cases. Estimated vaccine effectiveness based on incidence rates was 63%.** 95% CI 5–85%.

- Randomized maternal immunization trial with weekly surveillance · Infants of pregnant trial participants in Bangladesh · Infant respiratory follow-up
- Index · Passive immunization · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Maternal influenza versus pneumococcal vaccination
- Denominator — 340 pregnant women randomized. Surveillance began for 331 pairs. The infant comparison included 159 vs 157.
- Window — Birth through 24 weeks
- Limits — The trial compared maternal assignments. Antigen testing covered part of surveillance. The design cannot separate transfer during pregnancy from breastfeeding or differences in exposure.

[Zaman 2008](SOURCES.md#18799552) · NCT00142389 · [PMID 18799552](https://pubmed.ncbi.nlm.nih.gov/18799552/)

Article and tables · Study flow, Table 2 and Figure 2

> Source note · PubMed records a correction to the middle initial of an author in 2009 (N Engl J Med 360, p. 648).

Questions · [Antibody in human milk](ATLAS.md#milk-antibodies)

[Measurement index and dictionary terms](MEASURES.md#dhaka-infant)

<a id="dhaka-feeding"></a>
### dhaka-feeding · Respiratory illness with fever

**Adjusted odds ratio 0.59. The analysis did not detect an interaction with maternal vaccine assignment.** 95% CI 0.45–0.77.

- Secondary observational analysis within randomized trial · Infants in the Bangladesh maternal vaccination cohort · Infant respiratory follow-up
- Index · Passive immunization · Airway · Symptomatic illness · Symptoms or diary · Syndrome without specified cause · Community or other follow-up · Observational groups
- Comparison — Exclusive versus non-exclusive breastfeeding
- Denominator — 331 infants. Median 15 weeks of exclusive breastfeeding.
- Window — Birth through 24 weeks
- Limits — Feeding was observed and can vary with health and circumstances. This syndrome includes non-influenza illness. The association cannot be attributed to a single component of milk.

[Henkle 2013](SOURCES.md#23249922) · NCT00142389 · [PMID 23249922](https://pubmed.ncbi.nlm.nih.gov/23249922/)

Abstract · Abstract, results

Questions · [Antibody in human milk](ATLAS.md#milk-antibodies)

[Measurement index and dictionary terms](MEASURES.md#dhaka-feeding)

<a id="sa-fc-disease"></a>
### sa-fc-disease · Influenza in relation to post-vaccination complement deposition

**The reported odds ratio for A/H1N1 illness at the study’s complement deposition cut point was 0.10.** P = .01 for the reported cut-point analysis. No cut-point interval extracted.

- Immune correlate analysis within randomized vaccination cohorts · Pregnant participants with and without HIV from the South African maternal vaccination program · Maternal clinical follow-up
- Index · Mixed populations · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Higher vs lower antibody-dependent complement deposition at the study cut point
- Denominator — 11 A/H1N1 illnesses in the secondary analysis of 283 participants. Five of the 23 influenza illnesses of any type occurred in the vaccine group.
- Window — Surveillance through six months postpartum
- Limits — The score threshold was selected in the study and the number of illnesses was small. The continuous score analysis has a different odds ratio. The association does not establish protection for an individual.

[Motsoeneng 2024](SOURCES.md#38743692) · SA-MATERNAL-FC · [PMID 38743692](https://pubmed.ncbi.nlm.nih.gov/38743692/)

Article and tables · Results, group 1 illness analysis and Figure 2, cut-point comparison

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza)

[Measurement index and dictionary terms](MEASURES.md#sa-fc-disease)

<a id="cart-infections-early"></a>
### cart-infections-early · Participants with an infection early after treatment

**6 of 31 had infections. Four were related to a catheter and two were viral.** Descriptive result. No interval was extracted.

- Prospective clinical cohort with immune follow-up · Children and young adults with acute lymphoblastic leukemia receiving CD19-directed cellular therapy · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Clinical assessment · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Observed events without an untreated comparison
- Denominator — 31 evaluable participants from 34 treated. Three early deaths precluded follow-up.
- Window — First 28 days after infusion
- Limits — Table 1 and the text disagree about the respiratory virus. The early period also includes intensive medical care and other treatment effects.

[Deyà-Martínez 2021](SOURCES.md#32801317) · BARCELONA-CART19 · [PMID 32801317](https://pubmed.ncbi.nlm.nih.gov/32801317/)

Article and tables · Table 1 note f and infection results

> Source note · The abstract describes no severe infections. Table 1 note g describes two later infections as severe and the results describe two admissions. The table and narrative also disagree about one early respiratory virus. Only the common clinical categories are used here.

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

[Measurement index and dictionary terms](MEASURES.md#cart-infections-early)

<a id="cart-infections-late"></a>
### cart-infections-late · Participants with subsequent infection during ongoing response

**7 of 31 had a later infection. Two required admission.** Descriptive result. No interval was extracted.

- Prospective clinical cohort with immune follow-up · Children and young adults with acute lymphoblastic leukemia receiving CD19-directed cellular therapy · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Clinical assessment · Broad infection grouping · Therapy or care strategy · One series or uncontrolled exposure
- Comparison — Observed events without an untreated comparison
- Denominator — 31 evaluable participants from 34 treated. Three early deaths precluded follow-up.
- Window — After day 28 during persistent cell activity without relapse
- Limits — Risk time differs across patients. The later interval only includes time with functional treatment and no relapse. The same person could contribute to both intervals.

[Deyà-Martínez 2021](SOURCES.md#32801317) · BARCELONA-CART19 · [PMID 32801317](https://pubmed.ncbi.nlm.nih.gov/32801317/)

Article and tables · Table 1 note g and infection results

> Source note · The abstract describes no severe infections. Table 1 note g describes two later infections as severe and the results describe two admissions. The table and narrative also disagree about one early respiratory virus. Only the common clinical categories are used here.

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

[Measurement index and dictionary terms](MEASURES.md#cart-infections-late)

<a id="myeloma-serious"></a>
### myeloma-serious · Serious infection episodes

**19 episodes over 449 patient-months versus 38 over 470 patient-months.** P = 0.019.

- Randomized double-blind multicenter replacement trial with pretrial immunization · Adults with stable plateau-phase multiple myeloma · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Serious or severe illness · Defined study endpoint · Broad infection grouping · Assigned prevention or vaccine · Randomized groups
- Comparison — Intravenous immunoglobulin versus albumin placebo
- Denominator — 82 randomized participants contributing 919 patient-months
- Window — One year
- Limits — Episodes can recur. Only 60 of the 82 participants completed the year. Background myeloma care has changed since this trial.

[Chapel 1994](SOURCES.md#7909099) · UK-MYELOMA-IVIG · [PMID 7909099](https://pubmed.ncbi.nlm.nih.gov/7909099/)

Abstract · Abstract, serious infection results

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

[Measurement index and dictionary terms](MEASURES.md#myeloma-serious)

<a id="myeloma-invasive"></a>
### myeloma-invasive · Episodes of septicemia or pneumonia

**No episodes with immunoglobulin versus 10 with placebo.** P = 0.002.

- Randomized double-blind multicenter replacement trial with pretrial immunization · Adults with stable plateau-phase multiple myeloma · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Burden or frequency · Defined study endpoint · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — Intravenous immunoglobulin versus albumin placebo
- Denominator — 82 randomized participants, allocation counts unavailable in abstract
- Window — One year
- Limits — These events can also contribute to the serious infection outcome. The abstract does not provide an organism-level breakdown.

[Chapel 1994](SOURCES.md#7909099) · UK-MYELOMA-IVIG · [PMID 7909099](https://pubmed.ncbi.nlm.nih.gov/7909099/)

Abstract · Abstract, septicemia and pneumonia results

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

[Measurement index and dictionary terms](MEASURES.md#myeloma-invasive)

<a id="ra-air"></a>
### ra-air · Severe infections and their relation to pretreatment IgG

**82 infections in 78 people, or 5.0 episodes per 100 patient-years. The adjusted odds ratio for lower baseline IgG was 4.9.** 95% CI 1.6–15.2 for the odds ratio.

- Prospective registry with risk factor analysis · French registry participants with rheumatoid arthritis exposed to rituximab · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Defined study endpoint · Broad infection grouping · Earlier immune marker · Marker-defined groups
- Comparison — Event frequency during therapy and variation by pretreatment IgG
- Denominator — 1,303 with follow-up from three months onward, contributing 1,629 patient-years
- Window — Mean 1.2 years, SD 0.8
- Limits — The rate and the odds ratio have different denominators. Chronic illness and disease manifestations were also associated with the outcome. The registry lacks a randomized unexposed group.

[Gottenberg 2010](SOURCES.md#20506353) · AIR-RA · [PMID 20506353](https://pubmed.ncbi.nlm.nih.gov/20506353/)

Abstract · Abstract, results

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

[Measurement index and dictionary terms](MEASURES.md#ra-air)

<a id="rheum-igg"></a>
### rheum-igg · Serious infection events per 100 person-years

**The authors report 281 serious infections in 176 people overall. Rates per 100 person-years were 16.4 with low baseline IgG, 21.3 after developing low IgG and 9.7 with normal IgG.** 95% CIs 10.0–25.3, 14.3–30.6 and 8.5–11.0. See the source note on event totals.

- Retrospective longitudinal single-center cohort · Rituximab-treated patients with rheumatic diseases, including 507 with rheumatoid arthritis · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Observational groups
- Comparison — Baseline low IgG, later low IgG and normal IgG during treatment
- Denominator — 700 patients. The three reported rates use 122.1, 136.0 and 2,457.1 person-years respectively.
- Window — During treatment and subsequent clinical follow-up
- Limits — Grouping used post-treatment measurements. Prior illness, steroids and underlying disease may differ. Table 4 lists time before developing low IgG separately.

[Md Yusof 2019](SOURCES.md#31131994) · LEEDS-RTX · [PMID 31131994](https://pubmed.ncbi.nlm.nih.gov/31131994/)

Article and tables · Results and Table 4, IgG rows

> Source note · The text gives 281 serious infections. The four IgG columns of Table 4 do not sum to that total. Each rate is shown as published. No overall rate is reconstructed from the columns.

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

[Measurement index and dictionary terms](MEASURES.md#rheum-igg)

<a id="siga-history"></a>
### siga-history · Recurrent infection and pneumonia in the selective IgA deficiency group

**Both histories were more frequent in those classified as nonresponders.** P = 0.034 for recurrent infection and P = 0.003 for pneumonia. No counts by response stratum in abstract.

- Cross-sectional clinical comparison including a vaccine response test · Patients with selective IgA deficiency or ataxia-telangiectasia · Clinical records
- Index · Inborn disorder · Clinical follow-up · Clinical history · Records, registry or codes · Broad infection grouping · Clinical history or selected cases · Marker-defined groups
- Comparison — Inadequate versus adequate antibody response
- Denominator — 43 patients with selective IgA deficiency
- Window — Clinical history reviewed in a cross-sectional study
- Limits — The infections may have prompted testing. Cross-sectional association does not establish prospective discrimination.

[Khanmohammadi 2022](SOURCES.md#35135457) · PMID-35135457 · [PMID 35135457](https://pubmed.ncbi.nlm.nih.gov/35135457/)

Abstract · Abstract, clinical histories

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-history)

<a id="siga-history-other"></a>
### siga-history-other · Recurrent infection history and vaccine response

**Recurrent respiratory infections were reported in 50% of the full clinic series. The authors found no relationship between recurrent infections and vaccine responses in those tested.** No contrast interval reported in the abstract.

- Clinical history and immunization survey · Children and adults with low IgA referred to an immunology clinic · Clinic records
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Broad infection grouping · Clinical history or selected cases · Marker-defined groups
- Comparison — Clinical history in relation to antibody response
- Denominator — 52 immunized among 127 clinic patients aged 2–67 years
- Window — Prior clinical history at referral
- Limits — Selection for testing, the historical outcome definition and the size of the tested subset matter for comparison with the other survey.

[Edwards 2004](SOURCES.md#15093556) · PMID-15093556 · [PMID 15093556](https://pubmed.ncbi.nlm.nih.gov/15093556/)

Abstract · Abstract, clinical correlates

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-history-other)

<a id="siga-nasal-history"></a>
### siga-nasal-history · Upper respiratory infection history by tissue pattern

**The authors reported more infections with sparse local antibody-producing cells and fewer where IgG- and IgM-producing cells predominated.** No contrast interval reported in the abstract.

- Blinded histological assessment and clinical history · Adults with selective IgA deficiency · Clinical history
- Index · Inborn disorder · Airway · Clinical history · Recorded clinical history · Syndrome without specified cause · Clinical history or selected cases · Marker-defined groups
- Comparison — Histories grouped by the nasal cell pattern
- Denominator — 15 biopsy specimens
- Window — At biopsy and clinical examination
- Limits — The abstract does not give subgroup counts or establish the order of illness and sampling.

[Brandtzaeg 1987](SOURCES.md#3570518) · PMID-3570518 · [PMID 3570518](https://pubmed.ncbi.nlm.nih.gov/3570518/)

Abstract · Abstract, clinical examination

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-nasal-history)

<a id="siga-registry"></a>
### siga-registry · At least one coded infection in hospital care

**36.1% versus 18.8% had a recorded infection. Respiratory diagnoses occurred in 17.8% versus 6.3%.** No contrast interval reported in the abstract.

- Nationwide linkage to inpatient and hospital outpatient records · Individuals identified by low serum IgA in six Swedish university hospitals and matched population controls · Hospital diagnoses
- Index · Inborn disorder · Clinical follow-up · Any infection · Records, registry or codes · Broad infection grouping · Established immune alteration · Observational groups
- Comparison — Low IgA versus population controls
- Denominator — 2,100 with low IgA and 18,653 matched controls
- Window — Hospital infection records in 2001–2010
- Limits — Care outside hospital is missing. People who were tested for IgA may differ in referral patterns. Neither mucosal histology nor vaccine responses were measured here.

[Ludvigsson 2016](SOURCES.md#26739713) · SWEDEN-IGA · [PMID 26739713](https://pubmed.ncbi.nlm.nih.gov/26739713/)

Abstract · Abstract, unadjusted proportions

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-registry)

<a id="xla-followup"></a>
### xla-followup · Participants with no reported infection during the study

**21% with common variable immunodeficiency and 24% with X-linked agammaglobulinemia remained free of reported infections.** No contrast interval reported in the abstract.

- Multicenter prospective cohort on antibody replacement · People with common variable immunodeficiency or X-linked agammaglobulinemia in specialist care · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Any infection · Clinical assessment · Broad infection grouping · Established immune alteration · Observational groups
- Comparison — Diagnosis groups during follow-up
- Denominator — 201 with CVID and 101 with X-linked agammaglobulinemia, contributing 1,365 patient-years
- Window — Five years
- Limits — The observation combines infection types and does not measure an effect of influenza vaccination. Disease history and replacement treatment differ across participants.

[Quinti 2011](SOURCES.md#21365217) · ITALY-IG · [PMID 21365217](https://pubmed.ncbi.nlm.nih.gov/21365217/)

Abstract · Abstract, overall infection burden

Questions · [T cells and supplied antibodies](ATLAS.md#xla-followup)

[Measurement index and dictionary terms](MEASURES.md#xla-followup)

<a id="xla-pneumonia"></a>
### xla-pneumonia · Pneumonia during replacement follow-up

**Episodes decreased after replacement began. Levels of trough IgG generally did not distinguish those with pneumonia, except among people with persistently very low concentrations.** No contrast interval reported in the abstract.

- Multicenter prospective cohort on antibody replacement · People with common variable immunodeficiency or X-linked agammaglobulinemia in specialist care · Clinical follow-up
- Index · Inborn disorder · Lung · Symptomatic illness · Clinical assessment · Syndrome without specified cause · Established immune alteration · Within-person change
- Comparison — Before and after replacement and by trough antibody during care
- Denominator — 201 with CVID and 101 with X-linked agammaglobulinemia, contributing 1,365 patient-years
- Window — Five years
- Limits — This accounts for the same cohort as the overall infection summary. Before-and-after comparisons are affected by changes in clinical care.

[Quinti 2011](SOURCES.md#21365217) · ITALY-IG · [PMID 21365217](https://pubmed.ncbi.nlm.nih.gov/21365217/)

Abstract · Abstract, pneumonia incidence

Questions · [T cells and supplied antibodies](ATLAS.md#xla-followup)

[Measurement index and dictionary terms](MEASURES.md#xla-pneumonia)

<a id="xla-periods"></a>
### xla-periods · Trough IgG observed during periods without breakthrough bacterial infections

**Reported values varied from 5 to 17 g/L in CVID and from 8 to 13 g/L in X-linked agammaglobulinemia.** Descriptive result. No interval was extracted.

- Longitudinal single-center cohort with treatment adjusted according to clinical events · Patients with common variable immunodeficiency and a smaller comparison group with X-linked agammaglobulinemia · Serum and clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Clinical history · Clinical assessment · Broad infection grouping · Established immune alteration · Descriptive follow-up
- Comparison — Individual infection-free periods during replacement
- Denominator — 90 people with CVID. Comparison group size unavailable in abstract.
- Window — Observation program spanning 22 years
- Limits — Treatment was explicitly changed in response to infections. These observed ranges do not establish clinical targets or isolate a protective threshold.

[Lucas 2010](SOURCES.md#20471071) · OXFORD-IG · [PMID 20471071](https://pubmed.ncbi.nlm.nih.gov/20471071/)

Abstract · Abstract, follow-up results

Questions · [T cells and supplied antibodies](ATLAS.md#xla-followup)

[Measurement index and dictionary terms](MEASURES.md#xla-periods)

<a id="myeloma-cohort-stage"></a>
### myeloma-cohort-stage · Serious infection rates across periods of disease activity

**Relapsed or progressive disease had 30 episodes in 15.8 person-years (1.90 per year), plateau disease 27 in 55.7 (0.49) and induction 21 in 13.3 (1.58).** P &lt; .001 for each active phase vs plateau. No interval for the contrasts extracted.

- Prospective infection monitoring with immunization substudy · People with myeloma, predominantly in plateau phase · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Serious or severe illness · Clinical assessment · Broad infection grouping · Disease cohort under follow-up · Observational groups
- Comparison — Relapsed or progressive disease and induction compared separately with plateau phase
- Denominator — 102 people contributed 84.8 person-years. There were 78 serious episodes among 49 people.
- Window — One to 25 months before immunization or the end of observation
- Limits — The definition combines moderate and major infections. Follow-up includes repeated events. Disease, previous treatment and time since diagnosis can vary together.

[Hargreaves 1995](SOURCES.md#7730490) · UK-MYELOMA-COHORT · [PMID 7730490](https://pubmed.ncbi.nlm.nih.gov/7730490/)

Article and tables · Results, infection incidence and rates by disease phase, Tables 1–2

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

[Measurement index and dictionary terms](MEASURES.md#myeloma-cohort-stage)

<a id="alaska-core"></a>
### alaska-core · At least one new positive core antibody result in the vaccinated cohort

**16 of 1,351 initial responders (1%) had a positive result, transient in 10 and persistent in 6.** Descriptive result. No interval was extracted.

- Extended longitudinal cohort with booster subsamples and modeling · Children and adults who responded to hepatitis B vaccination in Alaska in 1981–1982 · Serum
- Index · Healthy volunteers · Blood or serum · Detection or carriage · Laboratory detection · Viral · Community or other follow-up · Descriptive follow-up
- Comparison — Clinical and serologic follow-up without a contemporary unvaccinated group
- Denominator — 1,351 original responders, with varying lengths of observation
- Window — Up to 41 years following primary vaccination
- Limits — Incomplete and intermittent sampling may miss infections. The serologic endpoint includes transient results and differs from symptomatic disease.

[Steinberg 2026](SOURCES.md#42319091) · ALASKA-HEPB · [PMID 42319091](https://pubmed.ncbi.nlm.nih.gov/42319091/)

Article and tables · Table 3 and accompanying clinical review

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Measurement index and dictionary terms](MEASURES.md#alaska-core)

<a id="alaska-disease"></a>
### alaska-disease · Acute symptomatic or chronic hepatitis among core antibody converters

**Review identified no symptomatic acute hepatitis and no chronic hepatitis B in these 16 participants.** Descriptive result. No interval was extracted.

- Extended longitudinal cohort with booster subsamples and modeling · Children and adults who responded to hepatitis B vaccination in Alaska in 1981–1982 · Medical records and follow-up testing
- Index · Healthy volunteers · Clinical follow-up · Course after diagnosis · Clinical assessment · Viral · Course in diagnosed cases · Descriptive follow-up
- Comparison — Disease course after serologic evidence of infection
- Denominator — 16 participants with a positive core antibody result
- Window — Cohort follow-up through year 41
- Limits — The finding is conditional on detection and review of the small group of converters. It does not establish zero risk in other populations.

[Steinberg 2026](SOURCES.md#42319091) · ALASKA-HEPB · [PMID 42319091](https://pubmed.ncbi.nlm.nih.gov/42319091/)

Article and tables · Table 3, clinical review and abstract results

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Measurement index and dictionary terms](MEASURES.md#alaska-disease)

<a id="menc-breakthrough"></a>
### menc-breakthrough · Cases meeting the study definition of vaccine failure

**53 of 462 with vaccination histories had disease at least ten days after the last scheduled vaccine dose.** Descriptive result. No interval was extracted.

- National case surveillance with an immune substudy · People with laboratory-confirmed group C meningococcal disease in England and Wales who were eligible for vaccination · Clinical surveillance
- Index · Mixed populations · Clinical follow-up · New event · Clinical and laboratory criteria · Bacterial · Clinical history or selected cases · Selected cases
- Comparison — Vaccination status among confirmed cases
- Denominator — 465 eligible cases, vaccination history known for 462
- Window — January 2000 through December 2003
- Limits — This fraction is among people with disease. It cannot be used as a risk among vaccinated people or to estimate efficacy without population denominators.

[Auckland 2006](SOURCES.md#17109348) · MEN-C-ENGLAND-WALES · [PMID 17109348](https://pubmed.ncbi.nlm.nih.gov/17109348/)

Abstract · Abstract, case definition and count

Questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Measurement index and dictionary terms](MEASURES.md#menc-breakthrough)

<a id="mil-hbv-events"></a>
### mil-hbv-events · New hepatitis B infection by paired or repeated serologic evidence

**11 of 217 (5.1%) among responders and 46 of 409 (11.2%) among nonresponders. Adjusted hazard ratio 0.51.** 95% CI 0.3–1.0.

- Longitudinal observational cohort with post-vaccination serum testing · US military HIV cohort participants without evidence of hepatitis B at initial assessment · Longitudinal infection surveillance
- Index · Acquired dysfunction · Clinical follow-up · New event · Laboratory detection · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Initial anti-HBs at or above 10 IU/L versus below that criterion
- Denominator — 626 vaccinees with a known response, 2,333 person-years
- Window — Median 3.0 years of follow-up, IQR 1.2–5.4
- Limits — The comparison conditions on a post-vaccine marker. Differences in prior health, exposure, follow-up and HIV treatment can remain. All 57 observed events were in men.

[Landrum 2010](SOURCES.md#19487908) · US-NHS-HBV · [PMID 19487908](https://pubmed.ncbi.nlm.nih.gov/19487908/)

Article and tables · Table 3 panel C and Figure 2

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#mil-hbv-events)

<a id="mil-hbv-chronic"></a>
### mil-hbv-chronic · Persistent surface antigen on two occasions at least six months apart

**No chronic cases among 11 infections in responders versus 16 among 46 infections in nonresponders.** P = 0.02 for this comparison.

- Longitudinal observational cohort with post-vaccination serum testing · US military HIV cohort participants without evidence of hepatitis B at initial assessment · Longitudinal serology
- Index · Acquired dysfunction · Blood or serum · Persistence or clearance · Laboratory detection · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Initial anti-HBs at or above 10 IU/L versus below that criterion
- Denominator — 57 participants with an incident infection and a recorded vaccine response
- Window — Repeated assessment following infection
- Limits — This analysis selects participants with an incident infection. The small denominator precludes a conclusion of complete protection.

[Landrum 2010](SOURCES.md#19487908) · US-NHS-HBV · [PMID 19487908](https://pubmed.ncbi.nlm.nih.gov/19487908/)

Article and tables · Results, chronic HBV infection

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#mil-hbv-chronic)

<a id="mil-hbv-overall"></a>
### mil-hbv-overall · Hepatitis B incidence by recorded vaccination status in the wider cohort

**In an era-stratified analysis the hazard ratio for vaccination was 1.08.** 95% CI 0.8–1.4.

- Longitudinal observational cohort with post-vaccination serum testing · US military HIV cohort participants without evidence of hepatitis B at initial assessment · Longitudinal infection surveillance
- Index · Acquired dysfunction · Clinical follow-up · New event · Laboratory detection · Viral · Community or other follow-up · Observational groups
- Comparison — Any documented vaccination after HIV diagnosis versus none, stratified by era
- Denominator — 1,853 initially eligible participants, including 972 who received vaccine
- Window — Follow-up censored by April 2007
- Limits — The observational exposure includes partial courses. A comparison by recorded vaccination and a comparison restricted to serologic responders estimate different associations.

[Landrum 2010](SOURCES.md#19487908) · US-NHS-HBV · [PMID 19487908](https://pubmed.ncbi.nlm.nih.gov/19487908/)

Article and tables · Table 2 panel A, stratified estimate

Questions · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv)

[Measurement index and dictionary terms](MEASURES.md#mil-hbv-overall)

<a id="measles-later"></a>
### measles-later · Rate of recorded non-measles infections

**Adjusted incidence rate ratio 1.22.** 95% CI 1.14–1.31.

- Matched longitudinal cohort · Children aged 1–15 years in UK primary care records · Primary and hospital care records
- Index · Acquired dysfunction · Clinical follow-up · Burden or frequency · Records, registry or codes · Broad infection grouping · New event after illness · Observational groups
- Comparison — Children following measles versus matched controls
- Denominator — 2,228 with a measles diagnosis and 19,930 matched children without measles
- Window — Days 32–365 after the index date
- Limits — The study relied on clinical codes. Health care contact, vaccination history and household exposure may differ between groups.

[Gadroen 2018](SOURCES.md#30413497) · UK-THIN-MEASLES · [PMID 30413497](https://pubmed.ncbi.nlm.nih.gov/30413497/)

Article and tables · Table 3, primary analysis for days 32–365

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#measles-later)

<a id="measles-admission"></a>
### measles-admission · Rate of hospitalization for any cause over the same period

**Adjusted incidence rate ratio 1.14.** 95% CI 0.88–1.48.

- Matched longitudinal cohort · Children aged 1–15 years in UK primary care records · Primary and hospital care records
- Index · Acquired dysfunction · Clinical follow-up · Health care use · Records, registry or codes · No organism assigned · New event after illness · Observational groups
- Comparison — Children following measles versus matched controls
- Denominator — 2,228 with a measles diagnosis and 19,930 matched children without measles
- Window — Days 32–365 after the index date
- Limits — This is all-cause hospital use. The interval includes appreciable increases and little change. It should not be read as a confirmed infection admission rate.

[Gadroen 2018](SOURCES.md#30413497) · UK-THIN-MEASLES · [PMID 30413497](https://pubmed.ncbi.nlm.nih.gov/30413497/)

Article and tables · Table 3, primary analysis for days 32–365

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#measles-admission)

<a id="measles-berlin"></a>
### measles-berlin · Probability of an infectious diagnosis at a repeat emergency visit

**Risk ratio 1.6 relative to the noninfectious comparison group and 1.3 relative to the other-infection group.** 95% CIs 1.4–2.0 and 1.1–1.6, respectively.

- Matched follow-up with two clinical comparator groups · Children attending nine Berlin pediatric hospitals during the 2014–2015 measles outbreak · Emergency department diagnoses
- Index · Acquired dysfunction · Clinical follow-up · New event · Records, registry or codes · Broad infection grouping · New event after illness · Observational groups
- Comparison — Measles versus prior noninfectious visits and versus prior visits for other infections
- Denominator — 250 children with measles, 502 noninfectious and 498 other-infection controls. Repeat visits from 124, 285 and 311 children, respectively.
- Window — Three years after the first visit
- Limits — The outcome depends on returning to participating hospitals. Several visits can come from one child. Only 182 of the 250 index cases were laboratory confirmed.

[Bühl 2022](SOURCES.md#35813375) · BERLIN-MEASLES · [PMID 35813375](https://pubmed.ncbi.nlm.nih.gov/35813375/)

Article and tables · Tables 1–3 and comparison of diagnoses on repeat visits

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/36160808/) · A corrigendum corrects reversed dates on the axis in Figure 1. The analysis here uses the corrected article and the results tables.

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#measles-berlin)

<a id="rtss-clinical"></a>
### rtss-clinical · Recurrent clinical malaria meeting the primary fever and parasitemia definition or severe disease criteria

**6,616 episodes with booster, 7,396 without booster and 9,585 in controls. Corresponding efficacy estimates versus controls were 36.3% and 28.3%.** 95% CIs 31.8–40.5% and 23.3–32.9%.

- Randomized multicenter comparison with passive case surveillance · Children aged 5–17 months at enrollment in the African phase 3 trial · Clinical follow-up
- Index · Healthy volunteers · Clinical follow-up · Burden or frequency · Clinical and laboratory criteria · Parasitic · Assigned prevention or vaccine · Randomized groups
- Comparison — Primary series with booster and primary series without booster, each versus the control group
- Denominator — 8,922 children in this age group, modified intention-to-treat analysis
- Window — Median 48.2 months from first vaccination, IQR 39.4–50.1
- Limits — Multiple episodes can come from one child. The comparisons share controls and do not estimate a direct contrast between the two vaccination schedules.

[RTS,S 2015](SOURCES.md#25913272) · NCT00866619 · [PMID 25913272](https://pubmed.ncbi.nlm.nih.gov/25913272/)

Article and tables · Table 1 and Methods, primary case definition

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/26169866/) · The Lancet links a Department of Error item in volume 386, page 30. The scope could not be established from the indexed notice. Values here follow the posted article, Tables 1 and 2.

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial) · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#rtss-clinical)

<a id="rtss-severe"></a>
### rtss-severe · Children with at least one episode meeting the primary severe malaria definition

**116 children with booster, 169 without booster and 171 in controls. Efficacy estimates versus controls were 32.2% and 1.1%.** 95% CIs 13.7–46.9% and −23.0 to 20.5%.

- Randomized multicenter comparison with passive case surveillance · Children aged 5–17 months at enrollment in the African phase 3 trial · Clinical follow-up
- Index · Healthy volunteers · Clinical follow-up · Serious or severe illness · Clinical and laboratory criteria · Parasitic · Assigned prevention or vaccine · Randomized groups
- Comparison — Primary series with booster and primary series without booster, each versus the control group
- Denominator — 8,922 children in this age group, modified intention-to-treat analysis
- Window — Median 48.2 months from first vaccination, IQR 39.4–50.1
- Limits — This analysis counts affected children. Severe episodes may also enter the overall clinical malaria outcome. A separate younger infant stratum is excluded here.

[RTS,S 2015](SOURCES.md#25913272) · NCT00866619 · [PMID 25913272](https://pubmed.ncbi.nlm.nih.gov/25913272/)

Article and tables · Table 2, children aged 5–17 months

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/26169866/) · The Lancet links a Department of Error item in volume 386, page 30. The scope could not be established from the indexed notice. Values here follow the posted article, Tables 1 and 2.

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial)

[Measurement index and dictionary terms](MEASURES.md#rtss-severe)

<a id="junju-mbc-event"></a>
### junju-mbc-event · First subsequent clinical malaria episode by baseline memory B-cell breadth

**Age-adjusted hazard ratio 0.24. After also accounting for baseline asymptomatic parasitemia the hazard ratio was 0.34.** 95% CIs 0.07–0.84 and 0.09–1.27, respectively.

- Immune sampling before a season of prospective weekly malaria surveillance · Kenyan children aged 1–12 years with prior clinical malaria in the Junju cohort · Clinical surveillance
- Index · Mixed populations · Clinical follow-up · New event · Clinical and laboratory criteria · Parasitic · Earlier immune marker · Marker-defined groups
- Comparison — At least three recognized antigens versus none
- Denominator — 90 with memory B-cell data. 12 in the broadest category and 55 in the reference category.
- Window — Weekly surveillance during the next transmission season
- Limits — The estimate is sensitive to adjustment. Baseline parasitemia may be related to recent exposure, the measurement and subsequent disease. Multiple immune measures were tested.

[Jahnmatz 2022](SOURCES.md#35355994) · JUNJU-2016 · [PMID 35355994](https://pubmed.ncbi.nlm.nih.gov/35355994/)

Article and tables · Table 3, memory B-cell breadth and Figure 5

Questions · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort)

[Measurement index and dictionary terms](MEASURES.md#junju-mbc-event)

<a id="junju-ab-event"></a>
### junju-ab-event · First subsequent clinical malaria episode by baseline circulating antibody breadth

**Hazard ratio 0.24 after adjustment for age and baseline asymptomatic parasitemia.** 95% CI 0.07–0.84.

- Immune sampling before a season of prospective weekly malaria surveillance · Kenyan children aged 1–12 years with prior clinical malaria in the Junju cohort · Clinical surveillance
- Index · Mixed populations · Clinical follow-up · New event · Clinical and laboratory criteria · Parasitic · Earlier immune marker · Marker-defined groups
- Comparison — At least three recognized antigens versus none
- Denominator — 96 selected children. Model-specific denominator not listed in Table 3.
- Window — Weekly surveillance during the next transmission season
- Limits — This model reuses the same cohort and outcome as the memory cell analysis. Comparing significance across models cannot demonstrate superiority of one marker.

[Jahnmatz 2022](SOURCES.md#35355994) · JUNJU-2016 · [PMID 35355994](https://pubmed.ncbi.nlm.nih.gov/35355994/)

Article and tables · Table 3, antibody breadth and Figure 5

Questions · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort)

[Measurement index and dictionary terms](MEASURES.md#junju-ab-event)

<a id="sps-zoster"></a>
### sps-zoster · Confirmed herpes zoster in the efficacy analysis

**315 vs 642 confirmed cases. Rates were 5.42 vs 11.12 per 1,000 person-years. Estimated reduction 51.3%.** 95% CI 44.2–57.6%.

- Randomized double-blind efficacy trial · Adults aged 60 years and older in the Shingles Prevention Study · Active clinical surveillance
- Index · Healthy volunteers · Clinical follow-up · Reactivation · Surveillance · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Live zoster vaccine versus placebo
- Denominator — 38,546 enrolled, 19,254 vs 19,247 in the modified efficacy analysis.
- Window — Median surveillance 3.12 years. Efficacy follow-up excluded the first 30 days.
- Limits — The efficacy analysis and the analysis of immune responses during zoster used different case sets. This is a historical study of a live formulation.

[Oxman 2005](SOURCES.md#15930418) · SHINGLES-PREVENTION · [PMID 15930418](https://pubmed.ncbi.nlm.nih.gov/15930418/)

Article and tables · Results, incidence of herpes zoster, and Figure 1

Questions · [Recall in older adults](ATLAS.md#zoster-age)

[Measurement index and dictionary terms](MEASURES.md#sps-zoster)

<a id="sps-neuralgia"></a>
### sps-neuralgia · Postherpetic neuralgia in the trial efficacy analysis

**27 vs 80 cases of pain rated at least 3 of 10 persisting or appearing beyond 90 days from rash onset. Rates were 0.46 vs 1.38 per 1,000 person-years. Estimated reduction 66.5%.** 95% CI 47.5–79.2%.

- Randomized double-blind efficacy trial · Adults aged 60 years and older in the Shingles Prevention Study · Active clinical surveillance
- Index · Healthy volunteers · Clinical follow-up · Organ complication · Defined study endpoint · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Live zoster vaccine versus placebo
- Denominator — 38,546 enrolled, 19,254 vs 19,247 in the modified efficacy analysis.
- Window — Median surveillance 3.12 years. Efficacy follow-up excluded the first 30 days.
- Limits — The comparison uses the trial population, so preventing zoster itself can contribute to the difference. It does not isolate pain prevention conditional on an episode.

[Oxman 2005](SOURCES.md#15930418) · SHINGLES-PREVENTION · [PMID 15930418](https://pubmed.ncbi.nlm.nih.gov/15930418/)

Article and tables · Table 3, all participants, prespecified pain endpoint

Questions · [Recall in older adults](ATLAS.md#zoster-age)

[Measurement index and dictionary terms](MEASURES.md#sps-neuralgia)

<a id="pertussis-clinical"></a>
### pertussis-clinical · Odds of PCR-confirmed pertussis according to childhood vaccine history

**The reported odds ratio for acellular relative to whole-cell priming was 5.63.** 95% CI 2.55–12.46.

- Case-control analysis with test-negative and matched community comparators · Adolescents aged 10–17 years in a Northern California health system who received four pertussis-containing vaccines in early childhood · Respiratory testing and health records
- Index · Healthy volunteers · Airway · New event · Clinical and laboratory criteria · Bacterial · Community or other follow-up · Observational groups
- Comparison — Four acellular versus four whole-cell childhood vaccinations
- Denominator — 138 PCR-positive cases, 899 PCR-negative controls and 54,339 matched health system controls
- Window — 2010–2011 outbreak in adolescents born in 1994–1999
- Limits — The abstract describes two control sets without reporting both estimates separately. Birth year, testing practice and later vaccination remain important when interpreting this historical contrast.

[Klein 2013](SOURCES.md#23690518) · KPNC-PERTUSSIS · [PMID 23690518](https://pubmed.ncbi.nlm.nih.gov/23690518/)

Abstract · Abstract, results

Questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

[Measurement index and dictionary terms](MEASURES.md#pertussis-clinical)

<a id="flu-watch-serology"></a>
### flu-watch-serology · Fourfold or greater increase in influenza antibody titer across a season

**205 of 1,431 paired observations (14%) met the fourfold-rise criterion for the dominant influenza A strain.** Descriptive result. No interval was extracted.

- Prospective population cohort with baseline functional immune assessment · Community participants aged five years or older under influenza surveillance, including some with chronic illness · Blood
- Index · Community cohort · Blood or serum · Detection or carriage · Laboratory detection · Viral · Community or other follow-up · Within-person change
- Comparison — End-of-season versus pre-season result
- Denominator — 1,431 of 1,703 baseline observations had paired sera (84%)
- Window — Across each observed influenza season
- Limits — This definition can miss infections without a sufficient antibody rise. The study found no clear difference in serologic infection rates by baseline cellular response.

[Hayward 2015](SOURCES.md#25844934) · FLU-WATCH · [PMID 25844934](https://pubmed.ncbi.nlm.nih.gov/25844934/)

Author manuscript · Manuscript, Results, observation sets and Table 1

> Catalog note · The repository manuscript gives the numbers of people, observations across seasons, paired sera and illness reports separately. A person may contribute to more than one season.

Questions · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

[Measurement index and dictionary terms](MEASURES.md#flu-watch-serology)

<a id="flu-watch-illness"></a>
### flu-watch-illness · Symptomatic PCR-positive influenza A among those with evidence of infection

**35 of 205 (17.1%) had virus detected on an illness swab. Adjusted odds ratio 0.27 with versus without the baseline cellular response.** 95% CI 0.11–0.68. P = .005.

- Prospective population cohort with baseline functional immune assessment · Community participants aged five years or older under influenza surveillance, including some with chronic illness · Symptom follow-up and respiratory testing
- Index · Community cohort · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Presence versus absence of the study’s baseline nucleoprotein-specific T-cell response
- Denominator — 205 observations with serologic evidence of infection. Participants returned illness reports for 1,877 of 2,289 person-weeks (82%).
- Window — Follow-up during the corresponding influenza season
- Limits — Swabs were collected during reported illness. The association combines symptom reporting and detection in a group defined by serology. It does not directly measure prevention of acquisition.

[Hayward 2015](SOURCES.md#25844934) · FLU-WATCH · [PMID 25844934](https://pubmed.ncbi.nlm.nih.gov/25844934/)

Author manuscript · Manuscript, Results and Table 1, symptomatic nasal detection

> Catalog note · The repository manuscript gives the numbers of people, observations across seasons, paired sera and illness reports separately. A person may contribute to more than one season.

Questions · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

[Measurement index and dictionary terms](MEASURES.md#flu-watch-illness)

<a id="activate-first"></a>
### activate-first · At least one new infection after discharge

**18 of 72 (25.0%) versus 33 of 78 (42.3%). Hazard ratio 0.55.** 95% CI 0.31–0.97.

- ACTIVATE randomized double-blind trial, interim report · Older adults receiving BCG or placebo at discharge from hospital in Greece · Clinical follow-up
- Index · Disease cohort · Clinical follow-up · New event · Defined study endpoint · Broad infection grouping · Assigned prevention or vaccine · Randomized groups
- Comparison — BCG vaccination versus placebo
- Denominator — 72 versus 78 in the interim analysis
- Window — Within twelve months of discharge
- Limits — This interim analysis comprised 150 of 198 participants in the intention-to-treat population. Forty-eight had not completed follow-up. The outcome combined several clinical syndromes.

[Giamarellos-Bourboulis 2020](SOURCES.md#32941801) · NCT03296423 · [PMID 32941801](https://pubmed.ncbi.nlm.nih.gov/32941801/)

Article and tables · Table 2, first row and Figure 2

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#activate-first)

<a id="activate-return"></a>
### activate-return · Second infection during follow-up

**5 of 72 versus 9 of 78. Hazard ratio 0.59.** 95% CI 0.20–1.77.

- ACTIVATE randomized double-blind trial, interim report · Older adults receiving BCG or placebo at discharge from hospital in Greece · Clinical follow-up
- Index · Disease cohort · Clinical follow-up · Recurrence or reinfection · Defined study endpoint · Broad infection grouping · Assigned prevention or vaccine · Randomized groups
- Comparison — BCG vaccination versus placebo
- Denominator — 72 versus 78 in the interim analysis
- Window — Within twelve months of discharge
- Limits — This counts people reaching a second event in the original groups. The analysis is small and conditional on surviving long enough for recurrence.

[Giamarellos-Bourboulis 2020](SOURCES.md#32941801) · NCT03296423 · [PMID 32941801](https://pubmed.ncbi.nlm.nih.gov/32941801/)

Article and tables · Table 2, second infection

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#activate-return)

<a id="bcg-respiratory"></a>
### bcg-respiratory · Cumulative incidence of a respiratory infection requiring medical intervention

**29 versus 24 cases. Cumulative incidence 0.029 versus 0.024. Subdistribution hazard ratio 1.26.** 98.2% CI 0.65–2.44.

- Multicenter randomized placebo-controlled respiratory infection trial · Volunteers aged 60 or older during the COVID-19 pandemic · Clinical surveillance
- Index · Healthy volunteers · Clinical follow-up · Health care use · Defined study endpoint · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — BCG vaccination versus placebo
- Denominator — 1,008 versus 1,006 randomized adults
- Window — Twelve months
- Limits — The low incidence limits precision. This endpoint requires care and can miss milder illness. The competing-risk analysis estimates the cumulative incidence over time.

[Moorlag 2022](SOURCES.md#35247264) · NCT04417335 · [PMID 35247264](https://pubmed.ncbi.nlm.nih.gov/35247264/)

Article and tables · Figure 2A and results, clinically relevant respiratory tract infections

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#bcg-respiratory)

<a id="prime-covid"></a>
### prime-covid · COVID-19 events

**129 versus 115 events. Subdistribution hazard ratio 1.12.** 95% CI 0.87–1.44.

- BCG-PRIME randomized trial · Older Dutch participants with comorbidities, median age 69 · Clinical and laboratory surveillance
- Index · Disease cohort · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — BCG versus placebo
- Denominator — 3,058 versus 3,054 randomized participants
- Window — 182 days
- Limits — The trial separately counted asymptomatic infections. The primary endpoint and follow-up period differ from the post-discharge trial.

[Koekenbier 2023](SOURCES.md#36736662) · NCT04537663 · [PMID 36736662](https://pubmed.ncbi.nlm.nih.gov/36736662/)

Article and tables · Table 2, COVID-19 row

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#prime-covid)

<a id="prime-admit"></a>
### prime-admit · COVID-19-related admissions

**18 versus 21 admissions. Subdistribution hazard ratio 0.86.** 95% CI 0.46–1.61.

- BCG-PRIME randomized trial · Older Dutch participants with comorbidities, median age 69 · Clinical and laboratory surveillance
- Index · Disease cohort · Clinical follow-up · Health care use · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — BCG versus placebo
- Denominator — 3,058 versus 3,054 randomized participants
- Window — 182 days
- Limits — Few admissions occurred and the interval spans sizeable effects in both directions. These events can also enter the primary outcome.

[Koekenbier 2023](SOURCES.md#36736662) · NCT04537663 · [PMID 36736662](https://pubmed.ncbi.nlm.nih.gov/36736662/)

Article and tables · Table 2, admission row

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

[Measurement index and dictionary terms](MEASURES.md#prime-admit)

<a id="hct-ipd"></a>
### hct-ipd · Patients with invasive pneumococcal disease

**11 people had 13 episodes. Ten people developed disease before vaccination. The median time to the first episode was 686 days.** Time to first episode ranged from 10 to 3,040 days.

- Retrospective cohort · Allogeneic transplant recipients at a Japanese hospital · Clinical records
- Index · Acquired dysfunction · Clinical follow-up · Serious or severe illness · Records, registry or codes · Bacterial · Care after immune reconstitution · Selected cases
- Comparison — Documented vaccination history among invasive cases
- Denominator — 1,091 transplant recipients
- Window — April 2005 through December 2018
- Limits — Vaccination eligibility varied over time. The case series does not provide comparable observed time in vaccinated and unvaccinated states.

[Konishi 2021](SOURCES.md#33846960) · PMID-33846960 · [PMID 33846960](https://pubmed.ncbi.nlm.nih.gov/33846960/)

Abstract · Abstract, results

Questions · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

[Measurement index and dictionary terms](MEASURES.md#hct-ipd)

<a id="sickle-ipd"></a>
### sickle-ipd · Invasive pneumococcal disease after transplant

**Three participants had bacteremia with sepsis. None had received a post-transplant pneumococcal vaccine before illness. One also had meningitis and died.** Descriptive result. No interval was extracted.

- Retrospective clinical cohort · Children and young adults with sickle cell disease undergoing first allogeneic transplantation at two centers · Clinical records and microbiology
- Index · Acquired dysfunction · Clinical follow-up · Serious or severe illness · Clinical and laboratory criteria · Bacterial · Care after immune reconstitution · Descriptive follow-up
- Comparison — Documented invasive illness after transplantation
- Denominator — 182 recipients of allogeneic transplantation
- Window — First 365 days
- Limits — Only three events were reported. The role of pre-existing splenic dysfunction, transplant history and time to vaccination cannot be separated. Serotypes were unavailable.

[Hijano 2026](SOURCES.md#42411720) · STAR-HCT · [PMID 42411720](https://pubmed.ncbi.nlm.nih.gov/42411720/)

Abstract · Abstract, first-year events

Questions · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

[Measurement index and dictionary terms](MEASURES.md#sickle-ipd)

<a id="ipex-infections"></a>
### ipex-infections · Recorded infection frequency during immunosuppression

**The reported direction was upward, but the comparison was inconclusive.** P = 0.627. The text does not provide a corresponding interval.

- Multicenter retrospective review of disease course during care · Patients with genetically confirmed IPEX from 38 institutions · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Burden or frequency · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Within-person change
- Comparison — Before versus during immunosuppression
- Denominator — 34 managed with immunosuppression without transplantation out of 96 reported patients
- Window — Median follow-up four years, range one month to 25 years
- Limits — Follow-up and treatment varied widely. Hospitalizations also included disease complications, so the combined hospitalization count cannot serve as an infection rate.

[Barzaghi 2018](SOURCES.md#29241729) · IPEX-INTERNATIONAL · [PMID 29241729](https://pubmed.ncbi.nlm.nih.gov/29241729/)

Article and tables · Figure 3C and results among nontransplanted patients

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#ipex-infections)

<a id="ipex-transplant"></a>
### ipex-transplant · Clinical course following transplantation

**The authors describe infections accounting for most early post-transplant deaths. Estimated overall survival was 73.2% at 15 years.** Descriptive result. No interval was extracted.

- Multicenter retrospective review of disease course during care · Patients with genetically confirmed IPEX from 38 institutions · Post-transplant clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Death or survival · Recorded clinical history · Broad infection grouping · Care after immune reconstitution · Selected cases
- Comparison — Post-transplant follow-up within the selected group
- Denominator — 58 transplanted patients among the same 96 reported individuals
- Window — Early cause-of-death review and survival estimated to year 15
- Limits — Overall survival includes all causes of death. Disease severity before transplant and selection for transplantation preclude an unadjusted treatment comparison.

[Barzaghi 2018](SOURCES.md#29241729) · IPEX-INTERNATIONAL · [PMID 29241729](https://pubmed.ncbi.nlm.nih.gov/29241729/)

Article and tables · Figure 4 and survival analysis

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#ipex-transplant)

<a id="apeced-exceptions"></a>
### apeced-exceptions · Mucocutaneous candidiasis among participants without detected IL-22 autoantibodies in the clinical comparison

**Eight of 15 still had a history of candidiasis. In at least three, symptoms had ceased after early childhood.** Descriptive result. No interval was extracted.

- Clinical survey including functional serum antibody testing · Multicenter APECED population in a study of immune function and clinical history · Clinical records
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Fungal · Clinical history or selected cases · Selected cases
- Comparison — Clinical histories within the reported antibody-negative subset
- Denominator — 15 people classified as lacking these autoantibodies in the clinical comparison
- Window — History available at sampling
- Limits — The paper gives a subgroup of 15 in the clinical comparison. This cannot be reconstructed simply by subtracting the 136 positive functional tests from 150. Sampling may have followed the last episode by years.

[Kisand 2010](SOURCES.md#20123959) · APECED-MULTICENTER · [PMID 20123959](https://pubmed.ncbi.nlm.nih.gov/20123959/)

Article and tables · Figure 3A and text on exceptions to the association

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

[Measurement index and dictionary terms](MEASURES.md#apeced-exceptions)

<a id="apeced-cmc"></a>
### apeced-cmc · History of chronic mucocutaneous candidiasis

**30 of 35 participants (86%) had chronic mucocutaneous candidiasis. All 30 had experienced oral thrush.** Descriptive result. No interval was extracted.

- Prospective clinical evaluation incorporating lifetime history · Consecutive participants from the Americas evaluated for APECED · Clinical examination and history
- Index · Inborn disorder · Clinical follow-up · Clinical history · Recorded clinical history · Fungal · Clinical history or selected cases · Descriptive follow-up
- Comparison — Frequency and sites of clinical manifestations in the cohort
- Denominator — 35 participants, 33 from the United States
- Window — Clinical history up to evaluation
- Limits — Clinical referral and ascertainment affect the proportion. Multiple sites can be affected in the same person. This gives neither an annual incidence nor a comparison with a matched population.

[Ferre 2016](SOURCES.md#27588307) · APECED-AMERICAS · [PMID 27588307](https://pubmed.ncbi.nlm.nih.gov/27588307/)

Article and tables · Figure 1, Table 1 and nonendocrine manifestations

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

[Measurement index and dictionary terms](MEASURES.md#apeced-cmc)

<a id="psoriasis-oral"></a>
### psoriasis-oral · People reported to have oral candidiasis

**72 (19.3%) versus 11 (3.0%).** No contrast interval reported in the abstract.

- Randomized active-comparator trial · Adults with moderate to severe plaque psoriasis in BE RADIANT · Oral clinical follow-up
- Index · Immunomodulatory therapy · Oral or salivary · Symptomatic illness · Trial adverse event · Fungal · Therapy or care strategy · Randomized groups
- Comparison — Bimekizumab versus secukinumab
- Denominator — 373 versus 370 randomized participants
- Window — Reported during the trial through week 48
- Limits — The safety report spans a longer interval than the primary skin endpoint. Bimekizumab recipients underwent a second assignment at week 16. The abstract does not describe confirmation of each episode.

[Reich 2021](SOURCES.md#33891380) · NCT03536884 · [PMID 33891380](https://pubmed.ncbi.nlm.nih.gov/33891380/)

Abstract · Abstract, oral candidiasis safety comparison

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

[Measurement index and dictionary terms](MEASURES.md#psoriasis-oral)

<a id="psoriasis-long"></a>
### psoriasis-long · Exposure-adjusted oral candidiasis reports

**10.1 per 100 patient-years. The authors classified 99.3% of events as mild or moderate and none as serious.** No contrast interval reported in the abstract.

- Pooled phase 3 safety follow-up · Trial participants exposed to bimekizumab in BE VIVID, BE READY and BE SURE plus the BE BRIGHT extension · Clinical adverse events
- Index · Immunomodulatory therapy · Oral or salivary · Burden or frequency · Trial adverse event · Fungal · Therapy or care strategy · Pooled or mixed designs
- Comparison — Exposure-adjusted incidence without a concurrent untreated reference
- Denominator — 1,495 exposed participants over 3,876.4 patient-years
- Window — Up to three years
- Limits — A rate using exposure time differs from the proportion affected in a fixed trial. Continuation into an extension can select participants whose treatment was tolerable.

[Gordon 2024](SOURCES.md#37950894) · BE-BRIGHT-POOL · [PMID 37950894](https://pubmed.ncbi.nlm.nih.gov/37950894/)

Abstract · Abstract, pooled safety outcomes

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

[Measurement index and dictionary terms](MEASURES.md#psoriasis-long)

<a id="psoriasis-serious"></a>
### psoriasis-serious · Reported exposure-adjusted serious infection incidence across sites

**1.2 per 100 patient-years.** No contrast interval reported in the abstract.

- Pooled phase 3 safety follow-up · Trial participants exposed to bimekizumab in BE VIVID, BE READY and BE SURE plus the BE BRIGHT extension · Clinical adverse events
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Broad infection grouping · Therapy or care strategy · Pooled or mixed designs
- Comparison — Exposure-adjusted incidence without a concurrent untreated reference
- Denominator — 1,495 exposed participants over 3,876.4 patient-years
- Window — Up to three years
- Limits — This is a broad safety classification. The pooled analysis gives no concurrent treatment comparison for this rate.

[Gordon 2024](SOURCES.md#37950894) · BE-BRIGHT-POOL · [PMID 37950894](https://pubmed.ncbi.nlm.nih.gov/37950894/)

Abstract · Abstract, events of special interest

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

[Measurement index and dictionary terms](MEASURES.md#psoriasis-serious)

<a id="psoriasis-cohort"></a>
### psoriasis-cohort · Oropharyngeal candidiasis by treatment episode

**8 of 66 (12%) versus 5 of 340 (1.5%). Reported risk ratio 8.** 95% CI 3–24.

- Observational cohort component of a study with several data sources · Psoriasis clinic participants exposed to several biological therapies · Oropharyngeal clinical history
- Index · Immunomodulatory therapy · Oral or salivary · Symptomatic illness · Recorded clinical history · Fungal · Therapy or care strategy · Observational groups
- Comparison — IL-17 inhibitor versus TNF inhibitor treatment episodes
- Denominator — 300 people contributing 548 treatment episodes in all. The selected comparison used 66 and 340 episodes.
- Window — Recorded treatment histories
- Limits — A person may contribute more than once. Clinical history, prescribing data and spontaneous reports use different definitions. Only the clinic cohort is counted here.

[Davidson 2022](SOURCES.md#34950923) · PSORIASIS-CLINIC · [PMID 34950923](https://pubmed.ncbi.nlm.nih.gov/34950923/)

Article and tables · Table 4, oropharyngeal candidiasis

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

[Measurement index and dictionary terms](MEASURES.md#psoriasis-cohort)

<a id="newdiabetes-infection"></a>
### newdiabetes-infection · Participants with an infection during the trial

**32 of 77 (42%) versus 15 of 35 (43%).** No between-group interval provided in the abstract.

- Randomized double-blind treatment trial after clinical diagnosis · People aged 6–45 with recently diagnosed type 1 diabetes · Adverse event surveillance
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Abatacept versus placebo
- Denominator — 77 versus 35 randomized participants
- Window — Two-year treatment period
- Limits — A similar proportion in this small trial cannot rule out differences in serious or uncommon infections. No individual link with the vaccine substudy was established.

[Orban 2011](SOURCES.md#21719096) · NCT00505375 · [PMID 21719096](https://pubmed.ncbi.nlm.nih.gov/21719096/)

Article and tables · Abstract, safety outcomes and article safety discussion

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Measurement index and dictionary terms](MEASURES.md#newdiabetes-infection)

<a id="tb-incident"></a>
### tb-incident · Tuberculosis diagnosed during rheumatology follow-up

**9 of 121 (7.4%) after one test versus 1 of 96 (1.0%) after two tests.** Crude P = 0.045. The log-rank comparison allowing for follow-up time was not significant.

- Observational clinical cohort grouped by screening approach · Rheumatology patients beginning biological or targeted synthetic disease-modifying therapy · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · New event · Clinical assessment · Mycobacterial · Therapy or care strategy · Observational groups
- Comparison — Single versus dual screening strategies
- Denominator — 217 patients, 121 tested by one method and 96 by two
- Window — At least six months of follow-up
- Limits — Testing was associated with preventive treatment. Clinical selection, time under observation and choice of subsequent therapy limit attribution to testing.

[Tang 2020](SOURCES.md#32245912) · RHEUM-SCREEN · [PMID 32245912](https://pubmed.ncbi.nlm.nih.gov/32245912/)

Abstract · Abstract, incident tuberculosis and time-to-event comparison

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

[Measurement index and dictionary terms](MEASURES.md#tb-incident)

<a id="tb-era"></a>
### tb-era · Active tuberculosis rate across prevention eras

**2 vs 32 cases. Rates were 117 vs 522 per 100,000 patient-years. Reported incidence rate ratio 0.22.** Rate ratio 95% CI 0.03–0.88. Rate intervals 29–470 vs 369–738 per 100,000 patient-years.

- Registry comparison across periods of preventive care · Spanish registry participants with rheumatic disease receiving TNF antagonists · Clinical surveillance
- Index · Immunomodulatory therapy · Clinical follow-up · Burden or frequency · Surveillance · Mycobacterial · Therapy or care strategy · Observational groups
- Comparison — After versus before adoption of screening and prevention recommendations
- Denominator — 1,699 patient-years after implementation vs 6,126 before
- Window — Registry follow-up by treatment initiation before or after March 2002
- Limits — This is a calendar-period comparison of a prevention program. Exposure, case detection, preventive therapy and prescribing can change together. Case counts alone do not reproduce a person-time rate ratio.

[Carmona 2005](SOURCES.md#15934089) · BIOBADASER · [PMID 15934089](https://pubmed.ncbi.nlm.nih.gov/15934089/)

Article and tables · Results and Table 2, all cases in the registry

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

[Measurement index and dictionary terms](MEASURES.md#tb-era)

<a id="checkpoint-cdi"></a>
### checkpoint-cdi · Positive C. difficile nucleic acid test at presentation with diarrhea

**111 of 605 (18.3%) tested positive.** Descriptive result. No interval was extracted.

- Retrospective diagnostic cohort · Checkpoint-treated patients with new diarrhea who underwent stool testing at a US cancer center · Stool testing and clinical assessment
- Index · Immunomodulatory therapy · Fecal sample · Detection or carriage · Laboratory detection · Bacterial · Clinical history or selected cases · Selected cases
- Comparison — Diagnostic results among symptomatic tested patients
- Denominator — 605 of 854 screened patients included
- Window — July 2015 through July 2021
- Limits — This is a selected group with diarrhea, without an all-treated denominator. Nucleic acid detection can reflect carriage and does not exclude concurrent immune inflammation.

[Magahis 2025](SOURCES.md#40341188) · MSK-CHECKPOINT-DIARRHEA · [PMID 40341188](https://pubmed.ncbi.nlm.nih.gov/40341188/)

Article and tables · Figure 1 and Table 1

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#checkpoint-cdi)

<a id="checkpoint-overlap"></a>
### checkpoint-overlap · Clinical management for suspected or confirmed concurrent immune enterocolitis among those testing positive

**27 of 111 received additional immunosuppression. Ten had histologic confirmation and 17 had a clinical diagnosis of concurrent immune enterocolitis.** Descriptive result. No interval was extracted.

- Retrospective diagnostic cohort · Checkpoint-treated patients with new diarrhea who underwent stool testing at a US cancer center · Stool testing and clinical assessment
- Index · Immunomodulatory therapy · Intestine · Course after diagnosis · Clinical assessment · Bacterial · Course in diagnosed cases · Descriptive follow-up
- Comparison — Management and diagnostic certainty after a positive stool test
- Denominator — 111 positive patients in the same cohort
- Window — Care during the diarrheal episode
- Limits — The overlap is clinically assessed and may reflect disease severity and treatment decisions. It cannot identify the relative contribution of each process.

[Magahis 2025](SOURCES.md#40341188) · MSK-CHECKPOINT-DIARRHEA · [PMID 40341188](https://pubmed.ncbi.nlm.nih.gov/40341188/)

Article and tables · Table 3 and concurrent enterocolitis analysis

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#checkpoint-overlap)

<a id="checkpoint-recurrence"></a>
### checkpoint-recurrence · Reported recurrent C. difficile infection

**22 of 111 (19.8%) were classified as recurrent. Median time to recurrence was 46 days.** IQR 31–87 days among recurrences.

- Retrospective diagnostic cohort · Checkpoint-treated patients with new diarrhea who underwent stool testing at a US cancer center · Stool testing and clinical assessment
- Index · Immunomodulatory therapy · Intestine · Recurrence or reinfection · Records, registry or codes · Bacterial · Course in diagnosed cases · Descriptive follow-up
- Comparison — Subsequent course among positive patients
- Denominator — 111 positive patients in the same cohort
- Window — Follow-up after the index episode, planned assessment for at least six months
- Limits — Repeat evaluation depends on symptoms, follow-up and testing. These are outcomes of the same positive patients.

[Magahis 2025](SOURCES.md#40341188) · MSK-CHECKPOINT-DIARRHEA · [PMID 40341188](https://pubmed.ncbi.nlm.nih.gov/40341188/)

Article and tables · Results, recurrence analysis

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#checkpoint-recurrence)

<a id="melanoma-infection"></a>
### melanoma-infection · People with serious infections during checkpoint therapy

**54/740 (7.3%) had serious infection. The unadjusted odds ratios were 7.71 for corticosteroid exposure and 4.74 for infliximab exposure.** 95% CIs 3.71–16.18 and 2.27–9.45, respectively.

- Retrospective medical record review · Patients with melanoma receiving checkpoint therapy · Clinical records
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Observational groups
- Comparison — Serious infection frequency and associated exposures
- Denominator — 740 patients contributed 898 treatment courses. The outcome counts patients.
- Window — Checkpoint treatment initiation through one year after discontinuation
- Limits — The definition required admission or parenteral antimicrobials. Exposure to additional therapy depends on treatment toxicity. These associations cannot isolate an independent drug effect.

[Del Castillo 2016](SOURCES.md#27501841) · MELANOMA-SAFETY · [PMID 27501841](https://pubmed.ncbi.nlm.nih.gov/27501841/)

Article and tables · Methods, definition of serious infection, Results and Table 1

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#melanoma-infection)

<a id="checkpoint-admissions"></a>
### checkpoint-admissions · Hospitalizations for infection

**317 participants had at least one admission. The adjusted hazard ratio was 2.96.** 95% CI 2.41–3.65.

- Nationwide longitudinal registry with time-varying treatment status · Danish patients with renal, urothelial or lung cancer during PD-1 or PD-L1 inhibitor therapy · Hospital diagnoses
- Index · Immunomodulatory therapy · Clinical follow-up · Health care use · Records, registry or codes · Broad infection grouping · Therapy or care strategy · Observational groups
- Comparison — Time after first high-dose corticosteroid dispensing versus unexposed time
- Denominator — 981 participants, 522 with a high-dose corticosteroid prescription during follow-up
- Window — Up to one year after starting checkpoint therapy
- Limits — The clinical indication for steroids, cancer severity and concurrent treatment may confound this association. Filled prescriptions do not guarantee ingestion.

[Sørup 2021](SOURCES.md#34105315) · DENMARK-ICI · [PMID 34105315](https://pubmed.ncbi.nlm.nih.gov/34105315/)

Article and tables · Table 2 and associated results

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#checkpoint-admissions)

<a id="pal-fever"></a>
### pal-fever · Infections and fever during neutropenia

**The authors reported more of these events with palifermin before and after conditioning than with placebo.** No contrast interval reported in the abstract.

- Three-arm randomized comparison · Adults with multiple myeloma at 39 European centers receiving chemotherapy-only conditioning and autologous transplantation · Clinical follow-up during neutropenia
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Palifermin before and after conditioning versus placebo
- Denominator — 115 versus 57 in the selected comparison
- Window — Peritransplant follow-up with mucositis grading
- Limits — The abstract does not clearly assign its example percentages to a specific event. Fever during neutropenia can occur without microbiological confirmation.

[Blijlevens 2013](SOURCES.md#23241739) · PMID-23241739 · [PMID 23241739](https://pubmed.ncbi.nlm.nih.gov/23241739/)

Abstract · Abstract, safety findings

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

[Measurement index and dictionary terms](MEASURES.md#pal-fever)

<a id="blantyre-symptoms"></a>
### blantyre-symptoms · Participants reporting one or more respiratory symptoms

**246 of 405 (60.7%) at treatment completion and 113 of 368 (30.7%) at one year. At one year 45 of 368 reported symptoms interfering with work.** 95% CIs 55.8–65.5% at completion and 26.0–35.7% at one year.

- Longitudinal cohort with respiratory testing, imaging and symptom review · Adults at completion of pulmonary tuberculosis treatment in Blantyre, Malawi · Respiratory follow-up
- Index · Disease cohort · Airway · Recovery or persistent effects · Symptoms or diary · Mycobacterial · Course in diagnosed cases · Descriptive follow-up
- Comparison — One year after treatment versus treatment completion
- Denominator — 405 recruited at treatment completion, 368 with one-year symptom data
- Window — Baseline through one year
- Limits — The denominators differ by visit. Symptoms can reflect prior lung disease or subsequent illness and do not by themselves establish recurrent tuberculosis.

[Meghji 2020](SOURCES.md#32102951) · BLANTYRE-PTB · [PMID 32102951](https://pubmed.ncbi.nlm.nih.gov/32102951/)

Article and tables · Table 2 and follow-up results

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Measurement index and dictionary terms](MEASURES.md#blantyre-symptoms)

<a id="blantyre-imaging"></a>
### blantyre-imaging · Bronchiectasis in at least one lobe at treatment completion

**170 of 385 people assessed (44.2%).** 95% CI 39.1–49.3%.

- Longitudinal cohort with respiratory testing, imaging and symptom review · Adults at completion of pulmonary tuberculosis treatment in Blantyre, Malawi · Chest CT
- Index · Disease cohort · Lung · Organ complication · Clinical assessment · Mycobacterial · Course in diagnosed cases · Descriptive follow-up
- Comparison — Prevalence at treatment completion
- Denominator — 385 participants with evaluable CT
- Window — Completion of treatment
- Limits — No pre-tuberculosis scan is available for attribution in this comparison. Anatomical abnormalities need not correspond to symptoms.

[Meghji 2020](SOURCES.md#32102951) · BLANTYRE-PTB · [PMID 32102951](https://pubmed.ncbi.nlm.nih.gov/32102951/)

Article and tables · Chest imaging results

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Measurement index and dictionary terms](MEASURES.md#blantyre-imaging)

<a id="blantyre-average"></a>
### blantyre-average · Mean forced vital capacity z score

**Improved from −0.91 at treatment completion to −0.64 at the three-year visit.** SDs 1.21 and 1.10, respectively. P &lt; 0.001.

- Extended prospective follow-up of the original cohort · Returnees from the Blantyre cohort following first-episode pulmonary tuberculosis treatment · Lung function testing
- Index · Disease cohort · Lung · Recovery or persistent effects · Clinical assessment · Mycobacterial · Course in diagnosed cases · Within-person change
- Comparison — Three years after treatment versus treatment completion
- Denominator — 319 enrolled in extended follow-up from the original 405. 301 attended the three-year visit and 272 contributed acceptable spirometry then.
- Window — Baseline to three years
- Limits — The mean was still below the reference mean. Test quality, return for visits and survival affect eligibility.

[Nightingale 2022](SOURCES.md#34937802) · BLANTYRE-PTB · [PMID 34937802](https://pubmed.ncbi.nlm.nih.gov/34937802/)

Article and tables · Table 3 and spirometry results

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Measurement index and dictionary terms](MEASURES.md#blantyre-average)

<a id="blantyre-individual"></a>
### blantyre-individual · Paired decline in expiratory volume or vital capacity of more than 100 mL

**73 of 246 (29.7%) had lower FEV1 by this criterion and 52 of 246 (21.1%) had lower FVC.** Descriptive result. No interval was extracted.

- Extended prospective follow-up of the original cohort · Returnees from the Blantyre cohort following first-episode pulmonary tuberculosis treatment · Lung function testing
- Index · Disease cohort · Lung · Recovery or persistent effects · Clinical assessment · Mycobacterial · Course in diagnosed cases · Within-person change
- Comparison — Three years after treatment versus treatment completion
- Denominator — 246 participants with paired measurements
- Window — Baseline to three years
- Limits — The two categories can overlap. Results use paired volumes in liters, unlike the average standardized score in the larger visit samples.

[Nightingale 2022](SOURCES.md#34937802) · BLANTYRE-PTB · [PMID 34937802](https://pubmed.ncbi.nlm.nih.gov/34937802/)

Article and tables · Table 4 and preceding paired analysis

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Measurement index and dictionary terms](MEASURES.md#blantyre-individual)

<a id="graft-mild"></a>
### graft-mild · Median creatinine before and after infection

**1.25 versus 1.26 mg/dL.** IQR 0.98–1.86 and 1.03–1.78 mg/dL. P = 0.17.

- Longitudinal controlled study, paired analysis in convalescents · Kidney transplant recipients with largely mild COVID-19 who had laboratory follow-up · Serum
- Index · Acquired dysfunction · Blood or serum · Recovery or persistent effects · Laboratory detection · Viral · Course in diagnosed cases · Within-person change
- Comparison — Before versus after infection in surviving participants
- Denominator — 77 convalescents with both creatinine measurements, among 1,058 screened transplant recipients
- Window — Within three months before infection and at six-month follow-up
- Limits — This comparison selects people with paired measurements. Little change in a group median does not establish equivalence or recovery in every person.

[Malinowska 2022](SOURCES.md#35501173) · PMID-35501173 · [PMID 35501173](https://pubmed.ncbi.nlm.nih.gov/35501173/)

Article and tables · Figure 1 and Table 2, convalescent group

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#graft-mild)

<a id="graft-acute"></a>
### graft-acute · Acute kidney injury among hospitalized survivors

**9 of 14 met the acute injury definition. One patient experienced graft loss in the setting of prior rejection.** Descriptive result. No interval was extracted.

- Retrospective follow-up of a hospitalized subset · Kidney transplant recipients admitted with COVID-19 at a US center · Kidney function and clinical history
- Index · Acquired dysfunction · Kidney · Organ complication · Records, registry or codes · Viral · Course in diagnosed cases · Selected cases
- Comparison — Course during admission and after discharge
- Denominator — 18 admitted among 48 with infection. Four died and 14 survivors entered the recovery series.
- Window — During admission
- Limits — Three of the four who died also had recorded acute kidney injury. Conditioning on survivors changes the population represented by the 9 of 14.

[Defelice 2022](SOURCES.md#36523681) · PMID-36523681 · [PMID 36523681](https://pubmed.ncbi.nlm.nih.gov/36523681/)

Article and tables · Inpatient results preceding Table 4

> Source note · The final creatinine mean differs by 0.01 mg/dL between the results text and Table 4. The table value and its accompanying standard deviation are used.

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#graft-acute)

<a id="graft-course"></a>
### graft-course · Serum creatinine over the hospital and follow-up period

**Mean 2.0 mg/dL at baseline and 2.6 during admission. Follow-up means were 1.87 at 3–6 months and 1.89 at 9–12 months.** SDs 0.7, 1.3, 0.51 and 0.67 mg/dL, respectively.

- Retrospective follow-up of a hospitalized subset · Kidney transplant recipients admitted with COVID-19 at a US center · Kidney function and clinical history
- Index · Acquired dysfunction · Kidney · Recovery or persistent effects · Records, registry or codes · Viral · Course in diagnosed cases · Within-person change
- Comparison — Admission and two follow-up intervals compared with pre-infection function
- Denominator — 14 survivors initially. The laboratory summary lists 11 with late follow-up.
- Window — Admission through the first year of follow-up
- Limits — Table 4 gives 1.89 for the final visit and the prose gives 1.88. The group changed with follow-up and one graft was lost. The mean cannot demonstrate recovery of each graft.

[Defelice 2022](SOURCES.md#36523681) · PMID-36523681 · [PMID 36523681](https://pubmed.ncbi.nlm.nih.gov/36523681/)

Article and tables · Table 4, serum creatinine row

> Source note · The final creatinine mean differs by 0.01 mg/dL between the results text and Table 4. The table value and its accompanying standard deviation are used.

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#graft-course)

<a id="phosp-recovery"></a>
### phosp-recovery · Participants reporting that they felt fully recovered

**501/1,965 (25.5%) at five months and 232/804 (28.9%) at one year. Of the 804 at one year, 180 were unsure and 392 had not recovered.** Descriptive result. No interval was extracted.

- PHOSP-COVID prospective multicenter cohort · UK adults discharged after admission for COVID-19 during 2020–21 · Self-reported recovery after hospital discharge
- Index · Disease cohort · Whole person · Recovery or persistent effects · Symptoms or diary · Viral · Course in diagnosed cases · Descriptive follow-up
- Comparison — Recovery as perceived by survivors at two visits
- Denominator — 2,320 in the study population. 1,965 respondents at five months and 804 at one year.
- Window — Five months and one year after discharge
- Limits — The sets of respondents differ. Subtracting these proportions does not estimate within-person improvement.

[PHOSP-COVID 2022](SOURCES.md#35472304) · ISRCTN10980107 · [PMID 35472304](https://pubmed.ncbi.nlm.nih.gov/35472304/)

Article and tables · Figure 2A and results on patient-perceived recovery

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/35905746/) · A correction changed deprivation index odds ratios in Figure 2B. The selected results use Figures 2A and 3.

Questions · [Life after hospital discharge](ATLAS.md#covid-rehabilitation)

[Measurement index and dictionary terms](MEASURES.md#phosp-recovery)

<a id="recovery-mortality"></a>
### recovery-mortality · All-cause mortality

**482/2,104 (22.9%) versus 1,110/4,321 (25.7%). Age-adjusted rate ratio 0.83.** 95% CI 0.75 to 0.93.

- RECOVERY randomized open-label comparison · Patients hospitalized with suspected or confirmed COVID-19 in the UK during the initial pandemic wave · Clinical status and vital records
- Index · Disease cohort · Clinical follow-up · Death or survival · Defined study endpoint · Viral · Course in diagnosed cases · Randomized groups
- Comparison — Dexamethasone versus usual care
- Denominator — 6,425 randomized in this comparison, 2,104 versus 4,321
- Window — 28 days after randomization
- Limits — An average across hospitalized patients combines people with different levels of organ support. Survival does not measure residual disability.

[RECOVERY 2021](SOURCES.md#32678530) · NCT04381936 · [PMID 32678530](https://pubmed.ncbi.nlm.nih.gov/32678530/)

Article and tables · Figure 2A and primary outcome

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#recovery-mortality)

<a id="recovery-support"></a>
### recovery-support · All-cause mortality by initial level of respiratory support

**Age-adjusted rate ratios were 0.64 with invasive ventilation, 0.82 with oxygen but no invasive ventilation and 1.19 with neither.** Respective 95% CIs 0.51 to 0.81, 0.72 to 0.94 and 0.91 to 1.55.

- RECOVERY randomized open-label comparison · Patients hospitalized with suspected or confirmed COVID-19 in the UK during the initial pandemic wave · Clinical status and vital records
- Index · Disease cohort · Clinical follow-up · Death or survival · Defined study endpoint · Viral · Course in diagnosed cases · Randomized groups
- Comparison — Dexamethasone versus usual care within each baseline respiratory support stratum
- Denominator — 6,425 randomized in this comparison, 2,104 versus 4,321
- Window — 28 days after randomization
- Limits — A prespecified subgroup analysis of one trial. The last interval includes possible benefit and harm. Receipt of oxygen was not itself randomized.

[RECOVERY 2021](SOURCES.md#32678530) · NCT04381936 · [PMID 32678530](https://pubmed.ncbi.nlm.nih.gov/32678530/)

Article and tables · Figures 2B–D and 3

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#recovery-support)

<a id="phosp-steroids"></a>
### phosp-steroids · EQ-5D-5L utility index, higher values indicating better health

**Weighted mean difference 0.004.** 95% CI −0.026 to 0.034, P=0.77.

- PHOSP-COVID observational analysis using propensity weighting · UK survivors of COVID-19 hospitalization who needed at least supplemental oxygen, with known treatment and no prior immunosuppressant prescription · Patient-reported quality of life
- Index · Disease cohort · Whole person · Recovery or persistent effects · Symptoms or diary · Viral · Course in diagnosed cases · Observational groups
- Comparison — Systemic corticosteroid exposure during admission versus no exposure
- Denominator — 1,888 eligible, 1,149 exposed versus 739 unexposed. 1,226 provided one-year scores.
- Window — One year after discharge
- Limits — This comparison conditions on hospital survival and participation. Differences in severity, calendar period and care can persist after adjustment. It shares a cohort with the recovery profiles.

[Leavy 2024](SOURCES.md#39351379) · ISRCTN10980107 · [PMID 39351379](https://pubmed.ncbi.nlm.nih.gov/39351379/)

Article and tables · Table 2 and results on health-related quality of life

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#phosp-steroids)

<a id="metcovid-survival"></a>
### metcovid-survival · All-cause mortality

**72/194 (37.1%) vs 76/199 (38.2%) died by day 28. Hazard ratio 0.924.** 95% CI 0.669–1.275, P = .629.

- Metcovid randomized double-blind trial · Hospitalized patients in Brazil with suspected COVID-19. Infection confirmed by molecular testing in 81.3% of the analysis population. · Vital status
- Index · Disease cohort · Clinical follow-up · Death or survival · Defined study endpoint · Viral · Course in diagnosed cases · Randomized groups
- Comparison — Methylprednisolone versus placebo
- Denominator — 416 randomized. Modified analysis of 393 participants, 194 vs 199.
- Window — Day 28
- Limits — The interval allows differences in both directions. The primary analysis excluded some randomized participants. The separate biomarker report sampled a subset.

[Jeronimo 2021](SOURCES.md#32785710) · NCT04343729 · [PMID 32785710](https://pubmed.ncbi.nlm.nih.gov/32785710/)

Article and tables · Results, 28-day mortality, primary outcome table and survival curve

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#metcovid-survival)

<a id="metcovid-volume"></a>
### metcovid-volume · Forced vital capacity in liters and as a percentage of predicted volume

**Mean 3.2 versus 2.9 L. Mean percent predicted was 92.3% versus 96.9%.** SD 0.8 L in both groups. Adjusted P=0.01 for absolute volume and P=0.11 for percent predicted.

- Randomized trial survivor follow-up · Survivors of the Brazilian Metcovid trial with satisfactory follow-up spirometry · Pulmonary function
- Index · Disease cohort · Lung · Recovery or persistent effects · Clinical assessment · Viral · Course in diagnosed cases · Randomized groups
- Comparison — Methylprednisolone versus placebo among tested survivors
- Denominator — 246 completed day 28 follow-up, 160 attended day 120 and 118 completed usable tests, 56 versus 62
- Window — Day 120
- Limits — The size-adjusted measure and the absolute volume give different impressions. The sample excludes deaths, non-attendees and unsuccessful tests. Lung volume alone cannot diagnose fibrosis.

[Barros 2021](SOURCES.md#34917633) · NCT04343729 · [PMID 34917633](https://pubmed.ncbi.nlm.nih.gov/34917633/)

Article and tables · Figure 1 and Table 2, FVC rows

Questions · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

[Measurement index and dictionary terms](MEASURES.md#metcovid-volume)

<a id="step-stable"></a>
### step-stable · Time until vital signs were stable for at least 24 hours

**Median 3.0 vs 4.4 days. Hazard ratio for reaching stability 1.33.** 95% CI 1.15–1.50, P &lt; .0001. The per-protocol estimate was 1.35 (95% CI 1.16–1.56).

- STEP multicenter randomized trial · Adults admitted to Swiss hospitals with community-acquired pneumonia · Hospital course
- Index · Disease cohort · Clinical follow-up · Course after diagnosis · Defined study endpoint · Syndrome without specified cause · Course in diagnosed cases · Randomized groups
- Comparison — Prednisone versus placebo in addition to usual care
- Denominator — 802 randomized. A blinded review excluded 17 ineligible participants, leaving 392 vs 393 in the reported analysis.
- Window — From trial entry until clinical stability, with censoring at death or day 30
- Limits — A higher hazard means earlier stability. The analysis censored deaths before stability. It cannot establish an effect on survival or late illness.

[Blum 2015](SOURCES.md#25608756) · NCT00973154 · [PMID 25608756](https://pubmed.ncbi.nlm.nih.gov/25608756/)

Article and tables · Figure 1 and Table 2, primary time-to-event analysis

> [Source notice](https://clinicaltrials.gov/study/NCT00973154) · The Results and trial profile show 802 randomized and 17 excluded in a blinded eligibility review. The abstract describes the 785 participants retained for analysis.

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Measurement index and dictionary terms](MEASURES.md#step-stable)

<a id="step-relapse"></a>
### step-relapse · Recurrent pneumonia

**29/361 (8.0%) versus 12/366 (3.3%). Adjusted odds ratio 2.57.** 95% CI 1.29 to 5.12.

- Preplanned longer follow-up of a randomized comparison · Participants with follow-up in the Swiss STEP pneumonia trial · Telephone interviews with patients, relatives or primary care, supplemented by readmission records
- Index · Disease cohort · Clinical follow-up · Recurrence or reinfection · Post-discharge assessment · Syndrome without specified cause · New event after illness · Randomized groups
- Comparison — Prednisone versus placebo during the initial illness
- Denominator — 727 of 785 randomized participants available, 361 versus 366
- Window — Through day 180
- Limits — A secondary outcome. A subsequent episode can have a different cause. Recurrence does not establish persistence of the initial infection.

[Blum 2023](SOURCES.md#38082273) · NCT00973154 · [PMID 38082273](https://pubmed.ncbi.nlm.nih.gov/38082273/)

Article and tables · Table 2, recurrent pneumonia across the follow-up population

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Measurement index and dictionary terms](MEASURES.md#step-relapse)

<a id="step-later"></a>
### step-later · Secondary infections across sites

**62/361 (17.2%) versus 35/366 (9.6%). Adjusted odds ratio 1.94.** 95% CI 1.25 to 3.03.

- Preplanned longer follow-up of a randomized comparison · Participants with follow-up in the Swiss STEP pneumonia trial · Telephone interviews with patients, relatives or primary care, supplemented by readmission records
- Index · Disease cohort · Clinical follow-up · New event · Post-discharge assessment · Broad infection grouping · New event after illness · Randomized groups
- Comparison — Prednisone versus placebo during the initial illness
- Denominator — 727 of 785 randomized participants available, 361 versus 366
- Window — Through day 180
- Limits — A secondary endpoint combining several sites, with potential recall error. Do not add the counts to recurrent pneumonia.

[Blum 2023](SOURCES.md#38082273) · NCT00973154 · [PMID 38082273](https://pubmed.ncbi.nlm.nih.gov/38082273/)

Article and tables · Table 2, secondary infections

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Measurement index and dictionary terms](MEASURES.md#step-later)

<a id="step-mortality"></a>
### step-mortality · Time to death from any cause

**35/361 (9.7%) versus 25/366 (6.8%). Adjusted hazard ratio 1.15.** 95% CI 0.68 to 1.95.

- Preplanned longer follow-up of a randomized comparison · Participants with follow-up in the Swiss STEP pneumonia trial · Telephone interviews with patients, relatives or primary care, supplemented by readmission records
- Index · Disease cohort · Clinical follow-up · Death or survival · Post-discharge assessment · No organism assigned · Course in diagnosed cases · Randomized groups
- Comparison — Prednisone versus placebo during the initial illness
- Denominator — 727 of 785 randomized participants available, 361 versus 366
- Window — Through day 180
- Limits — The interval spans appreciable differences in either direction. The adjusted time-to-event estimate is distinct from a ratio of raw proportions.

[Blum 2023](SOURCES.md#38082273) · NCT00973154 · [PMID 38082273](https://pubmed.ncbi.nlm.nih.gov/38082273/)

Article and tables · Table 2, primary endpoint

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Measurement index and dictionary terms](MEASURES.md#step-mortality)

<a id="sepsis-cognitive"></a>
### sepsis-cognitive · Prevalence of moderate or severe cognitive impairment among survivors

**6.1% at the preceding interview and 16.7% at the first interview after hospitalization.** 95% CIs 4.2–8.0% before and 13.8–19.7% after.

- Longitudinal cohort linked to Medicare records · US Health and Retirement Study participants with a severe sepsis hospitalization who survived to a follow-up survey, mean admission age 76.9 years · Interviews before and after hospitalization
- Index · Disease cohort · Whole person · Recovery or persistent effects · Post-discharge assessment · Syndrome without specified cause · Course in diagnosed cases · Within-person change
- Comparison — Within-person change around a severe sepsis admission
- Denominator — 516 survivors contributed 623 hospitalizations with follow-up, drawn from 1,520 episodes
- Window — Survey before hospitalization to first surviving follow-up and later interviews
- Limits — The admission may include multiple insults. Prevalence in survivors excludes patients who died before reassessment.

[Iwashyna 2010](SOURCES.md#20978258) · HRS-SEPSIS · [PMID 20978258](https://pubmed.ncbi.nlm.nih.gov/20978258/)

Article and tables · Figure 2 and results on cognition

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

[Measurement index and dictionary terms](MEASURES.md#sepsis-cognitive)

<a id="sepsis-adl"></a>
### sepsis-adl · Estimated new limitations in daily activities beyond the earlier trajectory

**Mean 1.57 new limitations with no baseline limitations and 1.50 with mild to moderate limitations.** Respective 95% CIs 0.99 to 2.15 and 0.87 to 2.12.

- Longitudinal cohort linked to Medicare records · US Health and Retirement Study participants with a severe sepsis hospitalization who survived to a follow-up survey, mean admission age 76.9 years · Interviews before and after hospitalization
- Index · Disease cohort · Whole person · Recovery or persistent effects · Post-discharge assessment · Syndrome without specified cause · Course in diagnosed cases · Within-person change
- Comparison — Within-person change around a severe sepsis admission
- Denominator — 516 survivors contributed 623 hospitalizations with follow-up, drawn from 1,520 episodes
- Window — Survey before hospitalization to first surviving follow-up and later interviews
- Limits — Strata refer to function before hospitalization. The estimated changes are counts of additional limitations, not percentages of people.

[Iwashyna 2010](SOURCES.md#20978258) · HRS-SEPSIS · [PMID 20978258](https://pubmed.ncbi.nlm.nih.gov/20978258/)

Article and tables · Table 3 and results on functional limitations

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

[Measurement index and dictionary terms](MEASURES.md#sepsis-adl)

<a id="sepsis-states"></a>
### sepsis-states · Estimated probabilities of dependence, independence or death

**In analysis set 1, the estimated probabilities were 20.5% dependent, 32.3% independent and 47.2% dead.** Descriptive result. No interval was extracted.

- Multicenter prospective follow-up with a multistate model · Adults surviving intensive care for sepsis in the Mid-German Sepsis Cohort · Functional status, symptoms and vital status
- Index · Disease cohort · Clinical follow-up · Composite or mixed endpoints · Post-discharge assessment · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Functional dependence, independence and death as alternative states
- Denominator — 753 followed after intensive care out of 1,968 ICU survivors
- Window — Three years after discharge
- Limits — These are model-based state probabilities. Other analysis sets in the report have different denominators and conditioning.

[Fleischmann-Struzek 2024](SOURCES.md#39308983) · DRKS00010050 · [PMID 39308983](https://pubmed.ncbi.nlm.nih.gov/39308983/)

Article and tables · Figure 2 and multistate analysis, set 1

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery) · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

[Measurement index and dictionary terms](MEASURES.md#sepsis-states)

<a id="sepsis-symptoms"></a>
### sepsis-symptoms · New physical, cognitive and psychological impairments reported after sepsis

**301/330 (91.2%) reported physical symptoms, 191/330 (57.9%) cognitive symptoms and 135/330 (40.9%) psychological symptoms.** Descriptive result. No interval was extracted.

- Multicenter prospective follow-up with a multistate model · Adults surviving intensive care for sepsis in the Mid-German Sepsis Cohort · Functional status, symptoms and vital status
- Index · Disease cohort · Whole person · Recovery or persistent effects · Post-discharge assessment · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Symptoms described as new since sepsis, by domain
- Denominator — 330 three-year survivors in the symptom analysis
- Window — Three years after discharge
- Limits — A single person can report impairments in several domains. Reports among survivors cannot be interpreted as the proportion among the original admissions.

[Fleischmann-Struzek 2024](SOURCES.md#39308983) · DRKS00010050 · [PMID 39308983](https://pubmed.ncbi.nlm.nih.gov/39308983/)

Article and tables · Table 2 and results on prevalent and new symptoms

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery) · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

[Measurement index and dictionary terms](MEASURES.md#sepsis-symptoms)

<a id="meningitis-late"></a>
### meningitis-late · At least one neurological or hearing consequence

**3/60 (5%) with dexamethasone and 9/55 (16%) with placebo. The reported relative risk of 3.27 compares placebo with dexamethasone.** 95% CI 0.93 to 11.47, P=0.066.

- Randomized double-blind adjunctive treatment trial · Infants and children with acute bacterial meningitis in Switzerland · Neurologic and hearing follow-up
- Index · Disease cohort · Clinical follow-up · Organ complication · Clinical assessment · Bacterial · Course in diagnosed cases · Randomized groups
- Comparison — Adjunctive dexamethasone versus placebo with antibiotics in both arms
- Denominator — 115 children, 60 versus 55
- Window — Visits at 3, 9 and 15 months after discharge
- Limits — Only 12 children met this combined outcome. The interval is wide and includes no difference. The published ratio reverses the order of the displayed groups.

[Schaad 1993](SOURCES.md#8102428) · SWISS-MENINGITIS · [PMID 8102428](https://pubmed.ncbi.nlm.nih.gov/8102428/)

Abstract · Abstract, results

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

[Measurement index and dictionary terms](MEASURES.md#meningitis-late)

<a id="meningitis-audio"></a>
### meningitis-audio · Bilateral hearing impairment and persistence at follow-up

**22 children had moderate or worse bilateral loss on the first test. Nine of ten with persistent deafness already had loss on the initial assessment. The study found no clear treatment-group difference in hearing.** No contrast interval reported in the abstract.

- Multicenter randomized placebo-controlled study · Children 8 weeks to 12 years old recruited at six US hospitals for suspected bacterial meningitis · Auditory brainstem responses and subsequent hearing
- Index · Disease cohort · Clinical follow-up · Recovery or persistent effects · Clinical assessment · Bacterial · Course in diagnosed cases · Randomized groups
- Comparison — Adjunctive dexamethasone versus placebo
- Denominator — 173 enrolled, 143 evaluable, 69 versus 74. Follow-up at one year was 67%.
- Window — Within 24 hours of admission and through one year
- Limits — Early impairment was measured after illness began. The finding among ten children cannot estimate an individual probability of recovery.

[Wald 1995](SOURCES.md#7770303) · US-MENINGITIS · [PMID 7770303](https://pubmed.ncbi.nlm.nih.gov/7770303/)

Abstract · Abstract, results

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

[Measurement index and dictionary terms](MEASURES.md#meningitis-audio)

<a id="meningitis-malawi"></a>
### meningitis-malawi · Overall mortality and neurologic or other sequelae at final assessment

**Reported relative risk 1.00 for death and 0.99 for sequelae.** 95% CIs 0.80 to 1.25 for death and 0.78 to 1.27 for sequelae.

- Randomized double-blind adjunctive treatment study · Children hospitalized with bacterial meningitis in Blantyre, Malawi · Vital status, developmental, hearing and neurologic assessment
- Index · Disease cohort · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Bacterial · Course in diagnosed cases · Randomized groups
- Comparison — Adjunctive dexamethasone versus placebo
- Denominator — 598 enrolled according to the report. The abstract’s two assignment counts do not sum to this total.
- Window — During illness and assessments at one and six months after discharge
- Limits — The report’s ratios are retained without reconstructing group denominators from the inconsistent abstract. The combined outcome differs from a hearing test alone.

[Molyneux 2002](SOURCES.md#12133656) · BLANTYRE-MENINGITIS · [PMID 12133656](https://pubmed.ncbi.nlm.nih.gov/12133656/)

Abstract · Abstract, results

> Source note · The indexed abstract gives 598 children and arm counts of 307 and 295. Use the reported contrasts with caution. No event proportions were reconstructed.

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

[Measurement index and dictionary terms](MEASURES.md#meningitis-malawi)

<a id="meningitis-survivors"></a>
### meningitis-survivors · Mortality in tested groups and hearing loss among survivors

**102/157 vs 109/302 died, risk ratio 1.80. The results text reports hearing loss in 26/55 vs 71/107 among those compared.** Mortality risk ratio 95% CI 1.49–2.17. Reported hearing comparison P = .029.

- Observational subgroup of a randomized trial · Children aged two months to 13 years with bacterial meningitis tested for HIV serostatus in the Malawi trial · Clinical follow-up after meningitis
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Clinical assessment · Bacterial · Course in diagnosed cases · Observational groups
- Comparison — HIV seropositive versus seronegative children in the tested subgroup
- Denominator — 459/598 children tested. Mortality uses 157 seropositive and 302 seronegative children. The authors use 55 and 107 in the hearing comparison.
- Window — Acute illness and follow-up in the parent trial
- Limits — The second hearing denominator differs from the 193 seronegative survivors. Selection by survival and assessment limits this contrast. Infant seropositivity can differ from confirmed infection.

[Molyneux 2003](SOURCES.md#14670782) · BLANTYRE-MENINGITIS · [PMID 14670782](https://pubmed.ncbi.nlm.nih.gov/14670782/)

Article and tables · Results, outcome and hearing paragraphs preceding Table 4, with journal correction

> [Source notice](https://adc.bmj.com/content/89/4/395.3) · The published correction withdraws the statement that the two groups had similar survivor counts. The results give 55 and 193 survivors overall but use 55 and 107 for the hearing comparison. The discrepancy in the second denominator remains unresolved.

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

[Measurement index and dictionary terms](MEASURES.md#meningitis-survivors)

<a id="pdmc-status"></a>
### pdmc-status · Malaria infection at the final visit

**Relative risk 0.85.** 95% CI 0.69 to 1.05.

- Multicenter randomized placebo-controlled post-discharge trial · Children under five recently hospitalized for severe anemia in Kenya or Uganda, including both malarial and other causes · Blood at follow-up
- Index · Disease cohort · Blood or serum · Detection or carriage · Laboratory detection · Parasitic · Assigned prevention or vaccine · Randomized groups
- Comparison — Post-discharge malaria chemoprevention versus placebo
- Denominator — 1,049 randomized, 524 versus 525. The main text does not give a visit-specific blood sample count.
- Window — Week 26
- Limits — This measurement at a visit can miss infections that resolved earlier. The interval includes no difference.

[Kwambai 2020](SOURCES.md#33264546) · NCT02671175 · [PMID 33264546](https://pubmed.ncbi.nlm.nih.gov/33264546/)

Article and tables · Results on nonsevere outcomes, citing Table S5

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#pdmc-status)

<a id="pdmc-events"></a>
### pdmc-events · Readmission for any reason or death

**184 events among 138/524 children (26.3% with at least one) versus 316 events among 177/525 (33.7%). Recurrent-event hazard ratio 0.65.** 95% CI 0.54 to 0.78.

- Multicenter randomized placebo-controlled post-discharge trial · Children under five recently hospitalized for severe anemia in Kenya or Uganda, including both malarial and other causes · Hospital readmission and mortality surveillance
- Index · Disease cohort · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · No organism assigned · Assigned prevention or vaccine · Randomized groups
- Comparison — Post-discharge malaria chemoprevention versus placebo
- Denominator — 1,049 randomized, 524 versus 525
- Window — Weeks 3–26 after discharge
- Limits — Death is a terminal event. The hazard ratio for repeated events cannot be calculated by dividing the two proportions of children affected.

[Kwambai 2020](SOURCES.md#33264546) · NCT02671175 · [PMID 33264546](https://pubmed.ncbi.nlm.nih.gov/33264546/)

Article and tables · Results on the primary outcome and Figure 2

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#pdmc-events)

<a id="pdmc-periods"></a>
### pdmc-periods · Readmission or death in two successive periods

**Hazard ratio 0.30 during the intervention period and 1.13 afterward.** 95% CIs 0.22 to 0.42 and 0.87 to 1.47, respectively.

- Multicenter randomized placebo-controlled post-discharge trial · Children under five recently hospitalized for severe anemia in Kenya or Uganda, including both malarial and other causes · Hospital readmission and mortality surveillance
- Index · Disease cohort · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · No organism assigned · Assigned prevention or vaccine · Randomized groups
- Comparison — Post-discharge malaria chemoprevention versus placebo
- Denominator — 1,049 randomized, with changing numbers under observation
- Window — Weeks 3–14 and 15–26 after discharge
- Limits — The second interval spans both sides of one. A waning difference is distinct from evidence of excess events later.

[Kwambai 2020](SOURCES.md#33264546) · NCT02671175 · [PMID 33264546](https://pubmed.ncbi.nlm.nih.gov/33264546/)

Article and tables · Figure 2 and results by period

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#pdmc-periods)

<a id="pdmc-malawi"></a>
### pdmc-malawi · Death from any cause or readmission for severe malaria or severe anemia

**86 events in 74 children versus 109 events in 85. Adjusted protective efficacy 31%.** 95% CI 5% to 50%.

- Multicenter randomized placebo-controlled trial · Children discharged after treatment for severe malarial anemia and transfusion in Malawi · Hospital readmission and mortality surveillance
- Index · Disease cohort · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Parasitic · Assigned prevention or vaccine · Randomized groups
- Comparison — Post-discharge malaria chemoprevention versus placebo
- Denominator — 1,414 randomized, 706 versus 708
- Window — Months 1–6 following enrollment
- Limits — The endpoint restricts the reasons for readmission, unlike the all-cause comparison in Kenya and Uganda. The months 1–6 comparison excludes the first month.

[Phiri 2012](SOURCES.md#22172305) · ISRCTN89727873 · [PMID 22172305](https://pubmed.ncbi.nlm.nih.gov/22172305/)

Abstract · Abstract, results

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

[Measurement index and dictionary terms](MEASURES.md#pdmc-malawi)

<a id="wash-symptoms"></a>
### wash-symptoms · Seven-day diarrhea prevalence in children

**3.5% with nutrition, 3.9% with water, sanitation and hygiene, and 5.7% in control. Adjusted differences versus control were −2.1 and −1.8 percentage points.** Respective 95% CIs −3.5 to −0.8 and −3.1 to −0.4 percentage points.

- WASH Benefits Bangladesh, seven-arm cluster-randomized trial · Rural Bangladeshi households enrolled during pregnancy, with index children and other eligible young children in their compounds · Caregiver-reported symptoms
- Index · Mixed populations · Intestine · Symptomatic illness · Symptoms or diary · Syndrome without specified cause · Assigned prevention or vaccine · Randomized regimens or strategies
- Comparison — Nutrition or water, sanitation and hygiene versus control
- Denominator — 720 clusters. Combined survey observations for the selected arms were 1,766 in nutrition, 1,902 in water, sanitation and hygiene, and 3,517 in control.
- Window — Previous seven days at year one and year two surveys, combined
- Limits — Caregivers knew their allocation. Repeated reports at two surveys are not unique children or a count of all episodes between visits.

[Luby 2018](SOURCES.md#29396217) · NCT01590095 · [PMID 29396217](https://pubmed.ncbi.nlm.nih.gov/29396217/)

Article and tables · Table 4, control versus intervention

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth)

[Measurement index and dictionary terms](MEASURES.md#wash-symptoms)

<a id="maled-length"></a>
### maled-length · Difference in length-for-age z score at two years

**Higher detection burden outside diarrheal episodes was associated with a difference of −0.41 in attained length-for-age z score.** 95% CI −0.61 to −0.21.

- Prospective birth cohort with repeated symptom and stool surveillance · Children followed from birth to two years at multiple MAL-ED study sites · Stool detection and child length
- Index · Mixed populations · Whole person · Organ complication · Clinical assessment · Several specified classes · Community or other follow-up · Observational groups
- Comparison — 90th versus 10th percentile of overall detection burden in stools obtained outside diarrheal episodes
- Denominator — 1,469 children completing two years with 35,622 valid stool samples, including samples taken during and outside illness
- Window — Stool follow-up through age two and length at two years
- Limits — The estimate compares modeled exposure percentiles. Nutrition, living conditions and baseline health can influence detection and growth. A positive sample is not an episode of illness.

[Rogawski 2018](SOURCES.md#30287125) · MAL-ED · [PMID 30287125](https://pubmed.ncbi.nlm.nih.gov/30287125/)

Article and tables · Figure 3, height attainment analysis for subclinical infections

Questions · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

[Measurement index and dictionary terms](MEASURES.md#maled-length)

<a id="thymus-illness"></a>
### thymus-illness · Infections in successive follow-up periods

**Fewer infections were reported during months 6–12 than months 0–6, and in the second year than the first.** P&lt;0.001 for each within-survivor comparison.

- Pooled single-arm clinical studies · Children receiving thymus tissue implantation at one US center in a series of open-label studies · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Burden or frequency · Defined study endpoint · Broad infection grouping · Care after immune reconstitution · Within-person change
- Comparison — Successive intervals after treatment among survivors
- Denominator — Comparisons restricted to children alive at one and two years respectively, from the treated cohort
- Window — Through two years
- Limits — Both comparisons require survival through the end of the later period. The early deaths are excluded by design. Care and exposure may change with age.

[Markert 2022](SOURCES.md#34362576) · DUKE-ATHYMIA · [PMID 34362576](https://pubmed.ncbi.nlm.nih.gov/34362576/)

Article and tables · Table III and results on infection over time

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-illness)

<a id="thymus-survival"></a>
### thymus-survival · Estimated survival after implantation

**Kaplan–Meier estimates were 77% at one year and 76% at two years.** 95% CIs 67.0–84.4% and 65.7–83.4%, respectively.

- Pooled single-arm clinical studies · Children receiving thymus tissue implantation at one US center in a series of open-label studies · Vital status
- Index · Inborn disorder · Clinical follow-up · Death or survival · Defined study endpoint · Broad infection grouping · Care after immune reconstitution · One series or uncontrolled exposure
- Comparison — Observed survival over time, single treated group
- Denominator — 95 children in the efficacy analysis
- Window — Through two years
- Limits — The full treated group and the efficacy group differ. This survival curve lacks a concurrent untreated comparison.

[Markert 2022](SOURCES.md#34362576) · DUKE-ATHYMIA · [PMID 34362576](https://pubmed.ncbi.nlm.nih.gov/34362576/)

Article and tables · Figure 2 and abstract for intervals

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-survival)

<a id="thymus-early-deaths"></a>
### thymus-early-deaths · Deaths attributed to infection

**Of 28 deaths during follow-up, 13 were attributed to infection. Twelve of those 13 occurred in the first year.** Descriptive result. No interval was extracted.

- Pooled single-arm clinical studies · Children receiving thymus tissue implantation at one US center in a series of open-label studies · Clinical follow-up and vital status
- Index · Inborn disorder · Clinical follow-up · Death or survival · Clinical assessment · Broad infection grouping · Care after immune reconstitution · One series or uncontrolled exposure
- Comparison — Timing among recorded deaths
- Denominator — 105 treated children in the full analysis, including 10 outside the efficacy set
- Window — First year and subsequent observed follow-up
- Limits — This summarizes attributed causes among deaths in the full series. It cannot establish how many deaths a specific immune measurement would have prevented.

[Markert 2022](SOURCES.md#34362576) · DUKE-ATHYMIA · [PMID 34362576](https://pubmed.ncbi.nlm.nih.gov/34362576/)

Article and tables · Table IV and results on deaths

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-early-deaths)

<a id="thymus-europe-deaths"></a>
### thymus-europe-deaths · Deaths and infections already present at implantation

**Nine of 12 children were alive at reported follow-up. Two died of pre-existing viral infections before evidence of new T-cell development. A third death occurred later in association with autoimmune thrombocytopenia.** Descriptive result. No interval was extracted.

- Single-center longitudinal case series · Children with complete DiGeorge syndrome treated in a European series · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Death or survival · Clinical assessment · Broad infection grouping · Care after immune reconstitution · One series or uncontrolled exposure
- Comparison — Serial observations after thymus tissue implantation
- Denominator — All 12 treated children
- Window — Median reported follow-up 49 months in those alive
- Limits — Pre-existing infection differs from new illness after treatment. Mortality reflects both immune and nonimmune complications.

[Davies 2017](SOURCES.md#28400115) · EUROPE-ATHYMIA · [PMID 28400115](https://pubmed.ncbi.nlm.nih.gov/28400115/)

Article and tables · Clinical outcomes and Table II

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-europe-deaths)

<a id="adult-fever"></a>
### adult-fever · Febrile neutropenia requiring antibiotics and recorded viral events

**12/13 recipients developed febrile neutropenia. The investigators also reported one case each of viral cystitis and CMV reactivation.** Descriptive result. No interval was extracted.

- Longitudinal treatment cohort · People receiving autologous transplantation for progressive multiple sclerosis · Clinical course
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Clinical assessment · Broad infection grouping · Care after immune reconstitution · One series or uncontrolled exposure
- Comparison — Complications recorded in the treated series
- Denominator — 13 recipients with serial sampling
- Window — Transplantation and follow-up
- Limits — Fever under a low-count criterion is distinct from organism-confirmed disease. The report does not link each event to an individual’s later thymic measurements.

[Cull 2017](SOURCES.md#28607754) · MS-CULL-AUTO · [PMID 28607754](https://pubmed.ncbi.nlm.nih.gov/28607754/)

Article and tables · Results on transplantation complications

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

[Measurement index and dictionary terms](MEASURES.md#adult-fever)

<a id="saliva-carriage"></a>
### saliva-carriage · Oral Candida detection and its association with salivary flow

**77% had positive oral rinse cultures. Higher stimulated flow correlated with lower fungal burden, r=−0.47.** P≤0.0001 for the correlation.

- Cross-sectional study of salivary gland function and oral carriage · People with Sjögren syndrome, 91 primary and 12 secondary cases · Oral rinse and saliva
- Index · Disease cohort · Oral or salivary · Detection or carriage · Laboratory detection · Fungal · Disease cohort under follow-up · Observational groups
- Comparison — Oral Candida burden in relation to stimulated salivary flow
- Denominator — 103 participants
- Window — Cross-sectional oral assessment
- Limits — The proportions detected depended on the method. Carriage is common and does not establish symptomatic disease.

[Radfar 2003](SOURCES.md#12973284) · PMID-12973284 · [PMID 12973284](https://pubmed.ncbi.nlm.nih.gov/12973284/)

Abstract · Abstract, results

Questions · [Saliva and oral health](ATLAS.md#salivary-flow)

[Measurement index and dictionary terms](MEASURES.md#saliva-carriage)

<a id="saliva-disease"></a>
### saliva-disease · Oral candidiasis on examination

**13.1% versus 2.5% had clinical findings of candidiasis. Denture stomatitis was the most common presentation.** P=0.007 for candidiasis.

- Case-control cross-sectional study · People with primary Sjögren syndrome and comparison participants at a Spanish oral medicine clinic · Clinical oral examination
- Index · Disease cohort · Oral or salivary · Symptomatic illness · Clinical assessment · Fungal · Disease cohort under follow-up · Observational groups
- Comparison — Primary Sjögren syndrome versus comparison participants
- Denominator — 61 with primary Sjögren syndrome and 122 controls
- Window — Examination visit
- Limits — The odds ratio of 3.95 in this report covers all oral lesions, including those unrelated to infection. It cannot be applied to candidiasis alone.

[Serrano 2020](SOURCES.md#31880282) · PMID-31880282 · [PMID 31880282](https://pubmed.ncbi.nlm.nih.gov/31880282/)

Article and tables · Table 3 and results on individual oral lesions

Questions · [Saliva and oral health](ATLAS.md#salivary-flow)

[Measurement index and dictionary terms](MEASURES.md#saliva-disease)

<a id="mast-events"></a>
### mast-events · Participants with events coded under infections and infestations

**14/35 (40%) versus 2/10 (20%).** Descriptive result. No interval was extracted.

- Phase 1b randomized double-blind placebo-controlled study · Adults with chronic spontaneous urticaria despite antihistamines · Clinical adverse-event follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Barzolvolimab versus placebo
- Denominator — 35 participants pooled across active schedules versus 10 receiving placebo
- Window — Through week 24
- Limits — A broad adverse-event category with only ten controls. Sparse counts cannot support an agent-specific risk estimate or show that any event was mediated by mast cells.

[Maurer 2025](SOURCES.md#40415544) · NCT04538794 · [PMID 40415544](https://pubmed.ncbi.nlm.nih.gov/40415544/)

Article and tables · Table 2, system organ class

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

[Measurement index and dictionary terms](MEASURES.md#mast-events)

<a id="prose-illness"></a>
### prose-illness · Rhinovirus-associated illnesses in respiratory surveillance

**170 vs 93 illnesses were associated with rhinovirus. The reported ratio for frequency of these illnesses was 0.64.** 95% CI 0.49–0.84.

- PROSE randomized trial, respiratory follow-up in two study groups · Children aged 6–17 with allergic asthma in eight US cities · Weekly nasal samples and respiratory symptoms
- Index · Immunomodulatory therapy · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Therapy or care strategy · Randomized regimens or strategies
- Comparison — Omalizumab added to usual asthma care versus usual care
- Denominator — 259 vs 89 children from a trial of 478. There were 313 vs 145 symptomatic illnesses in the two groups.
- Window — 90 days during the fall season
- Limits — Each child could have several illnesses. Figure 4 describes counts per child. The proportions of episodes linked to rhinovirus, 54% and 64%, have a different denominator. The virology and cellular subsets can differ.

[Esquivel 2017](SOURCES.md#28608756) · NCT01430403 · [PMID 28608756](https://pubmed.ncbi.nlm.nih.gov/28608756/)

Article results and figures · Results, respiratory illness and Figure 4A–B

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

[Measurement index and dictionary terms](MEASURES.md#prose-illness)

<a id="lilac-infections"></a>
### lilac-infections · Selected herpes-related adverse events

**Two cases of herpes zoster and one case of herpes keratitis were described with litifilimab.** Descriptive result. No interval was extracted.

- Phase 2 randomized study · Adults with systemic lupus and joint involvement in LILAC, part A · Adverse-event reports
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Trial adverse event · Viral · Therapy or care strategy · Within a randomized group
- Comparison — Reported cases with active treatment
- Denominator — 132 randomized in part A. The abstract does not allocate these cases to the individual active schedules.
- Window — Trial safety follow-up
- Limits — The abstract gives no matched event count for placebo in this description. A case listing cannot estimate a relative frequency.

[Furie 2022](SOURCES.md#36069871) · NCT02847598-A · [PMID 36069871](https://pubmed.ncbi.nlm.nih.gov/36069871/)

Abstract · Abstract, selected adverse events

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lilac-infections)

<a id="lilac-registry"></a>
### lilac-registry · Two separately coded respiratory event terms

**Upper respiratory tract infection was listed in 2/64 versus 6/56 participants. Nasopharyngitis was listed in 3/64 versus 2/56.** Descriptive result. No interval was extracted.

- Registry safety report for the randomized trial · Adults with systemic lupus in part A of LILAC · Reported nonserious adverse events
- Index · Immunomodulatory therapy · Airway · Symptomatic illness · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Observational groups
- Comparison — Principal litifilimab group versus placebo by treatment received
- Denominator — 64 versus 56 in safety groups EG003 and EG000
- Window — Through week 36 in part A
- Limits — Participants may contribute to both terms. The registry lists other adverse events using a 5% threshold across groups. A term missing from this list cannot be counted as zero.

[LILAC](SOURCES.md#nct02847598) · NCT02847598-A · [NCT02847598](https://clinicaltrials.gov/study/NCT02847598?tab=results)

Registry results · ClinicalTrials.gov results, Other adverse events, groups EG003 and EG000

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lilac-registry)

<a id="cmv-meaningful"></a>
### cmv-meaningful · At least one episode of CMV disease or treated asymptomatic infection

**26/87 versus 32/98, adjusted proportions 30.9% versus 31.1%. Adjusted risk difference −0.1 percentage points.** 95% CI −13.0 to 12.7 percentage points. P=0.064 for noninferiority.

- Open-label randomized noninferiority trial · Kidney or liver recipients at six Swiss centers with different prior CMV immune histories · Clinical follow-up and viral surveillance
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Viral · Therapy or care strategy · Randomized regimens or strategies
- Comparison — CMV immune monitoring strategy versus fixed-duration antiviral prophylaxis
- Denominator — 193 randomized. The modified analysis included 87 versus 98 recipients.
- Window — First year after transplantation
- Limits — The upper limit exceeded the 12-point margin. Similar estimates do not establish noninferiority. The definition includes treatment decisions as well as overt illness.

[Manuel 2024](SOURCES.md#37738676) · NCT02538172 · [PMID 37738676](https://pubmed.ncbi.nlm.nih.gov/37738676/)

Article and tables · Table 2 and Figure 2A

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-meaningful)

<a id="cmv-component"></a>
### cmv-component · First events classified as treated asymptomatic replication, viral syndrome or tissue-invasive disease

**First qualifying events comprised 18 versus 22 with asymptomatic replication treated, 6 versus 8 with viral syndrome and 2 versus 2 with tissue-invasive disease.** Descriptive result. No interval was extracted.

- Open-label randomized noninferiority trial · Kidney or liver recipients at six Swiss centers with different prior CMV immune histories · Clinical follow-up and viral surveillance
- Index · Acquired dysfunction · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Viral · Therapy or care strategy · Randomized regimens or strategies
- Comparison — CMV immune monitoring strategy versus fixed-duration antiviral prophylaxis
- Denominator — 193 randomized. The modified analysis included 87 versus 98 recipients.
- Window — First year after transplantation
- Limits — Small event counts limit component estimates. Table 2 also counts repeat episodes in a different analysis.

[Manuel 2024](SOURCES.md#37738676) · NCT02538172 · [PMID 37738676](https://pubmed.ncbi.nlm.nih.gov/37738676/)

Article and tables · Table 2, patients with an event, above the incidence-rate rows

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-component)

<a id="cmv-kidney-monitor"></a>
### cmv-kidney-monitor · CMV disease in kidney transplant recipients

**CMV disease occurred in 0 of 76 (0%) versus 2 of 74 (2.7%).** The text reports P = .149 for the phi coefficient. Table 3 lists P = .243.

- Open-label randomized noninferiority study · CMV-seropositive kidney transplant recipients receiving antithymocyte globulin induction · Transplant follow-up and viral surveillance
- Index · Acquired dysfunction · Clinical follow-up · Symptomatic illness · Defined study endpoint · Viral · Therapy or care strategy · Randomized regimens or strategies
- Comparison — Immune-guided versus fixed-duration prophylaxis
- Denominator — 76 versus 74 in the intention-to-treat population. Of these, 69 and 67 completed planned follow-up.
- Window — First 12 months after transplant
- Limits — With two cases, the comparison is imprecise. The observed zero cannot establish the absence of disease in similar recipients.

[Páez-Vega 2022](SOURCES.md#34228099) · NCT03123627 · [PMID 34228099](https://pubmed.ncbi.nlm.nih.gov/34228099/)

Author manuscript · Accepted manuscript, Figure 1, primary outcome and Table 3

> Catalog note · Table 3 and the text give the same disease and replication counts. A test of proportions and a comparison of time-to-event curves answer different questions. The two disease cases are included in the replication count.

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-kidney-monitor)

<a id="capsil-disease"></a>
### capsil-disease · CMV disease within one year

**9/100 (9%) versus 20/105 (19%). The reported difference of 10 percentage points subtracts the preemptive group from the prophylaxis group.** 95% CI 0.5 to 19.6 percentage points. P = .04. The reported group intervals were 3.3–14.7% and 14.4–26.7%.

- CAPSIL multicenter randomized trial · Adult CMV-seronegative liver recipients with a seropositive donor at six US centers · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Symptomatic illness · Defined study endpoint · Viral · Therapy or care strategy · Randomized regimens or strategies
- Comparison — Preemptive strategy versus routine prophylaxis
- Denominator — 205 randomized and followed, 100 versus 105
- Window — Through 12 months after transplant
- Limits — The randomized outcome includes events before day 100. Only a subset was available for the later immune analyses.

[Singh 2020](SOURCES.md#32286644) · NCT01552369 · [PMID 32286644](https://pubmed.ncbi.nlm.nih.gov/32286644/)

Article result excerpt · Results, primary outcome and trial abstract

Questions · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

[Measurement index and dictionary terms](MEASURES.md#capsil-disease)

<a id="subclass-clinical"></a>
### subclass-clinical · Improvement in a group with recurrent respiratory illness

**69/72 had a favorable clinical response by the authors’ assessment, including 42/45 previously given a conjugate vaccine.** Descriptive result. No interval was extracted.

- Uncontrolled follow-up after polysaccharide vaccination · Children and adolescents with recurrent upper respiratory illness and low pre-existing antipneumococcal immunity · Serum and clinical follow-up
- Index · Disease cohort · Clinical follow-up · Recovery or persistent effects · Clinical assessment · Syndrome without specified cause · Disease cohort under follow-up · One series or uncontrolled exposure
- Comparison — Antibody response in relation to the clinical course
- Denominator — 72 participants. 45 previously received a conjugate vaccine.
- Window — Approximately one, three and six months after immunization
- Limits — There is no untreated group and the abstract does not state an episode threshold for improvement. A recurrent illness can improve over time regardless of intervention.

[Estrada 2016](SOURCES.md#26517331) · PMID-26517331 · [PMID 26517331](https://pubmed.ncbi.nlm.nih.gov/26517331/)

Abstract · Abstract, results

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

[Measurement index and dictionary terms](MEASURES.md#subclass-clinical)

<a id="subclass-crossover"></a>
### subclass-crossover · Infections per participant-year

**Mean 1.76 versus 1.55 in the intention-to-treat columns. Per-protocol means were 1.77 versus 1.57.** SD 1.92 versus 1.94 for the intention-to-treat estimates. Table 2 gives P=0.56 there and P=0.58 per protocol.

- Multicenter randomized crossover trial · Dutch participants with IgG subclass deficiency, impaired specific polysaccharide response or both and recurrent infection · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Burden or frequency · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Crossover periods
- Comparison — Immunoglobulin replacement versus prophylactic antibiotics
- Denominator — 64 participants, 55 adults and nine children. 58 contributed replacement periods and 56 prophylaxis periods.
- Window — Two twelve-month periods with a three-month interval
- Limits — The same people can contribute to each period. Missing periods and censoring matter. A nonsignificant test does not establish equal effectiveness.

[Smits 2021](SOURCES.md#33206257) · SMITS-CROSSOVER · [PMID 33206257](https://pubmed.ncbi.nlm.nih.gov/33206257/)

Article and tables · Table 2, infections per patient per year

> Source note · The abstract gives P=0.58 for the overall comparison. Table 2 gives P=0.56 in the intention-to-treat columns and P=0.58 in the per-protocol columns. The atlas labels the two analyses separately.

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

[Measurement index and dictionary terms](MEASURES.md#subclass-crossover)

<a id="subclass-severe"></a>
### subclass-severe · Severe infections per participant-year

**Mean 0.11 versus 0.09.** SD 0.60 versus 0.36. P=0.83.

- Multicenter randomized crossover trial · Dutch participants with IgG subclass deficiency, impaired specific polysaccharide response or both and recurrent infection · Clinical follow-up
- Index · Inborn disorder · Clinical follow-up · Serious or severe illness · Defined study endpoint · Broad infection grouping · Therapy or care strategy · Crossover periods
- Comparison — Immunoglobulin replacement versus prophylactic antibiotics
- Denominator — 64 participants, 55 adults and nine children. 58 contributed replacement periods and 56 prophylaxis periods.
- Window — Two twelve-month periods with a three-month interval
- Limits — Few severe events contribute, so precision is limited. These events are a subset of all infections.

[Smits 2021](SOURCES.md#33206257) · SMITS-CROSSOVER · [PMID 33206257](https://pubmed.ncbi.nlm.nih.gov/33206257/)

Article and tables · Table 2, severe infections per patient per year

> Source note · The abstract gives P=0.58 for the overall comparison. Table 2 gives P=0.56 in the intention-to-treat columns and P=0.58 in the per-protocol columns. The atlas labels the two analyses separately.

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

[Measurement index and dictionary terms](MEASURES.md#subclass-severe)

<a id="dialysis-hbv"></a>
### dialysis-hbv · Hepatitis B infection during follow-up

**6.4% versus 5.4%.** No contrast interval reported in the abstract.

- Double-blind randomized placebo-controlled vaccine trial · US patients receiving hemodialysis in a historical trial · Infection surveillance
- Index · Acquired dysfunction · Clinical follow-up · New event · Surveillance · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Historical hepatitis B vaccine versus placebo
- Denominator — 1,311 trial participants. The abstract does not report separate arm denominators.
- Window — 25 months
- Limits — The incidence was much lower than anticipated. The small observed difference is insufficient to establish equivalence or infer performance of later vaccines.

[Stevens 1984](SOURCES.md#6235453) · PMID-6235453 · [PMID 6235453](https://pubmed.ncbi.nlm.nih.gov/6235453/)

Abstract · Abstract, infection follow-up

Questions · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

[Measurement index and dictionary terms](MEASURES.md#dialysis-hbv)

<a id="dialysis-incident"></a>
### dialysis-incident · Reported new hepatitis B infections

**No new episodes were reported.** Descriptive result. No interval was extracted.

- Open nonrandomized follow-up across two schedules · People on long-term dialysis enrolled in a prospective vaccine study · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · New event · Clinical assessment · Viral · Community or other follow-up · One series or uncontrolled exposure
- Comparison — Events observed in a vaccinated cohort with no control group
- Denominator — 272 enrolled, 248 completed the schedule and nine contributed at month 72
- Window — Up to 72 months
- Limits — Observation times differed, person-time was not given in the abstract and few reached the final visit. A zero event report cannot establish complete protection.

[Fabrizi 2020](SOURCES.md#32144074) · PMID-32144074 · [PMID 32144074](https://pubmed.ncbi.nlm.nih.gov/32144074/)

Abstract · Abstract, results

Questions · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

[Measurement index and dictionary terms](MEASURES.md#dialysis-incident)

<a id="bela-surveillance"></a>
### bela-surveillance · CMV in blood during follow-up

**Estimated two-year cumulative incidence of CMV viremia meeting the study criterion was 50.0% vs 34.4%.** P = .047. The article gives unusually narrow intervals for the group estimates and no corresponding interval for the difference.

- Observational transplant cohort · CMV-seronegative kidney recipients in an observational study, including a subgroup with seropositive donors · CMV surveillance in blood
- Index · Immunomodulatory therapy · Blood or serum · Detection or carriage · Laboratory detection · Viral · Therapy or care strategy · Observational groups
- Comparison — Belatacept-based vs tacrolimus-based maintenance among seronegative recipients of seropositive grafts
- Denominator — 308 recipients overall, 168 with seropositive donors. This comparison included 104 vs 64.
- Window — First two years after kidney transplantation
- Limits — Treatment differed by era and included concurrent therapy. The endpoint measures detection in blood and does not establish tissue disease.

[Karadkhele 2021](SOURCES.md#32519434) · PMID-32519434 · [PMID 32519434](https://pubmed.ncbi.nlm.nih.gov/32519434/)

Article and tables · Table 2 and Figure 7, cumulative incidence within the donor-positive subgroup

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

[Measurement index and dictionary terms](MEASURES.md#bela-surveillance)

<a id="bela-pooled"></a>
### bela-pooled · Reported CMV infection across trial definitions

**Risk ratio 1.25 within two years and 0.95 at three to five years.** 95% CIs 0.86 to 1.84 and 0.62 to 1.44 respectively.

- Systematic review, selected randomized trial meta-analyses · Kidney transplant recipients included in randomized comparisons of maintenance therapy · Clinical and laboratory follow-up as defined in the component trials
- Index · Immunomodulatory therapy · Clinical follow-up · Any infection · Pooled or reviewed reports · Viral · Therapy or care strategy · Pooled or mixed designs
- Comparison — Belatacept versus calcineurin inhibitor regimens
- Denominator — Six short-term studies with 2,089 recipients and three medium-term studies with 1,098. Follow-up groups can overlap.
- Window — Within two years and at three to five years
- Limits — The review includes repeat reports of trials, different comparators and broader populations than the seronegative cohort. Both intervals permit differences. Count this as a synthesis.

[Abad 2026](SOURCES.md#42732395) · BELATACEPT-REVIEW · [PMID 42732395](https://pubmed.ncbi.nlm.nih.gov/42732395/)

Article and tables · Figure 2, analyses A1.1.1 and A1.1.2

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

[Measurement index and dictionary terms](MEASURES.md#bela-pooled)

<a id="flu-age-illness"></a>
### flu-age-illness · Protocol-defined influenza-like illness with laboratory-confirmed influenza

**228/15,991 (1.4%) versus 301/15,998 (1.9%). Relative efficacy 24.2%.** 95% CI 9.7% to 36.5% for relative efficacy.

- Randomized double-blind active-comparator trial · Adults aged at least 65 enrolled at 126 US and Canadian centers across the 2011–12 and 2012–13 seasons · Illness surveillance
- Index · Vaccinated cohort · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized regimens or strategies
- Comparison — High-dose versus standard-dose inactivated influenza vaccine
- Denominator — 31,989 enrolled, 15,991 versus 15,998
- Window — Surveillance during the 2011–12 and 2012–13 seasons
- Limits — The reference group received an active vaccine. Relative efficacy is a proportional change, not a 24-point absolute difference.

[DiazGranados 2014](SOURCES.md#25119609) · NCT01427309 · [PMID 25119609](https://pubmed.ncbi.nlm.nih.gov/25119609/)

Abstract · Abstract, results

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-illness)

<a id="flu-age-pneumonia"></a>
### flu-age-pneumonia · Serious pneumonia classified during review of adverse events

**Reported relative efficacy 39.8%.** 95% CI 19.3% to 55.1%.

- Secondary assessment of reported serious adverse events · Participants aged at least 65 in the same US and Canadian influenza vaccine trial · Clinical follow-up
- Index · Vaccinated cohort · Lung · Serious or severe illness · Adjudicated outcome · Syndrome without specified cause · Assigned prevention or vaccine · Randomized regimens or strategies
- Comparison — High-dose versus standard-dose inactivated influenza vaccine
- Denominator — 31,989 participants in the parent trial, 15,991 versus 15,998
- Window — Six to eight months after vaccination
- Limits — Serious pneumonia does not require laboratory confirmation of influenza. This secondary report reuses the trial participants.

[DiazGranados 2015](SOURCES.md#26212007) · NCT01427309 · [PMID 26212007](https://pubmed.ncbi.nlm.nih.gov/26212007/)

Abstract · Abstract, results

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Measurement index and dictionary terms](MEASURES.md#flu-age-pneumonia)

<a id="hae-respiratory"></a>
### hae-respiratory · Participants with reported upper respiratory tract infection and nasopharyngitis

**Upper respiratory infection was listed for three participants in each of four groups. Nasopharyngitis occurred in 1/43 versus 3/42 and 8/43 versus 3/44 in the two comparisons.** Descriptive result. No interval was extracted.

- Crossover trial adverse-event registry · Treated participants with hereditary angioedema in the COMPACT trial · Reported nonserious events
- Index · Inborn disorder · Airway · Symptomatic illness · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Crossover periods
- Comparison — Active periods versus corresponding placebo periods
- Denominator — 43 contributed to each active group, 42 to the matched lower-volume placebo and 44 to the matched higher-volume placebo
- Window — During treatment over up to 32 weeks
- Limits — The same participant can appear in two periods or under both terms. The registry has a 5% reporting threshold for nonserious events. These are small unpaired tabulations.

[COMPACT](SOURCES.md#nct01912456) · NCT01912456 · [NCT01912456](https://clinicaltrials.gov/study/NCT01912456?tab=results)

Registry results · Other adverse events, EG000 versus EG003 and EG001 versus EG002

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

[Measurement index and dictionary terms](MEASURES.md#hae-respiratory)

<a id="hae-rhinitis"></a>
### hae-rhinitis · Participants with nasopharyngitis

**0/29 and 3/29 during active periods versus 2/28 with placebo.** Descriptive result. No interval was extracted.

- Registry safety report · Participants receiving recombinant C1 inhibitor or placebo during a crossover study · Reported nonserious adverse events
- Index · Inborn disorder · Airway · Symptomatic illness · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Crossover periods
- Comparison — Two active treatment periods and placebo
- Denominator — 29 participants in each active period and 28 in the placebo period
- Window — Registry safety window of 20 weeks
- Limits — There is a reported zero in one group. Categories absent from the listing may instead fall below the 5% threshold. The counts do not provide a paired contrast.

[Recombinant C1 inhibitor study](SOURCES.md#nct02247739) · NCT02247739 · [NCT02247739](https://clinicaltrials.gov/study/NCT02247739?tab=results)

Registry results · Other adverse events, nasopharyngitis, EG000–EG002

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

[Measurement index and dictionary terms](MEASURES.md#hae-rhinitis)

<a id="falciparum-aki"></a>
### falciparum-aki · Progression to kidney injury defined by a further rise in creatinine during admission

**17 of 62 met the criterion. The subdistribution hazard ratio for control versus acetaminophen was 3.0.** 95% CI 1.1–8.5, P = 0.034. Site-adjusted analysis with death as a competing event.

- Open randomized adjunctive treatment trial · Patients with severe or moderately severe falciparum malaria at two hospitals in Bangladesh · Hospital follow-up
- Index · Disease cohort · Kidney · Organ complication · Defined study endpoint · Parasitic · Course in diagnosed cases · Randomized groups
- Comparison — Control versus acetaminophen
- Denominator — All 62 randomized patients
- Window — During admission
- Limits — The hazard contrast uses the reverse group order to the marker summary. The figure caption has inconsistent group fractions. This record uses the total and the reported model.

[Plewes 2018](SOURCES.md#29538635) · NCT01641289 · [PMID 29538635](https://pubmed.ncbi.nlm.nih.gov/29538635/)

Article and tables · Results, Outcomes, paragraph before Figure 3 and Figure 3 caption

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#falciparum-aki)

<a id="knowlesi-aki"></a>
### knowlesi-aki · Acute kidney injury developing after enrollment

**10 participants (5%) with acetaminophen and 15 (8%) in the control group developed kidney injury.** P = 0.22. No contrast interval extracted.

- Open randomized adjunctive treatment trial (PACKNOW) · Malaysian patients aged 12–96 with knowlesi malaria of any severity · Clinical follow-up
- Index · Disease cohort · Kidney · Organ complication · Defined study endpoint · Parasitic · Course in diagnosed cases · Randomized groups
- Comparison — Acetaminophen versus no acetaminophen alongside antimalarial care
- Denominator — 396 randomized, 199 versus 197. Reported counts and rounded percentages.
- Window — After enrollment during acute illness
- Limits — The percentages are reported against allocated groups. Persistent injury among those affected at baseline is analyzed separately.

[Cooper 2022](SOURCES.md#35180298) · NCT03056391 · [PMID 35180298](https://pubmed.ncbi.nlm.nih.gov/35180298/)

Article and tables · Results, paragraph reporting acute kidney injury after enrollment

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#knowlesi-aki)

<a id="aster-support"></a>
### aster-support · Days alive without mechanical ventilation, vasopressors or kidney replacement

**Mean days alive without support were 20.2 with acetaminophen and 19.6 with placebo, a difference of 0.6 days.** 95% CIs 18.8–21.6 and 18.2–21.0 for the means, −1.4 to 2.6 for the difference. P = .56.

- Double-blind randomized trial (ASTER) · US adults with sepsis and respiratory or circulatory dysfunction at 40 hospitals · Hospital follow-up
- Index · Disease cohort · Clinical follow-up · Composite or mixed endpoints · Defined study endpoint · Syndrome without specified cause · Course in diagnosed cases · Randomized groups
- Comparison — Acetaminophen versus placebo
- Denominator — 447 randomized, 227 vs 220. The survival and support figure includes 441 with complete 28-day follow-up.
- Window — Through day 28
- Limits — The composite can mask differences in individual organs. The trial did not require detectable cell-free hemoglobin. This interval allows both shorter and longer support-free survival.

[Ware 2024](SOURCES.md#38762798) · NCT04291508 · [PMID 38762798](https://pubmed.ncbi.nlm.nih.gov/38762798/)

Article and tables · Results, primary outcome and Table 2. Compare the complete follow-up plot in Figure 2

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

[Measurement index and dictionary terms](MEASURES.md#aster-support)

<a id="uganda-density"></a>
### uganda-density · Relative blood parasite density at positive visits

**Estimated density ratio per year of age 0.78.** 95% CI 0.77–0.79.

- Three longitudinal cohorts with active and illness-triggered ascertainment. Linear summaries of age and household exposure. · Ugandan children aged 6 months to 10 years at enrollment across three sites · Blood and clinical visits
- Index · Community cohort · Blood or serum · Burden or frequency · Laboratory detection · Parasitic · Course in diagnosed cases · Observational groups
- Comparison — Association per additional year of age, accounting for estimated household exposure
- Denominator — 773 of 1,021 children had at least one patent infection. The models use repeated positive visits.
- Window — Visits with detected falciparum infection during 2011–2014
- Limits — This model is conditional on detection. It cannot estimate the probability of remaining uninfected. Associations varied with the exposure setting.

[Rodriguez-Barraquer 2018](SOURCES.md#30044224) · PMID-30044224 · [PMID 30044224](https://pubmed.ncbi.nlm.nih.gov/30044224/)

Article and tables · Table 2, all data, parasite density and Statistical analyses

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#uganda-density)

<a id="uganda-temperature"></a>
### uganda-temperature · Measured temperature conditional on concurrent parasite density

**Estimated mean difference per year of age −0.07 °C at a given density.** 95% CI −0.08 to −0.06 °C. Bounds in the source are printed in descending order.

- Three longitudinal cohorts with active and illness-triggered ascertainment. Linear summaries of age and household exposure. · Ugandan children aged 6 months to 10 years at enrollment across three sites · Blood and clinical visits
- Index · Community cohort · Whole person · Course after diagnosis · Clinical assessment · Parasitic · Course in diagnosed cases · Observational groups
- Comparison — Association per additional year of age, accounting for exposure and log parasite density
- Denominator — 773 of 1,021 children had at least one patent infection. The models use repeated positive visits.
- Window — Visits with detected falciparum infection during 2011–2014
- Limits — The analysis conditions on a variable that age and prior exposure may both influence. A temperature measurement gives no direct estimate of tissue injury.

[Rodriguez-Barraquer 2018](SOURCES.md#30044224) · PMID-30044224 · [PMID 30044224](https://pubmed.ncbi.nlm.nih.gov/30044224/)

Article and tables · Table 2, all data, objective temperature and footnote

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#uganda-temperature)

<a id="uganda-illness"></a>
### uganda-illness · Fever given detected infection

**Estimated odds ratio for symptomatic disease per year of age 0.78.** 95% CI 0.75–0.82.

- Three longitudinal cohorts with active and illness-triggered ascertainment. Linear summaries of age and household exposure. · Ugandan children aged 6 months to 10 years at enrollment across three sites · Blood and clinical visits
- Index · Community cohort · Clinical follow-up · Symptomatic illness · Clinical and laboratory criteria · Parasitic · Course in diagnosed cases · Observational groups
- Comparison — Association per additional year of age, accounting for estimated household exposure
- Denominator — 773 of 1,021 children had at least one patent infection. The models use repeated positive visits.
- Window — Visits with detected falciparum infection during 2011–2014
- Limits — The same point estimate as the density ratio has a different meaning here. This model concerns symptoms among positive visits.

[Rodriguez-Barraquer 2018](SOURCES.md#30044224) · PMID-30044224 · [PMID 30044224](https://pubmed.ncbi.nlm.nih.gov/30044224/)

Article and tables · Table 2, all data, symptomatic disease and Statistical analyses

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#uganda-illness)

<a id="mali-detection"></a>
### mali-detection · Time to first blood-stage detection by PCR or microscopy

**219/251 had at least one detected infection. Median days to first PCR detection were 81, 76, 91 and 95. By microscopy the medians were 85, 82, 92 and 110.** Log-rank P = .37 by PCR and .020 by microscopy. PCR median 95% CIs were 71–100, 74–88, 80–117 and 82–115 days.

- Longitudinal cohort across a transmission season · Malian children and young adults aged 4–25 without blood-stage infection by PCR at enrollment · Surveillance visits
- Index · Community cohort · Blood or serum · Detection or carriage · Laboratory detection · Parasitic · Community or other follow-up · Observational groups
- Comparison — Time to the first event across age groups
- Denominator — 251 of 547 participants were PCR negative at enrollment. Age groups 4–6, 7–9, 10–14 and 15–25 years included 59, 126, 44 and 22 people.
- Window — Six-month season with repeat blood sampling over seven months
- Limits — The age comparison changed with ascertainment. Interval testing can miss brief infections. The PCR result does not establish equivalent exposure or infection rates.

[Tran 2013](SOURCES.md#23487390) · PMID-23487390 · [PMID 23487390](https://pubmed.ncbi.nlm.nih.gov/23487390/)

Article and tables · Tables 1–2 and Figure 1B–C

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#mali-detection)

<a id="mali-illness"></a>
### mali-illness · Time to clinical malaria under active follow-up and self-referral

**At least one episode in 41/59, 87/126, 25/44 and 6/22 participants, respectively. Median time to first illness was 122, 147 and 162 days in the younger groups and was not estimable in the oldest.** Log-rank P = .0038 for time to first illness. Only six participants in the oldest group experienced an episode.

- Longitudinal cohort across a transmission season · Malian children and young adults aged 4–25 without blood-stage infection by PCR at enrollment · Surveillance visits
- Index · Community cohort · Clinical follow-up · Symptomatic illness · Surveillance · Parasitic · Community or other follow-up · Observational groups
- Comparison — Time to the first event across age groups
- Denominator — 251 of 547 participants were PCR negative at enrollment. Age groups 4–6, 7–9, 10–14 and 15–25 years included 59, 126, 44 and 22 people.
- Window — Six-month season with repeat blood sampling over seven months
- Limits — Age is an imperfect measure of previous exposure. Lower illness frequency can reflect a lower burden or less illness at a given burden. The event comparison cannot separate them.

[Tran 2013](SOURCES.md#23487390) · PMID-23487390 · [PMID 23487390](https://pubmed.ncbi.nlm.nih.gov/23487390/)

Article and tables · Tables 1–2 and Figure 1A

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

[Measurement index and dictionary terms](MEASURES.md#mali-illness)

<a id="renal-survivors"></a>
### renal-survivors · Deaths among diagnosed patients before post-illness testing

**8 of 40 transplant recipients and 3 of 14 patients on dialysis died. Immune tests were available for 26 of 32 and 11 of 11 survivors, respectively.** Descriptive result. No interval was extracted.

- Clinical follow-up with immune testing in a subset of survivors · People diagnosed with COVID-19 during 2020 after kidney transplantation or on dialysis · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Death or survival · Clinical assessment · Viral · Course in diagnosed cases · Observational groups
- Comparison — Kidney transplant versus dialysis cohorts
- Denominator — 40 transplant recipients and 14 patients on dialysis at diagnosis
- Window — From diagnosis through acute follow-up
- Limits — The compared groups were selected by kidney disease and treatment. The tested group further conditions on survival and attendance.

[Bertrand 2021](SOURCES.md#34805494) · PMID-34805494 · [PMID 34805494](https://pubmed.ncbi.nlm.nih.gov/34805494/)

Article and tables · Results, first paragraph

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#renal-survivors)

<a id="graft-cmv-events"></a>
### graft-cmv-events · CMV reactivation defining groups in a repertoire analysis

**13 of the 34 seropositive recipients had a recorded reactivation. The other 21 had none recorded.** Descriptive result. No interval was extracted.

- Longitudinal transplant cohort stratified by recipient CMV status and observed reactivation · Recipients of allogeneic hematopoietic cell transplants at a center in Geneva · Post-transplant clinical monitoring
- Index · Acquired dysfunction · Clinical follow-up · Reactivation · Surveillance · Viral · Care after immune reconstitution · Descriptive follow-up
- Comparison — Documented reactivation versus no recorded reactivation among seropositive recipients
- Denominator — 54 donor–recipient pairs. Of the recipients, 20 were seronegative and 34 seropositive.
- Window — First year after transplantation
- Limits — Reactivation can occur before the later immune sample. The classification does not require organ disease.

[Schäfer 2024](SOURCES.md#39047210) · PMID-39047210 · [PMID 39047210](https://pubmed.ncbi.nlm.nih.gov/39047210/)

Article and tables · Results, group definitions preceding Figure 2

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#graft-cmv-events)

<a id="copd-exacerbation"></a>
### copd-exacerbation · Respiratory samples with rhinovirus detection

**53.3% at exacerbation presentation versus 17.2% in the stable state.** P &lt; 0.001. Per-visit denominators are absent from the abstract.

- Longitudinal cohort with symptom diaries and respiratory testing · People living with COPD observed at routine and illness visits · Sputum and diary follow-up
- Index · Disease cohort · Airway · Detection or carriage · Laboratory detection · Viral · Disease cohort under follow-up · Observational groups
- Comparison — Clinical exacerbation versus stable visits
- Denominator — 77 people, 388 sputum samples tested for rhinovirus
- Window — During follow-up including recovery from exacerbations
- Limits — Participants could contribute several specimens. Testing during an episode does not identify the cause of each exacerbation.

[George 2014](SOURCES.md#24627537) · PMID-24627537 · [PMID 24627537](https://pubmed.ncbi.nlm.nih.gov/24627537/)

Abstract · Abstract, visit comparison

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#copd-exacerbation)

<a id="asthma-households"></a>
### asthma-households · Detection across nasal samples and adjusted infection odds

**38 of 378 (10.1%) samples versus 32 of 375 (8.5%). Adjusted odds ratio 1.15.** 95% CI 0.71–1.87.

- Longitudinal household study with serial sampling, symptom diaries and mixed models · Cohabiting pairs including one partner with atopic asthma and one healthy partner · Nasal samples and daily symptoms
- Index · Disease cohort · Airway · Detection or carriage · Laboratory detection · Viral · Disease cohort under follow-up · Observational groups
- Comparison — Atopic asthma versus healthy household partner
- Denominator — 76 pairs, 753 respiratory samples
- Window — Serial follow-up including first detected episodes
- Limits — The confidence interval allows differences in either direction. The specimens are repeated measures. Sharing a household does not equalize all exposures.

[Corne 2002](SOURCES.md#11897281) · PMID-11897281 · [PMID 11897281](https://pubmed.ncbi.nlm.nih.gov/11897281/)

Abstract · Abstract, Findings

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#asthma-households)

<a id="asthma-lower"></a>
### asthma-lower · Lower respiratory involvement at the first detected rhinovirus infection

**12 of 28 versus 4 of 23 first infections had lower respiratory involvement. Lower respiratory symptoms were more severe and lasted longer in the asthma group.** P = 0.051 for lower respiratory involvement. P = 0.001 for symptom severity and 0.005 for duration.

- Longitudinal household study with serial sampling, symptom diaries and mixed models · Cohabiting pairs including one partner with atopic asthma and one healthy partner · Nasal samples and daily symptoms
- Index · Disease cohort · Airway · Symptomatic illness · Symptoms or diary · Viral · Course in diagnosed cases · Observational groups
- Comparison — Atopic asthma versus healthy household partner
- Denominator — First infections in 28 participants with asthma and 23 comparison participants for the lower respiratory event analysis
- Window — Serial follow-up including first detected episodes
- Limits — The three comparisons use different endpoints. A severity difference observed among detected cases cannot estimate infection incidence.

[Corne 2002](SOURCES.md#11897281) · PMID-11897281 · [PMID 11897281](https://pubmed.ncbi.nlm.nih.gov/11897281/)

Abstract · Abstract, Findings

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#asthma-lower)

<a id="rhino-duration"></a>
### rhino-duration · Duration of laboratory detection during a naturally acquired episode

**Mean detection lasted 11.4, 10.1 and 40.9 days respectively. The last estimate pooled two schedules. For the eight patients sampled on a comparable schedule the mean was 31.5 days.** 95% CIs 8.2–14.7, 7.4–12.9, 26.4–55.4 and 18.5–44.5 days, respectively.

- Serial follow-up of respiratory illness and household contacts · Immunocompetent children and adults and people with primary hypogammaglobulinemia · Nasal samples
- Index · Inborn disorder · Airway · Persistence or clearance · Laboratory detection · Viral · Course in diagnosed cases · Observational groups
- Comparison — Children, adults and patients with primary antibody deficiency
- Denominator — 20 episodes in 20 children, 21 in 21 adults and 21 in 13 people with antibody deficiency.
- Window — From detection until a negative test or different type was detected
- Limits — Four people contributed to both series. Visit spacing affects the estimated duration. Detection does not establish infectiousness or bronchial inflammation.

[Peltola 2013](SOURCES.md#23490188) · PMID-23490188 · [PMID 23490188](https://pubmed.ncbi.nlm.nih.gov/23490188/)

Article and tables · Table 1 and Figure 1. Results, separate and combined follow-up series

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

[Measurement index and dictionary terms](MEASURES.md#rhino-duration)

<a id="influenza-illness-time"></a>
### influenza-illness-time · Duration of influenza-like illness among confirmed infections

**The event time ratio was 0.18 for higher relative to lower antibody.** 95% CI 0.05–0.61.

- Household follow-up with symptom diaries and age- and sex-adjusted models · Household study participants aged 15 or older with PCR-confirmed influenza in Nicaragua · Baseline serum and diary follow-up
- Index · Community cohort · Clinical follow-up · Course after diagnosis · Symptoms or diary · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Higher versus lower antibody to neuraminidase at enrollment, using the study cutoff of 80
- Denominator — 52 PCR-positive infections in the age stratum in Table 1. The model-specific count is not separately identified in Figure 5.
- Window — Symptom onset to resolution, 2013 and 2015 seasons
- Limits — The model assigned half a day to cases without symptoms. Many cutoffs and symptoms were examined. Enrollment can follow illness onset in index cases, and the corresponding association was unclear in children.

[Maier 2020](SOURCES.md#31300819) · HITS-NICARAGUA · [PMID 31300819](https://pubmed.ncbi.nlm.nih.gov/31300819/)

Article and tables · Table 1 totals, Results on symptom duration and Figure 5D

Questions · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

[Measurement index and dictionary terms](MEASURES.md#influenza-illness-time)

<a id="kilifi-repeat"></a>
### kilifi-repeat · Adjusted incidence of a second RSV infection in the first six months after a first

**Adjusted hazard ratio 0.30 relative to primary incidence.** 95% CI 0.21–0.42, P &lt; 0.001.

- Birth cohort with clinical surveillance and serological ascertainment under the primary pragmatic definition · Children in the Kilifi birth cohort in Kenya · Community follow-up
- Index · Community cohort · Clinical follow-up · Recurrence or reinfection · Surveillance · Viral · Community or other follow-up · Observational groups
- Comparison — Second infection during the first six months after a first infection versus primary incidence
- Denominator — 635 children. The primary classification yielded 598 infections including 411 first infections.
- Window — Birth cohort followed from 2002 to 2005
- Limits — The comparison changes with elapsed time. The cohort used both clinical testing and serology, which can miss some episodes and assign dates imprecisely.

[Ohuma 2012](SOURCES.md#23059788) · KILIFI-RSV · [PMID 23059788](https://pubmed.ncbi.nlm.nih.gov/23059788/)

Article and tables · Table 3, first six months after primary infection

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#kilifi-repeat)

<a id="kilifi-severe"></a>
### kilifi-severe · Severe lower respiratory illness among identified infections

**9 of 187 repeat infections and 58 of 411 first infections met the severe definition. Age-adjusted risk ratio 0.58.** 95% CI 0.29–1.18, P = 0.14.

- Birth cohort with clinical surveillance and serological ascertainment under the primary pragmatic definition · Children in the Kilifi birth cohort in Kenya · Community follow-up
- Index · Community cohort · Clinical follow-up · Serious or severe illness · Clinical and laboratory criteria · Viral · Course in diagnosed cases · Observational groups
- Comparison — All repeat infections versus first infections, adjusting for age class
- Denominator — 598 classified episodes in the cohort of 635 children
- Window — Birth cohort followed from 2002 to 2005
- Limits — The denominators count episodes. Restricting to detected infections changes the clinical question. The adjusted estimate remains compatible with little difference.

[Ohuma 2012](SOURCES.md#23059788) · KILIFI-RSV · [PMID 23059788](https://pubmed.ncbi.nlm.nih.gov/23059788/)

Article and tables · Table 5, severe lower respiratory illness

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#kilifi-severe)

<a id="rsv-older-cases"></a>
### rsv-older-cases · Seasonal RSV illness by symptomatic PCR testing or seroconversion

**22 of 527 (4.2%) and 37 of 513 (7.2%) met the seasonal definition. Of the 59, 20 were identified only by PCR, 23 only by serology and 16 by both. Symptoms lasted a mean of 19 days in the 36 PCR-confirmed episodes.** Seasonal 95% CIs as printed in Table 2, 2.6–6.3% and 5.5–10.2%. These are separate incidence intervals.

- Prospective observational study with weekly contact, home assessment and serology (RESCEU) · European adults aged 60–100, predominantly living independently · Community follow-up
- Index · Community cohort · Airway · Composite or mixed endpoints · Surveillance · Viral · Community or other follow-up · Descriptive follow-up
- Comparison — Broad seasonal case definition versus the subgroup with PCR-confirmed acute illness
- Denominator — 1,040 participants in two seasonal cohorts of 527 and 513 people
- Window — One season per participant in 2017–2018 or 2018–2019
- Limits — The seasons involved separate people. The symptom duration pertains to the PCR-confirmed subgroup and cannot be assigned to everyone meeting the broader definition.

[Korsten 2021](SOURCES.md#33060153) · NCT03621930 · [PMID 33060153](https://pubmed.ncbi.nlm.nih.gov/33060153/)

Author manuscript · Manuscript, Tables 2 and 4 and Results, lines 160–166 and 181–184

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#rsv-older-cases)

<a id="rsv-older-hospital"></a>
### rsv-older-hospital · Admissions or deaths attributed to RSV in the observed seasons

**Four admissions followed tested episodes. All four were PCR-negative for RSV. No respiratory deaths were observed.** Descriptive result. No interval was extracted.

- Prospective observational study with weekly contact, home assessment and serology (RESCEU) · European adults aged 60–100, predominantly living independently · Community follow-up
- Index · Community cohort · Clinical follow-up · Health care use · Clinical assessment · Viral · Community or other follow-up · Descriptive follow-up
- Comparison — Events during clinical follow-up without a treatment comparator
- Denominator — 805 tested acute respiratory illness episodes, including 36 with RSV. Missed visits are counted separately.
- Window — One season per participant in 2017–2018 or 2018–2019
- Limits — Four additional admissions occurred among 39 missed visits. Those four lacked molecular testing and only three had serology available, all negative. Severe RSV disease could have been missed.

[Korsten 2021](SOURCES.md#33060153) · NCT03621930 · [PMID 33060153](https://pubmed.ncbi.nlm.nih.gov/33060153/)

Author manuscript · Manuscript, Results, lines 178–187 and Table 4

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#rsv-older-hospital)

<a id="pcd-baseline"></a>
### pcd-baseline · Initial categories based on respiratory microbiology and illness

**21 had negative sputum, 41 were classified as colonized and 20 as having acute infection.** No contrast interval reported in the abstract.

- Multicenter longitudinal cohort · Children and young adults with primary ciliary dyskinesia at seven Italian centers, mean age 16.1 years · Respiratory samples
- Index · Inborn disorder · Airway · Composite or mixed endpoints · Clinical assessment · Syndrome without specified cause · Established immune alteration · Descriptive follow-up
- Comparison — Classification among participants at enrollment
- Denominator — 82 participants
- Window — Entry assessment
- Limits — The categories reflect study definitions at entry. The sample included people already in specialty care.

[Ferraro 2026](SOURCES.md#42910897) · PMID-42910897 · [PMID 42910897](https://pubmed.ncbi.nlm.nih.gov/42910897/)

Abstract · Abstract, results

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#pcd-baseline)

<a id="pcd-state"></a>
### pcd-state · Persistence or change of category

**75% of those colonized remained in that category and 52% of those negative stayed negative. Among those classified with acute infection, 40% entered the colonized group and 40% had negative sputum.** No contrast interval reported in the abstract.

- Multicenter longitudinal cohort · Children and young adults with primary ciliary dyskinesia at seven Italian centers, mean age 16.1 years · Respiratory samples
- Index · Inborn disorder · Airway · Persistence or clearance · Clinical assessment · Syndrome without specified cause · Established immune alteration · Descriptive follow-up
- Comparison — Month 12 status by entry category
- Denominator — Initial groups of 41 colonized, 21 negative and 20 with acute infection. Group-specific follow-up denominators unclear.
- Window — Quarterly assessments through month 12
- Limits — The organism could change within the same category. Percentages are as reported. Final counts in each initial group are unavailable in the abstract.

[Ferraro 2026](SOURCES.md#42910897) · PMID-42910897 · [PMID 42910897](https://pubmed.ncbi.nlm.nih.gov/42910897/)

Abstract · Abstract, results

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#pcd-state)

<a id="pcd-ever"></a>
### pcd-ever · Pseudomonas aeruginosa detection and chronic infection during follow-up

**58 of 158 (37%) had at least one detection. Eight of 158 (5%) were classified as chronically infected. The investigators found no clear association with change in spirometry.** No contrast interval reported in the abstract.

- Prospective multicenter follow-up · Children and adolescents with primary ciliary dyskinesia in London, Naples and Copenhagen, aged 4.2 to 17.4 years at first spirometry · Sputum and lung function
- Index · Inborn disorder · Airway · Persistence or clearance · Laboratory detection · Bacterial · Established immune alteration · Descriptive follow-up
- Comparison — Any reported detection versus chronic classification in the same population
- Denominator — 158 participants across three centers
- Window — Follow-up analyzed in blocks of two, four and six years
- Limits — The chronic group is a subset of those ever positive. Observation time and sampling frequency matter. The abstract gives no estimate for the spirometry association.

[Maglione 2014](SOURCES.md#24420929) · PMID-24420929 · [PMID 24420929](https://pubmed.ncbi.nlm.nih.gov/24420929/)

Abstract · Abstract, results

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#pcd-ever)

<a id="pcd-detections"></a>
### pcd-detections · Samples reported positive for Pseudomonas aeruginosa

**Among adults and adolescents, 132/303 (44%) during flares and 153/517 (30%) outside them were positive. In children the counts were 18/118 (15%) and 28/401 (7%).** Descriptive result. No interval was extracted.

- Prospective, participant-reported international cohort · 408 adults, 57 adolescents and 195 children from 49 countries. Most reported a physician-confirmed diagnosis of primary ciliary dyskinesia. · Respiratory samples
- Index · Inborn disorder · Airway · Detection or carriage · Symptoms or diary · Bacterial · Established immune alteration · Observational groups
- Comparison — Samples during versus outside symptom-defined flares
- Denominator — 820 samples in adults and adolescents and 519 in children, including repeated samples
- Window — June 2020 to May 2022
- Limits — Results were self-reported. Who provided a sample and how frequently depended on care and symptoms. Detection does not establish the cause of a flare.

[Schreck 2026](SOURCES.md#41561100) · LIVING-WITH-PCD · [PMID 41561100](https://pubmed.ncbi.nlm.nih.gov/41561100/)

Article and tables · Table 5, samples by age group and exacerbation status

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#pcd-detections)

<a id="promise-persistence"></a>
### promise-persistence · Repeatedly negative Pseudomonas aeruginosa cultures after a positive baseline

**14 of 50 (28%) met the study definition of repeated negative cultures.** Descriptive result. No interval was extracted.

- Prospective observational substudy · People with cystic fibrosis in the PROMISE microbiology substudy starting triple CFTR modulation, mean age 24.8 years · Airway samples
- Index · Inborn disorder · Airway · Persistence or clearance · Laboratory detection · Bacterial · Therapy or care strategy · Descriptive follow-up
- Comparison — All subsequent cultures negative for the organism versus at least one positive
- Denominator — 50 participants positive initially with at least two later samples
- Window — First six months after treatment started
- Limits — The analysis requires follow-up samples. Negative cultures over this period cannot demonstrate lasting clearance. Participants in the transport and microbiology substudies may differ.

[Nichols 2023](SOURCES.md#36976651) · NCT04038047 · [PMID 36976651](https://pubmed.ncbi.nlm.nih.gov/36976651/)

Article and tables · Figure 3A–C and results, repeated negative cultures

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#promise-persistence)

<a id="iowa-detection"></a>
### iowa-detection · Respiratory cultures positive for two bacterial species

**Pseudomonas aeruginosa positivity was approximately 54% before and 30% after treatment, a reported decrease of 24.2 percentage points. Methicillin-susceptible Staphylococcus aureus positivity was about 33% and 32%.** Paired P &lt; .0001 and P = 1.00 respectively. No contrast intervals in the abstract.

- Retrospective, single-center review of paired periods · People aged at least 12 with cystic fibrosis at the University of Iowa receiving triple CFTR modulation for at least one year · Sputum or throat
- Index · Inborn disorder · Airway · Detection or carriage · Laboratory detection · Bacterial · Therapy or care strategy · Within-person change
- Comparison — Before versus after starting triple modulation
- Denominator — 124 eligible people
- Window — At least 12 months of treatment required for inclusion
- Limits — The predominant source changed from sputum (70.2% before) to the throat (66.1% after). A shift in sample type can change detection. There was no concurrent comparison group.

[Beck 2023](SOURCES.md#36807558) · PMID-36807558 · [PMID 36807558](https://pubmed.ncbi.nlm.nih.gov/36807558/)

Abstract · Abstract, results

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#iowa-detection)

<a id="cmv-kidney-replication"></a>
### cmv-kidney-replication · Documented CMV replication

**CMV replication occurred in 13 of 76 (17.1%) versus 10 of 74 (13.5%). Odds ratio 1.32.** 95% CI 0.54–3.23. Table 3 reports P = .542 for the counts. The abstract reports log-rank P = .422.

- Open-label randomized noninferiority study · CMV-seropositive kidney transplant recipients receiving antithymocyte globulin induction · Blood
- Index · Acquired dysfunction · Blood or serum · Detection or carriage · Defined study endpoint · Viral · Therapy or care strategy · Randomized regimens or strategies
- Comparison — Immune-guided versus fixed-duration prophylaxis
- Denominator — 76 versus 74 in the intention-to-treat population. Of these, 69 and 67 completed planned follow-up.
- Window — First 12 months after transplant
- Limits — Both clinical cases also had detectable replication. Adding their counts would count two people twice. A time-to-event comparison also incorporates timing and follow-up.

[Páez-Vega 2022](SOURCES.md#34228099) · NCT03123627 · [PMID 34228099](https://pubmed.ncbi.nlm.nih.gov/34228099/)

Author manuscript · Accepted manuscript, secondary outcomes, Table 3 and Figure 2

> Catalog note · Table 3 and the text give the same disease and replication counts. A test of proportions and a comparison of time-to-event curves answer different questions. The two disease cases are included in the replication count.

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-kidney-replication)

<a id="rsv-very-severe"></a>
### rsv-very-severe · Very severe RSV-associated lower respiratory tract infection

**5 of 4,037 (0.1%) versus 19 of 4,021 (0.5%) met the study definition. Reported efficacy was 75.7%.** 95% CI 32.8–92.9%. P = .004.

- Randomized clinical follow-up · Infants entering their first RSV season in France, Germany and the UK · Hospital records and respiratory testing
- Index · Passive immunization · Clinical follow-up · Serious or severe illness · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Nirsevimab vs standard care
- Denominator — 4,037 versus 4,021 randomized infants in the publication
- Window — First RSV season, 2022–23
- Limits — These infants are a subset of the hospital admissions. The study required both low oxygen saturation and a need for supplemental oxygen. The randomized denominator includes infants who were never admitted.

[Drysdale 2023](SOURCES.md#38157500) · NCT05437510 · [PMID 38157500](https://pubmed.ncbi.nlm.nih.gov/38157500/)

Article and tables · Efficacy, first secondary endpoint and Figure 3, outcome definition

> Catalog note · The article reports the 2022–23 season, with 8,058 randomized infants. The registry and publication have different totals and event counts. The registry is a second report of the trial, not a replication.

Questions · [Passive antibody in infancy](ATLAS.md#infant-antibody)

[Measurement index and dictionary terms](MEASURES.md#rsv-very-severe)

<a id="ms-ig-classes"></a>
### ms-ig-classes · Rates of serious infection by immunoglobulin class

**For IgG the event rates per 100 person-years were 4.55 versus 4.52. For IgM the rates were 6.76 versus 3.39. The nine people with low IgA had no recorded serious infection.** P = .9939 for IgG and .123 for IgM. Table 3 prints an interval inconsistent with the low-IgG rate, so that interval is omitted.

- Single-center chart review · People with multiple sclerosis receiving ocrelizumab in Québec City · Serum and clinical records
- Index · Immunomodulatory therapy · Clinical follow-up · Burden or frequency · Records, registry or codes · Broad infection grouping · Earlier immune marker · Marker-defined groups
- Comparison — At least one low value during therapy versus none for each immunoglobulin class
- Denominator — 259 of 266 participants with laboratory values. Low versus other groups included 11 versus 248 for IgG, 85 versus 174 for IgM and 9 versus 250 for IgA.
- Window — January 2017 to August 2021, average follow-up 2.05 years
- Limits — Only one serious event fell in the low-IgG group. These are overlapping, class-specific comparisons during follow-up. Neither timing nor causality follows from grouping participants by any low measurement.

[Nobile 2024](SOURCES.md#38343112) · PMID-38343112 · [PMID 38343112](https://pubmed.ncbi.nlm.nih.gov/38343112/)

Article and tables · Results, Serious infections and Table 3, immunoglobulin subgroups

> Catalog note · The article reports 21 infections among 17 people. Table 3 uses 259 patients in its immunoglobulin comparisons and counts 20 events among them. Its printed confidence interval for the low-IgG rate excludes the reported rate itself. That interval is withheld pending clarification.

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

[Measurement index and dictionary terms](MEASURES.md#ms-ig-classes)

<a id="cord-infection"></a>
### cord-infection · Recipients with at least one infectious episode after cord blood transplantation

**201 of 220 (91%) had at least one infection, 120 (55%) had a severe infection and 32 (15%) had a life-threatening or fatal infection.** The authors reported no statistically significant group difference. No arm-specific interval was extracted.

- Multicenter open-label randomized trial of cord blood transplantation · Children and young adults with hematologic cancers, ages 1.1–21.4 at transplantation · Clinical follow-up
- Index · Acquired dysfunction · Clinical follow-up · Any infection · Defined study endpoint · Broad infection grouping · Care after immune reconstitution · Randomized groups
- Comparison — Both groups combined for counts, with a separate comparison by randomized assignment
- Denominator — 220 transplant recipients across both groups
- Window — After transplantation, with median follow-up of 26.9 months among survivors
- Limits — The severity counts refer to the same recipient population and cannot be summed as distinct people. The report does not pair each clinical episode with a preceding lymphocyte count.

[Wagner 2014](SOURCES.md#25354103) · NCT00412360 · [PMID 25354103](https://pubmed.ncbi.nlm.nih.gov/25354103/)

Article and tables · Results, Infections and immunologic recovery, first paragraph

> Catalog note · The randomized population numbered 224. The infection summary covers 220 transplant recipients. The article reports combined infection counts and describes the group comparison separately.

Questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood)

[Measurement index and dictionary terms](MEASURES.md#cord-infection)

<a id="zinc-recurrence"></a>
### zinc-recurrence · At least one subsequent episode of diarrhea

**26 of 78 children (33%) versus 33 of 76 (43%) had at least one reported episode.** Descriptive result. No interval was extracted.

- Prospective home follow-up of a randomized placebo-controlled trial · Children aged 3–24 months in and around Dhaka following hospital care for persistent diarrhea · Caregiver history at home visits
- Index · Disease cohort · Clinical follow-up · Recurrence or reinfection · Symptoms or diary · Syndrome without specified cause · New event after illness · Randomized groups
- Comparison — Prior zinc versus placebo assignment
- Denominator — 154 of 190 children in the clinical study, 78 versus 76. Follow-up excluded 17 versus 19.
- Window — Twelve weeks of follow-up after treatment
- Limits — The investigators also analyzed numbers and duration of episodes. Tests of those outcomes do not test the fraction of children with any episode. The group sizes printed in Table 3 differ from these explicit counts.

[Roy 2007](SOURCES.md#17615905) · DHAKA-MORBIDITY · [PMID 17615905](https://pubmed.ncbi.nlm.nih.gov/17615905/)

Article and tables · Results, paragraph immediately preceding Table 3 and participant flow

> Catalog note · The Results text gives 78 and 76 children for follow-up. Table 3 labels the groups as 36 and 32 and uses inconsistent variability labels. Only the explicit participant counts in the text are used for diarrhea. The 190 originally enrolled children may overlap with the permeability series.

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

[Measurement index and dictionary terms](MEASURES.md#zinc-recurrence)

<a id="zinc-respiratory"></a>
### zinc-respiratory · Frequency and duration of reported respiratory tract infection

**The investigators found no clear difference in either the number of reported respiratory illnesses or their duration.** The table lists P = .55 and .92, respectively. The group headings conflict with the Results text.

- Prospective home follow-up of a randomized placebo-controlled trial · Children aged 3–24 months in and around Dhaka following hospital care for persistent diarrhea · Caregiver history at home visits
- Index · Disease cohort · Clinical follow-up · Burden or frequency · Symptoms or diary · Syndrome without specified cause · New event after illness · Randomized groups
- Comparison — Prior zinc versus placebo assignment
- Denominator — 154 followed overall. The exact respiratory analysis population is uncertain because Table 3 labels groups of 36 and 32.
- Window — Twelve weeks of follow-up after treatment
- Limits — The analysis used caregiver reports. The table and text disagree about the analysis population, so exact group rates are withheld. A null comparison could reflect imprecision.

[Roy 2007](SOURCES.md#17615905) · DHAKA-MORBIDITY · [PMID 17615905](https://pubmed.ncbi.nlm.nih.gov/17615905/)

Article and tables · Results, final sentence before Table 3, and respiratory rows of Table 3

> Catalog note · The Results text gives 78 and 76 children for follow-up. Table 3 labels the groups as 36 and 32 and uses inconsistent variability labels. Only the explicit participant counts in the text are used for diarrhea. The 190 originally enrolled children may overlap with the permeability series.

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

[Measurement index and dictionary terms](MEASURES.md#zinc-respiratory)

<a id="mf-cases"></a>
### mf-cases · First episode of PCR-confirmed influenza from any strain

**256 of 5,278 versus 252 of 5,193 children. Relative efficacy based on the hazard ratio was −0.67%.** 95% CI −19.81% to 15.41%.

- Randomized observer-blinded active-comparator trial · Children aged 6 months to under 6 years in a two-season trial in nine countries · Clinical surveillance and diagnostic testing
- Index · Vaccinated cohort · Clinical follow-up · New event · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — MF59-adjuvanted quadrivalent versus nonadjuvanted seasonal influenza vaccine
- Denominator — 5,278 versus 5,193 children in the efficacy set. Of 10,644 enrolled, 10,612 were vaccinated.
- Window — Starting 21 days after the last vaccination and extending to 180 days or season end, whichever was later
- Limits — Both groups received influenza vaccines. A higher titer against one antigen can coexist with an overall illness contrast close to zero. The interval includes material differences in either direction.

[Seqirus](SOURCES.md#nct01964989) · NCT01964989 · [NCT01964989](https://clinicaltrials.gov/study/NCT01964989?tab=results)

Registry results · Results, primary outcome 1, any strain, and Cox analysis

> Catalog note · The registration and the report by Vesikari and colleagues (2018) describe the same trial. The efficacy set required follow-up after the final vaccination. The smaller antibody set required paired evaluable serum samples.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#mf-cases)

<a id="mf-young"></a>
### mf-young · First confirmed influenza among the youngest participants

**55 of 1,299 versus 79 of 1,339 children had a confirmed episode.** Descriptive result. No interval was extracted.

- Randomized observer-blinded active-comparator trial · Children aged 6 months to under 6 years in a two-season trial in nine countries · Clinical surveillance and diagnostic testing
- Index · Vaccinated cohort · Clinical follow-up · New event · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — MF59-adjuvanted quadrivalent versus nonadjuvanted seasonal influenza vaccine
- Denominator — 1,299 versus 1,339 children aged 6–23 months within the efficacy population
- Window — Starting 21 days after the last vaccination and extending to 180 days or season end, whichever was later
- Limits — This age group contributes to the overall clinical result. The count contrast is descriptive. An age-specific result alone does not establish a difference in efficacy between age groups.

[Seqirus](SOURCES.md#nct01964989) · NCT01964989 · [NCT01964989](https://clinicaltrials.gov/study/NCT01964989?tab=results)

Registry results · Results, outcome 2, ages 6 to under 24 months, any strain

> Catalog note · The registration and the report by Vesikari and colleagues (2018) describe the same trial. The efficacy set required follow-up after the final vaccination. The smaller antibody set required paired evaluable serum samples.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#mf-young)

<a id="mf-relative"></a>
### mf-relative · Relative efficacy against confirmed influenza in the youngest subgroup

**The study estimated relative vaccine efficacy of 31.37% among children aged 6–23 months.** 95% CI 3.14–51.38%.

- Randomized observer-blinded active-comparator trial · Children aged 6–23 months in a prespecified age subgroup · Clinical surveillance and diagnostic testing
- Index · Vaccinated cohort · Clinical follow-up · New event · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — MF59-adjuvanted quadrivalent versus nonadjuvanted seasonal influenza vaccine
- Denominator — 1,299 versus 1,339 children in the registry efficacy subgroup
- Window — Starting 21 days after the last vaccination and extending to 180 days or season end, whichever was later
- Limits — This estimate describes the same cases as the trial registration. The broader age group had a different result. The separate intervals do not test age interaction.

[Vesikari 2018](SOURCES.md#29631857) · NCT01964989 · [PMID 29631857](https://pubmed.ncbi.nlm.nih.gov/29631857/)

Abstract · Abstract, Findings, prespecified age subgroup and registry outcome 2 for denominators

> Catalog note · The registration supplies the event counts, and the publication supplies the subgroup estimate. Both concern NCT01964989.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

[Measurement index and dictionary terms](MEASURES.md#mf-relative)

<a id="mepari-illness"></a>
### mepari-illness · Episodes, days and global severity of acute respiratory illness

**26 vs 40 episodes over 241 vs 453 illness days. Mean severity was 248 vs 358. The control minus exercise difference was 110.** 95% CI −105 to 324 for severity, P = .16. Mean illness days differed by 3.76, 95% CI −0.24 to 7.75, P = .032.

- Randomized three-group trial with daily symptom recording during illness · Adults aged 50 or older in the first MEPARI trial · Community follow-up
- Index · Community cohort · Clinical follow-up · Burden or frequency · Symptoms or diary · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — Exercise training versus observational control
- Denominator — 154 randomized. 149 completed the trial, with illness reported by 17/47 in exercise and 28/51 controls. Another 51 completed meditation.
- Window — One cold and influenza season
- Limits — Unadjusted one-sided tests used a .025 cutoff for two planned comparisons. Neither contrast met it. Severity integrates symptoms over time. An episode did not require a positive influenza test.

[Barrett 2012](SOURCES.md#22778122) · NCT01057771 · [PMID 22778122](https://pubmed.ncbi.nlm.nih.gov/22778122/)

Article and tables · Statistical analysis, Table 2 and notes, exercise and control groups

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#mepari-illness)

<a id="mepari2-events"></a>
### mepari2-events · Number of people affected and number of respiratory episodes

**84 of 137 versus 82 of 138 participants reported at least one illness. They reported a total of 120 versus 134 episodes.** Mean episodes per person 0.88 versus 0.97. The reported control-minus-exercise difference was 0.10, 95% CI −0.14 to 0.33.

- Second MEPARI randomized trial, weekly reports and illness diaries · Adults aged 30–69 years with a history of colds in Madison, Wisconsin · Community follow-up
- Index · Community cohort · Clinical follow-up · Burden or frequency · Symptoms or diary · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — Exercise training versus observation
- Denominator — 413 randomized, 390 completed. The exercise group included 137 and the control group 138. A further 138 were assigned to meditation.
- Window — Training in the fall, then follow-up through May
- Limits — A participant may report more than one episode. The direction of the total episode comparison need not match the direction of the fraction affected.

[Barrett 2018](SOURCES.md#29933369) · NCT01654289 · [PMID 29933369](https://pubmed.ncbi.nlm.nih.gov/29933369/)

Article and tables · Table 2, total illnesses, episodes per participant and people with at least one illness

> Catalog note · MEPARI-2 enrolled a separate cohort of 413 adults. The main analysis used a one-sided threshold of .025. The table of unadjusted outcomes and the prespecified regression analysis report different comparisons.

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#mepari2-events)

<a id="mepari2-burden"></a>
### mepari2-burden · Mean area under the symptom and daily impact score

**Mean global severity was 224 versus 326. The reported control-minus-exercise difference was 102 points.** Unadjusted 95% CI −4 to 208. The prespecified adjusted analysis gave P = .042, above its one-sided threshold of .025.

- Second MEPARI randomized trial, weekly reports and illness diaries · Adults aged 30–69 years with a history of colds in Madison, Wisconsin · Community follow-up
- Index · Community cohort · Clinical follow-up · Burden or frequency · Symptoms or diary · Syndrome without specified cause · Assigned prevention or vaccine · Randomized groups
- Comparison — Exercise training versus observation
- Denominator — 413 randomized, 390 completed. The exercise group included 137 and the control group 138. A further 138 were assigned to meditation.
- Window — Training in the fall, then follow-up through May
- Limits — The interval and P value come from different analyses. This score combines severity and duration across the follow-up period.

[Barrett 2018](SOURCES.md#29933369) · NCT01654289 · [PMID 29933369](https://pubmed.ncbi.nlm.nih.gov/29933369/)

Article and tables · Statistical methods, Table 2 and Results, prespecified regression analysis

> Catalog note · MEPARI-2 enrolled a separate cohort of 413 adults. The main analysis used a one-sided threshold of .025. The table of unadjusted outcomes and the prespecified regression analysis report different comparisons.

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#mepari2-burden)

<a id="mepari2-tested"></a>
### mepari2-tested · Viral detection in sampled respiratory episodes

**64 of 91 (70%) versus 72 of 118 (61%) tested episodes had at least one virus detected.** Control minus exercise −9 percentage points, 95% CI −21 to 4.

- Second MEPARI randomized trial, weekly reports and illness diaries · Adults aged 30–69 years with a history of colds in Madison, Wisconsin · Upper airway samples
- Index · Community cohort · Airway · Detection or carriage · Laboratory detection · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Exercise training versus observation
- Denominator — Testing covered 91 of 120 exercise episodes and 118 of 134 control episodes.
- Window — During illness, with laboratory visits within the first 72 hours
- Limits — Illness visits were missed for reasons that included timing and access. The proportion positive in those tested is conditional on illness and an available specimen. It cannot measure the incidence of infection in all randomized adults.

[Barrett 2018](SOURCES.md#29933369) · NCT01654289 · [PMID 29933369](https://pubmed.ncbi.nlm.nih.gov/29933369/)

Article and tables · Table 2, virus identification rows and footnotes 2 and 4

> Catalog note · MEPARI-2 enrolled a separate cohort of 413 adults. The main analysis used a one-sided threshold of .025. The table of unadjusted outcomes and the prespecified regression analysis report different comparisons.

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Measurement index and dictionary terms](MEASURES.md#mepari2-tested)

<a id="clarity-test"></a>
### clarity-test · First positive SARS-CoV-2 PCR test after vaccination

**201 of 3,441 (5.8%) versus 66 of 1,682 (3.9%) had a positive test. The hazard ratio in a model including biologic and vaccine type was 1.52.** 95% CI 1.15–2.01. P = .003 for the time-to-event model.

- Prospective observational cohort with vaccination as a planned probe · People with inflammatory bowel disease receiving ongoing biologic therapy at 92 UK hospitals · Linked clinical and testing records
- Index · Immunomodulatory therapy · Clinical follow-up · Detection or carriage · Laboratory detection · Viral · Established immune alteration · Observational groups
- Comparison — Infliximab versus vedolizumab
- Denominator — 5,123 participants without molecular or serologic evidence of prior infection. The smaller paired immune subset is not the denominator.
- Window — Starting two weeks after the second vaccination
- Limits — Test frequency, co-therapy and other differences may contribute. The study did not establish that a measured change in T-cell recognition explained this association.

[Lin 2022](SOURCES.md#35296643) · CLARITY-IBD · [PMID 35296643](https://pubmed.ncbi.nlm.nih.gov/35296643/)

Article and tables · Results, Breakthrough infections and Figure 6B

> Catalog note · The CLARITY IBD investigators analyzed the serum response, the paired cellular and serum response and clinical follow-up in different subsets. Treatment was not randomly assigned.

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

[Measurement index and dictionary terms](MEASURES.md#clarity-test)

<a id="clarity-admissions"></a>
### clarity-admissions · Hospitalization for COVID-19 after a documented positive test

**3 of 253 (1.2%) were hospitalized for COVID-19.** Descriptive result. No interval was extracted.

- Prospective observational cohort with vaccination as a planned probe · People with inflammatory bowel disease receiving ongoing biologic therapy at 92 UK hospitals · Clinical follow-up
- Index · Immunomodulatory therapy · Clinical follow-up · Health care use · Defined study endpoint · Viral · Course in diagnosed cases · Descriptive follow-up
- Comparison — Descriptive outcome in the clinical subset, across biologic treatments
- Denominator — 253 participants in the hospitalization summary among 267 with a positive test
- Window — During identified infections from two weeks after the second vaccination
- Limits — The clinical denominator is smaller than the 267 participants with a first positive test. The report does not establish hospitalization status for the other 14 in this result.

[Lin 2022](SOURCES.md#35296643) · CLARITY-IBD · [PMID 35296643](https://pubmed.ncbi.nlm.nih.gov/35296643/)

Article and tables · Results, Breakthrough infections, first paragraph

> Catalog note · The CLARITY IBD investigators analyzed the serum response, the paired cellular and serum response and clinical follow-up in different subsets. Treatment was not randomly assigned.

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

[Measurement index and dictionary terms](MEASURES.md#clarity-admissions)

<a id="pandemic-illness"></a>
### pandemic-illness · Association of an earlier CD8 response with symptoms during subsequent influenza

**Among infected participants, a higher baseline frequency of the specified response was associated with a lower total symptom score. Reported correlation −0.60.** P = .004. No correlation interval in the abstract.

- Prospective cohort with pre-illness cellular assays · Healthy adult volunteers followed through the UK influenza pandemic waves · Follow-up of incident influenza
- Index · Community cohort · Clinical follow-up · Course after diagnosis · Defined study endpoint · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Pre-existing cellular response in relation to symptoms during subsequent infection
- Denominator — 342 adults followed. The infected subset for this analysis is smaller and its size is not given in the abstract.
- Window — During incident illness in the UK pandemic waves
- Limits — The analysis concerns severity among those subsequently infected. It does not establish that these people were less likely to acquire influenza or that this response caused milder symptoms.

[Sridhar 2013](SOURCES.md#24056771) · UK-PANDEMIC-T-CELLS · [PMID 24056771](https://pubmed.ncbi.nlm.nih.gov/24056771/)

Abstract · Abstract, symptom score correlation

> Catalog note · The enrollment total is not the denominator for the correlation among infected participants. This prospective study and the Flu Watch study have distinct published enrollment descriptions.

Questions · [From effector to memory state](ATLAS.md#effector-memory)

[Measurement index and dictionary terms](MEASURES.md#pandemic-illness)

<a id="gbs-matched-a"></a>
### gbs-matched-a · Antibody at birth in infants with or without subsequent serotype Ia disease

**Cord blood geometric mean IgG concentrations were 0.05 versus 0.50 µg/mL.** Group 95% CIs 0.02–0.20 and 0.23–1.10 µg/mL. P = .004.

- Matched case-control study nested in a birth cohort · Infants born at or after 34 weeks of gestation in a South African birth cohort · Cord blood linked to infant follow-up
- Index · Community cohort · Maternal and infant blood · New event · Clinical and laboratory criteria · Bacterial · Earlier immune marker · Selected cases
- Comparison — Infants with invasive disease versus healthy controls born to mothers with matching carriage
- Denominator — 12 cases and 46 matched controls
- Window — Measurement at birth and disease through 90 days of age
- Limits — This is a comparison of naturally acquired antibody among selected cases and controls. It does not measure the effect of vaccinating a pregnant participant.

[Madhi 2021](SOURCES.md#33341870) · NCT02215226 · [PMID 33341870](https://pubmed.ncbi.nlm.nih.gov/33341870/)

Article result excerpt · Table 2, serotype Ia, composite of early and late onset, gestational age ≥34 weeks

> Catalog note · Table 2 supplies the matched subset sizes in infants born at 34 weeks or later. The report describes 38,233 mother–newborn pairs. The linked registration lists an enrollment of 35,274. Neither figure supplies the denominator of the matched comparison.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-matched-a)

<a id="gbs-matched-b"></a>
### gbs-matched-b · Antibody at birth in infants with or without subsequent serotype III disease

**Cord blood geometric mean IgG concentrations were 0.20 versus 0.38 µg/mL.** Group 95% CIs 0.11–0.38 and 0.27–0.53 µg/mL. P = .078.

- Matched case-control study nested in a birth cohort · Infants born at or after 34 weeks of gestation in a South African birth cohort · Cord blood linked to infant follow-up
- Index · Community cohort · Maternal and infant blood · New event · Clinical and laboratory criteria · Bacterial · Earlier immune marker · Selected cases
- Comparison — Infants with invasive disease versus healthy controls born to mothers with matching carriage
- Denominator — 20 cases and 76 matched controls
- Window — Measurement at birth and disease through 90 days of age
- Limits — The interval for each group leaves considerable uncertainty. Comparing the two P values does not test a difference between serotypes.

[Madhi 2021](SOURCES.md#33341870) · NCT02215226 · [PMID 33341870](https://pubmed.ncbi.nlm.nih.gov/33341870/)

Article result excerpt · Table 2, serotype III, composite of early and late onset, gestational age ≥34 weeks

> Catalog note · Table 2 supplies the matched subset sizes in infants born at 34 weeks or later. The report describes 38,233 mother–newborn pairs. The linked registration lists an enrollment of 35,274. Neither figure supplies the denominator of the matched comparison.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-matched-b)

<a id="gbs-surveillance"></a>
### gbs-surveillance · Prospectively observed and retrospectively recruited invasive disease

**Investigators recorded 28 cases during prospective follow-up and enrolled 90 additional infant cases retrospectively.** Descriptive result. No interval was extracted.

- Prospective cohort with additional retrospectively identified cases · Infants in a parallel South African surveillance study · Clinical follow-up
- Index · Community cohort · Clinical follow-up · New event · Surveillance · Bacterial · Community or other follow-up · Descriptive follow-up
- Comparison — Cases ascertained prospectively versus additional cases collected after diagnosis
- Denominator — 17,752 pregnant participants entered the prospective cohort. A second series contributed additional infant cases.
- Window — Infancy through day 89
- Limits — Only the prospectively observed cases belong to the original cohort denominator. Neither series is an efficacy comparison between maternal vaccine and placebo.

[Madhi 2023](SOURCES.md#37467497) · GBS-SURVEILLANCE-SA · [PMID 37467497](https://pubmed.ncbi.nlm.nih.gov/37467497/)

Article result excerpt · Results, seroepidemiologic study enrollment and Figure 1

> Catalog note · Only the six-valent vaccine component corresponds to NCT03765073. The same article reports separate surveillance in a related population. Its cases do not belong to the randomized groups.

Questions · [Antibody function at birth](ATLAS.md#cord-function)

[Measurement index and dictionary terms](MEASURES.md#gbs-surveillance)

<a id="granzyme-later"></a>
### granzyme-later · Earlier granzyme B activity in participants with and without subsequent influenza

**At four weeks, geometric mean activity was 143 versus 212 units per mg protein in participants with versus without later illness.** P = .02 in the reported model.

- Prospective two-season vaccination cohort · Community adults aged 60–95 years in Connecticut · Blood linked to clinical follow-up
- Index · Vaccinated cohort · Blood with paired assessment · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Selected cases
- Comparison — Postvaccination assessment in people with versus without later laboratory-diagnosed influenza
- Denominator — 239 seasonal enrollments across 90 and 149 observations, including 63 people who returned for the second season. Twelve later cases entered the comparison.
- Window — Four weeks after vaccination, before subsequent illness in the 2003–04 or 2004–05 season
- Limits — Five illnesses occurring before the four-week assessment were excluded. The exposure comparison was observational. The twelve later cases provide little information about the distribution of individual responses.

[McElhaney 2009](SOURCES.md#19368783) · HARTFORD-FLU-2003 · [PMID 19368783](https://pubmed.ncbi.nlm.nih.gov/19368783/)

Article results and figures · Results, sections 3.1 and 3.3, and Figure 1A

> Catalog note · The 239 enrollments include 63 repeat participants. Five illnesses began before the four-week assessment and were excluded from the prospective comparison.

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

[Measurement index and dictionary terms](MEASURES.md#granzyme-later)

<a id="four-season-illness"></a>
### four-season-illness · Laboratory-confirmed influenza during four seasons

**30 infections were recorded across the four seasons, 10 in higher-dose and 20 in standard-dose seasons.** P = .13 for the vaccine group comparison.

- Randomized vaccine trial permitting repeat enrollment and new assignment each season · Community-dwelling adults aged 65–97 years in the United States and Canada · Clinical and laboratory follow-up
- Index · Vaccinated cohort · Clinical follow-up · New event · Clinical and laboratory criteria · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Higher-dose versus standard-dose influenza vaccine
- Denominator — 612 seasonal enrollments from 246 people. Higher-dose vaccination accounted for 296 of the enrollments.
- Window — Four influenza seasons, 2014–15 to 2017–18
- Limits — The study re-randomized returning participants. Counting 612 different people would overstate the number of independent participants. Subsequent reports select different sets of these cases.

[Loeb 2020](SOURCES.md#32500087) · NCT02297542 · [PMID 32500087](https://pubmed.ncbi.nlm.nih.gov/32500087/)

Article and tables · Study design, Figure 1 and first Results paragraph

> Catalog note · The cohort comprised 246 distinct older adults contributing 106, 175, 174 and 157 seasonal enrollments. Both 2021 analyses by Verschoor and colleagues use this same study.

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

[Measurement index and dictionary terms](MEASURES.md#four-season-illness)

<a id="four-season-cases"></a>
### four-season-cases · Odds of subsequent A/H3N2 illness in relation to the four-week titer

**Odds ratio 0.47 per standard deviation higher four-week titer. The estimate for the change in titer from baseline was 0.61.** 95% CIs 0.24–0.87 for the level and 0.25–1.27 for the change.

- Secondary analysis of antibody readouts and subsequent illness within a randomized trial · Older adults returning across four influenza seasons · Serum linked to clinical surveillance
- Index · Vaccinated cohort · Blood with paired assessment · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Marker-defined groups
- Comparison — One standard deviation higher A/H3N2 antibody titer in the study model
- Denominator — 608 seasonal observations retained. The 26 cases included 17 A/H3N2 and nine influenza B illnesses.
- Window — Four-week titers in relation to illness 10–20 weeks after vaccination
- Limits — The level can reflect earlier immunity as well as recent vaccination. The smaller PCR-confirmed subset had eight A/H3N2 cases and a wider interval. This association is not the randomized treatment effect.

[Verschoor 2021](SOURCES.md#33430191) · NCT02297542 · [PMID 33430191](https://pubmed.ncbi.nlm.nih.gov/33430191/)

Article results and figures · Results, case definition and Figure 3A

> Catalog note · Of the 30 cases in four seasons, this article excluded three A/H1N1 cases and one A/H3N2 case with incomplete laboratory data. Its 26 cases and the granzyme article’s 27 cases come from overlapping observations.

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

[Measurement index and dictionary terms](MEASURES.md#four-season-cases)

<a id="four-season-granzyme"></a>
### four-season-granzyme · Change in granzyme B activity in relation to later influenza

**The investigators found no clear association between the vaccination-related change in enzyme activity and later A/H3N2 or influenza B illness. A separate analysis of basal activity gave an odds ratio of 1.46 per standard deviation.** 95% CI 0.94–2.34 for basal activity. No interval for the change was extracted.

- Secondary cellular analysis within the same randomized influenza trial · Older adults followed across four seasonal vaccinations · Blood cells linked to clinical surveillance
- Index · Vaccinated cohort · Blood with paired assessment · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Baseline activity, postvaccination activity and their change in relation to later illness
- Denominator — 18 A/H3N2 and nine influenza B cases included after three exclusions. The exact comparison denominator is unclear.
- Window — Before vaccination and four weeks later, with follow-up for influenza in the same season
- Limits — Baseline, absolute activity at four weeks and change after vaccination are distinct measures. Follow-up and laboratory exclusions differ across the companion reports. The data cannot support a universal protective cutoff.

[Verschoor 2021](SOURCES.md#35441156) · NCT02297542 · [PMID 35441156](https://pubmed.ncbi.nlm.nih.gov/35441156/)

Article results and figures · Results, surveillance and Figure 3A–B

> Catalog note · The abstract gives 608 participants, the study design mentions 582, and 27 cases remain after excluding three of 30. The companion report documents repeat enrollment. The precise analysis denominator for each cellular comparison could not be reconciled. No incidence estimate is derived here.

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

[Measurement index and dictionary terms](MEASURES.md#four-season-granzyme)

<a id="varicella-phase-b"></a>
### varicella-phase-b · Participants with confirmed varicella in the second follow-up phase

**38 of 1,800 versus 225 of 1,591 had a confirmed case. The control group recorded 149 of 396.** Descriptive result. No interval was extracted.

- Follow-up of a randomized study with separate persistence and illness populations · Children vaccinated at 12–22 months in a multicountry randomized trial · Clinical follow-up
- Index · Vaccinated cohort · Clinical follow-up · New event · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Two doses versus one, with a third group receiving no study varicella vaccine
- Denominator — 1,800 versus 1,591 in the two active groups and 396 controls with Phase B efficacy follow-up
- Window — Phase B, years two through ten
- Limits — The registry uses an evaluable Phase B cohort. These cases exclude earlier follow-up. Crude proportions have no adjustment for time under observation.

[GlaxoSmithKline](SOURCES.md#nct00226499) · NCT00226499 · [NCT00226499](https://clinicaltrials.gov/study/NCT00226499?tab=results)

Registry results · Registry results, Phase B, outcome 23, confirmed cases

> Catalog note · Phase B of the randomized trial covers years two through ten. The antibody analysis population changes by visit. Analyses of the full program and its national subsets can include the same children. The main global publication is held separately because of a correction.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-phase-b)

<a id="varicella-marker"></a>
### varicella-marker · Whether antibody concentration captured the clinical vaccine effect

**Higher antibody concentrations tracked lower incidence. Neither assay satisfied the fourth Prentice criterion. The models estimated some vaccine effect even in seronegative participants.** In the all-case analysis, tests for residual treatment terms gave P = .0163 for anti-VZV and P &lt; .0001 for anti-gE.

- Post hoc correlate analysis in a randomized vaccine trial · Children enrolled at 12–22 months in ten European countries · Antibody measurements linked to clinical follow-up
- Index · Vaccinated cohort · Blood with paired assessment · New event · Adjudicated outcome · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Protection in relation to measured antibody concentration after vaccination
- Denominator — 5,803 vaccinated. Per-protocol cohorts included 5,289 for efficacy and 5,235 for immunogenicity.
- Window — Antibody assessment on study day 84 and median follow-up of 9.8 years
- Limits — An association can coexist with residual vaccine effects. The modeled seronegative result cannot identify which other immune processes contributed.

[Habib 2021](SOURCES.md#33736915) · NCT00226499 · [PMID 33736915](https://pubmed.ncbi.nlm.nih.gov/33736915/)

Article and tables · Sections 3.1 and 3.4, Table 2 and Figures 2–5

> Catalog note · The modeled relationships concern the same trial as the registry. The efficacy and immunogenicity cohorts differ. The models were fitted after the original trial analysis.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-marker)

<a id="varicella-country"></a>
### varicella-country · Confirmed varicella in the trial’s Russian subgroup

**7 of 378, 24 of 392 and 25 of 130 children had a confirmed case. Estimated efficacy versus the control group was 92.4% and 74.7%.** 95% CIs 82.3–96.7% and 55.5–85.6%.

- Country-specific follow-up within a randomized vaccine trial · Children in the Russian subgroup of the larger European study · Clinical surveillance
- Index · Vaccinated cohort · Clinical follow-up · New event · Adjudicated outcome · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Two or one varicella-containing immunizations, each compared with the trial control group
- Denominator — 1,000 vaccinated children in Russia, 900 in the efficacy analysis. The groups included 378, 392 and 130 children.
- Window — Entire ten-year follow-up in this country subset
- Limits — Each estimate uses the same 130 controls. Follow-up time differed across groups. This geographic subgroup cannot provide independent confirmation of the parent trial.

[Namazova-Baranova 2022](SOURCES.md#34435933) · NCT00226499 · [PMID 34435933](https://pubmed.ncbi.nlm.nih.gov/34435933/)

Article and tables · Results, study population and Table 2, cases and efficacy

> Catalog note · This is a country subset of the European trial. The entire follow-up window differs from the Phase B result in the public registry. Cases and denominators must not be summed across reports.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-country)

<a id="varicella-clinical"></a>
### varicella-clinical · Varicella more than 42 days after vaccination

**The reported ten-year proportions were 2.2% versus 7.3%.** P &lt; .001. No contrast interval in the abstract.

- Randomized vaccine study with annual clinical surveillance · Children aged 12 months to 12 years without a history of chickenpox at enrollment · Annual clinical follow-up
- Index · Vaccinated cohort · Clinical follow-up · New event · Surveillance · Viral · Assigned prevention or vaccine · Randomized groups
- Comparison — Two varicella vaccine doses versus one
- Denominator — Approximately 2,000 randomized children. Exact counts at each annual visit are not in the abstract.
- Window — From more than 42 days after vaccination through ten years
- Limits — The illness and antibody summaries use different follow-up windows. A case could precede a later positive antibody test. These groups cannot be combined with those of the European trial.

[Kuter 2004](SOURCES.md#14872179) · VARICELLA-1991 · [PMID 14872179](https://pubmed.ncbi.nlm.nih.gov/14872179/)

Abstract · Abstract, ten-year results

> Catalog note · This earlier randomized study used a different population from the European trial. The abstract describes enrollment approximately and omits the exact evaluable counts at each annual visit.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#varicella-clinical)

<a id="measles-donors"></a>
### measles-donors · Donors meeting the clinical case definition during follow-up

**Eight of nine versus none of 71 met the clinical definition. Seven of the eight clinical cases were confirmed serologically.** P &lt; .0001 in the original comparison.

- Functional testing of stored serum linked to outbreak follow-up · School blood donors whose samples predated a measles outbreak · Archived serum linked to clinical assessment
- Index · Community cohort · Blood with paired assessment · Symptomatic illness · Clinical assessment · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Lower versus higher of the study-defined baseline neutralization groups
- Denominator — 80 donors in the reported comparison, nine in the lower and 71 in the higher group
- Window — Subsequent school outbreak
- Limits — This is a small, selected group of donors with a particular pre-illness test. The comparison does not give a transferable individual cutoff. A noncase could still report symptoms.

[Chen 1990](SOURCES.md#2230231) · MEASLES-DONORS · [PMID 2230231](https://pubmed.ncbi.nlm.nih.gov/2230231/)

Abstract · Abstract, clinical outcomes following pre-exposure testing

> Catalog note · Donors supplied blood before the outbreak. The neutralization comparison, immune changes in paired samples and symptom history among noncases have different denominators.

Questions · [Antibody before and after illness](ATLAS.md#measles-paired)

[Measurement index and dictionary terms](MEASURES.md#measles-donors)

<a id="measles-workplace"></a>
### measles-workplace · Laboratory-confirmed measles in a workplace

**Of eight cases, six had been vaccinated twice, one once and one was unvaccinated. The estimated effectiveness of two doses was 52%.** 95% CI −207% to 93%.

- Outbreak investigation with stored and convalescent samples · Healthcare workers at a Dutch hospital during a measles outbreak · Clinical and laboratory follow-up
- Index · Community cohort · Clinical follow-up · New event · Clinical and laboratory criteria · Viral · Community or other follow-up · Observational groups
- Comparison — Two prior vaccine doses compared with no vaccination in the outbreak study
- Denominator — 106 potentially exposed staff in the effectiveness analysis. Eight laboratory-confirmed cases in the investigation.
- Window — Weeks 12–20 of 2014
- Limits — The wide interval permits markedly different effects. Vaccination history among cases is not the fraction affected among vaccinated staff. This estimate should not be generalized to other populations.

[Hahné 2016](SOURCES.md#27923955) · NL-MEASLES-2014 · [PMID 27923955](https://pubmed.ncbi.nlm.nih.gov/27923955/)

Article result excerpt · Results, case descriptions, Table 1 and abstract, vaccine effectiveness

> Catalog note · A workplace outbreak with small numbers of clinical cases and limited pre-illness specimens. The estimate of vaccine effectiveness has a very broad interval.

Questions · [Antibody before and after illness](ATLAS.md#measles-paired)

[Measurement index and dictionary terms](MEASURES.md#measles-workplace)

<a id="ulcer-elastase"></a>
### ulcer-elastase · Local neutrophil elastase, infection and subsequent wound course

**Higher elastase concentration in the wound was associated with infection and subsequent worsening of the ulcer.** No interval for this comparison in the abstract.

- Observational human wound validation cohort · People with diabetic foot ulcers in the human component of the study · Foot ulcer and clinical follow-up
- Index · Disease cohort · Skin · Composite or mixed endpoints · Clinical assessment · Syndrome without specified cause · Disease cohort under follow-up · Observational groups
- Comparison — Clinical findings in relation to the local enzyme measurement
- Denominator — Human sample sizes are absent from the abstract
- Window — During wound assessment and subsequent follow-up, interval unavailable in the abstract
- Limits — Infection itself may increase local inflammation. The abstract does not establish the temporal order of infection and the measurement, or attribute later worsening to one cell product.

[Fadini 2016](SOURCES.md#26740598) · DFU-HUMAN · [PMID 26740598](https://pubmed.ncbi.nlm.nih.gov/26740598/)

Abstract · Abstract, separate human validation cohort

> Catalog note · Only the human components of this mixed-species study are included. The clinical association, tissue measurements and cellular testing have different denominators. The abstract does not give their participant counts.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-elastase)

<a id="ulcer-healing"></a>
### ulcer-healing · Index ulcer recorded as healed

**136 of 299 (45.5%) had recorded healing. Among those with a date, median time to healing was 4.5 months.** Range 0.5–12.9 months. Twelve of the 136 healing dates were missing.

- Prospective multicenter cohort with clinical record review · Adults with diabetes and a foot ulcer judged clinically infected at enrollment · Index foot ulcer and clinical follow-up
- Index · Disease cohort · Skin · Recovery or persistent effects · Records, registry or codes · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Descriptive clinical follow-up of the index ulcer
- Denominator — 299 of 400 original participants contributed 12-month outcomes
- Window — Twelve months after initial wound assessment
- Limits — This is a count of people with recorded healing. Restricting a time summary to people who healed and had a date selects a subgroup.

[Ndosi 2018](SOURCES.md#29083500) · CODIFI-FOLLOW-UP · [PMID 29083500](https://pubmed.ncbi.nlm.nih.gov/29083500/)

Article and tables · Results, event times, Table 3 and missing-data paragraph

> Catalog note · Of 400 original CODIFI participants, 299 contributed follow-up. Table 3 cross-tabulates healing and other events. A person could have an amputation for a different wound on the same foot and still heal the index ulcer.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-healing)

<a id="ulcer-competing"></a>
### ulcer-competing · Cumulative incidence of healing with competing events

**Estimated healing incidence was 27.5% at six months and 44.5% at twelve months.** 95% CIs 22.4–32.5% and 38.9–50.1%.

- Prospective multicenter cohort with clinical record review · Adults with diabetes and a foot ulcer judged clinically infected at enrollment · Index foot ulcer and clinical follow-up
- Index · Disease cohort · Skin · Recovery or persistent effects · Records, registry or codes · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Descriptive clinical follow-up of the index ulcer
- Denominator — 299 of 400 original participants contributed 12-month outcomes
- Window — Six and twelve months after initial assessment
- Limits — The investigators accounted for death and amputation that precluded observing healing of an unhealed ulcer. The twelve-month estimate and the observed fraction answer related but different questions.

[Ndosi 2018](SOURCES.md#29083500) · CODIFI-FOLLOW-UP · [PMID 29083500](https://pubmed.ncbi.nlm.nih.gov/29083500/)

Article and tables · Statistical analysis and Figure 2, cumulative incidence

> Catalog note · Of 400 original CODIFI participants, 299 contributed follow-up. Table 3 cross-tabulates healing and other events. A person could have an amputation for a different wound on the same foot and still heal the index ulcer.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-competing)

<a id="ulcer-recurrence"></a>
### ulcer-recurrence · Reappearance of the index ulcer after healing

**13 of 136 (9.6%) had a reported recurrence within follow-up. The median interval after healing was 1.7 months.** Reported interval range 0.3–10.7 months.

- Prospective multicenter cohort with clinical record review · Adults with diabetes and a foot ulcer judged clinically infected at enrollment · Index foot ulcer and clinical follow-up
- Index · Disease cohort · Skin · Recurrence or reinfection · Records, registry or codes · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Descriptive clinical follow-up of the index ulcer
- Denominator — 136 participants with documented healing
- Window — After healing, during the remainder of the original twelve-month follow-up
- Limits — People who healed later had less time for recurrence to be observed. Reappearance of the ulcer does not by itself establish a new infection.

[Ndosi 2018](SOURCES.md#29083500) · CODIFI-FOLLOW-UP · [PMID 29083500](https://pubmed.ncbi.nlm.nih.gov/29083500/)

Article and tables · Table 3 and Results, event times

> Catalog note · Of 400 original CODIFI participants, 299 contributed follow-up. Table 3 cross-tabulates healing and other events. A person could have an amputation for a different wound on the same foot and still heal the index ulcer.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-recurrence)

<a id="ulcer-amputation"></a>
### ulcer-amputation · Amputation on the index foot

**52 of 299 (17.4%) had an amputation. Twelve of those 52 also had documented healing of the index ulcer.** Descriptive result. No interval was extracted.

- Prospective multicenter cohort with clinical record review · Adults with diabetes and a foot ulcer judged clinically infected at enrollment · Index foot ulcer and clinical follow-up
- Index · Disease cohort · Skin · Organ complication · Records, registry or codes · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Descriptive clinical follow-up of the index ulcer
- Denominator — 299 of 400 original participants contributed 12-month outcomes
- Window — Twelve months after initial wound assessment
- Limits — The twelve overlapping records concerned amputations for other ulcers on that foot. Ten procedures preceded healing of the index wound and two followed it. Healing and amputation cannot be counted as mutually exclusive person-level outcomes.

[Ndosi 2018](SOURCES.md#29083500) · CODIFI-FOLLOW-UP · [PMID 29083500](https://pubmed.ncbi.nlm.nih.gov/29083500/)

Article and tables · Table 3, amputation row and footnote a

> Catalog note · Of 400 original CODIFI participants, 299 contributed follow-up. Table 3 cross-tabulates healing and other events. A person could have an amputation for a different wound on the same foot and still heal the index ulcer.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-amputation)

<a id="ulcer-death"></a>
### ulcer-death · Death from any cause after enrollment

**45 of 299 (15.1%) died during follow-up. Eight of these 45 also had documented healing of the index ulcer.** Descriptive result. No interval was extracted.

- Prospective multicenter cohort with clinical record review · Adults with diabetes and a foot ulcer judged clinically infected at enrollment · Clinical record follow-up
- Index · Disease cohort · Clinical follow-up · Death or survival · Records, registry or codes · Syndrome without specified cause · Course in diagnosed cases · Descriptive follow-up
- Comparison — Descriptive clinical follow-up of the index ulcer
- Denominator — 299 of 400 original participants contributed 12-month outcomes
- Window — Twelve months after initial wound assessment
- Limits — Death from any cause in this cohort cannot be assigned to infection. A death after healing does not prevent the earlier healing event.

[Ndosi 2018](SOURCES.md#29083500) · CODIFI-FOLLOW-UP · [PMID 29083500](https://pubmed.ncbi.nlm.nih.gov/29083500/)

Article and tables · Table 3, mortality row

> Catalog note · Of 400 original CODIFI participants, 299 contributed follow-up. Table 3 cross-tabulates healing and other events. A person could have an amputation for a different wound on the same foot and still heal the index ulcer.

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-death)

<a id="ureca-colds"></a>
### ureca-colds · Number of reported upper respiratory illnesses in the first year

**The rank correlation of the earlier RNA response with later cold counts was −0.42.** P &lt; .001 for the correlation. No interval extracted.

- Birth cohort with a cord blood test and prospective follow-up · Infants at the St Louis site of the URECA cohort, most with parental allergic disease or asthma · Quarterly illness histories
- Index · Community cohort · Clinical follow-up · Burden or frequency · Symptoms or diary · Syndrome without specified cause · Earlier immune marker · Marker association
- Comparison — Correlation of cord blood response with later reported cold counts
- Denominator — 66 infants in the correlation. Of 178 children at this site, 82 had enough cord blood for study entry.
- Window — From birth through the first year
- Limits — The comparison uses symptom histories in a selected cohort. Individual colds were not all tested and the association cannot establish what caused an episode.

[Sumino 2012](SOURCES.md#22460071) · URECA-STLOUIS · [PMID 22460071](https://pubmed.ncbi.nlm.nih.gov/22460071/)

Article results and figures · Figure 1A–B and results on illness during year one

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

[Measurement index and dictionary terms](MEASURES.md#ureca-colds)

<a id="ureca-visits"></a>
### ureca-visits · Respiratory virus detected at illness and routine visits

**Virus was detected at 74% of illness sampling episodes and 48% of routine visits.** Descriptive result. No interval was extracted.

- Birth cohort with a cord blood test and prospective follow-up · Infants at the St Louis site of the URECA cohort, most with parental allergic disease or asthma · Upper respiratory samples
- Index · Community cohort · Airway · Detection or carriage · Laboratory detection · Viral · Community or other follow-up · Observational groups
- Comparison — Symptomatic versus scheduled sampling
- Denominator — 38 symptomatic episodes and 64 routine visits
- Window — Illness episodes in year one and the routine visit at one year
- Limits — The denominators are samples at different kinds of visits. A positive test was also common outside a reported illness. These are not the denominators of the correlation with cold counts.

[Sumino 2012](SOURCES.md#22460071) · URECA-STLOUIS · [PMID 22460071](https://pubmed.ncbi.nlm.nih.gov/22460071/)

Article results and figures · Results, respiratory samples and reference to Table 2

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

[Measurement index and dictionary terms](MEASURES.md#ureca-visits)

<a id="neonatal-rsv"></a>
### neonatal-rsv · RSV lower respiratory illness with symptoms and a positive respiratory test

**41 of 291 infants (14%) met the illness definition. The paper found no clear association with the earlier cell counts or stimulated cytokine measurements.** The abstract gives no interval for this association.

- Prospective cohort with neonatal immune measurements · Infants in a healthy birth cohort · Respiratory symptoms with nose or throat sampling
- Index · Community cohort · Airway · Symptomatic illness · Clinical and laboratory criteria · Viral · Earlier immune marker · Marker-defined groups
- Comparison — Illness according to earlier whole-blood measurements
- Denominator — 291 infants with neonatal measurements
- Window — Infant follow-up after the one-month assessment. Exact surveillance end for this outcome is unclear in the abstract.
- Limits — The group result cannot exclude smaller differences. The study assessed a narrower syndrome than all reported colds and used other measures at a different age.

[Belderbos 2012](SOURCES.md#22092594) · PMID-22092594 · [PMID 22092594](https://pubmed.ncbi.nlm.nih.gov/22092594/)

Abstract · Abstract, Methods and Results

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

[Measurement index and dictionary terms](MEASURES.md#neonatal-rsv)

<a id="petite-eczema"></a>
### petite-eczema · Eczema infected during five years

**89/1,205 (7.4%) versus 55/1,213 (4.5%) children affected.** Percentages calculated from registry counts. No adjusted contrast or interval extracted.

- Open-label randomized treatment strategies · Infants with mild to moderate atopic dermatitis followed from enrollment in PETITE · Nonserious adverse event listing
- Index · Immunomodulatory therapy · Skin · New event · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Pimecrolimus strategy with rescue corticosteroids versus a topical corticosteroid strategy
- Denominator — 1,205 assigned to pimecrolimus and 1,213 to topical corticosteroids. Five-year completion was 836 and 874, respectively.
- Window — Five-year study
- Limits — A coded episode of infected eczema need not have laboratory confirmation. Children with several diagnoses can appear in more than one row. The registry applies a 5% threshold to its nonserious event table.

[MEDA Pharma GmbH &amp; Co. KG](SOURCES.md#nct00120523) · NCT00120523 · [NCT00120523](https://clinicaltrials.gov/study/NCT00120523?tab=results)

Registry results · Other adverse events, Eczema infected and Participant Flow

> Catalog note · The registry lists children affected by each event. A separate appraisal (PMID 28868633) discusses event comparisons in this same trial. A child may contribute more than one event. The immunology subset is smaller than the safety population.

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#petite-eczema)

<a id="petite-impetigo"></a>
### petite-impetigo · Impetigo during five years

**143/1,205 (11.9%) versus 126/1,213 (10.4%) children affected.** Percentages calculated from registry counts. No adjusted contrast or interval extracted.

- Open-label randomized treatment strategies · Infants with mild to moderate atopic dermatitis followed from enrollment in PETITE · Nonserious adverse event listing
- Index · Immunomodulatory therapy · Skin · New event · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Pimecrolimus strategy with rescue corticosteroids versus a topical corticosteroid strategy
- Denominator — 1,205 assigned to pimecrolimus and 1,213 to topical corticosteroids. Five-year completion was 836 and 874, respectively.
- Window — Five-year study
- Limits — The registry counts each child once within this row. It does not tell whether the same child also had infected eczema. The registry applies a 5% threshold to its nonserious event table.

[MEDA Pharma GmbH &amp; Co. KG](SOURCES.md#nct00120523) · NCT00120523 · [NCT00120523](https://clinicaltrials.gov/study/NCT00120523?tab=results)

Registry results · Other adverse events, Impetigo and Participant Flow

> Catalog note · The registry lists children affected by each event. A separate appraisal (PMID 28868633) discusses event comparisons in this same trial. A child may contribute more than one event. The immunology subset is smaller than the safety population.

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#petite-impetigo)

<a id="petite-nose"></a>
### petite-nose · Nasopharyngitis during five years

**711/1,205 (59.0%) versus 715/1,213 (58.9%) children affected.** Percentages calculated from registry counts. No adjusted contrast or interval extracted.

- Open-label randomized treatment strategies · Infants with mild to moderate atopic dermatitis followed from enrollment in PETITE · Nonserious adverse event listing
- Index · Immunomodulatory therapy · Airway · New event · Trial adverse event · Syndrome without specified cause · Therapy or care strategy · Randomized groups
- Comparison — Pimecrolimus strategy with rescue corticosteroids versus a topical corticosteroid strategy
- Denominator — 1,205 assigned to pimecrolimus and 1,213 to topical corticosteroids. Five-year completion was 836 and 874, respectively.
- Window — Five-year study
- Limits — Similar proportions affected can coexist with different numbers of recurrent episodes. This row is outside the skin. The registry applies a 5% threshold to its nonserious event table.

[MEDA Pharma GmbH &amp; Co. KG](SOURCES.md#nct00120523) · NCT00120523 · [NCT00120523](https://clinicaltrials.gov/study/NCT00120523?tab=results)

Registry results · Other adverse events, Nasopharyngitis and Participant Flow

> Catalog note · The registry lists children affected by each event. A separate appraisal (PMID 28868633) discusses event comparisons in this same trial. A child may contribute more than one event. The immunology subset is smaller than the safety population.

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#petite-nose)

<a id="tractiss-events"></a>
### tractiss-events · Serious events listed under infections and infestations

**The rituximab column lists one sepsis and one urinary tract infection. The placebo column lists one pneumonia and one chest infection.** Isolated event counts. The table does not establish the number of distinct people with these events.

- Multicenter randomized double-blind placebo-controlled trial · Adults with primary Sjögren disease, fatigue and oral dryness at 25 UK clinics · Multiple sites
- Index · Immunomodulatory therapy · Clinical follow-up · Serious or severe illness · Trial adverse event · Broad infection grouping · Therapy or care strategy · Randomized groups
- Comparison — Rituximab vs placebo
- Denominator — 67 vs 66 randomized. The safety table lists events.
- Window — Throughout the 48-week trial
- Limits — Includes entries from both the event and adverse reaction sections of the table. These listings cannot determine oral infection incidence or a comparative effect.

[Bowman 2017](SOURCES.md#28296257) · TRACTISS · [PMID 28296257](https://pubmed.ncbi.nlm.nih.gov/28296257/)

Article and tables · Table 4, Infections and infestations in both sections

> [Source notice](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.41484) · The journal correction (PMID 33460295) replaces the ESSDAI disease activity rows in Tables 1–3 and adds Sue H. Pavitt to the author list. Use the corrected disease activity values. The primary symptom, salivary flow and serious event rows are outside the correction.

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

[Measurement index and dictionary terms](MEASURES.md#tractiss-events)

## CONTEXT

<a id="p06-c2"></a>
### P06-C2 · Discrimination of bacterial illness severity at presentation

**Area under the ROC curve 0.68** 95% CI 0.64–0.73.

- Pooled cross-sectional analysis · Patients presenting with bacterial illness · Blood
- Index · Mixed populations · Model or inferred quantity · Blood or serum
- Comparison — Severe vs non-severe disease
- Denominator — 17 datasets, 828 bacterial cases and 467 healthy controls in source collection
- Window — Clinical presentation
- Limits — The healthy controls are not the non-severe group. The full collection size is not a single prospective risk set.

[Ganesan 2025](SOURCES.md#40532705) · SOM · [PMID 40532705](https://pubmed.ncbi.nlm.nih.gov/40532705/)

Prior full-text extraction · Results, Figure 1A–C

Questions · [Early inflammatory signals](ATLAS.md#early-signals)

[Measurement index and dictionary terms](MEASURES.md#p06-c2)

<a id="airway-flare"></a>
### airway-flare · Proportion free of pulmonary exacerbation

**76% vs 62% remained free of exacerbations.** P = .03. No contrast interval in abstract.

- Randomized trial follow-up · Stable cystic fibrosis, age six years or older · Clinical follow-up
- Index · Inborn disorder · Clinical course · Clinical follow-up
- Comparison — Hypertonic saline vs control saline
- Denominator — 164 randomized. Outcome-specific denominators absent from abstract.
- Window — 48 weeks
- Limits — This secondary clinical outcome does not specify an infection. The primary comparison of lung function slopes was inconclusive (P = .79).

[Elkins 2006](SOURCES.md#16421364) · PMID-16421364 · [PMID 16421364](https://pubmed.ncbi.nlm.nih.gov/16421364/)

Abstract · Abstract, results

Questions · [Airway clearance](ATLAS.md#airway-clearance)

[Measurement index and dictionary terms](MEASURES.md#airway-flare)

<a id="lad-count"></a>
### lad-count · Persistent neutrophilia

**All 34 children had leukocytosis and neutrophilia.** Descriptive result. No interval was extracted.

- Pediatric case series · Egyptian children with leukocyte adhesion deficiency type I · Peripheral blood
- Index · Inborn disorder · Cell abundance · Blood or serum
- Comparison — Clinical laboratory history of a referred cohort
- Denominator — 34 children
- Window — Patients assessed between 2009 and 2023
- Limits — A high circulating count cannot determine the number or activity of cells at an affected tissue site.

[Saad 2024](SOURCES.md#38578558) · PMID-38578558 · [PMID 38578558](https://pubmed.ncbi.nlm.nih.gov/38578558/)

Article and tables · Methods, patients, and Results, blood counts

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Measurement index and dictionary terms](MEASURES.md#lad-count)

<a id="gut-display"></a>
### gut-display · Detection of a specific gluten peptide–HLA complex

**Mean positive fractions in untreated HLA-DQ2.5-positive disease were 19%, 11% and 7% in three plasma cell subsets and 16% in B cells. Staining was negative in the treated group.** Cell fractions, with no interval extracted. Subsets are defined by CD19 and CD45 expression.

- Human tissue comparison · People with celiac disease and comparison samples without inflamed gut mucosa · Small intestinal mucosa
- Index · Disease cohort · Cell state or expression · Intestine
- Comparison — Untreated celiac disease vs gluten-free diet, with additional noninflamed comparison samples
- Denominator — 35 untreated, 5 on a gluten-free diet and 18 comparison participants across the study. Figure 4 uses HLA-defined subsets.
- Window — At biopsy
- Limits — This was a cross-sectional diet comparison with a small treated group. The probe detects one peptide–HLA combination. Recognition by a T cell is a different endpoint.

[Høydahl 2019](SOURCES.md#30593798) · PMID-30593798 · [PMID 30593798](https://pubmed.ncbi.nlm.nih.gov/30593798/)

Article and tables · Figure 4B–D, CD19-positive, CD45-positive and CD45-negative plasma cell subsets in that order

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#gut-display)

<a id="gut-machinery"></a>
### gut-machinery · MHC class II expression on intestinal plasma cells

**Approximately 20–30% of intestinal plasma cells expressed class II molecules in the tissue analysis.** Descriptive result. No interval was extracted.

- Human tissue comparison · People with celiac disease and comparison samples without inflamed gut mucosa · Small intestinal mucosa
- Index · Disease cohort · Cell state or expression · Intestine
- Comparison — Plasma cells in patient and comparison biopsies
- Denominator — 40 patients and 18 comparison participants in the study. Assay-specific count unavailable.
- Window — At biopsy
- Limits — A fraction of cells expressing the machinery is different from a fraction displaying a given peptide.

[Høydahl 2019](SOURCES.md#30593798) · PMID-30593798 · [PMID 30593798](https://pubmed.ncbi.nlm.nih.gov/30593798/)

Article and tables · Figure 6A–D and results on class II expression

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Measurement index and dictionary terms](MEASURES.md#gut-machinery)

<a id="cvid-diary"></a>
### cvid-diary · Respiratory exacerbations recorded in diaries

**170 symptomatic exacerbations, including 75 treated with antibiotics. One further treated episode fell outside the symptom definition, giving 76 treated events.** Descriptive result. No interval was extracted.

- Prospective symptom diaries · UK patients with CVID attending a primary immunodeficiency clinic · Respiratory symptoms
- Index · Inborn disorder · Symptoms or reactivity · Airway
- Comparison — Symptom-defined vs antibiotic-treated episodes within the cohort
- Denominator — 69 of 134 invited participants returned diaries covering 6,210 days
- Window — 90 winter days from December 2014 through February 2015
- Limits — These are episode counts. Treatment decisions and symptoms define different endpoints. An exacerbation alone does not establish a particular infection. Previously indexed as P05-P3.

[Sperlich 2018](SOURCES.md#28734862) · ROYAL-FREE-CVID · [PMID 28734862](https://pubmed.ncbi.nlm.nih.gov/28734862/)

Article and tables · Figure 1 and Results, symptomatic and treated exacerbations

Questions · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Persistence in blood](ATLAS.md#b-cell-memory)

[Measurement index and dictionary terms](MEASURES.md#cvid-diary)

<a id="trec-screen"></a>
### trec-screen · Identification of severe combined immunodeficiency at birth

**562 newborns underwent further testing after an abnormal screen. Screening identified 50 cases of SCID, about one per 65,000 births. A further 162 had low T-cell counts from other causes.** 95% CI one per 51,000 to one per 90,000 births.

- Population screening · Newborns in the California screening program · Newborn blood spots
- Index · Inborn disorder · Response classification · Blood or serum
- Comparison — Screening with clinical and cellular assessment of abnormal results
- Denominator — 3,252,156 newborns
- Window — First 6.5 years of the program beginning in 2010
- Limits — Two later-onset cases had normal newborn screens. Screening yield differs from sensitivity for all causes of impaired immunity.

[Amatuni 2019](SOURCES.md#30683812) · CA-TREC · [PMID 30683812](https://pubmed.ncbi.nlm.nih.gov/30683812/)

Article results · Results, California screening from August 2010 through March 2017, and abstract

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution)

[Measurement index and dictionary terms](MEASURES.md#trec-screen)

<a id="scid-diversity"></a>
### scid-diversity · Receptor repertoire breadth and survival without repeat transplant

**Death or another transplant by year two occurred in 33% vs 11% across the restricted and broader repertoire groups.** P = .048. Multiple correlated markers were assessed. No interval extracted.

- Prospective clinical cohort · Children with severe combined immunodeficiency receiving allogeneic transplantation · Peripheral blood
- Index · Inborn disorder · Clinical association · Blood or serum
- Comparison — Restricted vs broader repertoire within the eligible graft subgroup
- Denominator — Selected recipients of T-cell-replete grafts with an evaluable day 100 repertoire. Subgroup counts not extracted.
- Window — Day 100 immune assessment to two years after transplantation
- Limits — Only participants assessable at the landmark enter this comparison. Repeat transplantation and death form a composite outcome. It does not measure new infection.

[Heimall 2017](SOURCES.md#29021228) · NCT01186913 · [PMID 29021228](https://pubmed.ncbi.nlm.nih.gov/29021228/)

Article and tables · Results, landmark analysis at 100 days following a T-cell-replete transplant

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution)

[Measurement index and dictionary terms](MEASURES.md#scid-diversity)

<a id="bsi-duration"></a>
### bsi-duration · Regimen-level correlation with bloodstream infection

**The reported correlations were 0.96 for duration of low citrulline and 0.42 for duration of neutropenia.** No contrast interval reported in the abstract.

- Retrospective cohort · People receiving intensive hematology treatment or transplant conditioning · Blood and clinical records
- Index · Acquired dysfunction · Clinical association · Blood or serum
- Comparison — Episodes classified by treatment regimen
- Denominator — 626 central venous catheter episodes
- Window — During treatment-associated catheter episodes
- Limits — A relationship across regimens need not hold within a regimen or for an individual. The number of points in the correlation is unclear in the abstract.

[de Mooij 2022](SOURCES.md#35661156) · DE-MOOIJ-2022 · [PMID 35661156](https://pubmed.ncbi.nlm.nih.gov/35661156/)

Abstract · Abstract, comparison across regimens

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury)

[Measurement index and dictionary terms](MEASURES.md#bsi-duration)

<a id="cilia-exacerbations"></a>
### cilia-exacerbations · Respiratory exacerbations in confirmed ciliary disease

**Mean 0.75 vs 1.62 exacerbations per participant. Rate ratio 0.45. The estimated proportions remaining exacerbation-free at day 180 were 57% vs 30%.** Rate ratio 95% CI 0.26–0.78, P = .004. Exacerbation-free estimates 95% CIs 44–75% and 17–51%.

- Randomized preventive therapy follow-up · People aged 7–50 with confirmed primary ciliary dyskinesia at six European centers · Respiratory symptoms
- Index · Inborn disorder · Symptoms or reactivity · Airway
- Comparison — Azithromycin vs placebo
- Denominator — 49 vs 41 assigned, 47 vs 41 started treatment and 40 vs 34 completed follow-up.
- Window — Six months
- Limits — Recruitment stopped short of the target. A change in exacerbation frequency does not demonstrate restoration of ciliary movement.

[Kobbernagel 2020](SOURCES.md#32380069) · BESTCILIA · [PMID 32380069](https://pubmed.ncbi.nlm.nih.gov/32380069/)

Article results and figures · Trial profile and Results, Figures 1–3

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#cilia-exacerbations)

<a id="dermatitis-carriage"></a>
### dermatitis-carriage · Presence of S. aureus on skin at enrollment

**All participants in the report had detectable S. aureus on the skin surface.** Descriptive result. No interval was extracted.

- Randomized treatment follow-up · People with moderate to severe atopic dermatitis in ADRN-09 · Skin surface
- Index · Immunomodulatory therapy · Organism or burden · Skin
- Comparison — Clinical and surface assessments before treatment
- Denominator — 72 randomized, 71 adults in the analysis (45 receiving dupilumab and 26 placebo)
- Window — Baseline, before randomized treatment
- Limits — This selected baseline sample and the registered day-28 result come from the same study. Detection alone does not assign a clinical diagnosis.

[Simpson 2023](SOURCES.md#37315812) · ADRN-09 · [PMID 37315812](https://pubmed.ncbi.nlm.nih.gov/37315812/)

Article and tables · Results, study population and Table 1, with baseline colonization in the abstract

Questions · [Carriage and clinical disease](ATLAS.md#skin-carriage)

[Measurement index and dictionary terms](MEASURES.md#dermatitis-carriage)

<a id="sepsis-dr"></a>
### sepsis-dr · Monocyte HLA-DR abundance at the first sample

**Median 6,761 versus 11,133 antibodies bound per cell** IQR 4,054–12,326 versus 4,054–16,897. P = 0.38.

- Prospective observational cohort with serial blood sampling · Adults with severe sepsis in intensive care · Circulating monocytes
- Index · Acquired dysfunction · Cell state or expression · Blood or serum
- Comparison — Patients without versus with a later secondary infection
- Denominator — 53 without and 20 with secondary infection had early HLA-DR measurements
- Window — Days 1–2 after diagnosis
- Limits — A cell-surface count is a proxy for the presentation machinery. It says nothing about which antigen is being displayed.

[Drewry 2016](SOURCES.md#27760554) · DREWRY-SEPSIS · [PMID 27760554](https://pubmed.ncbi.nlm.nih.gov/27760554/)

Article and tables · Table 3, HLA-DR, sample A

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Monocyte class II expression](ATLAS.md#monocyte-expression)

[Measurement index and dictionary terms](MEASURES.md#sepsis-dr)

<a id="sepsis-dr-change"></a>
### sepsis-dr-change · Change in monocyte HLA-DR from the first to the second visit

**Median change +918 versus −934 antibodies bound per cell** IQR −1,242 to 4,132 versus −6,505 to 353. P = 0.054.

- Prospective observational cohort with serial blood sampling · Adults with severe sepsis in intensive care · Circulating monocytes
- Index · Acquired dysfunction · Cell state or expression · Blood or serum
- Comparison — Patients without versus with a later secondary infection
- Denominator — 53 and 20 at the first sample, 39 and 20 at the second. Paired counts unspecified.
- Window — Days 1–2 to days 3–4 after diagnosis
- Limits — The second visit overlaps the event window. These groups can also differ in who remained available for sampling.

[Drewry 2016](SOURCES.md#27760554) · DREWRY-SEPSIS · [PMID 27760554](https://pubmed.ncbi.nlm.nih.gov/27760554/)

Article and tables · Table 3, HLA-DR change A to B

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Monocyte class II expression](ATLAS.md#monocyte-expression)

[Measurement index and dictionary terms](MEASURES.md#sepsis-dr-change)

<a id="melanoma-pair"></a>
### melanoma-pair · Receptor overlap and antigen recognition in paired tissue

**Five sequence-confirmed matches in the broad comparison all came from tumor-involved nodes. The targeted comparison also found matches, including in two tumor-marker-negative nodes from one patient.** Descriptive comparisons with different detection sensitivity. The five matches count sequences.

- Paired tissue and receptor analysis · People with melanoma and paired sentinel node material · Tumor and draining lymph node
- Index · Disease cohort · Cell state or expression · Multiple sites
- Comparison — Primary tumor and draining nodes, distinguishing nodal tumor involvement
- Denominator — 12 patients in the study. More than 50 nodal transcripts compared. Two patients in the additional targeted comparison.
- Window — Paired surgical specimens
- Limits — The paired antigen-specific staining example used a tumor-involved node. Shared receptor sequences cannot identify where priming occurred, prove migration or establish antigen specificity for every match.

[Straten 2006](SOURCES.md#16001163) · PMID-16001163 · [PMID 16001163](https://pubmed.ncbi.nlm.nih.gov/16001163/)

Article results and figures · Participants, Table 1 and Results accompanying Figures 2–4

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing)

[Measurement index and dictionary terms](MEASURES.md#melanoma-pair)

<a id="mhc-lineage"></a>
### mhc-lineage · Residual HLA-DR by cell lineage

**Some epidermal Langerhans cells and monocyte-derived dendritic cells had detectable HLA-DR. B cells, blood monocytes and activated T cells tested negative.** Descriptive result. No interval was extracted.

- Within-person comparison of cells from different tissues · Twin brothers with class II deficiency · Blood and skin-derived cells
- Index · Inborn disorder · Cell state or expression · Blood with paired assessment
- Comparison — Expression across lineages and recognition of stimulated endothelial cells
- Denominator — Two brothers from one family
- Window — At sampling and cell response assessment
- Limits — Two relatives may share additional determinants of expression. The presence of the molecule alone does not establish function.

[Wolf 2001](SOURCES.md#11703350) · PMID-11703350 · [PMID 11703350](https://pubmed.ncbi.nlm.nih.gov/11703350/)

Abstract · Abstract, lineage comparison

Questions · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

[Measurement index and dictionary terms](MEASURES.md#mhc-lineage)

<a id="hiv-follicle"></a>
### hiv-follicle · Relationship between the follicular stromal network and helper T cells

**Follicular helper cells averaged 1.4% vs 0.6% of node CD4 cells. Follicles with a larger dendritic cell network contained more helper cells.** P = .0272 for baseline frequencies. No interval for the network association extracted.

- Tissue imaging with paired vaccination follow-up · People with HIV receiving antiretroviral therapy and comparison volunteers · Lymph node and peripheral blood
- Index · Acquired dysfunction · Tissue structure · Blood with paired assessment
- Comparison — Treated HIV versus healthy comparators, with serial sampling in the HIV group
- Denominator — Nine volunteers with treated HIV and five controls in the baseline node comparison. Follicles in the network analysis came from four people.
- Window — Before seasonal influenza vaccination
- Limits — The frequency comparison uses people and the within-tissue analysis uses follicles. Multiple follicles from one person are related observations. Structural proximity alone cannot establish communication.

[Moysi 2018](SOURCES.md#29911996) · PMID-29911996 · [PMID 29911996](https://pubmed.ncbi.nlm.nih.gov/29911996/)

Article results and figures · Results, Figures 1C and 2C

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

[Measurement index and dictionary terms](MEASURES.md#hiv-follicle)

<a id="tfr-location"></a>
### tfr-location · Regulatory cells within and outside germinal centers

**Imaging located more of the identified regulatory cells outside germinal centers than inside them.** P = 0.0001.

- Imaging and functional analysis of human lymph node cells · People with and without HIV who provided lymph node tissue · Lymph node
- Index · Mixed populations · Tissue structure · Lymph node
- Comparison — Position and function of follicular regulatory cells
- Denominator — 20 HIV-negative participants, 31 treated and 7 untreated people with HIV across the study. Assays used subsets.
- Window — At sampling and in cellular assays
- Limits — Imaging markers and the cell-isolation definition are different. Location does not demonstrate suppression in the intact node.

[Mahlobo 2022](SOURCES.md#35778692) · PMID-35778692 · [PMID 35778692](https://pubmed.ncbi.nlm.nih.gov/35778692/)

Article and tables · Figure 1G–H

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

[Measurement index and dictionary terms](MEASURES.md#tfr-location)

<a id="switch-phenotype"></a>
### switch-phenotype · Memory phenotype in activation-induced deaminase deficiency

**3/4 had total CD27-positive memory percentages within the normal range. All four had markedly reduced switched memory percentages.** No contrast interval reported in the abstract.

- Cell phenotyping and human diagnostic immunization · People with genetically different antibody class-switch disorders · Blood B cells and serum
- Index · Inborn disorder · Cell state or expression · Blood or serum
- Comparison — Total memory versus class-switched memory compartments
- Denominator — Four participants with AID deficiency for the phenotype comparison
- Window — At immune assessment
- Limits — Normal frequency by a broad marker can coexist with a marked deficit of a narrower cell population. Group size limits generalization.

[Renner 2021](SOURCES.md#33276124) · PMID-33276124 · [PMID 33276124](https://pubmed.ncbi.nlm.nih.gov/33276124/)

Abstract · Abstract, AID group

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#switch-phenotype)

<a id="switch-transcripts"></a>
### switch-transcripts · Class-switched antibody sequences and selection for binding

**The two groups had fewer mutations in switched transcripts and less evidence of selection for antigen binding than controls. One IgA memory subset was relatively preserved.** No contrast interval reported in the abstract.

- Human B-cell phenotyping and antibody transcript analysis · Participants with CD19 deficiency, CD40 ligand deficiency and healthy comparators · Circulating B cells
- Index · Inborn disorder · Clonal composition · Blood or serum
- Comparison — Each diagnostic group versus healthy controls
- Denominator — 8 with each deficiency and 50 controls
- Window — At study sampling
- Limits — Sequence-based evidence for selection does not replace direct affinity measurements. The observation applies to the sampled cells.

[van Zelm 2014](SOURCES.md#24418477) · PMID-24418477 · [PMID 24418477](https://pubmed.ncbi.nlm.nih.gov/24418477/)

Abstract · Abstract, sequencing and cell phenotypes

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#switch-transcripts)

<a id="cd40-memory"></a>
### cd40-memory · Memory B-cell distribution

**Switched memory cells made up a very small fraction of B cells in the affected group compared with healthy controls.** Figure shows distributions within a selected subset of the clinical cohort.

- Clinical and immunologic case series · People with genetically confirmed CD40 ligand deficiency in mainland China · Blood
- Index · Inborn disorder · Cell abundance · Blood or serum
- Comparison — Affected participants vs healthy controls
- Denominator — 12 of the 40 affected patients and 12 healthy controls
- Window — At immunologic assessment
- Limits — The authors also describe changes in several T-cell subsets. A single cell population cannot account for the clinical histories.

[Du 2019](SOURCES.md#31179555) · PMID-31179555 · [PMID 31179555](https://pubmed.ncbi.nlm.nih.gov/31179555/)

Article and tables · Results on lymphocyte subsets and Figure 5B

Questions · [Class switching and selection](ATLAS.md#switch-selection)

[Measurement index and dictionary terms](MEASURES.md#cd40-memory)

<a id="baby-imaging"></a>
### baby-imaging · Spleen size and classification of tracer uptake

**Among 199 scans, 23 were normal, 148 showed reduced uptake and 28 showed absent uptake. Mean volume was 108 mL versus 30 mL in published controls.** Volume SD 47 and 14 mL. P = 0.13 for volume across the three uptake categories.

- Cross-sectional imaging during trial screening · Infants screened for BABY HUG with sickle cell anemia · Spleen
- Index · Inborn disorder · Multiple readouts · Spleen
- Comparison — Ultrasound volume versus tracer-uptake categories
- Denominator — 203 screened by ultrasound and 199 with nuclear scans
- Window — Screening at 7.5–18 months of age
- Limits — The reference volumes came from a separate source. Screening began before allocation and included more infants than the randomized trial.

[McCarville 2011](SOURCES.md#21606305) · NCT00006400 · [PMID 21606305](https://pubmed.ncbi.nlm.nih.gov/21606305/)

Article and tables · Results, splenic sonography and Figure 3

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen)

[Measurement index and dictionary terms](MEASURES.md#baby-imaging)

<a id="baby-filtration"></a>
### baby-filtration · Association of red cell inclusions with splenic uptake

**With normal, reduced and absent splenic uptake, mean pitted red cell percentages were 1.1%, 4.1% and 10.1%. Mean Howell–Jolly body counts per million red cells were 49, 501 and 1,491.** SD 0.9, 4.6 and 5.3 percentage points for pitted cells and 59, 683 and 707 for inclusions. P&lt;0.001 for each comparison across scan groups.

- Comparison of blood markers with an imaging reference · Infants with sickle cell anemia at BABY HUG entry · Red cells and spleen
- Index · Inborn disorder · Clinical association · Blood with paired assessment
- Comparison — Pitted red cell and Howell–Jolly body counts versus splenic uptake
- Denominator — 193 children aged 8–18 months with scans. Table 1 reports pit categories for 186 and inclusion categories for 182.
- Window — At trial entry
- Limits — The proposed classification cutoffs were developed in this population. A cross-sectional marker comparison does not establish infection risk.

[Rogers 2011](SOURCES.md#21217080) · NCT00006400 · [PMID 21217080](https://pubmed.ncbi.nlm.nih.gov/21217080/)

Article and tables · Table 1, scan categories and blood biomarkers

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen) · [Prevention at different ages](ATLAS.md#spleen-prevention)

[Measurement index and dictionary terms](MEASURES.md#baby-filtration)

<a id="siga-nasal"></a>
### siga-nasal · Local immunoglobulin-producing cell patterns

**Samples differed in the abundance of IgM- and IgG-producing cells. A subset contained few antibody-producing cells overall.** Descriptive result. No interval was extracted.

- Blinded histological assessment and clinical history · Adults with selective IgA deficiency · Nasal mucosa
- Index · Inborn disorder · Cell state or expression · Airway
- Comparison — Antibody-producing cell populations in different biopsy samples
- Denominator — 15 biopsy specimens
- Window — At biopsy and clinical examination
- Limits — This small descriptive series measures tissue composition. It cannot show whether one antibody class functionally replaces another.

[Brandtzaeg 1987](SOURCES.md#3570518) · PMID-3570518 · [PMID 3570518](https://pubmed.ncbi.nlm.nih.gov/3570518/)

Abstract · Abstract, results

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

[Measurement index and dictionary terms](MEASURES.md#siga-nasal)

<a id="menc-recall"></a>
### menc-recall · Avidity in acute samples and bactericidal activity during convalescence

**In vaccinated cases the acute avidity index was 3.2 times higher and convalescent activity 6.1 times higher than in unvaccinated cases.** P = 0.001 and P = 0.03, respectively.

- National case surveillance with an immune substudy · People with laboratory-confirmed group C meningococcal disease in England and Wales who were eligible for vaccination · Serum
- Index · Mixed populations · Antibody activity · Blood or serum
- Comparison — Vaccinated versus unvaccinated patients with confirmed disease
- Denominator — Subsets of cases with serum available, counts unavailable in abstract
- Window — Acute illness and convalescence
- Limits — Both samples were obtained after disease began. Pre-illness antibody levels were not observed in this comparison.

[Auckland 2006](SOURCES.md#17109348) · MEN-C-ENGLAND-WALES · [PMID 17109348](https://pubmed.ncbi.nlm.nih.gov/17109348/)

Abstract · Abstract, immune comparisons

Questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Measurement index and dictionary terms](MEASURES.md#menc-recall)

<a id="measles-breadth"></a>
### measles-breadth · Previously recognized targets no longer detected after recovery

**Median loss of 40% with severe illness and 33% with mild illness. Control groups retained about 90% of baseline recognition.** Individual ranges 11–62% and 12–73%, respectively.

- Paired observational sampling before and after natural illness · Unvaccinated children sampled around laboratory-confirmed measles in the Netherlands · Plasma
- Index · Acquired dysfunction · Antibody amount or binding · Blood or serum
- Comparison — Recognition after illness of antibody targets detectable before illness
- Denominator — 77 children, 43 with severe and 34 with mild illness by study classification
- Window — Average ten weeks between samples, second sample about seven weeks after infection
- Limits — These are changes in assay recognition. They do not measure the fraction of prior diseases to which protection was lost. The severity groups were not randomized.

[Mina 2019](SOURCES.md#31672891) · NETHERLANDS-MEASLES · [PMID 31672891](https://pubmed.ncbi.nlm.nih.gov/31672891/)

Article and tables · Figure 2A and Figure S3

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#measles-breadth)

<a id="measles-total"></a>
### measles-total · Total immunoglobulin concentrations across the same interval

**No clear change was detected in total IgG, IgA or IgM.** Descriptive result. No interval was extracted.

- Paired observational sampling before and after natural illness · Unvaccinated children sampled around laboratory-confirmed measles in the Netherlands · Plasma
- Index · Acquired dysfunction · Antibody amount or binding · Blood or serum
- Comparison — Total concentrations after measles versus before
- Denominator — 77 children, 43 with severe and 34 with mild illness by study classification
- Window — Average ten weeks between samples, second sample about seven weeks after infection
- Limits — The aggregate concentration can remain similar despite a change in what those antibodies recognize.

[Mina 2019](SOURCES.md#31672891) · NETHERLANDS-MEASLES · [PMID 31672891](https://pubmed.ncbi.nlm.nih.gov/31672891/)

Article and tables · Results accompanying Figure 1

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#measles-total)

<a id="measles-bcells"></a>
### measles-bcells · Naive and previously expanded memory B-cell populations

**The authors observed incomplete restoration of the naive pool and loss of some previously expanded memory lineages.** No contrast interval reported in the abstract.

- Clinical longitudinal repertoire study · Children with paired peripheral blood sampling around natural measles · Peripheral blood
- Index · Acquired dysfunction · Clonal composition · Blood or serum
- Comparison — B-cell repertoire before and after measles
- Denominator — Paired human samples, number unavailable in abstract
- Window — Following clinical recovery
- Limits — The human findings concern cells and cannot establish later disease risk. Participants may overlap with the antibody study. Only human observations are included.

[Petrova 2019](SOURCES.md#31672862) · DUTCH-REPERTOIRE · [PMID 31672862](https://pubmed.ncbi.nlm.nih.gov/31672862/)

Abstract · Abstract, human longitudinal findings

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

[Measurement index and dictionary terms](MEASURES.md#measles-bcells)

<a id="junju-serum"></a>
### junju-serum · Breadth of circulating antibody by age

**Median breadth was 1 in children aged 7–12 and 0.5 in those aged 1–6.** P = 0.011.

- Immune sampling before a season of prospective weekly malaria surveillance · Kenyan children aged 1–12 years with prior clinical malaria in the Junju cohort · Plasma
- Index · Mixed populations · Antibody amount or binding · Blood or serum
- Comparison — Older versus younger children
- Denominator — 96 children selected from Junju. Assay availability varies by measurement.
- Window — March 2016 before seasonal follow-up
- Limits — Age is related to prior opportunities for exposure. The antibody assay and the memory cell readout use different positivity criteria.

[Jahnmatz 2022](SOURCES.md#35355994) · JUNJU-2016 · [PMID 35355994](https://pubmed.ncbi.nlm.nih.gov/35355994/)

Article and tables · Figure 3D and Table 2

Questions · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort)

[Measurement index and dictionary terms](MEASURES.md#junju-serum)

<a id="sps-course"></a>
### sps-course · Cellular responses and antibody in relation to zoster morbidity

**At week one, greater cellular responses tracked with less severe illness. Antibody showed no clear severity association at week one but was higher with greater severity at week three.** Week-one responder frequency and severity, P = .09 and .002 by site group. Week-three antibody and severity, P &lt; .001. No slope interval extracted.

- Within-case association in a vaccine trial · Older placebo recipients in the Shingles Prevention Study who developed zoster · Peripheral blood
- Index · Healthy volunteers · Clinical association · Blood or serum
- Comparison — Immune measurements in relation to illness severity among cases
- Denominator — 642 placebo recipients with zoster in the severity analysis, 71 at sites with an immunology laboratory and 571 elsewhere. Assay counts can vary.
- Window — One and three weeks after rash onset
- Limits — The full report counted 981 people with confirmed zoster across assignments. The severity analysis used placebo recipients. More severe illness may itself provoke a larger antibody response.

[Weinberg 2009](SOURCES.md#19712037) · SHINGLES-PREVENTION · [PMID 19712037](https://pubmed.ncbi.nlm.nih.gov/19712037/)

Article results and figures · Results, immune correlates of morbidity, Figure 3A–F

Questions · [Recall in older adults](ATLAS.md#zoster-age)

[Measurement index and dictionary terms](MEASURES.md#sps-course)

<a id="ipex-like-marker"></a>
### ipex-like-marker · Estimate of the regulatory cell compartment

**The lineage-associated DNA measurement showed a smaller regulatory compartment. Protein-positive CD4 percentages in the paired subset varied from 0.3% to 18%, with a median of 3%.** Healthy controls had a median of 5.7% FOXP3-positive CD4 cells, range 2–8%.

- Cross-sectional comparison of two ways to enumerate regulatory T cells · Patients with IPEX-like clinical disease without the defining FOXP3 finding · Blood
- Index · Inborn disorder · Cell state or expression · Blood or serum
- Comparison — Lineage-associated DNA marker compared with protein expression
- Denominator — 28 IPEX-like cases, 13 with paired flow cytometry, and 25 healthy controls in the cytometry comparison
- Window — Cross-sectional assessment
- Limits — These were clinically similar disorders. They must not be counted as additional genetically confirmed IPEX cases. Neither method directly measures suppression.

[Barzaghi 2012](SOURCES.md#22264504) · PMID-22264504 · [PMID 22264504](https://pubmed.ncbi.nlm.nih.gov/22264504/)

Article and tables · Figures 1–2 and Table 2

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#ipex-like-marker)

<a id="ipex-enteropathy"></a>
### ipex-enteropathy · Persistence of severe diarrhea and control of autoimmunity

**26 of 34 had intractable diarrhea initially and 7 of 34 had persistent diarrhea. Complete control of autoimmunity was reported in 10 of 34.** P &lt; 0.001 for the change in diarrhea prevalence.

- Multicenter retrospective review of disease course during care · Patients with genetically confirmed IPEX from 38 institutions · Gastrointestinal and general clinical follow-up
- Index · Inborn disorder · Clinical course · Intestine
- Comparison — Before versus during immunosuppression
- Denominator — 34 managed with immunosuppression without transplantation out of 96 reported patients
- Window — Median follow-up four years, range one month to 25 years
- Limits — Clinical improvement in one organ could coexist with other manifestations. Different therapies were pooled and clinical care was not assigned randomly.

[Barzaghi 2018](SOURCES.md#29241729) · IPEX-INTERNATIONAL · [PMID 29241729](https://pubmed.ncbi.nlm.nih.gov/29241729/)

Article and tables · Figure 3C and results among nontransplanted patients

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#ipex-enteropathy)

<a id="aire-regulators"></a>
### aire-regulators · Recent thymic emigrants and activated regulatory cells

**The investigators found a smaller naive regulatory cell reservoir and lower FOXP3 expression in activated regulatory cells.** No contrast interval reported in the abstract.

- Comparative analysis of regulatory T-cell subsets · Patients with APECED and unaffected controls · Peripheral blood
- Index · Inborn disorder · Cell state or expression · Blood or serum
- Comparison — Regulatory T-cell populations in APECED versus healthy controls
- Denominator — Group sizes unavailable in abstract
- Window — At immune assessment
- Limits — These findings concern cells circulating after thymic selection. They do not directly observe deletion of individual autoreactive cells in the thymus.

[Laakso 2010](SOURCES.md#20805020) · PMID-20805020 · [PMID 20805020](https://pubmed.ncbi.nlm.nih.gov/20805020/)

Abstract · Abstract, regulatory cell subsets

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

[Measurement index and dictionary terms](MEASURES.md#aire-regulators)

<a id="checkpoint-sites"></a>
### checkpoint-sites · T-cell accumulation across paired colonic regions

**T cells accumulated preferentially in the visibly inflamed region when biopsies from each participant were compared.** Descriptive result. No interval was extracted.

- Paired tissue analysis in a clinical toxicity cohort · Participants with melanoma and histologically confirmed moderate or severe colitis during combination checkpoint therapy · Colon biopsies
- Index · Immunomodulatory therapy · Cell abundance · Intestine
- Comparison — Inflamed and macroscopically unaffected areas from the same colon
- Denominator — Seven people with paired samples among 26 with colonic tissue. Twelve of the 26 also contributed to the blood study.
- Window — At endoscopy for colitis
- Limits — Choice of biopsy site matters. Microscopic changes may persist in tissue that appears unaffected. The samples were obtained after symptoms began.

[Nahar 2022](SOURCES.md#36173679) · MELANOMA-COLON · [PMID 36173679](https://pubmed.ncbi.nlm.nih.gov/36173679/)

Article and tables · Figures 4–5 and Methods, paired mucosal biopsies

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#checkpoint-sites)

<a id="checkpoint-cd8"></a>
### checkpoint-cd8 · Median activated fraction within the CD8 and CD103 double-positive population

**65% with checkpoint colitis, 3% in treated controls and 13% with ulcerative colitis.** P &lt; 0.0001 versus treated controls and P &lt; 0.01 versus ulcerative colitis.

- Comparative clinical mucosal phenotyping · Participants receiving dual checkpoint treatment with or without colitis and patients with ulcerative colitis · Colonic biopsies
- Index · Immunomodulatory therapy · Cell state or expression · Intestine
- Comparison — Colitis during combination treatment versus treated controls and active ulcerative colitis
- Denominator — 12 with dual-therapy colitis, 8 dual-therapy controls without colitis and 7 with active ulcerative colitis in this comparison
- Window — During assessment of mucosal inflammation
- Limits — The fraction concerns a gated cell population, not all tissue cells. The comparison cannot establish whether activation preceded the colitis.

[Sasson 2021](SOURCES.md#34147519) · CHECKPOINT-MUCOSA · [PMID 34147519](https://pubmed.ncbi.nlm.nih.gov/34147519/)

Article and tables · Figure 2A, panel vi

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#checkpoint-cd8)

<a id="colitis-care"></a>
### colitis-care · Colitis requiring systemic steroid therapy

**30 of 937 (3.2%) versus 79 of 324 (24.4%) had clinically relevant colitis by this definition.** Descriptive result. No interval was extracted.

- Retrospective clinical toxicity cohort · People treated for advanced melanoma at eight academic centers · Gastrointestinal clinical history
- Index · Immunomodulatory therapy · Clinical course · Intestine
- Comparison — Anti-PD-1 alone versus addition of ipilimumab
- Denominator — 937 treated with anti-PD-1 alone and 324 with combination therapy
- Window — During treatment and follow-up
- Limits — Treatment assignment was observational. Defining colitis by the treatment given can miss milder illness and couples the outcome to prescribing practice.

[Wang 2019](SOURCES.md#30546965) · MELANOMA-EIGHT-SITES · [PMID 30546965](https://pubmed.ncbi.nlm.nih.gov/30546965/)

Article results and abstract · Results, incidence in the screened cohort, and abstract for the systemic steroid criterion

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Measurement index and dictionary terms](MEASURES.md#colitis-care)

<a id="phosp-proteins"></a>
### phosp-proteins · Circulating proteins associated with recovery profiles

**Thirteen protein measures, including IL-6, were higher in the very severe group than in the mild group after adjustment for age, body mass index and comorbidities.** Descriptive result. No interval was extracted.

- PHOSP-COVID prospective multicenter cohort · UK adults discharged after admission for COVID-19 during 2020–21 · Plasma and clinical recovery profiles
- Index · Disease cohort · Clinical association · Blood or serum
- Comparison — Very severe versus mild recovery profiles after hospitalization
- Denominator — 626 with complete profiles and 296 protein features. 111 in the very severe group and 269 in the mild group.
- Window — Five months after discharge
- Limits — Inflammation and symptoms were assessed together. Neither their temporal order nor a cause of persistent illness follows from the comparison.

[PHOSP-COVID 2022](SOURCES.md#35472304) · ISRCTN10980107 · [PMID 35472304](https://pubmed.ncbi.nlm.nih.gov/35472304/)

Article and tables · Figure 3 and results on plasma proteomics

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/35905746/) · A correction changed deprivation index odds ratios in Figure 2B. The selected results use Figures 2A and 3.

Questions · [Life after hospital discharge](ATLAS.md#covid-rehabilitation)

[Measurement index and dictionary terms](MEASURES.md#phosp-proteins)

<a id="maled-height"></a>
### maled-height · Adjusted difference in height-for-age z score

**A one-unit higher average standardized permeability measure was associated with a 0.11 lower height-for-age z score.** Coefficient −0.11, 95% CI −0.19 to −0.03.

- Longitudinal birth cohort analysis · Children with complete early exposures and later anthropometry at seven MAL-ED sites · Urinary sugar recovery and height at five years
- Index · Mixed populations · Clinical association · Whole person
- Comparison — One-unit increase in a child’s mean standardized lactulose to mannitol measure
- Denominator — 1,868 enrolled at these sites, 1,188 measured at five years, 1,017 in the complete analysis
- Window — At least three early measurements between ages 3 and 15 months, then height at age five
- Limits — Completeness of measurements selects a subset. The analysis does not test whether infection caused this change through altered absorption.

[Richard 2019](SOURCES.md#31127812) · MAL-ED · [PMID 31127812](https://pubmed.ncbi.nlm.nih.gov/31127812/)

Article and tables · Table 3, lactulose to mannitol z score, and abstract interval

Questions · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

[Measurement index and dictionary terms](MEASURES.md#maled-height)

<a id="thymus-age"></a>
### thymus-age · Odds of more than 100 naive CD4 cells per cubic millimeter

**Adjusted odds ratio 0.89 per 30 days older at implantation.** 95% CI 0.79 to 0.98.

- Retrospective analysis across ten single-arm studies · Children surviving one year after thymus tissue implantation in the US program · Peripheral blood
- Index · Inborn disorder · Model or inferred quantity · Blood or serum
- Comparison — Per 30 days older at implantation
- Denominator — 76 one-year survivors in this report. The multivariable analysis included 44.
- Window — One year after implantation
- Limits — Age was not assigned. The model is restricted to survivors with available data. This later analysis substantially overlaps the original program.

[Cresoe-Ortiz 2026](SOURCES.md#42205539) · DUKE-ATHYMIA · [PMID 42205539](https://pubmed.ncbi.nlm.nih.gov/42205539/)

Article and tables · Table 3 and results defining naive CD4 reconstitution

> Source note · The later study uses one-year survivors and a smaller model subset. Its source program overlaps the earlier US report. The article describes 97 in its efficacy outcome cohort, whereas the earlier paper reports an efficacy set of 95.

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

[Measurement index and dictionary terms](MEASURES.md#thymus-age)

<a id="cftr-flares"></a>
### cftr-flares · Annualized pulmonary exacerbation rate

**Rate ratio 0.37.** 95% CI 0.25 to 0.55.

- Randomized placebo-controlled phase 3 trial · People aged at least 12 with cystic fibrosis and one F508del allele plus a minimal-function allele across 13 countries · Respiratory follow-up
- Index · Inborn disorder · Symptoms or reactivity · Airway
- Comparison — Elexacaftor, tezacaftor and ivacaftor versus placebo
- Denominator — 405 randomized, 403 treated in the analysis, 200 versus 203
- Window — Through week 24
- Limits — An annualized rate over 24 weeks does not imply a full year of observation. A pulmonary flare need not have an organism-confirmed cause.

[Middleton 2019](SOURCES.md#31697873) · NCT03525444 · [PMID 31697873](https://pubmed.ncbi.nlm.nih.gov/31697873/)

Article and tables · Table 2, pulmonary exacerbations

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#cftr-flares)

<a id="prose-flares"></a>
### prose-flares · Odds of an asthma exacerbation by change in surface receptor abundance

**Within treated participants, a larger drop in surface expression was associated with fewer exacerbations, odds ratio 0.17.** 95% CI 0.02 to 0.74.

- Nested mechanistic study within a randomized trial · Children with allergic asthma at two US sites of the PROSE trial · Blood and asthma follow-up
- Index · Immunomodulatory therapy · Clinical association · Blood with paired assessment
- Comparison — Larger versus smaller reduction in receptor expression within the treated group
- Denominator — Treated participants with paired measurements in the 92-person substudy. The study points to supplemental Table E6 for endpoint counts.
- Window — Study outcome period relative to paired measurements
- Limits — The change was split at its median and was not itself assigned. An asthma flare need not represent an infection. The sampling and outcome periods can overlap.

[Gill 2018](SOURCES.md#28870461) · NCT01430403 · [PMID 28870461](https://pubmed.ncbi.nlm.nih.gov/28870461/)

Article and tables · Figure 2C, results on surface expression and statistical methods

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

[Measurement index and dictionary terms](MEASURES.md#prose-flares)

<a id="lilac-correlation"></a>
### lilac-correlation · Correlation of serum interferon alpha change with changes in active joint count and skin activity score

**Spearman correlations 0.34 with joint count change and 0.35 with skin activity change.** 95% CIs 0.07 to 0.55 and 0.10 to 0.58.

- Biomarker analysis within a randomized trial · Adults with systemic lupus in the principal LILAC part A groups who had a high baseline interferon signature and follow-up samples · Blood RNA and serum proteins
- Index · Immunomodulatory therapy · Clinical association · Blood or serum
- Comparison — Concurrent changes within the principal treatment group
- Denominator — Treated subgroup with available paired data, from 48 high-signature participants in the serum analysis
- Window — Week 24
- Limits — Changes were measured over the same interval. These correlations among treated participants do not establish mediation.

[Furie 2025](SOURCES.md#40488251) · NCT02847598-A · [PMID 40488251](https://pubmed.ncbi.nlm.nih.gov/40488251/)

Article and tables · Table 2, part A, final column

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lilac-correlation)

<a id="lupus-sources"></a>
### lupus-sources · Cellular distribution of interferon kappa RNA in skin

**The investigators found epidermal expression in active lesions and in clinically uninflamed skin from participants with early autoimmune features and high blood scores.** Descriptive result. No interval was extracted.

- Cross-sectional tissue substudy · Participants with lupus, people with features preceding clinical autoimmunity and healthy comparison participants · Epidermal RNA localization
- Index · Mixed populations · Gene expression · Skin
- Comparison — Clinically inflamed and apparently uninflamed skin in different groups
- Denominator — Six participants with lupus, four with early autoimmune features and four controls in the localization analysis
- Window — At biopsy
- Limits — Expression in epidermis supplies another possible source of local interferon signaling. This does not quantify the contribution of each cell type to circulating protein.

[Psarras 2020](SOURCES.md#33262343) · PMID-33262343 · [PMID 33262343](https://pubmed.ncbi.nlm.nih.gov/33262343/)

Article and tables · Figure 7F–H and results on RNA localization

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Measurement index and dictionary terms](MEASURES.md#lupus-sources)

<a id="cmv-days"></a>
### cmv-days · Duration of antiviral prophylaxis

**Observed means 113.7 versus 145.5 days. Adjusted mean difference −26.0 days.** 95% CI −41.1 to −10.8 days.

- Open-label randomized noninferiority trial · Kidney or liver recipients at six Swiss centers with different prior CMV immune histories · Serial blood tests and treatment records
- Index · Acquired dysfunction · Clinical decision or exposure · Clinical follow-up
- Comparison — CMV immune monitoring strategy versus fixed-duration antiviral prophylaxis
- Denominator — 193 randomized. The modified analysis included 87 versus 98 recipients.
- Window — First year after transplantation
- Limits — The adjusted contrast takes account of serostatus and differs from subtraction of the unadjusted means. Time on medication was a separate primary endpoint.

[Manuel 2024](SOURCES.md#37738676) · NCT02538172 · [PMID 37738676](https://pubmed.ncbi.nlm.nih.gov/37738676/)

Article and tables · Table 2, days of prophylaxis

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

[Measurement index and dictionary terms](MEASURES.md#cmv-days)

<a id="renal-binding"></a>
### renal-binding · Serum reactivity in the same convalescent sample

**20 of 26 transplant recipients (76.9%) and 10 of 11 patients on dialysis (90.9%) had anti-S1 IgG.** P = 0.34. No equivalence margin was tested here.

- Clinical follow-up with immune testing in a subset of survivors · People diagnosed with COVID-19 during 2020 after kidney transplantation or on dialysis · Serum
- Index · Acquired dysfunction · Antibody amount or binding · Blood or serum
- Comparison — Kidney transplant versus dialysis cohorts
- Denominator — The same 37 people tested in convalescence
- Window — Mean 83 versus 97 days after symptom onset
- Limits — The binding assay and cellular panel cover different sets of targets and use different thresholds. This serology was measured after natural illness.

[Bertrand 2021](SOURCES.md#34805494) · PMID-34805494 · [PMID 34805494](https://pubmed.ncbi.nlm.nih.gov/34805494/)

Article and tables · Results, humoral response and Figure 1

Questions · [Recovery after illness](ATLAS.md#clinical-recovery)

[Measurement index and dictionary terms](MEASURES.md#renal-binding)

<a id="graft-cmv-overlap"></a>
### graft-cmv-overlap · Similarity of circulating T-cell receptor repertoires across two visits

**The reactivation group had the lowest median overlap, 0.035 on a 0–1 scale.** IQR 0.005–0.247. P = 0.013 versus seronegative recipients.

- Longitudinal transplant cohort stratified by recipient CMV status and observed reactivation · Recipients of allogeneic hematopoietic cell transplants at a center in Geneva · Peripheral blood
- Index · Acquired dysfunction · Clonal composition · Blood or serum
- Comparison — Within-person overlap in the reactivation group versus seronegative recipients
- Denominator — 54 at month 3 and 48 at month 12. The two comparison groups began with 13 and 20 participants. Paired subgroup counts were not given in the caption.
- Window — Months 3 and 12 after transplant
- Limits — Status and event history differ together in this comparison. The association may reflect a response to reactivation. These data do not show that baseline diversity predicts a later event.

[Schäfer 2024](SOURCES.md#39047210) · PMID-39047210 · [PMID 39047210](https://pubmed.ncbi.nlm.nih.gov/39047210/)

Article and tables · Figures 1A and 2C and accompanying results

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#graft-cmv-overlap)

<a id="graft-cmv-diversity"></a>
### graft-cmv-diversity · Association of clinical history with receptor diversity

**Older age and CMV seropositivity, particularly with infection or reactivation, were associated with lower diversity.** No contrast interval reported in the abstract.

- Observational analysis of receptor diversity in recipients surviving to the one-year assessment · Allogeneic transplant recipients with full donor chimerism at one year and their donors · T-cell repertoire
- Index · Acquired dysfunction · Clonal composition · Blood or serum
- Comparison — One-year repertoire in relation to age and CMV status or history
- Denominator — 116 transplant recipients with their donors
- Window — At one year, with earlier donor comparison
- Limits — The abstract provides no prospective threshold or effect size. A different sampling year or paper alone cannot establish independence between transplant cohorts.

[Buhler 2020](SOURCES.md#31772297) · PMID-31772297 · [PMID 31772297](https://pubmed.ncbi.nlm.nih.gov/31772297/)

Abstract · Abstract, results

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Measurement index and dictionary terms](MEASURES.md#graft-cmv-diversity)

<a id="influenza-surface"></a>
### influenza-surface · Nasal secretory IgA and circulating IgG trajectories

**Mean nasal specific IgA relative to total IgA, scaled by 100, was 5.9, 31.4, 17.9 and 8.6. The intermediate period averaged 143 days. Serum specific IgG rose from 420 to 858 in the first two periods.** SDs for the four nasal means were 2.9, 32.0, 10.4 and 4.3. No paired change interval extracted.

- Longitudinal sampling after natural illness · Adults followed during two influenza seasons · Nasal secretions and serum
- Index · Disease cohort · Antibody amount or binding · Blood with paired assessment
- Comparison — Early illness versus subsequent visits
- Denominator — 16 participants. Nasal samples by period numbered 8, 16, 9 and 4. Serum samples numbered 8, 16, 10 and 3.
- Window — Up to 3 days, 4–21 days, 22–300 days and over 300 days after illness onset
- Limits — The first sample was already during illness. Time bands have unequal numbers and the late serum group has only three samples. These group means cannot resolve individual persistence.

[Fujimoto 2012](SOURCES.md#22226319) · PMID-22226319 · [PMID 22226319](https://pubmed.ncbi.nlm.nih.gov/22226319/)

Article and tables · Table 1, A/H1N1 nasal and serum rows by time since illness onset

Questions · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

[Measurement index and dictionary terms](MEASURES.md#influenza-surface)

<a id="rsv-serum-decay"></a>
### rsv-serum-decay · Serum antibody change after illness

**Mean titers rose roughly eightfold. By one year, 75% had a decline of at least fourfold. The comparison group was relatively stable.** No contrast interval reported in the abstract.

- Serial serology · Adults followed with and without naturally acquired RSV infection · Serum
- Index · Community cohort · Antibody amount or binding · Blood or serum
- Comparison — Antibody change in infected and uninfected participants
- Denominator — 20 with infection and 10 without detected infection
- Window — 16–25 months of observation
- Limits — The abstract does not give a separate one-year denominator. An individual clinical endpoint was not linked to the decline in this analysis.

[Falsey 2006](SOURCES.md#16998887) · PMID-16998887 · [PMID 16998887](https://pubmed.ncbi.nlm.nih.gov/16998887/)

Abstract · Abstract, results

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

[Measurement index and dictionary terms](MEASURES.md#rsv-serum-decay)

<a id="pcd-care"></a>
### pcd-care · Exacerbation episodes, weeks with symptoms and contact with a clinician

**1,026 flares occupied 1,404 weeks. Participants reported telephone contact in 758 of those weeks and an appointment in 185.** Descriptive result. No interval was extracted.

- Prospective, participant-reported international cohort · 408 adults, 57 adolescents and 195 children from 49 countries. Most reported a physician-confirmed diagnosis of primary ciliary dyskinesia. · Respiratory symptoms and health care
- Index · Inborn disorder · Symptoms or reactivity · Airway
- Comparison — Weeks with increased symptoms and the care participants reported
- Denominator — 660 participants returned 17,853 weekly questionnaires
- Window — June 2020 to May 2022
- Limits — Consecutive weeks can belong to the same episode. Contact types may overlap. These are symptom-defined events during the pandemic.

[Schreck 2026](SOURCES.md#41561100) · LIVING-WITH-PCD · [PMID 41561100](https://pubmed.ncbi.nlm.nih.gov/41561100/)

Article and tables · Results, incidence and Table 4

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#pcd-care)

<a id="promise-samples"></a>
### promise-samples · Proportion providing sputum

**210/236 (89%) at baseline and 115/215 (53.5%) at month six. Thirty-two baseline providers produced no further samples.** Descriptive result. No interval was extracted.

- Prospective observational substudy · People with cystic fibrosis in the PROMISE microbiology substudy starting triple CFTR modulation, mean age 24.8 years · Airway samples
- Index · Inborn disorder · Clinical decision or exposure · Airway
- Comparison — Baseline versus later sputum availability
- Denominator — 236 participants in the microbiology study
- Window — First six months after treatment started
- Limits — Visit availability and the ability to provide sputum changed. Absence of a sample gives no test result.

[Nichols 2023](SOURCES.md#36976651) · NCT04038047 · [PMID 36976651](https://pubmed.ncbi.nlm.nih.gov/36976651/)

Article and tables · Results, sputum collection and reference to Supplemental Table 3

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Measurement index and dictionary terms](MEASURES.md#promise-samples)

<a id="measles-pairs"></a>
### measles-pairs · Fourfold antibody rise in donors with repeat measurements

**Seven of 11 versus none of seven showed a fourfold or greater rise in neutralizing activity.** P &lt; .02.

- Functional testing of stored serum linked to outbreak follow-up · School blood donors whose samples predated a measles outbreak · Serum
- Index · Community cohort · Antibody activity · Blood or serum
- Comparison — Two baseline neutralization bands used for paired testing
- Denominator — 18 donors in the two reported baseline bands for the paired analysis
- Window — Samples before and after the outbreak
- Limits — The two baseline bands for this paired comparison differ from the bands used for the clinical case analysis. A rise in activity alone does not establish clinical disease.

[Chen 1990](SOURCES.md#2230231) · MEASLES-DONORS · [PMID 2230231](https://pubmed.ncbi.nlm.nih.gov/2230231/)

Abstract · Abstract, paired neutralization results

> Catalog note · Donors supplied blood before the outbreak. The neutralization comparison, immune changes in paired samples and symptom history among noncases have different denominators.

Questions · [Antibody before and after illness](ATLAS.md#measles-paired)

[Measurement index and dictionary terms](MEASURES.md#measles-pairs)

<a id="measles-convalescent"></a>
### measles-convalescent · Neutralizing activity during convalescence

**All five cases with available convalescent serum showed at least a fourfold rise in neutralizing activity.** Descriptive result. No interval was extracted.

- Outbreak investigation with stored and convalescent samples · Healthcare workers at a Dutch hospital during a measles outbreak · Serum
- Index · Community cohort · Antibody activity · Blood or serum
- Comparison — Change in neutralizing activity among cases with paired testing
- Denominator — Five of eight cases with a convalescent sample
- Window — During illness and convalescence
- Limits — The rise followed the onset of illness. A large convalescent response cannot recover the antibody level immediately before exposure. Only five of the eight cases supplied this comparison.

[Hahné 2016](SOURCES.md#27923955) · NL-MEASLES-2014 · [PMID 27923955](https://pubmed.ncbi.nlm.nih.gov/27923955/)

Article result excerpt · Results, Table 1, convalescent specimens

> Catalog note · A workplace outbreak with small numbers of clinical cases and limited pre-illness specimens. The estimate of vaccine effectiveness has a very broad interval.

Questions · [Antibody before and after illness](ATLAS.md#measles-paired)

[Measurement index and dictionary terms](MEASURES.md#measles-convalescent)

<a id="ulcer-before"></a>
### ulcer-before · Baseline serum markers in people subsequently experiencing delayed healing

**Among participants who later developed ulcers, those with persistent wounds had higher baseline levels of several markers, including matrix metalloproteinase 9.** Descriptive result. No interval was extracted.

- Prospective cohort with blood measurements before ulcer development · People with diabetes followed from before foot ulceration · Serum linked to wound follow-up
- Index · Disease cohort · Soluble marker · Blood with paired assessment
- Comparison — Subsequent healing versus persistent ulceration
- Denominator — 104 followed. Of 30 who developed an ulcer, 16 healed in twelve weeks and 14 did not.
- Window — Mean follow-up 18.4 months. Healing assessed within twelve weeks after ulcer development.
- Limits — The comparison conditions on developing an ulcer. Baseline serum measurements cannot be treated as local wound measurements. Enrollment did not require an infected wound.

[Dinh 2012](SOURCES.md#22688339) · ULCER-PROSPECTIVE · [PMID 22688339](https://pubmed.ncbi.nlm.nih.gov/22688339/)

Article and tables · Results, development and healing of foot ulcers, Table 4 and Figure 2

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-before)

<a id="ulcer-activity"></a>
### ulcer-activity · Elevated combined protease activity

**29 of 153 valid wound measurements (19%) had elevated activity.** Descriptive result. No interval was extracted.

- Single-center prospective study of a wound activity assay · Patients with a range of acute and chronic wounds · Wound material
- Index · Mixed populations · Soluble marker · Skin
- Comparison — Distribution across wounds with an interpretable assay
- Denominator — 160 wounds in 143 people. The test yielded a valid result in 153 wounds.
- Window — At wound assessment
- Limits — Several wounds could come from one patient. The readout combines enzymes, and the series included different kinds of wounds. Elevated activity was also observed in wounds showing signs of healing.

[Lockmann 2018](SOURCES.md#29346149) · PROTEASE-SERIES · [PMID 29346149](https://pubmed.ncbi.nlm.nih.gov/29346149/)

Abstract · Abstract, Results, assay validity and wound subgroups

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

[Measurement index and dictionary terms](MEASURES.md#ulcer-activity)

<a id="prenatal-supply"></a>
### prenatal-supply · Relative abundance of myeloid progenitors

**At later developmental ages, myeloid progenitors were less represented in liver and more represented in bone marrow.** No interval extracted for this comparison.

- Cross-sectional integration of human developmental tissue collections · Prenatal human tissues spanning four to 17 weeks after conception · Liver, bone marrow and other tissues
- Index · Human tissue samples · Cell abundance · Multiple sites
- Comparison — Cell composition across developmental ages and organs
- Denominator — 25 donors in the single-cell collection, represented by 221 libraries. Availability differed by organ.
- Window — Four to 17 weeks after conception
- Limits — Different donors contributed at different ages. The shift in relative abundance does not track migration or output in one person.

[Suo 2022](SOURCES.md#35549310) · PMID-35549310 · [PMID 35549310](https://pubmed.ncbi.nlm.nih.gov/35549310/)

Article results and figures · Figures 1A and 2A and text on cellular composition across gestation

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply)

[Measurement index and dictionary terms](MEASURES.md#prenatal-supply)

<a id="femur-map"></a>
### femur-map · Position of progenitors within adult bone marrow

**Early stem and progenitor cells were concentrated near fat cells. Early myeloid development localized near arterial and bone-lining structures.** No interval extracted for this comparison.

- Single-cell expression analysis with spatial protein imaging · People aged 52–80 undergoing hip replacement · Marrow in the femoral head
- Index · Human tissue samples · Tissue structure · Bone marrow
- Comparison — Neighborhoods of early blood-forming cells and cells entering myeloid development
- Denominator — 16 people. Twelve contributed tissue for sequencing and 12 for imaging, with eight in both sets.
- Window — Tissue collected during surgery
- Limits — The two measurements share some donors. Spatial association alone cannot tell how often new cells enter blood or which neighbor supports development.

[Bandyopadhyay 2024](SOURCES.md#38714197) · PMID-38714197 · [PMID 38714197](https://pubmed.ncbi.nlm.nih.gov/38714197/)

Article result excerpt · Results, femoral head cohort and Figures 1 and 4–6

> Catalog note · The published results excerpt gives the overlap of the sequencing and imaging groups. The reference tissue analysis is distinct from the leukemia image application.

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply) · [Marrow release and circulating supply](ATLAS.md#marrow-release)

[Measurement index and dictionary terms](MEASURES.md#femur-map)

<a id="bowel-epithelium"></a>
### bowel-epithelium · Secretory and absorptive cells across intestinal regions

**The colon had a lower proportion of absorptive enterocytes and a higher proportion of goblet cells than the small intestine. Investigators did not identify Paneth cells in the colonic samples.** No interval extracted for this comparison.

- Spatial protein imaging across eight intestinal regions · Human small intestine and colon from organ donors · Small bowel and colon
- Index · Human tissue samples · Cell abundance · Intestine
- Comparison — Regional differences within epithelial and immune compartments
- Denominator — Eight donors in the expanded imaging comparison. A separate sample was used for initial method development.
- Window — Tissue collection at donation
- Limits — These are regional fractions within the sampled epithelium. They do not measure permeability, mucus transport or the fate of ingested material.

[Hickey 2023](SOURCES.md#37468586) · PMID-37468586 · [PMID 37468586](https://pubmed.ncbi.nlm.nih.gov/37468586/)

Article results and figures · Figure 1c and Extended Data Figure 1g

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

[Measurement index and dictionary terms](MEASURES.md#bowel-epithelium)

<a id="bowel-immune"></a>
### bowel-immune · CD8 T-cell and dendritic-cell fractions by region

**Within the immune compartment, the CD8 T-cell fraction was lower and the dendritic-cell fraction higher in colon than in small intestine.** No interval extracted for this comparison.

- Spatial protein imaging across eight intestinal regions · Human small intestine and colon from organ donors · Small bowel and colon
- Index · Human tissue samples · Cell abundance · Intestine
- Comparison — Regional differences within epithelial and immune compartments
- Denominator — Eight donors in the expanded imaging comparison. A separate sample was used for initial method development.
- Window — Tissue collection at donation
- Limits — Shares within an immune-cell denominator cannot be read as absolute cell counts. Epithelial fractions in the companion analysis use another denominator.

[Hickey 2023](SOURCES.md#37468586) · PMID-37468586 · [PMID 37468586](https://pubmed.ncbi.nlm.nih.gov/37468586/)

Article results and figures · Figure 1b and Extended Data Figure 1f

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes) · [Immune cells in the colon](ATLAS.md#gut-trafficking) · [Antigen display and recognition](ATLAS.md#antigen-display)

[Measurement index and dictionary terms](MEASURES.md#bowel-immune)

<a id="airway-cell-map"></a>
### airway-cell-map · Cellular composition of airway samples

**Of recovered cells, 89.1% were epithelial, 6.2% immune and 4.7% stromal. Immune cells formed seven annotated groups. Their distribution varied along the airway.** Pooled descriptive proportions. Several samples came from each donor.

- Single-cell survey of airway samples at multiple levels · Healthy living volunteers · Nasal and lower airway samples
- Index · Healthy volunteers · Cell abundance · Airway
- Comparison — Proportions among recovered cells and regional expression profiles
- Denominator — 10 nonsmoking volunteers, 77,969 recovered cells across 35 airway positions
- Window — Cross-sectional airway sampling
- Limits — The fractions describe this sample collection. They cannot estimate the share of each cell type in an entire lung or measure transport.

[Deprez 2020](SOURCES.md#32726565) · PMID-32726565 · [PMID 32726565](https://pubmed.ncbi.nlm.nih.gov/32726565/)

Article results and figures · Results, data collection and immune-cell annotation. Figure 1

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Ciliary transport](ATLAS.md#ciliary-transport)

[Measurement index and dictionary terms](MEASURES.md#airway-cell-map)

<a id="neonatal-plasma"></a>
### neonatal-plasma · Plasma cytokines over the first week

**At each later visit, circulating interferon-γ and CXCL10 were higher and IL-6 lower than at the first sample.** The paper reports significant differences. No contrast interval extracted.

- Paired neonatal blood samples at staggered visits · Newborns in the Gambian EPIC-002A cohort · Plasma
- Index · Community cohort · Soluble marker · Blood or serum
- Comparison — Each later sample compared with that infant’s first sample
- Denominator — 608 mother–infant pairs. Second samples at day one in 202, day three in 206 and day seven in 200.
- Window — Within 24 hours of birth and one later visit in the first week
- Limits — Each infant contributed to one later visit. These concentrations reflect many influences in the first week and do not isolate the response to an experimental probe.

[Smolen 2021](SOURCES.md#34597920) · NCT03246230 · [PMID 34597920](https://pubmed.ncbi.nlm.nih.gov/34597920/)

Article results and figures · Methods §2.1, Results §§3.4–3.5 and Figure 1C

> Catalog note · The article describes the Gambian cohort. The study registration also covers Papua New Guinea. The age range on the registration concerns enrollment.

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

[Measurement index and dictionary terms](MEASURES.md#neonatal-plasma)

<a id="dermal-depth"></a>
### dermal-depth · Position of dendritic cells and T cells by depth

**Dendritic cells were mainly between vessels near the epidermis and clustered around blood vessels deeper in the dermis. T cells surrounded blood vessels at both depths.** Descriptive result. No interval was extracted.

- Three-dimensional imaging of human dermis · Human skin obtained during breast surgery in adults aged 18–65 · Superficial and deep dermis
- Index · Human tissue samples · Tissue structure · Skin
- Comparison — Superficial versus deep regions of the dermis
- Denominator — Skin fields within donors. Figure 4 describes fewer than five separate donors without a precise count.
- Window — At surgical collection
- Limits — Position does not distinguish a cell that just arrived from one that has remained at a site.

[Wang 2014](SOURCES.md#24352044) · PMID-24352044 · [PMID 24352044](https://pubmed.ncbi.nlm.nih.gov/24352044/)

Article results and figures · Figure 4a–e and text on dermal blood vessels

Questions · [Local signals and cell arrival](ATLAS.md#local-signals) · [Persistence in skin](ATLAS.md#resident-cells)

[Measurement index and dictionary terms](MEASURES.md#dermal-depth)

<a id="tonsil-border"></a>
### tonsil-border · Follicular helper T-cell states in tonsil

**Investigators distinguished a state associated with the T-cell and B-cell border and another associated with the germinal center light zone. The latter expressed IL-21.** No interval extracted for this comparison.

- Human tonsil single-cell atlas · Children and adults undergoing tonsil surgery · Tonsillar follicles
- Index · Human tissue samples · Cell state or expression · Tonsil
- Comparison — CD4 cell states assigned to different regions of the follicle
- Denominator — 17 tonsils in the main single-cell RNA series. Six from children aged 3–5, eight from adults aged 19–35 and three from adults aged 56–65.
- Window — At surgery across three age groups
- Limits — Labels derived from expression and inferred progression cannot establish movement by one cell or functional help to a particular B cell. The series includes tonsils removed for clinical reasons.

[Massoni-Badosa 2024](SOURCES.md#38301653) · PMID-38301653 · [PMID 38301653](https://pubmed.ncbi.nlm.nih.gov/38301653/)

Article results and figures · Figures 1A and 2A–B, follicular helper T-cell states

Questions · [Organization of a follicle](ATLAS.md#follicular-contact) · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Measurement index and dictionary terms](MEASURES.md#tonsil-border)

<a id="thymus-lineages"></a>
### thymus-lineages · Distribution of immature CD4 and CD8 lineage cells

**Immature CD4 lineage cells were enriched in the medulla. The analysis placed most immature CD8 lineage cells in the cortex, with medullary enrichment more evident at a later stage.** No interval extracted for this comparison.

- Single-cell and spatial integration across developmental stages · Prenatal human thymus from 11–21 weeks after conception and pediatric tissue from birth to three years · Thymic cortex and medulla
- Index · Human tissue samples · Tissue structure · Thymus
- Comparison — Distribution of CD4 and CD8 lineage cells at corresponding developmental stages
- Denominator — 29 donors in the integrated cell reference. The separate spatial series included 12 prenatal and 16 pediatric tissue samples for spatial RNA and eight pediatric imaging samples.
- Window — Developmental series from prenatal tissue through early childhood
- Limits — The inferred shift in location uses staged cells and tissue snapshots. The study did not follow one thymocyte through development. Samples and donors cannot be summed.

[Yayon 2024](SOURCES.md#39567784) · PMID-39567784 · [PMID 39567784](https://pubmed.ncbi.nlm.nih.gov/39567784/)

Article results and figures · Figures 1b–c and 6d and Extended Data Figure 8b

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Measurement index and dictionary terms](MEASURES.md#thymus-lineages)

<a id="epidermal-contact"></a>
### epidermal-contact · Class II and CD86 expression by Langerhans cells

**A greater fraction of the Langerhans cells touching T cells showed high class II expression or CD86 positivity on the respective stains.** Paired comparison. Figure 3 marks P &lt; .001. No difference interval extracted.

- Microscopy of surgically removed human skin · Women aged 53–74 contributing breast skin to the older group · Epidermal cells in contact with each other
- Index · Human tissue samples · Cell state or expression · Skin
- Comparison — Langerhans cells touching a T cell versus those without visible contact in the same skin
- Denominator — 30 skin samples in the older group
- Window — At surgery
- Limits — A section can show markers and juxtaposition. It cannot establish whether antigen recognition occurred or what the T cell subsequently did.

[Oka 2025](SOURCES.md#39803386) · PMID-39803386 · [PMID 39803386](https://pubmed.ncbi.nlm.nih.gov/39803386/)

Article and tables · Table 1 and Figure 3b,d

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#epidermal-contact)

<a id="petite-coexposure"></a>
### petite-coexposure · Days with topical corticosteroid use

**Reported corticosteroid use was seven days in the pimecrolimus group versus 178 days in the corticosteroid group.** No contrast interval reported in the abstract.

- Open-label randomized treatment strategies · Infants with mild to moderate atopic dermatitis followed from enrollment in PETITE · Skin treatment histories
- Index · Immunomodulatory therapy · Clinical decision or exposure · Skin
- Comparison — Pimecrolimus strategy with rescue corticosteroids versus a topical corticosteroid strategy
- Denominator — 1,205 assigned to pimecrolimus and 1,213 to topical corticosteroids. Five-year completion was 836 and 874, respectively.
- Window — Five-year study
- Limits — Rescue treatment was allowed. Attribution to a single active ingredient is limited, especially in analyses of recurrent flares.

[Sigurgeirsson 2015](SOURCES.md#25802354) · NCT00120523 · [PMID 25802354](https://pubmed.ncbi.nlm.nih.gov/25802354/)

Abstract · Abstract, Methods and Results

> Catalog note · Primary report for the same trial as the posted registry results. Its overall safety summary covers more events than the individual registry rows.

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

[Measurement index and dictionary terms](MEASURES.md#petite-coexposure)

<a id="thymus-epithelium"></a>
### thymus-epithelium · Distribution of epithelial states in cortex and medulla

**The investigators distinguished three cortical epithelial states, one detected only in pediatric samples. The medulla included both AIRE-expressing and other epithelial populations.** No interval extracted for this comparison.

- Single-cell and spatial integration across developmental stages · Prenatal human thymus from 11–21 weeks after conception and pediatric tissue from birth to three years · Thymic cortex and medulla
- Index · Human tissue samples · Cell state or expression · Thymus
- Comparison — Distribution of CD4 and CD8 lineage cells at corresponding developmental stages
- Denominator — 29 donors in the integrated cell reference. The separate spatial series included 12 prenatal and 16 pediatric tissue samples for spatial RNA and eight pediatric imaging samples.
- Window — Developmental series from prenatal tissue through early childhood
- Limits — Failure to detect a cell state in this prenatal series cannot establish when the state first appears. Neither a state nor its position specifies the fate of a neighboring thymocyte.

[Yayon 2024](SOURCES.md#39567784) · PMID-39567784 · [PMID 39567784](https://pubmed.ncbi.nlm.nih.gov/39567784/)

Article results and figures · Figure 4a–f, cortical and medullary epithelial states

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection) · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

[Measurement index and dictionary terms](MEASURES.md#thymus-epithelium)

<a id="spleen-switch"></a>
### spleen-switch · Marginal zone and class-switched B cells during development

**A marginal zone population was detectable in the youngest group, aged two to 24 months. Class-switched subsets were scarce before age two and became more frequent between ages two and four.** No interval extracted for this comparison.

- Cross-sectional comparison of splenic B-cell populations · Individuals from birth through age 89 contributing spleen or blood specimens · Splenic marginal zone and other B-cell populations
- Index · Human tissue samples · Cell abundance · Spleen
- Comparison — Relative abundance by age and B-cell category
- Denominator — 141 individuals in the composition series. Figure 1F covers 104 spleen samples. Eight infants or young children contributed the early marginal zone comparison.
- Window — From infancy through late adulthood
- Limits — A cross-sectional comparison of recovered cells cannot specify when an individual child acquires a given function. The population definitions rely on surface markers.

[Kibler 2021](SOURCES.md#33538775) · PMID-33538775 · [PMID 33538775](https://pubmed.ncbi.nlm.nih.gov/33538775/)

Article results and figures · Results, Figure 1F and Supplementary Figure 1C–D

Questions · [Class switching and selection](ATLAS.md#switch-selection) · [Size and function of the spleen](ATLAS.md#infant-spleen)

[Measurement index and dictionary terms](MEASURES.md#spleen-switch)

<a id="macrophage-sites"></a>
### macrophage-sites · Macrophage IgG receptor profile by organ

**Across the tested tissues, resident macrophages showed more CD16 staining than the blood-derived macrophage preparations.** No interval extracted for this comparison.

- Cross-tissue comparison of receptor staining · Human organ donors and donors of blood-derived monocytes · Splenic red pulp, bone marrow, liver, lung and monocyte-derived macrophages
- Index · Human tissue samples · Cell state or expression · Multiple sites
- Comparison — Tissue macrophages versus macrophages derived from circulating monocytes
- Denominator — Receptor series with 83 red pulp, 14 marrow, five liver and five lung preparations. Blood-derived groups ranged from nine to 39 by marker and group.
- Window — Tissue sampling compared with ex vivo differentiation
- Limits — Receptor abundance alone cannot establish ingestion or clearance. Sample numbers differ by tissue and marker. Tissue and culture conditions vary together.

[Bruggeman 2019](SOURCES.md#31613876) · PMID-31613876 · [PMID 31613876](https://pubmed.ncbi.nlm.nih.gov/31613876/)

Article and tables · Figure 4D, Tables 1–2 and text on receptor expression

Questions · [Immune complex handling](ATLAS.md#complex-clearance) · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Measurement index and dictionary terms](MEASURES.md#macrophage-sites)

<a id="liver-signal"></a>
### liver-signal · Hepatic IgG receptor staining outside macrophages

**Strong staining for an inhibitory IgG receptor was visible in cells distinct from Kupffer cells in the liver sections.** Descriptive result. No interval was extracted.

- Cross-tissue comparison of receptor staining · Human organ donors and donors of blood-derived monocytes · Liver sections
- Index · Human tissue samples · Cell state or expression · Liver
- Comparison — Kupffer cells and neighboring cells in sections
- Denominator — Sections from two liver donors
- Window — At tissue collection
- Limits — The sections identify another source of signal. They do not assign an organ-wide rate of immune complex clearance or a unique role to a cell type.

[Bruggeman 2019](SOURCES.md#31613876) · PMID-31613876 · [PMID 31613876](https://pubmed.ncbi.nlm.nih.gov/31613876/)

Article and tables · Figure 2 and description of hepatic staining

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

[Measurement index and dictionary terms](MEASURES.md#liver-signal)

<a id="decidua-pairs"></a>
### decidua-pairs · Protein profiles of blood and decidual innate lymphoid cells

**Although many markers occurred in both compartments, the combined profiles largely separated by site. CD16 was more prominent among the blood profiles.** No interval extracted for this comparison.

- Within-person comparison by multidimensional protein measurements · First-trimester pregnancies with matched decidual and peripheral blood samples · Maternal blood and decidua
- Index · Human tissue samples · Cell state or expression · Blood with paired assessment
- Comparison — Innate lymphoid populations in tissue versus blood in the same pregnancy
- Denominator — Six matched comparisons for the tissue map in Figure 1
- Window — First trimester
- Limits — Separation on an expression map describes a group of markers. It does not measure target cell damage or the course of pregnancy.

[Huhn 2020](SOURCES.md#31959757) · PMID-31959757 · [PMID 31959757](https://pubmed.ncbi.nlm.nih.gov/31959757/)

Article results and figures · Figure 1b–d, matched tissue and blood profiles

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#decidua-pairs)

<a id="decidua-share"></a>
### decidua-share · Natural killer cells as a share of local leukocytes

**The median NK-cell fraction was 66% early in pregnancy and 24% and 30% in the two decidual regions at term. It was 8% in blood from other donors.** Reported ranges in the same order were 36–84%, 12–65%, 10–49% and 3–15%.

- Cross-sectional comparison across tissue, gestational stage and separate blood controls · First-trimester and term decidual samples, with blood samples from separate nonpregnant donors · Two decidual regions at term, early decidua and peripheral blood
- Index · Human tissue samples · Cell abundance · Decidua
- Comparison — First trimester versus the two regions at term and blood from other donors
- Denominator — Figure 1 reports 12–18 biological samples per group
- Window — First trimester and term in different pregnancies
- Limits — The blood donors were not pregnant. The comparison cannot separate pregnancy from sampling site and does not track changes in an individual pregnancy.

[de Mendonça Vieira 2020](SOURCES.md#32376646) · PMID-32376646 · [PMID 32376646](https://pubmed.ncbi.nlm.nih.gov/32376646/)

Article results and figures · Figure 1B–C and Results on NK-cell frequencies

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#decidua-share)

<a id="decidua-granules"></a>
### decidua-granules · Detection of stored cytotoxic proteins in NK cells

**Almost all NK cells in all groups stained for perforin, granzyme B and granulysin. Staining intensity for perforin and granzyme B was higher in blood cells than in the three decidual groups.** No interval extracted for this comparison.

- Cross-sectional comparison across tissue, gestational stage and separate blood controls · First-trimester and term decidual samples, with blood samples from separate nonpregnant donors · Two decidual regions at term, early decidua and peripheral blood
- Index · Human tissue samples · Cell state or expression · Decidua
- Comparison — First trimester versus the two regions at term and blood from other donors
- Denominator — Figure 2 reports 11–16 biological samples per group.
- Window — First trimester and term in different pregnancies
- Limits — The percentage positive and the intensity of a marker answer different questions. Neither measures the release of stored material.

[de Mendonça Vieira 2020](SOURCES.md#32376646) · PMID-32376646 · [PMID 32376646](https://pubmed.ncbi.nlm.nih.gov/32376646/)

Article results and figures · Figure 2A–C

Questions · [Delivery and target loss](ATLAS.md#granule-release)

[Measurement index and dictionary terms](MEASURES.md#decidua-granules)

<a id="plasma-geography"></a>
### plasma-geography · Distribution of antibody-secreting cell populations

**A plasmablast group with a proliferation marker appeared in spleen, liver, marrow and blood. A plasma-cell population was enriched in jejunum and liver.** No interval extracted for this comparison.

- Cross-organ single-cell reference study · Deceased human organ donors with multiple tissues available · Blood, marrow, gut, liver and other tissues
- Index · Human tissue samples · Cell state or expression · Multiple sites
- Comparison — Plasmablast and plasma-cell profiles across sampling sites
- Denominator — 12 donors across 16 tissues. The investigators retained 329,762 immune cells among 357,211 cells. Not every tissue was available for everyone.
- Window — Organ donation
- Limits — Transcriptional profiles and distribution do not establish how long a particular cell persists or which antibodies it secretes.

[Domínguez Conde 2022](SOURCES.md#35549406) · PMID-35549406 · [PMID 35549406](https://pubmed.ncbi.nlm.nih.gov/35549406/)

Article results and figures · Figures 1A–B and 3B–D, B-cell populations

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Measurement index and dictionary terms](MEASURES.md#plasma-geography)

<a id="infant-memory-sites"></a>
### infant-memory-sites · Memory T-cell fractions across early-life tissues

**In the younger group, memory T cells exceeded 20% only in lung, jejunum and ileum in the reported site comparison. The main memory phenotype there was effector memory.** The authors report lower frequencies in blood, spleen, nodes and colon (P &lt; .05). No contrast interval extracted.

- Cross-sectional age and tissue comparison · Pediatric and older organ donors with several tissues available · Lungs, bowel, blood and lymphoid tissues
- Index · Human tissue samples · Cell abundance · Multiple sites
- Comparison — Frequency of memory populations by tissue in the first two years versus later ages
- Denominator — 15 donors aged 0–2 and nine aged 15–25 in the memory subset comparison. Other analyses use other subsets.
- Window — At tissue donation
- Limits — The proportions refer to sampled T-cell populations. This comparison does not identify the encounters that gave rise to a memory phenotype.

[Thome 2016](SOURCES.md#26657141) · PMID-26657141 · [PMID 26657141](https://pubmed.ncbi.nlm.nih.gov/26657141/)

Article results and figures · Figure 1a–b and Results on early memory

> Catalog note · The pediatric tissue studies by Thome, Connors and Gray use related organ donation programs. Donor overlap has not been resolved. Preserve the denominators for each analysis.

Questions · [From effector to memory state](ATLAS.md#effector-memory) · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

[Measurement index and dictionary terms](MEASURES.md#infant-memory-sites)

<a id="infant-treg-sites"></a>
### infant-treg-sites · Marker-defined regulatory cells as a fraction of CD4 cells

**The text gives frequencies across sites of 10–30% in infant tissues and 2–5% in adult tissues.** Ranges across sites. Figure 3c displays means and standard errors.

- Cross-sectional age and tissue comparison · Pediatric and older organ donors with several tissues available · Lungs, bowel, blood and lymphoid tissues
- Index · Human tissue samples · Cell abundance · Multiple sites
- Comparison — Marker-defined CD4 fractions across ages and tissues
- Denominator — 13 pediatric and 24 adult donors for the marker comparison
- Window — At tissue donation
- Limits — The proportion depends on the combination of markers and the CD4 denominator. A tissue with a larger share need not have more cells in absolute terms.

[Thome 2016](SOURCES.md#26657141) · PMID-26657141 · [PMID 26657141](https://pubmed.ncbi.nlm.nih.gov/26657141/)

Article results and figures · Figure 3b–c and text on regulatory-cell distribution

> Catalog note · The pediatric tissue studies by Thome, Connors and Gray use related organ donation programs. Donor overlap has not been resolved. Preserve the denominators for each analysis.

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Measurement index and dictionary terms](MEASURES.md#infant-treg-sites)

<a id="childhood-memory"></a>
### childhood-memory · Anatomic distribution of T-cell memory in childhood

**Memory cells were enriched in lung and intestine in infancy. The age-related increase was earlier at mucosal sites than in blood or lymphoid tissues. Features associated with tissue residence became more evident later in childhood.** Descriptive age and tissue comparison. No common contrast interval extracted.

- Tissue and age series with cellular and gene expression measurements · Pediatric tissue donors and participants from birth to age ten · Intestine, lungs, lymphoid sites and blood
- Index · Human tissue samples · Cell abundance · Multiple sites
- Comparison — Memory T-cell representation in mucosal sites versus blood and lymphoid organs
- Denominator — 68 pediatric organ donors including 30 under two years. Another 28 children provided outpatient blood samples, including 12 under two.
- Window — Infancy and childhood across donors
- Limits — The study includes 96 children. Tissue availability varies, and the additional blood donors supplied no matched tissue. These are age comparisons across children. They cannot establish vaccine-specific recall.

[Connors 2023](SOURCES.md#37421943) · PMID-37421943 · [PMID 37421943](https://pubmed.ncbi.nlm.nih.gov/37421943/)

Article result excerpt · Results, cohort composition, Figure 1A and tissue comparisons

> Catalog note · The pediatric tissue studies by Thome, Connors and Gray use related organ donation programs. Donor overlap has not been resolved. Preserve the denominators for each analysis.

Questions · [From effector to memory state](ATLAS.md#effector-memory) · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

[Measurement index and dictionary terms](MEASURES.md#childhood-memory)

<a id="childhood-lineage"></a>
### childhood-lineage · Gamma delta T-cell frequency by childhood age and site

**Jejunal frequencies fell in early childhood. Higher frequencies persisted in spleen and lung through age 12, while blood frequencies rose across childhood.** No interval extracted for this comparison.

- Age-stratified tissue profiling · Organ donors in the United States and additional blood donors · Blood, spleen, lung, jejunum and lymph nodes
- Index · Human tissue samples · Cell abundance · Multiple sites
- Comparison — Tissue-specific patterns in the proportion of gamma delta T cells
- Denominator — 124 organ donors (70 children and 54 adults) and 52 additional blood samples. Tissue availability varied by participant.
- Window — Children aged 0–12 and adults aged 20–81
- Limits — This compares age groups. The receptor-defined lineage is distinct from the memory phenotype used in the other tissue surveys.

[Gray 2024](SOURCES.md#38848342) · PMID-38848342 · [PMID 38848342](https://pubmed.ncbi.nlm.nih.gov/38848342/)

Article results and figures · Figure 1A–C, tissue distribution through childhood

> Catalog note · The pediatric tissue studies by Thome, Connors and Gray use related organ donation programs. Donor overlap has not been resolved. Preserve the denominators for each analysis.

Questions · [From effector to memory state](ATLAS.md#effector-memory) · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

[Measurement index and dictionary terms](MEASURES.md#childhood-lineage)
