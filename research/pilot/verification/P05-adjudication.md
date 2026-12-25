# P05 adjudication

Adjudicated 2026-12-24 (UTC). The level stays L4+D, the level both machine readers gave, but on a different basis: two randomized placebo-controlled trials of donor IgG, in CLL (P05-P7) and in myeloma (P05-P13), both read as abstracts. The randomized dose comparison that the drafter counted as L4 is classed L2. The independent reading's SHA-256 is `6b794974054dd4698df73b94841f81cd424c97bf152bb5a0d5bab0b71507d0a5`. It matched the line in `readings/SHA256SUMS` before the comparison, and the reading was not edited. The auditor's one material correction (P05-P8) was confirmed for the population and reversed in part for the time window. Entry and reading differed on 4 points of fact, 16 of coverage and 5 of judgement. Five records were corrected and six added (P05-P12 to P05-P16 and P05-H8). The type of change is "added evidence", against both readers' "narrower claim". The validator shows no P05 problems: 24 records, 24 cited, no missing or weak quote, no untraced sentence. Prose is 2133 words by the validator's count, about 2115 of them in the template sections, which is above the target of about 2000. Copies of the entry and records as they stood after the audit are in `.cache/stages/post-audit/`.

## Auditor corrections checked

The audit lists one material correction, five minor ones and two added records. All were opened at source.

| Obs | Auditor's change | Confirmed or reversed | Evidence |
|---|---|---|---|
| P05-P8 (material) | HR 31.91 moved from the 524 regular users to the full cohort of 6217. "Previous month" removed, with the note "the time window for this covariate is not stated in the text". HR 1.30 labelled as the Andersen-Gill model | Population confirmed. Model label confirmed. Window note reversed in part: the Results sentence that gives HR 31.91 states no window, but the sentence before it gives rates of starting replacement "in the next 30 days" (0.075 vs 0.001 per person-month), and the Discussion says "an infection-related admission in the previous month". The record now states all three. The entry says "was associated with" and names the Discussion. Supplemental Table 3 was not opened | PMC12597636 fulltext.txt l.150, l.183, l.187, l.189, l.207 |
| P05-P1 (minor) | Case definition: "No organism confirmation" replaced by the Methods statement that pathogens were reviewed but are not reported with the counts. Limits: the Results wording on pneumonia added beside the Discussion figures | Confirmed | PMC10354121 fulltext.txt l.48, l.107, l.190 |
| P05-P5 (minor) | Limits: who the five adults with IgG below 3 g/l are, and the Discussion's statement on severe infections | Confirmed. The audit did not catch three further errors in this record, found through the independent reading (see Imports and corrections) | PMC6652801 fulltext.txt l.116-118, l.223 |
| P05-P6 (minor) | Timing: "whichever came last" added. Uncertainty: the paper prints the interval as "cumulative incidence (CI; 1.19-2.19)"; read as a confidence interval | Confirmed. Table 2A gives 1.61, 1.19, 2.19 for IgA < 0.80 g/L | URL_229a50abc046/59048.txt l.55-57, l.151, l.279 |
| P05-H2 (minor) | Unit "SFU" changed to "SFU per 10^6 cells". CVID T-cell values tied to the 26 tested. Limits point to P05-H7 | Confirmed. Table 1 prints the unit as "IFN-g SFU × 10^6 cells"; the figure legend gives N = 26 CVID | PMC8527979 fulltext.txt l.139-140, l.161, l.181 |
| P05-H6 (minor) | Limits: the infection result is now "recorded as P05-P11" | Confirmed | PMC11372570 fulltext.txt l.219, l.227 |
| P05-P11 (added) | New record: odds ratio 0.52 (95% CI 0.38-0.71) for infection, 3 months after vs before a first dose, 196 patients with CLL | Confirmed | PMC11372570 fulltext.txt l.261, Table 5 l.269 |
| P05-H7 (added) | New record: T-cell responses "defective in 30% of CVID", from the abstract | Confirmed | PMC8527979 fulltext.txt l.21 |

Flags for the adjudicator, in the audit's order:

