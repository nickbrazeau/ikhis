# What became of the earlier proposals

The first pilot proposed 39 connections and the supplement added three questions. They are preserved below with 87 component judgments. Splitting a proposal changes the number of decisions, never the number of independent studies. P01c is the added assay comparison in the fixed set.

[All parent decisions](proposals.csv) · [Component records](components.csv) · [Independent review](../inputs/secondary-reader.tsv) · [Review scope](../inputs/secondary-reader-note.md)

## Previous support judgments

The former rating combined different types of support. The new columns distinguish the study design from what the comparison can explain. A linked component can be retrospective, selected, clinically measured or inconclusive. None of these labels is a causal score.

| Proposal | Previous kind | Designs now | Primary ID |
| --- | --- | --- | --- |
| P01.1 | L4r | group | P01a |
| P01.4 | L4r | separate | — |
| P01.5 | L3 | linked | — |
| P03.1 | L1 | separate | P03a |
| P04.1 | L2 | group | P04a |
| P04.6 | L2 | group + linked | — |
| P04.7 | L3 | linked | P04c |
| P05.1 | L4r | unpaired | P05b |
| P05.2 | L4r | linked + unpaired | — |
| P05.6 | L3 | linked | P05c |
| P05.8 | L1 | separate | — |

## Independent repeat reading

Exact agreement on the set of design codes for each parent was 36/42 before reconciliation. This exercise used shared source extracts stripped of ratings. The reviewer could inspect original reports. It measures repeatability of classification under shared inputs. The original 85 component readings are preserved. Two linked analyses were recovered in [V212-001 Tables 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7336559/).

| ID | Lead | Reader | Disposition |
| --- | --- | --- | --- |
| P01.4 | separate | group separate | The registry name is shared. The published pretreatment and on-treatment count strata by age and the cyclic infection cohort do not establish corresponding analytic groups. The French series is distinct either way. |
| P01.6 | unpaired | linked | Reader 2 counted co-occurrence in individual records. A normal-versus-low count comparison was not reported. Keep the descriptive exceptions visible without inferring an association or temporal order. |
| P03.6 | separate unpaired | separate | The individual drug has an external clinical comparison. A class-wide response contrast is unavailable. Recording both prevents an inference about the entire class. |
| P04.6 | group | group linked | The original pointers identified only arm averages. The additional reference P04-H6 supplies case-stratified fold rises for each assay in the same trial. Add them as selected analyses, retaining the two arm summaries. |
| P04.8 | separate | context | Both age and transplant populations are named in this comparison. Classify the cross-trial comparison as separate and treat it as contextual for attribution. It cannot establish a contradiction. |
| P06.3 | context | context unpaired | Apply the context rule before considering measurement availability. The bacterial score and risk-factor datasets are outside hospitalized influenza. The clinical cohort also lacks this predictor. |

## Component decisions

The records column links back to the [observation inventory](inventory.csv). A pointer for a gap identifies the material inspected. A gap does not establish absence from the literature.

### P01.1 · Blood neutrophil count on filgrastim against observation

Infection-related events per month (5 treated vs 4 observed months) · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Blood count in initial randomization → Monthly composite | group | The median count increased and the median composite fell. Windows differ and fever could qualify without confirmed infection. Keep crossover observations out. | P01-H2 P01-P1 |
| Overall count by assigned arm → Composite by diagnosis | group | The diagnosis strata belong to the same trial. Counts here are the overall arm values. There is no individual or precise subgroup interaction estimate. | P01-H2 P01-P2 |

### P01.2 · Count response over months 6 to 18, combined with dose at month 6

Sepsis death · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Count and dose at two times → Sepsis death | linked · unclear · unclear | The updated SCNIR report relates joint categories to long-term outcomes. An earlier landmark rule cannot automatically be applied to this analysis. | P01-P6 |

**Flagged question** · Did the blood measurement come before the risk period? Could requiring treatment through month 18 exclude early deaths?

The older analysis begins at 18 months. The updated subgroup analysis lacks an explicit start. Early deaths could be selected out. Confirm updated entry, dose boundary and event counts by subgroup.

### P01.3 · Blood neutrophil count on filgrastim against observation

