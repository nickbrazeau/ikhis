# Host measurement checks H1 to H3 · IKHIS pilot

Side checks for the pilot, HOST arm only (linkage n/a) · 2026-12-24 UTC · status: machine-drafted, source-audited (no adjudication) · observation records: [`../data/H.observations.json`](../data/H.observations.json)

| Check | Source and access | Verdict in one sentence |
|---|---|---|
| H1 · Paired primary-cell response | Kang et al., Nat Biotechnol 2018 (PMID 29227470, PMC5784859). Full text, PMC author manuscript | Passes with three gaps: the 8 donors and the within-donor design are recoverable [H1-O1] and droplet counts stay separate from people [H1-O2], but the paper does not state whether the test was paired by donor [H1-O3] or how many cells stand behind each donor and cell type [H1-O2], and each condition was a single pool [H1-O1]. |
| H2 · Secreted proteins in a mixed sample | Li et al., Nat Med 2016 (PMID 27376574, PMC5084084). Full text, PMC author manuscript | Passes if the source cell is stored as an attribution: cytokine protein was measured in the supernatant of mixed PBMC cultures from 197 people [H2-O1], the secreting cell was not identified, and "monocyte-derived" and "T cell-derived" are the authors' labels [H2-O3]. |
| H3 · Non-infectious human challenge | Morris et al., Proc Natl Acad Sci USA 2010 (PMID 20421472): abstract only. Completed on Jenner et al., PLoS One 2014 (PMC3945731, full text), with Evans et al., Int J Inflam 2013 (PMC3659484, full text) as a second study | Passes only if the record stores time point, marker and count type instead of the phase label: "resolution" is 72 hours with falling neutrophil numbers in one study [H3-O2] and "resolving" is 40 hours with more leukocytes per blister than at 16 hours in another [H3-O4]; the Morris abstract gives no times or sample size [H3-O1]. |

---

## H1 · A paired primary-cell response

### Source and access

