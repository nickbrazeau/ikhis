# P03 source audit

Audit date 2026-12-24 (UTC). I checked 16 records and added 7, so the file now holds 23. Seventeen are confirmed (10 of the original 16 and the 7 added). Four are corrected, all minor. Two are disputed. None is unverifiable and none had a material correction. Every value, interval, P value and denominator in the 16 original records was found digit for digit in a snapshot, with arms in the stated order. The most important finding is about selection, not transcription. The Bottom line gave the day 42 difference in lesional water loss and said *S. aureus* "had already fallen at day 3". The same registry table shows a lesional water-loss difference at day 3 that is larger than the day 42 one (-9.53 against -7.99, both P<0.05), and the *S. aureus* ratio at day 7 has an interval that includes 1. The claim that the barrier change came after the fall in *S. aureus* therefore rests on setting aside one day 3 result and keeping the other. The Bottom line now states both. Second, the two snapshots of ADRN-09 disagree on the size of the day 3 *S. aureus* result (registry ratio 0.28, article "approximately 7.5-fold"), and the adult pooled analysis does not say whether its adjudicated endpoint covers six trials or seven. Both records are marked disputed.

Snapshots are under `research/pilot/.cache/sources/`. Line numbers refer to `abstract.txt`, `record.txt` or `fulltext.txt` in the folder named. The Eichenfield supplement exists in the cache only as a zip (`URL_2ba9704dd39f/supplementaryFiles`). I unpacked it in the session scratchpad and read the file `40257_2019_445_MOESM2_ESM.docx` as text. Nothing was written to the cache. No source had to be fetched.

## Records

| Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note |
|---|---|---|---|---|
| P03-H1 | corrected (population, limits, locator) MINOR | NCT03389893 record.txt L128 to L174: population L130, denominators L134, means L135 to L140, blinded analyses L151 to L156, open-label analyses L157 to L162. PMC10716365 L71, L75, L83, L130, L156, L220 | population: "Adults aged 18 to 75 years ... Modified intent-to-treat set with evaluable basal TEWL" -> eligible age 18 to 75, analysed 18 to 65; set defined as randomized with *S. aureus* abundance at day 0 and day 28. limits: added that the registry names no primary visit and that the day 3 difference is the larger one; added open-label results (day 77 -1.05, -9.37 to 7.28; day 112 0.16, -9.02 to 9.34; placebo-first arm day 42 to 112 -9.84, -17.19 to -2.48). locator: open-label lines added | All six blinded differences, intervals and P values exact. Day 42 means 25.34 and 33.33 exact. 44 and 26 exact. The registry states the dupilumab arm as the minuend |
| P03-H2 | corrected (population, limits) MINOR | NCT03389893 L128 to L174 (non-lesional analyses L163 to L174); PMC10716365 L130 | population: same change as H1. limits: open-label results added (day 77 -2.10, -6.27 to 2.07; day 112 -1.89, -5.37 to 1.59; placebo-first arm -2.14, -4.84 to 0.56) | All six blinded differences exact. The registry labels the day 3 row a median difference, as the record says |
| P03-H3 | corrected (population, limits) MINOR | NCT03389893 TEWL AUC outcome L176 to L200 and TEWL slope outcome L202 to L222 | population: same change as H1. limits: sibling outcome TEWL slope added (day 7 -0.07; day 14 -0.22; day 21 -0.55; day 28 -0.35; day 42 -0.29, -1.09 to 0.50, P=0.461) | All five blinded AUC differences exact. 43 and 26 exact. The registry labels the day 77 row "Lesional", as the record says |
| P03-H4 | disputed (day 3 size: registry ratio 0.28, article about 7.5-fold) | NCT03389893 primary outcome L64 to L72; secondary by visit L74 to L98; non-lesional L115 to L120. PMC10716365 L95 and L104 | population: mITT wording made explicit. limits: the sentence "The ratio separated from placebo at day 3 ... so in this trial the fall in S. aureus came first" -> both readings of the day 3 size, the by-visit pattern for both measures, and the non-lesional swab results | Day 28 primary exact: 86.01 (34.07 to 217.11) vs 2608.4 (835.02 to 8147.99); ratio 0.033 (0.008 to 0.131). Day 3 0.28 (0.09 to 0.80, P=0.019), day 7 0.37 (0.09 to 1.51, P=0.165), days 14, 21 and 42 exact. Article L95: "a separation (approximately 7.5-fold) from placebo as early as day 3 (p=0.02)". 1/0.28 is about 3.6 (derived). No stated difference in population or cut-off explains the gap. Direction and P value agree |
| P03-H5 | confirmed | PMID30194992 abstract, Methods and Results | None | 54 randomized 1:1; 200 mg weekly; 68.8% and 110.8% vs -10.5% and 55.0%; P < .001. Abstract only. No interval in the source |
| P03-H6 | confirmed | PMC7163930 L26, L48, L79, L106 | None | Swabs from 26 and 27; P<0.001 against baseline; back to baseline by week 32. Estimates are in figures only, as the record says |
| P03-H7 | confirmed (record added at audit) | PMID41611123 abstract, Results. NCT04718870 record.txt L5, L67 to L72, L77 to L83, L229 to L235 | New record | 23 patients and 18 healthy volunteers. Basal TEWL 55.1/28.0, 30.3/22.0, 29.7/18.3; healthy 14.0. Registry primary: -38.5633% (SD 27.1211, 18 patients). Article abstract only |
| P03-H8 | confirmed (record added at audit) | PMC13695803 abstract, TEWL results, design, limitations | New record | 24 patients and 20 healthy volunteers. Adjusted p 0.0036 at week 2 and 0.0006 at week 16. Basal lesional median 52.1, 39.2, 28.3. Mean difference 8.9 (0.1 to 17.8) and 23.7 (14.3 to 33.1). The registry record NCT05624112 is not in the cache |
| P03-H9 | confirmed (record added at audit) | PMID40246083 abstract | New record | 16 vs 17; P = .0168 for non-lesional TEWL, favouring abrocitinib. Abstract only. No effect size and no visit |
| P03-P1 | confirmed | PMC6533236 Table 1 L110; L21, L26, L107 to L109, L125, L187, L215, L244. ESM Tables E3, E5a, E5b | None | 453 (129.317) vs 739 (129.149); 1.00 (0.89 to 1.12; P=0.98). 1091, 1095, 746, 1841 exact. Discontinuation 18.3% vs 8.0% and anti-infective risk ratio 0.78 exact |
| P03-P2 | confirmed | PMC6533236 Table 1 L114; ESM Table E2 | None | 55 (11.255) vs 40 (4.963); 0.44 (0.29 to 0.66). This is the figure the abstract headlines |
| P03-P3 | disputed (adjudicated endpoint covers six trials or seven) | PMC6533236 Table 1 L115, footnote d L122, L132. ESM Tables E2, E3, E5a, E5b, E7 and E1 | n: caveat added that footnote d excludes R668-AD-1117 (109 enrolled). limits: both readings written out, with a derived check from ESM Table E7. locator: supplement snapshot named | Values exact: 122 (26.563) vs 113 (14.527); 0.55 (0.42 to 0.71). Events 163 (32.028) vs 130 (15.893); 0.50 (0.39 to 0.62). Monotherapy 0.64 (0.45 to 0.91); with topical corticosteroids 0.43 (0.29 to 0.63). The dispute is about the population, not the digits |
| P03-P4 | confirmed | PMC6533236 Table 1 L111; ESM Table E2 | None | 20 (3.978) vs 14 (1.718); 0.43 (0.22 to 0.85; P=0.02) |
| P03-P5 | corrected (locator) MINOR | PMC6533236 Table 1 L118, L137, L175. ESM Table E3 row "Total (HLT)"; Tables E5a and E5b | locator: supplement snapshot named | Patients 51 (10.379) vs 100 (12.687); 1.22 (0.87 to 1.71). Events 63 (12.379) vs 141 (17.237); 1.39 (1.03 to 1.87; P=0.03). All exact |
| P03-P6 | confirmed | PMC6533236 Table 1 L119 to L121 | None | Composite 18 (3.590) vs 9 (1.104); 0.31 (0.14 to 0.68). Eczema herpeticum 12 (2.380) vs 6 (0.735); 0.31 (0.12 to 0.82). Zoster 7 (1.384) vs 3 (0.367); 0.27 (0.07 to 1.03) |
| P03-P7 | confirmed | PMC9302614 Table 2 L94; L63; L164 | None | 32 (56.9) vs 33 (27.8); 0.49 (0.30 to 0.80; P=.004). Prespecified, stated at L63. Quote at L164 verbatim |
| P03-P8 | confirmed | NCT03389893 adverse events L348 to L373; PMC10716365 L283 | None | Furuncle 0 of 46 vs 2 of 26; 5% listing threshold; up to 182 days. Both arms had dupilumab after day 42 |
| P03-P9 | confirmed | PMC5103856 Table II and footnote; Tables I and IV | None | 25 (22.7%) and 3 (2.7%) vs 14 (8.4%) and 1 (0.6%); 3.4 (1.7 to 6.8; P=0.0002); 1.3 (0.7 to 2.5); 2.2 (1.3 to 3.8). Recomputed genotyped totals 110 and 166 |
| P03-P10 | confirmed | PMID21790526 abstract | None | 228 patients; odds ratio 6·74 (2·29 to 19·79). Abstract only |
| P03-P11 | confirmed (record added at audit) | PMC12645187 L235, methods and limitations | New record | Abrocitinib 3.0 (2.2 to 4.0); baricitinib 2.2 (1.2 to 3.7); upadacitinib 2.6 (2.0 to 3.2); tralokinumab 2.2 (1.5 to 3.2). Univariable. Skin infection includes herpes infections |
| P03-P12 | confirmed (record added at audit) | PMID40415482 abstract | New record | First year of treatment. Non-herpetic 0.55 (0.49 to 0.63) and 0.68 (0.58 to 0.80). Systemic 0.39 (0.34 to 0.44) and 0.47 (0.40 to 0.56). Abstract only |
| P03-P13 | confirmed (record added at audit) | PMID37837270 abstract | New record | Non-herpetic 0.42 (0.27 to 0.66); herpetic, phase 2b, 3.38 (1.98 to 5.76); overall skin 0.59 (0.47 to 0.75). Abstract only |
| P03-P14 | confirmed (record added at audit) | PMID28987493 abstract | New record | 8 trials, 2706 participants; 0.54 (0.42 to 0.70). Abstract only |