Upper respiratory tract infection; urinary tract infection · Earlier finding **against**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Assigned-arm count → Upper respiratory event | group | The adverse-event direction differs from the broad composite. A thresholded listing without a contrast interval or exposure denominators cannot establish conflict. | P01-H2 P01-P3 |
| Assigned-arm count → Urinary event | group | Only the direction of this listing was recovered. Contact and observation time differ. Do not add these events to the composite. | P01-H2 P01-P3 |

**Flagged question** · Do adverse-event listings without counts or a clear comparison justify evidence against the proposed link?

Both listed terms run in a different direction from the composite. Without denominators and a comparable endpoint neither establishes a conflict. Obtain arm-specific adverse-event denominators and exposure windows.

### P01.4 · Count on long-term G-CSF (group medians, not analysed per person)

Severe infection in cyclic neutropenia; septic death · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Counts by age and condition in SCNIR → Severe infection in the cyclic series | separate | The two registry reports do not identify corresponding analytic groups. Treatment at the event differs from the age-stratified count summary. | P01-H5 P01-P5 |
| SCNIR count summaries → Deaths attributed to sepsis in France | separate | The mortality series comes from another registry. Treatment status at death cannot link counts to deaths. | P01-H5 P01-P8 |

### P01.5 · ANC below 0.2 × 10^9/L at diagnosis

Severe bacterial infection in adults; infection in ELANE-related neutropenia · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Low count at adult diagnosis → Severe bacterial infection | linked · before · unclear | A predictor is reported before follow-up. The abstract does not resolve the risk set or the coding of 0.76. Do not assign a direction. | P01-P10 |
| Profound neutropenia in ELANE-related disease → Infection in natural history | linked · unclear · unclear | A risk factor is named. Baseline sampling relative to all recurrent events and the effect size are unavailable. This is a different population from the adults. | P01-P4 |

**Flagged question** · How was the reported odds ratio coded? The authors’ interpretation cannot be checked from the printed estimate alone.

The adult report calls low counts predictive. The printed 0.76 lacks sufficient coding detail to assign its direction. The separate ELANE statement supplies no estimate. Inspect the adult model, figure and time origin with a clinician.

### P01.6 · Normal ANC

Periodontal disease · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Reported normal counts → Periodontal disease | unpaired | Three affected relatives are described despite normal counts. No count contrast or pretreatment disease timing is given. | P01-P11 |
| Single count at examination → Periodontitis or tooth loss | unpaired | Values and diagnoses coexist in a table. The reported comparison is by genotype. Only one of five with periodontitis had an in-range count at examination. | P01-P9 |

**Flagged question** · Does the cited family actually show an intervention effect on periodontal disease?

No intervention effect is established. Several relatives had disease despite reported normal counts. In the Swedish examination only one of five with periodontitis had a count in range. Check overlap, prior disease and longitudinal counts.

### P01.7 · Count achieved by each trial participant

Fever and infection-related events · Earlier finding **not reported**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Individual achieved count → Later fever | gap | The trial provides marginal results. No person-level temporal analysis was located. | P01-H2 P01-P1 |
| Individual achieved count → Later composite | gap | The per-arm reports do not supply the requested joint analysis. | P01-H2 P01-P1 |

**Flagged question** · Was a person-level analysis published? The primary tables report group results and a later account describes an association.

A later registry article summarizes a relationship. The primary trial tables give randomized arm summaries. No individual temporal estimate was recovered. Seek a patient-level analysis with counts preceding the event.

### P01.8 · Count as mediator of the treatment effect

Any infection outcome · Earlier finding **not tested**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Effect through count alone → Infection outcome | gap | No indirect effect or intervention isolating this pathway was located in the reviewed material. | P01-H2 P01-P1 |

### P02.1 · Mayo activity category before vedolizumab

Later positive C. difficile test, mostly without symptoms · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Mayo category before treatment → Subsequent positivity in ulcerative colitis | linked · before · selected | Early discontinuers were excluded. Eighteen of 23 positives lacked symptoms. A pooled odds ratio mixing disease scores is inapplicable to this contrast. | P02-P10 |

**Flagged question** · Do exclusions after treatment began compromise the population at risk? The adjusted comparison includes more than one diagnosis.

Yes. Excluding early discontinuations can distort the comparison. The UC-only tabulation concerns mostly asymptomatic positivity. Confirm the exclusion window and keep pooled disease adjustment separate.

### P02.2 · Histologic remission and endoscopic improvement at week 52, by arm

