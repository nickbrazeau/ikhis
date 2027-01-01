# IKHIS · Evidence review

**Research draft · 2027-01-01 · v0.11.0**

[Overview](README.md) · [Experiments](EXPERIMENTS.md) · [Cells](CELLS.md) · [Cytokines](CYTOKINES.md) · [Worked comparisons](SYNTHESIS.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Clinical outcomes](EVENTS.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · [Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Evidence review](VERIFICATION.md) · [Earlier records](INVENTORY.md) · [Six-question pilot](PILOT.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

The [v0.2.0 baseline](data/evidence_baseline.json) fixes the original observations, highlighted comparisons and correction notices at commit `527ec5e3a28338a1ba3d51426d575810016cf2a6`. New results cannot replace an earlier estimate in these counts.

Of 245 observations previously supported by abstracts alone, 75 were checked in an article or author manuscript and 153 have additional material. Abstracts alone support the other 17.

**Abstract-only results outside this baseline** · [Increase in regulatory cells as a percentage of CD4 cells](EVIDENCE.md#df-il2-share) · [Recipient and donor identity in the graft](EVIDENCE.md#graft-origin) · [Timing of the signal in skin relative to blood](EVIDENCE.md#granulocyte-traffic) · [Complement receptor pattern in liver macrophages](EVIDENCE.md#kupffer-receptors) · [Wheal and flare responses to C5-derived fragments](EVIDENCE.md#complement-skin) · [CRP RNA and protein synthesis](EVIDENCE.md#liver-crp) · [Localization of IgG complex binding sites](EVIDENCE.md#sinusoidal-sites) · [Change in thymic density on imaging](EVIDENCE.md#thymus-density) · [Change in total excision circle content](EVIDENCE.md#thymus-circles) · [Relative change in naive CD4 cells](EVIDENCE.md#thymus-naive) · [Neutrophil migration through the endothelial layer](EVIDENCE.md#endothelial-passage) · [Relative uptake of iron from the two sites](EVIDENCE.md#transferrin-sites) · [Fibrillar collagen deposits outside the cells](EVIDENCE.md#fibroblast-deposits) · [Size of the local challenge response](EVIDENCE.md#nickel-site-memory) · [Reported fever by three hours with concurrent study of regional blood flow](EVIDENCE.md#pet-fever)

Additional material includes individual tables, excerpts, registry results, author theses, meeting reports, regulatory assessments, reviews and plain language summaries. An author’s summary can check internal consistency. It supplies no independent replication. The linked record identifies what each source supports. Some exact estimates or intervals in this group appear only in the abstract. A denominator or baseline table alone cannot confirm an effect. These categories describe access. Study design, precision, potential bias and clinical relevance still require judgment.

[Highlighted pairs](#highlights) · [Corrections](#notices) · [Article or author manuscript](#article) · [Additional material](#additional) · [Abstract only](#abstract)

## Original observations by family

The original observations are grouped by the current families. Within each family an observation counts once. An observation can inform several families.

| Family | Baseline | Article or manuscript | Additional material | Abstract only |
|---|---:|---:|---:|---:|
| [Renewal](ATLAS.md#f01) | 28 | 9 | 16 | 3 |
| [Interfaces](ATLAS.md#f02) | 17 | 3 | 10 | 4 |
| [Sensing and inflammation](ATLAS.md#f03) | 9 | 2 | 7 | 0 |
| [Cell traffic](ATLAS.md#f04) | 18 | 6 | 12 | 0 |
| [Presentation](ATLAS.md#f05) | 11 | 5 | 5 | 1 |
| [Selection](ATLAS.md#f06) | 10 | 3 | 6 | 1 |
| [Complement and clearance](ATLAS.md#f07) | 18 | 3 | 11 | 4 |
| [Cellular control](ATLAS.md#f08) | 19 | 11 | 8 | 0 |
| [Antibody function](ATLAS.md#f09) | 52 | 13 | 38 | 1 |
| [Memory](ATLAS.md#f10) | 37 | 9 | 27 | 1 |
| [Regulation and tolerance](ATLAS.md#f11) | 16 | 7 | 9 | 0 |
| [Repair and recovery](ATLAS.md#f12) | 19 | 5 | 11 | 3 |
| [Signal exchange](ATLAS.md#f13) | 6 | 3 | 2 | 1 |
| [Systemic responses](ATLAS.md#f14) | 0 | 0 | 0 | 0 |
| **All distinct** | 245 | 75 | 153 | 17 |

<a id="highlights"></a>
## Highlighted comparisons

The same 14 pairs had 22 abstract-only results. Abstracts remain the sole source for 1 of those results across 1 of the 14 pairs. A change in source access cannot establish a link between people in different studies.

| Original question | Results that relied on abstracts and their current support | Interpretation |
|---|---|---|
| [From marrow to blood and skin](ATLAS.md#marrow-egress) | [HOST](EVIDENCE.md#felty-marrow) — Additional material · [PATHOGEN](EVIDENCE.md#felty-history) — Abstract only | A review supports impaired production in the 19-person series. It gives no skin results by infection history. Separate accounts cover the blood count association in 15 people and infection rates by treatment in 46. The Toronto series compared total white counts with illness and assessed marrow in 30 of 34. None checks the highlighted skin comparison. |
| [Infection during marrow recovery](ATLAS.md#post-graft-infection) | [PATHOGEN](EVIDENCE.md#park-switch) — Additional material | The trial report identifies who received treatment. The authors’ meeting table counts 21 people needing a change before engraftment. It does not identify their overlap with later confirmed cases. |
| [Filaggrin and the skin barrier](ATLAS.md#skin-inheritance) | [HOST](EVIDENCE.md#flg-return) — Additional material | The dissertation tables distinguish water loss at baseline from recovery after disruption. A history of skin infection comes from a different population. |
| [Comparing eczema treatments](ATLAS.md#skin-comparators) | [HOST](EVIDENCE.md#barrier-active) — Article or author manuscript | The article confirms the nonlesional comparison. The values at weeks four and twelve are changes from baseline with abrocitinib. A separate contrast on affected skin is dated to week four. Neither gives a visit-specific difference between drugs on unaffected skin. |
| [Fewer cells in a joint lining](ATLAS.md#synovial-cellularity) | [HOST](EVIDENCE.md#synovial-macrophages) — Additional material | Reviews confirm the early change in the lining and the absence of a clear difference in cell death. Only the meeting abstract supplies the numerical changes. No direct test comparing the changes was verified. |
| [Class switching and selection](ATLAS.md#switch-selection) | [HOST](EVIDENCE.md#switch-test) — Additional material | The paper illustrates reduced responses in three diagnostic groups. Its discussion describes amplified IgM in one UNG case, so the abstract’s summary cannot be extended to every antibody class. The thesis gives a pooled result. Counts tested by diagnosis remain unclear, and the AID-specific proportions still rely on the abstract. |
| [Mixed neutrophil populations and clinical history](ATLAS.md#carrier-function) | [HOST](EVIDENCE.md#carrier-dhr) — Article or author manuscript · [PATHOGEN](EVIDENCE.md#carrier-history) — Article or author manuscript | The figures distinguish the 162 people with laboratory results from the 93 with clinical information. Family relationships and missing records limit interpretation of the clinical comparison. |
| [Infancy and the next season](ATLAS.md#infant-seasons) | [PATHOGEN](EVIDENCE.md#snds-second) — Additional material | Figure 2 gives 37,320 pairs. A separate article cites the French hazard ratio and interval. The linked serum measurements came from different children. No antibody result can be assigned to an individual admission. |
| [Replacement in myeloma](ATLAS.md#myeloma-replacement) | [HOST](EVIDENCE.md#myeloma-challenge) — Additional material · [PATHOGEN](EVIDENCE.md#myeloma-serious) — Additional material | A review coauthored by a trial investigator narrows the subgroup to poor responders with normal circulating neutrophil counts. The 54-person comparison still lacks treatment effects and uncertainty by subgroup. |
| [Variation within IgA deficiency](ATLAS.md#selective-iga) | [HOST](EVIDENCE.md#siga-response) — Article or author manuscript · [PATHOGEN](EVIDENCE.md#siga-history) — Article or author manuscript | The manuscript identifies the histories as earlier and gives counts by response. Table 2 percentages imply 33 responders with histories among 35 classified. The two unaccounted-for records and the overlap between histories remain unresolved. |
| [Specific antibody response and recurrent illness](ATLAS.md#subclass-response) | [HOST](EVIDENCE.md#subclass-early) — Additional material · [PATHOGEN](EVIDENCE.md#subclass-clinical) — Additional material | The Spanish Association of Vaccinology confirms that 12 of the 69 clinical responders had an inadequate antibody response. It also reports 42 clinical responses among 45 previous conjugate vaccine recipients. The two reviews describe the clinical assessment window differently. |
| [Timing of reactivation](ATLAS.md#zoster-order) | [HOST](EVIDENCE.md#bmt-proliferation) — Additional material · [PATHOGEN](EVIDENCE.md#bmt-reactivation) — Additional material | Arvin’s 1996 review confirms the absent response before reactivation and the later comparison of five of eight versus none of six. The 12 tested before reactivation and the stimulation indices come from Wilson’s abstract. The review does not resolve individual timing. Terada reports seven blood detections among 37 tested. |
| [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence) | [HOST](EVIDENCE.md#dialysis-passive) — Additional material · [PATHOGEN](EVIDENCE.md#stevens-cases) — Additional material | A thesis corroborates the 50% response. A CDC review describes three cases after a primary response. The abstract reports four after apparent response. The reason for the difference and individual transfusion histories remain unknown. |
| [Conversion and reversion during biologic therapy](ATLAS.md#tb-retesting) | [HOST](EVIDENCE.md#kim-change) — Additional material · [PATHOGEN](EVIDENCE.md#kim-disease) — Additional material | A secondary review confirms 14 conversions among 119 people and two diagnoses among converters. It distinguishes time to conversion from time to retesting. The order of testing and diagnosis remains unresolved. |

<a id="notices"></a>
## Correction notices

The original review includes reports with warnings and reports withheld in the earlier edition. Later warnings identify additional reports whose correction scope is unresolved. They do not change the original counts. The source entry gives the relevant notice and supporting references.

| Report | Current status | Review |
|---|---|---|
| [PMID 25913272](SOURCES.md#25913272) | Scope checked | The Lancet’s Department of Error, volume 386, p. 30, first entry, concerns the acknowledgments in the appendix. The online update was made on 3 July 2015. The notice says the printed version was correct. The next correction on that page refers to AVERT. The notice describes no change to the results used here, Tables 1 and 2. |
| [PMID 31522849](SOURCES.md#31522849) | Scope unresolved | An indexed 2020 correction is linked. Its scope remains unresolved. The registry confirms the week 117 counts in the withdrawal and placebo groups. |
| [PMID 35320592](SOURCES.md#35320592) | Scope checked | Hepatology 80, E90 corrects the year 35 booster to Engerix-B (GlaxoSmithKline). The archived methods name Recombivax HB in error. The correction changes the product attribution only. |
| [PMID 40175001](SOURCES.md#40175001) | Scope checked | The April correction concerned affiliations. The August notice (PMID 40769682) identifies the appendix as corrected on 4 August 2025 without specifying individual changes. The four results here are in the main text and Tables 3–4, with corresponding findings in the NIHR report. No appendix-only estimates were taken. |
| [PMID 7510813](SOURCES.md#7510813) | Scope unresolved | An indexed correction in The Lancet, 26 March 1994, page 804, has no separate PubMed identifier. Its content remains unresolved. The outcomes retained here are supported by the later French assessment of the same trial. The sepsis comparison is omitted. |
| [PMID 30765242](SOURCES.md#withheld) | Withheld | The indexed 2020 correction could be identified but its scope was unresolved. This article contributed no numerical result. The registry, a country analysis and a separate analysis of the antibody association are identified individually. |
| [PMID 14962793](SOURCES.md#withheld) | Withheld | The journal lists a corrigendum on page 220 of volume 113. Its scope could not be verified. No result from this paper enters the family comparison. |
| [PMID 21237715](SOURCES.md#21237715) | Restored | The erratum on p. 159 adds an omitted acknowledgment of support for PB from the NIHR Biomedical Centre in Oxford. The archive includes that sentence. The notice changes no analysis or result. |
| [PMID 18813111](SOURCES.md#18813111) | Later warning | PubMed identifies a dosage error in the article text, corrected in Transplantation 93, e44 (2012). The exact amended wording was unavailable. This entry reports the group comparisons in Figure 2A and uses no dosage claim. |
| [PMID 34256031](SOURCES.md#34256031) | Later warning | Page 1299 identifies the version corrected on 2 November 2021. The indexed notice does not establish what changed. We use this corrected version for the absolute biopsy changes and for the authors’ statement about severe infection, which conflicts with the regulatory account. The trial registers are separate records of the same participants. |

<a id="article"></a>
## Article or author manuscript · 75

| Observation | Arm | Outcome | Source | Material supporting this result |
|---|---|---|---|---|
| [ad-records](EVIDENCE.md#ad-records) | PATHOGEN | Nonherpetic skin and herpesvirus infection diagnoses | [Kridin 2025](SOURCES.md#40415482) | Article results and figures |
| [adcc-older](EVIDENCE.md#adcc-older) | HOST | Antibody-dependent effector readouts relative to hemagglutination inhibition | [Vanderven 2017](SOURCES.md#29106590) | Article results and figures |
| [adult-thymus](EVIDENCE.md#adult-thymus) | HOST | Enlargement of previously involuted thymic tissue | [Sfikakis 2005](SOURCES.md#15948899) | Article and tables |
| [barrier-active](EVIDENCE.md#barrier-active) | HOST | Water loss on nonlesional skin during two treatments | [Chang 2025](SOURCES.md#40246083) | Article results |
| [bliss52-infection](EVIDENCE.md#bliss52-infection) | PATHOGEN | Serious infections in a separate 52-week trial | [Navarra 2011](SOURCES.md#21296403) | Article and tables |
| [bowel-multinational](EVIDENCE.md#bowel-multinational) | PATHOGEN | First serious infection by underlying bowel disease | [Kirchgesner 2022](SOURCES.md#33387667) | Author manuscript |
| [c1q-classical](EVIDENCE.md#c1q-classical) | HOST | Function across three complement pathways | [Marquart 2007](SOURCES.md#17513176) | Article results |
| [care1-events](EVIDENCE.md#care1-events) | PATHOGEN | People with an infection in the first-line trial | [Cohen 2012](SOURCES.md#23122652) | Article and tables |
| [care2-events](EVIDENCE.md#care2-events) | PATHOGEN | People with an infection after prior therapy | [Coles 2012](SOURCES.md#23122650) | Article and tables |
| [carrier-dhr](EVIDENCE.md#carrier-dhr) | HOST | Percentage of neutrophils with a detectable oxidative response | [Marciano 2018](SOURCES.md#28528201) | Article results and figures |
| [carrier-history](EVIDENCE.md#carrier-history) | PATHOGEN | Illness history in relation to the proportion of responsive cells | [Marciano 2018](SOURCES.md#28528201) | Article results and figures |
| [cmv-transfer-timing](EVIDENCE.md#cmv-transfer-timing) | PATHOGEN | Timing of CMV reactivation in the cellular treatment group | [Blyth 2013](SOURCES.md#23435462) | Article and tables |
| [cmv-treatment-use](EVIDENCE.md#cmv-treatment-use) | PATHOGEN | Receipt of intravenous CMV-directed medication | [Blyth 2013](SOURCES.md#23435462) | Article and tables |
| [cold-nasal-time](EVIDENCE.md#cold-nasal-time) | HOST | Changes in epithelial RNA after rhinovirus exposure | [Proud 2008](SOURCES.md#18658112) | Article and tables |
| [cvid-trough](EVIDENCE.md#cvid-trough) | PATHOGEN | Pneumonia incidence in relation to the trough IgG concentration | [Orange 2010](SOURCES.md#20675197) | Article and tables |
| [dara-month](EVIDENCE.md#dara-month) | HOST | Blood counts of natural killer, T, CD8 T and B cells | [Li 2023](SOURCES.md#36735513) | Article and tables |
| [dara-virus](EVIDENCE.md#dara-virus) | PATHOGEN | CMV and EBV infection as reported in the study | [Li 2023](SOURCES.md#36735513) | Article and tables |
| [epidermal-stain](EVIDENCE.md#epidermal-stain) | HOST | Epidermal CD1a-positive dendritic cells | [Simon 2005](SOURCES.md#15932386) | Article results and figures |
| [fingolimod-return](EVIDENCE.md#fingolimod-return) | HOST | Circulating lymphocyte recovery | [Francis 2014](SOURCES.md#23950550) | Article results and figures |
| [flu-age-pneumonia](EVIDENCE.md#flu-age-pneumonia) | PATHOGEN | Serious pneumonia classified during review of adverse events | [DiazGranados 2015](SOURCES.md#26212007) | Article and tables |
| [french-episodes](EVIDENCE.md#french-episodes) | PATHOGEN | Severe, mild and oral infectious events | [Rotulo 2021](SOURCES.md#34340247) | Author manuscript |
| [french-sepsis](EVIDENCE.md#french-sepsis) | PATHOGEN | Deaths attributed to sepsis | [Donadieu 2005](SOURCES.md#15642668) | Article and tables |
| [grass-inhibition](EVIDENCE.md#grass-inhibition) | HOST | Inhibition of allergen–IgE binding after withdrawal | [James 2011](SOURCES.md#21281875) | Article results and figures |
| [ibd-new-test](EVIDENCE.md#ibd-new-test) | HOST | Screening conversions during treatment for bowel disease | [Papay 2012](SOURCES.md#22978645) | Article and tables |
| [ibd-reverse](EVIDENCE.md#ibd-reverse) | HOST | Reversion after preventive therapy | [Papay 2012](SOURCES.md#22978645) | Article and tables |
| [ibd-tb](EVIDENCE.md#ibd-tb) | PATHOGEN | Tuberculosis during the retesting study | [Papay 2012](SOURCES.md#22978645) | Article and tables |
| [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier) | PATHOGEN | Clinically documented infection in the earlier review | [Raanani 2009](SOURCES.md#19330654) | Article and tables |
| [ig-meta-earlier-mortality](EVIDENCE.md#ig-meta-earlier-mortality) | PATHOGEN | Death from any cause in the earlier review | [Raanani 2009](SOURCES.md#19330654) | Article and tables |
| [ig-meta-earlier-serious](EVIDENCE.md#ig-meta-earlier-serious) | PATHOGEN | Major infection in the earlier review | [Raanani 2009](SOURCES.md#19330654) | Article and tables |
| [jun-ntm](EVIDENCE.md#jun-ntm) | PATHOGEN | Additional mycobacteria found during pulmonary tuberculosis treatment | [Jun 2009](SOURCES.md#19576745) | Article and tables |
| [kampala-illness](EVIDENCE.md#kampala-illness) | PATHOGEN | Subsequent symptomatic malaria by initial test pattern | [Nsobya 2004](SOURCES.md#15181569) | Article results and figures |
| [kampala-quiet](EVIDENCE.md#kampala-quiet) | PATHOGEN | Positive tests in asymptomatic children | [Nsobya 2004](SOURCES.md#15181569) | Article results and figures |
| [kamya-cause](EVIDENCE.md#kamya-cause) | PATHOGEN | Classification of treatment failure in adults | [Kamya 2006](SOURCES.md#16323126) | Article and tables |
| [kamya-total](EVIDENCE.md#kamya-total) | PATHOGEN | Clinical treatment failure in adults | [Kamya 2006](SOURCES.md#16323126) | Article and tables |
| [kidney-episode](EVIDENCE.md#kidney-episode) | PATHOGEN | CMV infection defining the monitored case group | [Venema 1994](SOURCES.md#7512614) | Article results and figures |
| [kidney-lysis](EVIDENCE.md#kidney-lysis) | HOST | Target cell lysis by a peripheral blood preparation | [Venema 1994](SOURCES.md#7512614) | Article results and figures |
| [lad2-kinetics](EVIDENCE.md#lad2-kinetics) | HOST | Disappearance and estimated replacement of circulating neutrophils | [Price 1994](SOURCES.md#8068953) | Article and tables |
| [lad2-skin](EVIDENCE.md#lad2-skin) | HOST | Neutrophil recruitment into a skin test site | [Price 1994](SOURCES.md#8068953) | Article and tables |
| [lung-assay-visits](EVIDENCE.md#lung-assay-visits) | HOST | Proportion with a reactive cellular response | [Campos 2024](SOURCES.md#37988247) | Article and tables |
| [lung-five-month](EVIDENCE.md#lung-five-month) | PATHOGEN | Blood detection by cellular test result in recipients stopping prophylaxis at five months | [Westall 2019](SOURCES.md#30247316) | Article and tables |
| [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) | PATHOGEN | Reported CMV disease under a biopsy or blood antigen criterion | [Campos 2024](SOURCES.md#37988247) | Article and tables |
| [lung-strategy](EVIDENCE.md#lung-strategy) | PATHOGEN | CMV infection in the transplanted lung | [Westall 2019](SOURCES.md#30247316) | Article and tables |
| [marrow-transit](EVIDENCE.md#marrow-transit) | HOST | Estimated transit time after the last division | [Price 1996](SOURCES.md#8704192) | Article results and figures |
| [mast-phase2](EVIDENCE.md#mast-phase2) | HOST | Difference in mean change in weekly urticaria activity score | [Metz 2026](SOURCES.md#41747871) | Article and tables |
| [melanoma-recall](EVIDENCE.md#melanoma-recall) | HOST | Detectable tumor antigen-specific T-cell responses | [Speiser 2010](SOURCES.md#20842051) | Article results and figures |
| [menc-child](EVIDENCE.md#menc-child) | HOST | Antibody activity, avidity and recall at age four | [Borrow 2002](SOURCES.md#12402208) | Article and tables |
| [meningitis-malawi](EVIDENCE.md#meningitis-malawi) | PATHOGEN | Overall mortality and neurologic or other sequelae at final assessment | [Molyneux 2002](SOURCES.md#12133656) | Article and tables |
| [mhc-immunity](EVIDENCE.md#mhc-immunity) | HOST | CD4 recovery and vaccine responses in survivors | [Lum 2020](SOURCES.md#31932845) | Author manuscript |
| [mhc-survivors](EVIDENCE.md#mhc-survivors) | PATHOGEN | Significant infections at survivor follow-up | [Lum 2020](SOURCES.md#31932845) | Author manuscript |
| [pawar-bacterial](EVIDENCE.md#pawar-bacterial) | PATHOGEN | Serious bacterial infection during later-line arthritis therapy | [Pawar 2019](SOURCES.md#30679153) | Article and tables |
| [pawar-serious](EVIDENCE.md#pawar-serious) | PATHOGEN | Hospitalization for serious infection during later-line arthritis therapy | [Pawar 2019](SOURCES.md#30679153) | Article and tables |
| [pdmc-malawi](EVIDENCE.md#pdmc-malawi) | PATHOGEN | Death from any cause or readmission for severe malaria or severe anemia | [Phiri 2012](SOURCES.md#22172305) | Article and tables |
| [periop-illness](EVIDENCE.md#periop-illness) | PATHOGEN | Postoperative infection in relation to circulating and induced signals | [Jacobs 2026](SOURCES.md#41718478) | Article results and figures |
| [periop-paired](EVIDENCE.md#periop-paired) | HOST | Plasma cytokines alongside induced cytokine production | [Jacobs 2026](SOURCES.md#41718478) | Article results and figures |
| [petite-coexposure](EVIDENCE.md#petite-coexposure) | CONTEXT | Days with topical corticosteroid use | [Sigurgeirsson 2015](SOURCES.md#25802354) | Article and tables |
| [psa-vaccine](EVIDENCE.md#psa-vaccine) | HOST | Response to at least two of five measured pneumococcal antigens | [Mease 2004](SOURCES.md#15229957) | Article and tables |
| [psoriasis-clear](EVIDENCE.md#psoriasis-clear) | HOST | Complete improvement in the psoriasis severity score | [Reich 2021](SOURCES.md#33891380) | Article and tables |
| [psoriasis-oral](EVIDENCE.md#psoriasis-oral) | PATHOGEN | People reported to have oral candidiasis | [Reich 2021](SOURCES.md#33891380) | Article and tables |
| [saliva-tears](EVIDENCE.md#saliva-tears) | HOST | Changes in flow of saliva and tears | [Cifuentes 2018](SOURCES.md#29432648) | Author manuscript |
| [scn-dental](EVIDENCE.md#scn-dental) | PATHOGEN | Periodontal disease with a normal reported blood count | [Carlsson 2006](SOURCES.md#16584360) | Article and tables |
| [siga-history](EVIDENCE.md#siga-history) | PATHOGEN | Recurrent infection and pneumonia in the selective IgA deficiency group | [Khanmohammadi 2022](SOURCES.md#35135457) | Author manuscript |
| [siga-history-other](EVIDENCE.md#siga-history-other) | PATHOGEN | Recurrent infection history and vaccine response | [Edwards 2004](SOURCES.md#15093556) | Article and tables |
| [siga-igg2](EVIDENCE.md#siga-igg2) | HOST | Antibody response across twelve pneumococcal serotypes | [Edwards 2004](SOURCES.md#15093556) | Article and tables |
| [siga-response](EVIDENCE.md#siga-response) | HOST | Proportion meeting the study definition of inadequate antibody response | [Khanmohammadi 2022](SOURCES.md#35135457) | Author manuscript |
| [skin-ccl5](EVIDENCE.md#skin-ccl5) | HOST | Time course of eosinophil accumulation | [Beck 1997](SOURCES.md#9300720) | Article results and figures |
| [subclass-late](EVIDENCE.md#subclass-late) | HOST | Children meeting age-specific definitions at two time points | [Quezada 2015](SOURCES.md#25498324) | Article and tables |
| [synovial-blood](EVIDENCE.md#synovial-blood) | HOST | Circulating lymphocyte counts after therapy | [Wijbrandts 2008](SOURCES.md#18975323) | Article and tables |
| [synovial-early](EVIDENCE.md#synovial-early) | HOST | Early tissue evidence of apoptosis | [Wijbrandts 2008](SOURCES.md#18975323) | Article and tables |
| [tb-controls](EVIDENCE.md#tb-controls) | HOST | Indeterminate interferon-gamma blood tests | [Bélard 2011](SOURCES.md#21319275) | Article and tables |
| [tb-screens](EVIDENCE.md#tb-screens) | HOST | Positive blood and skin tests in the screening population | [Bélard 2011](SOURCES.md#21319275) | Article and tables |
| [uc-detection](EVIDENCE.md#uc-detection) | PATHOGEN | Positive C. difficile nucleic acid test regardless of symptoms | [Huang 2026](SOURCES.md#42897030) | Article and tables |
| [uptake-antibodies](EVIDENCE.md#uptake-antibodies) | HOST | Antibody response according to baseline antibody and CD4 count | [Yamanaka 2005](SOURCES.md#15905732) | Article and tables |
| [uptake-illness](EVIDENCE.md#uptake-illness) | PATHOGEN | Influenza illness by receipt of vaccine | [Yamanaka 2005](SOURCES.md#15905732) | Article and tables |
| [urate-monocytes](EVIDENCE.md#urate-monocytes) | HOST | IL-1β release and inflammasome measurements | [Alberts 2019](SOURCES.md#30824640) | Author manuscript |
| [wound-time](EVIDENCE.md#wound-time) | HOST | Time to the study-defined skin healing endpoint | [Kiecolt-Glaser 1995](SOURCES.md#7475659) | Article results and figures |

<a id="additional"></a>
## Additional material · 153

| Observation | Arm | Outcome | Source | Material supporting this result |
|---|---|---|---|---|
| [P01-H6](EVIDENCE.md#p01-h6) | HOST | Directed cell migration | [Roesler 1991](SOURCES.md#1704852) | Abstract and secondary review |
| [P05-P7](EVIDENCE.md#p05-p7) | PATHOGEN | Bacterial infection episodes in chronic lymphocytic leukemia | [Cooperative 1988](SOURCES.md#2901668) | Abstract and regulatory table |
| [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) | PATHOGEN | More than four skin infection episodes treated with antibiotics | [Cai 2012](SOURCES.md#21790526) | Abstract and secondary review |
| [ad-meta-eight](EVIDENCE.md#ad-meta-eight) | PATHOGEN | All infections, skin infections and selected viral outcomes | [Fleming 2018](SOURCES.md#28987493) | Abstract and article excerpts |
| [ad-meta-mono](EVIDENCE.md#ad-meta-mono) | PATHOGEN | Skin infection, with separate analysis of nonherpetic events | [Marko 2024](SOURCES.md#37837270) | Abstract and secondary assessment tables |
| [adcc-age](EVIDENCE.md#adcc-age) | HOST | Detectable antibody-dependent cellular activity by age | [Jegaskanda 2013](SOURCES.md#23812238) | Article results and abstract |
| [adhesion-directed](EVIDENCE.md#adhesion-directed) | HOST | Directed movement of granulocytes | [Anderson 1985](SOURCES.md#3900232) | Abstract and secondary review |
| [adult-overlap](EVIDENCE.md#adult-overlap) | HOST | Overlap of effector memory CD4 receptor repertoires with the earlier sample | [Ruder 2022](SOURCES.md#36322629) | Abstract and secondary review |
| [aire-regulators](EVIDENCE.md#aire-regulators) | CONTEXT | Recent thymic emigrants and activated regulatory cells | [Laakso 2010](SOURCES.md#20805020) | Article excerpts and secondary report |
| [alpha-interim](EVIDENCE.md#alpha-interim) | HOST | Change in hemoglobin | [Lee 2023](SOURCES.md#38030318) | Abstract and registry results |
| [ana-safety](EVIDENCE.md#ana-safety) | PATHOGEN | Serious infection during the blinded safety comparison | [Fleischmann 2003](SOURCES.md#12687534) | Abstract and regulatory table |
| [ariaa-mri](EVIDENCE.md#ariaa-mri) | HOST | Improvement in at least one MRI measure of synovitis, tenosynovitis or osteitis | [Rech 2024](SOURCES.md#38364841) | Article excerpts and secondary report |
| [arthritis-indices](EVIDENCE.md#arthritis-indices) | HOST | Clinical remission among those meeting a DAS28 remission criterion | [Smolen 2011](SOURCES.md#21204103) | Abstract and conference results |
| [asplenia-children](EVIDENCE.md#asplenia-children) | PATHOGEN | Hospital admission with sepsis after childhood splenectomy | [Madenci 2019](SOURCES.md#30029846) | Abstract and article excerpts |
| [asplenia-sepsis](EVIDENCE.md#asplenia-sepsis) | PATHOGEN | Standardized incidence of hospitalization for sepsis | [Edgren 2014](SOURCES.md#24374533) | Abstract and secondary review |
| [asthma-households](EVIDENCE.md#asthma-households) | PATHOGEN | Detection across nasal samples and adjusted infection odds | [Corne 2002](SOURCES.md#11897281) | Abstract and article excerpts |
| [asthma-lower](EVIDENCE.md#asthma-lower) | PATHOGEN | Lower respiratory involvement at the first detected rhinovirus infection | [Corne 2002](SOURCES.md#11897281) | Abstract and article excerpts |
| [base-infections](EVIDENCE.md#base-infections) | PATHOGEN | Serious infections during treatment | [Sheikh 2021](SOURCES.md#38279368) | Abstract and registry results |
| [bilag-adjusted](EVIDENCE.md#bilag-adjusted) | PATHOGEN | Relative hazards of serious infection in clinical care | [Rodziewicz 2023](SOURCES.md#38251591) | Article and table excerpts |
| [bilag-infection](EVIDENCE.md#bilag-infection) | PATHOGEN | Serious infection episodes and people affected | [Rodziewicz 2023](SOURCES.md#38251591) | Article and table excerpts |
| [bmt-proliferation](EVIDENCE.md#bmt-proliferation) | HOST | Proliferative response before versus after day 100 following transplantation | [Wilson 1992](SOURCES.md#1309369) | Abstract and secondary review |
| [bmt-reactivation](EVIDENCE.md#bmt-reactivation) | PATHOGEN | Clinical or subclinical reactivation and response status after transplant day 100 | [Wilson 1992](SOURCES.md#1309369) | Abstract and secondary review |
| [bowel-quiescent](EVIDENCE.md#bowel-quiescent) | PATHOGEN | Carriage of toxigenic C. difficile in remission | [Clayton 2009](SOURCES.md#19319128) | Abstract and secondary review |
| [bsi-duration](EVIDENCE.md#bsi-duration) | CONTEXT | Regimen-level correlation with bloodstream infection | [de Mooij 2022](SOURCES.md#35661156) | Abstract and conference results |
| [bsrbr-serious](EVIDENCE.md#bsrbr-serious) | PATHOGEN | Serious infection on new treatment courses | [Rutherford 2018](SOURCES.md#29592917) | Article abstract and dissertation tables |
| [caps-followup](EVIDENCE.md#caps-followup) | PATHOGEN | Infection adverse events | [Kuemmerle-Deschner 2011](SOURCES.md#21859692) | Abstract and trial results |
| [cardiac-reversing](EVIDENCE.md#cardiac-reversing) | HOST | Direction of multiple cytokine responses after bypass | [Justus 2019](SOURCES.md#28411047) | Abstract and article excerpts |
| [care-ifn-flu](EVIDENCE.md#care-ifn-flu) | HOST | Proportion reaching a hemagglutination inhibition threshold | [Schwid 2005](SOURCES.md#16380621) | Abstract and secondary assessment tables |
| [celiac-register](EVIDENCE.md#celiac-register) | PATHOGEN | Infection coded during hospital-based care | [Röckert Tjernberg 2022](SOURCES.md#35973180) | Abstract and secondary review |
| [clinic-cd4](EVIDENCE.md#clinic-cd4) | HOST | CD4 cell count around vaccination | [Tasker 1999](SOURCES.md#10498559) | Abstract and secondary assessment tables |
| [clinic-influenza](EVIDENCE.md#clinic-influenza) | PATHOGEN | Symptomatic influenza confirmed by the laboratory | [Tasker 1999](SOURCES.md#10498559) | Abstract and secondary assessment tables |
| [clinic-symptoms](EVIDENCE.md#clinic-symptoms) | PATHOGEN | Participants with respiratory symptoms | [Tasker 1999](SOURCES.md#10498559) | Abstract and secondary assessment tables |
| [cll-nonbacterial](EVIDENCE.md#cll-nonbacterial) | PATHOGEN | Nonbacterial infections during immunoglobulin replacement | [Cooperative 1988](SOURCES.md#2901668) | Abstract and regulatory table |
| [cmv-recovery](EVIDENCE.md#cmv-recovery) | HOST | Recovery of CMV-specific interferon-producing T cells | [Lilleri 2009](SOURCES.md#19239337) | Abstract and secondary review |
| [cmv-recovery-event](EVIDENCE.md#cmv-recovery-event) | PATHOGEN | Infection during T-cell recovery | [Lilleri 2009](SOURCES.md#19239337) | Abstract and secondary review |
| [complex-liver](EVIDENCE.md#complex-liver) | HOST | Liver signal retained relative to the peak | [Davies 2002](SOURCES.md#11953981) | Abstract and secondary review |
| [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion) | PATHOGEN | Recorded infections per infusion of replacement immunoglobulin | [Pruzanski 1996](SOURCES.md#8872499) | Abstract and secondary review |
| [desmyter-cases](EVIDENCE.md#desmyter-cases) | PATHOGEN | History of antibody response among patients with infection | [Desmyter 1983](SOURCES.md#6139668) | Abstract and dissertation evidence |
| [dhaka-feeding](EVIDENCE.md#dhaka-feeding) | PATHOGEN | Respiratory illness with fever | [Henkle 2013](SOURCES.md#23249922) | Abstract and secondary assessment tables |
| [dialysis-antibody](EVIDENCE.md#dialysis-antibody) | HOST | Patients developing hepatitis B surface antibody | [Desmyter 1983](SOURCES.md#6139668) | Abstract and secondary review |
| [dialysis-desmyter](EVIDENCE.md#dialysis-desmyter) | PATHOGEN | All recorded hepatitis B infections | [Desmyter 1983](SOURCES.md#6139668) | Abstract and dissertation evidence |
| [dialysis-hbv](EVIDENCE.md#dialysis-hbv) | PATHOGEN | Hepatitis B infection during follow-up | [Stevens 1984](SOURCES.md#6235453) | Abstract and secondary review |
| [dialysis-incident](EVIDENCE.md#dialysis-incident) | PATHOGEN | Reported new hepatitis B infections | [Fabrizi 2020](SOURCES.md#32144074) | Abstract and secondary review |
| [dialysis-passive](EVIDENCE.md#dialysis-passive) | HOST | Measured antibody positivity versus inferred vaccine response | [Stevens 1984](SOURCES.md#6235453) | Abstract and secondary review |
| [epidermal-recovery](EVIDENCE.md#epidermal-recovery) | HOST | Time course of epithelial cover, water loss and tissue mechanics | [Kottner 2013](SOURCES.md#23924838) | Abstract and doctoral thesis |
| [felty-marrow](EVIDENCE.md#felty-marrow) | HOST | Release, disappearance and marrow reserve | [Joyce 1980](SOURCES.md#7435511) | Abstract and secondary review |
| [felty-smaller](EVIDENCE.md#felty-smaller) | PATHOGEN | Clinical infections in relation to circulating granulocyte counts | [Breedveld 1988](SOURCES.md#3378123) | Abstract and secondary review |
| [flg-cohesion](EVIDENCE.md#flg-cohesion) | HOST | Integrity of the outer epidermal layer after mechanical disturbance | [Angelova-Fischer 2011](SOURCES.md#21410766) | Article abstract and dissertation tables |
| [flg-return](EVIDENCE.md#flg-return) | HOST | Rate of barrier recovery after disturbance | [Angelova-Fischer 2011](SOURCES.md#21410766) | Article abstract and dissertation tables |
| [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) | HOST | Influenza-responsive T cells in relation to symptoms after controlled exposure | [Wilkinson 2012](SOURCES.md#22286307) | Abstract and secondary assessment tables |
| [gbs-persistence](EVIDENCE.md#gbs-persistence) | HOST | Infant antibody concentrations relative to birth | [Donders 2016](SOURCES.md#26942345) | Abstract and registry results |
| [gbs-transfer](EVIDENCE.md#gbs-transfer) | HOST | Transfer of group B streptococcal antibodies at birth | [Donders 2016](SOURCES.md#26942345) | Abstract and registry results |
| [hlh-concurrent](EVIDENCE.md#hlh-concurrent) | PATHOGEN | Clinical or laboratory signs of infection at presentation | [Henter 1993](SOURCES.md#8391350) | Abstract and secondary review |
| [icos-tissue](EVIDENCE.md#icos-tissue) | HOST | Germinal centers and switched memory B cells | [Warnatz 2006](SOURCES.md#16384931) | Abstract and secondary review |
| [ig-meta-current](EVIDENCE.md#ig-meta-current) | PATHOGEN | People with at least one clinically documented infection without an allogeneic transplant | [Chai 2026](SOURCES.md#43152433) | Abstract and Cochrane plain language summary |
| [ig-meta-current-mortality](EVIDENCE.md#ig-meta-current-mortality) | PATHOGEN | All-cause mortality without an allogeneic transplant | [Chai 2026](SOURCES.md#43152433) | Abstract and Cochrane plain language summary |
| [ig-meta-current-serious](EVIDENCE.md#ig-meta-current-serious) | PATHOGEN | People with at least one serious infection without an allogeneic transplant | [Chai 2026](SOURCES.md#43152433) | Abstract and Cochrane plain language summary |
| [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant) | PATHOGEN | People with clinically documented infection after allogeneic transplantation | [Chai 2026](SOURCES.md#43152433) | Abstract and Cochrane plain language summary |
| [ig-meta-transplant-mortality](EVIDENCE.md#ig-meta-transplant-mortality) | PATHOGEN | All-cause mortality after allogeneic transplantation | [Chai 2026](SOURCES.md#43152433) | Abstract and Cochrane plain language summary |
| [influenza-secretion](EVIDENCE.md#influenza-secretion) | HOST | Appearance of antibody-secreting cells and serum activity | [Huang 2014](SOURCES.md#24415790) | Abstract and secondary assessment tables |
| [injury-receptor](EVIDENCE.md#injury-receptor) | HOST | Neutrophil receptor response at presentation and subsequent clinical course | [Hietbrink 2013](SOURCES.md#23603769) | Abstract and secondary review |
| [injury-timing](EVIDENCE.md#injury-timing) | PATHOGEN | Septic shock during intensive care after major injury | [Hietbrink 2013](SOURCES.md#23603769) | Abstract and secondary review |
| [kim-change](EVIDENCE.md#kim-change) | HOST | Conversion of a previously negative blood test | [Kim 2020](SOURCES.md#31919575) | Abstract and secondary review |
| [kim-disease](EVIDENCE.md#kim-disease) | PATHOGEN | Active tuberculosis by conversion status | [Kim 2020](SOURCES.md#31919575) | Abstract and secondary review |
| [kp-rate-ntm](EVIDENCE.md#kp-rate-ntm) | PATHOGEN | Nontuberculous mycobacterial disease after starting a TNF inhibitor | [Winthrop 2013](SOURCES.md#22523429) | Abstract and secondary assessment tables |
| [kp-rate-tb](EVIDENCE.md#kp-rate-tb) | PATHOGEN | Tuberculosis after starting a TNF inhibitor | [Winthrop 2013](SOURCES.md#22523429) | Abstract and secondary assessment tables |
| [lad2-lifetime](EVIDENCE.md#lad2-lifetime) | PATHOGEN | History of severe infection after infancy | [Gazit 2010](SOURCES.md#20099014) | Abstract and secondary review |
| [langerhans-recall](EVIDENCE.md#langerhans-recall) | HOST | T-cell proliferation in response to tetanus toxoid presented by epidermal cells | [Cohen 1992](SOURCES.md#1512470) | Abstract and secondary review |
| [lee-conversion](EVIDENCE.md#lee-conversion) | HOST | Change in study classification during treatment | [Lee 2018](SOURCES.md#29757355) | Abstract and secondary review |
| [lee-course](EVIDENCE.md#lee-course) | PATHOGEN | Persistent positive test followed by tuberculosis | [Lee 2018](SOURCES.md#29757355) | Abstract and secondary review |
| [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) | HOST | Neutrophil uptake in participants with cirrhosis | [Taylor 2014](SOURCES.md#25060167) | Abstract and author thesis |
| [liver-tetramer](EVIDENCE.md#liver-tetramer) | HOST | CD8 T cells binding the selected CMV probe | [Singhal 2000](SOURCES.md#10868622) | Abstract and secondary review |
| [liver-tetramer-course](EVIDENCE.md#liver-tetramer-course) | PATHOGEN | Order of symptoms, treatment, test conversion and CD8 detection | [Singhal 2000](SOURCES.md#10868622) | Abstract and secondary review |
| [liver-uptake-course](EVIDENCE.md#liver-uptake-course) | CONTEXT | Survival in relation to phagocytic capacity | [Taylor 2014](SOURCES.md#25060167) | Abstract and author thesis |
| [marrow-anemia](EVIDENCE.md#marrow-anemia) | HOST | Labeled granulocytes appearing in blood | [Brons 1994](SOURCES.md#7516191) | Abstract and secondary review |
| [marrow-gm](EVIDENCE.md#marrow-gm) | HOST | Transit after division during GM-CSF | [Dale 1998](SOURCES.md#9423810) | Article result excerpt |
| [marrow-gm-skin](EVIDENCE.md#marrow-gm-skin) | HOST | Neutrophils recovered from a skin chamber | [Dale 1998](SOURCES.md#9423810) | Abstract and secondary review |
| [marrow-lung](EVIDENCE.md#marrow-lung) | HOST | Neutrophil release and peripheral half-life | [Lord 1992](SOURCES.md#1370226) | Abstract and secondary review |
| [mast-dermatitis](EVIDENCE.md#mast-dermatitis) | HOST | Immediate skin response and clinical disease activity | [Heil 2010](SOURCES.md#20678148) | Abstract and secondary review |
| [mast-receptor](EVIDENCE.md#mast-receptor) | HOST | High-affinity IgE receptor staining, tryptase-positive cells and wheal response | [Beck 2004](SOURCES.md#15356552) | Abstract and secondary review |
| [meningitis-audio](EVIDENCE.md#meningitis-audio) | PATHOGEN | Bilateral hearing impairment and persistence at follow-up | [Wald 1995](SOURCES.md#7770303) | Abstract and secondary assessment tables |
| [meningitis-fluid](EVIDENCE.md#meningitis-fluid) | HOST | Change in cerebrospinal fluid glucose | [Schaad 1993](SOURCES.md#8102428) | Abstract and secondary review |
| [meningitis-late](EVIDENCE.md#meningitis-late) | PATHOGEN | At least one neurological or hearing consequence | [Schaad 1993](SOURCES.md#8102428) | Abstract and secondary assessment tables |
| [mf-relative](EVIDENCE.md#mf-relative) | PATHOGEN | Relative efficacy against confirmed influenza in the youngest subgroup | [Vesikari 2018](SOURCES.md#29631857) | Registry results and regulatory review |
| [mhc-lineage](EVIDENCE.md#mhc-lineage) | CONTEXT | Residual HLA-DR by cell lineage | [Wolf 2001](SOURCES.md#11703350) | Abstract and secondary review |
| [mhc-pneumonia](EVIDENCE.md#mhc-pneumonia) | PATHOGEN | History of pneumonia | [Gulec Koksal 2024](SOURCES.md#38996837) | Abstract and secondary review |
| [mite-illness](EVIDENCE.md#mite-illness) | PATHOGEN | Respiratory infection episodes during allergen immunotherapy | [Barberi 2018](SOURCES.md#26605703) | Abstract and secondary assessment tables |
| [myeloma-challenge](EVIDENCE.md#myeloma-challenge) | HOST | Pneumococcal antibody response and subsequent clinical subgroup | [Chapel 1994](SOURCES.md#7909099) | Abstract and secondary review |
| [myeloma-invasive](EVIDENCE.md#myeloma-invasive) | PATHOGEN | Episodes of septicemia or pneumonia | [Chapel 1994](SOURCES.md#7909099) | Abstract and secondary assessment tables |
| [myeloma-serious](EVIDENCE.md#myeloma-serious) | PATHOGEN | Serious infection episodes | [Chapel 1994](SOURCES.md#7909099) | Abstract and secondary assessment tables |
| [nk-lysis](EVIDENCE.md#nk-lysis) | HOST | Time course of natural killer cell activity | [Rooney 1986](SOURCES.md#3513817) | Abstract and secondary review |
| [opera-imaging](EVIDENCE.md#opera-imaging) | HOST | Inflammation around the tendons on hand MRI | [Axelsen 2015](SOURCES.md#24412895) | Abstract and conference results |
| [opera-synovitis](EVIDENCE.md#opera-synovitis) | HOST | Change in hand synovitis on MRI | [Axelsen 2015](SOURCES.md#24412895) | Abstract and conference results |
| [oulu-biopsy-followup](EVIDENCE.md#oulu-biopsy-followup) | PATHOGEN | Deaths in the biopsy substudy | [Koskela 2015](SOURCES.md#26032240) | Article abstract and dissertation tables |
| [oulu-collagen](EVIDENCE.md#oulu-collagen) | CONTEXT | Type I and III procollagen fragments in skin fluid | [Gäddnäs 2010](SOURCES.md#20484539) | Article abstract and dissertation tables |
| [oulu-signals](EVIDENCE.md#oulu-signals) | CONTEXT | IL-10 and IL-6 in skin fluid and serum | [Koskela 2017](SOURCES.md#27514616) | Article abstract and dissertation tables |
| [oulu-stain](EVIDENCE.md#oulu-stain) | CONTEXT | Weak or absent staining at the dermal–epidermal junction | [Koskela 2015](SOURCES.md#26032240) | Article abstract and dissertation tables |
| [pal-sarcoma](EVIDENCE.md#pal-sarcoma) | HOST | Cumulative occurrence of moderate or worse oral mucositis | [Vadhan-Raj 2010](SOURCES.md#20855800) | Abstract and registry results |
| [park-ifd](EVIDENCE.md#park-ifd) | PATHOGEN | Proven or probable invasive fungal infection | [Park 2016](SOURCES.md#27394404) | Article excerpt and conference table |
| [park-survival](EVIDENCE.md#park-survival) | PATHOGEN | Deaths in the first 100 days | [Park 2016](SOURCES.md#27394404) | Article excerpt and conference table |
| [park-switch](EVIDENCE.md#park-switch) | PATHOGEN | Participants who needed to change antifungal agents before engraftment | [Park 2016](SOURCES.md#27394404) | Article excerpt and conference table |
| [pcd-ever](EVIDENCE.md#pcd-ever) | PATHOGEN | Pseudomonas aeruginosa detection and chronic infection during follow-up | [Maglione 2014](SOURCES.md#24420929) | Abstract and secondary review |
| [props-deaths](EVIDENCE.md#props-deaths) | PATHOGEN | Deaths attributed to pneumococcal septicemia | [Gaston 1986](SOURCES.md#3086721) | Abstract and secondary assessment tables |
| [props-early](EVIDENCE.md#props-early) | PATHOGEN | Children with documented pneumococcal septicemia | [Gaston 1986](SOURCES.md#3086721) | Abstract and secondary assessment tables |
| [ra-air](EVIDENCE.md#ra-air) | PATHOGEN | Severe infections and their relation to pretreatment IgG | [Gottenberg 2010](SOURCES.md#20506353) | Abstract and secondary assessment tables |
| [ra-capsule](EVIDENCE.md#ra-capsule) | HOST | At least a twofold rise to one or more pneumococcal serotypes | [Bingham 2010](SOURCES.md#20039397) | Abstract and registry results |
| [ra-new](EVIDENCE.md#ra-new) | HOST | Detectable antibody to an unfamiliar protein antigen | [Bingham 2010](SOURCES.md#20039397) | Abstract and regulatory review |
| [ra-tetanus](EVIDENCE.md#ra-tetanus) | HOST | At least a fourfold rise in tetanus IgG | [Bingham 2010](SOURCES.md#20039397) | Abstract and registry results |
| [rheum-activity](EVIDENCE.md#rheum-activity) | HOST | Neutralizing antibody positivity after primary vaccination | [Araujo 2022](SOURCES.md#35193873) | Article abstract and preprint tables |
| [rheum-conversion](EVIDENCE.md#rheum-conversion) | HOST | Study-defined IgG seroconversion after primary vaccination | [Araujo 2022](SOURCES.md#35193873) | Article abstract and preprint tables |
| [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) | HOST | Serum and nasal antibodies before RSV exposure | [Bagga 2015](SOURCES.md#25977264) | Abstract and secondary review |
| [rsv-challenge-illness](EVIDENCE.md#rsv-challenge-illness) | HOST | Laboratory detection and symptoms under assigned exposure | [Habibi 2015](SOURCES.md#25730467) | Article table and abstract |
| [rsv-serum-decay](EVIDENCE.md#rsv-serum-decay) | CONTEXT | Serum antibody change after illness | [Falsey 2006](SOURCES.md#16998887) | Abstract and secondary review |
| [saliva-carriage](EVIDENCE.md#saliva-carriage) | PATHOGEN | Oral Candida detection and its association with salivary flow | [Radfar 2003](SOURCES.md#12973284) | Abstract and secondary review |
| [sickle-ipd](EVIDENCE.md#sickle-ipd) | PATHOGEN | Invasive pneumococcal disease after transplant | [Hijano 2026](SOURCES.md#42411720) | Abstract and institutional report |
| [siga-nasal](EVIDENCE.md#siga-nasal) | CONTEXT | Local immunoglobulin-producing cell patterns | [Brandtzaeg 1987](SOURCES.md#3570518) | Abstract and doctoral thesis |
| [siga-registry](EVIDENCE.md#siga-registry) | PATHOGEN | At least one coded infection in hospital care | [Ludvigsson 2016](SOURCES.md#26739713) | Abstract and secondary review |
| [siga-respiratory](EVIDENCE.md#siga-respiratory) | PATHOGEN | Respiratory infection codes | [Ludvigsson 2016](SOURCES.md#26739713) | Abstract and secondary review |
| [sip-access](EVIDENCE.md#sip-access) | PATHOGEN | Infections judged potentially related to central venous access | [Flanigan 2013](SOURCES.md#23253957) | Abstract and secondary review |
| [skin-eotaxin](EVIDENCE.md#skin-eotaxin) | HOST | Cells appearing in skin after local chemokine exposure | [Menzies-Gow 2002](SOURCES.md#12193745) | Abstract and secondary review |
| [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) | HOST | Neutrophil responsiveness in a separate cell test | [Menzies-Gow 2002](SOURCES.md#12193745) | Abstract and secondary review |
| [skin-origin](EVIDENCE.md#skin-origin) | HOST | Persistence of T cells of recipient origin | [de Almeida 2022](SOURCES.md#35089814) | Abstract and secondary review |
| [smooth-late](EVIDENCE.md#smooth-late) | HOST | Change in post-traumatic stress symptom score and mental health-related quality of life | [Schmidt 2020](SOURCES.md#31521666) | Abstract and article excerpts |
| [snds-care](EVIDENCE.md#snds-care) | PATHOGEN | RSV-related lower respiratory admission requiring additional support | [Jabagi 2025](SOURCES.md#39998305) | Abstract and secondary assessment tables |
| [snds-next-birth](EVIDENCE.md#snds-next-birth) | PATHOGEN | First-year hospitalization for RSV lower respiratory illness in a new annual cohort | [Gabet 2026](SOURCES.md#42573985) | Abstract and secondary review |
| [snds-one-year](EVIDENCE.md#snds-one-year) | PATHOGEN | Hospitalization for RSV-associated lower respiratory illness during a full year | [Gabet 2026](SOURCES.md#42573985) | Abstract and secondary review |
| [snds-other](EVIDENCE.md#snds-other) | PATHOGEN | Admissions attributed to bacterial ear, nose or throat infection | [Gabet 2026](SOURCES.md#42573985) | Abstract and secondary review |
| [snds-rsv](EVIDENCE.md#snds-rsv) | PATHOGEN | Hospitalization attributed to lower respiratory illness with RSV | [Jabagi 2025](SOURCES.md#39998305) | Abstract and secondary assessment tables |
| [snds-second](EVIDENCE.md#snds-second) | PATHOGEN | RSV-related lower respiratory admission during year two | [Gabet 2026](SOURCES.md#42573985) | Abstract and secondary review |
| [sot-tran-response](EVIDENCE.md#sot-tran-response) | HOST | Seroconversion to individual influenza vaccine antigens | [Cordero 2017](SOURCES.md#28362949) | Article results and abstract |
| [srl-recurrence](EVIDENCE.md#srl-recurrence) | PATHOGEN | Recurrence of CMV infection or disease | [Viana 2023](SOURCES.md#37046380) | Abstract and secondary review |
| [stevens-cases](EVIDENCE.md#stevens-cases) | PATHOGEN | History of antibody response among patients with infection | [Stevens 1984](SOURCES.md#6235453) | Abstract and secondary review |
| [subclass-clinical](EVIDENCE.md#subclass-clinical) | PATHOGEN | Improvement in a group with recurrent respiratory illness | [Estrada 2016](SOURCES.md#26517331) | Abstract and secondary assessment tables |
| [subclass-early](EVIDENCE.md#subclass-early) | HOST | Inadequate serologic response among people classified as clinically improved | [Estrada 2016](SOURCES.md#26517331) | Abstract and secondary review |
| [switch-test](EVIDENCE.md#switch-test) | HOST | Response to diagnostic immunization with a new antigen | [Renner 2021](SOURCES.md#33276124) | Article result excerpt |
| [synovial-death](EVIDENCE.md#synovial-death) | HOST | Evidence of programmed cell death in joint tissue | [Smeets 2003](SOURCES.md#12905468) | Abstract and secondary review |
| [synovial-macrophages](EVIDENCE.md#synovial-macrophages) | HOST | Macrophages in the lining of an inflamed joint | [Smeets 2003](SOURCES.md#12905468) | Abstract and secondary review |
| [tc-charts](EVIDENCE.md#tc-charts) | PATHOGEN | Patients with a recorded episode by preventive care group | [Yu 2015](SOURCES.md#26387577) | Abstract and secondary review |
| [tc-hk-admit](EVIDENCE.md#tc-hk-admit) | PATHOGEN | Hospital use among patients who developed febrile neutropenia | [Lee 2020](SOURCES.md#31832822) | Abstract and conference results |
| [tc-hk-fever](EVIDENCE.md#tc-hk-fever) | PATHOGEN | Fever during neutropenia in a regimen subgroup | [Lee 2020](SOURCES.md#31832822) | Abstract and conference results |
| [tonsil-hypertrophy](EVIDENCE.md#tonsil-hypertrophy) | CONTEXT | Germinal center area in enlarged tonsils | [Gorfien 1999](SOURCES.md#10214789) | Abstract and secondary review |
| [tralo-hydration](EVIDENCE.md#tralo-hydration) | HOST | Water content in the outer skin layer | [Sander 2024](SOURCES.md#38531691) | Abstract and secondary review |
| [tralo-tewl](EVIDENCE.md#tralo-tewl) | HOST | Water loss across target lesions during treatment | [Sander 2024](SOURCES.md#38531691) | Abstract and clinical study report |
| [uptake-without-serum](EVIDENCE.md#uptake-without-serum) | HOST | Engulfment of apoptotic material in a serum-free assay | [Huang 2016](SOURCES.md#26692544) | Abstract and secondary review |
| [urate-history](EVIDENCE.md#urate-history) | HOST | Cytokine output on subsequent stimulation | [Crișan 2016](SOURCES.md#25649144) | Abstract and secondary review |
| [varicella-clinical](EVIDENCE.md#varicella-clinical) | PATHOGEN | Varicella more than 42 days after vaccination | [Kuter 2004](SOURCES.md#14872179) | Abstract and secondary assessment tables |
| [varicella-earlier](EVIDENCE.md#varicella-earlier) | HOST | Detectable serum antibody on long-term follow-up | [Kuter 2004](SOURCES.md#14872179) | Abstract and secondary assessment tables |
| [vitiligo-target](EVIDENCE.md#vitiligo-target) | HOST | Melanocyte loss and associated keratinocyte injury | [van den Boorn 2009](SOURCES.md#19242513) | Article result excerpt |
| [wan-fungal](EVIDENCE.md#wan-fungal) | PATHOGEN | Cumulative incidence of proven or probable disease | [Wan 2015](SOURCES.md#26392095) | Abstract and registry results |
| [wan-mortality](EVIDENCE.md#wan-mortality) | PATHOGEN | Deaths attributed to invasive fungal disease | [Wan 2015](SOURCES.md#26392095) | Abstract and registry results |
| [wound-age-skin](EVIDENCE.md#wound-age-skin) | HOST | Time to epithelialization and connective tissue markers | [Holt 1992](SOURCES.md#1641768) | Abstract and secondary review |
| [xla-earlier](EVIDENCE.md#xla-earlier) | PATHOGEN | Initial presentation and lifetime infection history | [Winkelstein 2006](SOURCES.md#16862044) | Abstract and secondary assessment tables |
| [zoe-donor](EVIDENCE.md#zoe-donor) | PATHOGEN | Zoster after allogeneic transplantation | [Hall 2026](SOURCES.md#41167523) | Abstract and article excerpts |

<a id="abstract"></a>
## Abstract only · 17

| Observation | Arm | Outcome | Source | Material supporting this result |
|---|---|---|---|---|
| [P06-P3](EVIDENCE.md#p06-p3) | PATHOGEN | Outcomes after hospital admission with influenza | [Minnema 2011](SOURCES.md#21577178) | Abstract |
| [airway-swabs](EVIDENCE.md#airway-swabs) | PATHOGEN | Respiratory viral detection on routine sampling | [Cömert 2025](SOURCES.md#39739363) | Abstract |
| [bsi-class](EVIDENCE.md#bsi-class) | PATHOGEN | Laboratory-confirmed bloodstream infection by episode | [de Mooij 2022](SOURCES.md#35661156) | Abstract |
| [carrier-survey](EVIDENCE.md#carrier-survey) | PATHOGEN | Infections and inflammatory manifestations reported in a carrier registry | [Stewart-Bates 2026](SOURCES.md#42425271) | Abstract |
| [dialysis-hepatitis](EVIDENCE.md#dialysis-hepatitis) | PATHOGEN | Hepatitis with detectable hepatitis B surface antigen | [Desmyter 1983](SOURCES.md#6139668) | Abstract |
| [felty-history](EVIDENCE.md#felty-history) | PATHOGEN | Earlier infection history and skin exudate cells | [Joyce 1980](SOURCES.md#7435511) | Abstract |
| [felty-quarters](EVIDENCE.md#felty-quarters) | PATHOGEN | Clinical infections in relation to circulating granulocyte counts | [Breedveld 1987](SOURCES.md#3579444) | Abstract |
| [mhc-recognition](EVIDENCE.md#mhc-recognition) | HOST | Response to dermal microvascular endothelial cells after stimulation | [Wolf 2001](SOURCES.md#11703350) | Abstract |
| [neutrophil-acute-turnover](EVIDENCE.md#neutrophil-acute-turnover) | HOST | Tracer-based estimate of turnover during illness | [Hansen 1978](SOURCES.md#717062) | Abstract |
| [pcd-baseline](EVIDENCE.md#pcd-baseline) | PATHOGEN | Initial categories based on respiratory microbiology and illness | [Ferraro 2026](SOURCES.md#42910897) | Abstract |
| [pcd-state](EVIDENCE.md#pcd-state) | PATHOGEN | Persistence or change of category | [Ferraro 2026](SOURCES.md#42910897) | Abstract |
| [pneumo-binding](EVIDENCE.md#pneumo-binding) | HOST | Serum antibody rise to the tested pneumococcal types | [Johansen 1982](SOURCES.md#7180463) | Abstract |
| [pneumo-functional](EVIDENCE.md#pneumo-functional) | HOST | Functional comparison using type 3 | [Johansen 1982](SOURCES.md#7180463) | Abstract |
| [siga-nasal-history](EVIDENCE.md#siga-nasal-history) | PATHOGEN | Upper respiratory infection history by tissue pattern | [Brandtzaeg 1987](SOURCES.md#3570518) | Abstract |
| [spleen-hib-infant](EVIDENCE.md#spleen-hib-infant) | HOST | Antibody concentration against the type b capsule | [Kristensen 1992](SOURCES.md#1465581) | Abstract |
| [switch-phenotype](EVIDENCE.md#switch-phenotype) | CONTEXT | Memory phenotype in activation-induced deaminase deficiency | [Renner 2021](SOURCES.md#33276124) | Abstract |
| [ulcer-activity](EVIDENCE.md#ulcer-activity) | CONTEXT | Elevated combined protease activity | [Lockmann 2018](SOURCES.md#29346149) | Abstract |
