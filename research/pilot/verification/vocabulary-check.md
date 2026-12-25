# Vocabulary and tag check · IKHIS pilot

*Written 2026-12-24 UTC by the checking agent. Scope: `data/terms.csv`, `data/observation_tags.csv` and `data/term_sources.csv`, checked against the five entries, the six checks and the 147 observation records. The entries, checks and records were not edited.*

## Bottom line

- The three tables were in good order. Structure was clean before any change: every id resolved, prefixes matched types, no definition was over 40 words, and all 126 raised terms had a mapping row with the first cell copied exactly.
- The errors found were of meaning, not of form: two source wordings pointed at the wrong record, one term held two meanings and was split, two raised terms with two meanings had only one mapping row, three definitions carried a fact about a source, and twelve tag rows were corrected.
- One design type was changed (P05-P2). No terms were merged. The build reports no problems.

## Counts

| Item | Count |
|---|---|
| Terms at the start | 277 |
| Terms now | 279 |
| Existing terms changed | 18 |
| Terms added | 2 (one from a split, one for tagging) |
| Terms merged | 0 |
| Terms split | 1 |
| Definitions that carried a fact about a source and were rewritten | 3 |
| Definitions with a study number, a trial name or a brand name | 0 found |
| Raised-term rows in the entries and checks | 126 |
| Mapping rows at the start, and now | 151, 153 |
| Mapping rows missing or wrong | 2 missing (second meaning of a raised term); 0 with a wrong target; 0 with a miscopied first cell |
| Tag rows checked | 147 of 147 |
| Tag rows changed | 12 |
| Design types changed | 1 |
| Problems reported by `tools/build_index.R` after the changes | 0 |

## How the check was done

| Step | What was compared | Result |
|---|---|---|
| Form | ids, prefixes against types, parents, label length, definition length, three-variant limit and 25-word limit on source wording, keep-apart labels against the label column | No fault |
| Mapping | First cell of every row of every "Dictionary terms raised" table, read from the entry and check files, against `term_sources.csv`; then each target definition against the raised row | 126 of 126 present and exact; two second meanings unmapped |
| Source wording | Every locator: the cited record was opened and the wording and its numbers were looked for in it | Two wrong locators or attributions |
| Definitions | Each of 277 read for results, numbers, trial and brand names, circular wording, and fit to the raising entry or check | See the term table |
| Tags | Each of 147 rows read against population, perturbation or immune state, comparator, measurement or case definition and result; the full record was opened wherever the compact block was cut before the text a tag rests on | See the tag table |
| Design type | Arm against type prefix for all rows; for PATHOGEN rows, the alteration that the comparison is about | One change |

## Term changes