| Flag | Decision |
|---|---|
| 1. CVID T cells after mRNA vaccine: the alternatives row gave only the group median | The row now cites P05-H7 and says the median "did not rise significantly in the 26 CVID patients tested". Its conclusion reads "Some people with CVID had defective T-cell responses". The duplicate bullet under contrary evidence was merged into this row |
| 2. Five adults with IgG below 3 g/l: does the result still belong under contrary evidence | Kept there, with the selection stated: two were not offered treatment because of excellent health, and one was symptomatic and declined it. The reading's stronger sentence was not adopted (judgement item) |
| 3. P05-P8: HR 31.91 has an unknown window | Window restored in part from the Results and Discussion. The verb is now "was associated with". Supplemental Table 3 is listed for a person to open |
| 4. P05-P11 puts the MGB family in both arms | Link 4 added: serum IgG before and after a first dose, and infection, in routine-care CLL. Kind L2, finding inconclusive, certainty low |
| 5. P05-P1: pneumonia before and after diagnosis | The audit's reading was kept. The specificity table follows the Discussion (20.4% before, "almost 40%" after). Fig. 1 and Supplemental Table 2 are listed for a person to open |
| 6. P05-P6: interval labelled "cumulative incidence" | Read as a confidence interval, as the auditor did |
| 7. L4+D rests on two trials read as abstracts, neither with measured antibody activity | L4+D kept, but the dose trial no longer carries it. It rests on the two placebo-controlled trials. The choices this required are listed under Level |

## Level

| Reader | Level | Reason given |
|---|---|---|
| Drafter (front matter after audit) | L4+D | Two randomized comparisons of more or less donor IgG: the CLL trial against placebo (P05-P7) and the dose trial (P05-P9, P05-H1). +D for trough IgG and pneumonia (P05-P10, P05-P2) and for trial against cohort in CLL (P05-P7, P05-P8) |
| Independent reader | L4+D | Placebo-controlled trials in CLL and in myeloma. The dose trial is L2. +D for two dose trials that disagree, trough IgG and pneumonia, and vaccine response as a marker |
| Adjudicated | L4+D | Randomized donor IgG against placebo is an intervention that restores part of the function itself. It was tested in CLL (P05-P7), within the named setting, and in myeloma (P05-P13), outside it. +D for four pairs of comparable results that disagree: the dose trials (P05-P9, P05-P12), trough IgG and pneumonia (P05-P10, P05-P2), vaccine response as a marker (P05-H5, P05-H8, P05-P13), and two routine-care comparisons in CLL (P05-P11, P05-P8) |

The readers agree on the level. They differ on what carries it. By sub-setting, the highest rung is L4 for supplied IgG in acquired deficiency, L2 for supplied IgG in inborn deficiency, L3 for a person's own production and L1 for XLA alone.

Choices the method did not settle:

| # | Choice | What was done |
|---|---|---|
| 1 | Which component of the function sets the level. The function has two parts: a person's own production, and supplied donor IgG | The highest was taken. L4 evidence exists only for supplied IgG |
| 2 | Which sub-setting sets the level. The entry names inborn deficiency and CLL, "examined separately" | The highest across sub-settings was taken |
| 3 | Whether polyclonal donor IgG against placebo "manipulates the measured function specifically". It supplies IgG only, with the donors' specificities and no IgA or IgM, and one source raises effects on innate cells | Accepted as L4, kind L4r. The other changes are named in the link table |
| 4 | Whether L4 needs the function to be measured. Section 4 says "the measured function"; neither trial abstract reports serum IgG or antibody activity by arm | A host measurement within the trial was not required |
| 5 | Whether a randomized dose comparison is L4. Section 4 can be read to cover it. Section 10 limits L4r to comparison "with no such intervention" | Classed L2. The drafter classed it L4 |
| 6 | Whether evidence read only as an abstract earns the level | It counts. Certainty was set to moderate |
| 7 | What counts as "comparable results" for +D | Counted: two randomized dose trials of 43 and 21 patients; a meta-analysis and a cohort on trough IgG and pneumonia; three families on vaccine response; two routine-care comparisons in CLL. Not counted: a trial against a cohort (P05-P7, P05-P8); two pooled analyses that probably share trials and may use different units (P05-P14, P05-P15) |
| 8 | Whether +D attaches to the entry when the results that earn the level agree with each other | Applied. The two L4r trials agree; the discordance sits at lower rungs and partly in another sub-setting |
| 9 | Whether a result reported as not significant earns its rung and can ground +D | Yes. The second dose trial was treated as a test at L2 and as discordant with the first |
| 10 | Which study families count as this entry's setting. The myeloma trial is outside the front-matter setting | Recorded as evidence outside the named setting. The level does not depend on it |
| 11 | No rung or kind for an association in the same people without time order, or for a relation between studies | Link 7 was classed L2, with a note |
| 12 | Evidence rule 4 puts a pooled analysis in the family of its trials. The trial lists could not be read | P05-P14 and P05-P15 have their own family labels, marked "not an independent population" |

