# P01 adjudication

Adjudicated 2026-12-24 (UTC). The entry is now `machine-verified` at linkage L4 with no +D. Both readers gave L3. I raised the level because the one randomized trial compared filgrastim, an intervention on neutrophil supply itself, with observation, and the level goes to the highest kind of evidence that exists, whatever it showed. This is the main point for the human adjudicator: on a strict reading of "specifically" the level is L3. The independent reading's SHA-256 (`257a2e455a3355fcf038e06dc9e0f75ef63c4bfa95df2c0dbd87ff1d83b79b70`) matches the hash recorded before comparison. The auditor's five record changes were confirmed and none was reversed. I logged 6 differences of fact, 9 of coverage and 5 of judgement, with 13 further sourced items listed as not imported. One record was corrected (P01-P8, from the full text of a paper that the drafter and the auditor had held at abstract level) and six were added. Reading both arms adds evidence and does not change the claim. Two limits remain. The body of the 1993 trial could not be read, so the only randomized count contrast (P01-H2) stays disputed and the clinical result (P01-P1) has no event counts. The template prose is about 2150 words against a target of about 2000. The validator reports no problems for P01 and finds all 22 quotes verbatim.

## Auditor corrections checked

The auditor labelled no correction material: four are marked minor and one record is disputed. I re-opened all five at the source. Under the section 9 definition (a reader would take away a different time point, population or design), four of them are material in effect: P01-H2, P01-P2, P01-P3 and P01-P6. None was reversed.

| Obs | Auditor's change | Confirmed or reversed | Evidence |
|---|---|---|---|
| P01-H2 | Verdict set to disputed. Design and timing reworded from "randomized between-group contrast; the 4-month randomized period" to the contrast as the source words it, with the filgrastim window not stated. The ">16-fold" statement no longer called a conflict | Confirmed. Stays disputed | `URL_8c6b3babbb01`, supplement PDF p.28: "filgrastim-treated vs observed for 4 months: 6.10 (0.03–19.44) vs 0.21 (0.00–1.55) P ≤ 0.001". The same cell compares adverse events "after receiving filgrastim vs before receiving filgrastim", with splenomegaly in 29/120 against 18/123, so a pooled reading is possible. `PMC5827957`, Results: "patients who received filgrastim vs those who were observed for 4 months with no filgrastim (N = 123)". Neither settles it. The Europe PMC API returns "not open access" for PMC4120868, so the trial's own table was not read |
| P01-H7 | Uncertainty and limits: added the ANC comparison with idiopathic neutropenia (0.45 × 10^9/L, P > 0.05) and the mismatch between 15 of 23 on G-CSF (table footnote) and 14 of 15 (text). Minor | Confirmed | `PMC4484407`, Results: "no significant difference compared to IN (median = 0.45 × 10^9/l, range = 0–2.9 × 10^9/l, P > 0.05)"; Table 2 footnote: "15/23 patients with SCN received G-CSF therapy at sampling"; text: "14/15 received granulocyte colony-stimulating factor (G-CSF) therapy at the time of plasma sampling" |
| P01-P2 | Timing: "The 4-month randomized period" replaced by the label's wording, with the window for the filgrastim group not stated. Labelled minor; material in effect | Confirmed | `URL_e22f803a1d43`, label section 14.5: "a comparison between patients randomized to 4 months of observation and patients receiving NEUPOGEN"; "lower in the NEUPOGEN arm compared to the control arm" |
| P01-P3 | Comparator: "(the 4-month observation period)" replaced by "patients receiving no NEUPOGEN", period not stated. Limits: the restatement calls the trial's adverse events exposure-adjusted, after against before filgrastim. Labelled minor; material in effect | Confirmed | Label section 6.1: "Adverse reactions with ≥ 5% higher incidence in NEUPOGEN patients compared to patients receiving no NEUPOGEN included ... upper respiratory tract infection, and urinary tract infection". `URL_8c6b3babbb01`, p.28: "Exposure-adjusted AEs for pts after receiving filgrastim vs before receiving filgrastim" |
| P01-P6 | Timing: follow-up from month 6 applies to the Cox models only; the time scale is years on G-CSF; the start for the two-group comparison is not stated. Uncertainty: sibling result from the 2006 report added. Labelled minor; material in effect | Confirmed | `PMC2906693`, Methods: "The time scale was years on G-CSF therapy"; "Cox proportional hazards models applied to follow-up from month 6 onwards". Results: 5% (95% CI 0 to 12%) and 18% (95% CI 7 to 28%) for sepsis death |
| Prose fixes | P < .05 attached to infection-related events only; "108 of the 120 treated patients"; person-time without G-CSF; hazard kept apart from cumulative incidence; fungal "accounted for 1%" | Confirmed and kept | `PMID8490166` abstract; `URL_8c6b3babbb01`, p.28: "90% of 120 filgrastim-treated pts achieved ANC of 1.5x109 cells/L"; `PMID34340247` abstract |