| Term | Problem | Change |
|---|---|---|
| Serious, severe or major infection `ev.serious-or-severe-infection` | Wrong locator: the quoted French registry definition is in the Donadieu 2005 record P01-P8, not in P01-P4 (Rotulo, ELANE cohort), whose abstract gives no definition | Source wording now reads: FRENCH-SCN-REGISTRY: "severe bacterial or fungal infections (septicemia, cellulitis, pneumonia, osteitis, and liver abscess)" [P01-P8] \| MYELOMA-IVIG-1994 and RAANANI-2009-META: "serious infection" and "major infection", not defined in the abstracts [P05-P13, P05-P15] \| Kirchgesner 2022 claims cohorts: "serious infection", undefined in the abstract [P02-P11] |
| Adverse-event listing threshold `da.adverse-event-listing-threshold` | Three thresholds from four registry records were all attributed to ADRN-09, which has the 5% threshold only | Source wording now reads: ADRN-09 (NCT03389893) and AD-1307 EXPLORE (NCT01979016): non-serious events listed only if they reached a 5% frequency threshold [P03-P8, P03-P18] \| BALISTAD (NCT04447417): 2% listing threshold [P03-H10] \| PELISTAD (NCT04718870): 0% listing threshold [P03-H7] |
| Reactivation of a latent infection `ev.reactivation` | One term held disease from a latent organism and detection without symptoms (Wilson 1992 counts PCR viraemia). The P04 table itself keeps clinical zoster apart from subclinical reactivation | Definition. Before: "Return to activity of an organism that had persisted in the body in a latent state after an earlier infection, as distinct from a newly acquired infection. Sources differ on whether activity without symptoms counts." After: "Return to activity of an organism that had persisted in the body in a latent state after an earlier infection, as distinct from a newly acquired infection. Activity found only by a test, without symptoms, has its own term." |
| Reactivation of a latent infection `ev.reactivation` | Split: wording now states the composite the source used | Source wording now reads: ZOE-HSCT (NCT01610414): zoster as disease from latent VZV [trial reports] \| Wilson 1992 marrow transplant cohort: reactivation defined as herpes zoster and/or subclinical viraemia [P04-H11] \| IDSA-2026-IMMUNOMODULATORS: TB disease on therapy "due to reactivation of prior M.tb infection", as opposed to new infection; no criterion stated (page 19) [C3-O1] |
| Reactivation of a latent infection `ev.reactivation` | Split: new neighbour named | Keep apart from now reads: Subclinical reactivation (detection only); Reinfection; Recurrence after treatment; a mechanism that was shown |
| Colonization or carriage `ev.colonization-or-carriage` | Li 2025 calls any positive test "colonization", CDI included. That is detection, not carriage without illness, and contradicted the definition it sat under. Clayton and Allegretti, which do fit, were missing | Source wording now reads: Xu and Xie 2026 Shengjing cohort: positive C. difficile test with diarrhoea fewer than 3 times a day [P02-P8] \| Clayton 2009 and Allegretti 2026 studies: toxigenic C. difficile in stool of people in remission (Clayton); detected in people without symptoms prompting a test (Allegretti) [P02-C1, P02-C3] \| IDSA-2026-IMMUNOMODULATORS: reports may not separate active NTM disease from colonization [introduction manuscript, page 4] |
| C. difficile test positivity `ev.c-difficile-test-positivity` | Li 2025 wording moved here from Colonization or carriage: it is a count of positive tests whatever the symptoms | Source wording now reads: Huang J 2026 cohort: a positive test after a negative baseline test; companion paper: positive nucleic acid test for toxigenic C. difficile regardless of symptoms [P02-P2, P02-C2] \| Xu and Xie 2026 Shengjing cohort: nucleic acid amplification test and toxin B gene both positive [P02-P8] \| Li 2025 four-hospital vedolizumab cohort: any positive test after starting treatment, CDI included; the paper calls this colonization [P02-P10] |
| Incidence proportion `da.incidence-proportion` | New neighbour named | Keep apart from now reads: People with an event per person-time; Events or episodes per person-time; Proportion of tested people positive; a count of episodes |
| Severe malaria `ev.severe-malaria` | Definition carried one trial's criterion (hospital admission), which belongs in source wording, where it already is | Definition. Before: "Malaria with signs of severe illness or evidence of vital organ dysfunction. Some trial definitions also count admission to hospital as a criterion." After: "Malaria with signs of severe illness or evidence of vital organ dysfunction. Sources differ on the criteria that count." |
| Non-tuberculous mycobacterial infection or disease `ev.ntm-infection-or-disease` | Definition described what one guidance document does ("The source uses...") instead of the meaning; the fact is kept in source wording | Definition. Before: "Illness attributed to mycobacteria other than the Mycobacterium tuberculosis complex and Mycobacterium leprae. The source uses "infection" and "disease" without a stated distinction." After: "Illness attributed to mycobacteria other than the Mycobacterium tuberculosis complex and Mycobacterium leprae, whether a source words it as infection or as disease." |
| Sepsis or septicaemia `og.sepsis` | Definition ended with a statement about how sources report it ("Usually reported without a stated definition"), not a meaning | Definition. Before: "A severe systemic illness caused by infection, or organisms in the blood with illness, as a source uses either word. Usually reported without a stated definition." After: "A severe systemic illness caused by infection, or organisms in the blood with illness, as a source uses either word." |
| Malaria `ev.malaria` | Circular: malaria defined by "malaria parasites" | Definition. Before: "Illness or infection with malaria parasites. Used where the source gives no case definition." After: "Illness or infection caused by Plasmodium parasites. Used where the source gives no case definition." |
| Clostridioides difficile infection `ev.c-difficile-infection` | Definition did not cover the Dalal 2023 operational form (test plus a treatment prescription) listed in its own source wording | Definition. Before: "Illness attributed to Clostridioides difficile: a positive stool test together with diarrhoea or another clinical sign. Sources differ on the test and on what stands for the illness." After: "Illness attributed to Clostridioides difficile: a positive stool test together with diarrhoea, another clinical sign or a decision to treat. Sources differ on the test and on what stands for the illness." |
| Regulate intestinal inflammation `fn.regulate-intestinal-inflammation` | Definition added "lasting tissue injury", which the entry does not say, and left out the entry's second half: keeping local defence | Definition. Before: "Set limits on inflammatory activity in the intestinal mucosa, so that responses to the contents of the gut do not cause lasting tissue injury." After: "Limit immune activation in the wall of the intestine so that inflammation does not persist, while keeping enough local defence to contain the organisms in the gut lumen." |
| Blood marker of microbial translocation `hm.microbial-translocation-marker` | Definition folded "a host response to it" into the term; the source labels soluble CD14 a marker of monocyte activation and EndoCAb a marker of LPS control, not of translocation | Definition. Before: "A microbial product, such as lipopolysaccharide, or a host response to it, measured in blood and read as a sign that gut contents have crossed the intestinal lining." After: "A microbial product, such as lipopolysaccharide, measured in blood and read as a sign that gut contents have crossed the intestinal lining. A marker of the host response to that product is a different readout." |
| Blood marker of microbial translocation `hm.microbial-translocation-marker` | Neighbour from the source added | Keep apart from now reads: a direct measure of gut permeability; Blood marker of intestinal barrier damage; soluble CD14 as a marker of monocyte activation or of response to lipopolysaccharide; immunity to malaria |
| Humoral vaccine response (fold rise) `hm.humoral-vaccine-response` | Did not say that the responder rule is applied to binding and to functional assays alike (REIMS: IgG rise or opsonization titre rise) | Definition. Before: "A rise in antigen-specific antibody after vaccination that reaches a set multiple of the pre-vaccination value. A yes or no for each person; the multiple and the antibody measured are set by the source." After: "A rise in antigen-specific antibody after vaccination that reaches a set multiple of the pre-vaccination value. A yes or no for each person; the multiple and the assay, binding or functional, are set by the source." |
| Antibody at or above a set threshold `hm.antibody-threshold-attainment` | Same: threshold applied to binding IgG and to opsonization titre in the source | Definition. Before: "Antigen-specific antibody at or above a fixed concentration or titre at one visit, as in seropositivity or a level that a source calls protective. A serological status, not observed protection." After: "Antigen-specific antibody at or above a fixed concentration or titre at one visit, by a binding or a functional assay, as in seropositivity or a level that a source calls protective. A serological status, not observed protection." |
| Infection-related event `ev.infection-related-event` | Parent "Any infection" claims the term is a kind of clinical infection; its components are undefined in the source and the label lists fever and antibiotic days beside it | Parent `ev.infection-any` removed |
| Maintain the skin barrier `fn.maintain-skin-barrier` | Neighbours that are in the table were written in free text, not with their labels | Keep apart from now reads: Maintain the intestinal barrier; Colonization or carriage; Skin infection; antimicrobial defence in the skin |
| Tuberculosis infection without disease `ev.tb-infection` | Closest neighbour in the table (the test conversion that defines a change of this state) was not named | Keep apart from now reads: Tuberculosis disease; Conversion of a tuberculosis immune test; direct detection of the organism; a new infection; exposure; Asymptomatic tuberculosis disease |
| Subclinical reactivation (detection only) `ev.subclinical-reactivation` | New term from the split of Reactivation of a latent infection | Added, raised in P04, parent `ev.reactivation`. Definition: "A latent organism found active again by a test on a sample, in a person without symptoms of the disease it causes. Detection, not disease." |
| Proportion of tested people positive `da.proportion-of-tested-people` | No term existed for a share of tested people without follow-up time; such results were tagged as incidence proportion or carried no unit | Added for tagging. Definition: "The share of people tested who were positive at the time of testing: a prevalence among those tested, with no follow-up time. It depends on who was tested." |