## Signalling questions

One row for each observation cited in the Bottom line. For HOST rows, question 2 is whether the measurement was made the same way and at the same times, and question 3 is whether the analysed group includes everyone.

| Obs | Q1 | Q2 | Q3 | Q4 | Reason |
|---|---|---|---|---|---|
| P05-H2 | yes | yes | partly | cannot tell | Inborn state, and all were vaccinated. Same assays at the same two times in patients and controls. T-cell assays in 26 CVID patients, fewer than the 34 with antibody results. No registration found; the abstract's per-patient statement differs from the group median |
| P05-H8 | partly | partly | cannot tell | no | Groups were formed by diagnosis and treatment decision. Same ELISA, but the comparators are other treated patients and healthy adults from routine records. How the 10 vaccinated patients were chosen is not stated. Retrospective, with values only in figures |
| P05-H4 | partly | partly | yes | cannot tell | Replacement in 23 of 29 was a clinical choice and supplies the binding antibody. One set of sera, but the two thresholds differ in kind. All 29 at baseline. Several time points and two assays were reported; no protocol was read |
| P05-P7 | yes | yes | partly | cannot tell | Randomized. Double-blind; how infections were found is not in the abstract. Arm sizes and follow-up are not in the abstract, and a completer analysis sits beside the main one. No primary outcome is named in the abstract |
| P05-P13 | yes | yes | partly | cannot tell | Randomized. Double-blind, with no prophylactic antibiotics. Patient-months for all, but recurrent infections only in the 60 who completed. Several infection outcomes, none named as primary in the abstract |
| P05-P14 | yes | cannot tell | partly | yes | Pooled randomized trials. Certainty was downgraded for risk of bias, and the trial methods were not read. This estimate uses 4 of 14 trials and 353 of 927 participants. Clinically documented infection is a stated main outcome of the review |
| P05-P9 | yes | yes | partly | yes | Randomized crossover. Double-blind. 43 randomized and 41 completed; carry-over is not addressed in the abstract. "The primary outcome measures were total number and duration of infections" |
| P05-P12 | yes | partly | cannot tell | cannot tell | Randomized crossover. Double-blind by report, but the doses had unequal numbers of infusions and the rate is per infusion. Completion by dose is not in the abstract. No primary outcome or test is named |
| P05-P4 | yes | partly | partly | cannot tell | The immune state was not a clinician's choice; bronchiectasis in all 12 patients is a separate confounder. Spouses sampled themselves and did not attend the clinic. A defined 12 months for all, in 12 selected patients. No protocol was read |
| P05-H5 | partly | partly | no | cannot tell | The outcome groups were set by a consensus that used the vaccine response. One challenge protocol, but serotype testing depended on a pooled screening result. 43 of 59 and 54 of 61 were challenged, with serotype data in 33, 2, 25 and 8. The one test reported is in a table footnote |

## Wording fixes

Ten sentences claimed too much and three claimed too little.

