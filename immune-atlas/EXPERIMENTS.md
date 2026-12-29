# IKHIS · Human experiments on the map

**Research draft · 2026-12-29 · v0.6.0**

[Overview](README.md) · [Experiments](EXPERIMENTS.md) · [Worked comparisons](SYNTHESIS.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Clinical outcomes](EVENTS.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · [Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Evidence review](VERIFICATION.md) · [Earlier records](INVENTORY.md) · [Six-question pilot](PILOT.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

**210 comparisons · 310 HOST results · 148 source records**

Each comparison specifies the condition and its reference. A single report can supply several measurements or comparisons. Multiple links to a measurement reuse that result. The counts do not measure independence or certainty.

Read higher and lower relative to the reference. Earlier and faster refer to timing. A mixed result varies by outcome, time or subgroup. A response can be present in both groups. An undetected response or a difference that is unclear does not establish equivalence.

**Controlled** includes parallel cell conditions, paired controls and assigned groups. Only the randomized label specifies random allocation. **Over time** uses an earlier measurement, including estimates within a single trial arm. **Group comparison** uses populations, cell subsets, sites or target systems. **Model reference** compares an observation to a calculated expectation.

## How each comparison relates to an arrow

- **Input varied** · The investigators varied the named input and recorded a relevant response.
- **Response measured** · The study measured the indicated response or feature. It may have varied a different input.
- **Related readout** · A neighboring measurement helps interpret the link. It does not test the stated relationship.

The chart marks 71 links with a varied input and 168 further links with a measured response. Another 71 have related measurements only. A link can have several roles across studies. An unmarked link can have background references or tagged results. See [coverage by family](COVERAGE.md#experiments) for articles, registry results, null results and marked links. Follow the [guided paths](#paths) to read two results side by side.

| Family | Comparisons | Controlled | HOST results |
|---|---:|---:|---:|
| [Cell renewal](#f01) | 15 | 10 | 19 |
| [Barriers](#f02) | 19 | 13 | 27 |
| [Sensing](#f03) | 17 | 13 | 29 |
| [Cell traffic](#f04) | 15 | 11 | 24 |
| [Antigen presentation](#f05) | 13 | 10 | 17 |
| [Clonal selection](#f06) | 21 | 10 | 27 |
| [Complement and clearance](#f07) | 14 | 10 | 21 |
| [Cellular control](#f08) | 12 | 9 | 18 |
| [Antibodies](#f09) | 15 | 11 | 27 |
| [Immune memory](#f10) | 19 | 10 | 25 |
| [Regulation and tolerance](#f11) | 18 | 15 | 24 |
| [Repair and recovery](#f12) | 19 | 16 | 31 |
| [Signal exchange](#f13) | 7 | 5 | 10 |
| [Systemic responses](#f14) | 6 | 4 | 11 |

<a id="paths"></a>
## 14 paths through the evidence

Across 42 distinct steps, controlled comparisons varied an input on 12 and measured a response on 23 more. A step shared by two paths counts once in these totals. Controls apply to individual comparisons. A path is a guide to reading the network and cannot establish a combined effect.

| Path | Steps with controls | Open two results | What to look for |
|---|---:|---|---|
| [F01 · Where neutrophils come from](index.html#network/path/F01) | 2 of 2 | [Which signal was added?](index.html#compare/pbsc-shape,tpo-shape?link=cell.myeloid-progenitor~cell.neutrophil&step=F01/2) | Both comparisons scored developing cells on day 14. G-CSF was the added signal in one and part of the background in the other. Different starting conditions make these distinct questions. |
| [F02 · How airways move mucus](index.html#network/path/F02) | 3 of 3 | [Does beat frequency tell us how fast mucus travels?](index.html#compare/bronchial-load-beat,bronchial-load-speed?link=site.cilia~fn.clear-surfaces&step=F02/3) | The cilia continued beating while transport slowed considerably. The same three bronchial cultures supplied both results. The physical load can affect movement even when the cilia still beat. |
| [F03 · How tissue damage can trigger inflammation](index.html#network/path/F03) | 3 of 4 | [Did the effect disappear at the later visit?](index.html#compare/arterial-3m-il6,arterial-12m-il6?link=mol.il1b~fn.trigger-inflammation&step=F03/3) | Both ratios favor lower IL-6. The earlier estimate includes 96 people and the later one only 27. The wider interval at twelve months does not establish that the response wore off. |
| [F04 · How cells reach inflamed tissue](index.html#network/path/F04) | 3 of 3 | [Which experiment tested ICAM-1 itself?](index.html#compare/flowless-transit,icam-passage?link=mol.icam1~fn.recruit-cells-into-tissue&step=F04/2) | One experiment changed TNF exposure and counted cells that crossed the lining. The other varied ICAM-1 blockade. A response to TNF alone cannot isolate the role of ICAM-1. |
| [F05 · From antigen to a T-cell response](index.html#network/path/F05) | 3 of 4 | [How many donors and how many fragments?](index.html#compare/birch-present,birch-range?link=fn.process~fn.display&step=F05/2) | A donor can contribute several lengths of the same peptide. Detection in a donor and the number of variants recovered measure different features of display. Neither counts newly primed T cells. |
| [F06 · How a B cell becomes a memory cell](index.html#network/path/F06) | 1 of 3 | [Did the largest clone expand?](index.html#compare/flu-clone-count,flu-largest?link=cell.b~fn.select-clones&step=F06/1) | In participant O3 the largest clone occupied 1.05% of the sample before vaccination. A related clone still led at day seven at 0.78%. It failed the test for expansion. Two other clones passed it. Neither measure identifies the antigen that selected a clone. |
| [F07 · How complement aids clearance](index.html#network/path/F07) | 4 of 4 | [Can the mix of cells change while the total stays similar?](index.html#compare/spleen-rhd-total,spleen-rhd-share?link=fn.coat~fn.engulf&step=F07/3) | The total number of cells showing uptake changed little, while monocytes made up a larger share. That share uses only cells with uptake as its denominator. |
| [F08 · How cytotoxic cells release granules](index.html#network/path/F08) | 2 of 3 | [Does released perforin explain target-cell damage?](index.html#compare/mart-perforin,mart-damage?link=mol.perforin~fn.kill-cell&step=F08/3) | One assay measured protein after 24 hours. A separate assay measured damage after four hours. Neither varied perforin itself, so both results provide context for this arrow. |
| [F09 · From antibody secretion to binding](index.html#network/path/F09) | 4 of 4 | [Does stronger antigen binding imply stronger neutralization?](index.html#compare/dhaka-milk,dhaka-milk-activity?link=fn.bind~fn.neutralize&step=F09/4) | At six months the milk antibody measurements differed between groups. The functional comparison was inconclusive. The binding assay had 57 samples and the activity assay had 56. |
| [F10 · How memory renews an antibody response](index.html#network/path/F10) | 3 of 3 | [Whose response is the reference?](index.html#compare/menc-crm-tt,menc-tt-control?link=cell.memory-b~fn.recall-b&step=F10/1) | The same 34 children primed with the tetanus toxoid carrier serve as the reference in one comparison and the study group in the other. Of these two contrasts, only the difference between the two carrier vaccines remained clear after adjustment for multiple comparisons. |
| [F11 · How regulatory T cells limit inflammation](index.html#network/path/F11) | 4 of 4 | [More regulatory cells or a larger share of CD4 cells?](index.html#compare/df-il2-share,df-il2-count?link=cell.treg~fn.regulatory&step=F11/2) | Two reports from the same 24-person trial describe a proportion and an absolute count. Neither measure alone establishes what those cells suppressed. |
| [F12 · How a wound regains its barrier](index.html#network/path/F12) | 2 of 2 | [Does more DNA synthesis mean faster wound closure?](index.html#compare/foot-division,foot-closure?link=cell.fibroblast~fn.close&step=F12/1) | The intact model showed more DNA synthesis with ulcer-derived support, while the wounded model showed less surface coverage. A single fibroblast strain represented each source. |
| [F13 · Who responds to interferon?](index.html#network/path/F13) | 1 of 2 | [Did every cell type respond in the same way?](index.html#compare/interferon-shared,interferon-restricted?link=mol.ifnb~fn.respond-to-type-i-interferon&step=F13/2) | One cluster of genes changed broadly. A different cluster responded in myeloid populations. These are two readings from the same eight donors, both downstream of the supplied signal. |
| [F14 · How inflammation changes iron availability](index.html#network/path/F14) | 1 of 2 | [Did the direction persist?](index.html#compare/lex-iron,lex-late?link=mol.hepcidin~fn.redistribute-iron&step=F14/2) | At nine hours the increase from baseline was greater with the hepcidin antagonist. At 24–48 hours the authors describe lower concentrations in that group. An early change and a later level answer different questions in the same trial. |

### Steps without a controlled input or response

A related measurement alone cannot test the step, even when it has a control. Other designs include measurements over time and comparisons between groups.

- [Urate · crystal signal · Inflammasome](index.html#network/mol.urate~mol.inflammasome) · Related measurement only
- [Peptide display · signals · T-cell priming](index.html#network/fn.display~fn.prime) · Related measurement only
- [B cell · undergoes · Clonal selection](index.html#network/cell.b~fn.select-clones) · Related measurement only
- [Clonal selection · can lead to · Differentiation](index.html#network/fn.select-clones~fn.differentiate) · Response measured in another design
- [Perforin · supports · Target cell killing](index.html#network/mol.perforin~fn.kill-cell) · Response measured in another design
- [Mediator release · can include · IFN-β](index.html#network/fn.release-mediators~mol.ifnb) · No mapped comparison
- [IL-6 · can induce · Hepcidin](index.html#network/mol.il6~mol.hepcidin) · Input varied in another design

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

- **Input varied** · [G-CSF · can affect supply · Neutrophil](index.html#network/mol.csf3~cell.neutrophil) · The trial varied growth factor treatment and counted neutrophils in blood. The result addresses circulating abundance. [P01-H2](EVIDENCE.md#p01-h2)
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

<a id="pbsc-maturation"></a>
### More cells, a dimmer marker and a change of shape

[Open on the network](index.html#network/experiment/pbsc-maturation) · Cell assays · Controlled · Parallel conditions

**Condition** · G-CSF added to the progenitor culture

**Reference** · The same background signals without added G-CSF

[Tura 2007](SOURCES.md#17971220) · [PMID 17971220](https://pubmed.ncbi.nlm.nih.gov/17971220/) · [DOI](https://doi.org/10.1186/1479-5876-5-53) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2174439/)

> Catalog note · The experiments used cells from mobilized peripheral blood collections. Figures 1 and 3 used different patients. The 200 cells scored per slide in Figure 4 are technical observations within patient samples.

**Higher** · [Fold increase in cells from the starting CD34-enriched population](EVIDENCE.md#pbsc-yield)

Cell yield increased with added G-CSF. The paper describes variable expansion across patients. No paired confidence interval was extracted.

- Patients contributing mobilized peripheral blood cells enriched for CD34 · Cultures derived from blood progenitors
- Five patients in the series shown in Figure 1d. A separate panel shows a representative preparation. · Day 14
- These were the progeny of an enriched population. The number retaining a stem cell function was not determined.
- Article results and figures · Results on expansion and Figure 1c–d

**Higher** · [Fraction with features of maturing neutrophils](EVIDENCE.md#pbsc-shape)

About 80% showed relatively mature features with G-CSF. There was no clear granulocyte morphology in the reference cultures. Descriptive microscopy. No interval accompanies the approximate percentage.

- Patients contributing mobilized peripheral blood cells enriched for CD34 · Cultures derived from blood progenitors
- Cells in the stained cultures. No independent patient count accompanies the approximate percentage in this paragraph. · Day 14
- The cells were at several stages of development. The starting CD34 fraction was mixed and individual lineages were not traced.
- Article results and figures · Results on morphology immediately before the assessment of function

**Lower** · [Surface CD34 intensity among intact CD45-positive cells](EVIDENCE.md#pbsc-cd34)

The main CD34 signal became dimmer and the bright population was no longer apparent. Displayed staining distributions without a donor-level interval.

- Patients contributing mobilized peripheral blood cells enriched for CD34 · Cultures derived from blood progenitors
- Intact CD45-positive cells. The figure does not specify a donor denominator for the profile. · Day 14
- Reduced CD34 staining does not prove that every cell became a neutrophil.
- Article results and figures · Figure 2a–c and Results on cell phenotype

- **Input varied** · [G-CSF · can change yield · Blood stem cells &amp; progenitors](index.html#network/mol.csf3~cell.hspc) · The investigators varied G-CSF and read out total cell expansion and a marker in progenitor-derived cultures. [pbsc-yield](EVIDENCE.md#pbsc-yield) · [pbsc-cd34](EVIDENCE.md#pbsc-cd34)
- **Input varied** · [G-CSF · can affect supply · Neutrophil](index.html#network/mol.csf3~cell.neutrophil) · The endpoint was neutrophil morphology in a culture, separate from changes in circulating counts. [pbsc-shape](EVIDENCE.md#pbsc-shape)
- **Response measured** · [Myeloid progenitor · matures into · Neutrophil](index.html#network/cell.myeloid-progenitor~cell.neutrophil) · Multiple morphological stages were observed in the progeny. An individual myeloid precursor was not followed into a mature cell. [pbsc-shape](EVIDENCE.md#pbsc-shape)
- **Related readout** · [Blood stem cells &amp; progenitors · give rise to · Myeloid progenitor](index.html#network/cell.hspc~cell.myeloid-progenitor) · Numbers and CD34 staining alone cannot identify which progenitor produced which cell. [pbsc-yield](EVIDENCE.md#pbsc-yield) · [pbsc-cd34](EVIDENCE.md#pbsc-cd34)
- **Related readout** · [Neutrophil · count reflects · Neutrophil supply](index.html#network/cell.neutrophil~fn.maintain-neutrophil-supply) · A culture had no circulating compartment in which to assess supply. [pbsc-shape](EVIDENCE.md#pbsc-shape)
- **Response measured** · [Blood stem cells &amp; progenitors · often expresses · CD34](index.html#network/cell.hspc~mol.cd34) · The fluorescence profile measured CD34 itself in a mixed culture. [pbsc-cd34](EVIDENCE.md#pbsc-cd34)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="tpo-maturation"></a>
### Cell yield and maturation can move differently

[Open on the network](index.html#network/experiment/tpo-maturation) · Cell assays · Controlled · Paired samples

**Condition** · Thrombopoietin added to the G-CSF culture

**Reference** · The same background without thrombopoietin

[Tura 2007](SOURCES.md#17971220) · [PMID 17971220](https://pubmed.ncbi.nlm.nih.gov/17971220/) · [DOI](https://doi.org/10.1186/1479-5876-5-53) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2174439/)

> Catalog note · The experiments used cells from mobilized peripheral blood collections. Figures 1 and 3 used different patients. The 200 cells scored per slide in Figure 4 are technical observations within patient samples.

**No clear difference** · [Expansion of the starting cell population](EVIDENCE.md#tpo-yield)

The addition gave similar or slightly lower cell yields. There was no clear difference in the paired analysis. Paired Wilcoxon P = 0.0625. No interval was reported.

- Patients contributing mobilized peripheral blood cells enriched for CD34 · Cultures derived from blood progenitors
- Five paired patient samples, distinct from those in Figure 1. · Day 14
- The new comparison changed thrombopoietin. G-CSF was common to both conditions.
- Article results and figures · Figure 3b and the Results paragraph on thrombopoietin

**Lower** · [Distribution of neutrophil maturation scores](EVIDENCE.md#tpo-shape)

The distribution shifted toward less mature neutrophil morphology with thrombopoietin. Figure 4 gives means and standard errors. No numerical paired interval was reported.

- Patients contributing mobilized peripheral blood cells enriched for CD34 · Cultures derived from blood progenitors
- Four patients contributed to the morphology analysis. The 200 cells scored on each slide were nested within samples. · Day 14
- The study scored morphology, with a separate category for other cell types. The scoring panel and the yield panel have different sample counts.
- Article results and figures · Figure 4 and accompanying description of cell morphology

- **Response measured** · [Myeloid progenitor · matures into · Neutrophil](index.html#network/cell.myeloid-progenitor~cell.neutrophil) · The study scored maturation in a population on the basis of cellular appearance. The comparator is a change in a second growth factor. [tpo-shape](EVIDENCE.md#tpo-shape)
- **Response measured** · [G-CSF · can change yield · Blood stem cells &amp; progenitors](index.html#network/mol.csf3~cell.hspc) · Progenitor culture output was measured in both conditions with G-CSF present. [tpo-yield](EVIDENCE.md#tpo-yield)
- **Related readout** · [G-CSF · can affect supply · Neutrophil](index.html#network/mol.csf3~cell.neutrophil) · G-CSF was shared by both conditions. The study did not vary its contribution here. [tpo-shape](EVIDENCE.md#tpo-shape)
- **Input varied** · [Thrombopoietin · can affect output · Blood stem cells &amp; progenitors](index.html#network/mol.thpo~cell.hspc) · The input that differed was thrombopoietin. Cell yield and nuclear shape gave different information. [tpo-yield](EVIDENCE.md#tpo-yield) · [tpo-shape](EVIDENCE.md#tpo-shape)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="dale-marrow"></a>
### Marrow maturation within the randomized trial

[Open on the network](index.html#network/experiment/dale-marrow) · People · Over time · Before and after

**Condition** · Marrow sampled during filgrastim treatment

**Reference** · Pretreatment marrow in the same people

[Dale 1993](SOURCES.md#8490166) · [PMID 8490166](https://pubmed.ncbi.nlm.nih.gov/8490166/) · [DOI](https://doi.org/10.1182/blood.v81.10.2496.2496) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4120868/)

**Higher** · [Maturing neutrophils in marrow aspirates](EVIDENCE.md#dale-marrow)

Maturing neutrophils made up a larger proportion of the marrow differential on treatment. Direction only here. The available counts differ by measure.

- Severe chronic neutropenia in the filgrastim trial · Bone marrow
- 88 paired differentials. The three marrow summaries use 77, 82 and 88 pairs. · Pretreatment and treatment marrow examinations
- The paired subset omits some treated participants. A larger share of cells at one stage does not measure how fast cells leave the marrow.
- Article and tables · Table 3 and preceding paragraph, paired marrow findings

- **Input varied** · [G-CSF · can affect supply · Neutrophil](index.html#network/mol.csf3~cell.neutrophil) · The paired analysis concerns marrow composition during exposure to G-CSF. The randomized blood comparison is separate. [dale-marrow](EVIDENCE.md#dale-marrow)
- **Response measured** · [Myeloid progenitor · matures into · Neutrophil](index.html#network/cell.myeloid-progenitor~cell.neutrophil) · The differential counted developing neutrophils. It could not show the fate of any individual precursor. [dale-marrow](EVIDENCE.md#dale-marrow)
- **Related readout** · [G-CSF · can speed transit · Marrow egress](index.html#network/mol.csf3~fn.release-marrow) · A greater proportion of maturing cells in marrow is not a measure of release into blood. [dale-marrow](EVIDENCE.md#dale-marrow)

Related questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="marrow-recovery"></a>
### When did a blood count recover after a graft?

[Open on the network](index.html#network/experiment/marrow-recovery) · People · Controlled · Randomized groups

**Condition** · Filgrastim after a marrow graft

**Reference** · Placebo after a marrow graft

[Ernst 2008](SOURCES.md#19639030) · [PMID 19639030](https://pubmed.ncbi.nlm.nih.gov/19639030/) · [DOI](https://doi.org/10.1111/j.1753-5174.2008.00013.x) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2710993/)

**Earlier** · [Time to reach the trial’s neutrophil count threshold](EVIDENCE.md#marrow-anc)

Median time to an absolute neutrophil count of at least 0.5 × 10⁹/L was 15 vs 19 days. Interquartile ranges 13–16 vs 17–22 days. P &lt; .0001.

- People receiving matched sibling marrow grafts for hematologic malignancies in five countries · Blood
- 66 enrolled. After 15 protocol exclusions, 25 vs 26 were evaluable. Table 2 shows 25 per group for time to recovery. · Early recovery after transplantation
- The comparison uses the final efficacy population, which excluded protocol violations. The control arm has one fewer observation for recovery time than for fever.
- Article and tables · Final analysis, patient disposition and Table 2

- **Input varied** · [G-CSF · can affect supply · Neutrophil](index.html#network/mol.csf3~cell.neutrophil) · Random assignment varied growth factor treatment. The median is for the final efficacy analysis after exclusions. [marrow-anc](EVIDENCE.md#marrow-anc)
- **Response measured** · [Neutrophil supply · sampled in · Blood](index.html#network/fn.maintain-neutrophil-supply~site.blood) · Time to a threshold in blood was measured. [marrow-anc](EVIDENCE.md#marrow-anc)
- **Response measured** · [Neutrophil · count reflects · Neutrophil supply](index.html#network/cell.neutrophil~fn.maintain-neutrophil-supply) · The count defined recovery in this trial. [marrow-anc](EVIDENCE.md#marrow-anc)
- **Related readout** · [Myeloid progenitor · matures into · Neutrophil](index.html#network/cell.myeloid-progenitor~cell.neutrophil) · A blood count cannot separate precursor maturation from other changes in the circulating pool. [marrow-anc](EVIDENCE.md#marrow-anc)

Related questions · [Timing of neutrophil recovery](ATLAS.md#engraftment-time)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="cord-assigned"></a>
### Cord blood and recovery by trial assignment

[Open on the network](index.html#network/experiment/cord-assigned) · People · Controlled · Randomized groups

**Condition** · Assignment to an expanded cord blood product

**Reference** · Assignment to standard cord blood transplantation

[Gamida Cell ](SOURCES.md#nct02730299) · [NCT02730299](https://clinicaltrials.gov/study/NCT02730299?tab=results)

> Checked against · [Horwitz et al., Table 2 and Figures 3 and 7, published trial results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9710469/)

**Earlier** · [Time to neutrophil engraftment with donor cells](EVIDENCE.md#cord-expanded-anc)

Median 12 vs 22 days. The registry definition includes evidence of donor origin. 95% CIs 10–14 and 19–25 days.

- People with hematologic cancers in an international cord blood transplant trial · Circulating neutrophils
- 62 vs 63 assigned, 125 in the intention-to-treat analysis · Through 42 days after transplantation
- People who were not transplanted or had not engrafted by day 42 were assigned day 43 for this analysis. The median therefore describes all randomized participants under that rule. It is not a median restricted to successful grafts.
- Registry results · Registry outcome 1. Horwitz et al., Statistical considerations and Table 2, including the day 43 rule.

- **Input varied** · [Blood stem cells &amp; progenitors · can restore supply · Neutrophil supply](index.html#network/cell.hspc~fn.maintain-neutrophil-supply) · The trial varied the graft product and followed donor neutrophil recovery. The comparison includes all randomized people under a specified rule for nonrecovery. [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc)
- **Related readout** · [Cord blood · provides grafts · Blood stem cells &amp; progenitors](index.html#network/site.cord~cell.hspc) · Both groups used cord blood. The trial compared preparations, not sources. [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc)
- **Response measured** · [Neutrophil · count reflects · Neutrophil supply](index.html#network/cell.neutrophil~fn.maintain-neutrophil-supply) · Recovery time is measured in days to the defined count and donor criterion. [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc)
- **Related readout** · [Myeloid progenitor · matures into · Neutrophil](index.html#network/cell.myeloid-progenitor~cell.neutrophil) · The endpoint did not trace individual precursors. [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc)

Related questions · [Timing of neutrophil recovery](ATLAS.md#engraftment-time) · [Infection during marrow recovery](ATLAS.md#post-graft-infection)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="cord-received"></a>
### The same trial grouped by the graft received

[Open on the network](index.html#network/experiment/cord-received) · People · Group comparison · Groups as treated

**Condition** · Recipients of the expanded cord blood product

**Reference** · Recipients of standard cord blood

[Horwitz 2021](SOURCES.md#34157093) · [PMID 34157093](https://pubmed.ncbi.nlm.nih.gov/34157093/) · [DOI](https://doi.org/10.1182/blood.2021011719) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9710469/)

> Catalog note · The published study and NCT02730299 describe one trial. The main analysis retained all 125 people as assigned. By day 90, 117 had received a transplant. The authors also show neutrophil recovery and infection density by graft received in 108 recipients. The printed hospital-free range for controls ends at 84 days and the registry range ends at 79 days. The reason is unclear.

> Checked against · [Blood, Table 2, Figures 3 and 7 and statistical considerations](https://ashpublications.org/blood/article-pdf/138/16/1429/1828387/bloodbld2021011719.pdf) · [Figure 1, participant flow and crossover](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/41c4/9710469/965be93c933e/gr1.jpg) · [Figure 3, engraftment by graft received](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/41c4/9710469/250f984d9dda/gr3.jpg) · [Figure 7, first events and repeated infections](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/41c4/9710469/017bac19a10d/gr7.jpg)

**Earlier** · [Neutrophil engraftment by graft received](EVIDENCE.md#cord-expanded-treated)

The cumulative incidence of engraftment was 96% vs 89%. Median times were 10 vs 20 days. The 95% intervals for the median times were 8–13 and 18–24 days. The report gives P &lt; .001 for the time comparison.

- People with hematologic cancers in an international cord blood transplant trial · Circulating neutrophils
- 52 omidubicel and 56 standard cord blood recipients in the as-treated analysis · Through day 42 after transplantation
- Of 125 people assigned, 117 received a transplant by day 90 after randomization and could be grouped by assignment. The 108 analyzed by graft received include one person assigned to omidubicel who received standard cord blood. Selection after assignment can change the comparison.
- Article results and figures · Horwitz et al., Figure 1 and Statistical considerations for the three analysis groups. Hematopoietic recovery, Figure 3A and text. Compare Table 2 for results by assignment.

- **Response measured** · [Blood stem cells &amp; progenitors · can restore supply · Neutrophil supply](index.html#network/cell.hspc~fn.maintain-neutrophil-supply) · Earlier refers to the reported median among those analyzed by graft received. The change of analysis population breaks the randomized comparison. [cord-expanded-treated](EVIDENCE.md#cord-expanded-treated)
- **Response measured** · [Neutrophil · count reflects · Neutrophil supply](index.html#network/cell.neutrophil~fn.maintain-neutrophil-supply) · The time and cumulative incidence use the same trial as the assignment analysis. This result does not add another group of participants. [cord-expanded-treated](EVIDENCE.md#cord-expanded-treated)

Related questions · [Timing of neutrophil recovery](ATLAS.md#engraftment-time)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="cord-units"></a>
### Does the number of cord units change recovery?

[Open on the network](index.html#network/experiment/cord-units) · People · Controlled · Randomized groups

**Condition** · Assignment to two cord blood units

**Reference** · Assignment to a single cord blood unit

[Wagner 2014](SOURCES.md#25354103) · [PMID 25354103](https://pubmed.ncbi.nlm.nih.gov/25354103/) · [DOI](https://doi.org/10.1056/nejmoa1405584) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4257059/)

> Catalog note · The randomized population numbered 224. The infection summary covers 220 transplant recipients. The article reports combined infection counts and describes the group comparison separately.

**No clear difference** · [Cumulative incidence and time to neutrophil recovery](EVIDENCE.md#cord-neutrophils)

Recovery was estimated at 88% versus 89%. Median time to recovery was 23 versus 21 days. Group 95% CIs 82–94% and 83–95%. The reported comparison gave P = .29.

- Children and young adults with hematologic cancers, ages 1.1–21.4 at transplantation · Circulating neutrophils
- 108 of 111 assigned two units and 112 of 113 assigned one underwent transplantation. One and two patients, respectively, crossed over. · After transplantation, with median follow-up of 26.9 months among survivors
- Recovery was a secondary outcome with competing events. Similar percentages do not establish equivalence. Platelet recovery showed a different pattern.
- Article and tables · Results, Hematopoietic recovery and Statistical analysis and participant flow by assignment

- **Input varied** · [Blood stem cells &amp; progenitors · can restore supply · Neutrophil supply](index.html#network/cell.hspc~fn.maintain-neutrophil-supply) · The trial varied unit number, not the preparation used in the other cord trial. The direction describes the recovery incidence. [cord-neutrophils](EVIDENCE.md#cord-neutrophils)
- **Related readout** · [Cord blood · provides grafts · Blood stem cells &amp; progenitors](index.html#network/site.cord~cell.hspc) · The two groups shared a graft source. [cord-neutrophils](EVIDENCE.md#cord-neutrophils)
- **Response measured** · [Neutrophil · count reflects · Neutrophil supply](index.html#network/cell.neutrophil~fn.maintain-neutrophil-supply) · Similar estimated recovery proportions do not establish equivalence. Time and incidence are distinct summaries. [cord-neutrophils](EVIDENCE.md#cord-neutrophils)

Related questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="graft-circles"></a>
### Recent thymic output or a changing cell mixture?

[Open on the network](index.html#network/experiment/graft-circles) · People · Controlled · Randomized groups

**Condition** · Bone marrow graft

**Reference** · Mobilized peripheral blood graft

[Waller 2019](SOURCES.md#31345792) · [PMID 31345792](https://pubmed.ncbi.nlm.nih.gov/31345792/) · [DOI](https://doi.org/10.1182/bloodadvances.2018029892) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6693008/)

> Source note · The trial description refers to 529 transplant recipients, whereas the infection audit reports 526. The authors identify 410 with post-transplant immune cell measurements. Counts at individual visits may be smaller.

**Mixed** · [CD4 cells bearing T-cell receptor excision circles](EVIDENCE.md#bmt0201-circles)

At month three more CD4 cells per unit blood carried circles in peripheral blood graft recipients. About 6% of naive CD4 cells carried circles in both groups between months three and 24. Approximate fraction from the text. The two comparisons have different parent populations.

- People receiving a transplant for a hematologic malignancy in the United States or Canada · Blood
- Subset of participants with post-transplant testing. The 410 with cell measurements are not a per-visit denominator. · Month three, with follow-up of naive-cell percentages through month 24
- A concentration among all CD4 cells and a fraction among naive cells need not move together. The count alone cannot distinguish production from persistence.
- Article results and figures · Figure 2C–E and results on receptor excision circles

- **Response measured** · [CD4 T cell · can recover · Lymphocyte recovery](index.html#network/cell.cd4~fn.rebuild-lymphocytes) · Fewer CD4 cells per blood volume carried excision circles in the marrow group at month three. Within naive CD4 cells, the fractions were similar. Testing covered a subset. [bmt0201-circles](EVIDENCE.md#bmt0201-circles)
- **Related readout** · [Thymic output · supports · Lymphocyte recovery](index.html#network/fn.thymic-output~fn.rebuild-lymphocytes) · Excision circles can be diluted by cell division. The analysis did not count cells leaving the thymus. [bmt0201-circles](EVIDENCE.md#bmt0201-circles)

Related questions · [Two sources of blood-forming cells](ATLAS.md#graft-source) · [Thymic output after early surgery](ATLAS.md#thymic-selection)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="graft-diversity"></a>
### How did receptor diversity change after grafting?

[Open on the network](index.html#network/experiment/graft-diversity) · People · Over time · Before and after

**Condition** · Blood T cells after transplantation

**Reference** · Blood T cells before transplantation

[Okamoto 2007](SOURCES.md#17374134) · [PMID 17374134](https://pubmed.ncbi.nlm.nih.gov/17374134/) · [DOI](https://doi.org/10.1111/j.1365-2249.2007.03378.x)

**Mixed** · [Early changes in T-cell receptor diversity](EVIDENCE.md#graft-repertoire)

CD8 repertoire complexity increased at one month in all four, fell at the later assessment and increased again at nine months. Recovery was delayed in one infant. The CD4 score approached normal in three and recovered more slowly in one. In one pair, 8/56, 3/78 and 1/53 sampled recipient clones matched the donor at months 1, 4 and 9. No match was seen at month 1 in the other pair. These are counts of clones from a selected receptor family. They do not give an interval for the frequency of this pattern across children.

- Patients with severe combined immunodeficiency undergoing stem cell transplantation · Blood T cells
- Four infants with severe combined immunodeficiency. Two donor–recipient pairs had detailed CD4 sequence comparisons. One pair had serial comparisons through month 9. · The first month after transplantation, with serial repertoire assessments through nine months
- The study tracked sampled sequences. Early expansion can include mature donor cells. A shared sequence does not establish antigen specificity.
- Article results and figure legend · Results on complexity and sequence sharing, Figures 3 and 5

- **Response measured** · [Blood · samples diversity · Repertoire diversity](index.html#network/site.blood~fn.maintain-repertoire) · After the rise at one month, CD8 complexity fell and then rose again by month nine. Four infants contributed, only two pairs had detailed sequence comparisons, and early diversity could include mature donor cells. [graft-repertoire](EVIDENCE.md#graft-repertoire)

Related questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [Tracking T-cell clones](ATLAS.md#tracking-clones)

[Back to Cell renewal](#f01) · [All experiments](EXPERIMENTS.md)

<a id="monocyte-recovery"></a>
### Which monocytes returned to blood first?

[Open on the network](index.html#network/experiment/monocyte-recovery) · People · Over time · Repeated sampling

**Condition** · Serial counts after a transient inflammatory challenge

**Reference** · Pre-challenge counts in the same volunteers

[Patel 2017](SOURCES.md#28606987) · [PMID 28606987](https://pubmed.ncbi.nlm.nih.gov/28606987/) · [DOI](https://doi.org/10.1084/jem.20170355) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502436/)

**Mixed** · [Order of monocyte return after a temporary fall](EVIDENCE.md#monocyte-return)

After the initial fall in circulating counts, classical monocytes started to reappear by four hours. Intermediate and nonclassical cells returned later. Figure 2C displays group means and standard errors. Three people contributed the post-challenge series.

- Healthy volunteers in the human challenge component · Peripheral blood
- Three volunteers in the serial count comparison. A separate steady-state tracer comparison used four volunteers. · Acute response with serial counts beginning within hours.
- Movement and maturation both affect counts. The separate animal lineage experiment is outside this record.
- Article and tables · Figure 2B–D and human results on sequential repopulation.

- **Response measured** · [Blood · cells reappear · Cell renewal](index.html#network/site.blood~fn.renew-cells) · Counts fell before cells reappeared. Classical monocytes appeared before the other subsets in a series of three people. Counts alone do not identify the source of returning cells. [monocyte-return](EVIDENCE.md#monocyte-return)

Related questions · [Cell turnover](ATLAS.md#cell-turnover)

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

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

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

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="bronchial-pairs"></a>
### Faster beating and faster surface transport

[Open on the network](index.html#network/experiment/bronchial-pairs) · Cell assays · Controlled · Paired samples

**Condition** · Forskolin exposure, adjusted for that session’s baseline

**Reference** · Carrier exposure, adjusted for its own baseline

[Sears 2015](SOURCES.md#25979076) · [PMID 25979076](https://pubmed.ncbi.nlm.nih.gov/25979076/) · [DOI](https://doi.org/10.1152/ajplung.00024.2015) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4504973/)

> Catalog note · The paper reports numbers of human airway cultures, with repeated video fields. The counts for the different panels cannot be added to obtain the number of independent donors.

**Higher** · [Relative change in ciliary beat frequency](EVIDENCE.md#bronchial-beats)

Beat frequency rose more with forskolin than with carrier. The increase from the forskolin session baseline was 19.3%. SE 2.1 percentage points for the within-session increase. The paired one-sided test in Figure 5 compares baseline-normalized responses.

- Primary bronchial epithelial cultures showing coordinated transport · Bronchial epithelial surface
- Four cultures each studied under both conditions, with three to four videos per culture. The culture is the paired unit. · Before and after exposure in each session. Cultures received the other condition about one week later.
- The percentage is the change from baseline in the active condition. It is not the difference from carrier.
- Article results and figures · Figure 5 and Results on beat frequency and transport after forskolin

**Higher** · [Relative change in speed of mucus transport](EVIDENCE.md#bronchial-motion)

Transport speed rose more with forskolin than with carrier. The increase from the forskolin session baseline was 24.4%. SE 3.1 percentage points for the within-session increase. The figure compares baseline-normalized responses with a paired one-sided test.

- Primary bronchial epithelial cultures showing coordinated transport · Bronchial epithelial surface
- Four cultures each studied under both conditions, with three to four videos per culture. The culture is the paired unit. · Before and after exposure in each session. Cultures received the other condition about one week later.
- Mucus movement and ciliary frequency were recorded in the same cultures. Other effects of the exposure could also alter mucus motion.
- Article results and figures · Figure 5 and Results on mucus transport after forskolin

- **Response measured** · [Bronchial lining · bears · Motile cilia](index.html#network/site.bronchial~site.cilia) · Cilia were measured within cultured bronchial epithelium. [bronchial-beats](EVIDENCE.md#bronchial-beats)
- **Response measured** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · Beat frequency and transport speed were measured separately. The comparison did not isolate beating as the only cause of movement. [bronchial-beats](EVIDENCE.md#bronchial-beats) · [bronchial-motion](EVIDENCE.md#bronchial-motion)
- **Response measured** · [Bronchial lining · supports transport · Surface clearance](index.html#network/site.bronchial~fn.clear-surfaces) · The measured endpoint was motion at a bronchial surface in culture. [bronchial-motion](EVIDENCE.md#bronchial-motion)
- **Related readout** · [Mucus hydration · supports · Motile cilia](index.html#network/fn.hydrate~site.cilia) · The frequency result cannot establish the amount of surface liquid. [bronchial-beats](EVIDENCE.md#bronchial-beats)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="bronchial-thermal"></a>
### How closely does transport follow beat frequency?

[Open on the network](index.html#network/experiment/bronchial-thermal) · Cell assays · Controlled · Paired samples

**Condition** · Warmer observations in the same bronchial cultures

**Reference** · Cooler observations in the stepwise series

[Sears 2015](SOURCES.md#25979076) · [PMID 25979076](https://pubmed.ncbi.nlm.nih.gov/25979076/) · [DOI](https://doi.org/10.1152/ajplung.00024.2015) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4504973/)

> Catalog note · The paper reports numbers of human airway cultures, with repeated video fields. The counts for the different panels cannot be added to obtain the number of independent donors.

**Higher** · [Change in transport speed per change in beat frequency](EVIDENCE.md#bronchial-thermal)

Faster beating accompanied faster transport. Mean change in transport speed was 5.5 µm/s for each 1 Hz higher beat frequency. SD of the slopes was 3.4 µm/s per Hz across six cultures.

- Primary bronchial epithelial cultures showing coordinated transport · Bronchial epithelial surface
- Six independent cultures in the stepwise series. Repeated observations within a culture were used to estimate its slope. · Repeated measurements after equilibration at each temperature
- The investigators varied temperature. The slope relates two measured responses, either of which could also depend on mucus properties.
- Article results and figures · Table 1, stepwise series in the last row, and Figure 3C and 3F

- **Response measured** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The slope links paired measurements of beat frequency and surface motion. Temperature was varied instead of cilia alone. [bronchial-thermal](EVIDENCE.md#bronchial-thermal)
- **Response measured** · [Bronchial lining · supports transport · Surface clearance](index.html#network/site.bronchial~fn.clear-surfaces) · The slope is a property of selected cultures and does not measure clearance time in patients. [bronchial-thermal](EVIDENCE.md#bronchial-thermal)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="bronchial-load"></a>
### Does a heavier surface load slow both responses?

[Open on the network](index.html#network/experiment/bronchial-load) · Cell assays · Controlled · Paired samples

**Condition** · More concentrated replacement mucin on bronchial cells

**Reference** · Less concentrated replacement mucin in the same series

[Sears 2015](SOURCES.md#25979076) · [PMID 25979076](https://pubmed.ncbi.nlm.nih.gov/25979076/) · [DOI](https://doi.org/10.1152/ajplung.00024.2015) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4504973/)

> Catalog note · The paper reports numbers of human airway cultures, with repeated video fields. The counts for the different panels cannot be added to obtain the number of independent donors.

**Lower** · [Ciliary beat frequency under different mucus loads](EVIDENCE.md#bronchial-load-beat)

The endpoint frequencies were 10.1 Hz with the highest concentration and 12.4 Hz with the lowest. The authors give the two values without an interval for this difference.

- Primary bronchial epithelial cultures showing coordinated transport · Bronchial epithelial surface
- Three human bronchial cultures with repeat observations. The standardized mucin was of bovine origin. · Within the replacement series
- The replacement material does not reproduce the complete composition of human mucus.
- Article results and figures · Figure 4 inset and accompanying Results on ciliary beat frequency

**Lower** · [Mucus transport under different surface loads](EVIDENCE.md#bronchial-load-speed)

Transport speed fell by approximately 70% across the concentration range. The reported linear fit had R² = 0.86. This describes the fit and supplies no interval for the reduction.

- Primary bronchial epithelial cultures showing coordinated transport · Bronchial epithelial surface
- Three human bronchial cultures with repeat observations. The standardized mucin was of bovine origin. · Within the replacement series
- The change in speed could reflect the physical load as well as ciliary motion. Only three cultures contributed.
- Article results and figures · Figure 4 and accompanying Results on mucin concentration

- **Response measured** · [Epithelial cell · can bear · Motile cilia](index.html#network/cell.epithelium~site.cilia) · The cilia were on human epithelial cells. The overlying replacement material came from a different species. [bronchial-load-beat](EVIDENCE.md#bronchial-load-beat)
- **Response measured** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The study measured both frequency and transport while varying the overlying material. [bronchial-load-beat](EVIDENCE.md#bronchial-load-beat) · [bronchial-load-speed](EVIDENCE.md#bronchial-load-speed)
- **Response measured** · [Bronchial lining · supports transport · Surface clearance](index.html#network/site.bronchial~fn.clear-surfaces) · The measurement concerns mucus motion over bronchial cells. [bronchial-load-speed](EVIDENCE.md#bronchial-load-speed)
- **Related readout** · [Goblet cell · aids · Surface clearance](index.html#network/cell.goblet~fn.clear-surfaces) · Adding replacement material bypasses secretion by goblet cells. [bronchial-load-speed](EVIDENCE.md#bronchial-load-speed)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="clearance-regions"></a>
### One scan, two regions of interest

[Open on the network](index.html#network/experiment/clearance-regions) · People · Over time · Within person

**Condition** · Early scan after hypertonic saline

**Reference** · Mean of two untreated visits in the same healthy adults

[Bennett 2015](SOURCES.md#25911685) · [PMID 25911685](https://pubmed.ncbi.nlm.nih.gov/25911685/) · [DOI](https://doi.org/10.1152/japplphysiol.00404.2014) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4469922/)

> Catalog note · Each post-exposure scan is compared with the average of two untreated visits in the same volunteers. Regional and whole-lung values in Tables 1 and 2 have different denominators.

**Higher** · [Mean tracer clearance in the central lung region](EVIDENCE.md#healthy-central)

Central clearance averaged 15.5% after saline versus 8.6% at baseline. Paired P = 0.004. Table 2 does not give a confidence interval.

- Twelve nonsmoking adults with normal lung function · Lung tracer images
- Twelve adults. The study averaged two baseline visits per person. · First 30 minutes of scanning, starting 30 minutes after exposure
- This comparison concerns the central region over an early window. It cannot be applied to the whole lung or later scans.
- Article results and figures · Table 2, Ave30Clr for the early visit

**No clear difference** · [Mean tracer clearance across the lung](EVIDENCE.md#healthy-whole)

Whole-lung clearance averaged 13.1% after saline versus 9.7% at baseline. Paired P = 0.067. Table 1 gives no interval for the contrast.

- Twelve nonsmoking adults with normal lung function · Lung tracer images
- Twelve adults. The study averaged two baseline visits per person. · First 30 minutes of scanning, starting 30 minutes after exposure
- These scans also supplied the central-region result. Different P values alone do not demonstrate a regional difference.
- Article results and figures · Table 1, Ave30Clr for the early visit

- **Response measured** · [Lung · tracked by tracer · Surface clearance](index.html#network/site.lung~fn.clear-surfaces) · The same scan gave distinct central and whole-lung averages. The central region contributes to both. [healthy-central](EVIDENCE.md#healthy-central) · [healthy-whole](EVIDENCE.md#healthy-whole)
- **Response measured** · [Respiratory tract · clearance measured · Surface clearance](index.html#network/site.airway~fn.clear-surfaces) · Tracer clearance in people combines multiple airway processes. The measurements do not isolate the contribution of cilia. [healthy-central](EVIDENCE.md#healthy-central) · [healthy-whole](EVIDENCE.md#healthy-whole)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The scan did not measure beat frequency or the coordination of cilia. [healthy-central](EVIDENCE.md#healthy-central) · [healthy-whole](EVIDENCE.md#healthy-whole)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="clearance-healthy"></a>
### A later observation in healthy adults

[Open on the network](index.html#network/experiment/clearance-healthy) · People · Over time · Within person

**Condition** · Scan beginning four hours after hypertonic saline

**Reference** · Mean of two untreated visits in the same adults

[Bennett 2015](SOURCES.md#25911685) · [PMID 25911685](https://pubmed.ncbi.nlm.nih.gov/25911685/) · [DOI](https://doi.org/10.1152/japplphysiol.00404.2014) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4469922/)

> Catalog note · Each post-exposure scan is compared with the average of two untreated visits in the same volunteers. Regional and whole-lung values in Tables 1 and 2 have different denominators.

**Lower** · [Mean whole-lung tracer clearance across a later scan](EVIDENCE.md#healthy-later)

Clearance averaged 12.0% at the later visit versus 16.1% at baseline. Paired P = 0.030. Table 1 gives no interval for the contrast.

- Twelve nonsmoking adults with normal lung function · Lung tracer images
- Twelve adults. The study averaged two baseline visits per person. · Average over 90 minutes of imaging starting four hours after exposure
- The reference and participants are shared with the early comparison. Timing, exposure and underlying lung health differ across the studies on this link.
- Article results and figures · Table 1, Ave90Clr in the four-hour row

- **Response measured** · [Lung · tracked by tracer · Surface clearance](index.html#network/site.lung~fn.clear-surfaces) · A 90-minute whole-lung average was lower at this visit. The study did not randomize participants to different lung diseases. [healthy-later](EVIDENCE.md#healthy-later)
- **Response measured** · [Respiratory tract · clearance measured · Surface clearance](index.html#network/site.airway~fn.clear-surfaces) · Tracer clearance in people combines multiple airway processes. The measurements do not isolate the contribution of cilia. [healthy-later](EVIDENCE.md#healthy-later)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The scan did not measure beat frequency or the coordination of cilia. [healthy-later](EVIDENCE.md#healthy-later)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="clearance-early-cf"></a>
### Early scan in adults with cystic fibrosis

[Open on the network](index.html#network/experiment/clearance-early-cf) · People · Over time · Within person

**Condition** · Scan beginning 15 minutes after hypertonic saline

**Reference** · The same participants at the baseline visit

[Trimble 2018](SOURCES.md#29371133) · [PMID 29371133](https://pubmed.ncbi.nlm.nih.gov/29371133/) · [DOI](https://doi.org/10.1016/j.jcf.2018.01.001) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6053331/)

> Catalog note · The order of the two post-exposure visits was randomized. Baseline was first. The registry records 16 enrolled, the paper reports 14 recruited and the analysis retains 13 after a deposition exclusion.

**No clear difference** · [Mean clearance across the right lung on the early scan](EVIDENCE.md#cf-early)

Clearance averaged 18.90% after exposure versus 13.77% at baseline. SDs were 12.2 and 8.7 percentage points. P = 0.305 for comparison with baseline.

- Adults with cystic fibrosis at two US sites · Lung tracer images
- Thirteen adults analyzed after one of fourteen recruits was excluded for a large shift in initial tracer deposition. · Average over 90 minutes of imaging starting 15 minutes after exposure
- The point estimate was higher but the comparison was uncertain. This is a separate exposure visit from the four-hour scan.
- Article results and figures · Table 2, average 90-minute clearance at baseline and 15 minutes

- **Response measured** · [Lung · tracked by tracer · Surface clearance](index.html#network/site.lung~fn.clear-surfaces) · Visit order after baseline was randomized. The comparison displayed here uses baseline, which always came first. [cf-early](EVIDENCE.md#cf-early)
- **Response measured** · [Respiratory tract · clearance measured · Surface clearance](index.html#network/site.airway~fn.clear-surfaces) · Tracer clearance in people combines multiple airway processes. The measurements do not isolate the contribution of cilia. [cf-early](EVIDENCE.md#cf-early)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The scan did not measure beat frequency or the coordination of cilia. [cf-early](EVIDENCE.md#cf-early)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="clearance-late-cf"></a>
### A later observation in cystic fibrosis

[Open on the network](index.html#network/experiment/clearance-late-cf) · People · Over time · Within person

**Condition** · Scan beginning four hours after hypertonic saline

**Reference** · The same participants at the baseline visit

[Trimble 2018](SOURCES.md#29371133) · [PMID 29371133](https://pubmed.ncbi.nlm.nih.gov/29371133/) · [DOI](https://doi.org/10.1016/j.jcf.2018.01.001) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6053331/)

> Catalog note · The order of the two post-exposure visits was randomized. Baseline was first. The registry records 16 enrolled, the paper reports 14 recruited and the analysis retains 13 after a deposition exclusion.

**Higher** · [Mean clearance across the right lung on the later scan](EVIDENCE.md#cf-later)

Clearance averaged 21.81% after exposure versus 13.77% at baseline. SDs were 12.8 and 8.7 percentage points. P = 0.048 for comparison with baseline.

- Adults with cystic fibrosis at two US sites · Lung tracer images
- Thirteen adults analyzed after one of fourteen recruits was excluded for a large shift in initial tracer deposition. · Average over 90 minutes of imaging starting four hours after exposure
- The early and later comparisons share participants and a reference. A clear difference at only one visit does not establish a difference between visits. The healthy-volunteer study used a different formulation.
- Article results and figures · Figure 2 and Table 2, average 90-minute clearance at baseline and four hours

- **Response measured** · [Lung · tracked by tracer · Surface clearance](index.html#network/site.lung~fn.clear-surfaces) · The direction differs from the healthy-adult study. The populations and exposures differ, so this is not a randomized comparison of disease states. [cf-later](EVIDENCE.md#cf-later)
- **Response measured** · [Respiratory tract · clearance measured · Surface clearance](index.html#network/site.airway~fn.clear-surfaces) · Tracer clearance in people combines multiple airway processes. The measurements do not isolate the contribution of cilia. [cf-later](EVIDENCE.md#cf-later)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The scan did not measure beat frequency or the coordination of cilia. [cf-later](EVIDENCE.md#cf-later)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="dry-clearance"></a>
### Dry salt and an empty inhaler in the same people

[Open on the network](index.html#network/experiment/dry-clearance) · People · Controlled · Randomized crossover

**Condition** · Dry salt visit

**Reference** · Placebo visit in the same crossover trial

[Thomsen 2026](SOURCES.md#41921975) · [PMID 41921975](https://pubmed.ncbi.nlm.nih.gov/41921975/) · [DOI](https://doi.org/10.1111/cpf.70060) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13043247/)

> Catalog note · The article displays the same clearance means under Tables 2 and 3, labeled for different lung regions. The abstract gives different percentages and P values. The atlas quotes the labeled Table 3 rows once and flags the unresolved discrepancy. Participant diagnoses follow Table 1.

**Inconclusive** · [Cumulative tracer clearance at one hour](EVIDENCE.md#dry-clearance-one)

Table 3 gives 11.52% with dry salt versus 10.68% with placebo. SDs 9.42 and 6.96 percentage points. P = 0.56 in Table 3.

- Danish adults with chronic bronchitis, COPD or both · Right and left lungs as labeled in Table 3
- 25 adults crossed over. The study stopped before the planned 35. Table 1 lists 5 with chronic bronchitis alone, 9 with COPD alone and 11 with both. · 60 minutes
- The abstract gives 11.3% versus 11.4%, P = 0.97. These estimates disagree even in numerical direction. Both comparisons are uncertain. The tables appear to repeat values between regions.
- Article results and figures · Table 3, clearance at 60 minutes, checked against Table 2 and the abstract

**Inconclusive** · [Cumulative tracer clearance at two hours](EVIDENCE.md#dry-clearance-two)

Table 3 gives 15.58% with dry salt versus 15.40% with placebo. SDs 9.75 and 8.76 percentage points. P = 0.88 in Table 3.

- Danish adults with chronic bronchitis, COPD or both · Right and left lungs as labeled in Table 3
- 25 adults crossed over. The study stopped before the planned 35. Table 1 lists 5 with chronic bronchitis alone, 9 with COPD alone and 11 with both. · 120 minutes
- The abstract gives 15.3% versus 16.1%, P = 0.55. The discrepancy remains unresolved. Early stopping limits precision.
- Article results and figures · Table 3, clearance at 120 minutes, checked against Table 2 and the abstract

- **Response measured** · [Lung · tracked by tracer · Surface clearance](index.html#network/site.lung~fn.clear-surfaces) · The paper reports cumulative percentages at two time points. Its abstract and displayed tables disagree. The two estimates remain flagged. [dry-clearance-one](EVIDENCE.md#dry-clearance-one) · [dry-clearance-two](EVIDENCE.md#dry-clearance-two)
- **Response measured** · [Respiratory tract · clearance measured · Surface clearance](index.html#network/site.airway~fn.clear-surfaces) · Tracer clearance in people combines multiple airway processes. The measurements do not isolate the contribution of cilia. [dry-clearance-one](EVIDENCE.md#dry-clearance-one) · [dry-clearance-two](EVIDENCE.md#dry-clearance-two)
- **Related readout** · [Motile cilia · drive · Surface clearance](index.html#network/site.cilia~fn.clear-surfaces) · The scan did not measure beat frequency or the coordination of cilia. [dry-clearance-one](EVIDENCE.md#dry-clearance-one) · [dry-clearance-two](EVIDENCE.md#dry-clearance-two)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="saliva-flow"></a>
### How much saliva reached the surface?

[Open on the network](index.html#network/experiment/saliva-flow) · People · Controlled · Randomized groups

**Condition** · Rituximab

**Reference** · Placebo

[Bowman 2017](SOURCES.md#28296257) · [PMID 28296257](https://pubmed.ncbi.nlm.nih.gov/28296257/) · [DOI](https://doi.org/10.1002/art.40093) · [Reviewed copy](https://eprints.whiterose.ac.uk/id/eprint/113397/7/art40093.pdf)

> [Source notice](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.41484) · The journal correction (PMID 33460295) replaces the ESSDAI disease activity rows in Tables 1–3 and adds Sue H. Pavitt to the author list. Use the corrected disease activity values. The primary symptom, salivary flow and serious event rows are outside the correction.

**Higher** · [Unstimulated salivary flow](EVIDENCE.md#tractiss-flow)

Back-transformed means were 1.0 vs 0.6 mL over 15 minutes. The ratio was 1.71. 95% CI 1.23–2.37, P = .0015. Interaction with time P = .066.

- Adults with primary Sjögren disease, fatigue and oral dryness at 25 UK clinics · Saliva
- 67 assigned rituximab and 66 placebo. Model estimates use available repeated measurements. · Week 48
- This secondary comparison was one of many. The authors describe maintained flow with treatment and a decline with placebo. Stimulated flow showed no clear benefit.
- Article and tables · Table 2, unstimulated flow, Figure 2C and Discussion

- **Response measured** · [Saliva · example of · Surface secretions](index.html#network/site.saliva~fn.secrete-surface) · The week 48 flow measurement favored treatment, largely through preserved flow. This secondary outcome does not establish a change in antibody secretion. [tractiss-flow](EVIDENCE.md#tractiss-flow)

Related questions · [Symptoms and gland function](ATLAS.md#gland-response)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="zinc-probes-long"></a>
### Do two measures of permeability agree?

[Open on the network](index.html#network/experiment/zinc-probes-long) · People · Controlled · Randomized groups

**Condition** · Zinc during persistent diarrhea

**Reference** · Placebo during the same illness

[Roy 1992](SOURCES.md#1432467) · [PMID 1432467](https://pubmed.ncbi.nlm.nih.gov/1432467/) · [DOI](https://doi.org/10.1097/00005176-199210000-00010)

> Catalog note · The journal abstract is truncated. Table 3 gives visit-specific geometric means. Its markers compare later visits with day 1 within groups. The persistent-diarrhea cohort may overlap with the later morbidity report.

> Checked against · [Scanned article, pp. 291–293, Tables 1 and 3](https://bbf.org.bd/wp-content/uploads/2021/04/Impact-of-Zinc-Supplementation-on-Intestinal-Permeability-in-Bangladesh-Children-With-Acute-Diarrhoea-and-Persistent-Diarrhoea-Syndrome-1992-JPediatr-Gastroenterol-Nutr-289-RoySK.pdf#page=5)

**Inconclusive** · [Urinary lactulose recovery during persistent diarrhea](EVIDENCE.md#zinc-persistent)

Geometric means were 0.46% vs 0.42% of the dose on day 1, 0.25% vs 0.33% on day 8 and 0.41% vs 0.42% on day 15. Day 15 arm-specific 95% CIs 0.32% to 0.52% vs 0.33% to 0.54%.

- Children aged 3–24 months in Bangladesh with persistent diarrhea · Urinary recovery of intestinal probes
- 190 enrolled, 180 with serial assessments. Table 3 gives 79 vs 72 for lactulose. · Days 1, 8 and 15
- The authors describe loss of the early decline by day 15. The asterisk compares visits within a group. It cannot establish a treatment difference.
- Article and tables · Tables 1 and 3, persistent diarrhea and Results p. 292.

**Inconclusive** · [Lactulose-to-mannitol ratio during persistent diarrhea](EVIDENCE.md#zinc-ratio-persistent)

The geometric mean ratio went from 0.39 vs 0.35 on day 1 to 0.18 vs 0.15 on day 15. Day 15 arm-specific 95% CIs 0.14 to 0.23 vs 0.12 to 0.19.

- Children aged 3–24 months in Bangladesh with persistent diarrhea · Urinary recovery of intestinal probes
- 74 vs 71 children with paired probe data · Days 1 and 15
- Mannitol recovery also changed. A ratio can fall even when little changes in lactulose alone. The paired ratio uses the children with both measurements.
- Article and tables · Table 3, persistent diarrhea, lactulose/mannitol.

- **Response measured** · [Gut mucosa · site of · Gut barrier](index.html#network/site.intestine~fn.maintain-intestinal-barrier) · Urinary recovery and a ratio of two probes both sample intestinal passage. Within-group changes and arm-specific intervals cannot establish a treatment difference on day 15. [zinc-persistent](EVIDENCE.md#zinc-persistent) · [zinc-ratio-persistent](EVIDENCE.md#zinc-ratio-persistent)

Related questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="pectin-barrier"></a>
### Can a urinary probe and secretory antibody stand in for each other?

[Open on the network](index.html#network/experiment/pectin-barrier) · People · Controlled · Randomized groups

**Condition** · Pectin for four weeks

**Reference** · Placebo in each of two age groups

[Wilms 2019](SOURCES.md#31324040) · [PMID 31324040](https://pubmed.ncbi.nlm.nih.gov/31324040/) · [DOI](https://doi.org/10.3390/nu11071554) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6683049/)

> Catalog note · This paper and An et al. report different outcomes from the same groups. The permeability record uses Figure 4. The secretory antibody result comes from the main Results text.

**No clear difference** · [Colonic and whole-gut permeability by timed urinary probe ratio](EVIDENCE.md#pectin-passage)

Neither the colonic nor the whole-gut ratio clearly differed between treatment groups in either age stratum. All four reported comparisons P ≥ .130. No interval for the group difference was extracted.

- Healthy adults aged 18–40 and 65–75 · Urine reflecting passage across the intestinal barrier
- Pectin versus placebo in younger adults, 25 versus 27 assigned, and in older adults, 24 versus 24. Three younger adults withdrew. Counts at each visit and assay were not extracted. · After four weeks, 5–24 hours and 0–24 hours of urine collection
- An absence of a clear contrast does not imply equal permeability. These two windows overlap. They do not assess the composition of the luminal community.
- Article results and figures · Results, intestinal permeability in vivo and Figure 4A–D

**No clear difference** · [Secretory IgA in feces and salivary IgA subclasses](EVIDENCE.md#pectin-iga)

No clear treatment difference was reported for fecal secretory IgA or either salivary secretory IgA subclass in either age group. The authors report P ≥ .128 for the set of IgA comparisons, including serum. No outcome-specific interval was extracted.

- Healthy adults aged 18–40 and 65–75 · Saliva and stool
- Pectin versus placebo in younger adults, 25 versus 27 assigned, and in older adults, 24 versus 24. Three younger adults withdrew. Counts at each visit and assay were not extracted. · Baseline and four weeks
- Concentration does not determine secretion rate or the fraction of the microbial community bound by antibodies. The same trial supplied the urinary probe comparison.
- Article results and figures · Results, paragraph reporting secretory and serum IgA, referring to Figure S1

- **Response measured** · [Gut mucosa · site of · Gut barrier](index.html#network/site.intestine~fn.maintain-intestinal-barrier) · Timed probe ratios gave no clear group contrast in either age stratum. This limits inference about passage across the barrier. [pectin-passage](EVIDENCE.md#pectin-passage)
- **Response measured** · [IgA · major class in · Mucosal antibody](index.html#network/mol.iga~fn.local-antibody) · Secretory antibody concentrations also gave no clear contrast. This does not test antigen binding. [pectin-iga](EVIDENCE.md#pectin-iga)
- **Related readout** · [Mucosal antibody · can act in · Gut lumen](index.html#network/fn.local-antibody~site.lumen) · A stool IgA result cannot determine which organisms carried antibody. [pectin-iga](EVIDENCE.md#pectin-iga)

Related questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes) · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies)

[Back to Barriers](#f02) · [All experiments](EXPERIMENTS.md)

<a id="pectin-community"></a>
### What did a stool sample add?

[Open on the network](index.html#network/experiment/pectin-community) · People · Over time · Within a trial arm

**Condition** · Four-week samples within each age and treatment group

**Reference** · Baseline in the same group

[An 2019](SOURCES.md#31547291) · [PMID 31547291](https://pubmed.ncbi.nlm.nih.gov/31547291/) · [DOI](https://doi.org/10.3390/nu11092193) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6770243/)

> Catalog note · Companion to Wilms et al. on intestinal permeability. The age strata, intervention, cohort and losses overlap. These stool profiles do not add a second cohort.

**No clear difference** · [Fecal microbiota composition and diversity](EVIDENCE.md#pectin-profile)

Global fecal community profiles and diversity indices showed no clear change within groups. Between-person variation in one diversity measure fell among the younger pectin recipients. No single effect interval summarizes these analyses. A change in dispersion within one group cannot establish a treatment-by-time difference.

- Healthy adults aged 18–40 and 65–75 · Stool
- Pectin versus placebo in younger adults, 25 versus 27 assigned, and in older adults, 24 versus 24. Three younger adults withdrew, two on pectin and one on placebo. A further younger placebo specimen was excluded at follow-up. · Baseline and four weeks
- Fecal composition cannot establish immune selection, barrier permeability or the distribution of organisms at the lining. This report uses the same population as the permeability study.
- Article results and figures · Results, participant flow and microbiota comparison, Figure 4A–D

- **Related readout** · [Gut mucosa · encloses · Gut lumen](index.html#network/site.intestine~site.lumen) · The paired analyses by age and treatment showed no clear global change. One subgroup differed in dispersion. A within-group change cannot establish a difference in changes between treatment groups. [pectin-profile](EVIDENCE.md#pectin-profile)
- **Related readout** · [Mucosal antibody · can act in · Gut lumen](index.html#network/fn.local-antibody~site.lumen) · No antibody binding was measured by this community profile. These participants also contributed to the separate secretory antibody report. [pectin-profile](EVIDENCE.md#pectin-profile)

Related questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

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
- **Related readout** · [Inflammasome · helps mature · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · The protein quantified in these panels is upstream of maturation. [urate-precursor](EVIDENCE.md#urate-precursor)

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
- **Related readout** · [Inflammasome · helps mature · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · The study perturbed a downstream enzyme and measured released protein. The experiment did not isolate an intact inflammasome or measure cleavage directly. [urate-processing](EVIDENCE.md#urate-processing)
- **Related readout** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · Extracellular cytokine output changed under the same combined inflammatory signal. The effect concerns one mediator. [urate-processing](EVIDENCE.md#urate-processing)

Related questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="arterial-3m"></a>
### Blood markers at three months of IL-1β inhibition

[Open on the network](index.html#network/experiment/arterial-3m) · People · Controlled · Randomized groups

**Condition** · Canakinumab

**Reference** · Placebo at the same visit

[Choudhury 2016](SOURCES.md#27737744) · [PMID 27737744](https://pubmed.ncbi.nlm.nih.gov/27737744/) · [DOI](https://doi.org/10.1016/j.jacc.2016.07.768) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5064025/)

> Catalog note · Table 4 reports different analysis sets by marker and visit. Its 12-month C-reactive protein ratio is 0.561, rounded to 0.56 in the text. The main vascular imaging comparisons did not show clear differences.

**Lower** · [High-sensitivity C-reactive protein at month 3](EVIDENCE.md#arterial-3m-crp)

The geometric mean ratio was 0.568 relative to placebo. 95% CI 0.436–0.740.

- Adults with atherosclerosis and type 2 diabetes or impaired glucose tolerance · Blood
- 74 versus 79 with this result, out of 95 versus 94 randomized. · 3 months
- C-reactive protein is a systemic readout. The study found no clear treatment effect on the primary vascular imaging comparisons.
- Article and tables · Table 4, C-reactive protein, back-transformed comparison at month 3 and Figure 2A

**Lower** · [Circulating IL-6 at month 3](EVIDENCE.md#arterial-3m-il6)

The geometric mean ratio was 0.580 relative to placebo. 95% CI 0.483–0.697. P &lt; 0.0001.

- Adults with atherosclerosis and type 2 diabetes or impaired glucose tolerance · Blood
- 48 versus 48 with this result, out of 95 versus 94 randomized. · 3 months
- A blood concentration integrates production and removal. Fewer participants contributed IL-6 values than C-reactive protein values.
- Article and tables · Table 4, IL-6, log-scale test and back-transformed comparison at month 3

- **Input varied** · [IL-1β · promotes · Inflammation](index.html#network/mol.il1b~fn.trigger-inflammation) · The intervention targeted IL-1β. Both blood measurements address systemic inflammation, with different analysis sets. [arterial-3m-crp](EVIDENCE.md#arterial-3m-crp) · [arterial-3m-il6](EVIDENCE.md#arterial-3m-il6)
- **Input varied** · [IL-1β · can increase · IL-6](index.html#network/mol.il1b~mol.il6) · The assignment changed IL-1β signaling. Circulating IL-6 was measured downstream. No cell source was isolated. [arterial-3m-il6](EVIDENCE.md#arterial-3m-il6)
- **Response measured** · [Inflammation · can raise · CRP](index.html#network/fn.trigger-inflammation~mol.crp) · The acute-phase marker was measured in blood. This result cannot locate the affected tissue. [arterial-3m-crp](EVIDENCE.md#arterial-3m-crp)
- **Related readout** · [IL-6 · induces · CRP](index.html#network/mol.il6~mol.crp) · Both markers were reported. The experiment did not assign IL-6 or test mediation through it. [arterial-3m-crp](EVIDENCE.md#arterial-3m-crp) · [arterial-3m-il6](EVIDENCE.md#arterial-3m-il6)
- **Related readout** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · Measuring the circulating concentration alone does not establish a change in the rate of secretion. [arterial-3m-il6](EVIDENCE.md#arterial-3m-il6)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="arterial-12m"></a>
### Blood markers at twelve months of IL-1β inhibition

[Open on the network](index.html#network/experiment/arterial-12m) · People · Controlled · Randomized groups

**Condition** · Canakinumab

**Reference** · Placebo at the same visit

[Choudhury 2016](SOURCES.md#27737744) · [PMID 27737744](https://pubmed.ncbi.nlm.nih.gov/27737744/) · [DOI](https://doi.org/10.1016/j.jacc.2016.07.768) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5064025/)

> Catalog note · Table 4 reports different analysis sets by marker and visit. Its 12-month C-reactive protein ratio is 0.561, rounded to 0.56 in the text. The main vascular imaging comparisons did not show clear differences.

**Lower** · [High-sensitivity C-reactive protein at month 12](EVIDENCE.md#arterial-12m-crp)

The geometric mean ratio was 0.561 relative to placebo. 95% CI 0.414–0.758.

- Adults with atherosclerosis and type 2 diabetes or impaired glucose tolerance · Blood
- 61 versus 69 with this result, out of 95 versus 94 randomized. · 12 months
- C-reactive protein is a systemic readout. The study found no clear treatment effect on the primary vascular imaging comparisons.
- Article and tables · Table 4, C-reactive protein, back-transformed comparison at month 12 and Figure 2A

**Inconclusive** · [Circulating IL-6 at month 12](EVIDENCE.md#arterial-12m-il6)

The geometric mean ratio was 0.668 relative to placebo. 95% CI 0.411–1.084. P = 0.10.

- Adults with atherosclerosis and type 2 diabetes or impaired glucose tolerance · Blood
- 13 versus 14 with this result, out of 95 versus 94 randomized. · 12 months
- A blood concentration integrates production and removal. Few participants contributed to the late estimate. Its interval includes no difference. The trial did not establish loss of an earlier effect.
- Article and tables · Table 4, IL-6, log-scale test and back-transformed comparison at month 12

- **Input varied** · [IL-1β · promotes · Inflammation](index.html#network/mol.il1b~fn.trigger-inflammation) · The intervention targeted IL-1β. Both blood measurements address systemic inflammation, with different analysis sets. [arterial-12m-crp](EVIDENCE.md#arterial-12m-crp) · [arterial-12m-il6](EVIDENCE.md#arterial-12m-il6)
- **Input varied** · [IL-1β · can increase · IL-6](index.html#network/mol.il1b~mol.il6) · The assignment changed IL-1β signaling. Circulating IL-6 was measured downstream. No cell source was isolated. [arterial-12m-il6](EVIDENCE.md#arterial-12m-il6)
- **Response measured** · [Inflammation · can raise · CRP](index.html#network/fn.trigger-inflammation~mol.crp) · The acute-phase marker was measured in blood. This result cannot locate the affected tissue. [arterial-12m-crp](EVIDENCE.md#arterial-12m-crp)
- **Related readout** · [IL-6 · induces · CRP](index.html#network/mol.il6~mol.crp) · Both markers were reported. The experiment did not assign IL-6 or test mediation through it. [arterial-12m-crp](EVIDENCE.md#arterial-12m-crp) · [arterial-12m-il6](EVIDENCE.md#arterial-12m-il6)
- **Related readout** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · Measuring the circulating concentration alone does not establish a change in the rate of secretion. [arterial-12m-il6](EVIDENCE.md#arterial-12m-il6)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="nasal-signals"></a>
### What changed in nasal fluid after allergen exposure?

[Open on the network](index.html#network/experiment/nasal-signals) · People · Over time · Repeated sampling

**Condition** · After nasal allergen exposure on each of two visits

**Reference** · The same visit after diluent and before allergen

[Pantin 2019](SOURCES.md#31191044) · [PMID 31191044](https://pubmed.ncbi.nlm.nih.gov/31191044/) · [DOI](https://doi.org/10.2147/CPAA.S184404) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6521845/)

> Catalog note · The same adults completed two visits. Figure 3 uses the main immunoassay. The second platform in Figure 4 involved only the asthma subgroup.

**Higher** · [IL-5 in nasal secretions](EVIDENCE.md#nasal-il5)

IL-5 increased at both visits. It was undetectable before exposure and detectable at eight hours in 12 people on the first visit and 16 on the second. The authors report an increase at each visit. The eight-hour intraclass correlation was 0.64 across visits.

- Adults with allergic rhinitis, 12 with and 12 without asthma · Nasal secretions
- 24 people at two visits. The same people contributed to both visits. · Before exposure and over eight hours at each visit
- The counts describe detection. An assay threshold cannot distinguish low concentrations from true absence. The repeatability statistic is not an effect size.
- Article results and figures · Figure 3A, nasal cytokines and Table S6

**Higher** · [CXCL8 in nasal secretions](EVIDENCE.md#nasal-cxcl8)

CXCL8 was detectable in everyone before and after exposure. Concentrations increased at both visits and were highest at six and eight hours. The authors report an increase at both visits. Intraclass correlations ranged from 0.51 to 0.91 across sampling times.

- Adults with allergic rhinitis, 12 with and 12 without asthma · Nasal secretions
- 24 people at two visits. The same people contributed to both visits. · Before exposure and over eight hours at each visit
- Counting only positive samples would miss the increase. The measurements do not establish recruitment of neutrophils.
- Article results and figures · Figure 3B, nasal cytokines and Table S7

**Higher** · [CCL11 in nasal secretions](EVIDENCE.md#nasal-ccl11)

Concentrations rose at both visits. Eight people had detectable CCL11 before the first exposure. After exposure it was detectable in 18 and 19 people at the two visits. The authors report an increase at both visits. Intraclass correlations ranged from 0.45 to 0.94 across time points.

- Adults with allergic rhinitis, 12 with and 12 without asthma · Nasal secretions
- 24 people at two visits. The same people contributed to both visits. · Before exposure and over eight hours at each visit
- The after-exposure counts do not give the number of people who changed from negative to positive. No matched eosinophil migration count is implied.
- Article results and figures · Figure 3C, nasal cytokines and Table S8

- **Response measured** · [Mediator release · can include · IL-5](index.html#network/fn.release-mediators~mol.il5) · The late IL-5 result concerns detectable protein in fluid. [nasal-il5](EVIDENCE.md#nasal-il5)
- **Response measured** · [Mediator release · can include · CXCL8](index.html#network/fn.release-mediators~mol.cxcl8) · The concentration rose despite unchanged detection frequency. [nasal-cxcl8](EVIDENCE.md#nasal-cxcl8)
- **Response measured** · [Mediator release · can include · CCL11](index.html#network/fn.release-mediators~mol.ccl11) · The response was measured in the nasal compartment. [nasal-ccl11](EVIDENCE.md#nasal-ccl11)
- **Response measured** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · The panel sampled soluble responses. There was no separate control visit and no direct estimate of secretion rate. [nasal-il5](EVIDENCE.md#nasal-il5) · [nasal-cxcl8](EVIDENCE.md#nasal-cxcl8) · [nasal-ccl11](EVIDENCE.md#nasal-ccl11)
- **Response measured** · [Nasal mucosa · local response · Inflammation](index.html#network/site.nasal~fn.trigger-inflammation) · The visits repeat the comparison in the same people. [nasal-il5](EVIDENCE.md#nasal-il5) · [nasal-cxcl8](EVIDENCE.md#nasal-cxcl8) · [nasal-ccl11](EVIDENCE.md#nasal-ccl11)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="nasal-symptoms"></a>
### When did nasal symptoms appear?

[Open on the network](index.html#network/experiment/nasal-symptoms) · People · Over time · Repeated sampling

**Condition** · Thirty minutes after allergen exposure

**Reference** · The same visit before allergen exposure

[Pantin 2019](SOURCES.md#31191044) · [PMID 31191044](https://pubmed.ncbi.nlm.nih.gov/31191044/) · [DOI](https://doi.org/10.2147/CPAA.S184404) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6521845/)

> Catalog note · The same adults completed two visits. Figure 3 uses the main immunoassay. The second platform in Figure 4 involved only the asthma subgroup.

**Higher** · [Nasal symptom score (NSS)](EVIDENCE.md#nasal-nss)

NSS rose at 30 minutes and then declined. The report identifies a rise at 30 minutes. The mean intraclass correlation over time points was 0.60.

- Adults with allergic rhinitis, 12 with and 12 without asthma · Nasal symptoms
- 24 adults had the NSS. The separate total nasal symptom score was available in only 18. · 30 minutes and follow-up to eight hours
- The score is a participant report. The study did not assign different mediator concentrations or show which signal caused symptoms.
- Article results and figures · Figure 2A, symptom score results and Table S1

- **Response measured** · [Nasal mucosa · local response · Inflammation](index.html#network/site.nasal~fn.trigger-inflammation) · The early symptom score and later fluid panel share participants. [nasal-nss](EVIDENCE.md#nasal-nss)
- **Related readout** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · The symptom score alone does not quantify mediator release. [nasal-nss](EVIDENCE.md#nasal-nss)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="gout-urate"></a>
### Did urate alone increase released IL-1β in either group?

[Open on the network](index.html#network/experiment/gout-urate) · Cell assays · Controlled · Parallel conditions

**Condition** · Blood cells exposed to urate crystals alone

**Reference** · Medium alone within each donor group

[Mylona 2012](SOURCES.md#22762240) · [PMID 22762240](https://pubmed.ncbi.nlm.nih.gov/22762240/) · [DOI](https://doi.org/10.1186/ar3898) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3580550/)

> Catalog note · The result here is for urate crystals alone. The paper also reports combinations with other stimuli. Do not transfer a combined response to this condition.

**No response detected** · [Release of IL-1β into the culture fluid](EVIDENCE.md#gout-urate-alone)

The authors found no induction of IL-1β with crystals alone in either group. No interval for induction was given. Figure 3 compares donor groups as well. Its marked P values concern those between-group tests.

- People with primary gout outside a flare and healthy donors · Peripheral blood mononuclear cell culture fluid
- 18 people with gout and 12 healthy donors. Repeated wells do not add donors. · 24 hours
- Secreted protein and intracellular precursor are distinct. This result does not rule out responses under other conditions or identify which processing step was limiting.
- Article results and figures · Figure 3A, Results on exposure to urate alone and abstract

- **Response measured** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · The experiment measured released protein in the culture fluid. [gout-urate-alone](EVIDENCE.md#gout-urate-alone)
- **Related readout** · [Urate · can raise precursor · IL-1β](index.html#network/mol.urate~mol.il1b) · A release assay cannot establish whether intracellular precursor accumulated. [gout-urate-alone](EVIDENCE.md#gout-urate-alone)
- **Related readout** · [Urate · crystal signal · Inflammasome](index.html#network/mol.urate~mol.inflammasome) · This comparison did not measure assembly of an inflammasome. [gout-urate-alone](EVIDENCE.md#gout-urate-alone)
- **Related readout** · [Inflammasome · helps mature · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · The measured output does not isolate the processing step. [gout-urate-alone](EVIDENCE.md#gout-urate-alone)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="il5-sites"></a>
### What changed in blood, marrow and airway tissue?

[Open on the network](index.html#network/experiment/il5-sites) · People · Controlled · Randomized groups

**Condition** · IL-5 blockade with mepolizumab

**Reference** · Placebo in mild asthma

[Flood-Page 2003](SOURCES.md#12406833) · [PMID 12406833](https://pubmed.ncbi.nlm.nih.gov/12406833/) · [DOI](https://doi.org/10.1164/rccm.200208-789OC)

> Catalog note · The original report gives 11 assigned mepolizumab and 13 placebo in Table 1. The companion biopsy paper reuses specimens but lists 11 per arm. Counts for each specimen are not inferred from assignment.

> Checked against · [Original trial, Tables 1 and 2](https://academic.oup.com/ajrccm/article-abstract/167/2/199/8519782) · [Companion biopsy analysis](https://www.jci.org/articles/view/17974)

**Lower** · [Airway tissue eosinophils](EVIDENCE.md#il5-airway)

The median fall from baseline in the treated group was 55%. Interquartile range 29–89% in the treated group. P = 0.009 for comparison with placebo.

- Participants with mild asthma in a 20-week trial · Airway tissue
- 11 versus 13 assigned, all 24 completed. Sample counts per measurement are not specified here. · Change from baseline at week 10 of the 20-week study
- The percentage is a within-group summary. The count is from a tissue sample. Eosinophils were still present after treatment.
- Article and table excerpts · Table 1 for groups and Bronchial Mucosal Inflammation, Table 2 and Figure 4A

**Lower** · [Eosinophil fraction in marrow](EVIDENCE.md#il5-marrow)

The median fall from baseline in the treated group was 52%. Interquartile range 45–76% in the treated group. P = 0.003 for comparison with placebo.

- Participants with mild asthma in a 20-week trial · Bone marrow
- 11 versus 13 assigned, all 24 completed. Sample counts per measurement are not specified here. · Change from baseline at week 10 of the 20-week study
- The percentage is a within-group summary. Marrow abundance alone does not give the production rate or the rate of exit to blood.
- Article and table excerpts · Table 1 for groups and Bone Marrow Cells, Table 2

**Lower** · [Blood eosinophil count](EVIDENCE.md#il5-blood)

The median fall from baseline in the treated group was 100%. For 67–100%, the Results say interquartile range. The abstract says range in the treated group. P = 0.02 for comparison with placebo.

- Participants with mild asthma in a 20-week trial · Peripheral blood
- 11 versus 13 assigned, all 24 completed. Sample counts per measurement are not specified here. · Change from baseline at week 10 of the 20-week study
- The percentage is a within-group summary. The median reached a 100% decrease. The range shows that participants differed, and the airway result was smaller.
- Article and table excerpts · Table 1 for groups and Peripheral Blood Eosinophils and Basophils, week 10 and Figure 2

- **Input varied** · [IL-5 · supports abundance · Eosinophil](index.html#network/mol.il5~cell.eosinophil) · The investigators varied IL-5 blockade. All three outcomes fell relative to placebo. The percentages describe changes within the treated arm. The report supplies no test of differences between compartments. [il5-airway](EVIDENCE.md#il5-airway) · [il5-marrow](EVIDENCE.md#il5-marrow) · [il5-blood](EVIDENCE.md#il5-blood)
- **Response measured** · [Eosinophil · found in · Respiratory tract](index.html#network/cell.eosinophil~site.airway) · The tissue measurement differs from recovery in airway fluid. [il5-airway](EVIDENCE.md#il5-airway)
- **Response measured** · [Eosinophil · can accumulate in · Bronchial lining](index.html#network/cell.eosinophil~site.bronchial) · The companion report identifies the airway biopsy site. [il5-airway](EVIDENCE.md#il5-airway)
- **Response measured** · [Eosinophil · circulates in · Blood](index.html#network/cell.eosinophil~site.blood) · A circulating count cannot substitute for a local count. [il5-blood](EVIDENCE.md#il5-blood)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="il5-regions"></a>
### How much of the airway response remained?

[Open on the network](index.html#network/experiment/il5-regions) · People · Over time · Before and after

**Condition** · Repeat allergen response after mepolizumab

**Reference** · Initial allergen response in the same ten people

[Kelly 2017](SOURCES.md#28862877) · [PMID 28862877](https://pubmed.ncbi.nlm.nih.gov/28862877/) · [DOI](https://doi.org/10.1164/rccm.201611-2234OC) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5736971/)

> Catalog note · Of 38 people enrolled for screening, ten completed this comparison after selection for an eosinophil response. Their own earlier response served as reference.

**Lower** · [Eosinophil fraction in the higher exposure segment](EVIDENCE.md#eos-higher)

Median eosinophil fractions were 31% after treatment versus 73% before. The median fall in counts per mL was 84%. Ranges were 4–49% and 52–81%. P ≤ 0.001 refers to the difference in challenge-induced changes before and after treatment.

- Ten adults selected for an airway eosinophil response · Airway lavage fluid
- Ten selected responders from 38 screened. The two regions belong to the same participants. · 48 hours after each challenge
- The fractions and counts per volume have different denominators. Participants were selected on the earlier response. Time effects and regression toward the mean remain possible.
- Article results and figures · Figure 3A and B and Results on circulating and airway eosinophils

**Lower** · [Eosinophil fraction in the lower exposure segment](EVIDENCE.md#eos-lower)

Median eosinophil fractions were 5% after treatment versus 24% before. The median fall in counts per mL was 62%. Ranges were 2–31% and 5–49%. P ≤ 0.001 refers to the difference in challenge-induced changes before and after treatment.

- Ten adults selected for an airway eosinophil response · Airway lavage fluid
- Ten selected responders from 38 screened. The two regions belong to the same participants. · 48 hours after each challenge
- The fractions and counts per volume have different denominators. Participants were selected on the earlier response. Time effects and regression toward the mean remain possible.
- Article results and figures · Figure 3A and B and Results on circulating and airway eosinophils

- **Input varied** · [IL-5 · supports abundance · Eosinophil](index.html#network/mol.il5~cell.eosinophil) · Investigators changed IL-5 signaling between visits without a concurrent placebo group. Both samples came from the same ten people. [eos-higher](EVIDENCE.md#eos-higher) · [eos-lower](EVIDENCE.md#eos-lower)
- **Response measured** · [Eosinophil · found in · Respiratory tract](index.html#network/cell.eosinophil~site.airway) · The two lung segments had different exposures. The estimates describe recovery of cells in fluid, not the density of cells in a biopsy. [eos-higher](EVIDENCE.md#eos-higher) · [eos-lower](EVIDENCE.md#eos-lower)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="il5-local"></a>
### Did other airway measurements tell the same story?

[Open on the network](index.html#network/experiment/il5-local) · People · Controlled · Randomized groups

**Condition** · IL-5 blockade with mepolizumab

**Reference** · Placebo in the same mild asthma trial

[Flood-Page 2003](SOURCES.md#12406833) · [PMID 12406833](https://pubmed.ncbi.nlm.nih.gov/12406833/) · [DOI](https://doi.org/10.1164/rccm.200208-789OC)

> Catalog note · The original report gives 11 assigned mepolizumab and 13 placebo in Table 1. The companion biopsy paper reuses specimens but lists 11 per arm. Counts for each specimen are not inferred from assignment.

> Checked against · [Original trial, Tables 1 and 2](https://academic.oup.com/ajrccm/article-abstract/167/2/199/8519782) · [Companion biopsy analysis](https://www.jci.org/articles/view/17974)

**Inconclusive** · [Eosinophils recovered in airway washings](EVIDENCE.md#il5-fluid)

The median decrease within the treatment group was 79%. The comparison with placebo was inconclusive. Interquartile range 43–99% for the treated group. P = 0.4 versus placebo.

- Adults in the same anti-IL-5 trial as the blood and tissue counts · Bronchoalveolar lavage fluid
- 11 versus 13 assigned, all 24 completed. Sample counts per measurement are not specified here. · Baseline to week 10
- A large change in one group alone does not establish a treatment effect. The tissue count in the same study used a different sample.
- Article and table excerpts · Results on BALF eosinophils and Table 2

**No clear difference** · [Staining for major basic protein in bronchial tissue](EVIDENCE.md#il5-deposits)

The change in staining did not differ clearly from placebo, even though the number of intact eosinophils fell. Table 2 reports P = 0.16 between groups. No interval for the difference was extracted.

- Adults in the same anti-IL-5 trial as the blood and tissue counts · Bronchial mucosal biopsy
- 11 versus 13 assigned, all 24 completed. Sample counts per measurement are not specified here. · Baseline to week 10
- The stain can detect released and intracellular material. It cannot be used as a count of intact cells.
- Article and table excerpts · Results on bronchial mucosal inflammation, Figure 4B and Table 2, high-affinity staining

- **Input varied** · [IL-5 · supports abundance · Eosinophil](index.html#network/mol.il5~cell.eosinophil) · The intervention varied IL-5 blockade. The fluid result remained uncertain despite the large within-group change. [il5-fluid](EVIDENCE.md#il5-fluid)
- **Response measured** · [Eosinophil · found in · Respiratory tract](index.html#network/cell.eosinophil~site.airway) · This sample represents cells recovered in fluid. The separate biopsy counted cells in tissue. [il5-fluid](EVIDENCE.md#il5-fluid)
- **Related readout** · [Eosinophil · can accumulate in · Bronchial lining](index.html#network/cell.eosinophil~site.bronchial) · The protein stain includes deposited material and cannot identify how many intact cells remain. [il5-deposits](EVIDENCE.md#il5-deposits)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="urate-panel"></a>
### Did the form of urate matter for all the proteins?

[Open on the network](index.html#network/experiment/urate-panel) · Human samples · Controlled · Paired samples

**Condition** · Crystalline and dissolved urate, each evaluated separately

**Reference** · The corresponding vehicle control in blood from the same donors

[Brovold 2019](SOURCES.md#31324844) · [PMID 31324844](https://pubmed.ncbi.nlm.nih.gov/31324844/) · [DOI](https://doi.org/10.1038/s41598-019-46935-w) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6642259/)

**Mixed** · [Release of inflammatory proteins according to the physical state of urate](EVIDENCE.md#urate-protein)

The crystal comparison showed higher TNF-α and IL-8. Soluble urate showed no clear difference in the panel. 95% CI for crystal minus control, 5 to 724 fg/mL for TNF-α and 1,008 to 2,092 fg/mL for IL-8. Adjusted P = 0.047 and 0.0002.

- Healthy male blood donors · Whole blood
- Paired samples from eight donors for protein release · Early response. The Results give four hours and the Figure 4 legend gives five hours for the protein panel.
- IL-1β varied widely. This short whole-blood comparison does not test the effect of prolonged exposure on a later response.
- Article and tables · Results on cytokine release and Figure 4A–E, including the timing in the legend

- **Input varied** · [Urate · crystal can signal · Injury sensing](index.html#network/mol.urate~fn.sense-injury) · Investigators changed the form of urate and measured downstream inflammatory proteins. The result cannot identify a receptor. [urate-protein](EVIDENCE.md#urate-protein)
- **Response measured** · [Injury sensing · can initiate · Inflammation](index.html#network/fn.sense-injury~fn.trigger-inflammation) · The panel included both increased and inconclusive responses to a sterile inflammatory signal. [urate-protein](EVIDENCE.md#urate-protein)
- **Response measured** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · The paired study measured extracellular inflammatory proteins in the same donors. Concentration is a readout of the response, without a direct measure of the secretion rate. [urate-protein](EVIDENCE.md#urate-protein)
- **Response measured** · [Mediator release · can include · TNF](index.html#network/fn.release-mediators~mol.tnf) · TNF-α was higher with the crystal condition. The comparison concerns material outside the cells. [urate-protein](EVIDENCE.md#urate-protein)
- **Response measured** · [Mediator release · can include · CXCL8](index.html#network/fn.release-mediators~mol.cxcl8) · IL-8, also called CXCL8, increased in the crystal comparison. It shares the donor samples used for TNF-α. [urate-protein](EVIDENCE.md#urate-protein)
- **Response measured** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · The panel included IL-1β, which varied widely with no clear difference. The direction for the panel is mixed. [urate-protein](EVIDENCE.md#urate-protein)
- **Related readout** · [Urate · crystal signal · Inflammasome](index.html#network/mol.urate~mol.inflammasome) · Released proteins cannot show whether a particular signaling complex assembled. [urate-protein](EVIDENCE.md#urate-protein)

Related questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="selno-blood"></a>
### Did inhibiting NLRP3 change the response of blood cells?

[Open on the network](index.html#network/experiment/selno-blood) · People · Controlled · Randomized groups

**Condition** · Selnoflast, an inhibitor of NLRP3

**Reference** · Placebo with the same blood assessment

[Klughammer 2023](SOURCES.md#37962000) · [PMID 37962000](https://pubmed.ncbi.nlm.nih.gov/37962000/) · [DOI](https://doi.org/10.1002/ctm2.1471) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10644327/)

> Catalog note · All 19 randomized adults completed the study. Blood and colon measurements came from the same short trial. The groups differed in mean age and sex distribution. Change in an experimental readout cannot establish clinical benefit.

**Lower** · [IL-1β release in a whole-blood assay](EVIDENCE.md#selno-blood)

In the selnoflast arm, mean inhibition exceeded 95% in the initial period and was 91.2% just before the next administration on day 2. The authors saw no inhibition on placebo. The text gives SD 3.4 percentage points for the 91.2% figure. The plot shows standard errors of percentage change from baseline. No interval for the between-arm difference was reported.

- Adults with moderate to severe active ulcerative colitis at a single German center · Whole blood tested ex vivo
- 13 assigned selnoflast and six placebo. The figure does not give a separate denominator at each time. · First treatment day to the start of day 2, with further samples during treatment
- Inhibition is expressed as a positive reduction in the text. Figure 4 plots the corresponding negative change. This is a blood assay and does not measure how much mature IL-1β was present in the colon.
- Article results and figures · Pharmacodynamic results and Figure 4, with activation and release measured in blood

- **Input varied** · [Inflammasome · helps mature · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · Assignment targeted the NLRP3 type of inflammasome. The study measured released IL-1β. It did not separately measure assembly, cleavage of the precursor or the contribution of other inflammasomes. [selno-blood](EVIDENCE.md#selno-blood)
- **Related readout** · [NLRP3 · sensor in · Inflammasome](index.html#network/mol.nlrp3~mol.inflammasome) · The drug targeted the sensor. The assay did not measure the presence or structure of the complex. [selno-blood](EVIDENCE.md#selno-blood)
- **Response measured** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · The assay compared changes in extracellular IL-1β. Plasma measurements answer a different question. [selno-blood](EVIDENCE.md#selno-blood)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="selno-plasma"></a>
### Was the same change apparent in circulating markers?

[Open on the network](index.html#network/experiment/selno-plasma) · People · Controlled · Randomized groups

**Condition** · Circulating markers during selnoflast treatment

**Reference** · Circulating markers on placebo

[Klughammer 2023](SOURCES.md#37962000) · [PMID 37962000](https://pubmed.ncbi.nlm.nih.gov/37962000/) · [DOI](https://doi.org/10.1002/ctm2.1471) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10644327/)

> Catalog note · All 19 randomized adults completed the study. Blood and colon measurements came from the same short trial. The groups differed in mean age and sex distribution. Change in an experimental readout cannot establish clinical benefit.

**Inconclusive** · [Unstimulated plasma IL-1β](EVIDENCE.md#selno-plasma)

Plasma IL-1β was below the limit of quantification. No quantitative contrast between the groups was possible from these data.

- Adults with moderate to severe active ulcerative colitis at a single German center · Plasma and circulating markers
- 13 assigned selnoflast and six placebo. No separate count of quantifiable samples by visit was reported. · Seven-day comparison
- Below quantification does not imply absence. The experimental response in stimulated blood came from a separate assay in this trial.
- Article results and figures · Pharmacodynamic results on blood markers, paragraph describing Figure 5

**Inconclusive** · [Change in circulating C-reactive protein](EVIDENCE.md#selno-crp)

The mean changes were −1.8 and +0.51 mg/L, respectively. SDs were 3.65 and 1.43 mg/L. The authors attribute much of the decrease to one outlier.

- Adults with moderate to severe active ulcerative colitis at a single German center · Plasma and circulating markers
- 13 assigned selnoflast and six placebo. The text does not give an assay-specific sample count. · Baseline to day 7
- These are changes on the original scale from the text. Figure 5 uses log2 fold change. The result does not locate the source of inflammation.
- Article results and figures · Pharmacodynamic results on blood markers, paragraph describing Figure 5

- **Related readout** · [Inflammasome · helps mature · IL-1β](index.html#network/mol.inflammasome~mol.il1b) · Plasma levels were below the quantification limit. The investigators could not estimate a processing effect in plasma. [selno-plasma](EVIDENCE.md#selno-plasma)
- **Related readout** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · A circulating concentration below the quantification limit provides no estimate of the secretion rate. [selno-plasma](EVIDENCE.md#selno-plasma)
- **Response measured** · [Inflammation · can raise · CRP](index.html#network/fn.trigger-inflammation~mol.crp) · The same trial measured C-reactive protein. An influential observation limits interpretation of the mean change. [selno-crp](EVIDENCE.md#selno-crp)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="selno-tissue"></a>
### What changed in biopsies from the same trial?

[Open on the network](index.html#network/experiment/selno-tissue) · People · Controlled · Randomized groups

**Condition** · Sigmoid biopsy results during selnoflast treatment

**Reference** · Biopsy results on placebo

[Klughammer 2023](SOURCES.md#37962000) · [PMID 37962000](https://pubmed.ncbi.nlm.nih.gov/37962000/) · [DOI](https://doi.org/10.1002/ctm2.1471) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10644327/)

> Catalog note · All 19 randomized adults completed the study. Blood and colon measurements came from the same short trial. The groups differed in mean age and sex distribution. Change in an experimental readout cannot establish clinical benefit.

**Inconclusive** · [IL-1-responsive transcript pattern in the colon](EVIDENCE.md#selno-signature)

Mean log2 changes in the tissue signature were −1.14 with selnoflast and +0.38 with placebo. SDs were 1.8 and 3.26, respectively. No interval for the between-group difference was extracted.

- Adults with moderate to severe active ulcerative colitis at a single German center · Sigmoid colon biopsies
- 13 assigned selnoflast and six placebo. An individual signature summarized eight genes. The gene count is not the number of participants. · Baseline to day 7
- The authors considered the tissue evidence weak. The signature was used because active tissue IL-1β could not be measured directly. A change in blood need not be reproduced here.
- Article results and figures · Results on the IL-1 gene signature and Figure 6

**Inconclusive** · [Neutrophils in colon tissue](EVIDENCE.md#selno-neutrophils)

The mean change on selnoflast was −13.23 cells/mm². Neither arm showed a clear reduction. The SD in the treated group was 140.76 cells/mm². A numerical placebo mean and an interval for the difference were not presented.

- Adults with moderate to severe active ulcerative colitis at a single German center · Sigmoid colon biopsies
- 13 assigned selnoflast and six placebo. The paper describes a fall in three of the 13 treated participants. · Baseline to day 7
- Some individuals had large changes. The summary cannot establish either equivalence or a difference between treatments. The authors did not show the individual values.
- Article results and figures · Results on histology and neutrophils in sigmoid colon tissue, paragraph before the gene signature

- **Response measured** · [Inflammation · tissue site · Colon](index.html#network/fn.trigger-inflammation~site.colon) · The biopsies yielded two measures of local inflammation. The tissue response remained uncertain despite a large blood assay response in the same trial. [selno-signature](EVIDENCE.md#selno-signature) · [selno-neutrophils](EVIDENCE.md#selno-neutrophils)
- **Response measured** · [Colon · can contain · Neutrophil](index.html#network/site.colon~cell.neutrophil) · Cells per tissue area measure local density. The study gives an arm-level summary without showing individual counts. [selno-neutrophils](EVIDENCE.md#selno-neutrophils)
- **Related readout** · [IL-1β · promotes · Inflammation](index.html#network/mol.il1b~fn.trigger-inflammation) · A downstream transcriptional signature cannot establish the amount of active IL-1β or the specificity of its effects. [selno-signature](EVIDENCE.md#selno-signature)
- **Related readout** · [Gut regulation · tissue site · Colon](index.html#network/fn.regulate-intestinal-inflammation~site.colon) · The tissue readouts describe inflammation. They cannot attribute regulation to a specific intestinal cell type. [selno-signature](EVIDENCE.md#selno-signature) · [selno-neutrophils](EVIDENCE.md#selno-neutrophils)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)

<a id="vaccine-early"></a>
### How early did circulating proteins change?

[Open on the network](index.html#network/experiment/vaccine-early) · People · Over time · Before and after

**Condition** · One day after a first vaccination

**Reference** · Baseline in the same formulation groups

[Burny 2017](SOURCES.md#28855902) · [PMID 28855902](https://pubmed.ncbi.nlm.nih.gov/28855902/) · [DOI](https://doi.org/10.3389/fimmu.2017.00943) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5557780/)

> Catalog note · The trial involved 14 centers. The transcript measurements came from a subset at one center in Gosselies, Belgium. The other measurements cover a broader group.

**Higher** · [Serum IL-6 and TNF-α fold changes](EVIDENCE.md#adjuvant-signal)

Across groups, IL-6 rose 1.6- to 4-fold and TNF-α rose 1.7- to 2-fold. The ranges span formulations. They are not confidence intervals.

- Healthy adults aged 18–45 without prior hepatitis B immunity · Serum
- 291 in the per-protocol innate cohort across five groups, drawn from 713 vaccinated participants · One day after first vaccination relative to baseline
- These transient systemic changes cannot identify which cells or receptors initiated the response.
- Article and tables · Table 1, Figure 3 and cytokine response text citing Figure S1B

- **Response measured** · [Inflammation · can increase · IL-6](index.html#network/fn.trigger-inflammation~mol.il6) · The reported fold changes span five formulations in a nested cohort. This comparison uses each group’s own baseline. [adjuvant-signal](EVIDENCE.md#adjuvant-signal)
- **Related readout** · [Repeat response · can modify · Inflammation](index.html#network/fn.distinguish-repeated~fn.trigger-inflammation) · These are first-dose measurements. An increase cannot establish an altered response on subsequent exposure. [adjuvant-signal](EVIDENCE.md#adjuvant-signal)

Related questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Early inflammatory signals](ATLAS.md#early-signals)

[Back to Sensing](#f03) · [All experiments](EXPERIMENTS.md)


<a id="f04"></a>
## F04 · Cell traffic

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

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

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
- **Related readout** · [Endothelial cell · lines · Lymphatic vessel](index.html#network/cell.endothelium~site.lymphatic) · The vessel lining was the model. The experiment measured cell passage across it, not formation of a lymphatic vessel or a change of endothelial identity. [lymph-passage](EVIDENCE.md#lymph-passage)
- **Related readout** · [ICAM-1 · supports · Recruitment](index.html#network/mol.icam1~fn.recruit-cells-into-tissue) · The direction here is toward lymph. Blood-to-tissue recruitment has a different starting point. [lymph-passage](EVIDENCE.md#lymph-passage)
- **Related readout** · [Dendritic cell · migrates to · Draining node](index.html#network/cell.dc~site.node) · Crossing a lining is one stage of the route to a node. The study did not count human cells arriving at the node. [lymph-passage](EVIDENCE.md#lymph-passage)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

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

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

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

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="tnf-steps"></a>
### Attaching to a lining and crossing it

[Open on the network](index.html#network/experiment/tnf-steps) · Cell assays · Controlled · Parallel conditions

**Condition** · Endothelial cultures exposed to TNF

**Reference** · Unstimulated cultures under the same static conditions

[McGettrick 2010](SOURCES.md#20518822) · [PMID 20518822](https://pubmed.ncbi.nlm.nih.gov/20518822/) · [DOI](https://doi.org/10.1111/j.1365-2567.2010.03307.x) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992690/)

> Catalog note · The static comparisons in Figures 1 and 3 use different observation times and stimuli for neutrophils and lymphocytes. Flow experiments elsewhere in the article address a different setting.

**Higher** · [Percentage of neutrophils adhering to the lining](EVIDENCE.md#flowless-adhesion)

More neutrophils attached after TNF exposure. ANOVA for TNF, P &lt; 0.05. The graph shows means and standard errors.

- Human blood leukocytes tested with endothelial cells and, in selected conditions, skin or joint fibroblasts · Human endothelial cultures
- Three or four independent experiments in Figure 1. The denominator was the number of neutrophils added. · 2 hours
- The adhesion fraction uses all added cells. It gives no count of cells that reached the other side.
- Article results and figures · Figure 1a and first Results paragraph

**Higher** · [Percentage of added neutrophils crossing the layer](EVIDENCE.md#flowless-transit)

More neutrophils crossed the layer after TNF exposure. ANOVA for TNF, P &lt; 0.05. No numerical interval for the difference was extracted.

- Human blood leukocytes tested with endothelial cells and, in selected conditions, skin or joint fibroblasts · Human endothelial cultures
- Three or four independent experiments in Figure 1. The denominator was the number of neutrophils added. · 2 hours
- The percentage uses cells added, not only cells that attached. Movement across this model cannot establish tissue entry in a person.
- Article results and figures · Figure 1b and first Results paragraph

- **Input varied** · [TNF · can aid recruitment · Recruitment](index.html#network/mol.tnf~fn.recruit-cells-into-tissue) · The authors compared TNF exposure with no added TNF across the culture conditions. [flowless-adhesion](EVIDENCE.md#flowless-adhesion) · [flowless-transit](EVIDENCE.md#flowless-transit)
- **Response measured** · [Endothelial cell · controls passage · Recruitment](index.html#network/cell.endothelium~fn.recruit-cells-into-tissue) · Adhesion and crossing each used the cells added as denominator. Neither is conditional on the other. [flowless-adhesion](EVIDENCE.md#flowless-adhesion) · [flowless-transit](EVIDENCE.md#flowless-transit)
- **Response measured** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · The second panel measured actual neutrophil passage across a model layer. [flowless-transit](EVIDENCE.md#flowless-transit)
- **Related readout** · [ICAM-1 · supports · Recruitment](index.html#network/mol.icam1~fn.recruit-cells-into-tissue) · This TNF comparison alone cannot isolate adhesion through ICAM-1. [flowless-adhesion](EVIDENCE.md#flowless-adhesion) · [flowless-transit](EVIDENCE.md#flowless-transit)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="stroma-neutrophils"></a>
### Did fibroblasts alter neutrophil passage?

[Open on the network](index.html#network/experiment/stroma-neutrophils) · Cell assays · Controlled · Parallel conditions

**Condition** · Endothelium with skin or joint fibroblasts

**Reference** · Endothelium alone at the same stage

[McGettrick 2010](SOURCES.md#20518822) · [PMID 20518822](https://pubmed.ncbi.nlm.nih.gov/20518822/) · [DOI](https://doi.org/10.1111/j.1365-2567.2010.03307.x) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992690/)

> Catalog note · The static comparisons in Figures 1 and 3 use different observation times and stimuli for neutrophils and lymphocytes. Flow experiments elsewhere in the article address a different setting.

**No clear difference** · [Fraction of added neutrophils crossing the layer](EVIDENCE.md#stroma-neutrophils)

There was no clear effect of fibroblasts on neutrophil passage with or without TNF in this comparison. The authors report no significant fibroblast effect in Figure 1b. They give no interval for a difference.

- Human blood leukocytes tested with endothelial cells and, in selected conditions, skin or joint fibroblasts · Human endothelial cultures
- Three or four independent experiments in Figure 1. The denominator was the number of neutrophils added. · 2-hour observation after one day of co-culture
- This factorial comparison shares its measurements with the TNF analysis. The longer co-culture in Figure 1c gave a different, uncertain estimate.
- Article results and figures · Figure 1b, caption and opening Results paragraph

- **Input varied** · [Fibroblast · can alter passage · Recruitment](index.html#network/cell.fibroblast~fn.recruit-cells-into-tissue) · Fibroblast presence was varied within the same experiment used to assess TNF. [stroma-neutrophils](EVIDENCE.md#stroma-neutrophils)
- **Response measured** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · The measured outcome was passage of neutrophils in a static model. [stroma-neutrophils](EVIDENCE.md#stroma-neutrophils)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="stroma-lymphocytes"></a>
### Fibroblasts and lymphocyte passage

[Open on the network](index.html#network/experiment/stroma-lymphocytes) · Cell assays · Controlled · Parallel conditions

**Condition** · Stimulated endothelial cultures with skin or joint fibroblasts

**Reference** · Stimulated endothelium alone

[McGettrick 2010](SOURCES.md#20518822) · [PMID 20518822](https://pubmed.ncbi.nlm.nih.gov/20518822/) · [DOI](https://doi.org/10.1111/j.1365-2567.2010.03307.x) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992690/)

> Catalog note · The static comparisons in Figures 1 and 3 use different observation times and stimuli for neutrophils and lymphocytes. Flow experiments elsewhere in the article address a different setting.

**Lower** · [Fraction of blood lymphocytes crossing the layers](EVIDENCE.md#stroma-lymphocytes)

Fewer lymphocytes migrated in the presence of fibroblasts. Both CD4 and CD8 subsets showed this pattern. Overall fibroblast effect on migration in the stimulated panel, P &lt; 0.05 by ANOVA. This is not a separate P value for each subset.

- Human blood leukocytes tested with endothelial cells and, in selected conditions, skin or joint fibroblasts · Human endothelial cultures
- Three independent experiments. The percentages use the added lymphocytes or the specified CD4 or CD8 subset. · 24-hour observation
- The cell types, exposure and observation window differ from the neutrophil experiment. The assay includes passage through the culture support.
- Article results and figures · Figure 3d, identified as the stimulated migration panel in the caption, and the paragraph comparing CD4 and CD8 subsets

- **Input varied** · [Fibroblast · can alter passage · Recruitment](index.html#network/cell.fibroblast~fn.recruit-cells-into-tissue) · This comparison varied fibroblasts and measured lymphocyte migration. The neutrophil assay had a different duration. [stroma-lymphocytes](EVIDENCE.md#stroma-lymphocytes)
- **Response measured** · [Endothelial cell · controls passage · Recruitment](index.html#network/cell.endothelium~fn.recruit-cells-into-tissue) · The result includes movement through the culture assembly. It cannot localize the entire effect to the endothelial layer. [stroma-lymphocytes](EVIDENCE.md#stroma-lymphocytes)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="icam-crossing"></a>
### When ICAM-1 availability changed

[Open on the network](index.html#network/experiment/icam-crossing) · Cell assays · Controlled · Parallel conditions

**Condition** · Greater ICAM-1 blockade on the endothelial layer

**Reference** · Lesser blockade on the same type of substrate

[Stroka 2011](SOURCES.md#21652678) · [PMID 21652678](https://pubmed.ncbi.nlm.nih.gov/21652678/) · [DOI](https://doi.org/10.1182/blood-2010-11-321125) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3156049/)

> Catalog note · The ICAM-1 antibody comparison is described in Results with a pointer to supplemental Figure 1. It is recorded qualitatively from that passage. The substrate comparison is in the main figures.

**Lower** · [Fraction of neutrophils crossing the endothelial layer](EVIDENCE.md#icam-passage)

The authors report a decreasing fraction crossing as ICAM-1 blockade increased across the substrates tested. The text gives a direction without a numerical difference or interval.

- Human neutrophils and umbilical vein endothelial cells · Activated human endothelial monolayers
- Neutrophils observed on each substrate. The description of the supplementary comparison gives no donor denominator. · During the migration assay. The separate endpoint time for this contrast was not specified in the Results text.
- This comparison concerns the contribution of ICAM-1 to passage. It does not isolate the earlier arrest step or estimate a change in tissue infiltration in a person.
- Article results and figures · Results subsection on ICAM-1 expression, second comparison referring to supplemental Figure 1

- **Input varied** · [ICAM-1 · supports · Recruitment](index.html#network/mol.icam1~fn.recruit-cells-into-tissue) · The study varied access to ICAM-1 and measured subsequent crossing. It did not time the arrest step separately. [icam-passage](EVIDENCE.md#icam-passage)
- **Response measured** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · The migrating cells were neutrophils crossing a cultured human monolayer. [icam-passage](EVIDENCE.md#icam-passage)
- **Response measured** · [Endothelial cell · controls passage · Recruitment](index.html#network/cell.endothelium~fn.recruit-cells-into-tissue) · This measured passage across an endothelial layer in a model of recruitment. [icam-passage](EVIDENCE.md#icam-passage)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="lining-stiffness"></a>
### Passage can change without a clear staining difference

[Open on the network](index.html#network/experiment/lining-stiffness) · Cell assays · Controlled · Parallel conditions

**Condition** · Stiffer supports beneath the lining

**Reference** · Softer supports in each panel

[Stroka 2011](SOURCES.md#21652678) · [PMID 21652678](https://pubmed.ncbi.nlm.nih.gov/21652678/) · [DOI](https://doi.org/10.1182/blood-2010-11-321125) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3156049/)

> Catalog note · The ICAM-1 antibody comparison is described in Results with a pointer to supplemental Figure 1. It is recorded qualitatively from that passage. The substrate comparison is in the main figures.

**Higher** · [Proportion of neutrophils that crossed the endothelium](EVIDENCE.md#stiff-passage)

Passage reached 91% on the stiffest support versus 51% on the softest in the reported comparison. The authors describe an increasing trend over the softer range. They give no interval for this end-to-end contrast in the text.

- Human neutrophils and umbilical vein endothelial cells · Activated human endothelial monolayers
- Fraction of neutrophils under observation. Independent donor counts for the two endpoints were not identified. · During imaging. The passage fraction approached its maximum at about 25 minutes.
- The mechanical setting was varied beneath cultured cells. The percentages cannot be read as human vessel or tissue rates.
- Article results and figures · Figures 1B and 5A, with percentages in the Discussion paragraph on mechanosensing

**No clear difference** · [Surface ICAM-1 fluorescence](EVIDENCE.md#stiff-icam)

There was no clear difference in surface ICAM-1 signal across the three supports. ANOVA P > 0.05. Figure 2B reports standard errors.

- Human neutrophils and umbilical vein endothelial cells · Activated human endothelial monolayers
- Two independent experiments, at least 20 images per experiment. Images are repeated observations. · After endothelial activation, in a separate staining assay
- The staining panel covered three stiffnesses. It did not include the softest setting of the full passage experiment. Similar staining cannot establish identical receptor function.
- Article results and figures · Figure 2A–B and Results subsection on ICAM-1 expression

- **Response measured** · [Endothelial cell · controls passage · Recruitment](index.html#network/cell.endothelium~fn.recruit-cells-into-tissue) · The substrate beneath the lining changed. Neutrophil passage was measured separately from surface fluorescence. [stiff-passage](EVIDENCE.md#stiff-passage)
- **Response measured** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · The cells were observed crossing the layer. [stiff-passage](EVIDENCE.md#stiff-passage)
- **Response measured** · [Endothelial cell · can display · ICAM-1](index.html#network/cell.endothelium~mol.icam1) · The researchers measured surface ICAM-1 across three supports in a separate assay. [stiff-icam](EVIDENCE.md#stiff-icam)
- **Related readout** · [ICAM-1 · supports · Recruitment](index.html#network/mol.icam1~fn.recruit-cells-into-tissue) · The variable here was stiffness. A different comparison in this paper varied ICAM-1 availability. [stiff-passage](EVIDENCE.md#stiff-passage) · [stiff-icam](EVIDENCE.md#stiff-icam)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="skin-tnf"></a>
### Did TNF blockade change local neutrophil concentration?

[Open on the network](index.html#network/experiment/skin-tnf) · People · Controlled · Randomized groups

**Condition** · Change after adalimumab

**Reference** · Change after placebo

[Dinh 2011](SOURCES.md#21595743) · [PMID 21595743](https://pubmed.ncbi.nlm.nih.gov/21595743/) · [DOI](https://doi.org/10.1111/j.1365-2125.2011.04020.x) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3244638/)

> Catalog note · The same EudraCT number is cited by a separate airway report. Its US registration lists a sputum endpoint. No shared participants are assumed. Table 1 lists 30, but the Results describe one unevaluable reaction.

> Checked against · [Other report citing this EudraCT number](https://pubmed.ncbi.nlm.nih.gov/25371053/)

**Lower** · [Change in log neutrophils per µL of blister fluid](EVIDENCE.md#skin-tnf-pmn)

Mean change on the log scale was −0.31 with adalimumab versus +0.18 with placebo. Group 95% CIs −0.65 to 0.03 and −0.11 to 0.46. Table 2 gives P = 0.02 for the pair. The three-group test gave P = 0.08.

- Healthy adult volunteers in a three-group study · Skin blister fluid
- Ten per group in Table 1. One of 30 volunteers lacked an evaluable reaction according to the text. The endpoint denominator is uncertain. · Day 7 minus day 1 for separate blisters, each assessed at 24 hours
- The pairwise finding deserves caution given multiple tests and the overall result. Local concentration also depends on fluid volume, retention and cell loss.
- Article and tables · Table 2, log neutrophils, change and placebo versus anti-TNF columns, and Figure 4 Results

- **Input varied** · [TNF · can aid recruitment · Recruitment](index.html#network/mol.tnf~fn.recruit-cells-into-tissue) · The trial varied TNF blockade. Blister concentrations capture net accumulation, leaving the movement step unresolved. [skin-tnf-pmn](EVIDENCE.md#skin-tnf-pmn)
- **Response measured** · [Neutrophil · counted in · Skin](index.html#network/cell.neutrophil~site.skin) · The outcome was a log concentration at a skin site. [skin-tnf-pmn](EVIDENCE.md#skin-tnf-pmn)
- **Related readout** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · The comparison did not track passage across a blood vessel. [skin-tnf-pmn](EVIDENCE.md#skin-tnf-pmn)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="skin-steroid"></a>
### Did the two cell readouts move together?

[Open on the network](index.html#network/experiment/skin-steroid) · People · Controlled · Randomized groups

**Condition** · Change after methylprednisolone

**Reference** · Change in the same placebo arm used for the TNF comparison

[Dinh 2011](SOURCES.md#21595743) · [PMID 21595743](https://pubmed.ncbi.nlm.nih.gov/21595743/) · [DOI](https://doi.org/10.1111/j.1365-2125.2011.04020.x) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3244638/)

> Catalog note · The same EudraCT number is cited by a separate airway report. Its US registration lists a sputum endpoint. No shared participants are assumed. Table 1 lists 30, but the Results describe one unevaluable reaction.

> Checked against · [Other report citing this EudraCT number](https://pubmed.ncbi.nlm.nih.gov/25371053/)

**No clear difference** · [Change in log neutrophils per µL of blister fluid](EVIDENCE.md#skin-steroid-pmn)

Mean change on the log scale was −0.11 with methylprednisolone versus +0.18 with placebo. Group 95% CIs −0.48 to 0.26 and −0.11 to 0.46. P = 0.19 between groups.

- Healthy adult volunteers in a three-group study · Skin blister fluid
- Ten per group in Table 1. One of 30 volunteers lacked an evaluable reaction according to the text. The endpoint denominator is uncertain. · Day 7 minus day 1 for separate blisters, each assessed at 24 hours
- The placebo arm also contributes to the adalimumab contrast. A difference in statistical significance cannot establish a difference between active treatments.
- Article and tables · Table 2, log neutrophils, change and placebo versus PDN columns

**Lower** · [Change in eosinophil share of recovered cells](EVIDENCE.md#skin-steroid-eos)

The eosinophil share decreased more with methylprednisolone than with placebo. The three-group test of change gave P &lt; 0.02. The Results also identify a difference from placebo.

- Healthy adult volunteers in a three-group study · Skin blister fluid
- Ten per group in Table 1. One of 30 volunteers lacked an evaluable reaction according to the text. The endpoint denominator is uncertain. · Day 7 minus day 1 for separate blisters, each assessed at 24 hours
- Eosinophils made up a small part of all cells at baseline. This percentage and the log neutrophil concentration have different units.
- Article and tables · Results on changes versus placebo and Figure 4, percentage of eosinophils

- **Response measured** · [Neutrophil · counted in · Skin](index.html#network/cell.neutrophil~site.skin) · Neutrophil concentration showed no clear difference from placebo. [skin-steroid-pmn](EVIDENCE.md#skin-steroid-pmn)
- **Response measured** · [Eosinophil · sampled in · Skin](index.html#network/cell.eosinophil~site.skin) · The investigators also measured the proportion of eosinophils in fluid. [skin-steroid-eos](EVIDENCE.md#skin-steroid-eos)
- **Related readout** · [Recruitment · can involve · Neutrophil](index.html#network/fn.recruit-cells-into-tissue~cell.neutrophil) · No individual neutrophil was tracked into the tissue. [skin-steroid-pmn](EVIDENCE.md#skin-steroid-pmn)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="skin-persistence"></a>
### Were memory T cells still detectable in skin when blood T cells were undetectable?

[Open on the network](index.html#network/experiment/skin-persistence) · People · Over time · Before and after

**Condition** · After treatment with alemtuzumab

**Reference** · Pretreatment in the same clinical series

[Clark 2012](SOURCES.md#22261031) · [PMID 22261031](https://pubmed.ncbi.nlm.nih.gov/22261031/) · [DOI](https://doi.org/10.1126/scitranslmed.3003008) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3373186/)

> Catalog note · Table I lists 18 people aged 59–86. The infection column contains one pneumonia entry. The clinical narrative describes the diagnosis as probable. The remaining skin cell analyses used subsets of this treatment series.

> Checked against · [Clark et al., author manuscript, Table I, clinical response and infections](https://pmc.ncbi.nlm.nih.gov/articles/PMC3373186/#T1) · [Clark et al., Figure 2, blood and skin lymphocytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC3373186/#F2)

**Mixed** · [Remaining skin lymphocytes when circulating T cells were undetectable](EVIDENCE.md#skin-remains)

Viable memory T cells remained in sampled skin, including both CD4 and CD8 cells, despite loss of detectable circulating T cells. Descriptive result. No interval was extracted.

- Patients with refractory leukemic cutaneous T-cell lymphoma · Blood and skin biopsies
- 18 people in the treatment series. The tissue analyses used subsets. · After treatment, response-dependent treatment length
- Some skin cells expressed markers of regulatory T cells. Phenotype and survival in the sampled sites establish neither long-term behavior nor protection.
- Article results and figures · Figure 2A–C and Results on remaining skin T cells. Table I describes the full treatment series.

- **Response measured** · [Local retention · supports · Resident memory T cell](index.html#network/fn.retain-and-organize-cells-at-a-site~cell.trm) · Memory T cells were still found in sampled skin despite loss of detectable blood T cells. This documents compartment-specific persistence, without tracking individual cells. [skin-remains](EVIDENCE.md#skin-remains)
- **Related readout** · [Recruitment · can precede · Local retention](index.html#network/fn.recruit-cells-into-tissue~fn.retain-and-organize-cells-at-a-site) · The study did not independently measure new arrivals or the rate of departure. [skin-remains](EVIDENCE.md#skin-remains)

Related questions · [Persistence in skin](ATLAS.md#resident-cells)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="skin-kinetics"></a>
### When did eosinophils accumulate in skin?

[Open on the network](index.html#network/experiment/skin-kinetics) · People · Group comparison · Donor groups

**Condition** · Nonallergic participants after a local CCL5 signal

**Reference** · Allergic participants after the same signal

[Beck 1997](SOURCES.md#9300720) · [PMID 9300720](https://pubmed.ncbi.nlm.nih.gov/9300720/) · [DOI](https://doi.org/10.4049/jimmunol.159.6.2962) · [Reviewed copy](https://doi.org/10.4049/jimmunol.159.6.2962)

> Catalog note · Table I describes the 20 participants. The skin time course includes a subset, with six allergic participants described in the Results. The article reports means and standard errors. The exact 24-hour values are given in the abstract.

> Checked against · [Journal article with results and tables](https://www.academia.edu/128803131/Cutaneous_injection_of_RANTES_causes_eosinophil_recruitment_comparison_of_nonallergic_and_allergic_human_subjects)

**Mixed** · [Time course of eosinophil accumulation](EVIDENCE.md#skin-ccl5)

Among those six, three showed an increase at 30 minutes and all six by six hours. Early tissue counts remained near zero in the nonallergic group. At 24 hours the means were 110 and 113 eosinophils per mm², respectively for nonallergic and allergic participants. Standard errors at 24 hours were 24 and 38 per mm², respectively. The six-hour comparison gave P &lt; 0.01.

- Allergic and nonallergic participants · Skin
- Ten nonallergic and ten allergic participants enrolled, ages 23–50. The Results describe six allergic participants in the early comparison. Figure 1B reports n = 4–7 for the time course without a separate count for each group at each visit. · 30 minutes, 6 hours and 24 hours
- The enrollment totals cannot be assumed for every time point. Similar means at the final measurement obscured an earlier difference. The study did not assess a clinical infection outcome.
- Article results and figures · Table I, statistics, Results on leukocyte recruitment and Figure 1B and legend. Abstract for the exact 24-hour means.

- **Response measured** · [Skin · counts in skin · Recruitment](index.html#network/site.skin~fn.recruit-cells-into-tissue) · The nonallergic group had lower early counts and similar mean densities at 24 hours. The early comparison describes six allergic participants, fewer than the ten enrolled. [skin-ccl5](EVIDENCE.md#skin-ccl5)
- **Related readout** · [Chemokine response · supports · Recruitment](index.html#network/fn.respond-chemokine~fn.recruit-cells-into-tissue) · A tissue count after CCL5 exposure does not track the direction taken by an individual cell. [skin-ccl5](EVIDENCE.md#skin-ccl5)

Related questions · [Local signals and cell arrival](ATLAS.md#local-signals)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="track-motion"></a>
### Does movement become faster or better directed?

[Open on the network](index.html#network/experiment/track-motion) · Cell assays · Controlled · Parallel conditions

**Condition** · CXCL8 in each age group

**Reference** · Negative control in the same age group

[Sapey 2014](SOURCES.md#24191150) · [PMID 24191150](https://pubmed.ncbi.nlm.nih.gov/24191150/) · [DOI](https://doi.org/10.1182/blood-2013-08-519520) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3888290/)

> Catalog note · The Figure 2 cell comparisons used ten younger and ten older adults. The larger age series addressed a different question. Two age contrasts in the text differ from subtraction of the printed means. Within-group results are kept separate.

**Higher** · [Speed in any direction](EVIDENCE.md#track-speed)

Means with CXCL8 and control were 3.6 vs 2.3 µm/min in younger adults and 3.4 vs 2.7 µm/min in older adults. SDs in the same order were 0.07 vs 0.08 and 0.4 vs 0.1 µm/min. Both within-group P values were .0001.

- Adults younger than 35 or older than 65 in the Figure 2 comparison · Blood neutrophils assessed outside the body
- Ten donors per age group. Ten cell tracks contributed to each donor average. The comparison does not have 100 independent people per group. · Single ex vivo assessment
- The increase within each group answers a different question from the comparison between ages. Speed alone does not specify a direction.
- Article results and figures · Results, younger and older groups compared with control, Figure 2A and its legend

**Higher** · [Velocity toward the signal](EVIDENCE.md#track-velocity)

Means with CXCL8 and control were 1.12 vs 0.05 µm/min in younger adults and 0.52 vs 0.04 µm/min in older adults. SDs in the same order were 0.10 vs 0.07 and 0.10 vs 0.06 µm/min. P &lt; .0001 and P = .001, respectively.

- Adults younger than 35 or older than 65 in the Figure 2 comparison · Blood neutrophils assessed outside the body
- Ten donors per age group. Ten cell tracks contributed to each donor average. The comparison does not have 100 independent people per group. · Single ex vivo assessment
- The printed means with CXCL8 differ by 0.60 µm/min across ages. The text gives 0.73 for the age contrast. Its basis was not resolved. Only the comparisons with control are mapped.
- Article results and figures · Results, younger and older groups compared with control, Figure 2C and its legend

**Higher** · [Directional accuracy](EVIDENCE.md#track-accuracy)

Mean chemotactic indices with CXCL8 and control were 0.30 vs 0.01 in younger adults and 0.20 vs 0.04 in older adults. SDs in the same order were 0.01 vs 0.02 and 0.03 vs 0.02. P &lt; .0001 and P = .001, respectively.

- Adults younger than 35 or older than 65 in the Figure 2 comparison · Blood neutrophils assessed outside the body
- Ten donors per age group. Ten cell tracks contributed to each donor average. The comparison does not have 100 independent people per group. · Single ex vivo assessment
- The displayed indices with CXCL8 differ by 0.10 across ages. The text gives 0.23 for the age contrast. The within-group comparisons are retained separately.
- Article results and figures · Results, younger and older groups compared with control, Figure 2E and its legend

- **Input varied** · [Chemokine · can elicit · Chemokine response](index.html#network/mol.chemokine~fn.respond-chemokine) · All three measures increased within both age groups. The donors recur across outcomes. Published age differences for velocity and accuracy do not reconcile with the displayed means. [track-speed](EVIDENCE.md#track-speed) · [track-velocity](EVIDENCE.md#track-velocity) · [track-accuracy](EVIDENCE.md#track-accuracy)
- **Related readout** · [Chemokine response · supports · Recruitment](index.html#network/fn.respond-chemokine~fn.recruit-cells-into-tissue) · Directed movement in a cell assay does not count arrivals in a tissue. [track-speed](EVIDENCE.md#track-speed) · [track-velocity](EVIDENCE.md#track-velocity) · [track-accuracy](EVIDENCE.md#track-accuracy)

Related questions · [Local signals and cell arrival](ATLAS.md#local-signals) · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)

<a id="motion-groups"></a>
### Can direction change without a clear difference in speed?

[Open on the network](index.html#network/experiment/motion-groups) · Cell assays · Group comparison · Donor groups

**Condition** · More active older donors

**Reference** · Less active older donors

[Bartlett 2016](SOURCES.md#26928196) · [PMID 26928196](https://pubmed.ncbi.nlm.nih.gov/26928196/) · [DOI](https://doi.org/10.1016/j.bbi.2016.02.024) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4929133/)

> Catalog note · Figure 1 compares two selected groups of older adults with a younger reference group. Habitual activity was observed. The paper and Sapey et al. have authors in common. Participant overlap was not established.

**No clear difference** · [Overall speed by activity group](EVIDENCE.md#motion-speed)

The authors did not detect a group difference in overall movement speed. No exact P value for the two activity groups was given in the results text. The reported P = .098 compares younger with older participants.

- Two groups of healthy older adults matched on age and sex · Blood neutrophils assessed outside the body
- Twenty more active and twenty less active older donors selected from 211 screened. Ten younger donors served as a separate reference. · Single cell assessment after a week of activity monitoring
- The same selected donors supplied all three measures. Activity was not assigned. Differences in body composition or other characteristics could contribute. No effect size was read off the graph.
- Article results and figures · Results on migration and Figure 1B, including the sample sizes in the legend

**Higher** · [Directed velocity by activity group](EVIDENCE.md#motion-velocity)

Directed velocity was higher in the more active group. P = .044 for the comparison of the two activity groups. No interval for the difference was extracted.

- Two groups of healthy older adults matched on age and sex · Blood neutrophils assessed outside the body
- Twenty more active and twenty less active older donors selected from 211 screened. Ten younger donors served as a separate reference. · Single cell assessment after a week of activity monitoring
- The same selected donors supplied all three measures. Activity was not assigned. Differences in body composition or other characteristics could contribute. No effect size was read off the graph.
- Article results and figures · Results on migration and Figure 1A, including the sample sizes in the legend

**Higher** · [Accuracy by activity group](EVIDENCE.md#motion-accuracy)

The chemotactic index was higher in the more active group. P = .002 for the comparison of the two activity groups. No interval for the difference was extracted.

- Two groups of healthy older adults matched on age and sex · Blood neutrophils assessed outside the body
- Twenty more active and twenty less active older donors selected from 211 screened. Ten younger donors served as a separate reference. · Single cell assessment after a week of activity monitoring
- The same selected donors supplied all three measures. Activity was not assigned. Differences in body composition or other characteristics could contribute. No effect size was read off the graph.
- Article results and figures · Results on migration and Figure 1C, including the sample sizes in the legend

- **Response measured** · [Chemokine · can elicit · Chemokine response](index.html#network/mol.chemokine~fn.respond-chemokine) · Both groups supplied cells assessed with the same signal. The more active group had higher directed velocity and accuracy. Overall speed showed no clear difference. Activity was observed, so this is not a trial of exercise. [motion-speed](EVIDENCE.md#motion-speed) · [motion-velocity](EVIDENCE.md#motion-velocity) · [motion-accuracy](EVIDENCE.md#motion-accuracy)

Related questions · [Local signals and cell arrival](ATLAS.md#local-signals) · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

[Back to Cell traffic](#f04) · [All experiments](EXPERIMENTS.md)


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

<a id="birch-cargo"></a>
### Which pollen fragments did HLA carry?

[Open on the network](index.html#network/experiment/birch-cargo) · Cell assays · Controlled · Paired samples

**Condition** · Dendritic cells exposed to the nitrated form of Bet v 1

**Reference** · Matched cells exposed to unmodified Bet v 1

[Karle 2012](SOURCES.md#22348091) · [PMID 22348091](https://pubmed.ncbi.nlm.nih.gov/22348091/) · [DOI](https://doi.org/10.1371/journal.pone.0031483) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3279363/)

> Catalog note · Ten donor dendritic cell preparations supplied the peptide comparisons. The separate allergen-reactive T-cell series had five patient samples. No participant-level pairing across those two series is inferred.

**Higher** · [Donors with detectable allergen-derived HLA-DR cargo](EVIDENCE.md#birch-present)

Allergen fragments were detected for 10 of 10 donors with the modified form versus 8 of 10 with the unmodified form. Descriptive paired counts. No confidence interval was extracted.

- Ten human donors providing dendritic cell preparations · HLA-DR complexes recovered from dendritic cells
- Ten donors, B01 through B10. Each supplied material for both conditions. · 24-hour dendritic cell comparison
- Detection depends on the sensitivity of the analysis. A missing fragment signal does not prove absence from the cell.
- Article results and figures · Figure 2 and Results on donor-level detection

**Higher** · [Different lengths of allergen-derived peptides recovered with HLA-DR](EVIDENCE.md#birch-range)

The ten rows of Table 1 give 21.5 versus 3 length variants per donor on average. All ten had more with modified protein. Table 1 sums to 215 versus 30. The prose gives 21.2 for the first mean. No paired confidence interval was reported.

- Ten human donors providing dendritic cell preparations · HLA-DR complexes recovered from dendritic cells
- Ten donors, B01 through B10. Each supplied material for both conditions. · 24-hour dendritic cell comparison
- Multiple lengths can share a binding region. The count cannot be interpreted as the number of distinct T-cell responses or the rate of a processing enzyme.
- Article results and figures · Table 1 and accompanying Results on peptide length variants

- **Response measured** · [Antigen-presenting cell · performs · Antigen processing](index.html#network/cell.apc~fn.process) · The antigen-presenting cells yielded identifiable fragments. The experiment did not measure an isolated processing enzyme. [birch-present](EVIDENCE.md#birch-present) · [birch-range](EVIDENCE.md#birch-range)
- **Response measured** · [Antigen processing · supplies · Peptide display](index.html#network/fn.process~fn.display) · The actual fragments were recovered with HLA-DR. Processing and selective binding both shape the recovered set. [birch-present](EVIDENCE.md#birch-present) · [birch-range](EVIDENCE.md#birch-range)
- **Response measured** · [Dendritic cell · can process protein · Antigen processing](index.html#network/cell.dc~fn.process) · The investigators counted variants in the dendritic cell preparations. [birch-range](EVIDENCE.md#birch-range)
- **Response measured** · [Dendritic cell · carries · HLA-DR](index.html#network/cell.dc~mol.hladr) · The peptide assay used HLA-DR from the same donor preparations. [birch-present](EVIDENCE.md#birch-present) · [birch-range](EVIDENCE.md#birch-range)
- **Response measured** · [Peptide display · class II route · MHC class II](index.html#network/fn.display~mol.mhcii) · HLA-DR is the specific class II complex represented in this study. [birch-present](EVIDENCE.md#birch-present) · [birch-range](EVIDENCE.md#birch-range)
- **Related readout** · [Peptide display · signals · T-cell priming](index.html#network/fn.display~fn.prime) · An HLA-associated fragment alone cannot establish whether a naive T cell was primed. [birch-range](EVIDENCE.md#birch-range)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="birch-division"></a>
### Did previously responsive T cells divide?

[Open on the network](index.html#network/experiment/birch-division) · Cell assays · Controlled · Parallel conditions

**Condition** · Established T-cell lines tested against modified Bet v 1

**Reference** · The same lines tested against unmodified Bet v 1

[Karle 2012](SOURCES.md#22348091) · [PMID 22348091](https://pubmed.ncbi.nlm.nih.gov/22348091/) · [DOI](https://doi.org/10.1371/journal.pone.0031483) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3279363/)

> Catalog note · Ten donor dendritic cell preparations supplied the peptide comparisons. The separate allergen-reactive T-cell series had five patient samples. No participant-level pairing across those two series is inferred.

**Higher** · [Proliferation of established allergen-specific T-cell lines](EVIDENCE.md#birch-division)

Four of five samples gave greater proliferation to the modified form at the lowest tested level. The reported P = 0.046 used selected comparison points, including a different level for one donor. It does not test the four-of-five summary.

- Allergen-reactive T-cell lines from five birch pollen allergic patients · Human allergen-reactive T-cell cultures
- Five patient samples. The authors selected a comparison point separately for each patient. · Proliferation endpoint in the separate T-cell assay. No exact interval is assigned here.
- The authors selected points showing large differences. The assay used already responsive cells. It does not identify the participants or peptide variants responsible for the dendritic cell result.
- Article results and figures · Figure 4 and Results describing the selection of comparison points

- **Response measured** · [T cell · can proliferate · Clonal expansion](index.html#network/cell.t~fn.expand) · Proliferation was a measured response. The stated direction describes four of five samples. [birch-division](EVIDENCE.md#birch-division)
- **Related readout** · [T-cell priming · promotes · Clonal expansion](index.html#network/fn.prime~fn.expand) · These were already allergen-reactive lines. Their proliferation cannot establish initial priming. [birch-division](EVIDENCE.md#birch-division)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="klh-maturity"></a>
### A different dendritic cell comparison for a new antigen

[Open on the network](index.html#network/experiment/klh-maturity) · People · Controlled · Assigned groups

**Condition** · Mature dendritic cell preparation with KLH

**Reference** · Immature dendritic cell preparation with KLH

[Dhodapkar 2001](SOURCES.md#11208863) · [PMID 11208863](https://pubmed.ncbi.nlm.nih.gov/11208863/) · [DOI](https://doi.org/10.1084/jem.193.2.233) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2193335/)

> Catalog note · The paper describes an initial group of four volunteers from a planned factorial study. Routes were not balanced in the four reported participants. Only the response to the unfamiliar protein KLH is indexed here.

**Higher** · [KLH-specific proliferation after immunization](EVIDENCE.md#klh-division)

The proliferation response to KLH was greater in the mature-cell group. The Figure 3A caption reports SEM below 30% for measurements. No interval for a group difference is given.

- Four volunteers in the initial report · Blood mononuclear cells assayed after immunization
- Two volunteers per preparation. The reported comparison covers four people from a modified study. · Samples before and after immunization. A common post-immunization day is not specified in the Figure 3 caption.
- One mature-cell volunteer received a different route from the other three participants. Four selected people cannot isolate the role of cell maturity.
- Article results and figures · Figure 3A and Results on KLH-specific proliferation

**Response detected** · [KLH-specific interferon gamma spot response](EVIDENCE.md#klh-spots)

The authors describe a clear interferon gamma response in the mature-cell group and no detectable response in the immature-cell group. Descriptive spot comparison in two people per group, without a group-level interval.

- Four volunteers in the initial report · Blood mononuclear cells assayed after immunization
- Two volunteers per preparation. The reported comparison covers four people from a modified study. · Samples before and after immunization. A common post-immunization day is not specified in the Figure 3 caption.
- The readout was a background-corrected blood cell assay. The spot assay does not measure the abundance of displayed KLH peptides.
- Article results and figures · Figure 3B and Results on KLH-specific cytokine-producing cells

- **Input varied** · [Dendritic cell · can initiate · T-cell priming](index.html#network/cell.dc~fn.prime) · The investigators assigned different cell preparations. The four-person report did not balance the delivery route. [klh-division](EVIDENCE.md#klh-division) · [klh-spots](EVIDENCE.md#klh-spots)
- **Response measured** · [T-cell priming · can activate · CD4 T cell](index.html#network/fn.prime~cell.cd4) · The authors interpret these as primary CD4 responses. Both assays used blood mononuclear cells. [klh-division](EVIDENCE.md#klh-division) · [klh-spots](EVIDENCE.md#klh-spots)
- **Related readout** · [Peptide display · signals · T-cell priming](index.html#network/fn.display~fn.prime) · The study did not quantify displayed peptide as a mediator of this difference. [klh-division](EVIDENCE.md#klh-division) · [klh-spots](EVIDENCE.md#klh-spots)
- **Related readout** · [T-cell priming · promotes · Clonal expansion](index.html#network/fn.prime~fn.expand) · Proliferation upon testing does not quantify population expansion inside the person. [klh-division](EVIDENCE.md#klh-division)

Related questions · [First response or recall?](ATLAS.md#new-antigen)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="priming-age"></a>
### Did the CD8 response differ with donor age?

[Open on the network](index.html#network/experiment/priming-age) · Cell assays · Group comparison · Donor groups

**Condition** · Blood cells from adults over 70

**Reference** · Blood cells from adults over 20 and under 50

[Briceño 2016](SOURCES.md#26472076) · [PMID 26472076](https://pubmed.ncbi.nlm.nih.gov/26472076/) · [DOI](https://doi.org/10.1111/acel.12384) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4717282/)

> Catalog note · The blood studies in Figures 1 and 3 concern a model antigen. The vaccination trial cited in Methods describes an additional cohort and is not assigned to these comparisons.

**Lower** · [Fraction of CD8 T cells binding the peptide–HLA probe after priming](EVIDENCE.md#priming-age)

The fraction of tetramer-binding CD8 T cells was lower among older donors. Figure 3A reports P = 0.0002. No exact group difference or interval extracted from the scatter plot.

- Healthy HLA-A2 positive donors aged over 20 and under 50 or over 70 · Blood mononuclear cell cultures
- 46 older and 20 middle-aged adults. The fraction uses CD8 T cells within each sample. · Day ten after priming
- The study compares donors by age. The initial number of responsive cells, subsequent growth and survival can all affect the final fraction.
- Article results and figures · Figure 3A, legend and study population in Methods

- **Response measured** · [T-cell priming · can activate · CD8 T cell](index.html#network/fn.prime~cell.cd8) · The experiment counted antigen-binding CD8 T cells after priming. Binding does not demonstrate killing. [priming-age](EVIDENCE.md#priming-age)
- **Related readout** · [T-cell priming · promotes · Clonal expansion](index.html#network/fn.prime~fn.expand) · A frequency at day ten cannot distinguish an absolute increase in responding cells from changes in the other cells counted. [priming-age](EVIDENCE.md#priming-age)
- **Response measured** · [MHC class I · recognized by · CD8 T cell](index.html#network/mol.mhci~cell.cd8) · A peptide paired with class I HLA identified cells with compatible receptors in donors who expressed HLA-A2. [priming-age](EVIDENCE.md#priming-age)
- **Related readout** · [Peptide display · class I route · MHC class I](index.html#network/fn.display~mol.mhci) · The probe identifies responsive cells. It does not measure how much peptide was displayed. [priming-age](EVIDENCE.md#priming-age)
- **Related readout** · [Peptide display · signals · T-cell priming](index.html#network/fn.display~fn.prime) · This age comparison did not manipulate peptide display or show that altered display caused the response difference. [priming-age](EVIDENCE.md#priming-age)

Related questions · [First response or recall?](ATLAS.md#new-antigen)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="priming-subsets"></a>
### Which starting CD8 population gave a detectable response?

[Open on the network](index.html#network/experiment/priming-subsets) · Cell assays · Group comparison · Cell subsets

**Condition** · Cells from the naive CD8 subset

**Reference** · The memory subset, with total CD8 cells shown alongside

[Briceño 2016](SOURCES.md#26472076) · [PMID 26472076](https://pubmed.ncbi.nlm.nih.gov/26472076/) · [DOI](https://doi.org/10.1111/acel.12384) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4717282/)

> Catalog note · The blood studies in Figures 1 and 3 concern a model antigen. The vaccination trial cited in Methods describes an additional cohort and is not assigned to these comparisons.

**Higher** · [Fraction of CD8 T cells binding the peptide–HLA probe by starting subset](EVIDENCE.md#priming-subsets)

The example shows 1.2% for naive cells, 0% for memory cells and 2% for total CD8 T cells. Panel annotations only. No donor summary or interval for the contrast.

- Blood cells from healthy HLA-A2 positive donors · Blood cell cultures with different starting CD8 populations
- One representative panel from three independent experiments. Percentages use CD8 T cells in each culture. · Day ten after priming
- The displayed zero applies to one sample and its detection limits. It cannot rule out a response in all memory populations.
- Article results and figures · Figure 1C–D, starting subsets and annotated percentages in panel D

- **Response measured** · [Naive T cell · undergoes · T-cell priming](index.html#network/cell.naive~fn.prime) · The example compares starting subsets under a common priming condition. The figure does not give a pooled effect over experiments. [priming-subsets](EVIDENCE.md#priming-subsets)
- **Response measured** · [T-cell priming · can activate · CD8 T cell](index.html#network/fn.prime~cell.cd8) · The final fraction counts cells able to bind the probe. It does not quantify protection or persistence. [priming-subsets](EVIDENCE.md#priming-subsets)

Related questions · [First response or recall?](ATLAS.md#new-antigen)

[Back to Antigen presentation](#f05) · [All experiments](EXPERIMENTS.md)

<a id="monocyte-class-ii"></a>
### Did a class II surface marker recover?

[Open on the network](index.html#network/experiment/monocyte-class-ii) · People · Controlled · Randomized groups

**Condition** · GM-CSF

**Reference** · Placebo

[Meisel 2009](SOURCES.md#19590022) · [PMID 19590022](https://pubmed.ncbi.nlm.nih.gov/19590022/) · [DOI](https://doi.org/10.1164/rccm.200903-0363oc)

> Catalog note · The two Charité dissertations reanalyze participants in this trial. Baumann confirms the timing of the marker comparison. Zimmer gives secondary outcome tables and a post hoc infection analysis. They add detail without adding randomized participants. The Schefold account uses day 9 for the marker comparison. Baumann describes response during treatment. Zimmer reports a death in the intervention group within visits 1–9. The randomized denominators cannot establish complete testing on day 9.

> Checked against · [Baumann 2015, pp. 55–56](https://d-nb.info/1068208236/34#page=56) · [Zimmer 2019, Table 10](https://d-nb.info/1202043739/34#page=43) · [Baumann, Table 11](https://d-nb.info/1068208236/34#page=80) · [Schefold, section 2.2, p. 18, day 9 account](https://d-nb.info/1011948060/34#page=18) · [Zimmer, p. 31, visit definitions and timing](https://d-nb.info/1202043739/34#page=31)

**Higher** · [Participants with normalization of monocyte HLA-DR](EVIDENCE.md#gm-expression)

Normalization was reported for 19/19 versus 3/19 over the treatment interval. P &lt; 0.001.

- Adults with severe sepsis or septic shock and repeatedly low monocyte HLA-DR · Blood monocytes
- 19 allocated per group. A complete set of 19 measurements in each group at the final visit is not established. · During the eight-day treatment interval. One account labels the comparison day 9.
- The timing accounts differ. One intervention participant died within visits 1–9. Cumulative normalization cannot establish persistence at a fixed later visit or directly measure antigen-specific function.
- Abstract and dissertation evidence · Journal abstract. Baumann pp. 55–56 for the treatment interval. Schefold, section 2.2, p. 18 for day 9. Zimmer, pp. 31 and 43, Table 10 for deaths by visit.

- **Response measured** · [Monocyte · can display · HLA-DR](index.html#network/cell.monocyte~mol.hladr) · More participants reached the surface HLA-DR criterion. The report describes cumulative recovery and gives inconsistent visit timing. [gm-expression](EVIDENCE.md#gm-expression)
- **Related readout** · [MHC class II · includes · HLA-DR](index.html#network/mol.mhcii~mol.hladr) · The assay concerns one class II protein on monocytes. Peptide loading and T-cell recognition were not measured by this comparison. [gm-expression](EVIDENCE.md#gm-expression)

Related questions · [Monocyte class II expression](ATLAS.md#monocyte-expression)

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
- **Response measured** · [GC B cell · can share a clone · Plasmablast](index.html#network/cell.gc-b~cell.plasmablast) · Node sequences were compared with early blood plasmablasts in the same three people. The reference contains the binding subset. [node-overlap](EVIDENCE.md#node-overlap)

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

<a id="tonsil-fates"></a>
### Two B-cell fates and the antibody released

[Open on the network](index.html#network/experiment/tonsil-fates) · Cell assays · Controlled · Parallel conditions

**Condition** · Tonsil B cells in the IL-10 condition

**Reference** · Parallel cells in the IL-4 condition

[Kuo 2007](SOURCES.md#17403935) · [PMID 17403935](https://pubmed.ncbi.nlm.nih.gov/17403935/) · [DOI](https://doi.org/10.1084/jem.20062104) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118536/)

> Catalog note · The atlas uses the human tonsil cultures in Figure 1. The different cell phenotypes are separate fractions and the secretion result is normalized by cell count.

**Lower** · [Fraction with a CD20-positive, CD38-negative phenotype](EVIDENCE.md#tonsil-memory)

Fewer cells had the memory-like pattern in the IL-10 condition. Over 90% had this pattern in the IL-4 reference culture. No interval across donors or exact difference was given for this summary.

- Tonsil donors contributing human germinal centre B cells · Tonsillar B cells in culture
- Fraction of cells in the specified culture. Figure 1A shows representative profiles without an independent donor count. · Days 10–15
- The reference percentage describes a marker pattern. No later response to a recalled antigen was tested here.
- Article results and figures · Figure 1A and first Results paragraph on post-germinal centre differentiation

**Higher** · [Fraction with a CD20-negative, CD38-positive phenotype](EVIDENCE.md#tonsil-plasma)

More cells had the plasma cell pattern in the IL-10 culture, where it accounted for at least 70% of cells. No interval across donors or exact difference was given for this summary.

- Tonsil donors contributing human germinal centre B cells · Tonsillar B cells in culture
- Fraction of cells in the specified culture. Figure 1A shows representative profiles without an independent donor count. · Days 10–15
- Other phenotypes were present. The plasma and memory percentages quoted for different cultures cannot be subtracted.
- Article results and figures · Figure 1A and first Results paragraph on post-germinal centre differentiation

**Higher** · [Culture IgG normalized to cell number](EVIDENCE.md#tonsil-igg)

The authors report 25 times as much IgG under the IL-10 condition as under the IL-4 condition. No confidence interval for the ratio was reported.

- Tonsil donors contributing human germinal centre B cells · Tonsillar B cells in culture
- Culture fluid normalized by the cell count at collection. The number of independent donors was not stated for this comparison. · Day 10
- Normalization used all counted cells. The ratio cannot be interpreted as secretion by an individual plasma cell or as antibody activity.
- Article results and figures · Figure 1B, its normalization note and the first Results paragraph

- **Input varied** · [IL-10 · shapes B-cell fate · Differentiation](index.html#network/mol.il10~fn.differentiate) · The cultures differed in the choice of cytokine. Changing both conditions together leaves the individual contribution of IL-10 unresolved. [tonsil-memory](EVIDENCE.md#tonsil-memory) · [tonsil-plasma](EVIDENCE.md#tonsil-plasma)
- **Input varied** · [IL-4 · shapes B-cell fate · Differentiation](index.html#network/mol.il4~fn.differentiate) · IL-4 was in the reference culture. Both directions describe IL-10 relative to that reference. [tonsil-memory](EVIDENCE.md#tonsil-memory) · [tonsil-plasma](EVIDENCE.md#tonsil-plasma)
- **Response measured** · [Differentiation · can yield · Memory B cell](index.html#network/fn.differentiate~cell.memory-b) · The study counted cells with a memory-like marker pattern. It did not follow their persistence. [tonsil-memory](EVIDENCE.md#tonsil-memory)
- **Response measured** · [Differentiation · can yield · Plasma cell](index.html#network/fn.differentiate~cell.plasma) · The plasma phenotype was measured directly in each culture. [tonsil-plasma](EVIDENCE.md#tonsil-plasma)
- **Response measured** · [Antibody secretion · releases · Antibody](index.html#network/fn.secrete~mol.antibody) · The assay measured IgG in the culture fluid, normalized to total cell number. [tonsil-igg](EVIDENCE.md#tonsil-igg)
- **Related readout** · [Plasma cell · sustains · Antibody secretion](index.html#network/cell.plasma~fn.secrete) · The investigators did not isolate the contribution of individual plasma cells to the culture total. [tonsil-igg](EVIDENCE.md#tonsil-igg)
- **Related readout** · [Germinal center · contains · GC B cell](index.html#network/site.gc~cell.gc-b) · The cells came from tonsillar germinal centers. The assay followed them outside that tissue. [tonsil-memory](EVIDENCE.md#tonsil-memory) · [tonsil-plasma](EVIDENCE.md#tonsil-plasma)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="tonsil-switch"></a>
### Can the marker pattern change later?

[Open on the network](index.html#network/experiment/tonsil-switch) · Cell assays · Controlled · Parallel conditions

**Condition** · A change from the IL-4 condition to the IL-10 condition

**Reference** · Continuation of the IL-4 condition in the same starting culture

[Kuo 2007](SOURCES.md#17403935) · [PMID 17403935](https://pubmed.ncbi.nlm.nih.gov/17403935/) · [DOI](https://doi.org/10.1084/jem.20062104) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118536/)

> Catalog note · The atlas uses the human tonsil cultures in Figure 1. The different cell phenotypes are separate fractions and the secretion result is normalized by cell count.

**Higher** · [Emergence of a plasma cell phenotype in initially memory-like cultures](EVIDENCE.md#tonsil-late)

The switched culture contained a greater fraction of cells with the plasma cell pattern. The displayed comparison has no interval across donors.

- Tonsil donors contributing human germinal centre B cells · Tonsillar B cells in culture
- Two independent experiments are noted for the representative comparison. Donor count was not specified. · Conditions diverged on day 7. The displayed profiles are from days 11 and 14.
- The starting population was generated in culture. The study did not track each cell or demonstrate recall in a person.
- Article results and figures · Figure 1C and the following Results paragraph on the change in culture conditions

- **Input varied** · [IL-10 · shapes B-cell fate · Differentiation](index.html#network/mol.il10~fn.differentiate) · The second comparison changes the culture condition after the initial memory-like pattern emerged. [tonsil-late](EVIDENCE.md#tonsil-late)
- **Response measured** · [Differentiation · can yield · Plasma cell](index.html#network/fn.differentiate~cell.plasma) · A later plasma cell phenotype was measured without tracing the fate of each starting cell. [tonsil-late](EVIDENCE.md#tonsil-late)
- **Related readout** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · A change in culture conditions did not test a response to a previously encountered antigen. [tonsil-late](EVIDENCE.md#tonsil-late)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="node-early"></a>
### Were responding B cells found in the sampled nodes?

[Open on the network](index.html#network/experiment/node-early) · People · Over time · Repeated sampling

**Condition** · Vaccine-binding B cells during the early node response

**Reference** · Other sampling visits in the series through week 9

[Turner 2020](SOURCES.md#32866963) · [PMID 32866963](https://pubmed.ncbi.nlm.nih.gov/32866963/) · [DOI](https://doi.org/10.1038/s41586-020-2711-0) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7566073/)

> Source note · Seven of eight volunteers contributed usable lymph node aspirates. The 2021 sequence reanalysis and 2024 extended follow-up use the same 2018 cohort.

**Response detected** · [Detection of vaccine-binding germinal center B cells](EVIDENCE.md#node-binding)

Three people had detectable vaccine-binding germinal center B cells over the early sampling course through week 9. Descriptive result. No interval was extracted.

- Participants receiving seasonal influenza vaccine · Draining lymph nodes
- 8 enrolled. Seven supplied analyzable node samples. · From week 1 through week 9
- Sampling a small portion of a lymph node can miss a response. Non-detection cannot establish absence of the cells.
- Article and tables · Results, Figure 2 and extended data on aspirate quality

- **Response measured** · [Germinal center · contains · GC B cell](index.html#network/site.gc~cell.gc-b) · The team sampled cells from draining nodes after vaccination. Detectability varied with the sample and visit. [node-binding](EVIDENCE.md#node-binding)
- **Related readout** · [Germinal center · supports · Clonal selection](index.html#network/site.gc~fn.select-clones) · The presence of binding cells alone cannot establish a selective process. [node-binding](EVIDENCE.md#node-binding)

Related questions · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Structure and output in antibody deficiency](ATLAS.md#node-output)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="node-late"></a>
### Did antigen-specific cells remain detectable?

[Open on the network](index.html#network/experiment/node-late) · People · Over time · Repeated sampling

**Condition** · Node samples at week 13 or later

**Reference** · Earlier positive samples in the same cohort

[McIntire 2024](SOURCES.md#38935072) · [PMID 38935072](https://pubmed.ncbi.nlm.nih.gov/38935072/) · [DOI](https://doi.org/10.1084/jem.20240668) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211068/)

**Response detected** · [Persistence of antigen-specific germinal center B cells](EVIDENCE.md#node-persistence)

Two of seven had persisting vaccine-specific cells, one detected at week 13 and the other at week 17. Descriptive result. No interval was extracted.

- Participants in a seasonal influenza vaccination study · Draining lymph nodes
- Seven evaluable of the same eight volunteers as the earlier report · At least 13 weeks after vaccination
- This extends follow-up of the earlier cohort. The same person can contribute multiple sampled visits, and a negative aspirate has limited sensitivity.
- Article and tables · Figures 1D–E and 2A–B, participant follow-up

- **Response measured** · [Germinal center · contains · GC B cell](index.html#network/site.gc~cell.gc-b) · The later report followed the original vaccination cohort. Two of seven had a late detection on different schedules. [node-persistence](EVIDENCE.md#node-persistence)
- **Related readout** · [GC B cell · can take part · Affinity maturation](index.html#network/cell.gc-b~fn.affinity-maturation) · Detection over time says nothing by itself about a change in affinity. [node-persistence](EVIDENCE.md#node-persistence)

Related questions · [Persistence in blood](ATLAS.md#b-cell-memory) · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="node-lineage"></a>
### A closer look at one B-cell lineage

[Open on the network](index.html#network/experiment/node-lineage) · Human samples · Over time · Repeated sampling

**Condition** · Later antibodies within one selected lineage

**Reference** · Earlier relatives from the same person

[McIntire 2024](SOURCES.md#38935072) · [PMID 38935072](https://pubmed.ncbi.nlm.nih.gov/38935072/) · [DOI](https://doi.org/10.1084/jem.20240668) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211068/)

**Higher** · [Antibody binding within a persisting clonal lineage](EVIDENCE.md#node-affinity)

Within this lineage the two later node antibodies showed greater relative binding to the vaccine antigen. One had the highest measured affinity. A selected example. A broader comparison is linked separately.

- Participants in a seasonal influenza vaccination study · Draining lymph nodes
- One highlighted lineage from one participant, four antibodies in the comparison · Week 1 blood, week 2 and week 13 node samples
- A lineage chosen for characterization cannot estimate the frequency of affinity gains across the whole response.
- Article and tables · Figure 3A–C

- **Response measured** · [GC B cell · can take part · Affinity maturation](index.html#network/cell.gc-b~fn.affinity-maturation) · Later antibodies in one lineage showed stronger binding. This example is nested within the longitudinal study. [node-affinity](EVIDENCE.md#node-affinity)
- **Response measured** · [Affinity maturation · can strengthen · Antigen binding](index.html#network/fn.affinity-maturation~fn.bind) · The study distinguished relative binding from the affinity measurement of individual antibodies. [node-affinity](EVIDENCE.md#node-affinity)
- **Related readout** · [Clonal selection · can contribute · Affinity maturation](index.html#network/fn.select-clones~fn.affinity-maturation) · The investigators did not experimentally vary selection. [node-affinity](EVIDENCE.md#node-affinity)
- **Response measured** · [Antibody · mediates · Antigen binding](index.html#network/mol.antibody~fn.bind) · The assay used antibodies derived from sampled cells. It did not measure a change in total serum antibody. [node-affinity](EVIDENCE.md#node-affinity)

Related questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="node-lineages"></a>
### Did the example hold across the sampled lineages?

[Open on the network](index.html#network/experiment/node-lineages) · Human samples · Over time · Repeated sampling

**Condition** · Antibodies from the early interval

**Reference** · Related antibodies from later visits

[McIntire 2024](SOURCES.md#38935072) · [PMID 38935072](https://pubmed.ncbi.nlm.nih.gov/38935072/) · [DOI](https://doi.org/10.1084/jem.20240668) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11211068/)

**No clear difference** · [Binding strength across lineages measured by half-maximal binding concentration](EVIDENCE.md#node-all-lineages)

Median half-maximal binding concentrations were 0.06 versus 0.02 µg/mL. The difference was inconclusive. Paired t test P = 0.2123. The 13 lineages came from only two people.

- Two vaccinees with persistent germinal center lineages in the expanded influenza study · Draining lymph node
- 13 clonal lineages from two participants · Weeks 2 and 4 versus 9, 13 and 17 as labeled in Figure S3E
- Lower concentration can indicate stronger relative binding. The text also lists week 1 in the early group. Relative binding and the direct affinity estimate for a selected lineage are distinct.
- Article and tables · Figure S3E, plotted medians, visit labels and caption, compared with the Results text

- **Response measured** · [GC B cell · can take part · Affinity maturation](index.html#network/cell.gc-b~fn.affinity-maturation) · The broader comparison covered 13 lineages in two people. They are not 13 independent participants. [node-all-lineages](EVIDENCE.md#node-all-lineages)
- **Response measured** · [Affinity maturation · can strengthen · Antigen binding](index.html#network/fn.affinity-maturation~fn.bind) · The reported comparison used relative binding. A result across these lineages cannot establish an unchanged affinity in every clone. [node-all-lineages](EVIDENCE.md#node-all-lineages)
- **Related readout** · [Clonal selection · can contribute · Affinity maturation](index.html#network/fn.select-clones~fn.affinity-maturation) · Selection was not varied and the number of independent people was small. [node-all-lineages](EVIDENCE.md#node-all-lineages)
- **Response measured** · [Antibody · mediates · Antigen binding](index.html#network/mol.antibody~fn.bind) · The half-maximal binding concentration was compared within lineages. [node-all-lineages](EVIDENCE.md#node-all-lineages)

Related questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="cd40-late"></a>
### Does continuing a signal change the fate of activated B cells?

[Open on the network](index.html#network/experiment/cd40-late) · Cell assays · Controlled · Parallel conditions

**Condition** · Continued CD40 ligand in the later culture

**Reference** · Matched stage with residual CD40 ligand blocked

[Arpin 1997](SOURCES.md#9294147) · [PMID 9294147](https://pubmed.ncbi.nlm.nih.gov/9294147/) · [DOI](https://doi.org/10.1084/jem.186.6.931) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2199043/)

> Catalog note · Human B cells came from pediatric tonsil tissue. Table 1 gives experiment counts by subset. The figures for cell markers and secreted immunoglobulins examine related cultures.

**Lower** · [Plasma cell phenotype among descendants of memory B cells](EVIDENCE.md#late-cd40-memory)

Cells with low or absent CD20 and high CD38 averaged 23.8% versus 62.4%. SDs were 7.8 and 11.9 percentage points. No paired interval was given.

- Tonsil cells from children undergoing tonsillectomy · Human tonsil B cells cultured with supporting cells
- Four experiments with memory cells. A separate number of donors was not specified for these means. · End of the four-day second phase, after initial activation
- Both groups had earlier activation. The later conditions differ in supporting cells and ligand blockade. The markers do not give a secretion rate.
- Article results and figures · Table 1, memory cells, and Figure 1C and D

**Lower** · [Plasma cell phenotype among descendants of naive B cells](EVIDENCE.md#late-cd40-naive)

Cells with low or absent CD20 and high CD38 averaged 3.7% versus 16.4%. SDs were 1.8 and 6.6 percentage points. No paired interval was given.

- Tonsil cells from children undergoing tonsillectomy · Human tonsil B cells cultured with supporting cells
- Seven experiments with naive cells. A separate number of donors was not specified for these means. · End of the four-day second phase, after initial activation
- Both groups had earlier activation. The later conditions differ in supporting cells and ligand blockade. The markers do not give a secretion rate.
- Article results and figures · Table 1, naive cells, and Figure 1A and B

- **Input varied** · [CD40 ligand · can shape fate · Differentiation](index.html#network/mol.cd40l~fn.differentiate) · A late signal differed after a shared activation phase. The result does not describe the effect of removing that early signal. [late-cd40-memory](EVIDENCE.md#late-cd40-memory) · [late-cd40-naive](EVIDENCE.md#late-cd40-naive)
- **Response measured** · [Memory B cell · can produce · Plasma cell](index.html#network/cell.memory-b~cell.plasma) · This subset started with memory cells. The measured endpoint was a plasma cell phenotype. [late-cd40-memory](EVIDENCE.md#late-cd40-memory)
- **Response measured** · [Differentiation · can yield · Plasma cell](index.html#network/fn.differentiate~cell.plasma) · The authors used the same phenotype for descendants of both cell populations. [late-cd40-memory](EVIDENCE.md#late-cd40-memory) · [late-cd40-naive](EVIDENCE.md#late-cd40-naive)
- **Response measured** · [Plasma cell · can express · CD38](index.html#network/cell.plasma~mol.cd38) · High CD38 was one component of a two-marker definition. [late-cd40-memory](EVIDENCE.md#late-cd40-memory) · [late-cd40-naive](EVIDENCE.md#late-cd40-naive)
- **Related readout** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · Memory cell origin does not establish a response to renewed exposure to a specific antigen. [late-cd40-memory](EVIDENCE.md#late-cd40-memory)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="vaccine-clones"></a>
### Did the largest B-cell clone expand after vaccination?

[Open on the network](index.html#network/experiment/vaccine-clones) · People · Over time · Before and after

**Condition** · Seven days after seasonal vaccination

**Reference** · Blood from the same six adults before vaccination

[Wang 2023](SOURCES.md#37367734) · [PMID 37367734](https://pubmed.ncbi.nlm.nih.gov/37367734/) · [DOI](https://doi.org/10.18632/aging.204778) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10564424/)

> Catalog note · Six vaccine responders from two seasons. Methods and Results give day 28 for the antibody criterion. The Figure 1B caption says day seven. Figure 3 compares blood B cells at baseline and day seven.

**Higher** · [B-cell clones that increased in relative frequency](EVIDENCE.md#flu-clone-count)

Counts in participant order were 27, 12 and 5 for Y1–Y3 and 3, 3 and 2 for O1–O3. One-sided Fisher tests with Benjamini–Hochberg adjustment at 0.05 identified expanding clones within people. This does not test the age difference.

- Three younger (Y1–Y3) and three older (O1–O3) adults with a fourfold or greater antibody rise to at least one strain · Blood B cells
- Six adults. Each test compares a clone’s representation in that person’s two samples. · Before vaccination and seven days later
- The six people were selected for their antibody response. Sequence-based families can rise in relative frequency without a measured increase in absolute cell number or proof of vaccine specificity.
- Article results and figures · Figure 3B, six panel annotations, and Methods on clonal expansion

**Mixed** · [Share of the sampled B-cell repertoire in the largest clone at each visit](EVIDENCE.md#flu-largest)

In order Y1–Y3 then O1–O3, baseline shares were 0.07%, 0.10%, 0.04%, 0.10%, 0.07% and 1.05%. Day seven shares were 0.64%, 0.43%, 0.32%, 0.13%, 0.10% and 0.78%. Descriptive maxima. No interval for the change in the largest share.

- Three younger (Y1–Y3) and three older (O1–O3) adults with a fourfold or greater antibody rise to at least one strain · Blood B cells
- Three younger and three older adults, each with two blood samples · Before vaccination and seven days later
- Different clones can be largest at the two visits. In O3 the largest clones at both visits were related and the day seven leader did not meet the expansion criterion.
- Article results and figures · Results on clone size and expansion and Figure 3A–B

- **Related readout** · [B cell · undergoes · Clonal selection](index.html#network/cell.b~fn.select-clones) · Clone size and change in frequency describe which B-cell families were present. Neither identifies the antigen or signal that selected a family. [flu-clone-count](EVIDENCE.md#flu-clone-count) · [flu-largest](EVIDENCE.md#flu-largest)
- **Related readout** · [Clonal selection · guides · Clonal expansion](index.html#network/fn.select-clones~fn.expand) · More clones met a criterion for change in relative frequency. The analysis cannot distinguish absolute growth from a shift in the sampled mixture. [flu-clone-count](EVIDENCE.md#flu-clone-count)
- **Related readout** · [Clonal expansion · includes · B cell](index.html#network/fn.expand~cell.b) · The unit is a sequence-defined B-cell clone. Its share of a sample can change without a net increase in its cell count. [flu-clone-count](EVIDENCE.md#flu-clone-count)

Related questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="vaccine-clone-states"></a>
### Which cell states appeared within expanding clones?

[Open on the network](index.html#network/experiment/vaccine-clone-states) · People · Group comparison · Donor groups

**Condition** · Three older vaccine responders

**Reference** · Three younger responders at the same visit

[Wang 2023](SOURCES.md#37367734) · [PMID 37367734](https://pubmed.ncbi.nlm.nih.gov/37367734/) · [DOI](https://doi.org/10.18632/aging.204778) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10564424/)

> Catalog note · Six vaccine responders from two seasons. Methods and Results give day 28 for the antibody criterion. The Figure 1B caption says day seven. Figure 3 compares blood B cells at baseline and day seven.

**Mixed** · [Plasmablast fraction among B cells in expanding clones](EVIDENCE.md#flu-clone-states)

Plasmablasts accounted for 78.3–83.5% of those cells in younger adults. The mix varied in older adults. O3 had no plasmablasts among cells assigned to expanding clones. The younger range describes people. No interval for an age contrast.

- Three younger (Y1–Y3) and three older (O1–O3) adults with a fourfold or greater antibody rise to at least one strain · Blood B cells
- Three people per age group. The denominator within a person is all sampled cells assigned to expanding clones. · Day seven after vaccination
- The observation in O3 applies only to the sampled members of expanding clones at this visit. Other blood cells and other visits could differ.
- Article results and figures · Figure 3C–D and Results on cell types in expanded clones

- **Response measured** · [Clonal selection · can lead to · Differentiation](index.html#network/fn.select-clones~fn.differentiate) · Cell states were assigned to members of expanded clones at one visit. No individual cell was followed through differentiation. [flu-clone-states](EVIDENCE.md#flu-clone-states)
- **Response measured** · [Clonal expansion · can include · Plasmablast](index.html#network/fn.expand~cell.plasmablast) · This percentage uses cells in expanding clones as its denominator. An adult with expanding clones had no plasmablasts in that subset. [flu-clone-states](EVIDENCE.md#flu-clone-states)

Related questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)

<a id="paired-node-help"></a>
### Did the local marker differ across nodes?

[Open on the network](index.html#network/experiment/paired-node-help) · Human samples · Group comparison · Paired sites

**Condition** · Vaccine-draining lymph node

**Reference** · Opposite-side node in the same participants

[Law 2022](SOURCES.md#35028536) · [PMID 35028536](https://pubmed.ncbi.nlm.nih.gov/35028536/) · [DOI](https://doi.org/10.1016/j.isci.2021.103656) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8741621/)

**Higher** · [CD38 signal on germinal center follicular helper T cells](EVIDENCE.md#node-tfh)

The median difference in helper-cell CD38 fluorescence between draining and opposite nodes was 481.5 at baseline and 3,797.5 on day 5. Instrument signal in study units. No interval extracted.

- Healthy volunteers receiving seasonal influenza vaccine · Axillary lymph nodes
- 22 volunteers in the analysis, 71 successful of 84 attempted biopsies. Paired subsets vary. · Five days after vaccination
- These are local marker measurements. A blood sample could miss a local response, and markers alone do not measure delivery of help to individual B cells.
- Article and tables · Figure 3A and Results, CD38 expression

- **Response measured** · [Follicular helper T cell · can express · CD38](index.html#network/cell.tfh~mol.cd38) · The CD38 staining contrast between node sites was larger on day five than at baseline. Fluorescence does not count cells. [node-tfh](EVIDENCE.md#node-tfh)
- **Related readout** · [Germinal center · supports · Clonal selection](index.html#network/site.gc~fn.select-clones) · Cell fluorescence does not count the number of clones selected. [node-tfh](EVIDENCE.md#node-tfh)
- **Related readout** · [Follicular helper T cell · localizes to · Germinal center](index.html#network/cell.tfh~site.gc) · The germinal center population defined the sample. This assay did not measure relocation to a follicle. [node-tfh](EVIDENCE.md#node-tfh)

Related questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

[Back to Clonal selection](#f06) · [All experiments](EXPERIMENTS.md)


<a id="f07"></a>
## F07 · Complement and clearance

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

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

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

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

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

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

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

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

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

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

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

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="spleen-rhd"></a>
### A similar total can hide a change of cell type

[Open on the network](index.html#network/experiment/spleen-rhd) · Cell assays · Controlled · Parallel conditions

**Condition** · Red cells carrying anti-RhD

**Reference** · Uncoated red cells in the spleen assay

[Meinderts 2017](SOURCES.md#29296731) · [PMID 29296731](https://pubmed.ncbi.nlm.nih.gov/29296731/) · [DOI](https://doi.org/10.1182/bloodadvances.2017004671) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5737592/)

> Catalog note · Only the human spleen cell experiments in Figure 2 are indexed. The animal studies in the report do not enter these comparisons.

**No clear difference** · [Total number of spleen cells with red cell uptake](EVIDENCE.md#spleen-rhd-total)

The authors describe little change in the total number of phagocytes that took up red cells. No numerical interval for the overall contrast was given in the text.

- Cells from human spleens tested with red cells · Mixed human spleen cell populations
- Figure 2C indicates n = 5–12 across measurements. The text gives no separate donor count for this comparison. · After one hour
- The total combines several cell populations. It may stay similar while the composition changes.
- Article results and figures · Figure 2B–C and Results on the change in cell composition with anti-RhD

**Higher** · [Monocytes as a share of the phagocytic fraction](EVIDENCE.md#spleen-rhd-share)

Monocytes made up 34% of the phagocytic fraction with anti-RhD versus 4% without coating. The proportions are from the text. No interval for the difference between shares was given.

- Cells from human spleens tested with red cells · Mixed human spleen cell populations
- The denominator was all recovered cells that had taken up red cells. Figure 2C indicates n = 5–12 across measurements. The text gives no separate donor count for this comparison. · After one hour
- The study also reports a small increase in the absolute number of participating monocytes. The percentages are not uptake rates within monocytes.
- Article results and figures · Figure 2B–C and Results on the change in cell composition with anti-RhD

- **Input varied** · [Opsonization · promotes · Engulfment](index.html#network/fn.coat~fn.engulf) · The coating was varied. The two outcomes describe the total number and the composition of cells with uptake. [spleen-rhd-total](EVIDENCE.md#spleen-rhd-total) · [spleen-rhd-share](EVIDENCE.md#spleen-rhd-share)
- **Response measured** · [Spleen · contains · Phagocyte](index.html#network/site.spleen~cell.phagocyte) · The investigators identified cells that ingested red cells in human spleen samples. [spleen-rhd-total](EVIDENCE.md#spleen-rhd-total) · [spleen-rhd-share](EVIDENCE.md#spleen-rhd-share)
- **Related readout** · [Red blood cell · can carry IgG · Opsonization](index.html#network/cell.red~fn.coat) · Red cells supplied the substrate. The investigators set the coating conditions and measured uptake, without quantifying a change in coating on each cell. [spleen-rhd-total](EVIDENCE.md#spleen-rhd-total) · [spleen-rhd-share](EVIDENCE.md#spleen-rhd-share)
- **Input varied** · [IgG · can mark cells · Opsonization](index.html#network/mol.igg~fn.coat) · A specific IgG coating was compared with its absence. [spleen-rhd-total](EVIDENCE.md#spleen-rhd-total) · [spleen-rhd-share](EVIDENCE.md#spleen-rhd-share)
- **Related readout** · [Blood filtration · can precede · Engulfment](index.html#network/fn.filter~fn.engulf) · A cell suspension does not measure filtration in a functioning spleen. [spleen-rhd-total](EVIDENCE.md#spleen-rhd-total)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="spleen-gpa"></a>
### A different antibody coating in the spleen assay

[Open on the network](index.html#network/experiment/spleen-gpa) · Cell assays · Controlled · Parallel conditions

**Condition** · Antibody to glycophorin A on the red cells

**Reference** · Uncoated red cells in the same series

[Meinderts 2017](SOURCES.md#29296731) · [PMID 29296731](https://pubmed.ncbi.nlm.nih.gov/29296731/) · [DOI](https://doi.org/10.1182/bloodadvances.2017004671) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5737592/)

> Catalog note · Only the human spleen cell experiments in Figure 2 are indexed. The animal studies in the report do not enter these comparisons.

**Higher** · [Number of phagocytes containing red cells](EVIDENCE.md#spleen-gpa-total)

The number of cells with uptake increased markedly in the antibody-coated condition. Figure 2B shows absolute cell counts. No numerical interval for this contrast was extracted.

- Cells from human spleens tested with red cells · Mixed human spleen cell populations
- Figure 2C indicates n = 5–12 across measurements. The text gives no separate donor count for this comparison. · After one hour
- This comparison shares the uncoated condition with the anti-RhD analysis. The antibodies differ in target and amount bound.
- Article results and figures · Figure 2B–C and Results on uptake of anti-GPA-coated red cells

**Higher** · [Neutrophils as a share of the phagocytic fraction](EVIDENCE.md#spleen-gpa-share)

Neutrophils accounted for up to 65.7% of phagocytic cells with this coating. The authors give 14.3% in the uncoated condition. The upper value is reported as a maximum. It cannot be used to construct a difference in means.

- Cells from human spleens tested with red cells · Mixed human spleen cell populations
- The denominator was all recovered cells that had taken up red cells. Figure 2C indicates n = 5–12 across measurements. The text gives no separate donor count for this comparison. · After one hour
- The denominator excludes cells that did not take up red cells. This is not the proportion of all splenic neutrophils participating.
- Article results and figures · Figure 2B–C and Results on uptake of anti-GPA-coated red cells

- **Input varied** · [Opsonization · promotes · Engulfment](index.html#network/fn.coat~fn.engulf) · The uptake comparison used a different antibody from the anti-RhD contrast. The uncoated reference is shared. [spleen-gpa-total](EVIDENCE.md#spleen-gpa-total) · [spleen-gpa-share](EVIDENCE.md#spleen-gpa-share)
- **Input varied** · [IgG · can mark cells · Opsonization](index.html#network/mol.igg~fn.coat) · This condition changed antibody coating. The two antibody studies here are panels of the same experiment. [spleen-gpa-total](EVIDENCE.md#spleen-gpa-total) · [spleen-gpa-share](EVIDENCE.md#spleen-gpa-share)
- **Response measured** · [Spleen · contains · Phagocyte](index.html#network/site.spleen~cell.phagocyte) · The recovered cells were from a spleen suspension. [spleen-gpa-total](EVIDENCE.md#spleen-gpa-total) · [spleen-gpa-share](EVIDENCE.md#spleen-gpa-share)
- **Response measured** · [Neutrophil · is a · Phagocyte](index.html#network/cell.neutrophil~cell.phagocyte) · Neutrophils were identified among the phagocytes containing red cells. [spleen-gpa-share](EVIDENCE.md#spleen-gpa-share)
- **Related readout** · [Fcγ receptor · can occur on · Phagocyte](index.html#network/mol.fcg~cell.phagocyte) · The coating contrast did not isolate individual Fc receptors. [spleen-gpa-total](EVIDENCE.md#spleen-gpa-total)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="particle-ph"></a>
### After a particle has entered a macrophage

[Open on the network](index.html#network/experiment/particle-ph) · Cell assays · Controlled · Parallel conditions

**Condition** · Macrophages in the M2 culture condition

**Reference** · Macrophages in the M1 culture condition

[Canton 2014](SOURCES.md#25165138) · [PMID 25165138](https://pubmed.ncbi.nlm.nih.gov/25165138/) · [DOI](https://doi.org/10.1091/mbc.E14-05-0967) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4214780/)

> Catalog note · Figure 1 uses human monocyte-derived macrophages. M1 and M2 refer to the two laboratory states in this paper. They are not a complete classification of macrophages in tissue.

**Lower** · [pH of the compartment surrounding an ingested particle](EVIDENCE.md#particle-ph)

M2 compartments reached a stable pH near 4.99 within 10 minutes. M1 compartments stayed near neutral for at least 30 minutes, with mean pH 7.55. Reported SEMs were 0.18 and 0.16 respectively. The figure compares the conditions at 30 minutes.

- Blood monocyte-derived macrophages from at least three human donors · Particle-containing compartments in macrophages
- At least three donors, 6–13 independent experiments across the Figure 1 comparisons. · First 30 minutes after uptake
- The comparison varied a set of differentiation signals. The measurements concern the resulting compartment, not how many particles entered or whether they were destroyed.
- Article results and figures · Figure 1A and 1C and opening Results on compartment pH

- **Response measured** · [Engulfment · precedes · Cargo processing](index.html#network/fn.engulf~fn.after-uptake) · The investigators measured pH after uptake. Lower means more acidic. [particle-ph](EVIDENCE.md#particle-ph)
- **Response measured** · [Macrophage · processes material · Cargo processing](index.html#network/cell.macrophage~fn.after-uptake) · The post-uptake environment was measured within human macrophages. [particle-ph](EVIDENCE.md#particle-ph)
- **Related readout** · [Monocyte · can become · Macrophage](index.html#network/cell.monocyte~cell.macrophage) · Both populations originated from monocytes. The comparison did not estimate a conversion rate. [particle-ph](EVIDENCE.md#particle-ph)
- **Related readout** · [Engulfment · forms · Phagosome](index.html#network/fn.engulf~site.phagosome) · The study selected compartments after they had formed. It did not compare the rate of compartment formation. [particle-ph](EVIDENCE.md#particle-ph)
- **Response measured** · [Phagosome · site of processing · Cargo processing](index.html#network/site.phagosome~fn.after-uptake) · The measured quantity was the pH inside particle-containing vesicles. [particle-ph](EVIDENCE.md#particle-ph)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="cad-activity"></a>
### Activity falls as a component rises

[Open on the network](index.html#network/experiment/cad-activity) · People · Controlled · Randomized groups

**Condition** · C1s inhibition with sutimlimab

**Reference** · Placebo

[Röth 2022](SOURCES.md#35687757) · [PMID 35687757](https://pubmed.ncbi.nlm.nih.gov/35687757/) · [DOI](https://doi.org/10.1182/blood.2021014955) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9437710/)

**Lower** · [Classical complement pathway activity](EVIDENCE.md#cadenza-path)

Mean activity changed from 22.4% to 3.2% with treatment and from 32.8% to 29.3% with placebo. Week 26 SEs 0.5 and 7.0 percentage points.

- Adults with primary cold agglutinin disease without recent transfusion · Serum
- 22 and 20 randomized. Time-specific sample counts are not given in the results paragraph. · Baseline and week 26
- Baseline activity was low in both groups. The percentages refer to a functional test, not patients responding.
- Article and tables · Pharmacodynamics and Figure 5A

**Higher** · [Total C4 concentration](EVIDENCE.md#cadenza-c4)

Mean C4 rose from 0.06 to 0.31 g/L with treatment. The placebo mean was 0.07 g/L at both visits. Week 26 SE 0.02 g/L in each group.

- Adults with primary cold agglutinin disease without recent transfusion · Serum
- 22 and 20 randomized. Time-specific sample counts are not given in the results paragraph. · Baseline and week 26
- A larger circulating pool is compatible with reduced consumption. Turnover was not directly measured.
- Article and tables · Pharmacodynamics and Figure 5B

- **Input varied** · [C1s · helps initiate · Complement activation](index.html#network/mol.c1s~fn.activate-complement) · The classical pathway assay showed lower mean activity at week 26. The assay reports pathway function under its test conditions. [cadenza-path](EVIDENCE.md#cadenza-path)
- **Related readout** · [C1s · cleaves · C4](index.html#network/mol.c1s~mol.c4) · Mean circulating C4 was higher. Protein abundance and the rate of C4 cleavage are different quantities. [cadenza-c4](EVIDENCE.md#cadenza-c4)

Related questions · [Complement consumption and recovery](ATLAS.md#cad-pathway)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="splenic-retention"></a>
### Which red cells remained in the spleen?

[Open on the network](index.html#network/experiment/splenic-retention) · Human tissue · Controlled · Parallel conditions

**Condition** · Red cells with greater relative surface loss

**Reference** · Cells with less surface loss in the organ comparison

[Safeukui 2012](SOURCES.md#22510876) · [PMID 22510876](https://pubmed.ncbi.nlm.nih.gov/22510876/) · [DOI](https://doi.org/10.1182/blood-2012-01-404103) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3398764/)

**Higher** · [Splenic retention of red cells with altered deformability](EVIDENCE.md#spleen-filter)

Greater red cell surface area loss accompanied higher splenic retention. Observed retention spanned 18% to 96%. Reported correlation between surface loss and retention r = .95, P &lt; .0001. No interval extracted.

- Donated human spleens and red cells · Spleen
- Nine adult surgical donors aged 47–72. Figure 3B summarizes nine independent experiments. · Retention during passage through the organ
- The organ preparations allow several measurements from one donor. These observations address mechanical selection. They do not measure immune complex turnover or clinical resistance to disease.
- Article results and figures · Donor description and Results accompanying Figure 3 and supplemental Figure 2

- **Response measured** · [Spleen · performs · Blood filtration](index.html#network/site.spleen~fn.filter) · Retention correlated with the degree of surface loss across graded red cell conditions. This is a gradient within an ex vivo organ study, with repeated measurements per organ. [spleen-filter](EVIDENCE.md#spleen-filter)
- **Related readout** · [Blood filtration · can precede · Engulfment](index.html#network/fn.filter~fn.engulf) · Physical retention alone cannot show whether a cell was ingested. [spleen-filter](EVIDENCE.md#spleen-filter)

Related questions · [Splenic filtration](ATLAS.md#splenic-filter)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="terminal-residual"></a>
### How did LDH differ between groups of blood samples?

[Open on the network](index.html#network/experiment/terminal-residual) · Human samples · Group comparison · Sample groups

**Condition** · Samples below the terminal activity criterion

**Reference** · Samples with detectable residual activity during the same treatment

[Peffault de Latour 2015](SOURCES.md#25477495) · [PMID 25477495](https://pubmed.ncbi.nlm.nih.gov/25477495/) · [DOI](https://doi.org/10.1182/blood-2014-03-560540) · [Reviewed copy](https://ashpublications.org/blood/article-pdf/125/5/775/1388132/775.pdf#page=4)

> Catalog note · The primary report follows 22 treated adults aged 21–72 years. The blood analyses use repeated measurements after at least six months of therapy. The paper separately reports the number of people with an upper respiratory illness and a comparison of infections between visits.

> Checked against · [Full article, Patients and Results, pp. 776 and 778](https://www.researchgate.net/publication/269172056_Assessing_complement_blockade_in_patients_with_paroxysmal_nocturnal_hemoglobinuria_receiving_eculizumab)

**Lower** · [LDH by residual hemolytic activity during treatment](EVIDENCE.md#pnh-activity)

184 of 364 samples (51%) met the study criterion for undetectable activity. These measurements tracked with lower LDH. P = .002 for lower LDH with low activity. In the longitudinal model, CH50 increased by 1.4% per 100 IU/L increase in LDH (95% CI 0.03–2.7).

- People with hemolytic paroxysmal nocturnal hemoglobinuria receiving eculizumab · Serum and blood markers
- 364 samples from 22 people. Median 18 per participant, range 1–31. The median follow-up from the first sample was 13 months, IQR 10–15. · October 2010 to February 2012. Analysis after at least six months of treatment.
- Sample counts differ by person. The same person can contribute to both activity groups. These 22 patients belong to a separate study from the randomized hemoglobin comparison.
- Article and tables · Study design and Statistical analysis. Results, p. 778, Figure 2A and accompanying text. The longitudinal model accounts for repeat measurements and the lower measurement limit.

- **Response measured** · [C5 · C5b initiates · Terminal pathway](index.html#network/mol.c5~fn.terminal-complement) · Samples below the activity criterion had lower LDH. The direction refers to LDH. Sorting 364 samples from 22 people by activity does not define independent patient groups or a comparison over time. [pnh-activity](EVIDENCE.md#pnh-activity)

Related questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="complex-distribution"></a>
### Does rapid disappearance from blood mean greater splenic uptake?

[Open on the network](index.html#network/experiment/complex-distribution) · People · Group comparison · Donor groups

**Condition** · Adults with systemic lupus erythematosus

**Reference** · Healthy adult controls

[Davies 1992](SOURCES.md#1430231) · [PMID 1430231](https://pubmed.ncbi.nlm.nih.gov/1430231/) · [DOI](https://doi.org/10.1172/jci116090) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC443274/) · [Reviewed copy](https://content-assets.jci.org/manuscripts/116000/116090/JCI92116090.pdf)

**Lower** · [Initial half-time of circulating model immune complexes](EVIDENCE.md#complex-blood)

Median blood half-time was 2.15 vs 5.15 minutes. Median time to 90% of maximal liver uptake was 9.0 vs 16.0 minutes. Blood half-time ranges 1.3–6.6 vs 3.6–14 minutes. P &lt; .002 for each group comparison.

- People with lupus and healthy comparison participants · Blood and abdominal organs
- 10 adults with lupus and 12 adult controls. Two patients also had repeat studies. · First minutes after the tracer
- The early decline in blood coincided with liver uptake. Transfer to a second compartment does not establish destruction of the material.
- Article results and figures · Results and Figures 1–2, initial clearance and hepatic uptake

**Lower** · [Splenic uptake and retention of model complexes](EVIDENCE.md#complex-spleen)

Median uptake represented 9.03% vs 23.9% of injected tracer. At 24 hours the spleen retained 39% vs 65.5% of its own peak signal. P &lt; .02 for initial uptake and P &lt; .002 for retention. Retention ranges 24–52% vs 58–73%.

- People with lupus and healthy comparison participants · Blood and abdominal organs
- 10 adults with lupus and 12 adult controls in the main comparison. · First-hour uptake and retention after 24 hours
- The first percentage uses injected tracer. The second uses each organ’s earlier maximum. Neither measures total-body degradation.
- Article results and figures · Results, splenic uptake and retention, Figure 7A–B

- **Response measured** · [Blood · disappearance · Complex clearance](index.html#network/site.blood~fn.complex-disposal) · Blood half-time was shorter in the lupus group. This initial slope does not measure destruction of complexes. [complex-blood](EVIDENCE.md#complex-blood)
- **Response measured** · [Spleen · uptake, retention · Complex clearance](index.html#network/site.spleen~fn.complex-disposal) · Both splenic uptake and retention were lower. The two results describe one comparison of ten people with twelve controls, without identifying the responsible cell type. [complex-spleen](EVIDENCE.md#complex-spleen)

Related questions · [Immune complex handling](ATLAS.md#complex-clearance) · [Splenic filtration](ATLAS.md#splenic-filter)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)

<a id="alveolar-clearance"></a>
### Uptake of dying cells by alveolar macrophages

[Open on the network](index.html#network/experiment/alveolar-clearance) · Cell assays · Group comparison · Donor groups

**Condition** · Sepsis with acute respiratory distress syndrome at enrollment

**Reference** · Sepsis without the syndrome at enrollment

[Mahida 2021](SOURCES.md#34112730) · [PMID 34112730](https://pubmed.ncbi.nlm.nih.gov/34112730/) · [DOI](https://doi.org/10.1183/13993003.00829-2021) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8754102/)

**Lower** · [Macrophages taking up material from dying neutrophils](EVIDENCE.md#am-uptake)

Mean uptake index 7.6% with ARDS versus 22.7% without. P = 0.003. No interval for the difference in the text.

- Ventilated adults with sepsis in Birmingham, grouped by acute respiratory distress syndrome (ARDS) at enrollment · Alveolar macrophages recovered by lavage
- 38 enrolled, 31 with lavage, 22 with sufficient macrophages, 11 per group · Lavage within 48 hours of starting invasive ventilation
- The assay used neutrophils from a different donor. Four initial controls developed ARDS during the admission. The group means concern the assay subset.
- Article results and figures · Sample flow in results and Figure 1A

- **Response measured** · [Alveolar macrophage · carries out · Efferocytosis](index.html#network/cell.alveolar~fn.efferocytosis) · Sufficient macrophages were available from 11 people per group. The assay measured uptake of cells from a separate donor. It cannot give a whole-lung clearance rate. [am-uptake](EVIDENCE.md#am-uptake)

Related questions · [Dying cells in the alveolar space](ATLAS.md#alveolar-uptake)

[Back to Complement and clearance](#f07) · [All experiments](EXPERIMENTS.md)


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

<a id="chiang-tcr"></a>
### A granule marker on cytotoxic T cells

[Open on the network](index.html#network/experiment/chiang-tcr) · Cell assays · Controlled · Parallel conditions

**Condition** · T-cell receptor complex engagement in each CD8 subset

**Reference** · Medium control for that same subset

[Chiang 2024](SOURCES.md#38958468) · [PMID 38958468](https://pubmed.ncbi.nlm.nih.gov/38958468/) · [DOI](https://doi.org/10.1182/blood.2024024499) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11375501/)

> Catalog note · Only the 198 healthy adults contributing the comparisons in Figure 1A are counted here. The paper also discusses 14 volunteers from earlier work and a separate diagnostic cohort.

**Higher** · [Induced surface CD107a in CD8 cells with dim or bright CD57](EVIDENCE.md#chiang-tcr)

Both subsets showed an increase above the medium control. The CD57-negative CD8 subset had a weaker response. The reported coefficients of variation were 0.22 for dim, 0.14 for bright and 0.33 for negative cells. These describe dispersion, not response size.

- 198 healthy adult volunteers · Peripheral blood lymphocytes
- 198 adults. Each percentage is within the stated cell subset. The volunteers also contributed to the other comparisons in this panel. · 3-hour readout
- The investigators changed the receptor stimulus. They did not assign cells to express a particular amount of CD57. No specific granule cargo was quantified in this panel.
- Article results and figures · Figure 1A and Results on exocytosis across healthy adult volunteers

- **Input varied** · [T-cell receptor · can trigger · Degranulation](index.html#network/mol.tcr~fn.release-granule) · The receptor stimulus was varied and the surface marker was measured relative to medium. [chiang-tcr](EVIDENCE.md#chiang-tcr)
- **Response measured** · [Cytotoxic T cell · performs · Degranulation](index.html#network/cell.ctl~fn.release-granule) · The selected CD8 populations showed a signal of granule membrane exposure. [chiang-tcr](EVIDENCE.md#chiang-tcr)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · Surface CD107a was the actual readout. [chiang-tcr](EVIDENCE.md#chiang-tcr)
- **Related readout** · [Degranulation · releases · Perforin](index.html#network/fn.release-granule~mol.perforin) · The surface marker did not quantify released perforin. [chiang-tcr](EVIDENCE.md#chiang-tcr)
- **Related readout** · [CD8 T cell · can become · Cytotoxic T cell](index.html#network/cell.cd8~cell.ctl) · The analysis selected existing subsets. It did not follow their differentiation. [chiang-tcr](EVIDENCE.md#chiang-tcr)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="chiang-nk"></a>
### The same marker on natural killer cells

[Open on the network](index.html#network/experiment/chiang-nk) · Cell assays · Controlled · Parallel conditions

**Condition** · CD16 engagement on CD56-dim NK cells

**Reference** · Medium control for that population

[Chiang 2024](SOURCES.md#38958468) · [PMID 38958468](https://pubmed.ncbi.nlm.nih.gov/38958468/) · [DOI](https://doi.org/10.1182/blood.2024024499) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11375501/)

> Catalog note · Only the 198 healthy adults contributing the comparisons in Figure 1A are counted here. The paper also discusses 14 volunteers from earlier work and a separate diagnostic cohort.

**Higher** · [Induced surface CD107a in CD56-dim natural killer cells](EVIDENCE.md#chiang-nk)

Surface CD107a increased above the medium control. The reported coefficient of variation was 0.20. This describes the variation of the response across samples.

- 198 healthy adult volunteers · Peripheral blood lymphocytes
- 198 adults. Each percentage is within the stated cell subset. The volunteers also contributed to the other comparisons in this panel. · 3-hour readout
- The CD16 and T-cell receptor panels share volunteers but use different cells and stimuli. This readout did not measure loss of target cells.
- Article results and figures · Figure 1A and Results on exocytosis across healthy adult volunteers

- **Input varied** · [CD16 · can trigger · Degranulation](index.html#network/mol.cd16~fn.release-granule) · The CD16 stimulus was varied and a granule membrane marker was recorded. [chiang-nk](EVIDENCE.md#chiang-nk)
- **Response measured** · [NK cell · performs · Degranulation](index.html#network/cell.nk~fn.release-granule) · The response was measured within a selected NK population from the same volunteers as the T-cell panel. [chiang-nk](EVIDENCE.md#chiang-nk)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · This is change in surface CD107a, without a direct measure of granule contents. [chiang-nk](EVIDENCE.md#chiang-nk)
- **Related readout** · [CD16 · mediates · Fc recruitment](index.html#network/mol.cd16~fn.antibody-cell) · Receptor engagement alone did not show destruction of an antibody-coated target. [chiang-nk](EVIDENCE.md#chiang-nk)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="mart-cargo"></a>
### Did two granule proteins change together?

[Open on the network](index.html#network/experiment/mart-cargo) · Cell assays · Controlled · Parallel conditions

**Condition** · Tumor antigen assay without arginine

**Reference** · The study’s arginine-containing reference culture

[Munder 2013](SOURCES.md#23717444) · [PMID 23717444](https://pubmed.ncbi.nlm.nih.gov/23717444/) · [DOI](https://doi.org/10.1371/journal.pone.0063521) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3662698/)

> Catalog note · Only the noninfectious tumor antigen comparisons from Figures 4 and 5 are included. The release and target assays used separate preparations. A technical failure left two donor samples for the protein measurements.

**No clear difference** · [Extracellular perforin in the tumor antigen comparison](EVIDENCE.md#mart-perforin)

The authors report a 10% reduction in released perforin, with no clear difference. Reported as 10% ± 15%, P = 0.423. The spread is transcribed as printed. There were only two donors.

- Healthy donors contributing tumor antigen-reactive CD8 cells · Human CD8 cells and assay fluid
- Two of three donors had usable protein measurements. The third was missing for both proteins because of a technical problem. · 24-hour protein measurement
- This protein measurement is separate from surface CD107a. A small comparison with uncertain direction cannot establish equivalent secretion.
- Article results and figures · Figure 4B and the Results paragraph reporting protein reductions for the two extreme conditions

**Lower** · [Extracellular granzyme B in the tumor antigen comparison](EVIDENCE.md#mart-granzyme)

The authors report a 79% reduction in granzyme B in the assay fluid. Reported as 79% ± 7%, P = 0.004. With two donors, the reported significance cannot establish population precision.

- Healthy donors contributing tumor antigen-reactive CD8 cells · Human CD8 cells and assay fluid
- Two of three donors had usable protein measurements. The third was missing for both proteins because of a technical problem. · 24-hour protein measurement
- The two proteins were measured in the same samples. Their different patterns do not identify the route of release or the number of responding cells.
- Article results and figures · Figure 4B and the Results paragraph reporting protein reductions for the two extreme conditions

- **Response measured** · [Degranulation · releases · Perforin](index.html#network/fn.release-granule~mol.perforin) · The investigators measured extracellular perforin directly. The assay did not track individual granules. [mart-perforin](EVIDENCE.md#mart-perforin)
- **Response measured** · [Degranulation · can release · Granzyme B](index.html#network/fn.release-granule~mol.gzmb) · They measured granzyme B in the same fluid. Only two donors contributed. [mart-granzyme](EVIDENCE.md#mart-granzyme)
- **Response measured** · [Cytotoxic T cell · performs · Degranulation](index.html#network/cell.ctl~fn.release-granule) · The two extracellular proteins are separate readouts of cytotoxic T-cell output. [mart-perforin](EVIDENCE.md#mart-perforin) · [mart-granzyme](EVIDENCE.md#mart-granzyme)
- **Related readout** · [Perforin · supports · Target cell killing](index.html#network/mol.perforin~fn.kill-cell) · Perforin was measured in fluid. The separate target assay did not vary perforin. [mart-perforin](EVIDENCE.md#mart-perforin)
- **Related readout** · [Granzyme B · can contribute · Target cell killing](index.html#network/mol.gzmb~fn.kill-cell) · Less extracellular granzyme B cannot by itself establish less target cell death. [mart-granzyme](EVIDENCE.md#mart-granzyme)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="mart-damage"></a>
### How much target damage was measured?

[Open on the network](index.html#network/experiment/mart-damage) · Cell assays · Controlled · Parallel conditions

**Condition** · Tumor antigen comparison without arginine

**Reference** · The study’s arginine-containing reference condition

[Munder 2013](SOURCES.md#23717444) · [PMID 23717444](https://pubmed.ncbi.nlm.nih.gov/23717444/) · [DOI](https://doi.org/10.1371/journal.pone.0063521) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3662698/)

> Catalog note · Only the noninfectious tumor antigen comparisons from Figures 4 and 5 are included. The release and target assays used separate preparations. A technical failure left two donor samples for the protein measurements.

**No clear difference** · [Antigen-specific target lysis](EVIDENCE.md#mart-damage)

Reported median reductions were 9% and 13% in the higher and lower ranges of relative cell numbers, respectively. Neither contrast was clear. Reported as 9% ± 7% and 13% ± 15%, with P = 0.153 and P = 0.206 respectively.

- Healthy donors contributing tumor antigen-reactive CD8 cells · Human CD8 cells and assay fluid
- Three healthy donors. Duplicate readings within assays were technical repeats. · 4-hour lysis assessment in a separate cell preparation
- Lysis with a control peptide was subtracted. The protein and lysis panels differ in preparation and time. The report does not supply a paired estimate linking the two.
- Article results and figures · Figure 5A and the Results paragraph on antigen-specific lysis

- **Response measured** · [Cytotoxic T cell · can damage targets · Target cell killing](index.html#network/cell.ctl~fn.kill-cell) · The measured outcome was target damage attributable to the antigen comparison. Neither the mechanism nor equivalence was established. [mart-damage](EVIDENCE.md#mart-damage)
- **Response measured** · [Cell recognition · may precede · Target cell killing](index.html#network/fn.recognize-cell~fn.kill-cell) · A control peptide comparison accounted for nonspecific loss of target integrity. [mart-damage](EVIDENCE.md#mart-damage)
- **Related readout** · [Perforin · supports · Target cell killing](index.html#network/mol.perforin~fn.kill-cell) · The contrast did not isolate perforin as a cause. The secreted protein was assayed in a separate preparation. [mart-damage](EVIDENCE.md#mart-damage)
- **Related readout** · [Granzyme B · can contribute · Target cell killing](index.html#network/mol.gzmb~fn.kill-cell) · No individual contribution of granzyme B can be calculated from the lysis result. [mart-damage](EVIDENCE.md#mart-damage)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="fhl-separate-assays"></a>
### Can T cells release granules while causing little target damage?

[Open on the network](index.html#network/experiment/fhl-separate-assays) · Cell assays · Group comparison · Donor groups

**Condition** · Cytotoxic T-cell lines from one child with perforin deficiency

**Reference** · Healthy donor lines, with different control counts for the two assays

[Nagai 2010](SOURCES.md#21152410) · [PMID 21152410](https://pubmed.ncbi.nlm.nih.gov/21152410/) · [DOI](https://doi.org/10.1371/journal.pone.0014173) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2994802/)

> Catalog note · The genetic cohort included 31 children with familial disease. The cell assays shown here concern the perforin-deficient case UPN8 and different numbers of healthy donors in Figures 4 and 5.

**Lower** · [Specific target-cell lysis by cytotoxic T cells](EVIDENCE.md#fhl-lysis)

The patient line showed little separation between lysis of the two targets. Healthy donor lines showed substantially greater lysis of the recognized target. The authors describe loss of specific activity. The figure shows some background lysis. No exact patient percentage or interval extracted.

- A child with perforin deficiency (FHL2) and healthy donors · Blood-derived CD8 T-cell lines
- One FHL2 case described as UPN8 and 24 controls for cytotoxicity · Functional test of established cell lines
- This comparison concerns cell lines from a selected case. It does not quantify a clinical outcome or isolate the effect of changing perforin experimentally.
- Article results and figures · Results on functional analysis of CTL lines, Figure 4, controls and FHL2 panels

**Response detected** · [Relative increase in surface CD107a fluorescence](EVIDENCE.md#fhl-granules)

The index was 5.90 for the patient line and averaged 4.19 in controls. Both showed a rise. Control SD 1.15. No patient interval or formal between-group comparison.

- A child with perforin deficiency (FHL2) and healthy donors · Blood-derived CD8 T-cell lines
- One FHL2 case and four healthy controls for the fluorescence index · Surface measurement after stimulation
- The index divides the change in fluorescence by the unstimulated value. It is distinct from the percentage of positive cells and cannot establish delivery of functional perforin.
- Article results and figures · Degranulation Results, Figure 5 and the fluorescence index definition in Methods

- **Response measured** · [Perforin · supports · Target cell killing](index.html#network/mol.perforin~fn.kill-cell) · Specific lysis was measured in a patient line with a known deficiency. Donors differed in more than one respect and perforin was not assigned. [fhl-lysis](EVIDENCE.md#fhl-lysis)
- **Response measured** · [Cytotoxic T cell · can damage targets · Target cell killing](index.html#network/cell.ctl~fn.kill-cell) · The assay recorded loss of target integrity after contact with cytotoxic T cells. [fhl-lysis](EVIDENCE.md#fhl-lysis)
- **Response measured** · [Cytotoxic T cell · performs · Degranulation](index.html#network/cell.ctl~fn.release-granule) · Surface CD107a rose on the patient’s T cells. That readout can persist when specific target lysis is weak. [fhl-granules](EVIDENCE.md#fhl-granules)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · The relative fluorescence index compares each line with its own baseline. The study reports a summary for four control donors. [fhl-granules](EVIDENCE.md#fhl-granules)
- **Related readout** · [Degranulation · releases · Perforin](index.html#network/fn.release-granule~mol.perforin) · Granule membrane exposure does not measure how much functional perforin reached a target. [fhl-granules](EVIDENCE.md#fhl-granules)
- **Related readout** · [Degranulation · can precede · Target cell killing](index.html#network/fn.release-granule~fn.kill-cell) · The two assays diverged in one case. They used 24 control donors for lysis and four for granule exposure. Neither followed one release event through to target death. [fhl-lysis](EVIDENCE.md#fhl-lysis) · [fhl-granules](EVIDENCE.md#fhl-granules)

Related questions · [Delivery and target loss](ATLAS.md#granule-release)

[Back to Cellular control](#f08) · [All experiments](EXPERIMENTS.md)

<a id="nk-recovery-release"></a>
### Does degranulation recover similarly across graft groups?

[Open on the network](index.html#network/experiment/nk-recovery-release) · Cell assays · Group comparison · Donor groups

**Condition** · Recipients of different graft types at three months

**Reference** · Healthy donors

[Foley 2011](SOURCES.md#21757615) · [PMID 21757615](https://pubmed.ncbi.nlm.nih.gov/21757615/) · [DOI](https://doi.org/10.1182/blood-2011-04-347070) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3172795/)

**Mixed** · [Release of cytotoxic granules after transplantation](EVIDENCE.md#nk-release)

Mean percentages expressing CD107a were 24% after T-cell-depleted grafts and 54% after cord blood grafts versus 40% in healthy donors. Results after T-cell-replete grafts were similar to donors. SEM 3, 3 and 2 percentage points, respectively. P = .0009 and P = .004 for the two contrasts with donors.

- Allogeneic transplant recipients across adult donor and cord blood graft settings · Blood natural killer cells
- 46 adult-donor pairs (32 T-cell-replete and 14 T-cell-depleted grafts) and 10 cord blood recipients. Numbers tested at this visit were not extracted. · Three months after transplantation, within serial follow-up to six months
- Graft characteristics and accompanying therapy varied together. Granule release is an intermediate measure of cell activity.
- Article results and figures · Methods and Figure 2, top panels

- **Response measured** · [NK cell · performs · Degranulation](index.html#network/cell.nk~fn.release-granule) · The CD107a-positive NK fraction was lower after one graft type and higher after another. The groups also differed in treatment. [nk-release](EVIDENCE.md#nk-release)
- **Response measured** · [Degranulation · read out by · CD107a](index.html#network/fn.release-granule~mol.cd107) · Surface CD107a was measured as a marker of granule release. [nk-release](EVIDENCE.md#nk-release)
- **Related readout** · [Degranulation · can precede · Target cell killing](index.html#network/fn.release-granule~fn.kill-cell) · Target death is a separate measurement. [nk-release](EVIDENCE.md#nk-release)

Related questions · [Natural killer cell recovery](ATLAS.md#nk-recovery) · [Delivery and target loss](ATLAS.md#granule-release)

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

- **Input varied** · [IL-6 · can support · Antibody-secreting cell](index.html#network/mol.il6~cell.asc) · The intervention neutralized a signal already in the mixture. The observed decline concerns functional IgG spot counts. [stromal-il6](EVIDENCE.md#stromal-il6)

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

<a id="mite-competition"></a>
### More allergen-specific antibody and more competition

[Open on the network](index.html#network/experiment/mite-competition) · People · Controlled · Randomized groups

**Condition** · Mite allergy tablet in the pediatric trial

**Reference** · Matching placebo in the same trial

[MATIC ](SOURCES.md#nct04145219) · [NCT04145219](https://clinicaltrials.gov/study/NCT04145219?tab=results)

> Catalog note · The participant flow explains the difference between 1,460 randomized children and 1,458 treated. Two in the active arm were randomized in error and never started. Compare the registered participant counts with the antibody and adverse event tables in PMID 39678704.

**Higher** · [Change in mite-specific IgE](EVIDENCE.md#matic-ige)

For D. pteronyssinus, mean changes in log10 IgE concentration (kU/L) were +0.2 vs 0.0. For D. farinae they were +0.3 vs 0.0. Standard deviations were 0.3 vs 0.2 for each species. These describe variation among children.

- Children aged 5–11 with house dust mite allergy in MATIC · Serum
- Canada and Poland only. The figure gives 187 active and 192 placebo recipients at entry and 178 and 184 at the final visit. · Screening to the final visit, after about 52–57 weeks
- Zero is a rounded mean change on a log scale. An increase in binding antibody does not by itself indicate worse symptoms.
- Registry results · Registered outcome 15. Compare the study population with Figure S3 of the publication.

**Higher** · [Change in mite-specific IgG4](EVIDENCE.md#matic-igg4)

For D. pteronyssinus, mean changes in log10 IgG4 concentration (mg/L) were +0.6 vs 0.0. For D. farinae they were +0.7 vs 0.0. Standard deviations were 0.4 vs 0.1 for the first mite and 0.4 vs 0.2 for the second.

- Children aged 5–11 with house dust mite allergy in MATIC · Serum
- Canada and Poland only. The figure gives 187 active and 192 placebo recipients at entry and 178 and 184 at the final visit. · Screening to the final visit, after about 52–57 weeks
- The same children could contribute to both allergen results. A shift in IgG4 concentration alone cannot establish a change in IgE binding or clinical illness.
- Registry results · Registered outcome 16. The publication plots the first comparison in Figure S3.

**Higher** · [Change in serum competition with IgE for allergen binding](EVIDENCE.md#matic-block)

Mean change in the unitless blocking factor was +0.4 vs approximately 0.0 for D. pteronyssinus. Standard deviations were 0.3 and 0.1. The article reports P &lt; .0001 in a post hoc model.

- Children aged 5–11 with house dust mite allergy in MATIC · Serum
- In Canada and Poland, 150 active and 158 placebo recipients at entry, with 103 and 140 contributing to the final means. · Screening to the final visit, after about 52–57 weeks
- The blocking assay has fewer samples than the IgG4 comparison, especially in the active arm. It measures serum activity without identifying how much any one antibody class contributes.
- Registry results · Registered outcome 18 and article Figure S3. The registry rounds the placebo change to −0.0.

- **Response measured** · [IgE · can bind allergen · Antigen binding](index.html#network/mol.ige~fn.bind) · The study measured changes in species-specific IgE on a logarithmic scale. [matic-ige](EVIDENCE.md#matic-ige)
- **Response measured** · [IgG4 · can accompany · IgE competition](index.html#network/mol.igg4~fn.block-ige) · The study measured both the IgG4 concentration and a separate blocking factor. The latter had fewer samples. Only a shared trial is established here. [matic-igg4](EVIDENCE.md#matic-igg4) · [matic-block](EVIDENCE.md#matic-block)
- **Response measured** · [IgE competition · can interfere · Allergen sensing](index.html#network/fn.block-ige~fn.recognize-allergen) · The blocking assay measures competition for IgE binding in serum. It is unitless. [matic-block](EVIDENCE.md#matic-block)
- **Related readout** · [IgE competition · studied alongside · Allergen tolerance](index.html#network/fn.block-ige~fn.allergen) · The serum result is distinct from the children’s clinical response. [matic-block](EVIDENCE.md#matic-block)

Related questions · [Mite allergy and respiratory reports](ATLAS.md#mite-comparisons)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="grass-competition"></a>
### Does more specific IgE mean less blocking?

[Open on the network](index.html#network/experiment/grass-competition) · People · Controlled · Randomized groups

**Condition** · Each grass pollen immunotherapy group

**Reference** · The common placebo group

[Mösges 2018](SOURCES.md#29150857) · [PMID 29150857](https://pubmed.ncbi.nlm.nih.gov/29150857/) · [DOI](https://doi.org/10.1111/all.13358) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5947135/)

> Catalog note · The serum analysis and eye challenge have different inclusion rules. The abstract gives 38.6% for the lowest group, which cannot be reproduced as a whole number out of 43 in the Figure 2 caption. No numerator is inferred. The cited phase III registration belongs to a later trial.

**Higher** · [Grass-specific IgE](EVIDENCE.md#grass-new-ige)

The grass-specific IgE concentration was higher in each active group than with placebo. The report gives P &lt; 0.021 for the active comparisons at the final visit.

- Adults with grass pollen allergy in a phase IIb trial · Serum
- 198 randomized across four groups. The exploratory set required at least one blood sample. Counts by assay at the final visit were not clear from the caption. · Visit 7 after treatment, with baseline at visit 1
- The lowest and highest active groups already had higher specific IgE at baseline. This final-visit comparison cannot establish a greater rise from baseline.
- Article results and figures · Results on immunological changes, Figure 4A and baseline differences in section 3.1 and Table 2

**Higher** · [Grass-specific IgG4](EVIDENCE.md#grass-new-igg4)

Each active group had more grass-specific IgG4 than placebo at visit 7. Reported P &lt; 0.001 for active comparisons at the final visit. Figure 4 shows standard errors.

- Adults with grass pollen allergy in a phase IIb trial · Serum
- 198 randomized across four groups. The exploratory set required at least one blood sample. Counts by assay at the final visit were not clear from the caption. · Visit 7 after treatment, with baseline at visit 1
- The results concern IgG4 concentration. The study did not isolate the contribution of that subclass to the serum function.
- Article results and figures · Results on immunological changes and Figure 4C

**Higher** · [Inhibition of IgE-facilitated allergen binding](EVIDENCE.md#grass-new-block)

Inhibition was greater in each active group. Reported binding reductions in order of increasing assignment were 17.1%, 18.8% and 26.4%. Reported P &lt; 0.001 for each comparison with placebo. The percentages describe reductions in binding.

- Adults with grass pollen allergy in a phase IIb trial · Serum
- 198 randomized across four groups. The exploratory set required at least one blood sample. Counts by assay at the final visit were not clear from the caption. · Visit 7 after treatment, with baseline at visit 1
- Higher inhibition means less binding in this assay. A modest association with the eye test in the pooled analysis did not hold within individual groups.
- Article results and figures · Figure 4D and the Results paragraphs on inhibition and its association with the conjunctival test

- **Response measured** · [IgE · can bind allergen · Antigen binding](index.html#network/mol.ige~fn.bind) · The amount of IgE that recognized grass pollen was measured separately from inhibition. [grass-new-ige](EVIDENCE.md#grass-new-ige)
- **Response measured** · [IgG4 · can accompany · IgE competition](index.html#network/mol.igg4~fn.block-ige) · The investigators report changes in both specific IgG4 and serum inhibition. No IgG4 component was assigned independently. [grass-new-igg4](EVIDENCE.md#grass-new-igg4) · [grass-new-block](EVIDENCE.md#grass-new-block)
- **Response measured** · [IgE competition · can interfere · Allergen sensing](index.html#network/fn.block-ige~fn.recognize-allergen) · The direction refers to increased inhibition of binding. [grass-new-block](EVIDENCE.md#grass-new-block)
- **Related readout** · [IgE competition · studied alongside · Allergen tolerance](index.html#network/fn.block-ige~fn.allergen) · A serum assay and the provocation test used different analysis sets. [grass-new-block](EVIDENCE.md#grass-new-block)

Related questions · [Allergic responses across tissues](ATLAS.md#grass-pollen)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="milk-binding"></a>
### Binding in milk and a separate activity test

[Open on the network](index.html#network/experiment/milk-binding) · People · Controlled · Randomized groups

**Condition** · Maternal influenza vaccine in the trial’s milk sample subset

**Reference** · An active pneumococcal vaccine comparator

[Schlaudecker 2013](SOURCES.md#23967126) · [PMID 23967126](https://pubmed.ncbi.nlm.nih.gov/23967126/) · [DOI](https://doi.org/10.1371/journal.pone.0070867) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3743877/)

**Higher** · [Geometric mean influenza-specific milk IgA concentration](EVIDENCE.md#dhaka-milk)

8.0 versus 2.3 EU/mL. Differences were also seen at birth and six weeks. At twelve months the comparison did not meet the multiplicity-adjusted criterion. 95% CIs 4.2–15.0 and 1.6–3.5 at six months. Adjusted P = 0.04.

- Mothers in the randomized Mother’s Gift trial in Bangladesh · Milk
- 30 versus 27 milk samples from 57 of the 340 trial participants · Six months postpartum
- Total IgA was similar between groups. Milk availability selected a small subset and the units are assay-specific.
- Article and tables · Table 2 and Figure 2

**No clear difference** · [Milk neutralization geometric mean titer](EVIDENCE.md#dhaka-milk-activity)

18.6 versus 15.9 at six months. A clearer difference was present at delivery. 95% CIs 12.3–28.1 and 10.5–24.2 at six months. Unadjusted P = 0.55.

- Mothers in the randomized Mother’s Gift trial in Bangladesh · Milk
- 29 versus 27 milk specimens tested for activity · Six months postpartum
- A difference in binding does not require a detectable difference in this functional test. Precision is limited.
- Article and tables · Table 2, neutralization rows

- **Response measured** · [Antibody · mediates · Antigen binding](index.html#network/mol.antibody~fn.bind) · Specific IgA was measured by binding at six months postpartum. [dhaka-milk](EVIDENCE.md#dhaka-milk)
- **Response measured** · [Antigen binding · can result in · Neutralization](index.html#network/fn.bind~fn.neutralize) · Binding and functional activity were assayed at the same visit with 57 and 56 samples respectively. Neither assay isolates a causal effect of IgA on neutralization. [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity)
- **Response measured** · [Human milk · contains · IgA](index.html#network/site.milk~mol.iga) · The specimen was maternal milk. It gives no infant blood concentration. [dhaka-milk](EVIDENCE.md#dhaka-milk)
- **Related readout** · [Human milk · route for · Maternal transfer](index.html#network/site.milk~fn.transfer) · Maternal milk was sampled. The amount received by an infant was not measured. [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity)

Related questions · [Antibody in human milk](ATLAS.md#milk-antibodies)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="cd40-output"></a>
### Did antibody output follow the change in cell phenotype?

[Open on the network](index.html#network/experiment/cd40-output) · Cell assays · Controlled · Parallel conditions

**Condition** · More CD40 ligand in the later culture

**Reference** · Lower availability in the same starting population

[Arpin 1997](SOURCES.md#9294147) · [PMID 9294147](https://pubmed.ncbi.nlm.nih.gov/9294147/) · [DOI](https://doi.org/10.1084/jem.186.6.931) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2199043/)

> Catalog note · Human B cells came from pediatric tonsil tissue. Table 1 gives experiment counts by subset. The figures for cell markers and secreted immunoglobulins examine related cultures.

**Lower** · [Combined IgG, IgA and IgM output](EVIDENCE.md#cd40-ig)

Greater ligand availability was associated with lower total immunoglobulin output in the later cultures. Figure 4A shows individual values and SD bars. The text gives no interval for a gradient in secretion.

- Tonsil cells from children undergoing tonsillectomy · Immunoglobulin in tonsil B-cell culture fluid
- The figure reports cultures normalized to a million cells. No separate donor count is given in the caption. · During the second culture phase after activation
- The secretion measurement uses a different scale from the fraction of cells with plasma cell markers. These cultures do not measure serum concentrations.
- Article results and figures · Figure 4A and Results on total immunoglobulins

- **Input varied** · [CD40 ligand · context matters · Antibody secretion](index.html#network/mol.cd40l~fn.secrete) · The investigators varied availability of the ligand after initial activation and measured total immunoglobulin. [cd40-ig](EVIDENCE.md#cd40-ig)
- **Response measured** · [Antibody secretion · releases · Antibody](index.html#network/fn.secrete~mol.antibody) · The amount represents three classes combined. [cd40-ig](EVIDENCE.md#cd40-ig)
- **Related readout** · [Memory B cell · can yield · Antibody-secreting cell](index.html#network/cell.memory-b~cell.asc) · Secreted antibody alone cannot enumerate the secreting descendants of memory cells. [cd40-ig](EVIDENCE.md#cd40-ig)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="cd40-classes"></a>
### Which antibody classes differed by starting cell?

[Open on the network](index.html#network/experiment/cd40-classes) · Cell assays · Group comparison · Cell subsets

**Condition** · Cultures started from memory B cells

**Reference** · Cultures started from naive B cells at corresponding signal levels

[Arpin 1997](SOURCES.md#9294147) · [PMID 9294147](https://pubmed.ncbi.nlm.nih.gov/9294147/) · [DOI](https://doi.org/10.1084/jem.186.6.931) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2199043/)

> Catalog note · Human B cells came from pediatric tonsil tissue. Table 1 gives experiment counts by subset. The figures for cell markers and secreted immunoglobulins examine related cultures.

**Higher** · [IgA output by B-cell origin](EVIDENCE.md#origin-iga)

IgA output was higher in cultures started from memory cells. Figure 4 shows SD bars without a contrast interval. The comparison is descriptive.

- Tonsil cells from children undergoing tonsillectomy · Immunoglobulin in tonsil B-cell culture fluid
- The figure reports cultures normalized to a million cells. No separate donor count is given in the caption. · During the second culture phase after activation
- The cells may have switched class before collection. The experiment does not date a switching event.
- Article results and figures · Figure 4B and Results on secreted isotypes

**Higher** · [IgG output by B-cell origin](EVIDENCE.md#origin-igg)

IgG output was higher in cultures started from memory cells. Figure 4 shows SD bars without a contrast interval. The comparison is descriptive.

- Tonsil cells from children undergoing tonsillectomy · Immunoglobulin in tonsil B-cell culture fluid
- The figure reports cultures normalized to a million cells. No separate donor count is given in the caption. · During the second culture phase after activation
- The amount sums over cells. It does not establish secretion by a single cell or affinity for an antigen.
- Article results and figures · Figure 4C and Results on secreted isotypes

**No clear difference** · [IgM output by B-cell origin](EVIDENCE.md#origin-igm)

The two populations produced comparable amounts of IgM in the reported comparison. Figure 4 shows SD bars without a contrast interval. The comparison is descriptive.

- Tonsil cells from children undergoing tonsillectomy · Immunoglobulin in tonsil B-cell culture fluid
- The figure reports cultures normalized to a million cells. No separate donor count is given in the caption. · During the second culture phase after activation
- A descriptive similarity cannot establish equivalence. Total antibody output can differ even with similar IgM.
- Article results and figures · Figure 4D and Results on secreted isotypes

- **Response measured** · [Antibody secretion · releases · Antibody](index.html#network/fn.secrete~mol.antibody) · Each outcome is protein in culture fluid. The classes also contribute to the total in the companion comparison. [origin-iga](EVIDENCE.md#origin-iga) · [origin-igg](EVIDENCE.md#origin-igg) · [origin-igm](EVIDENCE.md#origin-igm)
- **Related readout** · [Memory B cell · can yield · Antibody-secreting cell](index.html#network/cell.memory-b~cell.asc) · The cultures of defined origin produced antibody. Cell numbers and individual secretion rates remain unresolved. [origin-iga](EVIDENCE.md#origin-iga) · [origin-igg](EVIDENCE.md#origin-igg) · [origin-igm](EVIDENCE.md#origin-igm)
- **Related readout** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · These are differences by starting cell type. There was no antigen-specific recall test. [origin-iga](EVIDENCE.md#origin-iga) · [origin-igg](EVIDENCE.md#origin-igg) · [origin-igm](EVIDENCE.md#origin-igm)
- **Related readout** · [CD40 ligand · supports · Class switching](index.html#network/mol.cd40l~fn.switch-class) · The assay cannot establish class switching during the observation period. [origin-iga](EVIDENCE.md#origin-iga) · [origin-igg](EVIDENCE.md#origin-igg) · [origin-igm](EVIDENCE.md#origin-igm)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="supplied-igg"></a>
### How much IgG circulates after replacement?

[Open on the network](index.html#network/experiment/supplied-igg) · People · Over time · Before and after

**Condition** · After the first replacement treatment

**Reference** · Before treatment in the same 96 recipients with paired measurements

[Soumerai 2024](SOURCES.md#38904477) · [PMID 38904477](https://pubmed.ncbi.nlm.nih.gov/38904477/) · [DOI](https://doi.org/10.1182/bloodadvances.2024013073) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11372570/)

**Higher** · [Measured IgG around treatment initiation](EVIDENCE.md#cll-serum)

Median IgG rose from 342.5 to 494.0 mg/dL. Values below 500 mg/dL occurred in 82/96 before and 63/96 after. IQR 214.0–409.5 before and 385.0–586.0 after. Both comparisons P &lt; .0001.

- Adults with chronic lymphocytic leukemia in a Massachusetts health system · Serum
- 96 with testing on both sides of initiation, among 259 recipients with chronic lymphocytic leukemia · Three-month periods around initiation
- Testing was selective. The post-treatment measurement includes donor antibody and does not isolate the patient’s own production.
- Article and tables · Table 4, chronic lymphocytic leukemia, three-month column

- **Response measured** · [Passive supply · can raise · IgG](index.html#network/fn.supplement~mol.igg) · The same people had measurements before and after treatment. Selection for testing and treatment limits interpretation. The comparison cannot identify endogenous synthesis. [cll-serum](EVIDENCE.md#cll-serum)

Related questions · [Starting and continuing replacement](ATLAS.md#cll-cycles) · [Replacement antibodies](ATLAS.md#replacement)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="maternal-ratio"></a>
### Can the antibody concentration rise while the transfer ratio falls?

[Open on the network](index.html#network/experiment/maternal-ratio) · People · Controlled · Randomized groups

**Condition** · Eligible term infants of maternal vaccine recipients in the PREPARE per-protocol analysis

**Reference** · Eligible term infants of placebo recipients in the same analysis

[Madhi 2020](SOURCES.md#32726529) · [PMID 32726529](https://pubmed.ncbi.nlm.nih.gov/32726529/) · [DOI](https://doi.org/10.1056/NEJMoa1908380) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7299433/)

> Catalog note · PREPARE randomized 4,636 pregnant participants. The antibody and infant efficacy analyses have separate eligibility rules. The primary per-protocol analysis used centrally confirmed results. The expanded analysis also used records from hospital admissions. The subsequent South African analysis in PMID 36655191 reuses participants in this study.

> Checked against · [PREPARE registration and publication link](https://clinicaltrials.gov/study/NCT02624947)

**Mixed** · [Newborn to maternal ratio of binding IgG around delivery](EVIDENCE.md#prepare-transfer)

Newborn to maternal ratios were 1.17 vs 1.43. Corresponding newborn geometric means were 9,501 vs 752 in assay units. 95% CIs for the ratios were 1.14–1.19 and 1.38–1.47. For the newborn means, 9,224–9,787 and 719–785.

- The PREPARE per-protocol infant immunogenicity subset. Eligibility included birth at 37 weeks or later and maternal receipt of the assigned injection at least two weeks before delivery. Further exclusions applied. · Maternal and newborn sera
- 2,517 vs 1,322 pairs with anti-F IgG ratios, from 2,557 vs 1,343 infant measurements · Delivery or up to 72 hours afterwards. The study allowed a newborn blood sample within that window if cord blood was unavailable.
- The vaccinated group had a lower ratio alongside a higher absolute newborn concentration. The maternal denominator had also increased. A higher ratio alone does not imply a larger amount transferred.
- Author manuscript · Madhi et al., Table 3, anti-F IgG at delivery, infant results, paired ratios and per-protocol immunogenicity footnote.

- **Response measured** · [IgG · cargo for · Maternal transfer](index.html#network/mol.igg~fn.transfer) · Binding IgG was higher in newborns despite a lower newborn to maternal ratio. Cord blood or a newborn sample within 72 hours was eligible. A concentration ratio cannot identify the transport rate. [prepare-transfer](EVIDENCE.md#prepare-transfer)

Related questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

[Back to Antibodies](#f09) · [All experiments](EXPERIMENTS.md)

<a id="marrow-cells"></a>
### Which plasma cells remained detectable?

[Open on the network](index.html#network/experiment/marrow-cells) · People · Over time · Repeated sampling

**Condition** · Marrow during daratumumab treatment and at progression

**Reference** · Pretreatment marrow in the serial sample

[Frerichs 2020](SOURCES.md#31558675) · [PMID 31558675](https://pubmed.ncbi.nlm.nih.gov/31558675/) · [DOI](https://doi.org/10.3324/haematol.2019.231860) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7271608/) · [Reviewed copy](https://haematologica.org/article/view/9461)

> Source note · The article uses inconsistent mass units across the pneumococcal text and Figure 3 legend. The record gives the investigators’ response proportions without inferring a common absolute concentration.

> Catalog note · The marrow analysis included 25 people aged 43–75. The serum analysis included 30 aged 47–80. In the vaccination comparison the 17 treated patients were aged 55–81 and the ten comparison patients were aged 60–85. These are analysis groups and may overlap.

> Checked against · [Supplemental Tables 1–3, baseline characteristics](https://haematologica.org/article/download/9461/69276)

**Lower** · [Frequency of nonmalignant plasma cells](EVIDENCE.md#dara-plasma)

The frequency of normal plasma cells fell at both assessments. Cells remaining during treatment expressed less surface CD38 and CD19. P = 0.0078 and 0.002 for the frequency changes.

- A marrow substudy of GEN501 participants with relapsed or refractory myeloma · Bone marrow
- 17 of 25 patients in the baseline comparison contributed serial samples · Three months and disease progression
- This is a marrow subset of GEN501. The vaccination series in this paper was drawn from another study.
- Article results and figures · Results and Figure 1B–C

- **Response measured** · [Plasma cell · can express · CD38](index.html#network/cell.plasma~mol.cd38) · Normal plasma cell frequency fell. Residual cells had lower surface CD38. The serial marrow analysis included 17 people and was separate from the vaccination series. [dara-plasma](EVIDENCE.md#dara-plasma)
- **Related readout** · [Antibody production · includes · Antibody secretion](index.html#network/fn.produce-and-deploy-antibodies~fn.secrete) · Fewer plasma cells in a marrow sample do not establish their secretion rate or the antibody concentration in blood. [dara-plasma](EVIDENCE.md#dara-plasma)

Related questions · [Normal plasma cells and vaccination during treatment](ATLAS.md#myeloma-vaccines)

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

<a id="tt-boost-culture"></a>
### What could blood cells secrete after a booster?

[Open on the network](index.html#network/experiment/tt-boost-culture) · People · Over time · Before and after

**Condition** · Cells collected after the booster

**Reference** · The same volunteers’ cells before vaccination

[Ticha 2021](SOURCES.md#34162886) · [PMID 34162886](https://pubmed.ncbi.nlm.nih.gov/34162886/) · [DOI](https://doi.org/10.1038/s41541-021-00344-1) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8222253/)

> Catalog note · The paired booster samples and the 101 blood donations are separate series in this publication. The repeat test was restricted to donors classified as responders in the first round. The donors’ prior vaccination histories were unavailable for the blood donation series.

**Higher** · [Donors with a detectable tetanus-specific IgG secretion signal](EVIDENCE.md#tt-booster-cells)

The assay detected a response in 8 of 11 donors after the booster versus 0 of 11 before. These counts come from paired samples. The report gives no interval for the paired difference in proportions.

- Eleven healthy volunteers providing blood before and after a booster containing tetanus toxoid · Blood cells tested in culture
- 11 paired donors across three experiments. Each donor was counted once per visit. · Blood collected 7–26 days after vaccination compared with prebooster blood. Cells were tested over five days.
- Two strongly reactive postbooster samples also gave a weaker signal with a different toxoid. The pretreatment assay threshold cannot exclude memory in the other samples.
- Article results and figures · Figure 1b–c, accompanying Results and Methods on the blood draw interval

- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · The volunteers had encountered this vaccine antigen before. The study used paired blood samples. [tt-booster-cells](EVIDENCE.md#tt-booster-cells)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · The assay measured newly secreted antibody in culture. [tt-booster-cells](EVIDENCE.md#tt-booster-cells)
- **Response measured** · [B-cell recall · can recruit · Antibody-secreting cell](index.html#network/fn.recall-b~cell.asc) · The donor-level response was based on cells secreting tetanus-specific IgG. [tt-booster-cells](EVIDENCE.md#tt-booster-cells)
- **Response measured** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · This is an IgG secretion signal in cells collected after a booster. [tt-booster-cells](EVIDENCE.md#tt-booster-cells)
- **Related readout** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The assay used mixed blood cells. It did not trace the origin of each secreting cell. [tt-booster-cells](EVIDENCE.md#tt-booster-cells)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="tt-donor-screen"></a>
### How often was a culture response reproduced?

[Open on the network](index.html#network/experiment/tt-donor-screen) · Cell assays · Controlled · Parallel conditions

**Condition** · Tetanus toxoid with the common stimulation

**Reference** · The same stimulation without added toxoid

[Ticha 2021](SOURCES.md#34162886) · [PMID 34162886](https://pubmed.ncbi.nlm.nih.gov/34162886/) · [DOI](https://doi.org/10.1038/s41541-021-00344-1) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8222253/)

> Catalog note · The paired booster samples and the 101 blood donations are separate series in this publication. The repeat test was restricted to donors classified as responders in the first round. The donors’ prior vaccination histories were unavailable for the blood donation series.

**Response detected** · [Donors meeting the tetanus-specific IgG secretion rule](EVIDENCE.md#tt-donor-screen)

41 of 101 met the first response rule. On repeat, 30 of those 41 met it again. The report describes donor variability. Retesting a selected subset cannot estimate agreement for all 101 donors.

- Blood donors in the 101-sample series, without individual vaccination histories · Blood mononuclear cells and paired plasma
- 101 donors tested initially, four technical replicates per condition. Only the 41 initially responsive donors were retested. · Five-day response, followed by repeat testing of initially positive samples
- The rule required the antigen signal to clear a minimum and exceed the background response. Prior exposure and clinical protection were not verified.
- Article results and figures · Figure 2a, accompanying donor-screen Results and supplemental Figure 4

- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · The added antigen elicited detectable IgG secretion in a subset. The response designation refers to those donors. [tt-donor-screen](EVIDENCE.md#tt-donor-screen)
- **Response measured** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · The study required secretion above the background response. Blood donors’ immunization histories were unknown. [tt-donor-screen](EVIDENCE.md#tt-donor-screen)
- **Response measured** · [B-cell recall · can recruit · Antibody-secreting cell](index.html#network/fn.recall-b~cell.asc) · The assay detected antibody-secreting cells. Only initial positives underwent repeat testing. [tt-donor-screen](EVIDENCE.md#tt-donor-screen)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="tt-memory-count"></a>
### Which measurement distinguished responding samples?

[Open on the network](index.html#network/experiment/tt-memory-count) · Human samples · Group comparison · Donor groups

**Condition** · Donations with a repeatedly detectable culture response

**Reference** · Nonresponsive donations from the same screening series

[Ticha 2021](SOURCES.md#34162886) · [PMID 34162886](https://pubmed.ncbi.nlm.nih.gov/34162886/) · [DOI](https://doi.org/10.1038/s41541-021-00344-1) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8222253/)

> Catalog note · The paired booster samples and the 101 blood donations are separate series in this publication. The repeat test was restricted to donors classified as responders in the first round. The donors’ prior vaccination histories were unavailable for the blood donation series.

**Higher** · [Class-switched memory B cells per million blood mononuclear cells](EVIDENCE.md#tt-memory-count)

The confirmed responders had higher counts of switched memory B cells. The authors describe a significant difference in Figure 3a. No numerical interval was extracted.

- Blood donors in the 101-sample series, without individual vaccination histories · Blood mononuclear cells and paired plasma
- 101 donors screened, 30 with confirmed responses, 11 positive only once and 60 initially negative. The caption gives no separate count for every plotted measure. · Cell profiles from the donation compared with the culture response classification
- This count includes cells of other antigen specificities. Donors were grouped by their assay response. Cell composition was not assigned.
- Article results and figures · Figure 3a and Results on the switched memory population

**No clear difference** · [Plasma IgG binding to tetanus toxoid](EVIDENCE.md#tt-plasma-igg)

The study found no clear difference in pre-existing plasma antibody between responder groups. The authors describe a nonsignificant comparison in Figure 3c. No interval was extracted.

- Blood donors in the 101-sample series, without individual vaccination histories · Blood mononuclear cells and paired plasma
- 101 donors screened, 30 with confirmed responses, 11 positive only once and 60 initially negative. The caption gives no separate count for every plotted measure. · Plasma from the donation compared with the culture response classification
- This is antibody already present in plasma. The response rule was based on new secretion by cultured cells from those donors.
- Article results and figures · Figure 3c and Results comparing plasma levels with assay reactivity

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The study measured a memory cell count and classified the secretion response in the same donor series. This is an association. [tt-memory-count](EVIDENCE.md#tt-memory-count)
- **Response measured** · [CD27 · marks a subset · Memory B cell](index.html#network/mol.cd27~cell.memory-b) · The authors used CD27 in the marker definition of class-switched memory B cells. [tt-memory-count](EVIDENCE.md#tt-memory-count)
- **Related readout** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · The result here is antibody already circulating in plasma. It does not measure new antibody output. [tt-plasma-igg](EVIDENCE.md#tt-plasma-igg)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="menc-six-day"></a>
### Did the early memory response differ after priming?

[Open on the network](index.html#network/experiment/menc-six-day) · People · Controlled · Randomized groups

**Condition** · Prior MenC vaccination, pooling three assigned schedules

**Reference** · No prior MenC vaccination

[Khatami 2014](SOURCES.md#25020050) · [PMID 25020050](https://pubmed.ncbi.nlm.nih.gov/25020050/) · [DOI](https://doi.org/10.1371/journal.pone.0101672) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4096514/)

> Catalog note · The parent trial enrolled 509 infants in the UK and Malta. At the Oxford site, 404 entered the study and 332 had at least one memory result according to the Results. The four counts in the abstract total 333. The atlas uses Figure 1 for each visit. Table 1 appears to misprint the interval for the one versus two CRM doses. That interval is omitted. CRM and TT refer to the vaccine carrier proteins CRM197 and tetanus toxoid.

**Higher** · [Early MenC-specific memory B cells per million blood mononuclear cells](EVIDENCE.md#menc-six-day)

The primed groups had more detectable MenC-specific memory B cells than the previously unprimed group. The pooled comparison on the log10 scale gave F(1,72) = 49.9 and P &lt; 0.0001. Table 1 gives no interval for this pooled contrast.

- Healthy term infants in Oxford with an evaluable visit, enrolled at 6–12 weeks of age · Blood mononuclear cells, MenC-specific memory estimated from IgG-secreting cells after culture
- 57 evaluable children from three primed groups (23, 19 and 15) versus 19 controls. The extra visit was assigned to a subset. · Six days after vaccination at 12 months
- The comparison pools three schedules and refers to this visit only. It measures neither the first appearance of memory cells nor protection against illness.
- Article and tables · Figure 1, visit 6, Table 1 and Results on MenC-specific memory B cells

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The assigned primary schedule preceded a shared vaccination at 12 months. The later assay estimated specific memory by counting IgG-secreting cells. The study did not trace individual cells. [menc-six-day](EVIDENCE.md#menc-six-day)
- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · The readout concerned a response to the same antigen after different priming histories. For children without prior MenC vaccination, this was a first vaccine exposure to MenC. [menc-six-day](EVIDENCE.md#menc-six-day)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · Antibody secretion in a cell assay was used to estimate memory cell frequency. It does not measure the rate of antibody production in the child. [menc-six-day](EVIDENCE.md#menc-six-day)
- **Response measured** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · The readout used MenC-specific IgG secretion in culture. Circulating protective activity was a different outcome. [menc-six-day](EVIDENCE.md#menc-six-day)

Related questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="menc-crm-tt"></a>
### Same number of doses, different carrier vaccines

[Open on the network](index.html#network/experiment/menc-crm-tt) · People · Controlled · Randomized groups

**Condition** · One primary MenC vaccine with a CRM197 carrier

**Reference** · One primary MenC vaccine with a tetanus toxoid carrier

[Khatami 2014](SOURCES.md#25020050) · [PMID 25020050](https://pubmed.ncbi.nlm.nih.gov/25020050/) · [DOI](https://doi.org/10.1371/journal.pone.0101672) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4096514/)

> Catalog note · The parent trial enrolled 509 infants in the UK and Malta. At the Oxford site, 404 entered the study and 332 had at least one memory result according to the Results. The four counts in the abstract total 333. The atlas uses Figure 1 for each visit. Table 1 appears to misprint the interval for the one versus two CRM doses. That interval is omitted. CRM and TT refer to the vaccine carrier proteins CRM197 and tetanus toxoid.

**Lower** · [MenC memory B cells per million at one month, CRM versus TT](EVIDENCE.md#menc-crm-tt)

Difference in mean log10 MenC-specific memory B cells per million blood mononuclear cells, −0.52 (first group minus reference). Reported 95% CI −0.78 to −0.26. Unadjusted P = 0.0001 and Bonferroni-adjusted P = 0.001.

- Healthy term infants in Oxford with an evaluable visit, enrolled at 6–12 weeks of age · Blood mononuclear cells, MenC-specific memory estimated from IgG-secreting cells after culture
- 57 versus 34 children with evaluable samples. These groups recur in other contrasts at this visit. · One month after the common vaccination at 12 months
- The contrast concerns two vaccine products. The study cannot attribute it solely to the carrier. Undetected values were assigned half the detection limit for analysis.
- Article and tables · Figure 1, visit 7, Table 1 and Results on MenC-specific memory B cells

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The assigned primary schedule preceded a shared vaccination at 12 months. The later assay estimated specific memory by counting IgG-secreting cells. The study did not trace individual cells. [menc-crm-tt](EVIDENCE.md#menc-crm-tt)
- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · Both groups had previously encountered MenC through vaccination. The earlier products differed. [menc-crm-tt](EVIDENCE.md#menc-crm-tt)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · Antibody secretion in a cell assay was used to estimate memory cell frequency. It does not measure the rate of antibody production in the child. [menc-crm-tt](EVIDENCE.md#menc-crm-tt)
- **Response measured** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · The readout used MenC-specific IgG secretion in culture. Circulating protective activity was a different outcome. [menc-crm-tt](EVIDENCE.md#menc-crm-tt)

Related questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="menc-tt-control"></a>
### How did adjustment for multiple comparisons affect the interpretation?

[Open on the network](index.html#network/experiment/menc-tt-control) · People · Controlled · Randomized groups

**Condition** · One primary MenC vaccine with a tetanus toxoid carrier

**Reference** · No prior MenC vaccination

[Khatami 2014](SOURCES.md#25020050) · [PMID 25020050](https://pubmed.ncbi.nlm.nih.gov/25020050/) · [DOI](https://doi.org/10.1371/journal.pone.0101672) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4096514/)

> Catalog note · The parent trial enrolled 509 infants in the UK and Malta. At the Oxford site, 404 entered the study and 332 had at least one memory result according to the Results. The four counts in the abstract total 333. The atlas uses Figure 1 for each visit. Table 1 appears to misprint the interval for the one versus two CRM doses. That interval is omitted. CRM and TT refer to the vaccine carrier proteins CRM197 and tetanus toxoid.

**Inconclusive** · [MenC memory B cells per million at one month, TT versus no priming](EVIDENCE.md#menc-tt-control)

Difference in mean log10 MenC-specific memory B cells per million blood mononuclear cells, 0.42 (first group minus reference). Reported 95% CI 0.08 to 0.765. Unadjusted P = 0.02 and Bonferroni-adjusted P = 0.09.

- Healthy term infants in Oxford with an evaluable visit, enrolled at 6–12 weeks of age · Blood mononuclear cells, MenC-specific memory estimated from IgG-secreting cells after culture
- 34 versus 21 children with evaluable samples. These groups recur in other contrasts at this visit. · One month after the common vaccination at 12 months
- The reported interval excludes zero but the adjusted P value exceeds 0.05. The study tested several pairs of groups. Undetected values were assigned half the detection limit for analysis.
- Article and tables · Figure 1, visit 7, Table 1 and Results on MenC-specific memory B cells

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The assigned primary schedule preceded a shared vaccination at 12 months. The later assay estimated specific memory by counting IgG-secreting cells. The study did not trace individual cells. [menc-tt-control](EVIDENCE.md#menc-tt-control)
- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · The readout concerned a response to the same antigen after different priming histories. For children without prior MenC vaccination, this was a first vaccine exposure to MenC. [menc-tt-control](EVIDENCE.md#menc-tt-control)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · Antibody secretion in a cell assay was used to estimate memory cell frequency. It does not measure the rate of antibody production in the child. [menc-tt-control](EVIDENCE.md#menc-tt-control)
- **Response measured** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · The readout used MenC-specific IgG secretion in culture. Circulating protective activity was a different outcome. [menc-tt-control](EVIDENCE.md#menc-tt-control)

Related questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="menc-crm-control"></a>
### How different were the previously unprimed children at one month?

[Open on the network](index.html#network/experiment/menc-crm-control) · People · Controlled · Randomized groups

**Condition** · One primary MenC vaccine with a CRM197 carrier

**Reference** · No prior MenC vaccination

[Khatami 2014](SOURCES.md#25020050) · [PMID 25020050](https://pubmed.ncbi.nlm.nih.gov/25020050/) · [DOI](https://doi.org/10.1371/journal.pone.0101672) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4096514/)

> Catalog note · The parent trial enrolled 509 infants in the UK and Malta. At the Oxford site, 404 entered the study and 332 had at least one memory result according to the Results. The four counts in the abstract total 333. The atlas uses Figure 1 for each visit. Table 1 appears to misprint the interval for the one versus two CRM doses. That interval is omitted. CRM and TT refer to the vaccine carrier proteins CRM197 and tetanus toxoid.

**No clear difference** · [MenC memory B cells per million at one month, CRM versus no priming](EVIDENCE.md#menc-crm-control)

Difference in mean log10 MenC-specific memory B cells per million blood mononuclear cells, −0.10 (first group minus reference). Reported 95% CI −0.41 to 0.21. Unadjusted P = 0.51 and Bonferroni-adjusted P = 1.0.

- Healthy term infants in Oxford with an evaluable visit, enrolled at 6–12 weeks of age · Blood mononuclear cells, MenC-specific memory estimated from IgG-secreting cells after culture
- 57 versus 21 children with evaluable samples. These groups recur in other contrasts at this visit. · One month after the common vaccination at 12 months
- The interval includes zero. Similarity at this visit would not rule out an earlier difference. Undetected values were assigned half the detection limit for analysis.
- Article and tables · Figure 1, visit 7, Table 1 and Results on MenC-specific memory B cells

- **Response measured** · [Memory B cell · supports · B-cell recall](index.html#network/cell.memory-b~fn.recall-b) · The assigned primary schedule preceded a shared vaccination at 12 months. The later assay estimated specific memory by counting IgG-secreting cells. The study did not trace individual cells. [menc-crm-control](EVIDENCE.md#menc-crm-control)
- **Response measured** · [Antigen recall · includes · B-cell recall](index.html#network/fn.recall-antigen~fn.recall-b) · The readout concerned a response to the same antigen after different priming histories. For children without prior MenC vaccination, this was a first vaccine exposure to MenC. [menc-crm-control](EVIDENCE.md#menc-crm-control)
- **Response measured** · [B-cell recall · renews · Antibody secretion](index.html#network/fn.recall-b~fn.secrete) · Antibody secretion in a cell assay was used to estimate memory cell frequency. It does not measure the rate of antibody production in the child. [menc-crm-control](EVIDENCE.md#menc-crm-control)
- **Response measured** · [B-cell recall · can yield IgG · IgG](index.html#network/fn.recall-b~mol.igg) · The readout used MenC-specific IgG secretion in culture. Circulating protective activity was a different outcome. [menc-crm-control](EVIDENCE.md#menc-crm-control)

Related questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="pertussis-tonsil"></a>
### Recall in tonsil after childhood priming

[Open on the network](index.html#network/experiment/pertussis-tonsil) · Human samples · Group comparison · Donor groups

**Condition** · Earlier whole-cell priming

**Reference** · Earlier acellular priming

[McCarthy 2024](SOURCES.md#38290045) · [PMID 38290045](https://pubmed.ncbi.nlm.nih.gov/38290045/) · [DOI](https://doi.org/10.1093/infdis/jiae034) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11420794/)

> Catalog note · The investigators recruited the surgical cohort at the Royal Victoria Eye and Ear Hospital in Dublin. The nasal samples came from a separate group of volunteers.

**Higher** · [Resident-phenotype CD4 responses to pertussis antigens](EVIDENCE.md#pertussis-tonsil)

Tonsil contained more CD4 cells with a resident phenotype than blood. Within tonsil the whole-cell primed group had higher frequencies of responders producing IFN-γ or IL-17. Descriptive result. No interval was extracted.

- Adults undergoing elective tonsillectomy with documented childhood priming histories · Tonsil and blood
- 20 adult surgical patients, 10 in each childhood vaccination group · Adult tissue sampling long after childhood vaccination
- The tissue comparison and the historical vaccine contrast have different designs. Tissue sampling at surgery selects a clinical population.
- Article and tables · Figure 2A–B and tonsil results

- **Response measured** · [Resident memory T cell · supports · Local memory](index.html#network/cell.trm~fn.tissue-memory) · The study compared local antigen responses between historical vaccination groups. The two tissue comparisons use different donors. A resident phenotype cannot establish uninterrupted residence since childhood. [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil)
- **Related readout** · [Local retention · supports · Resident memory T cell](index.html#network/fn.retain-and-organize-cells-at-a-site~cell.trm) · A cross-sectional sample cannot determine how long the responding cells have been present. [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil)

Related questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall) · [Persistence in skin](ATLAS.md#resident-cells)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="pertussis-nasal"></a>
### Recall in nasal tissue after childhood priming

[Open on the network](index.html#network/experiment/pertussis-nasal) · Human samples · Group comparison · Donor groups

**Condition** · Earlier whole-cell priming

**Reference** · Earlier acellular priming

[McCarthy 2024](SOURCES.md#38290045) · [PMID 38290045](https://pubmed.ncbi.nlm.nih.gov/38290045/) · [DOI](https://doi.org/10.1093/infdis/jiae034) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11420794/)

> Catalog note · The investigators recruited the surgical cohort at the Royal Victoria Eye and Ear Hospital in Dublin. The nasal samples came from a separate group of volunteers.

**Higher** · [Nasal CD4 memory responses to pertussis antigens](EVIDENCE.md#pertussis-nasal)

Responsive cells were detected in 80–90% of donors depending on the antigen. Frequencies producing IFN-γ or IL-17 were higher in the whole-cell primed group. Descriptive result. No interval was extracted.

- Healthy adults with childhood vaccination histories · Nasal mucosa
- 20 adult nasal sample donors · 20–30 years after childhood vaccination
- This is a separate sample of healthy donors. Intervening exposures and age could affect results. No subsequent illness was ascertained here.
- Article and tables · Figure 2C–D and nasal tissue results

- **Response measured** · [Resident memory T cell · supports · Local memory](index.html#network/cell.trm~fn.tissue-memory) · The study compared local antigen responses between historical vaccination groups. The two tissue comparisons use different donors. A resident phenotype cannot establish uninterrupted residence since childhood. [pertussis-nasal](EVIDENCE.md#pertussis-nasal)
- **Related readout** · [Local retention · supports · Resident memory T cell](index.html#network/fn.retain-and-organize-cells-at-a-site~cell.trm) · A cross-sectional sample cannot determine how long the responding cells have been present. [pertussis-nasal](EVIDENCE.md#pertussis-nasal)

Related questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall) · [Persistence in skin](ATLAS.md#resident-cells)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="zoster-recall-response"></a>
### How long did the measured boost last?

[Open on the network](index.html#network/experiment/zoster-recall-response) · People · Controlled · Randomized groups

**Condition** · Zoster vaccine

**Reference** · Placebo at the same follow-up visits

[Levin 2008](SOURCES.md#18419349) · [PMID 18419349](https://pubmed.ncbi.nlm.nih.gov/18419349/) · [DOI](https://doi.org/10.1086/528696) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4014857/)

**Higher** · [Cell-mediated immunity and antibody following immunization](EVIDENCE.md#sps-recall)

At six weeks and one year, estimated increases over placebo were 85% and 42% for responder cell frequency, 120% and 60% for ELISpot and 78% and 20% for antibody. Cellular responses remained elevated at year three. At six weeks both cellular responses were lower at age 70 or above than at 60–69 years (both P &lt; .001). Figure 3 shows 95% intervals.

- Adults aged 60 or older in the two-site immunology substudy of the Shingles Prevention Study · Blood
- 1,395 at baseline in the immune substudy. Usable specimens varied by assay and visit. · Baseline, six weeks and years 1, 2 and 3
- These are adjusted increases over contemporaneous placebo, not percentages of people responding. Placebo ELISpot values drifted over time. Group patterns cannot assign protection to individual markers.
- Article and tables · Table 2 and Figures 2–4, responses over time and by age

- **Response measured** · [Antigen recall · includes · T-cell recall](index.html#network/fn.recall-antigen~fn.recall-t) · The trial compared cellular response measures across visits. Relative increases describe group responses, not the proportion protected. [sps-recall](EVIDENCE.md#sps-recall)

Related questions · [Recall in older adults](ATLAS.md#zoster-age)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)

<a id="titer-duration"></a>
### Does the early antibody difference last for a year?

[Open on the network](index.html#network/experiment/titer-duration) · People · Controlled · Randomized groups

**Condition** · Higher-antigen influenza vaccine in adults aged 65 or older

**Reference** · Standard formulation

[Kim 2016](SOURCES.md#27473306) · [PMID 27473306](https://pubmed.ncbi.nlm.nih.gov/27473306/) · [DOI](https://doi.org/10.1016/j.vaccine.2016.07.018) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4996724/)

**Mixed** · [Serum antibody responses at four weeks and one year](EVIDENCE.md#flu-age-persist)

The higher-antigen formulation produced larger antibody responses at day 28. The groups had similar responses at day 365. Figure 1 displays 95% confidence intervals. Exact limits were not extracted.

- Community adults 65 and over in Nashville enrolled before the 2010–11 season · Blood and serum
- 105 randomized, 53 versus 52. Figure 1 reports serum samples from 51 vs 52 at baseline and 49 vs 51 at each later visit. Separate cellular analyses included subsets of 12–26 per group. · Days 28 and 365
- Later responses may also reflect intervening exposures. A failure to detect separation in this study is not a test of equivalence.
- Article and tables · Figure 1A–B, sample counts, antibody ratios and results on serum titers

- **Response measured** · [Persistence · titers over time · Blood](index.html#network/fn.persist~site.blood) · A larger response at day 28 gave way to similar serum titers at day 365. Later exposures were possible. Similar titers cannot establish equivalence or identify which cells made the antibody. [flu-age-persist](EVIDENCE.md#flu-age-persist)

Related questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

[Back to Immune memory](#f10) · [All experiments](EXPERIMENTS.md)


<a id="f11"></a>
## F11 · Regulation and tolerance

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

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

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

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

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

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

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

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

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

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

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

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="grass-eye"></a>
### Which participants needed more allergen to react?

[Open on the network](index.html#network/experiment/grass-eye) · People · Controlled · Randomized groups

**Condition** · Each assigned grass pollen group among protocol completers

**Reference** · Placebo among protocol completers

[Mösges 2018](SOURCES.md#29150857) · [PMID 29150857](https://pubmed.ncbi.nlm.nih.gov/29150857/) · [DOI](https://doi.org/10.1111/all.13358) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5947135/)

> Catalog note · The serum analysis and eye challenge have different inclusion rules. The abstract gives 38.6% for the lowest group, which cannot be reproduced as a whole number out of 43 in the Figure 2 caption. No numerator is inferred. The cited phase III registration belongs to a later trial.

**Higher** · [Participants whose eye response threshold improved by at least one step](EVIDENCE.md#grass-eye)

In order of increasing assignment, 38.6%, 51.2% and 46.3% improved versus 25.6% with placebo. The report gives P = 0.023 for the middle group versus placebo. This is not a common P value for all groups.

- Adults who completed treatment under the modified per-protocol criteria · Conjunctival response
- Modified per-protocol groups of 43, 41 and 41 active recipients and 39 placebo recipients, from 198 randomized. · Visit 7 after treatment, with baseline at visit 1
- The abstract’s 38.6% is incompatible with a simple proportion out of 43 in the Figure 2 caption. The counts were not reconstructed. This selected comparison does not test lasting tolerance.
- Article results and figures · Abstract percentages, Figure 2A caption for denominators and Results on visit 7

- **Response measured** · [Allergen sensing · can coexist with · Allergen tolerance](index.html#network/fn.recognize-allergen~fn.allergen) · The investigators measured a short-term clinical response threshold. Serum competition was measured separately. This endpoint does not show that tolerance persisted. [grass-eye](EVIDENCE.md#grass-eye)
- **Related readout** · [IgE competition · studied alongside · Allergen tolerance](index.html#network/fn.block-ige~fn.allergen) · An observed eye response cannot identify the extent of IgE competition. [grass-eye](EVIDENCE.md#grass-eye)

Related questions · [Allergic responses across tissues](ATLAS.md#grass-pollen)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="foxp3-high"></a>
### Does the RNA change have a protein counterpart?

[Open on the network](index.html#network/experiment/foxp3-high) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-2 exposure of CD4 cells rich in CD25

**Reference** · The same subset without added IL-2

[Zorn 2006](SOURCES.md#16645171) · [PMID 16645171](https://pubmed.ncbi.nlm.nih.gov/16645171/) · [DOI](https://doi.org/10.1182/blood-2006-02-004747) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1895505/)

> Catalog note · The data here are the healthy donor comparisons in Figure 1. The patient series in the same paper is a different experiment.

**Higher** · [FOXP3 RNA in the CD25-rich fraction](EVIDENCE.md#foxp3-rna)

The relative FOXP3 RNA signal increased with IL-2. Figure 1A does not give a donor-level interval for this contrast.

- Healthy donors contributing CD4 cells separated by surface CD25 · Human CD4 T-cell subsets
- The panels show a cell preparation. The number of independent donors behind the displayed comparison is not stated. · 6 hours
- This comparison uses the two conditions without an added T-cell receptor stimulus. A transcript response does not measure suppression.
- Article results and figures · Figure 1A and Results on healthy donor CD4 subsets

**Higher** · [FOXP3 protein in the CD25-rich fraction](EVIDENCE.md#foxp3-blot)

The FOXP3 band was stronger with IL-2. Qualitative blot comparison. No numerical fold change or donor interval was extracted.

- Healthy donors contributing CD4 cells separated by surface CD25 · Human CD4 T-cell subsets
- The panels show a cell preparation. The number of independent donors behind the displayed comparison is not stated. · 18 hours
- The blot represents a cell population. It cannot distinguish higher expression per responding cell from a change in the fraction expressing the protein.
- Article results and figures · Figure 1B and accompanying Results on protein expression

- **Input varied** · [IL-2 · can increase · FOXP3](index.html#network/mol.il2~mol.foxp3) · IL-2 was varied. The RNA and protein comparisons used different times. [foxp3-rna](EVIDENCE.md#foxp3-rna) · [foxp3-blot](EVIDENCE.md#foxp3-blot)
- **Response measured** · [FOXP3 · programs · Regulatory T cell](index.html#network/mol.foxp3~cell.treg) · FOXP3 expression was read in a subset enriched for regulatory cells. FOXP3 function was not manipulated. [foxp3-rna](EVIDENCE.md#foxp3-rna) · [foxp3-blot](EVIDENCE.md#foxp3-blot)
- **Input varied** · [IL-2 · supports · Regulatory T cell](index.html#network/mol.il2~cell.treg) · The response to IL-2 was a molecular feature of the selected fraction. Survival and cell number were not the endpoints. [foxp3-rna](EVIDENCE.md#foxp3-rna) · [foxp3-blot](EVIDENCE.md#foxp3-blot)
- **Related readout** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · Neither expression assay measured the ability to suppress another cell. [foxp3-rna](EVIDENCE.md#foxp3-rna) · [foxp3-blot](EVIDENCE.md#foxp3-blot)

Related questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="foxp3-negative"></a>
### What about the CD25-negative fraction?

[Open on the network](index.html#network/experiment/foxp3-negative) · Cell assays · Controlled · Parallel conditions

**Condition** · IL-2 exposure of CD25-negative CD4 cells

**Reference** · The same subset without added IL-2

[Zorn 2006](SOURCES.md#16645171) · [PMID 16645171](https://pubmed.ncbi.nlm.nih.gov/16645171/) · [DOI](https://doi.org/10.1182/blood-2006-02-004747) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1895505/)

> Catalog note · The data here are the healthy donor comparisons in Figure 1. The patient series in the same paper is a different experiment.

**No response detected** · [FOXP3 RNA in the CD25-negative fraction](EVIDENCE.md#foxp3-neg-rna)

The study detected no corresponding increase in FOXP3 RNA in the CD25-negative fraction. No estimate of the smallest detectable response was given for this comparison.

- Healthy donors contributing CD4 cells separated by surface CD25 · Human CD4 T-cell subsets
- The panels show a cell preparation. The number of independent donors behind the displayed comparison is not stated. · 6 hours
- A lack of induction in this assay cannot establish that the cells never express FOXP3.
- Article results and figures · Figure 1A and Results on CD25-negative cells

**No response detected** · [FOXP3 protein in the CD25-negative fraction](EVIDENCE.md#foxp3-neg-blot)

The authors did not detect an increase in FOXP3 protein in this fraction. The panel is a qualitative blot without a donor-level interval.

- Healthy donors contributing CD4 cells separated by surface CD25 · Human CD4 T-cell subsets
- The panels show a cell preparation. The number of independent donors behind the displayed comparison is not stated. · 18 hours
- A protein signal below detection cannot establish absence from every cell.
- Article results and figures · Figure 1B and Results comparing cells from the same person

- **Input varied** · [IL-2 · can increase · FOXP3](index.html#network/mol.il2~mol.foxp3) · The authors used a different CD4 subset from the same study. The two subset comparisons are not independent replications. [foxp3-neg-rna](EVIDENCE.md#foxp3-neg-rna) · [foxp3-neg-blot](EVIDENCE.md#foxp3-neg-blot)
- **Related readout** · [FOXP3 · programs · Regulatory T cell](index.html#network/mol.foxp3~cell.treg) · This subset serves as a contrast to the regulatory population. Its function was not tested. [foxp3-neg-rna](EVIDENCE.md#foxp3-neg-rna) · [foxp3-neg-blot](EVIDENCE.md#foxp3-neg-blot)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="df-il2-share"></a>
### Regulatory cells as a share of CD4 cells

[Open on the network](index.html#network/experiment/df-il2-share) · People · Controlled · Randomized groups

**Condition** · Each IL-2 group in the adult diabetes trial

**Reference** · The common placebo group

[Hartemann 2013](SOURCES.md#24622415) · [PMID 24622415](https://pubmed.ncbi.nlm.nih.gov/24622415/) · [DOI](https://doi.org/10.1016/S2213-8587%2813%2970113-X)

> Catalog note · The primary report describes 24 randomized adults and an age range of 18–55 years. The registry lists 25 enrolled and eligibility of 18–50. The atlas uses the reported analysis groups. The immune profiling paper by Rosenzwajg describes the same trial.

**Higher** · [Increase in regulatory cells as a percentage of CD4 cells](EVIDENCE.md#df-il2-share)

The reported mean increases were 2.8%, 3.9% and 4.8% across IL-2 groups in order of increasing dose, versus 0.5% with placebo. SDs were 1.2, 1.8, 1.9 and 0.4 in the same order. Each comparison with placebo had P = 0.0039.

- Adults with established insulin-dependent type 1 diabetes in France · Circulating regulatory CD4 T cells
- Six randomized per group, 24 adults in total. The cellular denominator was CD4 T cells. · During follow-up through day 60. The abstract does not give the precise visit for the quoted increase.
- The percentages use the notation of the abstract. They are not necessarily differences at day 60. The three estimates share one placebo group.
- Abstract · Abstract, Methods and Findings on the regulatory fraction

- **Input varied** · [IL-2 · supports · Regulatory T cell](index.html#network/mol.il2~cell.treg) · IL-2 was assigned. The primary report compared changes in the percentage with placebo. [df-il2-share](EVIDENCE.md#df-il2-share)
- **Response measured** · [Regulatory T cell · often a subset · CD4 T cell](index.html#network/cell.treg~cell.cd4) · The fraction uses CD4 cells as its denominator. The count is available separately for the same trial. [df-il2-share](EVIDENCE.md#df-il2-share)
- **Related readout** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · Counting marker-defined cells did not measure their suppressive activity. [df-il2-share](EVIDENCE.md#df-il2-share)

Related questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="df-il2-count"></a>
### Did the circulating count also rise?

[Open on the network](index.html#network/experiment/df-il2-count) · People · Controlled · Randomized groups

**Condition** · IL-2 groups in the trial’s immune profiling report

**Reference** · The shared trial placebo group

[Rosenzwajg 2015](SOURCES.md#25634360) · [PMID 25634360](https://pubmed.ncbi.nlm.nih.gov/25634360/) · [DOI](https://doi.org/10.1016/j.jaut.2015.01.001) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8153751/)

> Catalog note · This secondary analysis of DF-IL2 shares the 24-person trial reported by Hartemann. Its absolute cell counts are a different endpoint. The paper also cites other trials that did not contribute to Figure 1.

**Higher** · [Absolute regulatory CD4 T-cell count in blood](EVIDENCE.md#df-il2-count)

The absolute regulatory cell counts rose alongside the increase in the regulatory fraction. The authors report P &lt; 0.0001 for the count analysis. This is not a separate comparison at each visit.

- Adults with established insulin-dependent type 1 diabetes in France · Circulating regulatory CD4 T cells
- 24 adults in the per-protocol analysis, six per assignment. The report does not give a separate denominator for every plotted visit. · Serial blood samples through day 60
- This is the same trial as the fraction result. Circulating abundance alone cannot distinguish proliferation from redistribution or measure clinical benefit.
- Article results and figures · Results section on CD4 regulatory cells and Figure 1B, absolute counts

- **Input varied** · [IL-2 · supports · Regulatory T cell](index.html#network/mol.il2~cell.treg) · The same intervention was examined using absolute blood counts in a second report of DF-IL2. [df-il2-count](EVIDENCE.md#df-il2-count)
- **Related readout** · [Regulatory T cell · often a subset · CD4 T cell](index.html#network/cell.treg~cell.cd4) · An absolute count complements the fraction but does not use CD4 cells as its denominator. [df-il2-count](EVIDENCE.md#df-il2-count)
- **Related readout** · [Regulatory T cell · mediates · Immune restraint](index.html#network/cell.treg~fn.regulatory) · A count alone does not establish suppressive function. [df-il2-count](EVIDENCE.md#df-il2-count)

Related questions · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="joint-feedback"></a>
### Which joint signals changed when a restraint was removed?

[Open on the network](index.html#network/experiment/joint-feedback) · Human tissue · Controlled · Parallel conditions

**Condition** · Neutralization of endogenous IL-10

**Reference** · Isotype control in rheumatoid synovial cultures

[Katsikis 1994](SOURCES.md#8163935) · [PMID 8163935](https://pubmed.ncbi.nlm.nih.gov/8163935/) · [DOI](https://doi.org/10.1084/jem.179.5.1517) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2191503/)

> Catalog note · The atlas uses the day 1 neutralization and isotype-control rows of Table 1. The paper counts cultures separately by cytokine and day. The biopsy series used for staining has a different denominator.

**Higher** · [TNF protein in synovial culture fluid](EVIDENCE.md#joint-tnf)

Mean TNF was 2,236 versus 1,168 pg/mL. SEs were 649 and 380 pg/mL. These describe the two means, without a paired interval.

- Synovial membrane cultures from people with rheumatoid arthritis · Fluid from cultured synovial tissue
- The day 1 control row lists 10 cultures for TNF. The isotype row gives no separate count. · Day 1
- The denominator is cultures. A shift in the accumulated protein does not identify the producing cells or predict disease activity in a patient.
- Article and table excerpts · Table 1, day 1 TNF column, anti-IL-10 and isotype rows

**Higher** · [IL-1β protein in synovial culture fluid](EVIDENCE.md#joint-il1)

Mean IL-1β was 2,899 versus 1,542 pg/mL. SEs were 991 and 660 pg/mL. The paired difference has no interval in Table 1.

- Synovial membrane cultures from people with rheumatoid arthritis · Fluid from cultured synovial tissue
- The day 1 control row lists 9 cultures for IL-1β. The isotype row gives no separate count. · Day 1
- The denominator is cultures. A shift in the accumulated protein does not identify the producing cells or predict disease activity in a patient.
- Article and table excerpts · Table 1, day 1 IL-1β column, anti-IL-10 and isotype rows

**No clear difference** · [IL-6 protein in synovial culture fluid](EVIDENCE.md#joint-il6)

Mean IL-6 was 160 versus 142 ng/mL. The authors found no clear effect on IL-6. SEs were 61 and 56 ng/mL respectively. The small comparison cannot establish equivalence.

- Synovial membrane cultures from people with rheumatoid arthritis · Fluid from cultured synovial tissue
- The day 1 control row lists 7 cultures for IL-6. The isotype row gives no separate count. · Day 1
- A lack of a clear IL-6 change in this preparation does not rule out regulation in other settings. Culture counts vary by cytokine.
- Article and table excerpts · Table 1, day 1 IL-6 column, anti-IL-10 and isotype rows, and abstract summary

- **Input varied** · [IL-10 · supports · Inflammation control](index.html#network/mol.il10~fn.limit-activation) · Blocking IL-10 removes a regulatory signal. Higher output during blockade is consistent with restraint by the original signal. [joint-tnf](EVIDENCE.md#joint-tnf) · [joint-il1](EVIDENCE.md#joint-il1) · [joint-il6](EVIDENCE.md#joint-il6)
- **Input varied** · [Inflammation control · can limit · Mediator release](index.html#network/fn.limit-activation~fn.release-mediators) · The authors varied one regulatory input. Two mediators rose and one had no clear change. [joint-tnf](EVIDENCE.md#joint-tnf) · [joint-il1](EVIDENCE.md#joint-il1) · [joint-il6](EVIDENCE.md#joint-il6)
- **Input varied** · [IL-10 · can limit output · TNF](index.html#network/mol.il10~mol.tnf) · The result is for less IL-10 activity relative to control. Higher TNF is consistent with the inhibitory arrow. [joint-tnf](EVIDENCE.md#joint-tnf)
- **Input varied** · [IL-10 · can limit output · IL-1β](index.html#network/mol.il10~mol.il1b) · The inhibition experiment measured IL-1β in the fluid without resolving how it was processed. [joint-il1](EVIDENCE.md#joint-il1)
- **Response measured** · [Synovium · site of release · Mediator release](index.html#network/site.synovium~fn.release-mediators) · Each result uses its own culture count. [joint-tnf](EVIDENCE.md#joint-tnf) · [joint-il1](EVIDENCE.md#joint-il1) · [joint-il6](EVIDENCE.md#joint-il6)
- **Response measured** · [Mediator release · can include · IL-6](index.html#network/fn.release-mediators~mol.il6) · IL-6 was measured in the same panel and did not show a clear response. [joint-il6](EVIDENCE.md#joint-il6)
- **Response measured** · [Mediator release · can include · TNF](index.html#network/fn.release-mediators~mol.tnf) · TNF in culture fluid was one response to blocking the regulatory signal. [joint-tnf](EVIDENCE.md#joint-tnf)
- **Response measured** · [Mediator release · can include · IL-1β](index.html#network/fn.release-mediators~mol.il1b) · The reported protein concentration does not identify a processing mechanism. [joint-il1](EVIDENCE.md#joint-il1)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="leap-negative"></a>
### Peanut allergy at age five

[Open on the network](index.html#network/experiment/leap-negative) · People · Controlled · Randomized groups

**Condition** · Early peanut consumption

**Reference** · Original avoidance assignment

[Du Toit 2015](SOURCES.md#25705822) · [PMID 25705822](https://pubmed.ncbi.nlm.nih.gov/25705822/) · [DOI](https://doi.org/10.1056/nejmoa1414850) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4416404/)

> [Source notice](https://www.nejm.org/doi/10.1056/NEJMx150044) · The journal corrected the units used in converting peanut-specific IgG4 and the expression for the IgG4 to IgE ratio in the Figure 3 legend. The atlas reports the direction of change. Clinical allergy counts in Figure 2 also agree with the registry.

> Catalog note · Table S8 compares avoidance with consumption, in that order, across baseline strata. The US registry displays nonserious and serious events separately. The same child can enter both categories.

> Checked against · [LEAP appendix, Table S7 for serious events and S8 for participant and event comparisons](https://www.nejm.org/doi/suppl/10.1056/NEJMoa1414850/suppl_file/nejmoa1414850_appendix.pdf#page=21)

**Lower** · [Peanut allergy at age five, initially skin-test negative](EVIDENCE.md#leap-negative)

5 of 267 (1.9%) versus 36 of 263 (13.7%). Absolute difference 11.8 percentage points in favor of the consumption group. 95% CI 3.4–20.3 percentage points.

- Infants with severe eczema, egg allergy or both enrolled in the UK LEAP trial · Clinical allergy assessment
- 530 evaluated of 542 in the initially negative stratum · Age 60 months
- The protocol used supervised food challenges for most participants and an algorithm for others. The analysis concerns infants meeting trial eligibility criteria.
- Article and tables · Figure 2 and Results, negative stratum. Counts checked against NCT00329784 outcome 1.

- **Response measured** · [Allergen sensing · can coexist with · Allergen tolerance](index.html#network/fn.recognize-allergen~fn.allergen) · At five years, among initially skin-test-negative children, allergy was less frequent by the trial definition. Clinical challenge or adjudication addresses reactivity. It cannot identify the cellular mechanism of tolerance. [leap-negative](EVIDENCE.md#leap-negative)
- **Related readout** · [IgE competition · studied alongside · Allergen tolerance](index.html#network/fn.block-ige~fn.allergen) · An allergy endpoint cannot establish the extent of antibody competition. The two reports reuse participants and have different analysis sets. [leap-negative](EVIDENCE.md#leap-negative)

Related questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="leap-avoidance"></a>
### After a year of avoidance

[Open on the network](index.html#network/experiment/leap-avoidance) · People · Controlled · Randomized groups

**Condition** · Early peanut consumption

**Reference** · Original avoidance assignment

[Du Toit 2016](SOURCES.md#26942922) · [PMID 26942922](https://pubmed.ncbi.nlm.nih.gov/26942922/) · [DOI](https://doi.org/10.1056/nejmoa1514209) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12333932/)

**Lower** · [Peanut allergy after the avoidance year](EVIDENCE.md#leap-avoidance)

13 of 270 (4.8%) versus 52 of 280 (18.6%). P &lt; 0.001.

- Children returning from LEAP for LEAP-On · Clinical allergy assessment
- 550 participants with known outcome, 515 assessed by challenge · Age 72 months after a year of planned avoidance
- The two groups differed in adherence to avoidance. This is follow-up of the original trial with a new protocol, not a second independent randomization.
- Article and tables · Figure 1 and outcome ascertainment. Counts checked against NCT01366846 outcome 2.

- **Response measured** · [Allergen sensing · can coexist with · Allergen tolerance](index.html#network/fn.recognize-allergen~fn.allergen) · After a common year of planned avoidance in the follow-up cohort, allergy was less frequent by the trial definition. Clinical challenge or adjudication addresses reactivity. It cannot identify the cellular mechanism of tolerance. [leap-avoidance](EVIDENCE.md#leap-avoidance)
- **Related readout** · [IgE competition · studied alongside · Allergen tolerance](index.html#network/fn.block-ige~fn.allergen) · An allergy endpoint cannot establish the extent of antibody competition. The two reports reuse participants and have different analysis sets. [leap-avoidance](EVIDENCE.md#leap-avoidance)

Related questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="inhibitor-replacement"></a>
### Activity and swelling during C1 inhibitor replacement

[Open on the network](index.html#network/experiment/inhibitor-replacement) · People · Controlled · Randomized crossover

**Condition** · C1 inhibitor replacement during the prevention period

**Reference** · Placebo period in the same six people

[Waytes 1996](SOURCES.md#8628358) · [PMID 8628358](https://pubmed.ncbi.nlm.nih.gov/8628358/) · [DOI](https://doi.org/10.1056/nejm199606203342503) · [Reviewed copy](https://www.nejm.org/doi/pdf/10.1056/nejm199606203342503)

**Mixed** · [Functional C1 inhibitor, C4 and swelling scores](EVIDENCE.md#hae-protein)

Functional C1 inhibitor rose promptly after replacement. C4 reached the normal range by 24 hours. Mean total daily swelling scores were 0.191 during replacement vs 0.500 during placebo. Standard errors for the daily scores were 0.044 and 0.089, P &lt; .001 by analysis of variance.

- Patients with hereditary angioedema and reduced functional C1 inhibitor · Plasma and swelling symptoms
- Six participants in a crossover comparison, with 90 daily observations per period. Four participants continued androgen therapy. · Two 17-day prevention periods separated by at least three weeks
- The 90 measurements per period came from six people. Separate analyses of acute attacks counted individual treatments. The crossover comparison does not establish mediation by the measured proteins.
- Article and tables · Methods and results of the prophylaxis study, Figure 1 and Table 1, total daily symptom score

- **Input varied** · [C1 inhibitor · supports · Protease control](index.html#network/mol.c1inh~fn.protease-control) · Functional inhibitor activity rose and swelling scores fell. Ninety daily observations per period came from six people. C4 also changed, but the comparison cannot identify which cascade mediated symptom relief. [hae-protein](EVIDENCE.md#hae-protein)

Related questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="myeloid-suppression"></a>
### Do myeloid cells differ in their suppression of T-cell division?

[Open on the network](index.html#network/experiment/myeloid-suppression) · Cell assays · Group comparison · Donor groups

**Condition** · Myeloid cells from people with severe sepsis or septic shock

**Reference** · Myeloid cells from healthy participants

[Mathias 2017](SOURCES.md#27163951) · [PMID 27163951](https://pubmed.ncbi.nlm.nih.gov/27163951/) · [DOI](https://doi.org/10.1097/sla.0000000000001783) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5102824/)

**No clear difference** · [T-cell division in the presence of a myeloid population](EVIDENCE.md#icu-myeloid-assay)

Both sources of myeloid cells reduced T-cell division. The authors found no clear difference in the extent of suppression between sources. No confidence interval for the between-group comparison was extracted.

- Adults in surgical intensive care with severe sepsis or septic shock at the University of Florida · Human blood cell comparison
- Cells from four patients and four controls in Figure 2B. The responding T cells were from healthy donors. · Laboratory comparison on a small subset
- The larger study sampled 74 patients and included 67 in its longitudinal analysis. The cell comparison used four patients and four controls. A higher blood frequency need not mean greater suppression per cell.
- Article and tables · Figure 2A–B, including its sample counts

- **Response measured** · [Suppressor myeloid cells · tested for · Immune restraint](index.html#network/cell.mdsc~fn.regulatory) · Both groups reduced division of healthy donor T cells. The comparison between four donors per group was inconclusive. Cell frequencies in the larger cohort answer another question. [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay)

Related questions · [Regulation during critical illness](ATLAS.md#regulation-in-icu)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="regulatory-frequency"></a>
### Does a change in regulatory cell frequency establish tolerance?

[Open on the network](index.html#network/experiment/regulatory-frequency) · People · Controlled · Randomized groups

**Condition** · Abatacept in stage 1 type 1 diabetes

**Reference** · Placebo

[Russell 2023](SOURCES.md#36920087) · [PMID 36920087](https://pubmed.ncbi.nlm.nih.gov/36920087/) · [DOI](https://doi.org/10.2337/dc22-2200) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10154649/)

> Source note · The methods describe complete samples for 46 and 48 participants. The limitations section gives 42 and 47 for the mechanistic substudy. The clinical endpoint used the randomized groups.

**Mixed** · [Activated follicular helper, naive and regulatory CD4 T cells](EVIDENCE.md#stage1-regulators)

Activated follicular helper and regulatory cell frequencies declined during treatment. The naive fraction increased. Frequencies returned toward baseline a year after stopping. P = 0.0067 for the reported regulatory cell change from baseline.

- Children and adults at stage 1 of type 1 diabetes with islet autoantibodies · Peripheral blood
- Immune subset with complete sampling. Methods report 46 versus 48. Discussion reports 42 versus 47. · During one year of therapy and one year after withdrawal
- The paper gives different subset counts in the methods and discussion. Fractions do not establish cell loss or the net effect on regulation within pancreatic tissue.
- Article and tables · Figure 3, immune analyses and limitations

- **Related readout** · [Regulatory T cell · supports · Self-tolerance](index.html#network/cell.treg~fn.self-tolerance) · The blood cell fractions changed in different directions. None directly tests suppression of a self-reactive response. The paper gives two counts for the sampled subset. The reported P value concerns change from baseline. [stage1-regulators](EVIDENCE.md#stage1-regulators)

Related questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)

<a id="checkpoint-marker"></a>
### An activation marker after CTLA-4 blockade

[Open on the network](index.html#network/experiment/checkpoint-marker) · People · Over time · Before and after

**Condition** · Blood after ipilimumab in the six-person presurgical comparison

**Reference** · Pretreatment blood from the same cohort

[Carthon 2010](SOURCES.md#20460488) · [PMID 20460488](https://pubmed.ncbi.nlm.nih.gov/20460488/) · [DOI](https://doi.org/10.1158/1078-0432.ccr-10-0569) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2919850/)

**Higher** · [CD4 cells with high ICOS expression](EVIDENCE.md#ipi-icos)

The frequency of ICOS-high CD4 cells rose in blood at both visits. In a separate comparison, it was higher in treated than untreated tumor tissue. Blood, P = 0.036 at each visit versus pretreatment. Tumor tissue, P = 0.004 between groups. No intervals were extracted.

- Adults with localized bladder cancer receiving preoperative ipilimumab · Blood and tumor tissue
- 12 participants across two treatment cohorts. Figure 3B follows six patients in blood. Figure 1B compares five treated and ten untreated tumor samples. · Preoperative treatment and surgery. Figure 3 compares blood at weeks three and seven with pretreatment.
- The two small cohorts differed in exposure. The separate retrospective melanoma analysis in the paper is excluded here. This study did not examine the gut immune response.
- Article and tables · Results and Figures 3B (serial blood) and 1B (tumor tissue), CD4 analyses in the presurgical study.

- **Response measured** · [Checkpoint control · activation marker · ICOS](index.html#network/fn.checkpoint~mol.icos) · The frequency of CD4 cells with high ICOS expression increased. This link uses the serial blood results in Figure 3B. Tumor samples and a separate melanoma analysis answer other questions. [ipi-icos](EVIDENCE.md#ipi-icos)
- **Related readout** · [CTLA-4 · example of · Checkpoint control](index.html#network/mol.ctla4~fn.checkpoint) · The treatment targeted CTLA-4. The readout was ICOS expression, without a direct measure of receptor occupancy or inhibitory signaling. [ipi-icos](EVIDENCE.md#ipi-icos)

Related questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

[Back to Regulation and tolerance](#f11) · [All experiments](EXPERIMENTS.md)


<a id="f12"></a>
## F12 · Repair and recovery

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

- **Input varied** · [Fibroblast · can influence · Keratinocyte](index.html#network/cell.fibroblast~cell.keratinocyte) · Investigators changed contact with fibroblasts and counted cells that moved beyond the starting area. [keratinocyte-move](EVIDENCE.md#keratinocyte-move)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · Cell numbers and migration inform two aspects of repair. Neither is a measure of wound closure. [keratinocyte-count](EVIDENCE.md#keratinocyte-count) · [keratinocyte-move](EVIDENCE.md#keratinocyte-move)
- **Related readout** · [Keratinocyte · moves across gaps · Wound closure](index.html#network/cell.keratinocyte~fn.close) · Movement was measured on a culture surface, without an intact human wound. [keratinocyte-move](EVIDENCE.md#keratinocyte-move)

Related questions · [Wound repair](ATLAS.md#wound-repair)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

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

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="burn-cover"></a>
### Closure and water loss after a burn

[Open on the network](index.html#network/experiment/burn-cover) · People · Controlled · Randomized groups

**Condition** · Suprathel dressing

**Reference** · Mepilex Ag dressing

[Hundeshagen 2018](SOURCES.md#28557869) · [PMID 28557869](https://pubmed.ncbi.nlm.nih.gov/28557869/) · [DOI](https://doi.org/10.1097/BCR.0000000000000584) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5700875/)

> Catalog note · One person in each arm required a graft after the initial assessment and was excluded. The paper reports some later proportions over 30 per arm despite uneven enrollment. The atlas retains the medians and does not reconstruct those counts.

**No clear difference** · [Time to complete epithelial coverage](EVIDENCE.md#dress-closure)

Median time to coverage was 12 days in both groups. P = 0.75. No interval for the difference in medians was reported.

- Children and adults with partial-thickness burns treated as outpatients · Burned skin
- 32 versus 30 assigned. One in each group was excluded after the burn progressed to require grafting. · Follow-up to closure
- Visit-based assessments limit timing precision. Similar medians do not show that all wounds closed at the same rate.
- Article results and figures · Results paragraph reporting median time to complete re-epithelialization and exclusions in the first Results paragraph

**No clear difference** · [Water loss through previously burned skin](EVIDENCE.md#dress-water)

No clear difference between dressings was reported. Water loss through the affected skin remained higher than through unburned skin in each group. Figure 2C gives the comparison graphically. No between-group interval was extracted.

- Children and adults with partial-thickness burns treated as outpatients · Burned skin
- 62 randomized. The separate count with water-loss measurements was not given in the figure caption. · One month after injury
- The comparison with unburned skin used a nearby or contralateral site. It was distinct from the randomized comparison of dressings.
- Article results and figures · Results on skin properties and Figure 2C, water evaporation in g/m²/h

- **Response measured** · [Wound closure · restores cover · Epidermis](index.html#network/fn.close~site.epidermis) · The trial timed epithelial coverage in a clinical wound. It did not trace which cells closed the defect. [dress-closure](EVIDENCE.md#dress-closure)
- **Response measured** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · Closure and later water loss were assessed separately. The report does not estimate their association for individual participants. [dress-water](EVIDENCE.md#dress-water)
- **Response measured** · [Epidermis · provides · Skin barrier](index.html#network/site.epidermis~fn.maintain-skin-barrier) · Water loss reflects permeability of the healing surface. The unburned comparison was a site control. [dress-water](EVIDENCE.md#dress-water)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · Time to closure alone cannot identify how much fibroblasts contributed. [dress-closure](EVIDENCE.md#dress-closure)

Related questions · [Wound repair](ATLAS.md#wound-repair) · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="paired-wounds"></a>
### Can early wound area and water loss diverge?

[Open on the network](index.html#network/experiment/paired-wounds) · People · Controlled · Paired site controls

**Condition** · Forearm treated with topical surfactant

**Reference** · Saline on the opposite forearm

[Mirastschijski 2020](SOURCES.md#32054903) · [PMID 32054903](https://pubmed.ncbi.nlm.nih.gov/32054903/) · [DOI](https://doi.org/10.1038/s41598-020-59394-5) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7018835/)

> Catalog note · Only the randomized human forearm comparisons are indexed. Wound area and water loss were exploratory secondary measures. The report also describes separate laboratory and animal studies.

**Lower** · [Residual area of standardized superficial wounds](EVIDENCE.md#paired-area)

A smaller fraction of the initial area remained on the surfactant side at both early visits. The later visits showed no clear separation. Exploratory paired tests gave P = 0.038 and P = 0.003. The primary endpoints concerned tolerability.

- Healthy adult volunteers in a single-center phase I study · Forearm skin
- 24 people in the full analysis. Multiple wounds were summarized by arm. The protocol subset comprised 18 people. · Days 2 and 4, with subsequent follow-up
- The study was open label. A difference in remaining area is distinct from time to complete closure.
- Article results and figures · Human study, wound area results, Figure 6B and Table 3

**Inconclusive** · [Water loss over the healing surface](EVIDENCE.md#paired-water)

The investigators found no clear difference in mean water loss between forearms. No between-arm confidence interval was extracted. The authors questioned the validity of this measure for distinguishing fresh coverage from an open wound.

- Healthy adult volunteers in a single-center phase I study · Forearm skin
- 24 participants enrolled. Multiple sites within a person are repeated measurements. · Serial visits during healing
- The measurement did not reliably separate newly covered and open sites. An insensitive measurement can obscure a real difference.
- Article results and figures · Human study, secondary outcome on transepidermal water loss and Figure 7

- **Response measured** · [Wound closure · restores cover · Epidermis](index.html#network/fn.close~site.epidermis) · The remaining wound area was recorded over several visits. Individual sites within a person share that person’s biology. [paired-area](EVIDENCE.md#paired-area)
- **Response measured** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · Early wound area and water permeability did not give the same contrast. The authors report limited discrimination of the water-loss measurement. [paired-water](EVIDENCE.md#paired-water)
- **Response measured** · [Epidermis · provides · Skin barrier](index.html#network/site.epidermis~fn.maintain-skin-barrier) · The investigators measured water flux at healing skin sites. It is an imperfect indicator of the state of the surface. [paired-water](EVIDENCE.md#paired-water)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · This comparison measured surface area without isolating a fibroblast contribution. [paired-area](EVIDENCE.md#paired-area)

Related questions · [Wound repair](ATLAS.md#wound-repair) · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="foot-division"></a>
### More dividing epidermal cells in an intact skin model

[Open on the network](index.html#network/experiment/foot-division) · Cell assays · Controlled · Parallel conditions

**Condition** · Constructs made with the ulcer-derived fibroblast strain

**Reference** · Constructs with either of the two intact-skin strains

[Maione 2015](SOURCES.md#25343343) · [PMID 25343343](https://pubmed.ncbi.nlm.nih.gov/25343343/) · [DOI](https://doi.org/10.1089/ten.TEC.2014.0414) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4410281/)

> Catalog note · The human skin models used one selected fibroblast strain per condition in Figures 3 and 4. The three replicate constructs per condition cannot stand for three independent patients. No mouse healing data enter these comparisons.

**Higher** · [Proportion of basal keratinocytes with a DNA synthesis signal](EVIDENCE.md#foot-division)

The proportion with labeling in the ulcer-derived condition was 44% higher than with the diabetic control and 47% higher than with the nondiabetic control. Figure 3 gives means and SDs and marks P &lt; 0.05. These are relative differences.

- Selected patient-derived foot fibroblasts and human keratinocytes · Reconstructed epidermis and fibroblast support
- Triplicate constructs per condition. One selected fibroblast strain represented each source. · Final six-hour observation in the intact skin model
- Label incorporation reflects DNA synthesis in the intact model. It does not give the rate at which a wound closes.
- Article results and figures · Figure 3, basal layer labeling and corresponding Results

- **Input varied** · [Fibroblast · can influence · Keratinocyte](index.html#network/cell.fibroblast~cell.keratinocyte) · The support cells were varied and proliferation of the keratinocytes was measured. The strain and donor origin changed together. [foot-division](EVIDENCE.md#foot-division)
- **Related readout** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · This panel assessed intact tissue. The paper used separate constructs to measure wound coverage. [foot-division](EVIDENCE.md#foot-division)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="foot-closure"></a>
### How much of the same starting gap was covered?

[Open on the network](index.html#network/experiment/foot-closure) · Cell assays · Controlled · Parallel conditions

**Condition** · Standard wound model on the ulcer-derived fibroblast support

**Reference** · The same wound model on either intact-skin support

[Maione 2015](SOURCES.md#25343343) · [PMID 25343343](https://pubmed.ncbi.nlm.nih.gov/25343343/) · [DOI](https://doi.org/10.1089/ten.TEC.2014.0414) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4410281/)

> Catalog note · The human skin models used one selected fibroblast strain per condition in Figures 3 and 4. The three replicate constructs per condition cannot stand for three independent patients. No mouse healing data enter these comparisons.

**Lower** · [Percentage of the original gap covered by migrating epithelium](EVIDENCE.md#foot-closure)

Mean closure was 36% on the ulcer-derived support. The wounds on both reference supports were completely or nearly completely covered. Figure 4 reports means and SDs and marks P &lt; 0.05. Exact reference percentages were not read from the graph.

- Selected patient-derived foot fibroblasts and human keratinocytes · Reconstructed epidermis and fibroblast support
- Triplicate constructs per condition. One selected fibroblast strain represented each source. · 72 hours after the standardized wound was placed on the support
- The wound tissue was standardized and placed on different supports. Donor-specific differences remain. This experiment cannot estimate healing time for a person with an ulcer.
- Article results and figures · Figure 4 and Results on re-epithelialization after 72 hours

- **Input varied** · [Fibroblast · supports · Wound closure](index.html#network/cell.fibroblast~fn.close) · The authors changed the fibroblast strain beneath a standardized wound. One strain per group limits what can be attributed to disease. [foot-closure](EVIDENCE.md#foot-closure)
- **Response measured** · [Wound edge · site of · Wound closure](index.html#network/site.edge~fn.close) · The distance covered from the epithelial edge was measured relative to the original gap. [foot-closure](EVIDENCE.md#foot-closure)
- **Response measured** · [Keratinocyte · moves across gaps · Wound closure](index.html#network/cell.keratinocyte~fn.close) · The endpoint was epithelial advance. The separate proliferation experiment used different constructs. [foot-closure](EVIDENCE.md#foot-closure)
- **Related readout** · [Wound closure · helps restore · Skin barrier](index.html#network/fn.close~fn.maintain-skin-barrier) · The coverage result contains no water-loss measurement. [foot-closure](EVIDENCE.md#foot-closure)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="airway-signals"></a>
### Which airway cells carried the signal?

[Open on the network](index.html#network/experiment/airway-signals) · People · Controlled · Randomized groups

**Condition** · IL-5 blockade with mepolizumab

**Reference** · Placebo in the same study as the eosinophil counts

[Flood-Page 2003](SOURCES.md#14523040) · [PMID 14523040](https://pubmed.ncbi.nlm.nih.gov/14523040/) · [DOI](https://doi.org/10.1172/JCI17974) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC198522/)

> Catalog note · The introduction describes reuse of biopsies from the trial reported in PMID 12406833. Methods describes 24 completing but 11 per arm. Normal controls in this report do not form the placebo group.

**Lower** · [Fraction of bronchial eosinophils with detectable TGF-β1 RNA](EVIDENCE.md#airway-tgfb-rna)

The median fraction at baseline was 76%. The fraction fell more with mepolizumab than with placebo. P = 0.04 for the percentage. The separate comparison of positive cell numbers gave P = 0.03.

- Volunteers with mild atopic asthma from the original mepolizumab trial · Bronchial biopsy
- Methods states 24 completed and lists 11 per arm. The discrepancy and marker-specific sample sizes remain unresolved. · Before treatment and two weeks after the final infusion
- A different baseline statistic, 86%, starts with all cells positive for this RNA and asks what fraction are eosinophils. The denominators cannot be interchanged.
- Article results and figures · Results on TGF-β1 expression by eosinophils, percentage panel b and cell number panel a

**Lower** · [TGF-β1 protein concentration in airway washings](EVIDENCE.md#airway-tgfb-protein)

TGF-β1 concentration decreased relative to placebo. P = 0.042. The text provides no interval for the difference.

- Volunteers with mild atopic asthma from the original mepolizumab trial · Bronchoalveolar lavage fluid
- Methods states 24 completed and lists 11 per arm. The discrepancy and marker-specific sample sizes remain unresolved. · Before treatment and two weeks after the final infusion
- The recovered fluid samples many cells. Protein concentration cannot be assigned to the eosinophils with detectable RNA.
- Article results and figures · Results on TGF-β1, lavage fluid panel c

- **Response measured** · [Eosinophil · can express RNA · TGF-β1](index.html#network/cell.eosinophil~mol.tgfb1) · The measured feature is expression of the transcript. The trial changed IL-5 activity. [airway-tgfb-rna](EVIDENCE.md#airway-tgfb-rna)
- **Response measured** · [Respiratory tract · sampled in fluid · TGF-β1](index.html#network/site.airway~mol.tgfb1) · The investigators measured soluble protein in a separate specimen. [airway-tgfb-protein](EVIDENCE.md#airway-tgfb-protein)
- **Related readout** · [TGF-β1 · studied alongside · Airway matrix](index.html#network/mol.tgfb1~site.airway-matrix) · Neither measurement directly perturbed TGF-β1 or quantified matrix deposition. [airway-tgfb-rna](EVIDENCE.md#airway-tgfb-rna) · [airway-tgfb-protein](EVIDENCE.md#airway-tgfb-protein)
- **Response measured** · [Eosinophil · can accumulate in · Bronchial lining](index.html#network/cell.eosinophil~site.bronchial) · The denominator was eosinophils in bronchial tissue, taken from the same study as the earlier counts. [airway-tgfb-rna](EVIDENCE.md#airway-tgfb-rna)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="airway-matrix"></a>
### Which bronchial matrix measurements changed?

[Open on the network](index.html#network/experiment/airway-matrix) · People · Controlled · Randomized groups

**Condition** · Change in staining during mepolizumab treatment

**Reference** · Change in the placebo group over the same period

[Flood-Page 2003](SOURCES.md#14523040) · [PMID 14523040](https://pubmed.ncbi.nlm.nih.gov/14523040/) · [DOI](https://doi.org/10.1172/JCI17974) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC198522/)

> Catalog note · The introduction describes reuse of biopsies from the trial reported in PMID 12406833. Methods describes 24 completing but 11 per arm. Normal controls in this report do not form the placebo group.

**Lower** · [Tenascin staining in the bronchial reticular basement membrane](EVIDENCE.md#matrix-tenascin)

The change in total tenascin staining was lower with treatment than with placebo. P = 0.004 between groups. The separate test within the treatment arm gave P = 0.01.

- Volunteers with mild atopic asthma from the original mepolizumab trial · Bronchial biopsy
- Methods states 24 completed and lists 11 per arm. The discrepancy and marker-specific sample sizes remain unresolved. · Before treatment and two weeks after the final infusion
- Total staining combines thickness and density. The separate component tests have other P values.
- Article results and figures · Results on bronchial matrix proteins, total expression of tenascin from thickness and density

**Lower** · [Lumican staining in the bronchial reticular basement membrane](EVIDENCE.md#matrix-lumican)

The change in total lumican staining was lower with treatment than with placebo. P = 0.008 between groups. The separate test within the treatment arm gave P = 0.05.

- Volunteers with mild atopic asthma from the original mepolizumab trial · Bronchial biopsy
- Methods states 24 completed and lists 11 per arm. The discrepancy and marker-specific sample sizes remain unresolved. · Before treatment and two weeks after the final infusion
- The matrix stains were examined in the same study. Separate proteins do not constitute replication in other people.
- Article results and figures · Results on bronchial matrix proteins, total expression of lumican from thickness and density

**Lower** · [Procollagen III staining in the bronchial reticular basement membrane](EVIDENCE.md#matrix-procollagen)

The change in total procollagen III staining was lower with treatment than with placebo. P = 0.007 between groups. The within-treatment change was inconclusive.

- Volunteers with mild atopic asthma from the original mepolizumab trial · Bronchial biopsy
- Methods states 24 completed and lists 11 per arm. The discrepancy and marker-specific sample sizes remain unresolved. · Before treatment and two weeks after the final infusion
- The placebo group tended to increase. The treated group alone showed no clear decrease. The reference determines the interpretation.
- Article results and figures · Results on bronchial matrix proteins, total expression of procollagen III from thickness and density

- **Response measured** · [Bronchial lining · includes · Airway matrix](index.html#network/site.bronchial~site.airway-matrix) · Biopsies sampled a specific layer. The protein measures do not establish a change in lung function. [matrix-tenascin](EVIDENCE.md#matrix-tenascin) · [matrix-lumican](EVIDENCE.md#matrix-lumican) · [matrix-procollagen](EVIDENCE.md#matrix-procollagen)
- **Related readout** · [TGF-β1 · studied alongside · Airway matrix](index.html#network/mol.tgfb1~site.airway-matrix) · Association with TGF-β1 in the same trial leaves its role in producing these changes open. [matrix-tenascin](EVIDENCE.md#matrix-tenascin) · [matrix-lumican](EVIDENCE.md#matrix-lumican) · [matrix-procollagen](EVIDENCE.md#matrix-procollagen)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="skin-response-24"></a>
### What did the blister show at 24 hours?

[Open on the network](index.html#network/experiment/skin-response-24) · People · Controlled · Randomized groups

**Condition** · Nitrate-rich juice during the study week

**Reference** · Nitrate-depleted juice, with a preceding control week in both groups

[Lau 2025](SOURCES.md#40209616) · [PMID 40209616](https://pubmed.ncbi.nlm.nih.gov/40209616/) · [DOI](https://doi.org/10.1016/j.redox.2025.103592) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12005330/)

> Catalog note · Only the skin study (NCT03183830) is used here. The registry lists 24. Figure 1B shows 36 randomized and 11 nitrate versus 12 placebo for primary analysis. The text and Figure 5 use 12 versus 11 at 72 hours. The other trial in the paper is separate.

**No clear difference** · [Blisters classified as resolved](EVIDENCE.md#blister-dry-24)

No blisters were classified as resolved in either group, 0 of 15 versus 0 of 17. Two-sided Fisher test P > 0.9999. Small groups with no events leave a wide range of differences possible.

- Healthy adult men in the Blister-NITRATE study · Skin blisters
- The resolution text includes 15 on nitrate and 17 on placebo. Figure 1B reports 18 originally assigned to each group. · 24 hours after the local challenge
- The authors describe resolved blisters with no fluid. Accidental rupture removed other samples. Fluid recovery alone does not measure skin closure.
- Article results and figures · Results on localized blister resolution at 24 hours, discussion of zero fluid and Figure 1B

**No clear difference** · [Neutrophil proportion among recovered leukocytes](EVIDENCE.md#blister-share-24)

The groups showed no clear difference in the change in neutrophil share. Panel B reports P > 0.05. No confidence interval was extracted.

- Healthy adult men in the Blister-NITRATE study · Skin blisters
- Figure 5 lists 14 versus 17 paired samples. The text lists 15 versus 17 for the separate resolution count. · 24 hours after the local challenge
- Absence of a clear early contrast does not demonstrate equal recruitment or later resolution.
- Article results and figures · Figure 5A and B and caption, compared with Figure 1B

- **Response measured** · [Skin · site of recovery · Resolution](index.html#network/site.skin~fn.resolve-inflammation) · Fluid status and change in cell fraction have different definitions. Each time point uses its own available samples. [blister-dry-24](EVIDENCE.md#blister-dry-24) · [blister-share-24](EVIDENCE.md#blister-share-24)
- **Response measured** · [Neutrophil · tracked during · Resolution](index.html#network/cell.neutrophil~fn.resolve-inflammation) · The investigators measured the neutrophil fraction. They did not track individual neutrophils entering or leaving the tissue. [blister-share-24](EVIDENCE.md#blister-share-24)
- **Response measured** · [Neutrophil · counted in · Skin](index.html#network/cell.neutrophil~site.skin) · The denominator is the recovered leukocyte population. [blister-share-24](EVIDENCE.md#blister-share-24)
- **Related readout** · [Wound closure · can overlap · Resolution](index.html#network/fn.close~fn.resolve-inflammation) · No direct measure of epithelial closure was used here. [blister-dry-24](EVIDENCE.md#blister-dry-24)
- **Related readout** · [Efferocytosis · supports · Resolution](index.html#network/fn.efferocytosis~fn.resolve-inflammation) · The cell fraction does not show that a macrophage engulfed a dying cell. [blister-share-24](EVIDENCE.md#blister-share-24)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="skin-response-72"></a>
### What did the blister show at 72 hours?

[Open on the network](index.html#network/experiment/skin-response-72) · People · Controlled · Randomized groups

**Condition** · Nitrate-rich juice during the study week

**Reference** · Nitrate-depleted juice, with a preceding control week in both groups

[Lau 2025](SOURCES.md#40209616) · [PMID 40209616](https://pubmed.ncbi.nlm.nih.gov/40209616/) · [DOI](https://doi.org/10.1016/j.redox.2025.103592) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12005330/)

> Catalog note · Only the skin study (NCT03183830) is used here. The registry lists 24. Figure 1B shows 36 randomized and 11 nitrate versus 12 placebo for primary analysis. The text and Figure 5 use 12 versus 11 at 72 hours. The other trial in the paper is separate.

**Higher** · [Blisters classified as resolved](EVIDENCE.md#blister-dry-72)

Five of 12 blisters were classified as resolved with nitrate versus 0 of 11 with placebo. Two-sided Fisher test P = 0.0425. The estimate depends on a small subset with evaluable paired samples.

- Healthy adult men in the Blister-NITRATE study · Skin blisters
- The resolution text includes 12 on nitrate and 11 on placebo. Figure 1B gives the reverse counts for primary analysis. · 72 hours after the local challenge
- The authors describe resolved blisters with no fluid. Accidental rupture removed other samples. Fluid recovery alone does not measure skin closure.
- Article results and figures · Results on localized blister resolution at 72 hours, discussion of zero fluid and Figure 1B

**Lower** · [Neutrophil proportion among recovered leukocytes](EVIDENCE.md#blister-share-72)

The change in neutrophil share was lower in the nitrate group. Panel J reports P &lt; 0.05 for the between-group comparison of changes.

- Healthy adult men in the Blister-NITRATE study · Skin blisters
- Figure 5 lists 12 versus 11 paired samples. Figure 1B reverses those group sizes for primary analysis. · 72 hours after the local challenge
- Five nitrate samples had no fluid. How such samples enter a percentage is unclear. The fraction cannot establish neutrophil clearance.
- Article results and figures · Figure 5I and J and caption, compared with Figure 1B

- **Response measured** · [Skin · site of recovery · Resolution](index.html#network/site.skin~fn.resolve-inflammation) · Fluid status and change in cell fraction have different definitions. Each time point uses its own available samples. [blister-dry-72](EVIDENCE.md#blister-dry-72) · [blister-share-72](EVIDENCE.md#blister-share-72)
- **Response measured** · [Neutrophil · tracked during · Resolution](index.html#network/cell.neutrophil~fn.resolve-inflammation) · The investigators measured the neutrophil fraction. They did not track individual neutrophils entering or leaving the tissue. [blister-share-72](EVIDENCE.md#blister-share-72)
- **Response measured** · [Neutrophil · counted in · Skin](index.html#network/cell.neutrophil~site.skin) · The denominator is the recovered leukocyte population. [blister-share-72](EVIDENCE.md#blister-share-72)
- **Related readout** · [Wound closure · can overlap · Resolution](index.html#network/fn.close~fn.resolve-inflammation) · No direct measure of epithelial closure was used here. [blister-dry-72](EVIDENCE.md#blister-dry-72)
- **Related readout** · [Efferocytosis · supports · Resolution](index.html#network/fn.efferocytosis~fn.resolve-inflammation) · The cell fraction does not show that a macrophage engulfed a dying cell. [blister-share-72](EVIDENCE.md#blister-share-72)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="graft-late-health"></a>
### Recovery as described by five-year survivors

[Open on the network](index.html#network/experiment/graft-late-health) · People · Controlled · Randomized groups

**Condition** · Assigned to a marrow graft, among responding survivors

**Reference** · Assigned to a peripheral blood graft, among responding survivors

[Lee 2016](SOURCES.md#27532508) · [PMID 27532508](https://pubmed.ncbi.nlm.nih.gov/27532508/) · [DOI](https://doi.org/10.1001/jamaoncol.2016.2520) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5145732/)

**Lower** · [Chronic graft-versus-host disease symptom score](EVIDENCE.md#bmt0201-symptoms)

Weighted means were 13.1 with marrow and 19.3 with peripheral blood. Lower scores describe fewer symptoms. The reported adjusted difference was −6.3 points. 95% CI −10.5 to −2.0. P = 0.004. The study used 7.1 points for a clinically important difference.

- People receiving a transplant for a hematologic malignancy in the United States or Canada · Survivor interviews
- 195 eligible five-year survivors, 102 and 93 by assignment. Responses for this scale came from 80 and 72. · Five years after transplantation
- Survival and response determined inclusion. The weighted estimate was smaller in magnitude than the benchmark. Multiple imputation gave −8.4 points, showing sensitivity to assumptions about missing data.
- Article and tables · Tables 1 and 3, chronic symptom row and missing-data analyses

**Higher** · [Mental Health Inventory psychological well-being](EVIDENCE.md#bmt0201-wellbeing)

Adjusted means were 78.9 and 72.2. Higher scores describe better well-being. The reported difference was 6.7 points. 95% CI 1.6–11.8. P = 0.011. The study benchmark was 8.4 points.

- People receiving a transplant for a hematologic malignancy in the United States or Canada · Survivor interviews
- 195 eligible five-year survivors, 102 and 93 by assignment. Responses for this scale came from 80 and 72. · Five years after transplantation
- The interval includes differences below and above the benchmark. Younger age and higher disease risk were associated with missing data.
- Article and tables · Tables 1 and 3, adjusted psychological well-being scores

- **Related readout** · [Tissue protection · may support · Functional recovery](index.html#network/fn.limit-damage~fn.regain) · Fewer symptoms and higher reported well-being both favored marrow among respondents. Survivor scores cannot measure how much tissue damage was prevented or how far everyone returned to baseline. [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [bmt0201-wellbeing](EVIDENCE.md#bmt0201-wellbeing)

Related questions · [Recovery years after transplantation](ATLAS.md#graft-survivors)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="smell-return"></a>
### Smell identification and the threshold for loss of smell

[Open on the network](index.html#network/experiment/smell-return) · People · Controlled · Randomized groups

**Condition** · Tezepelumab in people with nasal polyps

**Reference** · Placebo

[Mullol 2026](SOURCES.md#41493192) · [PMID 41493192](https://pubmed.ncbi.nlm.nih.gov/41493192/) · [DOI](https://doi.org/10.1002/alr.70090) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13147228/)

**Higher** · [Odor identification on the 40-point UPSIT](EVIDENCE.md#waypoint-identify)

Adjusted differences 6.03 and 9.50 points in favor of treatment at weeks 4 and 52. 95% CIs 4.72–7.34 and 7.84–11.16 points.

- Adults with uncontrolled chronic rhinosinusitis and nasal polyps in WAYPOINT · Standardized smell assessment
- 203 vs 205 assigned. Observed scores in 197 vs 204 at baseline, 190 vs 198 at week 4 and 177 vs 148 at week 52. · Changes at weeks 4 and 52
- This prespecified secondary analysis used a longitudinal model. Higher scores indicate more correct identifications. A gain in the average score does not imply that everyone left the anosmia category.
- Article results and figures · Results, UPSIT, Figure 2 and statistical analysis.

**Lower** · [Participants meeting the anosmia cutoff of 18 or less on UPSIT](EVIDENCE.md#waypoint-anosmia)

126/149 (84.6%) vs 117/132 (88.6%) met the criterion at baseline and 47/149 (31.5%) vs 100/132 (75.8%) did so at week 52. Observed subset proportions. The report gives no interval for this contrast in the text.

- Adults with uncontrolled chronic rhinosinusitis and nasal polyps in WAYPOINT · Standardized smell assessment
- 149 vs 132 with complete longitudinal data from groups of 203 and 205 · Baseline and week 52
- This post hoc analysis excludes participants missing a required score. A difference in prevalence does not supply individual transition counts.
- Article results and figures · Results, anosmia paragraph and Figure 3.

- **Response measured** · [Nasal mucosa · sense of smell · Organ recovery](index.html#network/site.nasal~fn.restore-organ) · Of 203 vs 205 assigned, 177 vs 148 had week 52 scores. The separate post hoc analysis of anosmia required complete data across visits in 149 vs 132 people. These analyses overlap. [waypoint-identify](EVIDENCE.md#waypoint-identify) · [waypoint-anosmia](EVIDENCE.md#waypoint-anosmia)

Related questions · [Regaining the sense of smell](ATLAS.md#nasal-course)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)

<a id="walking-recovery"></a>
### Mobility and symptoms after rehabilitation

[Open on the network](index.html#network/experiment/walking-recovery) · People · Controlled · Randomized groups

**Condition** · Pulmonary rehabilitation after treated lung disease

**Reference** · Usual care

[Katagira 2026](SOURCES.md#41796938) · [PMID 41796938](https://pubmed.ncbi.nlm.nih.gov/41796938/) · [DOI](https://doi.org/10.1016/j.chest.2025.12.057) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494459/)

**Higher** · [Change in incremental shuttle walk distance](EVIDENCE.md#uganda-walk)

Mean changes were +49.3 m and −1.4 m. Adjusted between-group difference 54.36 m. 95% CI 17.22–91.51 m.

- Adults in Uganda with post-tuberculosis lung disease · Exercise testing
- 114 randomized, 57 per group in the intention-to-treat comparison · At baseline and six weeks
- The adjusted model differs from simple subtraction of the two changes. The test measures whole-person capacity and follow-up was short.
- Article and tables · Figure 2 and primary outcome table

**Lower** · [Change in respiratory health score on the COPD Assessment Test](EVIDENCE.md#uganda-symptoms)

Adjusted between-group difference −3.6 points, favoring rehabilitation. 95% CI −6.7 to −0.39.

- Adults in Uganda with post-tuberculosis lung disease · Patient questionnaire
- Of 114 randomized, 92 had both walk assessments and entered the modified analysis, 48 in rehabilitation and 44 in usual care. The number with complete questionnaire items was not separately extracted. · At baseline and six weeks
- Lower scores indicate less impact. This modified intention-to-treat secondary analysis differs from the primary walk test and includes a questionnaire originally developed for another respiratory disease.
- Article and tables · Secondary outcome table, CAT row

- **Response measured** · [Lung · after lung illness · Functional recovery](index.html#network/site.lung~fn.regain) · The walk analysis included 114 randomized participants. The secondary symptom analysis used the modified group of 92 with both walk tests. Lower symptom scores indicate less impact. Neither outcome establishes normal lung physiology. [uganda-walk](EVIDENCE.md#uganda-walk) · [uganda-symptoms](EVIDENCE.md#uganda-symptoms)

Related questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

[Back to Repair and recovery](#f12) · [All experiments](EXPERIMENTS.md)


<a id="f13"></a>
## F13 · Signal exchange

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
- **Response measured** · [Signal reception · includes · Type I IFN response](index.html#network/fn.receive-signal~fn.respond-to-type-i-interferon) · Recipient RNA responses were measured in the same eight donors. They do not quantify binding, receptor occupancy or a transfer of signal between two cells. [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)

<a id="local-il13"></a>
### How much IL-13 appeared in nasal secretions?

[Open on the network](index.html#network/experiment/local-il13) · People · Controlled · Paired samples

**Condition** · Local allergen visit

**Reference** · Diluent control visit in the same volunteers

[Baumann 2012](SOURCES.md#22853438) · [PMID 22853438](https://pubmed.ncbi.nlm.nih.gov/22853438/) · [DOI](https://doi.org/10.1186/2045-7022-2-13) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3509028/)

> Catalog note · Seven of eleven adults were analyzed. Two had nasal bleeding, one did not comply and one lacked a positive symptom response. Control visits took place on a different day. The tests in the Results concern time profiles, so the atlas keeps them separate from a direct comparison of visits.

**Higher** · [Nasal IL-13 concentration at five hours](EVIDENCE.md#local-il13-concentration)

The allergen visit yielded 2,482 ± 1,629 pg/mL (mean ± SEM). The diluent visit showed no clear change over time. Friedman test for the allergen time profile, P = 0.006. The test does not estimate a difference between visits at five hours.

- Seven adults aged 19–53 with seasonal allergic rhinitis, studied outside the pollen season · Nasal secretions on the exposed side
- Seven of eleven adults analyzed. The two measurements use the same nasal samples. · Five-hour estimate within a 24-hour series
- One participant was excluded for a lack of symptoms. The amount recovered depends on the sample, and a concentration also depends on fluid volume.
- Article results and figures · Results on nasal IL-13 and Figure 2A–B, plots of concentration and content

**Higher** · [Nasal IL-13 amount at five hours](EVIDENCE.md#local-il13-amount)

The allergen visit yielded 141 ± 108.9 pg (mean ± SEM). The diluent visit showed no clear change over time. Friedman test for the allergen time profile, P = 0.031. The test does not estimate a difference between visits at five hours.

- Seven adults aged 19–53 with seasonal allergic rhinitis, studied outside the pollen season · Nasal secretions on the exposed side
- Seven of eleven adults analyzed. The two measurements use the same nasal samples. · Five-hour estimate within a 24-hour series
- One participant was excluded for a lack of symptoms. The amount recovered depends on the sample, and a concentration also depends on fluid volume.
- Article results and figures · Results on nasal IL-13 and Figure 2A–B, plots of concentration and content

- **Response measured** · [Mediator release · can include · IL-13](index.html#network/fn.release-mediators~mol.il13) · Both measures describe IL-13 in the same fluid samples. The authors present time profiles separately for the two visits. [local-il13-concentration](EVIDENCE.md#local-il13-concentration) · [local-il13-amount](EVIDENCE.md#local-il13-amount)
- **Response measured** · [Nasal mucosa · local secretions · Mediator release](index.html#network/site.nasal~fn.release-mediators) · Sampling distinguished the exposed side from the other side of the nose. This pair concerns the exposed side only. [local-il13-concentration](EVIDENCE.md#local-il13-concentration) · [local-il13-amount](EVIDENCE.md#local-il13-amount)
- **Response measured** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · These local protein measurements describe the response to allergen and diluent. Neither directly measures secretion per cell. [local-il13-concentration](EVIDENCE.md#local-il13-concentration) · [local-il13-amount](EVIDENCE.md#local-il13-amount)
- **Response measured** · [Nasal mucosa · local response · Inflammation](index.html#network/site.nasal~fn.trigger-inflammation) · The local response on the allergen visit was compared with a separate control visit. Excluding a symptom nonresponder limits generalization. [local-il13-concentration](EVIDENCE.md#local-il13-concentration) · [local-il13-amount](EVIDENCE.md#local-il13-amount)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)

<a id="local-il31"></a>
### How much IL-31 appeared in nasal secretions?

[Open on the network](index.html#network/experiment/local-il31) · People · Controlled · Paired samples

**Condition** · Local allergen visit

**Reference** · Diluent control visit in the same volunteers

[Baumann 2012](SOURCES.md#22853438) · [PMID 22853438](https://pubmed.ncbi.nlm.nih.gov/22853438/) · [DOI](https://doi.org/10.1186/2045-7022-2-13) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3509028/)

> Catalog note · Seven of eleven adults were analyzed. Two had nasal bleeding, one did not comply and one lacked a positive symptom response. Control visits took place on a different day. The tests in the Results concern time profiles, so the atlas keeps them separate from a direct comparison of visits.

**Higher** · [Nasal IL-31 concentration at five hours](EVIDENCE.md#local-il31-concentration)

The allergen visit yielded 786 ± 522 pg/mL (mean ± SEM). Four of seven showed a rise at five hours. No IL-31 was detected on the control visit. Friedman test for the allergen time profile, P &lt; 0.001. The test does not estimate a difference between visits at five hours.

- Seven adults aged 19–53 with seasonal allergic rhinitis, studied outside the pollen season · Nasal secretions on the exposed side
- Seven of eleven adults analyzed. The two measurements use the same nasal samples. · Five-hour estimate within a 24-hour series
- One participant was excluded for a lack of symptoms. The amount recovered depends on the sample, and a concentration also depends on fluid volume.
- Article results and figures · Results on nasal IL-31 and Figure 2C–D, plots of concentration and content

**Higher** · [Nasal IL-31 amount at five hours](EVIDENCE.md#local-il31-amount)

The allergen visit yielded 44 ± 35.4 pg (mean ± SEM). Four of seven showed a rise at five hours. No IL-31 was detected on the control visit. Friedman test for the allergen time profile, P &lt; 0.001. The test does not estimate a difference between visits at five hours.

- Seven adults aged 19–53 with seasonal allergic rhinitis, studied outside the pollen season · Nasal secretions on the exposed side
- Seven of eleven adults analyzed. The two measurements use the same nasal samples. · Five-hour estimate within a 24-hour series
- One participant was excluded for a lack of symptoms. The amount recovered depends on the sample, and a concentration also depends on fluid volume.
- Article results and figures · Results on nasal IL-31 and Figure 2C–D, plots of concentration and content

- **Response measured** · [Mediator release · can include · IL-31](index.html#network/fn.release-mediators~mol.il31) · Both measures describe IL-31 in the same fluid samples. The authors present time profiles separately for the two visits. [local-il31-concentration](EVIDENCE.md#local-il31-concentration) · [local-il31-amount](EVIDENCE.md#local-il31-amount)
- **Response measured** · [Nasal mucosa · local secretions · Mediator release](index.html#network/site.nasal~fn.release-mediators) · Sampling distinguished the exposed side from the other side of the nose. This pair concerns the exposed side only. [local-il31-concentration](EVIDENCE.md#local-il31-concentration) · [local-il31-amount](EVIDENCE.md#local-il31-amount)
- **Response measured** · [Inflammation · promotes · Mediator release](index.html#network/fn.trigger-inflammation~fn.release-mediators) · These local protein measurements describe the response to allergen and diluent. Neither directly measures secretion per cell. [local-il31-concentration](EVIDENCE.md#local-il31-concentration) · [local-il31-amount](EVIDENCE.md#local-il31-amount)
- **Response measured** · [Nasal mucosa · local response · Inflammation](index.html#network/site.nasal~fn.trigger-inflammation) · The local response on the allergen visit was compared with a separate control visit. Excluding a symptom nonresponder limits generalization. [local-il31-concentration](EVIDENCE.md#local-il31-concentration) · [local-il31-amount](EVIDENCE.md#local-il31-amount)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)

<a id="bypass-output"></a>
### Was the difference present before surgery?

[Open on the network](index.html#network/experiment/bypass-output) · Human samples · Group comparison · Donor groups

**Condition** · Children later meeting the postoperative infection definition

**Reference** · Children without that recorded outcome

[Cornell 2012](SOURCES.md#21996297) · [PMID 21996297](https://pubmed.ncbi.nlm.nih.gov/21996297/) · [DOI](https://doi.org/10.1016/j.jtcvs.2011.09.011) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3262077/)

> Source note · In the day-one classification paragraph, the report says 69 assays but lists 12 children with infection and 54 without. Those groups total 66. No missing outcomes were assigned and test characteristics were not recalculated.

**Lower** · [Whole-blood TNF production before and after bypass](EVIDENCE.md#mott-output)

The infection group had lower stimulated TNF production in the pre-bypass sample and at the day-one visit. P = 0.045 before bypass and P = 0.004 at day one. The plot includes available samples at each visit.

- Children undergoing cardiac surgery with cardiopulmonary bypass at a US children’s hospital in 2005–2009 · Peripheral blood
- 92 children in the clinical cohort. Samples were missing at some visits. · Before bypass and on the first postoperative day
- The pre-bypass difference preceded surgery. Day-one classification totals differ within the report. A group contrast cannot be attributed to bypass alone.
- Article and tables · Table 1, Figures 1 and 2, results on the timing of whole-blood assays

- **Response measured** · [Mediator release · can include · TNF](index.html#network/fn.release-mediators~mol.tnf) · Stimulated output was lower in the later case group even before bypass. The response measurement and the later classification are linked, without random assignment to outcome. [mott-output](EVIDENCE.md#mott-output)

Related questions · [Blood signals around surgery](ATLAS.md#signals-surgery)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)

<a id="interferon-skin"></a>
### How often did elevated lesion MxA normalize?

[Open on the network](index.html#network/experiment/interferon-skin) · People · Controlled · Randomized groups

**Condition** · Litifilimab in participants with elevated baseline lesion MxA

**Reference** · Placebo in participants with elevated baseline lesion MxA

[Furie 2019](SOURCES.md#30645203) · [PMID 30645203](https://pubmed.ncbi.nlm.nih.gov/30645203/) · [DOI](https://doi.org/10.1172/jci124466) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6391094/)

> Catalog note · Part 2 included 12 adults with lupus. Table 2 gives their mean age as 41.8 years (SD 12.3). Only 11 had evaluable skin assessments. The volunteers described in Table 1 are a different population.

> Checked against · [Trial report and Tables 1–2](https://www.jci.org/articles/view/124466/files/pdf)

**Higher** · [Normalization of raised MxA staining in skin lesions](EVIDENCE.md#lilac-skin)

Baseline lesional MxA was elevated in 6/7 treated participants and 3/4 controls. By week four, MxA had normalized in all but one of the six and none of the three. Blood response genes and lesional inflammation also declined. Descriptive comparison in the baseline-high subset. No between-group interval extracted.

- Participants with systemic lupus and active skin involvement in an early trial also enrolling healthy volunteers · Blood and lesional skin
- 11/12 participants with lupus had skin assessments, seven treated and four on placebo. Eight healthy volunteers contributed the skin reference range. · Baseline and week four in skin, separate blood assessments
- The cutaneous measure concerns a small subset. Blood expression, skin protein, leukocyte infiltration and clinical response have different denominators. Local staining cannot identify the only source of interferon.
- Article results and figures · Results and Figures 5–6, lupus cohort and skin comparisons

- **Related readout** · [Plasmacytoid DC · expresses · BDCA2](index.html#network/cell.pdc~mol.bdca2) · More elevated skin MxA values normalized with treatment. The comparison concerns five of six versus none of three, not the number of BDCA2-positive cells. [lilac-skin](EVIDENCE.md#lilac-skin)
- **Related readout** · [IFN-α · triggers · Type I IFN response](index.html#network/mol.ifna~fn.respond-to-type-i-interferon) · The tissue marker can reflect interferon activity without identifying the ligand or measuring the response to a specified amount. [lilac-skin](EVIDENCE.md#lilac-skin)

Related questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)

<a id="interferon-blood"></a>
### A circulating protein and a gene score

[Open on the network](index.html#network/experiment/interferon-blood) · People · Controlled · Randomized groups

**Condition** · Principal litifilimab group with a high baseline signature

**Reference** · Placebo group with a high baseline signature

[Furie 2025](SOURCES.md#40488251) · [PMID 40488251](https://pubmed.ncbi.nlm.nih.gov/40488251/) · [DOI](https://doi.org/10.1002/art.43271) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750138/)

**Lower** · [Whole blood interferon gene score and circulating interferon alpha](EVIDENCE.md#lilac-rna)

The ratio of geometric mean fold changes was 0.66 for the score and 0.22 for the protein. Respective 95% CIs 0.48 to 0.89 and 0.11 to 0.44.

- Adults with systemic lupus in the principal LILAC part A groups who had a high baseline interferon signature and follow-up samples · Blood RNA and serum proteins
- 94 with a high signature for the RNA comparison (49 versus 45) and 89 for serum interferon (48 versus 41) · Week 24
- These two ratios characterize different quantities. Results apply to the selected high-signature group. The article includes other biomarkers and a separate cutaneous lupus group.
- Article and tables · Table 1, part A, week 24

- **Response measured** · [IFN-α · triggers · Type I IFN response](index.html#network/mol.ifna~fn.respond-to-type-i-interferon) · Both the serum interferon alpha and RNA score contrasts favored a lower value at week 24. The analysis sets differ and the trial changed the upstream target, so the two outcomes cannot establish mediation. [lilac-rna](EVIDENCE.md#lilac-rna)
- **Related readout** · [Mediator release · can include · IFN-α](index.html#network/fn.release-mediators~mol.ifna) · The circulating concentration cannot isolate the rate of secretion. [lilac-rna](EVIDENCE.md#lilac-rna)
- **Related readout** · [Plasmacytoid DC · releases · IFN-α](index.html#network/cell.pdc~mol.ifna) · These changes do not assign all circulating interferon to one source cell. [lilac-rna](EVIDENCE.md#lilac-rna)

Related questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source) · [Cell-specific signal reception](ATLAS.md#interferon-response)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)

<a id="receptor-hepcidin"></a>
### What followed receptor blockade?

[Open on the network](index.html#network/experiment/receptor-hepcidin) · People · Group comparison · Groups as treated

**Condition** · Received tocilizumab with methotrexate

**Reference** · Received placebo with methotrexate

[Isaacs 2013](SOURCES.md#24295403) · [PMID 24295403](https://pubmed.ncbi.nlm.nih.gov/24295403/) · [DOI](https://doi.org/10.1186/ar4397) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3978585/)

> Catalog note · MEASURE investigated cardiovascular markers. This secondary analysis used treatment received. Its Figure 1 shows changes in the active group only.

**Lower** · [Early serum hepcidin change](EVIDENCE.md#measure-hepcidin)

Hepcidin declined more in the tocilizumab group. The authors describe a difference by the first day. P &lt; .001 versus placebo. No between-group magnitude or confidence interval was extracted.

- Adults with active rheumatoid arthritis, median age 57 in both groups · Serum
- 132 randomized, 69 versus 63. One participant assigned placebo received tocilizumab from the start. The analysis used 70 versus 62. No day-one assay count was extracted. · Day 1 relative to baseline
- The published grouping differs from random allocation. The plotted time series shows only the active group. A later rise in hemoglobin does not establish mediation by hepcidin.
- Article results and figures · Results, baseline allocation and first paragraph on change over time, immediately before Figure 1

- **Response measured** · [IL-6 receptor α · can induce · Hepcidin](index.html#network/mol.il6r~mol.hepcidin) · The comparison targets the IL-6 receptor and measures a day-one hepcidin response. One participant changed groups for the analysis. [measure-hepcidin](EVIDENCE.md#measure-hepcidin)
- **Related readout** · [IL-6 receptor α · participates in · Signal reception](index.html#network/mol.il6r~fn.receive-signal) · Serum hepcidin is a downstream measurement. Receptor occupancy and individual cellular responses were not quantified by this comparison. [measure-hepcidin](EVIDENCE.md#measure-hepcidin)

Related questions · [Iron incorporation and later illness](ATLAS.md#iron-uptake)

[Back to Signal exchange](#f13) · [All experiments](EXPERIMENTS.md)


<a id="f14"></a>
## F14 · Systemic responses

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
- **Response measured** · [Iron availability · affects load · Transferrin](index.html#network/fn.redistribute-iron~mol.transferrin) · Serum iron and transferrin saturation fell in the same six volunteers. The carrier concentration and its fractional saturation are distinct. [il6-iron](EVIDENCE.md#il6-iron)
- **Related readout** · [Hepcidin · redistributes · Iron availability](index.html#network/mol.hepcidin~fn.redistribute-iron) · The intervention changed IL-6. Urinary hepcidin and serum iron changed together. This comparison did not vary hepcidin independently. [il6-iron](EVIDENCE.md#il6-iron)

[Back to Systemic responses](#f14) · [All experiments](EXPERIMENTS.md)

<a id="step-blood"></a>
### Different responses over a series of blood draws

[Open on the network](index.html#network/experiment/step-blood) · People · Controlled · Randomized groups

**Condition** · Prednisone during pneumonia

**Reference** · Placebo during pneumonia

[Raess 2021](SOURCES.md#34031890) · [PMID 34031890](https://pubmed.ncbi.nlm.nih.gov/34031890/) · [DOI](https://doi.org/10.1002/jcph.1914) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8242868/)

**Mixed** · [C-reactive protein and procalcitonin during treatment](EVIDENCE.md#step-proteins)

Mean CRP was 46% lower across days 3, 5 and 7. The difference was no longer clear at discharge after day 7. Procalcitonin did not show a consistent group difference. P&lt;0.001 on each of days 3, 5 and 7 for CRP. P=0.548 at discharge.

- Adults hospitalized with community-acquired pneumonia at seven Swiss hospitals · Blood
- 711 participants in the biomarker analysis, 356 versus 355. Visit counts varied. · Days 3, 5 and 7 and at discharge
- The day 7 procalcitonin comparison depended on the statistical test. The two proteins have different responses to treatment.
- Article and tables · Table 2 and Figure 2A,D

**Higher** · [Absolute circulating neutrophil count](EVIDENCE.md#step-cells)

Counts were 33% higher on average across the post-baseline measurements. P&lt;0.001 at each visit.

- Adults hospitalized with community-acquired pneumonia at seven Swiss hospitals · Blood
- 711 participants in the biomarker analysis, 356 versus 355. Visit counts varied. · Days 3, 5 and 7 and at discharge
- An increase in circulating counts does not determine how many cells entered lung tissue or how well they functioned.
- Article and tables · Table 2 and Figure 2C

- **Response measured** · [Acute-phase response · can increase · CRP](index.html#network/fn.acute-phase~mol.crp) · Mean CRP was lower across days 3, 5 and 7. The contrast was unclear at later discharge. Treatment can alter a circulating marker independently of recovery. [step-proteins](EVIDENCE.md#step-proteins)
- **Response measured** · [CRP · compared to · Procalcitonin](index.html#network/mol.crp~mol.pct) · The analyses compared both proteins. Unlike CRP, procalcitonin showed no consistent difference. The day-seven result depended on the analysis. [step-proteins](EVIDENCE.md#step-proteins)
- **Response measured** · [Blood · sampled for · Neutrophil](index.html#network/site.blood~cell.neutrophil) · Higher neutrophil counts in blood do not measure cell recruitment into lung. [step-cells](EVIDENCE.md#step-cells)

Related questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

[Back to Systemic responses](#f14) · [All experiments](EXPERIMENTS.md)

<a id="iron-timing"></a>
### When was the tracer given?

[Open on the network](index.html#network/experiment/iron-timing) · People · Controlled · Randomized groups

**Condition** · Delayed iron at day 28

**Reference** · Immediate iron at day 0

[Cusick 2016](SOURCES.md#27358418) · [PMID 27358418](https://pubmed.ncbi.nlm.nih.gov/27358418/) · [DOI](https://doi.org/10.3945/jn.116.233239) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4997284/)

> [Source notice](https://pubmed.ncbi.nlm.nih.gov/31263880/) · The published correction revises the method for calculating growth indices, two entries in Table 1 and wording in a later results paragraph. The estimates used here concern group summaries of incorporation and blood results in Figures 1–2 and the accompanying text. No corrected growth values or later associations are used.

> Catalog note · The full Results and Figures 1–2 distinguish the assessment at each group’s start from the same-day comparison. Day 28 hemoglobin is reported in g/L in the abstract. The Results sentence labels the same numbers g/dL, inconsistent with the g/L threshold immediately afterward. This record uses the abstract unit and flags the conflict.

> Checked against · [Publisher article, Results and Figures 1–2](https://www.sciencedirect.com/science/article/pii/S0022316623007058)

**Higher** · [Iron incorporated into red cells near the start of supplementation](EVIDENCE.md#iron-tracer)

Mean incorporation was 16.5% vs 7.9%. SE 1.7 and 0.5 percentage points, respectively. P &lt; .001.

- Children aged 6–59 months in Kampala with malaria, anemia and elevated zinc protoporphyrin · Circulating red cells
- 50 assigned to each group, 41 delayed and 46 immediate with the primary assessment · Each group assessed for incorporation of the label given at its own starting point
- These means describe incorporation at each group’s own start. At the same study visit on day 28, the immediate group’s mean was 6.2% (SE 0.9), compared with 16.5% (SE 1.7) in the delayed group. Neither contrast measures illness.
- Article results and figures · Results, flow paragraph and Figure 1. Results, Iron incorporation, comparisons at each start and at day 28.

- **Response measured** · [Iron incorporation · seen later in · Red blood cell](index.html#network/fn.incorporate-iron~cell.red) · The study measured labeled iron in red cells. Each group contributed its own starting interval. Both absorption and incorporation affect this fraction. [iron-tracer](EVIDENCE.md#iron-tracer)
- **Related readout** · [Transferrin · supplies iron · Iron incorporation](index.html#network/mol.transferrin~fn.incorporate-iron) · The tracer fraction does not distinguish transfer by the carrier from the other steps in absorption and use. [iron-tracer](EVIDENCE.md#iron-tracer)

Related questions · [Iron incorporation and later illness](ATLAS.md#iron-uptake) · [Iron status and malaria during recovery](ATLAS.md#iron-long)

[Back to Systemic responses](#f14) · [All experiments](EXPERIMENTS.md)

<a id="hepcidin-iron"></a>
### When did the direction of the iron contrast change?

[Open on the network](index.html#network/experiment/hepcidin-iron) · People · Controlled · Randomized groups

**Condition** · Hepcidin antagonist during a shared inflammatory challenge

**Reference** · Placebo during the same challenge

[van Eijk 2014](SOURCES.md#25163699) · [PMID 25163699](https://pubmed.ncbi.nlm.nih.gov/25163699/) · [DOI](https://doi.org/10.1182/blood-2014-03-559484) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4208279/)

> Catalog note · The main article supplies the prespecified nine-hour change and the later direction. The earlier meeting report tabulates the concentrations. Treat the two accounts as one trial.

> Checked against · [Earlier meeting report, table of serum iron concentrations](https://ashpublications.org/blood/article/120/21/3452/84465/Randomized-Double-Blind-Placebo-Controlled-PK-PD)

**Higher** · [Change in serum iron](EVIDENCE.md#lex-iron)

The mean change from baseline was +15.9 µmol/L with lexaptepid and −8.3 µmol/L with placebo. SD 9.8 and 9.0 µmol/L, respectively. P &lt; .0001 for the group contrast.

- Healthy young adult men in the Netherlands · Serum
- 24 volunteers. The meeting report lists 12 in each group. Visit-specific counts are not given separately. · Nine hours after the start of the challenge
- The antagonist binds hepcidin. Total hormone measured in its presence need not reflect active hormone. This short physiological comparison cannot establish a lasting change in red cell production.
- Article results and figures · Results, prespecified nine-hour comparison and Figure 1C

**Lower** · [Serum iron at later visits](EVIDENCE.md#lex-late)

Serum iron was lower with lexaptepid at both later visits. The earlier report gives means of 9.3 versus 13.7 µmol/L at 24 hours and 10.1 versus 17.4 µmol/L at 48 hours. Respective SDs were 5.83 versus 5.96 and 4.17 versus 3.96 µmol/L in the meeting report. No visit-specific interval for the treatment difference was extracted.

- Healthy young adult men in the Netherlands · Serum
- 24 volunteers. The meeting report lists 12 in each group. Visit-specific counts are not given separately. · 24 and 48 hours after the start of the challenge
- These are descriptive concentrations at later visits. The primary contrast used the change from baseline at nine hours. The same volunteers contributed to both reports.
- Article results and figures · Results, late direction after Figure 1C. Earlier meeting report, table rows at 24 and 48 hours

- **Input varied** · [Hepcidin · redistributes · Iron availability](index.html#network/mol.hepcidin~fn.redistribute-iron) · Hepcidin activity was antagonized. Iron rose relative to placebo at nine hours. Concentrations were lower in the treated group at 24 and 48 hours. This tests circulating availability over hours. [lex-iron](EVIDENCE.md#lex-iron) · [lex-late](EVIDENCE.md#lex-late)
- **Related readout** · [Hepcidin · limits export · Ferroportin](index.html#network/mol.hepcidin~mol.ferroportin) · The study contrast did not quantify ferroportin on the cell surface. [lex-iron](EVIDENCE.md#lex-iron)

Related questions · [Iron incorporation and later illness](ATLAS.md#iron-uptake) · [Iron status and malaria during recovery](ATLAS.md#iron-long)

[Back to Systemic responses](#f14) · [All experiments](EXPERIMENTS.md)

<a id="measure-times"></a>
### Which changes were visible first?

[Open on the network](index.html#network/experiment/measure-times) · People · Over time · Within a trial arm

**Condition** · After tocilizumab with methotrexate

**Reference** · Baseline in the active group as treated

[Isaacs 2013](SOURCES.md#24295403) · [PMID 24295403](https://pubmed.ncbi.nlm.nih.gov/24295403/) · [DOI](https://doi.org/10.1186/ar4397) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3978585/)

> Catalog note · MEASURE investigated cardiovascular markers. This secondary analysis used treatment received. Its Figure 1 shows changes in the active group only.

**Lower** · [C-reactive protein and haptoglobin](EVIDENCE.md#measure-crp)

Median changes in CRP and haptoglobin were downward by the first week. The figure presents median percentage changes. No numerical interval or between-group effect was extracted for these trajectories.

- Adults with active rheumatoid arthritis, median age 57 in both groups · Blood
- 70 in the active group as analyzed. Counts for each marker at each visit were not extracted. · From baseline through week 1
- These proteins have different functions. A fall in both does not show that all circulating proteins changed together.
- Article results and figures · Results, changes over time and Figure 1, active group only

**Higher** · [Blood hemoglobin](EVIDENCE.md#measure-hgb)

Hemoglobin rose by week 4 and increased further through week 12. The figure presents median percentage changes. No numerical interval or between-group effect was extracted for these trajectories.

- Adults with active rheumatoid arthritis, median age 57 in both groups · Blood
- 70 in the active group as analyzed. Counts for each marker at each visit were not extracted. · Weeks 4 and 12 relative to baseline
- A hemoglobin concentration cannot determine how much iron entered developing red cells. The time course alone cannot identify mediation.
- Article results and figures · Results, changes over time and Figure 1, active group only

**Mixed** · [Ferritin and total iron-binding capacity](EVIDENCE.md#measure-ferritin)

Ferritin fell while total iron-binding capacity increased during treatment. The figure presents median percentage changes. No numerical interval or between-group effect was extracted for these trajectories.

- Adults with active rheumatoid arthritis, median age 57 in both groups · Blood
- 70 in the active group as analyzed. Counts for each marker at each visit were not extracted. · Baseline through the first 12 weeks
- These are different properties of blood. An acute-phase protein level cannot identify iron stores, and binding capacity differs from fractional saturation.
- Article results and figures · Results, changes over time and Figure 1, active group only

- **Response measured** · [Acute-phase response · can increase · CRP](index.html#network/fn.acute-phase~mol.crp) · The active group had a decline by week 1. This is a within-group trajectory. [measure-crp](EVIDENCE.md#measure-crp)
- **Response measured** · [Acute-phase response · can increase · Haptoglobin](index.html#network/fn.acute-phase~mol.haptoglobin) · Haptoglobin also fell. The same treatment arm supplied both markers. Individual overlap at each visit is unclear. [measure-crp](EVIDENCE.md#measure-crp)
- **Response measured** · [Acute-phase response · can increase · Ferritin](index.html#network/fn.acute-phase~mol.ferritin) · Ferritin fell while binding capacity rose. The assay cannot separate changes in iron stores from acute-phase effects. [measure-ferritin](EVIDENCE.md#measure-ferritin)
- **Related readout** · [Iron incorporation · seen later in · Red blood cell](index.html#network/fn.incorporate-iron~cell.red) · The later hemoglobin rise is compatible with several processes. This study did not trace iron into red cells. [measure-hgb](EVIDENCE.md#measure-hgb)

Related questions · [Early stability and later illness](ATLAS.md#pneumonia-course) · [Iron status and malaria during recovery](ATLAS.md#iron-long)

[Back to Systemic responses](#f14) · [All experiments](EXPERIMENTS.md)

<a id="post-vaccine-temperature"></a>
### How many infants crossed the temperature threshold?

[Open on the network](index.html#network/experiment/post-vaccine-temperature) · People · Controlled · Randomized groups

**Condition** · Acetaminophen around vaccination

**Reference** · Placebo around vaccination

[Jackson 2011](SOURCES.md#21698100) · [PMID 21698100](https://pubmed.ncbi.nlm.nih.gov/21698100/) · [DOI](https://doi.org/10.1371/journal.pone.0020102) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3117800/)

> Catalog note · The main table, its footnote and the abstract disagree about the primary estimate and denominator. The table is used for the comparison. The abstract is reported alongside it.

> Checked against · [AVIS registry results, analyzed temperature denominators](https://clinicaltrials.gov/study/NCT00325819?tab=results)

**No clear difference** · [Temperature of at least 38 °C after immunization](EVIDENCE.md#avis-fever)

Table 2 reports 14% versus 22%, relative risk 0.66. The abstract gives 25/176 versus 37/176 and a relative risk of 0.63. Table 2 gives 95% CI 0.41–1.01 and P = .053. The abstract gives 95% CI 0.40–1.01. Both intervals include 1.

- Infants aged 16–42 weeks in the primary study analysis · Rectal temperature recorded in diaries
- 374 randomized. The report analyzed 352 who received study product and returned a diary, 176 per group. Table 2 excludes one and two missing temperatures, leaving 175 versus 174. · First 32 hours after vaccination
- The counts, denominators and estimated ratios are inconsistent across the report. The table and footnote anchor this comparison. The observation does not measure the hypothalamic response or vaccine effectiveness.
- Article and tables · Figure 1, Table 2 primary row and missing-temperature footnote, compared with the abstract

- **Related readout** · [Hypothalamus · coordinates · Fever generation](index.html#network/site.hypothalamus~fn.fever) · The temperature comparison was inconclusive. It does not localize a neural change. The abstract and primary table disagree about the estimate and denominator. [avis-fever](EVIDENCE.md#avis-fever)

[Back to Systemic responses](#f14) · [All experiments](EXPERIMENTS.md)