## Mapping changes

| Source | Raised term | Problem | Change |
|---|---|---|---|
| P02 | Colonization, carriage | Raised term holds two meanings: carriage without illness, and (Li 2025) any positive test with CDI included | Second row added, to `ev.c-difficile-test-positivity` |
| P04 | Reactivation | Raised term holds two meanings: zoster as disease, and (Wilson 1992) subclinical viraemia by PCR | Second row added, to `ev.subclinical-reactivation` |

## Tag changes

| Observation | Problem | Change |
|---|---|---|
| C1-O1 | The abstract names Aspergillus and Candida only as the spectrum of the two drugs. The endpoint is invasive fungal infection with no organism, so the tags indexed an organism the result does not report | removed og.aspergillus, og.candida |
| C2-O5 | Non-inferiority is the design of the trial's primary outcome. This record is the malaria secondary outcome, a time-to-first-event difference; the tag classified the paper, not the result | removed da.non-inferiority-comparison |
| P02-P8 | Tagged as an incidence proportion, but the record reports shares of tested patients at an admission, with no follow-up time ("Proportions of tested people, not incidence rates") | da.incidence-proportion replaced by da.proportion-of-tested-people |
| P02-C1 | The carriage result is a share of people sampled once; no unit term was tagged | added da.proportion-of-tested-people |
| P02-C3 | The detection result is a share of people sampled at colonoscopy; no unit term was tagged | added da.proportion-of-tested-people |
| P04-H11 | Subclinical viraemia by PCR was tagged only under the umbrella reactivation term | added ev.subclinical-reactivation |
| P05-P2 | The record reports low IgG and IgA at diagnosis as the high-risk phenotype; only trough IgG on replacement was tagged | added hm.serum-immunoglobulin-concentration |
| P04-H4 | The cell-mediated results come from the according-to-protocol cohort; only the efficacy cohort was tagged | added da.per-protocol-immunogenicity-cohort |
| P04-C2 | Population field states according-to-protocol cohorts; analysis set not tagged | added da.per-protocol-immunogenicity-cohort |
| P04-H10 | The result gives humoral and cell-mediated response rates by regimen; only the continuous readouts were tagged | added hm.humoral-vaccine-response, hm.cell-mediated-vaccine-response, da.vaccine-response-rate |
| P01-H6 | Typed as an ex vivo assay but the ex vivo stimuli (zymosan, Staphylococcus aureus, FMLP) had no perturbation tag | added pt.ex-vivo-microbial-stimulation |
| P05-P1 | Results are shares of patients with each infection type beside a count of infections; the unit was not tagged | added da.person-with-event |
| P05-P2 | Design type said inborn error, but both comparisons in the record are about replacement therapy (trough IgG in people with and without pneumonia; before against after the start of replacement). The sibling record P05-P10 was already typed as therapy | design type: PATHOGEN: infections in an inborn error of immunity -> PATHOGEN: infections under immune-modifying therapy |

