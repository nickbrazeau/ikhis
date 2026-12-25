# P05 recheck

Recheck of the adjudicated entry `entries/P05-antibody-function.md` and `data/P05.observations.json` against `.cache/stages/post-audit/`, 2026-12-24 (UTC). I checked 6 added records, 12 changed fields in 5 existing records and 27 groups of added or changed text in the entry: 45 changes in all. All 6 added records were confirmed at source. The 12 changed record fields were all right in value, unit, denominator, contrast order, time point and population. One record locator was incomplete and was corrected (P05-P5). In the entry, 6 adjudicator changes were wrong or imprecise and were fixed: the Cochrane sentence in the Bottom line, the discordance list under Contrary evidence, a line reference in the Reconciliation log, two locators and one parenthetical. Three more Bottom line sentences were reworded for clarity under step 4. No Kind, Finding or linkage level was changed. The validator reports 0 problems.

## Changes checked

| What changed | Checked against | Verdict | Fix |
|---|---|---|---|
| P05-P12 added (Pruzanski 1996, three dose levels, CVID) | PMID8872499 abstract.txt and source.xml (affiliation) | Confirmed. 484/305, 205/170, 436/247; 1.59, 1.21, 1.77; "p - N/S"; quote verbatim | None |
| P05-P13 added (Chapel 1994, myeloma) | PMID7909099 abstract.txt | Confirmed. 0 vs 10, p = 0.002; 19 in 449 vs 38 in 470 patient-months, p = 0.019; 60 completers, p = 0.021; 54 vaccinated; no prophylactic antibiotics | None |
| P05-P14 added (Chai 2026 Cochrane) | PMC13845958 fulltext.txt l.21, 26, 28, 48, 57, 59, 74; source.xml author list | Confirmed. RR 0.91 (0.78 to 1.06; 4 studies, 353); RR 0.38 (0.16 to 0.91; 1 study, 42); RR 1.47 (0.65 to 3.33); 14 trials, 927 participants; 24 of 29 trials before 2000; four authors shared with the Victorian report (Macphail, Carrillo de Albornoz, Wood, McQuilten) | None |
| P05-P15 added (Raanani 2009) | PMID19330654 abstract.txt | Confirmed. RR 0.45 (0.27-0.75), RR 0.49 (0.39-0.61), RR 1.36 (0.58-3.19); 9 trials, 3, 3 and 2 per estimate | None |
| P05-P16 added (Winkelstein 2006) | PMID16862044 abstract.txt; PMC10354121 l.46 (legacy dataset excluded from USIDNET report) | Confirmed. 201 patients, 66 physicians, 70/62/60%, 14 of 201 and 3 of 80 dead, enterovirus n = 6 | None |
| P05-H8 added (Wolf 2015) | PMC4313720 fulltext.txt l.28, 133, 146, 148, 151, 164, 167 | Confirmed. 1 of 10; 5/26; overlap about 25%; median follow-up 3.8 years (0.3-9.8); comparators n = 39 and 16 | None |
| P05-P2 result and limits (fall in pneumonia after replacement) | PMID21365217 abstract.txt | Confirmed; quotes verbatim | verification set to confirmed |
| P05-P5 population (excluded if replacement began within 6 months) | PMC6652801 l.49 | Confirmed | None |
| P05-P5 result (offered vs accepted; none of the asymptomatic developed recurrent infections; reading of the four offered; 10/55 vs 20/48) | PMC6652801 l.70, 111, 116, 192, 208 | Confirmed. The reading of which four asymptomatic patients were offered treatment is labelled as the adjudicator's | None |
| P05-P5 timing (96 and 85.1 months in the 55 and 48 not accepted; 55 and 75.7 months to treatment) | PMC6652801 l.74; Table 1 l.78, 82, footnote l.97 | Confirmed | None |
| P05-P5 uncertainty (log rank p = 0.0147; p = 0.006) | PMC6652801 l.114, 192 | Confirmed | None |
| P05-P5 limits (consensus rule, selection of the five) | PMC6652801 l.59, 116, 118, 223 | Confirmed | None |
| P05-P5 locator | Sections that now supply the result | Incomplete. Figure 1 and 4 legends, the exclusion criterion and the 'Transient Hypogammaglobulinemia of Adulthood' and 'Long Term Clinical Outcomes' sections were not named | Locator extended; verification `corrected (locator; recheck)` |
| P05-H5 timing | PMC6652801 Table 1 l.78, 82 | Confirmed | verification set to confirmed |
| P05-P8 result, uncertainty, locator (HR 31.91 window; 0.075 vs 0.001 per person-month, CI printed 0.067-0.838) | PMC12597636 l.183, 187, 207 | Confirmed | verification set to confirmed |
| P05-H4 limits (sampled before each infusion; one OPA-protected patient; two thresholds) | PMC8287634 l.63, 87, 97, 193, 228 | Confirmed | verification set to confirmed |
| Front matter: link_summary, status | Link table rows 1 to 3 | Matches rows 1, 2 and 3 in Kind, Finding and families | None |
| Bottom line HOST (P05-H8 clause; P05-H4 "29 patients, 23 on replacement, sampled before an infusion") | P05-H8, P05-H4 records | Numbers right. The H8 clause gave no comparator for "slightly higher" | Reworded with the comparator (step 4) |
| Bottom line PATHOGEN, Cochrane clause | P05-P14; PMC13845958 l.59 | Imprecise. "at least one infection" for "at least one clinically documented infection", and no population, set beside CLL and myeloma trials | Outcome, population and 4 trials, 353 participants added |
| Bottom line PATHOGEN, Finnish clause (65 vs 12) | P05-P4; PMC7112312 l.26 | Numbers right; denominators of 12 patients and 11 spouses missing | Denominators added (step 4) |
| Bottom line INTEGRATION | P05-P7, P05-P13, P05-H5 | Numbers right. "did not differ significantly between outcome groups" did not name the groups | Groups named and the treatment criterion stated (step 4) |
| HOST prose, CVID paragraph (P05-H8; "did not increase significantly") | P05-H8; PMC8527979 l.181 | Confirmed | None |
| HOST prose, concentration paragraph (thresholds not validated) | P05-H4 | Confirmed | None |
| HOST table rows P05-H4 and P05-H8 | Records | H8 row said "(no tests)", but the source reports total immunoglobulin as significantly lower in CVID (l.148) | "(no tests for these counts)" |
| PATHOGEN prose: registries paragraph; CVID cohorts; CLL and myeloma; concentration | P05-P1, P05-P16, P05-P2, P05-P5, P05-P6, P05-P7, P05-P13, P05-P14, P05-P15, P05-P8, P05-P9, P05-P12 | Confirmed | None |
| PATHOGEN table rows P05-P2, P05-P5, P05-P12 to P05-P16 | Records and snapshots above | Values confirmed. P05-P5 row locator lacked Methods and Figure 1 legend | Locator extended |
| Specificity signature, 7 added rows (P13, P15, P2, P14, P12, P16, Lucas 2010 line) | Records; PMID20471071 abstract ("viral and fungal infections were rare") | Confirmed. Lists kept apart; the not-different rows are reported results (P14 "little to no difference", P12 "p - N/S") | None |
| Level and reason | METHOD sections 4 and 10; link table | Consistent with front matter and Bottom line (L4+D); sub-levels match rows 3, 5, 6, 8 | None |
| Link table rows 1 to 8 | Records | Every number matches its record. Kinds and Findings fit the definitions or are matters of judgement (see Remaining concerns) | None |
| Note on P05-H4 having no row | Entry | Consistent | None |
| Each arm read alone; sentence that changes | Records | Numbers and citations right. Type "added evidence" is a judgement, logged for the human adjudicator | None |
| Alternatives table, 4 changed rows (T cells, selection, era, prophylaxis) | P05-H2, P05-H7, P05-H3; PMC12597636 l.187, 207; PMC13845958 l.74; PMID7909099 | Confirmed | None |
| What would move this up | Entry; NCT05645107 not rechecked (unchanged claim) | Consistent | None |
| Contrary bullet 1 (propensity-matched US database analysis) | PMC11534992 l.56 | Confirmed | None |
| Contrary bullet 2 ("three discordant pairs", including the pooled analyses) | Level and reason; link table | Inconsistent. Level and reason gives four discordances (dose trials, trough and pneumonia, vaccine response, routine-care CLL) and does not count the pooled analyses; one "pair" has three members | Rewritten to list the four discordances by link row, with the pooled analyses noted separately |
| Contrary bullets 3 to 6 (five adults; trough; opsonophagocytic; XLA) | PMC6652801 l.116-118, 223; P05-P10, P05-P2; PMID20471071; P05-H4; P05-P1, P05-P16 | Confirmed | None |
| Expert assessment, added scope sentence | IDSA text files: no statement on inborn antibody deficiency or immunoglobulin replacement; only hits are the rituximab line (viral, l.554) and unrelated IEI mentions | Confirmed | None |
| Study families, 8 changed or added rows | PMC10354121 l.46; PMID2901668 author list (Chapel HM); author lists above; PMC10936547 header (PMID 18843719, Raanani group) | Confirmed | None |
| Dictionary, 5 changed or added rows | PMID8872499; PMID7909099; PMID19330654; PMC13845958; PMC4313720 l.133 | Confirmed | None |
| Open questions, 7 added rows | Records | Consistent | None |
| Audit trail additions | manifest.json access levels (PMC13845958 and PMC10936547 front matter only; PMC4313720 full text) | Confirmed | None |
| Reconciliation log, evidence column | Snapshots at the cited lines | One wrong reference: NZHS Table 1 is at l.77-98 and the observation-period row at l.82, not "l.76-81" | Changed to "Table 1, l.77-82" |
| Reconciliation log, Not imported and For the human adjudicator | PMID20471071 and records | Consistent with the entry | None |