Kang HM, Subramaniam M, Targ S, et al. Multiplexed droplet single-cell RNA-sequencing using natural genetic variation. Nat Biotechnol 2018;36:89-94. PMID 29227470 · PMC5784859 · [doi 10.1038/nbt.4042](https://doi.org/10.1038/nbt.4042).

- **Read as:** full text (PMC author manuscript NIHMS921103: body, Methods and figure legends).
- **Not read:** figures (images), supplementary files, deposited data (GEO GSE96583), version of record.
- **Correction:** the 2020 Author Correction (PMID 33057163, [doi 10.1038/s41587-020-0715-9](https://doi.org/10.1038/s41587-020-0715-9)) was read as a PDF. It corrects three equations in the Methods and changes no count recorded here.

### The dictionary question

Can a reader recover the donor count and the paired comparison behind a cell-type-specific RNA result, keeping the number of measured cells separate from the number of people?

**Answer.** Yes for the donor count, the paired design and the droplet counts. No for two things: whether the statistical test used the pairing, and how many cells stand behind each donor and cell type.

### What the source reports

- **Biological unit.** People: 8 with lupus [H1-O1]. Preparations: two PBMC aliquots per person, one cultured with IFN-β and one left untreated, combined into 2 pools, one per condition [H1-O1]. Cells: 14,619 control and 14,446 stimulated droplets, of which 12,138 and 12,167 were assigned to a single donor [H1-O2]. The unit of analysis is the person [H1-O3].
- **Measurement layer.** RNA: counts per gene, summed per person and reported by assigned cell type [H1-O3].
- **Compartment.** Blood mononuclear cells, cryopreserved, then cultured ex vivo [H1-O1].
- **Time points.** One: 6 hours after the start of stimulation [H1-O1].

| Obs | Who or what, n | Design and contrast | Measurement or case definition, time | Result (uncertainty) | Locator |
|---|---|---|---|---|---|
| H1-O1 | Cryopreserved PBMC from 8 people with lupus; 2 aliquots per person; 2 pools. Unit: the person | Ex vivo assay, within-donor split sample. Recombinant IFN-β 100 U/mL versus an untreated aliquot of the same person. The 8 samples of each condition were combined into one pool | Design record for the RNA readout: droplet single-cell RNA-seq of each pool; 6 h after the start of stimulation | Each of the 8 people contributed one stimulated and one untreated aliquot, so the contrast is paired by design. Each condition formed one pool (counts as stated; no uncertainty applies) | Results, paragraph beginning "We used multiplexed dscRNA-seq to characterize"; Methods, "Isolation and preparation of PBMC samples" and "IFN-β stimulation and culture" |
| H1-O2 | The 2 pools from the same 8 donors: 14,619 control and 14,446 stimulated droplets. Unit: the droplet | Stimulated pool versus control pool | Droplet single-cell RNA-seq; donor of each droplet assigned from genotype (demuxlet); droplets classed as singlet, doublet or ambiguous; 6 h | Singlets: 12,138 of 14,619 control droplets (83%) and 12,167 of 14,446 stimulated droplets (84%). Estimated doublet rate 10.9% in each condition (no interval reported) | Results, paragraph beginning "We obtained 14,619" |
| H1-O3 | Same 8 donors. Unit of analysis: the donor (raw counts summed per individual). 8 computationally assigned cell types | Stimulated versus control with DESeq2, "Demultiplexed individuals were used as replicates". Pairing by donor in the model is not stated | RNA, by cell type; cell type assigned by correlation with marker genes of a reference PBMC dataset; 6 h | 3,055 genes differentially expressed (logFC > 2, FDR < 0.05) in at least one cell type. Cluster III: 401 genes up in all leukocytes. Cluster I: 767 genes up only in myeloid cells (per-gene estimates in Supplementary Table 1, not opened; no intervals in the text) | Results, paragraph beginning "Demultiplexing individuals enables"; Methods, "Differential expression analysis" and "Cell type classification and clustering"; Figure 3b legend |
| H1-O4 | Same 8 donors; two synthetic replicates per donor and cell type | Between people versus between two replicates of one person, in control and in stimulated cells | RNA; genes with significant inter-individual variability (Pearson correlation of replicates across individuals, FDR < 0.05); 6 h | 15 to 827 genes per cell type in control cells and 7 to 613 in stimulated cells; most in classical monocytes and CD4+ helper T cells (ranges only; per cell type in Figure 3f, image) | Results, paragraph beginning "Over all PBMCs"; Methods, "Estimation of inter-individual variability within cell types" |

### What this measurement or definition can and cannot show

**Shows directly.** After 6 hours of culture with IFN-β, transcript abundance differed from the untreated aliquot of the same 8 donors for 3,055 genes in at least one assigned cell type (logFC > 2, FDR < 0.05) [H1-O3]. The response differed by cell type: 401 genes rose in all leukocytes and 767 only in myeloid cells [H1-O3]. People differed within cell types: 15 to 827 genes per cell type in control cells and 7 to 613 in stimulated cells [H1-O4].

**Would be inference.**

1. That the test was paired. The design is paired by donor [H1-O1]. The Methods say only that individuals were used as replicates [H1-O3].
2. That the difference is free of a pool effect. Each condition was one pool [H1-O1].
3. That each cell type responded to IFN-β directly. All cell types shared one culture, so a change in one type can follow from mediators released by another.
4. That an assigned cell type equals a sorted population. Cells were labelled by correlation with marker genes from a reference dataset [H1-O3].
5. That the result describes healthy people. All donors had lupus, and their age, sex, disease activity and treatment are not in the main text [H1-O1].

**For the dictionary.** The record needs separate fields for people, preparations, pools and droplets, a field for the unit of analysis, and a field that says whether pairing was part of the design, of the analysis, or of both. A droplet assigned to one donor is not a verified single cell: assuming equal mixing of 8 pooled donors, the paper gives 87.5% as the expected share of doublets that contain cells from two different people, and the rest look like singlets [H1-O2].

### Function family informed and whether a counterpart in the other arm exists

**Family.** F04 · Coordination. The readout is recipient activity at the RNA layer: how blood cells respond to a type I interferon signal. It does not measure interferon release or antiviral activity.

**Counterpart.** A counterpart exists: the IDSA 2026 viral guidance manuscript (file dated 22 December 2026) states that deficiencies in type I interferon signaling "result in increased susceptibility to viral infections" (page 6) and that anifrolumab, an antibody to the type I interferon receptor, "has been associated with increased risk of HZ, but not HSV or CMV in randomized clinical trials (RCTs)" (page 16). The anifrolumab trials in systemic lupus erythematosus also report a type I interferon gene signature (PMID 35338035 and PMID 37148484, abstracts only), so that trial family could be tested for L2. It was not built out.

### Dictionary terms raised

| Term | Definition as the source uses it | Keep apart from |
|---|---|---|
| Biological replicate | One of "the 8 individuals within each pool" [H1-O3]; counts are summed per individual before testing | A cell or droplet; a pool; a synthetic replicate |
| Synthetic replicate | A random subsample of one person's cells of one type, with counts summed into one profile [H1-O4] | A second sample from the same person; a second person |
| Cell-containing droplet; singlet | A droplet with a cell barcode; a singlet is a droplet whose reads fit one donor's genotype [H1-O2] | A verified single cell; a person |
| Cell type (assigned) | The reference cell type with which a cell's marker-gene counts correlate most strongly [H1-O3] | A population sorted or gated by surface markers |
| Cell type-specific response | A stimulated versus control difference within an assigned cell type, in cells cultured together [H1-O3] | A response of isolated cells; a direct response of that cell to the stimulus |
| Control | The untreated aliquot of the same donor's PBMC, cultured for the same time and pooled separately [H1-O1] | A healthy control person (the paper uses that sense in a separate experiment); a value measured before culture |
| Inter-individual variability | Variation in expression between people, judged against synthetic replicates of the same person [H1-O4] | Variation between cells; variation due to cell-type composition |

---

## H2 · Secreted proteins in a mixed sample

### Source and access

Li Y, Oosting M, Deelen P, et al. Inter-individual variability and genetic influences on cytokine responses to bacteria and fungi. Nat Med 2016;22:952-960. PMID 27376574 · PMC5084084 · [doi 10.1038/nm.4139](https://doi.org/10.1038/nm.4139). The identifiers were found from the DOI with the PubMed ID converter.

- **Read as:** full text (PMC author manuscript NIHMS824703; its title ends "against bacterial and fungal pathogens").
- **Not read:** figures (images), supplementary files, the public dataset, version of record.
- **Correction:** the 2016 corrigendum (PMID 27711068, [doi 10.1038/nm1016-1192b](https://doi.org/10.1038/nm1016-1192b)) was read as a PDF. It corrects a database address only.
- **Scope note:** the paper describes how the microbial stimuli were prepared. That is not recorded here (METHOD section 2).

### The dictionary question

What is known about the source cell of a cytokine measured in a mixed blood-cell preparation and what would be inferred? Preserve between-person variation and the study population.

**Answer.** Known: the cytokine was in the supernatant of a culture that held all PBMC types. Not observed: which cell secreted it. Between-person variation is preserved as a tested property and as a distribution shape. Its size is in figures only.

### What the source reports

- **Biological unit.** People: 197 in the cohort [H2-O1]; 73 in the 2009 dataset used for the variability result [H2-O2]. Samples: PBMC from blood drawn in 2009, 2011 and 2013; the yearly datasets share people [H2-O1]. Cells: every culture held the same number of PBMC, with no counts by cell type for this cohort [H2-O1]; a second cohort, 500FG, has flow-cytometry counts for 487 people [H2-O4].
- **Measurement layer.** Secreted protein: ELISA of culture supernatant [H2-O1].
- **Compartment.** PBMC from venous blood, cultured ex vivo; the readout is the culture supernatant [H2-O1].
- **Time points.** 24 hours for IL-1β, TNF-α, IL-6, IL-8 and IL-10; 7 days for IFN-γ and IL-17 [H2-O1].
- **Study population.** Foresters in the Netherlands, of European origin, aged 23 to 73 years, 77% male [H2-O1]. Health is described as "good health reported by this general population"; none had Borrelia infection [H2-O1].

| Obs | Who or what, n | Design and contrast | Measurement or case definition, time | Result (uncertainty) | Locator |
|---|---|---|---|---|---|
| H2-O1 | 200FG cohort: 197 people of European origin, foresters in the Netherlands, aged 23 to 73, 77% male; blood drawn in 2009, 2011 and 2013 | Ex vivo assay in a population cohort. PBMC cultured with bacterial or fungal stimuli or purified microbial ligands versus the same person's unstimulated culture | Cytokine protein in the supernatant of a mixed PBMC culture by ELISA; 24 h, or 7 days for IFN-γ and IL-17 | Cytokine production profiled in 197 people over three sampling years. Genotype and cytokine data together for 107 of them; yearly genotyped datasets of 30, 78 and 79 (counts as stated; no uncertainty applies) | Abstract; Online methods, "200FG cohort", "Cytokine measurements" and "Cytokine QTL mapping" |
| H2-O2 | 2009 dataset: 73 volunteers; 62 cytokine-stimulus pairs after quality control | Variance between people with stimulation versus without, in the same people | Same supernatant ELISA; equality of variance by Levene's test | Variability between people greater after stimulation than in unstimulated culture (P < 0.01). Distributions "non-Gaussian or bimodal", "with a few exceptions". Spread shown in Figures 1e and 1f only | Results, "Stimulation increases inter-individual variability in cytokine levels"; Online methods, "Cytokine clustering and variance analysis"; Figure 1 legend |
| H2-O3 | Same 2009 dataset of 73 volunteers; n per correlation not stated | Pairwise correlation of cytokine measurements across people. No cell separation, depletion or staining is described | Same supernatant ELISA. Source cell assigned by the authors from prior knowledge; 24 h or 7 days | Two clusters: "cytokines mainly produced by monocytes" and "cytokines known to be released mainly by T-cells", with "poor correlation" between them (coefficients in Figure 2b only) | Results, "Cytokine responses are organized in a pathogen-specific manner"; Figure 2 legend |
| H2-O4 | 500FG, a separate cohort of the same project: 487 people with cell counts | Between-person correlation of cell counts with Candida-induced IL-6 and TNF-α | Counts of total lymphocytes, T cells, B cells, monocytes and NK cells by flow cytometry; cytokine in PBMC supernatant | Mean correlation coefficient across five cell types 0.062. Candida-induced IL-6 "showed a weak correlation with monocyte counts, but not with other cell types" (no interval or P value). One genetic association with Candida-induced IL-6 replicated in this cohort (P = 0.017) and after correction for monocyte counts (P = 0.030) | Results, "Genome-wide cQTL mapping identifies cell-count independent cQTLs"; Online methods, "Cytokine QTL mapping" |

### What this measurement or definition can and cannot show

**Shows directly.** The concentration of a cytokine that accumulated in the supernatant of a mixed PBMC culture after a named stimulus, for each person [H2-O1]. In the 2009 dataset of 73 volunteers, variation between people was greater after stimulation than in unstimulated culture (P < 0.01, Levene's test) [H2-O2]. Cytokine production followed "a non-Gaussian or bimodal distribution, with a few exceptions" [H2-O2].

**What is known about the source cell.** Nothing was measured at the level of the cell: no sorting, depletion or staining is described [H2-O3]. The authors chose PBMC "rather than isolated immune cell populations, to capture interactions between different immune cell types" [H2-O1]. They label one correlation cluster "cytokines mainly produced by monocytes" and the other "cytokines known to be released mainly by T-cells", from prior knowledge; separately, the Methods state that 24 hour stimulation was best suited to assess monocyte-derived cytokines [H2-O3].

**Would be inference.**

1. The secreting cell, for any cytokine in this dataset.
2. That the poor correlation between the two clusters reflects two cell sources. The clusters also differ in culture duration and conditions [H2-O3].
3. That cell composition does not matter. In the second cohort cell counts correlated weakly with Candida-induced cytokine levels (mean coefficient 0.062 across five cell types), and one genetic association with Candida-induced IL-6 remained after correction for monocyte counts (P = 0.030; the covariates behind the replication P = 0.017 are not stated) [H2-O4]. Both test whether cell number explains the signal. Neither shows which cell secreted IL-6.
4. That a person's value is a fixed personal capacity. The yearly datasets share people [H2-O1], but stability within a person is not reported in the main text.
5. That an organism named as a stimulus informs on infection with that organism. No one was infected.

**People and samples.** The paper calls the three sampling years cohorts. The genotyped datasets number 30, 78 and 79, which sum to 187 (derived), while 107 people had both genotype and cytokine data [H2-O1]. The yearly datasets therefore share people, and the 2009 and 2011 "validation cohorts" are not independent populations [H2-O1].

**For the dictionary.** A mixed-culture record needs a source-cell field with three values: measured, attributed by the authors, or not addressed. It also needs the comparator culture, the culture duration and the cell input. Cohort size and analysis size are separate entries: 197 people in the cohort and 73 in the variability analysis [H2-O1, H2-O2].

### Function family informed and whether a counterpart in the other arm exists

**Family.** F04 · Coordination (release mediators), at the secreted-protein layer, measured in culture and from a mixed population. F03 · Sensing is the upstream step when the stimulus is microbial; the assay reads the downstream response, not recognition.

**Counterpart.** A counterpart exists for single cytokine pathways, not for the whole-culture readout: the IDSA 2026 fungal guidance manuscript (file dated 22 December 2026) states that giving IL-17 pathway biologics for psoriasis "has been associated with the development of mucosal candidiasis" (page 21) and that the independent risk of invasive candidiasis attributable to IL-1, IL-2 and IL-6 receptor inhibitors "appears to be low", adding that "this risk increases significantly in critically ill patients or those receiving additional immunosuppressive therapies" (page 29). Li et al. also report, in a separate patient cohort, an association between a variant at their IL-6 locus and candidemia (Results, "GOLM1 cQTL is associated with susceptibility to candidemia"); that is a PATHOGEN-arm result inside a HOST paper and was not extracted.

### Dictionary terms raised

| Term | Definition as the source uses it | Keep apart from |
|---|---|---|
| Cytokine production; production capacity | Concentration of a cytokine in the supernatant of stimulated PBMC, per person [H2-O1] | Circulating cytokine concentration (the paper also reports serum IL-6 in patients with candidemia); cytokine RNA; production per cell |
| Monocyte-derived cytokine; T cell-derived cytokine | A cytokine assigned to a cell type by the authors from prior knowledge; the two groups were also cultured for different times [H2-O3] | A cytokine measured in a sorted, depleted or stained population |
| Inter-individual variability | Spread of supernatant concentration across people in one sampling year, tested as unequal variance against unstimulated culture [H2-O2] | Variation within a person over time; assay variation |
| Healthy | "good health reported by this general population"; no Borrelia infection [H2-O1] | Volunteers screened against stated exclusion criteria |
| Stimulus (bacterium, fungus or ligand) | A preparation added to cells in an assay [H2-O1] | Infection; controlled human challenge; the cause of an illness |
| Unstimulated; basal | The same person's PBMC cultured without a stimulus [H2-O2] | A value measured in blood before culture |
| Cohort (2009, 2011, 2013) | A sampling year of one cohort, with people in common across years [H2-O1] | An independent population |
| cQTL | A genetic variant associated with supernatant cytokine level after a given stimulus [H2-O4] | An expression QTL (RNA); a variant associated with disease |

---

## H3 · A non-infectious human challenge

### Source and access

- **Index source, abstract only.** Morris T, Stables M, Colville-Nash P, et al. Dichotomy in duration and severity of acute inflammatory responses in humans arising from differentially expressed proresolution pathways. Proc Natl Acad Sci USA 2010;107:8842-8847. PMID 20421472 · PMC2889345 · [doi 10.1073/pnas.1000373107](https://doi.org/10.1073/pnas.1000373107). The PMC API returns front matter without the body, and the publisher site refuses automated reading.
- **Completion study, full text.** Jenner W, Motwani M, Veighey K, et al. Characterisation of leukocytes in a human skin blister model of acute inflammation and resolution. PLoS One 2014;9:e89375. PMID 24603711 · PMC3945731 · [doi 10.1371/journal.pone.0089375](https://doi.org/10.1371/journal.pone.0089375). Open access. Same challenge; it shares authors with Morris et al. and cites that paper. Its estimates are in figures (images).
- **Second full-text study,** read because the first has no machine-readable estimates. Evans BJ, Haskard DO, Sempowksi G, Landis RC. Evolution of the macrophage CD163 phenotype and cytokine profiles in a human model of resolving inflammation. Int J Inflam 2013;2013:780502. PMID 23738227 · PMC3659484 · [doi 10.1155/2013/780502](https://doi.org/10.1155/2013/780502). Open access. A different group, the same challenge.

### The dictionary question

Can the record distinguish an early response from later resolution in the sampled tissue?

**Answer.** Yes, when the record holds the time since challenge, the marker, the count type and the blister sampled. The words "onset" and "resolution" do not carry across studies.

### What the source reports

- **Biological unit.** People: not stated in the Morris abstract [H3-O1]; 20 healthy men, with paired data for 17, in Jenner et al. [H3-O2]; 10 healthy volunteers in Evans et al. [H3-O3]. Samples: one blister per time point in Jenner et al. [H3-O2] and duplicate blisters per time point in Evans et al. [H3-O3]. Each time point is a different blister.
- **Measurement layer.** Cell counts and surface phenotype by flow cytometry [H3-O2, H3-O3]. Secreted protein: cytokines and chemokines [H3-O1]. Lipid mediator: 15-epi-lipoxin A4 in Morris et al. [H3-O1].
- **Compartment.** Fluid and cells aspirated from a skin blister on the forearm [H3-O2, H3-O3]. No skin biopsy.
- **Time points.** Morris et al.: not in the abstract [H3-O1]. Jenner et al.: 24 and 72 hours after cantharidin application [H3-O2]. Evans et al.: 16 and 40 hours [H3-O3]. The challenge was topical cantharidin 0.1% in both full-text studies [H3-O2, H3-O3].

**At abstract level (Morris et al.).** Two groups of healthy men are described after a cantharidin skin blister: one with immediate leukocyte accumulation and early resolution, one with gradually rising inflammation and delayed resolution [H3-O1]. The abstract gives no sampling times, no sample size and no estimate, so an early and a late response cannot be recorded from it [H3-O1].

**In full text.** Jenner et al.: neutrophil numbers fell between 24 and 72 hours, total leukocytes did not change and oedema volume rose [H3-O2]. Evans et al.: 47.6% ± 7.6 of CD14+ cells carried CD163 at 40 hours, against 3.4% ± 1.1 at 16 hours (P < 0.01) [H3-O3]; total leukocytes had increased at 40 hours (P < 0.05), and neutrophils made up 56.5% of cells against 68.9% at 16 hours [H3-O4].

| Obs | Who or what, n | Design and contrast | Measurement or case definition, time | Result (uncertainty) | Locator |
|---|---|---|---|---|---|
| H3-O1 | Healthy male volunteers; n not in the abstract | Controlled non-infectious challenge: cantharidin-induced skin blisters. Two types of responders compared. Aspirin given to early resolvers (design not in the abstract) | Blister leukocyte numbers, cytokines and chemokines, 15-epi-LxA4, leukocyte ALX receptor; times not in the abstract | One group: "immediate leukocyte accumulation and cytokine/chemokine synthesis followed by early resolution". Other group: inflammation "increased gradually over time followed by delayed resolution". Aspirin "reduced cytokines/chemokines as well as polymorphonuclear leukocyte and macrophage numbers" (no numbers or uncertainty in the abstract) | PubMed abstract, PMID 20421472 |
| H3-O2 | 20 healthy non-smoking men aged 18 to 45; paired data for 17 | Topical cantharidin 0.1%, two blisters on one forearm. One aspirated at 24 h ("onset"), the other at 72 h ("resolution"). Within person; paired t test or Wilcoxon matched pairs test | Leukocyte numbers by haemocytometer and flow cytometry in blister fluid; oedema volume; 24 h and 72 h after application | PMN numbers "decreased significantly from 24 h to 72 h". No overall difference in total leukocytes. Oedema volume "increased significantly". Monocyte/macrophage numbers not significantly changed (estimates and P values in Figures 7 and 8 only, images) | Methods, "Cantharidin blisters" and "Calculations and statistical analysis"; Results, section on blisters at 72 h; Figure 7 and 8 legends |
| H3-O3 | 10 healthy volunteers, age and sex not stated; n in this analysis not stated | Topical cantharidin 0.1%, four blisters per person; two randomly assigned to 16 h and two to 40 h. Unpaired Student's t test | Proportion of CD14+CD163+ double-positive cells in the CD14-gated population of blister fluid, by flow cytometry | 47.6% ± 7.6 at 40 h versus 3.4% ± 1.1 at 16 h (mean ± SD; P < 0.01). 4.0% ± 1.1 in the circulation | Results 3.3; Methods 2.2, 2.3, 2.4 and 2.8 |
| H3-O4 | Same 10 volunteers; differential counts in a subset of 7 | Same blisters; 40 h versus 16 h. Unpaired Student's t test | Total viable leukocytes per blister (haemocytometer); differential proportions (Kimura's stain) | More leukocytes per blister at 40 h than at 16 h (P < 0.05; estimate in Figure 1a only), with a "marked increase in the number of neutrophils and monocytes/macrophages per blister". Table 1 proportions: neutrophils 68.9% at 16 h and 56.5% at 40 h; monocytes 16.8% and 29.7%; eosinophils 6.6% and 6.0%; lymphocytes 7.7% and 7.9% (no spread reported) | Results 3.1; Table 1; Methods 2.3 and 2.8; Figure 1 legend |

### What this measurement or definition can and cannot show

**Shows directly.** The number, type and surface phenotype of leukocytes and the concentration of mediators in blister fluid, at a stated time after a chemical injury to the skin. A count in blister fluid is an abundance: it reflects entry, death and exit together.

**Early and later can be told apart with four fields:** the time since cantharidin application, the marker, the count type (absolute number, concentration or proportion) and which blister was sampled. The phase label does not transfer between studies.

- "Resolution" is 72 hours in Jenner et al., marked by falling neutrophil numbers [H3-O2]. "Resolving" is 40 hours in Evans et al., marked by CD163 on macrophages [H3-O3], while there were more leukocytes per blister than at 16 hours [H3-O4].
- In Evans et al. the neutrophil share fell from 68.9% to 56.5% while the neutrophil number per blister rose [H3-O4]. Proportion and number give opposite readings of the same blisters.
- In Jenner et al. oedema volume rose while neutrophil numbers fell [H3-O2]. Number and concentration can diverge.
- The Jenner abstract counts time from "blister formation" and "blister induction". Its Results text and figure legends count from cantharidin application, and its Methods give days [H3-O2].

**Would be inference.**

1. Resolution as a process within one lesion. "PMN clearance" in Jenner et al. is "calculated as 72 h PMNs - 24 h PMNs", a difference between two blisters in one person. The paper relates it to the 24 hour count; a change score is coupled to its own baseline, so part of that relation is built in [H3-O2].
2. Skin tissue. The sample is blister fluid and the cells in it.
3. Inflammation caused by infection. Jenner et al. state that the model "is not driven by a defined antigen and must be regarded as a model of tissue injury" [H3-O2].
4. A stable personal trait. At abstract level nothing shows whether the Morris responder groups were defined in advance or retested [H3-O1].

**For the dictionary.** Store "onset" and "resolution" as the source's label beside the time, marker and count type, never in place of them. A contrast between people (early versus delayed resolvers) and a contrast within a person (early versus late time point) need separate records. A blister that could not be aspirated is a missing sample, not a zero: in Jenner et al. this happened in three people, with no reason given [H3-O2].

### Function family informed and whether a counterpart in the other arm exists

**Family.** Two families, split by time window. Early readouts (leukocyte accumulation, chemokines) inform F04 · Coordination (recruit cells into tissue). Later readouts (falling neutrophil numbers, macrophage phenotype, pro-resolving lipid mediators) inform F12 · Recovery (resolve inflammation). Both are proxies: cell numbers show a net result, not movement or clearance.

**Counterpart.** For recruitment a counterpart exists: leukocyte adhesion deficiency type 1, an inborn error described with recurrent bacterial infections and impaired pus formation (PMID 17618138, abstract only), and natalizumab, which "prevents leukocyte adhesion to endothelial cells" and "can lead to severe CNS infections" (IDSA 2026 viral guidance manuscript, file dated 22 December 2026, page 40). For resolution the search found no clinical infection study defined by a measured resolution defect; the nearest is ANTISEPSIS (PMID 32950072, abstract only), a randomized trial of low-dose aspirin, the drug Morris et al. gave, which found similar rates of death associated with sepsis in the two groups. Aspirin does not appear in the four IDSA manuscripts available here, which do not include the companion on bacterial and parasitic infections, so that pairing is outside the scope of the current release.

### Dictionary terms raised

| Term | Definition as the source uses it | Keep apart from |
|---|---|---|
| Onset; proinflammatory phase | Jenner et al.: the blister aspirated 24 hours after cantharidin application [H3-O2]. Evans et al.: the blisters aspirated at 16 hours [H3-O3] | Time of blister formation; first symptoms |
| Resolution; resolving phase | Jenner et al.: the blister aspirated at 72 hours, with fewer PMN than at 24 hours [H3-O2]. Evans et al.: 40 hours, with CD163 on macrophages [H3-O3]. Morris et al.: "early" or "delayed", criteria not in the abstract [H3-O1] | A blister that has healed or disappeared; falling inflammatory markers in blood; clinical recovery |
| Early resolver; delayed resolver | Morris et al.: two types of responders that differ in the timing of leukocyte accumulation and of resolution [H3-O1] | An early and a late time point in one person |
| PMN clearance | Jenner et al.: "calculated as 72 h PMNs - 24 h PMNs", from two different blisters [H3-O2] | Measured apoptosis or uptake of neutrophils by macrophages; change within one lesion |
| Blister fluid; blister leukocytes | Fluid and cells aspirated from the blister cavity [H3-O2, H3-O3] | Skin tissue (biopsy); blood leukocytes |
| Leukocyte number; leukocyte proportion | Number: cells per blister. Proportion: share of all blister cells, as in Table 1 of Evans et al. [H3-O4] | Each other; cells per unit volume |
| Non-infectious challenge | Topical cantharidin, a chemical that raises a blister; "not driven by a defined antigen" (Jenner et al.) [H3-O2] | Controlled human challenge with an organism; antigen challenge |

---

## Open questions and pending checks

**H1 · Kang et al.**

1. Supplementary Fig. 14 or GEO GSE96583: cells per donor, cell type and condition. Needed to tie each cell-type estimate to its cell count and to check the statement that cell-type proportions did not change [H1-O3].
2. Supplementary methods or analysis code: whether the DESeq2 model included donor. This decides whether the 3,055 genes come from a paired or an unpaired test [H1-O3].
3. Supplementary Table 1: fold change per gene and cell type, and which threshold applies. The main text gives logFC > 2 and the Figure 3b legend gives an absolute log fold change > 1 [H1-O3].
4. Supplementary information or GEO sample records: age, sex, disease activity and treatment of the 8 donors, and whether they are the people labelled S1 to S8 in the pooling experiment [H1-O1].
5. Version of record: the counts in H1-O1 to H1-O4 come from the PMC author manuscript and should be confirmed against the published PDF.

**H2 · Li et al.**

1. Figures 1e and 1f, Supplementary Figs. 1 and 2, or the public 200FG dataset: the size of between-person variation (range or fold difference) for each cytokine and stimulus [H2-O2].
2. Supplementary Table 3: which seven cytokines and which 62 pairs were analysed in 2009. The main text names eight cytokines across years and lists ELISA kits for six [H2-O2].
3. Supplementary Table 1: how many people were sampled in each year and in more than one year, and whether the genotyped set is 106 or 107 people [H2-O1].
4. Supplementary Fig. 6 and Supplementary Table 4: the coefficient per cell type, and the sample size and effect size of the 500FG analyses [H2-O4].
5. Not extracted: the candidemia association. Li et al. give a size for that patient cohort that differs from the abstract of the cohort paper they cite (PMID 25197941). Both need to be opened if the pair is built.
6. Version of record: the PMC author manuscript was read.

**H3 · Morris et al., Jenner et al., Evans et al.**

1. Morris et al. 2010, full text (PMC2889345; a person can open it in a browser). From the Methods: number and age of volunteers, sampling times, aspirin dose and duration, and whether aspirin was randomized. From the Results: the figure of blister leukocyte numbers over time in the two responder groups, the figure of 15-epi-LxA4 and ALX over time, and the rule that assigned a volunteer to a group (set in advance or after seeing the data, and whether anyone was tested twice) [H3-O1].
2. Jenner et al., Figures 7, 8 and 11: PMN numbers at each time, the size and P value of the fall, and the relation between the onset count and clearance [H3-O2]. Figure 10: whether lipid mediators were measured in blister fluid (legend) or in plasma (Methods). Also why a blister could not be aspirated in some volunteers [H3-O2].
3. Evans et al., Figure 1: leukocyte numbers per blister at each time, and the number of people in each flow-cytometry comparison [H3-O3, H3-O4]. The abstract lists IL-6 and IP-10 among the significant changes; the Results text reports both as non-significant trends.
4. Lead, not extracted: Rathod et al., J Clin Invest 2017 (PMID 27893465, PMC5199722; erratum PMID 36647837 not opened), a blister study in women and men at the same two times as Jenner et al. Its Discussion states that blisters that had resolved by the later time gave no fluid. If so, late samples come only from people who had not resolved, and "resolved" has a third meaning there: the blister is gone. To check in the full text: how many blisters gave no sample at each time, by sex.
5. Lead, not extracted: NCT01762787, a registered crossover study of this blister model with aspirin and prednisolone in healthy men. It has no posted results.

**All three checks.** A source audit was done on 2026-12-24 UTC ([`../verification/H-source-audit.md`](../verification/H-source-audit.md)); each record now carries its verdict. No independent reading has been compared and no person has adjudicated.

## Audit trail

### Search log (2026-12-24 UTC)

| Tool | Query or action | Result | Use |
|---|---|---|---|
| PubMed ID converter | doi 10.1038/nm.4139 | PMID 27376574, PMC5084084 | H2 source identified |
| PubMed search | `10.1038/nm.4139` | 1 record: 27376574 | Confirms the above |
| PubMed metadata | 27376574, 20421472, 29227470 | Correction notices flagged: 27711068 (Li), 33057163 (Kang). Morris indexed as Clinical Trial; Adult, Middle Aged, Male | Corrections followed up |
| fetch_source.py | PMC5084084 | Full text (PMC XML) | H2 read in full |
| fetch_source.py | 33057163, 27711068 | Abstract only by this route | See next rows |
| WebFetch | nature.com pages of the two notices | Redirect to a sign-in host; not followed | None |
| Europe PMC REST API | EXT_ID 33057163, 27711068 | Free PDF addresses listed for both notices | PDFs fetched with fetch_source.py and read page by page |
| PubMed search | `cantharidin blister human inflammation resolution leukocytes` | 8 records: 24603711, 23738227, 27893465, 32251403, 40209616, 20421472, 15248227, 14656926 | 24603711 chosen as completion study; 23738227 read as second study; 27893465 kept as a lead |
| fetch_source.py | PMC3945731, PMC3659484 | Full text (PMC XML) for both | H3 completed |
| ClinicalTrials.gov search | condition `inflammation`, intervention `cantharidin` | 8 records, including NCT01762787, NCT01026064, NCT01582321, NCT03306589, NCT05597098 | NCT01762787 fetched: registry record, no posted results |
| IDSA manuscripts, grep | `anifrolumab`; `IFNAR`, `type I interferon` | Viral manuscript pages 6, 16, 17 and 109 | H1 counterpart statement |
| IDSA manuscripts, grep | `IL-17`, `IL-6`, `tocilizumab` | Fungal manuscript pages 21, 22, 28 and 29 | H2 counterpart statement |
| IDSA manuscripts, grep | `integrin`, `natalizumab` | Viral manuscript page 40; fungal manuscript | H3 counterpart statement |
| IDSA manuscripts, grep | `aspirin`, `NSAID`, `lipoxin`, `resolvin`, `cantharidin`, `blister`; `leukocyte adhesion deficiency`, `CD18`, `ITGB2` | No match in any of the four manuscripts (introduction, fungal, viral, mycobacterial) | H3: outside the scope of the current release |
| PubMed search | `aspirin sepsis ASPREE randomised older adults` | 4 records; 32950072 (ANTISEPSIS) read as abstract | H3 counterpart lead |
| PubMed search | `anifrolumab herpes zoster pooled safety lupus` | 4 records; 33597205 read as abstract | H1 counterpart lead |
| PubMed search | `anifrolumab interferon gene signature pharmacodynamics TULIP` | 4 records; 35338035 and 37148484 read as abstracts | H1: trial family reports a host measurement |
| PubMed search | `leukocyte adhesion deficiency type I infections outcomes` | 17 records; 17618138 and 29548898 read as abstracts | H3 counterpart lead |
| PubMed search | `IFNAR1 deficiency live vaccine viral disease` | 16 records; none opened | IDSA statement used instead |
| PubMed metadata | 25197941 | Abstract of the candidemia cohort paper cited by Li et al. | H2 open question 5 |
| fetch_source.py | 32950072, 17618138, 35338035, 37148484, 27893465, 33597205, 29548898, 25197941 | Abstracts snapshotted. The tool also saved PMC full text for six of them (PMC7957956, PMC9213795, PMC10182164, PMC5199722, PMC7893670, PMC5142444) | Counterpart and lead statements checked against the abstracts. Of the full texts, only the blister passages of PMC5199722 were read |
| PubMed search | four longer queries (leukocyte adhesion deficiency with neutrophil recruitment; resolution with blister and infection susceptibility; PBMC cytokine capacity with candidemia; IFN-β single-cell lupus) | No records; queries too long | None |

### Sources read

Citation details and abstracts were retrieved from PubMed. Snapshots are under `research/pilot/.cache/` and are not committed.

| Source | Role | Access | Local snapshot |
|---|---|---|---|
| Kang et al. 2018, PMC5784859 | H1 index | full text (PMC author manuscript) | `sources/PMC5784859/fulltext.txt` |
| Kang et al. Author Correction 2020, PMID 33057163 | H1 correction notice | full text of the notice (PDF) | `sources/URL_a4ae8727e6f9/s41587-020-0715-9.pdf` |
| Li et al. 2016, PMC5084084 | H2 index | full text (PMC author manuscript) | `sources/PMC5084084/fulltext.txt` |
| Li et al. corrigendum 2016, PMID 27711068 | H2 correction notice | full text of the notice (PDF) | `sources/URL_83182d77ebe7/nm1016-1192b.pdf` |
| Morris et al. 2010, PMID 20421472 | H3 index | abstract only | `sources/PMID20421472/abstract.txt`; `sources/PMC2889345/fulltext.txt` (front matter) |
| Jenner et al. 2014, PMC3945731 | H3 completion study | full text | `sources/PMC3945731/fulltext.txt` |
| Evans et al. 2013, PMC3659484 | H3 second study | full text | `sources/PMC3659484/fulltext.txt` |
| IDSA 2026 guidance, viral infections (file dated 22 December 2026) | Counterpart statements for H1 and H3 | guidance manuscript, pages 6, 16 and 40 | `idsa/idsa-immunomod-viral-paper-12.22.2026.txt` |
| IDSA 2026 guidance, fungal infections (file dated 22 December 2026) | Counterpart statement for H2 | guidance manuscript, pages 21 and 29 | `idsa/idsa-immunomod-fungal-paper-12.22.2026.txt` |
| IDSA 2026 guidance, introduction (file dated 22 December 2026) | Lists the companion manuscripts | guidance manuscript, page 11 | `idsa/idsa-immunomod-introduction-paper-12.22.2026.txt` |
| Vital et al. 2022, PMID 35338035, [doi 10.1136/annrheumdis-2021-221425](https://doi.org/10.1136/annrheumdis-2021-221425) | H1 counterpart lead | abstract only | `sources/PMID35338035/abstract.txt` |
| Tang et al. 2023, PMID 37148484, [doi 10.1007/s40262-023-01238-2](https://doi.org/10.1007/s40262-023-01238-2) | H1 counterpart lead | abstract only | `sources/PMID37148484/abstract.txt` |
| Tummala et al. 2021, PMID 33597205, [doi 10.1136/lupus-2020-000464](https://doi.org/10.1136/lupus-2020-000464) | H1 counterpart lead | abstract only | `sources/PMID33597205/abstract.txt` |
| Kumar et al. 2014, PMID 25197941, [doi 10.1038/ncomms5675](https://doi.org/10.1038/ncomms5675) | H2 lead (candidemia cohort) | abstract only | `sources/PMID25197941/abstract.txt` |
| Cox and Weathers 2008, PMID 17618138, [doi 10.1016/j.tripleo.2007.02.026](https://doi.org/10.1016/j.tripleo.2007.02.026) | H3 counterpart lead | abstract only | `sources/PMID17618138/abstract.txt` |
| De Rose et al. 2018, PMID 29548898, [doi 10.1016/j.clim.2018.03.005](https://doi.org/10.1016/j.clim.2018.03.005) | H3 counterpart lead | abstract only | `sources/PMID29548898/abstract.txt` |
| Eisen et al. 2021, PMID 32950072, <https://doi.org/10.1016/S2213-2600(20)30411-2> | H3 counterpart lead | abstract only | `sources/PMID32950072/abstract.txt` |
| Rathod et al. 2017, PMID 27893465, [doi 10.1172/JCI89429](https://doi.org/10.1172/JCI89429) | H3 lead | abstract, and the blister passages of the PMC full text | `sources/PMID27893465/abstract.txt`; `sources/PMC5199722/fulltext.txt` |
| NCT01762787 | H3 lead | registry record, no posted results | `sources/NCT01762787/record.txt` |

### Draft-claim check

| Claim in the earlier draft | Status | Evidence and locator |
|---|---|---|
| 1. Kang et al.: stimulated and control peripheral blood mononuclear cell samples from eight people with lupus support comparisons of cell-type-specific transcription. | confirmed | Results: "From each of 8 lupus patients, PBMCs were activated with recombinant IFN-β or left untreated for 6 hours" [H1-O1] and "Demultiplexing individuals enables the use of the 8 individuals within each pool as biological replicates to quantitatively assess cell type-specific IFN-β responses in PBMCs" [H1-O3]. To add when the claim is reused: the stimulus was IFN-β, cell type is assigned from the transcriptome, and the pairing in the test is not stated. |
| 2. 200FG: the investigators profiled cytokine production in blood cell samples from 197 people. | confirmed | Abstract: "we profiled cytokines produced by peripheral blood mononuclear cells from 197 individuals of European origin from the 200 Functional Genomics (200FG) cohort" [H2-O1]. To add when the claim is reused: 197 is the cohort over three sampling years [H2-O1]; single analyses used subsets, 73 people for the 2009 variability result [H2-O2] and 79 for genetic discovery [H2-O1]. |
| 3. PMID 20421472 is a time course of inflammation in human skin, a non-infectious human challenge that distinguishes an early response from later resolution. | corrected, at abstract level only | Abstract: "cantharidin-induced skin blisters in male healthy volunteers", with onset and resolution described for two types of responders [H3-O1]. Not checkable without the full text: the sampling times and the sample size. Corrected wording, because the claim reads as a within-person time course: the paper's stated contrast is between early and delayed resolvers, and the sampled material is blister fluid and blister leukocytes. |