## Merges and splits

| Kind | Terms | Reason |
|---|---|---|
| Split | Reactivation of a latent infection `ev.reactivation` into itself and Subclinical reactivation (detection only) `ev.subclinical-reactivation` | Detection and clinical infection are different events (METHOD section 3, rule 6). Wilson 1992 counts viraemia found by PCR as reactivation; the trial sources and the guidance mean disease. P04-H11 now carries both terms |
| Re-mapping, no new term | P02 "Colonization, carriage" now maps to Colonization or carriage and to C. difficile test positivity | Li 2025 uses "colonization" for any positive test with infection included. The wording was moved to the test positivity term |
| Merges | None | Pairs examined and kept apart because the meanings differ: suspected tuberculosis disease and presumptive tuberculosis; infection requiring hospital admission and serious infection adverse event; change from baseline and within-person contrast; active-comparator contrast and endpoint under prophylaxis; organism detection and colonization |
| Merges already in the table and confirmed | Unstimulated control culture (H1, H2); Inter-individual variability (H1, H2); Tuberculosis infection without disease (IDSA and WHO rows of C3); Symptom-led case ascertainment (P02, C2); Humoral vaccine response (P02, P04, P05) | Each pair means the same thing and keeps its operational wording by source |

## Left for the owner to decide

1. **P05-P2 design type.** Changed from inborn error to immune-modifying therapy because both comparisons in the record are about replacement (trough IgG, and before against after its start). The record also gives a plain description of infection-free survival in CVID and XLA. If the owner reads the record as natural history of the inborn state, revert this one cell. P05-P1 was left as inborn error although its authors read "after diagnosis" as "on replacement".
2. **C1-O1 organism tags.** Aspergillus and Candida were removed because the abstract names them as drug spectrum, not as events. The tagging rule read literally ("where the source names the organism") would allow them. Put them back if the index should list every named organism.
3. **Filaggrin null carriage as an inborn error (P03-P9, P03-P10).** The design type list has no closer option. It is a barrier genotype and not an inborn error of immunity in the usual sense. Unchanged.
4. **Mixed registries typed as inborn error (P01-P6, P01-P7).** P01-P7 pools congenital, cyclic and autoimmune or idiopathic neutropenia, almost all on G-CSF, with no comparison. Left as inborn error because most deaths were in the congenital and cyclic groups.
5. **Responder and threshold terms across assay kinds.** Humoral vaccine response (fold rise) and Antibody at or above a set threshold are each used for binding IgG and for opsonization titre (P05-H4). The definitions now say so, and the assay kind is carried by a second tag. The alternative is four terms.
6. **Testing at hospital admission (P02-C2).** It sits under Scheduled testing. It is neither testing at fixed times nor testing led by symptoms. A third term may be wanted.
7. **"Mucosal healing" without a definition (Li 2025, P02-P10).** Recorded as source wording under Endoscopic improvement. Not tagged on P02-P10, because the meaning cannot be told.
8. **Healthy.** The term is used for general-population trial arms (P04-C1, P04-C2) and for spouses (P05-P4), which the sources do not call healthy, and for healthy comparison groups inside patient studies (P01-H6, P03-H7, P05-H2).
9. **Type of Tuberculosis infection without disease.** Typed clinical event. It is a state defined by an immune test, so immune state or host measurement would also be defensible.
10. **Terms with no observation.** Seven WHO malaria terms (asymptomatic parasitaemia, submicroscopic infection, recrudescence, reinfection, malaria case, uncomplicated malaria, rebound) are raised by C2 and tag nothing. That is correct: no record reports them.
11. **Clinically documented infection.** No source defines it. The definition in the table is a general one and should be checked by a clinician.
12. **Function terms.** C3 names recall (F10) as the counterpart and C1 and C2 name families only. No function term was added for families that the checks mention as possibilities (F03, F07, F08).

## Build

`Rscript tools/build_index.R <pilot>` wrote `INDEX.md` (440 lines) and `DICTIONARY.md` (320 lines) and listed no problems.

## Changes after the final check (2026-12-24)

A later check of this report and of the three tables found the problems listed here, and this section was added by the agent that applied the fixes. The text above was left as written. Where the two differ, this section holds the current state.

### Counts before and after

