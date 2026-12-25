# Questions for human review

Start with the [source follow-up](source-update.md). It resolves or narrows some of the historical questions below. The original machine reviews overlap. A question can involve several records, and a later reader can raise it again.

## Decisions that would change how to read the pilot

1. **P01 and P05.** Does assignment to a treatment count as a specific test of the measured function when the treatment also changes other processes? Record a separate decision on mediation.
2. **P02 and P03.** Check whether the clinical outcome definitions, tissue measurements and observation windows are comparable before treating different estimates as a conflict.
3. **P04.** Distinguish an analysis of correlates from a demonstrated correlate. Check whether the measurement precedes the event for everyone included.
4. **Across entries.** Review P01 link 5 and P05 links 1, 2 and 6. These supported links cite no HOST record in the key numbers column. Decide whether the clinical record measures the stated function, uses a proxy or lacks the measurement.
5. **P06.** The [supplement](../entries/supplement/P06-early-inflammatory-coordination.md) still needs an independent reading. Keep the original five-entry result separate.

For each decision, record the observation or link number, the source and location, the decision, the rationale, the reviewer and date. Keep the earlier machine assessment available.

## Link questions

These are short paraphrases of the link-specific concerns in the original rechecks. The table preserves the original finding. An unlisted row may still have limitations. See [all links](../data/links.csv) or select a tile in the [interactive figure](../figures/links.html).

