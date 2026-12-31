# Which immune functions belong together?

**IKHIS 0.6.0 · 29 December 2026 · Review of all 12 families in 0.5.0**

This page records the family decisions and evidence counts at that review. For current coverage, see the [function table](COVERAGE.md#functions), [cells and functions](CELLS.md) and [experimental review](EXPERIMENTAL_REVIEW.md#families).

**Keep all 12 original families, refine their boundaries and add two.**
The 0.6.0 [network](index.html#network) grouped **82 functions in 36 branches and 14 families**.
The most useful split concerns a cell receiving a message, moving to a site and
participating in a response elsewhere in the body. A different observation can
answer each of those questions.

Start with [cell traffic](index.html#network/region/F04),
[signal exchange](index.html#network/region/F13) or
[systemic responses](index.html#network/region/F14). The
[function table](COVERAGE.md#functions) shows the experiments available on the
arrows around each function. The [blueprint](../research/BLUEPRINT.md#the-first-function-map)
defines the families.

## Decisions across the map

Each row links to the part of the diagram under review and to a human comparison.
Counts show **questions** and **HOST comparisons** before and after review.
A comparison has a single home even when its measurements inform several links.

| Family | Questions | Comparisons | Decision and evidence |
|---|---:|---:|---|
| [F01 · Renewal](index.html#network/region/F01) | 25 → 26 | 12 → 15 | **Expand.** Bring thymic selection here from the clonal selection chapter. Separate cell counts, recent thymic output and [receptor diversity](index.html#network/experiment/graft-diversity). Early diversity can include mature donor cells. |
| [F02 · Interfaces](index.html#network/region/F02) | 18 → 18 | 13 → 19 | **Expand.** Put skin acidity and the surface environment here. Keep permeability, secretion and luminal ecology apart. The [pectin trial](index.html#network/experiment/pectin-barrier) includes null comparisons. A fecal profile cannot establish mucosal integrity. |
| [F03 · Sensing and inflammation](index.html#network/region/F03) | 14 → 14 | 18 → 17 | **Narrow.** Retain recognition, initiation and altered repeat responses. Move the local IL-13 and IL-31 comparisons to F13. An [early protein change](index.html#network/experiment/vaccine-early) alone cannot identify the sensor. |
| [F04 · Cell traffic](index.html#network/region/F04) | 17 → 11 | 13 → 15 | **Split.** Keep circulation, entry, local retention and organized contact. Move six signaling questions to F13. Compare [velocity toward a cue](index.html#network/experiment/track-motion) with [accumulation in skin](index.html#network/experiment/skin-kinetics). Neither follows the fate of the same cells in a person. |
| [F05 · Presentation](index.html#network/region/F05) | 14 → 14 | 12 → 13 | **Retain.** Preserve processing, surface display and support for priming as separate steps. A [surface HLA-DR criterion](index.html#network/experiment/monocyte-class-ii) cannot establish successful priming. Coverage is still weighted toward peptides. |
| [F06 · Selection](index.html#network/region/F06) | 18 → 16 | 19 → 21 | **Refocus.** Move developing T cells to F01 and recalled secretion to F10. Place class switching and later B-cell differentiation here. [Paired node staining](index.html#network/experiment/paired-node-help) and relative clone abundance cannot demonstrate lineage fate. |
| [F07 · Complement and clearance](index.html#network/region/F07) | 22 → 22 | 8 → 14 | **Expand within one family.** Distinguish complement activity, ingestion and organ clearance. Move removal of dying cells here and retain its link to resolution in F12. [Blood disappearance and splenic uptake](index.html#network/experiment/complex-distribution) can give different answers. |
| [F08 · Cellular control](index.html#network/region/F08) | 20 → 20 | 11 → 12 | **Retain.** Keep recognition, granule release and target damage separate. The [graft comparison](index.html#network/experiment/nk-recovery-release) measures degranulation. Inferring a target’s death from that marker would skip an endpoint. |
| [F09 · Antibody function](index.html#network/region/F09) | 40 → 40 | 10 → 15 | **Refocus.** Separate production, action and supply from another person. Move class switching to F06 and bring antibody output here. In [PREPARE](index.html#network/experiment/maternal-ratio) the newborn antibody concentration and the newborn-to-maternal ratio moved in opposite directions. |
| [F10 · Memory](index.html#network/region/F10) | 37 → 42 | 18 → 19 | **Clarify.** Separate [persistence over a year](index.html#network/experiment/titer-duration), breadth and a response to renewed exposure. Four screening questions moved from F11. Six screening entries explain what recognition on a test can establish. A positive test alone establishes neither protective recall nor active illness. |
| [F11 · Regulation and tolerance](index.html#network/region/F11) | 36 → 32 | 12 → 18 | **Prune.** Retire the broad injury limitation node. Keep control of activation, self-tolerance and specific tolerance distinct. The [regulatory cell comparison](index.html#network/experiment/regulatory-frequency) measured cell fractions. It did not test suppression of a self-reactive response. |
| [F12 · Repair and recovery](index.html#network/region/F12) | 25 → 22 | 19 → 19 | **Narrow.** Keep protection from damage, repair and functional recovery. Move acute systemic changes to F14. [Odor identification](index.html#network/experiment/smell-return) and [walking recovery](index.html#network/experiment/walking-recovery) illustrate two scales of recovery. Disease tolerance additionally requires a comparison at similar burden. |
| [F13 · Signal exchange](index.html#network/region/F13) | 0 → 6 | 0 → 7 | **Add.** Separate release, reception and a recipient response. A [blood-cell comparison](index.html#network/experiment/ifnb-programs) measures RNA after a signal. It leaves the source of endogenous secretion unresolved. |
| [F14 · Systemic responses](index.html#network/region/F14) | 0 → 3 | 0 → 6 | **Add, with limited scope.** Group acute-phase proteins, iron redistribution and fever. [Early change and later iron concentrations](index.html#network/experiment/hepcidin-iron) have different directions. Red-cell incorporation is downstream use. [Temperature](index.html#network/experiment/post-vaccine-temperature) is an indirect readout of neural control. |
| **All** | **286 → 286** | **165 → 210** | **All earlier question and experiment identifiers remain.** |

## How the independent reviews affected the decision

The starting point was commit `fea4201`. Independent agents examined the
inventory and overlaps, biological boundaries, alternatives to the proposed
taxonomy and the usefulness of the diagram under the
[steward brief](../.codex/agents/atlas_steward.toml). Their initial
recommendations differed. One case for keeping 12 was that moving misplaced
records might suffice. Two reviews favored separating movement from signaling.
The steward identified a different omission, the systemic response. No review
found a whole family whose questions could be removed without losing a distinction.

The final decision combines the two proposals. A family needs a human capability
that readers can distinguish by an endpoint, a coherent set of questions and
links to the rest of the map. A common cell, molecule, organ or diagnostic label
alone is a weak reason to split. Evidence density was a check on these decisions.
It was never a numerical cutoff for keeping a function.

- **Continuity favored retaining F04 for movement.** Eleven of the original
  17 questions and the [adhesion and entry path](index.html#network/path/F04)
  stay together. [F13](index.html#network/path/F13) can now show where measuring
  a response leaves signal release untested.
- **F14 was the contested addition.** Three existing questions about iron or
  blood markers could have stayed in recovery. The [human iron comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC4208279/),
  [acute-phase trajectories](https://doi.org/10.1186/ar4397) and
  [temperature trial](https://doi.org/10.1371/journal.pone.0020102) show distinct
  outcomes that can be measured without demonstrating recovery. The temperature
  comparison was inconclusive. On recheck, the reviewer who had recommended
  deferring F14 found the controlled iron comparison sufficient to support it.
  With three questions, F14 remains the narrowest chapter.
- **Retiring one function sharpened two.** The former `fn.limit-injury` used a
  broad outcome to cover both regulation and protection. Its old reader address
  now explains the change. [Restraint of activation and protection from damage](index.html#network/fn.limit-activation~fn.limit-damage)
  share a contextual connection. No experiment on that connection is implied.
- **Two repeated pairs are deliberate.** [Replacement](ATLAS.md#replacement)
  and [endpoint selection](ATLAS.md#replacement-endpoints) share a pair, as do
  [clinical recovery](ATLAS.md#clinical-recovery) and
  [selection after illness](ATLAS.md#post-illness-selection). Each entry points
  to its partner. The [survivor question](ATLAS.md#graft-survivors) now features
  symptom reports among respondents. There are 284 distinct featured pairs and
  286 distinct full sets of observations.

## What changed in the evidence

The sweep covered the complete initial inventory of **78 functions, 481 links,
286 questions, 165 experimental comparisons and 2,183 observations**. It included
comparisons of record membership, review of family boundaries, and targeted
checks of papers, tables and trial records. It did not include a fresh extraction
of every earlier report, a systematic literature search or human clinical review.

For each arm, the overlap check used the set of observation identifiers attached
to each family through questions or experiments. In the original map, 1,083 of
1,122 HOST observations and 882 of 933 PATHOGEN observations appeared in exactly
one family. Across all family pairs, the largest intersections relative to the
union were 6 of 186 for F04 and F12 in HOST and 9 of 192 for F06 and F09 in
PATHOGEN. Different identifiers can still describe the same people. This check
can flag duplicate indexing and cannot establish independence.

- **15 questions and 10 existing comparisons changed family.** The new edition
  retains every prior question’s observations. Of the 45 added comparisons, 37
  place 44 previously indexed HOST results on the diagram. The other eight use
  16 new HOST results from seven papers. Clinical and context totals are unchanged.
- **55 of 82 functions touch a controlled input or response.** Using only the
  original 78 identifiers, the count moved from 39 to 51, counting the retired
  identifier as uncovered. Among the 82 current functions, another 11 touch a
  measured link only under other designs, ten have related measurements only
  and [six lacked a comparison in 0.6.0](EXPERIMENTAL_REVIEW.md#functions). A study can
  measure the opposite endpoint on an adjacent arrow. For example, a controlled
  transcriptional response in F13 provides no measurement of receptor occupancy.
- **The original 38 distinct guided links still have 33 controlled inputs or
  responses.** The four new steps added two. The [experimental review](EXPERIMENTAL_REVIEW.md#steps)
  follows the seven steps that still lacked a control in 0.6.0. Each measurement
  describes one step under the conditions of its own study.
- **Rechecks changed the readings.** The [movement paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3888290/)
  reports two age differences that do not reconcile with the stated means.
  Only within-age contrasts against control are mapped. The [activity comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC4929133/)
  groups donors by observed activity. The papers on [intestinal passage](https://doi.org/10.3390/nu11071554)
  and [fecal profiles](https://doi.org/10.3390/nu11092193) share one pectin trial.
  [Group follow-up](FOLLOWUP.md#step-time) cannot connect a particular person’s
  blood trajectory to that person’s later outcome. No qualifying earlier,
  updated or later-case HOST comparison is indexed under F04 or F14.

## Other candidates considered

| Candidate | Present placement and what would change it |
|---|---|
| Complement as its own family | Keep the distinct cascade and clearance branches in F07. Reconsider if regulation of the cascade and non-clearance functions need a separate path through multiple controlled comparisons. |
| Development and central tolerance | F01 follows the developing cells. F11 follows restraint of responses to self. Direct selection measurements would strengthen the bridge between them. |
| Intrinsic cellular defense | Retain an explicit gap in scope. F08 emphasizes control of another cell. Add a separate branch when human functional studies distinguish a cell’s own protective response from a transcriptional marker or killing by another cell. |
| Microbiota and mucosal ecology | Keep luminal profiles in F02 and antibody action in F09. Composition and epithelial passage answer different questions. Reassess with linked functional measures from the same people and sites. |
| Innate memory | Retain a branch in F10 and a link to repeated stimulation in F03. Distinguish a lasting change in an innate population from a change in the mixture of cells sampled. |
| Neuroimmune and metabolic regulation | Keep temperature and iron in F14. Revisit separate families when comparisons resolve additional regulatory functions beyond the measured outputs. |
| Clinical screening or an organ as a family | Keep tests, sites and clinical settings available as separate indexes. They help locate evidence across multiple functions. |

The full [experimental guide](EXPERIMENTS.md) gives each contrast, reference
group and measurement limit. The [coverage report](COVERAGE.md) tracks the
current edition. The counts on this page describe the 0.5.0 to 0.6.0 review.