Serious C. difficile adverse events · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Week 52 histology → Serious C. difficile infection term | group | The randomized trial reports one affected person versus zero by this code. The safety window overlaps the biopsy window. | P02-H2 P02-P3 |
| Week 52 histology → Serious C. difficile colitis term | group | This second preferred term may represent the same person. Do not sum it with the infection term. | P02-H2 P02-P3 |
| Week 52 endoscopy → Serious C. difficile infection term | group | Endoscopy is distinct from histology and the event could precede the endoscopy. | P02-H3 P02-P3 |
| Week 52 endoscopy → Serious C. difficile colitis term | group | The common arms support group reporting only. Independence from the other code is unknown. | P02-H3 P02-P3 |

### P02.3 · Histologic remission and endoscopic improvement at week 52, by arm

Infection of any kind · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Histologic remission → Any infection rate | group | Events per patient-year cover a much broader outcome than the two registry terms. | P02-H2 P02-P4 |
| Endoscopic improvement → Any infection rate | group | Treatment arm averages cannot identify risk conditional on endoscopic improvement. | P02-H3 P02-P4 |
| Histologic remission → Serious infection rate | group | Use the reported overall rate. The registry lists separate terms without establishing unique people across terms. | P02-H2 P02-P4 P02-P3 |
| Endoscopic improvement → Serious infection rate | group | The pooled endpoint is broader than the coded events and cannot be reconstructed by summing them. | P02-H3 P02-P4 P02-P3 |

### P02.4 · Histologic remission by arm in VARSITY

C. difficile infection in cohorts comparing vedolizumab with anti-TNF therapy · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| VARSITY histology → Clinical C. difficile infection in Huang | separate | The cohort compares different treatment groups. Its adjusted interval permits differences in either direction. | P02-H2 P02-P1 |
| VARSITY histology → Clinical infection in Boston | separate | Weighting the clinical comparison does not create a shared biopsy cohort. The unweighted and weighted estimates answer different questions. | P02-H2 P02-P5 |
| VARSITY histology → Clinical infection in Shengjing | separate | The cohort compares infliximab with vedolizumab. Use the infection subset and keep test positivity separate. | P02-H2 P02-P8 |
| VARSITY histology → C. difficile in Swedish registers | separate | The clinical counts concern exposure episodes in another population. Only a few events are identified. | P02-H2 P02-P9 |

### P02.5 · Baseline Mayo score

Later serious infection of any kind · Earlier finding **against**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Baseline Mayo score → Subsequent serious infection | linked · before · complete | An evaluable at-risk safety cohort supports a clinical association estimate. Its interval includes the null and the score precedes therapy. | P02-P12 |

**Flagged question** · Does an interval spanning no association justify the “against” rating? Check the score unit and range.

The adjusted interval includes one. Table 1 names partial Mayo and Table 6 says Mayo without stating an increment. A per-point interpretation is unverified. Confirm the modeled scale and the eligible score range.

### P02.6 · Response to an oral vaccine; naive B cells in mucosa

Clostridial infections vs placebo; gastrointestinal serious infection vs anti-TNF · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Oral vaccine response in healthy adults → Clostridial infections in GEMINI | separate | Trial volunteers differ from the clinical population. A zero placebo count has a nonzero upper confidence limit. | P02-H4 P02-P7 |
| Oral vaccine response in healthy adults → Serious gastrointestinal infection in claims | separate | The response experiment and clinical contrast have different populations and controls. The outcome is broad. | P02-H4 P02-P6 |
| Mucosal naive B cells in a clinical cohort → Clostridial infections in GEMINI | separate | No corresponding biopsy groups were verified. The outcome category extends beyond a single diagnosis. | P02-H7 P02-P7 |
| Mucosal naive B cells in a clinical cohort → Serious gastrointestinal infection in claims | separate | The cohorts are distinct. Clinical treatment selection and ascertainment may contribute. | P02-H7 P02-P6 |

### P02.7 · Histology at week 14, or faecal calprotectin after induction, per participant

Later C. difficile infection or positive test · Earlier finding **not reported**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Week 14 individual histology → Later C. difficile infection | gap | No analysis combining each biopsy with subsequent infection was located in the trial results. | P02-H1 P02-P3 |
| Individual post-induction calprotectin → Later positive test or clinical infection | gap | The safety report concerns a broader predictor analysis. No matching individual analysis for either requested endpoint was located. | P02-P7 |