|Review |Kind |Finding      |Cites both arms |Question                                                                                                                         |
|:------|:----|:------------|:---------------|:--------------------------------------------------------------------------------------------------------------------------------|
|[P01 #2](P01-recheck.md#remaining-concerns)|L3   |inconclusive |No              |Did the blood measurement come before the risk period? Could requiring treatment through month 18 exclude early deaths?          |
|[P01 #3](P01-recheck.md#remaining-concerns)|L4r  |against      |Yes             |Do adverse-event listings without counts or a clear comparison justify evidence against the proposed link?                       |
|[P01 #5](P01-recheck.md#remaining-concerns)|L3   |supports     |No              |How was the reported odds ratio coded? The authors’ interpretation cannot be checked from the printed estimate alone.            |
|[P01 #6](P01-recheck.md#remaining-concerns)|L2   |inconclusive |No              |Does the cited family actually show an intervention effect on periodontal disease?                                               |
|[P01 #7](P01-recheck.md#remaining-concerns)|L3   |not reported |No              |Was a person-level analysis published? The primary tables report group results and a later account describes an association.     |
|[P02 #1](P02-recheck.md#remaining-concerns)|L3   |inconclusive |No              |Do exclusions after treatment began compromise the population at risk? The adjusted comparison includes more than one diagnosis. |
|[P02 #5](P02-recheck.md#remaining-concerns)|L3   |against      |No              |Does an interval spanning no association justify the “against” rating? Check the score unit and range.                           |
|[P03 #1](P03-recheck.md#remaining-concerns)|L1   |supports     |Yes             |How much support should a nominal water-loss finding give a clinical result from other trials?                                   |
|[P03 #6](P03-recheck.md#remaining-concerns)|L1   |against      |Yes             |Are the clinical definitions comparable? One estimate is unadjusted and includes herpes infections.                              |
|[P04 #5](P04-recheck.md#remaining-concerns)|L3   |inconclusive |No              |Did every qualifying zoster case occur after the blood test? Individual case dates are unclear.                                  |
|[P04 #7](P04-recheck.md#remaining-concerns)|L3   |supports     |Yes             |Did measurement precede the event? The abstract lacks the model details and precision needed to judge support.                   |
|[P04 #8](P04-recheck.md#remaining-concerns)|L1   |against      |Yes             |Can a cross-trial contrast distinguish evidence against the link from differences in age and follow-up?                          |
|[P05 #3](P05-recheck.md#remaining-concerns)|L2   |inconclusive |Yes             |Should the two trials receive separate ratings? Only one reports a trough measurement and the other reports little detail.       |
|[P05 #5](P05-recheck.md#remaining-concerns)|L3   |inconclusive |Yes             |Which comparisons establish time order? One outcome is a treatment decision and another comparison lacks temporal ordering.      |
|[P05 #6](P05-recheck.md#remaining-concerns)|L3   |supports     |No              |Does support extend to both antibodies? The reported Danish model retained IgA alone.                                            |
|[P05 #7](P05-recheck.md#remaining-concerns)|L2   |inconclusive |No              |Does either family estimate both outcomes after the same perturbation? A between-study relation cannot establish this.           |

## Original review prompts

Generated by `tools/pilot_summary.R` from the adjudication and recheck stages in [the review data](../data/verification_results.json). The two columns describe different stages. Their counts must not be added as distinct errors.

| Entry | Questions from adjudication | Concerns from recheck | Original reviews |
|---|---:|---:|---|
| [P01](../entries/P01-neutrophil-supply.md) | 8 | 6 | [Adjudication](P01-adjudication.md) · [Recheck](P01-recheck.md) |
| [P02](../entries/P02-intestinal-immune-regulation.md) | 10 | 10 | [Adjudication](P02-adjudication.md) · [Recheck](P02-recheck.md) |
| [P03](../entries/P03-skin-barrier.md) | 12 | 11 | [Adjudication](P03-adjudication.md) · [Recheck](P03-recheck.md) |
| [P04](../entries/P04-immune-recall-after-transplant.md) | 11 | 8 | [Adjudication](P04-adjudication.md) · [Recheck](P04-recheck.md) |
| [P05](../entries/P05-antibody-function.md) | 12 | 10 | [Adjudication](P05-adjudication.md) · [Recheck](P05-recheck.md) |
| All | 53 | 45 | |

### P01

**Adjudication**

1. Is the level L4 or L3? Adopted L4: filgrastim is an intervention on the neutrophil lineage itself, compared with observation, and section 10 sends its other effects to certainty. Both readers held L3 because filgrastim also changes cell function; if the count-plus-dose marker is also rejected, L2. Needs a ruling on 'specifically' in section 4: specific to the lineage, or to the count alone.
2. Does reading both arms change the claim? Adopted: added evidence only, because the limits are visible in the PATHOGEN arm alone. Both readers said narrower claim. Needs a ruling on whether a caveat carried by one arm's own records counts as a change.
3. Is the count contrast in P01-H2 (median 6.10 vs 0.21 x 10^9 cells/L) randomized? Left disputed: the treated group may be the immediate arm over 4 months or all treated patients after crossover. Needs Dale 1993 (Blood 81:2496), Table 2 and patient disposition; PMC4120868 is not open access through the API.
4. Are the trial and the international registry one study family? Adopted: two labels, counted once for replication. The independent reader used one family. Needs a rule for a registry that continues a trial and adds later enrollees.
5. Is WHIM syndrome inside the setting? Adopted: no; the blinded mavorixafor trial (P01-C3) is context. One report calls WHIM syndrome 'a type of SCN'. If inside, it adds a blinded L4r test whose prespecified infection score did not differ and raises the question of +D.
6. Do the more frequent upper respiratory and urinary tract infections with filgrastim (P01-P3) earn +D? Adopted: no, a composite and two adverse-event terms are not comparable results. Needs the counts and exposure time in Dale 1993.
7. Do P01-H5, P01-H7 and P01-H8 belong in HOST? Adopted: yes, as host measurements, though none follows an investigator-assigned perturbation. The alternative is CONTEXT under the strict wording of section 1.
8. What does 'OR, 0.76' mean in P01-P10 (Sicre de Fontbrune 2015)? Reported as printed; the abstract uses OR for overall response one sentence earlier, and the direction is taken from the authors' words and a review. Needs the regression table in the full text.

**Recheck**

1. Front-matter L4: section 4 requires that 'a mechanism was tested' by an intervention that manipulates the measured function 'specifically'. P01-C1, the record cited for specificity, reports effects on end-cell functions and a dose-related rise in monocytes. On the plain wording the level is L3, as both readers said. Left for the human adjudicator.
2. Link 2 (L3): the two-group comparison needs the patient to be on treatment through month 18, the start of its follow-up is not stated, and the dose model starts follow-up inside the count window. So it is not established that the measurement comes before the event or that the risk set is full.
3. Link 3 'against' rests on a 5% adverse-event threshold with no counts or test, and the comparison may be after against before filgrastim; 'inconclusive' is arguable. Link 5 'supports' rests on the authors' words, while the only printed estimate ('OR, 0.76', coding unknown, no interval) points the other way on its face.
4. Link 6 is labelled L2, but the row contains no group-level perturbation effect on periodontal disease. Link 7 'not reported' may be wrong, because Dale 2022 attributes the analysis to the unreadable 1993 report.
5. link_summary lists links 1 to 3 and leaves out link 4 (L4r supports) and link 5 (L3 supports). METHOD gives no rule for what it must contain.
6. Owner reading, not fixed: the 0.81% per year sepsis-death hazard in the Bottom line has no comparator; 'The link was tested by intervention' does not say which link; the prose is about 2260 words against a target of about 2000.

### P02

**Adjudication**

1. Base level, L3 or L2. Adjudicator: L3, because two cohorts relate a score taken before the event to later events in the same people with the full risk set [P02-P10, P02-P12] and section 4 does not say the measurement must be the drug's effect on tissue. Independent reader, and the draft by implication: L2, because the score is clinical, was taken before the drug, and the Li 2025 outcome is mostly carriage. Settled by a rule on whether a baseline proxy score counts as the L3 measurement.
2. +D. Adjudicator, drafter and reader keep it because directions and published conclusions differ and one unadjusted interval excludes no difference. The auditor's flag and the reader's stated doubt: drop it, because adjusted intervals overlap and definitions differ. Settled by a definition of 'comparable results' and of 'disagree'.
3. Type of the sentence that changes. Drafter and reader: narrower claim. Adjudicator: added evidence only. Settled by a person judging whether the cohort null would in practice be read as the drugs acting alike on the gut.
4. L2 for C. difficile in VARSITY. One view: the family earns L2 because it reports healing and infections by arm. The other: two serious terms, possibly one person, are no comparison, so the C. difficile link is L1. Settled by the full adverse-event table of Sands 2019.
5. Finding 'against' for link 5 (baseline Mayo score and serious infection, HR 0.96, 0.82 to 1.12) [P02-P12]. Other view: with a narrow range of scores, an unprinted unit and an event that is not enteric, 'inconclusive' is fairer. Settled by the Colombel 2017 methods.
6. Pooled odds ratios in Li 2025 mix UC with Crohn's disease, and 130 of the 144 people in remission had Crohn's disease. Only 0 of 14 vs 23 of 188 is UC-only. A UC-only model, perhaps in the unreadable supplement, would settle whether link 1 is usable.
7. Huang J 2026: the definitions in P02-C2 are inferred from a companion paper, the direction of the hazard ratios is inferred from the title, and the cohort may share patients with Li 2025. The full text of the UC paper (doi:10.1016/j.dld.2026.10.007) settles all three.
8. Arm of P02-H6 and P02-H7: kept as HOST by result type; the other view is that a drug chosen by treating physicians is not a perturbation imposed by investigators (METHOD section 1). Neither record is used for the level.
9. IgA sentence in P02-H4: it can mean IgA followed the IgG pattern or IgA was similar between groups. The Wyant 2015 full text settles it. The entry relies on neither reading.
10. Overlapping units: in P02-P6 and P02-P7 a person can appear in both groups, and in P02-P9 a person can contribute more than one episode. The effect on the intervals is unknown.

**Recheck**

1. Base level L3 is a judgement. The L3 measurement is a clinical activity score taken before the drug, not tissue healing on treatment; the events are a positive test (mostly without symptoms) in Li 2025 and serious infection of any kind in GEMINI. Drafter and independent reader both gave L2+D. METHOD section 4 as written allows L3, so it was left.
2. Link 5 Finding 'against' (HR 0.96, 0.82 to 1.12): the interval includes no relation, the unit of the ratio is not printed, and the range of baseline scores is narrow. 'Inconclusive' is defensible. Left as set, with the reason now in the row; already item 5 for the human adjudicator.
3. +D: the Bottom line says no difference is shown after adjustment and also that results are discordant. The discordance rests on one unadjusted interval, one weighted severe-CDI interval from 11 events, and three raw listings pointing the other way. Whether these are 'comparable results' is undecided.
4. Li 2025 as a full risk set: people who stopped vedolizumab within 14 weeks for insufficient efficacy were excluded; the only UC-only contrast (0 of 14 vs 23 of 188) has no test; the printed odds ratios pool Crohn's disease.
5. Xu and Xie 2026: which activity score was used ('Modified Mayo Score', threshold 11, cited reference titled as an endoscopic score) cannot be settled from the snapshot.
6. Alternative explanation 5 sets 5.6 per 1000 patient-years beside 10.89 per 100 person-years; the reader must convert units.
7. Type of 'the sentence that changes' is 'added evidence' against two readers who typed it 'narrower claim'. Unchanged.
8. PATHOGEN prose says the Swedish C. difficile episodes were 'among hospital admissions' while Open questions still asks whether all were admissions.
9. Not checked: the 'Independent reading said' column of the Reconciliation log (readings/ was off limits for this pass) and the body of Alghamdi 2024.
10. The Bottom line PATHOGEN bullet is now four sentences, longer than the one or two the template asks for.

### P03

**Adjudication**

1. Base level (judgement). Drafter and independent reader: L1, because the trials with a barrier readout list only two to four skin infection events. Adjudicator: L2, because the method sets the level by kind of evidence, whatever it showed. Settled by: a rule in METHOD section 4 on whether an adverse-event listing counts as reporting the effect on clinical events. If it does not, the level is L1.
2. +D (judgement). Drafter: +D, controlled estimate disagrees with open-label studies. Reader: no D, headline results agree. Adjudicator: +D, because open-label results of the same design disagree on non-lesional skin. Settled by: a definition of 'comparable results' and a rule on whether the disagreement must lie in the results that carry the level.
3. Type of change (judgement). Both readers: narrower claim. Adjudicator: added evidence, because only the authors' bridging sentences fall. Settled by: a rule on which 'Before' sentence is scored, the arm's own claim or the authors' interpretation.
4. Weight of the day 42 TEWL result (judgement). Entry: a modest effect. Reader: possibly chance. Adopted: nominal, at two of six visits. Also open: whether the day 3 difference is noise, as the authors treat it. Settled by: a second placebo-controlled trial, or ADRN-09 supplement Tables E1 and E5.
5. Rescue treatment (judgement). Entry: an alternative explanation for fewer infections. Reader: either direction. Adopted: direction unknown, as the source says. Settled by: an analysis that censors at rescue use, which the source does not report.
6. Comparison across drugs (judgement). Entry: the drug with the larger water-loss fall belongs to the class with more recorded skin infections. Reader: TEWL improves with either drug. Adopted: kept as link 6, against, low certainty. Settled by: full text of Chang 2025 and adjusted estimates from the BioDay registry.
7. Finding label of link 1. Adjudicator: 'supports' with low certainty. A stricter reader could write 'inconclusive' because the TEWL result is nominal. Settled by: a rule for the label when one side of an L1 link is a nominal result.
8. Day 3 size of the S. aureus difference (P03-H4, disputed). Registry: ratio 0.28. Article: 'approximately 7.5-fold'. Settled by: Figure 3 of Simpson 2023 or its supplement.
9. Adjudicated endpoint (P03-P3, disputed). Source: denominators of seven trials with data for six. Derivation at adjudication: events of six trials over the person-time of seven. Settled by: the authors or the trial reports.
10. BALISTAD non-lesional skin (P03-H10). Title of Bissonnette 2025: non-lesional barrier function restored. Registry record: no clear non-lesional fall (-0.7, SD 12.3 at week 16). Settled by: the full text of Bissonnette 2025; also whether Berdyshev 2022 reports the same study.
11. Filaggrin studies (P03-P9, P03-P10). Drafter: natural experiment for the function. Reader: not used. Adjudicator: kept, outside the dupilumab setting, not counted toward the level. Settled by: a decision on whether they belong here or in an entry of their own.
12. Marko 2024 and Fleming 2018 (P03-P13, P03-P14). Auditor: own family strings with a note that they are not independent populations. Alternative: fold into the adult pool family. Settled by: their lists of included trials.

**Recheck**

1. Base level L2 is a judgement that differs from both earlier readers (L1). It rests on counting a registry adverse-event listing by arm (5% threshold, no test) as reporting the effect on clinical events; in ADRN-09 the window includes open-label dupilumab in both arms, and in EXPLORE the readout is a proxy and the window includes 16 weeks after treatment. Not changed, because the definition does not plainly require either level.
2. +D is weaker than worded. BALISTAD posts no interval or test for the non-lesional change (-0.7, SD 12.3, 26 patients). Derived at recheck as mean ± 1.96 × SD/√n, about -5.4 to 4.0 g/m²/hour: this includes the Granada fall (11.87 to 8.25) and excludes only the PELISTAD falls in children (-8.07 to -11.28 by spot). Whether that is a disagreement between comparable results is a judgement.
3. Link 1 Finding 'supports' rests on a nominal TEWL result; link 6 Finding 'against' rests on one P value from an abstract and an unadjusted registry estimate that includes herpes, so 'inconclusive' is also defensible. Both left as adjudicated.
4. link_summary names three of seven link-table rows; the second L2 family (row 4) and the 'against' row (row 6) are not in it. METHOD.md does not say whether it must list all rows.
5. P03-P3 stays disputed: the person-time part of the derivation holds for event rates (Table E3) and cannot be shown for the patient-level row of Table 1 that the Bottom line cites.
6. P03-H4 stays disputed (registry ratio 0.28 against the article's 'approximately 7.5-fold').
7. Records of the two pools give the perturbation as 'Assigned dupilumab' while their population field says analysed by treatment received (P03-P1 to P03-P7, P03-P15 to P03-P17). The entry text was corrected; the records were left.
8. EXPLORE lists post procedural infection in 2 of 27 dupilumab and 0 of 27 placebo participants; it is not counted as a skin infection term and the registry does not name the procedure. Link 4 stays inconclusive either way.
9. Type of change 'added evidence' against 'narrower claim' from both earlier readers is a scoring-rule question, not rechecked as fact.
10. verification/P03-adjudication.md still carries pre-recheck wording ('no change in non-lesional water loss', 'assigned'); it was not edited.
11. The pooled-analysis supplement is cached only as an archive without a text extract, so the validator cannot test statements resting on Tables E1 to E7. It was read here by extracting the docx to the scratch directory.

### P04

**Adjudication**

1. Level. Entry and adjudicator: L4, because a correlate-of-protection model exists for antibody in autologous transplant recipients (V212-001) and section 4 ranks by kind of evidence whatever the test showed. Reading: L2, because the named trial has only group-level evidence. Settled by a ruling on whether 'setting' means the population or the index trial, and on whether an exploratory model its authors call not robust counts as formal. No +D was added; it would apply if results from other populations, or links 1 and 4, count as comparable results that disagree.
2. Finding for link 2 (V212-001 antibody model). Adopted: inconclusive. Alternative: against, as the entry read it ('did not account for protection') and as the reading's summary sentence reads ('found nothing'). Settled by the Boeckh 2020 supplement or the authors on which titres entered the time-varying covariate, or by an analysis limited to titres after the last dose.
3. Findings for links 4 and 5. Adopted: link 4 against, link 5 inconclusive. Alternatives: link 4 inconclusive, because the efficacy intervals overlap and efficacy was numerically lower where antibody responses were rare; link 5 supports, because spot counts were lower in later cases in both arms. Settled by a rule in section 10 that separates against, inconclusive and supports, and for link 5 by a model with intervals.
4. Kind of link 7 (Hata 2002). Adopted: L3, as both readers had it. Alternative: L4m, because the abstract reports risk per unit of the index and a protective threshold. The level does not depend on it. Settled by the full text: the model, and whether the vaccine effect was estimated with and without the marker.
5. Type of the two-arm change. Adopted: added evidence. Alternative: narrower claim (the drafter, and the reading for its second sentence). Settled by a rule on what the before-sentence must be, and on whether a cross-trial contrast (link 8) can narrow a claim.
6. Is the vaccine itself an L4 intervention? Adopted: no; it is the HOST perturbation, so its effect on zoster is link 1 (L2). Alternative: the vaccine manipulates recall specifically, which would make the randomized result an L4r link that supports, with the caveat that it also delivers an adjuvant and may act through a first response. Settled by a ruling on section 4.
7. Link 8 (response rate against efficacy across trials). Adopted: L1, against, low certainty. Alternative: not a link, because the trials differ in age, follow-up and baseline risk. Settled by absolute frequencies from both trials on one assay, which are in figures and supplements not read.
8. Arm labels. P04-H6 and P04-H8 relate a host measurement to natural zoster and stay HOST as drafted; P04-H11 is a natural-history measurement under HOST. Different-population results are CONTEXT in P04-C1 to P04-C3 but HOST in P04-H8 and PATHOGEN in P04-P11. Settled by a ruling on section 1.
9. Registry and label intervals for efficacy: 55.56 to 77.53 against 55.5 to 77.6. Kept as not disputed; a companion abstract (Curran 2019) agrees with the registry. Settled by Table 2 of the JAMA article.
10. JAMA full text (Bastidas 2019 PDF). A person should check the Open questions rows for P04-P3, P04-P4 and P04-P6, the Table 2 person-year totals, the minimization factors, and whether prior varicella or VZV infection was an entry criterion, as Marra 2024 lists it and the registry does not.
11. Abstract-only imports. The response rates in P04-H10 come from a meta-analysis table with at least one misprinted cell and need the Blood article. P04-H11 needs the transplant type and the timing of reactivation. P04-P11 needs the method behind its relative risk.

**Recheck**

1. Links 5 and 7 (L3) need the measurement to come before the event. Boeckh 2020 groups people by 'confirmed HZ during the trial' and does not date cases against the visit about 28 days after dose 4. Hata 2002 was read as an abstract only.
2. Link 7's 'supports' rests on an abstract with no interval, event count or model; 'inconclusive' is defensible.
3. Link 8's 'against' (L1) rests on a cross-trial contrast with different age, follow-up and baseline risk.
4. Front-matter L4 depends on how 'setting' and 'formal' are read, as the adjudicator states. The index vaccine has only L2 evidence, and the Bottom line heading does not say so.
5. Reading 67.1% as a sub-cohort figure is an inference: Dagnew 2021 says 'entire study population'. Its humoral ATP cohort being a subset (line 93) and the width of Marra's interval support reading it as 55 of 82.
6. The Bottom line's '0.0% of placebo recipients' comes from '0.0% across underlying diseases' plus Marra's restatement. The age-cohort text says '20.0% or lower'.
7. The HOST bullet sets 67.1% (according-to-protocol sub-cohort) beside 14.2% (efficacy cohort). Both cohorts are named, but a reader may compare them as like with like.
8. P04-P3, P04-P4 and P04-P6 still carry numbers seen only through a fetch tool, marked unverified. The JAMA PDF checks remain for a person.

### P05

**Adjudication**

1. Type of change: both machine readers wrote narrower claim; the adjudicator wrote added evidence, because the limits to bacterial infection and to acquired deficiency follow from PATHOGEN results alone. A rule on what the 'before' sentence may use (the start arm as first drafted, or every source in the start arm) would settle it.
2. Which component sets the level: one level, L4+D, from supplied IgG in acquired deficiency (adopted), against the view that it overstates own production (L3) and supplied IgG in inborn deficiency (L2), both with discordant results. Needs a METHOD rule for a function with more than one component, or a split entry.
3. Rung of a randomized dose comparison: drafter L4; reading and adjudicator L2 (adopted). Section 4 can be read either way; section 10 points to L2.
4. What counts as comparable for +D: a positive trial of 43 patients against a null trial of 21 was counted (P05-P9, P05-P12); a trial against a cohort was not (P05-P7, P05-P8). Needs a definition in METHOD section 4.
5. Setting: the front matter names CLL; the reading includes myeloma; the myeloma trial (P05-P13) is recorded as evidence outside the named setting. Decide whether to widen the setting. The level does not depend on it.
6. Pooled estimates disagree: RR 0.91 (P05-P14) against RR 0.49 (P05-P15) for clinically documented infection. Open both reviews for the trial lists and outcome units.
7. Full texts to open: Gale 1988 and Chapel 1994 (arm sizes, serum IgG by arm, the analysis by pneumococcal response); Eijkhout 2001 and Pruzanski 1996 (infection definitions, trough values). All four trials were read as abstracts.
8. Five adults with IgG below 3 g/l (P05-P5): the reading says low IgG alone was not sufficient for infection; the entry states what was observed and how the five were selected (adopted). Infection outcomes by IgG level in all untreated patients of that cohort would settle it.
9. P05-P8: open Supplemental Table 3 for the time window behind HR 31.91. The auditor's note that the window is not stated was reversed in part from the Results and Discussion text.
10. Weight of P05-H4 in the bottom line: it is the only measured antibody activity on replacement, but it has 29 patients and thresholds not validated against infection.
11. P05-P1: open Fig. 1 and Supplemental Table 2 for pneumonia before and after diagnosis. The Results text ('more commonly noted before diagnosis') and the Discussion (20.4% before, 'almost 40%' after) read differently; the specificity table follows the Discussion.
12. Sources left out by the cap of six imports: Lucas 2010 (needs full text), Brown 2022 and Shillitoe 2024 may deserve records.

**Recheck**

1. L4 rests on the CLL and myeloma placebo-controlled trials, but their abstracts report no serum IgG or antibody measure by arm, while section 4 asks for manipulation of 'the measured function'. This is judgement; the full texts would settle it.
2. Link 3 Finding: 'inconclusive' rests on the Dutch trial (P = 0.004) disagreeing with a 21-patient trial reported as 'N/S'. 'supports' with +D is arguable. The Toronto abstract reports no trough IgG, so that family alone would not be L2.
3. Link 7 Kind: neither the Orange meta-analysis (a between-study relation) nor the IPINET comparison (no time order) reports a perturbation's effect on both measurement and event. L2 is not a clean fit and L1 is defensible. The adjudicator flagged that section 10 has no kind for this.
4. Link 5 Kind L3 holds only for NZHS and the myeloma subgroup. The Vienna comparison has no time order, and the NZHS outcome is a treatment decision.
5. Link 6 names IgA and IgG, but 'supports' holds for IgA only. The Danish multivariable table has no IgG, and the Italian estimates are unread.
6. link_summary lists rows 1 to 3 of 8. METHOD does not say whether every row must appear.
7. The adjudicator's 'corrected (...; adjudication)' history on P05-P2, P05-P8, P05-H4 and P05-H5 was replaced by 'confirmed'. The corrections stay documented in the Reconciliation log and the post-audit stage files.
8. 'replacement supplies binding IgG' (After sentence, P05-H4) is the authors' attribution. 6 of the 29 were not on replacement.
9. P05-P16: causes of death as printed sum to 18, against 17 deaths reported.
10. P05-P5: which four asymptomatic patients were 'offered' treatment is an inference from l.116 and is labelled as such. Table 1's 4 'accepted' may differ from the 4 'offered'.

