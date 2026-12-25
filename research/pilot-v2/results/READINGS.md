# Reproducibility of the readings

Two independent machine readers received the same [questions](../protocol/questions.tsv), [rubric](../protocol/READING.md) and source locations without the controls, earlier ratings or one another’s answers. These were separate sessions using the same model. Recognition of the articles, shared material and correlated errors remain possible. The lead knew the earlier pilot.

Agreement was 17/18 for design and 17/18 for the complete four-field code. No reads were missing. Timing, risk set and analysis matched on all 18 including rows where these fields were inapplicable. Dropping one function at a time gives 14/15 to 15/15 design matches. These dependent, selected comparisons do not estimate accuracy on a new sample.

Original machine readings · [lead](../inputs/lead.tsv) · [reader A](../inputs/reader-a.tsv) · [reader B](../inputs/reader-b.tsv) · [A access note](../inputs/reader-a-note.md) · [B access note](../inputs/reader-b-note.md) · [checksums](../inputs/readings.sha256)

| ID | Reader A | Reader B | Resolved design | Source audit |
| --- | --- | --- | --- | --- |
| P01a | group | group | group | confirmed |
| P01b | linked | linked | linked | minor |
| P01c | separate | separate | separate | confirmed |
| P02a | separate | separate | separate | confirmed |
| P02b | group | group | group | confirmed |
| P02c | linked | linked | linked | confirmed |
| P03a | separate | separate | separate | confirmed |
| P03b | group | group | group | confirmed |
| P03c | gap | gap | gap | confirmed |
| P04a | group | group | group | confirmed |
| P04b | linked | linked | linked | confirmed |
| P04c | linked | linked | linked | material |
| P05a | group | group | group | minor |
| P05b | unpaired | unpaired | unpaired | confirmed |
| P05c | linked | linked | linked | minor |
| P06a | within | within | within | minor |
| P06b | separate | separate | separate | minor |
| P06c | separate | context | context | confirmed |

**P06c** · One reader preferred separate samples and the other context. The earlier context rule applies because the bacterial severity score was outside the specified influenza population. Either reading leaves the clinical inference unchanged.

## Separate source audit

A third machine reviewer checked the lead reading across all 18. The audit found one material issue, five minor issues and twelve confirmations. The material change affects chronology, risk-set assessment and the analysis type in P04c. The design remained linked. A clinical reviewer has yet to assess the adequacy of the model. The older 48/118 editing-or-dispute measure has a different unit and definition.

[Audit and locators](../inputs/source-audit.tsv) · [Scope](../inputs/source-audit-note.md) · [Field-by-field resolution](comparisons.csv)

| ID | Audit | Resolution |
| --- | --- | --- |
| P01b | minor | The prior registry analysis used an 18-month landmark. The update omits the subgroup entry rule. Keep the joint exposure and marginal intervals. |
| P04c | material | Both readers found pre-event comparisons with contemporaneous noncases. Complete is a working classification. The description of never-cases leaves future-case eligibility unclear. The model size is missing. This vaccine differs from P04a and P04b. |
| P05a | minor | The raw episode counts do not reproduce the published means. Keep the paired result as reported, pending clarification. A period comparison cannot isolate the effect of a trough measurement. |
| P05c | minor | The retrospective study starts at the later of diagnosis and immunoglobulin measurement. Same-day sequence is unknown. The adjusted IgA association concerns a draw regardless of culture positivity. |
| P06a | minor | Only those infected and measured enter the analysis. Symptoms after assigned exposure stay in HOST. The example cannot answer who acquired infection. |
| P06b | minor | The registry lacks the cell readout. The population, case definition and time origin differ. Preserve the shorter period for the standardized ratio. |

## Frozen controls

| ID | Expected | Final | Purpose |
| --- | --- | --- | --- |
| P01a | group | group | Retain both arms of the initial randomization without inferring mediation. |
| P05a | group | group | Retain a reported qualitative trough result even without an estimate. |
| P03a | separate | separate | Do not manufacture shared people between different trial populations. |
| P05b | unpaired | unpaired | An assignment cannot stand in for a measured serum value. |
| P06a | within | within | Do not promote controlled-exposure symptoms into natural events. |

## Definition tests

Each test accepts the recorded meaning and rejects the specified substitution. They test how the stored definitions are used. They do not constitute independent clinical validation.

| Check | Evidence | Rejected substitution |
| --- | --- | --- |
| H1 | Eight paired donors supplied two conditions. The pools contained 14,619 and 14,446 droplets. | A droplet cannot replace a donor as an independent paired replicate. |
| H2 | The 197-person cohort supplied mixed-cell assays. The correlation analysis concerns a sampling round with 73 volunteers, with pair-specific n uncertain. | Prior attribution does not establish a directly observed cellular source or a single-cell transcript measurement. |
| H3 | PMN counts fell over 24 to 72 hours in one study. Total leukocytes rose over 16 to 40 hours in another. | The second study measures a different cell population over a different interval. The findings cannot establish opposite effects. |
| C1 | The primary endpoint includes proven or probable disease in 19 of 250 people. Possible cases enter the broader secondary endpoint. | The standards document cannot identify the exact version used by the trial or add possible cases to its primary endpoint. |
| C2 | The trial recorded 453 episodes in 362 people. The companion report counts 276 of 1,091 and 86 of 1,089 people at least once. | Repeated events per time cannot replace a proportion of people. Published adjusted rates also differ from crude rates. |
| C3 | Keep TB infection, active disease and recurrence distinct. The WHO reference describes recurrence without assigning its cause. | Neither a positive immune test nor a recurrent clinical episode establishes reactivation. |

[Inputs and attributes](../inputs/definitions.tsv) · [Source inventory](inventory.csv) · [Calculations](arithmetic.csv)