| Item | Before | After |
|---|---|---|
| Terms | 279 | 282 |
| Raised-term rows in the entries and checks | 126 | 127 (one new row in the P05 entry) |
| Mapping rows | 153 | 156 |
| Tag rows | 147 | 147 |
| Tag rows changed | 12 | 18 (7 in this step; P02-P8 was changed in both steps) |
| Design types changed | 1 | 1 (none in this step) |

In `terms.csv` 3 rows were added and 69 cells changed in 64 existing rows: 57 source wording, 7 definition and 5 keep apart. 34 of the cells hold a fix from the table below. 39 hold a shorter study family name. 4 hold both. In `term_sources.csv` 3 rows were added and none changed. In `observation_tags.csv` 7 cells changed, all in the term column. No row was removed from any table.

### Changes

| Table | Row | What changed | Why |
|---|---|---|---|
| `terms.csv` | `da.testing-at-admission` | Row added: Testing at hospital admission, a design or analysis term raised in P02 | Stool taken at an admission is not testing at fixed times and is not led by symptoms. This answers owner item 6 for P02-C2 |
| `terms.csv` | `hm.lps-host-response-marker` | Row added: Blood marker of host response to lipopolysaccharide, a host measurement raised in C2 | C2-O3 reports soluble CD14 and EndoCAb IgM. The narrowed translocation term no longer covered them and no other term did |
| `terms.csv` | `da.symptoms-attributed-to-immune-state` | Row added: Grouping by symptoms attributed to the immune state, a design or analysis term raised in P05 | The New Zealand cohort calls people asymptomatic when their symptoms are not put down to the low IgG. That sense had no term |
| `terms.csv` | `da.scheduled-testing` | Source wording: the Huang companion cohort wording moved to the new term. The cell now reads: Li 2025 four-hospital vedolizumab cohort: tests at fixed weeks and on suspicion [P02-P10] | The Huang cohort tested at admissions, not at fixed times |
| `terms.csv` | `da.scheduled-testing` | Keep apart from: Testing at hospital admission added | New neighbour |
| `terms.csv` | `da.symptom-led-ascertainment` | Keep apart from: Testing at hospital admission added | New neighbour |
| `terms.csv` | `ev.asymptomatic-tb-disease` | Source wording. First variant: the source is now named WHO web page on asymptomatic TB (Global tuberculosis report 2024), with locator [C3-O2, limits]. Second variant: locator now reads [mycobacterial manuscript, page 9; C3-O1] | The first wording is not in the 2024 surveillance guidance. It is on a WHO web page that C3-O2 names in its limits. The word quoted in the second variant is in the manuscript, not in the record |
| `terms.csv` | `hm.microbial-translocation-marker` | Keep apart from: the free text on soluble CD14 became the label Blood marker of host response to lipopolysaccharide | The neighbour is now a term |
| `terms.csv` | `hm.microbial-translocation-marker` | Source wording now reads: COSTOP: the substudy's label for LPS [C2-O3] | The soluble CD14 wording moved to the new term |
| `terms.csv` | `ev.c-difficile-infection` | Definition put back to: "Illness attributed to Clostridioides difficile: a positive stool test together with diarrhoea or another clinical sign. Sources differ on the test and on what stands for the illness." | A decision to treat stands for an illness and is not one. The Dalal 2023 form stays in source wording. The row for this term under "Term changes" above no longer applies |
| `terms.csv` | `fn.regulate-intestinal-inflammation` | Definition now reads: "Limit immune activation in the wall of the intestine while keeping enough local defence to contain the organisms in the gut lumen." | The clause "so that inflammation does not persist" is not in the P02 entry and overlaps Resolve inflammation. This replaces the "After" text of the row under "Term changes" above |
| `terms.csv` | `og.plasmodium` | Definition now reads: "A genus of protozoan parasites, carried by mosquitoes, that infect human red blood cells; Plasmodium falciparum causes most severe disease." | Malaria was defined by Plasmodium and Plasmodium by malaria |
| `terms.csv` | `hm.tewl-basal` | Source wording. First variant: locator now reads [registry record, TEWL outcome description; P03-H1]. Second variant added: Chang 2025 trial: "transepidermal water loss", with no word on whether it was measured before tape stripping (abstract) [P03-H9] | The quoted sentence is in the registry record, not in P03-H1. P03-H9 carries the tag, and its abstract gives water loss with no qualifier |
| `terms.csv` | `is.idiopathic-or-autoimmune-neutropenia` | Source wording added: FRENCH-SCN-REGISTRY: "severe chronic primary neutropenia" in adults; the words idiopathic and autoimmune are not in the abstract [P01-P10] | P01-P10 carries the tag, and the record does not hold either word |
| `terms.csv` | `da.lesional-and-non-lesional-skin` | Source wording: "analysed in separate models" became: analysed in "two linear mixed models", one for each. Locator now reads [registry record, TEWL outcome description; P03-H1, P03-H2] | P03-H1 is the lesional record only. The registry record holds the words on the two models |
| `terms.csv` | `da.biological-replicate` | Source wording: locator now reads [Results, paragraph beginning 'Demultiplexing individuals enables'; H1-O3] | The quoted words are in the paper, not in the record |
| `terms.csv` | `ev.invasive-fungal-disease` | Source wording, second variant: locator [C1-O4] became [C1-O1, C1-O3, C1-O4] | C1-O4 is the 2008 paper only. The 2020 paper is C1-O3, and "IFIs" is in C1-O1 |
| `terms.csv` | `ev.sepsis-death` | Source wording split into two variants: SCNIR: "sepsis death" [P01-P6], and FRENCH-SCN-REGISTRY: "septic death" [P01-P8] | "septic death" is the French registry's wording and is in P01-P8 only. The definition was not changed (see item 13) |
| `terms.csv` | `ev.clinically-documented-infection` | Definition now reads: "An infection diagnosed on clinical findings and recorded as such." | No record supports "with or without identification of an organism". Owner item 11 stays |
| `terms.csv` | `ev.clinically-documented-infection` | Source wording, second variant now reads: RAANANI-2009-META: definition and unit not stated in the abstract [P05-P15] | The abstract gives no definition either |
| `terms.csv` | `ev.infection-related-event` | Definition now reads: "A composite clinical outcome that groups events attributed to infection under one count." | The old definition restated the label and carried a fact about one source |
| `terms.csv` | `da.incidence` | Keep apart from: Proportion of tested people positive added | The new term named Incidence as a neighbour, but Incidence did not name it |
| `terms.csv` | `da.correlate-of-protection-analysis` | Definition now reads: "An analysis within an intervention study that relates an immune marker measured after the intervention to later disease and estimates how much of the intervention's effect the marker accounts for." | The old definition said the same as METHOD level L3 |
| `terms.csv` | `da.correlate-of-protection-analysis` | Keep apart from: added "a marker-to-risk association with no estimate of the effect explained, which is METHOD kind L3" | Same reason |
| `terms.csv` | `ev.serious-or-severe-infection` | Source wording, first variant: now says that the two tagged registry abstracts give no definition. Locator now reads [quote: 2005 registry report, Design and Methods, held in the septic-death record P01-P8, which is not tagged here; abstracts: P01-P4, P01-P10] | The wording was cited from a record that does not carry the term, and the record gives it in other words. The quoted list was found word for word in the 2005 report |
| `terms.csv` | `da.adverse-event-listing-threshold` | Source wording, second and third variants: now say that the threshold is stated in the limits of a HOST record that is not tagged here [P03-H10] and [P03-H7] | The wording was cited from records that do not carry the term |
| `terms.csv` | `hm.own-antibody-production` | Definition, last clause now reads: "or from a vaccine response or immunoglobulin level measured before replacement" | P05-H5 is a vaccine response in untreated people and now carries the term |
| `terms.csv` | `hm.trough-igg` | Source wording: locator now reads [Table II, footnote; P05-P3] | The quoted words are a table footnote in the paper, not in the record |
| `terms.csv` | `ev.reactivation` | Source wording, third variant: "(page 19) [C3-O1]" became [mycobacterial manuscript, page 19; C3-O1] | The quoted words are in the manuscript, not in the record |
| `terms.csv` | `da.idsa-theoretical-risk` | Source wording: locator now reads [IDSA web page; C3-O3, limits] | The quoted words are on the IDSA web page. The record names the page in its limits |
| `terms.csv` | `ev.tb-disease-confirmed` | Source wording, second variant: locator now reads [Table 3.4, page 14; C3-O2] | The record gives the definition in other words. The quoted sentence was found word for word in the guidance |
| `terms.csv` | `da.incidence-proportion` | Source wording: locator [C1-O2] became [C1-O1, C1-O2] | The quoted word is in C1-O1 |
| `terms.csv` | `hm.pmn-clearance-difference` | Source wording: locator now reads [Results, 'Correlations in cells profiles from onset to resolution'; H3-O2] | The words "calculated as" are in the paper, not in the record |
| `terms.csv` | `da.sampling-round` | Source wording: the quotation marks now enclose the word "cohort" only, and the years follow outside them | The source does not write the word and the three years as one phrase |
| `terms.csv` | `is.severe-chronic-neutropenia` | Source wording, second variant: the source label "G-CSF label" became "DALE1993-SCN-RCT: G-CSF label" | The label now matches the study family of P01-H3 |
| `terms.csv` | `hm.anc-response` | Source wording: the source label "G-CSF label" became "DALE1993-SCN-RCT: G-CSF label" | Same reason |
| `terms.csv` | `da.lineage-specific-perturbation` | Source wording: the source label "G-CSF label" became "NEUPOGEN-LABEL-PHARMACOLOGY" | The label now matches the study family of P01-C1 |
| `terms.csv` | 39 rows, listed below | Source wording: long study family names became the short keys | One name for each study family in the records, the entries and this table |
| `term_sources.csv` | P02, "Scheduled and symptom-led testing" | Row added, to `da.testing-at-admission` | The raised row holds the Huang wording, which now has its own term |
| `term_sources.csv` | C2, "Marker of microbial translocation; of intestinal barrier damage" | Row added, to `hm.lps-host-response-marker` | The raised row names soluble CD14 and EndoCAb IgM |
| `term_sources.csv` | P05, "Asymptomatic and symptomatic (New Zealand cohort)" | Row added, to `da.symptoms-attributed-to-immune-state` | New raised row in the P05 entry |
| `observation_tags.csv` | P02-C2 | `da.scheduled-testing` replaced by `da.testing-at-admission` | Stool was taken within 48 hours of an admission |
| `observation_tags.csv` | P02-P8 | added `da.testing-at-admission` | The data describe a hospital admission, and testing was not done at every admission |
| `observation_tags.csv` | C2-O3 | added `hm.lps-host-response-marker` | The record reports soluble CD14 and EndoCAb IgM |
| `observation_tags.csv` | C1-O3 | removed `og.aspergillus` | Aspergillus is named only as a test target. This is the rule used for C1-O1 (see item 15) |
| `observation_tags.csv` | P02-H4 | added `da.non-inferiority-comparison` | The registry frames this outcome as a non-inferiority comparison. P02-H5 already had the tag |
| `observation_tags.csv` | P05-P5 | added `da.symptoms-attributed-to-immune-state` | The record compares the asymptomatic and the symptomatic group |
| `observation_tags.csv` | P05-H5 | added `hm.own-antibody-production` and `da.symptoms-attributed-to-immune-state` | Link 5 of the P05 entry names this record as the own pneumococcal vaccine response before treatment. It compares the same two groups |