Arm, design and family checks. Every record follows METHOD section 1 on the result: laboratory and tissue readouts under an assigned drug are HOST, recorded infections are PATHOGEN. ADRN-09 carries one family string in H1 to H4 and P8. EXPLORE carries one string in H5 and H6. The adult pool carries one string in P1 to P6. The two meta-analyses (P13, P14) carry their own strings, each saying that the trials probably overlap the adult pool and that it is not an independent population. No derived number is unlabelled. The validator finds all 23 quotes verbatim.

## Prose and table fixes

| Where | Before | After | Why |
|---|---|---|---|
| Bottom line, HOST | Only the day 42 lesional difference | Adds "It also differed at day 3 (-9.53, -17.44 to -1.63) and at none of the four visits between" and "The registry names no primary visit for this outcome" | Sibling result in the same record. Day 42 was not a prespecified visit |
| Bottom line, HOST | "*S. aureus* abundance on swabs had already fallen at day 3" | "lower at day 3 (ratio 0.28, 0.09 to 0.80), not at day 7 (0.37, 0.09 to 1.51), and lower at every blinded visit from day 14 to day 42" | Prose was stronger than the record. No number was given |
| Bottom line, PATHOGEN | No caveat | "A table footnote says adjudicated data were not available for one of the seven trials, so the denominator for this endpoint is uncertain" | P03-P3 is disputed |
| Bottom line, INTEGRATION | "modest, confined to lesional skin and later than the fall in *S. aureus*" | "modest and confined to lesional skin. Apart from a day 3 difference, it came later than the fall in *S. aureus*." | Forced by the day 3 result in P03-H1 |
| HOST prose, lesional skin | Ends at the authors' "modest reduction" | Adds open-label results: placebo-first arm -9.84 (-17.19 to -2.48) by day 112; arms no longer differ (0.16, -9.02 to 9.34); "These later comparisons have no control" | Sibling results in the registry |
| HOST prose, non-lesional skin | Basal TEWL and AUC only | Adds TEWL slope (day 42: -0.29, -1.09 to 0.50) | Third registered barrier outcome, also null |
| HOST prose, other readouts | "and already at day 3 (0.28, 0.09 to 0.80)" | Day 3 and day 7 ratios with intervals; days 14, 21 and 42; the dispute over the day 3 size | Day 7 was left out. Registry and article disagree |
| HOST prose, EXPLORE | "Neither gives a water-loss measurement." | "The abstract of the first and the full text of the second give no water-loss measurement." | One source was read as abstract only |
| HOST table, H1 row | Blinded visits only | Day 77 and day 112 open-label differences added | Sibling results |
| HOST table, H3 row | AUC only | TEWL slope at day 42 added; locator names the slope outcome | Sibling outcome |
| HOST table, H4 row | No note | "Disputed at day 3: the article text says 'approximately 7.5-fold' (p=0.02)"; locator "article Results (L95)" | Record is disputed |
| PATHOGEN prose, adjudication paragraph | Ends at "no microbiology" | Adds footnote d, the two readings, and that the abstract headlines the coded term (0.44) | P03-P3 is disputed. Selection of the reported endpoint made visible |
| PATHOGEN prose, filaggrin | "(odds ratio 3.4, 1.7 to 6.8)." with no id | Adds "(276 with an R501X genotype)" and "[P03-P9]" | Untraced number. Denominator of the odds ratio is 276, not 278 |
| PATHOGEN table, P3 row | Locator "Table 1; ESM Tables E2, E3, E5"; access "full text" | Dispute note; locator names footnote d and Table E7 footnote b; access "full text and supplement" | Record is disputed |
| INTEGRATION, disease control | "before lesional water loss did" | "before the day 42 difference in lesional water loss" | Forced by the day 3 TEWL result |
| INTEGRATION, less colonization | "*S. aureus* abundance fell at day 3" | "was lower at day 3 and again from day 14" | Day 7 interval includes 1 |
| Contrary evidence, intro | "These sources are not observation records." | "Rows that state a result number carry an observation record, added at the source audit. The other rows are qualitative." | Seven records added |
| Contrary evidence, Cork row | No id; abstract values only | "P03-H7"; registry primary outcome added (-38.6%, SD 27.1, 18 patients); access "abstract only; registry record" | Record added. The registry gives the prespecified primary |
| Contrary evidence, Liu row | No id; p value only; access "abstract and methods read" | "P03-H8"; basal lesional median 52.1 to 28.3 and mean difference 23.7 (14.3 to 33.1) added; access corrected | Record added. A P value alone carried no size |
| Contrary evidence, Simpson L156 row | No id | "P03-H1" | The p=0.048 sits in the limits of P03-H1 |
| Contrary evidence, Chang row | No id | "P03-H9"; "No effect size and no visit given" | Record added |
| Contrary evidence, van der Gang row | No id | "P03-P11"; adds that skin infection includes herpes infections and that the tralokinumab difference was not significant after adjustment | Record added. Case definition and adjustment were missing |
| Contrary evidence, Kridin row | No id | "P03-P12"; "In the first year of treatment" | Record added. Time window was missing |
| Contrary evidence, Marko and Fleming rows | No id | "P03-P13" and "P03-P14" | Records added |
| Study families | Meta-analyses and open-label studies listed without ids; no row for Chang 2025 | Ids added to five rows; Chang 2025 row added; note that the meta-analysis records are not independent populations | Every record needs a family that matches its string |
| Open questions | No item on the day 3 fold change | Rows added or extended for ADRN-09 Figure 3A and 3C, the Eichenfield denominator, the Cork dispersion label, the Chang effect size, and the trial lists of Marko and Fleming | Each dispute needs a named check |
| Audit trail, sources read | Eichenfield supplement with no snapshot named; Liu "abstract and methods read"; no PELISTAD registry row | Supplement file and snapshot named; Liu access corrected; NCT04718870 row added; one line pointing to this report | Access labels must match what was read |