### P02.8 · Intestinal inflammation, changed on its own

C. difficile infection · Earlier finding **not tested**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Selective change in inflammation → C. difficile infection | gap | A drug that changes several functions does not isolate the proposed pathway. No qualifying estimate was located. | P02-H2 P02-P3 |

### P03.1 · Basal TEWL, lesional skin, difference from placebo

Adjudicated non-herpetic skin infection · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Lesional basal water loss → Adult adjudicated non-herpetic skin infection | separate | The water-loss trial is outside the adult pool. Count people with an event per exposure time, and exclude the trial lacking adjudication from that endpoint. | P03-H1 P03-P3 |
| Lesional basal water loss → Paediatric adjudicated non-herpetic skin infection | separate | Different studies and ages. A separate paediatric estimate cannot replicate an individual association. | P03-H1 P03-P7 |

**Flagged question** · How much support should a nominal water-loss finding give a clinical result from other trials?

The secondary water-loss comparison is nominal across several visits. The independent pooled endpoint can describe events but cannot estimate the individual relation. Check endpoint-specific exposure time, missing visits and multiplicity.

### P03.2 · Basal TEWL, lesional skin

Furuncle, adverse-event listing, same trial · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Lesional water loss → Furuncle adverse event | group | Corresponding assignment groups have different analysis sets. Two people in one arm, none in the other, with open-label follow-up included. | P03-H1 P03-P8 |

### P03.3 · Early change in lesional TEWL

Later skin infection in the same people · Earlier finding **not reported**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Early change in water loss → Later skin infection | gap | The reports lack a participant-level prediction analysis. The adverse-event listing has insufficient sequence information. | P03-H1 P03-P8 |

### P03.4 · Barrier gene expression in lesional biopsies (proxy)

Infected dermatitis and folliculitis, adverse-event listing, same trial · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Lesional expression proxy → Infected dermatitis | group | The small trial reports a broad transcriptional change and two affected people in one arm. Expression is an indirect barrier measure. | P03-H5 P03-P18 |
| Lesional expression proxy → Folliculitis | group | Two people in the other arm had this term. Different conditions and sparse observations preclude a contradiction. | P03-H5 P03-P18 |

### P03.5 · Basal TEWL and tape-strip TEWL, non-lesional skin

Adjudicated non-herpetic skin infection · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Non-lesional basal water loss → Adult adjudicated infection | separate | Different trials. A resting non-lesional measurement cannot substitute for a lesional one. | P03-H2 P03-P3 |
| Non-lesional water loss after tape stripping → Adult adjudicated infection | separate | The reported contrast is treatment allocation in the small trial. The post-strip measure differs in scale and setting. | P03-H3 P03-P3 |

### P03.6 · Fall in non-lesional TEWL, abrocitinib vs dupilumab

Skin infection, JAK inhibitors vs dupilumab · Earlier finding **against**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Non-lesional water loss by individual drug → Registry skin infection with abrocitinib vs dupilumab | separate | The clinical estimate is unadjusted in the recovered text, includes herpes and comes from routine care. The clinical study lacks the response measure. | P03-H9 P03-P11 |
| Proposed JAK class response → Skin infection across drugs | unpaired | The experimental contrast tested one JAK inhibitor. The registry supplies individual drug estimates. There is no corresponding class response estimate. | P03-H9 P03-P11 |

**Flagged question** · Are the clinical definitions comparable? One estimate is unadjusted and includes herpes infections.

The registry includes herpes and uses clinical treatment choice. The extracted abrocitinib hazard ratio is unadjusted. It cannot establish contradiction with a physiological measure in another trial. Inspect adjusted individual-drug estimates and case definitions.

### P03.7 · TEWL as mediator of the drug effect

Skin infection · Earlier finding **not tested**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Effect through water loss alone → Skin infection | gap | The selected trials do not estimate the requested indirect effect. | P03-H1 P03-P3 |

### P04.1 · gE-specific CD4[2+] T-cell response and anti-gE concentration, 1 month after dose 2

First confirmed zoster · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Month 2 anti-gE concentration → First confirmed zoster | group | Use visit-specific denominators for concentrations and the modified vaccinated cohort for incidence. The arm summaries have different analysis populations. | P04-H1 P04-P1 |
| Month 2 gE-specific CD4 response → First confirmed zoster | group | A smaller cellular subset shares trial arms. A response proportion is distinct from an antibody concentration. | P04-H2 P04-P1 |