The auditor's eight flags were settled as follows.

| Flag | Decision |
|---|---|
| 1. P01-H2 population | Stays disputed. The Bottom line no longer uses a causal verb for the count |
| 2. "preceded more sepsis deaths" | Removed. The sentence now gives 18% against 5% with overlapping intervals |
| 3. L3 basis in P01-P6 | Counted as evidence of the L3 kind with the finding "inconclusive" (link 2). Listed as a choice the method does not settle |
| 4. P01-H5 and P01-H7 in HOST | Kept in HOST. Neither follows an investigator-assigned perturbation. Design types are given below. For the human adjudicator |
| 5. Study families | Two labels kept for tracing, counted once for replication. For the human adjudicator |
| 6. P01-P3 comparator | Kept as the label words it. Link 3 is rated low certainty because the comparison window is not stated |
| 7. Untraced draft numbers | Sentence kept and now carries [P01-P1], whose limits field documents the draft numbers. The validator no longer lists it |
| 8. Donadieu 2011, "36 patients" | Kept in Open questions. A second discordant restatement was added from Donadieu 2005, p.51: "mild infections occurring during a 3-month therapeutic window" |

## Level

| Reader | Level |
|---|---|
| Drafter | L3 |
| Independent reader | L3, "weak", no +D |
| Adjudicated | L4, no +D |

**Reason.** Section 4 gives L4 to "an intervention that manipulates the measured function specifically". The function here is neutrophil supply. The trial compared filgrastim with observation in this setting and reported the count (P01-H2) and clinical events (P01-P1). The label calls G-CSF "lineage-specific" (P01-C1). In registry patients the lymphocyte and monocyte medians changed little while the neutrophil median was at least six times higher on G-CSF (derived, P01-H8). Section 10 defines L4r as "an intervention that restores or removes the function itself, compared with no such intervention" and sends what else the intervention changes to certainty. Under the adjudication rule the level is the highest kind of evidence that exists, whatever the test showed, and section 4 adds that a level "is not a quality score". The certainty of every link is low.

**The other reading.** Both readers stopped at L3. The independent reader wrote "G-CSF does not change the count alone" and also noted that a reader "who treats G-CSF as a specific manipulation of neutrophil supply could argue for L4". If "specifically" means the count alone and not cell function, the level is L3. If the count-plus-dose marker of P01-P6 and the abstract-only analysis of P01-P10 are also rejected, it is L2.

**No +D.** Results pointing the other way are not comparable results: two adverse-event terms against a composite in the same trial (P01-P3), periodontal disease in one family (P01-P11), and trials in another disease or of two treated states (P01-C3, Carlsson 2004, McDermott 2023).

Choices the method does not settle:

| # | Choice | Taken here |
|---|---|---|
| 1 | Whether "specifically" in section 4 means specific to the neutrophil lineage or to the count alone | Lineage. This decides L4 against L3 |
| 2 | Whether one trial can be both the L2 evidence and the L4 evidence | Yes. Link 1 notes that the trial also meets L2 |
| 3 | Whether a marker that combines count response with dose, with follow-up that starts inside the measurement window, is of the L3 kind (P01-P6) | Yes, with the finding "inconclusive" |
| 4 | Whether a count stratum at diagnosis in a partly treated cohort, read as an abstract, is of the L3 kind (P01-P10; timing not stated in P01-P4) | Yes, low certainty |
| 5 | Whether WHIM syndrome is inside "severe chronic neutropenia" | No. P01-C3 is context |
| 6 | What makes results "comparable" for +D | Same outcome type, same contrast, same setting. No +D |
| 7 | Whether a registry contrast of time on and off G-CSF, not randomized, is an L4r row | Yes, as link 4, low certainty |
| 8 | Section 4 words the L4 claim as "The study estimated the contribution of", which fits a mediation model and not a restoring intervention | The entry says "The link was tested by intervention" |

## Signalling questions

Q1 confounding by indication. Q2 same ascertainment in the groups compared. Q3 everyone at risk counted from a defined start. Q4 prespecified result. The nine observations are those cited in the Bottom line.

| Obs | Q1 | Q2 | Q3 | Q4 | Reason |
|---|---|---|---|---|---|
| P01-H1 | partly | cannot tell | partly | partly | Treatment was given to all by protocol, but this is an on-treatment summary with no concurrent comparator and the dose was adjusted toward the count. The sampling schedule is not in the abstract. The denominator of 120 comes from a restatement and excludes 3 enrolled patients. The label's main endpoint is a response class by median ANC with another denominator (112 of 123) |
| P01-H4 | cannot tell | cannot tell | no | cannot tell | The comparator is not stated. The result comes from a subset with aspirates whose size is not given, and no numbers are readable |
| P01-H2 | partly | cannot tell | cannot tell | partly | Randomized if the treated group is the immediate arm; partly before and after if it pools crossover patients. Numbers analysed and the filgrastim window are not restated. The label's main endpoint was response class, not the difference in medians |
| P01-P1 | partly | cannot tell | cannot tell | partly | Allocation was randomized, but the abstract does not name the groups or periods compared. The control was observation without placebo and how events were recorded is not readable. Numbers analysed are not stated. Infection-related events were monitored by design, but the label lists the clinical parameters as additional endpoints and the composite is not defined |
| P01-P4 | partly | cannot tell | partly | cannot tell | The inborn defect is not a clinician's choice, but time without G-CSF ends when treatment starts, which depends on infections. Abstract only: definitions, ascertainment and the start of person-time are not given |
| P01-P6 | no | partly | partly | partly | Groups are defined by response and dose, both tied to severity and to dosing decisions. One registry follows both groups; how cause of death was assigned is not described. Patients must be on treatment through month 18 to be classified, and the start of follow-up for the two groups is not stated. The cut points repeat the earlier analysis, but only the two extreme groups are reported and no test is given |
| P01-C1 | cannot tell | cannot tell | cannot tell | cannot tell | A label summary without data, methods or citations. No clinical events. The number behind each statement is not given |
| P01-P3 | partly | cannot tell | cannot tell | no | A randomized trial, but the comparison may be after against before filgrastim and not between arms. Exposure time and denominators are not given. The terms are listed because they met a threshold of 5% excess, so they are selected by result |
| P01-P11 | no | cannot tell | no | cannot tell | One kindred with no comparison group. Record review. The four patients are the surviving members of the family. Abstract only, no case definition and no count values |

## Wording fixes

Eleven overclaims and two underclaims were fixed. One further change is a matter of order.