Thirty-seven separate edits were made to the entry. The front matter, the linkage, the status and the order of sections are unchanged.

## Sibling results

The Bottom line cites six records: H1, H2, H3, H4, P3 and P1. None rests on an abstract-only source.

| Obs | Siblings in the source | Basis for the one reported | Changes the reading? |
|---|---|---|---|
| P03-H1 | Other blinded visits: day 3 -9.53 (-17.44 to -1.63); day 7 -1.08; day 14 0.47; day 21 -5.97; day 28 -7.10 (intervals for days 7 to 28 include 0). Open-label: day 77 -1.05 (-9.37 to 7.28); day 112 0.16 (-9.02 to 9.34). Within-arm day 42 to 112: placebo-first -9.84 (-17.19 to -2.48); dupilumab -1.82 (-8.10 to 4.45) | Drafter's choice, following the authors' emphasis on day 42 (article L130). TEWL is a secondary outcome and the registry names no primary visit | Yes. The day 3 difference is larger than the day 42 one and was missing from the Bottom line. Now stated there |
| P03-H2 | All six blinded visits null. Open-label: day 77 -2.10 (-6.27 to 2.07); day 112 -1.89 (-5.37 to 1.59). Lesional skin is the sibling site (H1) | Reported as a whole: "no blinded visit" | No |
| P03-H3 | All five blinded AUC visits null. TEWL slope, a third registered outcome: day 42 -0.29 (-1.09 to 0.50), all visits null. Within-arm open-label falls in both arms | Reported as a whole | No. The slope result agrees and is now in the table |
| P03-H4 | Day 28 is the prespecified primary (0.033, 0.008 to 0.131). Secondary visits: day 3 0.28 (0.09 to 0.80); day 7 0.37 (0.09 to 1.51); day 14 0.08; day 21 0.07; day 42 0.16. Non-lesional swabs: 0.27 at day 7 and 0.17 at day 28, other visits include 1. Article: "approximately 7.5-fold" at day 3 | The Bottom line used the day 3 secondary result to make a time-order point. Drafter's choice | Yes, in part. Day 7 was not different, so "had already fallen at day 3" was too strong. The day 3 size is disputed |
| P03-P3 | Same Table 1: coded high-level term 0.44 (0.29 to 0.66), which is the abstract's headline. Events 0.50 (0.39 to 0.62). Monotherapy 0.64 (0.45 to 0.91); with topical corticosteroids 0.43 (0.29 to 0.63). Per regimen: weekly 0.52, every 2 weeks 0.59. ESM Table E7 gives percentages of patients (12.1% vs 6.2%) | Drafter's choice. The pooled safety analysis states no primary endpoint. The adjudicated row is the broader case definition | No change in direction or rough size. The denominator is disputed, and the choice against the abstract's headline is now stated in the prose |
| P03-P1 | Events: 0.98 (0.90 to 1.08). Monotherapy 1.01 (0.86 to 1.18); with topical corticosteroids 0.97 (0.82 to 1.14). Non-skin infections 1.06 (0.94 to 1.20) | Same row as the abstract reports | No |