### P04.2 · VZV antibody titre by gpELISA, log scale, time-varying

Confirmed zoster · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Time-varying gpELISA titre → Subsequent confirmed zoster | linked · before · selected | The overall coefficient is imprecise in a selected set. A treatment interaction cannot replace the overall coefficient. No identified indirect effect. | P04-H6 |

### P04.3 · Anti-gE concentration 1 month after dose 2, sampled in all participants

Later confirmed zoster · Earlier finding **not reported**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Month 2 anti-gE across trial participants → Later confirmed zoster | gap | The published cohort accounting cannot establish a full-cohort marker analysis. No such estimate was located. | P04-H3 |

### P04.4 · Humoral vaccine response (4-fold rise in anti-gE), by underlying disease

First confirmed zoster · Earlier finding **against**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Humoral response in B-cell lymphoma → Zoster by arm in B-cell lymphoma | group | Lower response alongside apparent protection does not measure the individual association. The underlying-disease analysis is post hoc. | P04-H4 P04-P7 |
| Humoral response in myeloma → Zoster by arm in myeloma | group | Arm and subgroup rates come from the same study. They cannot identify the pathway. Other smaller disease strata remain descriptive in the source rows. | P04-H4 P04-P7 |

### P04.5 · Interferon-γ ELISPOT count about 28 days after the last dose

Later confirmed zoster · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Post-vaccination ELISPOT count → Later zoster by case status | linked · before · selected | Case and noncase means are reported for eligible participants. Their marginal intervals cannot give an interval for the difference. The transplant cellular model lacks an estimate. | P04-H6 |

**Flagged question** · Did every qualifying zoster case occur after the blood test? Individual case dates are unclear.

The per-protocol definition excludes zoster before sampling. The case-stratified estimates remain selected on completion and availability. Individual dates were unavailable. Check same-day ordering, assay losses and eligible cases.

### P04.6 · ELISPOT count and gpELISA titre, fold rise from before dose 1

Confirmed zoster · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| ELISPOT fold rise → Confirmed zoster in V212-001 | group | A subset of cellular assays was invalid. Keep this marginal comparison separate from the later-case analysis. | P04-H5 P04-P9 |
| gpELISA fold rise → Confirmed zoster in V212-001 | group | The arm-level fold-rise contrast differs from the per-person log titre model. Both concern one vaccine trial. | P04-H5 P04-P9 |
| ELISPOT fold rise by later case status → Confirmed zoster in V212-001 | linked · before · selected | Table 4, day 28. Vaccinated cases vs noncases had geometric mean fold rises 1.34 vs 3.19 (9 vs 89). Placebo 0.22 vs 0.61 (18 vs 96). The 90% intervals describe individual groups. The response model is exploratory. | P04-H6 |
| gpELISA fold rise by later case status → Confirmed zoster in V212-001 | linked · before · selected | Table 3, day 28. Vaccinated cases vs noncases had geometric mean fold rises 1.62 vs 2.15 (4 vs 97). Placebo 0.71 vs 1.02 (14 vs 92). The marginal 90% intervals are not contrast intervals. This is distinct from the log titre model. | P04-H6 |

### P04.7 · CD4 proliferation to VZV, stimulation index

Zoster within 12 months · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| CD4 proliferation index → Zoster in the monitored population | linked · before · complete | The time-dependent analysis uses pre-event measurements and contemporaneous noncases. Exact model size is missing. Several thresholds were examined. This is an association in a third vaccine study. | P04-H7 P04-P10 |

**Flagged question** · Did measurement precede the event? The abstract lacks the model details and precision needed to judge support.

The published methods use a time-dependent index with pre-event samples and same-time noncases. The continuous association is informative. The threshold comparisons are exploratory. Verify individual risk intervals, missing samples, exact model size and adjustment for immune recovery.

### P04.8 · gE-specific CD4[2+] response rate, transplant recipients vs immunocompetent adults

Vaccine efficacy against zoster · Earlier finding **against**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Cellular response rates across transplant and older adult trials → Reported vaccine efficacy across trials | separate | These two named populations differ in eligibility, age and follow-up. The older adult immune pool and efficacy trial have differing coverage. A cross-trial difference cannot refute an individual relationship. | P04-H2 P04-C2 P04-P1 P04-C1 |