| Before | After | Rule |
|---|---|---|
| "Assignment to filgrastim changed both the count and a composite clinical outcome at group level" (Bottom line; also Level and reason) | "with filgrastim, which acts on neutrophil production, the count was higher and infection-related events were fewer than during observation" | Causal verb only for a randomized comparison of the thing named. The count contrast in P01-H2 may pool crossover patients |
| "Granule proteins, cell migration and periodontal disease did not follow the count [P01-H6, P01-H7, P01-P9]" | "periodontal disease was present despite a normal count in one family [P01-P11]" | A claim needs the data behind it. P01-H6 has no count relation, and 4 of the 5 patients with periodontitis in P01-P9 had low counts |
| "In registries, sepsis deaths were concentrated in patients not receiving G-CSF and in poor responders"; "all 8 septic deaths occurred off G-CSF" | Removed from the Bottom line. Prose: "none of the 8 patients who died of sepsis was receiving G-CSF: 2 died before it was available and 6 were untreated by choice, and treated time was short" | Missing is not zero: no person-time on G-CSF. An interval that includes no difference is not called an increase |
| "a poor count response at high dose preceded more sepsis deaths" | "sepsis death at 15 years was 18% in poor responders on a high dose and 5% in good responders on a lower dose, with overlapping intervals" | Order in time is not established. Interval rule |
| "Filgrastim raised the count and lowered a composite of fever, infection and mouth ulcers at group level" | "In the randomized trial, counts were higher with filgrastim and infection-related events were about half as frequent as during observation" | Causal verb. The make-up of the composite is in no readable source (draft claim 10, unverified) |
| "Filgrastim raises blood neutrophil counts and marrow maturation in most patients, and the cells it yields are not fully normal" | "On filgrastim, blood neutrophil counts rose in most patients and marrow aspirates showed more maturing neutrophils. In the few patients tested, the cells were not fully normal" | Causal verb. The marrow subset has no stated size. The cell tests cover few patients |
| "Untreated severe chronic neutropenia brings frequent bacterial infection of skin, lung and mouth and deaths from sepsis. Treated patients have fewer such events" | "Without G-CSF, patients with ELANE-related neutropenia had severe infections, mainly cellulitis and pneumonia. In the trial, infection-related events were about half as frequent with filgrastim as during observation" | No organism from a syndrome: 38% of episodes were documented. Name the population. One trial's composite does not extend to deaths |
| "A count raised by G-CSF did not bring normal granule protein content or oral health [P01-H7, P01-P9]" | "Periodontal disease was present despite a normal count in 3 of 4 surviving patients of one family [P01-P11]" | Causal verb without a randomized comparison. P01-H7 compares diagnoses |
| "Increased in the filgrastim arm" (specificity signature) | "Higher in the filgrastim arm" | No counts or test behind P01-P3 |
| "the same group had more MDS/AML" | "in the same group the cumulative incidence of MDS/AML was 34% against 15%, with overlapping intervals" | Interval rule |
| "Oral disease persisted" | "Oral disease was found on treatment" | A cross-sectional examination does not show persistence |
| Underclaim. "No readable analysis estimates how much of the clinical effect passes through the count", given as the reason to stop at L3 | "The link was tested by intervention", with the limits in the next sentence | Adjudication rule for section 4: the level is the highest kind of evidence that exists, whatever it showed. This is also a judgement item for the human adjudicator |
| Underclaim. "that series does not show disease at normal counts [P01-P9]" | "four of the five patients with periodontitis had a count below the reference range and one a count within it" | Contrary evidence stated in full. `PMC3223588`, Tables I and II: one patient with periodontitis had an ANC of 5.7 against a reference range of 2.0 to 8.0 |
| Order. The HOST bullet opened with the disputed restatement | It opens with 108 of the 120 treated patients and the marrow finding, then gives the restatement and its limit | Lead with what is known |

## Imports and corrections

Six records were added, the cap. One record was corrected. Two records received a note in their limits field with the verdict unchanged.

