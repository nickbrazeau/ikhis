# IKHIS · 14 worked comparisons

**Research draft · 2026-12-31 · v0.10.0**

[Overview](README.md) · [Experiments](EXPERIMENTS.md) · [Cells](CELLS.md) · [Cytokines](CYTOKINES.md) · [Worked comparisons](SYNTHESIS.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Clinical outcomes](EVENTS.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · [Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Evidence review](VERIFICATION.md) · [Earlier records](INVENTORY.md) · [Six-question pilot](PILOT.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

One comparison per family examines how far a particular inference can travel. The labels explain why the component results cannot count as independent tests of a claim. These retrospective readings cover selected contrasts. Formal pairwise assessment under the [triangulation protocol](../research/triangulation/README.md) remains open.

**Different questions** means the groups, timing, measurements or events differ in a way that matters to the conclusion. **Dependent** means the comparisons reuse participants or observations. Either limitation prevents treating the results as independent tests of the same claim.

| Family | Question | Limit |
|---|---|---|
| [Renewal](ATLAS.md#f01) | [Does a low CD4 count after viral suppression imply that a treatment which raises the count will avert clinical events?](#f01) | Different questions |
| [Interfaces](ATLAS.md#f02) | [Does mucosal IgA add information about later detection after accounting for serum IgG and previous infection?](#f02) | Dependent |
| [Sensing and inflammation](ATLAS.md#f03) | [If immune cells respond less in critical illness than in health, does the early assay distinguish patients who will develop a new infection after admission?](#f03) | Different questions |
| [Cell traffic](ATLAS.md#f04) | [Can an early local signal explain which cells arrived, or what happened later?](#f04) | Different questions |
| [Presentation](ATLAS.md#f05) | [Can two CMV-specific cellular assays be used interchangeably to anticipate recurrence after transplantation?](#f05) | Different questions |
| [Selection](ATLAS.md#f06) | [Does a reduced response in sampled lymph nodes explain which kidney transplant recipients acquire SARS-CoV-2 or die of COVID-19?](#f06) | Different questions |
| [Complement and clearance](ATLAS.md#f07) | [In sepsis, does a large fraction of dying neutrophils in the lung establish that impaired removal accounts for poorer survival?](#f07) | Different questions |
| [Cellular control](ATLAS.md#f08) | [Does a stronger day-100 T-cell response explain the difference in first-year CMV disease between two prevention strategies after liver transplantation?](#f08) | Different questions |
| [Antibody function](ATLAS.md#f09) | [Among people receiving dialysis, does a faster individual decline in binding antibody explain later recorded infection?](#f09) | Different questions |
| [Memory](ATLAS.md#f10) | [Does broad recognition by memory B cells carry the same prognostic information as breadth of circulating antibodies before a malaria season?](#f10) | Dependent |
| [Regulation and tolerance](ATLAS.md#f11) | [Does a cell pattern linked to less clinical malaria around a smear-positive visit also predict less frequent parasite detection?](#f11) | Different questions |
| [Repair and recovery](ATLAS.md#f12) | [Does an early response of skin blood vessels during shock also measure how well the skin barrier will recover?](#f12) | Different questions |
| [Signal exchange](ATLAS.md#f13) | [Do circulating cytokines and the capacity of blood cells to release cytokines give the same account of postoperative infection?](#f13) | Different questions |
| [Systemic responses](ATLAS.md#f14) | [Does an earlier fall in C-reactive protein identify who recovered?](#f14) | Dependent |

<a id="f01"></a>
## F01 · A useful count can fail as a treatment target

**Does a low CD4 count after viral suppression imply that a treatment which raises the count will avert clinical events?**

The six-month count helped distinguish later outcomes in one cohort. Two randomized trials saw clear increases in CD4 counts with interleukin-2, without a clear reduction in their clinical endpoint.

**HOST** — Among 4,129 people retained on treatment with viral suppression, the median count rose from 80 to 201 on the reported scale. ESPRIT and SILCAAT instead compared assigned treatment groups over years. Mean differences favored added interleukin-2 by 159 and 53 cells/µL.

**PATHOGEN** — Below 200 versus at least 200 at month six, the adjusted hazard ratio for a new AIDS-defining condition was 1.61 (95% CI 1.21–2.15). Of 212 diagnoses, 144 were tuberculosis. The outcome also included cancers.

**Different questions** — ESPRIT and SILCAAT both asked about treatment effects on opportunistic disease or death. Hazard ratios were 0.94 (0.75–1.16) and 0.91 (0.70–1.18). Random assignment addresses the treatment, whereas the cohort comparison addresses prognosis among survivors.

**Other explanations** — Prior illness may lower counts and raise later risk. Exclusion of early losses and 555 subsequent losses could alter the association in either direction. Interleukin-2 can change more than the cell count.

**What survives removal** — Removing either trial leaves the same qualitative result with less precision. Removing the cohort loses the six-month prognosis comparison. Counts alone cannot establish clinical benefit.

**What would change the reading** — Across independent therapies, evidence that changes in the count reliably anticipate effects on a common clinical endpoint would strengthen the case for a surrogate.

**Follow-up** · [CD4 count at viral suppression](FOLLOWUP.md#themba)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [CD4 measurements at treatment start and viral suppression](EVIDENCE.md#themba-count) | THEMBA-LETHU-2004 | [24594114](SOURCES.md#24594114) · Article and tables |
| PATHOGEN | [New AIDS-defining condition after initial viral suppression](EVIDENCE.md#themba-condition) | THEMBA-LETHU-2004 | [24594114](SOURCES.md#24594114) · Article and tables |
| HOST | [Average CD4 count difference in ESPRIT](EVIDENCE.md#esprit-cd4) | ESPRIT | [19828532](SOURCES.md#19828532) · Article and tables |
| PATHOGEN | [Opportunistic disease or death in ESPRIT](EVIDENCE.md#esprit-events) | ESPRIT | [19828532](SOURCES.md#19828532) · Article and tables |
| HOST | [Average CD4 count difference in SILCAAT](EVIDENCE.md#silcaat-cd4) | SILCAAT | [19828532](SOURCES.md#19828532) · Article and tables |
| PATHOGEN | [Opportunistic disease or death in SILCAAT](EVIDENCE.md#silcaat-events) | SILCAAT | [19828532](SOURCES.md#19828532) · Article and tables |

Related question · [Does a higher CD4 count after six months of therapy mean that increasing the count will improve health?](ATLAS.md#cd4-landmark)


<a id="f02"></a>
## F02 · What the mucosal sample adds

**Does mucosal IgA add information about later detection after accounting for serum IgG and previous infection?**

One joint analysis directly tested this in the Swedish screening data. Including mucosal IgA improved fit. Portability and a causal role for IgA remain open.

**HOST** — Of 359 vaccinated workers, 21 tested positive at entry. Among the other 338, 210 had detectable mucosal IgA against the original spike antigen and 57 later tested positive. Prior infection tracked with higher IgA. The parallel serum analysis included 347 initially negative workers.

**PATHOGEN** — Over four weeks, the upper quarter of mucosal IgA had a relative risk of detection of 0.35 (97.5% CI 0.11–0.91) versus the rest. For binding to BA.1, the estimate was 0.63 (0.22–1.49). The intervals alone cannot establish a difference between antigens.

**Dependent** — Both reports draw on the same screening program. Adding IgA lowered the Akaike information criterion from 425 to 420. The relative risk for prior infection moved from 0.52 to 0.71. The authors reported little change for serum IgG.

**Other explanations** — Unrecorded prior exposure could both raise local IgA and reduce later detection through other immune responses. A weak history measure could therefore exaggerate what appears unique to IgA.

**What survives removal** — Without the joint analysis, the separate associations cannot answer the question. The model paragraph leaves its complete-case count unclear. A second paper from this program supplies no independent validation.

**What would change the reading** — An independent cohort showing better predictions after adding IgA to the same prespecified serum and history model would establish greater portability. Causal mediation would remain a separate question.

**Follow-up** · [Mucosal antibody and scheduled tests](FOLLOWUP.md#airway) · [Serum binding and later symptoms](FOLLOWUP.md#serum-screen) · [Mucosal IgA alongside serum IgG](FOLLOWUP.md#joint-screen)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Mucosal antibody after vaccination](EVIDENCE.md#community-iga) | COMMUNITY-2022 | [36103621](SOURCES.md#36103621) · Article and tables |
| PATHOGEN | [Subsequent PCR detection by baseline mucosal IgA](EVIDENCE.md#community-followup) | COMMUNITY-2022 | [36103621](SOURCES.md#36103621) · Article and tables |
| PATHOGEN | [PCR detection by baseline serum IgG](EVIDENCE.md#community-serum) | COMMUNITY-2022 | [36949041](SOURCES.md#36949041) · Article and tables |
| HOST | [Serum IgG at entry after three vaccine doses](EVIDENCE.md#community-igg) | COMMUNITY-2022 | [36949041](SOURCES.md#36949041) · Article and tables |
| PATHOGEN | [Subsequent PCR detection by baseline BA.1-specific mucosal IgA](EVIDENCE.md#community-variant) | COMMUNITY-2022 | [36103621](SOURCES.md#36103621) · Article and tables |
| PATHOGEN | [Subsequent positive test per doubling of IgG](EVIDENCE.md#community-continuous) | COMMUNITY-2022 | [36949041](SOURCES.md#36949041) · Article and tables |
| PATHOGEN | [Symptomatic infection per doubling of serum IgG](EVIDENCE.md#community-symptoms) | COMMUNITY-2022 | [36949041](SOURCES.md#36949041) · Article and tables |
| PATHOGEN | [Adding a mucosal measure to the serum analysis](EVIDENCE.md#community-joint) | COMMUNITY-2022 | [36949041](SOURCES.md#36949041) · Article and tables |

Related question · [What can a local antibody tell us about later detection?](ATLAS.md#surface-antibodies)


<a id="f03"></a>
## F03 · Healthy controls and the clinical comparison

**If immune cells respond less in critical illness than in health, does the early assay distinguish patients who will develop a new infection after admission?**

The health comparison was clear. Neither clinical series established that a single early TNF measurement distinguished later cases. Small event counts leave substantial uncertainty.

**HOST** — On the first morning in intensive care, 73 adults had lower induced TNF, IL-1β and IL-6 responses than 18 matched healthy people. Within intensive care, the distributions overlapped across later outcome groups.

**PATHOGEN** — Ten of 73 developed an infection after 48 hours. In a separate sepsis series, 22 of 83 met a secondary infection definition on days 3–30. Early TNF was available in 72. Medians were 171 pg/mL without later infection and 266 with it (P = .42).

**Different questions** — The control group identifies a change accompanying illness. The clinical comparison asks whether that change separates people already ill. The sepsis series narrows the population and uses a different observation window.

**Other explanations** — In the first study, median stays were 22 days for cases and 3 for others. Early discharge limits opportunities to detect infection. Illness itself can prolong admission, so adjusting for final length of stay could introduce another error.

**What survives removal** — Without the healthy group, both studies still bear on prognosis. Removing either series leaves few events and no reliable estimate of how similar the outcome groups could be.

**What would change the reading** — Consistent separation of later cases at a common starting time, with discharge and death accounted for, would make early TNF more convincing as a prognostic marker.

**Follow-up** · [First morning in intensive care](FOLLOWUP.md#admission-blood) · [Early blood response and secondary infection](FOLLOWUP.md#sepsis-early)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Stimulated production of TNF-α, IL-1β and IL-6](EVIDENCE.md#icu-output) | VAN-VUGHT-ICU | [25895151](SOURCES.md#25895151) · Article and tables |
| PATHOGEN | [Acquisition of an infection during intensive care](EVIDENCE.md#icu-secondary) | VAN-VUGHT-ICU | [25895151](SOURCES.md#25895151) · Article and tables |
| HOST | [TNF-α released by blood cells following a microbial signal](EVIDENCE.md#sepsis-output) | DREWRY-SEPSIS | [27760554](SOURCES.md#27760554) · Article and tables |
| PATHOGEN | [Physician-diagnosed infection requiring a new antibiotic course lasting at least five days](EVIDENCE.md#sepsis-secondary) | DREWRY-SEPSIS | [27760554](SOURCES.md#27760554) · Article and tables |

Related question · [Can an early test of blood cell responsiveness distinguish patients who develop a second infection?](ATLAS.md#blood-responsiveness)


<a id="f04"></a>
## F04 · What reached the tissue?

**Can an early local signal explain which cells arrived, or what happened later?**

A tissue count does not separate direct recruitment from responses relayed by other cells. A separate association with outcome during illness cannot fill in that step.

**HOST** — Eosinophils accumulated after a local exposure. Neutrophils were present early, yet a separate assay did not detect the predicted neutrophil response. The abstract gives no participant count. In another study the early skin contrast was less apparent at the last visit.

**PATHOGEN** — In Oulu, local IL-10 in the first 48 hours of organ failure was higher in people who later died. There were 11 deaths among 44 patients. The number of usable samples per group is unclear.

**Different questions** — One study counted cells in skin. The clinical study compared a different mediator in local fluid during established illness. The timing analysis links that measurement to survival only within Oulu.

**Other explanations** — Severity might influence both the fluid measurement and survival. The tissue sample does not reveal every route by which a cell accumulated.

**What survives removal** — Leaving out the abstract still shows a timing difference in skin. It removes the specific contrast between local accumulation and the isolated response.

**What would change the reading** — A linked human record of cell origin, local abundance and changes over time could distinguish new arrivals from cells already present.

**Follow-up** · [Early local measurement and 30-day survival](FOLLOWUP.md#oulu-local-time)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Cells appearing in skin after local chemokine exposure](EVIDENCE.md#skin-eotaxin) | PMID-12193745 | [12193745](SOURCES.md#12193745) · Abstract and secondary review |
| HOST | [Neutrophil responsiveness in a separate cell test](EVIDENCE.md#skin-eotaxin-receptor) | PMID-12193745 | [12193745](SOURCES.md#12193745) · Abstract and secondary review |
| HOST | [Time course of eosinophil accumulation](EVIDENCE.md#skin-ccl5) | PMID-9300720 | [9300720](SOURCES.md#9300720) · Article results and figures |
| CONTEXT | [IL-10 and IL-6 in skin fluid and serum](EVIDENCE.md#oulu-signals) | OULU-SKIN | [27514616](SOURCES.md#27514616) · Article abstract and dissertation tables |
| PATHOGEN | [Skin fluid IL-10 in people who survived and those who died](EVIDENCE.md#oulu-local-course) | OULU-SKIN | [27514616](SOURCES.md#27514616) · Article abstract and dissertation tables |

Related question · [Does finding a cell in inflamed skin show that it directly sensed the initiating signal?](ATLAS.md#local-signals)


<a id="f05"></a>
## F05 · Thirty-nine comparisons came from fifteen people

**Can two CMV-specific cellular assays be used interchangeably to anticipate recurrence after transplantation?**

The paired tests agreed in about three quarters of samples. The reports do not establish whether their disagreements would change an assessment of later clinical risk.

**HOST** — After ten incomplete pairs were excluded, protein and peptide classifications agreed in 29 of 39 pairs. Sixteen were positive by both formats and 13 negative by both. Each of 15 people contributed one to five paired assessments.

**PATHOGEN** — Ten of the 15 had a reactivation requiring treatment. One had CMV disease. These outcomes can overlap. The reports do not locate every discordant result relative to the person’s episode.

**Different questions** — The parent study counted 40 recurrences among 101 people with an initial episode. Among 76 with a post-treatment sample, responses were higher in those without later recurrence. This is a prognostic comparison from the same study, without a head-to-head test of the two formats.

**Other explanations** — Repeated sampling gives more weight to people with more visits. Excluding incomplete pairs can inflate agreement if hard-to-classify specimens are preferentially lost. Treatment and time since transplantation can change responses between visits.

**What survives removal** — Removing the small substudy leaves no paired format comparison. Removing the parent report leaves agreement and clinical histories, without the post-treatment association.

**What would change the reading** — Clinical interchangeability would require person-level comparison of the formats at a common visit before recurrence, with attention to outcomes after discordant results and uncertainty around a prespecified acceptable difference.

**Follow-up** · [Paired assays in transplant recipients](FOLLOWUP.md#antigen-pairs) · [Response after a first treated episode](FOLLOWUP.md#allo-recurrence)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Agreement of overall protein and peptide response classifications](EVIDENCE.md#cmv-format) | NCT02156479 | [33671952](SOURCES.md#33671952) · Article and tables |
| PATHOGEN | [Episodes requiring treatment and clinical CMV disease in the assay substudy](EVIDENCE.md#cmv-format-course) | NCT02156479 | [33671952](SOURCES.md#33671952) · Article and tables |
| HOST | [Cellular response in those with and without later recurrence](EVIDENCE.md#allo-later-cells) | NCT02156479 | [31879324](SOURCES.md#31879324) · Article and tables |
| PATHOGEN | [Recurrent CMV reactivation after an initial treated episode](EVIDENCE.md#allo-repeat) | NCT02156479 | [31879324](SOURCES.md#31879324) · Article and tables |

Related question · [Did two assays agree on the same sample, and did anyone follow the people after treatment?](ATLAS.md#cmv-assay-pairs)


<a id="f06"></a>
## F06 · A lymph node, a serum sample and two outcomes

**Does a reduced response in sampled lymph nodes explain which kidney transplant recipients acquire SARS-CoV-2 or die of COVID-19?**

The node study identifies a local response difference. A separate registry relates changing serum responses to outcomes. No analysis here follows the sampled nodes through both clinical stages.

**HOST** — Of 13 recipients enrolled, 10 were included. The node comparisons used three and seven recipients at the two visits and 13 healthy comparators. Investigators detected no vaccine-specific germinal center B-cell response in the sampled recipient nodes.

**PATHOGEN** — In Norway, 3,068 of 3,312 vaccinated recipients supplied samples. Among 3,260 who received at least two doses, investigators counted 1,005 breakthrough infections. Detection did not clearly differ across modeled antibody thresholds.

**Different questions** — Among infected recipients, the day-40 COVID-19 death hazard ratio was 1.71 (95% CI 1.14–2.56) comparing models using 5 versus 5,000 BAU/mL as the response criterion. Earlier contrasts were unclear. The definitions overlap and change over time.

**Other explanations** — Lower cell recovery could make local responses harder to detect. Testing policy can change observed infection rates. Restricting mortality analysis to detected cases can select different mixes of frailty and exposure at each response level.

**What survives removal** — Without the registry there is no patient outcome comparison here. Without the node study, serum follow-up alone says little about the site of cell selection.

**What would change the reading** — Linked node and serum observations in the same recipients, followed through a defined testing period and subsequent illness, would directly address the missing connection.

**Follow-up** · [Vaccination and infection in kidney recipients](FOLLOWUP.md#norway) · [Antibody response and the course after diagnosis](FOLLOWUP.md#norway-course)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Vaccine-specific germinal center B cells in node samples](EVIDENCE.md#graft-node) | LEDERER-NODE | [35202565](SOURCES.md#35202565) · Article and tables |
| HOST | [Vaccinated recipients meeting the study definition of response before breakthrough infection](EVIDENCE.md#nkr-antibody) | NORWAY-KTR-COVID | [37362086](SOURCES.md#37362086) · Article and tables |
| PATHOGEN | [Documented SARS-CoV-2 infection after at least two vaccine doses](EVIDENCE.md#nkr-breakthrough) | NORWAY-KTR-COVID | [37362086](SOURCES.md#37362086) · Article and tables |
| PATHOGEN | [COVID-19-related mortality after documented infection by antibody response criterion](EVIDENCE.md#nkr-mortality) | NORWAY-KTR-COVID | [37362086](SOURCES.md#37362086) · Article and tables |

Related question · [Which vaccine response was followed to clinical events, and what did lymph node sampling add?](ATLAS.md#node-immunization)


<a id="f07"></a>
## F07 · Dying cells and their removal

**In sepsis, does a large fraction of dying neutrophils in the lung establish that impaired removal accounts for poorer survival?**

Lung macrophages showed lower uptake in patients with acute respiratory distress syndrome (ARDS). Neither a high fraction of dying cells nor the survival comparison identifies the cause of accumulation.

**HOST** — Of 38 patients, 31 provided lung samples and 22 had sufficient macrophages for an uptake test. Early in ventilation, mean uptake of material from dying neutrophils was 7.6% with ARDS versus 22.7% without (11 per group).

**PATHOGEN** — Among 22 with an assay, 30-day survival was lower in the lower uptake group (log-rank P = .013). The division at 12.7% used the ARDS subgroup mean plus one SD. Everyone already had sepsis.

**Different questions** — The fraction of apoptotic neutrophils averaged 41.3% versus 14.1% in a partly different set of 21. Only 14 had both measures. Their rank correlation was −0.525 (P = .057). A single fraction reflects both new cell death and removal.

**Other explanations** — Severe injury could increase cell death, depress measured uptake and raise mortality. This would strengthen an apparent link even if impaired removal explained little of the survival difference. Cell yield also determined who entered the analysis.

**What survives removal** — All three readings come from one cohort. Restricting attention to paired measures reduces the sample to 14. Removing the cohort loses every direct comparison here.

**What would change the reading** — Independent observations distinguishing new cell death from clearance over time, with survival compared at similar initial severity, could separate the two explanations.

**Follow-up** · [Alveolar uptake and survival during sepsis](FOLLOWUP.md#am-ards)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Macrophages taking up material from dying neutrophils](EVIDENCE.md#am-uptake) | AM-ARDS | [34112730](SOURCES.md#34112730) · Article results and figures |
| CONTEXT | [Apoptotic fraction of airspace neutrophils](EVIDENCE.md#am-apoptosis) | AM-ARDS | [34112730](SOURCES.md#34112730) · Article results and figures |
| PATHOGEN | [All-cause survival](EVIDENCE.md#am-survival) | AM-ARDS | [34112730](SOURCES.md#34112730) · Article results and figures |

Related question · [When dying cells accumulate in lung fluid, is their removal impaired?](ATLAS.md#alveolar-uptake)


<a id="f08"></a>
## F08 · Day 100 divides the clinical question

**Does a stronger day-100 T-cell response explain the difference in first-year CMV disease between two prevention strategies after liver transplantation?**

The randomized comparison supports a difference in disease over a year. The later immune comparison concerns selected recipients and cannot explain events that already occurred.

**HOST** — At day 100, 152 of 205 randomized recipients supplied samples. The preemptive group had higher counts of multifunctional CMV-responsive CD4 and CD8 cells. The CD8 difference persisted at six and twelve months. Later CD4 differences were less clear.

**PATHOGEN** — Nine of 100 participants in the preemptive group and 20 of 105 in the routine prophylaxis group developed CMV disease during the year. The reported difference favoring the preemptive group was 10 percentage points (95% CI 0.5–19.6).

**Different questions** — The substudy excluded three earlier cases and counted 18 later cases. For disease after day 100, the adjusted hazard ratio was 0.18 (0.04–0.82) for a higher versus lower CD4 response. Randomization applied to the strategies alone.

**Other explanations** — The cutoff was selected using outcomes, which can magnify an association. Earlier antigen exposure, early illness and availability for sampling can affect both the day-100 response and later risk.

**What survives removal** — Without the substudy the randomized result stands. Without the parent comparison the substudy still describes immune differences by assignment and an association with later illness. The reports share participants.

**What would change the reading** — A prespecified cutoff tested independently for later disease would address prognosis. Explaining the strategy effect also requires accounting separately for early events and causes of both the marker and later disease.

**Follow-up** · [Day 100 after liver transplantation](FOLLOWUP.md#liver-day100)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Numbers of multifunctional CMV-responsive CD4 and CD8 cells](EVIDENCE.md#capsil-cells) | NCT01552369 | [39099206](SOURCES.md#39099206) · Article and tables |
| HOST | [Association of the day 100 CD4 response with later CMV disease](EVIDENCE.md#capsil-marker) | NCT01552369 | [39099206](SOURCES.md#39099206) · Article and tables |
| PATHOGEN | [CMV disease within one year](EVIDENCE.md#capsil-disease) | NCT01552369 | [32286644](SOURCES.md#32286644) · Article result excerpt |
| PATHOGEN | [Adjudicated CMV disease after day 100](EVIDENCE.md#capsil-late) | NCT01552369 | [39099206](SOURCES.md#39099206) · Article and tables |

Related question · [Which CMV events can a day 100 blood measurement help explain?](ATLAS.md#liver-cmv)


<a id="f09"></a>
## F09 · An earlier level and a rate of decline

**Among people receiving dialysis, does a faster individual decline in binding antibody explain later recorded infection?**

Lower measured levels preceded more diagnoses. The studies describe declining group responses over time, but neither clinical comparison isolates a person’s rate of decline.

**HOST** — Of 4,791 people under surveillance, 2,563 were vaccinated by September 2021. Among responders, the estimated median binding index fell from 91.9 at days 14–30 to 8.4 at months 5–6. The estimated undetectable fraction rose from 6.6% to 20.2%.

**PATHOGEN** — For 56 cases, the last sample preceded diagnosis by a median of 21 days. Relative to an index of at least 23, rate ratios were 11.6 (95% CI 3.4–39.5) below 10 and 6.0 (1.5–23.6) from 10 to below 23. Controls were sampled at each case date.

**Different questions** — In a later period in the same network, 339 of 3,504 people with a December sample had a recorded infection. Below versus at least 23, the adjusted risk ratio was 2.3 (1.9–2.9). Calendar time, groups and risk measures differ. This analysis included unvaccinated people.

**Other explanations** — A weak initial response can yield a low later level even with little decline. Exposure, prior illness and access to testing can also differ between response groups. Missing diagnoses could dilute or amplify the contrast.

**What survives removal** — Each period alone links a low level to diagnoses. Neither provides independent evidence for a decline effect. Removing group averages leaves the pre-event associations intact.

**What would change the reading** — A comparison of individual trajectories among people with similar starting levels and observation times could show whether change adds information beyond a single measurement.

**Follow-up** · [Blood samples before a recorded infection during dialysis care](FOLLOWUP.md#renal-care) · [A fixed December sampling window](FOLLOWUP.md#december)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Binding antibody index after vaccination](EVIDENCE.md#renal-care-binding) | US-RENAL-CARE | [34904856](SOURCES.md#34904856) · Article results |
| PATHOGEN | [Recorded COVID-19 in relation to the last antibody result before diagnosis](EVIDENCE.md#renal-care-matched) | US-RENAL-CARE | [34904856](SOURCES.md#34904856) · Article results |
| PATHOGEN | [Recorded infection after the December observation window](EVIDENCE.md#renal-care-december) | US-RENAL-CARE | [35973733](SOURCES.md#35973733) · Article and tables |
| HOST | [Binding index after a third vaccination](EVIDENCE.md#renal-care-later) | US-RENAL-CARE | [35973733](SOURCES.md#35973733) · Article and tables |

Related question · [What does an antibody result measured before a recorded infection tell us in dialysis care?](ATLAS.md#dialysis-followup)


<a id="f10"></a>
## F10 · Two ways to measure immune memory

**Does broad recognition by memory B cells carry the same prognostic information as breadth of circulating antibodies before a malaria season?**

Both point estimates favored broader recognition. After adjustment for baseline infection the memory cell interval included no association. No head-to-head analysis tested equal prognostic information.

**HOST** — In Junju, 96 children were selected from 316 surveyed. Of 90 with memory cell results, 55 had no detectable response to the panel and 12 recognized at least three antigens. Some antigens were evaluable in only 62 children.

**PATHOGEN** — For the first later clinical episode, recognition of at least three antigens versus none gave a memory cell hazard ratio of 0.24 (95% CI 0.07–0.84) after age adjustment. Adding asymptomatic parasitemia changed it to 0.34 (0.09–1.27).

**Dependent** — For circulating antibody breadth, the corresponding estimate adjusted for both factors was 0.24 (0.07–0.84). The model denominator was unclear. The analyses use the same surveillance and different positivity criteria. They do not test the difference between estimates.

**Other explanations** — Recent exposure can raise both markers and predict future exposure. Baseline parasitemia could also reflect existing immunity. Adjustment can change what the comparison represents, and sparse categories increase uncertainty.

**What survives removal** — Removing the shared cohort leaves no comparison here. Without the baseline infection adjustment, the memory cell result looks more precise and the sensitivity of the conclusion is hidden.

**What would change the reading** — An independent comparison using identical children and follow-up for both measures, with joint estimates and explicit handling of incomplete panels, could test whether either adds information.

**Follow-up** · [Breadth of memory B-cell recognition](FOLLOWUP.md#junju-cells) · [Circulating antibody in the same children](FOLLOWUP.md#junju-serum)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Breadth of the memory B-cell response in an ex vivo assay](EVIDENCE.md#junju-mbc) | JUNJU-2016 | [35355994](SOURCES.md#35355994) · Article and tables |
| PATHOGEN | [First subsequent clinical malaria episode by baseline memory B-cell breadth](EVIDENCE.md#junju-mbc-event) | JUNJU-2016 | [35355994](SOURCES.md#35355994) · Article and tables |
| CONTEXT | [Breadth of circulating antibody by age](EVIDENCE.md#junju-serum) | JUNJU-2016 | [35355994](SOURCES.md#35355994) · Article and tables |
| PATHOGEN | [First subsequent clinical malaria episode by baseline circulating antibody breadth](EVIDENCE.md#junju-ab-event) | JUNJU-2016 | [35355994](SOURCES.md#35355994) · Article and tables |

Related question · [What happens when baseline exposure is included in a study of memory and later illness?](ATLAS.md#malaria-memory-cohort)


<a id="f11"></a>
## F11 · Detection and symptoms have different denominators

**Does a cell pattern linked to less clinical malaria around a smear-positive visit also predict less frequent parasite detection?**

An association with illness appeared among smear-positive visits. Neither marker clearly distinguished visits with and without detection across all routine assessments.

**HOST** — In Uganda, 265 children had a CD4 response assessment. Among 213 with a recent infection, earlier parasite density correlated with the later frequency of all IL-10-positive CD4 cells (rank correlation 0.35). The marker could carry information about earlier exposure.

**PATHOGEN** — Over the next year, adjusted odds ratios for detecting parasites were 0.91 (95% CI 0.66–1.25) for IL-10-only cells and 0.90 (0.66–1.22) for TNF-only cells, per tenfold higher frequency among all CD4 cells.

**Different questions** — Among smear-positive visits, the odds ratios for clinical malaria were 0.66 (0.43–0.99) and 1.64 (1.08–2.49), respectively. Fever could occur from 21 days before to seven days after a visit. Only the detection model included molecular-only positives.

**Other explanations** — Restricting visits by positivity can link prior exposure and immune history even if they were otherwise unrelated. Parasite density was not held constant. Multiple cell comparisons make isolated marginal associations fragile.

**What survives removal** — Without the positive-visit analysis there is no symptom contrast. Without the earlier exposure record, an association shaped by previous infection could be mistaken for an intrinsic response difference.

**What would change the reading** — Repetition with prespecified cell groups and estimates for both detection and symptoms at comparable parasite burdens would help separate exposure history from severity.

**Follow-up** · [A blood response before routine infection surveillance](FOLLOWUP.md#prism-detect) · [Clinical malaria around a later positive smear](FOLLOWUP.md#prism-condition)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Recent parasite density and an IL-10 response](EVIDENCE.md#prism-prior) | PRISM-NAGONGERA-2013 | [29097996](SOURCES.md#29097996) · Article and tables |
| HOST | [Cytokine combinations among responding CD4 T cells](EVIDENCE.md#prism-cd4) | PRISM-NAGONGERA-2013 | [29097996](SOURCES.md#29097996) · Article and tables |
| PATHOGEN | [Later parasite detection with or without symptoms](EVIDENCE.md#prism-any) | PRISM-NAGONGERA-2013 | [29097996](SOURCES.md#29097996) · Article and tables |
| PATHOGEN | [Clinical malaria around smear-positive visits](EVIDENCE.md#prism-symptoms) | PRISM-NAGONGERA-2013 | [29097996](SOURCES.md#29097996) · Article and tables |

Related question · [Did the same CD4 measurement track the chance of detecting malaria parasites and the chance of illness when detected?](ATLAS.md#prism-response)


<a id="f12"></a>
## F12 · Skin blood flow depends on the site and task

**Does an early response of skin blood vessels during shock also measure how well the skin barrier will recover?**

One local flow response tracked survival in a small group with shock. In a separate healing study, higher wound blood flow coexisted with slower barrier recovery.

**HOST** — In 26 people with shock, the median integrated knee response was 3,256 in nonsurvivors and 7,704 in survivors. The forearm comparison in the same patients was inconclusive. Neither comparison directly tested a difference between sites.

**PATHOGEN** — Eight of 37 participants died by day 14. All eight were in the shock subgroup. Both sites therefore share the same eight deaths. The integrated flow measurement describes a physiological response over time, with no estimate of predictive accuracy.

**Different questions** — In Oulu, 35 patients and 15 healthy controls entered a wound study. Mean day-four flow was 110 versus 47 instrument units. Water loss fell by 56 versus 124 g/m² per hour. The smaller fall indicated slower barrier recovery. Mortality was reported separately.

**Other explanations** — Initial severity could depress vascular responsiveness and increase mortality. In the healing study, both early discharge and death could remove people from later assessments. Resting wound flow and a response to a stimulus need not move together.

**What survives removal** — Without the wound study, the shock comparison provides no measure of barrier repair. Without the shock cohort, the healing measurements do not link local responses to individual survival.

**What would change the reading** — Linked observations of vascular response and barrier restoration in the same people and sites, with severity and missed visits accounted for, could test the proposed connection.

**Follow-up** · [Regional blood flow during septic shock](FOLLOWUP.md#perfusion) · [Healing and later availability for testing](FOLLOWUP.md#oulu-groups)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Change in skin perfusion after a vasodilator test by later survival](EVIDENCE.md#perfused-knee) | PMID-28641580 | [28641580](SOURCES.md#28641580) · Article and tables |
| HOST | [Forearm response to the same physiological test](EVIDENCE.md#perfused-arm) | PMID-28641580 | [28641580](SOURCES.md#28641580) · Article and tables |
| PATHOGEN | [Deaths by day 14 after admission](EVIDENCE.md#perfused-course) | PMID-28641580 | [28641580](SOURCES.md#28641580) · Article and tables |
| HOST | [Blood flow at a healing site](EVIDENCE.md#oulu-flow) | OULU-SKIN | [19552820](SOURCES.md#19552820) · Article and tables |
| HOST | [Change in water loss across a healing skin site](EVIDENCE.md#oulu-barrier) | OULU-SKIN | [19552820](SOURCES.md#19552820) · Article and tables |
| PATHOGEN | [Survival and availability for repeat measurements](EVIDENCE.md#oulu-course) | OULU-SKIN | [19552820](SOURCES.md#19552820) · Article and tables |

Related question · [Does a regional blood flow response measured during illness track subsequent survival?](ATLAS.md#sepsis-perfusion)


<a id="f13"></a>
## F13 · Two meanings of a cytokine measurement

**Do circulating cytokines and the capacity of blood cells to release cytokines give the same account of postoperative infection?**

The readings can move in different directions. A difference before bypass also limits how much of the later contrast can be assigned to surgery.

**HOST** — Children who subsequently met the infection definition had lower induced TNF before bypass and on day one. In the day-one assay comparison, mean serum IL-10 was 14.3 versus 6.0 pg/mL in low versus other TNF responders. Those groups were defined by the assay.

**PATHOGEN** — Sixteen of 92 children met the clinical definition by discharge. Their median age was 0.87 months versus 13.5 months in the other children. Median stays were 33 versus 7 days. The paper describes 69 day-one tests but its outcome groups account for 66.

**Different questions** — A pooled analysis of surgical cohorts reports higher day-one plasma IL-6 and TNF and lower day-three induced TNF among cases. It compares outcome groups at different times. The pediatric serum comparison instead groups children by their response in the assay.

**Other explanations** — Younger children may differ in baseline responses and surgical complexity. Longer stays increase opportunities for testing. An infection that began before day three could also change the later response.

**What survives removal** — Excluding the pooled analysis leaves a preoperative difference and a day-one assay comparison. The serum result alone cannot establish which children later became ill.

**What would change the reading** — Paired measurements from the same visits, with complete denominators and dated events after sampling, could distinguish a preexisting difference from a postoperative change.

**Follow-up** · [Blood sampled before bypass](FOLLOWUP.md#bypass) · [Signals measured after surgery](FOLLOWUP.md#paired-pool)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [Whole-blood TNF production before and after bypass](EVIDENCE.md#mott-output) | MOTT-CPB | [21996297](SOURCES.md#21996297) · Article and tables |
| PATHOGEN | [A positive culture with at least five days of antibiotic treatment](EVIDENCE.md#mott-illness) | MOTT-CPB | [21996297](SOURCES.md#21996297) · Article and tables |
| CONTEXT | [Serum IL-10 in groups defined by the stimulated TNF result](EVIDENCE.md#mott-serum) | MOTT-CPB | [21996297](SOURCES.md#21996297) · Article and tables |
| PATHOGEN | [First-day response classification by infection status](EVIDENCE.md#mott-day) | MOTT-CPB | [21996297](SOURCES.md#21996297) · Article and tables |
| HOST | [Plasma cytokines alongside induced cytokine production](EVIDENCE.md#periop-paired) | SURGICAL-POOL-JACOBS | [41718478](SOURCES.md#41718478) · Article results and figures |
| PATHOGEN | [Postoperative infection in relation to circulating and induced signals](EVIDENCE.md#periop-illness) | SURGICAL-POOL-JACOBS | [41718478](SOURCES.md#41718478) · Article results and figures |

Related question · [Can a high circulating signal coexist with low production in a blood test?](ATLAS.md#signals-surgery)


<a id="f14"></a>
## F14 · Three clocks in one trial

**Does an earlier fall in C-reactive protein identify who recovered?**

The trial shows treatment differences in group averages. Those averages cannot identify which participants recovered or had a later event.

**HOST** — The biomarker analysis included 711 participants. Mean C-reactive protein was 46% lower with prednisone across days 3, 5 and 7. Neutrophil counts were higher. The difference in procalcitonin depended on the visit and analysis.

**PATHOGEN** — Median time to clinical stability was 3.0 versus 4.4 days. Among 727 people with longer follow-up, secondary infections were recorded for 62 of 361 versus 35 of 366. The mortality interval allowed differences in both directions.

**Dependent** — These publications describe overlapping groups from STEP. Stability, a circulating protein and an event by day 180 use different denominators and clocks. They cannot count as independent replications.

**Other explanations** — Treatment can change C-reactive protein directly. The event definition combines several sites, recall can be imperfect and the analysis of stability censored deaths.

**What survives removal** — Without the later report the evidence still shows earlier stability and changes in blood. It would say little about what followed recovery.

**What would change the reading** — A participant-level analysis with dated events, competing deaths and losses accounted for could relate early measurements to later outcomes.

**Follow-up** · [An early blood result and later reports in STEP](FOLLOWUP.md#step-time)

| Arm | Observation | Study | Source |
|---|---|---|---|
| HOST | [C-reactive protein and procalcitonin during treatment](EVIDENCE.md#step-proteins) | NCT00973154 | [34031890](SOURCES.md#34031890) · Article and tables |
| HOST | [Absolute circulating neutrophil count](EVIDENCE.md#step-cells) | NCT00973154 | [34031890](SOURCES.md#34031890) · Article and tables |
| PATHOGEN | [Time until vital signs were stable for at least 24 hours](EVIDENCE.md#step-stable) | NCT00973154 | [25608756](SOURCES.md#25608756) · Article and tables |
| PATHOGEN | [Secondary infections across sites](EVIDENCE.md#step-later) | NCT00973154 | [38082273](SOURCES.md#38082273) · Article and tables |
| PATHOGEN | [Time to death from any cause](EVIDENCE.md#step-mortality) | NCT00973154 | [38082273](SOURCES.md#38082273) · Article and tables |

Related question · [Do changes in circulating proteins track early stability and later illness?](ATLAS.md#pneumonia-course)