### Study family names in source wording

The long family names in `source_wording` became the short keys that the records and the entries use: 51 names in 39 cells. A cell can hold more than one name, so the last column adds up to more than 39.

| Long name | Short key | Names replaced | Cells |
|---|---|---|---|
| ADRN-09 (NCT03389893) | ADRN-09 | 7 | 7 |
| AD-1307 EXPLORE (NCT01979016) | AD-1307 EXPLORE | 1 | 1 |
| Dupilumab adult AD seven-trial pool (Eichenfield 2019) | Adult seven-trial pool | 8 | 8 |
| ADVN eczema herpeticum genetics (Gao 2009) | ADVN genetics | 1 | 1 |
| National Skin Centre Singapore FLG series (Cai 2012) | Singapore FLG series | 1 | 1 |
| BALISTAD (NCT04447417) | BALISTAD | 1 | 1 |
| PELISTAD (NCT04718870) | PELISTAD | 3 | 3 |
| ZOE-HSCT (NCT01610414) | ZOE-HSCT | 18 | 17 |
| V212-001 (NCT01229267) | V212-001 | 6 | 6 |
| Hata 2002 inactivated varicella vaccine trial | Hata 2002 | 1 | 1 |
| ZOE-50 (NCT01165177) | ZOE-50 | 1 | 1 |
| Wilson 1992 marrow transplant cohort | Wilson 1992 | 2 | 2 |
| Hall 2026 allogeneic transplant cohort | Hall 2026 | 1 | 1 |