| Before | After | Rule |
|---|---|---|
| "In the full cohort, a serious infection raised the hazard of starting replacement (HR 31.91, 95% CI 24.94-40.82) [P05-P8]" | "In the full Victorian cohort a serious infection was associated with starting replacement (HR 31.91, 95% CI 24.94-40.82); the Discussion places the infection in the previous month [P05-P8]" | Causal verb only for a randomized comparison. Overclaim |
| "It marks patients with more infections and lowers event counts, so it can bias either way" | "It marks patients with more infections and may also prevent some, so it can bias either way" | Causal verb without a randomized comparison of prophylaxis in this entry. Overclaim |
| "The graded relation between trough IgG and pneumonia [P05-P10] was not seen in the Italian cohort above 400 mg/dL [P05-P2]." | "A meta-analysis found a graded relation between trough IgG and pneumonia [P05-P10]; the Italian cohort found trough not significantly lower in patients with pneumonia unless it stayed below 400 mg/dL [P05-P2]." | Not significant is not absent; the abstract gives no estimates. Overclaim |
| "Assigned donor IgG reduced bacterial infections in CLL [P05-P7], and a doubled dose reduced infections of unstated type in primary hypogammaglobulinaemia [P05-P9]. ... The claim holds for supplied IgG and bacterial infection, not for a person's own antibody response or for total IgG as the operative quantity." | "Assigned donor IgG reduced bacterial infection in CLL [P05-P7] and serious infection in myeloma [P05-P13]; non-bacterial infection did not differ significantly [P05-P7], dose trials in inborn deficiency disagree [P05-P9] [P05-P12], and respiratory episodes continue on replacement [P05-P4]." | Comparable results that disagree are stated as such: a second randomized dose trial found no significant difference. Overclaim |
| "XLA abolishes the antibody response and leaves a T-cell response" | "People with XLA made no antibody to a new antigen and kept a T-cell response" | Causal verb from a before-and-after study of six patients. Overclaim |
| "replacement raises serum IgG" | "a doubled dose raised trough IgG" | Causal verb only for the randomized comparison of the thing named [P05-H1]. Overclaim |
| "Antibody deficiency comes with frequent respiratory and invasive bacterial infection" | Dropped. The PATHOGEN sentence now begins "Assigned immunoglobulin reduced bacterial infection in CLL and serious infection in myeloma" | No organism class named from a syndrome: organisms are not reported with the registry counts [P05-P1]. Overclaim |
| "T cells did not increase after mRNA vaccination in CVID and did in XLA [P05-H2]" | "After mRNA vaccination the median T-cell count did not rise significantly in the 26 CVID patients tested and rose in XLA [P05-H2]" | Not significant is not zero; the denominator is stated. Overclaim |
| "no study related measured antibody activity to infections" | "No study was found that related antibody activity measured on replacement to infections." | Missing kept apart from zero: the search was limited. Overclaim |
| "binding antibody can be present without opsonophagocytic activity"; "binding antibody on replacement was mostly without measured opsonophagocytic activity [P05-H4]" | "binding antibody on replacement came with little measured opsonophagocytic activity"; "replacement supplies binding IgG with little measured opsonophagocytic activity before an infusion in one small study [P05-H4]" | Below a threshold is not zero; time of sampling and study size stated. Overclaim |
| "Randomized supply of donor IgG changed infection counts, which tests the contribution of supplied IgG; both trials were read at abstract level." | "Randomized donor IgG against placebo tests what supplied antibody contributes, and it reduced bacterial or serious infection in two acquired deficiencies [P05-P7] [P05-P13]." | A randomized result is stated plainly, with its direction. Underclaim |
| "assigned immunoglobulin was followed by fewer bacterial infections" | "Assigned immunoglobulin reduced bacterial infection in CLL and serious infection in myeloma" | A causal verb is allowed for a randomized comparison of the thing named. Underclaim |
| "In a randomized trial in chronic lymphocytic leukaemia (CLL) there were 23 bacterial infections with immunoglobulin and 42 with placebo over one year, with no significant difference in non-bacterial infection [P05-P7]." | "Assigned immunoglobulin reduced bacterial infections in chronic lymphocytic leukaemia (CLL), 23 against 42 with placebo (P = 0.01), with no significant difference in non-bacterial infection [P05-P7], and reduced serious infections in myeloma, 19 in 449 patient-months against 38 in 470 (p = 0.019) [P05-P13]." | The Bottom line leads with what is known; the limits follow in the next sentence. Underclaim |

