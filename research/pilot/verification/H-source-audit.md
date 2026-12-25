# H source audit

Source audit of the host measurement check bundle (H1 to H3), 2026-12-24 UTC. Twelve records were checked against the cached snapshots. Seven are confirmed and five are corrected. All five corrections are minor. None is material, disputed or unverifiable, and no record was added. Every value, unit, denominator, arm, time point and quote in the twelve records matched the source. The main finding is about wording, not numbers. The bundle described Evans et al.'s 40 hour "resolving" blisters as having "rising" or "still rising" leukocyte numbers. The source compares only two time points and reports more leukocytes per blister at 40 h than at 16 h (P < 0.05) [H3-O4]. The wording was toned down in the summary table, in the prose and in the record. The other corrections make limits more precise: whether the 500FG replication P = 0.017 was adjusted is now stated as unclear [H2-O4], the Jenner time-origin locator is fixed [H3-O2], the Li cluster method is stated exactly [H2-O3], and a derived sum is labelled [H2-O1]. One of the eight observations cited in the summary table, H3-O1 (Morris et al.), rests on an abstract only.

## Records

| Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note |
|---|---|---|---|---|
| H1-O1 | confirmed | PMC5784859/fulltext.txt line 29 (quote, two pools), line 77 (cryopreserved), line 82 (100 U/mL, two aliquots, "two final pools") | none | Paired by design is the drafter's reading of the split-aliquot design. It is stated as such |
| H1-O2 | confirmed | PMC5784859 line 31 (14,619; 14,446; 83% 12,138; 84% 12,167; 10.9%); line 17 and Figure 1 legend line 156 (87.5%) | none | 87.5% is a theoretical value that assumes equal mixing. It is not a measurement from this run (prose fixed) |
| H1-O3 | confirmed | PMC5784859 line 33 (3,055, logFC > 2, FDR < 0.05; Cluster III 401; Cluster I 767; R = 0.88); Methods lines 112, 117; Figure 3b legend line 162 (abs log FC > 1) | none | |
| H1-O4 | confirmed | PMC5784859 line 35 (15 to 827; 7 to 613; >99% vs ~97%); Methods line 127 | none | |
| H2-O1 | corrected (limits); minor | PMC5084084 abstract line 8 (quote, 197); line 37 (107; n=79); Methods line 91 (foresters, 23 to 73, 77% male, good health, no Borrelia); line 96 (5x10^5 PBMC per well); line 120 (24 h vs 7 days); line 125 (detection limits); line 140 (106 samples); line 145 (107 of 197; 2009 n=30, 2011 n=78) | "sum to 187" -> "sum to 187 (derived: 30 + 78 + 79)" | Arithmetic checked: 30 + 78 + 79 = 187 > 107, so the yearly datasets must share people |
| H2-O2 | confirmed | PMC5084084 line 25 (73; seven cytokines, ten stimuli; 62 pairs; quote; P < 0.01); Methods line 135 (9 excluded, Levene, Shapiro-Wilk); Figure 1 legend line 198 (2009 cohort) | none | 7 x 10 - 9 = 61, not 62. The record already flags this and points to Supplementary Table 3 |
| H2-O3 | corrected (measurement_or_case_definition); minor | PMC5084084 line 32 (quote; "poor correlation"); line 44 ("T cell-derived cytokines"); Figure 2 legend line 201; Methods line 96 (24 h best for monocyte-derived) and line 135 (Spearman for hierarchical clustering) | "unsupervised clustering with Spearman correlation ... assign ... from prior knowledge and from culture duration" -> "pair-wise correlation (Figure 2b; method not stated; Spearman is stated for the Figure 2a clustering) ... from prior knowledge ... Separately, the Methods state ..." | The two clusters come from the Fig. 2b pair-wise correlations. The Methods do not say the labels came from culture duration |
| H2-O4 | corrected (uncertainty); minor | PMC5084084 line 39 (quote; 0.062; three cQTLs; rs11141235; P = 0.017; P = 0.030); Methods line 145 (487; five cell types) | Uncertainty now says the text mentions "correcting for age, gender and cell counts" without saying which covariates gave P = 0.017. P = 0.030 is after monocyte correction | Adjusted or crude status of the replication P (item e) |
| H3-O1 | confirmed | PMID20421472/abstract.txt (whole abstract); PMID20421472/source.xml MeSH (Adult, Male, Middle Aged); PMC2889345 front matter only | none | Abstract only. No numbers exist to check |
| H3-O2 | corrected (limits); minor | PMC3945731 Methods line 33 (20 men, 18 to 45, 0.1%, day 2 and day 4); line 53 (paired t / Wilcoxon; p<0.05); Results line 87 (17 paired; three not aspirated; quote); line 74 and Figure 3 to 10 legends ("after application of cantharidin"); abstract line 8 ("after blister formation", "following blister induction"); line 115 (PMN clearance definition); line 135 (tissue injury) | "the Methods and figure legends give cantharidin application" -> "the Results text and figure legends count from cantharidin application; the Methods give days" | The Methods never say "after application". They give day numbers |
| H3-O3 | confirmed | PMC3659484 Results 3.3 line 91 (47.6% ± 7.6; 3.4% ± 1.1; 4.0% ± 1.1; P < 0.01; mean ± S.D.); Methods 2.2 line 39 (10 volunteers); 2.3 line 44 (four blisters, random assignment); 2.8 line 69 (unpaired t) | none | |
| H3-O4 | corrected (limits); minor | PMC3659484 Results 3.1 line 77 (quote; P < 0.05; marked increase per blister; volume unchanged); Table 1 lines 134 to 138 (all eight proportions, digit by digit); Methods 2.3 line 44 (Kimura, subset of 7) | "total leukocyte numbers were still rising" -> "more leukocytes per blister than at 16 hours; with two time points, whether numbers were still rising is not shown"; added that Table 1 does not state how its proportions were obtained | Table 1 values match: 68.9/56.5, 6.6/6.0, 7.7/7.9, 16.8/29.7 |