| Obs | What | Evidence |
|---|---|---|
| P01-P8 | Corrected from the full text: access, locator, design, population, n, comparator, case definition, timing, result, uncertainty, quote and limits. Septic deaths: 8 (6 congenital, 2 cyclic), none on G-CSF; 2 before G-CSF was available and 6 untreated by choice. G-CSF received by 60 of 101 and 29 of 60. Median cumulative G-CSF 1.6 and 1.1 years | `URL_bdcd3725b83d`, journal PDF of Donadieu 2005, p.48, section "Sepsis and other causes of death", and Table 2. The fetch tool had stored the PDF without text. I extracted the text locally and saved it beside the PDF as `12018.txt`; `manifest.json` was not edited |
| P01-H2 | Note added to limits: checked again, not settled. Verdict stays disputed | `URL_8c6b3babbb01`, p.28; `PMC5827957`, Results |
| P01-P6 | Note added to limits: the paper does not say whether each patient was receiving G-CSF when the fatal infection began. Verdict unchanged | `PMC2906693`, Methods and Results |
| P01-P11 | Added, PATHOGEN. Original Kostmann family: 3 of 4 surviving patients with periodontal disease "despite normal ANC and professional dental care"; the transplanted patient had none | `PMID16584360`, abstract |
| P01-P10 | Added, PATHOGEN. 108 French adults, 50 given G-CSF: no deaths; 44 severe bacterial infections in 27 patients over a median 8.3 years; ANC below 0.2 × 10^9/L the only predictive factor, printed "OR, 0.76" | `PMID26261239`, abstract. The abstract uses "OR" for overall response one sentence earlier, so the estimate is reported as printed |
| P01-C1 | Added, CONTEXT. Label pharmacology: G-CSF "lineage-specific"; affects "selected end-cell functions"; monocyte count rose with dose in most patients | `URL_e22f803a1d43`, label sections 12.1 and 12.2 |
| P01-C2 | Added, CONTEXT. Healthy volunteers (32 young, 19 elderly): post-mitotic transit 6.4 against 2.9 days; skin chamber accumulation about 50% lower at 300 micrograms per day | `PMID8704192`, abstract |
| P01-C3 | Added, CONTEXT. Mavorixafor against placebo in WHIM syndrome, 31 people: infection score difference −4.9 (95% CI −12.6 to 2.9), nominal P = .21; annualized infection rate 1.7 against 4.2, nominal P = .007 | `PMC11251404`, Results and Table 2 |
| P01-H8 | Added, HOST. Found by the adjudicator. Registry patients with idiopathic or autoimmune neutropenia, before and on G-CSF: median ANC 0.244 and 2.400 (onset under 10 years), 0.407 and 2.580 (over 10 years); lymphocyte and monocyte medians changed little | `PMC5380401`, Table 1 |

Design type of each HOST record:

| Obs | Design type |
|---|---|
| P01-H1, P01-H2, P01-H3, P01-H4 | Drug effect measured in treated patients (randomized trial) |
| P01-H5, P01-H8 | Drug effect measured in treated patients (registry, treatment in clinical care, no control) |
| P01-H6 | Ex vivo assay on human samples |
| P01-H7 | Natural history laboratory measurement (comparison between diagnoses; 15 of 23 on G-CSF) |

## Does reading both arms change anything

Verdict: added evidence only. Both readers said narrower claim.

| | Sentence |
|---|---|
| PATHOGEN alone | "In the randomized trial, infection-related events were about half as frequent with filgrastim as during observation." |
| Both arms | "In the randomized trial, counts were higher with filgrastim and infection-related events were about half as frequent as during observation [P01-H2, P01-P1]. Among treated patients with congenital neutropenia, sepsis death at 15 years was 18% in poor responders on a high dose and 5% in good responders on a lower dose, with overlapping intervals [P01-P6]." |

The HOST arm adds that the count was higher in the treated group, and the registry adds one imprecise person-level analysis. Neither forces a narrower sentence. The limits that both readers cite as narrowing are carried by PATHOGEN records on their own: the undefined composite and missing event counts (P01-P1), the excess of respiratory and urinary infections (P01-P3), sepsis deaths among treated patients (P01-P6) and periodontal disease at a normal count (P01-P11). The HOST findings on cell function (P01-H6, P01-H7, P01-C1, P01-C2) give a reason why the count may not carry the whole effect, but no analysis links them to events. A sceptic would say the integration here is one trial reporting two outcomes, plus one confounded cohort analysis.