## Imports and corrections

Six records were added, the cap. Five records were corrected. All eleven quotes were found in their snapshots by the validator.

| Obs | What | Evidence |
|---|---|---|
| P05-P12 (new) | Pruzanski 1996. Randomized double-blind crossover of three immunoglobulin doses in 21 adults with CVID: 1.59, 1.21 and 1.77 infections per infusion, printed "(p - N/S)". A second dose trial in inborn deficiency, discordant with P05-P9 | PMID8872499 abstract.txt |
| P05-P13 (new) | Chapel 1994. Randomized double-blind placebo-controlled trial in 82 patients with myeloma: serious infections 19 in 449 vs 38 in 470 patient-months (p = 0.019); septicaemia or pneumonia 0 vs 10 episodes (p = 0.002); a poor pneumococcal response before treatment "identified patients who had maximum benefit", with no estimate | PMID7909099 abstract.txt |
| P05-P14 (new) | Chai 2026, Cochrane review. Participants with at least one clinically documented infection: RR 0.91 (95% CI 0.78 to 1.06; 4 studies, 353 participants). Serious infection at 12 months: RR 0.38 (95% CI 0.16 to 0.91; 1 study, 42 participants) | PMC13845958 fulltext.txt, abstract (PMC withholds the body) |
| P05-P15 (new) | Raanani 2009. Major infections RR 0.45 (95% CI 0.27-0.75); clinically documented infections RR 0.49 (95% CI 0.39-0.61); three trials each. Recorded by the adjudicator because it differs from P05-P14. The entry had named this source without numbers | PMID19330654 abstract.txt |
| P05-P16 (new) | Winkelstein 2006, the earlier US XLA registry of 201 patients: otitis 70%, pneumonia 62%, sinusitis 60%; disseminated enterovirus infection among causes of death (n = 6) | PMID16862044 abstract.txt |
| P05-H8 (new) | Wolf 2015. 1 of 10 CVID patients on replacement showed a slightly higher specific IgG after a new-antigen vaccine; 5 of 26 had detectable pneumococcal IgG before treatment. The groups were formed knowing the infection history | PMC4313720 fulltext.txt l.28, l.146-148, l.164 |
| P05-P2 (result, limits) | Added the abstract's statement that pneumonia episodes fell after replacement began, with no numbers | PMID21365217 abstract.txt |
| P05-P5 (population, timing, result, uncertainty, limits) | Exclusion: replacement begun within 6 months of assessment. Observation of 96 and 85.1 months belongs to the 55 and 48 patients not accepted for replacement, not to all 59 and 61. No asymptomatic patient developed recurrent infections requiring replacement; the entry's table had put 4 vs 13 under infections leading to replacement. Added: IgG reached 7.0 g/l or more in 10 of 55 vs 20 of 48 (p = 0.006); log rank p = 0.0147 | PMC6652801 fulltext.txt l.49, l.74, Table 1 l.76-98, l.111, l.116-118, l.192, l.208 |
| P05-P8 (locator, result, uncertainty) | Window of the HR 31.91 covariate restored in part; unadjusted rates added. See Auditor corrections checked | PMC12597636 fulltext.txt l.183, l.187, l.207 |
| P05-H4 (limits) | Sera were taken before an infusion. The one patient "globally protected" by the functional assay at baseline had IgG subclass deficiency and was on replacement. The two thresholds differ in kind | PMC8287634 fulltext.txt l.60, l.193, l.223, l.228 |
| P05-H5 (timing) | Observation period tied to the patients not accepted for replacement, as in P05-P5 | PMC6652801 fulltext.txt, Table 1 l.76-81 |
| Prose, contrary evidence | "A US claims analysis with matched untreated patients" now reads "A US database analysis with propensity-matched untreated patients". The source describes an integrated claims and electronic health record database | PMC11534992 fulltext.txt l.35, l.56 |
| Prose, expert assessment | Added: "Inborn antibody deficiency and immunoglobulin replacement are outside the scope of the current release." Required by evidence rule 9 | Text search of the four IDSA manuscripts for agammaglobulinaemia, common variable, CVID, immunoglobulin replacement, IVIG, immune globulin, primary immunodeficiency and inborn error: no statement on either |
| Prose cut for length | Results that left the prose and stay in the tables: one-month vaccine responders (P05-H4), virus in 30 of 54 swabs (P05-P3), registry percentages by infection type (P05-P1, P05-P16), and the odds ratio 0.52 (P05-P11). The five adults with IgG below 3 g/l (P05-P5) now appear only under contrary evidence | Entry tables; links 4 and 8 |