Study families were checked. KANG2018, HFGP-200FG (H2-O1 to O3), HFGP-500FG (H2-O4, a separate cohort per Methods line 91), MORRIS2010, JENNER2014 and EVANS2013 are each used for one population. Morris and Jenner share a laboratory (UCL Centre for Clinical Pharmacology; PMID20421472 source.xml affiliation; PMC3945731 affiliations) and two authors, Newson and Gilroy. Overlap of volunteers is not stated, so the two families are kept separate. All twelve records are HOST: each is an ex vivo stimulation or a non-infectious challenge.

## Prose and table fixes

| Where | Before | After | Why |
|---|---|---|---|
| Summary table, H3 | "resolving" is 40 hours with rising leukocyte numbers in another [H3-O4] | "resolving" is 40 hours with more leukocytes per blister than at 16 hours in another [H3-O4] | Two time points cannot show a rise in progress |
| H3, early and later, bullet 1 | while total leukocyte numbers were still rising [H3-O4] | while there were more leukocytes per blister than at 16 hours [H3-O4] | Same |
| Summary table, H1 | Passes with two gaps ... | Passes with three gaps ... adds "or how many cells stand behind each donor and cell type [H1-O2]" | The verdict now matches the H1 Answer, which names cells per donor and cell type as a gap |
| H1, For the dictionary | with 8 pooled donors the paper gives 87.5% as the share of doublets ... | assuming equal mixing of 8 pooled donors, the paper gives 87.5% as the expected share ... | The source value is theoretical (line 17; Figure 1 legend) |
| H2, source cell | from prior knowledge and from culture duration [H2-O3] | from prior knowledge; separately, the Methods state that 24 hour stimulation was best suited to assess monocyte-derived cytokines [H2-O3] | The source does not say the labels came from culture duration |
| H2, dictionary row "Monocyte-derived cytokine" | assigned to a cell type from prior knowledge and culture duration | assigned to a cell type by the authors from prior knowledge; the two groups were also cultured for different times | Same |
| H2, would be inference 3 | ... remained after correction for monocyte counts (P = 0.030) [H2-O4] | adds "the covariates behind the replication P = 0.017 are not stated" | Adjustment status |
| H2, people and samples | which sum to 187 | which sum to 187 (derived) | Derived number labelled |
| H2, counterpart | IL-1, IL-2 and IL-6 receptor inhibitors "appears to be low" (page 29) | adds the next clause: "this risk increases significantly in critically ill patients or those receiving additional immunosuppressive therapies" | The quoted guidance qualifies "low" in the same passage (fungal manuscript, page 29) |
| H3, early and later, bullet 4 | The Jenner abstract counts time from blister formation. Its Methods and figure legends count from cantharidin application | The Jenner abstract counts time from "blister formation" and "blister induction". Its Results text and figure legends count from cantharidin application, and its Methods give days | Locator precision |
| Header line | status: machine-drafted, not verified | status: machine-drafted, source-audited (no adjudication) | Records now carry verdicts |
| Open questions, all three checks | Every record is `unverified`. No independent reading or verification has been done. | Source audit done; each record carries its verdict; no independent reading compared; no human adjudication | Out of date |
| Draft-claim table, row 3 | confirmed, at abstract level only ... Wording to tighten | corrected, at abstract level only ... Corrected wording, because the claim reads as a within-person time course | The row itself changes the claim, so "confirmed" overstated it |

