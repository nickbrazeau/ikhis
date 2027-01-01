# IKHIS · The human immune network

**[Open the network](https://nicholasbrazeau.com/ikhis/)** · [One-page poster](../output/pdf/IKHIS-immune-network.pdf) · [Vector diagram](network.svg) · [GraphML](network.graphml)

![Illustrated overview of connections among fourteen families of human immunity.](overview.svg)

Download [index.html](index.html) and open it locally. The map, definitions and human evidence work offline. Only external reading links need a connection. The full diagram contains 522 links between families. The overview highlights 21 of them.

The [family review](FAMILIES.md) explains why **cell traffic**, **signal exchange** and **systemic responses** have separate regions. The [function table](COVERAGE.md#functions) lists all 40 branches and 110 functions. In the reader, choose **Evidence → Coverage** to locate functions by the evidence on their links.

## Reading the map

- **Overview** shows all fourteen families. Select an illustration to zoom to a region or select a line to see its exact endpoints. A family name above the diagram opens its concepts and comparisons.
- **Full network** shows every biological concept and labeled link. Drag to move. Scroll, pinch or use the zoom buttons. Hover over a connection or focus it with the keyboard to trace both endpoints. The fit button frames the selection. Select a concept to highlight its neighbors or a connection to read the explanation. Switch between the close-up and **On map** for context.
- **[Cells](https://nicholasbrazeau.com/ikhis/#network/cells)** opens the [cells and functions guide](CELLS.md). Start with a population or a function. Select a name for its human comparison, a linked term to reverse the view or a result for its denominator and study details.
- **Cytokines** opens the [blood-cell grid](https://nicholasbrazeau.com/ikhis/#network/cytokines). Select a dot to trace a result or switch to **Molecule index** to see separate human studies and unresolved names.
- **Experiments** opens the [comparison index](https://nicholasbrazeau.com/ikhis/#network/experiments). Select a family, setting, comparison type or link role. The null and inconclusive filter keeps comparisons with an unclear result and marks only links to those outcomes. Select a comparison for both groups and its full set of outcomes. Choose **On map** to see just the supported links for that comparison.
- **Experimental review** in [Experiments](https://nicholasbrazeau.com/ikhis/#network/experiments?review=arrows) lets you highlight the arrows by what was tested. Follow a link to see the human results and their limits. Choose [Limited source access](https://nicholasbrazeau.com/ikhis/#network/experiments?review=limited) to see where only abstracts, excerpts or supporting accounts were available for the measurements.
- **Paths** traces one example per family. Each step follows an existing link in the direction shown on the diagram. Select a step for its evidence or choose **Compare two results** to see a pair on that path. The [seven steps that changed](EXPERIMENTAL_REVIEW.md#steps) each have an example and its source.
- **Search** finds family names, concepts, aliases, relationships, questions, outcomes and publication identifiers. Press `/` to search, the arrow keys to pan, `+` or `−` to zoom, `Home` for the overview and `Escape` to close a selection. The browser’s Back button retraces selected items.
- **Evidence** opens the study index. Choose **View in the network** on a question, result, source, term or chapter to return to its diagram.

### Cells, functions and their measurements

All **118 cells and states** have at least one measured link to a function. **97 of 110 functions** have such a link to a cell. The [227 links](CELLS.md) include null findings. They show where an input was varied or a response was measured. A cell may supply a signal, receive it, be the target of a measurement or participate in a mixed preparation. The short label on the diagram gives the relationship. The comparison explains how much of that relationship was measured.

- Compare the [microglial uptake measurements](https://nicholasbrazeau.com/ikhis/#network/cells?pick=cell.microglia). Signal intensity and the proportion of positive cells answer different questions.
- Start with [tuft cells](https://nicholasbrazeau.com/ikhis/#network/cells?pick=cell.tuft). Use **Other comparisons on this link** to compare the change with two cytokines together and the result with IL-25 alone. They share a reference. Switching direction preserves the selected result.
- Try [B-cell development](https://nicholasbrazeau.com/ikhis/#network/cells?pick=fn.b-development) to see how absolute cell numbers can move in opposite directions at different stages. For [polyfunctionality](https://nicholasbrazeau.com/ikhis/#network/cells?pick=fn.polyfunction), compare the placebo-controlled analysis over time with a change from baseline within one trial arm.

The **Cells** and **Functions** filters apply to their featured examples. The [two RNA-only entries](https://nicholasbrazeau.com/ikhis/#network/cells?filter=RNA+screen+only) preserve the blood screen’s labels. Its NKT group does not specify invariant NKT cells. Its CD16 monocytes need not match the populations selected with surface proteins. The [13 functions without a measured cell link](https://nicholasbrazeau.com/ikhis/#network/cells?view=functions&filter=No+measured+cell+link) retain the comparisons that inform them, including antibody activity, fever and recovery. The map makes no claim of exhaustive coverage or a one-to-one classification.

### Controls on individual cell and function links

Choose **[Cells → Links](https://nicholasbrazeau.com/ikhis/#network/cells?view=links)** or the [text index](CELLS.md#controls). The rows follow the function’s family. Open one to see the exact comparison, change the result, follow the original direction on the map or expand **Study IDs and reports**. Search also accepts author names and source IDs.

Of the [227 links in v0.9.0](data/cell_baseline.json), 167 already had a control. Another 35 gained one in v0.10.0. We reviewed all [25 gaps from that edition](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=v0.10+gaps). [Nineteen gained a controlled response](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=New+since+v0.10). The current **221 links with controls** include 29 where investigators varied the named input and 192 where they measured a response. This can include a null result or a response to a different intervention. A control on another link for the same cell cannot fill a gap.

The [six remaining links](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=No+control) have measurements with unresolved comparisons. The [gap table](CELLS.md#gaps) links the earlier result and a finding checked in this review.

- In liver sections, immune complexes bound to both Kupffer cells and endothelium. The studies leave their respective shares of clearance uncertain.
- For Tc17 and Tc22 memory cells, the granule measurements use different populations or lack a matched control. Intracellular staining in a broader population also leaves the release of cytokines by Tc22 cells open.
- For IgM-only and IgM/IgD memory B cells, the studies followed selected families over time or compared subsets across pooled visits. Neither comparison isolates a vaccine effect on mutation frequency.

### Independent replication

Across all designs, [136 links have one report](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=One+report). Among links with controls, 185 have a single controlled report and [36 have multiple controlled reports](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=Multiple+controlled+reports). Only 35 of those have different controlled study IDs. Two controlled reports on [long-lived plasma cells](https://nicholasbrazeau.com/ikhis/#compare/thymus-specific-output,thymus-ixazomib?link=cell.llpc~fn.persist) share the same study. Even different IDs can include the same people.

The [review](CELLS.md#replication) considers every pair of controlled reports on each of those 36 links. Each comparison selects one result per report to examine the population, intervention, reference, outcome and sampling. It covers **78 comparisons on the map and 71 distinct pairs of results**. Some pairs inform two links and many share a report. These counts describe the atlas and cannot estimate a replication rate for the literature. Select a rating in **Cells → Links** to see matching links. Open a row and choose a pair to check its estimates, participants and source locations. A link can have several ratings. The counts below refer to distinct result pairs.

| Assessment | Pairs | Interpretation |
|---|---:|---|
| [Independent agreement](https://nicholasbrazeau.com/ikhis/#compare/marrow-anc,marrow-tunis-anc?link=cell.neutrophil~fn.maintain-neutrophil-supply) | 1 | Two randomized marrow transplant trials found earlier neutrophil recovery with filgrastim than placebo. The later trial enrolled first-time recipients after the earlier trial ended. Timing and threshold rules differed. Agreement applies to direction only. |
| [Inconclusive trials](https://nicholasbrazeau.com/ikhis/#compare/cord-neutrophils,cord-france-anc?link=cell.hspc~fn.maintain-neutrophil-supply) | 1 | Two cord blood trials left the recovery difference unresolved. Median times favored opposite groups. Equivalence remains unproven. |
| [Separate collections](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=Separate+collections) | 3 | Two NK comparisons reuse one report. A third comparison concerns IL-9. Collection sources differ, but individual donor overlap cannot be checked. |
| [Overlap unknown](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=Overlap+unknown) | 6 | Available accounts leave participant independence unclear. Sampling times, preparations or definitions can differ as well. |
| [Shared study](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=Shared+study) | 1 | The later thymus report revisits five donors in the earlier study. The same pair informs two links. |
| [Different tests](https://nicholasbrazeau.com/ikhis/#network/cells?view=links&filter=Different+tests) | 59 | The comparisons differ in a way that prevents direct replication. A related experiment may still clarify which response was measured. |

**[Agreement on a related outcome](https://nicholasbrazeau.com/ikhis/#compare/eoe-treet,eoe-kids-high?link=cell.eosinophil~fn.recruit-cells-into-tissue)** sits outside all six categories above. Two placebo-controlled studies of eosinophilic esophagitis used the same threshold for histologic remission. Part A in people aged 12 and older reported results before recruitment of children aged 1–11 began. The groups were distinct, the sponsor was the same and the assessment weeks differed. The [lower pediatric exposure](https://nicholasbrazeau.com/ikhis/#o/eoe-kids-low) shared the same controls as the higher exposure. These controlled biopsies cannot distinguish recruitment from other reasons for a change in tissue counts.

#### Other ways to read a comparison

- [Compare released IL-9](https://nicholasbrazeau.com/ikhis/#compare/th9-extra-il4,th9-second-il4?link=cell.th9~fn.release-mediators) across two studies that added IL-4. The time windows and activation conditions differ. A separate [IL-23 comparison](https://nicholasbrazeau.com/ikhis/#network/mol.il23~mol.il9) did not resolve an increase.
- Compare [a later NK-cell response](https://nicholasbrazeau.com/ikhis/#compare/nk-primed-ifng,nk-history-ifng?link=cell.memory-nk~fn.innate-recall) and [target-cell damage](https://nicholasbrazeau.com/ikhis/#compare/nk-primed-lysis,nk-history-lysis?link=cell.memory-nk~fn.kill-cell). Intracellular protein and target-cell death have different denominators.
- [Circulating blood cells after exercise](https://nicholasbrazeau.com/ikhis/#network/experiment/exercise-crossover) illustrates a randomized crossover. Every condition included exercise. Time within a visit and differences between visits answer separate questions.

### What the symbols mean

Each concept has one home region for navigation. A color identifies that region. A function can act in several places. Filled labels identify functions. Outlined labels have a cell, molecule or tissue symbol. The main sheet includes all 110 functions, 118 cells or cell states, 300 molecules or complexes and 46 tissues or compartments in the current dictionary.

| Mark | Count | How to read it |
|---|---:|---|
| Arrow | 261 | Read the verb from the subject to the object. An action can involve intermediate steps. |
| Bar | 18 | The subject can restrain the activity shown at the bar. |
| Open circle at the end of a line | 421 | Read the label for a location, a class, a component or another contextual relationship. |
| Dashed line with a square | 486 | The label describes something measured or compared in a study. |

A crossing has no meaning unless the two lines end on a labeled concept. The diagram represents selected relationships. It makes no claim about the effect of following an entire path or the absence of an undrawn connection.

### Experimental evidence beside a link

The [experimental guide](EXPERIMENTS.md) connects **990 HOST results** to **687 comparisons** across all fourteen families. The 429 source records include 425 articles, one preprint, two registry records and a conference abstract. Of the 990 results, 880 stand alone and 110 also appear in existing questions. Each result retains one record even when it helps interpret several links.

Edition 0.7.0 added 168 comparisons using 211 new HOST results and nine earlier measurements. The [experimental review](EXPERIMENTAL_REVIEW.md) follows the same arrows as in 0.6.0. It tracks the [67 without a comparison](https://nicholasbrazeau.com/ikhis/#network/experiments?review=unmapped) and the [42 with related measurements only](https://nicholasbrazeau.com/ikhis/#network/experiments?review=related). All 109 now have at least one comparison that varied the input or measured a response.

The marks beside the **label** tell you what investigators did. The symbol at the **end of the line** tells you how to read the relationship.

| Beside the label | Links on the full map | Meaning |
|---|---:|---|
| Diamond | 386 | **Input varied.** Investigators changed the named input and recorded a relevant response. |
| Hollow circle | 449 more | **Response measured.** The study assessed the response or feature. It may have changed a different input. |
| No marker | 34 with related measurements only | **Related readout.** A nearby measurement helps interpretation without testing the stated relationship. |
| No marker | 317 other links | No comparison has been assigned to this link in the guide. Background reading and study tags can still be available. |

One link may have different roles in different studies. The full sheet gives priority to the diamond. Choosing a comparison shows only its own roles. The [surface and soluble BCMA comparison](EXPERIMENTS.md#bcma-compartments) shows why the measured subset matters. The [shuffled clone labels](EXPERIMENTS.md#clone-fates) supply a model reference and receive no marker.

The guide groups 549 comparisons with controls, 53 with earlier measurements, 84 between groups, sites or cell subsets and one with a model reference. A control can be a parallel cell condition, a paired control or an assigned group. The design label specifies random allocation for 86 comparisons. A trial can supply several comparisons. The **Null or inconclusive** filter includes 140 comparisons. Use the dedicated grid to find profiles below the blood screen’s threshold. An unclear difference or undetected response leaves uncertainty about equivalence. Markers describe what was examined. They convey no effect size, certainty or clinical benefit.

<a id="cytokine-screen"></a>

### The Human Cytokine Dictionary

Choose [Cytokines](https://nicholasbrazeau.com/ikhis/#network/cytokines) for the full 90 × 12 grid. Each stimulus opens one profile. Selecting a cell gives its magnitude, classification and related RNA measurements. The diagram illustrates one population per stimulus. When any population met the criterion, we selected one of those populations. Otherwise the example shows a below-threshold result. The examples span the twelve populations and do not rank them. The grid keeps all twelve for every input. **Met criterion** means that Supplementary Table 4 flagged that population. An open circle leaves room for a change in an individual gene. The directional RNA calls come from [Table 8](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=rna). The [linked study index](CYTOKINES.md) also works in a Markdown reader.

The main diagram also illustrates 41 of the 3,162 reported RNA measurements, including three earlier IL-32β links now traced to their CD14 monocyte rows. These examples show increases and decreases. The [full RNA table](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=rna) retains the 1,821 rows the authors assigned neither direction. Use the full table to count responses.

The [molecule index](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=index) separates the 183 entries in Table 6 and three extra RNA labels from the 90 proteins and other signals the authors actually added. A role applies only to this study. For example, IL-38 appears on the reference list. Separate human studies tested it in [early RNA](https://nicholasbrazeau.com/ikhis/#network/experiment/il38-skin-rna) and [later protein](https://nicholasbrazeau.com/ikhis/#network/experiment/il38-skin-protein) comparisons. Receptor annotations come from Table 2. They give context for a response without proving its mechanism.

Of the [49 reference-only names](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=index&call=listed), **47** have a comparison from another human study. The [two gaps](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=index&call=gap) involve shared protein products. The [CCL4L1 and CCL4L2 comparison](EXPERIMENTS.md#ccl4l-groups) distinguishes donor groups by their RNA fractions. It leaves protein activity unresolved. Counting a related assay twice would overstate coverage. [Ten other names](https://nicholasbrazeau.com/ikhis/#network/cytokines?view=index&call=other) include a historical label, a proposed complex and a regulator. Their entries explain their status individually. This index covers a defined panel and selected additions. It is open to further evidence.

[IL-17A/F in skin cells](EXPERIMENTS.md#il17af-skin-subsets) illustrates why the form matters. The investigators tested a heterodimer separately from IL-17A and IL-17F. For [IL-17D](https://nicholasbrazeau.com/ikhis/#network/mol.il17d~mol.camp), different keratinocyte subsets showed opposite changes in CAMP RNA. For [IL-9](EXPERIMENTS.md#il9-airway), the early STAT3 signal and the absence of a detectable STAT6 response came from different series of experiments.

The [original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12724453.1/media-2.xlsx) stays outside the repository. To verify the factual extracts, use Python with openpyxl and run `python3 -IB immune-atlas/tools/check_cytokines.py /path/to/media-2.xlsx` from the project root. It compares the SHA-256 and the reported values, rounded to six significant digits, including the subunit results. It aligns columns by label because Table 3 also includes pDCs. The CD40L profile preserves the NKT classification in Table 4 and flags the difference from the article text. See [source, reuse and attribution](CYTOKINES.md#source-and-reuse).

The [bioRxiv preprint](https://www.biorxiv.org/content/10.64898/2025.12.12.693897v1.full) measured RNA after 24 hours of cytokine exposure or PBS control in mixed blood-cell cultures from 12 donors. Researchers annotated 16 cell populations and analyzed 12 for gene expression. Explore three comparisons in Signal exchange.

- [IL-32 beta in myeloid cells](https://nicholasbrazeau.com/ikhis/#network/experiment/hcd-il32-myeloid) pairs higher CXCL8 and IL10 RNA with lower CXCL10 RNA.
- [IFN beta in dendritic cells](https://nicholasbrazeau.com/ikhis/#network/experiment/hcd-ifnb-program) traces an RNA program associated with antiviral responses.
- [IL-4 and IL-13 in monocytes](https://nicholasbrazeau.com/ikhis/#network/experiment/hcd-type2-similarity) compares separate expression profiles against a common control.

The added links describe responses in the tested cultures. The study’s communication model infers which cells may signal to one another. These records do not measure secretion, receptor engagement, cell recruitment or protection from illness.

### How much of each arrow was tested?

The [279 action and restraint arrows](https://nicholasbrazeau.com/ikhis/#network/experiments?review=arrows) are a subset of the 1,186 links. The [family breakdown](EXPERIMENTAL_REVIEW.md#families) counts each arrow once, where it starts. The [22 additions](EXPERIMENTAL_REVIEW.md#added) remain separate from the 257 arrows present in the historical review. [Show the three open questions on the map](https://nicholasbrazeau.com/ikhis/#network/experiments?review=other). The control and the relevant measurement must come from the same comparison on that arrow.

| Evidence on the arrow | Arrows | What to check |
|---|---:|---|
| [Controlled input](https://nicholasbrazeau.com/ikhis/#network/experiments?review=inputs) | 127 | Did varying the named input change the reported outcome under the study conditions? |
| [Controlled response](https://nicholasbrazeau.com/ikhis/#network/experiments?review=responses) | 149 | What changed in the response when the study compared conditions? The named input was not isolated in a controlled comparison here. |
| [Other design](EXPERIMENTAL_REVIEW.md#other) | 3 | How did a measurement differ over time or between groups, sites or cell subsets? A control for this arrow remains missing. |

All 34 links with related measurements only and the 317 without an assignment are contextual or observational. The [two arrows with limited source access](EXPERIMENTAL_REVIEW.md#limited) overlap the design categories above. The [fever comparison](https://nicholasbrazeau.com/ikhis/#network/site.hypothalamus~fn.fever) has a full report for the time course and only a conference abstract for the control group.

The [six functions that lacked a comparison](EXPERIMENTAL_REVIEW.md#functions) now have one on an adjoining link. Of all 110 functions, 109 touch a link with a controlled input or response. For [disease tolerance](https://nicholasbrazeau.com/ikhis/#network/fn.disease-tolerance), the evidence comes from a group comparison. Observing injury and infection burden in different groups leaves open whether health differs at the same burden.

### Comparing results on a link

Where available, **Compare results** offers two or more measurements. Choose a result on either side or select **Swap results**. The study’s reference group stays with its estimate. Compare the denominators, time windows and sample types before interpreting a difference. Results with a common source or overlapping participants can describe the same experiment.

- [Binding a probe and responding to a self peptide](https://nicholasbrazeau.com/ikhis/#compare/self-binding-thymus,thymus-self-lysis?link=fn.select-thymus~fn.self-tolerance) come from one report. The functional comparison used expanded cells from one of the nine donors in the binding group.
- [Two precursor comparisons](https://nicholasbrazeau.com/ikhis/#compare/precursor-crossing,stroma-precursor-crossing?link=site.marrow~site.thymus) in one paper used different cell sources. The experiment with thymic supporting cells used fetal liver precursors. The marrow-to-thymus question remains open.
- [Dying eosinophils during recovery](https://nicholasbrazeau.com/ikhis/#network/experiment/nasal-resolution) were undetectable in both groups. A lower count of all eosinophils in the same tissue cannot show that macrophages removed those cells faster.
- [Early and later transitional B cells](https://nicholasbrazeau.com/ikhis/#compare/baff-earliest,baff-survival?link=mol.baff~cell.transitional-b) had different survival patterns in the same illustrated comparison. [Another study](https://nicholasbrazeau.com/ikhis/#network/experiment/early-baff-viability) looked earlier and found no clear difference.
- [Participants and cell fractions](https://nicholasbrazeau.com/ikhis/#compare/node-class-higher-3,node-share-first?link=site.gc~fn.select-clones) use different denominators. The fraction includes only samples with a detectable response.
- [Neutrophil attachment and crossing](https://nicholasbrazeau.com/ikhis/#compare/selectin-attachment,selectin-crossing?link=mol.sele~fn.recruit-cells-into-tissue) distinguishes how many cells attached per unit area from the fraction of attached cells that crossed.
- [CD23 on developing B cells](https://nicholasbrazeau.com/ikhis/#compare/transitional-high,transitional-intensity?link=cell.transitional-b~cell.naive-b) shows how the share of cells above a threshold can increase without a clear difference in the median.
- [Airway clearance](https://nicholasbrazeau.com/ikhis/#compare/bronchial-load-beat,bronchial-load-speed?link=site.cilia~fn.clear-surfaces&step=F02/3) pairs beat frequency with transport speed in the same cultures.
- [B-cell selection](https://nicholasbrazeau.com/ikhis/#compare/flu-clone-count,flu-largest?link=cell.b~fn.select-clones&step=F06/1) separates size at a visit from growth in relative frequency since baseline. Both provide context for selection.
- [Immune memory](https://nicholasbrazeau.com/ikhis/#compare/menc-crm-tt,menc-tt-control?link=cell.memory-b~fn.recall-b&step=F10/1) shows how the same 34 children can contribute to two comparisons in different roles.

The [fourteen paths](https://nicholasbrazeau.com/ikhis/#network/paths) contain 43 steps and share one link. On **all 42 distinct links**, a controlled comparison varied the input (15) or measured the response (27 more). Forty steps also belong to the 279 action and restraint arrows. The other two follow contextual or observational links. **With control** applies to the step, even when the two selected results come from other designs.

The [seven steps that lacked a control or relevant measurement in 0.6.0](https://nicholasbrazeau.com/ikhis/#network/experiments?review=steps) gained three controlled inputs and four controlled responses. The [review table](EXPERIMENTAL_REVIEW.md#steps) pairs each with a human comparison and an explanation of its limits. A series of controlled measurements cannot on its own establish the whole chain of events.

### Where the human studies fit

Each of the 286 question diagrams branches to a selected HOST result and a selected PATHOGEN result. The source appears beneath each result. Branches meet when the source identifier is the same. A shared paper alone cannot establish individual follow-up. Select either result for the original population, comparison, timing, uncertainty and source location.

The [relationship table](data/network_links.tsv) gives the subject, object, relationship type, short label, explanation and reading links. A reading key names a [background source](data/network_reading.tsv). A key starting with `@` names a related [human question](ATLAS.md). At least one observation in that question must tag an endpoint. A study may address only one concept, and even a record tagged with both concepts may never have tested the relationship. The viewer distinguishes these cases and provides direct links to the tagged results.

### Graph data

[GraphML](network.graphml) includes all 1,561 dictionary terms, 14 families, 286 questions, 687 experimental comparisons, 2,859 observations and 1,230 source records. Filter edges by `relation` to select the desired view.

| Relation | Meaning |
|---|---|
| `action`, `restraint`, `context`, `observation` | The 1,186 labeled links on the main sheet. The `paths` field gives family and step where applicable. |
| `index`, `annotation` | A dictionary parent, family membership, a question’s topic or a term tagged on a result. |
| `measurement` | An `experiment.` vertex points to a `result.` vertex. The caption gives the direction for the condition relative to its reference. |
| `screen_response` | The 1,080 stimulus–population pairs link a breadth result to each cell population with its Table 3 magnitude and Table 4 classification. |
| `rna_readout` | The 3,162 Table 8 records link the experiment to the RNA label. Each retains the population, subunit values, adjusted P, call and workbook row. |
| `cross_reference` | A reading suggestion from a comparison to a related question. The question’s participants and outcomes can differ. |
| `evidence`, `source` | A question points to a result. A result points to the report containing it. |
| `comparison` | The featured HOST result is listed first for reading. Use the label and description to assess timing. An illness can predate testing. |

On each biological link, `input_varied`, `response_measured` and `related_readout` list the applicable experiment vertex IDs. Parse `evidence_links` as JSON to recover the result IDs and scope of each match. A single comparison can include several results with different implications for that link. The `controlled_role` field restricts the role to controlled comparisons. The `path_examples` JSON records the paired result IDs and the question for a guided step.

Each cell and function vertex in GraphML gives its `guide_group`, `guide_link`, `guide_result` and `guide_experiment`. The result and experiment fields point to their graph vertices. The two endpoints of a guide link retain their original direction.

For measured cell–function links, GraphML and **Relationships** CSV provide `cell_reports` and `cell_studies`, plus their controlled subsets `cell_controlled_reports` and `cell_controlled_studies`. IDs are space separated. Related readouts are excluded from these counts. `cell_baseline` and `cell_previous_role` refer to v0.9.0. `cell_example` points to a controlled result where available. For the 25 gaps, the `cell_review_` fields retain the opening edition, previous example, reports, result checked, fit and note. The result checked can be a related readout that explains an open gap.

`cell_compare`, `cell_note` and `cell_assessment` give the default measured pair. `cell_reviews` is a JSON array of all reviewed pairs on the link, with both result IDs, rating, interpretation and sampling evidence. `cell_related_reviews` holds selected pairs that agree on a different outcome. GraphML prefixes result vertex IDs with `result.`. The flat [review table](data/cell_comparisons.tsv) keeps one row per report pair per link. Exclude `Related outcome` when counting comparisons of the measured links.

The original 259 distinct links in the union of the arrow and path lists have `baseline_edition` and `baseline_evidence`. The 22 later arrows have `introduced_in`. All 281 have `current_evidence`, `measured_access`, `current_access` and `example_experiment` in GraphML and the **Relationships** CSV. `measured_access` covers all input and response comparisons. `current_access` describes only those supporting the current category. Neither includes related readings. For the three arrows that still lack a control, `open_question` explains what the comparison leaves unresolved. The example points to a comparison in the current category. Use its vertex ID in GraphML or the comparison ID in CSV.

The combined graph has 6,637 vertices and 30,905 links. The 574 concepts on the main sheet form a single connected group when direction is ignored. The export retains 20 terms with no tagged observation, including 15 with no links.

In the viewer, **Export** saves the poster as SVG, the full catalog as JSON or the relationship and experiment tables as CSV. **Cytokines** also offers separate CSVs for the cell grid, RNA measurements and molecule index. Each download includes all rows of the selected table. **Relationships** lists the 1,186 links, comparison IDs by role, `controlled_role` and `path_steps`. **Experiment links** has 1,730 rows, one per comparison, result and link combination. The `path_steps` column names every placement of that link. `path_examples` names paths that feature the specific result on it. Check `result_contrast` for the specific reference used for that measurement and `report_url` for an additional reading link where available. Join `result_id` to `id` in the **Evidence** CSV. Use `experiment_id` to group results and keep the existing `experiment` field for the study type. Count distinct IDs before summarizing observations or publications.

To open just the diagram in R with igraph, run this from the repository root.

```r
library(igraph)
atlas <- read_graph("immune-atlas/network.graphml", format = "graphml")
drawn <- c("action", "restraint", "context", "observation")
network <- subgraph_from_edges(atlas, E(atlas)[relation %in% drawn], delete.vertices = TRUE)
stopifnot(vcount(network) == 574, ecount(network) == 1186, is_connected(network, mode = "weak"))
```

## Evidence edition 0.11.0 · 1 January 2027

[Study questions](ATLAS.md) · [Evidence reference PDF](../output/pdf/IKHIS-human-immune-atlas.pdf) · [Dictionary](DICTIONARY.md) · [Coverage](COVERAGE.md) · [Blueprint](../research/BLUEPRINT.md)

## Try a question

In [severe chronic neutropenia](ATLAS.md#neutrophil-supply), the trial measured blood counts and recorded infection-related events. The event definition included fever. The groups contributed different lengths of follow-up. A treatment comparison can show a shift in both outcomes while leaving open whether the people with the largest early count gains experienced the fewest events. Compare that design with an [earlier measurement followed by an outcome in the same people](ATLAS.md#cd4-landmark).

| Start with | What to look for |
|---|---|
| [118 cells and 110 functions](CELLS.md) | Follow each example to a measurement and its limits. The same cell can figure in several comparisons. |
| [687 human comparisons](EXPERIMENTS.md) | Identify the reference, measurement and direction. Use the map to separate a varied input from a measured feature or neighboring result. |
| [14 function families and 286 questions](ATLAS.md) | Read the family chapter, then the two selected results. Check how the proposed explanation could change. |
| [14 worked comparisons](SYNTHESIS.md) | Compare study designs, shared sources of error, competing explanations and what remains when one source of evidence is removed. |
| [Measurements](MEASURES.md) and [tissues](TISSUES.md) | Distinguish a circulating cell count, a response in sampled tissue and a functional test. |
| [97 clinical readings](CLINICAL.md) and [63 outcome topics](EVENTS.md) | Start with an infection, test result, complication or recovery. Identify whether the finding was measured directly or included in a broader outcome. |
| [129 clinical settings](SETTINGS.md) and [35 immune disorders](CONDITIONS.md) | Look up the population at risk, clinical definition and method of finding cases. The disorder guide contains selected examples in each of the 11 IUIS groups. |
| [157 interventions](INTERVENTIONS.md) | Distinguish treatments being compared from background therapy and interventions used to measure a response. |
| [162 follow-up comparisons](FOLLOWUP.md) | Trace who was measured, when an event occurred and whether the study linked those records within individuals. |
| [Dictionary](DICTIONARY.md) and [observation ledger](EVIDENCE.md) | Check the definition and original wording. Open the result for its actual denominator, units, time window, estimate, uncertainty and source location. |
| [Source register](SOURCES.md) and [coverage](COVERAGE.md) | Check reading depth, overlapping reports, registrations, correction notices and remaining gaps. |

## How the evidence fits together

The [blueprint](../research/BLUEPRINT.md) organizes the atlas by immune function. Each observation has one role. A single study can contribute to both arms.

- **HOST** records human immune measurements. Some studies assign a therapy or a challenge, some use laboratory assays and others observe people over time. The design determines what can be concluded from a change.
- **PATHOGEN** records naturally occurring events during treatment or in people with inborn or acquired changes in immunity. Exposure can be natural even in a randomized treatment trial. Detection, illness, complications and recovery require different denominators.
- **Context** includes supporting findings such as an unperturbed tissue comparison or a flare without a defined infection.

The edition contains **2,859 distinct observations** (1,798 HOST, 933 PATHOGEN, 128 context), **1,230 source records** and **1,561 terms**. A result can appear in several questions. Several reports can describe one study, and study labels alone cannot establish independent cohorts. The 178 charts illustrate selected comparisons. Compare values within a chart and read the accompanying uncertainty.

All 286 questions include both arms. The main connection is a shared trial in 119 questions, a shared cohort in 47, separate studies in 42, related observations in 38, individual follow-up in 33 and overlapping trials in seven. A question can include additional comparisons. The highlighted pair has its own description of how the results relate.

The [timing guide](FOLLOWUP.md) distinguishes 53 comparisons with earlier measurements, 13 restricted to later cases and five that update the measurement during follow-up. An updated value can fall on the day of the event. Another 48 comparisons report only group results. The rest involve illness before or during testing, or uncertain timing. Timing alone cannot establish a causal mechanism.

## What this edition can support

This is a **descriptive collection of selected public human research**. It has no systematic-search denominator. The [coverage report](COVERAGE.md) gives family and question counts and identifies evidence drawn from trial safety reporting, cohorts of diagnosed cases and abstracts. An abstract may omit information available in the paper. A paper with detailed results for one endpoint can still have an abstract-only reading for another. Check the reading basis on the individual observation.

The [evidence review](VERIFICATION.md) revisits all 245 observations supported only by abstracts in 0.2.0. We checked 75 in articles or author manuscripts and 153 against additional material. The remaining 17 still depend on abstracts, including one result in the [marrow egress comparison](ATLAS.md#marrow-egress). Fifteen later observations also rely on abstracts, bringing the current total to 32. Excerpts, theses, trial registries and reviews can clarify a result while leaving some estimates or intervals available only in the abstract. A plain language summary from the same authors can check internal consistency. It supplies no independent replication. Evidence access and certainty are separate judgments.

Open **Coverage** to inspect the results by arm or family. Use **Review of v0.2.0** in the observation filters for the fixed set. The CSV includes the current access label, a `recheck` category for that set and a `corroboration` field where a later check supplements preserved pilot wording. When only some findings in a report have supporting material, the source register names the specific result IDs next to each link. The reader and CSV omit checks that apply only to other results. A link marked **Study context only** cannot verify an outcome. Blank review fields mean that the record falls outside the original check. The [original record list](data/evidence_baseline.json) and [comparison notes](data/evidence_notes.json) feed the reader, Markdown and print editions.

We clarified three of the five original correction warnings. The other two and two later warnings remain open. The latter concern [CASCADE](SOURCES.md#34256031) and [a dosage correction](SOURCES.md#18813111) whose exact text was unavailable. The T-cell comparison uses only the reported differences between groups. The [B-cell contact](EVIDENCE.md#contact-mutations) and [macrophage iron export](EVIDENCE.md#iron-in-medium) comparisons rely on article excerpts. The [monocyte ASC speck study](EVIDENCE.md#mono-specks) names different statistical tests in its text and legend. The [source register](SOURCES.md#withheld) also lists two reports withheld pending clarification. Independent human clinical and methods review remains pending. The worked comparisons are retrospective. The edition provides no individual risk predictions or treatment recommendations. See [IDSA guidance](https://www.idsociety.org/practice-guideline/immunomodulators/immunomodulators-infection-risk-dashboard/) for the agents it covers.

## Continuity with the pilots

The [historical index](INVENTORY.md) accounts for all 160 earlier records, including definitions, exercises and records mapped to current observations. The [crosswalk](data/crosswalk.json) supplies context and specific terms for the 24 [previously extracted comparisons](../research/pilot-v2/results/evidence.csv). The builder retains their estimates, uncertainty, qualifications and source locations. The [third pilot index](PILOT.md) traces the 18 prespecified evidence slots. The [second](../research/pilot-v2/README.md) and [third](../research/pilot-v3/README.md) pilots keep their original review decisions.

## Editing the atlas

The [Atlas Steward brief](../.codex/agents/atlas_steward.toml) defines the independent read-only review. Follow the [project instructions](../AGENTS.md) at the start of substantive work and again on the rebuilt edition. The steward reports gaps and checks previous findings. The author makes changes. Independent human review remains separate.

Edit the inputs and regenerate the diagrams, reader, guides and PDFs together. Check for an existing result before adding a record. Reuse its identifier when only the interpretation changes. Give a distinct endpoint or time window its own record. Preserve uncertainty, discrepancies and study overlap.

| Inputs | Contents |
|---|---|
| [Map regions](data/network_regions.tsv), [concepts](data/network_nodes.tsv), [overview](data/network_overview.tsv) | Family colors, short labels, positions and the selection of cross-family links. |
| [Links](data/network_links.tsv), [reading](data/network_reading.tsv), [paths](data/network_paths.tsv), [paired examples](data/network_path_examples.tsv) | Relationship descriptions, references, ordered paths and two distinct measurements on one link per path. |
| [Stimuli](data/cytokine_matrix.tsv), [populations](data/cytokine_cells.tsv), [signals](data/cytokine_terms.tsv), [transcripts](data/cytokine_rna.tsv), [examples](data/cytokine_examples.tsv), [other signals](data/cytokine_other.tsv) | The [screen builder](tools/cytokines.py) creates one breadth result per stimulus, reuses previous IDs and connects selected RNA results to the main map. The complete tables remain available in the reader. |
| [Experiments](data/experiments.json) | One comparison from one source record with its condition, reference and HOST outcomes. Each link names only the relevant outcomes, their role and a short explanation. Optional `see_also` links do not change the question or its denominator. |
| [Open questions](data/experimental_questions.json) | One question for each action or restraint arrow without a controlled input or response. The build checks these against the comparisons assigned to each arrow. |
| [Cell and function examples](data/concept_examples.tsv) | One authored result and partner per cell or function. The [index builder](tools/cells.py) checks for an exact HOST measurement on the named link. Cell groups are navigation labels. |
| [Cell baseline](data/cell_baseline.json) and [gap review](data/cell_gaps.json) | Roles and sources on the original 227 links in v0.9.0. The gap review retains all 25 open links in v0.10.0, their historical examples and the current evidence. |
| [Paired readings](data/cell_comparisons.tsv) | One pair of controlled results for each pair of reports on that link. The build checks coverage, study identifiers, shared registrations and consistency across reused results. The reasoning about participants comes from the cited studies. |
| [Additional arrows](data/network_additions.tsv) | First edition of each new action or restraint after the baseline. The original and added sets must be disjoint and together cover every such arrow. |
| [Experimental baseline](data/experimental_baseline.json) | The 0.6.0 commit, evidence categories for action and restraint arrows and distinct guided steps, and the six functions without a comparison on an adjoining link. The [review](EXPERIMENTAL_REVIEW.md) compares those records with this edition. |
| [Edition](data/edition.json), [chapters](data/chapters.json), [branches](data/family_branches.json), [questions](data/entries.json), [selected comparisons](data/comparisons.json), [synthesis](data/synthesis.json) | Scope, family chapters, results linked to each question, paired readings and interpretation. |
| [Observations](data/observations.json), [study details](data/studies.json), [registrations](data/registrations.tsv), [source context](data/source_context.tsv), [held reports](data/review.json) | Study, population, result, provenance and limitations. An observation can override its source’s default reading basis. |
| [Observation context](data/context.tsv), [fields](data/context_fields.json), [clinical guide](data/clinical.json), [topics](data/events.json), [timing](data/followup.json) | Observation-level filters, clinical routes and comparisons over time. |
| [Settings](data/settings.json), [disorders](data/disorders.json), [interventions](data/interventions.json) | The clinical population and the role of each diagnosis or intervention. |
| [Definitions](data/terms.json), [changes to inherited definitions](data/term_revisions.json), [search terms](data/search_terms.json), [mappings](data/mappings.tsv) | Local terms, alternative wording and qualified links to reference vocabularies. Search expressions can include narrower examples. |
| [Prior observations](data/crosswalk.json), [inventory readings](data/inventory_review.json), [third pilot readings](data/pilot_review.json), [plots](data/plots.json) | Links to earlier records and values for selected charts. |

## Rebuild offline

Run from the repository root with Python 3.10 or newer. The reader, Markdown checks and tests use the standard library.

```sh
python3 -I immune-atlas/tools/build.py
python3 -I immune-atlas/tools/test_atlas.py
python3 -I immune-atlas/tools/test_network.py
python3 -I immune-atlas/tools/lock.py
```

The default [build](tools/build.py) compares generated files with the checkout. Use `python3 -I immune-atlas/tools/build.py --write` to regenerate them. Use `--export` followed by a new file path to save the joined catalog as JSON. For browser diagnostics, run `python3 -I immune-atlas/tools/reader_check.py /tmp/ikhis-check.html` with an unused path, then open that file locally. Use `python3 -I immune-atlas/tools/reader_check.py --network /tmp/ikhis-map-check.html` for the diagram checks. These visit every cell and function profile and check both directions of each link against the experiment, denominator, timing and source. The first line of each test file reports the result.

The [poster builder](tools/print_network.py) requires `rsvg-convert` from librsvg. Run `python3 -I immune-atlas/tools/print_network.py --write` to build the single sheet or `--check` to reproduce it. Supply `--converter` with the executable path if needed. This rendering used librsvg 2.60.0, Cairo 1.18.4, Arial and Georgia. The SVG is the renderer-independent master.

The [evidence print builder](tools/print_atlas.py) also needs ReportLab and DejaVu Sans and Serif in regular and bold. The reference build used Python 3.12 and ReportLab 4.4.10. Supply `--font-dir` if needed. Use `python3 -I immune-atlas/tools/print_atlas.py` to write the PDF, or add `--check` to compare it byte for byte. A change in fonts or rendering dependencies can change those bytes.

The [checksum manifest](SHA256SUMS) covers edition inputs, the steward brief and project instructions, inherited source tables, tools, documentation, generated views and both PDFs. Verify it with the [lock checker](tools/lock.py) or `shasum -a 256 -c immune-atlas/SHA256SUMS`. Only regenerate the manifest with `--write` after reviewing changes and rebuilding all views. Checks establish reproducibility and internal consistency. Clinical interpretation requires separate review.

The optional [agent name check](tools/check_agents.py) takes the original [IDSA Supplementary Table 2](https://www.idsociety.org/globalassets/idsa/practice-guidelines/immunomod/supplementary-table-2.xlsx) as a local workbook. [Edition metadata](data/edition.json) records the expected checksum. The comparison checks ingredient names and does not transfer a clinical judgment.

The optional [cell workbook check](tools/check_cell_workbooks.py) verifies file checksums, denominator notes and descriptive calculations using [Koftori S1 Data](https://pmc-oa-opendata.s3.amazonaws.com/PMC12251145.1/pbio.3003179.s003.xlsx) and [Serroukh Figure 1 source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC5844691.1/elife-30496-fig1-data1.xlsx). With `openpyxl` installed, run `python3 -I immune-atlas/tools/check_cell_workbooks.py koftori.xlsx cd4.xlsx` on local copies. For memory cells, IKHIS matched donor IDs within the same gate and calculated the median of within-donor differences. Only two to five donors matched per contrast. For the CD4 assay, one of three inhibitor measurements was missing, so the two means use different counts.

The optional [binding check](tools/check_binding_pairs.py) reproduces the aggregate counts for the three lymph node comparisons using the [G001 Figure 7 binding tables](https://github.com/SchiefLab/G001/tree/cbd5f6d8294e5eecfafd8778be75de05dce6b4a0/data/figures/binding). With `pyarrow` installed, run `python3 -I immune-atlas/tools/check_binding_pairs.py mature_spr.feather igl_spr.feather` on local copies. The check verifies both file hashes, participant and visit matching, class and assay limits. Sixteen of 88 measurements had a matched reference, representing 11 of the 16 people. Two pairs at the assay limit on both sides have unresolved direction. The reference represents a reconstructed precursor. This comparison cannot identify the actual ancestor or establish selection in a participant.

<a id="reference-vocabularies"></a>
## Reference vocabularies

The [terminology links](data/mappings.tsv) contain source identifiers and labels with IKHIS scope notes. **Concept** means that the external record names the intended biological concept. **Broader category** leaves out at least one distinction. **Example** names a more specific case. **Related process** and **Related structure** point to a useful part of the biology. A gene identifier names the encoding gene, while a protein accession identifies a reviewed human protein record. Neither determines the assay result. Relationships reflect this edition’s interpretation.

Labels and identifiers are credited to the [Cell Ontology](https://obofoundry.org/ontology/cl.html) (22 December 2026), [Uberon](https://obofoundry.org/ontology/uberon.html) (5 November 2026), [Gene Ontology Consortium](https://geneontology.org/docs/go-citation-policy/) (26 July 2026, checked in [QuickGO](https://www.ebi.ac.uk/QuickGO/)), [UniProt Consortium](https://www.uniprot.org/help/license) and [HGNC](https://www.genenames.org/) via UniProtKB cross-references. The mapping table records the source release or basis and the date checked. Additional checks on 29 December 2026 used the Cell Ontology (13 November 2026) and Uberon via OLS, QuickGO and reviewed UniProtKB records with HGNC cross-references. See each source for terms of reuse, including [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) where applicable. Local definitions and qualifications are separate from external labels.

Mondo identifiers and labels come from the [Mondo Disease Ontology](https://mondo.monarchinitiative.org/pages/download/) (1 December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/docs/termsofservice.html) data (7 December 2026) come from the US National Library of Medicine, part of the National Institutes of Health, Department of Health and Human Services. NLM bears no responsibility for IKHIS and does not endorse or recommend it or any other product.