The 39 rows: `is.filaggrin-null-variant-carriage`, `is.healthy`, `hm.antigen-specific-cd4-t-cell-frequency`, `hm.binding-antibody-concentration`, `hm.cell-mediated-vaccine-response`, `hm.humoral-vaccine-response`, `hm.ifn-gamma-elispot`, `hm.s-aureus-abundance`, `hm.t-cell-proliferation-index`, `hm.tewl-after-tape-stripping`, `hm.tewl-basal`, `ev.clinically-important-herpesviral-infection`, `ev.herpes-zoster-confirmed`, `ev.herpes-zoster-investigator-reported`, `ev.herpesviral-infection-total`, `ev.non-skin-infections-by-exclusion`, `ev.postherpetic-neuralgia`, `ev.reactivation`, `ev.serious-infection-adverse-event`, `ev.skin-infection-adjudicated`, `ev.skin-infection-coded-hlt`, `ev.subclinical-reactivation`, `ev.zoster-associated-pain`, `da.actual-duration-of-prophylaxis`, `da.adverse-event-listing-threshold`, `da.between-arm-difference`, `da.change-from-baseline`, `da.correlate-of-protection-analysis`, `da.exposure-adjusted-risk-ratio`, `da.geometric-mean-concentration`, `da.geometric-mean-count`, `da.incidence-rate-people`, `da.lesional-and-non-lesional-skin`, `da.modified-total-vaccinated-cohort`, `da.open-label-extension`, `da.per-protocol-immunogenicity-cohort`, `da.total-vaccinated-cohort`, `da.vaccine-efficacy`, `da.vaccine-response-rate`.