## Draft-claim table check

All six rows of "Check of the earlier draft" were read against their locators. All six are supported.

| Row | Locator checked | Result |
|---|---|---|
| ADRN-09 measured TEWL and analysed 71 adults | PMC10716365 L83, L220; registry L134 | Supported. Quote verbatim |
| Modest reduction at six weeks; early differences varied; baseline imbalance | PMC10716365 L83, L130; registry L156 | Supported. Quote verbatim |
| Seven trials, 2932 adults, exposure-adjusted patients with at least one event | PMC6533236 L21, L26, L107 to L109 | Supported |
| 1.00, 0.44 and 0.55 with intervals | PMC6533236 L110, L114, L115; footnote d L122 | Supported. The footnote wording is quoted correctly |
| 54-person study, transcriptome shift | PMID30194992 abstract | Supported. Both quotes verbatim |
| Swab analysis; registry links both papers | PMC7163930 L48; NCT01979016 L35, L36 | Supported |

The IDSA lines in Expert assessment were also checked. Mycobacterial page 64, Viral pages 71 and 124, and Introduction pages 9 and 11 hold the quoted words. The Fungal manuscript has no mention of dupilumab, IL-4 or IL-13. No change was needed.

## Cannot be verified here

No record is unverifiable. These items need a person to open a source that the snapshots do not hold.