**Flagged question** · Can a cross-trial contrast distinguish evidence against the link from differences in age and follow-up?

No. This contrast does not hold age, transplant status, sampling or follow-up constant. Decide whether the external comparator merits display beyond context.

### P05.1 · Donor IgG supplied by assignment; serum IgG by arm not in the abstract

Bacterial infection episodes, CLL, one year · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Achieved serum IgG by assignment → Bacterial infection episodes in CLL | unpaired | Episodes differ by assignment. No corresponding achieved level or arm-specific denominator was found in the abstract. | P05-P7 |
| Achieved IgG among completers → Bacterial episodes among completers | unpaired | Restriction to a full year changes the risk set. No measured concentration was located for the completer comparison either. | P05-P7 |
| Supplied IgG vs achieved level → People with at least one clinical infection | unpaired | A broader trial review counts people, lacks the specified level contrast and may include the same CLL trial. Retain serious outcomes separately in the source. | P05-P14 |
| Supplied IgG vs achieved level → Pooled clinical infections | unpaired | The earlier review also lacks an achieved-level comparison in the abstract. Study overlap and event comparability remain unresolved. | P05-P15 |

### P05.2 · Donor IgG supplied by assignment; pre-treatment pneumococcal IgG response in 54 of 82

Serious infection; septicaemia or pneumonia, myeloma, one year · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Achieved IgG in myeloma → Serious infection episodes per patient-month | unpaired | The trial provides time denominators for clinical counts. No achieved-level comparison was recovered. Baseline response is a separate question. | P05-P13 |
| Achieved IgG in myeloma → Septicaemia or pneumonia | unpaired | The abstract gives episode counts without arm denominators or corresponding serum values. A zero count is observed. | P05-P13 |
| Baseline pneumococcal IgG response → Reported differential benefit from replacement | linked · before · unclear | A subgroup claim concerns 54 of 82 tested before treatment. No interaction, endpoint-specific subgroup estimate or sampling justification was recovered. Also indexed in P05.5. | P05-P13 |

### P05.3 · IgG dose and trough IgG

Number of infections, inborn deficiency · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Month-nine trough by assigned period → Paired number of infections per participant | group | The paired contrast is between treatment periods. The within-person crossover does not estimate how achieved serum level predicts episodes. Paired and complete-period summaries differ. | P05-H1 P05-P9 |
| Trough by dose period → Episodes per infusion | unpaired | No measured trough contrast was recovered for these periods. The Dutch result cannot be substituted. The infusion denominator also differs. | P05-P12 |

**Flagged question** · Should the two trials receive separate ratings? Only one reports a trough measurement and the other reports little detail.

Yes. Retain the Dutch period comparison and the Toronto infection-per-infusion result separately. No corresponding Toronto trough was verified. Check Dutch missing periods, carry-over assumptions and the Toronto publication.

### P05.4 · Serum IgG before and after a first replacement dose in routine care

Infection by diagnosis code; infection-related hospitalization, CLL · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Before and after routine replacement → Any coded infection in the same windows | group | The tested subset and full clinical cohort share periods. Starting after an infection can create regression to the mean. No joint analysis was located. | P05-H6 P05-P11 |
| Before and after routine replacement → Severe coded infection | group | A second outcome in the same report shares the limitations of the before-after design. No hospitalization equivalence is assumed. | P05-H6 P05-P11 |
| Serum level change in US routine care → Infection admission during continuation vs cessation in Victoria | separate | Different cohorts and exposures. Recurrent admissions cannot substitute for any diagnosis code. Confounding by indication is plausible. | P05-H6 P05-P8 |

### P05.5 · Own pneumococcal vaccine response before treatment

Later acceptance for replacement; benefit from assigned immunoglobulin · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Pneumococcal vaccine response → Acceptance for replacement | context | The response itself can inform the decision. Acceptance is a care decision without a defined infection event. | P05-H5 P05-P5 |
| Specific antibodies in retrospectively defined groups → Treatment status | context | Diagnosis and treatment incorporated response and infection history. Ordering and an independent subsequent event endpoint are unavailable. | P05-H8 |
| Pretreatment vaccine response → Reported benefit from randomized replacement | linked · before · unclear | This is the P05.2 subgroup claim. The direction is qualitative, the analysis population incomplete and a subgroup interaction unverified. | P05-P13 |