Not imported: Lucas 2010, Gardulf 2018, Plebani 2002, Shillitoe 2024, Brown 2022, Yang 2024, Janssen 2018, Lucane 2023, the 2008 Cochrane review, Soumerai 2024 Table 6 and Tuerlinckx 2014. The reasons are in the entry's Reconciliation log.

## Does reading both arms change anything

Judgement: added evidence only. Both machine readers wrote "narrower claim".

| | Claim |
|---|---|
| Before, from PATHOGEN alone | Assigned donor IgG reduced bacterial infection in CLL (P05-P7) and serious infection in myeloma (P05-P13); non-bacterial infection did not differ significantly (P05-P7), dose trials in inborn deficiency disagree (P05-P9, P05-P12), and respiratory episodes continue on replacement (P05-P4) |
| After, both arms | The same, with this added: what is missing is the antibody response to new antigens (P05-H2, P05-H8); replacement supplies binding IgG with little measured opsonophagocytic activity before an infusion in one small study (P05-H4); neither measurement was related to later infections |

Reasons:

1. The drafter's "before" sentence was broad: "Recurrent infection in antibody deficiency, and its fall on replacement, show what antibodies contribute." A careful reader of the PATHOGEN arm alone would not write it. The limit to bacterial infection is in the CLL trial itself (P05-P7). The limit to acquired deficiency follows from the two dose trials that disagree (P05-P9, P05-P12) and from the absence of a placebo-controlled trial in inborn deficiency. The narrowing came from reading more PATHOGEN sources, not from the HOST arm.
2. No HOST observation shows a PATHOGEN claim to be wrong. P05-H4 found little measured opsonophagocytic activity before an infusion, and the trials found fewer bacterial infections with supplied IgG. These do not conflict: the populations differ, the sera were taken at trough, and the threshold was not validated against infection.
3. No PATHOGEN observation shows a HOST claim to be wrong. A reader of HOST alone might infer from P05-H4 that replacement gives little functional protection. The study's own limits already bar that inference.
4. No observation forces a change. P05-H2, P05-H8 and P05-H4 add what the perturbation is. P05-H5 and the subgroup in P05-P13 bear on a person's own production and disagree with each other.

A sceptic's summary: the arms meet at L4 through an assignment, not through a measured host quantity. Neither trial abstract reports serum IgG or antibody activity by arm, and no study was found that relates antibody activity on replacement to infections. The join between the arms is therefore weaker than the level suggests, and the link table shows this row by row.

## HOST design types

One type per HOST record, from the list in step 9 of the adjudication task.

| Obs | Design type | Note |
|---|---|---|
| P05-H1 | drug effect measured in treated patients | Trough IgG on a doubled against a standard dose, randomized crossover |
| P05-H2 | vaccine response in vivo | Antibody and T cells after an mRNA vaccine |
| P05-H3 | vaccine response in vivo | Plasmablasts and T cells after influenza vaccine |
| P05-H4 | vaccine response in vivo | The record also holds the baseline result used in the Bottom line: a functional assay on sera from patients mostly on replacement. One type does not describe both |
| P05-H5 | vaccine response in vivo | Vaccine challenge in untreated adults with low IgG |
| P05-H6 | drug effect measured in treated patients | Serum IgG before and after a first replacement dose, not randomized |
| P05-H7 | vaccine response in vivo | T-cell response after an mRNA vaccine, from the abstract |
| P05-H8 | vaccine response in vivo | The record also holds antibody levels before treatment, a natural history measurement |