The trace found no result number without an observation id. The validator lists no untraced H sentences. Numbers outside the records are counts of sources, IDSA page numbers, the design value 0.1% cantharidin (cited to H3-O2 and H3-O3) and correction-notice facts. The notice facts were checked against the PDFs: three equations in the Kang Author Correction, and one URL in the Li corrigendum.

## Sibling results

| Obs | Siblings in the source | Basis for the one reported | Changes the reading? |
|---|---|---|---|
| H1-O1 | The same paper has a separate pooling experiment in 8 lupus patients (S1 to S8, wells W1 to W3) and an eQTL set of 23 donors (line 37). It is not stated whether S1 to S8 are the IFN-β donors | The only stimulation experiment | No |
| H1-O2 | Pooling experiment singlets 91% (3332/3645), 91% (3864/4254), 86% (5348/6205); doublet rates 5.0%, 5.2%, 7.1% (lines 23, 25). eQTL batches: singlets 71%, 73%, 60%; doublet rates 18%, 18%, 25% (line 37). Observed and expected doublet frequency per pair of individuals R = 0.98 (line 31) | The only counts for the IFN-β pools | No. Other runs had other loading densities |
| H1-O3 | Same paragraph (line 33): 709 genes with fold changes consistent with earlier estimates; five downregulated clusters (Cluster II monocyte down, Cluster IV NK/Th down; no gene counts in text). Threshold sibling: the Figure 3b legend uses abs log FC > 1 against logFC > 2 in the text | Headline count in the main text; the drafter's choice | No. The threshold mismatch is already in the record and open question 3 |
| H2-O1 | 107 with genotype and cytokine data; 2009 n = 30, 2011 n = 78, 2013 n = 79 (line 145); 112 genotyped and 106 after QC (line 140); 73 in the 2009 cytokine set (line 25) | Abstract count of the cohort | No. All siblings are already in the record |
| H2-O3 | Figure 2a hierarchical clustering: correlations follow the pathogen, not the cytokine pathway, with IFN-γ and IL-17 as exceptions; validated in the 2011 and 2013 sets (lines 30 to 32). Th1 versus Th17 correlation "somewhat stronger than between monocyte and lymphocyte responses". Within Candida: IL-6 with IL-8 and IL-10 with TNF-α strong, IL-17 poor (line 32). No coefficients in text | The passage that names cell sources; the drafter's choice | No. The pathogen-organised clustering is a different finding and makes no cell-source claim |
| H3-O1 | Abstract only: the 15-epi-LxA4 and ALX pattern in each responder group; aspirin effect in early resolvers | Only result in the abstract | No. All are in the record |
| H3-O2 | Line 87: B cells fell, NK cells rose slightly, apoptotic PMNs and eosinophils rose, monocyte/macrophage numbers trended down; abstract: dendritic cells rose, CD16 and CD163 up on monocyte/macrophages. Line 104: cytokines and lipid mediators trended down; TNF-α correlated with PMN at 24 h. Line 115: PMN clearance related to 24 h PMN (the abstract's "post hoc analysis" sentence covers the TNF-α result and is followed by the clearance result) | PMN number is the readout the paper's "resolution" label rests on; the drafter's choice | No. Total leukocytes unchanged is already reported beside it |
| H3-O4 | Results 3.2 line 84: CD16low granulocytes 10.05% ± 9.72 at 16 h versus 37.6% ± 28.3 at 40 h (P < 0.05). Line 77: cellularity not correlated with blister volume (r² = 0.03; P = 0.54). Line 98: cytokine changes. Abstract lists IL-6 and IP-10 as significant, but the Results give IL-6 P = 0.235 and IP-10 P = 0.073 | Paired with H3-O3 to show what the "resolving" label sits on; the drafter's choice | No. The CD16low rise adds neutrophil apoptosis markers to the basis of the authors' label but does not change the count-versus-proportion point. The abstract-versus-Results disagreement is not part of any H record. It is already open question 3 |

## Draft-claim table check

| Row | Status in the bundle | Check |
|---|---|---|
| 1. Kang, 8 lupus patients, stimulated and control PBMC | confirmed | Both quotes are verbatim at PMC5784859 lines 29 and 33. Supported |
| 2. 200FG, 197 people | confirmed | Quote verbatim in the abstract (line 8). The added subsets (73 at line 25; 79 at lines 37 and 145) are correct. Supported |
| 3. Morris, time course distinguishing an early response from later resolution | was "confirmed, at abstract level only"; now "corrected, at abstract level only" | The quoted phrase is verbatim in the abstract. The row itself says the claim must be reworded: the stated contrast is between early and delayed resolvers, and the sample is blister fluid. That is a correction, so the status was changed |

## Cannot be verified here

No record is unverifiable. The items below are limits already flagged as open questions. A person must open them to go beyond the main text.

| Obs | What a person needs to open |
|---|---|
| H3-O1 | Morris et al. 2010 full text (PMC2889345 in a browser): Methods for n, ages, sampling times and the aspirin design; the figures of leukocyte numbers over time; the rule that assigned responder groups |
| H3-O2 | Jenner et al. Figures 7, 8 and 11: estimates and P values for the PMN fall and the clearance relation |
| H3-O3, H3-O4 | Evans et al. Figure 1: leukocyte numbers per blister; the n behind each flow-cytometry comparison and behind Table 1 |
| H1-O3 | Kang et al. Supplementary Table 1 and analysis code: per-gene fold changes, the threshold used, and whether donor was in the DESeq2 model |
| H2-O2, H2-O4 | Li et al. Supplementary Figs. 1, 2 and 6 and Supplementary Tables 3 and 4: size of the spread between people, the 62 pairs, coefficients per cell type, and the covariates of the 500FG replication model |

## Flags for the owner

1. H2-O4: Li et al. say the 500FG test corrected "for age, gender and cell counts" and then give P = 0.017 for replication and P = 0.030 "even after correction for monocyte cell counts". Which model gave 0.017 is not stated. Supplementary Table 4 would settle it.
2. H2-O2: 7 cytokines x 10 stimuli minus 9 excluded measurements gives 61, while the text reports 62 pairs. This is derived arithmetic and may reflect missing combinations. Supplementary Table 3 would settle it.
3. Evans et al.: the abstract calls the IL-6 and IP-10 changes significant, but the Results give P = 0.235 and P = 0.073, and also list IP-10 among the unchanged cytokines. No H record uses these values. Do not reuse the abstract figures.
4. All H records are HOST results from ex vivo or non-infectious challenge designs. None reports a clinical infection. The counterpart statements (IDSA, ANTISEPSIS, LAD-1) are leads with no records.
5. Version of record not read for Kang or Li. Both were read as PMC author manuscripts. Both correction notices were read and change no number recorded here.