**Flagged question** · Which comparisons establish time order? One outcome is a treatment decision and another comparison lacks temporal ordering.

The myeloma response preceded treatment but the subgroup benefit lacks a numerical interaction. New Zealand used response to guide a decision. Vienna cannot establish order. Verify the subgroup endpoint and selection of the 54 tested participants.

### P05.6 · Own IgA and IgG near diagnosis

First blood culture drawn before treatment, CLL; pneumonia, CVID · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| IgA near CLL diagnosis → First blood culture draw | linked · before · complete | The adjusted model concerns a care-use proxy. Use the methods time origin and keep treatment and death as competing events. | P05-P6 |
| IgG near CLL diagnosis → First blood culture draw | linked · before · complete | A univariable comparison is available. The adjusted IgA estimate cannot be assigned to IgG. This is the same Danish cohort. | P05-P6 |
| Low diagnostic IgA and IgG with bronchiectasis → Pneumonia in CVID | linked · unclear · unclear | The abstract names a combined risk phenotype. Neither component-specific effects nor a verified individual risk interval were recovered. | P05-P2 |

**Flagged question** · Does support extend to both antibodies? The reported Danish model retained IgA alone.

The Danish multivariable result is for IgA alone and the endpoint is a blood culture draw. IgG has a univariable comparison. The CVID report describes a combined phenotype. Verify ascertainment, missingness and culture ordering on the first day.

### P05.7 · Trough IgG on replacement

Pneumonia, inborn deficiency · Earlier finding **inconclusive**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Trough in the reported synthesis → Pneumonia incidence | group | Use the published summary relation at aggregate resolution only. The unit of regression, included trials and within-person slope are unverified. | P05-P10 |
| Trough in IPINET → Pneumonia status | linked · unclear · unclear | Recipients with and without pneumonia were compared. Sampling order and adjusted estimates are missing. Retain the reported low-trough exception. | P05-P2 |

**Flagged question** · Does either family estimate both outcomes after the same perturbation? A between-study relation cannot establish this.

The synthesis uses nested observation periods, not individual slopes. The clinical cohort compares recipients with and without pneumonia but sampling order is unclear. Confirm time-dependent dose selection and overlap between reports.

### P05.8 · Antibody response to a new-antigen vaccine, XLA

Infection history by type · Earlier finding **supports**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Vaccine antibody response in six people with XLA → Recorded infection histories in USIDNET | separate | The experimental sample differs from registry patients. A cumulative record lacks a person-time denominator. | P05-H2 P05-P1 |
| Vaccine antibody response in XLA → Prior physician-reported infections | separate | Different participants and time frames. Overlap between US registries is possible. There is no linked trial outcome. | P05-H2 P05-P16 |

### P06.1 · Baseline blood-cell response

Later symptoms among infected volunteers · Earlier finding **supplement**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Baseline blood-cell response → Symptoms following controlled exposure | within · before · selected | Infection and assay availability select 18 of the volunteers. The comparison concerns symptoms among those infected and measured, entirely within HOST. | P06-H1 P06-H2 |

### P06.2 · Baseline blood-cell response

Naturally occurring symptomatic infection · Earlier finding **supplement**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Volunteer baseline response → Registry detections in kidney recipients | separate | The overall counts and standardized ratio have different windows. The recipient registry supplies no volunteer assay. | P06-H2 P06-P1 |
| Volunteer baseline response → Admissions among kidney recipients | separate | Admissions have shorter follow-up than detections. Do not divide the counts. Neither registry outcome is stratified by this cell result. | P06-H2 P06-P2 |
| Volunteer baseline response → Outcomes among influenza inpatients | separate | The clinical comparison already conditions on hospitalization and infection. It cannot estimate acquisition or link the assay with severity. | P06-H2 P06-P3 |

### P06.3 · Blood score at presentation

Later severity in hospitalized influenza · Earlier finding **supplement**

| Comparison | Design | Reason | Records |
| --- | --- | --- | --- |
| Presentation severity score in bacterial illness → Outcomes among influenza inpatients | context | The score is outside the specified population. No pre-event influenza prediction can be inferred. | P06-C2 P06-P3 |
| Signature by pre-existing risk factors → Outcomes among influenza inpatients | context | Separate pre-illness cohorts do not provide the proposed presentation score in the hospitalized sample. This is background evidence. | P06-C1 P06-P3 |