## Consistency

| Check | Result | Fix |
|---|---|---|
| Every number in the Bottom line has an observation id and equals its record | Yes, after the edits: H2, H8, H4, P7, P13, P14, P4, H5 | Cochrane outcome wording and Finnish denominators added |
| Front-matter linkage, Bottom line level and "Level and reason" | All L4+D | None |
| link_summary against the link table | Three items match rows 1, 2 and 3 exactly. Rows 4 to 8 are not in the summary | None (see concerns) |
| Kind fits definition | Rows 1, 2 (L4r), 4 (L2, MGB family reports both IgG and infection), 6 (L3) and 8 (L1) fit. Rows 3, 5 and 7 are judgement calls | None changed |
| Finding fits numbers | Rows 1, 2, 6 have intervals or P values that exclude no difference; rows 3, 4, 5, 7 have discordant or biased results and say why; row 8 is L1 compatibility | None changed |
| Specificity signature | Three lists apart; nothing in "not different" is unreported | None |
| Discordance list | Contrary bullet disagreed with Level and reason | Fixed |
| Status and sections | status machine-verified; all METHOD section 5 sections present and in order; Reconciliation log last | None |
| Validator | `problems: 0`; P05 obs 24 cited 24; all quotes exact | None |

## Remaining concerns

- **The L4 rung rests on trials that report no host measurement.** The CLL and myeloma abstracts give no serum IgG or antibody activity by arm. Section 4 asks for an intervention that manipulates "the measured function". Both readers and the adjudicator gave L4; the full texts would settle whether IgG was measured.
- **Link 3 Finding.** The Dutch trial alone supports a dose effect (P = 0.004); "inconclusive" rests on disagreement with a 21-patient trial reported only as "N/S". A reader could argue for "supports" with +D. Also, the Toronto trial reports no trough IgG, so for that family alone the row would not be L2.
- **Link 7 Kind.** Neither family reports a perturbation's effect on both the measurement and the event: Orange 2010 is a between-study relation and the Italian comparison has no time order. The adjudicator noted that section 10 has no kind for this. L1 is as defensible as L2.
- **Link 5 Kind.** Only NZHS and the myeloma subgroup have time order; the Vienna comparison has none, and the NZHS outcome is a treatment decision. Labelled L3 for its strongest member.
- **Link 6 host measurement** names IgA and IgG, but the Danish model kept IgA only and the Italian estimates are unread; "supports" holds for IgA.
- **link_summary** lists three of eight rows. METHOD does not say whether every row must appear.
- **Verification field history.** The adjudicator's `corrected (...; adjudication)` values on P05-P2, P05-P8, P05-H4 and P05-H5 are now `confirmed`, because the recheck found every changed field at source. The corrections themselves remain in the Reconciliation log and in the post-audit stage files.
- **Wording of "Each arm read alone" and the After sentence:** "replacement supplies binding IgG" in P05-H4 is the authors' attribution (l.241). Six of the 29 were not on replacement, and some binding IgG may be the patients' own.
- **P05-P16 causes of death** sum to 18 against 17 deaths (14 at entry, 3 in follow-up) as printed. The record already says the abstract does not say which deaths the list covers.
- **P05-P5:** the reading of which four asymptomatic patients were offered treatment is inferred from l.116 and is labelled as such. Table 1 gives 4 "accepted", which may not equal the 4 "offered".

## Later change by the orchestrator (2026-12-24, after the final fact-check)

The recheck above reset the verification field of P05-P2, P05-P8, P05-H4 and P05-H5 to `confirmed` and shortened that of P05-P5. In the other four entries the field keeps its history (`corrected (...; adjudication; confirmed at recheck)`), so the P05 counts were not comparable. The five labels were restored from the adjudicator's own values, with "confirmed at recheck" added. No other field of any record was changed. P05 now counts 15 confirmed and 9 corrected records.