### Corrections to the text above

- **"Tag changes", row P02-C1.** The reason should read: a share of people sampled; the abstract does not state when or how often stool was taken. The record does not say that people were sampled once. The tag stays.
- **"How the check was done", row "Source wording".** The row overstated what was checked. Locators were read against the cited records. Quoted words were not searched for word by word. In this step the 73 quoted wordings that sit under a record id were each searched for in the cited record. 53 were there word for word and 20 were not. 13 of the 20 were corrected: 12 by a change of locator (the place in the source was written beside the record id, or the right record was cited) and 1 by moving the quotation marks. 7 were left. One of them, `ev.malaria-case-who`, already cites the page of the source. Six differ from the record only by a plural, a comma, a full stop or a capital letter: `pt.ex-vivo-microbial-stimulation`, `hm.t-cell-activation-marker`, `ev.non-bacterial-infection`, `ev.infection-requiring-hospitalization`, `ev.tb-disease` and `da.idsa-probable-definite-risk`. Two more wordings were corrected for another fault: the source name of `ev.asymptomatic-tb-disease` and the incomplete locator of `da.lesional-and-non-lesional-skin`. Wordings without quotation marks were not searched for again.
- **State of the quoted wordings now.** The table holds 77 quoted wordings under a record id. 59 are in a cited record word for word. 6 differ only in the small ways named above. 12 cite the place in the source beside the record id.
- **"Term changes".** Six rows above quote a wording, a definition or a keep-apart list that this step changed again: `ev.serious-or-severe-infection`, `da.adverse-event-listing-threshold`, `ev.reactivation` (source wording), `ev.c-difficile-infection`, `fn.regulate-intestinal-inflammation` and `hm.microbial-translocation-marker` (keep apart). The tables in this section say what changed.
- **"Counts" and "Build".** The counts above describe the tables before this step. After the changes `tools/build_index.R` was run on a copy of the pilot folder and listed no problems. `INDEX.md` and `DICTIONARY.md` are generated and have to be rebuilt in the pilot folder.

### Added to "Left for the owner to decide"

13. **Statements about sources inside definitions.** 22 definitions say how sources use the term (for example "Sources differ on which tests count", "Used where the source gives no case definition"). This check removed such a sentence from three definitions and wrote one into Severe malaria. Decide whether these notes are allowed, then apply the rule to all 22. The count was made before the fixes in this section. One fix waits on this decision: the clause "without stating the criteria for the attribution" was left in the definition of Death from sepsis.
14. **Scheduled testing on P02-C3.** P02-C3 carries `da.scheduled-testing` for one sample taken at a colonoscopy done for any indication. That is not testing at fixed times. P02-C2 was moved to the new term Testing at hospital admission. P02-C3 was left as it is, because a colonoscopy is not an admission and no term fits it yet.
15. **Organism tags on C1-O3.** The rule of item 2 was applied to C1-O3 as well. `og.aspergillus` was removed there, because Aspergillus is named only as a test target. If the index should list every named organism, restore it together with the two tags of item 2.

## Follow-up on 25 December 2026 UTC

The earlier questions refer to the table at the time of review. The current dictionary contains 282 terms. The earlier correction pass removed the correlate-of-protection analysis tag from P04-H7. It also clarified that the order of the basal water-loss measurement relative to tape stripping could not be verified from the abstract.

- **Item 14 closed.** P02-C3 describes a single sample at colonoscopy. The record provides no testing schedule. The scheduled-testing tag was removed.
- **First text pass.** The checker initially located 60 quoted fragments in observation fields and 26 in source files. The first repairs concerned C2-O3 and P05-P7.
- **Word boundaries.** Checking the beginning and end of each fragment found three singular forms inside plural source terms. These now read “global responders” (P05-H4), “serious infections” (P05-P13) and “major infections” (P05-P15).
- **Direct source check.** Nine further quotations could initially be located only in the observation text. Seven required small changes in capitalization, number or phrasing in P01-P10, P02-H3, P02-P12, C2-O3, P02-P11, P01-P8 and P04-H1. The other two had separate sources. For C3-O2 the wording comes from the [WHO web page](https://www.who.int/teams/global-programme-on-tuberculosis-and-lung-health/tb-reports/global-tuberculosis-report-2024/featured-topics/asymptomatic-tb). For P03-P5 it comes from Table E2 of the [pooled analysis supplement](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6533236/supplementaryFiles). The checker reads that table directly from the archived document.
- **Result.** All 86 quoted fragments match the named source text. The [validation report](../data/validation_report.json) identifies each match by term ID, wording variant and quotation position, counting from one. The check preserves comparison signs, punctuation, case and word boundaries. It normalizes spaces and a narrow class of superscript markup. It cannot judge the interpretation or the tags.

P06 has a separate provisional glossary. Neither it nor the source follow-up changes the denominator for the earlier dictionary checks.