| Obs | What a person needs to open |
|---|---|
| P03-H4 | Simpson 2023, Figure 3A and 3C and the supplement: the day 3 values behind "approximately 7.5-fold", and whether that figure refers to qPCR or culture |
| P03-H1, P03-H2, P03-H3 | Simpson 2023 supplement Tables E1 and E5 and Figure 7A to 7D: baseline TEWL by arm and within-arm change by visit. The supplement is not open access |
| P03-P3 | Eichenfield 2019: whether R668-AD-1117 patients and exposure time are in the denominator of the adjudicated row. The source text does not say. The sponsor's clinical study report would settle it |
| P03-P8 | Simpson 2023 supplement Table E2: skin infections during the blinded phase, by arm |
| P03-H5 | Guttman-Yassky 2019 full text: biopsies analysed per arm and visit, and intervals |
| P03-H6 | Callewaert 2020 Supplementary Figure S5: between-arm estimates by week |
| P03-H7 | Cork 2026 full text: whether "± SD" in the abstract is a standard error. The registry SDs of change are far larger |
| P03-H9 | Chang 2025 full text: effect size and visit for the P value |
| P03-P10 | Cai 2012 full text: counts behind the odds ratio and any adjustment |
| P03-P11 | van der Gang 2025 Figure 3 and supplement: adjusted hazard ratios |
| P03-P12 | Kridin 2025 full text: case definitions and matching |
| P03-P13, P03-P14 | Marko 2024 and Fleming 2018 full texts: lists of included trials, to settle overlap with the adult pool |

## Flags for the adjudicator

1. Time order. "Each arm read alone" (HOST) still says water loss fell "after *S. aureus* abundance had fallen", and "The sentence that changes" still says "later than the fall in *S. aureus*". Both measures show a nominal day 3 difference with P=0.019 and neither is different at day 7. The sequence holds only for the sustained differences (*S. aureus* from day 14, TEWL at day 42). I changed the numbers and the Bottom line wording that the record forces and left the reasoning alone.
2. The "+D" reason in INTEGRATION calls the controlled estimate "lesional skin only, late". The day 3 lesional difference is not late. Whether to treat day 3 as noise, as the authors do, is a judgement.
3. P03-H4 day 3 size is disputed: registry 0.28 against article "approximately 7.5-fold". The direction and the P value agree. The primary day 28 result is not affected.
4. P03-P3 denominator is disputed: six trials or seven. My back-calculation from ESM Table E7 (about 132 placebo patients against 122 in Table 1) suggests Table 1 lacks the events of R668-AD-1117. That is my arithmetic, not a source statement. If the patients of that trial stay in the denominator without their events, both rates are understated and the ratio could shift.
5. The Bottom line reports the adjudicated endpoint (0.55). The source abstract headlines the coded term (0.44). Both point the same way. The basis for the choice should be stated by the author of the entry.
6. "Risk ratio" in both pooled analyses comes from an exponential time-to-event regression on exposure-adjusted data. It behaves as a rate or hazard ratio. The records keep the source's label.
7. TEWL in ADRN-09: no primary visit, six visits, no multiplicity adjustment, baseline imbalance (P=0.058), and a trial stopped short of its planned size. Two of six visits reach P<0.05. The word "modest" may still overstate what a single controlled trial shows.
8. The ADRN-09 analysis set is conditioned on having *S. aureus* data at day 0 and day 28. This is a post-randomization condition and applies to the TEWL analyses too.
9. Seven records were added so that numbers in the contrary-evidence table can be traced. Five rest on abstracts only (H7 article, H9, P12, P13, P14). They are not used in the Bottom line.
10. P03-P13 and P03-P14 are meta-analyses that probably re-pool trials of the adult pool. I gave each its own family string with a statement that it is not independent. The adjudicator may prefer to fold them into the adult pool family or drop them from any count of independent populations.
11. P03-P11: "skin infection" in the BioDay cohort includes herpes infections, the hazard ratios are unadjusted, and the comparison is across drugs. It does not test dupilumab against no treatment.
12. P03-H7: the abstract labels its dispersion "SD" (5.5 around a mean of 55.1). The registry SDs of change are 14 to 27. The abstract values may be standard errors.
13. Study families gives adverse-event counts from the EXPLORE registry (infected dermatitis 2/27 vs 0/27; folliculitis 0/27 vs 2/27) without a record. I confirmed them in NCT01979016. They sit outside the traced range, so I added no record.
14. The Specificity signature lists non-skin infections and infections leading to discontinuation as "not different" with the note "not extracted". Non-skin infections are 1.06 (0.94 to 1.20) in Table 1. No record holds this.
