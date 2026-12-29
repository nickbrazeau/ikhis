# IKHIS · Human experiments on the map

**Research draft · 2026-12-29 · v0.4.0**

[Overview](README.md) · [Experiments](EXPERIMENTS.md) · [Worked comparisons](SYNTHESIS.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Clinical outcomes](EVENTS.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · [Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Evidence review](VERIFICATION.md) · [Earlier records](INVENTORY.md) · [Six-question pilot](PILOT.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

**81 comparisons · 115 HOST results · 59 publications**

Each comparison specifies the condition and its reference. A single report can supply several measurements or comparisons. Multiple links to a measurement reuse that result. The counts do not measure independence or certainty.

Read higher and lower relative to the reference. Earlier and faster refer to timing. A mixed result varies by outcome, time or subgroup. A response can be present in both groups. An undetected response or a difference that is unclear does not establish equivalence.

**Controlled** includes parallel cell conditions, paired controls and assigned groups. Only the randomized label specifies random allocation. **Over time** uses an earlier measurement, including estimates within a single trial arm. **Group comparison** uses populations, cell subsets, sites or target systems. **Model reference** compares an observation to a calculated expectation.

## How each comparison relates to an arrow

- **Input varied** · The investigators varied the named input and recorded a relevant response.
- **Response measured** · The study measured the indicated response or feature. It may have varied a different input.
- **Related readout** · A neighboring measurement helps interpret the link. It does not test the stated relationship.

The chart marks 42 links with a varied input and 64 further links with a measured response. Another 50 have related measurements only. A link can have several roles across studies. An unmarked link can have background references or tagged results. See [coverage by family](COVERAGE.md#experiments) for reports, null results and marked links.

| Family | Comparisons | Controlled | HOST results |
|---|---:|---:|---:|
| [Cell renewal](#f01) | 5 | 4 | 6 |
| [Barriers](#f02) | 5 | 4 | 7 |
| [Sensing](#f03) | 4 | 4 | 6 |
| [Coordination](#f04) | 6 | 4 | 10 |
| [Antigen presentation](#f05) | 7 | 6 | 9 |
| [Clonal selection](#f06) | 11 | 7 | 13 |
| [Extracellular clearance](#f07) | 5 | 5 | 8 |
| [Cellular control](#f08) | 6 | 5 | 10 |
| [Antibodies](#f09) | 7 | 6 | 12 |
| [Immune memory](#f10) | 8 | 3 | 13 |
| [Regulation](#f11) | 6 | 5 | 8 |
| [Tissue repair](#f12) | 11 | 7 | 13 |

<a id="f01"></a>
## F01 · Cell renewal

<a id="csf-blood"></a>
### Circulating counts during growth factor treatment

[Open on the network](index.html#network/experiment/csf-blood) · People · Controlled · Randomized groups

**Condition** · Immediate filgrastim

**Reference** · Initial observation

[Dale 1993](SOURCES.md#8490166) · [PMID 8490166](https://pubmed.ncbi.nlm.nih.gov/8490166/) · [DOI](https://doi.org/10.1182/blood.v81.10.2496.2496) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/)

**Higher** · [Median blood neutrophil count](EVIDENCE.md#p01-h2)

6.10 vs 0.21 ×10⁹/L P ≤ .001. Ranges 0.03–19.44 vs 0.00–1.55.

- Severe chronic neutropenia, filgrastim trial · Peripheral blood
- 62 of 63 vs 60 of 60 assigned · 5 vs 4 months
- Weekly medians contribute. One post-assignment exclusion. Subsequent treatment in 58 controls is a repeat period.
- Article and tables · Table 2, A and B, Methods

- **Input varied** · [G-CSF · raises blood count · Neutrophil](index.html#network/mol.csf3~cell.neutrophil) · The trial varied growth factor treatment and counted neutrophils in blood. The result addresses circulating abundance. [P01-H2](EVIDENCE.md#p01-h2)
- **Related readout** · [Neutrophil supply · replenishes · Circulation](index.html#network/fn.maintain-neutrophil-supply~fn.circulate) · An absolute count is a snapshot of a pool. A count cannot partition production, release and exit. [P01-H2](EVIDENCE.md#p01-h2)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="csf-journey"></a>
### Time from marrow to blood

[Open on the network](index.html#network/experiment/csf-journey) · People · Controlled · Assigned groups

**Condition** · Two groups receiving G-CSF

**Reference** · Untreated volunteers

[Price 1996](SOURCES.md#8704192) · [PMID 8704192](https://pubmed.ncbi.nlm.nih.gov/8704192/) · [DOI](https://doi.org/10.1182/blood.v88.1.335.bloodjournal881335) · [Reviewed copy](https://www.sciencedirect.com/science/article/pii/S0006497120646377)

> Catalog note · The marrow transit curves use a subset. The full volunteer count also includes a separate skin-response group.

**Lower** · [Estimated transit time after the last division](EVIDENCE.md#marrow-transit)

Mean transit time was 6.4 days in untreated volunteers and 4.3 and 2.9 days in the two treated groups. Blood half-disappearance times did not clearly separate. Standard errors 0.3, 0.2 and 0.1 days, respectively. P &lt; 0.01 across reported levels.

- Healthy younger and older volunteers · Marrow and circulating neutrophils
- 51 volunteers overall. Transit estimates used six controls and ten and 12 people in the lower and higher exposure groups. · Transit estimated from serial blood observations during follow-up, distinct from the day-five marrow sample
- A transit estimate and time in circulating blood measure different processes. These volunteers had normal marrow function.
- Article results and figures · Study design and Figure 2, marrow postmitotic transit and sample sizes. Table 1, separate blood kinetics.

- **Input varied** · [G-CSF · can speed transit · Marrow egress](index.html#network/mol.csf3~fn.release-marrow) · The tracer comparison spans cell maturation and entry into blood. The time spent crossing the marrow boundary was not measured separately. [marrow-transit](EVIDENCE.md#marrow-transit)
- **Response measured** · [Marrow egress · supplies · Blood](index.html#network/fn.release-marrow~site.blood) · The marker appears in the blood after marrow transit. The estimate comes from a subset with usable kinetics. [marrow-transit](EVIDENCE.md#marrow-transit)
- **Related readout** · [Neutrophil supply · replenishes · Circulation](index.html#network/fn.maintain-neutrophil-supply~fn.circulate) · A transit time alone cannot give the number of new cells available per day. [marrow-transit](EVIDENCE.md#marrow-transit)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="cxcr4-count"></a>
### Time above a circulating count threshold

[Open on the network](index.html#network/experiment/cxcr4-count) · People · Controlled · Randomized groups

**Condition** · Mavorixafor in WHIM syndrome

**Reference** · Placebo

[Badolato 2024](SOURCES.md#38643510) · [PMID 38643510](https://pubmed.ncbi.nlm.nih.gov/38643510/) · [DOI](https://doi.org/10.1182/blood.2023022658) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11251404/)

**Higher** · [Daily time above the neutrophil threshold](EVIDENCE.md#whim-count)

Adjusted mean 15.0 vs 2.8 hours above the study threshold. Reported contrast 12.3 hours. 95% CI 7.2–17.4 hours. P &lt; .001.

- Adolescents and adults with WHIM syndrome · Peripheral blood
- 14 vs 17 assigned · Repeated 24-hour assessments over 52 weeks
- The threshold was 500 neutrophils/µL. Duration above it cannot isolate the rate of new cell production.
- Article and tables · Table 2, overall TATANC, and methods

- **Input varied** · [CXCR4 · blood count · Neutrophil](index.html#network/mol.cxcr4~cell.neutrophil) · The trial assigned a receptor antagonist or placebo. Its endpoint was hours above a threshold, which differs from a cell count at a single visit. [whim-count](EVIDENCE.md#whim-count)
- **Related readout** · [CXCR4 · limits · Marrow egress](index.html#network/mol.cxcr4~fn.release-marrow) · The trial perturbed CXCR4 signaling but recorded time above a blood count threshold. It did not time the exit of cells from marrow. [whim-count](EVIDENCE.md#whim-count)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="rar-expansion"></a>
### A larger precursor pool and a smaller myeloid share

[Open on the network](index.html#network/experiment/rar-expansion) · Cell assays · Controlled · Parallel conditions

**Condition** · Broad retinoic acid receptor antagonism

**Reference** · Parallel cultures without the antagonist

[Brown 2017](SOURCES.md#27412076) · [PMID 27412076](https://pubmed.ncbi.nlm.nih.gov/27412076/) · [DOI](https://doi.org/10.1007/s00005-016-0411-0) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5274652/)

> Catalog note · The human precursor comparisons in Figures 2 and 3 have different replicate structures. The separate cell-line experiments are outside this reading.

**Higher** · [Expansion of cells retaining a stem and progenitor phenotype](EVIDENCE.md#rar-precursors)

The mean number of marker-defined cells expanded about 18-fold with broad receptor antagonism versus about 8-fold in controls. The alpha-selective antagonist also increased expansion. The gamma-selective comparison showed no improvement. Approximate means for broad antagonism and control. The figure shows standard errors. Eight further donors were described separately.

- Normal human hematopoietic stem and progenitor cell preparations · Human blood-forming precursor cultures
- Seven donors for the displayed comparison in Figure 3a · Day 30
- The numerical contrast concerns broad antagonism. The alpha-selective result is directional. The marker combination cannot establish long-term stem cell function.
- Article results and figures · Results, short-term expansion and Figure 3a

**Lower** · [Granulocyte and macrophage colony share](EVIDENCE.md#rar-colonies)

Granulocyte and macrophage colonies made up 56% versus 93% of colonies. Absolute colony output increased despite the smaller share. The two donors provide little information on between-person variation. The text does not report an interval for this share.

- Normal human hematopoietic stem and progenitor cell preparations · Human blood-forming precursor cultures
- Two donors in the colony comparison · Cells assessed after two weeks of culture
- This is the composition of colony output. A stem cell lineage tree cannot be recovered from these proportions.
- Article results and figures · Results, short-term expansion, paragraph following Figure 3a and Figure 3b

- **Related readout** · [RARα · can limit expansion · Blood stem cells &amp; progenitors](index.html#network/mol.rara~cell.hspc) · The report separately tested the alpha receptor. The numerical fold difference uses the broader intervention. [rar-precursors](EVIDENCE.md#rar-precursors)
- **Response measured** · [Blood stem cells &amp; progenitors · give rise to · Myeloid progenitor](index.html#network/cell.hspc~cell.myeloid-progenitor) · Granulocyte and macrophage colonies arose from precursor preparations in both conditions. Different colony frequencies do not identify individual lineage transitions. [rar-colonies](EVIDENCE.md#rar-colonies)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="cord-differentiation"></a>
### Following a changing granulocyte phenotype

[Open on the network](index.html#network/experiment/cord-differentiation) · Cell assays · Over time · Repeated sampling

**Condition** · Later cord cell populations

**Reference** · Starting precursor population

[Jie 2017](SOURCES.md#28700636) · [PMID 28700636](https://pubmed.ncbi.nlm.nih.gov/28700636/) · [DOI](https://doi.org/10.1371/journal.pone.0180832) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5507460/)

> Catalog note · The atlas uses only the serial phenotype of the human cord blood cells in Figure 2. The other experimental systems in this report are outside the comparison.

**Higher** · [Share of cells positive for the granulocyte marker CD66b](EVIDENCE.md#cord-phenotype)

CD66b was low or undetectable initially. At day 18 the authors reported 61.5% CD66b-positive cells, with CD34 and CD133 each below 1%. The authors give ±5.3 percentage points for CD66b. The donor denominator and the meaning of this spread are unclear in this passage.

- Hematopoietic progenitors isolated from human umbilical cord blood · Cord blood cell cultures
- Cell fractions in the reported cultures. Figure 2B identifies three independent expansion experiments. Panels C and D give representative marker distributions. · Starting population through day 18
- The observations follow a population. They neither trace an individual progenitor nor identify every CD66b-positive cell as a mature neutrophil.
- Article results and figures · Results, large-scale generation, final paragraph and Figure 2A–D

- **Response measured** · [Myeloid progenitor · matures into · Neutrophil](index.html#network/cell.myeloid-progenitor~cell.neutrophil) · A granulocyte marker appeared as precursor markers declined. The series did not isolate the exact transition from a committed progenitor to a mature neutrophil. [cord-phenotype](EVIDENCE.md#cord-phenotype)

Related questions · [From marrow to blood and skin](ATLAS.md#marrow-egress)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)


<a id="f02"></a>
## F02 · Barriers

<a id="cf-bronchial"></a>
### Liquid height and particle movement

[Open on the network](index.html#network/experiment/cf-bronchial) · Cell assays · Controlled · Parallel conditions

**Condition** · Triple CFTR modulation in bronchial cultures

**Reference** · Vehicle in parallel cultures

[Douglas 2025](SOURCES.md#40013020) · [PMID 40013020](https://pubmed.ncbi.nlm.nih.gov/40013020/) · [DOI](https://doi.org/10.1183/23120541.00445-2024) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11863070/)

> Catalog note · The atlas compares triple CFTR modulation with vehicle. Figure 2a and Figure 3a have different donor counts. Other treatment arms remain outside this comparison.

**Higher** · [Height of the liquid layer above airway cells](EVIDENCE.md#cf-layer)

Mean height was 15.21 µm with triple therapy versus 8.48 µm with vehicle. The authors report a significant increase. No confidence interval for this difference is given in the text.

- Bronchial epithelial cultures from donors with cystic fibrosis · Differentiated bronchial epithelium
- At least five culture inserts from two donors · 48 hours
- Height is a local proxy for hydration. Multiple inserts cannot establish reproducibility across more than the two donors.
- Article results and figures · Results, airway surface liquid height and Figure 2a

**Higher** · [Speed of particles on the epithelial surface](EVIDENCE.md#cf-particles)

Mean transport speed was 61.95 µm/s with triple therapy versus 6.58 µm/s with vehicle. No interval for this contrast in the text. The figure includes additional treatment arms.

- Bronchial epithelial cultures from donors with cystic fibrosis · Differentiated bronchial epithelium
- Seven culture inserts from four donors · 48 hours
- The experiment follows particles on a cultured surface. The two donors contributing liquid height cannot be assumed to represent all four contributing transport.
- Article results and figures · Results, mucociliary transport and Figure 3a

- **Input varied** · [CFTR · regulates · Mucus hydration](index.html#network/mol.cftr~fn.hydrate) · The treatment targeted CFTR. The height of the liquid layer is a local measure of hydration. [cf-layer](EVIDENCE.md#cf-layer)
- **Input varied** · [CFTR · can aid transport · Surface clearance](index.html#network/mol.cftr~fn.clear-surfaces) · Particles moved faster under triple therapy. The transport experiment used more donors than the liquid height experiment. [cf-particles](EVIDENCE.md#cf-particles)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The particles were tracked. Ciliary beating was not isolated as the cause of the difference. [cf-particles](EVIDENCE.md#cf-particles)

Related questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="cilia-load"></a>
### Faster beats across a smaller coordinated area

[Open on the network](index.html#network/experiment/cilia-load) · Cell assays · Over time · Repeated sampling

**Condition** · After removing surface mucus

**Reference** · With mucus present or restored

[Chioccioli 2019](SOURCES.md#30992452) · [PMID 30992452](https://pubmed.ncbi.nlm.nih.gov/30992452/) · [DOI](https://doi.org/10.1038/s41467-019-09798-3) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6467870/)

**Higher** · [Mean ciliary beat frequency](EVIDENCE.md#cilia-speed)

The donor averages ranged from 8.4 to 10 Hz after removal and from 2.4 to 5.1 Hz with mucus present. The authors report a significant condition difference. The ranges describe averages across samples, without confidence limits.

- Bronchial epithelial cells from people with cystic fibrosis, samples S1 to S3 · Ciliated bronchial epithelium
- Three donors. Each distribution includes at least 20 image fields. · After removal at hours 2 and 26 versus hours 0, 24 and 48 with mucus
- Mucus removal changes the load on the cilia. Neither fluid height nor net clearance can be inferred from frequency.
- Article results and figures · Results, mucus removal and regeneration, Figure 3a–d

**Lower** · [Spatial extent of coordinated beating](EVIDENCE.md#cilia-range)

The region of coordinated motion became smaller after mucus removal and enlarged again as mucus returned. Figure 3i shows geometric means and geometric standard deviations. The authors report significant changes between successive conditions.

- Bronchial epithelial cells from people with cystic fibrosis, samples S1 to S3 · Ciliated bronchial epithelium
- Three donors in the repeated series in Figure 3i · Two cycles of removal and regrowth over 48 hours
- This is a spatial measure derived from images. More rapid motion and shorter-range coordination can occur together.
- Article results and figures · Results, mucus removal and regeneration, Figure 3g–j

- **Response measured** · [Epithelial cell · can bear · Motile cilia](index.html#network/cell.epithelium~site.cilia) · Both outcomes describe motion at the epithelial surface. Mucus removal increased the average beat frequency while reducing spatial coordination. [cilia-speed](EVIDENCE.md#cilia-speed) · [cilia-range](EVIDENCE.md#cilia-range)
- **Related readout** · [Mucus hydration · supports · Motile cilia](index.html#network/fn.hydrate~site.cilia) · The investigators varied the presence of mucus. This also changes mechanical load, so the experiment cannot isolate hydration. [cilia-speed](EVIDENCE.md#cilia-speed) · [cilia-range](EVIDENCE.md#cilia-range)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · Neither beat frequency nor the span of coordinated motion gives the speed of a particle on the surface. [cilia-speed](EVIDENCE.md#cilia-speed) · [cilia-range](EVIDENCE.md#cilia-range)

Related questions · [Ciliary transport](ATLAS.md#ciliary-transport)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="surface-purines"></a>
### Signals that sustain the liquid layer

[Open on the network](index.html#network/experiment/surface-purines) · Cell assays · Controlled · Parallel conditions

**Condition** · Loss of extracellular ATP and adenosine

**Reference** · Vehicle alone

[Button 2013](SOURCES.md#23757023) · [PMID 23757023](https://pubmed.ncbi.nlm.nih.gov/23757023/) · [DOI](https://doi.org/10.1126/scisignal.2003755) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3791865/)

**Lower** · [Steady-state airway liquid height](EVIDENCE.md#surface-purines)

With both signals removed, the layer compressed to about 3 µm and the cilia flattened. With vehicle, height returned to about 7 µm. Approximate heights. Figure 1A reports means with standard errors and P &lt; .05 versus vehicle.

- Differentiated human bronchial epithelial cultures · Airway surface liquid and underlying epithelium
- Six cultures per group. Distinct donor count unspecified in Figure 1A. · During reabsorption after the initial fluid addition
- The joint perturbation cannot assign a separate effect to each molecule. Flattening describes shape, without a beat frequency.
- Article results and figures · Results, first paragraph on steady-state hydration and Figure 1A

- **Response measured** · [Epithelial cell · balances fluid · Mucus hydration](index.html#network/cell.epithelium~fn.hydrate) · In the same type of epithelium, removing two extracellular signals changed how much liquid remained at the surface. [surface-purines](EVIDENCE.md#surface-purines)
- **Response measured** · [Mucus hydration · supports · Motile cilia](index.html#network/fn.hydrate~site.cilia) · The authors describe a thinner layer and flattened cilia together. They did not measure the contribution of ciliary motion to clearance in this comparison. [surface-purines](EVIDENCE.md#surface-purines)

Related questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="saline-clearance"></a>
### Clearance after two pretreatments

[Open on the network](index.html#network/experiment/saline-clearance) · People · Controlled · Randomized groups

**Condition** · Saline after placebo

**Reference** · Saline after amiloride

[Donaldson 2006](SOURCES.md#16421365) · [PMID 16421365](https://pubmed.ncbi.nlm.nih.gov/16421365/) · [DOI](https://doi.org/10.1056/nejmoa043891) · [Reviewed copy](https://cdr.lib.unc.edu/downloads/ht24wr37m)

**Higher** · [One-hour mucus clearance](EVIDENCE.md#airway-transport)

Mean one-hour clearance was 14.0% versus 7.0%. Standard errors 2.0 and 1.5 percentage points. P = .02.

- People with cystic fibrosis · Lower airways
- 24 randomized (12 per group). The modified intention-to-treat analysis excluded one in the placebo arm and two in the amiloride arm. · Day 26, sustained effect measured at least eight hours after treatment
- Both groups received hypertonic saline. Three participants left the endpoint analysis because of adverse events. Tracer transport and clinical illness are separate outcomes.
- Article and tables · Results, Demographic characteristics, Table 1 and Figure 2C

- **Response measured** · [Respiratory tract · clearance measured · Surface clearance](index.html#network/site.airway~fn.clear-surfaces) · Both groups received saline. The contrast in one-hour tracer clearance is between pretreatments. [airway-transport](EVIDENCE.md#airway-transport)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · People in both arms received saline. The trial compared pretreatments and measured clearance without isolating ciliary motion. [airway-transport](EVIDENCE.md#airway-transport)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="epithelial-tslp"></a>
### A signal released by airway epithelium

[Open on the network](index.html#network/experiment/epithelial-tslp) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-1 and TNF in airway epithelial cultures

**Reference** · Basal conditions

[Allakhverdi 2007](SOURCES.md#17242164) · [PMID 17242164](https://pubmed.ncbi.nlm.nih.gov/17242164/) · [DOI](https://doi.org/10.1084/jem.20062211) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118732/)

> Catalog note · The airway epithelial comparison and the mast cell comparisons are separate human experiments. The mast cells were derived from progenitors. The article does not follow individual patients from epithelial signaling to symptoms.

**Higher** · [TSLP in fluid from airway epithelial cells](EVIDENCE.md#epithelial-tslp)

Human epithelial cultures released TSLP in response to the cytokine combination. Figure 3A reports means with standard errors. The text gives no interval for this contrast.

- Human small airway epithelial cells · Small airway epithelium
- Figure 3A reports five measurements in the series. The number of independent donors is unspecified. · 48 hours
- The experiment identifies output from the cultures. It does not measure airway barrier integrity or a change in a person’s symptoms.
- Article results and figures · Results, epithelial TSLP production and Figure 3A

- **Response measured** · [Epithelial cell · releases · TSLP](index.html#network/cell.epithelium~mol.tslp) · The study measured TSLP in fluid from the epithelial cultures. A separate experiment in this paper studied the responding mast cells. [epithelial-tslp](EVIDENCE.md#epithelial-tslp)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)


<a id="f03"></a>
## F03 · Sensing

<a id="mast-output"></a>
### Which signals change when a mast cell responds?

[Open on the network](index.html#network/experiment/mast-output) · Cell assays · Controlled · Parallel conditions

**Condition** · TSLP added to IL-1β and TNF

**Reference** · IL-1β and TNF alone

[Allakhverdi 2007](SOURCES.md#17242164) · [PMID 17242164](https://pubmed.ncbi.nlm.nih.gov/17242164/) · [DOI](https://doi.org/10.1084/jem.20062211) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118732/)

> Catalog note · The airway epithelial comparison and the mast cell comparisons are separate human experiments. The mast cells were derived from progenitors. The article does not follow individual patients from epithelial signaling to symptoms.

**Higher** · [IL-13 secretion by human mast cells](EVIDENCE.md#mast-il13)

Adding TSLP increased IL-13 secretion. IL-5 and IL-6 also rose in this setting. The figure displays means and standard errors. The text does not give a numerical IL-13 contrast.

- Mast cells derived from human progenitors · Mast cell culture fluid
- Figure 2 reports n = 11. The caption does not equate these with distinct donors. · 24 hours
- The inflammatory background matters. This comparison cannot establish the same effect of TSLP alone.
- Article results and figures · Results, mast cell cytokine secretion and Figure 2A

**No clear difference** · [CCL2 secretion by human mast cells](EVIDENCE.md#mast-ccl2)

CCL2 was 3912 pg/mL with TSLP versus 3512 pg/mL without it. The investigators reported no clear change. The reported spreads were ±669 and ±346 pg/mL respectively. No interval for the difference is given.

- Mast cells derived from human progenitors · Mast cell culture fluid
- The text gives no separate CCL2 sample count. Figure 2 reports n = 11 for its panel. · 24-hour secretion comparison
- The background cytokines already induced CCL2. A lack of a clear additional effect does not demonstrate equivalence.
- Article results and figures · Results, paragraph accompanying Figure 2, CCL2 values in text

- **Input varied** · [TSLP · can activate · Mast cell](index.html#network/mol.tslp~cell.mast) · The same added signal had different effects across two secreted proteins. The mast cells came from progenitors. [mast-il13](EVIDENCE.md#mast-il13) · [mast-ccl2](EVIDENCE.md#mast-ccl2)
- **Response measured** · [Mast cell · can secrete · IL-13](index.html#network/cell.mast~mol.il13) · The investigators measured IL-13 released by these cells under both conditions. [mast-il13](EVIDENCE.md#mast-il13)
- **Response measured** · [Mast cell · secretes signals · Mediator release](index.html#network/cell.mast~fn.release-mediators) · An increase in one cytokine did not extend to all mediators. [mast-il13](EVIDENCE.md#mast-il13) · [mast-ccl2](EVIDENCE.md#mast-ccl2)
- **Related readout** · [Mast cell · releases · Tryptase](index.html#network/cell.mast~mol.tryptase) · The cytokine measurement alone cannot establish granule release or a change in circulating tryptase. [mast-il13](EVIDENCE.md#mast-il13)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="urate-stages"></a>
### More precursor protein without a clear RNA increase

[Open on the network](index.html#network/experiment/urate-stages) · Cell assays · Controlled · Parallel conditions

**Condition** · Urate crystals in isolated monocytes

**Reference** · Vehicle control

[Chung 2016](SOURCES.md#27694988) · [PMID 27694988](https://pubmed.ncbi.nlm.nih.gov/27694988/) · [DOI](https://doi.org/10.1038/srep34533) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5046103/)

> Catalog note · The atlas separates intracellular precursor protein, transcript and extracellular protein. The text and Figure 1b describe the reference for the reported fold changes differently.

**Higher** · [Intracellular pro-IL-1β protein](EVIDENCE.md#urate-precursor)

The report describes 2.4-fold and 3.8-fold increases in precursor protein at 30 and 60 minutes. Both P &lt; .05 versus vehicle in the text. Figure 1b describes normalization to time zero. The exact fold reference is ambiguous.

- Primary blood monocytes from healthy donors · Isolated human monocytes
- Three donors in three independent experiments · 30 and 60 minutes
- The values describe the intracellular precursor. The comparison cannot quantify secretion or inflammasome assembly.
- Article results and figures · Results, rapid precursor production and Figure 1a–b

**No clear difference** · [IL1B transcript in blood monocytes](EVIDENCE.md#urate-rna)

The authors report no significant change in IL1B RNA in the comparison in Figure 1f. The figure gives individual points and a mean. No equivalence margin or confidence interval is reported.

- Primary blood monocytes from healthy donors · Isolated human monocytes
- Three donors in three independent experiments in Figure 1f · Early response in the first-hour series
- This assay measures transcript abundance. A change in available protein can occur without a detectable rise in RNA.
- Article results and figures · Results, rapid precursor production, paragraph on RNA and Figure 1f

- **Input varied** · [Urate · can raise precursor · IL-1β](index.html#network/mol.urate~mol.il1b) · The investigators varied the crystal exposure and measured two different stages of production. Only the protein comparison showed an increase. [urate-precursor](EVIDENCE.md#urate-precursor) · [urate-rna](EVIDENCE.md#urate-rna)
- **Response measured** · [Monocyte · can make · IL-1β](index.html#network/cell.monocyte~mol.il1b) · The study identified the cell and measured its intracellular protein and RNA. The two readouts carry different information. [urate-precursor](EVIDENCE.md#urate-precursor) · [urate-rna](EVIDENCE.md#urate-rna)
- **Related readout** · [Urate · crystal signal · Inflammasome](index.html#network/mol.urate~mol.inflammasome) · An increase in precursor does not establish assembly of an inflammasome. [urate-precursor](EVIDENCE.md#urate-precursor)
- **Related readout** · [Inflammasome · matures · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · The protein quantified in these panels is upstream of maturation. [urate-precursor](EVIDENCE.md#urate-precursor)

Related questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="urate-alone"></a>
### A different endpoint in mixed blood cells

[Open on the network](index.html#network/experiment/urate-alone) · Cell assays · Controlled · Parallel conditions

**Condition** · Urate crystals alone in blood mononuclear cells

**Reference** · Unstimulated cultures

[Joosten 2010](SOURCES.md#20662061) · [PMID 20662061](https://pubmed.ncbi.nlm.nih.gov/20662061/) · [DOI](https://doi.org/10.1002/art.27667) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2970687/)

> Catalog note · Only the human blood cell panels contribute results. The species label in Figure 1A differs from the prose. The article’s genetic experiments in animals provide no direct human genetic comparison here.

**No response detected** · [IL-1β release after urate crystals alone](EVIDENCE.md#urate-alone)

The report describes no induction of extracellular IL-1β by crystals alone in human blood mononuclear cells. Figure 1A identifies means and standard errors. The prose calls the human data unshown and assigns this panel to mice.

- Peripheral blood mononuclear cells from healthy donors · Human blood cell culture fluid
- Eight healthy donors according to the human caption of Figure 1A · 24 hours
- The negative human result is stated in the text. The inconsistent panel attribution limits confidence in the exact human denominator.
- Article results and figures · Results, opening subsection, and human caption of Figure 1A

- **Response measured** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · No induction was reported for this stimulus alone in mixed human blood cells. A different cell preparation or an intracellular endpoint can give a different result. [urate-alone](EVIDENCE.md#urate-alone)
- **Related readout** · [Urate · can raise precursor · IL-1β](index.html#network/mol.urate~mol.il1b) · This experiment measured extracellular protein a day later. It cannot refute an early intracellular change in purified monocytes. [urate-alone](EVIDENCE.md#urate-alone)
- **Related readout** · [Urate · crystal signal · Inflammasome](index.html#network/mol.urate~mol.inflammasome) · The result concerns release in a mixed cell preparation. It cannot identify the molecular step that limited release. [urate-alone](EVIDENCE.md#urate-alone)

Related questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="urate-processing"></a>
### Protein release during a change in processing

[Open on the network](index.html#network/experiment/urate-processing) · Cell assays · Controlled · Parallel conditions

**Condition** · Caspase-1 inhibition under a combined sterile signal

**Reference** · The same signal without inhibition

[Joosten 2010](SOURCES.md#20662061) · [PMID 20662061](https://pubmed.ncbi.nlm.nih.gov/20662061/) · [DOI](https://doi.org/10.1002/art.27667) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2970687/)

> Catalog note · Only the human blood cell panels contribute results. The species label in Figure 1A differs from the prose. The article’s genetic experiments in animals provide no direct human genetic comparison here.

**Lower** · [Extracellular IL-1β during caspase-1 inhibition](EVIDENCE.md#urate-processing)

Less extracellular IL-1β was detected during inhibition. Figure 2D reports means with standard errors. The text gives no confidence interval for the reduction.

- Peripheral blood mononuclear cells from healthy donors · Human blood cell culture fluid
- Four healthy donors · 24 hours
- The intervention addressed a processing enzyme. It did not identify the upstream sensor in these human cells or directly measure precursor cleavage.
- Article results and figures · Results, human blood cell inhibition comparison and Figure 2D

- **Response measured** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · The study measured released IL-1β under a combined signal. Inhibiting one enzyme reduced the extracellular readout. [urate-processing](EVIDENCE.md#urate-processing)
- **Related readout** · [Inflammasome · matures · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · The study perturbed a downstream enzyme and measured released protein. The experiment did not isolate an intact inflammasome or measure cleavage directly. [urate-processing](EVIDENCE.md#urate-processing)
- **Related readout** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · Extracellular cytokine output changed under the same combined inflammatory signal. The effect concerns one mediator. [urate-processing](EVIDENCE.md#urate-processing)

Related questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)


<a id="f04"></a>
## F04 · Coordination

<a id="lymph-adhesion"></a>
### Two adhesion proteins appear on different schedules

[Open on the network](index.html#network/experiment/lymph-adhesion) · Cell assays · Controlled · Parallel conditions

**Condition** · TNF exposure of lymphatic endothelial cells

**Reference** · Unstimulated cells

[Johnson 2006](SOURCES.md#17116732) · [PMID 17116732](https://pubmed.ncbi.nlm.nih.gov/17116732/) · [DOI](https://doi.org/10.1084/jem.20051759) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118156/)

> Catalog note · Only the human lymphatic endothelial and dendritic cell experiments contribute results. The paper also contains animal work. Cell passage here runs from the tissue side toward a lymphatic lumen.

**Higher** · [Surface ICAM-1 on lymphatic endothelial cells](EVIDENCE.md#lymph-icam)

ICAM-1 increased from a low resting level. The reported half-time for ICAM-1 and VCAM-1 induction was 6 to 12 hours. The 24-hour comparison shows means and standard errors. The reported 40- to 80-fold range covers three adhesion molecules.

- Lymphatic endothelial cells from human skin · Dermal lymphatic endothelium
- Figure 2B reports n = 3. The number of unique donors is unspecified. · 24 hours with a separate time course through 48 hours
- The range is not an ICAM-1-specific estimate. The sampled cells line lymphatic vessels.
- Article results and figures · Results, cytokine induction, Figures 2B and 3B

**Higher** · [Surface E-selectin on lymphatic endothelial cells](EVIDENCE.md#lymph-selectin)

E-selectin rose transiently, with a reported induction half-time of about 4 hours. The representative histograms do not give a between-donor interval for this timing.

- Lymphatic endothelial cells from human skin · Dermal lymphatic endothelium
- Representative cell distributions in Figure 3C. The independent donor count is unspecified. · Time course through 48 hours
- The early increase in surface protein is distinct from sustained expression and from binding a leukocyte.
- Article results and figures · Results, cytokine induction and Figure 3C

- **Input varied** · [TNF · can increase · ICAM-1](index.html#network/mol.tnf~mol.icam1) · The experiment varied TNF and measured surface ICAM-1 on human dermal lymphatic endothelium. [lymph-icam](EVIDENCE.md#lymph-icam)
- **Input varied** · [TNF · can induce · E-selectin](index.html#network/mol.tnf~mol.sele) · The same signal increased surface E-selectin transiently. The half-time concerns induction. [lymph-selectin](EVIDENCE.md#lymph-selectin)
- **Response measured** · [Endothelial cell · can display · ICAM-1](index.html#network/cell.endothelium~mol.icam1) · The measured protein was on the endothelial cells. Passage across that layer required a separate experiment. [lymph-icam](EVIDENCE.md#lymph-icam)
- **Response measured** · [Endothelial cell · can display · E-selectin](index.html#network/cell.endothelium~mol.sele) · The time series shows that the endothelial surface changes during the response. [lymph-selectin](EVIDENCE.md#lymph-selectin)

[Back to Coordination](#f04) · [All experiments](EXPERIMENTS.md)

<a id="lymph-passage"></a>
### Crossing a lymphatic lining

[Open on the network](index.html#network/experiment/lymph-passage) · Cell assays · Controlled · Parallel conditions

**Condition** · ICAM-1 blockade on an activated lining

**Reference** · Control antibody on an activated lining

[Johnson 2006](SOURCES.md#17116732) · [PMID 17116732](https://pubmed.ncbi.nlm.nih.gov/17116732/) · [DOI](https://doi.org/10.1084/jem.20051759) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118156/)

> Catalog note · Only the human lymphatic endothelial and dendritic cell experiments contribute results. The paper also contains animal work. Cell passage here runs from the tissue side toward a lymphatic lumen.

**Lower** · [Dendritic cell passage across activated lymphatic endothelium](EVIDENCE.md#lymph-passage)

ICAM-1 blockade reduced the extra passage seen with an activated lining. Some cells crossed even the unstimulated lining. The time course shows means with standard errors. The text gives no interval for the inhibition.

- Human monocyte-derived dendritic cells and dermal lymphatic endothelium · Human lymphatic endothelial layer
- Figure 7C reports n = 4. Figure 7D summarizes three independent experiments. · Passage tracked over 12 hours
- The cells crossed from the tissue side toward the lumen. This experiment cannot estimate movement from blood into tissue or arrival at a node.
- Article results and figures · Results, analysis of transmigration, Figure 7A, C and D

- **Input varied** · [ICAM-1 · aids passage · Dendritic cell](index.html#network/mol.icam1~cell.dc) · The investigators changed ICAM-1 availability and counted the passage of dendritic cells. [lymph-passage](EVIDENCE.md#lymph-passage)
- **Response measured** · [Endothelial cell · lines · Lymphatic vessel](index.html#network/cell.endothelium~site.lymphatic) · The model used a human dermal lymphatic endothelial layer. [lymph-passage](EVIDENCE.md#lymph-passage)
- **Related readout** · [ICAM-1 · supports · Recruitment](index.html#network/mol.icam1~fn.recruit-cells-into-tissue) · The direction here is toward lymph. Blood-to-tissue recruitment has a different starting point. [lymph-passage](EVIDENCE.md#lymph-passage)
- **Related readout** · [Dendritic cell · migrates to · Draining node](index.html#network/cell.dc~site.node) · Crossing a lining is one stage of the route to a node. The study did not count human cells arriving at the node. [lymph-passage](EVIDENCE.md#lymph-passage)

[Back to Coordination](#f04) · [All experiments](EXPERIMENTS.md)

<a id="vascular-adhesion"></a>
### Surface contact and the limit of an adhesion assay

[Open on the network](index.html#network/experiment/vascular-adhesion) · Cell assays · Controlled · Parallel conditions

**Condition** · A miR-31 mimic in TNF-stimulated endothelium

**Reference** · A control mimic with the same stimulation

[Suárez 2010](SOURCES.md#19949084) · [PMID 19949084](https://pubmed.ncbi.nlm.nih.gov/19949084/) · [DOI](https://doi.org/10.4049/jimmunol.0902369) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797568/)

> Catalog note · Figures 2 and 4 report protein abundance and neutrophil adhesion separately. Technical replicates in one display cannot substitute for independent donors.

**Lower** · [Total endothelial E-selectin protein](EVIDENCE.md#vascular-selectin)

E-selectin protein was approximately 35% lower with the miR-31 mimic. Figure 2C shows means with standard errors and marks significant contrasts at P ≤ .05.

- Human umbilical vein endothelial cells and neutrophils · Vascular endothelial cells
- Four experiments in Figure 2C · Three hours into the TNF response
- The comparison concerns total protein. The intervention may affect more than one cellular target.
- Article results and figures · Results, paragraph on immunoblotting and Figure 2C

**Lower** · [Neutrophils attached to cultured vascular endothelium](EVIDENCE.md#vascular-adhesion)

Fewer neutrophils attached in the miR-31 mimic comparison. Figure 4A shows means and standard deviations within the displayed experiment. The paper reports a significant reduction.

- Human umbilical vein endothelial cells and neutrophils · Vascular endothelial cells
- The display shows triplicates from one of three experiments with similar results. · 15-minute adhesion readout
- This measures attachment. The experiment cannot attribute the entire difference to E-selectin or show how many cells crossed.
- Article results and figures · Results, final adhesion comparison and Figure 4A

- **Response measured** · [Endothelial cell · can display · E-selectin](index.html#network/cell.endothelium~mol.sele) · The investigators measured total endothelial E-selectin protein. Surface localization requires a separate measurement. [vascular-selectin](EVIDENCE.md#vascular-selectin)
- **Related readout** · [E-selectin · aids adhesion · Recruitment](index.html#network/mol.sele~fn.recruit-cells-into-tissue) · The intervention can affect multiple proteins. The binding result comes from a separate panel. [vascular-selectin](EVIDENCE.md#vascular-selectin)
- **Related readout** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · Binding to the lining precedes possible movement into tissue. No tissue counts were made here. [vascular-adhesion](EVIDENCE.md#vascular-adhesion)

Related questions · [Recruitment into tissue](ATLAS.md#cell-recruitment)

[Back to Coordination](#f04) · [All experiments](EXPERIMENTS.md)

<a id="ifnb-programs"></a>
### Shared and cell-specific responses to interferon

[Open on the network](index.html#network/experiment/ifnb-programs) · Cell assays · Controlled · Paired samples

**Condition** · Interferon-β in blood cells from eight donors

**Reference** · Unstimulated cells from the same donors

[Kang 2018](SOURCES.md#29227470) · [PMID 29227470](https://pubmed.ncbi.nlm.nih.gov/29227470/) · [DOI](https://doi.org/10.1038/nbt.4042) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5784859/)

> [Source notice](https://www.nature.com/articles/s41587-020-0715-9) · An author correction addresses three equations describing donor assignment. The authors state that these changes concern the written method and leave its implementation unchanged. The original text still contains the errors.

**Higher** · [Shared transcriptional response across cell types](EVIDENCE.md#interferon-shared)

The investigators reported a cluster of 401 genes with increased expression across the leukocyte groups. Thresholded gene counts. No per-gene intervals transcribed.

- Eight people with lupus contributing blood cells · Peripheral blood mononuclear cells
- 8 donors in each condition. Eight assigned cell types. · One six-hour time point
- A cell contributes a measurement nested in its donor. Pooling was linked to condition. A shared RNA response cannot establish secretion of a protein.
- Article results and figures · Results, cell-type response analysis and figure 3b

**Higher** · [Transcriptional response restricted to myeloid cells](EVIDENCE.md#interferon-restricted)

A different cluster of 767 genes increased only in the assigned myeloid cell groups. Thresholded counts depend on the expression and significance criteria.

- Eight people with lupus contributing blood cells · Peripheral blood mononuclear cells
- 8 donors in both conditions. Eight assigned cell types. · One six-hour time point
- The clusters come from one set of donors. Computational cell labels and unequal detection across cell types affect the apparent restriction.
- Article results and figures · Results, cell-type response analysis and figure 3b

- **Input varied** · [IFN-β · triggers · Type I IFN response](index.html#network/mol.ifnb~fn.respond-to-type-i-interferon) · Both patterns came from the same samples. The cell types and genes are not additional donor replicates. [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted)

[Back to Coordination](#f04) · [All experiments](EXPERIMENTS.md)

<a id="blister-count"></a>
### Cell numbers at two times after skin injury

[Open on the network](index.html#network/experiment/blister-count) · People · Over time · Within person

**Condition** · The later sample at 72 hours

**Reference** · The 24-hour sample from another site on the same person

[Jenner 2014](SOURCES.md#24603711) · [PMID 24603711](https://pubmed.ncbi.nlm.nih.gov/24603711/) · [DOI](https://doi.org/10.1371/journal.pone.0089375) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3945731/)

**Lower** · [Local neutrophil numbers over time](EVIDENCE.md#skin-neutrophils)

Neutrophils predominated at 24 hours and their absolute numbers declined by 72 hours. Significant fall reported. No numeric estimate transcribed from the plots.

- Healthy male volunteers with paired skin samples · Skin blister fluid
- 20 enrolled, 17 with both samples · 24 to 72 hours
- Cell numbers reflect arrival and loss. The paired samples come from two sites. This reuses the study previously indexed as H3-O2.
- Article and tables · Results, resolution phase and figures 7–8. Earlier extraction H3-O2.

- **Response measured** · [Neutrophil · counted in · Skin](index.html#network/cell.neutrophil~site.skin) · Local cells were enumerated at two times. Each volunteer contributed two distinct sampling sites. [skin-neutrophils](EVIDENCE.md#skin-neutrophils)
- **Related readout** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · A count reflects arrival and loss. The two samples came from different sites on the same person. [skin-neutrophils](EVIDENCE.md#skin-neutrophils)

[Back to Coordination](#f04) · [All experiments](EXPERIMENTS.md)

<a id="il6-iron"></a>
### A hormone rises as circulating iron falls

[Open on the network](index.html#network/experiment/il6-iron) · People · Over time · Before and after

**Condition** · After an IL-6 infusion

**Reference** · Before infusion in the same six people

[Nemeth 2004](SOURCES.md#15124018) · [PMID 15124018](https://pubmed.ncbi.nlm.nih.gov/15124018/) · [DOI](https://doi.org/10.1172/JCI20945) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC398432/)

> Catalog note · The human comparison in Figure 4 follows six volunteers over time. The separate oral iron series, liver experiments and animal comparisons are outside this selection.

**Higher** · [Urinary hepcidin after IL-6](EVIDENCE.md#il6-hepcidin)

Urinary hepcidin rose to 7.5 times baseline on average and later moved back toward baseline. Figure 4B shows the geometric mean. P &lt; .001 in the repeated-measures analysis.

- Six healthy volunteers · Urine
- Six volunteers · Two hours after the end of the infusion, with a later urine sample at 24 hours
- Excretion is an indirect measure of hormone production. There was no concurrent placebo group.
- Article results and figures · Results, human IL-6 study, Figure 4A–B

**Lower** · [Serum iron and transferrin saturation after IL-6](EVIDENCE.md#il6-iron)

Mean serum iron fell by 34% and transferrin saturation by 33% from baseline. Both P &lt; .001 in repeated-measures analyses. Figure 4C–D shows arithmetic means.

- Six healthy volunteers · Serum
- The same six volunteers · Two hours after the end of the infusion
- Hepcidin was not independently varied. Concurrent changes do not identify mediation or predict a later hemoglobin value.
- Article results and figures · Results, human IL-6 study, Figure 4C–D

- **Input varied** · [IL-6 · can induce · Hepcidin](index.html#network/mol.il6~mol.hepcidin) · IL-6 was given and hepcidin was measured in urine. The comparison is with the person’s own baseline. [il6-hepcidin](EVIDENCE.md#il6-hepcidin)
- **Related readout** · [Hepcidin · iron handling · Ferritin](index.html#network/mol.hepcidin~mol.ferritin) · The study measured circulating iron and transferrin saturation. Neither measurement is a ferritin concentration. [il6-iron](EVIDENCE.md#il6-iron)

[Back to Coordination](#f04) · [All experiments](EXPERIMENTS.md)


<a id="f05"></a>
## F05 · Antigen presentation

<a id="cd28-ligands"></a>
### T cells can also display the second signal’s ligands

[Open on the network](index.html#network/experiment/cd28-ligands) · Cell assays · Controlled · Parallel conditions

**Condition** · CD28-directed stimulation

**Reference** · CD3-directed stimulation alone

[Soskic 2020](SOURCES.md#33488578) · [PMID 33488578](https://pubmed.ncbi.nlm.nih.gov/33488578/) · [DOI](https://doi.org/10.3389/fimmu.2020.577655) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7820758/)

> Catalog note · The selected panels measure human T-cell surface expression. They do not quantify binding of purified receptors. Figure 2D contrasts two separate forms of stimulation.

**Higher** · [CD80 and CD86 on dividing CD4 cells](EVIDENCE.md#cd28-ligands)

Both ligands increased more under CD28-directed stimulation. Adding IL-2 to the CD3 condition did not reproduce that response. The figure describes paired tests and pooled data. The text gives no confidence interval.

- Initially CD25-negative human CD4 T cells · Dividing human CD4 T cells
- Pooled observations on divided cells in Figure 2D. The caption does not state a donor count. · After stimulation, in the divided population. The panel gives no separate time.
- Two stimulation conditions were compared. The assay cannot estimate a CD80 binding affinity or isolate addition of CD28 to an unchanged CD3 signal.
- Article results and figures · Results, CD28 costimulation and Figure 2D

- **Input varied** · [CD28 · transmits · Costimulation](index.html#network/mol.cd28~fn.costimulate) · The study compared receptor signals and measured a downstream phenotype. The conditions differed in which receptor was engaged. [cd28-ligands](EVIDENCE.md#cd28-ligands)
- **Response measured** · [CD4 T cell · can display · CD80](index.html#network/cell.cd4~mol.cd80) · The measured population consisted of dividing CD4 cells. [cd28-ligands](EVIDENCE.md#cd28-ligands)
- **Related readout** · [CD80 · binds · CD28](index.html#network/mol.cd80~mol.cd28) · The direction of the experiment runs from CD28 stimulation to ligand abundance. It provides no direct binding measurement. [cd28-ligands](EVIDENCE.md#cd28-ligands)
- **Related readout** · [CD86 · binds · CD28](index.html#network/mol.cd86~mol.cd28) · An expression change on the responding cell cannot measure the affinity of CD86 for CD28. [cd28-ligands](EVIDENCE.md#cd28-ligands)

Related questions · [Costimulation and downstream response](ATLAS.md#costimulation)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="checkpoint-ligands"></a>
### One checkpoint, two surface ligands

[Open on the network](index.html#network/experiment/checkpoint-ligands) · Cell assays · Controlled · Paired samples

**Condition** · CTLA-4 blockade during stimulation

**Reference** · The same stimulation without blockade

[Soskic 2020](SOURCES.md#33488578) · [PMID 33488578](https://pubmed.ncbi.nlm.nih.gov/33488578/) · [DOI](https://doi.org/10.3389/fimmu.2020.577655) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7820758/)

> Catalog note · The selected panels measure human T-cell surface expression. They do not quantify binding of purified receptors. Figure 2D contrasts two separate forms of stimulation.

**Higher** · [Divided CD4 cells positive for surface CD80](EVIDENCE.md#ctla-cd80)

More divided CD4 cells were positive for CD80 during CTLA-4 blockade. The authors report a significant increase using a paired two-sided test. No interval is given in the text.

- Initially CD25-negative human CD4 T cells · Dividing human CD4 T cells
- Paired measurements in Figure 5A. The caption gives no donor count. · Day 5
- Antibody accessibility and abundance can both affect staining. The experiment measured a surface phenotype.
- Article results and figures · Results, endogenous CTLA-4 interactions and Figure 5A

**No clear difference** · [Divided CD4 cells positive for surface CD86](EVIDENCE.md#ctla-cd86)

The authors found no clear change in CD86 during the same blockade. The figure describes paired testing. There is no equivalence analysis.

- Initially CD25-negative human CD4 T cells · Dividing human CD4 T cells
- The companion paired measurements in Figure 5A, with no distinct donor count stated. · Day 5
- A null comparison for one ligand cannot resolve all interactions between the receptor and that ligand.
- Article results and figures · Results, endogenous CTLA-4 interactions and Figure 5A

- **Input varied** · [CTLA-4 · can limit display · CD80](index.html#network/mol.ctla4~mol.cd80) · The investigators interrupted CTLA-4 activity and measured the fraction of divided cells displaying CD80. [ctla-cd80](EVIDENCE.md#ctla-cd80)
- **Related readout** · [CTLA-4 · competes with · CD28](index.html#network/mol.ctla4~mol.cd28) · The assay measured two ligands. It did not measure competition between their receptors. [ctla-cd80](EVIDENCE.md#ctla-cd80) · [ctla-cd86](EVIDENCE.md#ctla-cd86)
- **Related readout** · [CD86 · binds · CD28](index.html#network/mol.cd86~mol.cd28) · No clear change in CD86 staining does not establish that CD28 signaling was unchanged. [ctla-cd86](EVIDENCE.md#ctla-cd86)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="gluten-clones"></a>
### Do selected intestinal T cells recognize the same peptides?

[Open on the network](index.html#network/experiment/gluten-clones) · Cell assays · Controlled · Paired samples

**Condition** · Gluten peptides tested in selected clones

**Reference** · Solvent control for the same clones

[Christophersen 2022](SOURCES.md#35119226) · [PMID 35119226](https://pubmed.ncbi.nlm.nih.gov/35119226/) · [DOI](https://doi.org/10.1002/advs.202104766) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8981484/)

> Catalog note · The comparison concerns previously selected human T-cell clones. The number of surviving clones cannot serve as a participant count or estimate the frequency of responsive cells in an unselected biopsy.

**Response detected** · [Proliferation in response to at least one of five gluten peptides](EVIDENCE.md#gluten-clones)

90.8% of the selected clones showed a proliferative response to at least one peptide in the panel. The report gives a percentage without a donor-level interval. The response definition used a stimulation index above 1.8.

- Selected intestinal CD4 T-cell clones from untreated celiac disease biopsies · Intestinal T-cell clones
- 65 clones in Figure 2d. The unit is a surviving clone, with no independent patient count stated for this panel. · After expansion and recall testing. The figure gives no fixed patient follow-up interval.
- Prior selection enriched the tested population. The result cannot estimate the prevalence of responsive cells in the intestine.
- Article results and figures · Results, gluten reactivity of selected clones and Figure 2a and d

- **Response measured** · [HLA-DQ · presents to · CD4 T cell](index.html#network/mol.hladq~cell.cd4) · These CD4 cell clones had been selected by binding the corresponding peptide–HLA reagents. This measures functional recall in that selected set. [gluten-clones](EVIDENCE.md#gluten-clones)
- **Related readout** · [Peptide display · signals · T-cell priming](index.html#network/fn.display~fn.prime) · Previously expanded clones already have a history of recognition. Their proliferation cannot establish priming. [gluten-clones](EVIDENCE.md#gluten-clones)

Related questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="gluten-block"></a>
### Making a displayed gluten peptide less accessible

[Open on the network](index.html#network/experiment/gluten-block) · Human samples · Controlled · Parallel conditions

**Condition** · Antibody directed at a specific peptide–HLA complex

**Reference** · Control antibodies in the same system

[Frick 2021](SOURCES.md#34417258) · [PMID 34417258](https://pubmed.ncbi.nlm.nih.gov/34417258/) · [DOI](https://doi.org/10.1126/sciimmunol.abg4925) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8670751/)

> Catalog note · Only the responses of patient-derived primary T-cell clones with an antigen-presenting cell line enter the atlas. The separate engineered reporter and animal experiments are outside the comparison.

**Lower** · [Proliferation of gluten-reactive T-cell clones](EVIDENCE.md#gluten-block-division)

Proliferation decreased with blockade of the specific peptide complex. Control antibodies had little or no effect. Figure 7E displays standard deviations of triplicates. The report provides no interval across independent patients.

- Primary T-cell clones derived from people with celiac disease, tested with a B-cell line · Patient-derived T cells in coculture
- Four primary clones in the series. Figure 7E shows two, with replicate counts of two or three. · After antigen recognition in culture. Figure 7E gives no clinical time point.
- This assay measures consequences of recognition in selected clones. It cannot measure the strength of priming in the intestine.
- Article results and figures · Results, final primary clone comparison, Figure 7D–E and Figure S8B

**Lower** · [Interferon gamma from gluten-reactive T-cell clones](EVIDENCE.md#gluten-block-signal)

Interferon gamma secretion also decreased with blockade of the peptide complex. The Results describe a graded effect without a pooled estimate or donor-level interval.

- Primary T-cell clones derived from people with celiac disease, tested with a B-cell line · Patient-derived T cells in coculture
- The primary clone series included four clones. A separate donor count for secretion is unavailable. · During the same series of antigen recognition assays
- Cytokine release and cell division share the selected clone series. They are distinct readouts of the same recognition experiment.
- Article results and figures · Results, final paragraph before the in vivo section, reference to Figure S8C

- **Input varied** · [HLA-DQ · presents to · CD4 T cell](index.html#network/mol.hladq~cell.cd4) · Masking a defined peptide–HLA complex changed division and cytokine release in patient-derived T-cell clones. A cell line presented the peptide. [gluten-block-division](EVIDENCE.md#gluten-block-division) · [gluten-block-signal](EVIDENCE.md#gluten-block-signal)
- **Related readout** · [Peptide display · engages · T-cell receptor](index.html#network/fn.display~mol.tcr) · The response depended on access to the displayed complex. The primary-cell panel did not measure occupancy of T-cell receptors. [gluten-block-division](EVIDENCE.md#gluten-block-division)
- **Related readout** · [Antigen processing · supplies · Peptide display](index.html#network/fn.process~fn.display) · The peptide was supplied to the presenting cell. This design bypasses several upstream processing steps. [gluten-block-division](EVIDENCE.md#gluten-block-division)

Related questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="dc-new-protein"></a>
### An unfamiliar protein with or without dendritic cells

[Open on the network](index.html#network/experiment/dc-new-protein) · People · Controlled · Assigned groups

**Condition** · Antigen carried by dendritic cells

**Reference** · Antigen alone

[Dhodapkar 1999](SOURCES.md#10411546) · [PMID 10411546](https://pubmed.ncbi.nlm.nih.gov/10411546/) · [DOI](https://doi.org/10.1172/jci6909) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC408478/) · [Reviewed copy](https://www.jci.org/articles/view/6909)

**Response detected** · [Proliferation of CD4 T cells responding to an unfamiliar protein](EVIDENCE.md#dc-new)

8/9 showed a response by day 30 and 9/9 by day 60. No priming was detected in the antigen-only group at the two control visits. The report gives P &lt; .001 for the primary response. Groups were small and late follow-up was limited.

- Healthy adult volunteers in a small dendritic cell study · Blood
- 9 participants receiving dendritic cells with the test antigen and 4 antigen-only controls · Through day 60, with control assessments at days 7 and 30
- An antigen-specific response appearing after exposure supports priming in this setting. Undetected recognition at baseline is possible. The controls lack the same duration of follow-up.
- Article results and figures · Results, CD4 responses and Figure 2.

- **Input varied** · [Dendritic cell · can initiate · T-cell priming](index.html#network/cell.dc~fn.prime) · A response emerged in the cell group. The groups can be compared through day 30. Only the cell group has the later assessment. [dc-new](EVIDENCE.md#dc-new)
- **Response measured** · [T-cell priming · can activate · CD4 T cell](index.html#network/fn.prime~cell.cd4) · Proliferation of responding CD4 cells supports priming in this setting. Low baseline reactivity may have escaped detection. [dc-new](EVIDENCE.md#dc-new)
- **Related readout** · [Peptide display · signals · T-cell priming](index.html#network/fn.display~fn.prime) · How well the cells displayed the antigen was not measured independently. [dc-new](EVIDENCE.md#dc-new)
- **Related readout** · [T-cell priming · promotes · Clonal expansion](index.html#network/fn.prime~fn.expand) · Proliferation in a recall assay cannot quantify expansion in the participant. [dc-new](EVIDENCE.md#dc-new)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="skin-recall"></a>
### Can skin cells support recall of a whole protein?

[Open on the network](index.html#network/experiment/skin-recall) · Cell assays · Controlled · Parallel conditions

**Condition** · Freshly isolated Langerhans cells

**Reference** · Cultured Langerhans cells

[Cohen 1992](SOURCES.md#1512470) · [PMID 1512470](https://pubmed.ncbi.nlm.nih.gov/1512470/) · [DOI](https://doi.org/10.1111/1523-1747.ep12616663)

> Catalog note · Girolomoni et al. describe the earlier work by Cohen and Katz as showing that cultured cells retained the ability to present recall proteins, without an advantage over fresh cells. Their own comparison used different antigens and gives no counts for the earlier study.

> Checked against · [Girolomoni et al., p. 310, final paragraph, reference 19](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d1c7/1384290/1fa4dec1a135/immunology00059-0142.png) · [Continuation on p. 311, first two lines](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d1c7/1384290/7306874aa1d5/immunology00059-0143.png) · [Discussion, p. 314, left column, comparison with reference 19](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d1c7/1384290/e7df7fe3d820/immunology00059-0146.png) · [Reference 19 on p. 315, Cohen and Katz](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d1c7/1384290/6590296b7d01/immunology00059-0147.png)

**Response detected** · [T-cell proliferation in response to tetanus toxoid presented by epidermal cells](EVIDENCE.md#langerhans-recall)

Both cell groups supported proliferation. Responses with freshly isolated cells were slightly higher for this antigen. No contrast interval reported in the abstract.

- Human epidermal samples and previously responsive T cells · Epidermal cells and responsive T cells
- Donor count unspecified in abstract · T-cell proliferation at six days
- Processing and presentation both contribute to this readout. The later authors describe the two groups as similarly effective in this earlier study. No equivalence margin is supplied.
- Abstract and secondary review · Girolomoni et al., pp. 310–311 and 314, reference 19, for presentation by both groups with no cultured-cell advantage. Cohen and Katz abstract for the specific antigen, six days and the slight difference favoring fresh cells.

- **Response measured** · [Langerhans cell · can elicit division · T cell](index.html#network/cell.langerhans~cell.t) · Both preparations supported proliferation. The available abstract and secondary account cannot establish equivalence between them. [langerhans-recall](EVIDENCE.md#langerhans-recall)
- **Related readout** · [Antigen-presenting cell · performs · Antigen processing](index.html#network/cell.apc~fn.process) · The assay starts with intact protein. Proliferation depends on several steps besides processing. [langerhans-recall](EVIDENCE.md#langerhans-recall)
- **Related readout** · [Antigen processing · supplies · Peptide display](index.html#network/fn.process~fn.display) · The readout integrates processing and presentation. The abstract reports activity in both conditions. [langerhans-recall](EVIDENCE.md#langerhans-recall)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="skin-cross"></a>
### Recognition of externally supplied protein

[Open on the network](index.html#network/experiment/skin-cross) · Cell assays · Group comparison · Cell subsets

**Condition** · Human skin dendritic cell populations

**Reference** · Other presenting populations in the same comparison

[Haniffa 2012](SOURCES.md#22795876) · [PMID 22795876](https://pubmed.ncbi.nlm.nih.gov/22795876/) · [DOI](https://doi.org/10.1016/j.immuni.2012.04.012) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3476529/)

**Mixed** · [Recognition of externally acquired protein by class I-restricted T cells](EVIDENCE.md#cross-skin)

Human skin dendritic cell populations differed in their ability to elicit the measured T-cell response. Descriptive result. No interval was extracted.

- Human skin and blood donors · Skin dendritic cells and a CD8 T-cell readout
- Donor subsets by comparison. No pooled participant denominator extracted. · At the functional assessment of sampled cells
- The comparison supports cross-presentation in the tested setting. Its readout integrates peptide display and T-cell response. Only the human cells contribute here.
- Article and tables · Figure 5A–C and accompanying results

- **Response measured** · [Cross-presentation · loads · MHC class I](index.html#network/fn.cross-present~mol.mhci) · The functional readout required class I recognition of external material. It integrated processing and display. [cross-skin](EVIDENCE.md#cross-skin)
- **Related readout** · [Peptide display · engages · T-cell receptor](index.html#network/fn.display~mol.tcr) · T-cell activity can register successful recognition without measuring the number of displayed complexes. [cross-skin](EVIDENCE.md#cross-skin)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)


<a id="f06"></a>
## F06 · Clonal selection

<a id="il21-first"></a>
### An early B-cell signal in two spleen donors

[Open on the network](index.html#network/experiment/il21-first) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 added to previously stimulated B cells

**Reference** · The same cell subsets without IL-21

[Deenick 2013](SOURCES.md#24218138) · [PMID 24218138](https://pubmed.ncbi.nlm.nih.gov/24218138/) · [DOI](https://doi.org/10.1084/jem.20130323) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832925/)

> Catalog note · The selected panels cover separate human assays. The two signaling donors, the RNA comparisons, the secretion series and the receptor-deficient specimen are not a single followed cohort. Table 2 tests donor groups, not the effect of adding IL-21 within each group.

**Higher** · [Phosphorylated STAT3 in B-cell subsets](EVIDENCE.md#il21-stat)

STAT3 phosphorylation rose in naive cells and both memory subsets. The increase was larger in naive cells. Figure 2A shows means with standard errors after normalization to the unstimulated condition. Only two donors contributed.

- Sorted naive and memory human B cells from donor spleens · Splenic B cells
- Two independent experiments using different donor spleens · 30 minutes
- Receptor activity was inferred from the ligand response. STAT3 phosphorylation alone cannot predict antibody production.
- Article results and figures · Results, activation of STAT proteins and Figure 2A

- **Response measured** · [IL-21R · can activate · STAT3](index.html#network/mol.il21r~mol.stat3) · The experiment measured STAT3 phosphorylation after a ligand signal. The receptor itself was not independently changed in this panel. [il21-stat](EVIDENCE.md#il21-stat)
- **Related readout** · [IL-21 · signals through · IL-21R](index.html#network/mol.il21~mol.il21r) · A signaling response gives no direct measurement of ligand binding. [il21-stat](EVIDENCE.md#il21-stat)
- **Related readout** · [IL-21 · supports · Plasmablast](index.html#network/mol.il21~cell.plasmablast) · The short signaling assay ended well before plasmablast formation could be assessed. [il21-stat](EVIDENCE.md#il21-stat)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="il21-receptor"></a>
### The response depends on an intact receptor

[Open on the network](index.html#network/experiment/il21-receptor) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 added to CD40 ligand in each donor group

**Reference** · CD40 ligand alone in each group

[Deenick 2013](SOURCES.md#24218138) · [PMID 24218138](https://pubmed.ncbi.nlm.nih.gov/24218138/) · [DOI](https://doi.org/10.1084/jem.20130323) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832925/)

> Catalog note · The selected panels cover separate human assays. The two signaling donors, the RNA comparisons, the secretion series and the receptor-deficient specimen are not a single followed cohort. Table 2 tests donor groups, not the effect of adding IL-21 within each group.

**Mixed** · [Acquisition of a plasmablast phenotype during IL-21 stimulation](EVIDENCE.md#receptor-plasmablast)

With CD40 ligand alone fewer than 0.5% were plasmablasts. An increase after adding IL-21 was seen in the control cells and absent in the receptor-deficient sample. The figure reports means and standard errors. A single affected donor cannot establish variability in receptor deficiency.

- Sorted naive B cells from healthy donors and a donor lacking functional IL-21 receptor signaling · Naive B-cell cultures
- Three healthy donors and one receptor-deficient participant in Figure 7D · Day 5
- This is a cell phenotype in a culture comparison. It does not measure long-term plasma cell persistence.
- Article results and figures · Results, loss of IL-21 receptor function and Figure 7D

- **Input varied** · [IL-21 · signals through · IL-21R](index.html#network/mol.il21~mol.il21r) · The investigators varied IL-21 and observed the response with and without inherited receptor function. Only one receptor-deficient donor contributed to this panel. [receptor-plasmablast](EVIDENCE.md#receptor-plasmablast)
- **Input varied** · [IL-21 · supports · Plasmablast](index.html#network/mol.il21~cell.plasmablast) · The readout identified plasmablasts after five days. Responses differed by receptor function. [receptor-plasmablast](EVIDENCE.md#receptor-plasmablast)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="prdm-states"></a>
### A different transcriptional response in memory cells

[Open on the network](index.html#network/experiment/prdm-states) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 added to CD40 ligand, by cell subset and donor group

**Reference** · CD40 ligand alone in the same groups

[Deenick 2013](SOURCES.md#24218138) · [PMID 24218138](https://pubmed.ncbi.nlm.nih.gov/24218138/) · [DOI](https://doi.org/10.1084/jem.20130323) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832925/)

> Catalog note · The selected panels cover separate human assays. The two signaling donors, the RNA comparisons, the secretion series and the receptor-deficient specimen are not a single followed cohort. Table 2 tests donor groups, not the effect of adding IL-21 within each group.

**Mixed** · [PRDM1 RNA in naive B cells](EVIDENCE.md#prdm-naive)

PRDM1 RNA rose with IL-21 in controls. Naive cells from the STAT3 group showed no clear induction. The figure gives means with standard errors. The text gives no interval for the within-group change.

- Healthy donors and individuals with impaired STAT3 function · Naive and memory B-cell cultures
- Ten control donors and five participants with impaired STAT3 function in the relevant series · Day 5
- The inherited difference was not assigned. These data measure RNA for Blimp-1, without a direct measure of protein activity.
- Article results and figures · Results, plasma cell commitment, Figure 5A

**Higher** · [PRDM1 RNA in memory B cells](EVIDENCE.md#prdm-memory)

Memory cells showed induction of PRDM1 in controls and in the group with impaired STAT3 function. The figure gives means with standard errors. The text gives no interval for the within-group change.

- Healthy donors and individuals with impaired STAT3 function · Naive and memory B-cell cultures
- Ten control donors and five participants with impaired STAT3 function in the relevant series · Day 5
- The donors retained some STAT3 function. A preserved response in memory cells cannot establish complete independence from STAT3.
- Article results and figures · Results, plasma cell commitment, Figure 5B

- **Response measured** · [STAT3 · supports induction · Blimp-1](index.html#network/mol.stat3~mol.prdm1) · The intervention was IL-21. The investigators measured PRDM1 RNA in cells with different inherited STAT3 function. [prdm-naive](EVIDENCE.md#prdm-naive) · [prdm-memory](EVIDENCE.md#prdm-memory)
- **Related readout** · [Blimp-1 · supports maturation · Plasma cell](index.html#network/mol.prdm1~cell.plasma) · The RNA changes give an early view of differentiation. They cannot count durable plasma cells. [prdm-naive](EVIDENCE.md#prdm-naive) · [prdm-memory](EVIDENCE.md#prdm-memory)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="tonsil-classes"></a>
### More division with fewer IgE-positive cells

[Open on the network](index.html#network/experiment/tonsil-classes) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 in activated tonsil B cells

**Reference** · The same CD40 and IL-4 background without IL-21

[Yang 2020](SOURCES.md#32130409) · [PMID 32130409](https://pubmed.ncbi.nlm.nih.gov/32130409/) · [DOI](https://doi.org/10.1084/jem.20190472) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7201927/)

> Catalog note · Only Figure 7 on human tonsil cells contributes measurements. The rest of the article includes animal experiments. Total B-cell and naive B-cell panels have separate denominators.

**Higher** · [Division of total tonsil B cells](EVIDENCE.md#tonsil-division)

The addition of IL-21 increased cell division. Figure 7D shows representative distributions without a pooled interval. The ten-experiment count for other panels cannot be applied here.

- Human B cells from tonsils · Tonsil B-cell cultures
- Representative donor profiles in Figure 7D. The authors describe replication for each donor. · Day 7
- Division of the overall population cannot determine the direction of change for an individual antibody class.
- Article results and figures · Results, human B-cell experiments and Figure 7D

**Lower** · [Frequency of IgE-positive cells among IgD-negative cells](EVIDENCE.md#tonsil-ige)

The frequency and number of IgE-positive cells fell. The frequency difference was most evident with the weaker CD40 signal. Figure 7B reports arithmetic means and Figure 7C geometric means. Tests accounted for multiple comparisons.

- Human B cells from tonsils · Tonsil B-cell cultures
- Total tonsil B cells in ten pooled experiments. Each point denotes a donor. · Day 7
- The cultures began with mixed B-cell populations. The final percentage depends on cell division and survival as well as switching.
- Article results and figures · Results, human B-cell experiments and Figure 7A–C

- **Input varied** · [IL-21 · can promote · Clonal expansion](index.html#network/mol.il21~fn.expand) · Division was measured in the total B-cell population. The figure shows representative donors. [tonsil-division](EVIDENCE.md#tonsil-division)
- **Input varied** · [IL-21 · can bias class · Class switching](index.html#network/mol.il21~fn.switch-class) · The study measured cells carrying IgE under the different signaling conditions. Culture composition also affects the final fraction. [tonsil-ige](EVIDENCE.md#tonsil-ige)
- **Response measured** · [CD40 · supports switching · Class switching](index.html#network/mol.cd40~fn.switch-class) · The IL-21 comparison varied across levels of CD40 signaling. The fraction cannot give an individual switching rate. [tonsil-ige](EVIDENCE.md#tonsil-ige)
- **Related readout** · [CD40 ligand · supports · Class switching](index.html#network/mol.cd40l~fn.switch-class) · The study engaged CD40 experimentally. It bypassed direct contact with a helper T cell. [tonsil-ige](EVIDENCE.md#tonsil-ige)

Related questions · [Class switching and selection](ATLAS.md#switch-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="tonsil-subclass"></a>
### Does the result extend to IgG4?

[Open on the network](index.html#network/experiment/tonsil-subclass) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 in activated naive tonsil B cells

**Reference** · The same background without IL-21

[Yang 2020](SOURCES.md#32130409) · [PMID 32130409](https://pubmed.ncbi.nlm.nih.gov/32130409/) · [DOI](https://doi.org/10.1084/jem.20190472) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7201927/)

> Catalog note · Only Figure 7 on human tonsil cells contributes measurements. The rest of the article includes animal experiments. Total B-cell and naive B-cell panels have separate denominators.

**No clear difference** · [Frequency of IgG4-positive cells among IgD-negative cells](EVIDENCE.md#tonsil-igg4)

The IgG4-positive fraction tended to be lower with IL-21. The difference did not reach statistical significance. Figure 7G shows arithmetic means and multiple-comparison adjustment. No equivalence margin is specified.

- Naive B cells isolated from human tonsils · Tonsil B-cell cultures
- Five experiments pooled in Figure 7G. Each point denotes a donor. · Day 7
- These cultures began with naive cells. Their percentages cannot be compared directly to those from total tonsil B cells.
- Article results and figures · Results, human naive B-cell paragraph and Figure 7F–G

- **Input varied** · [IL-21 · can bias class · Class switching](index.html#network/mol.il21~fn.switch-class) · The starting subset and the antibody class both differ from the total-cell IgE panel. The direction is uncertain. [tonsil-igg4](EVIDENCE.md#tonsil-igg4)

Related questions · [Class switching and selection](ATLAS.md#switch-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="clone-fates"></a>
### Do related B cells occupy similar states?

[Open on the network](index.html#network/experiment/clone-fates) · Cell assays · Model reference · Matched model comparison

**Condition** · Observed groups of related cells after differentiation

**Reference** · Clone labels shuffled within mutation groups

[Swift 2023](SOURCES.md#36639222) · [PMID 36639222](https://pubmed.ncbi.nlm.nih.gov/36639222/) · [DOI](https://doi.org/10.26508/lsa.202201792) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9840405/)

> Catalog note · The comparison uses cultured human cells and a computational reference. A clone is inferred from shared features of immune receptor sequences. The reference does not represent an untreated population.

**Higher** · [Proportion of inferred clones occupying a single transcriptional state](EVIDENCE.md#clone-fates)

Clones were about twice as likely as expected to occupy one state. About 5% occupied more than two states. Figure 3 uses resampling intervals. The null model preserves mutation groups and the authors account for batch variation.

- B cells isolated from healthy donor blood · Human B-cell cultures
- 11,333 differentiating B cells. Of these, 1911 had at least one detected clonal relative. The units are cells and inferred clones. · Sampling on days 4, 8 and 12
- Shared receptor features define putative relatives. Sampling only some descendants can hide fates. The assay did not test competition for a specified antigen.
- Article results and figures · Results, clonal fate bias, Figure 1A and Figure 3A–B

- **Related readout** · [Clonal selection · can lead to · Differentiation](index.html#network/fn.select-clones~fn.differentiate) · The observed excess concerns single-state clones. A matched shuffle tests clustering, without manipulating antigen selection. [clone-fates](EVIDENCE.md#clone-fates)
- **Related readout** · [B cell · undergoes · Clonal selection](index.html#network/cell.b~fn.select-clones) · The shared features identify putative clones. They do not demonstrate selection by antigen. [clone-fates](EVIDENCE.md#clone-fates)
- **Related readout** · [Differentiation · can yield · Memory B cell](index.html#network/fn.differentiate~cell.memory-b) · A shared cell state alone cannot identify durable memory descendants. [clone-fates](EVIDENCE.md#clone-fates)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="cell-help"></a>
### Antibody output in the presence of helper cells

[Open on the network](index.html#network/experiment/cell-help) · Cell assays · Controlled · Parallel conditions

**Condition** · B cells with T cells from each study group

**Reference** · B cells alone

[Guérin 2024](SOURCES.md#38557723) · [PMID 38557723](https://pubmed.ncbi.nlm.nih.gov/38557723/) · [DOI](https://doi.org/10.1084/jem.20231044) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10983808/)

**Higher** · [Antibody secretion with and without T-cell help](EVIDENCE.md#cd4-help)

With control T cells the reported increases were 2.7-fold for IgA, 1.5-fold for IgG and 2-fold for IgM. T cells from participants lacking surface CD4 supported similar increases. The fold changes refer to the healthy donor group. Similar responses do not establish equivalence.

- Seven individuals from five families with inherited CD4 deficiency, aged 5 to 61 · Donor B cells with T cells from study participants
- Seven affected individuals and eight healthy donors contributed T cells in the comparison · Seven-day secretion endpoint
- The B cells came from other people. The result addresses provision of help under assay conditions, not the patients’ own antibody repertoire.
- Article and tables · Figure 5E and accompanying results on helper capacity

- **Input varied** · [T cell · can supply help · B cell](index.html#network/cell.t~cell.b) · The comparison added T cells and recorded several secreted antibody classes. It did not require every helper to express surface CD4. [cd4-help](EVIDENCE.md#cd4-help)
- **Response measured** · [Antibody secretion · releases · Antibody](index.html#network/fn.secrete~mol.antibody) · The measured output is secreted antibody in culture. Individual plasma cells were not tracked. [cd4-help](EVIDENCE.md#cd4-help)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="spleen-division"></a>
### Where B cells come from changes the timing of division

[Open on the network](index.html#network/experiment/spleen-division) · Cell assays · Group comparison · Cell subsets

**Condition** · Splenic marginal zone cells

**Reference** · Memory populations outside the marginal zone

[Kibler 2021](SOURCES.md#33538775) · [PMID 33538775](https://pubmed.ncbi.nlm.nih.gov/33538775/) · [DOI](https://doi.org/10.1084/jem.20201952) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7868796/)

**Earlier** · [Onset of B-cell division by tissue and subset](EVIDENCE.md#spleen-division)

The splenic marginal zone populations divided earlier in the reported comparison than memory populations outside that zone. Blood-derived cells also differed from splenic cells. No interval extracted for this comparison.

- Individuals from birth through age 89 contributing spleen or blood specimens · Splenic marginal zone and other B-cell populations
- Figure 1D reports two to five spleen samples and four or five blood samples per comparison. · Serial measurements during a short cell assay
- The functional assay used a small subset of samples. Proliferation in isolated cells cannot establish how effectively the organ removes material from blood.
- Article results and figures · Figure 1C–E, activation and division

- **Response measured** · [Clonal expansion · includes · B cell](index.html#network/fn.expand~cell.b) · The lower value is time to division. The experiment compared response timing across B-cell subsets. [spleen-division](EVIDENCE.md#spleen-division)
- **Related readout** · [Clonal selection · guides · Clonal expansion](index.html#network/fn.select-clones~fn.expand) · Earlier division in one population cannot establish which antigen-specific clones were selected. [spleen-division](EVIDENCE.md#spleen-division)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="node-blood"></a>
### Related B cells in a node and in blood after vaccination

[Open on the network](index.html#network/experiment/node-blood) · Human samples · Group comparison · Nested subsets

**Condition** · Vaccine-binding germinal center sequences

**Reference** · All sampled germinal center sequences

[Turner 2020](SOURCES.md#32866963) · [PMID 32866963](https://pubmed.ncbi.nlm.nih.gov/32866963/) · [DOI](https://doi.org/10.1038/s41586-020-2711-0) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7566073/)

> Source note · Seven of eight volunteers contributed usable lymph node aspirates. The 2021 sequence reanalysis and 2024 extended follow-up use the same 2018 cohort.

**Higher** · [Share of node sequences clonally related to early circulating plasmablasts](EVIDENCE.md#node-overlap)

88%, 78% and 12% of vaccine-binding node sequences were clonally related to early blood plasmablasts. Across all sampled node germinal center sequences the corresponding values were 27%, 58% and 7%. Per-person descriptive proportions. Related sequences within a person are not independent.

- Participants receiving seasonal influenza vaccine · Draining lymph nodes
- Three people with clonal analyses. The denominator within each was the sampled vaccine-binding germinal center sequences. · Early blood samples and serial node samples after vaccination
- Incomplete sampling of either compartment changes the observed overlap. A shared lineage does not establish where a particular cell traveled.
- Article and tables · Figure 3B and Extended Data Figure 3D

- **Response measured** · [Germinal center · lineage overlap · Plasmablast](index.html#network/site.gc~cell.plasmablast) · Sequence overlap was measured against a reference that includes the vaccine-binding subset. Only three individuals contributed to this comparison. [node-overlap](EVIDENCE.md#node-overlap)
- **Related readout** · [Germinal center · supports · Clonal selection](index.html#network/site.gc~fn.select-clones) · The vaccine-binding sequences form a subset of the reference. Overlap with blood varied by person. [node-overlap](EVIDENCE.md#node-overlap)
- **Related readout** · [B cell · undergoes · Clonal selection](index.html#network/cell.b~fn.select-clones) · Shared receptor sequences can link sampled cells without showing selection in real time. [node-overlap](EVIDENCE.md#node-overlap)
- **Related readout** · [Plasmablast · matures into · Plasma cell](index.html#network/cell.plasmablast~cell.plasma) · The blood cells were plasmablasts. Their later maturation into plasma cells was not followed here. [node-overlap](EVIDENCE.md#node-overlap)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="bcma-soluble"></a>
### A receptor appears in the surrounding fluid

[Open on the network](index.html#network/experiment/bcma-soluble) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 with CD40 ligand

**Reference** · CD40 ligand alone

[Laurent 2015](SOURCES.md#26065893) · [PMID 26065893](https://pubmed.ncbi.nlm.nih.gov/26065893/) · [DOI](https://doi.org/10.1038/ncomms8333) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4490565/)

**Higher** · [Soluble BCMA during B-cell differentiation](EVIDENCE.md#bcma-soluble)

Soluble BCMA rose with added IL-21 above the low signal detected with CD40 ligand alone. Figure 2a reports means with standard errors and a paired test. No group interval was extracted.

- Human blood B cells studied during differentiation · Human B cells and culture fluid
- Three independent experiments. A separate donor count is not given in the caption. · Day 5
- A fluid measurement combines the number of contributing cells and the amount shed by each cell.
- Article results and figures · Figure 2a and Results on release during B-cell differentiation

- **Input varied** · [IL-21 · can raise release · BCMA](index.html#network/mol.il21~mol.bcma) · The added cytokine changed the soluble readout. The assay does not isolate the contribution of cell number. [bcma-soluble](EVIDENCE.md#bcma-soluble)
- **Related readout** · [B cell · can express · BCMA](index.html#network/cell.b~mol.bcma) · A measured amount of shed protein gives no surface density for an individual B cell. [bcma-soluble](EVIDENCE.md#bcma-soluble)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="bcma-rna"></a>
### Receptor transcription in two B-cell subsets

[Open on the network](index.html#network/experiment/bcma-rna) · Cell assays · Group comparison · Cell subsets

**Condition** · CD38-positive B cells

**Reference** · CD38-negative B cells after the same stimulation

[Laurent 2015](SOURCES.md#26065893) · [PMID 26065893](https://pubmed.ncbi.nlm.nih.gov/26065893/) · [DOI](https://doi.org/10.1038/ncomms8333) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4490565/)

**Higher** · [BCMA transcript relative to PPIA RNA in activated B cells](EVIDENCE.md#bcma-rna)

The ratios to PPIA were 15.9% versus 2.5%. Standard errors were 5.2 and 1.3 percentage points, respectively. No paired interval reported.

- Human blood B cells studied during differentiation · Human B cells and culture fluid
- Three independent replicates. The donor count is unspecified. · After differentiation, at the comparison of sorted subsets
- These percentages describe a transcript ratio. They do not count receptor-positive cells. The subset comparison does not isolate a causal role for CD38.
- Article results and figures · Results on release during differentiation, quantitative PCR paragraph following Figure 2c–e

- **Response measured** · [B cell · can express · BCMA](index.html#network/cell.b~mol.bcma) · Transcript abundance differed across stimulated subsets. Surface staining was examined separately in Figure 2c. [bcma-rna](EVIDENCE.md#bcma-rna)
- **Related readout** · [Plasma cell · can express · BCMA](index.html#network/cell.plasma~mol.bcma) · The comparison involved differentiated blood B cells. It cannot assign a lifetime to a marrow plasma cell. [bcma-rna](EVIDENCE.md#bcma-rna)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)


<a id="f07"></a>
## F07 · Extracellular clearance

<a id="c1q-restored"></a>
### Restoring the surface mark and restoring uptake

[Open on the network](index.html#network/experiment/c1q-restored) · Human samples · Controlled · Parallel conditions

**Condition** · C1q added back to depleted serum

**Reference** · The same serum without C1q

[Fraser 2009](SOURCES.md#19864605) · [PMID 19864605](https://pubmed.ncbi.nlm.nih.gov/19864605/) · [DOI](https://doi.org/10.4049/jimmunol.0902232) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2843563/)

> Catalog note · The target cells came from a human cell line. The ingesting cells were human monocytes or their derivatives. The paper uses several names for C3-derived material in the text and figure labels. The atlas retains the broader description of C3 deposition.

**Higher** · [C3-derived material on dying cells](EVIDENCE.md#serum-c3)

C3 deposition returned on early and late apoptotic cells when C1q was restored. No signal was seen in the depleted comparison. The article shows a representative distribution without a pooled difference or interval.

- Human serum and apoptotic cells from a human T-cell line · Surface of dying cells
- One representative distribution from three experiments. The figure does not give a donor count. · 30 minutes
- The staining detects C3-derived material. It cannot resolve every cleavage step or show whether a cell was ingested.
- Article results and figures · Results, C3 deposition and Figure 3B

**Higher** · [Uptake of dying cells by macrophages after C1q restoration](EVIDENCE.md#serum-macrophage)

The macrophage uptake response recovered to the level observed with normal serum. Figure 5A reports means with standard deviations. No formal equivalence test against normal serum was reported.

- Human monocytes and monocyte-derived macrophages or immature dendritic cells with dying cells from a human line · Human cell uptake assays
- Figure 5A reports n = 5 for macrophages. The number of unique donors is unspecified. · 30 minutes
- The finding concerns restoration in a serum mixture. It cannot establish that C1q alone has the same effect.
- Article results and figures · Results, serum-dependent uptake and Figure 5A

**Inconclusive** · [Uptake by monocytes and immature dendritic cells after C1q restoration](EVIDENCE.md#serum-monocyte)

The authors describe only a slight increase in uptake by monocytes and immature dendritic cells. Full recovery was confined to the macrophage comparison. Means with standard deviations. The size and precision of the small increases are unclear from the text.

- Human monocytes and monocyte-derived macrophages or immature dendritic cells with dying cells from a human line · Human cell uptake assays
- Figure 5A reports n = 3 for each of the two cell types. The number of unique donors is unspecified. · 60 minutes
- These two assays had longer observation windows than the macrophage assay. The cell types cannot be ranked on a common quantitative scale.
- Article results and figures · Results, serum-dependent uptake and Figure 5A

- **Input varied** · [C1q · initiates · Complement activation](index.html#network/mol.c1q~fn.activate-complement) · C1q was restored and downstream C3 material reappeared. The experiment did not separately measure every enzyme in the pathway. [serum-c3](EVIDENCE.md#serum-c3)
- **Response measured** · [Complement activation · promotes · Opsonization](index.html#network/fn.activate-complement~fn.coat) · The investigators measured complement deposited on a cell surface. This is a readout of coating. [serum-c3](EVIDENCE.md#serum-c3)
- **Response measured** · [C3 · mediates · Opsonization](index.html#network/mol.c3~fn.coat) · The measured coat contained C3-derived material. The assay did not distinguish every fragment. [serum-c3](EVIDENCE.md#serum-c3)
- **Related readout** · [Opsonization · promotes · Engulfment](index.html#network/fn.coat~fn.engulf) · The deposition and ingestion assays were separate. Restoration of coating did not guarantee the same recovery of uptake for every phagocyte. [serum-c3](EVIDENCE.md#serum-c3) · [serum-macrophage](EVIDENCE.md#serum-macrophage) · [serum-monocyte](EVIDENCE.md#serum-monocyte)
- **Input varied** · [C1q · can aid uptake · Engulfment](index.html#network/mol.c1q~fn.engulf) · The design varied C1q in serum. Only macrophages showed full recovery in the reported comparisons. [serum-macrophage](EVIDENCE.md#serum-macrophage) · [serum-monocyte](EVIDENCE.md#serum-monocyte)
- **Response measured** · [Phagocyte · performs · Engulfment](index.html#network/cell.phagocyte~fn.engulf) · Each cell population was assayed for uptake. The observation windows and sample counts differed. [serum-macrophage](EVIDENCE.md#serum-macrophage) · [serum-monocyte](EVIDENCE.md#serum-monocyte)

Related questions · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Back to Extracellular clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="isolated-c1q"></a>
### What changes when the rest of the serum is absent?

[Open on the network](index.html#network/experiment/isolated-c1q) · Cell assays · Controlled · Parallel conditions

**Condition** · C1q in the absence of serum

**Reference** · No added C1q or serum

[Fraser 2009](SOURCES.md#19864605) · [PMID 19864605](https://pubmed.ncbi.nlm.nih.gov/19864605/) · [DOI](https://doi.org/10.4049/jimmunol.0902232) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2843563/)

> Catalog note · The target cells came from a human cell line. The ingesting cells were human monocytes or their derivatives. The paper uses several names for C3-derived material in the text and figure labels. The atlas retains the broader description of C3 deposition.

**Mixed** · [Uptake in the presence of C1q alone](EVIDENCE.md#isolated-c1q)

C1q alone produced a small increase in monocyte uptake. Macrophages and immature dendritic cells showed no clear increase. The authors report a significant monocyte response. Figure 4B presents means with standard deviations.

- Human monocytes and monocyte-derived macrophages or immature dendritic cells with dying cells from a human line · Human cell uptake assays
- Figure 4B reports more than three comparisons. Unique donor count unspecified. · 30 minutes for macrophages and 60 minutes for monocytes and immature dendritic cells
- The response to isolated C1q differed from the response to adding it back to serum. The time windows also differed by cell type.
- Article results and figures · Results, isolated C1q and Figure 4B

- **Input varied** · [C1q · can aid uptake · Engulfment](index.html#network/mol.c1q~fn.engulf) · The monocyte increase did not extend to the other two cell types. Adding back a protein to serum is a different intervention. [isolated-c1q](EVIDENCE.md#isolated-c1q)
- **Response measured** · [Phagocyte · can perform · Efferocytosis](index.html#network/cell.phagocyte~fn.efferocytosis) · The material taken up came from dying cells. The measured response depended on the phagocyte. [isolated-c1q](EVIDENCE.md#isolated-c1q)

Related questions · [Removal of dying cells](ATLAS.md#clearing-debris)

[Back to Extracellular clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="cr3-uptake"></a>
### Does receptor blockade change uptake in serum?

[Open on the network](index.html#network/experiment/cr3-uptake) · Cell assays · Controlled · Parallel conditions

**Condition** · CR3 or CR4 blockade in separate conditions

**Reference** · Serum control

[Mevorach 1998](SOURCES.md#9858517) · [PMID 9858517](https://pubmed.ncbi.nlm.nih.gov/9858517/) · [DOI](https://doi.org/10.1084/jem.188.12.2313) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2212421/)

**Lower** · [Macrophage uptake of apoptotic material in serum](EVIDENCE.md#cr3-uptake)

Blocking either CR3 or CR4 reduced the phagocytic index by more than 50% relative to control. P = .0001 for each receptor comparison in Figure 4B. The report gives no joint confidence interval.

- Macrophages derived from human peripheral blood · Human macrophage cultures with serum
- Three separate experiments in Figure 4B. The legend does not give a distinct donor count. · At the phagocytic index readout in serum
- The two reductions cannot be added. Overlapping receptor functions and the presence of serum affect interpretation.
- Article and tables · Results, complement receptor blockade and Figure 4B

- **Input varied** · [CR3 · supports uptake · Engulfment](index.html#network/mol.cr3~fn.engulf) · The CR3 arm directly tested its contribution to uptake. A separate CR4 arm also reduced uptake. [cr3-uptake](EVIDENCE.md#cr3-uptake)
- **Related readout** · [C3 · iC3b binds · CR3](index.html#network/mol.c3~mol.cr3) · The study interrupted receptor availability and measured uptake. This panel did not quantify molecular binding of iC3b. [cr3-uptake](EVIDENCE.md#cr3-uptake)
- **Related readout** · [Opsonization · promotes · Engulfment](index.html#network/fn.coat~fn.engulf) · The investigators changed access to receptors for the coat. They did not vary only the amount of the coat. [cr3-uptake](EVIDENCE.md#cr3-uptake)

Related questions · [Coating and engulfment](ATLAS.md#coat-and-ingest)

[Back to Extracellular clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="complex-outputs"></a>
### Complement deposition and Fc receptor binding can diverge

[Open on the network](index.html#network/experiment/complex-outputs) · Human samples · Controlled · Parallel conditions

**Condition** · Antibodies against C1q on IgG complexes

**Reference** · Control antibody

[Dijkstra 2023](SOURCES.md#38048459) · [PMID 38048459](https://pubmed.ncbi.nlm.nih.gov/38048459/) · [DOI](https://doi.org/10.1073/pnas.2310666120) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10723154/)

> Catalog note · Only the human serum and protein comparisons in Figure 6B and D are included. These are surface assays. The deposited terminal complex and receptor binding came from separate measurements.

**Mixed** · [C5b–9 deposited on antibody complexes](EVIDENCE.md#complex-terminal)

The panel showed little or no extra terminal deposition with most antibodies. Two significantly reduced deposition. The panel gives means and standard deviations with Dunnett-adjusted comparisons against a control.

- Human antibodies and serum in surface assays · Immobilized antibody complexes
- One representative series of three experiments in Figure 6B. The antibody panel does not give a patient denominator. · At the surface deposition readout
- The surface signal measures deposited complement complexes. It cannot establish damage to a living cell.
- Article results and figures · Results, complement activation on immune complexes and Figure 6B

**Mixed** · [Fc gamma receptor IIIa binding to antibody complexes](EVIDENCE.md#complex-fc)

Several antibodies increased receptor binding by 20% to 60%. Two with particularly high binding also reduced terminal deposition. The range describes different antibodies. The panel gives means and standard deviations with Dunnett-adjusted comparisons.

- Human antibodies and serum in surface assays · Immobilized antibody complexes
- One representative series of three experiments in Figure 6D. Multiple antibodies were compared. · At the receptor-binding readout
- This receptor preparation measures binding. No cellular killing or clearance can be inferred from the percentage.
- Article results and figures · Results, Fc receptor binding and Figure 6D

- **Related readout** · [Terminal pathway · assembles · Terminal complex](index.html#network/fn.terminal-complement~mol.terminal) · The terminal complex was detected on an assay surface. This is not evidence of a functional membrane pore. [complex-terminal](EVIDENCE.md#complex-terminal)
- **Response measured** · [Fc region · IgG Fc binds · Fcγ receptor](index.html#network/mol.fc~mol.fcg) · The receptor-binding measurement used a defined IgG surface and a receptor preparation. [complex-fc](EVIDENCE.md#complex-fc)
- **Response measured** · [Fc region · engages · CD16](index.html#network/mol.fc~mol.cd16) · The particular receptor was FcγRIIIa, one form of CD16. Its binding alone does not establish a cell response. [complex-fc](EVIDENCE.md#complex-fc)

[Back to Extracellular clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="serum-uptake"></a>
### Uptake with and without serum

[Open on the network](index.html#network/experiment/serum-uptake) · Cell assays · Controlled · Parallel conditions

**Condition** · Normal serum

**Reference** · Serum-free condition

[Mevorach 1998](SOURCES.md#9858517) · [PMID 9858517](https://pubmed.ncbi.nlm.nih.gov/9858517/) · [DOI](https://doi.org/10.1084/jem.188.12.2313) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2212421/)

**Higher** · [Macrophage uptake of dying human neutrophils or T cells](EVIDENCE.md#dying-uptake)

The reported phagocytic index increased three- to fivefold in the normal serum comparison. Descriptive result. No interval was extracted.

- Human macrophages and apoptotic human blood cells · Blood-derived cells
- Human target-cell comparisons in Figure 2 · At the cellular assessment
- The index describes uptake in this cell system. Some other experiments in the paper used nonhuman cells and are excluded from this record.
- Article and tables · Figure 2 and paragraph describing neutrophils and T lymphocytes

- **Response measured** · [Macrophage · performs · Efferocytosis](index.html#network/cell.macrophage~fn.efferocytosis) · The assay measured uptake of dying cells by human macrophages. The active components of serum were not isolated in this panel. [dying-uptake](EVIDENCE.md#dying-uptake)
- **Related readout** · [Opsonization · promotes · Engulfment](index.html#network/fn.coat~fn.engulf) · The serum mixture changed, so the increase cannot be attributed to one surface fragment. [dying-uptake](EVIDENCE.md#dying-uptake)

[Back to Extracellular clearance](#f07) · [All experiments](EXPERIMENTS.md)


<a id="f08"></a>
## F08 · Cellular control

<a id="position-release"></a>
### Granules can move without a detectable release signal

[Open on the network](index.html#network/experiment/position-release) · Cell assays · Controlled · Parallel conditions

**Condition** · A target displaying ICAM-1

**Reference** · A parental target without that addition

[Bryceson 2005](SOURCES.md#16203869) · [PMID 16203869](https://pubmed.ncbi.nlm.nih.gov/16203869/) · [DOI](https://doi.org/10.1084/jem.20051143) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2213171/)

> Catalog note · The measured cells were resting human NK cells. The opposing surface was a nonhuman model target. Results concern receptor signals in this assay. They do not describe a clinical treatment.

**Higher** · [Orientation of perforin-containing granules in NK cells](EVIDENCE.md#granule-location)

More NK cells oriented their granules toward the contact with ICAM-1-bearing targets. Baseline orientation in the parental comparison was 31%. P &lt; .001 in the Results. Baseline standard deviation was 4.7 percentage points across six experiments.

- Resting human natural killer cells in contact with model insect cell targets · Human NK cells in a mixed-species assay
- Six experiments with six donors. Around 180 cell pairs per condition per donor. · 20 minutes
- The primary endpoint is spatial. A visible concentration of perforin at the contact does not demonstrate release.
- Article results and figures · Results, granule polarization and Figure 2A

**No response detected** · [Appearance of surface CD107a after ICAM-1 contact](EVIDENCE.md#granule-surface)

The authors observed no induction of surface CD107a with ICAM-1 alone or with parental targets. Representative profiles without a population estimate or equivalence interval.

- Resting human natural killer cells in contact with model insect cell targets · Human NK cells in a mixed-species assay
- Profiles representative of at least three independent experiments · Two hours
- These were resting cells and a model target. A negative marker does not exclude small amounts of release below detection.
- Article results and figures · Results, ICAM comparisons and Figure 5B

- **Input varied** · [ICAM-1 · can orient · Granule orientation](index.html#network/mol.icam1~fn.polarize-granules) · The target surface changed and investigators imaged the direction of granules in the human NK cell. [granule-location](EVIDENCE.md#granule-location)
- **Response measured** · [Granule orientation · positions cargo · Perforin](index.html#network/fn.polarize-granules~mol.perforin) · Perforin staining located the granules. It did not quantify secreted perforin. [granule-location](EVIDENCE.md#granule-location)
- **Related readout** · [Granule orientation · distinct steps · Degranulation](index.html#network/fn.polarize-granules~fn.release-granule) · The experiments address distinct steps at different times. Individual cells were not followed between panels. [granule-location](EVIDENCE.md#granule-location) · [granule-surface](EVIDENCE.md#granule-surface)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · Surface CD107a did not increase under the same type of contact. [granule-surface](EVIDENCE.md#granule-surface)
- **Related readout** · [Degranulation · releases · Perforin](index.html#network/fn.release-granule~mol.perforin) · Intracellular staining cannot establish perforin release. [granule-location](EVIDENCE.md#granule-location)

Related questions · [Delivery and target loss](ATLAS.md#granule-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="nk-contents"></a>
### The membrane marker and a released protein

[Open on the network](index.html#network/experiment/nk-contents) · Cell assays · Controlled · Parallel conditions

**Condition** · Antibody on a model target

**Reference** · The same target without antibody

[Bryceson 2005](SOURCES.md#16203869) · [PMID 16203869](https://pubmed.ncbi.nlm.nih.gov/16203869/) · [DOI](https://doi.org/10.1084/jem.20051143) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2213171/)

> Catalog note · The measured cells were resting human NK cells. The opposing surface was a nonhuman model target. Results concern receptor signals in this assay. They do not describe a clinical treatment.

**Higher** · [Surface CD107a on resting NK cells with antibody-coated targets](EVIDENCE.md#nk-cd107)

The authors observed induction of surface CD107a with antibody-coated targets, confined to the CD56-dim, CD16-positive subset. Figure 6B shows means and standard deviations. The labeled tests compare with NK cells alone.

- Resting human natural killer cells in contact with model insect cell targets · Human NK cells in a mixed-species assay
- Six independent experiments in the summary panel · Two hours
- The coating was varied. The comparison did not isolate receptor abundance from other differences between subsets.
- Article results and figures · Results, CD16 engagement and Figure 6A–B

**Higher** · [Extracellular granzyme B after NK cell contact](EVIDENCE.md#nk-gzmb)

The antibody-coated comparison yielded about three times spontaneous granzyme B release. Uncoated targets produced no detectable increment above spontaneous release. Figure 6C shows means with standard deviations. The fold estimate in the text uses spontaneous release as its reference.

- Resting human natural killer cells in contact with model insect cell targets · Human NK cells in a mixed-species assay
- Three independent experiments · Two hours
- Soluble protein does not measure intracellular activity in a target. The separate CD107a panel used six experiments.
- Article results and figures · Results, granzyme B release and Figure 6C

- **Response measured** · [NK cell · performs · Degranulation](index.html#network/cell.nk~fn.release-granule) · Two measurements on resting human NK cells used different numbers of experiments. [nk-cd107](EVIDENCE.md#nk-cd107) · [nk-gzmb](EVIDENCE.md#nk-gzmb)
- **Response measured** · [CD16 · mediates · Fc recruitment](index.html#network/mol.cd16~fn.antibody-cell) · The marker appeared in the CD16-positive subset. The investigators changed antibody coating. [nk-cd107](EVIDENCE.md#nk-cd107)
- **Response measured** · [CD16 · can trigger · Degranulation](index.html#network/mol.cd16~fn.release-granule) · A release marker was detected in the CD16-positive population in this model. [nk-cd107](EVIDENCE.md#nk-cd107)
- **Response measured** · [Degranulation · can release · Granzyme B](index.html#network/fn.release-granule~mol.gzmb) · Extracellular protein was measured in addition to a granule membrane marker. [nk-gzmb](EVIDENCE.md#nk-gzmb)
- **Related readout** · [Granzyme B · can contribute · Target cell killing](index.html#network/mol.gzmb~fn.kill-cell) · The measurement ended in the surrounding fluid. It cannot establish target death. [nk-gzmb](EVIDENCE.md#nk-gzmb)

Related questions · [Delivery and target loss](ATLAS.md#granule-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="nk-second-signal"></a>
### A second contact signal changes the responding fraction

[Open on the network](index.html#network/experiment/nk-second-signal) · Cell assays · Controlled · Parallel conditions

**Condition** · A 2B4 ligand on an antibody-coated model target

**Reference** · An antibody-coated target without that ligand

[Bryceson 2005](SOURCES.md#16203869) · [PMID 16203869](https://pubmed.ncbi.nlm.nih.gov/16203869/) · [DOI](https://doi.org/10.1084/jem.20051143) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2213171/)

> Catalog note · The measured cells were resting human NK cells. The opposing surface was a nonhuman model target. Results concern receptor signals in this assay. They do not describe a clinical treatment.

**Higher** · [Fraction of CD56-dim NK cells exposing CD107a](EVIDENCE.md#nk-second-signal)

Mean marker-positive fractions were 81% versus 61%. Reported spreads were ±8.1 and ±12 percentage points. P &lt; .001. The figure shows a representative experiment.

- Resting human natural killer cells in contact with model insect cell targets · Human NK cells in a mixed-species assay
- Eight comparisons in the reported frequency analysis · At the degranulation readout
- The comparison concerns the fraction of responding NK cells under combined signals. It gives no target survival measurement.
- Article results and figures · Results, 2B4 comparison, paragraph accompanying Figure 8

- **Input varied** · [2B4 · can modify · Degranulation](index.html#network/mol.cd244~fn.release-granule) · The added ligand engaged 2B4. Surface CD107a was the readout. The reference retained the antibody signal. [nk-second-signal](EVIDENCE.md#nk-second-signal)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · The percentage describes cells displaying a release marker. [nk-second-signal](EVIDENCE.md#nk-second-signal)

Related questions · [Delivery and target loss](ATLAS.md#granule-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="melanoma-readouts"></a>
### Recognition, secretion and damage in a melanoma assay

[Open on the network](index.html#network/experiment/melanoma-readouts) · Cell assays · Group comparison · Different target systems

**Condition** · Melanoma targets presenting their own antigen

**Reference** · A different cell line supplied with peptide

[Mahnke 2012](SOURCES.md#22754765) · [PMID 22754765](https://pubmed.ncbi.nlm.nih.gov/22754765/) · [DOI](https://doi.org/10.4161/onci.19856) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3382891/)

> Catalog note · Figure 2 and the Results distinguish the combined analysis of lysis from the modified assay alone. Target cell identity also changes in the comparison. No participant-level clinical effect is inferred.

**Inconclusive** · [Specific lysis by tumor-reactive CD8 cells](EVIDENCE.md#melanoma-lysis)

Lysis tended to be lower against melanoma targets. The statistical conclusion changed when the authors included results from a second assay format. P = .08 for the modified assay alone. P = .007 after including Figure 1A data.

- Blood CD8 T cells recognizing a melanoma antigen from people with melanoma · Blood-derived T cells in contact with two target cell lines
- Blood-derived samples in Figure 2A–F. The text does not specify one common donor count for the partly paired comparison. · During the four-hour comparison, with additional lysis data analyzed separately
- Both the target line and the source of antigen changed. The combined estimate cannot isolate the effect of presentation alone.
- Article results and figures · Results, recognition of melanoma targets and Figure 2A and D

**No clear difference** · [Surface CD107a on tumor-reactive CD8 cells](EVIDENCE.md#melanoma-cd107)

Both target types elicited degranulation. There was no clear difference in CD107a between the target formats. P = .34 in the partly paired permutation comparison.

- Blood CD8 T cells recognizing a melanoma antigen from people with melanoma · Blood-derived T cells in contact with two target cell lines
- Blood-derived samples in Figure 2A–F. The text does not specify one common donor count for the partly paired comparison. · Four-hour assay
- A similar frequency of a marker across targets does not require similar lysis. The comparison did not establish equivalence.
- Article results and figures · Figure 2B and E, comparison in figure legend

**No clear difference** · [Interferon gamma response in tumor-reactive CD8 cells](EVIDENCE.md#melanoma-ifng)

The study found no clear difference in the interferon gamma readout across target types. P = .50 in the partly paired permutation comparison.

- Blood CD8 T cells recognizing a melanoma antigen from people with melanoma · Blood-derived T cells in contact with two target cell lines
- Blood-derived samples in Figure 2A–F. The text does not specify one common donor count for the partly paired comparison. · Four-hour assay
- A cytokine-positive T cell does not establish the fate of any individual target.
- Article results and figures · Figure 2C and F, comparison in figure legend

- **Response measured** · [Cytotoxic T cell · performs · Degranulation](index.html#network/cell.ctl~fn.release-granule) · The release marker appeared on antigen-reactive cytotoxic T cells with either target. [melanoma-cd107](EVIDENCE.md#melanoma-cd107)
- **Response measured** · [Cell recognition · may precede · Target cell killing](index.html#network/fn.recognize-cell~fn.kill-cell) · The investigators measured lysis during antigen recognition. The two targets differed beyond how they presented antigen. [melanoma-lysis](EVIDENCE.md#melanoma-lysis)
- **Related readout** · [Perforin · supports · Target cell killing](index.html#network/mol.perforin~fn.kill-cell) · The study measured target loss without isolating the role of perforin. [melanoma-lysis](EVIDENCE.md#melanoma-lysis)
- **Related readout** · [Degranulation · releases · Perforin](index.html#network/fn.release-granule~mol.perforin) · A granule marker does not establish which proteins reached the target. [melanoma-cd107](EVIDENCE.md#melanoma-cd107)
- **Related readout** · [Cell recognition · supports · Cell surveillance](index.html#network/fn.recognize-cell~fn.monitor-cellular) · A measured cytokine response is one consequence of recognition. It cannot establish surveillance in intact tissue. [melanoma-ifng](EVIDENCE.md#melanoma-ifng)

Related questions · [Delivery and target loss](ATLAS.md#granule-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="rituximab-surface"></a>
### An antibody-dependent marker varies among donors

[Open on the network](index.html#network/experiment/rituximab-surface) · Cell assays · Controlled · Parallel conditions

**Condition** · Rituximab-coated lymphoma cells

**Reference** · Uncoated lymphoma cells

[Wlodarczyk 2024](SOURCES.md#39201666) · [PMID 39201666](https://pubmed.ncbi.nlm.nih.gov/39201666/) · [DOI](https://doi.org/10.3390/ijms25168980) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11354239/)

> Catalog note · The atlas uses the six donor samples in Table 1 and the uncoated controls in Figure 4. The two gates in the table do not exhaust all events. The percentages were not rescaled.

**Higher** · [Surface CD107a after antibody-dependent target contact](EVIDENCE.md#rituximab-surface)

With coated cells, 24.7% to 49.2% of donor NK cells fell in the responder gate. Uncoated examples were mostly negative. The range covers six donors. No paired difference with a confidence interval is reported.

- Primary natural killer cells from six healthy donors tested against a human lymphoma line · Blood-derived NK cells in culture
- Six donors for the percentages in Table 1. Figure 4B illustrates controls in three donors. · Two hours
- Responder and nonresponder gates do not add to 100%. The authors did not report the fate of every event.
- Article results and figures · Results 2.1, Table 1 and Figure 4A–B

- **Response measured** · [CD16 · can trigger · Degranulation](index.html#network/mol.cd16~fn.release-granule) · Antibody coating was varied and the surface marker measured. CD16 was not independently varied. [rituximab-surface](EVIDENCE.md#rituximab-surface)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · The two gates leave a fraction of the measured cells outside the reported categories. [rituximab-surface](EVIDENCE.md#rituximab-surface)
- **Related readout** · [Degranulation · releases · Perforin](index.html#network/fn.release-granule~mol.perforin) · A granule membrane marker reached the cell surface. The amount of perforin discharged and the fate of the target cell were not measured by this marker. [rituximab-surface](EVIDENCE.md#rituximab-surface)

Related questions · [Delivery and target loss](ATLAS.md#granule-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="elo-surface"></a>
### An antibody and a granule marker in a myeloma assay

[Open on the network](index.html#network/experiment/elo-surface) · Cell assays · Controlled · Parallel conditions

**Condition** · Myeloma targets with elotuzumab

**Reference** · The same comparison without elotuzumab

[Pazina 2017](SOURCES.md#28932638) · [PMID 28932638](https://pubmed.ncbi.nlm.nih.gov/28932638/) · [DOI](https://doi.org/10.1080/2162402x.2017.1339853) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5599094/)

**Higher** · [NK cells displaying a granule-associated surface marker](EVIDENCE.md#elo-release)

Mean fraction with detectable degranulation rose from 0.65% to 14.9%. Reported dispersion ±0.4 and ±7.6 percentage points. The article presents individual donors in Figure 1C.

- Healthy blood donors in a study of antibody-dependent responses to myeloma targets · Peripheral blood mononuclear cells
- 7 independent donors · Short laboratory assessment
- This CD107a endpoint indicates granule release. It cannot quantify tumor clearance or the contribution of the same cells in patients.
- Article results and figures · Opening results on degranulation and Figure 1A,C

- **Input varied** · [SLAMF7 · assay target · Degranulation](index.html#network/mol.slamf7~fn.release-granule) · The study added an antibody directed at SLAMF7. It did not isolate every receptor that might contribute to the response. [elo-release](EVIDENCE.md#elo-release)
- **Response measured** · [NK cell · performs · Degranulation](index.html#network/cell.nk~fn.release-granule) · The measurement is the proportion of donor NK cells with detectable degranulation. [elo-release](EVIDENCE.md#elo-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)


<a id="f09"></a>
## F09 · Antibodies

<a id="il21-secreted"></a>
### Antibody accumulating in human B-cell cultures

[Open on the network](index.html#network/experiment/il21-secreted) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-21 with CD40 ligand

**Reference** · CD40 ligand alone

[Deenick 2013](SOURCES.md#24218138) · [PMID 24218138](https://pubmed.ncbi.nlm.nih.gov/24218138/) · [DOI](https://doi.org/10.1084/jem.20130323) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832925/)

> Catalog note · The selected panels cover separate human assays. The two signaling donors, the RNA comparisons, the secretion series and the receptor-deficient specimen are not a single followed cohort. Table 2 tests donor groups, not the effect of adding IL-21 within each group.

**Higher** · [IgM released by cultures starting with naive B cells](EVIDENCE.md#il21-naive-igm)

Mean IgM was 14,640 ng/mL with added IL-21 versus 2.0 ng/mL with CD40 ligand alone. Standard errors of 2021 and 1.0 ng/mL respectively. The table’s significance symbols compare donor groups.

- Naive and memory B cells from the healthy donor group · B-cell culture fluid
- 17 healthy donors in Table 2 · Days 10 to 12
- Accumulated immunoglobulin depends on cell number as well as secretion per cell. The comparison gives no antigen specificity or duration in blood.
- Article results and figures · Table 2, normal donor column for IgM, naive B-cell rows

**Higher** · [IgG released by cultures starting with memory B cells](EVIDENCE.md#il21-memory-igg)

Mean IgG was 4202 ng/mL with added IL-21 versus 6.1 ng/mL with CD40 ligand alone. Standard errors of 1122 and 1.4 ng/mL respectively. The table’s significance symbols compare donor groups.

- Naive and memory B cells from the healthy donor group · B-cell culture fluid
- 17 healthy donors in Table 2 · Days 10 to 12
- Accumulated immunoglobulin depends on cell number as well as secretion per cell. The comparison gives no antigen specificity or duration in blood.
- Article results and figures · Table 2, normal donor column for IgG, memory B-cell rows

**Higher** · [IgA released by cultures starting with memory B cells](EVIDENCE.md#il21-memory-iga)

Mean IgA was 25,208 ng/mL with added IL-21 versus 21.3 ng/mL with CD40 ligand alone. Standard errors of 4134 and 6.1 ng/mL respectively. The table’s significance symbols compare donor groups.

- Naive and memory B cells from the healthy donor group · B-cell culture fluid
- 17 healthy donors in Table 2 · Days 10 to 12
- Accumulated immunoglobulin depends on cell number as well as secretion per cell. The comparison gives no antigen specificity or duration in blood.
- Article results and figures · Table 2, normal donor column for IgA, memory B-cell rows

- **Input varied** · [IL-21 · can raise output · Antibody secretion](index.html#network/mol.il21~fn.secrete) · All three measurements come from the same table. The cells and antibody classes differ between rows. [il21-naive-igm](EVIDENCE.md#il21-naive-igm) · [il21-memory-igg](EVIDENCE.md#il21-memory-igg) · [il21-memory-iga](EVIDENCE.md#il21-memory-iga)
- **Response measured** · [Antibody secretion · releases · Antibody](index.html#network/fn.secrete~mol.antibody) · These are immunoglobulin concentrations in culture fluid. They measure net accumulation. [il21-naive-igm](EVIDENCE.md#il21-naive-igm) · [il21-memory-igg](EVIDENCE.md#il21-memory-igg) · [il21-memory-iga](EVIDENCE.md#il21-memory-iga)
- **Related readout** · [Plasma cell · sustains · Antibody secretion](index.html#network/cell.plasma~fn.secrete) · The memory cells were the starting population. Table 2 does not isolate contributions from plasma cells. [il21-memory-igg](EVIDENCE.md#il21-memory-igg) · [il21-memory-iga](EVIDENCE.md#il21-memory-iga)
- **Related readout** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · The signal was not specific to a remembered antigen. These measurements cannot establish antigen-specific recall. [il21-memory-igg](EVIDENCE.md#il21-memory-igg) · [il21-memory-iga](EVIDENCE.md#il21-memory-iga)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="marrow-support"></a>
### Do surviving cells continue to secrete antibody?

[Open on the network](index.html#network/experiment/marrow-support) · Cell assays · Controlled · Parallel conditions

**Condition** · Marrow plasma cells with stromal cells

**Reference** · Plasma cells alone

[Uyar-Aydin 2025](SOURCES.md#39777683) · [PMID 39777683](https://pubmed.ncbi.nlm.nih.gov/39777683/) · [DOI](https://doi.org/10.1002/eji.202451358) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11708448/)

> Catalog note · The study measured viable cells and immunoglobulins separately. The contact comparison in Figure 3A used fewer donors than the cultures in Figure 2.

**Higher** · [Live plasma cells recovered from the starting population](EVIDENCE.md#marrow-viability)

Cultures with stromal cells maintained live plasma cells over 21 days. Without stromal support, recovery fell to 0.5% of the starting cell number. Figure 2C shows means and standard deviations. The authors found no significant survival difference between their two supported formats.

- Human marrow plasma cells identified with CD38 and CD138 · Bone marrow cell cultures
- Five to ten donors across Figure 2C–E, with each point representing a donor · Days 7, 14 and 21
- Recovery from a scaffold can be incomplete. Twenty-one days of viability cannot establish a cell’s natural lifespan.
- Article results and figures · Results, survival with marrow stromal cells and Figure 2C

**Higher** · [IgG1, IgA and IgM in plasma cell culture fluid](EVIDENCE.md#marrow-output)

Amounts were similar on day 2. With stromal cells they rose by day 7 and stayed relatively stable through day 21. Without support they declined. The panels show means with standard deviations. The Results give no pooled difference across classes.

- Human marrow plasma cells identified with CD38 and CD138 · Bone marrow cell cultures
- Five to ten donors across Figure 2C–E. The figure does not establish identical data at every visit. · Days 2, 7, 14 and 21
- Accumulated antibody also reflects degradation, removal of fluid and viable cell count. A per-cell rate requires a different measurement.
- Article results and figures · Results, immunoglobulin production and Figure 2D

- **Input varied** · [Stromal cell · can aid survival · Plasma cell](index.html#network/cell.stromal~cell.plasma) · Stromal cells were added and live plasma cells and secreted antibody were evaluated separately. [marrow-viability](EVIDENCE.md#marrow-viability) · [marrow-output](EVIDENCE.md#marrow-output)
- **Response measured** · [Plasma cell · sustains · Antibody secretion](index.html#network/cell.plasma~fn.secrete) · The investigators followed several antibody classes over three weeks of plasma cell culture. [marrow-output](EVIDENCE.md#marrow-output)
- **Response measured** · [Antibody secretion · releases · Antibody](index.html#network/fn.secrete~mol.antibody) · The assay directly measured antibody accumulating outside the cells. [marrow-output](EVIDENCE.md#marrow-output)
- **Response measured** · [CD138 · helps identify · Plasma cell](index.html#network/mol.sdc1~cell.plasma) · The count required more than a single surface marker. [marrow-viability](EVIDENCE.md#marrow-viability)
- **Related readout** · [Plasma cell · can include · Long-lived plasma cell](index.html#network/cell.plasma~cell.llpc) · Three weeks of recovery in a culture model cannot identify a cell that will persist for years. [marrow-viability](EVIDENCE.md#marrow-viability)

Related questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="marrow-contact"></a>
### Physical contact with the marrow environment

[Open on the network](index.html#network/experiment/marrow-contact) · Cell assays · Controlled · Parallel conditions

**Condition** · A divider between plasma cells and stromal cells

**Reference** · Direct contact in a shared culture

[Uyar-Aydin 2025](SOURCES.md#39777683) · [PMID 39777683](https://pubmed.ncbi.nlm.nih.gov/39777683/) · [DOI](https://doi.org/10.1002/eji.202451358) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11708448/)

> Catalog note · The study measured viable cells and immunoglobulins separately. The contact comparison in Figure 3A used fewer donors than the cultures in Figure 2.

**Lower** · [Viable marrow plasma cells with or without physical separation](EVIDENCE.md#marrow-contact)

Fewer viable plasma cells were recovered when stromal cells were physically separated. The authors report a significant reduction. The unpaired test used donor means across technical replicates.

- Human marrow plasma cells identified with CD38 and CD138 · Bone marrow cell cultures
- Three donors with technical replicates · At the viability comparison in Figure 3A. Its caption gives no separate duration.
- Soluble products could cross the divider. The small comparison cannot identify a specific contact molecule.
- Article results and figures · Results, requirement for cell contact and Figure 3A

- **Input varied** · [Stromal cell · can aid survival · Plasma cell](index.html#network/cell.stromal~cell.plasma) · Both conditions included stromal cells. A permeable divider limited physical contact. [marrow-contact](EVIDENCE.md#marrow-contact)

Related questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="igg-cell-rate"></a>
### How much IgG does each cell contribute?

[Open on the network](index.html#network/experiment/igg-cell-rate) · Cell assays · Over time · Repeated sampling

**Condition** · Later samples from the blood cell culture

**Reference** · The initial measurement

[Nguyen 2025](SOURCES.md#40963623) · [PMID 40963623](https://pubmed.ncbi.nlm.nih.gov/40963623/) · [DOI](https://doi.org/10.3389/fimmu.2025.1644102) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12439162/)

> Catalog note · The atlas uses the final journal publication. The earlier Research Square version is the same investigation. Figure 1c gives four independent experiments per time point. Bulk estimates depend on assumptions about survival and secretion.

**Higher** · [Estimated total IgG per secreting cell per day](EVIDENCE.md#igg-cell-rate)

Mean rates rose from 22 to 36, 50 and 84 pg per cell per day. The day 7 value exceeded baseline. The reported spreads were ±12, ±19, ±16 and ±29 respectively. The authors report a significant day 0 to 7 difference. No adjacent interval was individually significant.

- Blood antibody-secreting cells from healthy human donors · Human blood cells in a marrow-like culture
- Four independent biological experiments per time point. These are bulk estimates. · Days 0, 1, 3 and 7
- The calculation assumes similar survival and steady output within each interval. It cannot follow the same individual cells for seven days.
- Article results and figures · Results, maturation of blood cells, Figure 1c and reference to Supplementary Table 4

- **Response measured** · [Antibody-secreting cell · produces antibody · Antibody secretion](index.html#network/cell.asc~fn.secrete) · A bulk culture provided the numerator and an estimated cell denominator. Each point is an estimated average. [igg-cell-rate](EVIDENCE.md#igg-cell-rate)
- **Response measured** · [Plasmablast · starts · Antibody secretion](index.html#network/cell.plasmablast~fn.secrete) · The authors describe the early blood cells as plasmablasts. Their average secretion rate changed over the observation period. [igg-cell-rate](EVIDENCE.md#igg-cell-rate)
- **Related readout** · [Plasmablast · matures into · Plasma cell](index.html#network/cell.plasmablast~cell.plasma) · Repeated bulk measurements cannot trace the transition of an individual plasmablast into a plasma cell. [igg-cell-rate](EVIDENCE.md#igg-cell-rate)

Related questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="stromal-il6"></a>
### Removing an existing signal from stromal fluid

[Open on the network](index.html#network/experiment/stromal-il6) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-6 neutralization in stromal products

**Reference** · The same products without neutralization

[Nguyen 2018](SOURCES.md#30209264) · [PMID 30209264](https://pubmed.ncbi.nlm.nih.gov/30209264/) · [DOI](https://doi.org/10.1038/s41467-018-05853-7) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6135805/)

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/30655540/) · A correction added a patent application to the competing interests disclosure. The notice reports no change to results or figures.

> Catalog note · Functional survival is inferred from the frequency of cells secreting IgG. Recovery of secretion can change the number of detected cells without a corresponding change in viability.

**Lower** · [Recovery of cells with detectable IgG secretion during IL-6 neutralization](EVIDENCE.md#stromal-il6)

Fewer cells with detectable IgG secretion were recovered during IL-6 neutralization. P &lt; .00001 in the authors’ regression comparison. A donor-level interval is unavailable.

- Circulating antibody-secreting cells after immunization · Human blood cells in marrow-derived culture fluid
- Representative of three experiments according to Figure 3e · Days 1, 3 and 7
- The finding concerns the contribution of a factor already present. It cannot predict the effect of adding more of that factor.
- Article results and figures · Results, IL-6 neutralization and Figure 3e

- **Input varied** · [IL-6 · can help maintain · Antibody-secreting cell](index.html#network/mol.il6~cell.asc) · The intervention neutralized a signal already in the mixture. The observed decline concerns functional IgG spot counts. [stromal-il6](EVIDENCE.md#stromal-il6)

Related questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="binding-activity"></a>
### Binding and neutralizing activity across two visits

[Open on the network](index.html#network/experiment/binding-activity) · People · Controlled · Randomized groups

**Condition** · Temporary methotrexate interruption at boosting

**Reference** · Continuation of methotrexate

[Abhishek 2024](SOURCES.md#38267107) · [PMID 38267107](https://pubmed.ncbi.nlm.nih.gov/38267107/) · [DOI](https://doi.org/10.1016/s2665-9913%2823%2900298-9) · [Reviewed copy](https://eprints.whiterose.ac.uk/id/eprint/207194/7/PIIS2665991323002989.pdf)

> [Source notice](https://www.isrctn.com/ISRCTN11442263) · Final VROOM analysis. The earlier report (35772416) and subsequent funding report (40327760) concern the same trial.

**Higher** · [Antibody binding after a booster](EVIDENCE.md#vroom-binding)

Geometric means were 25,413 and 12,326 U/mL. Adjusted ratio 2.08. 95% CI 1.59–2.70 for the ratio.

- Adults taking methotrexate for inflammatory diseases in UK rheumatology and dermatology clinics. · Serum
- 191 and 192 randomized. Four-week results in 180 and 187. · Four weeks after the booster
- The model accounts for baseline and trial factors. Group means cannot tell us who was subsequently infected.
- Article and tables · Table 2, S1-RBD at four weeks, and model footnote. Figure 1, allocation.

**Mixed** · [Serum neutralization in a trial subset](EVIDENCE.md#vroom-activity)

For the BA.1 readout the adjusted ratio of geometric means was 2.42 at week four and 1.11 at week twelve. 95% CIs 1.45–4.05 and 0.67–1.86 respectively.

- Adults taking methotrexate for inflammatory diseases in UK rheumatology and dermatology clinics. · Serum
- 50 per group at weeks 4 and 12. · Four and twelve weeks after the booster
- The second interval includes no difference. This smaller assay subset did not establish a clinical threshold or a change in the treatment effect over time.
- Article and tables · Table 2, neutralization rows at four and twelve weeks, BA.1.

- **Response measured** · [Antibody · mediates · Antigen binding](index.html#network/mol.antibody~fn.bind) · The trial measured how much antibody bound to the assay antigen. [vroom-binding](EVIDENCE.md#vroom-binding)
- **Related readout** · [Antigen binding · can result in · Neutralization](index.html#network/fn.bind~fn.neutralize) · The activity subset was smaller than the binding sample. The week 12 interval for activity includes a ratio of one. This comparison cannot show that binding caused the change in activity. [vroom-binding](EVIDENCE.md#vroom-binding) · [vroom-activity](EVIDENCE.md#vroom-activity)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="bcma-compartments"></a>
### Surface and soluble BCMA move in opposite directions

[Open on the network](index.html#network/experiment/bcma-compartments) · Cell assays · Controlled · Parallel conditions

**Condition** · γ-secretase inhibition in activated B cells

**Reference** · Vehicle under the same stimulation

[Laurent 2015](SOURCES.md#26065893) · [PMID 26065893](https://pubmed.ncbi.nlm.nih.gov/26065893/) · [DOI](https://doi.org/10.1038/ncomms8333) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4490565/)

**Higher** · [BCMA on the surface of late plasmablasts](EVIDENCE.md#bcma-surface)

The surface signal was higher during γ-secretase inhibition in the late plasmablast subset. Qualitative comparison in the displayed cytometry panel. No group interval supplied.

- Human blood B cells studied during differentiation · Human B cells and culture fluid
- The displayed subset was defined by CD27 and CD38. Figure 3b supplies no independent donor count. · At the paired surface assessment in the differentiation study
- The signal reflects surface abundance on a subset. The experiment does not demonstrate longer survival or greater antibody secretion.
- Article results and figures · Figure 3b and Results on surface expression in the CD27-high CD38-positive subset

**Lower** · [Soluble BCMA released into culture fluid](EVIDENCE.md#bcma-shed)

Less soluble BCMA appeared during γ-secretase inhibition. The vehicle reference was normalized to 100%. Figure 3a shows means with standard errors. No estimate was read from bar height.

- Human blood B cells studied during differentiation · Human B cells and culture fluid
- Three independent experiments for the soluble measurement. Donor count unspecified. · During the inhibition comparison after differentiation
- The soluble endpoint was measured across the culture. It cannot be assigned exclusively to one gated subset.
- Article results and figures · Figure 3a, soluble measurement in the primary human B-cell comparison

- **Response measured** · [Plasmablast · can display · BCMA](index.html#network/cell.plasmablast~mol.bcma) · The surface readout was restricted to late plasmablasts identified within a blood-derived culture. [bcma-surface](EVIDENCE.md#bcma-surface)
- **Response measured** · [B cell · can express · BCMA](index.html#network/cell.b~mol.bcma) · The soluble measurement covered the culture. Its denominator differs from the surface readout in a subset. [bcma-surface](EVIDENCE.md#bcma-surface) · [bcma-shed](EVIDENCE.md#bcma-shed)
- **Related readout** · [APRIL · binds · BCMA](index.html#network/mol.april~mol.bcma) · Neither receptor readout measured ligand binding. No inference about APRIL-dependent survival follows from this contrast. [bcma-surface](EVIDENCE.md#bcma-surface) · [bcma-shed](EVIDENCE.md#bcma-shed)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)


<a id="f10"></a>
## F10 · Immune memory

<a id="april-alone"></a>
### One survival signal in isolation

[Open on the network](index.html#network/experiment/april-alone) · Cell assays · Controlled · Parallel conditions

**Condition** · APRIL alone

**Reference** · Base medium

[Nguyen 2018](SOURCES.md#30209264) · [PMID 30209264](https://pubmed.ncbi.nlm.nih.gov/30209264/) · [DOI](https://doi.org/10.1038/s41467-018-05853-7) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6135805/)

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/30655540/) · A correction added a patent application to the competing interests disclosure. The notice reports no change to results or figures.

> Catalog note · Functional survival is inferred from the frequency of cells secreting IgG. Recovery of secretion can change the number of detected cells without a corresponding change in viability.

**No clear difference** · [IgG-secreting cells with a single added factor](EVIDENCE.md#april-solo)

The researchers observed no clear advantage of APRIL alone for recovery of IgG-secreting cells. The figure provides no equivalence margin. The test for the combined condition cannot be used for this comparison.

- Circulating antibody-secreting cells after immunization · Human blood cells in marrow-derived culture fluid
- Representative series in Figure 3a–b. No separate donor count stated for the isolated factor. · Seven-day comparison
- Loss of a detectable spot can reflect loss of secretion or loss of a cell.
- Article results and figures · Results, contribution of APRIL and Figure 3a–b

- **Input varied** · [APRIL · can help maintain · Antibody-secreting cell](index.html#network/mol.april~cell.asc) · The experiment tested an isolated signal without the products released by stromal cells. [april-solo](EVIDENCE.md#april-solo)
- **Related readout** · [APRIL · binds · BCMA](index.html#network/mol.april~mol.bcma) · The assay varied ligand availability. It did not identify the receptor used by each cell. [april-solo](EVIDENCE.md#april-solo)

Related questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="april-mixture"></a>
### The same signal in a different environment

[Open on the network](index.html#network/experiment/april-mixture) · Cell assays · Controlled · Parallel conditions

**Condition** · APRIL added to soluble stromal products

**Reference** · The same stromal products alone

[Nguyen 2018](SOURCES.md#30209264) · [PMID 30209264](https://pubmed.ncbi.nlm.nih.gov/30209264/) · [DOI](https://doi.org/10.1038/s41467-018-05853-7) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6135805/)

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/30655540/) · A correction added a patent application to the competing interests disclosure. The notice reports no change to results or figures.

> Catalog note · Functional survival is inferred from the frequency of cells secreting IgG. Recovery of secretion can change the number of detected cells without a corresponding change in viability.

**Higher** · [IgG-secreting cells with APRIL added to stromal products](EVIDENCE.md#april-support)

Functional IgG-secreting cell frequency rose more than twofold over the first day. It remained higher with added APRIL than with stromal products alone through day 7. P &lt; .000001 in the reported seven-day regression. The four additional donors contributed shorter observations.

- Circulating antibody-secreting cells after immunization · Human blood cells in marrow-derived culture fluid
- A seven-day series in Figure 3a–b and four further post-vaccination donors followed over days 1 to 3 in Figure 3c · First day through day 7
- An early recovery of measurable secretion can increase the spot count. This assay does not establish that cells acquired years of survival.
- Article results and figures · Results, contribution of APRIL and Figure 3a–c

- **Input varied** · [APRIL · can help maintain · Antibody-secreting cell](index.html#network/mol.april~cell.asc) · An increase was detectable against this background. The study counted actively secreting cells. [april-support](EVIDENCE.md#april-support)
- **Response measured** · [Antibody-secreting cell · produces antibody · Antibody secretion](index.html#network/cell.asc~fn.secrete) · The spot assay required release of IgG. Spot counts can increase when secretion recovers. [april-support](EVIDENCE.md#april-support)
- **Related readout** · [Stromal cell · can aid survival · Plasma cell](index.html#network/cell.stromal~cell.plasma) · Blood cells and soluble products were studied here. A separate study tested physical contact in marrow. [april-support](EVIDENCE.md#april-support)

Related questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="booster-cells"></a>
### Three measures of recall decades after vaccination

[Open on the network](index.html#network/experiment/booster-cells) · People · Over time · Before and after

**Condition** · After a hepatitis B vaccine challenge dose

**Reference** · Before the dose in previously vaccinated adults

[Van Damme 2019](SOURCES.md#31087382) · [PMID 31087382](https://pubmed.ncbi.nlm.nih.gov/31087382/) · [DOI](https://doi.org/10.1111/jvh.13125) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6852111/)

> Catalog note · The register records 106 participants. The article describes 103 vaccinated adults and 101 in the protocol immunogenicity analysis. The two cellular panels in Figure 3 have separate visit-specific denominators.

**Higher** · [Antigen-specific IgG secretion among memory B cells](EVIDENCE.md#booster-memory-b)

Geometric mean frequencies were 16 times baseline at day 7 and 19 times baseline at day 30. This exploratory analysis replaced zero frequencies with 1 per million for the geometric means. That choice can affect fold changes from a low baseline. Figure 3A gives no confidence interval for the fold changes.

- Adults aged 40 to 60 vaccinated against hepatitis B about two to three decades earlier · Peripheral blood
- 66 at baseline, 63 on day 7 and 64 on day 30. The denominator within a sample was one million IgG-producing memory B cells. · Days 7 and 30
- This is a frequency among secreting memory cells. It does not quantify the number of antibody molecules released per cell.
- Article results and figures · Statistical analysis, cell-mediated immunity results and Figure 3A

**Higher** · [CD4 cells meeting the antigen-specific activation criterion](EVIDENCE.md#booster-memory-t)

Geometric mean frequencies were 3 times baseline at day 7 and 5 times baseline at day 30. Baseline geometric mean was below the assay’s quantification limit. No interval for the fold changes is given.

- Adults aged 40 to 60 vaccinated against hepatitis B about two to three decades earlier · Peripheral blood
- 70 at baseline, 63 on day 7 and 65 on day 30. The denominator within a sample was one million CD4 cells. · Days 7 and 30
- This exploratory endpoint required at least two activation markers. That definition alone cannot identify a memory phenotype.
- Article results and figures · Statistical analysis, cell-mediated immunity results and Figure 3B

**Higher** · [Geometric mean antibody concentration against hepatitis B surface antigen](EVIDENCE.md#booster-serum)

Concentrations rose from 184.6 to 3840.0 and then 48,999.1 mIU/mL. 95% confidence intervals were 121.5–280.3, 2330.0–6328.6 and 33,572.7–71,513.7 mIU/mL.

- Adults aged 40 to 60 vaccinated against hepatitis B about two to three decades earlier · Serum
- 101 participants in the protocol immunogenicity cohort at each time point, from 103 vaccinated in the report · Before vaccination and days 7 and 30
- The serum series is larger than either cellular series. It cannot identify whether a particular B-cell or T-cell response caused the rise.
- Article results and figures · Table 2, all participants, antibody concentration column

- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · A cellular secretion assay and a serum measurement both registered a recall response. Their denominators differed. [booster-memory-b](EVIDENCE.md#booster-memory-b) · [booster-serum](EVIDENCE.md#booster-serum)
- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The antigen-specific fraction rose among IgG-producing memory cells. This is a cellular measurement of recall. [booster-memory-b](EVIDENCE.md#booster-memory-b)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · The B-cell assay detected secretion. It did not identify how much circulating antibody those cells produced. [booster-memory-b](EVIDENCE.md#booster-memory-b)
- **Response measured** · [Antigen recall · includes · T-cell recall](index.html#network/fn.recall-antigen~fn.recall-t) · T cells were tested using a separate functional definition. A fold change cannot be compared directly with the B-cell fold change. [booster-memory-t](EVIDENCE.md#booster-memory-t)
- **Response measured** · [CD4 T cell · can participate · T-cell recall](index.html#network/cell.cd4~fn.recall-t) · The CD4 activation criterion required multiple markers in the same cell. [booster-memory-t](EVIDENCE.md#booster-memory-t)
- **Related readout** · [Memory T cell · supports · T-cell recall](index.html#network/cell.memory-t~fn.recall-t) · Recall after prior vaccination supports an interpretation involving memory. This panel counted responding CD4 cells without directly marking all memory subsets. [booster-memory-t](EVIDENCE.md#booster-memory-t)

Related questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="toxoid-recall"></a>
### Two antibody measurements at the same booster visit

[Open on the network](index.html#network/experiment/toxoid-recall) · People · Over time · Before and after

**Condition** · Four weeks after a combined booster

**Reference** · Immediately before the second study vaccination

[Weinberger 2013](SOURCES.md#24349407) · [PMID 24349407](https://pubmed.ncbi.nlm.nih.gov/24349407/) · [DOI](https://doi.org/10.1371/journal.pone.0082967) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3859625/)

> Catalog note · The registration concerns the second vaccination. This report analyzes older returning participants, including 87 at the second baseline. The thresholds apply to measured sera at each visit.

**Higher** · [Antibody to tetanus after the second study vaccination](EVIDENCE.md#toxoid-tetanus)

Geometric mean concentration rose from 1.229 to 7.518 IU/mL. 85 of 85 samples met the study threshold after the dose, compared with 78 of 87 before. 95% confidence intervals were 0.871–1.735 and 6.236–9.065 IU/mL respectively.

- Older adults returning for a second study vaccination five years after the first · Serum
- 87 pre-vaccination and 85 four-week samples in Figure 2A · Baseline and four weeks after the second vaccination
- The reported threshold was 0.1 IU/mL. Samples at the two visits have different denominators. This is a serological criterion without a measured clinical endpoint.
- Article results and figures · Figure 2A, second vaccination, counts and geometric mean concentrations

**Higher** · [Antibody to diphtheria after the second study vaccination](EVIDENCE.md#toxoid-diphtheria)

Geometric mean concentration rose from 0.108 to 0.610 IU/mL. 80 of 85 samples met the study threshold after the dose, compared with 48 of 87 before. 95% confidence intervals were 0.081–0.146 and 0.453–0.821 IU/mL respectively.

- Older adults returning for a second study vaccination five years after the first · Serum
- 87 pre-vaccination and 85 four-week samples in Figure 2B · Baseline and four weeks after the second vaccination
- The reported threshold was 0.1 IU/mL. Samples at the two visits have different denominators. This is a serological criterion without a measured clinical endpoint.
- Article results and figures · Figure 2B, second vaccination, counts and geometric mean concentrations

- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · Both antigen-specific antibody concentrations rose. The number of samples meeting the paper’s threshold differed between antigens. [toxoid-tetanus](EVIDENCE.md#toxoid-tetanus) · [toxoid-diphtheria](EVIDENCE.md#toxoid-diphtheria)
- **Related readout** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The antibody panels cannot count memory B cells. [toxoid-tetanus](EVIDENCE.md#toxoid-tetanus) · [toxoid-diphtheria](EVIDENCE.md#toxoid-diphtheria)
- **Related readout** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · The concentration in serum reflects secretion and loss. A change does not specify which cells produced it. [toxoid-tetanus](EVIDENCE.md#toxoid-tetanus) · [toxoid-diphtheria](EVIDENCE.md#toxoid-diphtheria)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="tdap-cells"></a>
### Which cells appear in blood after a booster?

[Open on the network](index.html#network/experiment/tdap-cells) · People · Over time · Repeated sampling

**Condition** · Early post-booster visits

**Reference** · Pre-booster blood in the same five adults

[Esser 2026](SOURCES.md#42042773) · [PMID 42042773](https://pubmed.ncbi.nlm.nih.gov/42042773/) · [DOI](https://doi.org/10.3390/vaccines14040297) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13120655/)

> Catalog note · The study description supplies the registration and location. The public register entry could not be independently verified. Only the five adults sampled in 2022 are counted. The comparison is descriptive and includes several cell subsets and visits.

**Higher** · [Memory B cells binding a tetanus toxoid fragment](EVIDENCE.md#tdap-bcells)

The number of binding memory B cells increased at day 7 and returned to baseline levels by day 21. P = .043 for the day 7 comparison. Several visits and subsets were examined.

- Five adults aged 31 to 57 in a Tdap booster study · Peripheral blood
- Five adults. The repeated visits are from the same small cohort. · Days 7, 14, 21 and 90
- Returning to a baseline blood count does not establish loss of memory. Cell movement can change a circulating count.
- Article results and figures · Results 3.4 and Figure 4B

**Higher** · [Plasma cells binding a tetanus toxoid fragment](EVIDENCE.md#tdap-plasma)

Undetectable at baseline, the median was 1.33 cells/µL at day 7 and 0.06 cells/µL at day 14. The authors describe a return to baseline by day 21. Interquartile ranges were 0.66–5.59 and 0.04–0.10 cells/µL respectively. The comparisons with baseline had P = .043 and .042.

- Five adults aged 31 to 57 in a Tdap booster study · Peripheral blood
- Five adults in the serial booster study · Baseline and days 7, 14 and 21
- The authors used a circulating plasma cell phenotype and antigen binding. They did not establish secretion per cell or subsequent entry into marrow.
- Article results and figures · Results 3.3 and Figure 3C

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · A tetanus-binding memory population increased transiently after a familiar antigen was given again. [tdap-bcells](EVIDENCE.md#tdap-bcells)
- **Response measured** · [B-cell recall · can recruit · Antibody-secreting cell](index.html#network/fn.recall-b~cell.asc) · The authors counted a circulating antigen-binding plasma cell phenotype. The count is not a functional secretion rate. [tdap-plasma](EVIDENCE.md#tdap-plasma)
- **Related readout** · [Memory B cell · can support · Persistence](index.html#network/cell.memory-b~fn.persist) · A circulating population returning to baseline says little about persistence elsewhere. [tdap-bcells](EVIDENCE.md#tdap-bcells)
- **Related readout** · [CD27 · marks a subset · Memory B cell](index.html#network/mol.cd27~cell.memory-b) · The plasma cell panel also used CD27. This illustrates why the marker alone cannot specify a memory cell. [tdap-plasma](EVIDENCE.md#tdap-plasma)

Related questions · [Persistence in blood](ATLAS.md#b-cell-memory)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="memory-ligands"></a>
### Memory B cells can display costimulatory ligands

[Open on the network](index.html#network/experiment/memory-ligands) · Cell assays · Controlled · Parallel conditions

**Condition** · CD40 ligand and IL-21 together

**Reference** · Medium alone

[Lee 2022](SOURCES.md#35980826) · [PMID 35980826](https://pubmed.ncbi.nlm.nih.gov/35980826/) · [DOI](https://doi.org/10.1111/acel.13692) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9470890/)

> Catalog note · Only the human B-cell experiments contribute here. The age comparison is observational within a stimulation study. The article also reports animal work.

**Higher** · [CD80 and CD86 on stimulated memory B cells](EVIDENCE.md#memory-ligands)

The investigators reported increases in CD80, CD86 and HLA-DR after stimulation in both age groups. The panels show standard deviations. Comparisons between age groups used an unpaired test.

- Peripheral blood B cells from younger adults aged 20 to 34 and older adults aged 68 to 76 · Human memory B-cell cultures
- Figure 3 represents three independent repeat experiments. The caption identifies individual donor points without an exact common donor count. · 48 hours
- The intervention changed two signals together. Surface expression does not demonstrate engagement of a receptor on a T cell.
- Article results and figures · Results, costimulatory molecules and Figure 3a–c

- **Response measured** · [Memory B cell · can display · CD80](index.html#network/cell.memory-b~mol.cd80) · The investigators measured expression on memory B cells. They did not measure how strongly those cells stimulated T cells. [memory-ligands](EVIDENCE.md#memory-ligands)
- **Related readout** · [CD86 · binds · CD28](index.html#network/mol.cd86~mol.cd28) · A CD86 increase is one side of a possible interaction. The assay did not measure CD28 binding. [memory-ligands](EVIDENCE.md#memory-ligands)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="memory-age"></a>
### Secretory capacity under the same stimulation

[Open on the network](index.html#network/experiment/memory-age) · Cell assays · Group comparison · Donor groups

**Condition** · Memory B cells from older adults

**Reference** · Memory B cells from younger adults

[Lee 2022](SOURCES.md#35980826) · [PMID 35980826](https://pubmed.ncbi.nlm.nih.gov/35980826/) · [DOI](https://doi.org/10.1111/acel.13692) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9470890/)

> Catalog note · Only the human B-cell experiments contribute here. The age comparison is observational within a stimulation study. The article also reports animal work.

**No clear difference** · [Antibody amount relative to the number of secreting cells](EVIDENCE.md#memory-age)

The authors found no clear age difference in the estimated antibody-secreting capacity of stimulated memory-cell cultures. Figure 2c reports means with standard deviations and unpaired Mann–Whitney comparisons. The study does not establish equivalence.

- Peripheral blood B cells from younger adults aged 20 to 34 and older adults aged 68 to 76 · Human memory B-cell cultures
- Three independent repeat experiments represented in Figure 2. Donor numbers can differ by visit. · Days 6, 10 and 14
- Age was a donor characteristic. Normalization relied on a phenotype-based count. The comparison does not represent an older person’s vaccine response.
- Article results and figures · Results, antibody-secreting capacity and Figure 2a and c

- **Response measured** · [Memory B cell · can yield · Antibody-secreting cell](index.html#network/cell.memory-b~cell.asc) · Both groups yielded antibody-secreting cells. The comparison of capacity was across age groups after a common stimulus. [memory-age](EVIDENCE.md#memory-age)
- **Response measured** · [Antibody-secreting cell · produces antibody · Antibody secretion](index.html#network/cell.asc~fn.secrete) · The study divided antibody amount by the number of cells meeting its secretion-associated phenotype. [memory-age](EVIDENCE.md#memory-age)

Related questions · [Persistence in blood](ATLAS.md#b-cell-memory)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="worker-recall"></a>
### Memory-cell recall and serum binding after vaccination

[Open on the network](index.html#network/experiment/worker-recall) · People · Over time · Before and after

**Condition** · Day 14 after vaccination

**Reference** · Pre-vaccine samples in the observational cohort

[Byrne 2024](SOURCES.md#39355249) · [PMID 39355249](https://pubmed.ncbi.nlm.nih.gov/39355249/) · [DOI](https://doi.org/10.3389/fimmu.2024.1445653) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11442242/)

> Catalog note · Results and Table 1 give 47 reports of infection among 132 participants. Figure 1 gives 45. The text and Figure 1 describe a 76-person B-cell analysis, in agreement with the initial risk sets in Figure 6. Table 1 instead labels its subgroups 32 and 46. These discrepancies remain unresolved.

> Checked against · [Primary PDF, pages 4 and 9 for participant counts](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2024.1445653/pdf)

**Higher** · [Share of recalled IgG-secreting cells recognizing the receptor-binding domain (RBD)](EVIDENCE.md#aiid-rbd)

The median share rose from 0.95% to 7.86%. Interquartile ranges 0.26–2.26% and 3.83–13.55%. No paired change interval extracted.

- Irish health care workers receiving a third COVID-19 vaccine dose in November 2021 · Blood
- 76 in the cellular study according to the text and Figures 1 and 6. The subgroup headings in Table 1 instead sum to 78. · Day 0 and day 14
- The denominator is all IgG-secreting cells in the memory assay. A percentage alone cannot determine the change in absolute numbers of antigen-specific cells.
- Article and tables · Results on B-cell responses and Figure 3A

**Higher** · [Binding IgG against the receptor-binding domain (RBD)](EVIDENCE.md#aiid-antibody)

Median anti-RBD antibody rose from 211 to 8,162 BAU/mL. Interquartile ranges 103–414 and 4,581–11,914 BAU/mL. P &lt; .0001.

- Irish health care workers receiving a third COVID-19 vaccine dose in November 2021 · Blood
- 132 health care workers with antibody measurements. · Day 0 and day 14
- A rise in circulating antibody after vaccination does not identify which participants reported infection.
- Article and tables · Results on circulating antibody and Figure 2A

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The cellular substudy measured antigen-specific secretion as a share of all recalled IgG secretion. [aiid-rbd](EVIDENCE.md#aiid-rbd)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · The fraction rose without giving the absolute number of cells. [aiid-rbd](EVIDENCE.md#aiid-rbd)
- **Response measured** · [Antibody · mediates · Antigen binding](index.html#network/mol.antibody~fn.bind) · The serum measurement involved more participants. The two group changes need not coincide within each person. [aiid-antibody](EVIDENCE.md#aiid-antibody)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)


<a id="f11"></a>
## F11 · Regulation

<a id="regulator-division"></a>
### Can a selected CD4 population restrain division?

[Open on the network](index.html#network/experiment/regulator-division) · Cell assays · Controlled · Parallel conditions

**Condition** · Addition of the CD25-positive CD4 fraction

**Reference** · Responders alone under the same stimulation

[Dieckmann 2001](SOURCES.md#11390437) · [PMID 11390437](https://pubmed.ncbi.nlm.nih.gov/11390437/) · [DOI](https://doi.org/10.1084/jem.193.11.1303) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2193384/)

> Catalog note · The 2001 study selected a CD25-positive fraction of CD4 cells. This functional evidence predates current regulatory T-cell marker panels. The paper labels the plotted examples as representative experiments.

**Lower** · [Proliferation of responding CD4 cells](EVIDENCE.md#regulator-division)

The selected population suppressed proliferation. The reported response approached background in the equal-cell comparison. The authors describe significant suppression. A pooled donor-level contrast is unavailable.

- CD4 cells and a CD25-positive fraction from human donors · Human T-cell cultures
- Figure 3A shows one of five independent experiments · Day 5
- The selected population was defined by CD4 and CD25. Other activated cells can express these markers.
- Article results and figures · Results, coculture comparison and Figure 3A

- **Input varied** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · The selected population was added and suppression tested. CD25 defines an enriched fraction with imperfect specificity. [regulator-division](EVIDENCE.md#regulator-division)
- **Input varied** · [Regulatory T cell · can limit division · Clonal expansion](index.html#network/cell.treg~fn.expand) · The direct readout was proliferation of responders during coculture. [regulator-division](EVIDENCE.md#regulator-division)
- **Response measured** · [Immune restraint · supports · Inflammation control](index.html#network/fn.regulatory~fn.limit-activation) · Proliferation is one component of activation. Other outputs may differ. [regulator-division](EVIDENCE.md#regulator-division)
- **Related readout** · [CD25 · helps identify · Regulatory T cell](index.html#network/mol.il2ra~cell.treg) · The marker helped select cells. The functional effect was measured separately. [regulator-division](EVIDENCE.md#regulator-division)

Related questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Back to Regulation](#f11) · [All experiments](EXPERIMENTS.md)

<a id="regulator-contact"></a>
### Separating regulatory cells from the responders

[Open on the network](index.html#network/experiment/regulator-contact) · Cell assays · Controlled · Parallel conditions

**Condition** · A permeable divider between populations

**Reference** · Direct coculture

[Dieckmann 2001](SOURCES.md#11390437) · [PMID 11390437](https://pubmed.ncbi.nlm.nih.gov/11390437/) · [DOI](https://doi.org/10.1084/jem.193.11.1303) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2193384/)

> Catalog note · The 2001 study selected a CD25-positive fraction of CD4 cells. This functional evidence predates current regulatory T-cell marker panels. The paper labels the plotted examples as representative experiments.

**Lower** · [Suppression with the two populations separated](EVIDENCE.md#regulator-separation)

Suppression was nearly lost when the cells were separated. The direct coculture had strongly reduced proliferation. Representative experiment without a pooled interval across donors.

- CD4 cells and a CD25-positive fraction from human donors · Human T-cell cultures
- Figure 3D shows one of four experiments · Day 5
- Changing proximity can alter contact and local concentrations together. No single molecular mediator was isolated.
- Article results and figures · Results, separation of cell populations and Figure 3D

- **Response measured** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · The lower value refers to suppression. Responder proliferation recovered when the cells were separated. [regulator-separation](EVIDENCE.md#regulator-separation)
- **Response measured** · [Immune restraint · supports · Inflammation control](index.html#network/fn.regulatory~fn.limit-activation) · The separation test asks whether restraint persists when the populations no longer share a surface. [regulator-separation](EVIDENCE.md#regulator-separation)

Related questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

[Back to Regulation](#f11) · [All experiments](EXPERIMENTS.md)

<a id="il2-blood"></a>
### A change within a subset can be missed in the parent population

[Open on the network](index.html#network/experiment/il2-blood) · People · Over time · Within a trial arm

**Condition** · During IL-2 treatment in the randomized trial

**Reference** · Baseline in the IL-2 arm, with placebo shown separately

[He 2020](SOURCES.md#31537547) · [PMID 31537547](https://pubmed.ncbi.nlm.nih.gov/31537547/) · [DOI](https://doi.org/10.1136/annrheumdis-2019-215396) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6937406/)

> Catalog note · Figure 3 refers to the randomized study of 60 participants. The article also describes a second study as observational, while the register calls it interventional. No result from the second study enters this comparison. The trial missed its week 12 primary clinical endpoint.

**Higher** · [Regulatory T cells as a share of CD4 cells](EVIDENCE.md#il2-treg-share)

The authors report increases in the regulatory fraction during treatment. The proportion varied between visits. The text reports P &lt; .05 for expansion without a visit-specific between-group interval.

- Adults with active systemic lupus erythematosus in a placebo-controlled trial · Peripheral blood
- 60 randomized, 30 per group. The figure does not give the number contributing at each visit. · Treatment through week 12 and follow-up to week 24
- The percentage uses CD4 cells as the denominator. It does not measure suppressive capacity or clinical benefit.
- Article results and figures · Results, immunological analysis and Figure 3C

**Higher** · [Natural killer cell percentage in blood](EVIDENCE.md#il2-nk-share)

The reported NK percentage rose from 6.48% to 12.07% in the IL-2 arm. No similar change was described in the placebo arm. P &lt; .01 for the reported increase. The two values describe the intervention arm, without a placebo-adjusted interval.

- Adults with active systemic lupus erythematosus in a placebo-controlled trial · Peripheral blood
- 60 randomized, 30 per group. The figure does not give the number contributing at each visit. · Baseline to week 10
- The report gives a percentage. An increased fraction does not establish a change in absolute count or activity.
- Article results and figures · Results, immunological analysis and Figure 3D

**No clear difference** · [Total CD4 percentage in blood](EVIDENCE.md#il2-total-cd4)

The authors describe no clear change in the total CD4 percentage. Figure 3A gives serial percentages without an equivalence analysis.

- Adults with active systemic lupus erythematosus in a placebo-controlled trial · Peripheral blood
- 60 randomized, 30 per group. The figure does not give the number contributing at each visit. · Serial assessments through week 24
- Stability of this percentage cannot establish stability of the regulatory fraction within CD4 cells.
- Article results and figures · Results, immunological analysis and Figure 3A

- **Response measured** · [IL-2 · subset comparison · CD4 T cell](index.html#network/mol.il2~cell.cd4) · The total CD4 percentage showed no clear change over time. The regulatory subset has a different denominator. This comparison uses the treated arm. [il2-total-cd4](EVIDENCE.md#il2-total-cd4)
- **Input varied** · [IL-2 · supports · Regulatory T cell](index.html#network/mol.il2~cell.treg) · The trial assigned IL-2. The highlighted estimates concern change over time in the treatment arm. The study measured frequencies. [il2-treg-share](EVIDENCE.md#il2-treg-share)
- **Input varied** · [IL-2 · can shift frequency · NK cell](index.html#network/mol.il2~cell.nk) · The two reported values come from the same treatment arm. They are not the two randomized group means. [il2-nk-share](EVIDENCE.md#il2-nk-share)
- **Related readout** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · No suppression assay is contained in this frequency measurement. [il2-treg-share](EVIDENCE.md#il2-treg-share)
- **Related readout** · [FOXP3 · programs · Regulatory T cell](index.html#network/mol.foxp3~cell.treg) · A CD4 subset was enumerated. The intervention did not vary FOXP3. [il2-treg-share](EVIDENCE.md#il2-treg-share)
- **Response measured** · [Regulatory T cell · often a subset · CD4 T cell](index.html#network/cell.treg~cell.cd4) · The study explicitly used the CD4 population as the denominator of the regulatory fraction. [il2-treg-share](EVIDENCE.md#il2-treg-share)

Related questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Back to Regulation](#f11) · [All experiments](EXPERIMENTS.md)

<a id="follicular-regulation"></a>
### Antibody output with follicular regulatory cells

[Open on the network](index.html#network/experiment/follicular-regulation) · Cell assays · Controlled · Parallel conditions

**Condition** · Follicular regulatory cells added to B cells and helper cells

**Reference** · B cells and helper cells without that addition

[Mahlobo 2022](SOURCES.md#35778692) · [PMID 35778692](https://pubmed.ncbi.nlm.nih.gov/35778692/) · [DOI](https://doi.org/10.1186/s12865-022-00508-1) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9250173/)

**Lower** · [IgG secretion by B cells receiving helper T-cell support](EVIDENCE.md#tfr-igg)

The addition of follicular regulatory cells lowered total IgG secretion in the human cell comparison. Descriptive result. No interval was extracted.

- People with and without HIV who provided lymph node tissue · Cells from lymph nodes
- 20 HIV-negative participants, 31 treated and 7 untreated people with HIV across the study. Assays used subsets. · At sampling and in cellular assays
- This measures the net response in a cell mixture. It cannot identify where regulation occurs in a patient.
- Article and tables · Figure 2A–B

- **Input varied** · [Follicular regulatory T cell · can limit output · Antibody secretion](index.html#network/cell.tfr~fn.secrete) · The intervention varied the regulatory population. The readout was total IgG in a human cell mixture. [tfr-igg](EVIDENCE.md#tfr-igg)
- **Input varied** · [Follicular regulatory T cell · mediates · Immune restraint](index.html#network/cell.tfr~fn.regulatory) · The cell mixture provides a net effect. The route through particular responding cells remains unresolved. [tfr-igg](EVIDENCE.md#tfr-igg)

[Back to Regulation](#f11) · [All experiments](EXPERIMENTS.md)

<a id="responder-origin"></a>
### Does suppression depend on the responder?

[Open on the network](index.html#network/experiment/responder-origin) · Cell assays · Controlled · Parallel conditions

**Condition** · Regulatory cells tested with the participant’s own responders

**Reference** · Regulatory cells tested with donor responders

[Bacchetta 2006](SOURCES.md#16741580) · [PMID 16741580](https://pubmed.ncbi.nlm.nih.gov/16741580/) · [DOI](https://doi.org/10.1172/jci25112) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1472239/) · [Reviewed copy](https://www.jci.org/articles/view/25112/files/pdf)

**Mixed** · [Regulation of effector T-cell proliferation](EVIDENCE.md#ipex-suppression)

Two siblings retained some suppression of donor responder cells. Neither suppressed their own responder cells. A third child showed no suppression with either source of responder cells. Descriptive result. No interval was extracted.

- Children with IPEX syndrome and healthy donors · Blood-derived T cells
- Four children with IPEX. Three contributed fresh-cell results in Figure 4, including one pair of siblings. · At immune assessment
- In the third child, the investigators tested both sources of responder cells under a single activation condition. The fourth child contributed to a separate cell-line analysis. Cell counts alone do not establish suppressive function.
- Article results and figures · Results, suppression by freshly isolated cells and Figure 4A–B

- **Response measured** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · The investigators changed the source of the responding cells. The two siblings and the third child had different patterns. [ipex-suppression](EVIDENCE.md#ipex-suppression)
- **Related readout** · [FOXP3 · programs · Regulatory T cell](index.html#network/mol.foxp3~cell.treg) · The cells came from children with IPEX. The investigators did not assign a change in FOXP3 to the cells. [ipex-suppression](EVIDENCE.md#ipex-suppression)

[Back to Regulation](#f11) · [All experiments](EXPERIMENTS.md)

<a id="regulatory-removal"></a>
### Removing a marker-defined population

[Open on the network](index.html#network/experiment/regulatory-removal) · Cell assays · Controlled · Parallel conditions

**Condition** · The broader CD25-positive fraction removed

**Reference** · The fraction present in the same immune response assay

[Weiss 2010](SOURCES.md#20498045) · [PMID 20498045](https://pubmed.ncbi.nlm.nih.gov/20498045/) · [DOI](https://doi.org/10.1073/pnas.1000027107) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2890853/)

> Catalog note · Thirty-one participants treated with interleukin-2 contributed to different analyses. The phenotyping and functional figures have separate sample sizes.

**Higher** · [Responder proliferation with and without the CD25-positive fraction](EVIDENCE.md#il2-functional)

The broader cell fraction suppressed proliferation in the reported functional comparisons. Removing this fraction increased the measured response. Descriptive result. No interval was extracted.

- People with HIV receiving antiretroviral therapy with or without additional interleukin-2 · Circulating CD4 cells
- The functional analysis involved samples from 13 treated participants. The individual panels used subsets. · Long-term treatment assessment
- The experiment assessed a mixture of phenotypes. It cannot attribute all suppression to the narrower naive-like population examined in another report.
- Article results and figures · Results, Figure 3C–D and functional comparison

- **Input varied** · [Regulatory T cell · can limit division · Clonal expansion](index.html#network/cell.treg~fn.expand) · The broader fraction was removed. A narrower regulatory population cannot be given sole credit for the observed effect. [il2-functional](EVIDENCE.md#il2-functional)
- **Related readout** · [CD25 · helps identify · Regulatory T cell](index.html#network/mol.il2ra~cell.treg) · CD25 identifies the cells removed in this assay. It does not specify a unique regulatory lineage. [il2-functional](EVIDENCE.md#il2-functional)

[Back to Regulation](#f11) · [All experiments](EXPERIMENTS.md)


<a id="f12"></a>
## F12 · Tissue repair

<a id="keratinocyte-contact"></a>
### Skin cell growth and movement in neighboring cultures

[Open on the network](index.html#network/experiment/keratinocyte-contact) · Cell assays · Controlled · Parallel conditions

**Condition** · Keratinocytes in direct contact with fibroblasts

**Reference** · A divider between cell types or keratinocytes alone

[Wang 2012](SOURCES.md#22911722) · [PMID 22911722](https://pubmed.ncbi.nlm.nih.gov/22911722/) · [DOI](https://doi.org/10.1371/journal.pone.0040951) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3401236/)

> Catalog note · This study used human skin cells. Figure 2A counts recovered cells and Figure 7 counts cells that moved. Neither assay measures recovery in a patient.

**Higher** · [Keratinocytes recovered from the culture](EVIDENCE.md#keratinocyte-count)

More keratinocytes were recovered when both cell types were in direct contact. The text reports P &lt; .05 and the legend marks P &lt; .01 for the displayed comparisons. Neither gives a confidence interval.

- Primary human keratinocytes and dermal fibroblasts · Human skin cells in culture
- Four cultures per condition in Figure 2A. The number of donors is unspecified. · Day 5
- Cell yield can change with both proliferation and survival. The advantage was time dependent.
- Article results and figures · Results, keratinocyte and fibroblast interactions and Figure 2A

**Higher** · [Number of keratinocytes moving beyond a starting area](EVIDENCE.md#keratinocyte-move)

More keratinocytes moved beyond the starting area in direct contact than in either comparison. P &lt; .01 versus each comparison in the Results. No interval is given.

- Primary human keratinocytes and dermal fibroblasts · Human skin cells in culture
- The caption does not give donor or independent replicate counts for Figure 7. · Five-day migration readout
- The movement assay separated migration from growth. It cannot establish the rate of wound closure in a person.
- Article results and figures · Results, migration comparison and Figure 7

- **Input varied** · [Fibroblast · can aid migration · Keratinocyte](index.html#network/cell.fibroblast~cell.keratinocyte) · Investigators changed contact with fibroblasts and counted cells that moved beyond the starting area. [keratinocyte-move](EVIDENCE.md#keratinocyte-move)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · Cell numbers and migration inform two aspects of repair. Neither is a measure of wound closure. [keratinocyte-count](EVIDENCE.md#keratinocyte-count) · [keratinocyte-move](EVIDENCE.md#keratinocyte-move)
- **Related readout** · [Keratinocyte · moves across gaps · Wound closure](index.html#network/cell.keratinocyte~fn.close) · Movement was measured on a culture surface, without an intact human wound. [keratinocyte-move](EVIDENCE.md#keratinocyte-move)

Related questions · [Wound repair](ATLAS.md#wound-repair)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="migration-hbegf"></a>
### Keratinocyte movement during HB-EGF neutralization

[Open on the network](index.html#network/experiment/migration-hbegf) · Cell assays · Controlled · Parallel conditions

**Condition** · HB-EGF neutralization in the coculture

**Reference** · The same two cell types without that antibody

[Wang 2012](SOURCES.md#22911722) · [PMID 22911722](https://pubmed.ncbi.nlm.nih.gov/22911722/) · [DOI](https://doi.org/10.1371/journal.pone.0040951) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3401236/)

> Catalog note · This study used human skin cells. Figure 2A counts recovered cells and Figure 7 counts cells that moved. Neither assay measures recovery in a patient.

**Lower** · [Keratinocyte movement during HB-EGF neutralization](EVIDENCE.md#migration-hbegf)

Fewer keratinocytes moved when the antibody against HB-EGF was present. P &lt; .01 in the text. Figure 7 provides no donor-level interval.

- Primary human keratinocytes and dermal fibroblasts · Human skin cells in culture
- The paper does not state the number of independent donors for this panel. · Five-day migration readout
- Several comparisons share a reference. The result cannot isolate effects on each cell type or establish clinical benefit.
- Article results and figures · Results, final migration paragraph and Figure 7

- **Input varied** · [HB-EGF · can aid movement · Keratinocyte](index.html#network/mol.hbegf~cell.keratinocyte) · The investigators neutralized the signal and counted keratinocytes that moved. Several perturbations share a comparison culture. [migration-hbegf](EVIDENCE.md#migration-hbegf)
- **Related readout** · [Keratinocyte · moves across gaps · Wound closure](index.html#network/cell.keratinocyte~fn.close) · The response was a migration count. The investigators did not measure the time to closure of a wound. [migration-hbegf](EVIDENCE.md#migration-hbegf)

Related questions · [Wound repair](ATLAS.md#wound-repair)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="migration-tgfb1"></a>
### Keratinocyte movement during TGF-β1 neutralization

[Open on the network](index.html#network/experiment/migration-tgfb1) · Cell assays · Controlled · Parallel conditions

**Condition** · TGF-β1 neutralization in the coculture

**Reference** · The same two cell types without that antibody

[Wang 2012](SOURCES.md#22911722) · [PMID 22911722](https://pubmed.ncbi.nlm.nih.gov/22911722/) · [DOI](https://doi.org/10.1371/journal.pone.0040951) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3401236/)

> Catalog note · This study used human skin cells. Figure 2A counts recovered cells and Figure 7 counts cells that moved. Neither assay measures recovery in a patient.

**Lower** · [Keratinocyte movement during TGF-β1 neutralization](EVIDENCE.md#migration-tgfb1)

Fewer keratinocytes moved when the antibody against TGF-β1 was present. P &lt; .05 in the text. Figure 7 provides no donor-level interval.

- Primary human keratinocytes and dermal fibroblasts · Human skin cells in culture
- The paper does not state the number of independent donors for this panel. · Five-day migration readout
- Several comparisons share a reference. The result cannot isolate effects on each cell type or establish clinical benefit.
- Article results and figures · Results, final migration paragraph and Figure 7

- **Input varied** · [TGF-β1 · can aid movement · Keratinocyte](index.html#network/mol.tgfb1~cell.keratinocyte) · The investigators neutralized the signal and counted keratinocytes that moved. Several perturbations share a comparison culture. [migration-tgfb1](EVIDENCE.md#migration-tgfb1)
- **Related readout** · [Keratinocyte · moves across gaps · Wound closure](index.html#network/cell.keratinocyte~fn.close) · The response was a migration count. The investigators did not measure the time to closure of a wound. [migration-tgfb1](EVIDENCE.md#migration-tgfb1)

Related questions · [Wound repair](ATLAS.md#wound-repair)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="fibro-shared"></a>
### Signals from nearby marrow cells

[Open on the network](index.html#network/experiment/fibro-shared) · Cell assays · Controlled · Parallel conditions

**Condition** · Marrow cells sharing medium across a divider

**Reference** · Fibroblasts alone

[Menéndez-Menéndez 2017](SOURCES.md#29270201) · [PMID 29270201](https://pubmed.ncbi.nlm.nih.gov/29270201/) · [DOI](https://doi.org/10.1186/s11658-017-0055-z) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5735620/)

> Catalog note · The atlas uses the two comparisons in the study’s standard atmosphere. Each panel has its own sample count. Neither comparison measures wound closure in a person.

**Higher** · [Dermal fibroblasts recovered after three days](EVIDENCE.md#fibro-shared)

Mean fibroblast counts were 66,500 versus 36,600. Standard errors were 8000 and 4000 respectively. P &lt; .05.

- Human dermal fibroblasts exposed to products of human marrow mononuclear cells · Dermal cell culture
- Figure 3 gives n = 20. The caption does not specify this as a count of independent donors. · Day 3
- The cells did not touch marrow cells. A difference in recovered cells cannot determine how quickly intact tissue would heal.
- Article results and figures · Results, human dermal fibroblasts and Figure 3, standard atmosphere

- **Input varied** · [Bone marrow · cells supply cues · Fibroblast](index.html#network/site.marrow~cell.fibroblast) · The comparison exposed human fibroblasts to soluble products of a mixed marrow population. The responsible molecule was not isolated. [fibro-shared](EVIDENCE.md#fibro-shared)
- **Related readout** · [Fibroblast · supports · Tissue replacement](index.html#network/cell.fibroblast~fn.replace-loss) · An increase in cultured fibroblasts cannot measure replacement of damaged tissue. [fibro-shared](EVIDENCE.md#fibro-shared)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="fibro-fluid"></a>
### Signals in transferred culture fluid

[Open on the network](index.html#network/experiment/fibro-fluid) · Cell assays · Controlled · Parallel conditions

**Condition** · Medium previously in contact with marrow cells

**Reference** · Control medium

[Menéndez-Menéndez 2017](SOURCES.md#29270201) · [PMID 29270201](https://pubmed.ncbi.nlm.nih.gov/29270201/) · [DOI](https://doi.org/10.1186/s11658-017-0055-z) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5735620/)

> Catalog note · The atlas uses the two comparisons in the study’s standard atmosphere. Each panel has its own sample count. Neither comparison measures wound closure in a person.

**Higher** · [Dermal fibroblasts recovered after three days](EVIDENCE.md#fibro-fluid)

Mean fibroblast counts were 56,500 versus 34,300. Standard errors were 6200 and 5400 respectively. P &lt; .05.

- Human dermal fibroblasts exposed to products of human marrow mononuclear cells · Dermal cell culture
- Figure 4 gives n = 19. The caption does not specify this as a count of independent donors. · Day 3
- The cells did not touch marrow cells. A difference in recovered cells cannot determine how quickly intact tissue would heal.
- Article results and figures · Results, human dermal fibroblasts and Figure 4, standard atmosphere

- **Input varied** · [Bone marrow · cells supply cues · Fibroblast](index.html#network/site.marrow~cell.fibroblast) · The comparison exposed human fibroblasts to soluble products of a mixed marrow population. The responsible molecule was not isolated. [fibro-fluid](EVIDENCE.md#fibro-fluid)
- **Related readout** · [Fibroblast · supports · Tissue replacement](index.html#network/cell.fibroblast~fn.replace-loss) · An increase in cultured fibroblasts cannot measure replacement of damaged tissue. [fibro-fluid](EVIDENCE.md#fibro-fluid)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="uptake-state"></a>
### What changes inside a macrophage after uptake?

[Open on the network](index.html#network/experiment/uptake-state) · Cell assays · Group comparison · Cell subsets

**Condition** · Macrophages containing material from dying neutrophils

**Reference** · Macrophages without evidence of uptake

[Maraux 2025](SOURCES.md#40877234) · [PMID 40877234](https://pubmed.ncbi.nlm.nih.gov/40877234/) · [DOI](https://doi.org/10.1038/s41419-025-07909-1) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12394407/)

> Catalog note · Only the human macrophage observations are included. Several possible sources of humanin-like signal are described in the paper. Separate animal experiments cannot establish the effect of this peptide on human recovery.

**Higher** · [Abundance of the MT-RNR2 transcript](EVIDENCE.md#uptake-rna)

The investigators detected more MT-RNR2 RNA in macrophages with evidence of uptake. Figure 3B reports the transcript comparison and the legend marks P &lt; .05. The text provides no interval.

- Human monocyte-derived macrophages with a pro-inflammatory phenotype · Human macrophages after exposure to dying neutrophils
- The transcript panel reports n = 4. Distinct donor count is unspecified. · During the 24-hour human uptake series
- The RNA has multiple possible products. Greater transcript abundance cannot identify which peptide was made.
- Article results and figures · Results, humanin in human macrophages and Figure 3B

**Higher** · [Humanin-associated protein signal in macrophages](EVIDENCE.md#uptake-peptide)

Microscopy and immunoblotting both supported an increase in humanin-associated protein signal. The text gives no pooled magnitude or independent donor interval for these methods.

- Human monocyte-derived macrophages with a pro-inflammatory phenotype · Human macrophages after exposure to dying neutrophils
- The microscopy and protein panels each report n = 3. The panels need not have independent donors. · During the 24-hour human uptake series
- The human comparison groups cells by observed uptake. The results cannot establish that humanin caused resolution in a person.
- Article results and figures · Results, humanin in human macrophages and Figure 3C–D

- **Response measured** · [Efferocytosis · linked to a rise · Humanin](index.html#network/fn.efferocytosis~mol.humanin) · The subsets were defined by observed uptake. A prior difference between the cells could contribute to the pattern. [uptake-rna](EVIDENCE.md#uptake-rna) · [uptake-peptide](EVIDENCE.md#uptake-peptide)
- **Response measured** · [Macrophage · can express · Humanin](index.html#network/cell.macrophage~mol.humanin) · The protein signal was measured in a human macrophage preparation. The molecular origin remains uncertain. [uptake-peptide](EVIDENCE.md#uptake-peptide)
- **Related readout** · [Efferocytosis · supports · Resolution](index.html#network/fn.efferocytosis~fn.resolve-inflammation) · The endpoints are molecular. The human experiment did not measure time to resolution. [uptake-rna](EVIDENCE.md#uptake-rna) · [uptake-peptide](EVIDENCE.md#uptake-peptide)

Related questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="skin-acidity"></a>
### Surface conditions and the return of barrier function

[Open on the network](index.html#network/experiment/skin-acidity) · People · Controlled · Paired site controls

**Condition** · Acidified forearm sites

**Reference** · Vehicle or neutralized comparison sites

[Gunathilake 2009](SOURCES.md#19177137) · [PMID 19177137](https://pubmed.ncbi.nlm.nih.gov/19177137/) · [DOI](https://doi.org/10.1038/jid.2008.442) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2695842/)

> Catalog note · The text and Figure 7d report different times for the barrier measurements. This record preserves the agreement on direction and records the timing discrepancy. It does not compare people by pigmentation.

**Faster** · [Recovery of water retention after superficial barrier disruption](EVIDENCE.md#skin-acidity)

The authors describe faster recovery by water loss measurements with either acidifying preparation. Significant in the report. No common numerical estimate was extracted across preparations and times.

- Sixteen volunteers in a human forearm comparison · Forearm skin
- 16 volunteers in the surface comparison · Early recovery. The Results report 1, 6 and 24 hours, while the Figure 7d legend lists 0, 3, 24 and 48 hours.
- The source gives conflicting times, so no precise onset is assigned. A change in water loss does not measure closure of a deeper wound.
- Article results and figures · Results, surface acidification and Figure 7d

- **Response measured** · [Epidermis · provides · Skin barrier](index.html#network/site.epidermis~fn.maintain-skin-barrier) · The functional measurement was recovery of water retention at a disrupted site. The text and caption disagree on the timing. [skin-acidity](EVIDENCE.md#skin-acidity)
- **Related readout** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · The study tested barrier function after superficial disruption. The closure of an open wound was not timed. [skin-acidity](EVIDENCE.md#skin-acidity)

Related questions · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="skin-environment"></a>
### A randomized test of early barrier recovery

[Open on the network](index.html#network/experiment/skin-environment) · People · Controlled · Randomized groups

**Condition** · Three sensory environments during recovery

**Reference** · A common comparison period with magazines

[Law 2020](SOURCES.md#32555211) · [PMID 32555211](https://pubmed.ncbi.nlm.nih.gov/32555211/) · [DOI](https://doi.org/10.1038/s41598-020-66687-2) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7299948/)

> Catalog note · The environmental comparison concerns short-term barrier function following superficial disruption. The arm-specific numbers used in the analysis differ from the randomized allocation.

**No clear difference** · [Percent recovery of water retention under different conditions](EVIDENCE.md#skin-environment)

The adjusted differences were 1.24, 1.78 and 2.70 percentage points for the comfort, audio and interactive comparisons. No clear group difference was detected. 95% intervals were −5.94 to 8.42, −5.42 to 8.97 and −4.30 to 9.70 points. The overall added group term had P = .895.

- Adult volunteers in a study of early skin barrier recovery · Forearm skin
- 120 randomized, 30 per arm. The analysis retained 27 controls, 26 in the comfort group, 27 in the audio group and 29 in the interactive group. · 30-minute recovery period
- The analysis excluded unreliable measurements and used a short recovery window. The intervals allow effects in both directions.
- Article results and figures · Methods, water loss analysis, Results, skin barrier recovery and Table 3

- **Response measured** · [Epidermis · provides · Skin barrier](index.html#network/site.epidermis~fn.maintain-skin-barrier) · The study used water loss as an epidermal function measurement. The intervention varied the environment during recovery. [skin-environment](EVIDENCE.md#skin-environment)
- **Related readout** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · This short assay did not measure re-epithelialization or deeper wound repair. [skin-environment](EVIDENCE.md#skin-environment)

Related questions · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="skin-return"></a>
### Does a covered wound already have a normal barrier?

[Open on the network](index.html#network/experiment/skin-return) · People · Over time · Repeated sampling

**Condition** · Repeated assessments after a standardized skin injury

**Reference** · The person’s pre-injury measurements

[Kottner 2013](SOURCES.md#23924838) · [PMID 23924838](https://pubmed.ncbi.nlm.nih.gov/23924838/) · [DOI](https://doi.org/10.12968/jowc.2013.22.8.395)

> Catalog note · Wallblom cites Kottner for the sequence of epithelial closure followed by barrier recovery. The thesis distinguishes this published observation from measurements in its own study. The visit times and the late mechanical findings still come from Kottner’s abstract.

> Checked against · [Wallblom, doctoral thesis, p. 48, last paragraph and reference 73 on PDF p. 93](https://lucris.lub.lu.se/ws/portalfiles/portal/264074265/Avhandling_Karl_Wallblom_LUCRIS.pdf#page=50)

**Mixed** · [Time course of epithelial cover, water loss and tissue mechanics](EVIDENCE.md#epidermal-recovery)

Epidermal coverage was nearly complete at eight days. Barrier recovery took about three weeks. Elastic and viscoelastic deformation and recovery had not returned to baseline at day 60. Approximate times without intervals in the abstract.

- 32 healthy volunteers, mean age 28.6 years · Forearm skin
- 32 participants, late visit counts unavailable in the abstract · 60 days
- Visible cover returned before barrier function. The assessments use different units, and a covered area can still differ from baseline on a mechanical test. Infection was not a study outcome.
- Abstract and doctoral thesis · Kottner abstract, Results, for the time points and mechanical properties. Wallblom, p. 48, reference 73, for the delay in barrier recovery after epithelial closure.

- **Response measured** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · The study compared the timing of coverage and water retention. Coverage returned first. The available reading is an abstract and a thesis. [epidermal-recovery](EVIDENCE.md#epidermal-recovery)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · The time course did not isolate fibroblast activity. [epidermal-recovery](EVIDENCE.md#epidermal-recovery)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="wound-sites"></a>
### Coverage of oral and skin wounds

[Open on the network](index.html#network/experiment/wound-sites) · People · Group comparison · Paired sites

**Condition** · The oral wound surface

**Reference** · The skin wound in the same volunteer

[Iglesias-Bartolome 2018](SOURCES.md#30045979) · [PMID 30045979](https://pubmed.ncbi.nlm.nih.gov/30045979/) · [DOI](https://doi.org/10.1126/scitranslmed.aap8798) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6598699/)

> [Source notice](https://clinicaltrials.gov/study/NCT01078467) · The human comparison describes 30 volunteers in three groups. The registered study lists 53 participants overall. Assay and visit counts differ. Only the human tissue comparisons are used.

**Higher** · [Histological coverage of the oral wound surface](EVIDENCE.md#wound-cover)

Oral epithelium already covered nearly all of the wound surface at day 3. The underlying stroma was still healing. Coverage appeared later in skin. Descriptive result. No interval was extracted.

- Healthy adults with paired oral and cutaneous wounds · Buccal mucosa and skin
- 30 volunteers in the human biopsy study, with separate follow-up sampling groups · Day 3, about 48 hours after the initial biopsy
- Surface contraction, epithelial coverage and repair of deeper tissue are distinct. The descriptive comparison does not establish a generalized rate for all mucosa.
- Article and tables · Figure 1C–E, paired human histology

- **Response measured** · [Epithelial cell · covers a wound · Wound closure](index.html#network/cell.epithelium~fn.close) · Histology compared epithelial coverage in oral and skin wounds from the same volunteers. The result concerns the surface at day three. [wound-cover](EVIDENCE.md#wound-cover)
- **Related readout** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · Histology described coverage. The barrier to water loss was not the outcome here. [wound-cover](EVIDENCE.md#wound-cover)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · The study did not independently vary the activity of fibroblasts. [wound-cover](EVIDENCE.md#wound-cover)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)

<a id="skin-uptake"></a>
### Attachment and internalization have different denominators

[Open on the network](index.html#network/experiment/skin-uptake) · Human samples · Group comparison · Donor groups

**Condition** · Phagocytes from older donors

**Reference** · Phagocytes from younger donors

[De Maeyer 2020](SOURCES.md#32251403) · [PMID 32251403](https://pubmed.ncbi.nlm.nih.gov/32251403/) · [DOI](https://doi.org/10.1038/s41590-020-0646-0) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7983074/)

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/32303726/) · The publisher corrected the spacing in an author’s name. The cited biological results are unchanged.

**Mixed** · [Phagocytes associated with dying neutrophils and the fraction completing uptake](EVIDENCE.md#skin-age-uptake)

About 60% of phagocytes from younger donors and 20% from older donors showed attachment or ingestion. Among associated cells, about 80% in each group showed internalization. Descriptive result. No interval was extracted.

- Healthy volunteers aged 18–40 and over 65 years · Skin-derived cells
- Phagocytes from the 24-hour experimental skin sample. The participant count differs by panel. · Ex vivo analysis of the 24-hour sample
- The 80% refers to the cells that already interacted with a target. The assay separates attachment from ingestion and cannot quantify clearance in the intact tissue.
- Article and tables · Figure 3C–G and accompanying results

- **Response measured** · [Phagocyte · can perform · Efferocytosis](index.html#network/cell.phagocyte~fn.efferocytosis) · The difference concerned association with dying neutrophils. Internalization among cells that had already associated was similar. [skin-age-uptake](EVIDENCE.md#skin-age-uptake)
- **Related readout** · [Efferocytosis · supports · Resolution](index.html#network/fn.efferocytosis~fn.resolve-inflammation) · The age contrast followed a common skin challenge. It cannot separate aging from all other differences between donors. [skin-age-uptake](EVIDENCE.md#skin-age-uptake)

[Back to Tissue repair](#f12) · [All experiments](EXPERIMENTS.md)
