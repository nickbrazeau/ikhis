# IKHIS · Dictionary

**Research draft · 2026-12-27 · v0.2.0**

[Overview](README.md) · [Questions](ATLAS.md) · [Evidence](EVIDENCE.md) · [Measurements](MEASURES.md) · [Tissues](TISSUES.md) · [Clinical index](CLINICAL.md) · [Clinical settings](SETTINGS.md) · [Immune disorders](CONDITIONS.md) · [Interventions](INTERVENTIONS.md) · [Follow-up](FOLLOWUP.md) · [Dictionary](DICTIONARY.md) · [Sources](SOURCES.md) · [Coverage](COVERAGE.md) · [Earlier records](INVENTORY.md) · [Six-question pilot](PILOT.md) · [Offline edition](index.html)

Selected human studies. Independent clinical review is pending. This edition is for research and education.

An entry can have a definition before it has a study in this collection. Older record identifiers link to the [inventory review](INVENTORY.md). Use the offline edition to search the source wording and inspect those records.

## How to read the external references

A concept link identifies the intended biological concept. A broader category includes other meanings. An example is one part of a wider term. Related processes and structures provide context. Protein records and the genes that encode them are indexed separately. None of these links asserts that a study measured the whole concept or establishes a clinical effect. A Mondo entry can cover more than one clinical setting. An RxNorm identifier names the ingredient independently of its product or administration schedule.

Mondo labels and identifiers are credited to the Mondo Disease Ontology project (CC BY 4.0). RxNorm data come from the US National Library of Medicine, part of the National Institutes of Health, Department of Health and Human Services. NLM bears no responsibility for IKHIS and does not endorse or recommend it or any other product.

Identifier and label credits · [Cell Ontology](https://obofoundry.org/ontology/cl.html) · [Uberon](https://obofoundry.org/ontology/uberon.html) · [Gene Ontology Consortium](https://geneontology.org/docs/go-citation-policy/) · [UniProt Consortium](https://www.uniprot.org/help/license) · [HGNC](https://www.genenames.org/) · [Mondo Disease Ontology](https://mondo.monarchinitiative.org/pages/download/) · [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/docs/termsofservice.html)

Release or record basis is shown with each link. Gene symbols and identifiers follow the human UniProtKB cross-references. The scope labels and comments are IKHIS interpretations. [Attribution and scope](README.md#reference-vocabularies).

<a id="state.22q"></a>
### 22q11.2 deletion syndrome

*Immune state · Atlas draft* · `state.22q`

A chromosome deletion syndrome with variable developmental and immune findings. Some cohorts use DiGeorge or velocardiofacial syndrome for participants with a confirmed deletion.

**Distinguish** — The deletion does not imply complete absence of functional thymic tissue. A clinical DiGeorge phenotype can also have other causes.

Also indexed under · 22q11.2 microdeletion · 22q11.2DS · DiGeorge syndrome with 22q11.2 deletion · Velocardiofacial syndrome

- Concept · [MONDO:0018923](https://purl.obolibrary.org/obo/MONDO_0018923) · 22q11.2 deletion syndrome (2026-12-01, checked 2026-12-27) · Refers to the deletion syndrome in the named cohorts, not all causes of athymia.

IUIS 2026 · [Chromosomal anomalies](CONDITIONS.md#dx-state.22q)

Clinical settings · [22q11.2 deletion and earlier illness](SETTINGS.md#deletion-22q)

Questions · [Recall in 22q11.2 deletion syndrome](ATLAS.md#deletion-recall)

Evidence · [deletion-history](EVIDENCE.md#deletion-history) · [deletion-response](EVIDENCE.md#deletion-response) · [deletion-repeated](EVIDENCE.md#deletion-repeated) · [deletion-tetanus](EVIDENCE.md#deletion-tetanus) · [deletion-pneumo](EVIDENCE.md#deletion-pneumo) · [deletion-flu](EVIDENCE.md#deletion-flu) · [deletion-memory](EVIDENCE.md#deletion-memory)

<a id="drug.abatacept"></a>
### Abatacept

*Perturbation · Atlas draft* · `drug.abatacept`

A fusion protein that binds CD80 and CD86 and modifies T-cell costimulation.

**Distinguish** — Blocking a costimulatory interaction differs from preventing physical display of a peptide.

Also indexed under · CTLA4-Ig

- Ingredient · [RxNorm:614391](https://rxnav.nlm.nih.gov/REST/rxcui/614391/properties.json) · abatacept (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.abatacept)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials) · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Costimulation and downstream response](ATLAS.md#costimulation) · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation) · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

Evidence · [abatacept-toxoid](EVIDENCE.md#abatacept-toxoid) · [abatacept-threshold](EVIDENCE.md#abatacept-threshold) · [abatacept-admissions](EVIDENCE.md#abatacept-admissions) · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [stage1-progression](EVIDENCE.md#stage1-progression) · [newdiabetes-cpeptide](EVIDENCE.md#newdiabetes-cpeptide) · [newdiabetes-infection](EVIDENCE.md#newdiabetes-infection) · [newdiabetes-influenza](EVIDENCE.md#newdiabetes-influenza) · [newdiabetes-tetanus](EVIDENCE.md#newdiabetes-tetanus) · [ariaa-mri](EVIDENCE.md#ariaa-mri) · [apippra-primary](EVIDENCE.md#apippra-primary) · [apippra-alto](EVIDENCE.md#apippra-alto)

<a id="drug.abrocitinib"></a>
### Abrocitinib

*Perturbation · Atlas draft* · `drug.abrocitinib`

A Janus kinase inhibitor studied in people with atopic dermatitis.

**Distinguish** — Barrier measurements on apparently unaffected skin differ from events recorded as infections in routine care.

- Ingredient · [RxNorm:2591476](https://rxnav.nlm.nih.gov/REST/rxcui/2591476/properties.json) · abrocitinib (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.abrocitinib)

Evidence · [barrier-active](EVIDENCE.md#barrier-active) · [ad-bioday](EVIDENCE.md#ad-bioday)

<a id="read.cd4"></a>
### Absolute CD4 T-cell count

*Host measurement · Atlas draft* · `read.cd4`

Number of CD4-positive T cells in a specified volume of blood.

**Distinguish** — The count does not report antigen recognition, cell function or population diversity.

Also indexed under · CD4 count

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [Recovery by six months](ATLAS.md#cd4-landmark) · [Two sources of blood-forming cells](ATLAS.md#graft-source)

Evidence · [silcaat-cd4](EVIDENCE.md#silcaat-cd4) · [esprit-cd4](EVIDENCE.md#esprit-cd4) · [scid-rebuild](EVIDENCE.md#scid-rebuild) · [il2-proliferation](EVIDENCE.md#il2-proliferation) · [themba-count](EVIDENCE.md#themba-count) · [themba-condition](EVIDENCE.md#themba-condition) · [artcc-gain](EVIDENCE.md#artcc-gain) · [artcc-aids](EVIDENCE.md#artcc-aids) · [artcc-current](EVIDENCE.md#artcc-current) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [graft-early-cells](EVIDENCE.md#graft-early-cells) · [uptake-antibodies](EVIDENCE.md#uptake-antibodies) · [clinic-cd4](EVIDENCE.md#clinic-cd4)

<a id="read.tissue-cell-density"></a>
### Abundance of cells at a tissue site

*Host measurement · Atlas draft* · `read.tissue-cell-density`

A local count, density or proportion of a named cell population in the material examined.

**Distinguish** — Cells per tissue area and a fraction of recovered cells use different denominators. The result can reflect migration, survival or proliferation.

Evidence · [lad2-skin](EVIDENCE.md#lad2-skin) · [skin-eotaxin](EVIDENCE.md#skin-eotaxin) · [skin-ccl5](EVIDENCE.md#skin-ccl5) · [skin-remains](EVIDENCE.md#skin-remains) · [tfr-location](EVIDENCE.md#tfr-location) · [siga-nasal](EVIDENCE.md#siga-nasal) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [mast-inducible](EVIDENCE.md#mast-inducible) · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [bronchial-sub](EVIDENCE.md#bronchial-sub) · [bronchial-symptoms](EVIDENCE.md#bronchial-symptoms) · [epidermal-trial](EVIDENCE.md#epidermal-trial) · [epidermal-stain](EVIDENCE.md#epidermal-stain) · [spleen-switch](EVIDENCE.md#spleen-switch) · [decidua-share](EVIDENCE.md#decidua-share) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [childhood-memory](EVIDENCE.md#childhood-memory) · [childhood-lineage](EVIDENCE.md#childhood-lineage)

<a id="drug.acetaminophen"></a>
### Acetaminophen

*Perturbation · Atlas draft* · `drug.acetaminophen`

A medicine used for fever and pain, studied here during established illness.

**Distinguish** — A comparison of organ outcomes gives no information on acquisition of the infection.

Also indexed under · Paracetamol

- Ingredient · [RxNorm:161](https://rxnav.nlm.nih.gov/REST/rxcui/161/properties.json) · acetaminophen (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Supportive care, activity and environment](INTERVENTIONS.md#tx-drug.acetaminophen)

Clinical settings · [Kidney outcomes during malaria illness](SETTINGS.md#malaria-renal) · [Survival, recovery and organ support after sepsis](SETTINGS.md#sepsis-course)

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

Evidence · [falciparum-creatinine](EVIDENCE.md#falciparum-creatinine) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [knowlesi-creatinine](EVIDENCE.md#knowlesi-creatinine) · [knowlesi-aki](EVIDENCE.md#knowlesi-aki) · [sepsis-oxidation](EVIDENCE.md#sepsis-oxidation) · [sepsis-creatinine](EVIDENCE.md#sepsis-creatinine) · [aster-support](EVIDENCE.md#aster-support)

<a id="fn.differentiate"></a>
### Acquire a specialized cell state

*Function · Atlas draft* · `fn.differentiate`

Undergo changes that support a function such as antibody secretion or providing help to another cell.

**Distinguish** — A marker of differentiation alone is a partial description of what a cell can do.

Broader concept · [F06](ATLAS.md#f06)

- Broader category · [GO:0030154](https://www.ebi.ac.uk/QuickGO/term/GO:0030154) · cell differentiation (2026-07-26, checked 2026-12-27) · The family describes differentiation of immune cells.

Questions · [From effector to memory state](ATLAS.md#effector-memory) · [Expansion and activation in later life](ATLAS.md#older-influenza)

Evidence · [tcell-memory-share](EVIDENCE.md#tcell-memory-share) · [tcell-state](EVIDENCE.md#tcell-state) · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [flu-age-persist](EVIDENCE.md#flu-age-persist) · [pandemic-cells](EVIDENCE.md#pandemic-cells) · [pandemic-illness](EVIDENCE.md#pandemic-illness)

<a id="fn.activate-complement"></a>
### Activate complement in a fluid or on a surface

*Function · Atlas draft* · `fn.activate-complement`

Generate active fragments and complexes through interacting plasma protein pathways.

**Distinguish** — Circulating activation products, capacity remaining in serum and actual removal of material are distinct measurements.

Broader concept · [F07](ATLAS.md#f07)

- Concept · [GO:0006956](https://www.ebi.ac.uk/QuickGO/term/GO:0006956) · complement activation (2026-07-26, checked 2026-12-27)

Questions · [Complement recovery after transplantation](ATLAS.md#c1q-function) · [Complement during dialysis](ATLAS.md#complement-circulation)

Evidence · [dialysis-complex](EVIDENCE.md#dialysis-complex) · [dialysis-capacity](EVIDENCE.md#dialysis-capacity)

<a id="read.fc-response"></a>
### Activation of a neutrophil Fc receptor

*Host measurement · Atlas draft* · `read.fc-response`

An assay readout of the activated state of a receptor that recognizes antibodies on neutrophils.

**Distinguish** — It is distinct from counting neutrophils, measuring movement between blood and tissue, or observing that a cell has ingested material.

Also indexed under · Activated FcγRII · CD32 response

Questions · [Cell responses after injury](ATLAS.md#trauma-response)

Evidence · [injury-receptor](EVIDENCE.md#injury-receptor) · [trauma-response-a](EVIDENCE.md#trauma-response-a) · [trauma-response-b](EVIDENCE.md#trauma-response-b)

<a id="read.joint-count"></a>
### Active joint count

*Host measurement · Atlas draft* · `read.joint-count`

Number of joints meeting the study’s clinical criteria for active inflammation.

**Distinguish** — Joint count is a repeated measure within a person. It differs from a count of people meeting a response criterion.

Questions · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [lilac-joints](EVIDENCE.md#lilac-joints) · [ana-joints](EVIDENCE.md#ana-joints) · [ana-response](EVIDENCE.md#ana-response) · [ambition-swollen](EVIDENCE.md#ambition-swollen) · [arthritis-indices](EVIDENCE.md#arthritis-indices)

<a id="da.active-comparator-contrast"></a>
### Active-comparator contrast

*Design or analysis term · First dictionary* · `da.active-comparator-contrast`

A comparison of one active treatment with another, with no untreated or placebo group. It shows a difference between the two agents, not the effect of either against no treatment.

**Distinguish** — a placebo-controlled comparison; Endpoint measured under prophylaxis

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P02-P1](EVIDENCE.md#p02-p1) · [P02-P3](EVIDENCE.md#p02-p3) · [varsity-early](EVIDENCE.md#varsity-early) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [barrier-active](EVIDENCE.md#barrier-active) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-records](EVIDENCE.md#ad-records) · [zoe-clones](EVIDENCE.md#zoe-clones) · [park-ifd](EVIDENCE.md#park-ifd) · [park-switch](EVIDENCE.md#park-switch) · [varsity-both](EVIDENCE.md#varsity-both) · [seavue-remission](EVIDENCE.md#seavue-remission) · [seavue-scope](EVIDENCE.md#seavue-scope) · [seavue-serious](EVIDENCE.md#seavue-serious) · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [P02-H1](INVENTORY.md#p02-h1), [P02-H2](INVENTORY.md#p02-h2), [P02-H3](INVENTORY.md#p02-h3), [P02-P1](INVENTORY.md#p02-p1), [P02-P2](INVENTORY.md#p02-p2), [P02-P3](INVENTORY.md#p02-p3), [P02-P4](INVENTORY.md#p02-p4), [P02-P5](INVENTORY.md#p02-p5), [P02-P6](INVENTORY.md#p02-p6), [P02-P8](INVENTORY.md#p02-p8), [P02-P9](INVENTORY.md#p02-p9), [P02-P11](INVENTORY.md#p02-p11), [P02-C2](INVENTORY.md#p02-c2), [P03-H9](INVENTORY.md#p03-h9), [P03-P11](INVENTORY.md#p03-p11), [P03-P12](INVENTORY.md#p03-p12), [P04-C3](INVENTORY.md#p04-c3)

<a id="read.adl"></a>
### Activities of daily living

*Host measurement · Atlas draft* · `read.adl`

Basic activities such as dressing and eating. Instrumental activities include tasks such as shopping and managing money.

**Distinguish** — New limitations require a baseline. A person may be able to manage independently yet experience persistent symptoms.

Also indexed under · ADL · IADL · functional independence

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

Evidence · [sepsis-adl](EVIDENCE.md#sepsis-adl) · [sepsis-states](EVIDENCE.md#sepsis-states) · [sepsis-symptoms](EVIDENCE.md#sepsis-symptoms)

<a id="da.actual-duration-of-prophylaxis"></a>
### Actual duration of antiviral prophylaxis

*Design or analysis term · First dictionary* · `da.actual-duration-of-prophylaxis`

The number of days a participant in fact received antiviral prophylaxis during follow-up, as opposed to the duration planned at enrolment.

**Distinguish** — anticipated duration (eligibility and minimization factor); antiviral treatment of an episode

Source wording · ZOE-HSCT: days of prophylaxis in the period starting 1 month after dose 2 \[P04-P6\]

Evidence · [zoe-background](EVIDENCE.md#zoe-background)

Prior inventory · [P04-P6](INVENTORY.md#p04-p6)

<a id="event.meningitis"></a>
### Acute bacterial meningitis

*Organism or syndrome · Atlas draft* · `event.meningitis`

Acute illness involving inflammation of the membranes around the brain and spinal cord, attributed to bacterial infection.

**Distinguish** — Clinical and laboratory eligibility criteria vary. Study reports distinguish death, hearing impairment and other neurologic consequences.

Also indexed under · pyogenic meningitis

Clinical settings · [Neurological outcomes after meningitis](SETTINGS.md#meningitis)

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

Evidence · [meningitis-fluid](EVIDENCE.md#meningitis-fluid) · [meningitis-late](EVIDENCE.md#meningitis-late) · [meningitis-audio](EVIDENCE.md#meningitis-audio) · [meningitis-malawi](EVIDENCE.md#meningitis-malawi) · [meningitis-survivors](EVIDENCE.md#meningitis-survivors)

<a id="event.aki"></a>
### Acute kidney injury

*Organism or syndrome · Atlas draft* · `event.aki`

A rapid deterioration in kidney function recognized using changes in filtration markers or urine output under defined criteria.

**Distinguish** — An admission creatinine value, an acute change from baseline and permanent graft loss are different outcomes.

Also indexed under · AKI

Clinical settings · [Kidney outcomes during malaria illness](SETTINGS.md#malaria-renal)

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

Evidence · [graft-acute](EVIDENCE.md#graft-acute) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [knowlesi-aki](EVIDENCE.md#knowlesi-aki)

<a id="drug.adalimumab"></a>
### Adalimumab

*Perturbation · Atlas draft* · `drug.adalimumab`

A monoclonal antibody directed against tumor necrosis factor. Some studies use this drug as the active comparator.

**Distinguish** — A result against one named agent need not apply to all TNF inhibitors or to comparison with placebo.

Also indexed under · Anti-TNF antibody adalimumab

- Ingredient · [RxNorm:327361](https://rxnav.nlm.nih.gov/REST/rxcui/327361/properties.json) · adalimumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.adalimumab)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy)

Questions · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy)

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P02-P3](EVIDENCE.md#p02-p3) · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [varsity-early](EVIDENCE.md#varsity-early) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [varsity-both](EVIDENCE.md#varsity-both) · [seavue-remission](EVIDENCE.md#seavue-remission) · [seavue-scope](EVIDENCE.md#seavue-scope) · [seavue-serious](EVIDENCE.md#seavue-serious) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

<a id="event.overlap-care"></a>
### Additional treatment for concurrent bowel inflammation

*Clinical event · Atlas draft* · `event.overlap-care`

A decision to treat suspected or confirmed immune-mediated inflammation during an illness also evaluated for infection.

**Distinguish** — Severity and prior treatment can influence this decision. It cannot establish what caused the initial illness.

Evidence · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap)

<a id="pt.booster"></a>
### Additional vaccine dose

*Perturbation · Atlas draft* · `pt.booster`

An extra immunization after an initial vaccine exposure. Its interpretation depends on the timing of the reference sample.

**Distinguish** — A change measured from before the first dose includes the initial response. Starting after that dose asks how much additional change occurred.

Also indexed under · Booster vaccination · Booster dose

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-pt.booster)

Clinical settings · [Solid organ transplantation and respiratory illness](SETTINGS.md#organ)

Questions · [When does the booster comparison start?](ATLAS.md#organ-booster)

Evidence · [sot-tran-response](EVIDENCE.md#sot-tran-response) · [sot-tran-threshold](EVIDENCE.md#sot-tran-threshold) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary) · [sot-boost-later](EVIDENCE.md#sot-boost-later) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness)

<a id="event.adeno"></a>
### Adenovirus infection

*Organism or syndrome · Atlas draft* · `event.adeno`

A clinical diagnosis or a detected adenovirus, depending on the study definition.

**Distinguish** — Detection in a specimen and evidence of invasive organ disease cannot be pooled automatically.

Also indexed under · adenovirus

Evidence · [transfer-response](EVIDENCE.md#transfer-response)

<a id="ev.skin-infection-adjudicated"></a>
### Adjudicated skin infection

*Clinical event · First dictionary* · `ev.skin-infection-adjudicated`

A skin infection outcome built from the skin-related adverse-event terms that medically qualified reviewers selected before unblinding, with herpesviral terms left out.

**Distinguish** — adjudication of individual cases; Organism-confirmed infection; Skin and soft tissue infections (coded high-level term)

Source wording · Adult seven-trial pool: skin-related preferred terms selected before unblinding by medically qualified personnel, herpesviral terms excluded (ESM Table E2) \[P03-P3\]

Broader concept · [Skin infection](#ev.skin-infection)

Questions · [Eczema in children and adolescents](ATLAS.md#child-eczema) · [Carriage and clinical disease](ATLAS.md#skin-carriage) · [Counting skin infection](ATLAS.md#skin-outcomes)

Evidence · [P03-P3](EVIDENCE.md#p03-p3) · [child-skin-infections](EVIDENCE.md#child-skin-infections) · [adol-infections](EVIDENCE.md#adol-infections) · [peds-pooled](EVIDENCE.md#peds-pooled)

Prior inventory · [P03-P3](INVENTORY.md#p03-p3), [P03-P7](INVENTORY.md#p03-p7)

<a id="fn.distinguish-repeated"></a>
### Adjust a response on repeated exposure

*Function · Atlas draft* · `fn.distinguish-repeated`

Change an early cellular or soluble response according to exposure history.

**Distinguish** — An earlier exposure may also have changed adaptive immunity, medication use and the mixture of cells sampled.

Broader concept · [F03](ATLAS.md#f03)

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

Evidence · [urate-history](EVIDENCE.md#urate-history) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [mf-first](EVIDENCE.md#mf-first) · [mf-second](EVIDENCE.md#mf-second)

<a id="read.adjuvant"></a>
### Adjuvant response

*Host measurement · Atlas draft* · `read.adjuvant`

A change measured after immunization with a component intended to modify the response to an antigen.

**Distinguish** — A comparison between formulations cannot assign an effect to a single molecular constituent.

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

Evidence · [adjuvant-signal](EVIDENCE.md#adjuvant-signal) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [bee-primary](EVIDENCE.md#bee-primary) · [dialysis-as04](EVIDENCE.md#dialysis-as04) · [dialysis-as02](EVIDENCE.md#dialysis-as02) · [dialysis-attrition](EVIDENCE.md#dialysis-attrition) · [dialysis-incident](EVIDENCE.md#dialysis-incident) · [mf-first](EVIDENCE.md#mf-first) · [mf-second](EVIDENCE.md#mf-second) · [mf-all](EVIDENCE.md#mf-all)

<a id="event.ent-admission"></a>
### Admission attributed to a bacterial ear, nose or throat infection

*Clinical event · Atlas draft* · `event.ent-admission`

A hospitalization classified as involving an ear, nose or throat infection of bacterial origin in a clinical or administrative study.

**Distinguish** — A coded group can cover several illnesses. A difference in admission rates cannot by itself identify an organism or explain the cause.

Also indexed under · ENT infection admission

Evidence · [snds-other](EVIDENCE.md#snds-other)

<a id="event.admission-any"></a>
### Admission for any reason

*Clinical event · Atlas draft* · `event.admission-any`

Hospital admission regardless of the recorded diagnosis or underlying cause.

**Distinguish** — This count includes care unrelated to infection.

Also indexed under · All-cause hospitalization

Evidence · [measles-admission](EVIDENCE.md#measles-admission)

<a id="event.icu-use"></a>
### Admission to intensive care

*Clinical event · Atlas draft* · `event.icu-use`

Transfer or admission to an intensive care unit during a defined episode of illness.

**Distinguish** — Access, hospital policy and triage influence admission. Read the denominator to see whether it counts patients, episodes or admissions.

Also indexed under · ICU admission

Evidence · [ch-sot-icu](EVIDENCE.md#ch-sot-icu)

<a id="da.adverse-event-listing-threshold"></a>
### Adverse-event listing threshold

*Design or analysis term · First dictionary* · `da.adverse-event-listing-threshold`

The minimum frequency above which a registry or publication table lists an adverse-event term. A term absent from the table may still have occurred below the threshold.

**Distinguish** — zero events

Source wording · ADRN-09 and AD-1307 EXPLORE: non-serious events listed only if they reached a 5% frequency threshold \[P03-P8, P03-P18\] \| BALISTAD: 2% listing threshold, stated in the limits of a HOST record that is not tagged here \[P03-H10\] \| PELISTAD: 0% listing threshold, stated in the same way \[P03-H7\]

Evidence · [P02-P3](EVIDENCE.md#p02-p3) · [P03-P8](EVIDENCE.md#p03-p8) · [lilac-registry](EVIDENCE.md#lilac-registry) · [hae-respiratory](EVIDENCE.md#hae-respiratory) · [hae-rhinitis](EVIDENCE.md#hae-rhinitis) · [petite-eczema](EVIDENCE.md#petite-eczema) · [petite-impetigo](EVIDENCE.md#petite-impetigo) · [petite-nose](EVIDENCE.md#petite-nose) · [peds-terms](EVIDENCE.md#peds-terms) · [explore-terms](EVIDENCE.md#explore-terms) · [ipi-urinary](EVIDENCE.md#ipi-urinary)

Prior inventory · [P02-P3](INVENTORY.md#p02-p3), [P03-P8](INVENTORY.md#p03-p8), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="state.hct"></a>
### After hematopoietic cell transplantation

*Immune state · Atlas draft* · `state.hct`

The period of recovery after an infusion of blood-forming cells. The graft source, conditioning, time and baseline disease all matter.

**Distinguish** — Early marrow recovery and later recovery of antigen-specific immunity use different measures.

Also indexed under · HCT recovery

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic) · [CMV follow-up after donor cell transplantation](SETTINGS.md#hct-cmv) · [Treatment of graft-versus-host disease](SETTINGS.md#gvhd)

Questions · [Two sources of blood-forming cells](ATLAS.md#graft-source) · [Persistence in skin](ATLAS.md#resident-cells) · [Class II function after transplantation](ATLAS.md#class-ii-recovery) · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery) · [Control of acute graft-versus-host disease](ATLAS.md#acute-gvhd) · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd) · [Recovery years after transplantation](ATLAS.md#graft-survivors)

Evidence · [scid-survival](EVIDENCE.md#scid-survival) · [skin-origin](EVIDENCE.md#skin-origin) · [mhc-transplant](EVIDENCE.md#mhc-transplant) · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [mhc-immunity](EVIDENCE.md#mhc-immunity) · [mhc-survivors](EVIDENCE.md#mhc-survivors) · [graft-repertoire](EVIDENCE.md#graft-repertoire) · [graft-late](EVIDENCE.md#graft-late) · [transfer-frequency](EVIDENCE.md#transfer-frequency) · [transfer-response](EVIDENCE.md#transfer-response) · [cmv-clearance-first](EVIDENCE.md#cmv-clearance-first) · [cmv-maintained](EVIDENCE.md#cmv-maintained) · [hct-recall-cells](EVIDENCE.md#hct-recall-cells) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [graft-cmv-events](EVIDENCE.md#graft-cmv-events) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [cmv-format](EVIDENCE.md#cmv-format) · [cmv-format-course](EVIDENCE.md#cmv-format-course) · [allo-first](EVIDENCE.md#allo-first) · [allo-repeat](EVIDENCE.md#allo-repeat) · [allo-disease](EVIDENCE.md#allo-disease) · [allo-later-cells](EVIDENCE.md#allo-later-cells) · [bmt0201-count](EVIDENCE.md#bmt0201-count) · [bmt0201-chronic](EVIDENCE.md#bmt0201-chronic) · [bmt0201-overall](EVIDENCE.md#bmt0201-overall) · [bmt0201-episodes](EVIDENCE.md#bmt0201-episodes) · [bmt0201-first](EVIDENCE.md#bmt0201-first) · [bmt0201-density](EVIDENCE.md#bmt0201-density) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [bmt0201-circles](EVIDENCE.md#bmt0201-circles) · [bmt0201-graft](EVIDENCE.md#bmt0201-graft) · [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [bmt0201-wellbeing](EVIDENCE.md#bmt0201-wellbeing) · [bmt0201-work](EVIDENCE.md#bmt0201-work) · [graft-early-cells](EVIDENCE.md#graft-early-cells) · [graft-early-function](EVIDENCE.md#graft-early-function) · [graft-early-illness](EVIDENCE.md#graft-early-illness) · [reach2-day](EVIDENCE.md#reach2-day) · [reach2-later](EVIDENCE.md#reach2-later) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-visit](EVIDENCE.md#reach3-visit) · [reach3-best](EVIDENCE.md#reach3-best) · [reach3-review](EVIDENCE.md#reach3-review) · [reach3-any](EVIDENCE.md#reach3-any) · [reach3-lee](EVIDENCE.md#reach3-lee) · [reach3-lee-any](EVIDENCE.md#reach3-lee-any) · [reach3-unspecified](EVIDENCE.md#reach3-unspecified) · [reach3-viral](EVIDENCE.md#reach3-viral) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation)

<a id="state.liver-graft"></a>
### After liver transplantation

*Immune state · Atlas draft* · `state.liver-graft`

An acquired clinical setting in which a recipient has received a donor liver and is treated to prevent graft rejection.

**Distinguish** — Donor and recipient immune histories, time since transplant and the strategy used to prevent infection all affect comparisons.

Also indexed under · liver transplant recipient · liver allograft

Clinical settings · [CMV prevention after kidney, liver or lung transplantation](SETTINGS.md#organ-cmv)

Questions · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine)

Evidence · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker) · [capsil-disease](EVIDENCE.md#capsil-disease) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season)

<a id="design.age-series"></a>
### Age series

*Design or analysis term · Atlas draft* · `design.age-series`

Measurements compared across ages, with different participants potentially contributing to each age group.

**Distinguish** — A contrast between ages is a within-person change only for people measured at both ages.

Also indexed under · Developmental series

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

Evidence · [neonatal-plasma](EVIDENCE.md#neonatal-plasma) · [neonatal-display](EVIDENCE.md#neonatal-display) · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division)

<a id="design.agreement"></a>
### Agreement between two tests

*Design or analysis term · Atlas draft* · `design.agreement`

The fraction of paired observations in which two test results are classified the same way. Agreement can occur when both are positive or both are negative.

**Distinguish** — The tests may agree and both be wrong. Repeated pairs from the same participant do not supply independent evidence about clinical accuracy.

Also indexed under · Overall concordance · Paired agreement

Questions · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs)

Evidence · [cmv-format](EVIDENCE.md#cmv-format) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement)

<a id="drug.alemtuzumab"></a>
### Alemtuzumab

*Perturbation · Atlas draft* · `drug.alemtuzumab`

An antibody targeting CD52 that can deplete circulating lymphocytes. Studies have also sampled cells remaining in tissues.

**Distinguish** — Effects differ by disease, concomitant treatment and compartment. Findings in lymphoma do not automatically transfer to other uses.

- Ingredient · [RxNorm:117055](https://rxnav.nlm.nih.gov/REST/rxcui/117055/properties.json) · alemtuzumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.alemtuzumab)

Clinical settings · [Immune intervention during cancer care](SETTINGS.md#malignancy)

Questions · [Persistence in skin](ATLAS.md#resident-cells)

Evidence · [skin-remains](EVIDENCE.md#skin-remains) · [skin-series-infection](EVIDENCE.md#skin-series-infection)

<a id="read.ige-inhibition"></a>
### Allergen binding inhibition

*Host measurement · Atlas draft* · `read.ige-inhibition`

Extent to which a sample inhibits an interaction involving allergen and IgE under a study test.

**Distinguish** — Inhibitory activity can change independently of the measured amount of a particular antibody class. Clinical symptoms are assessed separately.

Evidence · [grass-inhibition](EVIDENCE.md#grass-inhibition)

<a id="state.asthma"></a>
### Allergic asthma

*Immune state · Atlas draft* · `state.asthma`

A form of variable airway disease associated with sensitization to allergens.

**Distinguish** — Allergic sensitization, symptoms, lung function and exacerbations have distinct definitions. A respiratory infection may occur without an exacerbation.

- Concept · [MONDO:0004784](https://purl.obolibrary.org/obo/MONDO_0004784) · allergic asthma (2026-12-01, checked 2026-12-27)

Clinical settings · [Chronic airway disease and respiratory episodes](SETTINGS.md#airway-history)

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing) · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation) · [Allergy, airflow and recorded illness](ATLAS.md#rhinitis-outcomes)

Evidence · [prose-surface](EVIDENCE.md#prose-surface) · [prose-flares](EVIDENCE.md#prose-flares) · [prose-illness](EVIDENCE.md#prose-illness) · [asthma-households](EVIDENCE.md#asthma-households) · [asthma-lower](EVIDENCE.md#asthma-lower) · [gap-onset](EVIDENCE.md#gap-onset) · [gap-symptom](EVIDENCE.md#gap-symptom)

<a id="read.allergic-diagnosis"></a>
### Allergic disease on follow-up

*Host measurement · Atlas draft* · `read.allergic-diagnosis`

A diagnosis or combined measure of allergic disease assessed after assignment to a study intervention.

**Distinguish** — An outcome for one food, a positive allergy test and development of asthma need separate definitions.

Evidence · [leap-other](EVIDENCE.md#leap-other) · [gap-onset](EVIDENCE.md#gap-onset) · [gap-symptom](EVIDENCE.md#gap-symptom)

<a id="state.rhinitis"></a>
### Allergic rhinitis

*Immune state · Atlas draft* · `state.rhinitis`

Symptoms of nasal inflammation associated with exposure to allergens such as grass pollen.

**Distinguish** — A positive allergy test, a provoked symptom score and naturally occurring symptoms are separate endpoints.

Also indexed under · hay fever

- Concept · [MONDO:0011786](https://purl.obolibrary.org/obo/MONDO_0011786) · allergic rhinitis (2026-12-01, checked 2026-12-27)

Clinical settings · [Allergen exposure, avoidance and immunotherapy](SETTINGS.md#allergy)

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing) · [Allergic responses across tissues](ATLAS.md#grass-pollen) · [Allergy, airflow and recorded illness](ATLAS.md#rhinitis-outcomes)

Evidence · [grass-nose](EVIDENCE.md#grass-nose) · [grass-other](EVIDENCE.md#grass-other) · [grass-inhibition](EVIDENCE.md#grass-inhibition) · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-return](EVIDENCE.md#mast-return) · [gap-markers](EVIDENCE.md#gap-markers) · [gap-onset](EVIDENCE.md#gap-onset) · [gap-symptom](EVIDENCE.md#gap-symptom) · [gap-nose](EVIDENCE.md#gap-nose) · [gap-uri](EVIDENCE.md#gap-uri) · [grass-pediatric](EVIDENCE.md#grass-pediatric) · [mite-illness](EVIDENCE.md#mite-illness)

<a id="cell.alveolar"></a>
### Alveolar macrophage

*Cell or cell state · Atlas draft* · `cell.alveolar`

A macrophage occupying the air-facing alveolar compartment of the lung.

**Distinguish** — A blood monocyte differentiated outside the body is a different preparation.

Also indexed under · Pulmonary alveolar macrophage

- Concept · [CL:0000583](https://purl.obolibrary.org/obo/CL_0000583) · alveolar macrophage (2026-12-22, checked 2026-12-27)

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites)

<a id="site.alveoli"></a>
### Alveolar space

*Tissue or compartment · Atlas draft* · `site.alveoli`

Airspace at the gas-exchange surface of the lung, containing resident macrophages.

**Distinguish** — Cells recovered from this compartment need not resemble those in the airway wall or blood.

Also indexed under · Pulmonary alveolus

- Broader category · [UBERON:0002299](https://purl.obolibrary.org/obo/UBERON_0002299) · alveolus of lung (2026-11-05, checked 2026-12-27) · The atlas specifies the airspace within the alveolus.

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites)

<a id="read.acr"></a>
### American College of Rheumatology response

*Host measurement · Atlas draft* · `read.acr`

A rheumatoid arthritis trial outcome based on percentage improvement in tender and swollen joint counts and several additional domains. The number in ACR20, ACR50 or ACR70 specifies the required degree of improvement.

**Distinguish** — Improvement relative to baseline can occur with continuing active disease. Remission asks how much activity remains.

Also indexed under · ACR20 · ACR50 · ACR70 · ACR response

Questions · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [ana-response](EVIDENCE.md#ana-response) · [ambition-response](EVIDENCE.md#ambition-response)

<a id="drug.anakinra"></a>
### Anakinra

*Perturbation · Atlas draft* · `drug.anakinra`

A therapeutic form of the interleukin-1 receptor antagonist.

**Distinguish** — It is distinct from an antibody that binds a specific interleukin-1 ligand.

- Ingredient · [RxNorm:72435](https://rxnav.nlm.nih.gov/REST/rxcui/72435/properties.json) · anakinra (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.anakinra)

Clinical settings · [VEXAS and concurrent marrow disease](SETTINGS.md#vexas) · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis)

Evidence · [vexas-crp-il1](EVIDENCE.md#vexas-crp-il1) · [vexas-continuing](EVIDENCE.md#vexas-continuing) · [vexas-anakinra](EVIDENCE.md#vexas-anakinra) · [ana-joints](EVIDENCE.md#ana-joints) · [ana-esr](EVIDENCE.md#ana-esr) · [ana-response](EVIDENCE.md#ana-response) · [ana-infections](EVIDENCE.md#ana-infections) · [ana-severe](EVIDENCE.md#ana-severe) · [ana-safety](EVIDENCE.md#ana-safety) · [ana-rate](EVIDENCE.md#ana-rate) · [ana-background](EVIDENCE.md#ana-background)

<a id="design.analysis-set"></a>
### Analysis population

*Design or analysis term · Atlas draft* · `design.analysis-set`

The people included in a particular estimate after applying study-specific entry, follow-up or measurement rules.

**Distinguish** — People assigned treatment, people observed for safety and people providing paired specimens can form three overlapping populations of different sizes.

Also indexed under · Analysis set · Evaluable population · Analysis denominator

Questions · [Counting vaccine responders](ATLAS.md#zoster-responders) · [Who counts as a case?](ATLAS.md#zoster-populations) · [When does the booster comparison start?](ATLAS.md#organ-booster)

Evidence · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-review](EVIDENCE.md#zoe-review) · [zoe-donor](EVIDENCE.md#zoe-donor) · [zoe-fifty](EVIDENCE.md#zoe-fifty) · [zoe-seventy](EVIDENCE.md#zoe-seventy) · [flu27-groups](EVIDENCE.md#flu27-groups) · [som-source-collection](EVIDENCE.md#som-source-collection) · [costop-small](EVIDENCE.md#costop-small) · [marrow-anc](EVIDENCE.md#marrow-anc) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [hfgp-rounds](EVIDENCE.md#hfgp-rounds) · [gap-symptom](EVIDENCE.md#gap-symptom) · [grass-pediatric](EVIDENCE.md#grass-pediatric) · [oulu-course](EVIDENCE.md#oulu-course) · [oulu-stain](EVIDENCE.md#oulu-stain) · [oulu-biopsy-followup](EVIDENCE.md#oulu-biopsy-followup) · [injury-late](EVIDENCE.md#injury-late) · [cmv-format](EVIDENCE.md#cmv-format) · [allo-first](EVIDENCE.md#allo-first) · [allo-disease](EVIDENCE.md#allo-disease) · [sot-tran-response](EVIDENCE.md#sot-tran-response) · [sot-tran-threshold](EVIDENCE.md#sot-tran-threshold)

<a id="read.boost"></a>
### Anamnestic response

*Host measurement · Atlas draft* · `read.boost`

A renewed response following prior immune priming, defined by the study’s marker, timing and threshold.

**Distinguish** — Crossing a threshold after a booster does not show the response was present before exposure.

Also indexed under · booster response · recall response

Evidence · [alaska-35-boost](EVIDENCE.md#alaska-35-boost) · [alaska-41](EVIDENCE.md#alaska-41) · [alaska-41-boost](EVIDENCE.md#alaska-41-boost) · [menc-child](EVIDENCE.md#menc-child) · [menc-adolescent](EVIDENCE.md#menc-adolescent) · [trialnet-recall](EVIDENCE.md#trialnet-recall) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [newdiabetes-tetanus](EVIDENCE.md#newdiabetes-tetanus)

<a id="pt.anti-tnf-therapy"></a>
### Anti-TNF therapy

*Perturbation · First dictionary* · `pt.anti-tnf-therapy`

A drug that blocks tumour necrosis factor, such as adalimumab or infliximab.

**Distinguish** — Vedolizumab (anti-α4β7 integrin)

Also indexed under · TNF inhibitors

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-pt.anti-tnf-therapy)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy) · [Cancer therapy and treatment of inflammatory complications](SETTINGS.md#checkpoint) · [Testing before immunomodulatory therapy](SETTINGS.md#screening)

Questions · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing) · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P02-P1](EVIDENCE.md#p02-p1) · [P02-P3](EVIDENCE.md#p02-p3) · [uc-detection](EVIDENCE.md#uc-detection) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [abatacept-admissions](EVIDENCE.md#abatacept-admissions) · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort) · [tb-era](EVIDENCE.md#tb-era) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [varsity-early](EVIDENCE.md#varsity-early) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [bowel-weighting](EVIDENCE.md#bowel-weighting) · [bowel-coded](EVIDENCE.md#bowel-coded) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [swibreg-crp](EVIDENCE.md#swibreg-crp) · [swibreg-first](EVIDENCE.md#swibreg-first) · [swibreg-late](EVIDENCE.md#swibreg-late) · [varsity-both](EVIDENCE.md#varsity-both) · [seavue-remission](EVIDENCE.md#seavue-remission) · [seavue-scope](EVIDENCE.md#seavue-scope) · [seavue-serious](EVIDENCE.md#seavue-serious) · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf) · [pawar-serious](EVIDENCE.md#pawar-serious) · [pawar-bacterial](EVIDENCE.md#pawar-bacterial) · [psa-vaccine](EVIDENCE.md#psa-vaccine) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

Prior inventory · [C3-O4](INVENTORY.md#c3-o4), [P02-H1](INVENTORY.md#p02-h1), [P02-H2](INVENTORY.md#p02-h2), [P02-H3](INVENTORY.md#p02-h3), [P02-H6](INVENTORY.md#p02-h6), [P02-H7](INVENTORY.md#p02-h7), [P02-P1](INVENTORY.md#p02-p1), [P02-P2](INVENTORY.md#p02-p2), [P02-P3](INVENTORY.md#p02-p3), [P02-P4](INVENTORY.md#p02-p4), [P02-P5](INVENTORY.md#p02-p5), [P02-P6](INVENTORY.md#p02-p6), [P02-P8](INVENTORY.md#p02-p8), [P02-P9](INVENTORY.md#p02-p9), [P02-P11](INVENTORY.md#p02-p11), [P02-C2](INVENTORY.md#p02-c2)

<a id="ev.antibiotic-use"></a>
### Antibiotic use

*Clinical event · First dictionary* · `ev.antibiotic-use`

Days or courses of antibiotic treatment, counted as an indirect measure of infection.

**Distinguish** — Any infection; Organism-confirmed infection

Questions · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes)

Evidence · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [marrow-antibiotics](EVIDENCE.md#marrow-antibiotics) · [lenograstim-illness](EVIDENCE.md#lenograstim-illness) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-courses](EVIDENCE.md#tac-courses) · [tac-use](EVIDENCE.md#tac-use)

Prior inventory · [P01-P1](INVENTORY.md#p01-p1), [P01-P2](INVENTORY.md#p01-p2), [P03-P10](INVENTORY.md#p03-p10), [P05-P3](INVENTORY.md#p05-p3)

<a id="mol.antibody"></a>
### Antibody

*Molecule or complex · Atlas draft* · `mol.antibody`

An immunoglobulin that recognizes an antigen. Antibody in a person may originate from their own cells, maternal transfer or a supplied product.

**Distinguish** — Amount, binding specificity and functional activity answer different questions.

Also indexed under · Immunoglobulin · Antibodies

- Concept · [GO:0019814](https://www.ebi.ac.uk/QuickGO/term/GO:0019814) · immunoglobulin complex (2026-07-26, checked 2026-12-27)

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [P04-H6](EVIDENCE.md#p04-h6) · [node-affinity](EVIDENCE.md#node-affinity) · [cvid-serology](EVIDENCE.md#cvid-serology) · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [ms-polysaccharide](EVIDENCE.md#ms-polysaccharide) · [rsv-neutralization](EVIDENCE.md#rsv-neutralization) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [pneumo-binding](EVIDENCE.md#pneumo-binding) · [junju-serum](EVIDENCE.md#junju-serum) · [junju-ab-event](EVIDENCE.md#junju-ab-event) · [sps-recall](EVIDENCE.md#sps-recall) · [sps-course](EVIDENCE.md#sps-course) · [petite-tetanus](EVIDENCE.md#petite-tetanus)

<a id="hm.antibody-threshold-attainment"></a>
### Antibody at or above a set threshold

*Host measurement · First dictionary* · `hm.antibody-threshold-attainment`

Antigen-specific antibody at or above a fixed concentration or titre at one visit, by a binding or a functional assay, as in seropositivity or a level that a source calls protective. A serological status, not observed protection.

**Distinguish** — Humoral vaccine response (fold rise); clinical protection against infection

Also indexed under · "Globally protected", "global responder"

Source wording · REIMS-PID-PCV13: "globally protected": five or more tested serotypes at IgG of 1 µg/mL or more, or at a titre at or above the quantification limit \[P05-H4\] \| NCT01981616 healthy-volunteer vaccine trial: seroconversion: serum hepatitis B surface antibody (anti-HBs) ≥10 IU/L \[P02-H5\]

Questions · [The order of vaccination, testing and illness](ATLAS.md#thymic-booster) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [Recall in 22q11.2 deletion syndrome](ATLAS.md#deletion-recall)

Evidence · [gut-injected](EVIDENCE.md#gut-injected) · [nkr-antibody](EVIDENCE.md#nkr-antibody) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [nz-response](EVIDENCE.md#nz-response) · [imperial-response](EVIDENCE.md#imperial-response) · [thymic-humoral](EVIDENCE.md#thymic-humoral) · [deletion-tetanus](EVIDENCE.md#deletion-tetanus) · [deletion-pneumo](EVIDENCE.md#deletion-pneumo) · [sot-tran-threshold](EVIDENCE.md#sot-tran-threshold) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [recovac-positive](EVIDENCE.md#recovac-positive)

Prior inventory · [P02-H5](INVENTORY.md#p02-h5), [P04-H9](INVENTORY.md#p04-h9), [P05-H2](INVENTORY.md#p05-h2), [P05-H4](INVENTORY.md#p05-h4), [P05-H5](INVENTORY.md#p05-h5)

<a id="read.avidity"></a>
### Antibody avidity index

*Host measurement · Atlas draft* · `read.avidity`

A measure of the collective binding strength of a population of antibodies in a particular test.

**Distinguish** — Avidity differs from the concentration of antibodies and the affinity of a single binding site.

Also indexed under · avidity

Questions · [Memory B cells and antibody maturation](ATLAS.md#cd19-selection) · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

Evidence · [menc-child](EVIDENCE.md#menc-child) · [menc-recall](EVIDENCE.md#menc-recall) · [cd19-avidity](EVIDENCE.md#cd19-avidity)

<a id="read.binding-index"></a>
### Antibody binding index

*Host measurement · Atlas draft* · `read.binding-index`

A number on a laboratory assay scale that describes antibody binding relative to a reference. Some tests stop reporting exact values above a limit.

**Distinguish** — A binding index differs from a concentration, a neutralization result or a guaranteed level of clinical protection. Indices from different assays need not be comparable.

Also indexed under · Anti-spike IgG index · RBD antibody index · Semiquantitative antibody index

Questions · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup)

Evidence · [renal-care-binding](EVIDENCE.md#renal-care-binding) · [renal-care-matched](EVIDENCE.md#renal-care-matched) · [renal-care-later](EVIDENCE.md#renal-care-later) · [renal-care-december](EVIDENCE.md#renal-care-december) · [dci-binding](EVIDENCE.md#dci-binding) · [dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [dci-severe](EVIDENCE.md#dci-severe)

<a id="mol.fc"></a>
### Antibody Fc region

*Molecule or complex · Atlas draft* · `mol.fc`

A portion of an antibody that can interact with receptors on cells and other components of immunity.

**Distinguish** — Recognition of a target by the variable region and recruitment through the Fc region are distinct.

Also indexed under · Fc

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

Evidence · [adcc-older](EVIDENCE.md#adcc-older) · [adcc-age](EVIDENCE.md#adcc-age) · [adcc-household-test](EVIDENCE.md#adcc-household-test) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity) · [sa-fc-disease](EVIDENCE.md#sa-fc-disease)

<a id="read.mucosal-antibody"></a>
### Antibody in a surface secretion

*Host measurement · Atlas draft* · `read.mucosal-antibody`

An antibody level in a sample such as saliva, nasal fluid or milk. Measurements can be absolute or expressed relative to another component of the sample.

**Distinguish** — The sampled fluid, collection method and dilution affect comparison with another site or a serum measurement.

Evidence · [saliva-iga](EVIDENCE.md#saliva-iga) · [community-iga](EVIDENCE.md#community-iga) · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [influenza-surface](EVIDENCE.md#influenza-surface) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection)

<a id="read.vaccine-antibody"></a>
### Antibody response to a vaccine probe

*Host measurement · Atlas draft* · `read.vaccine-antibody`

The change in a specified antibody measurement after immunization, interpreted against the baseline or a study criterion.

**Distinguish** — Check the antigen, sample timing and rule. A minimum fold rise and a fixed antibody concentration can classify the same participant differently.

Also indexed under · Specific vaccine antibody response

Questions · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [ms-polysaccharide](EVIDENCE.md#ms-polysaccharide) · [switch-test](EVIDENCE.md#switch-test) · [pneumo-binding](EVIDENCE.md#pneumo-binding) · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [ra-new](EVIDENCE.md#ra-new) · [rheum-challenge](EVIDENCE.md#rheum-challenge) · [siga-response](EVIDENCE.md#siga-response) · [siga-igg2](EVIDENCE.md#siga-igg2) · [myeloma-cohort-response](EVIDENCE.md#myeloma-cohort-response) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [newdiabetes-tetanus](EVIDENCE.md#newdiabetes-tetanus) · [subclass-late](EVIDENCE.md#subclass-late) · [subclass-early](EVIDENCE.md#subclass-early) · [uptake-antibodies](EVIDENCE.md#uptake-antibodies) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [visara-ppv](EVIDENCE.md#visara-ppv) · [visara-tt](EVIDENCE.md#visara-tt) · [psa-vaccine](EVIDENCE.md#psa-vaccine) · [balance-pcv](EVIDENCE.md#balance-pcv) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-tt](EVIDENCE.md#beyond-tt) · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv)

<a id="read.secretion-igg"></a>
### Antibody secretion in a cell assay

*Host measurement · Atlas draft* · `read.secretion-igg`

Amount of immunoglobulin released by a cell preparation during observation.

**Distinguish** — A change in total secreted antibody can reflect cell number, survival or secretion per cell. It is distinct from antigen binding.

Evidence · [tfr-igg](EVIDENCE.md#tfr-igg)

<a id="read.hbc"></a>
### Antibody to hepatitis B core antigen

*Host measurement · Atlas draft* · `read.hbc`

A marker of exposure to hepatitis B virus. Studies may require a single positive result or persistent positivity.

**Distinguish** — An isolated positive result does not identify a symptomatic episode or establish chronic infection.

Also indexed under · anti-HBc · HBcAb

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades)

Evidence · [alaska-core](EVIDENCE.md#alaska-core) · [alaska-disease](EVIDENCE.md#alaska-disease) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events)

<a id="read.hbs"></a>
### Antibody to hepatitis B surface antigen

*Host measurement · Atlas draft* · `read.hbs`

A serum measurement often used to describe response to hepatitis B vaccination. Some studies apply a threshold of 10 mIU/mL.

**Distinguish** — A later value below a cutoff cannot by itself establish absence of immune memory or incident infection.

Also indexed under · anti-HBs · HBsAb

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades) · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv) · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

Evidence · [alaska-35](EVIDENCE.md#alaska-35) · [alaska-35-boost](EVIDENCE.md#alaska-35-boost) · [alaska-41](EVIDENCE.md#alaska-41) · [alaska-41-boost](EVIDENCE.md#alaska-41-boost) · [alaska-core](EVIDENCE.md#alaska-core) · [alaska-disease](EVIDENCE.md#alaska-disease) · [bee-primary](EVIDENCE.md#bee-primary) · [bee-late](EVIDENCE.md#bee-late) · [bee-registry](EVIDENCE.md#bee-registry) · [mil-hbv-response](EVIDENCE.md#mil-hbv-response) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events) · [mil-hbv-chronic](EVIDENCE.md#mil-hbv-chronic) · [mil-hbv-overall](EVIDENCE.md#mil-hbv-overall) · [dialysis-passive](EVIDENCE.md#dialysis-passive) · [dialysis-hbv](EVIDENCE.md#dialysis-hbv) · [dialysis-as04](EVIDENCE.md#dialysis-as04) · [dialysis-as02](EVIDENCE.md#dialysis-as02) · [dialysis-attrition](EVIDENCE.md#dialysis-attrition) · [dialysis-incident](EVIDENCE.md#dialysis-incident)

<a id="read.adcc"></a>
### Antibody-dependent cellular cytotoxicity readout

*Host measurement · Atlas draft* · `read.adcc`

A family of tests spanning receptor engagement, effector activation and killing of antibody-coated target cells.

**Distinguish** — Assays at different steps of the process should remain labeled separately.

Also indexed under · ADCC assay

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

Evidence · [adcc-older](EVIDENCE.md#adcc-older) · [adcc-age](EVIDENCE.md#adcc-age) · [adcc-household-test](EVIDENCE.md#adcc-household-test) · [adcc-household-symptoms](EVIDENCE.md#adcc-household-symptoms) · [adcc-children](EVIDENCE.md#adcc-children)

<a id="read.elispot"></a>
### Antibody-secreting cell ELISpot

*Host measurement · Atlas draft* · `read.elispot`

A test counting spots formed by cells that secrete a detectable antibody under the assay conditions.

**Distinguish** — It measures cells responding in a sample. It differs from a serum concentration or a cytokine ELISpot.

Also indexed under · B-cell ELISpot · Memory B-cell assay

Questions · [Persistence in blood](ATLAS.md#b-cell-memory)

Evidence · [cvid-memory](EVIDENCE.md#cvid-memory) · [marrow-antigen](EVIDENCE.md#marrow-antigen) · [marrow-repeat](EVIDENCE.md#marrow-repeat) · [deletion-memory](EVIDENCE.md#deletion-memory)

<a id="read.secreting"></a>
### Antibody-secreting cell measurement

*Host measurement · Atlas draft* · `read.secreting`

A count or frequency of cells releasing a specified antibody in a defined sample.

**Distinguish** — The number detected can change with sample yield. Measuring secretion after stimulating memory cells addresses a different question.

Also indexed under · ASC · antibody-secreting cells

Questions · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

Evidence · [marrow-influenza](EVIDENCE.md#marrow-influenza) · [marrow-clones](EVIDENCE.md#marrow-clones) · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [junju-mbc](EVIDENCE.md#junju-mbc) · [hct-recall-cells](EVIDENCE.md#hct-recall-cells) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b)

<a id="pt.antifungal-prophylaxis"></a>
### Antifungal prophylaxis

*Perturbation · First dictionary* · `pt.antifungal-prophylaxis`

An antifungal drug given to people without fungal disease in order to prevent it. Acts on the fungus, not on the host.

**Distinguish** — empirical antifungal treatment

Broader concept · [Antimicrobial chemoprophylaxis](#pt.antimicrobial-chemoprophylaxis)

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-pt.antifungal-prophylaxis)

Clinical settings · [Early preventive care after transplantation](SETTINGS.md#hct-prevent)

Questions · [Infection during marrow recovery](ATLAS.md#post-graft-infection)

Evidence · [park-ifd](EVIDENCE.md#park-ifd) · [park-switch](EVIDENCE.md#park-switch) · [park-survival](EVIDENCE.md#park-survival)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2)

<a id="read.recognition"></a>
### Antigen recognition by T cells

*Host measurement · Atlas draft* · `read.recognition`

A response of T cells to a defined antigen, peptide or presenting cell under the conditions of the study.

**Distinguish** — The response depends on the stimulus and presenting cells. It does not identify where or when the T cells first acquired their specificity.

Evidence · [melanoma-recall](EVIDENCE.md#melanoma-recall) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [xla-response](EVIDENCE.md#xla-response) · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [pandemic-cells](EVIDENCE.md#pandemic-cells)

<a id="hm.antigen-specific-cd4-t-cell-frequency"></a>
### Antigen-specific CD4 T-cell frequency

*Host measurement · First dictionary* · `hm.antigen-specific-cd4-t-cell-frequency`

The number of CD4 T cells that express activation markers after stimulation with a given antigen in culture, per set number of CD4 T cells.

**Distinguish** — Blood leukocyte subset counts; Interferon gamma ELISPOT count; Lymphocyte proliferation stimulation index

Also indexed under · CD4\[2+\] T cells; cell-mediated vaccine response

Source wording · ZOE-HSCT: "CD4\[2+\]": gE-specific CD4 T cells expressing at least 2 of 4 activation markers per 10^6 CD4 T cells \[P04-H2\]

Broader concept · [Antigen-specific T-cell response ex vivo](#hm.antigen-specific-t-cell-response)

Evidence · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [transplant-early](EVIDENCE.md#transplant-early) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells)

Prior inventory · [P04-C2](INVENTORY.md#p04-c2), [P04-H2](INVENTORY.md#p04-h2), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4), [P04-H10](INVENTORY.md#p04-h10)

<a id="read.germinal-response"></a>
### Antigen-specific germinal center response

*Host measurement · Atlas draft* · `read.germinal-response`

Recovery, abundance or frequency of responding cells in a sampled lymphoid germinal center or its corresponding cell population.

**Distinguish** — Detection in one sampled node does not imply involvement of every node. A later blood measurement uses another population.

Evidence · [mrna-node](EVIDENCE.md#mrna-node) · [graft-node](EVIDENCE.md#graft-node) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines)

<a id="hm.antigen-specific-tcr-clonotypes"></a>
### Antigen-specific T-cell receptor clonotypes

*Host measurement · First dictionary* · `hm.antigen-specific-tcr-clonotypes`

The distinct T-cell receptor sequences found among T cells that respond to an antigen, each of which can be traced to naive or memory cells sampled before vaccination.

**Distinguish** — Antigen-specific CD4 T-cell frequency

Broader concept · [Antigen-specific T-cell response ex vivo](#hm.antigen-specific-t-cell-response)

Evidence · [zoe-clones](EVIDENCE.md#zoe-clones)

Prior inventory · [P04-C3](INVENTORY.md#p04-c3)

<a id="hm.antigen-specific-t-cell-response"></a>
### Antigen-specific T-cell response ex vivo

*Host measurement · First dictionary* · `hm.antigen-specific-t-cell-response`

Any measure of the T cells that respond when a person's blood cells are stimulated in culture with a given antigen.

**Distinguish** — Blood leukocyte subset counts; T-cell activation marker expression

Evidence · [cvid-tcells](EVIDENCE.md#cvid-tcells) · [xla-response](EVIDENCE.md#xla-response) · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory)

Prior inventory · [P05-H3](INVENTORY.md#p05-h3)

<a id="pt.antimicrobial-chemoprophylaxis"></a>
### Antimicrobial chemoprophylaxis

*Perturbation · First dictionary* · `pt.antimicrobial-chemoprophylaxis`

A medicine that acts on an organism, given at set intervals to people without the disease to prevent an infection or its progression to disease. Not an intervention on the host immune system.

**Distinguish** — an intervention on the host immune system; treatment of an episode

Also indexed under · Chemoprophylaxis (WHO)

Source wording · WHO malaria terminology: "Administration of a medicine, at predefined intervals, to prevent either the development of an infection or progression of an infection to manifest disease" \[page 10\]

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-pt.antimicrobial-chemoprophylaxis)

Clinical settings · [Children returning home after severe illness](SETTINGS.md#postdischarge)

Evidence · [pdmc-hgb](EVIDENCE.md#pdmc-hgb) · [pdmc-status](EVIDENCE.md#pdmc-status) · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [pdmc-malawi](EVIDENCE.md#pdmc-malawi) · [subclass-igg](EVIDENCE.md#subclass-igg) · [subclass-crossover](EVIDENCE.md#subclass-crossover) · [subclass-severe](EVIDENCE.md#subclass-severe)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P3](INVENTORY.md#p05-p3), [P05-P5](INVENTORY.md#p05-p5)

<a id="pt.antiviral-prophylaxis"></a>
### Antiviral prophylaxis

*Perturbation · First dictionary* · `pt.antiviral-prophylaxis`

An antiviral drug given to people without active disease to prevent reactivation of a herpesvirus.

**Distinguish** — antiviral treatment of an episode

Broader concept · [Antimicrobial chemoprophylaxis](#pt.antimicrobial-chemoprophylaxis)

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-pt.antiviral-prophylaxis)

Clinical settings · [CMV prevention after kidney, liver or lung transplantation](SETTINGS.md#organ-cmv)

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

Evidence · [P04-H6](EVIDENCE.md#p04-h6) · [cmv-disease](EVIDENCE.md#cmv-disease) · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [cmv-kidney-monitor](EVIDENCE.md#cmv-kidney-monitor) · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker) · [capsil-disease](EVIDENCE.md#capsil-disease) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-donor](EVIDENCE.md#zoe-donor) · [lung-assay-visits](EVIDENCE.md#lung-assay-visits) · [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) · [lung-strategy](EVIDENCE.md#lung-strategy) · [lung-five-month](EVIDENCE.md#lung-five-month) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement) · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test)

Prior inventory · [P04-P5](INVENTORY.md#p04-p5), [P04-P6](INVENTORY.md#p04-p6), [P04-P9](INVENTORY.md#p04-p9), [P04-P11](INVENTORY.md#p04-p11), [P04-H6](INVENTORY.md#p04-h6)

<a id="ev.infection-any"></a>
### Any infection

*Clinical event · First dictionary* · `ev.infection-any`

Any clinical infection counted by a study without restriction as to site, organism or severity.

**Distinguish** — Serious, severe or major infection; Organism detection without clinical criteria

Evidence · [P05-P9](EVIDENCE.md#p05-p9) · [graft-infection](EVIDENCE.md#graft-infection) · [whim-episodes](EVIDENCE.md#whim-episodes) · [whim-score](EVIDENCE.md#whim-score) · [child-all-infections](EVIDENCE.md#child-all-infections) · [fmf-infections](EVIDENCE.md#fmf-infections) · [mkd-infections](EVIDENCE.md#mkd-infections) · [traps-infections](EVIDENCE.md#traps-infections) · [informs-all](EVIDENCE.md#informs-all) · [informs-steroids](EVIDENCE.md#informs-steroids) · [fingolimod-synthesis](EVIDENCE.md#fingolimod-synthesis) · [neonate-thymus-illness](EVIDENCE.md#neonate-thymus-illness) · [hlh-timing](EVIDENCE.md#hlh-timing) · [eliana-early](EVIDENCE.md#eliana-early) · [cart-infections-early](EVIDENCE.md#cart-infections-early) · [siga-registry](EVIDENCE.md#siga-registry) · [xla-followup](EVIDENCE.md#xla-followup) · [measles-later](EVIDENCE.md#measles-later) · [measles-berlin](EVIDENCE.md#measles-berlin) · [activate-first](EVIDENCE.md#activate-first) · [activate-return](EVIDENCE.md#activate-return) · [ipex-infections](EVIDENCE.md#ipex-infections) · [pal-fever](EVIDENCE.md#pal-fever) · [step-later](EVIDENCE.md#step-later) · [thymus-illness](EVIDENCE.md#thymus-illness) · [subclass-crossover](EVIDENCE.md#subclass-crossover) · [cord-infection](EVIDENCE.md#cord-infection) · [ad-records](EVIDENCE.md#ad-records) · [cll-before-after](EVIDENCE.md#cll-before-after) · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion) · [lenograstim-illness](EVIDENCE.md#lenograstim-illness) · [injury-late](EVIDENCE.md#injury-late) · [bmt0201-episodes](EVIDENCE.md#bmt0201-episodes) · [bmt0201-first](EVIDENCE.md#bmt0201-first) · [bmt0201-density](EVIDENCE.md#bmt0201-density) · [graft-early-illness](EVIDENCE.md#graft-early-illness) · [liver-plasma-followup](EVIDENCE.md#liver-plasma-followup) · [good-selection](EVIDENCE.md#good-selection) · [transform-all](EVIDENCE.md#transform-all)

Prior inventory · [P01-P2](INVENTORY.md#p01-p2), [P01-C3](INVENTORY.md#p01-c3), [P03-P12](INVENTORY.md#p03-p12), [P05-P2](INVENTORY.md#p05-p2), [P05-P9](INVENTORY.md#p05-p9), [P05-P11](INVENTORY.md#p05-p11), [P05-P12](INVENTORY.md#p05-p12)

<a id="state.apeced"></a>
### APECED

*Immune state · Atlas draft* · `state.apeced`

A disorder of immune tolerance also called autoimmune polyendocrine syndrome type 1. Endocrine and other manifestations can accumulate over many years.

**Distinguish** — A clinical syndrome, an AIRE genotype and an autoantibody finding answer different questions.

Also indexed under · APS-1 · APS-I · autoimmune polyendocrinopathy-candidiasis-ectodermal dystrophy

- Concept · [MONDO:0009411](https://purl.obolibrary.org/obo/MONDO_0009411) · autoimmune polyendocrine syndrome type 1 (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Immune dysregulation](CONDITIONS.md#dx-state.apeced)

Clinical settings · [IPEX and APECED](SETTINGS.md#tolerance-disorders)

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

Evidence · [aire-regulators](EVIDENCE.md#aire-regulators) · [apeced-activity](EVIDENCE.md#apeced-activity) · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [apeced-cmc](EVIDENCE.md#apeced-cmc)

<a id="og.aspergillus"></a>
### Aspergillus

*Organism or syndrome · First dictionary* · `og.aspergillus`

A genus of moulds; the commonest cause of invasive mould disease in people with lowered immunity.

**Distinguish** — Candida

Prior inventory · [P04-P8](INVENTORY.md#p04-p8)

<a id="pt.aspirin"></a>
### Aspirin

*Perturbation · First dictionary* · `pt.aspirin`

A non-steroidal anti-inflammatory drug that inhibits cyclooxygenase enzymes and so lowers the synthesis of prostaglandins and thromboxane.

- Ingredient · [RxNorm:1191](https://rxnav.nlm.nih.gov/REST/rxcui/1191/properties.json) · aspirin (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Supportive care, activity and environment](INTERVENTIONS.md#tx-pt.aspirin)

Evidence · [skin-time-course](EVIDENCE.md#skin-time-course) · [skin-volume](EVIDENCE.md#skin-volume)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1)

<a id="state.asplenia"></a>
### Asplenia and splenic dysfunction

*Immune state · Atlas draft* · `state.asplenia`

Absence of a spleen or impaired splenic function. Reduced function can occur even when the organ is present and enlarged.

**Distinguish** — Surgical removal, functional impairment and loss of a particular filtration measurement describe different populations.

Also indexed under · hyposplenism · functional asplenia · splenectomy

Clinical settings · [Congenital absence of the spleen](SETTINGS.md#congenital-asplenia) · [Absent or impaired splenic function](SETTINGS.md#splenic)

Questions · [Splenic filtration](ATLAS.md#splenic-filter) · [Antibody responses with an absent spleen](ATLAS.md#splenic-origins)

Evidence · [asplenia-sepsis](EVIDENCE.md#asplenia-sepsis) · [asplenia-children](EVIDENCE.md#asplenia-children) · [pneumo-binding](EVIDENCE.md#pneumo-binding) · [pneumo-functional](EVIDENCE.md#pneumo-functional) · [spleen-hib-all](EVIDENCE.md#spleen-hib-all) · [spleen-hib-birth](EVIDENCE.md#spleen-hib-birth) · [spleen-hib-surgery](EVIDENCE.md#spleen-hib-surgery) · [spleen-hib-infant](EVIDENCE.md#spleen-hib-infant) · [spleen-ica-history](EVIDENCE.md#spleen-ica-history)

<a id="da.assigned-cell-type"></a>
### Assigned cell type (by expression)

*Design or analysis term · First dictionary* · `da.assigned-cell-type`

A cell-type label given to a cell by computation, from how its gene expression matches a reference profile.

**Distinguish** — a population sorted or gated by surface markers

Also indexed under · Cell type (assigned)

Source wording · KANG2018-SLE-PBMC-IFNB: the reference cell type with which a cell's marker-gene counts correlate most strongly \[H1-O3\]

Evidence · [tonsil-border](EVIDENCE.md#tonsil-border) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O3](INVENTORY.md#h1-o3), [H1-O4](INVENTORY.md#h1-o4)

<a id="ev.asymptomatic-parasitaemia"></a>
### Asymptomatic parasitaemia

*Clinical event · First dictionary* · `ev.asymptomatic-parasitaemia`

Asexual malaria parasites present in blood in a person without symptoms of illness.

**Distinguish** — Episode as unit of count; Clinical malaria (fever plus parasitaemia); Submicroscopic malaria infection

Also indexed under · Asymptomatic parasitaemia; submicroscopic infection (WHO)

Source wording · WHO malaria terminology: "The presence of asexual parasites in the blood without symptoms of illness" \[page 18\]

Broader concept · [Organism detection without clinical criteria](#ev.organism-detection)

<a id="ev.asymptomatic-tb-disease"></a>
### Asymptomatic tuberculosis disease

*Clinical event · First dictionary* · `ev.asymptomatic-tb-disease`

Tuberculosis disease in a person who did not report symptoms when screened.

**Distinguish** — Tuberculosis infection without disease

Also indexed under · Asymptomatic (two senses)

Source wording · WHO web page on asymptomatic TB (Global tuberculosis report 2024): "asymptomatic TB": TB disease in a person who did not report symptoms during screening \[C3-O2, limits\] \| IDSA-2026-IMMUNOMODULATORS: uses "asymptomatic" in another sense, for infection without disease \[mycobacterial manuscript, page 9; C3-O1\]

Broader concept · [Tuberculosis disease](#ev.tb-disease)

Prior inventory · [C3-O2](INVENTORY.md#c3-o2)

<a id="is.atopic-dermatitis"></a>
### Atopic dermatitis

*Immune state · First dictionary* · `is.atopic-dermatitis`

Chronic, relapsing inflammatory skin disease with itch, a weakened skin barrier and type 2 inflammation.

**Distinguish** — Filaggrin null variant carriage

Also indexed under · Atopic eczema

- Concept · [MONDO:0004980](https://purl.obolibrary.org/obo/MONDO_0004980) · atopic eczema (2026-12-01, checked 2026-12-27)

Clinical settings · [Systemic treatment for atopic dermatitis](SETTINGS.md#eczema-systemic) · [Topical care in eczema and vitiligo](SETTINGS.md#topical) · [Atopic dermatitis and inherited barrier variation](SETTINGS.md#eczema-history)

Evidence · [P03-H1](EVIDENCE.md#p03-h1) · [P03-P3](EVIDENCE.md#p03-p3) · [P03-P8](EVIDENCE.md#p03-p8) · [dermatitis-burden](EVIDENCE.md#dermatitis-burden) · [dermatitis-carriage](EVIDENCE.md#dermatitis-carriage) · [child-all-infections](EVIDENCE.md#child-all-infections) · [child-skin-infections](EVIDENCE.md#child-skin-infections) · [leap-other](EVIDENCE.md#leap-other) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis) · [neonatal-stimulus](EVIDENCE.md#neonatal-stimulus) · [epidermal-trial](EVIDENCE.md#epidermal-trial) · [epidermal-stain](EVIDENCE.md#epidermal-stain) · [petite-coexposure](EVIDENCE.md#petite-coexposure) · [petite-tetanus](EVIDENCE.md#petite-tetanus) · [petite-eczema](EVIDENCE.md#petite-eczema) · [petite-impetigo](EVIDENCE.md#petite-impetigo) · [petite-nose](EVIDENCE.md#petite-nose) · [peds-easi](EVIDENCE.md#peds-easi) · [adol-easi](EVIDENCE.md#adol-easi) · [adol-ige](EVIDENCE.md#adol-ige) · [adol-infections](EVIDENCE.md#adol-infections) · [peds-pooled](EVIDENCE.md#peds-pooled) · [peds-terms](EVIDENCE.md#peds-terms) · [peli-basal](EVIDENCE.md#peli-basal) · [peli-structure](EVIDENCE.md#peli-structure) · [peli-challenge](EVIDENCE.md#peli-challenge) · [peli-events](EVIDENCE.md#peli-events) · [bali-basal](EVIDENCE.md#bali-basal) · [bali-challenge](EVIDENCE.md#bali-challenge) · [adrn-intact](EVIDENCE.md#adrn-intact) · [adrn-curve](EVIDENCE.md#adrn-curve) · [explore-easi](EVIDENCE.md#explore-easi) · [explore-rna](EVIDENCE.md#explore-rna) · [explore-surface](EVIDENCE.md#explore-surface) · [explore-terms](EVIDENCE.md#explore-terms) · [bali-china](EVIDENCE.md#bali-china) · [barrier-active](EVIDENCE.md#barrier-active) · [barrier-granada](EVIDENCE.md#barrier-granada) · [ad-pool-overall](EVIDENCE.md#ad-pool-overall) · [ad-pool-coded](EVIDENCE.md#ad-pool-coded) · [ad-pool-severe](EVIDENCE.md#ad-pool-severe) · [ad-pool-herpes](EVIDENCE.md#ad-pool-herpes) · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [ad-pool-other](EVIDENCE.md#ad-pool-other) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [ad-flg-history](EVIDENCE.md#ad-flg-history) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-records](EVIDENCE.md#ad-records) · [ad-meta-mono](EVIDENCE.md#ad-meta-mono) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight) · [flg-cohesion](EVIDENCE.md#flg-cohesion) · [flg-return](EVIDENCE.md#flg-return) · [tralo-tewl](EVIDENCE.md#tralo-tewl) · [tralo-transcript](EVIDENCE.md#tralo-transcript) · [tralo-skin](EVIDENCE.md#tralo-skin) · [tralo-eczema](EVIDENCE.md#tralo-eczema) · [tralo-tetanus](EVIDENCE.md#tralo-tetanus) · [tralo-mening](EVIDENCE.md#tralo-mening) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary) · [tralo-urti](EVIDENCE.md#tralo-urti)

Prior inventory · [P03-H1](INVENTORY.md#p03-h1), [P03-H2](INVENTORY.md#p03-h2), [P03-H3](INVENTORY.md#p03-h3), [P03-H4](INVENTORY.md#p03-h4), [P03-H5](INVENTORY.md#p03-h5), [P03-H6](INVENTORY.md#p03-h6), [P03-H7](INVENTORY.md#p03-h7), [P03-H8](INVENTORY.md#p03-h8), [P03-H9](INVENTORY.md#p03-h9), [P03-H10](INVENTORY.md#p03-h10), [P03-H11](INVENTORY.md#p03-h11), [P03-P1](INVENTORY.md#p03-p1), [P03-P2](INVENTORY.md#p03-p2), [P03-P3](INVENTORY.md#p03-p3), [P03-P4](INVENTORY.md#p03-p4), [P03-P5](INVENTORY.md#p03-p5), [P03-P6](INVENTORY.md#p03-p6), [P03-P7](INVENTORY.md#p03-p7), [P03-P8](INVENTORY.md#p03-p8), [P03-P9](INVENTORY.md#p03-p9), [P03-P10](INVENTORY.md#p03-p10), [P03-P11](INVENTORY.md#p03-p11), [P03-P12](INVENTORY.md#p03-p12), [P03-P13](INVENTORY.md#p03-p13), [P03-P14](INVENTORY.md#p03-p14), [P03-P15](INVENTORY.md#p03-p15), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="read.hearing"></a>
### Auditory function assessment

*Host measurement · Atlas draft* · `read.hearing`

A behavioral or physiological assessment of hearing, including measurement of auditory brainstem responses.

**Distinguish** — The unit can be an ear or a child. Impairment early in illness may change during follow-up.

Also indexed under · ABR · audiometry

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

Evidence · [meningitis-late](EVIDENCE.md#meningitis-late) · [meningitis-audio](EVIDENCE.md#meningitis-audio) · [meningitis-malawi](EVIDENCE.md#meningitis-malawi) · [meningitis-survivors](EVIDENCE.md#meningitis-survivors)

<a id="mol.autoantibody"></a>
### Autoantibody

*Molecule or complex · Atlas draft* · `mol.autoantibody`

An antibody recognizing a component of the person’s own body. Some can modify biological activity, while others are mainly useful as markers.

**Distinguish** — Presence alone does not demonstrate functional inhibition, the timing of disease or tissue injury.

Also indexed under · autoantibodies

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance) · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

Evidence · [apeced-activity](EVIDENCE.md#apeced-activity) · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [ariaa-mri](EVIDENCE.md#ariaa-mri) · [apippra-primary](EVIDENCE.md#apippra-primary) · [apippra-alto](EVIDENCE.md#apippra-alto)

<a id="mol.aire"></a>
### Autoimmune regulator

*Molecule or complex · Atlas draft* · `mol.aire`

AIRE helps thymic epithelial cells express proteins usually associated with other organs. This contributes to the selection of developing T cells.

**Distinguish** — Detecting a genetic change and documenting the immune process responsible for one manifestation of disease are distinct tasks.

Also indexed under · AIRE

- Encoding gene · [HGNC:360](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:360) · AIRE (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:O43918
- Human protein · [UniProtKB:O43918](https://www.uniprot.org/uniprotkb/O43918/entry) · Autoimmune regulator (Reviewed human record, checked 2026-12-27) · paired with HGNC:360

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

Evidence · [aire-regulators](EVIDENCE.md#aire-regulators) · [apeced-cmc](EVIDENCE.md#apeced-cmc) · [thymus-epithelium](EVIDENCE.md#thymus-epithelium)

<a id="pt.autograft"></a>
### Autologous hematopoietic cell transplantation

*Perturbation · Atlas draft* · `pt.autograft`

Return of a person’s own blood-forming cells after intensive treatment. Used in studies of immune recovery in cancer and autoimmunity.

**Distinguish** — The conditioning regimen, prior treatment and persistence of existing lymphocytes all influence recovery.

Also indexed under · autologous stem cell transplant · aHSCT · ASCT

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.autograft)

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic)

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

Evidence · [adult-rte](EVIDENCE.md#adult-rte) · [adult-fever](EVIDENCE.md#adult-fever) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [adult-overlap](EVIDENCE.md#adult-overlap)

<a id="design.sample-provision"></a>
### Availability of follow-up specimens

*Design or analysis term · Atlas draft* · `design.sample-provision`

The fraction of people or visits contributing a specimen suitable for the reported comparison.

**Distinguish** — A person who no longer provides a specimen cannot be counted as having a negative test. Illness and recovery may both affect availability.

Evidence · [promise-samples](EVIDENCE.md#promise-samples) · [dci-binding](EVIDENCE.md#dci-binding) · [imperial-repeats](EVIDENCE.md#imperial-repeats)

<a id="drug.azacitidine"></a>
### Azacitidine

*Perturbation · Atlas draft* · `drug.azacitidine`

A nucleoside analog used in some myeloid disorders. In VEXAS reports, blood counts and inflammatory activity are assessed separately.

**Distinguish** — Receipt of this treatment can reflect a coexisting marrow disorder. People starting different therapies may differ before the first measurement.

- Ingredient · [RxNorm:1251](https://rxnav.nlm.nih.gov/REST/rxcui/1251/properties.json) · azacitidine (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.azacitidine)

Clinical settings · [VEXAS and concurrent marrow disease](SETTINGS.md#vexas)

Evidence · [vexas-hematology](EVIDENCE.md#vexas-hematology) · [vexas-azacitidine](EVIDENCE.md#vexas-azacitidine)

<a id="cell.b"></a>
### B cell

*Cell or cell state · Atlas draft* · `cell.b`

A lymphocyte bearing a receptor for antigen. Responding B cells can enter several states including antibody secretion and memory.

**Distinguish** — Total B-cell count, antigen binding and antibody secretion require different readouts.

Also indexed under · B lymphocyte

- Concept · [CL:0000236](https://purl.obolibrary.org/obo/CL_0000236) · B cell (2026-12-22, checked 2026-12-27)

Questions · [Organization of a follicle](ATLAS.md#follicular-contact) · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence) · [Lymphocyte responses in Fanconi anemia](ATLAS.md#marrow-proliferation) · [Antibody responses during therapy](ATLAS.md#treatment-antibodies) · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart) · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [A cell count, a first response and recall](ATLAS.md#transplant-probes) · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

Evidence · [gut-display](EVIDENCE.md#gut-display) · [gut-machinery](EVIDENCE.md#gut-machinery) · [node-binding](EVIDENCE.md#node-binding) · [node-overlap](EVIDENCE.md#node-overlap) · [node-persistence](EVIDENCE.md#node-persistence) · [node-affinity](EVIDENCE.md#node-affinity) · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [ms-polysaccharide](EVIDENCE.md#ms-polysaccharide) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [node-b-yield](EVIDENCE.md#node-b-yield) · [node-all-lineages](EVIDENCE.md#node-all-lineages) · [tfr-igg](EVIDENCE.md#tfr-igg) · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [node-evolution](EVIDENCE.md#node-evolution) · [mrna-node](EVIDENCE.md#mrna-node) · [graft-node](EVIDENCE.md#graft-node) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [eliana-aplasia](EVIDENCE.md#eliana-aplasia) · [cart-b-loss](EVIDENCE.md#cart-b-loss) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-saliva](EVIDENCE.md#cart-saliva) · [cart-infections-early](EVIDENCE.md#cart-infections-early) · [cart-infections-late](EVIDENCE.md#cart-infections-late) · [cart-residual](EVIDENCE.md#cart-residual) · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [ra-new](EVIDENCE.md#ra-new) · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [trialnet-recall](EVIDENCE.md#trialnet-recall) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division) · [bowel-b-cells](EVIDENCE.md#bowel-b-cells) · [node-superficial](EVIDENCE.md#node-superficial) · [node-cvid-structure](EVIDENCE.md#node-cvid-structure) · [tonsil-b-one](EVIDENCE.md#tonsil-b-one) · [tonsil-area-one](EVIDENCE.md#tonsil-area-one) · [tonsil-b-two](EVIDENCE.md#tonsil-b-two) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [fa-bcell](EVIDENCE.md#fa-bcell) · [cd19-memory](EVIDENCE.md#cd19-memory) · [was-chimerism](EVIDENCE.md#was-chimerism) · [amc-b](EVIDENCE.md#amc-b)

<a id="state.ball"></a>
### B-cell acute lymphoblastic leukemia

*Immune state · Atlas draft* · `state.ball`

A malignancy of immature B-lineage cells. Treatment studies often enroll people whose leukemia has returned or persisted despite prior therapy.

**Distinguish** — Detectable leukemia, circulation of normal B cells and residual antibody production can each change at a different time.

Also indexed under · B-ALL · B cell acute lymphoblastic leukaemia

- Concept · [MONDO:0004947](https://purl.obolibrary.org/obo/MONDO_0004947) · B-cell acute lymphoblastic leukemia (2026-12-01, checked 2026-12-27)

Clinical settings · [CD19-directed cellular therapy](SETTINGS.md#cart)

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

Evidence · [eliana-response](EVIDENCE.md#eliana-response) · [eliana-aplasia](EVIDENCE.md#eliana-aplasia) · [eliana-relapse](EVIDENCE.md#eliana-relapse) · [eliana-early](EVIDENCE.md#eliana-early) · [eliana-late](EVIDENCE.md#eliana-late) · [cart-b-loss](EVIDENCE.md#cart-b-loss) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-saliva](EVIDENCE.md#cart-saliva) · [cart-infections-early](EVIDENCE.md#cart-infections-early) · [cart-infections-late](EVIDENCE.md#cart-infections-late)

<a id="read.aplasia"></a>
### B-cell aplasia

*Host measurement · Atlas draft* · `read.aplasia`

Failure to detect a circulating B-cell population using specified markers. It can persist after treatment that targets B cells.

**Distinguish** — Some antibody-secreting cells in tissue may persist, and replacement therapy can change serum antibody levels.

Also indexed under · BCA

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

Evidence · [eliana-aplasia](EVIDENCE.md#eliana-aplasia) · [cart-b-loss](EVIDENCE.md#cart-b-loss) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-saliva](EVIDENCE.md#cart-saliva) · [cart-infections-early](EVIDENCE.md#cart-infections-early) · [cart-infections-late](EVIDENCE.md#cart-infections-late) · [cart-residual](EVIDENCE.md#cart-residual)

<a id="ev.bacterial-infection"></a>
### Bacterial infection

*Clinical event · First dictionary* · `ev.bacterial-infection`

An infection that the source classes as bacterial. The basis may be clinical judgement and does not require that an organism was identified.

**Distinguish** — Organism-confirmed infection; Non-bacterial infection

Also indexed under · Bacterial and non-bacterial infection (CLL trial)

Source wording · CLL-IVIG-1988: "bacterial infections", not defined in the abstract \[P05-P7\]

Broader concept · [Any infection](#ev.infection-any)

Evidence · [P05-P7](EVIDENCE.md#p05-p7) · [props-later](EVIDENCE.md#props-later) · [capita-pneumonia](EVIDENCE.md#capita-pneumonia) · [capita-invasive](EVIDENCE.md#capita-invasive) · [c5-us-history](EVIDENCE.md#c5-us-history) · [c5-global](EVIDENCE.md#c5-global) · [xla-periods](EVIDENCE.md#xla-periods) · [hct-ipd](EVIDENCE.md#hct-ipd) · [neutrophil-acute-turnover](EVIDENCE.md#neutrophil-acute-turnover) · [french-adults](EVIDENCE.md#french-adults) · [spleen-ica-history](EVIDENCE.md#spleen-ica-history) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [pawar-bacterial](EVIDENCE.md#pawar-bacterial)

Prior inventory · [P01-P10](INVENTORY.md#p01-p10), [P05-P7](INVENTORY.md#p05-p7)

<a id="og.bacteroides-fragilis"></a>
### Bacteroides fragilis

*Organism or syndrome · First dictionary* · `og.bacteroides-fragilis`

An anaerobic Gram-negative bacterium of the gut.

Prior inventory · [H2-O1](INVENTORY.md#h2-o1)

<a id="drug.baricitinib"></a>
### Baricitinib

*Perturbation · Atlas draft* · `drug.baricitinib`

A Janus kinase inhibitor represented here in rheumatoid arthritis and atopic dermatitis.

**Distinguish** — A selected long-term extension and a clinical registry can differ in previous treatment and underlying disease.

- Ingredient · [RxNorm:2047232](https://rxnav.nlm.nih.gov/REST/rxcui/2047232/properties.json) · baricitinib (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.baricitinib)

Questions · [Which definition makes someone a responder?](ATLAS.md#jak-responses)

Evidence · [ad-bioday](EVIDENCE.md#ad-bioday) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-tt](EVIDENCE.md#beyond-tt) · [beyond-opa](EVIDENCE.md#beyond-opa)

<a id="drug.barzolvolimab"></a>
### Barzolvolimab

*Perturbation · Atlas draft* · `drug.barzolvolimab`

An antibody studied in chronic urticaria that targets KIT, a receptor involved in mast cell maintenance.

**Distinguish** — Clinical symptoms, a measured skin response and serum tryptase reflect different features of mast cell biology.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.barzolvolimab)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials)

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

Evidence · [mast-inducible](EVIDENCE.md#mast-inducible) · [mast-spontaneous](EVIDENCE.md#mast-spontaneous) · [mast-events](EVIDENCE.md#mast-events) · [mast-phase2](EVIDENCE.md#mast-phase2)

<a id="hm.tewl-basal"></a>
### Basal transepidermal water loss

*Host measurement · First dictionary* · `hm.tewl-basal`

Water vapour passing outward through a fixed area of skin per unit time, measured before any tape stripping. A higher value indicates a weaker permeability barrier.

**Distinguish** — Transepidermal water loss after tape stripping; Skin hydration; antimicrobial defence

Also indexed under · Transepidermal water loss (TEWL), basal · TEWL

Source wording · ADRN-09: measured before tape stripping, in g/m²/hour; "An increase in TEWL values shows damage to the skin barrier function" \[registry record, TEWL outcome description; P03-H1\] \| Chang 2025 trial: "transepidermal water loss", with no word on whether it was measured before tape stripping (abstract) \[P03-H9\]

Questions · [Skin permeability](ATLAS.md#skin-barrier) · [Thickness and permeability](ATLAS.md#child-skin-structure) · [Comparing eczema treatments](ATLAS.md#skin-comparators) · [Water loss, skin RNA and treated infections](ATLAS.md#skin-il13)

Evidence · [P03-H1](EVIDENCE.md#p03-h1) · [peli-basal](EVIDENCE.md#peli-basal) · [bali-basal](EVIDENCE.md#bali-basal) · [adrn-intact](EVIDENCE.md#adrn-intact) · [bali-china](EVIDENCE.md#bali-china) · [barrier-active](EVIDENCE.md#barrier-active) · [barrier-granada](EVIDENCE.md#barrier-granada) · [oulu-intact](EVIDENCE.md#oulu-intact) · [tralo-tewl](EVIDENCE.md#tralo-tewl)

Prior inventory · [P03-H1](INVENTORY.md#p03-h1), [P03-H2](INVENTORY.md#p03-h2), [P03-H7](INVENTORY.md#p03-h7), [P03-H8](INVENTORY.md#p03-h8), [P03-H9](INVENTORY.md#p03-h9), [P03-H10](INVENTORY.md#p03-h10), [P03-H11](INVENTORY.md#p03-h11)

<a id="read.matrix"></a>
### Basement membrane staining

*Host measurement · Atlas draft* · `read.matrix`

Relative presence or distribution of a structural protein at the junction between epidermis and dermis in a biopsy.

**Distinguish** — A weak stain could reflect amount, distribution or tissue preservation. It does not measure water permeability.

Also indexed under · Dermal matrix staining

Questions · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

Evidence · [oulu-stain](EVIDENCE.md#oulu-stain)

<a id="cell.basophil"></a>
### Basophil

*Cell or cell state · Atlas draft* · `cell.basophil`

A circulating granulocyte that can respond to allergen-bound IgE and release inflammatory mediators.

**Distinguish** — Basophil activation in blood and clinical reactivity at an exposed surface may differ.

- Concept · [CL:0000767](https://purl.obolibrary.org/obo/CL_0000767) · basophil (2026-12-22, checked 2026-12-27)

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

Evidence · [poised-basophils](EVIDENCE.md#poised-basophils)

<a id="pt.bcg"></a>
### BCG vaccination

*Perturbation · Atlas draft* · `pt.bcg`

Bacillus Calmette–Guérin vaccination, examined here in trials of responses to unrelated stimuli and illnesses.

**Distinguish** — An effect in one age group or on one clinical endpoint cannot be assumed for another.

Also indexed under · BCG · Bacillus Calmette-Guérin

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.bcg)

Clinical settings · [Clinical endpoints in prevention trials among older adults](SETTINGS.md#prevention-older)

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

Evidence · [activate-immune](EVIDENCE.md#activate-immune) · [activate-first](EVIDENCE.md#activate-first) · [activate-return](EVIDENCE.md#activate-return) · [bcg-responses](EVIDENCE.md#bcg-responses) · [bcg-respiratory](EVIDENCE.md#bcg-respiratory) · [prime-covid](EVIDENCE.md#prime-covid) · [prime-admit](EVIDENCE.md#prime-admit)

<a id="mol.bdca2"></a>
### BDCA2

*Molecule or complex · Atlas draft* · `mol.bdca2`

A cell-surface lectin expressed by plasmacytoid dendritic cells and studied as a target in lupus.

**Distinguish** — Receptor abundance, cell number, cytokine production and activity in recipient cells require separate measurements.

Also indexed under · CD303 · CLEC4C

- Encoding gene · [HGNC:13258](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:13258) · CLEC4C (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q8WTT0
- Human protein · [UniProtKB:Q8WTT0](https://www.uniprot.org/uniprotkb/Q8WTT0/entry) · C-type lectin domain family 4 member C (Reviewed human record, checked 2026-12-27) · paired with HGNC:13258

Evidence · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [lilac-joints](EVIDENCE.md#lilac-joints) · [lilac-infections](EVIDENCE.md#lilac-infections)

<a id="drug.belatacept"></a>
### Belatacept

*Perturbation · Atlas draft* · `drug.belatacept`

A CTLA4-based fusion protein that competes for costimulatory ligands. It is studied in kidney transplantation.

**Distinguish** — Transplant regimens include several agents. A between-regimen comparison does not isolate every downstream consequence of this interaction.

- Ingredient · [RxNorm:1112973](https://rxnav.nlm.nih.gov/REST/rxcui/1112973/properties.json) · belatacept (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.belatacept)

Clinical settings · [Maintenance treatment after kidney transplantation](SETTINGS.md#kidney-care)

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

Evidence · [bela-donor](EVIDENCE.md#bela-donor) · [bela-blasts](EVIDENCE.md#bela-blasts) · [bela-memory](EVIDENCE.md#bela-memory) · [bela-serum](EVIDENCE.md#bela-serum) · [bela-surveillance](EVIDENCE.md#bela-surveillance) · [bela-pooled](EVIDENCE.md#bela-pooled)

<a id="design.low-tail"></a>
### Below the reference range

*Design or analysis term · Atlas draft* · `design.low-tail`

A result below a specified lower point of a reference distribution. Some healthy reference participants will also be below this point.

**Distinguish** — A tail proportion and the shift in a group average can disagree. The age range and laboratory providing the reference matter.

Also indexed under · Lower reference limit

Questions · [Lymphocyte responses in Fanconi anemia](ATLAS.md#marrow-proliferation)

Evidence · [fa-proliferation](EVIDENCE.md#fa-proliferation) · [fa-mitogen](EVIDENCE.md#fa-mitogen)

<a id="da.between-arm-difference"></a>
### Between-arm difference (controlled)

*Design or analysis term · First dictionary* · `da.between-arm-difference`

The difference in an outcome between randomized arms at a given visit.

**Distinguish** — Change from baseline (uncontrolled)

Also indexed under · Controlled difference and change from baseline

Source wording · ADRN-09: the difference between randomized arms at a visit \[P03-H1\]

Evidence · [P01-H2](EVIDENCE.md#p01-h2) · [P03-H1](EVIDENCE.md#p03-h1) · [varsity-scope](EVIDENCE.md#varsity-scope) · [adrn-intact](EVIDENCE.md#adrn-intact) · [adrn-curve](EVIDENCE.md#adrn-curve) · [explore-rna](EVIDENCE.md#explore-rna)

Prior inventory · [C2-O3](INVENTORY.md#c2-o3), [P01-H2](INVENTORY.md#p01-h2), [P02-H3](INVENTORY.md#p02-h3), [P03-H1](INVENTORY.md#p03-h1), [P03-H2](INVENTORY.md#p03-h2), [P03-H3](INVENTORY.md#p03-h3), [P03-H4](INVENTORY.md#p03-h4), [P03-H5](INVENTORY.md#p03-h5), [P03-H6](INVENTORY.md#p03-h6)

<a id="drug.bimekizumab"></a>
### Bimekizumab

*Perturbation · Atlas draft* · `drug.bimekizumab`

A monoclonal antibody that inhibits signaling by IL-17A and IL-17F and has been studied in plaque psoriasis.

**Distinguish** — A head-to-head treatment comparison estimates a difference between the complete regimens and does not isolate the contribution of one cytokine.

Also indexed under · BKZ

- Ingredient · [RxNorm:2668041](https://rxnav.nlm.nih.gov/REST/rxcui/2668041/properties.json) · bimekizumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.bimekizumab)

Clinical settings · [Systemic therapy for psoriasis](SETTINGS.md#psoriasis)

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

Evidence · [psoriasis-skin](EVIDENCE.md#psoriasis-skin) · [psoriasis-clear](EVIDENCE.md#psoriasis-clear) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [psoriasis-serious](EVIDENCE.md#psoriasis-serious)

<a id="read.affinity"></a>
### Binding affinity

*Host measurement · Atlas draft* · `read.affinity`

Strength of an interaction between an antibody binding site and an antigen under defined conditions.

**Distinguish** — The total amount bound also depends on concentration and how many sites interact.

Also indexed under · Affinity maturation

Evidence · [node-affinity](EVIDENCE.md#node-affinity) · [node-all-lineages](EVIDENCE.md#node-all-lineages)

<a id="hm.binding-antibody-concentration"></a>
### Binding antibody concentration

*Host measurement · First dictionary* · `hm.binding-antibody-concentration`

The amount of antibody that binds a given antigen in an immunoassay, reported as a concentration or titre. Shows binding, not what the antibody does.

**Distinguish** — Functional antibody activity; Serum immunoglobulin concentration

Source wording · ZOE-HSCT: serum anti-glycoprotein E antibody by ELISA, in mIU/mL \[P04-H1\] \| V212-001: serum VZV antibody by glycoprotein ELISA, in gpELISA units/mL \[P04-H5\]

Questions · [Antibody responses with an absent spleen](ATLAS.md#splenic-origins) · [A blood response and an oral test](ATLAS.md#fanconi-antibodies) · [Antibody concentration and function](ATLAS.md#antibody-function) · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance)

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [P04-H6](EVIDENCE.md#p04-h6) · [saliva-iga](EVIDENCE.md#saliva-iga) · [community-iga](EVIDENCE.md#community-iga) · [pneumo-binding](EVIDENCE.md#pneumo-binding) · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [sps-course](EVIDENCE.md#sps-course) · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [leap-serum](EVIDENCE.md#leap-serum) · [renal-binding](EVIDENCE.md#renal-binding) · [influenza-illness-time](EVIDENCE.md#influenza-illness-time) · [clarity-serology](EVIDENCE.md#clarity-serology) · [clarity-both](EVIDENCE.md#clarity-both) · [gbs-persistence](EVIDENCE.md#gbs-persistence) · [gbs-matched-a](EVIDENCE.md#gbs-matched-a) · [gbs-matched-b](EVIDENCE.md#gbs-matched-b) · [varicella-gmc](EVIDENCE.md#varicella-gmc) · [varicella-positive](EVIDENCE.md#varicella-positive) · [varicella-earlier](EVIDENCE.md#varicella-earlier) · [measles-before](EVIDENCE.md#measles-before) · [transplant-early](EVIDENCE.md#transplant-early) · [transplant-early-igg](EVIDENCE.md#transplant-early-igg) · [v212-titre](EVIDENCE.md#v212-titre) · [zoe-older-antibody](EVIDENCE.md#zoe-older-antibody) · [pad-serology](EVIDENCE.md#pad-serology) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [vienna-new](EVIDENCE.md#vienna-new) · [nz-response](EVIDENCE.md#nz-response) · [gap-markers](EVIDENCE.md#gap-markers) · [imperial-response](EVIDENCE.md#imperial-response) · [imperial-repeats](EVIDENCE.md#imperial-repeats) · [imperial-levels](EVIDENCE.md#imperial-levels) · [vroom-interim](EVIDENCE.md#vroom-interim) · [vroom-binding](EVIDENCE.md#vroom-binding) · [vroom-later](EVIDENCE.md#vroom-later) · [fa-vaccine-follow](EVIDENCE.md#fa-vaccine-follow) · [fa-titer-prior](EVIDENCE.md#fa-titer-prior) · [fa-oral-titer](EVIDENCE.md#fa-oral-titer) · [cd19-recall](EVIDENCE.md#cd19-recall) · [deletion-response](EVIDENCE.md#deletion-response) · [spleen-hib-all](EVIDENCE.md#spleen-hib-all) · [spleen-hib-birth](EVIDENCE.md#spleen-hib-birth) · [spleen-hib-surgery](EVIDENCE.md#spleen-hib-surgery) · [spleen-hib-infant](EVIDENCE.md#spleen-hib-infant) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary) · [sot-boost-later](EVIDENCE.md#sot-boost-later) · [recovac-positive](EVIDENCE.md#recovac-positive) · [recovac-new](EVIDENCE.md#recovac-new) · [gut-trajectory](EVIDENCE.md#gut-trajectory)

Prior inventory · [P02-H4](INVENTORY.md#p02-h4), [P02-H5](INVENTORY.md#p02-h5), [P04-H1](INVENTORY.md#p04-h1), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4), [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H8](INVENTORY.md#p04-h8), [P04-H9](INVENTORY.md#p04-h9), [P04-H10](INVENTORY.md#p04-h10), [P05-H2](INVENTORY.md#p05-h2), [P05-H4](INVENTORY.md#p05-h4), [P05-H5](INVENTORY.md#p05-h5), [P05-H8](INVENTORY.md#p05-h8)

<a id="da.biological-replicate"></a>
### Biological replicate (a person)

*Design or analysis term · First dictionary* · `da.biological-replicate`

One person as the unit of replication. Measurements from that person's cells are combined into one value before any statistical test.

**Distinguish** — a cell or droplet; a pool of samples; Synthetic replicate

Also indexed under · Biological replicate

Source wording · KANG2018-SLE-PBMC-IFNB: one of "the 8 individuals within each pool"; counts are summed per individual before testing \[Results, paragraph beginning 'Demultiplexing individuals enables'; H1-O3\]

Evidence · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O3](INVENTORY.md#h1-o3)

<a id="og.bk"></a>
### BK polyomavirus

*Organism or syndrome · Atlas draft* · `og.bk`

A human polyomavirus identified in kidney transplant studies through urine, blood or tissue findings.

**Distinguish** — Detection in a sample and disease involving the graft have separate definitions.

Also indexed under · BK virus · BKV · BKPyV

Clinical settings · [Kidney graft regimens and the definition of infection](SETTINGS.md#transform)

Questions · [Detection and injury in the graft](ATLAS.md#bk-organ)

Evidence · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-bk-any](EVIDENCE.md#transform-bk-any) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs)

<a id="event.bk"></a>
### BK virus event

*Clinical event · Atlas draft* · `event.bk`

A record of BK polyomavirus infection under a study’s reporting rules. Tests can be scheduled or prompted by clinical findings.

**Distinguish** — The number reported on a general adverse event form can differ from the count obtained by reviewing specific virology results.

Also indexed under · BK virus infection

Evidence · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-any](EVIDENCE.md#transform-bk-any)

<a id="event.bk-kidney"></a>
### BK virus nephropathy

*Clinical event · Atlas draft* · `event.bk-kidney`

Injury involving a kidney attributed to BK polyomavirus. These trials used biopsy findings to distinguish organ involvement from detection.

**Distinguish** — A positive urine or blood test alone cannot establish the tissue diagnosis. Biopsy decisions select who can meet this definition.

Also indexed under · BK polyomavirus nephropathy

Questions · [Detection and injury in the graft](ATLAS.md#bk-organ) · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs)

<a id="da.blister-fluid-sample"></a>
### Blister fluid and blister leukocytes

*Design or analysis term · First dictionary* · `da.blister-fluid-sample`

The fluid, and the cells suspended in it, drawn from the cavity of a skin blister raised by a challenge. The sample from which blister readouts are made.

**Distinguish** — skin tissue (biopsy); blood leukocytes

Also indexed under · Blister fluid; blister leukocytes

Source wording · JENNER2014 and EVANS2013 cantharidin blister studies: fluid and cells aspirated from the blister cavity \[H3-O2, H3-O3\]

Evidence · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1), [H3-O2](INVENTORY.md#h3-o2), [H3-O3](INVENTORY.md#h3-o3), [H3-O4](INVENTORY.md#h3-o4)

<a id="hm.blister-fluid-mediators"></a>
### Blister fluid mediators

*Host measurement · First dictionary* · `hm.blister-fluid-mediators`

The concentrations of cytokines, chemokines or lipid mediators in fluid drawn from a skin blister raised by a challenge.

**Distinguish** — Blood marker of systemic inflammation; Cytokine production by stimulated blood cells

Evidence · [skin-late-proteins](EVIDENCE.md#skin-late-proteins) · [oulu-signals](EVIDENCE.md#oulu-signals) · [oulu-local-course](EVIDENCE.md#oulu-local-course)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1)

<a id="hm.blister-fluid-volume"></a>
### Blister fluid volume

*Host measurement · First dictionary* · `hm.blister-fluid-volume`

The volume of fluid drawn from a skin blister raised by a challenge, read as a measure of local oedema.

**Distinguish** — Blister leukocyte number

Evidence · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H3-O2](INVENTORY.md#h3-o2), [H3-O4](INVENTORY.md#h3-o4)

<a id="hm.blister-leukocyte-number"></a>
### Blister leukocyte number

*Host measurement · First dictionary* · `hm.blister-leukocyte-number`

The number of leukocytes, in total or of one type, recovered from one skin blister raised by a challenge.

**Distinguish** — Blister leukocyte proportion; cells per unit volume

Also indexed under · Leukocyte number; leukocyte proportion

Source wording · EVANS2013-IMPERIAL-CANTHARIDIN-BLISTER: number: cells per blister \[H3-O4\]

Evidence · [skin-neutrophils](EVIDENCE.md#skin-neutrophils) · [skin-monocytes](EVIDENCE.md#skin-monocytes) · [skin-time-course](EVIDENCE.md#skin-time-course) · [skin-volume](EVIDENCE.md#skin-volume) · [skin-composition](EVIDENCE.md#skin-composition) · [skin-difference](EVIDENCE.md#skin-difference)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1), [H3-O2](INVENTORY.md#h3-o2), [H3-O4](INVENTORY.md#h3-o4)

<a id="hm.blister-leukocyte-proportion"></a>
### Blister leukocyte proportion

*Host measurement · First dictionary* · `hm.blister-leukocyte-proportion`

The share of all cells recovered from a skin blister raised by a challenge that belong to one leukocyte type.

**Distinguish** — Blister leukocyte number; cells per unit volume

Also indexed under · Leukocyte number; leukocyte proportion

Source wording · EVANS2013-IMPERIAL-CANTHARIDIN-BLISTER: proportion: share of all blister cells, as in Table 1 \[H3-O4\]

Evidence · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H3-O2](INVENTORY.md#h3-o2), [H3-O4](INVENTORY.md#h3-o4)

<a id="hm.blister-macrophage-phenotype"></a>
### Blister macrophage phenotype

*Host measurement · First dictionary* · `hm.blister-macrophage-phenotype`

The share of monocytes and macrophages in a skin blister raised by a challenge that carry a given surface marker, such as the scavenger receptor CD163.

**Distinguish** — Blister leukocyte proportion; macrophage function

Source wording · EVANS2013-IMPERIAL-CANTHARIDIN-BLISTER: proportion of CD14+CD163+ double-positive cells in the CD14-gated monocyte/macrophage population \[H3-O3\]

Evidence · [skin-phenotype](EVIDENCE.md#skin-phenotype)

Prior inventory · [H3-O3](INVENTORY.md#h3-o3)

<a id="hm.absolute-neutrophil-count"></a>
### Blood absolute neutrophil count

*Host measurement · First dictionary* · `hm.absolute-neutrophil-count`

The number of neutrophils per unit volume of blood.

**Distinguish** — Neutrophil function ex vivo; Bone marrow neutrophil production

Also indexed under · ANC

Broader concept · [Blood leukocyte subset counts](#hm.blood-leukocyte-subset-counts)

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply) · [Neutropenia over time](ATLAS.md#neutropenia-course) · [Counting fever during neutropenia](ATLAS.md#fever-comparators) · [Cell responses after injury](ATLAS.md#trauma-response)

Evidence · [P01-H2](EVIDENCE.md#p01-h2) · [P01-P6](EVIDENCE.md#p01-p6) · [whim-count](EVIDENCE.md#whim-count) · [tc-grade4](EVIDENCE.md#tc-grade4) · [step-cells](EVIDENCE.md#step-cells) · [dale-response](EVIDENCE.md#dale-response) · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [scn-plasma](EVIDENCE.md#scn-plasma) · [scn-exam](EVIDENCE.md#scn-exam) · [scn-dental](EVIDENCE.md#scn-dental) · [marrow-anc](EVIDENCE.md#marrow-anc) · [lenograstim-anc](EVIDENCE.md#lenograstim-anc) · [injury-counts](EVIDENCE.md#injury-counts) · [lad2-blood](EVIDENCE.md#lad2-blood) · [elane-graft-count](EVIDENCE.md#elane-graft-count)

Prior inventory · [P01-H1](INVENTORY.md#p01-h1), [P01-H2](INVENTORY.md#p01-h2), [P01-H5](INVENTORY.md#p01-h5), [P01-H7](INVENTORY.md#p01-h7), [P01-H8](INVENTORY.md#p01-h8), [P01-P6](INVENTORY.md#p01-p6), [P01-P9](INVENTORY.md#p01-p9), [P01-P10](INVENTORY.md#p01-p10), [P01-P11](INVENTORY.md#p01-p11), [P01-C1](INVENTORY.md#p01-c1), [P01-C3](INVENTORY.md#p01-c3)

<a id="v2.compartment"></a>
### Blood and airway compartments

*Study distinction · Second dictionary* · `v2.compartment`

The sample location constrains interpretation of the observed signal.

**Distinguish** — Interchangeable serum, plasma, nasal protein and nasal transcript measurements.

Evidence · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) · [cold-nasal-time](EVIDENCE.md#cold-nasal-time)

Prior inventory · [P06-H3](INVENTORY.md#p06-h3), [P06-H4](INVENTORY.md#p06-h4), [P06-H6](INVENTORY.md#p06-h6), [P06-H7](INVENTORY.md#p06-h7)

<a id="ev.blood-culture-drawn"></a>
### Blood culture drawn (proxy for infection)

*Clinical event · First dictionary* · `ev.blood-culture-drawn`

The drawing of a blood culture, counted as an infection event whether or not an organism grew.

**Distinguish** — a positive blood culture; bacteraemia; Organism-confirmed infection

Also indexed under · Infection (Danish cohort)

Source wording · DANISH-CLL-REGISTRY: first blood culture drawn before CLL therapy, "regardless of whether an infectious agent was identified" \[P05-P6\]

Evidence · [P05-P6](EVIDENCE.md#p05-p6)

Prior inventory · [P05-P6](INVENTORY.md#p05-p6)

<a id="hm.blood-leukocyte-subset-counts"></a>
### Blood leukocyte subset counts

*Host measurement · First dictionary* · `hm.blood-leukocyte-subset-counts`

The number or proportion of cells of a given type or subset in blood, by differential count or flow cytometry. Counts cells; says nothing about what they can do.

**Distinguish** — Neutrophil function ex vivo; Antigen-specific T-cell response ex vivo

Evidence · [lad-count](EVIDENCE.md#lad-count) · [informs-count](EVIDENCE.md#informs-count) · [fingolimod-return](EVIDENCE.md#fingolimod-return) · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [exercise-monocytes](EVIDENCE.md#exercise-monocytes) · [switch-phenotype](EVIDENCE.md#switch-phenotype) · [cd40-memory](EVIDENCE.md#cd40-memory) · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [neonate-thymus-count](EVIDENCE.md#neonate-thymus-count) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [aire-regulators](EVIDENCE.md#aire-regulators) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-age](EVIDENCE.md#thymus-age) · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [hfgp-counts](EVIDENCE.md#hfgp-counts) · [injury-counts](EVIDENCE.md#injury-counts) · [critical-monocytes](EVIDENCE.md#critical-monocytes) · [fa-bcell](EVIDENCE.md#fa-bcell) · [cd19-memory](EVIDENCE.md#cd19-memory) · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [amc-b](EVIDENCE.md#amc-b)

Prior inventory · [H2-O4](INVENTORY.md#h2-o4), [P01-H8](INVENTORY.md#p01-h8), [P01-C1](INVENTORY.md#p01-c1), [P01-C3](INVENTORY.md#p01-c3), [P02-H6](INVENTORY.md#p02-h6), [P05-H3](INVENTORY.md#p05-h3)

<a id="hm.lps-host-response-marker"></a>
### Blood marker of host response to lipopolysaccharide

*Host measurement · First dictionary* · `hm.lps-host-response-marker`

A host molecule measured in blood and read as a sign of the body's response to circulating lipopolysaccharide, such as soluble CD14 or antibody to the endotoxin core. Not the microbial product itself.

**Distinguish** — Blood marker of microbial translocation; Blood marker of systemic inflammation; Blood marker of intestinal barrier damage

Also indexed under · Marker of microbial translocation; of intestinal barrier damage

Source wording · COSTOP: soluble CD14 labelled a marker of monocyte activation or response to LPS; EndoCAb IgM a marker of control of circulating LPS \[C2-O3\]

Evidence · [costop-primary](EVIDENCE.md#costop-primary)

Prior inventory · [C2-O3](INVENTORY.md#c2-o3)

<a id="hm.intestinal-barrier-damage-marker"></a>
### Blood marker of intestinal barrier damage

*Host measurement · First dictionary* · `hm.intestinal-barrier-damage-marker`

A protein released from damaged intestinal epithelial cells, such as intestinal fatty acid binding protein, measured in blood.

**Distinguish** — a direct measure of gut permeability; Blood marker of microbial translocation

Also indexed under · Marker of microbial translocation; of intestinal barrier damage

Source wording · COSTOP: the substudy's label for IFABP, measured in blood \[C2-O3\]

Questions · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

Evidence · [costop-fabp](EVIDENCE.md#costop-fabp)

Prior inventory · [C2-O3](INVENTORY.md#c2-o3)

<a id="hm.microbial-translocation-marker"></a>
### Blood marker of microbial translocation

*Host measurement · First dictionary* · `hm.microbial-translocation-marker`

A microbial product, such as lipopolysaccharide, measured in blood and read as a sign that gut contents have crossed the intestinal lining. A marker of the host response to that product is a different readout.

**Distinguish** — a direct measure of gut permeability; Blood marker of intestinal barrier damage; Blood marker of host response to lipopolysaccharide; immunity to malaria

Also indexed under · Marker of microbial translocation; of intestinal barrier damage

Source wording · COSTOP: the substudy's label for LPS \[C2-O3\]

Evidence · [costop-primary](EVIDENCE.md#costop-primary) · [costop-inflammation](EVIDENCE.md#costop-inflammation)

Prior inventory · [C2-O3](INVENTORY.md#c2-o3)

<a id="hm.systemic-inflammation-marker"></a>
### Blood marker of systemic inflammation

*Host measurement · First dictionary* · `hm.systemic-inflammation-marker`

A circulating protein, such as C-reactive protein or interleukin 6, whose concentration is read as the level of body-wide inflammatory activity.

**Distinguish** — a mediator of a clinical effect; a response to a named organism; T-cell activation marker expression

Also indexed under · Marker of inflammation; of T-cell activation

Source wording · COSTOP: the substudy's labels for IL-6, TNF-α and CRP \[C2-O3\]

Evidence · [step-proteins](EVIDENCE.md#step-proteins) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [swibreg-crp](EVIDENCE.md#swibreg-crp) · [vexas-crp-il6](EVIDENCE.md#vexas-crp-il6) · [vexas-crp-il1](EVIDENCE.md#vexas-crp-il1) · [vexas-japan-marker](EVIDENCE.md#vexas-japan-marker) · [caps-registry-crp](EVIDENCE.md#caps-registry-crp) · [real-hlh-ferritin](EVIDENCE.md#real-hlh-ferritin) · [ana-esr](EVIDENCE.md#ana-esr) · [ambition-crp](EVIDENCE.md#ambition-crp)

Prior inventory · [C2-O3](INVENTORY.md#c2-o3)

<a id="read.iron-status"></a>
### Blood markers of iron regulation

*Host measurement · Atlas draft* · `read.iron-status`

Ferritin and hepcidin are used here to characterize stored iron and its regulation alongside measures of inflammation.

**Distinguish** — Acute illness can alter both. A change in either need not accompany a similar change in hemoglobin.

Evidence · [iron-markers](EVIDENCE.md#iron-markers)

<a id="read.parasite-density"></a>
### Blood parasite density

*Host measurement · Atlas draft* · `read.parasite-density`

A measure of the quantity of parasites in a blood sample at a particular visit.

**Distinguish** — A positive test is a binary observation. Density at one visit need not capture the cumulative burden or the burden in other tissues.

Also indexed under · Parasitemia · Parasitaemia

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

Evidence · [uganda-density](EVIDENCE.md#uganda-density) · [uganda-temperature](EVIDENCE.md#uganda-temperature) · [uganda-illness](EVIDENCE.md#uganda-illness)

<a id="event.bsi"></a>
### Bloodstream infection

*Clinical event · Atlas draft* · `event.bsi`

An episode meeting the study rules for microbiological and clinical evidence of infection in the blood.

**Distinguish** — A culture order, a positive culture, an episode classified as mucosal injury related and a catheter infection have different definitions.

Also indexed under · Bacteremia · Bacteraemia · BSI

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury)

Evidence · [gut-bloodstream](EVIDENCE.md#gut-bloodstream) · [bsi-class](EVIDENCE.md#bsi-class) · [bsi-duration](EVIDENCE.md#bsi-duration) · [baby-sepsis](EVIDENCE.md#baby-sepsis) · [props-early](EVIDENCE.md#props-early) · [sickle-ipd](EVIDENCE.md#sickle-ipd)

<a id="site.marrow"></a>
### Bone marrow

*Tissue or compartment · Atlas draft* · `site.marrow`

A tissue supporting blood cell development and persistence of some antibody-secreting cells.

**Distinguish** — An aspirate samples a small part of the marrow and can include circulating blood.

- Concept · [UBERON:0002371](https://purl.obolibrary.org/obo/UBERON_0002371) · bone marrow (2026-11-05, checked 2026-12-27)

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

Evidence · [marrow-influenza](EVIDENCE.md#marrow-influenza) · [marrow-clones](EVIDENCE.md#marrow-clones) · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [cart-residual](EVIDENCE.md#cart-residual) · [prenatal-supply](EVIDENCE.md#prenatal-supply) · [femur-map](EVIDENCE.md#femur-map) · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [plasma-geography](EVIDENCE.md#plasma-geography) · [marrow-antigen](EVIDENCE.md#marrow-antigen) · [marrow-repeat](EVIDENCE.md#marrow-repeat) · [dale-marrow](EVIDENCE.md#dale-marrow) · [marrow-transit](EVIDENCE.md#marrow-transit)

<a id="hm.marrow-neutrophil-production"></a>
### Bone marrow neutrophil production

*Host measurement · First dictionary* · `hm.marrow-neutrophil-production`

Measures of how the marrow is making neutrophils: the proportions of neutrophil-lineage cells at each stage of maturation, the size of marrow pools, or the time cells take to pass through them.

**Distinguish** — Blood absolute neutrophil count

Evidence · [dale-marrow](EVIDENCE.md#dale-marrow) · [marrow-transit](EVIDENCE.md#marrow-transit)

Prior inventory · [P01-H4](INVENTORY.md#p01-h4), [P01-C2](INVENTORY.md#p01-c2)

<a id="read.breadth"></a>
### Breadth of antibody recognition

*Host measurement · Atlas draft* · `read.breadth`

The range of distinct antigenic features recognized in a sample, as measured by a particular test panel.

**Distinguish** — New responses can offset the loss of earlier recognition in a total count. The panel does not capture every immune response.

Also indexed under · antibody repertoire · epitope breadth

Questions · [Breadth of memory after measles](ATLAS.md#post-measles) · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort)

Evidence · [mmr-breadth](EVIDENCE.md#mmr-breadth) · [measles-breadth](EVIDENCE.md#measles-breadth) · [measles-total](EVIDENCE.md#measles-total) · [junju-mbc](EVIDENCE.md#junju-mbc) · [junju-serum](EVIDENCE.md#junju-serum) · [junju-mbc-event](EVIDENCE.md#junju-mbc-event) · [junju-ab-event](EVIDENCE.md#junju-ab-event) · [leap-specificity](EVIDENCE.md#leap-specificity)

<a id="fn.organize-contact"></a>
### Bring potential partners together in tissue

*Function · Atlas draft* · `fn.organize-contact`

Maintain a local arrangement in which antigen-bearing cells, B cells and helper T cells can interact.

**Distinguish** — Aspirates can establish that cells were present in one node. Proximity in a section and confirmed signaling require other measurements.

Broader concept · [F04](ATLAS.md#f04)

- Related process · [GO:0002467](https://www.ebi.ac.uk/QuickGO/term/GO:0002467) · germinal center formation (2026-07-26, checked 2026-12-27) · Some of the contacts of interest occur during germinal center formation. Others occur outside it.

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

Evidence · [melanoma-pair](EVIDENCE.md#melanoma-pair) · [hiv-follicle](EVIDENCE.md#hiv-follicle) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [tfr-location](EVIDENCE.md#tfr-location) · [tfr-igg](EVIDENCE.md#tfr-igg) · [tonsil-helper-one](EVIDENCE.md#tonsil-helper-one) · [tonsil-b-one](EVIDENCE.md#tonsil-b-one) · [tonsil-area-one](EVIDENCE.md#tonsil-area-one) · [tonsil-helper-two](EVIDENCE.md#tonsil-helper-two) · [tonsil-b-two](EVIDENCE.md#tonsil-b-two) · [tonsil-hypertrophy](EVIDENCE.md#tonsil-hypertrophy)

<a id="mol.crp"></a>
### C-reactive protein

*Molecule or complex · Atlas draft* · `mol.crp`

A circulating acute-phase protein that can rise in response to injury as well as infection.

**Distinguish** — A high value does not establish microbial cause. In some trials the value contributes to the definition of response.

Also indexed under · CRP

- Encoding gene · [HGNC:2367](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:2367) · CRP (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P02741
- Human protein · [UniProtKB:P02741](https://www.uniprot.org/uniprotkb/P02741/entry) · C-reactive protein (Reviewed human record, checked 2026-12-27) · paired with HGNC:2367

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers) · [When the observation period begins](ATLAS.md#inflammation-intervals) · [Inflammation and treatment changes in VEXAS](ATLAS.md#vexas-course) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis) · [Early stability and later illness](ATLAS.md#pneumonia-course)

Evidence · [fmf-control](EVIDENCE.md#fmf-control) · [mkd-control](EVIDENCE.md#mkd-control) · [traps-control](EVIDENCE.md#traps-control) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [step-proteins](EVIDENCE.md#step-proteins) · [swibreg-crp](EVIDENCE.md#swibreg-crp) · [vexas-crp-il6](EVIDENCE.md#vexas-crp-il6) · [vexas-crp-il1](EVIDENCE.md#vexas-crp-il1) · [vexas-continuing](EVIDENCE.md#vexas-continuing) · [vexas-japan-marker](EVIDENCE.md#vexas-japan-marker) · [caps-registry-crp](EVIDENCE.md#caps-registry-crp) · [ambition-crp](EVIDENCE.md#ambition-crp)

<a id="mol.cxcl9"></a>
### C-X-C motif chemokine 9

*Molecule or complex · Atlas draft* · `mol.cxcl9`

A chemokine measured in blood as a readout of interferon-gamma signaling in studies of hyperinflammation.

**Distinguish** — The circulating concentration, production of interferon gamma and activity in an individual tissue are separate quantities.

Also indexed under · CXCL9 · MIG chemokine

- Encoding gene · [HGNC:7098](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:7098) · CXCL9 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q07325
- Human protein · [UniProtKB:Q07325](https://www.uniprot.org/uniprotkb/Q07325/entry) · C-X-C motif chemokine 9 (Reviewed human record, checked 2026-12-27) · paired with HGNC:7098

Questions · [Measures of response in primary HLH](ATLAS.md#hlh-activation)

Evidence · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [ema-marker](EVIDENCE.md#ema-marker) · [real-hlh-chemokine](EVIDENCE.md#real-hlh-chemokine)

<a id="ev.c-difficile-coded-term"></a>
### C. difficile adverse-event or diagnosis code

*Clinical event · First dictionary* · `ev.c-difficile-coded-term`

A coded term for Clostridioides difficile colitis or infection, reported by an investigator or taken from a diagnosis record, with no microbiological criterion applied by the study.

**Distinguish** — Clostridioides difficile infection; Clostridial infections (coded high-level term)

Also indexed under · "Clostridium difficile colitis", "Clostridium difficile infection"

Source wording · VARSITY: MedDRA 21.0 preferred terms "Clostridium difficile colitis" and "Clostridium difficile infection" reported by investigators, no microbiological definition \[P02-P3\] \| Karlqvist 2024 Swedish registers: "Infection with C. difficile": a count among discharge diagnoses of serious infection, with no test-based definition \[P02-P9\]

Evidence · [P02-P3](EVIDENCE.md#p02-p3) · [bowel-sweden](EVIDENCE.md#bowel-sweden)

Prior inventory · [P02-P3](INVENTORY.md#p02-p3), [P02-P6](INVENTORY.md#p02-p6), [P02-P9](INVENTORY.md#p02-p9)

<a id="ev.c-difficile-test-positivity"></a>
### C. difficile test positivity

*Clinical event · First dictionary* · `ev.c-difficile-test-positivity`

A stool test positive for toxigenic Clostridioides difficile or its toxin gene, counted whether or not the person has symptoms.

**Distinguish** — Clostridioides difficile infection; Colonization or carriage

Also indexed under · C. difficile nucleic acid positivity · Colonization, carriage

Source wording · Huang J 2026 cohort: a positive test after a negative baseline test; companion paper: positive nucleic acid test for toxigenic C. difficile regardless of symptoms \[P02-P2, P02-C2\] \| Xu and Xie 2026 Shengjing cohort: nucleic acid amplification test and toxin B gene both positive \[P02-P8\] \| Li 2025 four-hospital vedolizumab cohort: any positive test after starting treatment, CDI included; the paper calls this colonization \[P02-P10\]

Broader concept · [Organism detection without clinical criteria](#ev.organism-detection)

Questions · [Carriage and symptomatic illness](ATLAS.md#bowel-detection)

Evidence · [uc-detection](EVIDENCE.md#uc-detection) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-crohn](EVIDENCE.md#bowel-crohn)

Prior inventory · [P02-P2](INVENTORY.md#p02-p2), [P02-P8](INVENTORY.md#p02-p8), [P02-P10](INVENTORY.md#p02-p10), [P02-C2](INVENTORY.md#p02-c2)

<a id="mol.c1inh"></a>
### C1 inhibitor

*Molecule or complex · Atlas draft* · `mol.c1inh`

A circulating regulator of proteases in both complement and contact activation systems.

**Distinguish** — It differs from C1q, a recognition molecule of the classical complement pathway. Protein concentration and functional activity can diverge.

Also indexed under · C1 esterase inhibitor · C1-INH · SERPING1

- Encoding gene · [HGNC:1228](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1228) · SERPING1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P05155
- Human protein · [UniProtKB:P05155](https://www.uniprot.org/uniprotkb/P05155/entry) · Plasma protease C1 inhibitor (Reviewed human record, checked 2026-12-27) · paired with HGNC:1228

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

Evidence · [hae-protein](EVIDENCE.md#hae-protein) · [hae-attacks](EVIDENCE.md#hae-attacks) · [hae-recombinant](EVIDENCE.md#hae-recombinant)

<a id="pt.c1inh"></a>
### C1 inhibitor replacement

*Perturbation · Atlas draft* · `pt.c1inh`

An intervention supplying functional C1 inhibitor in hereditary angioedema studies.

**Distinguish** — Trials differ in product, observation period, population and outcome. A swelling episode and a reported infection are separate events.

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-pt.c1inh)

Clinical settings · [Hereditary angioedema with C1 inhibitor deficiency](SETTINGS.md#angioedema)

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

Evidence · [hae-protein](EVIDENCE.md#hae-protein) · [hae-attacks](EVIDENCE.md#hae-attacks) · [hae-respiratory](EVIDENCE.md#hae-respiratory) · [hae-recombinant](EVIDENCE.md#hae-recombinant) · [hae-rhinitis](EVIDENCE.md#hae-rhinitis)

<a id="drug.canakinumab"></a>
### Canakinumab

*Perturbation · Atlas draft* · `drug.canakinumab`

A monoclonal antibody directed against interleukin-1β. The studies here distinguish assigned therapy from prior response to it.

**Distinguish** — Disease flares and suspected infections were counted separately in the withdrawal trial.

Also indexed under · IL-1β antibody

- Ingredient · [RxNorm:853491](https://rxnav.nlm.nih.gov/REST/rxcui/853491/properties.json) · canakinumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.canakinumab)

Clinical settings · [Inherited autoinflammatory syndromes](SETTINGS.md#periodic-fever) · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials)

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers) · [Control of inflammatory flares](ATLAS.md#fever-control)

Evidence · [caps-followup](EVIDENCE.md#caps-followup) · [caps-activity](EVIDENCE.md#caps-activity) · [caps-suspected](EVIDENCE.md#caps-suspected) · [gout-recurrence](EVIDENCE.md#gout-recurrence) · [gout-infection](EVIDENCE.md#gout-infection) · [fmf-control](EVIDENCE.md#fmf-control) · [fmf-infections](EVIDENCE.md#fmf-infections) · [mkd-control](EVIDENCE.md#mkd-control) · [mkd-infections](EVIDENCE.md#mkd-infections) · [traps-control](EVIDENCE.md#traps-control) · [traps-infections](EVIDENCE.md#traps-infections) · [fmf-extension](EVIDENCE.md#fmf-extension) · [fmf-extension-infection](EVIDENCE.md#fmf-extension-infection) · [caps-registry-crp](EVIDENCE.md#caps-registry-crp) · [caps-registry-serious](EVIDENCE.md#caps-registry-serious) · [fcas-registry-serious](EVIDENCE.md#fcas-registry-serious)

<a id="og.candida"></a>
### Candida

*Organism or syndrome · First dictionary* · `og.candida`

A genus of yeasts that live on mucosal surfaces and can cause mucosal or invasive disease.

**Distinguish** — Aspergillus

Questions · [Saliva and oral health](ATLAS.md#salivary-flow)

Evidence · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [apeced-cmc](EVIDENCE.md#apeced-cmc) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort) · [saliva-carriage](EVIDENCE.md#saliva-carriage) · [saliva-disease](EVIDENCE.md#saliva-disease)

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [H2-O4](INVENTORY.md#h2-o4)

<a id="cell.cart"></a>
### CAR T cell

*Cell or cell state · Atlas draft* · `cell.cart`

A T cell used in a clinical therapy in which recognition is directed to a selected cellular antigen through a chimeric antigen receptor.

**Distinguish** — Clinical remission, ongoing activity against normal cells and immune reconstitution need separate follow-up.

Also indexed under · chimeric antigen receptor T cell · CAR-T

- Broader category · [CL:0000084](https://purl.obolibrary.org/obo/CL_0000084) · T cell (2026-12-22, checked 2026-12-27) · The ontology class includes T cells without an engineered receptor.

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

Evidence · [eliana-response](EVIDENCE.md#eliana-response) · [eliana-aplasia](EVIDENCE.md#eliana-aplasia) · [eliana-early](EVIDENCE.md#eliana-early) · [eliana-late](EVIDENCE.md#eliana-late) · [cart-b-loss](EVIDENCE.md#cart-b-loss) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-saliva](EVIDENCE.md#cart-saliva) · [cart-infections-early](EVIDENCE.md#cart-infections-early) · [cart-infections-late](EVIDENCE.md#cart-infections-late)

<a id="pt.cardiac-bypass"></a>
### Cardiac surgery with cardiopulmonary bypass

*Perturbation · Atlas draft* · `pt.cardiac-bypass`

A care setting in which blood circulation is supported outside the body during cardiac surgery. Studies compare immune measurements before and after the procedure.

**Distinguish** — Concurrent changes can reflect the operation, the underlying condition, medications and time in intensive care.

Also indexed under · Cardiopulmonary bypass · CPB

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.cardiac-bypass)

Clinical settings · [Cardiac, lung and other surgery](SETTINGS.md#operation)

Questions · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [mott-output](EVIDENCE.md#mott-output) · [mott-serum](EVIDENCE.md#mott-serum) · [mott-illness](EVIDENCE.md#mott-illness) · [mott-day](EVIDENCE.md#mott-day) · [cardiac-reversing](EVIDENCE.md#cardiac-reversing)

<a id="da.case-definition-version"></a>
### Case definition version

*Design or analysis term · First dictionary* · `da.case-definition-version`

Which dated revision of a consensus case definition a study applied. Revisions change who counts as a case, so the version is needed to compare studies.

**Distinguish** — the publication year of the study

Also indexed under · Definition version

Source wording · EORTC-MSG-CONSENSUS: the 2002, 2008 or 2020 set; not named in the Park abstract \[C1-O1, C1-O4\]

Questions · [Infection during marrow recovery](ATLAS.md#post-graft-infection)

Evidence · [park-ifd](EVIDENCE.md#park-ifd) · [trauma-shock-a](EVIDENCE.md#trauma-shock-a) · [trauma-shock-b](EVIDENCE.md#trauma-shock-b)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O3](INVENTORY.md#c1-o3), [C1-O4](INVENTORY.md#c1-o4)

<a id="mol.cd107"></a>
### CD107a

*Molecule or complex · Atlas draft* · `mol.cd107`

A protein of intracellular compartments whose appearance at the surface is used as a marker of granule release.

**Distinguish** — An increase after stimulation does not confirm the fate of the target.

Also indexed under · LAMP1 · CD107

- Encoding gene · [HGNC:6499](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6499) · LAMP1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P11279
- Human protein · [UniProtKB:P11279](https://www.uniprot.org/uniprotkb/P11279/entry) · Lysosome-associated membrane glycoprotein 1 (Reviewed human record, checked 2026-12-27) · paired with HGNC:6499

Questions · [Delivery and target loss](ATLAS.md#granule-release)

Evidence · [hlh-release](EVIDENCE.md#hlh-release) · [hlh-assays](EVIDENCE.md#hlh-assays) · [decidua-release](EVIDENCE.md#decidua-release)

<a id="mol.cd16"></a>
### CD16

*Molecule or complex · Atlas draft* · `mol.cd16`

A name used for Fc gamma receptor III. Cell type and receptor form affect its interpretation.

**Distinguish** — A general CD16 signal need not resolve the two principal protein forms or show uptake by a cell.

Also indexed under · FcγRIII · Fc gamma receptor III

- Example gene · [HGNC:3619](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3619) · FCGR3A (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P08637 · Encodes the linked example P08637.
- Example gene · [HGNC:3620](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3620) · FCGR3B (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:O75015 · Encodes the linked example O75015.
- Example protein · [UniProtKB:O75015](https://www.uniprot.org/uniprotkb/O75015/entry) · Low affinity immunoglobulin gamma Fc region receptor III-B (Reviewed human record, checked 2026-12-27) · paired with HGNC:3620 · One form of CD16. General staining does not by itself identify a specific gene product.
- Example protein · [UniProtKB:P08637](https://www.uniprot.org/uniprotkb/P08637/entry) · Low affinity immunoglobulin gamma Fc region receptor III-A (Reviewed human record, checked 2026-12-27) · paired with HGNC:3619 · One form of CD16. General staining does not by itself identify a specific gene product.

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [decidua-pairs](EVIDENCE.md#decidua-pairs)

<a id="state.cd19"></a>
### CD19 deficiency

*Immune state · Atlas draft* · `state.cd19`

An inborn disorder of B-cell signaling that can affect the selection of an antibody repertoire.

**Distinguish** — Similar memory cell measurements in two disorders do not establish a common cellular defect.

- Concept · [MONDO:0013283](https://purl.obolibrary.org/obo/MONDO_0013283) · immunodeficiency, common variable, 3 (2026-12-01, checked 2026-12-27) · The external name uses CVID3 for the CD19 disorder. A general CVID diagnosis does not establish this subtype.

IUIS 2026 · [Predominantly antibody deficiencies](CONDITIONS.md#dx-state.cd19)

Clinical settings · [CD19 deficiency in two families](SETTINGS.md#cd19)

Questions · [Class switching and selection](ATLAS.md#switch-selection) · [Memory B cells and antibody maturation](ATLAS.md#cd19-selection)

Evidence · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [cd19-memory](EVIDENCE.md#cd19-memory) · [cd19-recall](EVIDENCE.md#cd19-recall) · [cd19-avidity](EVIDENCE.md#cd19-avidity) · [cd19-history](EVIDENCE.md#cd19-history)

<a id="pt.cd19-care"></a>
### CD19-directed cellular therapy

*Perturbation · Atlas draft* · `pt.cd19-care`

Treatment with engineered immune cells directed against CD19-bearing cells in a B-lineage malignancy.

**Distinguish** — Product, preceding treatment, supportive care, persistence of transferred cells and duration of follow-up can all vary.

Also indexed under · CD19 CAR T-cell therapy

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.cd19-care)

Clinical settings · [CD19-directed cellular therapy](SETTINGS.md#cart)

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

Evidence · [cart-b-loss](EVIDENCE.md#cart-b-loss) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-saliva](EVIDENCE.md#cart-saliva) · [cart-infections-early](EVIDENCE.md#cart-infections-early) · [cart-infections-late](EVIDENCE.md#cart-infections-late) · [cart-residual](EVIDENCE.md#cart-residual)

<a id="mol.cd28"></a>
### CD28

*Molecule or complex · Atlas draft* · `mol.cd28`

A receptor on T cells that can receive costimulatory signals through CD80 and CD86 on another cell.

**Distinguish** — Recognition through the T-cell receptor is a separate interaction.

Also indexed under · CD28 costimulation

- Encoding gene · [HGNC:1653](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1653) · CD28 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P10747
- Human protein · [UniProtKB:P10747](https://www.uniprot.org/uniprotkb/P10747/entry) · T-cell-specific surface glycoprotein CD28 (Reviewed human record, checked 2026-12-27) · paired with HGNC:1653

Questions · [Costimulation and downstream response](ATLAS.md#costimulation)

Evidence · [abatacept-toxoid](EVIDENCE.md#abatacept-toxoid) · [abatacept-threshold](EVIDENCE.md#abatacept-threshold)

<a id="cell.cd4"></a>
### CD4 T cell

*Cell or cell state · Atlas draft* · `cell.cd4`

A T cell expressing CD4. This population includes cells with helper and regulatory functions.

**Distinguish** — Proliferation after stimulation, circulating abundance and in vivo function are distinct.

Also indexed under · CD4+ T lymphocyte

- Example · [CL:0000624](https://purl.obolibrary.org/obo/CL_0000624) · CD4-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · The ontology term specifies an alpha-beta T-cell receptor. The atlas label alone does not require receptor typing.

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [Recovery by six months](ATLAS.md#cd4-landmark) · [Class II function after transplantation](ATLAS.md#class-ii-recovery) · [Thymic output after early surgery](ATLAS.md#thymic-selection) · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv) · [T cells and supplied antibodies](ATLAS.md#xla-followup) · [Counting vaccine responders](ATLAS.md#zoster-responders) · [Immune recall across older age groups](ATLAS.md#zoster-older) · [Cellular memory and symptoms](ATLAS.md#influenza-recall) · [Cell changes and cancer treatment courses](ATLAS.md#checkpoint-courses) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [P04-H7](EVIDENCE.md#p04-h7) · [silcaat-cd4](EVIDENCE.md#silcaat-cd4) · [silcaat-events](EVIDENCE.md#silcaat-events) · [silcaat-illness](EVIDENCE.md#silcaat-illness) · [esprit-cd4](EVIDENCE.md#esprit-cd4) · [esprit-events](EVIDENCE.md#esprit-events) · [esprit-illness](EVIDENCE.md#esprit-illness) · [scid-rebuild](EVIDENCE.md#scid-rebuild) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [skin-remains](EVIDENCE.md#skin-remains) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gluten-tetramer](EVIDENCE.md#gluten-tetramer) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [mhc-immunity](EVIDENCE.md#mhc-immunity) · [node-yield](EVIDENCE.md#node-yield) · [vz-diversity](EVIDENCE.md#vz-diversity) · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [xla-response](EVIDENCE.md#xla-response) · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [ipi-icos](EVIDENCE.md#ipi-icos) · [thymus-age](EVIDENCE.md#thymus-age) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [adult-rte](EVIDENCE.md#adult-rte) · [adult-thymus](EVIDENCE.md#adult-thymus) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [adult-overlap](EVIDENCE.md#adult-overlap) · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker) · [flu-age-clones](EVIDENCE.md#flu-age-clones) · [il2-proliferation](EVIDENCE.md#il2-proliferation) · [il2-selected](EVIDENCE.md#il2-selected) · [il2-marker](EVIDENCE.md#il2-marker) · [il2-functional](EVIDENCE.md#il2-functional) · [tonsil-border](EVIDENCE.md#tonsil-border) · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [epidermal-division](EVIDENCE.md#epidermal-division) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [transplant-early](EVIDENCE.md#transplant-early) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells) · [zoe-clones](EVIDENCE.md#zoe-clones) · [node-two-years](EVIDENCE.md#node-two-years) · [node-superficial](EVIDENCE.md#node-superficial) · [tonsil-helper-one](EVIDENCE.md#tonsil-helper-one) · [tonsil-helper-two](EVIDENCE.md#tonsil-helper-two) · [themba-count](EVIDENCE.md#themba-count) · [themba-condition](EVIDENCE.md#themba-condition) · [artcc-gain](EVIDENCE.md#artcc-gain) · [artcc-aids](EVIDENCE.md#artcc-aids) · [artcc-current](EVIDENCE.md#artcc-current) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [bmt0201-circles](EVIDENCE.md#bmt0201-circles) · [bmt0201-graft](EVIDENCE.md#bmt0201-graft) · [graft-early-cells](EVIDENCE.md#graft-early-cells) · [graft-early-function](EVIDENCE.md#graft-early-function) · [infect-treg](EVIDENCE.md#infect-treg) · [clinic-cd4](EVIDENCE.md#clinic-cd4) · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [ipi-multiple](EVIDENCE.md#ipi-multiple)

<a id="mol.cd40l"></a>
### CD40 ligand

*Molecule or complex · Atlas draft* · `mol.cd40l`

A protein expressed by activated T cells that interacts with CD40 on B cells and other cells. This contact contributes to B-cell differentiation.

**Distinguish** — Its functions extend beyond antibody class switching. A serum immunoglobulin pattern does not identify the underlying defect.

Also indexed under · CD40L · CD154 · CD40LG

- Encoding gene · [HGNC:11935](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:11935) · CD40LG (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P29965
- Human protein · [UniProtKB:P29965](https://www.uniprot.org/uniprotkb/P29965/entry) · CD40 ligand (Reviewed human record, checked 2026-12-27) · paired with HGNC:11935

Questions · [Class switching and selection](ATLAS.md#switch-selection)

Evidence · [switch-test](EVIDENCE.md#switch-test) · [cd40-memory](EVIDENCE.md#cd40-memory) · [cd40-history](EVIDENCE.md#cd40-history)

<a id="state.cd40l"></a>
### CD40 ligand deficiency

*Immune state · Atlas draft* · `state.cd40l`

An inherited immune disorder affecting T-cell help and other interactions. It is one cause of X-linked hyper-IgM syndrome.

**Distinguish** — Hyper-IgM is a group of phenotypes with more than one cause. Affected individuals need not have elevated IgM.

Also indexed under · XHIGM · X-linked hyper-IgM syndrome · CD40LG deficiency

- Concept · [MONDO:0010626](https://purl.obolibrary.org/obo/MONDO_0010626) · hyper-IgM syndrome type 1 (2026-12-01, checked 2026-12-27) · This is the X-linked form due to CD40 ligand deficiency.

IUIS 2026 · [Combined immune deficiencies](CONDITIONS.md#dx-state.cd40l)

Clinical settings · [CD40 ligand deficiency and clinical histories](SETTINGS.md#cd40)

Questions · [Class switching and selection](ATLAS.md#switch-selection)

Evidence · [switch-test](EVIDENCE.md#switch-test) · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [cd40-memory](EVIDENCE.md#cd40-memory) · [cd40-history](EVIDENCE.md#cd40-history) · [xhigm-pneumocystis](EVIDENCE.md#xhigm-pneumocystis) · [xhigm-parasite](EVIDENCE.md#xhigm-parasite)

<a id="cell.cd8"></a>
### CD8 T cell

*Cell or cell state · Atlas draft* · `cell.cd8`

A T cell expressing the CD8 co-receptor. Many recognize peptides displayed by class I HLA molecules.

**Distinguish** — Expression of CD8 is distinct from antigen specificity and the performance of a cytotoxic function.

Also indexed under · CD8+ T lymphocyte

- Example · [CL:0000625](https://purl.obolibrary.org/obo/CL_0000625) · CD8-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · The ontology term specifies an alpha-beta T-cell receptor. The atlas label alone does not require receptor typing.

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing) · [From effector to memory state](ATLAS.md#effector-memory) · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

Evidence · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [skin-remains](EVIDENCE.md#skin-remains) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [cross-skin](EVIDENCE.md#cross-skin) · [melanoma-recall](EVIDENCE.md#melanoma-recall) · [tcr-specificity](EVIDENCE.md#tcr-specificity) · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [tcell-memory-share](EVIDENCE.md#tcell-memory-share) · [tcell-state](EVIDENCE.md#tcell-state) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [capsil-cells](EVIDENCE.md#capsil-cells) · [pandemic-cells](EVIDENCE.md#pandemic-cells) · [pandemic-illness](EVIDENCE.md#pandemic-illness) · [bowel-immune](EVIDENCE.md#bowel-immune) · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [ipi-cd4](EVIDENCE.md#ipi-cd4)

<a id="mol.cd86"></a>
### CD86

*Molecule or complex · Atlas draft* · `mol.cd86`

A cell-surface molecule on antigen-presenting cells that can interact with stimulatory or inhibitory receptors on T cells.

**Distinguish** — A stain for CD86 cannot determine the net effect of a particular cell contact.

Also indexed under · B7-2

- Encoding gene · [HGNC:1705](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1705) · CD86 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P42081
- Human protein · [UniProtKB:P42081](https://www.uniprot.org/uniprotkb/P42081/entry) · T-lymphocyte activation antigen CD86 (Reviewed human record, checked 2026-12-27) · paired with HGNC:1705

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [epidermal-contact](EVIDENCE.md#epidermal-contact)

<a id="state.celiac"></a>
### Celiac disease

*Immune state · Atlas draft* · `state.celiac`

A gluten-associated immune disorder of the small intestine. The biopsy studies compare patients with different disease and dietary states.

**Distinguish** — Diet, histology and a T-cell response in an assay are different variables.

Also indexed under · Coeliac disease

- Concept · [MONDO:0005130](https://purl.obolibrary.org/obo/MONDO_0005130) · celiac disease (2026-12-01, checked 2026-12-27)

Clinical settings · [Chronic intestinal disease and tissue findings](SETTINGS.md#mucosal-history)

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

Evidence · [gut-activation](EVIDENCE.md#gut-activation) · [gut-display](EVIDENCE.md#gut-display) · [gut-machinery](EVIDENCE.md#gut-machinery) · [gluten-il2](EVIDENCE.md#gluten-il2) · [gluten-tetramer](EVIDENCE.md#gluten-tetramer) · [gluten-villus](EVIDENCE.md#gluten-villus) · [celiac-register](EVIDENCE.md#celiac-register) · [celiac-healing](EVIDENCE.md#celiac-healing)

<a id="design.composition"></a>
### Cell fraction within a sample

*Design or analysis term · Atlas draft* · `design.composition`

Share of a defined cell population among the cells recovered or assessed in a specimen.

**Distinguish** — A higher fraction can reflect loss of another population or the way the tissue was sampled.

Also indexed under · Relative abundance · Cellular composition

Evidence · [prenatal-supply](EVIDENCE.md#prenatal-supply) · [bowel-epithelium](EVIDENCE.md#bowel-epithelium) · [bowel-immune](EVIDENCE.md#bowel-immune) · [airway-cell-map](EVIDENCE.md#airway-cell-map) · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division) · [decidua-pairs](EVIDENCE.md#decidua-pairs) · [decidua-share](EVIDENCE.md#decidua-share) · [decidua-granules](EVIDENCE.md#decidua-granules) · [decidua-release](EVIDENCE.md#decidua-release) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [childhood-lineage](EVIDENCE.md#childhood-lineage) · [icu-myeloid-time](EVIDENCE.md#icu-myeloid-time) · [icu-regulatory-first](EVIDENCE.md#icu-regulatory-first)

<a id="read.node-frequency"></a>
### Cell frequency in a lymph node

*Host measurement · Atlas draft* · `read.node-frequency`

The share of a defined parent population in a lymph node sample with the measured features.

**Distinguish** — A lower frequency can reflect expansion of other cells. Estimating the absolute number in the node requires additional information.

Evidence · [hiv-follicle](EVIDENCE.md#hiv-follicle) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [node-two-years](EVIDENCE.md#node-two-years) · [node-superficial](EVIDENCE.md#node-superficial) · [node-cvid-plasma](EVIDENCE.md#node-cvid-plasma)

<a id="read.tonsil-fraction"></a>
### Cell frequency in a tonsil

*Host measurement · Atlas draft* · `read.tonsil-fraction`

A percentage of a defined cell population in a sample of tonsil tissue. The reference population can be all CD4 T cells or all B cells.

**Distinguish** — The whole organ can differ in size between surgical groups. A small fraction need not mean fewer cells in the entire tonsil.

Also indexed under · Tonsillar cell frequency

Questions · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence)

Evidence · [tonsil-helper-one](EVIDENCE.md#tonsil-helper-one) · [tonsil-b-one](EVIDENCE.md#tonsil-b-one) · [tonsil-helper-two](EVIDENCE.md#tonsil-helper-two) · [tonsil-b-two](EVIDENCE.md#tonsil-b-two)

<a id="read.receptor-test"></a>
### Cell response to a receptor ligand

*Host measurement · Atlas draft* · `read.receptor-test`

A change in cell behavior following a defined signal in a functional test.

**Distinguish** — Detectable surface receptor and a measurable cellular response address different questions.

Evidence · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor)

<a id="read.cell-signal"></a>
### Cell surface marker level

*Host measurement · Atlas draft* · `read.cell-signal`

Abundance of a surface marker within a defined cell population or the proportion of cells classified as positive.

**Distinguish** — A change in the signal on each cell can occur without a change in the number of cells in the sample.

Evidence · [node-tfh](EVIDENCE.md#node-tfh) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [mhc-transplant](EVIDENCE.md#mhc-transplant) · [gm-expression](EVIDENCE.md#gm-expression) · [ipi-icos](EVIDENCE.md#ipi-icos) · [prose-surface](EVIDENCE.md#prose-surface) · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [neonatal-display](EVIDENCE.md#neonatal-display) · [macrophage-sites](EVIDENCE.md#macrophage-sites)

<a id="read.turnover"></a>
### Cell turnover

*Host measurement · Atlas draft* · `read.turnover`

An estimate of how a cell population is renewed or leaves a measured compartment, often inferred from a tracer time course.

**Distinguish** — A mean residence time, a half-life and an absolute count have different definitions.

Also indexed under · Lifespan · Residence time · Half-life · Kinetics

Questions · [Cell turnover](ATLAS.md#cell-turnover)

Evidence · [turnover-mean](EVIDENCE.md#turnover-mean) · [turnover-half](EVIDENCE.md#turnover-half) · [monocyte-return](EVIDENCE.md#monocyte-return) · [lad2-kinetics](EVIDENCE.md#lad2-kinetics) · [neutrophil-acute-turnover](EVIDENCE.md#neutrophil-acute-turnover) · [marrow-transit](EVIDENCE.md#marrow-transit)

<a id="hm.cell-type-specific-response"></a>
### Cell type-specific response in mixed culture

*Host measurement · First dictionary* · `hm.cell-type-specific-response`

A difference between stimulated and control samples computed within one assigned cell type, when the cell types were cultured together.

**Distinguish** — a response of isolated cells; a direct response of that cell type to the stimulus

Also indexed under · Cell type-specific response

Source wording · KANG2018-SLE-PBMC-IFNB: a stimulated versus control difference within an assigned cell type, in cells cultured together \[H1-O3\]

Evidence · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O3](INVENTORY.md#h1-o3)

<a id="read.node-yield"></a>
### Cell yield from a lymph node sample

*Host measurement · Atlas draft* · `read.node-yield`

Number of cells of a particular type recovered in a sample from a lymph node.

**Distinguish** — The number recovered depends on the sample. It does not provide the total cell count for the intact node.

Evidence · [node-yield](EVIDENCE.md#node-yield) · [node-b-yield](EVIDENCE.md#node-b-yield) · [node-superficial](EVIDENCE.md#node-superficial)

<a id="da.cell-containing-droplet"></a>
### Cell-containing droplet

*Design or analysis term · First dictionary* · `da.cell-containing-droplet`

A droplet in a droplet-based single-cell assay whose reads carry a cell barcode. It may hold one cell or more.

**Distinguish** — a verified single cell; a person; Singlet (genotype-assigned droplet)

Also indexed under · Cell-containing droplet; singlet

Source wording · KANG2018-SLE-PBMC-IFNB: a droplet with a cell barcode \[H1-O2\]

Evidence · [ifnb-cells](EVIDENCE.md#ifnb-cells)

Prior inventory · [H1-O2](INVENTORY.md#h1-o2)

<a id="read.free-hgb"></a>
### Cell-free hemoglobin

*Host measurement · Atlas draft* · `read.free-hgb`

Hemoglobin circulating outside red cells. Some studies stratify participants by its concentration in plasma.

**Distinguish** — Whole-blood hemoglobin reflects a different pool. A difference in plasma concentration alone cannot establish the cause of organ injury.

Also indexed under · Cell-free haemoglobin · CFH

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

Evidence · [sepsis-oxidation](EVIDENCE.md#sepsis-oxidation) · [sepsis-creatinine](EVIDENCE.md#sepsis-creatinine)

<a id="hm.cell-mediated-vaccine-response"></a>
### Cell-mediated vaccine response (fold rise)

*Host measurement · First dictionary* · `hm.cell-mediated-vaccine-response`

A rise in antigen-specific T-cell frequency after vaccination that reaches a set multiple of the pre-vaccination value. A yes or no for each person.

**Distinguish** — Humoral vaccine response (fold rise); Antigen-specific CD4 T-cell frequency; Vaccine efficacy

Also indexed under · CD4\[2+\] T cells; cell-mediated vaccine response

Source wording · ZOE-HSCT: a rise of 2-fold or more in gE-specific CD4\[2+\] T cells \[P04-H2\]

Broader concept · [Antigen-specific T-cell response ex vivo](#hm.antigen-specific-t-cell-response)

Questions · [Counting vaccine responders](ATLAS.md#zoster-responders)

Evidence · [sps-recall](EVIDENCE.md#sps-recall) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells)

Prior inventory · [P04-C2](INVENTORY.md#p04-c2), [P04-H2](INVENTORY.md#p04-h2), [P04-H4](INVENTORY.md#p04-h4), [P04-H10](INVENTORY.md#p04-h10)

<a id="read.intracellular-profile"></a>
### Cellular protein profile

*Host measurement · Atlas draft* · `read.intracellular-profile`

The pattern of proteins detected within or on a specified cell population in blood or tissue.

**Distinguish** — Expression or storage of a protein alone cannot establish secretion or activity against another cell.

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [decidua-pairs](EVIDENCE.md#decidua-pairs) · [decidua-granules](EVIDENCE.md#decidua-granules)

<a id="og.cellulitis"></a>
### Cellulitis

*Organism or syndrome · First dictionary* · `og.cellulitis`

Spreading bacterial infection of the skin and the tissue beneath it, counted as a clinical syndrome.

Evidence · [french-episodes](EVIDENCE.md#french-episodes) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4), [P03-P16](INVENTORY.md#p03-p16), [P05-P16](INVENTORY.md#p05-p16)

<a id="cell.tcm"></a>
### Central memory T cell

*Cell or cell state · Atlas draft* · `cell.tcm`

A previously activated T cell with a memory phenotype and features consistent with circulation through lymphoid tissues.

**Distinguish** — Marker-defined populations do not guarantee a particular homing history or response capacity.

Also indexed under · TCM · central memory

- Example · [CL:0000904](https://purl.obolibrary.org/obo/CL_0000904) · central memory CD4-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · These lineage-specific examples distinguish CD4 and CD8 cells.
- Example · [CL:0000907](https://purl.obolibrary.org/obo/CL_0000907) · central memory CD8-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · These lineage-specific examples distinguish CD4 and CD8 cells.

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial)

Evidence · [rtss-tcells](EVIDENCE.md#rtss-tcells)

<a id="site.csf"></a>
### Cerebrospinal fluid

*Tissue or compartment · Atlas draft* · `site.csf`

Fluid surrounding the brain and spinal cord and filling the ventricular system.

**Distinguish** — Fluid measurements sample a particular compartment. They do not directly measure neuronal or cochlear function.

Also indexed under · CSF

- Concept · [UBERON:0001359](https://purl.obolibrary.org/obo/UBERON_0001359) · cerebrospinal fluid (2026-11-05, checked 2026-12-27)

Evidence · [meningitis-fluid](EVIDENCE.md#meningitis-fluid)

<a id="read.csf"></a>
### Cerebrospinal fluid glucose

*Host measurement · Atlas draft* · `read.csf`

The concentration of glucose in fluid around the brain and spinal cord, which can change during meningeal inflammation.

**Distinguish** — Blood glucose, timing and other clinical features matter. A change in concentration does not directly measure hearing or neurologic recovery.

Also indexed under · CSF glucose

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

Evidence · [meningitis-fluid](EVIDENCE.md#meningitis-fluid)

<a id="mol.cftr"></a>
### CFTR

*Molecule or complex · Atlas draft* · `mol.cftr`

An epithelial chloride and bicarbonate channel that contributes to fluid movement at mucosal surfaces.

**Distinguish** — Channel function depends on the tissue, genotype and treatment. Sweat duct measurements and airway clearance are related but distinct.

Also indexed under · cystic fibrosis transmembrane conductance regulator

- Encoding gene · [HGNC:1884](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1884) · CFTR (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P13569
- Human protein · [UniProtKB:P13569](https://www.uniprot.org/uniprotkb/P13569/entry) · Cystic fibrosis transmembrane conductance regulator (Reviewed human record, checked 2026-12-27) · paired with HGNC:1884

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [cftr-sweat](EVIDENCE.md#cftr-sweat) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-flares](EVIDENCE.md#cftr-flares) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [cftr-correlation](EVIDENCE.md#cftr-correlation)

<a id="pt.cftr"></a>
### CFTR modulation

*Perturbation · Atlas draft* · `pt.cftr`

Treatment aimed at improving the activity of CFTR in people with responsive forms of cystic fibrosis.

**Distinguish** — Formulations and eligible populations change across studies. A response in a nasal sample need not predict all clinical outcomes.

Also indexed under · CFTR modulators · ivacaftor · elexacaftor · tezacaftor · ETI

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-pt.cftr)

Clinical settings · [Cystic fibrosis and primary ciliary dyskinesia](SETTINGS.md#airway-clearance)

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [cftr-sweat](EVIDENCE.md#cftr-sweat) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-flares](EVIDENCE.md#cftr-flares) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [cftr-correlation](EVIDENCE.md#cftr-correlation) · [promise-samples](EVIDENCE.md#promise-samples) · [promise-persistence](EVIDENCE.md#promise-persistence) · [iowa-detection](EVIDENCE.md#iowa-detection)

<a id="da.change-from-baseline"></a>
### Change from baseline (uncontrolled)

*Design or analysis term · First dictionary* · `da.change-from-baseline`

A comparison of values in treated people at follow-up with their values before treatment, with no untreated comparison group.

**Distinguish** — Between-arm difference (controlled)

Also indexed under · Controlled difference and change from baseline

Source wording · PELISTAD: the change from baseline in treated patients (open-label study) \[P03-H7\]

Evidence · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [bowel-b-cells](EVIDENCE.md#bowel-b-cells) · [barrier-granada](EVIDENCE.md#barrier-granada) · [cll-serum](EVIDENCE.md#cll-serum) · [cll-before-after](EVIDENCE.md#cll-before-after) · [tralo-tewl](EVIDENCE.md#tralo-tewl) · [uniti-biopsy](EVIDENCE.md#uniti-biopsy) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary)

Prior inventory · [P01-H5](INVENTORY.md#p01-h5), [P01-H8](INVENTORY.md#p01-h8), [P02-H6](INVENTORY.md#p02-h6), [P02-H7](INVENTORY.md#p02-h7), [P03-H6](INVENTORY.md#p03-h6), [P03-H7](INVENTORY.md#p03-h7), [P03-H8](INVENTORY.md#p03-h8), [P03-H10](INVENTORY.md#p03-h10), [P03-H11](INVENTORY.md#p03-h11), [P05-P11](INVENTORY.md#p05-p11), [P05-H6](INVENTORY.md#p05-h6)

<a id="read.clearance-time"></a>
### Change in inflammatory cell burden

*Host measurement · Atlas draft* · `read.clearance-time`

A paired difference in the number of cells at two times after an inflammatory response.

**Distinguish** — A fall can result from reduced recruitment or increased loss. A two-time-point count does not measure either flux alone.

Questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

Evidence · [skin-time-course](EVIDENCE.md#skin-time-course) · [skin-age-clearance](EVIDENCE.md#skin-age-clearance)

<a id="event.drug-change"></a>
### Change of anti-infective treatment

*Clinical event · Atlas draft* · `event.drug-change`

A change in the agent used to prevent or treat infection during a defined interval of care.

**Distinguish** — Toxicity, interactions and clinical concern can change treatment without a confirmed infection.

Also indexed under · Switch of antifungal agent

Evidence · [park-switch](EVIDENCE.md#park-switch)

<a id="fn.switch-class"></a>
### Change the antibody class made by a B cell

*Function · Atlas draft* · `fn.switch-class`

Change the antibody constant region while retaining the rearranged antigen-binding region. Other changes can occur in the same lineage.

**Distinguish** — Class switching, changes in antigen binding and the amount secreted are distinct processes.

Also indexed under · class switching · isotype switching

Broader concept · [F06](ATLAS.md#f06)

- Concept · [GO:0045190](https://www.ebi.ac.uk/QuickGO/term/GO:0045190) · isotype switching (2026-07-26, checked 2026-12-27)

Questions · [Class switching and selection](ATLAS.md#switch-selection)

Evidence · [switch-phenotype](EVIDENCE.md#switch-phenotype) · [switch-test](EVIDENCE.md#switch-test) · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [cd40-memory](EVIDENCE.md#cd40-memory) · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division)

<a id="mol.chemokine"></a>
### Chemokine

*Molecule or complex · Atlas draft* · `mol.chemokine`

A signaling protein that can direct cell movement. Different cells can respond to the same local signal.

**Distinguish** — Finding the receptor on a cell does not establish that the cell moved in response.

Also indexed under · CCL5 · RANTES · CCL11 · eotaxin · CCL24 · eotaxin-2

- Related process · [GO:0008009](https://www.ebi.ac.uk/QuickGO/term/GO:0008009) · chemokine activity (2026-07-26, checked 2026-12-27) · The reference describes a molecular activity shared by more than one protein.

Questions · [Local signals and cell arrival](ATLAS.md#local-signals)

Evidence · [skin-eotaxin](EVIDENCE.md#skin-eotaxin) · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) · [skin-ccl5](EVIDENCE.md#skin-ccl5) · [metcovid-signals](EVIDENCE.md#metcovid-signals)

<a id="pt.nutrition"></a>
### Child nutrition support

*Perturbation · Atlas draft* · `pt.nutrition`

An intervention combining nutrition counseling and nutrient supplementation in a child growth study.

**Distinguish** — Diet, caregiver behavior and other exposures can all change. A combined intervention does not isolate one nutrient.

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.nutrition)

Clinical settings · [Enteric illness and growth in early life](SETTINGS.md#growth)

Evidence · [wash-early](EVIDENCE.md#wash-early) · [wash-late](EVIDENCE.md#wash-late) · [wash-symptoms](EVIDENCE.md#wash-symptoms) · [wash-growth](EVIDENCE.md#wash-growth)

<a id="pt.pertussis"></a>
### Childhood pertussis vaccination

*Perturbation · Atlas draft* · `pt.pertussis`

Immunization against pertussis with whole-cell or acellular formulations, studied in relation to later recall.

**Distinguish** — Calendar period, childhood priming and subsequent boosters all affect comparisons.

Also indexed under · DTaP · DTwP · pertussis priming

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.pertussis)

Clinical settings · [Longer observation after vaccination](SETTINGS.md#vaccine-time)

Questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

Evidence · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [pertussis-clinical](EVIDENCE.md#pertussis-clinical)

<a id="pt.varicella"></a>
### Childhood varicella vaccination

*Perturbation · Atlas draft* · `pt.varicella`

Immunization to protect against primary varicella, which can leave long-lived responses to varicella-zoster virus.

**Distinguish** — Distinguish a later zoster vaccine and reactivation of a prior infection.

Also indexed under · varicella vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.varicella)

Clinical settings · [Childhood vaccination against varicella](SETTINGS.md#varicella)

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

Evidence · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [varicella-gmc](EVIDENCE.md#varicella-gmc) · [varicella-positive](EVIDENCE.md#varicella-positive) · [varicella-phase-b](EVIDENCE.md#varicella-phase-b) · [varicella-marker](EVIDENCE.md#varicella-marker) · [varicella-country](EVIDENCE.md#varicella-country) · [varicella-earlier](EVIDENCE.md#varicella-earlier) · [varicella-clinical](EVIDENCE.md#varicella-clinical)

<a id="state.cgd"></a>
### Chronic granulomatous disease

*Immune state · Atlas draft* · `state.cgd`

An inborn disorder of phagocyte oxidative function with both infectious and inflammatory manifestations.

**Distinguish** — A single functional measurement cannot describe the entire clinical course. Preventive care and age also shape outcomes.

Also indexed under · CGD

- Concept · [MONDO:0018305](https://purl.obolibrary.org/obo/MONDO_0018305) · chronic granulomatous disease (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Phagocyte number and function](CONDITIONS.md#dx-state.cgd)

Clinical settings · [Chronic granulomatous disease](SETTINGS.md#phagocytes)

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

Evidence · [cgd-function](EVIDENCE.md#cgd-function) · [cgd-serious](EVIDENCE.md#cgd-serious) · [cgd-repeats](EVIDENCE.md#cgd-repeats) · [cgd-residual](EVIDENCE.md#cgd-residual) · [cgd-sites](EVIDENCE.md#cgd-sites)

<a id="is.chronic-lymphocytic-leukaemia"></a>
### Chronic lymphocytic leukaemia

*Immune state · First dictionary* · `is.chronic-lymphocytic-leukaemia`

A malignancy of mature B lymphocytes, often accompanied by low immunoglobulin levels and a weakened antibody response.

**Distinguish** — Hypogammaglobulinaemia

Also indexed under · CLL · Chronic lymphocytic leukemia

Broader concept · [Haematological malignancy](#is.haematological-malignancy)

- Concept · [MONDO:0004948](https://purl.obolibrary.org/obo/MONDO_0004948) · B-cell chronic lymphocytic leukemia (2026-12-01, checked 2026-12-27)

Clinical settings · [Chronic lymphocytic leukemia](SETTINGS.md#cll) · [Myeloma and broader blood cancer studies](SETTINGS.md#myeloma)

Questions · [Starting and continuing replacement](ATLAS.md#cll-cycles)

Evidence · [P05-P7](EVIDENCE.md#p05-p7) · [P05-P6](EVIDENCE.md#p05-p6) · [cll-serum](EVIDENCE.md#cll-serum) · [cll-before-after](EVIDENCE.md#cll-before-after) · [cll-periods](EVIDENCE.md#cll-periods) · [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier) · [cll-nonbacterial](EVIDENCE.md#cll-nonbacterial)

Prior inventory · [P05-P6](INVENTORY.md#p05-p6), [P05-P7](INVENTORY.md#p05-p7), [P05-P8](INVENTORY.md#p05-p8), [P05-P11](INVENTORY.md#p05-p11), [P05-P15](INVENTORY.md#p05-p15), [P05-H6](INVENTORY.md#p05-h6)

<a id="event.cmc"></a>
### Chronic mucocutaneous candidiasis

*Organism or syndrome · Atlas draft* · `event.cmc`

Recurrent or persistent Candida disease of mucosal surfaces, skin or nails.

**Distinguish** — A single episode of oral thrush and invasive candidiasis are different endpoints. A positive culture may reflect colonization.

Also indexed under · CMC

Broader concept · [Candida](#og.candida)

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance)

Evidence · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [apeced-cmc](EVIDENCE.md#apeced-cmc)

<a id="state.copd"></a>
### Chronic obstructive pulmonary disease

*Immune state · Atlas draft* · `state.copd`

A clinical condition with persistent airflow obstruction. Studies here compare airway inflammation and worsening respiratory symptoms over time.

**Distinguish** — Smoking history, usual lung function, acute symptoms and detection of an organism have different roles in the interpretation.

Also indexed under · COPD

- Concept · [MONDO:0005002](https://purl.obolibrary.org/obo/MONDO_0005002) · chronic obstructive pulmonary disease (2026-12-01, checked 2026-12-27)

Clinical settings · [Chronic airway disease and respiratory episodes](SETTINGS.md#airway-history)

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

Evidence · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [bronchial-sub](EVIDENCE.md#bronchial-sub) · [bronchial-symptoms](EVIDENCE.md#bronchial-symptoms) · [copd-exacerbation](EVIDENCE.md#copd-exacerbation)

<a id="state.urticaria"></a>
### Chronic urticaria

*Immune state · Atlas draft* · `state.urticaria`

Recurrent wheals, swelling or both over an extended period. Symptoms may occur spontaneously or follow a reproducible physical trigger.

**Distinguish** — Cold-induced wheals, spontaneous disease and a systemic inherited cold-associated inflammatory syndrome are different clinical presentations.

Also indexed under · hives · dermographism · CSU

- Concept · [MONDO:0850230](https://purl.obolibrary.org/obo/MONDO_0850230) · chronic urticaria (2026-12-01, checked 2026-12-27)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials)

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

Evidence · [mast-inducible](EVIDENCE.md#mast-inducible) · [mast-spontaneous](EVIDENCE.md#mast-spontaneous) · [mast-events](EVIDENCE.md#mast-events) · [mast-phase2](EVIDENCE.md#mast-phase2)

<a id="drug.ciclosporin"></a>
### Ciclosporin

*Perturbation · Atlas draft* · `drug.ciclosporin`

A calcineurin inhibitor used in studies of maintenance therapy after organ transplantation.

**Distinguish** — Some studies group it with tacrolimus. A pooled comparison cannot isolate either drug.

Also indexed under · Cyclosporine · Cyclosporin A

- Ingredient · [RxNorm:3008](https://rxnav.nlm.nih.gov/REST/rxcui/3008/properties.json) · cyclosporine (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.ciclosporin)

Questions · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [barrier-granada](EVIDENCE.md#barrier-granada) · [ad-records](EVIDENCE.md#ad-records) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [amc-b](EVIDENCE.md#amc-b) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells)

<a id="cell.ctfh"></a>
### Circulating follicular helper-like T cell

*Cell or cell state · Atlas draft* · `cell.ctfh`

A blood CD4 population identified by markers shared with T cells that help B cells in follicles. Definitions vary between studies.

**Distinguish** — A circulating phenotype does not establish residence, physical contact or activity in a lymph node.

Also indexed under · cTfh · pTfh · peripheral T follicular helper cell

Broader concept · [CD4 T cell](#cell.cd4)

- Broader category · [CL:0000624](https://purl.obolibrary.org/obo/CL_0000624) · CD4-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · The blood phenotype varies by study. A circulating helper-like population cannot be identified solely by a lymph node definition.

Questions · [Expansion and activation in later life](ATLAS.md#older-influenza)

Evidence · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [flu-age-clones](EVIDENCE.md#flu-age-clones) · [node-t-overlap](EVIDENCE.md#node-t-overlap)

<a id="hm.circulating-plasmablasts"></a>
### Circulating plasmablast frequency

*Host measurement · First dictionary* · `hm.circulating-plasmablasts`

The number or proportion of plasmablasts in blood, in total or of a subset defined by a surface marker.

**Distinguish** — Binding antibody concentration

Broader concept · [Blood leukocyte subset counts](#hm.blood-leukocyte-subset-counts)

Evidence · [cvid-blasts](EVIDENCE.md#cvid-blasts) · [bela-blasts](EVIDENCE.md#bela-blasts) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma)

Prior inventory · [P02-H7](INVENTORY.md#p02-h7), [P05-H3](INVENTORY.md#p05-h3)

<a id="read.circulating-protein"></a>
### Circulating protein concentration

*Host measurement · Atlas draft* · `read.circulating-protein`

The level of a specified protein in serum, plasma or another blood fraction at a study visit.

**Distinguish** — A blood measurement combines contributions from different tissues, distribution and clearance. It cannot reliably identify the producing cell on its own.

Evidence · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [metcovid-injury](EVIDENCE.md#metcovid-injury) · [step-proteins](EVIDENCE.md#step-proteins) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [iron-markers](EVIDENCE.md#iron-markers) · [real-hlh-chemokine](EVIDENCE.md#real-hlh-chemokine)

<a id="read.terminal-complex"></a>
### Circulating terminal complement complex

*Host measurement · Atlas draft* · `read.terminal-complex`

A measured signal from assembled terminal complement components in a fluid sample.

**Distinguish** — The fluid signal can reflect prior activation. It cannot by itself quantify the remaining functional capacity of each pathway.

Also indexed under · Soluble C5b–9

Evidence · [dialysis-complex](EVIDENCE.md#dialysis-complex)

<a id="state.cirrhosis"></a>
### Cirrhosis

*Immune state · Atlas draft* · `state.cirrhosis`

A chronic condition with scarring and reorganization of liver tissue. Clinical series distinguish stable disease from an episode of acute deterioration.

**Distinguish** — Acute deterioration and acute-on-chronic liver failure are different study categories. Blood tests in these groups are not direct measurements of the liver.

Also indexed under · Liver cirrhosis · Decompensated cirrhosis

- Concept · [MONDO:0005155](https://purl.obolibrary.org/obo/MONDO_0005155) · cirrhosis of liver (2026-12-01, checked 2026-12-27)

Clinical settings · [Acute deterioration of cirrhosis](SETTINGS.md#cirrhosis)

Questions · [Patient cells and donor cells](ATLAS.md#cirrhosis-uptake)

Evidence · [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) · [liver-uptake-course](EVIDENCE.md#liver-uptake-course) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay) · [liver-plasma-followup](EVIDENCE.md#liver-plasma-followup)

<a id="mol.mhci"></a>
### Class I histocompatibility molecule

*Molecule or complex · Atlas draft* · `mol.mhci`

A molecule that displays peptide fragments on many human cell types for recognition by CD8 T cells.

**Distinguish** — A particular peptide on one HLA form cannot stand in for antigen presentation in general.

Also indexed under · MHC I · HLA class I · HLA-A

- Concept · [GO:0042612](https://www.ebi.ac.uk/QuickGO/term/GO:0042612) · MHC class I protein complex (2026-07-26, checked 2026-12-27)

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing)

Evidence · [cross-skin](EVIDENCE.md#cross-skin) · [melanoma-recall](EVIDENCE.md#melanoma-recall) · [melanoma-pair](EVIDENCE.md#melanoma-pair)

<a id="event.measles-syndrome"></a>
### Clinical case of measles

*Clinical event · Atlas draft* · `event.measles-syndrome`

An illness meeting the clinical case definition in the report.

**Distinguish** — Case ascertainment from symptoms during an outbreak can differ from laboratory confirmation.

Evidence · [measles-donors](EVIDENCE.md#measles-donors)

<a id="event.hbv-illness"></a>
### Clinical hepatitis B or chronic infection

*Clinical event · Atlas draft* · `event.hbv-illness`

Follow-up for symptomatic hepatitis or persistent infection in people with an earlier serologic finding.

**Distinguish** — First detection of a core antibody is a different endpoint.

Evidence · [alaska-disease](EVIDENCE.md#alaska-disease)

<a id="ev.clinical-malaria"></a>
### Clinical malaria (fever plus parasitaemia)

*Clinical event · First dictionary* · `ev.clinical-malaria`

An episode of fever, measured or reported, together with malaria parasites seen in blood.

**Distinguish** — Asymptomatic parasitaemia; a fever of another cause with incidental parasitaemia; Uncomplicated malaria

Also indexed under · Clinical malaria (trial)

Source wording · COSTOP: fever, present or reported for the previous 2 weeks, plus parasites on microscopy; no density threshold \[C2-O1\]

Broader concept · [Malaria](#ev.malaria)

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial) · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort) · [Inflammation during preventive care](ATLAS.md#inflammation-followup) · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

Evidence · [costop-malaria](EVIDENCE.md#costop-malaria) · [rtss-clinical](EVIDENCE.md#rtss-clinical) · [rtss-severe](EVIDENCE.md#rtss-severe) · [junju-mbc-event](EVIDENCE.md#junju-mbc-event) · [junju-ab-event](EVIDENCE.md#junju-ab-event) · [uganda-illness](EVIDENCE.md#uganda-illness) · [costop-episodes](EVIDENCE.md#costop-episodes) · [costop-first](EVIDENCE.md#costop-first)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [C2-O5](INVENTORY.md#c2-o5)

<a id="read.mayo-remission"></a>
### Clinical remission in ulcerative colitis

*Host measurement · Atlas draft* · `read.mayo-remission`

A trial category that combines symptoms and clinical assessment with findings at endoscopy. VARSITY required a total Mayo score of 2 or less and every component at most 1.

**Distinguish** — Permission to continue another treatment is part of the definition. Remission after stopping steroids uses a different denominator.

Also indexed under · Mayo clinical remission · Corticosteroid-free remission

Questions · [Definitions of remission](ATLAS.md#bowel-remission)

Evidence · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal)

<a id="ev.clinically-documented-infection"></a>
### Clinically documented infection

*Clinical event · First dictionary* · `ev.clinically-documented-infection`

An infection diagnosed on clinical findings and recorded as such.

**Distinguish** — Episode as unit of count; Organism-confirmed infection

Source wording · COCHRANE-2026-HAEM-IG: counted as participants with at least one \[P05-P14\] \| RAANANI-2009-META: definition and unit not stated in the abstract \[P05-P15\]

Broader concept · [Any infection](#ev.infection-any)

Evidence · [sepsis-secondary](EVIDENCE.md#sepsis-secondary) · [icu-secondary](EVIDENCE.md#icu-secondary) · [saliva-disease](EVIDENCE.md#saliva-disease) · [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier) · [ig-meta-current](EVIDENCE.md#ig-meta-current) · [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant)

Prior inventory · [P05-P14](INVENTORY.md#p05-p14), [P05-P15](INVENTORY.md#p05-p15)

<a id="ev.clinically-important-herpesviral-infection"></a>
### Clinically important herpesviral infection

*Clinical event · First dictionary* · `ev.clinically-important-herpesviral-infection`

A combined adverse-event outcome that counts eczema herpeticum and herpes zoster and leaves out other herpesviral terms such as oral herpes.

**Distinguish** — Eczema herpeticum; Herpes zoster

Source wording · Adult seven-trial pool: combined preferred terms for eczema herpeticum or herpes zoster (ESM Table E2) \[P03-P6\]

Broader concept · [Herpesviral infection, any](#ev.herpesviral-infection-total)

Questions · [Viral events in eczema](ATLAS.md#skin-viral)

Evidence · [ad-pool-composite](EVIDENCE.md#ad-pool-composite)

Prior inventory · [P03-P6](INVENTORY.md#p03-p6)

<a id="event.infected-ulcer"></a>
### Clinically infected diabetic foot ulcer

*Clinical event · Atlas draft* · `event.infected-ulcer`

An ulcer of the foot in a person with diabetes that meets clinical criteria for infection in the study setting.

**Distinguish** — The initial diagnosis, the presence of an organism, later wound closure and recurrence of the ulcer are separate observations.

Also indexed under · Infected foot ulcer · Diabetic foot infection

Clinical settings · [An established foot ulcer in diabetes](SETTINGS.md#diabetic-ulcer)

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [ulcer-elastase](EVIDENCE.md#ulcer-elastase) · [ulcer-healing](EVIDENCE.md#ulcer-healing) · [ulcer-competing](EVIDENCE.md#ulcer-competing) · [ulcer-recurrence](EVIDENCE.md#ulcer-recurrence) · [ulcer-amputation](EVIDENCE.md#ulcer-amputation) · [ulcer-death](EVIDENCE.md#ulcer-death)

<a id="read.clone"></a>
### Clonal overlap

*Host measurement · Atlas draft* · `read.clone`

The share of sampled cell lineages detected in two sets, using a specified definition of relatedness and reference set.

**Distinguish** — The direction of the denominator matters. Shared lineage does not establish movement of the same cell.

Also indexed under · Clonotype · B-cell clone

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

Evidence · [node-binding](EVIDENCE.md#node-binding) · [node-overlap](EVIDENCE.md#node-overlap) · [node-persistence](EVIDENCE.md#node-persistence) · [node-affinity](EVIDENCE.md#node-affinity) · [melanoma-pair](EVIDENCE.md#melanoma-pair) · [node-all-lineages](EVIDENCE.md#node-all-lineages) · [node-t-overlap](EVIDENCE.md#node-t-overlap)

<a id="read.clonotype"></a>
### Clonotype frequency

*Host measurement · Atlas draft* · `read.clonotype`

The fraction of sampled receptor sequences or cells that meet a study’s definition of a shared receptor.

**Distinguish** — The denominator may be reads, distinct sequences, sampled cells or a selected antigen-binding subset. Paired chains can give a different assignment.

Also indexed under · TCR repertoire

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones) · [From effector to memory state](ATLAS.md#effector-memory) · [Sustaining antibody production](ATLAS.md#secretion-persistence) · [Immune recall across older age groups](ATLAS.md#zoster-older)

Evidence · [node-overlap](EVIDENCE.md#node-overlap) · [tcr-expansion](EVIDENCE.md#tcr-expansion) · [tcr-specificity](EVIDENCE.md#tcr-specificity) · [tcr-contraction](EVIDENCE.md#tcr-contraction) · [vz-diversity](EVIDENCE.md#vz-diversity) · [graft-repertoire](EVIDENCE.md#graft-repertoire) · [tcell-memory-share](EVIDENCE.md#tcell-memory-share) · [tcell-state](EVIDENCE.md#tcell-state) · [marrow-clones](EVIDENCE.md#marrow-clones) · [measles-bcells](EVIDENCE.md#measles-bcells) · [adult-overlap](EVIDENCE.md#adult-overlap) · [flu-age-clones](EVIDENCE.md#flu-age-clones) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [zoe-clones](EVIDENCE.md#zoe-clones)

<a id="ev.clostridial-infections-hlt"></a>
### Clostridial infections (coded high-level term)

*Clinical event · First dictionary* · `ev.clostridial-infections-hlt`

A grouping in an adverse-event coding dictionary that gathers several preferred terms for infections with clostridial species, of which Clostridioides difficile infection is one.

**Distinguish** — Clostridioides difficile infection; C. difficile adverse-event or diagnosis code

Also indexed under · "Clostridial infections"

Source wording · GEMINI programme: MedDRA high-level term grouping several adverse-event terms (Colombel 2017) \[P02-P7\]

Evidence · [gemini-clostridial](EVIDENCE.md#gemini-clostridial)

Prior inventory · [P02-P7](INVENTORY.md#p02-p7)

<a id="og.clostridioides-difficile"></a>
### Clostridioides difficile

*Organism or syndrome · First dictionary* · `og.clostridioides-difficile`

A spore-forming, toxin-producing bacterium of the gut that causes diarrhoea and colitis. Formerly named Clostridium difficile.

**Distinguish** — Clostridioides difficile infection; C. difficile test positivity

Also indexed under · C. difficile · C diff · Clostridium difficile

Questions · [Intestinal inflammation](ATLAS.md#gut-regulation) · [Carriage and symptomatic illness](ATLAS.md#bowel-detection) · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

Evidence · [P02-P1](EVIDENCE.md#p02-p1) · [P02-P3](EVIDENCE.md#p02-p3) · [uc-detection](EVIDENCE.md#uc-detection) · [checkpoint-cdi](EVIDENCE.md#checkpoint-cdi) · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap) · [checkpoint-recurrence](EVIDENCE.md#checkpoint-recurrence) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [bowel-weighting](EVIDENCE.md#bowel-weighting) · [bowel-sweden](EVIDENCE.md#bowel-sweden)

Prior inventory · [P02-P1](INVENTORY.md#p02-p1), [P02-P2](INVENTORY.md#p02-p2), [P02-P3](INVENTORY.md#p02-p3), [P02-P5](INVENTORY.md#p02-p5), [P02-P6](INVENTORY.md#p02-p6), [P02-P8](INVENTORY.md#p02-p8), [P02-C1](INVENTORY.md#p02-c1), [P02-P9](INVENTORY.md#p02-p9), [P02-P10](INVENTORY.md#p02-p10), [P02-C2](INVENTORY.md#p02-c2), [P02-C3](INVENTORY.md#p02-c3)

<a id="ev.c-difficile-infection"></a>
### Clostridioides difficile infection

*Clinical event · First dictionary* · `ev.c-difficile-infection`

Illness attributed to Clostridioides difficile: a positive stool test together with diarrhoea or another clinical sign. Sources differ on the test and on what stands for the illness.

**Distinguish** — C. difficile test positivity; Colonization or carriage; C. difficile adverse-event or diagnosis code

Also indexed under · CDI

Source wording · Xu and Xie 2026 Shengjing cohort: positive test plus diarrhoea 3 or more times a day \[P02-P8\] \| Dalal 2023 Boston cohort: positive toxin or toxigenic PCR plus a treatment prescription \[P02-P5\] \| Li 2025 four-hospital vedolizumab cohort: symptoms plus a positive toxin test, toxigenic organism or pseudomembranous colitis \[P02-P10\]

Questions · [Carriage and symptomatic illness](ATLAS.md#bowel-detection)

Evidence · [P02-P1](EVIDENCE.md#p02-p1) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [bowel-weighting](EVIDENCE.md#bowel-weighting)

Prior inventory · [P02-P1](INVENTORY.md#p02-p1), [P02-P5](INVENTORY.md#p02-p5), [P02-P8](INVENTORY.md#p02-p8), [P02-C1](INVENTORY.md#p02-c1), [P02-P10](INVENTORY.md#p02-p10), [P02-C2](INVENTORY.md#p02-c2)

<a id="ev.cmv-blood"></a>
### CMV detected in blood

*Clinical event · Atlas draft* · `ev.cmv-blood`

A study-defined blood result indicating current cytomegalovirus infection or reactivation. The threshold, test and follow-up time belong with the observation.

**Distinguish** — Blood detection can occur without symptoms or tissue disease. A cellular immune response to CMV antigens is a different test.

Also indexed under · CMV DNAemia · CMV viremia

Broader concept · [Cytomegalovirus](#og.cytomegalovirus)

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy) · [Blood testing after lung transplantation](ATLAS.md#lung-cmv) · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [A treatment name across three transplant studies](ATLAS.md#graft-regimen)

Evidence · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [cmv-clearance-first](EVIDENCE.md#cmv-clearance-first) · [cmv-maintained](EVIDENCE.md#cmv-maintained) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [bela-surveillance](EVIDENCE.md#bela-surveillance) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) · [lung-five-month](EVIDENCE.md#lung-five-month) · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test) · [srl-antigen](EVIDENCE.md#srl-antigen) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-cmv](EVIDENCE.md#tac-cmv)

<a id="event.cmv-reported"></a>
### CMV infection as reported by a study

*Clinical event · Atlas draft* · `event.cmv-reported`

An episode identified as cytomegalovirus infection using the reporting study’s own criteria.

**Distinguish** — A pooled report can combine several definitions. Read detection, a treatment decision and organ disease separately when possible.

Questions · [Control of acute graft-versus-host disease](ATLAS.md#acute-gvhd)

Evidence · [bela-pooled](EVIDENCE.md#bela-pooled) · [lung-strategy](EVIDENCE.md#lung-strategy) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation) · [srl-recurrence](EVIDENCE.md#srl-recurrence) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs)

<a id="event.cmv-treated"></a>
### CMV reactivation requiring treatment

*Clinical event · Atlas draft* · `event.cmv-treated`

An episode of cytomegalovirus reactivation for which the care team started antiviral treatment under the study’s definition.

**Distinguish** — Treatment practices can vary by center. Detection in blood, a treatment decision and organ disease can give different event counts.

Also indexed under · Treated CMV reactivation

Questions · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs)

Evidence · [cmv-format-course](EVIDENCE.md#cmv-format-course) · [allo-first](EVIDENCE.md#allo-first) · [allo-repeat](EVIDENCE.md#allo-repeat)

<a id="event.cmv-syndrome"></a>
### CMV syndrome

*Clinical event · Atlas draft* · `event.cmv-syndrome`

A study-defined illness combining evidence of cytomegalovirus infection with a specified set of clinical or laboratory findings.

**Distinguish** — Check whether the denominator includes all recipients or only people with clinical signs. Organ involvement may be assessed separately.

Also indexed under · Cytomegalovirus syndrome

Questions · [One trial, several CMV definitions](ATLAS.md#transplant-reporting)

Evidence · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome)

<a id="read.cmv-spot"></a>
### CMV-specific interferon ELISpot

*Host measurement · Atlas draft* · `read.cmv-spot`

A cellular test of the interferon gamma response to CMV antigens that counts responding cells as spots.

**Distinguish** — The number of responding cells and the concentration of released interferon have different denominators. A trial of test-guided care evaluates a strategy.

Also indexed under · T-Track CMV

Broader concept · [CMV-specific interferon release assay](#read.cmv)

Questions · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy) · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)

Evidence · [transfer-frequency](EVIDENCE.md#transfer-frequency) · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [cmv-format](EVIDENCE.md#cmv-format) · [allo-later-cells](EVIDENCE.md#allo-later-cells) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement) · [lung-dual-test](EVIDENCE.md#lung-dual-test)

<a id="read.cmv"></a>
### CMV-specific interferon release assay

*Host measurement · Atlas draft* · `read.cmv`

A family of blood tests measuring the interferon response to cytomegalovirus antigens. Assays differ in the cells, response units and interpretation they support.

**Distinguish** — Indeterminate results differ from negative results. The tests do not diagnose CMV disease, and the same label across assays need not imply the same cutoff.

Also indexed under · CMV-CMI · CMV-specific cellular immunity

Questions · [Cell response and later disease](ATLAS.md#transplant-response) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

Evidence · [cmv-reactivity](EVIDENCE.md#cmv-reactivity) · [cmv-disease](EVIDENCE.md#cmv-disease) · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component)

<a id="pt.cotrimoxazole-prophylaxis"></a>
### Co-trimoxazole prophylaxis

*Perturbation · First dictionary* · `pt.cotrimoxazole-prophylaxis`

The antimicrobial co-trimoxazole taken continuously to prevent infections, as in people with HIV. It acts on bacteria and on some fungi and parasites, not on the host immune system.

**Distinguish** — co-trimoxazole given to treat an infection

Broader concept · [Antimicrobial chemoprophylaxis](#pt.antimicrobial-chemoprophylaxis)

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-pt.cotrimoxazole-prophylaxis)

Clinical settings · [Continuing prevention during antiretroviral therapy](SETTINGS.md#hiv-prevention)

Questions · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

Evidence · [costop-primary](EVIDENCE.md#costop-primary) · [costop-inflammation](EVIDENCE.md#costop-inflammation) · [costop-malaria](EVIDENCE.md#costop-malaria) · [costop-episodes](EVIDENCE.md#costop-episodes) · [costop-first](EVIDENCE.md#costop-first) · [costop-small](EVIDENCE.md#costop-small) · [costop-fabp](EVIDENCE.md#costop-fabp)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [C2-O3](INVENTORY.md#c2-o3), [C2-O4](INVENTORY.md#c2-o4), [C2-O5](INVENTORY.md#c2-o5)

<a id="read.cognition"></a>
### Cognitive function assessment

*Host measurement · Atlas draft* · `read.cognition`

A structured assessment of mental abilities, sometimes supplemented by a proxy report when direct testing is not possible.

**Distinguish** — Reported difficulty with memory or concentration is important in its own right and may differ from performance on a cognitive test.

Questions · [Independence after sepsis](ATLAS.md#sepsis-recovery)

Evidence · [sepsis-cognitive](EVIDENCE.md#sepsis-cognitive)

<a id="read.procollagen"></a>
### Collagen formation marker

*Host measurement · Atlas draft* · `read.procollagen`

A fragment released during processing of a collagen precursor, measured as an indirect index of matrix production.

**Distinguish** — Local concentration depends on production and removal. It does not measure tensile strength, collagen architecture or wound closure.

Also indexed under · PINP · PIIINP · Procollagen propeptide

Evidence · [oulu-collagen](EVIDENCE.md#oulu-collagen)

<a id="site.colon"></a>
### Colon

*Tissue or compartment · Atlas draft* · `site.colon`

The large bowel between the small intestine and rectum, with its own epithelial and immune populations.

**Distinguish** — Evidence from the colon need not describe the duodenum or ileum.

Also indexed under · Colonic mucosa · Large bowel

- Concept · [UBERON:0001155](https://purl.obolibrary.org/obo/UBERON_0001155) · colon (2026-11-05, checked 2026-12-27)

Questions · [Definitions of remission](ATLAS.md#bowel-remission) · [Carriage and symptomatic illness](ATLAS.md#bowel-detection)

Evidence · [bowel-epithelium](EVIDENCE.md#bowel-epithelium) · [bowel-immune](EVIDENCE.md#bowel-immune) · [varsity-early](EVIDENCE.md#varsity-early) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal) · [bowel-b-cells](EVIDENCE.md#bowel-b-cells) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [varsity-both](EVIDENCE.md#varsity-both) · [uniti-biopsy](EVIDENCE.md#uniti-biopsy) · [stardust-ulcers](EVIDENCE.md#stardust-ulcers)

<a id="ev.colonization-or-carriage"></a>
### Colonization or carriage

*Clinical event · First dictionary* · `ev.colonization-or-carriage`

An organism detected in a person who does not have the illness it can cause.

**Distinguish** — Clostridioides difficile infection; C. difficile test positivity; Non-tuberculous mycobacterial infection or disease; Staphylococcus aureus abundance on skin

Also indexed under · Colonization, carriage · NTM infection; NTM disease; colonization

Source wording · Xu and Xie 2026 Shengjing cohort: positive C. difficile test with diarrhoea fewer than 3 times a day \[P02-P8\] \| Clayton 2009 and Allegretti 2026 studies: toxigenic C. difficile in stool of people in remission (Clayton); detected in people without symptoms prompting a test (Allegretti) \[P02-C1, P02-C3\] \| IDSA-2026-IMMUNOMODULATORS: reports may not separate active NTM disease from colonization \[introduction manuscript, page 4\]

Broader concept · [Organism detection without clinical criteria](#ev.organism-detection)

Questions · [Carriage and clinical disease](ATLAS.md#skin-carriage)

Evidence · [dermatitis-carriage](EVIDENCE.md#dermatitis-carriage) · [saliva-carriage](EVIDENCE.md#saliva-carriage) · [pcd-baseline](EVIDENCE.md#pcd-baseline) · [pcd-state](EVIDENCE.md#pcd-state) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested)

Prior inventory · [P02-P8](INVENTORY.md#p02-p8), [P02-C1](INVENTORY.md#p02-c1), [P02-P10](INVENTORY.md#p02-p10), [P02-C3](INVENTORY.md#p02-c3)

<a id="is.common-variable-immunodeficiency"></a>
### Common variable immunodeficiency

*Immune state · First dictionary* · `is.common-variable-immunodeficiency`

An inborn antibody deficiency with low IgG, low IgA or IgM, and a poor antibody response to vaccines, usually diagnosed after early childhood.

**Distinguish** — X-linked agammaglobulinaemia

Also indexed under · CVID

Broader concept · [Inborn antibody deficiency](#is.inborn-antibody-deficiency)

- Concept · [MONDO:0015517](https://purl.obolibrary.org/obo/MONDO_0015517) · common variable immunodeficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Predominantly antibody deficiencies](CONDITIONS.md#dx-is.common-variable-immunodeficiency)

Clinical settings · [Primary antibody deficiencies and replacement](SETTINGS.md#pad)

Questions · [Structure and output in antibody deficiency](ATLAS.md#node-output) · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Persistence in blood](ATLAS.md#b-cell-memory)

Evidence · [cvid-serology](EVIDENCE.md#cvid-serology) · [cvid-tcells](EVIDENCE.md#cvid-tcells) · [cvid-blasts](EVIDENCE.md#cvid-blasts) · [cvid-memory](EVIDENCE.md#cvid-memory) · [cvid-diary](EVIDENCE.md#cvid-diary) · [cvid-viral](EVIDENCE.md#cvid-viral) · [cvid-bacteria](EVIDENCE.md#cvid-bacteria) · [xla-followup](EVIDENCE.md#xla-followup) · [xla-pneumonia](EVIDENCE.md#xla-pneumonia) · [xla-periods](EVIDENCE.md#xla-periods) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [pad-serology](EVIDENCE.md#pad-serology) · [pad-cellular](EVIDENCE.md#pad-cellular) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [vienna-new](EVIDENCE.md#vienna-new) · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion) · [node-cvid-structure](EVIDENCE.md#node-cvid-structure) · [node-cvid-plasma](EVIDENCE.md#node-cvid-plasma) · [node-cvid-detection](EVIDENCE.md#node-cvid-detection)

Prior inventory · [P05-P2](INVENTORY.md#p05-p2), [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4), [P05-P12](INVENTORY.md#p05-p12), [P05-H2](INVENTORY.md#p05-h2), [P05-H3](INVENTORY.md#p05-h3), [P05-H4](INVENTORY.md#p05-h4), [P05-H7](INVENTORY.md#p05-h7), [P05-H8](INVENTORY.md#p05-h8)

<a id="da.competing-risks-analysis"></a>
### Competing-risks analysis

*Design or analysis term · First dictionary* · `da.competing-risks-analysis`

A time-to-event analysis that treats another event, which would prevent the event of interest, as a competing outcome and not as censoring.

**Distinguish** — a Kaplan-Meier estimate that censors people at the competing event

Evidence · [P01-P6](EVIDENCE.md#p01-p6) · [P05-P6](EVIDENCE.md#p05-p6) · [ulcer-competing](EVIDENCE.md#ulcer-competing)

Prior inventory · [P01-P6](INVENTORY.md#p01-p6), [P05-P6](INVENTORY.md#p05-p6)

<a id="mol.complement"></a>
### Complement

*Molecule or complex · Atlas draft* · `mol.complement`

A set of circulating and tissue proteins involved in marking and clearing material and in inflammatory signaling.

**Distinguish** — A measured protein concentration is different from pathway function or deposition on a specific target.

Also indexed under · Complement proteins

- Related process · [GO:0006956](https://www.ebi.ac.uk/QuickGO/term/GO:0006956) · complement activation (2026-07-26, checked 2026-12-27) · This identifier describes activation of the system. It does not identify a single component.

Questions · [Removal of dying cells](ATLAS.md#clearing-debris)

Evidence · [uptake-serum](EVIDENCE.md#uptake-serum) · [complex-blood](EVIDENCE.md#complex-blood) · [complex-spleen](EVIDENCE.md#complex-spleen) · [dying-coat](EVIDENCE.md#dying-coat) · [dying-uptake](EVIDENCE.md#dying-uptake) · [complement-uptake](EVIDENCE.md#complement-uptake) · [dialysis-complex](EVIDENCE.md#dialysis-complex) · [dialysis-capacity](EVIDENCE.md#dialysis-capacity) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity) · [sa-fc-disease](EVIDENCE.md#sa-fc-disease)

<a id="mol.c1q"></a>
### Complement C1q

*Molecule or complex · Atlas draft* · `mol.c1q`

A recognition component of the classical complement pathway. Human studies also examine it in the handling of dying cells.

**Distinguish** — A low level during inflammation and a constitutional deficiency have different interpretations.

Also indexed under · C1q

- Concept · [GO:0062167](https://www.ebi.ac.uk/QuickGO/term/GO:0062167) · complement component C1q complex (2026-07-26, checked 2026-12-27)

Questions · [Coating and engulfment](ATLAS.md#coat-and-ingest) · [Complement recovery after transplantation](ATLAS.md#c1q-function)

Evidence · [complement-uptake](EVIDENCE.md#complement-uptake) · [c1q-history](EVIDENCE.md#c1q-history) · [c1q-classical](EVIDENCE.md#c1q-classical) · [c1q-recovery](EVIDENCE.md#c1q-recovery)

<a id="mol.c3"></a>
### Complement C3

*Molecule or complex · Atlas draft* · `mol.c3`

A circulating protein from which several fragments are generated during complement activation. Some fragments can remain bound to a surface.

**Distinguish** — Protein concentration, production of fragments and coating of a surface cannot be inferred from one another.

Also indexed under · C3 · complement component 3

- Encoding gene · [HGNC:1318](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1318) · C3 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01024
- Human protein · [UniProtKB:P01024](https://www.uniprot.org/uniprotkb/P01024/entry) · Complement C3 (Reviewed human record, checked 2026-12-27) · paired with HGNC:1318

Questions · [Coating and engulfment](ATLAS.md#coat-and-ingest)

Evidence · [dying-coat](EVIDENCE.md#dying-coat) · [complement-uptake](EVIDENCE.md#complement-uptake)

<a id="mol.c4"></a>
### Complement C4

*Molecule or complex · Atlas draft* · `mol.c4`

A component of the classical and lectin pathways of complement activation.

**Distinguish** — A circulating C4 concentration is different from C1 inhibitor activity and whole-pathway functional capacity.

- Example gene · [HGNC:1323](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1323) · C4A (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P0C0L4 · Encodes the linked example P0C0L4.
- Example gene · [HGNC:1324](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1324) · C4B (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P0C0L5 · Encodes the linked example P0C0L5.
- Example protein · [UniProtKB:P0C0L4](https://www.uniprot.org/uniprotkb/P0C0L4/entry) · Complement C4-A (Reviewed human record, checked 2026-12-27) · paired with HGNC:1323 · A human C4 form. A total concentration need not distinguish gene products or copy number.
- Example protein · [UniProtKB:P0C0L5](https://www.uniprot.org/uniprotkb/P0C0L5/entry) · Complement C4-B (Reviewed human record, checked 2026-12-27) · paired with HGNC:1324 · A human C4 form. A total concentration need not distinguish gene products or copy number.

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

Evidence · [hae-protein](EVIDENCE.md#hae-protein)

<a id="mol.c5"></a>
### Complement C5

*Molecule or complex · Atlas draft* · `mol.c5`

A protein whose cleavage generates products involved in signaling and assembly of the terminal complement complex.

**Distinguish** — A change in terminal activity does not specify the state of all preceding complement reactions.

Also indexed under · C5 · complement component 5

- Encoding gene · [HGNC:1331](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1331) · C5 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01031
- Human protein · [UniProtKB:P01031](https://www.uniprot.org/uniprotkb/P01031/entry) · Complement C5 (Reviewed human record, checked 2026-12-27) · paired with HGNC:1331

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

Evidence · [pnh-activity](EVIDENCE.md#pnh-activity) · [pnh-stable](EVIDENCE.md#pnh-stable) · [pnh-damage](EVIDENCE.md#pnh-damage)

<a id="read.complement-deposition"></a>
### Complement deposition

*Host measurement · Atlas draft* · `read.complement-deposition`

Detection of a complement component or fragment associated with a surface after a defined comparison.

**Distinguish** — A surface signal is distinct from a soluble product, uptake by a cell or completion of the entire pathway.

Evidence · [dying-coat](EVIDENCE.md#dying-coat) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity)

<a id="fn.terminal-complement"></a>
### Complete the terminal complement response

*Function · Atlas draft* · `fn.terminal-complement`

Assemble a membrane-associated complex after upstream complement activation.

**Distinguish** — A change in red cell breakdown and an infection event reflect different biological consequences of this system.

Broader concept · [F07](ATLAS.md#f07)

- Related structure · [GO:0005579](https://www.ebi.ac.uk/QuickGO/term/GO:0005579) · membrane attack complex (2026-07-26, checked 2026-12-27) · The structure is the product of a process. Soluble terminal complex assays have a different interpretation.

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

Evidence · [pnh-activity](EVIDENCE.md#pnh-activity)

<a id="design.concurrent-treatment"></a>
### Concurrent treatment exposure

*Design or analysis term · Atlas draft* · `design.concurrent-treatment`

Amount or duration of another treatment received during observation of the main intervention.

**Distinguish** — Subsequent care can differ between randomized groups. Its effect cannot be separated by interpreting the assignment as a comparison of single agents.

Also indexed under · Co-treatment · Concomitant therapy

Evidence · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [petite-coexposure](EVIDENCE.md#petite-coexposure)

<a id="ev.herpes-zoster-confirmed"></a>
### Confirmed herpes zoster

*Clinical event · First dictionary* · `ev.herpes-zoster-confirmed`

A suspected case of herpes zoster that met a stated confirmation rule: a laboratory test for the virus, review by a committee of physicians, or defined clinical criteria.

**Distinguish** — a suspected case; Investigator-reported herpes zoster; Postherpetic neuralgia

Also indexed under · Confirmed shingles

Source wording · ZOE-HSCT: a suspected case confirmed either by PCR or by the HZ Ascertainment Committee of physicians with HZ expertise \[P04-P1\] \| V212-001: confirmed by skin lesion PCR if available or by a masked committee's adjudication of the clinical description \[P04-P9\] \| Hall 2026: confirmed episode "defined by clinical and/or molecular criteria" \[P04-P11\]

Broader concept · [Herpes zoster](#ev.herpes-zoster)

Questions · [Who counts as a case?](ATLAS.md#zoster-populations) · [Immune recall across older age groups](ATLAS.md#zoster-older)

Evidence · [P04-P1](EVIDENCE.md#p04-p1) · [P04-H6](EVIDENCE.md#p04-h6) · [sps-zoster](EVIDENCE.md#sps-zoster) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-review](EVIDENCE.md#zoe-review) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-course](EVIDENCE.md#zoe-course) · [zoe-donor](EVIDENCE.md#zoe-donor) · [v212-zoster](EVIDENCE.md#v212-zoster) · [v212-cancer-illness](EVIDENCE.md#v212-cancer-illness) · [zoe-fifty](EVIDENCE.md#zoe-fifty) · [zoe-seventy](EVIDENCE.md#zoe-seventy)

Prior inventory · [P04-P1](INVENTORY.md#p04-p1), [P04-P2](INVENTORY.md#p04-p2), [P04-P3](INVENTORY.md#p04-p3), [P04-P5](INVENTORY.md#p04-p5), [P04-P6](INVENTORY.md#p04-p6), [P04-P7](INVENTORY.md#p04-p7), [P04-P9](INVENTORY.md#p04-p9), [P04-P11](INVENTORY.md#p04-p11), [P04-C1](INVENTORY.md#p04-c1), [P04-H6](INVENTORY.md#p04-h6)

<a id="state.congenital-asplenia"></a>
### Congenital asplenia

*Immune state · Atlas draft* · `state.congenital-asplenia`

Absence of the spleen from birth. Some study groups also include people with severely impaired splenic function from birth.

**Distinguish** — The isolated diagnosis excludes associated malformations under study-specific criteria. Check how investigators assessed anatomy, function and relatives.

Also indexed under · Isolated congenital asplenia · ICA

- Example · [MONDO:0010066](https://purl.obolibrary.org/obo/MONDO_0010066) · familial isolated congenital asplenia (2026-12-01, checked 2026-12-27) · The clinical series includes relatives and sporadic cases. The broader atlas term also indexes congenital absence without a documented family history.

IUIS 2026 · [Intrinsic and innate immunity](CONDITIONS.md#dx-state.congenital-asplenia)

Clinical settings · [Congenital absence of the spleen](SETTINGS.md#congenital-asplenia)

Questions · [Antibody responses with an absent spleen](ATLAS.md#splenic-origins)

Evidence · [spleen-hib-birth](EVIDENCE.md#spleen-hib-birth) · [spleen-hib-infant](EVIDENCE.md#spleen-hib-infant) · [spleen-ica-history](EVIDENCE.md#spleen-ica-history)

<a id="state.athymia"></a>
### Congenital athymia

*Immune state · Atlas draft* · `state.athymia`

Developmental absence of effective thymic tissue, with very limited generation of new T cells. Several genetic or developmental conditions can underlie it.

**Distinguish** — The complete form of DiGeorge syndrome is one presentation. Many people with a 22q11.2 deletion retain some thymic function.

Also indexed under · complete DiGeorge syndrome · complete DiGeorge anomaly · cDGS

IUIS 2026 · [Combined deficiencies with other features](CONDITIONS.md#dx-state.athymia)

Clinical settings · [Severe combined immunodeficiency and congenital athymia](SETTINGS.md#tcell-development)

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

Evidence · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-illness](EVIDENCE.md#thymus-illness) · [thymus-survival](EVIDENCE.md#thymus-survival) · [thymus-early-deaths](EVIDENCE.md#thymus-early-deaths) · [thymus-age](EVIDENCE.md#thymus-age) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [thymus-europe-deaths](EVIDENCE.md#thymus-europe-deaths)

<a id="da.human-exposure"></a>
### Controlled human exposure study

*Design or analysis term · Atlas draft* · `da.human-exposure`

A study in volunteers in which the exposure under study is assigned and the response is followed. Findings here summarize published aggregate observations.

**Distinguish** — Illness following the assigned exposure belongs to HOST. Illness encountered naturally in a separate follow-up belongs to PATHOGEN.

Also indexed under · Controlled human challenge · Human infection study

Evidence · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [bronchial-sub](EVIDENCE.md#bronchial-sub) · [bronchial-symptoms](EVIDENCE.md#bronchial-symptoms) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [rsv-challenge-illness](EVIDENCE.md#rsv-challenge-illness) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b)

<a id="pt.conventional-systemic-immunosuppressant"></a>
### Conventional systemic immunosuppressant

*Perturbation · First dictionary* · `pt.conventional-systemic-immunosuppressant`

A broadly acting immunosuppressive drug taken by mouth or injection, such as ciclosporin or methotrexate, as distinct from an agent with a single molecular target.

**Distinguish** — Targeted immunomodulatory drug

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-pt.conventional-systemic-immunosuppressant)

Evidence · [barrier-granada](EVIDENCE.md#barrier-granada) · [ad-records](EVIDENCE.md#ad-records)

Prior inventory · [P03-H11](INVENTORY.md#p03-h11), [P03-P12](INVENTORY.md#p03-p12)

<a id="hm.tst-igra-conversion"></a>
### Conversion of a tuberculosis immune test

*Host measurement · First dictionary* · `hm.tst-igra-conversion`

A tuberculin skin test or interferon gamma release assay that was negative at baseline and is positive at a later test. A change in an immune test, not proof of new infection.

**Distinguish** — new infection; Tuberculosis disease

Also indexed under · Conversion (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: a skin test or release assay negative at baseline and positive on follow-up during therapy (page 19) \[C3-O1\]

Prior inventory · [C3-O1](INVENTORY.md#c3-o1)

<a id="v2.early-response"></a>
### Coordinate an early inflammatory response

*Study distinction · Second dictionary* · `v2.early-response`

Changes in cell activity and soluble signals before or early in illness, assessed within a named compartment and time window.

**Distinguish** — A signature across different illnesses alone cannot identify the early response of an individual.

Questions · [Early inflammatory signals](ATLAS.md#early-signals)

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [flu27-groups](EVIDENCE.md#flu27-groups) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers) · [flu27-later](EVIDENCE.md#flu27-later) · [cold-nasal-time](EVIDENCE.md#cold-nasal-time)

Prior inventory · [P06-H1](INVENTORY.md#p06-h1), [P06-H2](INVENTORY.md#p06-h2), [P06-H3](INVENTORY.md#p06-h3), [P06-H4](INVENTORY.md#p06-h4), [P06-H5](INVENTORY.md#p06-h5), [P06-H7](INVENTORY.md#p06-h7)

<a id="da.correlate-of-protection-analysis"></a>
### Correlate of protection analysis

*Design or analysis term · First dictionary* · `da.correlate-of-protection-analysis`

An analysis within an intervention study that relates an immune marker measured after the intervention to later disease and estimates how much of the intervention's effect the marker accounts for.

**Distinguish** — immunogenicity (a group difference in a marker); a marker-to-risk association with no estimate of the effect explained, which is METHOD kind L3; an author statement that a response drives protection

Also indexed under · Correlate of protection assessment

Source wording · ZOE-HSCT: a separate analysis for which sera were taken from all participants, not reported (Stadtmauer 2021) \[P04-H3\] \| V212-001: a Cox model with the marker as covariate (Boeckh 2020) \[P04-H6\]

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts) · [Vaccine effect and immune markers](ATLAS.md#zoster-comparisons)

Evidence · [P04-H6](EVIDENCE.md#p04-h6) · [granzyme-later](EVIDENCE.md#granzyme-later) · [four-season-cases](EVIDENCE.md#four-season-cases) · [four-season-granzyme](EVIDENCE.md#four-season-granzyme) · [varicella-marker](EVIDENCE.md#varicella-marker) · [measles-donors](EVIDENCE.md#measles-donors) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker)

Prior inventory · [P04-H3](INVENTORY.md#p04-h3), [P04-H6](INVENTORY.md#p04-h6), [P04-H8](INVENTORY.md#p04-h8)

<a id="event.covid"></a>
### COVID-19

*Clinical event · Atlas draft* · `event.covid`

The clinical condition attributed to SARS-CoV-2. The recovery records start after a documented diagnosis.

**Distinguish** — Detection, illness, hospital admission, survival and recovery are different events.

Also indexed under · COVID · Coronavirus disease 2019 · SARS-CoV-2

Clinical settings · [Kidney recipients after COVID-19 diagnosis](SETTINGS.md#kidney-course) · [Health care work and community screening](SETTINGS.md#work-outbreak) · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course)

Questions · [The order of vaccination, testing and illness](ATLAS.md#thymic-booster) · [Changing innate responsiveness](ATLAS.md#trained-responses) · [Recovery after illness](ATLAS.md#clinical-recovery) · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

Evidence · [recovery-survival](EVIDENCE.md#recovery-survival) · [recovery-function](EVIDENCE.md#recovery-function) · [recovery-symptoms](EVIDENCE.md#recovery-symptoms) · [community-iga](EVIDENCE.md#community-iga) · [community-followup](EVIDENCE.md#community-followup) · [community-serum](EVIDENCE.md#community-serum) · [nkr-antibody](EVIDENCE.md#nkr-antibody) · [nkr-breakthrough](EVIDENCE.md#nkr-breakthrough) · [nkr-mortality](EVIDENCE.md#nkr-mortality) · [prime-covid](EVIDENCE.md#prime-covid) · [prime-admit](EVIDENCE.md#prime-admit) · [graft-mild](EVIDENCE.md#graft-mild) · [graft-acute](EVIDENCE.md#graft-acute) · [graft-course](EVIDENCE.md#graft-course) · [regain-three](EVIDENCE.md#regain-three) · [regain-later](EVIDENCE.md#regain-later) · [phosp-recovery](EVIDENCE.md#phosp-recovery) · [phosp-proteins](EVIDENCE.md#phosp-proteins) · [recovery-mortality](EVIDENCE.md#recovery-mortality) · [recovery-support](EVIDENCE.md#recovery-support) · [phosp-steroids](EVIDENCE.md#phosp-steroids) · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [metcovid-injury](EVIDENCE.md#metcovid-injury) · [metcovid-survival](EVIDENCE.md#metcovid-survival) · [metcovid-volume](EVIDENCE.md#metcovid-volume) · [renal-survivors](EVIDENCE.md#renal-survivors) · [renal-recall](EVIDENCE.md#renal-recall) · [renal-binding](EVIDENCE.md#renal-binding) · [clarity-admissions](EVIDENCE.md#clarity-admissions) · [vroom-hospital](EVIDENCE.md#vroom-hospital) · [thymic-cases](EVIDENCE.md#thymic-cases) · [thymic-support](EVIDENCE.md#thymic-support) · [good-clinical](EVIDENCE.md#good-clinical)

<a id="event.covid-grade"></a>
### COVID-19 clinical severity category

*Clinical event · Atlas draft* · `event.covid-grade`

An ordered description of illness among people with documented infection. In the Naples clinical series, category three or higher begins with moderate disease.

**Distinguish** — This is a comparison among diagnosed cases. It does not describe the probability of becoming infected.

Also indexed under · COVID-19 severity score

Evidence · [good-clinical](EVIDENCE.md#good-clinical)

<a id="pt.covid-vaccine"></a>
### COVID-19 vaccination

*Perturbation · Atlas draft* · `pt.covid-vaccine`

Immunization against COVID-19. Some comparisons include more than one vaccine platform.

**Distinguish** — A vaccine response, the subsequent detection of SARS-CoV-2 and hospitalization for COVID-19 each require a different denominator.

Also indexed under · SARS-CoV-2 vaccination

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.covid-vaccine)

Clinical settings · [Kidney failure and dialysis](SETTINGS.md#renal-replacement)

Questions · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response) · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance)

Evidence · [clarity-serology](EVIDENCE.md#clarity-serology) · [clarity-cell](EVIDENCE.md#clarity-cell) · [clarity-both](EVIDENCE.md#clarity-both) · [clarity-test](EVIDENCE.md#clarity-test) · [clarity-admissions](EVIDENCE.md#clarity-admissions) · [renal-care-binding](EVIDENCE.md#renal-care-binding) · [renal-care-matched](EVIDENCE.md#renal-care-matched) · [renal-care-later](EVIDENCE.md#renal-care-later) · [renal-care-december](EVIDENCE.md#renal-care-december) · [dci-binding](EVIDENCE.md#dci-binding) · [dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [dci-severe](EVIDENCE.md#dci-severe) · [imperial-response](EVIDENCE.md#imperial-response) · [imperial-repeats](EVIDENCE.md#imperial-repeats) · [imperial-illness](EVIDENCE.md#imperial-illness) · [imperial-levels](EVIDENCE.md#imperial-levels) · [vroom-interim](EVIDENCE.md#vroom-interim) · [vroom-binding](EVIDENCE.md#vroom-binding) · [vroom-later](EVIDENCE.md#vroom-later) · [vroom-activity](EVIDENCE.md#vroom-activity) · [vroom-flare](EVIDENCE.md#vroom-flare) · [vroom-infections](EVIDENCE.md#vroom-infections) · [vroom-hospital](EVIDENCE.md#vroom-hospital) · [berlin-activity](EVIDENCE.md#berlin-activity) · [rheum-conversion](EVIDENCE.md#rheum-conversion) · [rheum-activity](EVIDENCE.md#rheum-activity)

<a id="state.icu"></a>
### Critical illness

*Immune state · Atlas draft* · `state.icu`

An acute clinical state that may combine tissue injury, organ dysfunction, drug exposure and altered immunity.

**Distinguish** — Intensive care admission alone does not diagnose a specific immune defect.

Also indexed under · ICU · intensive care

Clinical settings · [Trauma and the early critical care course](SETTINGS.md#trauma) · [New infections during intensive care](SETTINGS.md#secondary) · [Survival, recovery and organ support after sepsis](SETTINGS.md#sepsis-course)

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Monocyte class II expression](ATLAS.md#monocyte-expression)

Evidence · [sepsis-output](EVIDENCE.md#sepsis-output) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [sepsis-secondary](EVIDENCE.md#sepsis-secondary) · [icu-output](EVIDENCE.md#icu-output) · [icu-secondary](EVIDENCE.md#icu-secondary) · [gm-expression](EVIDENCE.md#gm-expression) · [gm-ventilation](EVIDENCE.md#gm-ventilation) · [grid-acquisition](EVIDENCE.md#grid-acquisition) · [oulu-course](EVIDENCE.md#oulu-course) · [oulu-biopsy-followup](EVIDENCE.md#oulu-biopsy-followup) · [perfused-knee](EVIDENCE.md#perfused-knee) · [perfused-arm](EVIDENCE.md#perfused-arm) · [perfused-course](EVIDENCE.md#perfused-course) · [injury-timing](EVIDENCE.md#injury-timing) · [trauma-shock-a](EVIDENCE.md#trauma-shock-a) · [trauma-shock-b](EVIDENCE.md#trauma-shock-b) · [critical-sepsis](EVIDENCE.md#critical-sepsis)

<a id="is.crohns-disease"></a>
### Crohn's disease

*Immune state · First dictionary* · `is.crohns-disease`

Chronic inflammatory bowel disease in which inflammation can involve the full thickness of the wall at any part of the gut.

**Distinguish** — Ulcerative colitis

Broader concept · [Inflammatory bowel disease](#is.inflammatory-bowel-disease)

- Concept · [MONDO:0005011](https://purl.obolibrary.org/obo/MONDO_0005011) · Crohn disease (2026-12-01, checked 2026-12-27)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy) · [Chronic intestinal disease and tissue findings](SETTINGS.md#mucosal-history)

Questions · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy) · [What counts as mucosal healing?](ATLAS.md#crohn-monitoring)

Evidence · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [uniti-biopsy](EVIDENCE.md#uniti-biopsy) · [seavue-remission](EVIDENCE.md#seavue-remission) · [seavue-scope](EVIDENCE.md#seavue-scope) · [seavue-serious](EVIDENCE.md#seavue-serious) · [stardust-response](EVIDENCE.md#stardust-response) · [stardust-ulcers](EVIDENCE.md#stardust-ulcers) · [stardust-respiratory](EVIDENCE.md#stardust-respiratory) · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf)

Prior inventory · [P02-P6](INVENTORY.md#p02-p6), [P02-C1](INVENTORY.md#p02-c1), [P02-P10](INVENTORY.md#p02-p10), [P02-P11](INVENTORY.md#p02-p11), [P02-C2](INVENTORY.md#p02-c2), [P02-C3](INVENTORY.md#p02-c3)

<a id="read.cdai"></a>
### Crohn’s Disease Activity Index

*Host measurement · Atlas draft* · `read.cdai`

A clinical score combining symptoms, physical findings and other measurements in Crohn’s disease.

**Distinguish** — Improvement by a set number of points and remission below a threshold are different. Endoscopic response is assessed separately.

Also indexed under · CDAI

Questions · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy)

Evidence · [seavue-remission](EVIDENCE.md#seavue-remission) · [stardust-response](EVIDENCE.md#stardust-response)

<a id="state.caps"></a>
### Cryopyrin-associated periodic syndromes

*Immune state · Atlas draft* · `state.caps`

A group of inherited autoinflammatory conditions with recurrent or persistent inflammatory symptoms. Studies may include several phenotypes.

**Distinguish** — The combined spectrum and the cold-associated subgroup are different populations.

Also indexed under · CAPS

- Concept · [MONDO:0016168](https://purl.obolibrary.org/obo/MONDO_0016168) · cryopyrin-associated periodic syndrome (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Autoinflammatory disorders](CONDITIONS.md#dx-state.caps)

Clinical settings · [Inherited autoinflammatory syndromes](SETTINGS.md#periodic-fever)

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing) · [Control of inflammatory flares](ATLAS.md#fever-control)

Evidence · [cold-symptoms](EVIDENCE.md#cold-symptoms) · [cold-sites](EVIDENCE.md#cold-sites) · [cold-secretion](EVIDENCE.md#cold-secretion) · [caps-followup](EVIDENCE.md#caps-followup) · [caps-activity](EVIDENCE.md#caps-activity) · [caps-suspected](EVIDENCE.md#caps-suspected) · [caps-registry-crp](EVIDENCE.md#caps-registry-crp) · [caps-registry-serious](EVIDENCE.md#caps-registry-serious) · [fcas-registry-serious](EVIDENCE.md#fcas-registry-serious)

<a id="event.crypto-gut"></a>
### Cryptosporidium infection

*Organism or syndrome · Atlas draft* · `event.crypto-gut`

An infection with a protozoan parasite. Clinical studies can report gastrointestinal or biliary involvement or detection alone.

**Distinguish** — Keep detection, attributable organ disease and chronic injury separate.

Also indexed under · cryptosporidiosis

Evidence · [xhigm-parasite](EVIDENCE.md#xhigm-parasite)

<a id="mol.ctla4"></a>
### CTLA-4

*Molecule or complex · Atlas draft* · `mol.ctla4`

An inhibitory receptor expressed by activated T cells and regulatory T cells that interacts with costimulatory ligands.

**Distinguish** — Antibodies directed at the receptor and soluble CTLA-4 fusion proteins have different effects on cell interactions.

Also indexed under · CD152 · CTLA4

- Encoding gene · [HGNC:2505](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:2505) · CTLA4 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P16410
- Human protein · [UniProtKB:P16410](https://www.uniprot.org/uniprotkb/P16410/entry) · Cytotoxic T-lymphocyte protein 4 (Reviewed human record, checked 2026-12-27) · paired with HGNC:2505

Evidence · [ipi-icos](EVIDENCE.md#ipi-icos) · [bela-donor](EVIDENCE.md#bela-donor)

<a id="design.cumulative-risk"></a>
### Cumulative incidence with competing events

*Design or analysis term · Atlas draft* · `design.cumulative-risk`

Estimated probability that a given event occurs by a stated time when another event can prevent it from occurring.

**Distinguish** — A ratio of recorded cases to everyone randomized can differ from a time-based estimate. Check the time origin and handling of deaths, follow-up and transplant receipt.

Also indexed under · Cumulative incidence function · Competing risk

Evidence · [cord-expanded-risk](EVIDENCE.md#cord-expanded-risk) · [bmt0201-chronic](EVIDENCE.md#bmt0201-chronic) · [bmt0201-first](EVIDENCE.md#bmt0201-first)

<a id="state.ctcl"></a>
### Cutaneous T-cell lymphoma

*Immune state · Atlas draft* · `state.ctcl`

A group of malignancies involving T cells in the skin. Some clinical forms also involve circulating malignant cells.

**Distinguish** — Abundance of a malignant clone and the persistence of other resident cells are separate findings.

Also indexed under · CTCL · L-CTCL

- Concept · [MONDO:0000607](https://purl.obolibrary.org/obo/MONDO_0000607) · primary cutaneous T-cell non-Hodgkin lymphoma (2026-12-01, checked 2026-12-27)

Clinical settings · [Immune intervention during cancer care](SETTINGS.md#malignancy)

Evidence · [skin-remains](EVIDENCE.md#skin-remains) · [skin-series-infection](EVIDENCE.md#skin-series-infection)

<a id="mol.cxcl10"></a>
### CXCL10

*Molecule or complex · Atlas draft* · `mol.cxcl10`

A chemokine also called interferon-inducible protein 10.

**Distinguish** — Its concentration in plasma does not establish a source or show that a cell migrated.

Also indexed under · IP-10

- Encoding gene · [HGNC:10637](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:10637) · CXCL10 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P02778
- Human protein · [UniProtKB:P02778](https://www.uniprot.org/uniprotkb/P02778/entry) · C-X-C motif chemokine 10 (Reviewed human record, checked 2026-12-27) · paired with HGNC:10637

Evidence · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [neonatal-plasma](EVIDENCE.md#neonatal-plasma)

<a id="is.cyclic-neutropenia"></a>
### Cyclic neutropenia

*Immune state · First dictionary* · `is.cyclic-neutropenia`

Chronic neutropenia in which the neutrophil count falls and recovers in regular cycles, so that severe neutropenia is present for some days of each cycle.

**Distinguish** — Severe congenital neutropenia

Broader concept · [Severe chronic neutropenia](#is.severe-chronic-neutropenia)

- Concept · [MONDO:0008090](https://purl.obolibrary.org/obo/MONDO_0008090) · cyclic neutropenia (2026-12-01, checked 2026-12-27)

Clinical settings · [Congenital, cyclic and other chronic neutropenias](SETTINGS.md#neutropenia)

Evidence · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [french-episodes](EVIDENCE.md#french-episodes) · [french-sepsis](EVIDENCE.md#french-sepsis)

Prior inventory · [P01-H3](INVENTORY.md#p01-h3), [P01-H5](INVENTORY.md#p01-h5), [P01-P4](INVENTORY.md#p01-p4), [P01-P5](INVENTORY.md#p01-p5), [P01-P7](INVENTORY.md#p01-p7), [P01-P8](INVENTORY.md#p01-p8)

<a id="state.cf"></a>
### Cystic fibrosis

*Immune state · Atlas draft* · `state.cf`

An inherited condition affecting epithelial transport and secretions. The airway studies enter the atlas because they measure a surface defense.

**Distinguish** — Changes in mucus transport, lung function and clinical infection are distinct. This entry concerns a barrier disorder.

Also indexed under · CF

- Concept · [MONDO:0009061](https://purl.obolibrary.org/obo/MONDO_0009061) · cystic fibrosis (2026-12-01, checked 2026-12-27)

Clinical settings · [Cystic fibrosis and primary ciliary dyskinesia](SETTINGS.md#airway-clearance)

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [airway-transport](EVIDENCE.md#airway-transport) · [airway-flare](EVIDENCE.md#airway-flare) · [airway-swabs](EVIDENCE.md#airway-swabs) · [cftr-sweat](EVIDENCE.md#cftr-sweat) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-flares](EVIDENCE.md#cftr-flares) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [cftr-correlation](EVIDENCE.md#cftr-correlation) · [promise-samples](EVIDENCE.md#promise-samples) · [promise-persistence](EVIDENCE.md#promise-persistence) · [iowa-detection](EVIDENCE.md#iowa-detection)

<a id="hm.stimulated-cytokine-production"></a>
### Cytokine production by stimulated blood cells

*Host measurement · First dictionary* · `hm.stimulated-cytokine-production`

The concentration of a cytokine in the culture supernatant of a person's blood cells after a stimulus is added. Also called production capacity.

**Distinguish** — circulating cytokine concentration; cytokine RNA; production per cell

Also indexed under · Cytokine production; production capacity

Source wording · HFGP-200FG: concentration of a cytokine in the supernatant of stimulated PBMC, per person \[H2-O1\]

Questions · [Variation across people](ATLAS.md#response-spread) · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [cold-secretion](EVIDENCE.md#cold-secretion) · [urate-history](EVIDENCE.md#urate-history) · [urate-monocytes](EVIDENCE.md#urate-monocytes) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity) · [flu27-later](EVIDENCE.md#flu27-later) · [hfgp-rounds](EVIDENCE.md#hfgp-rounds) · [hfgp-spread](EVIDENCE.md#hfgp-spread) · [hfgp-groups](EVIDENCE.md#hfgp-groups) · [hfgp-counts](EVIDENCE.md#hfgp-counts) · [cardiac-reversing](EVIDENCE.md#cardiac-reversing) · [periop-paired](EVIDENCE.md#periop-paired) · [periop-illness](EVIDENCE.md#periop-illness) · [icu-secretion-division](EVIDENCE.md#icu-secretion-division)

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [H2-O2](INVENTORY.md#h2-o2), [H2-O3](INVENTORY.md#h2-o3), [H2-O4](INVENTORY.md#h2-o4)

<a id="da.cqtl"></a>
### Cytokine quantitative trait locus (cQTL)

*Design or analysis term · First dictionary* · `da.cqtl`

A genetic variant associated with the amount of a cytokine that a person's cells release after a given stimulus.

**Distinguish** — an expression QTL (RNA); a variant associated with disease

Also indexed under · cQTL

Source wording · HFGP-500FG: a genetic variant associated with supernatant cytokine level after a given stimulus \[H2-O4\]

Prior inventory · [H2-O4](INVENTORY.md#h2-o4)

<a id="da.attributed-source-cell"></a>
### Cytokine source cell assigned from prior knowledge

*Design or analysis term · First dictionary* · `da.attributed-source-cell`

A label that assigns a cytokine measured in mixed-cell culture to one cell type as its source, on prior knowledge and not on measurement in a separated population.

**Distinguish** — a cytokine measured in a sorted, depleted or stained population

Also indexed under · Monocyte-derived cytokine; T cell-derived cytokine

Source wording · HFGP-200FG: "monocyte-derived", "T cell-derived": assigned by the authors from prior knowledge; the two groups were also cultured for different times \[H2-O3\]

Evidence · [hfgp-groups](EVIDENCE.md#hfgp-groups)

Prior inventory · [H2-O3](INVENTORY.md#h2-o3)

<a id="og.cytomegalovirus"></a>
### Cytomegalovirus

*Organism or syndrome · First dictionary* · `og.cytomegalovirus`

A herpesvirus that stays latent after first infection and can reactivate and cause disease when immunity is lowered.

Also indexed under · CMV

Clinical settings · [CMV follow-up after donor cell transplantation](SETTINGS.md#hct-cmv) · [Kidney graft regimens and the definition of infection](SETTINGS.md#transform) · [Maintenance therapy and CMV after kidney transplantation](SETTINGS.md#organ-regimen)

Questions · [Cell response and later disease](ATLAS.md#transplant-response) · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery) · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting)

Evidence · [cmv-reactivity](EVIDENCE.md#cmv-reactivity) · [cmv-disease](EVIDENCE.md#cmv-disease) · [skin-series-infection](EVIDENCE.md#skin-series-infection) · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [hlh-concurrent](EVIDENCE.md#hlh-concurrent) · [transfer-response](EVIDENCE.md#transfer-response) · [cmv-treatment-use](EVIDENCE.md#cmv-treatment-use) · [cmv-transfer-timing](EVIDENCE.md#cmv-transfer-timing) · [cmv-clearance-first](EVIDENCE.md#cmv-clearance-first) · [cmv-maintained](EVIDENCE.md#cmv-maintained) · [adult-fever](EVIDENCE.md#adult-fever) · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [cmv-kidney-monitor](EVIDENCE.md#cmv-kidney-monitor) · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker) · [capsil-disease](EVIDENCE.md#capsil-disease) · [bela-surveillance](EVIDENCE.md#bela-surveillance) · [bela-pooled](EVIDENCE.md#bela-pooled) · [graft-cmv-events](EVIDENCE.md#graft-cmv-events) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [graft-cmv-diversity](EVIDENCE.md#graft-cmv-diversity) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [cmv-format-course](EVIDENCE.md#cmv-format-course) · [allo-first](EVIDENCE.md#allo-first) · [allo-repeat](EVIDENCE.md#allo-repeat) · [allo-disease](EVIDENCE.md#allo-disease) · [allo-later-cells](EVIDENCE.md#allo-later-cells) · [lung-assay-visits](EVIDENCE.md#lung-assay-visits) · [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) · [lung-strategy](EVIDENCE.md#lung-strategy) · [lung-five-month](EVIDENCE.md#lung-five-month) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement) · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation) · [srl-antigen](EVIDENCE.md#srl-antigen) · [srl-recurrence](EVIDENCE.md#srl-recurrence) · [tac-cmv](EVIDENCE.md#tac-cmv) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-biopsy](EVIDENCE.md#transform-biopsy) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome)

Prior inventory · [P02-P3](INVENTORY.md#p02-p3), [P04-P8](INVENTORY.md#p04-p8)

<a id="event.cmv-lavage"></a>
### Cytomegalovirus detection in lung lavage

*Clinical event · Atlas draft* · `event.cmv-lavage`

A lower respiratory sample contains a laboratory signal for cytomegalovirus under the study definition.

**Distinguish** — Detection in a lavage sample does not establish invasive pneumonia. Blood testing measures another compartment and can follow a different schedule.

Also indexed under · CMV in bronchoalveolar lavage · BAL CMV

Questions · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)

Evidence · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test)

<a id="event.cmv"></a>
### Cytomegalovirus disease

*Clinical event · Atlas draft* · `event.cmv`

Illness attributed to cytomegalovirus according to the study’s clinical criteria. The trial here reports investigator and adjudicated assessments separately.

**Distinguish** — Evidence of prior exposure, a reactive immune assay or detection alone cannot define clinical disease.

Also indexed under · CMV disease

Broader concept · [Cytomegalovirus](#og.cytomegalovirus)

Questions · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs) · [Cell response and later disease](ATLAS.md#transplant-response) · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy) · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

Evidence · [cmv-disease](EVIDENCE.md#cmv-disease) · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [cmv-maintained](EVIDENCE.md#cmv-maintained) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [cmv-kidney-monitor](EVIDENCE.md#cmv-kidney-monitor) · [capsil-marker](EVIDENCE.md#capsil-marker) · [capsil-disease](EVIDENCE.md#capsil-disease) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [cmv-format-course](EVIDENCE.md#cmv-format-course) · [allo-disease](EVIDENCE.md#allo-disease) · [tac-cmv](EVIDENCE.md#tac-cmv) · [transform-biopsy](EVIDENCE.md#transform-biopsy)

<a id="cell.ctl"></a>
### Cytotoxic T lymphocyte

*Cell or cell state · Atlas draft* · `cell.ctl`

A T cell capable of damaging a target cell after recognition. Clinical studies also follow the frequency of cells with relevant specificity.

**Distinguish** — The number of antigen-reactive cells does not establish the amount of target-cell loss.

Also indexed under · CTL

- Concept · [CL:0000910](https://purl.obolibrary.org/obo/CL_0000910) · cytotoxic T cell (2026-12-22, checked 2026-12-27)

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets) · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

Evidence · [vitiligo-target](EVIDENCE.md#vitiligo-target) · [transfer-frequency](EVIDENCE.md#transfer-frequency) · [transfer-response](EVIDENCE.md#transfer-response)

<a id="event.alive-out"></a>
### Days alive and out of hospital

*Clinical event · Atlas draft* · `event.alive-out`

Days a participant spends alive outside an inpatient setting over a specified period.

**Distinguish** — Death, length of initial stay and repeat admissions all contribute. It cannot identify the number of days with infection.

Also indexed under · Hospital-free days alive

Evidence · [cord-expanded-days](EVIDENCE.md#cord-expanded-days)

<a id="event.free-support"></a>
### Days alive without organ support

*Clinical event · Atlas draft* · `event.free-support`

Days during a defined period that a participant both survives and meets the study definition of freedom from organ support.

**Distinguish** — Survival and duration of support both contribute. Check the scoring of deaths and the types of support included.

Also indexed under · Organ support–free days

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

Evidence · [aster-support](EVIDENCE.md#aster-support)

<a id="ev.death-any-cause"></a>
### Death from any cause

*Clinical event · First dictionary* · `ev.death-any-cause`

Death during follow-up, whatever the cause.

**Distinguish** — Death from infection

Questions · [Who returns for follow-up?](ATLAS.md#post-illness-selection)

Evidence · [silcaat-events](EVIDENCE.md#silcaat-events) · [esprit-events](EVIDENCE.md#esprit-events) · [scid-survival](EVIDENCE.md#scid-survival) · [ipex-transplant](EVIDENCE.md#ipex-transplant) · [recovery-mortality](EVIDENCE.md#recovery-mortality) · [recovery-support](EVIDENCE.md#recovery-support) · [metcovid-survival](EVIDENCE.md#metcovid-survival) · [step-mortality](EVIDENCE.md#step-mortality) · [sepsis-states](EVIDENCE.md#sepsis-states) · [meningitis-malawi](EVIDENCE.md#meningitis-malawi) · [meningitis-survivors](EVIDENCE.md#meningitis-survivors) · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [pdmc-malawi](EVIDENCE.md#pdmc-malawi) · [thymus-survival](EVIDENCE.md#thymus-survival) · [thymus-europe-deaths](EVIDENCE.md#thymus-europe-deaths) · [renal-survivors](EVIDENCE.md#renal-survivors) · [ulcer-death](EVIDENCE.md#ulcer-death) · [french-adults](EVIDENCE.md#french-adults) · [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier) · [ig-meta-current](EVIDENCE.md#ig-meta-current) · [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant) · [fi-kt-mortality](EVIDENCE.md#fi-kt-mortality) · [ch-sot-deaths](EVIDENCE.md#ch-sot-deaths) · [park-survival](EVIDENCE.md#park-survival) · [oulu-course](EVIDENCE.md#oulu-course) · [oulu-biopsy-followup](EVIDENCE.md#oulu-biopsy-followup) · [oulu-local-course](EVIDENCE.md#oulu-local-course) · [perfused-course](EVIDENCE.md#perfused-course) · [injury-late](EVIDENCE.md#injury-late) · [bmt0201-overall](EVIDENCE.md#bmt0201-overall) · [bmt0201-graft](EVIDENCE.md#bmt0201-graft) · [liver-uptake-course](EVIDENCE.md#liver-uptake-course) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [dci-severe](EVIDENCE.md#dci-severe) · [was-mortality](EVIDENCE.md#was-mortality) · [elane-graft-course](EVIDENCE.md#elane-graft-course) · [tac-mortality](EVIDENCE.md#tac-mortality)

Prior inventory · [C1-O2](INVENTORY.md#c1-o2), [P01-P10](INVENTORY.md#p01-p10), [P05-P6](INVENTORY.md#p05-p6), [P05-P14](INVENTORY.md#p05-p14), [P05-P15](INVENTORY.md#p05-p15), [P05-P16](INVENTORY.md#p05-p16)

<a id="ev.death-from-infection"></a>
### Death from infection

*Clinical event · First dictionary* · `ev.death-from-infection`

A death that the source attributes to an infection.

**Distinguish** — Death from any cause; death during treatment from another cause

Questions · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes)

Evidence · [thymus-early-deaths](EVIDENCE.md#thymus-early-deaths) · [thymus-europe-deaths](EVIDENCE.md#thymus-europe-deaths) · [rsv-older-hospital](EVIDENCE.md#rsv-older-hospital) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [wan-mortality](EVIDENCE.md#wan-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths)

Prior inventory · [P01-P5](INVENTORY.md#p01-p5), [P01-P7](INVENTORY.md#p01-p7)

<a id="ev.sepsis-death"></a>
### Death from sepsis

*Clinical event · First dictionary* · `ev.sepsis-death`

A death that the source attributes to sepsis, without stating the criteria for the attribution.

**Distinguish** — infection deaths that complicated transplant or chemotherapy; Infection requiring hospital admission

Also indexed under · Sepsis death, septic death

Source wording · SCNIR: "sepsis death": registry outcome, not defined in the passages read \[P01-P6\] \| FRENCH-SCN-REGISTRY: "septic deaths": death related to sepsis; no case definition is given \[P01-P8\]

Broader concept · [Death from infection](#ev.death-from-infection)

Evidence · [P01-P6](EVIDENCE.md#p01-p6) · [french-sepsis](EVIDENCE.md#french-sepsis) · [elane-graft-course](EVIDENCE.md#elane-graft-course)

Prior inventory · [P01-P6](INVENTORY.md#p01-p6), [P01-P8](INVENTORY.md#p01-p8)

<a id="site.decidua"></a>
### Decidua

*Tissue or compartment · Atlas draft* · `site.decidua`

Maternal uterine lining transformed during pregnancy. Its regions include tissue at the placental attachment and along the membranes.

**Distinguish** — Maternal decidua, fetal placental tissue and maternal blood are separate compartments.

Also indexed under · Decidual tissue

- Related structure · [UBERON:0002450](https://purl.obolibrary.org/obo/UBERON_0002450) · decidua (2026-11-05, checked 2026-12-27) · The atlas includes both tissue at the placental attachment and decidua along the membranes.

Evidence · [decidua-pairs](EVIDENCE.md#decidua-pairs) · [decidua-share](EVIDENCE.md#decidua-share) · [decidua-granules](EVIDENCE.md#decidua-granules) · [decidua-release](EVIDENCE.md#decidua-release)

<a id="cell.dnk"></a>
### Decidual natural killer cell

*Cell or cell state · Atlas draft* · `cell.dnk`

A natural killer cell in the maternal lining of the pregnant uterus. Several phenotypic groups occur at this site.

**Distinguish** — A blood NK-cell test cannot define the composition or functional state of this population.

Also indexed under · Decidual NK cell · dNK

- Example · [CL:0002343](https://purl.obolibrary.org/obo/CL_0002343) · decidual natural killer cell, human (2026-12-22, checked 2026-12-27) · The ontology specifies a marker combination. The atlas includes several decidual populations without requiring that profile.

Evidence · [decidua-pairs](EVIDENCE.md#decidua-pairs) · [decidua-share](EVIDENCE.md#decidua-share) · [decidua-granules](EVIDENCE.md#decidua-granules) · [decidua-release](EVIDENCE.md#decidua-release)

<a id="read.degranulation"></a>
### Degranulation

*Host measurement · Atlas draft* · `read.degranulation`

Release of stored granule contents from a responding cell. Some assays use a surface marker of granule exposure.

**Distinguish** — It is an intermediate step. A separate readout is needed to establish loss of target cells.

Also indexed under · Granule release

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery)

Evidence · [nk-release](EVIDENCE.md#nk-release) · [nk-cytokine](EVIDENCE.md#nk-cytokine) · [hlh-release](EVIDENCE.md#hlh-release) · [decidua-release](EVIDENCE.md#decidua-release)

<a id="cell.dc"></a>
### Dendritic cell

*Cell or cell state · Atlas draft* · `cell.dc`

An immune cell that can take up antigen and display it for recognition by T cells. Studies often identify subsets by combinations of surface markers.

**Distinguish** — A single marker cannot establish which cell activated a T cell.

Also indexed under · DC · CD11c-positive dendritic cell

- Concept · [CL:0000451](https://purl.obolibrary.org/obo/CL_0000451) · dendritic cell (2026-12-22, checked 2026-12-27)

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking) · [Antigen display and recognition](ATLAS.md#antigen-display) · [From protein to T-cell recognition](ATLAS.md#protein-processing)

Evidence · [gut-activation](EVIDENCE.md#gut-activation) · [gut-dendritic](EVIDENCE.md#gut-dendritic) · [cross-skin](EVIDENCE.md#cross-skin) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [bowel-immune](EVIDENCE.md#bowel-immune) · [neonatal-display](EVIDENCE.md#neonatal-display) · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic) · [epidermal-stain](EVIDENCE.md#epidermal-stain) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages)

<a id="site.dermis"></a>
### Dermis

*Tissue or compartment · Atlas draft* · `site.dermis`

Connective tissue beneath the epidermis containing blood vessels, lymphatics and resident or passing immune cells.

**Distinguish** — Depth within the dermis affects the structures and cells included in a section.

- Concept · [UBERON:0002067](https://purl.obolibrary.org/obo/UBERON_0002067) · dermis (2026-11-05, checked 2026-12-27)

Evidence · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic)

<a id="read.desens"></a>
### Desensitization

*Host measurement · Atlas draft* · `read.desens`

An increased threshold for reaction to an allergen while receiving treatment, measured using a defined outcome.

**Distinguish** — Clinical nonreactivity after withdrawal asks a separate question. The off-treatment interval and testing schedule matter.

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

Evidence · [palisade-challenge](EVIDENCE.md#palisade-challenge) · [palisade-events](EVIDENCE.md#palisade-events) · [poised-early](EVIDENCE.md#poised-early) · [poised-late](EVIDENCE.md#poised-late) · [poised-basophils](EVIDENCE.md#poised-basophils)

<a id="fn.recognize-allergen"></a>
### Detect an allergen at a tissue surface

*Function · Atlas draft* · `fn.recognize-allergen`

Recognize an environmental antigen through a sensitized effector response in a particular tissue.

**Distinguish** — The level of circulating IgE alone cannot establish which tissue will respond or how severe symptoms will be.

Broader concept · [F03](ATLAS.md#f03)

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

Evidence · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-return](EVIDENCE.md#mast-return) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis)

<a id="drug.dexamethasone"></a>
### Dexamethasone

*Perturbation · Atlas draft* · `drug.dexamethasone`

A glucocorticoid studied as an anti-inflammatory intervention in acute illness.

**Distinguish** — Initial illness severity, baseline respiratory support and the clinical time horizon define the comparison. The trial results here are historical evidence.

- Ingredient · [RxNorm:3264](https://rxnav.nlm.nih.gov/REST/rxcui/3264/properties.json) · dexamethasone (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-drug.dexamethasone)

Clinical settings · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course) · [Neurological outcomes after meningitis](SETTINGS.md#meningitis)

Questions · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

Evidence · [recovery-mortality](EVIDENCE.md#recovery-mortality) · [recovery-support](EVIDENCE.md#recovery-support) · [meningitis-fluid](EVIDENCE.md#meningitis-fluid) · [meningitis-late](EVIDENCE.md#meningitis-late) · [meningitis-audio](EVIDENCE.md#meningitis-audio) · [meningitis-malawi](EVIDENCE.md#meningitis-malawi) · [ema-previous](EVIDENCE.md#ema-previous) · [ema-all](EVIDENCE.md#ema-all) · [ema-safety](EVIDENCE.md#ema-safety) · [ema-marker](EVIDENCE.md#ema-marker)

<a id="state.diabetic-wound"></a>
### Diabetes with a foot ulcer

*Immune state · Atlas draft* · `state.diabetic-wound`

A clinical setting in which a wound in a person with diabetes can reflect vascular, sensory, mechanical, metabolic and inflammatory factors.

**Distinguish** — The presence of an ulcer alone does not establish infection or a primary defect in a particular immune cell.

Also indexed under · Diabetic foot ulcer · DFU

Clinical settings · [An established foot ulcer in diabetes](SETTINGS.md#diabetic-ulcer)

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [ulcer-neutrophils](EVIDENCE.md#ulcer-neutrophils) · [ulcer-elastase](EVIDENCE.md#ulcer-elastase) · [ulcer-before](EVIDENCE.md#ulcer-before) · [ulcer-healing](EVIDENCE.md#ulcer-healing) · [ulcer-competing](EVIDENCE.md#ulcer-competing) · [ulcer-recurrence](EVIDENCE.md#ulcer-recurrence) · [ulcer-amputation](EVIDENCE.md#ulcer-amputation) · [ulcer-death](EVIDENCE.md#ulcer-death)

<a id="pt.diagnostic-vaccine-challenge"></a>
### Diagnostic vaccine challenge

*Perturbation · First dictionary* · `pt.diagnostic-vaccine-challenge`

A vaccine given to a person under assessment for antibody deficiency in order to measure whether they can make specific antibody.

**Distinguish** — vaccination given for protection; controlled human challenge with an organism

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-pt.diagnostic-vaccine-challenge)

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

Evidence · [switch-test](EVIDENCE.md#switch-test) · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [rheum-challenge](EVIDENCE.md#rheum-challenge) · [nz-response](EVIDENCE.md#nz-response)

Prior inventory · [P05-H5](INVENTORY.md#p05-h5)

<a id="event.diarrhea-report"></a>
### Diarrhea during a defined observation period

*Clinical event · Atlas draft* · `event.diarrhea-report`

Loose stools meeting the study’s definition over a recall period or during repeated follow-up.

**Distinguish** — The proportion reporting diarrhea during the last week differs from the number of subsequent episodes. Symptoms can have multiple causes.

Evidence · [wash-symptoms](EVIDENCE.md#wash-symptoms) · [zinc-recurrence](EVIDENCE.md#zinc-recurrence)

<a id="event.diarrhea"></a>
### Diarrheal illness

*Organism or syndrome · Atlas draft* · `event.diarrhea`

An episode of increased loose stools or another prespecified clinical definition, sometimes reported by a caregiver.

**Distinguish** — A recent symptom history, an organism in stool and sustained mucosal dysfunction identify different phenomena.

Also indexed under · diarrhoea · diarrhea

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes) · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [wash-symptoms](EVIDENCE.md#wash-symptoms) · [maled-length](EVIDENCE.md#maled-length) · [zinc-recurrence](EVIDENCE.md#zinc-recurrence)

<a id="ev.symptom-diary-respiratory-episode"></a>
### Diary-defined respiratory episode or exacerbation

*Clinical event · First dictionary* · `ev.symptom-diary-respiratory-episode`

An episode of new respiratory symptoms that is defined from a symptom diary kept by the patient, not by a test for an organism or a clinician's diagnosis.

**Distinguish** — an exacerbation treated with antibiotics; Organism-confirmed infection; Respiratory virus detection during symptoms

Also indexed under · Symptomatic exacerbation

Source wording · ROYAL-FREE-CVID: symptomatic exacerbation: "2 or more new symptoms lasting for 2 or more consecutive days" in a patient diary \[P05-P3\] \| TURKU-HYPOGAMMA: episode of acute respiratory tract infection from symptom diaries \[P05-P4\]

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

Evidence · [mepari-illness](EVIDENCE.md#mepari-illness) · [mepari2-events](EVIDENCE.md#mepari2-events) · [mepari2-burden](EVIDENCE.md#mepari2-burden) · [turku-respiratory](EVIDENCE.md#turku-respiratory)

Prior inventory · [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4)

<a id="read.response-classifier"></a>
### Discrimination of clinical groups

*Host measurement · Atlas draft* · `read.response-classifier`

How well a measured score orders observations from two study-defined groups, for example as an area under a receiver operating characteristic curve.

**Distinguish** — Discrimination does not establish that individual probabilities are accurate or that a marker caused the difference between groups.

Also indexed under · ROC area · Area under the ROC curve · AUROC

Evidence · [P06-C2](EVIDENCE.md#p06-c2) · [hlh-assays](EVIDENCE.md#hlh-assays) · [som-source-collection](EVIDENCE.md#som-source-collection)

<a id="read.flare-course"></a>
### Disease activity during treatment

*Host measurement · Atlas draft* · `read.flare-course`

Occurrence, return or resolution of an inflammatory flare according to the study’s activity and follow-up criteria.

**Distinguish** — Remaining free of flares differs from having a lower average flare count. A relapse need not involve an infection.

Also indexed under · Flare frequency · Flare resolution

Questions · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response)

Evidence · [caps-activity](EVIDENCE.md#caps-activity) · [gout-recurrence](EVIDENCE.md#gout-recurrence) · [fmf-control](EVIDENCE.md#fmf-control) · [mkd-control](EVIDENCE.md#mkd-control) · [traps-control](EVIDENCE.md#traps-control) · [fmf-extension](EVIDENCE.md#fmf-extension) · [hae-attacks](EVIDENCE.md#hae-attacks) · [hae-recombinant](EVIDENCE.md#hae-recombinant) · [vroom-flare](EVIDENCE.md#vroom-flare)

<a id="event.vaccine-failure"></a>
### Disease after vaccination

*Clinical event · Atlas draft* · `event.vaccine-failure`

A case meeting a study definition of illness after recorded vaccination and any required interval.

**Distinguish** — A series selected for illness cannot provide the probability of illness among everyone vaccinated.

Also indexed under · Breakthrough disease

Evidence · [menc-breakthrough](EVIDENCE.md#menc-breakthrough) · [measles-workplace](EVIDENCE.md#measles-workplace)

<a id="fn.display"></a>
### Display peptide in a cell-surface complex

*Function · Atlas draft* · `fn.display`

Present a peptide bound to a particular HLA molecule at the surface of a cell.

**Distinguish** — The amount of HLA protein can be high while the peptide of interest is undetectable.

Broader concept · [F05](ATLAS.md#f05)

- Broader category · [GO:0019882](https://www.ebi.ac.uk/QuickGO/term/GO:0019882) · antigen processing and presentation (2026-07-26, checked 2026-12-27) · The atlas separates antigen processing from display. The reference process encompasses both.

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition) · [Class II function after transplantation](ATLAS.md#class-ii-recovery) · [Monocyte class II expression](ATLAS.md#monocyte-expression) · [Recognition of supplied fragments](ATLAS.md#peptide-readout) · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [gut-display](EVIDENCE.md#gut-display) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [mhc-recognition](EVIDENCE.md#mhc-recognition)

<a id="read.division"></a>
### Division of a sampled cell population

*Host measurement · Atlas draft* · `read.division`

Proliferation observed in an identified cell population under a defined comparison.

**Distinguish** — The fraction of cells that divided may change independently of survival, recovery and the final number of cells.

Also indexed under · Cell division readout

Evidence · [langerhans-recall](EVIDENCE.md#langerhans-recall) · [epidermal-division](EVIDENCE.md#epidermal-division) · [spleen-division](EVIDENCE.md#spleen-division) · [graft-early-function](EVIDENCE.md#graft-early-function) · [icu-secretion-division](EVIDENCE.md#icu-secretion-division) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay)

<a id="event.documented-covid"></a>
### Documented COVID-19 in clinical records

*Clinical event · Atlas draft* · `event.documented-covid`

A COVID-19 diagnosis recorded in a clinical data system during a specified period. The study defines which tests and reports qualify.

**Distinguish** — A clinical record can miss unrecognized infection and encounters outside the system. Scheduled screening covers a different set of people and events.

Also indexed under · Recorded SARS-CoV-2 infection · Documented breakthrough COVID-19

Questions · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup)

Evidence · [renal-care-matched](EVIDENCE.md#renal-care-matched) · [renal-care-december](EVIDENCE.md#renal-care-december) · [dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [dci-severe](EVIDENCE.md#dci-severe)

<a id="design.donor"></a>
### Donor as the unit of observation

*Design or analysis term · Atlas draft* · `design.donor`

Many cells, fields or samples can originate from one person. Donor counts describe the people represented in a tissue study.

**Distinguish** — Sampling additional cells may improve resolution within a donor without adding an independent person.

Also indexed under · Biological replicate · Pseudoreplication

Evidence · [prenatal-supply](EVIDENCE.md#prenatal-supply) · [femur-map](EVIDENCE.md#femur-map) · [bowel-epithelium](EVIDENCE.md#bowel-epithelium) · [bowel-immune](EVIDENCE.md#bowel-immune) · [airway-cell-map](EVIDENCE.md#airway-cell-map) · [plasma-geography](EVIDENCE.md#plasma-geography) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay)

<a id="read.chimerism"></a>
### Donor chimerism

*Host measurement · Atlas draft* · `read.chimerism`

The proportion of tested cells attributable to a donor after transplantation, measured in a specified lineage or site.

**Distinguish** — Donor origin, functional recovery and clearance of an earlier illness can follow different time courses.

Questions · [Cell origin and recovery in Wiskott–Aldrich syndrome](ATLAS.md#was-donor)

Evidence · [skin-origin](EVIDENCE.md#skin-origin) · [was-chimerism](EVIDENCE.md#was-chimerism) · [was-platelets](EVIDENCE.md#was-platelets) · [was-post-autoimmune](EVIDENCE.md#was-post-autoimmune)

<a id="read.dsa"></a>
### Donor-specific antibody

*Host measurement · Atlas draft* · `read.dsa`

An antibody detected in a recipient that recognizes an antigen of the donor. Transplant studies often test for antibodies against donor HLA molecules.

**Distinguish** — An antibody found at a follow-up visit may have been present before transplantation. New detection requires a suitable baseline. Neither result diagnoses rejection on its own.

Also indexed under · Donor-specific HLA antibody · DSA · De novo donor-specific antibody · dnDSA

Questions · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting) · [Detection and injury in the graft](ATLAS.md#bk-organ)

Evidence · [transform-dsa](EVIDENCE.md#transform-dsa) · [transform-new](EVIDENCE.md#transform-new) · [transform-on](EVIDENCE.md#transform-on)

<a id="da.dose-comparison"></a>
### Dose comparison

*Design or analysis term · First dictionary* · `da.dose-comparison`

A comparison of outcomes between different doses of the same agent.

**Distinguish** — Active-comparator contrast; a comparison with placebo or no treatment

Evidence · [P05-H1](EVIDENCE.md#p05-h1) · [P05-P9](EVIDENCE.md#p05-p9) · [marrow-transit](EVIDENCE.md#marrow-transit) · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion)

Prior inventory · [P01-C2](INVENTORY.md#p01-c2), [P05-P9](INVENTORY.md#p05-p9), [P05-P12](INVENTORY.md#p05-p12), [P05-H1](INVENTORY.md#p05-h1)

<a id="read.hai-double"></a>
### Doubling of a hemagglutination inhibition titer

*Host measurement · Atlas draft* · `read.hai-double`

At least a twofold increase in the measured titer relative to a specified starting sample.

**Distinguish** — The Canadian study also used a fourfold rise and an absolute threshold. A participant can meet one definition while missing another.

Also indexed under · Doubling of HAI titer

Questions · [Influenza schedules and illness](ATLAS.md#influenza-comparators)

Evidence · [canada-hai](EVIDENCE.md#canada-hai)

<a id="site.node"></a>
### Draining lymph node

*Tissue or compartment · Atlas draft* · `site.node`

A lymph node receiving lymph from the region under study. A response can differ from that in an opposite-side node.

**Distinguish** — Blood measurements cannot determine all events in one node.

Also indexed under · Draining node · Draining LN

- Broader category · [UBERON:0000029](https://purl.obolibrary.org/obo/UBERON_0000029) · lymph node (2026-11-05, checked 2026-12-27) · The reference does not specify the tissue drained by this node.

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection)

Evidence · [node-tfh](EVIDENCE.md#node-tfh) · [node-binding](EVIDENCE.md#node-binding) · [node-overlap](EVIDENCE.md#node-overlap) · [node-persistence](EVIDENCE.md#node-persistence) · [node-affinity](EVIDENCE.md#node-affinity) · [melanoma-pair](EVIDENCE.md#melanoma-pair) · [node-yield](EVIDENCE.md#node-yield) · [node-b-yield](EVIDENCE.md#node-b-yield) · [node-all-lineages](EVIDENCE.md#node-all-lineages) · [hiv-follicle](EVIDENCE.md#hiv-follicle) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [tfr-location](EVIDENCE.md#tfr-location) · [tfr-igg](EVIDENCE.md#tfr-igg) · [node-evolution](EVIDENCE.md#node-evolution) · [mrna-node](EVIDENCE.md#mrna-node) · [graft-node](EVIDENCE.md#graft-node) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [node-two-years](EVIDENCE.md#node-two-years) · [node-t-overlap](EVIDENCE.md#node-t-overlap)

<a id="pt.dupilumab"></a>
### Dupilumab (anti-IL-4 receptor α)

*Perturbation · First dictionary* · `pt.dupilumab`

An antibody to the α chain of the interleukin 4 receptor, which blocks signalling by interleukin 4 and interleukin 13.

**Distinguish** — Tralokinumab (anti-IL-13); Janus kinase inhibitor

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

- Ingredient · [RxNorm:1876376](https://rxnav.nlm.nih.gov/REST/rxcui/1876376/properties.json) · dupilumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-pt.dupilumab)

Clinical settings · [Systemic treatment for atopic dermatitis](SETTINGS.md#eczema-systemic)

Questions · [Comparing eczema treatments](ATLAS.md#skin-comparators)

Evidence · [P03-H1](EVIDENCE.md#p03-h1) · [P03-P3](EVIDENCE.md#p03-p3) · [P03-P8](EVIDENCE.md#p03-p8) · [dermatitis-burden](EVIDENCE.md#dermatitis-burden) · [child-all-infections](EVIDENCE.md#child-all-infections) · [child-skin-infections](EVIDENCE.md#child-skin-infections) · [peds-easi](EVIDENCE.md#peds-easi) · [adol-easi](EVIDENCE.md#adol-easi) · [adol-ige](EVIDENCE.md#adol-ige) · [adol-infections](EVIDENCE.md#adol-infections) · [peds-pooled](EVIDENCE.md#peds-pooled) · [peds-terms](EVIDENCE.md#peds-terms) · [peli-basal](EVIDENCE.md#peli-basal) · [peli-structure](EVIDENCE.md#peli-structure) · [peli-challenge](EVIDENCE.md#peli-challenge) · [peli-events](EVIDENCE.md#peli-events) · [bali-basal](EVIDENCE.md#bali-basal) · [bali-challenge](EVIDENCE.md#bali-challenge) · [adrn-intact](EVIDENCE.md#adrn-intact) · [adrn-curve](EVIDENCE.md#adrn-curve) · [explore-easi](EVIDENCE.md#explore-easi) · [explore-rna](EVIDENCE.md#explore-rna) · [explore-surface](EVIDENCE.md#explore-surface) · [explore-terms](EVIDENCE.md#explore-terms) · [bali-china](EVIDENCE.md#bali-china) · [barrier-active](EVIDENCE.md#barrier-active) · [barrier-granada](EVIDENCE.md#barrier-granada) · [ad-pool-overall](EVIDENCE.md#ad-pool-overall) · [ad-pool-coded](EVIDENCE.md#ad-pool-coded) · [ad-pool-severe](EVIDENCE.md#ad-pool-severe) · [ad-pool-herpes](EVIDENCE.md#ad-pool-herpes) · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [ad-pool-other](EVIDENCE.md#ad-pool-other) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-records](EVIDENCE.md#ad-records) · [ad-meta-mono](EVIDENCE.md#ad-meta-mono) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight)

Prior inventory · [P03-H1](INVENTORY.md#p03-h1), [P03-H2](INVENTORY.md#p03-h2), [P03-H3](INVENTORY.md#p03-h3), [P03-H4](INVENTORY.md#p03-h4), [P03-H5](INVENTORY.md#p03-h5), [P03-H6](INVENTORY.md#p03-h6), [P03-H7](INVENTORY.md#p03-h7), [P03-H8](INVENTORY.md#p03-h8), [P03-H9](INVENTORY.md#p03-h9), [P03-H10](INVENTORY.md#p03-h10), [P03-H11](INVENTORY.md#p03-h11), [P03-P1](INVENTORY.md#p03-p1), [P03-P2](INVENTORY.md#p03-p2), [P03-P3](INVENTORY.md#p03-p3), [P03-P4](INVENTORY.md#p03-p4), [P03-P5](INVENTORY.md#p03-p5), [P03-P6](INVENTORY.md#p03-p6), [P03-P7](INVENTORY.md#p03-p7), [P03-P8](INVENTORY.md#p03-p8), [P03-P11](INVENTORY.md#p03-p11), [P03-P12](INVENTORY.md#p03-p12), [P03-P13](INVENTORY.md#p03-p13), [P03-P14](INVENTORY.md#p03-p14), [P03-P15](INVENTORY.md#p03-p15), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="read.ventilation-time"></a>
### Duration of assisted ventilation

*Host measurement · Atlas draft* · `read.ventilation-time`

Time during which a participant receives breathing support of the kind specified in the report.

**Distinguish** — An early death can shorten treatment duration. Check how the study handled survival, discharge and repeated use of support.

Evidence · [gm-ventilation](EVIDENCE.md#gm-ventilation)

<a id="event.repeat-detection"></a>
### Duration of respiratory detection

*Clinical event · Atlas draft* · `event.repeat-detection`

Time from the start of an episode to the end of detection under a specified sampling and follow-up rule.

**Distinguish** — A laboratory result can outlast symptoms. It cannot by itself establish infectiousness or a new infection.

Also indexed under · Persistent detection

Evidence · [rhino-duration](EVIDENCE.md#rhino-duration)

<a id="hm.resolver-type"></a>
### Early or delayed resolver

*Host measurement · First dictionary* · `hm.resolver-type`

A grouping of people by when leukocytes accumulate and decline in skin blisters raised by a challenge: early or delayed.

**Distinguish** — an early and a late time point in one person

Also indexed under · Early resolver; delayed resolver

Source wording · MORRIS2010-UCL-CANTHARIDIN-BLISTER: two types of responders that differ in the timing of leukocyte accumulation and of resolution \[H3-O1\]

Evidence · [skin-time-course](EVIDENCE.md#skin-time-course)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1)

<a id="pt.peanut-early"></a>
### Early peanut exposure in a prevention trial

*Perturbation · Atlas draft* · `pt.peanut-early`

A randomized comparison of infant dietary exposure histories in LEAP. The prevention trial enrolled a selected high-risk population.

**Distinguish** — Treatment of established peanut allergy is a different question and uses different trial criteria.

Also indexed under · LEAP

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.peanut-early)

Clinical settings · [Allergen exposure, avoidance and immunotherapy](SETTINGS.md#allergy)

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

Evidence · [leap-serum](EVIDENCE.md#leap-serum) · [leap-negative](EVIDENCE.md#leap-negative) · [leap-positive](EVIDENCE.md#leap-positive) · [leap-specificity](EVIDENCE.md#leap-specificity) · [leap-avoidance](EVIDENCE.md#leap-avoidance) · [leap-teen](EVIDENCE.md#leap-teen) · [leap-other](EVIDENCE.md#leap-other) · [leap-uri](EVIDENCE.md#leap-uri) · [leap-lri](EVIDENCE.md#leap-lri) · [leap-ge](EVIDENCE.md#leap-ge)

<a id="drug.eculizumab"></a>
### Eculizumab

*Perturbation · Atlas draft* · `drug.eculizumab`

An antibody targeting C5, used in clinical studies of complement-mediated disease.

**Distinguish** — An effect on hemolysis and clinical infection surveillance require separate evidence.

- Ingredient · [RxNorm:591781](https://rxnav.nlm.nih.gov/REST/rxcui/591781/properties.json) · eculizumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-drug.eculizumab)

Clinical settings · [Terminal complement inhibition in clinical care](SETTINGS.md#complement-treatment)

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

Evidence · [pnh-activity](EVIDENCE.md#pnh-activity) · [pnh-stable](EVIDENCE.md#pnh-stable) · [pnh-damage](EVIDENCE.md#pnh-damage) · [c5-us-history](EVIDENCE.md#c5-us-history) · [c5-global](EVIDENCE.md#c5-global)

<a id="read.easi"></a>
### Eczema Area and Severity Index

*Host measurement · Atlas draft* · `read.easi`

A clinical score based on the extent of eczema and the severity of visible signs across body regions. EASI-75 means the score has fallen at least 75% relative to baseline.

**Distinguish** — Improvement of 75% can leave residual disease. The score does not measure water loss, infection or itch directly.

Also indexed under · EASI · EASI-75 · EASI 75 · Eczema severity

Questions · [Eczema in children and adolescents](ATLAS.md#child-eczema) · [Skin gene expression and clinical recovery](ATLAS.md#skin-transcripts)

Evidence · [peds-easi](EVIDENCE.md#peds-easi) · [adol-easi](EVIDENCE.md#adol-easi) · [explore-easi](EVIDENCE.md#explore-easi)

<a id="ev.eczema-herpeticum"></a>
### Eczema herpeticum

*Clinical event · First dictionary* · `ev.eczema-herpeticum`

Widespread infection of eczematous skin with herpes simplex virus.

**Distinguish** — oral herpes; Herpes zoster

Questions · [Viral events in eczema](ATLAS.md#skin-viral)

Evidence · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [ad-flg-history](EVIDENCE.md#ad-flg-history) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight) · [tralo-eczema](EVIDENCE.md#tralo-eczema)

Prior inventory · [P03-P6](INVENTORY.md#p03-p6), [P03-P9](INVENTORY.md#p03-p9), [P03-P14](INVENTORY.md#p03-p14)

<a id="event.eczema-infected"></a>
### Eczema infected

*Clinical event · Atlas draft* · `event.eczema-infected`

An adverse event recorded with this term in the clinical registry. It denotes eczema reported as infected.

**Distinguish** — Keep this particular registry term separate from impetigo, all skin infections and a count of recurrent episodes.

Also indexed under · Infected eczema

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [petite-eczema](EVIDENCE.md#petite-eczema)

<a id="cell.tem"></a>
### Effector memory T cell

*Cell or cell state · Atlas draft* · `cell.tem`

A memory T-cell phenotype commonly distinguished from central memory by differences in homing markers and effector functions.

**Distinguish** — Effector memory and tissue residence are distinct classifications. A cell in blood cannot be assigned tissue residence by this label alone.

Also indexed under · TEM · effector memory

- Example · [CL:0000905](https://purl.obolibrary.org/obo/CL_0000905) · effector memory CD4-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · These lineage-specific examples distinguish CD4 and CD8 cells.
- Example · [CL:0000913](https://purl.obolibrary.org/obo/CL_0000913) · effector memory CD8-positive, alpha-beta T cell (2026-12-22, checked 2026-12-27) · These lineage-specific examples distinguish CD4 and CD8 cells.

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial)

Evidence · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [adult-overlap](EVIDENCE.md#adult-overlap) · [il2-proliferation](EVIDENCE.md#il2-proliferation) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites)

<a id="is.elane-related-neutropenia"></a>
### ELANE-related neutropenia

*Immune state · First dictionary* · `is.elane-related-neutropenia`

Congenital or cyclic neutropenia in a person who carries a disease-causing variant in ELANE, the gene for neutrophil elastase.

**Distinguish** — Idiopathic or autoimmune chronic neutropenia

Broader concept · [Severe chronic neutropenia](#is.severe-chronic-neutropenia)

- Concept · [MONDO:1060165](https://purl.obolibrary.org/obo/MONDO_1060165) · ELANE-related neutropenia (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Phagocyte number and function](CONDITIONS.md#dx-is.elane-related-neutropenia)

Clinical settings · [Congenital, cyclic and other chronic neutropenias](SETTINGS.md#neutropenia)

Evidence · [french-episodes](EVIDENCE.md#french-episodes) · [elane-graft-count](EVIDENCE.md#elane-graft-count) · [elane-graft-course](EVIDENCE.md#elane-graft-course)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4), [P01-P9](INVENTORY.md#p01-p9)

<a id="drug.emapalumab"></a>
### Emapalumab

*Perturbation · Atlas draft* · `drug.emapalumab`

An antibody that binds interferon gamma, studied in people with severe dysregulation of inflammation.

**Distinguish** — The primary HLH trial also used dexamethasone. The contribution of each treatment is not isolated.

Also indexed under · Anti-interferon gamma antibody · NI-0501

- Ingredient · [RxNorm:2104604](https://rxnav.nlm.nih.gov/REST/rxcui/2104604/properties.json) · emapalumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.emapalumab)

Clinical settings · [Familial and primary hemophagocytic syndromes](SETTINGS.md#cytotoxic-disorders)

Questions · [Measures of response in primary HLH](ATLAS.md#hlh-activation)

Evidence · [ema-previous](EVIDENCE.md#ema-previous) · [ema-all](EVIDENCE.md#ema-all) · [ema-safety](EVIDENCE.md#ema-safety) · [ema-marker](EVIDENCE.md#ema-marker) · [real-hlh-ferritin](EVIDENCE.md#real-hlh-ferritin) · [real-hlh-chemokine](EVIDENCE.md#real-hlh-chemokine)

<a id="read.crohn-ulcers"></a>
### Endoscopic absence of ulcers

*Host measurement · Atlas draft* · `read.crohn-ulcers`

No visible mucosal ulcers in the ileum or colon as specified by the study. Some reports call this mucosal healing.

**Distinguish** — This definition does not require a microscopic assessment. In other studies the same phrase refers to a combined histologic and endoscopic result.

Also indexed under · Absence of mucosal ulcerations

Questions · [What counts as mucosal healing?](ATLAS.md#crohn-monitoring)

Evidence · [stardust-ulcers](EVIDENCE.md#stardust-ulcers)

<a id="hm.endoscopic-improvement"></a>
### Endoscopic improvement

*Host measurement · First dictionary* · `hm.endoscopic-improvement`

An endoscopic appearance of the colonic mucosa graded normal or mildly abnormal on a standard subscore. Some sources call the same finding mucosal healing.

**Distinguish** — Mucosal healing, histologic plus endoscopic composite; Histologic remission

Also indexed under · Endoscopic improvement, "mucosal healing"

Source wording · VARSITY: Mayo endoscopic subscore 0 to 1: "endoscopic improvement" in the Sands 2019 abstract, "Mucosal healing" in the registry \[P02-H3\] \| Li 2025 four-hospital vedolizumab cohort: "mucosal healing" used without a definition \[P02-P10\]

Questions · [Definitions of remission](ATLAS.md#bowel-remission)

Evidence · [varsity-scope](EVIDENCE.md#varsity-scope)

Prior inventory · [P02-H3](INVENTORY.md#p02-h3)

<a id="da.endpoint-under-prophylaxis"></a>
### Endpoint measured under prophylaxis

*Design or analysis term · First dictionary* · `da.endpoint-under-prophylaxis`

A disease endpoint counted in people who all receive an antimicrobial drug, so that the comparison is of one drug against another.

**Distinguish** — disease frequency in a host state without antimicrobial cover

Also indexed under · Prophylaxis endpoint

Source wording · PARK2016: proven or probable IFI on one antifungal drug, compared with another antifungal drug \[C1-O1\]

Evidence · [park-ifd](EVIDENCE.md#park-ifd)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2)

<a id="read.uptake"></a>
### Engulfment of apoptotic material

*Host measurement · Atlas draft* · `read.uptake`

Uptake of material from dying cells by another cell. The assay reports an early step in removal.

**Distinguish** — Binding to the surface, internalization, degradation and organ clearance are separate steps.

Also indexed under · Efferocytosis · Phagocytosis · Apoptotic cell uptake

Questions · [Removal of dying cells](ATLAS.md#clearing-debris) · [Coating and engulfment](ATLAS.md#coat-and-ingest)

Evidence · [uptake-cells](EVIDENCE.md#uptake-cells) · [uptake-serum](EVIDENCE.md#uptake-serum) · [uptake-without-serum](EVIDENCE.md#uptake-without-serum) · [dying-uptake](EVIDENCE.md#dying-uptake) · [complement-uptake](EVIDENCE.md#complement-uptake) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake)

<a id="state.eed"></a>
### Environmental enteric dysfunction

*Immune state · Atlas draft* · `state.eed`

A proposed pattern of intestinal inflammation and altered barrier or absorptive function studied in relation to childhood growth.

**Distinguish** — No single noninvasive marker in these studies defines the condition. Linear growth is influenced by nutrition and many other exposures.

Also indexed under · EED · environmental enteropathy

Clinical settings · [Enteric illness and growth in early life](SETTINGS.md#growth)

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [wash-early](EVIDENCE.md#wash-early) · [wash-late](EVIDENCE.md#wash-late) · [maled-length](EVIDENCE.md#maled-length) · [maled-height](EVIDENCE.md#maled-height)

<a id="cell.eosinophil"></a>
### Eosinophil

*Cell or cell state · Atlas draft* · `cell.eosinophil`

A granule-containing leukocyte found in the circulation and tissues that can accumulate in allergic inflammation.

**Distinguish** — A high tissue count does not identify the signal that recruited the cells.

- Concept · [CL:0000771](https://purl.obolibrary.org/obo/CL_0000771) · eosinophil (2026-12-22, checked 2026-12-27)

Questions · [Local signals and cell arrival](ATLAS.md#local-signals) · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

Evidence · [skin-eotaxin](EVIDENCE.md#skin-eotaxin) · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) · [skin-ccl5](EVIDENCE.md#skin-ccl5) · [bronchial-sub](EVIDENCE.md#bronchial-sub) · [bronchial-symptoms](EVIDENCE.md#bronchial-symptoms)

<a id="read.epidermal-thickness"></a>
### Epidermal thickness

*Host measurement · Atlas draft* · `read.epidermal-thickness`

An optical or histologic estimate of the distance across the epidermis, reported here in micrometers.

**Distinguish** — Thickness and water permeability can be measured at the same skin site. They describe structure and function, respectively.

Also indexed under · Optical epidermal thickness

Questions · [Thickness and permeability](ATLAS.md#child-skin-structure)

Evidence · [peli-structure](EVIDENCE.md#peli-structure)

<a id="site.epidermis"></a>
### Epidermis

*Tissue or compartment · Atlas draft* · `site.epidermis`

The outer epithelial layer of the skin, populated mainly by keratinocytes and also containing immune cells.

**Distinguish** — A surface sample, an epidermal section and a full skin biopsy need not represent the same populations.

- Concept · [UBERON:0001003](https://purl.obolibrary.org/obo/UBERON_0001003) · skin epidermis (2026-11-05, checked 2026-12-27)

Questions · [Thickness and permeability](ATLAS.md#child-skin-structure) · [Skin gene expression and clinical recovery](ATLAS.md#skin-transcripts) · [Filaggrin and the skin barrier](ATLAS.md#skin-inheritance) · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [epidermal-contact](EVIDENCE.md#epidermal-contact) · [epidermal-trial](EVIDENCE.md#epidermal-trial) · [epidermal-stain](EVIDENCE.md#epidermal-stain) · [peli-basal](EVIDENCE.md#peli-basal) · [peli-structure](EVIDENCE.md#peli-structure) · [peli-challenge](EVIDENCE.md#peli-challenge) · [bali-basal](EVIDENCE.md#bali-basal) · [bali-challenge](EVIDENCE.md#bali-challenge) · [adrn-intact](EVIDENCE.md#adrn-intact) · [adrn-curve](EVIDENCE.md#adrn-curve) · [bali-china](EVIDENCE.md#bali-china) · [barrier-active](EVIDENCE.md#barrier-active) · [barrier-granada](EVIDENCE.md#barrier-granada) · [flg-cohesion](EVIDENCE.md#flg-cohesion) · [flg-return](EVIDENCE.md#flg-return)

<a id="da.episode"></a>
### Episode as unit of count

*Design or analysis term · First dictionary* · `da.episode`

One occurrence of an illness. A person can have several, and a rule is needed to say when one ends and the next begins.

**Distinguish** — Person with at least one event; Treatment episode

Also indexed under · Episode; participant; person-years

Source wording · COSTOP: repeat episodes of clinical malaria counted after a not-at-risk window \[C2-O1\]

Questions · [Neutropenia over time](ATLAS.md#neutropenia-course)

Evidence · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [french-episodes](EVIDENCE.md#french-episodes) · [french-adults](EVIDENCE.md#french-adults) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [zoe-donor](EVIDENCE.md#zoe-donor) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion) · [costop-episodes](EVIDENCE.md#costop-episodes) · [allo-repeat](EVIDENCE.md#allo-repeat) · [vexas-japan-events](EVIDENCE.md#vexas-japan-events) · [caps-registry-serious](EVIDENCE.md#caps-registry-serious) · [spleen-ica-history](EVIDENCE.md#spleen-ica-history) · [lad-admissions](EVIDENCE.md#lad-admissions)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [P01-P4](INVENTORY.md#p01-p4), [P01-P5](INVENTORY.md#p01-p5), [P03-P10](INVENTORY.md#p03-p10), [P04-P11](INVENTORY.md#p04-p11), [P05-P4](INVENTORY.md#p05-p4), [P05-P12](INVENTORY.md#p05-p12)

<a id="cell.epithelium"></a>
### Epithelial cell

*Cell or cell state · Atlas draft* · `cell.epithelium`

A cell forming a lining or surface. Epithelial cells provide a physical boundary and participate in sensing, secretion and repair.

**Distinguish** — The cell composition and architecture of different surfaces can change the interpretation of a bulk tissue measurement.

Also indexed under · epithelium

- Concept · [CL:0000066](https://purl.obolibrary.org/obo/CL_0000066) · epithelial cell (2026-12-22, checked 2026-12-27)

Evidence · [wound-program](EVIDENCE.md#wound-program) · [wound-cover](EVIDENCE.md#wound-cover) · [pal-severe](EVIDENCE.md#pal-severe) · [cftr-sweat](EVIDENCE.md#cftr-sweat) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-flares](EVIDENCE.md#cftr-flares) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [bowel-epithelium](EVIDENCE.md#bowel-epithelium) · [airway-cell-map](EVIDENCE.md#airway-cell-map)

<a id="event.ebv"></a>
### Epstein–Barr virus infection

*Organism or syndrome · Atlas draft* · `event.ebv`

Clinical or laboratory evidence involving Epstein–Barr virus, reported in several immune states.

**Distinguish** — Viral detection, symptomatic infection and lymphoproliferative disease require different evidence.

Also indexed under · EBV · Epstein-Barr virus

Evidence · [hlh-concurrent](EVIDENCE.md#hlh-concurrent) · [transfer-response](EVIDENCE.md#transfer-response) · [node-cvid-detection](EVIDENCE.md#node-cvid-detection)

<a id="read.esr"></a>
### Erythrocyte sedimentation rate

*Host measurement · Atlas draft* · `read.esr`

The distance red cells settle in a tube of blood over a specified period, commonly an hour. It serves as an indirect inflammatory marker.

**Distinguish** — It depends in part on plasma proteins and blood characteristics. A change is distinct from changes in joint findings and reported pain.

Also indexed under · ESR · Sedimentation rate

Questions · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis)

Evidence · [ana-esr](EVIDENCE.md#ana-esr) · [arthritis-indices](EVIDENCE.md#arthritis-indices)

<a id="og.escherichia-coli"></a>
### Escherichia coli

*Organism or syndrome · First dictionary* · `og.escherichia-coli`

A Gram-negative bacterium of the gut that causes urinary, abdominal and bloodstream infections.

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [P01-P4](INVENTORY.md#p01-p4)

<a id="state.hiv"></a>
### Established HIV infection

*Immune state · Atlas draft* · `state.hiv`

A population defined by established HIV infection. Treatment history and immune status at the time of study must be specified separately.

**Distinguish** — The broad population can include people with and without stable antiretroviral therapy.

Also indexed under · HIV · Human immunodeficiency virus

- Concept · [MONDO:0005109](https://purl.obolibrary.org/obo/MONDO_0005109) · HIV infectious disease (2026-12-01, checked 2026-12-27)

Clinical settings · [HIV treatment and cell recovery](SETTINGS.md#hiv-count) · [Vaccination in people living with HIV](SETTINGS.md#hiv-vaccine) · [Vaccination in pregnancy and early life](SETTINGS.md#maternal) · [Neurological outcomes after meningitis](SETTINGS.md#meningitis)

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv) · [Influenza schedules and illness](ATLAS.md#influenza-comparators) · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [hiv-hai](EVIDENCE.md#hiv-hai) · [hiv-flu](EVIDENCE.md#hiv-flu) · [silcaat-cd4](EVIDENCE.md#silcaat-cd4) · [silcaat-events](EVIDENCE.md#silcaat-events) · [silcaat-illness](EVIDENCE.md#silcaat-illness) · [esprit-cd4](EVIDENCE.md#esprit-cd4) · [esprit-events](EVIDENCE.md#esprit-events) · [esprit-illness](EVIDENCE.md#esprit-illness) · [sa-mothers-hiv](EVIDENCE.md#sa-mothers-hiv) · [bee-primary](EVIDENCE.md#bee-primary) · [bee-late](EVIDENCE.md#bee-late) · [bee-registry](EVIDENCE.md#bee-registry) · [mil-hbv-response](EVIDENCE.md#mil-hbv-response) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events) · [mil-hbv-chronic](EVIDENCE.md#mil-hbv-chronic) · [mil-hbv-overall](EVIDENCE.md#mil-hbv-overall) · [meningitis-survivors](EVIDENCE.md#meningitis-survivors) · [il2-proliferation](EVIDENCE.md#il2-proliferation) · [il2-selected](EVIDENCE.md#il2-selected) · [il2-marker](EVIDENCE.md#il2-marker) · [il2-functional](EVIDENCE.md#il2-functional) · [canada-hai](EVIDENCE.md#canada-hai) · [canada-influenza](EVIDENCE.md#canada-influenza) · [uptake-antibodies](EVIDENCE.md#uptake-antibodies) · [uptake-illness](EVIDENCE.md#uptake-illness) · [clinic-cd4](EVIDENCE.md#clinic-cd4) · [clinic-symptoms](EVIDENCE.md#clinic-symptoms) · [clinic-influenza](EVIDENCE.md#clinic-influenza)

<a id="drug.etanercept"></a>
### Etanercept

*Perturbation · Atlas draft* · `drug.etanercept`

A TNF inhibitor studied in inflammatory arthritis.

**Distinguish** — In a trial with a regional choice of TNF inhibitor, a pooled result cannot isolate etanercept.

- Ingredient · [RxNorm:214555](https://rxnav.nlm.nih.gov/REST/rxcui/214555/properties.json) · etanercept (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.etanercept)

Clinical settings · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Which definition makes someone a responder?](ATLAS.md#jak-responses)

Evidence · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [psa-vaccine](EVIDENCE.md#psa-vaccine) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

<a id="da.incidence-rate-episodes"></a>
### Events or episodes per person-time

*Design or analysis term · First dictionary* · `da.incidence-rate-episodes`

The number of events or episodes, repeat ones included, divided by the person-time at risk.

**Distinguish** — People with an event per person-time; Incidence proportion

Also indexed under · Incidence

Source wording · COSTOP: "incidence": all episodes per 100 person-years \[C2-O2\]

Broader concept · [Incidence (new cases over a period)](#da.incidence)

Evidence · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [ad-pool-herpes](EVIDENCE.md#ad-pool-herpes) · [cvid-trough](EVIDENCE.md#cvid-trough) · [costop-episodes](EVIDENCE.md#costop-episodes) · [tralo-skin](EVIDENCE.md#tralo-skin) · [tralo-eczema](EVIDENCE.md#tralo-eczema) · [ana-rate](EVIDENCE.md#ana-rate) · [ana-background](EVIDENCE.md#ana-background)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [P01-C3](INVENTORY.md#p01-c3), [P02-P4](INVENTORY.md#p02-p4), [P03-P3](INVENTORY.md#p03-p3), [P03-P5](INVENTORY.md#p03-p5), [P03-P15](INVENTORY.md#p03-p15), [P05-P3](INVENTORY.md#p05-p3), [P05-P10](INVENTORY.md#p05-p10)

<a id="da.ever-treated-exposure"></a>
### Ever-treated exposure

*Design or analysis term · First dictionary* · `da.ever-treated-exposure`

An exposure recorded as having received a treatment at some point, with no information on whether the person was on it when an event occurred.

**Distinguish** — on treatment at the time of the event

Also indexed under · IgG replacement, ever

Source wording · USIDNET-XLA: registry field: received IgG replacement "at some point" \[P05-P1\]

Prior inventory · [P05-P1](INVENTORY.md#p05-p1)

<a id="drug.everolimus"></a>
### Everolimus

*Perturbation · Atlas draft* · `drug.everolimus`

An inhibitor of the mTOR signaling pathway. Kidney transplant studies evaluated it in combination with other maintenance treatments.

**Distinguish** — Several trial regimens also change exposure to a calcineurin inhibitor, so the contrast can involve more than replacing one drug.

Also indexed under · Everolimus maintenance therapy

- Ingredient · [RxNorm:141704](https://rxnav.nlm.nih.gov/REST/rxcui/141704/properties.json) · everolimus (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.everolimus)

Clinical settings · [Kidney graft regimens and the definition of infection](SETTINGS.md#transform)

Questions · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting) · [Detection and injury in the graft](ATLAS.md#bk-organ) · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [amc-b](EVIDENCE.md#amc-b) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells) · [transform-dsa](EVIDENCE.md#transform-dsa) · [transform-new](EVIDENCE.md#transform-new) · [transform-on](EVIDENCE.md#transform-on) · [transform-stop](EVIDENCE.md#transform-stop) · [transform-all](EVIDENCE.md#transform-all) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [transform-fungal](EVIDENCE.md#transform-fungal) · [transform-viral](EVIDENCE.md#transform-viral) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-biopsy](EVIDENCE.md#transform-biopsy) · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome) · [transform-bk-any](EVIDENCE.md#transform-bk-any) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs)

<a id="event.concurrent"></a>
### Evidence of concurrent infection

*Clinical event · Atlas draft* · `event.concurrent`

Clinical or laboratory evidence of infection around the time another condition is evaluated.

**Distinguish** — Timing alone cannot identify which condition came first. A positive test can have several interpretations.

Evidence · [hlh-concurrent](EVIDENCE.md#hlh-concurrent) · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap) · [real-hlh-initial](EVIDENCE.md#real-hlh-initial)

<a id="pt.ex-vivo-microbial-stimulation"></a>
### Ex vivo stimulation with a microbial preparation

*Perturbation · First dictionary* · `pt.ex-vivo-microbial-stimulation`

A bacterial, fungal or purified-ligand preparation added to human cells in an assay to provoke a response. An assay input, not an infection.

**Distinguish** — infection; controlled human challenge with an organism; the cause of an illness; Ex vivo stimulation with interferon beta

Also indexed under · Stimulus (bacterium, fungus or ligand)

Source wording · HFGP-200FG: "stimulus": a preparation added to cells in an assay \[H2-O1\]

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-pt.ex-vivo-microbial-stimulation)

Evidence · [hfgp-spread](EVIDENCE.md#hfgp-spread) · [hfgp-groups](EVIDENCE.md#hfgp-groups)

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [H2-O2](INVENTORY.md#h2-o2), [H2-O3](INVENTORY.md#h2-o3), [H2-O4](INVENTORY.md#h2-o4), [P01-H6](INVENTORY.md#p01-h6)

<a id="pt.ex-vivo-interferon-beta"></a>
### Ex vivo stimulation with interferon beta

*Perturbation · First dictionary* · `pt.ex-vivo-interferon-beta`

Recombinant interferon beta, a type I interferon, added to human cells in culture to provoke a response.

**Distinguish** — Ex vivo stimulation with a microbial preparation; interferon produced by the cells themselves

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-pt.ex-vivo-interferon-beta)

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response)

Evidence · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O1](INVENTORY.md#h1-o1), [H1-O2](INVENTORY.md#h1-o2), [H1-O3](INVENTORY.md#h1-o3), [H1-O4](INVENTORY.md#h1-o4)

<a id="pt.exercise"></a>
### Exercise exposure

*Perturbation · Atlas draft* · `pt.exercise`

A defined period of physical activity or a training program observed in a human study.

**Distinguish** — A blood draw around a single exercise session, an assignment to a training program and habitual activity describe different exposures.

Also indexed under · Exercise training

Study comparisons · [Supportive care, activity and environment](INTERVENTIONS.md#tx-pt.exercise)

Clinical settings · [Exercise and reported respiratory illness](SETTINGS.md#physical-activity)

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution)

Evidence · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [exercise-monocytes](EVIDENCE.md#exercise-monocytes) · [mepari-vaccine](EVIDENCE.md#mepari-vaccine) · [mepari-illness](EVIDENCE.md#mepari-illness) · [mepari2-events](EVIDENCE.md#mepari2-events) · [mepari2-burden](EVIDENCE.md#mepari2-burden) · [mepari2-tested](EVIDENCE.md#mepari2-tested)

<a id="fn.expand"></a>
### Expand a responding population

*Function · Atlas draft* · `fn.expand`

Increase the number of cells in a defined population over time.

**Distinguish** — A higher share of sampled cells could result from contraction of other populations, local recruitment or variable sample yield.

Broader concept · [F06](ATLAS.md#f06)

- Example · [GO:0046651](https://www.ebi.ac.uk/QuickGO/term/GO:0046651) · lymphocyte proliferation (2026-07-26, checked 2026-12-27) · A larger sampled population can also reflect immigration or reduced loss.

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones) · [Lymphocyte responses in Fanconi anemia](ATLAS.md#marrow-proliferation)

Evidence · [node-yield](EVIDENCE.md#node-yield) · [node-b-yield](EVIDENCE.md#node-b-yield) · [tcr-expansion](EVIDENCE.md#tcr-expansion) · [epidermal-division](EVIDENCE.md#epidermal-division) · [spleen-division](EVIDENCE.md#spleen-division)

<a id="da.exploratory-endpoint"></a>
### Exploratory end point

*Design or analysis term · First dictionary* · `da.exploratory-endpoint`

An end point outside the primary and secondary hypotheses of a trial, reported without control of the error rate across tests.

**Distinguish** — primary end point; Post hoc analysis

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P04-H6](EVIDENCE.md#p04-h6) · [varsity-early](EVIDENCE.md#varsity-early) · [sot-boost-later](EVIDENCE.md#sot-boost-later)

Prior inventory · [P02-H1](INVENTORY.md#p02-h1), [P02-H2](INVENTORY.md#p02-h2), [P04-P4](INVENTORY.md#p04-p4), [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H8](INVENTORY.md#p04-h8)

<a id="da.exposure-adjusted-risk-ratio"></a>
### Exposure-adjusted risk ratio

*Design or analysis term · First dictionary* · `da.exposure-adjusted-risk-ratio`

A ratio of event risk between groups, estimated by a regression that takes each person's time on study into account so that unequal follow-up does not distort the comparison.

**Distinguish** — a ratio of cumulative proportions

Also indexed under · Risk ratio, in the two pooled analyses

Source wording · Adult seven-trial pool: the estimate from a time-to-event exponential regression on exposure-adjusted data \[P03-P1\]

Questions · [Counting skin infection](ATLAS.md#skin-outcomes)

Evidence · [P03-P3](EVIDENCE.md#p03-p3) · [peds-pooled](EVIDENCE.md#peds-pooled) · [ad-pool-overall](EVIDENCE.md#ad-pool-overall) · [ad-pool-coded](EVIDENCE.md#ad-pool-coded) · [ad-pool-severe](EVIDENCE.md#ad-pool-severe) · [ad-pool-herpes](EVIDENCE.md#ad-pool-herpes) · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [ad-pool-other](EVIDENCE.md#ad-pool-other)

Prior inventory · [P03-P1](INVENTORY.md#p03-p1), [P03-P2](INVENTORY.md#p03-p2), [P03-P3](INVENTORY.md#p03-p3), [P03-P4](INVENTORY.md#p03-p4), [P03-P5](INVENTORY.md#p03-p5), [P03-P6](INVENTORY.md#p03-p6), [P03-P7](INVENTORY.md#p03-p7), [P03-P15](INVENTORY.md#p03-p15)

<a id="read.f2isop"></a>
### F2-isoprostanes

*Host measurement · Atlas draft* · `read.f2isop`

Compounds formed during lipid oxidation. Their plasma concentration can serve as a marker of oxidative injury.

**Distinguish** — A circulating marker cannot locate the affected tissue. A secondary time point can differ from the prespecified one.

Also indexed under · F2-IsoP

Evidence · [sepsis-oxidation](EVIDENCE.md#sepsis-oxidation)

<a id="state.fcas"></a>
### Familial cold autoinflammatory syndrome

*Immune state · Atlas draft* · `state.fcas`

An inherited autoinflammatory condition in the CAPS spectrum in which cold exposure can precede systemic inflammatory symptoms.

**Distinguish** — Fever during an inflammatory episode does not identify an infectious cause.

Also indexed under · FCAS

- Concept · [MONDO:0018768](https://purl.obolibrary.org/obo/MONDO_0018768) · familial cold autoinflammatory syndrome (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Autoinflammatory disorders](CONDITIONS.md#dx-state.fcas)

Clinical settings · [Inherited autoinflammatory syndromes](SETTINGS.md#periodic-fever)

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing)

Evidence · [cold-symptoms](EVIDENCE.md#cold-symptoms) · [cold-sites](EVIDENCE.md#cold-sites) · [cold-secretion](EVIDENCE.md#cold-secretion) · [fcas-registry-serious](EVIDENCE.md#fcas-registry-serious)

<a id="state.hlh"></a>
### Familial hemophagocytic lymphohistiocytosis

*Immune state · Atlas draft* · `state.hlh`

An inherited form of dysregulated immune activation. Different forms can affect different steps in cytotoxic lymphocyte function.

**Distinguish** — HLH can occur outside inherited disease. Finding an infection during a presentation does not classify its genetic basis.

Also indexed under · familial HLH · FHL · familial haemophagocytic lymphohistiocytosis

Broader concept · [Haemophagocytic lymphohistiocytosis](#is.haemophagocytic-lymphohistiocytosis)

- Concept · [MONDO:0015541](https://purl.obolibrary.org/obo/MONDO_0015541) · hereditary hemophagocytic lymphohistiocytosis (2026-12-01, checked 2026-12-27) · This term specifies an inherited disorder. The broader hemophagocytic syndrome has a separate entry.

IUIS 2026 · [Immune dysregulation](CONDITIONS.md#dx-state.hlh)

Clinical settings · [Familial and primary hemophagocytic syndromes](SETTINGS.md#cytotoxic-disorders)

Questions · [Delivery and target loss](ATLAS.md#granule-release)

Evidence · [hlh-release](EVIDENCE.md#hlh-release) · [hlh-assays](EVIDENCE.md#hlh-assays) · [hlh-concurrent](EVIDENCE.md#hlh-concurrent) · [hlh-timing](EVIDENCE.md#hlh-timing) · [hlh-fatal](EVIDENCE.md#hlh-fatal)

<a id="state.fmf"></a>
### Familial Mediterranean fever

*Immune state · Atlas draft* · `state.fmf`

An inherited autoinflammatory disorder with recurrent inflammatory episodes, often involving fever and serosal surfaces.

**Distinguish** — Treatment-resistant trial populations may differ from the broader disorder.

Also indexed under · FMF · crFMF

- Concept · [MONDO:0018088](https://purl.obolibrary.org/obo/MONDO_0018088) · familial Mediterranean fever (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Autoinflammatory disorders](CONDITIONS.md#dx-state.fmf)

Clinical settings · [Inherited autoinflammatory syndromes](SETTINGS.md#periodic-fever)

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

Evidence · [fmf-control](EVIDENCE.md#fmf-control) · [fmf-infections](EVIDENCE.md#fmf-infections) · [fmf-extension](EVIDENCE.md#fmf-extension) · [fmf-extension-infection](EVIDENCE.md#fmf-extension-infection)

<a id="state.fanconi"></a>
### Fanconi anemia

*Immune state · Atlas draft* · `state.fanconi`

An inherited disorder of DNA repair with variable blood cell production, bone marrow failure and other systemic features. Several genetic forms share the clinical name.

**Distinguish** — Marrow failure severity, prior transplant and current immune measurements are distinct facts. The name also differs from renal Fanconi syndrome.

Also indexed under · Fanconi anaemia · FA marrow failure

- Concept · [MONDO:0019391](https://purl.obolibrary.org/obo/MONDO_0019391) · Fanconi anemia (2026-12-01, checked 2026-12-27) · Includes several genetic forms. The studies use a clinical or laboratory diagnosis and report varying marrow status.

IUIS 2026 · [Bone marrow failure](CONDITIONS.md#dx-state.fanconi)

Clinical settings · [Fanconi anemia and marrow failure](SETTINGS.md#fanconi)

Questions · [Lymphocyte responses in Fanconi anemia](ATLAS.md#marrow-proliferation) · [A blood response and an oral test](ATLAS.md#fanconi-antibodies)

Evidence · [fa-proliferation](EVIDENCE.md#fa-proliferation) · [fa-mitogen](EVIDENCE.md#fa-mitogen) · [fa-bcell](EVIDENCE.md#fa-bcell) · [fa-oral-baseline](EVIDENCE.md#fa-oral-baseline) · [fa-adjustment](EVIDENCE.md#fa-adjustment) · [fa-vaccine-follow](EVIDENCE.md#fa-vaccine-follow) · [fa-titer-prior](EVIDENCE.md#fa-titer-prior) · [fa-oral-titer](EVIDENCE.md#fa-oral-titer) · [fa-oral-test](EVIDENCE.md#fa-oral-test) · [fa-oral-new](EVIDENCE.md#fa-oral-new)

<a id="read.fatigue-dryness"></a>
### Fatigue or dryness response

*Host measurement · Atlas draft* · `read.fatigue-dryness`

A responder outcome that counts a specified improvement in either fatigue or oral dryness. TRACTISS used a reduction of at least 30% in either symptom.

**Distinguish** — The response rate cannot be interpreted as the fraction who improved on both symptoms or on dryness alone.

Also indexed under · TRACTISS response · Fatigue or oral dryness

Evidence · [tractiss-response](EVIDENCE.md#tractiss-response)

<a id="mol.fcg"></a>
### Fc gamma receptor

*Molecule or complex · Atlas draft* · `mol.fcg`

A member of a receptor family that recognizes the Fc region of IgG. Family members differ in expression and signaling.

**Distinguish** — A surface measurement of a receptor does not establish what happened to an antibody-bound target.

Also indexed under · FcγR · IgG Fc receptor

- Example gene · [HGNC:3618](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3618) · FCGR2B (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P31994 · Encodes the linked example P31994.
- Example gene · [HGNC:3619](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3619) · FCGR3A (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P08637 · Encodes the linked example P08637.
- Example protein · [UniProtKB:P08637](https://www.uniprot.org/uniprotkb/P08637/entry) · Low affinity immunoglobulin gamma Fc region receptor III-A (Reviewed human record, checked 2026-12-27) · paired with HGNC:3619 · A member of the receptor family. The atlas term includes multiple subtypes.
- Example protein · [UniProtKB:P31994](https://www.uniprot.org/uniprotkb/P31994/entry) · Low affinity immunoglobulin gamma Fc region receptor II-b (Reviewed human record, checked 2026-12-27) · paired with HGNC:3618 · A member of the receptor family. The atlas term includes multiple subtypes.

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [liver-signal](EVIDENCE.md#liver-signal)

<a id="event.fn"></a>
### Febrile neutropenia

*Clinical event · Atlas draft* · `event.fn`

Fever accompanied by a low neutrophil count under a specified timing and threshold rule.

**Distinguish** — A microbiologically documented infection requires additional evidence. Studies can use different temperature sites and cutoffs.

Also indexed under · FN

Questions · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery) · [Counting fever during neutropenia](ATLAS.md#fever-comparators) · [Timing of neutrophil recovery](ATLAS.md#engraftment-time)

Evidence · [tc-febrile](EVIDENCE.md#tc-febrile) · [tc-admit](EVIDENCE.md#tc-admit) · [pal-fever](EVIDENCE.md#pal-fever) · [adult-fever](EVIDENCE.md#adult-fever) · [marrow-fever](EVIDENCE.md#marrow-fever) · [tc-hk-fever](EVIDENCE.md#tc-hk-fever) · [tc-hk-admit](EVIDENCE.md#tc-hk-admit) · [tc-charts](EVIDENCE.md#tc-charts)

<a id="site.femur"></a>
### Femoral head marrow

*Tissue or compartment · Atlas draft* · `site.femur`

The blood-forming and supporting tissue in the upper end of the thigh bone.

**Distinguish** — A sample removed at hip surgery may have a different composition from an aspirate taken at another skeletal site.

- Broader category · [UBERON:0002371](https://purl.obolibrary.org/obo/UBERON_0002371) · bone marrow (2026-11-05, checked 2026-12-27) · Bone marrow from a specific surgical site is only one of many possible samples.
- Related structure · [UBERON:0006767](https://purl.obolibrary.org/obo/UBERON_0006767) · head of femur (2026-11-05, checked 2026-12-27) · The atlas term specifies the marrow within this structure.

Evidence · [femur-map](EVIDENCE.md#femur-map)

<a id="mol.ferritin"></a>
### Ferritin

*Molecule or complex · Atlas draft* · `mol.ferritin`

An iron storage protein. Circulating concentrations can reflect both iron stores and an inflammatory response.

**Distinguish** — A high value during acute illness may have different implications from a high value after inflammation settles.

- Broader category · [GO:0070288](https://www.ebi.ac.uk/QuickGO/term/GO:0070288) · ferritin complex (2026-07-26, checked 2026-12-27) · The atlas considers human ferritin, including circulating measurements.

Questions · [Measures of response in primary HLH](ATLAS.md#hlh-activation)

Evidence · [iron-markers](EVIDENCE.md#iron-markers) · [real-hlh-ferritin](EVIDENCE.md#real-hlh-ferritin)

<a id="ev.fever"></a>
### Fever

*Clinical event · First dictionary* · `ev.fever`

A raised body temperature counted as a clinical outcome in its own right, without a stated cause.

**Distinguish** — Any infection

Evidence · [tc-febrile](EVIDENCE.md#tc-febrile) · [gut-bloodstream](EVIDENCE.md#gut-bloodstream) · [fmf-control](EVIDENCE.md#fmf-control) · [mkd-control](EVIDENCE.md#mkd-control) · [traps-control](EVIDENCE.md#traps-control) · [fmf-extension](EVIDENCE.md#fmf-extension) · [dhaka-feeding](EVIDENCE.md#dhaka-feeding) · [uganda-temperature](EVIDENCE.md#uganda-temperature) · [uganda-illness](EVIDENCE.md#uganda-illness) · [marrow-fever](EVIDENCE.md#marrow-fever) · [lad2-course](EVIDENCE.md#lad2-course)

Prior inventory · [P01-P2](INVENTORY.md#p01-p2)

<a id="cell.fibroblast"></a>
### Fibroblast

*Cell or cell state · Atlas draft* · `cell.fibroblast`

A connective tissue cell that contributes to the surrounding matrix and participates in tissue maintenance and repair.

**Distinguish** — Several states can be present within the same wound. A marker change does not establish mechanical strength of the tissue.

- Concept · [CL:0000057](https://purl.obolibrary.org/obo/CL_0000057) · fibroblast (2026-12-22, checked 2026-12-27)

Evidence · [human-wound-map](EVIDENCE.md#human-wound-map)

<a id="mol.flg"></a>
### Filaggrin

*Molecule or complex · Atlas draft* · `mol.flg`

A protein associated with the formation of the outer epidermis. The FLG gene encodes a precursor from which filaggrin is produced.

**Distinguish** — A genetic result, the abundance of an RNA transcript in a biopsy and barrier function in a living person are distinct measurements.

Also indexed under · FLG · Profilaggrin

- Encoding gene · [HGNC:3748](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3748) · FLG (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P20930
- Human protein · [UniProtKB:P20930](https://www.uniprot.org/uniprotkb/P20930/entry) · Filaggrin (Reviewed human record, checked 2026-12-27) · paired with HGNC:3748

Questions · [Skin gene expression and clinical recovery](ATLAS.md#skin-transcripts) · [Filaggrin and the skin barrier](ATLAS.md#skin-inheritance)

Evidence · [explore-rna](EVIDENCE.md#explore-rna) · [ad-flg-history](EVIDENCE.md#ad-flg-history) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [flg-cohesion](EVIDENCE.md#flg-cohesion) · [flg-return](EVIDENCE.md#flg-return)

<a id="is.filaggrin-null-variant-carriage"></a>
### Filaggrin null variant carriage

*Immune state · First dictionary* · `is.filaggrin-null-variant-carriage`

Carrying one or more loss-of-function variants in FLG, the gene for the skin barrier protein filaggrin. A genotype, not a measurement of the barrier.

**Distinguish** — a measured barrier defect; Atopic dermatitis

Source wording · ADVN genetics: genotype for the loss-of-function variants R501X and 2282del4 \[P03-P9\] \| Singapore FLG series: 22 FLG loss-of-function variants genotyped \[P03-P10\]

Clinical settings · [Atopic dermatitis and inherited barrier variation](SETTINGS.md#eczema-history)

Questions · [Filaggrin and the skin barrier](ATLAS.md#skin-inheritance)

Evidence · [ad-flg-history](EVIDENCE.md#ad-flg-history) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [flg-cohesion](EVIDENCE.md#flg-cohesion) · [flg-return](EVIDENCE.md#flg-return)

Prior inventory · [P03-P9](INVENTORY.md#p03-p9), [P03-P10](INVENTORY.md#p03-p10)

<a id="fn.filter"></a>
### Filter circulating cells and particles

*Function · Atlas draft* · `fn.filter`

Remove selected particles, damaged cells or cellular inclusions as blood passes through an organ.

**Distinguish** — A large organ may have impaired filtering function. Blood disappearance and retention at a particular site are separate measurements.

Broader concept · [F07](ATLAS.md#f07)

Questions · [Splenic filtration](ATLAS.md#splenic-filter) · [Antibody responses with an absent spleen](ATLAS.md#splenic-origins) · [Size and function of the spleen](ATLAS.md#infant-spleen) · [Prevention at different ages](ATLAS.md#spleen-prevention)

Evidence · [spleen-filter](EVIDENCE.md#spleen-filter) · [baby-filtration](EVIDENCE.md#baby-filtration)

<a id="drug.fingolimod"></a>
### Fingolimod

*Perturbation · Atlas draft* · `drug.fingolimod`

A sphingosine-1-phosphate receptor modulator that changes lymphocyte circulation. Trials in multiple sclerosis have monitored blood counts and clinical events.

**Distinguish** — A fall in circulating lymphocytes can occur with redistribution. Data from one clinical form of multiple sclerosis have limited generalizability.

Also indexed under · FTY720

- Ingredient · [RxNorm:1012892](https://rxnav.nlm.nih.gov/REST/rxcui/1012892/properties.json) · fingolimod (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.fingolimod)

Clinical settings · [Maintenance treatment for multiple sclerosis](SETTINGS.md#ms-treatment)

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes)

Evidence · [informs-count](EVIDENCE.md#informs-count) · [informs-all](EVIDENCE.md#informs-all) · [informs-respiratory](EVIDENCE.md#informs-respiratory) · [informs-steroids](EVIDENCE.md#informs-steroids) · [fingolimod-return](EVIDENCE.md#fingolimod-return) · [fingolimod-synthesis](EVIDENCE.md#fingolimod-synthesis)

<a id="event.bacterial-fungal"></a>
### First qualifying bacterial or fungal infection

*Clinical event · Atlas draft* · `event.bacterial-fungal`

A combined endpoint that counts the first bacterial infection meeting the trial’s severity rule or an invasive fungal infection within the study window.

**Distinguish** — A difference in the combined outcome need not apply to both components. The study must specify bacterial severity and how it identifies fungal disease.

Also indexed under · Combined bacterial and fungal endpoint

Questions · [Timing of neutrophil recovery](ATLAS.md#engraftment-time)

Evidence · [cord-expanded-events](EVIDENCE.md#cord-expanded-events) · [cord-expanded-risk](EVIDENCE.md#cord-expanded-risk)

<a id="cell.fdc"></a>
### Follicular dendritic cell

*Cell or cell state · Atlas draft* · `cell.fdc`

A stromal cell that forms part of the follicular network and can retain antigen for B cells.

**Distinguish** — These cells have a different origin and role from conventional dendritic cells presenting peptide to T cells.

Also indexed under · FDC

- Concept · [CL:0000442](https://purl.obolibrary.org/obo/CL_0000442) · follicular dendritic cell (2026-12-22, checked 2026-12-27)

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

Evidence · [hiv-follicle](EVIDENCE.md#hiv-follicle)

<a id="cell.tfh"></a>
### Follicular helper T cell

*Cell or cell state · Atlas draft* · `cell.tfh`

A specialized helper T cell that interacts with B cells during antibody responses in lymphoid tissue.

**Distinguish** — Circulating cells with a similar marker pattern cannot be assumed to report activity inside a particular lymph node.

Also indexed under · Tfh · T follicular helper

- Concept · [CL:0002038](https://purl.obolibrary.org/obo/CL_0002038) · T follicular helper cell (2026-12-22, checked 2026-12-27)

Questions · [Organization of a follicle](ATLAS.md#follicular-contact) · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation) · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence) · [Vaccination in different immune states](ATLAS.md#node-immunization) · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

Evidence · [node-tfh](EVIDENCE.md#node-tfh) · [node-yield](EVIDENCE.md#node-yield) · [hiv-follicle](EVIDENCE.md#hiv-follicle) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [tfr-location](EVIDENCE.md#tfr-location) · [tfr-igg](EVIDENCE.md#tfr-igg) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [bela-donor](EVIDENCE.md#bela-donor) · [tonsil-border](EVIDENCE.md#tonsil-border) · [node-two-years](EVIDENCE.md#node-two-years) · [node-t-overlap](EVIDENCE.md#node-t-overlap) · [node-superficial](EVIDENCE.md#node-superficial) · [tonsil-helper-one](EVIDENCE.md#tonsil-helper-one) · [tonsil-area-one](EVIDENCE.md#tonsil-area-one) · [tonsil-helper-two](EVIDENCE.md#tonsil-helper-two)

<a id="cell.tfr"></a>
### Follicular regulatory T cell

*Cell or cell state · Atlas draft* · `cell.tfr`

A regulatory T-cell population associated with control of follicular B-cell responses. Some marker-defined cells are located outside germinal centers.

**Distinguish** — A name or surface phenotype cannot establish position in a tissue section or suppressive activity.

Also indexed under · Tfr

- Concept · [CL:0009113](https://purl.obolibrary.org/obo/CL_0009113) · T follicular regulatory cell (2026-12-22, checked 2026-12-27)

Questions · [Organization of a follicle](ATLAS.md#follicular-contact)

Evidence · [tfr-location](EVIDENCE.md#tfr-location) · [tfr-igg](EVIDENCE.md#tfr-igg)

<a id="og.folliculitis"></a>
### Folliculitis

*Organism or syndrome · First dictionary* · `og.folliculitis`

Superficial inflammation or infection of hair follicles, reported in trials as a coded adverse-event term.

**Distinguish** — Furuncle

Evidence · [peds-terms](EVIDENCE.md#peds-terms) · [explore-terms](EVIDENCE.md#explore-terms)

Prior inventory · [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="design.biopsy-period"></a>
### Follow-up period defined by a biopsy

*Design or analysis term · Atlas draft* · `design.biopsy-period`

A span of observation attributed to the tissue appearance at an index biopsy. A later biopsy can start another period for the same person.

**Distinguish** — The number of periods can exceed the number of participants. A single biopsy cannot verify that the tissue remained unchanged throughout follow-up.

Also indexed under · Biopsy-defined exposure period

Questions · [When the observation period begins](ATLAS.md#inflammation-intervals)

Evidence · [espresso-periods](EVIDENCE.md#espresso-periods) · [espresso-codes](EVIDENCE.md#espresso-codes)

<a id="mol.foxp3"></a>
### FOXP3

*Molecule or complex · Atlas draft* · `mol.foxp3`

A transcription factor important for the development and function of regulatory T cells.

**Distinguish** — Genetic diagnosis, detectable protein and the ability of a cell population to suppress a response are separate observations.

Also indexed under · forkhead box P3

- Encoding gene · [HGNC:6106](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6106) · FOXP3 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q9BZS1
- Human protein · [UniProtKB:Q9BZS1](https://www.uniprot.org/uniprotkb/Q9BZS1/entry) · Forkhead box protein P3 (Reviewed human record, checked 2026-12-27) · paired with HGNC:6106

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [ipex-suppression](EVIDENCE.md#ipex-suppression) · [ipex-like-marker](EVIDENCE.md#ipex-like-marker) · [ipex-treatment](EVIDENCE.md#ipex-treatment) · [aire-regulators](EVIDENCE.md#aire-regulators) · [il2-selected](EVIDENCE.md#il2-selected) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites)

<a id="read.myeloid-share"></a>
### Fraction of cells with a suppressor phenotype

*Host measurement · Atlas draft* · `read.myeloid-share`

The share of a sampled cell population meeting a study’s marker definition for myeloid-derived suppressor cells.

**Distinguish** — Methods and captions can differ on the parent population. A percentage cannot determine the activity of individual cells.

Also indexed under · MDSC percentage

Evidence · [icu-myeloid-time](EVIDENCE.md#icu-myeloid-time) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness)

<a id="pt.fucose"></a>
### Fucose supplementation

*Perturbation · Atlas draft* · `pt.fucose`

A clinical intervention reported in selected cases of leukocyte adhesion deficiency type II.

**Distinguish** — A change in circulating counts or cell surface markers in one person does not establish a consistent clinical effect across patients.

Also indexed under · L-fucose

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.fucose)

Clinical settings · [Type II leukocyte adhesion deficiency](SETTINGS.md#adhesion-type-ii)

Questions · [Movement, blood counts and a changing history](ATLAS.md#adhesion-history)

Evidence · [lad2-blood](EVIDENCE.md#lad2-blood) · [lad2-course](EVIDENCE.md#lad2-course)

<a id="hm.functional-antibody-activity"></a>
### Functional antibody activity

*Host measurement · First dictionary* · `hm.functional-antibody-activity`

What serum antibody does in an assay of function, such as opsonization leading to killing, or neutralization, reported as a titre.

**Distinguish** — Binding antibody concentration

Also indexed under · Measured antibody activity

Source wording · REIMS-PID-PCV13: opsonization titre from an opsonophagocytic killing assay \[P05-H4\]

Questions · [Antibody concentration and function](ATLAS.md#antibody-function)

Evidence · [rsv-neutralization](EVIDENCE.md#rsv-neutralization) · [kilifi-activity](EVIDENCE.md#kilifi-activity) · [kilifi-recall](EVIDENCE.md#kilifi-recall) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold)

Prior inventory · [P05-H4](INVENTORY.md#p05-h4)

<a id="read.presentation"></a>
### Functional antigen presentation

*Host measurement · Atlas draft* · `read.presentation`

An assay of whether cells displaying antigen can elicit a measured response in a recognizing lymphocyte.

**Distinguish** — A surface molecule or bound peptide alone establishes less than a functional recognition assay.

Also indexed under · Antigen presentation · Antigen-presenting cell · APC

Questions · [Antigen display and recognition](ATLAS.md#antigen-display)

Evidence · [gut-activation](EVIDENCE.md#gut-activation) · [gut-display](EVIDENCE.md#gut-display) · [gut-machinery](EVIDENCE.md#gut-machinery)

<a id="read.inhibitor-activity"></a>
### Functional C1 inhibitor activity

*Host measurement · Atlas draft* · `read.inhibitor-activity`

Measured ability of a sample to inhibit the reaction used by the study to assess C1 inhibitor function.

**Distinguish** — Functional activity, protein level, circulating C4 and swelling frequency require separate observations.

Evidence · [hae-protein](EVIDENCE.md#hae-protein)

<a id="read.complement-capacity"></a>
### Functional complement pathway activity

*Host measurement · Atlas draft* · `read.complement-capacity`

A response in a test of the sample’s ability to support a named complement pathway.

**Distinguish** — A functional result depends on several components. It is distinct from a concentration of one protein or a product of recent activation.

Questions · [Complement recovery after transplantation](ATLAS.md#c1q-function)

Evidence · [dialysis-capacity](EVIDENCE.md#dialysis-capacity) · [c1q-classical](EVIDENCE.md#c1q-classical)

<a id="read.recovery"></a>
### Functional recovery

*Clinical event · Atlas draft* · `read.recovery`

Regaining the ability to perform prior activities, assessed relative to a specified baseline after illness.

**Distinguish** — Survival, symptom resolution, organ function and physician-rated recovery have different denominators.

Also indexed under · Return to baseline · Functional status

Questions · [Recovery after illness](ATLAS.md#clinical-recovery) · [Life after hospital discharge](ATLAS.md#covid-rehabilitation)

Evidence · [recovery-survival](EVIDENCE.md#recovery-survival) · [recovery-function](EVIDENCE.md#recovery-function) · [recovery-symptoms](EVIDENCE.md#recovery-symptoms) · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [phosp-recovery](EVIDENCE.md#phosp-recovery) · [phosp-proteins](EVIDENCE.md#phosp-proteins)

<a id="og.furuncle"></a>
### Furuncle

*Organism or syndrome · First dictionary* · `og.furuncle`

A boil: a deep bacterial infection of a hair follicle, reported in trials as a coded adverse-event term.

**Distinguish** — Folliculitis

Also indexed under · Boil

Evidence · [P03-P8](EVIDENCE.md#p03-p8) · [peds-terms](EVIDENCE.md#peds-terms)

Prior inventory · [P03-P8](INVENTORY.md#p03-p8), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17)

<a id="cell.gd"></a>
### Gamma delta T cell

*Cell or cell state · Atlas draft* · `cell.gd`

A T lymphocyte bearing a receptor made of gamma and delta chains. The distribution of its subsets varies across tissues.

**Distinguish** — A receptor type is a lineage feature. It does not define a memory state or the response to an individual antigen.

Also indexed under · γδ T cell · TCR gamma delta

- Concept · [CL:0000798](https://purl.obolibrary.org/obo/CL_0000798) · gamma-delta T cell (2026-12-22, checked 2026-12-27)

Evidence · [childhood-lineage](EVIDENCE.md#childhood-lineage)

<a id="event.ge-reported"></a>
### Gastroenteritis report

*Clinical event · Atlas draft* · `event.ge-reported`

A clinical episode recorded as gastroenteritis in a study or safety assessment.

**Distinguish** — This label alone does not confirm an infectious cause. Specific viral codes, diarrhea reports and confirmed enteric syndromes can have different definitions.

Also indexed under · Gastroenteritis

Evidence · [leap-ge](EVIDENCE.md#leap-ge) · [palisade-ge](EVIDENCE.md#palisade-ge)

<a id="da.geometric-mean-concentration"></a>
### Geometric mean concentration (GMC)

*Design or analysis term · First dictionary* · `da.geometric-mean-concentration`

The geometric mean of antibody concentrations across the people in a group.

**Distinguish** — Geometric mean count (GMC); geometric mean titre; Humoral vaccine response (fold rise)

Also indexed under · GMC

Source wording · ZOE-HSCT: geometric mean concentration of antibody \[P04-H1\]

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [transplant-early-igg](EVIDENCE.md#transplant-early-igg)

Prior inventory · [P02-H4](INVENTORY.md#p02-h4), [P02-H5](INVENTORY.md#p02-h5), [P04-H1](INVENTORY.md#p04-h1), [P04-H9](INVENTORY.md#p04-h9)

<a id="da.geometric-mean-count"></a>
### Geometric mean count (GMC)

*Design or analysis term · First dictionary* · `da.geometric-mean-count`

The geometric mean, across the people in a group, of a count of responding cells such as spot-forming cells.

**Distinguish** — Geometric mean concentration (GMC); geometric mean titre

Also indexed under · GMC

Source wording · V212-001: geometric mean count of spot-forming cells (Boeckh 2020) \[P04-H6\]

Prior inventory · [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H8](INVENTORY.md#p04-h8)

<a id="design.gmt-ratio"></a>
### Geometric mean titer ratio

*Design or analysis term · Atlas draft* · `design.gmt-ratio`

The quotient of two geometric mean titers for a specified assay and time. Adjusted estimates may account for baseline titers and other variables.

**Distinguish** — This comparison between groups differs from the fold increase within each person. It does not give a probability of illness.

Also indexed under · GMT ratio · GMR

Evidence · [mf-all](EVIDENCE.md#mf-all) · [vroom-interim](EVIDENCE.md#vroom-interim) · [vroom-binding](EVIDENCE.md#vroom-binding) · [vroom-later](EVIDENCE.md#vroom-later) · [vroom-activity](EVIDENCE.md#vroom-activity)

<a id="site.gc"></a>
### Germinal center

*Tissue or compartment · Atlas draft* · `site.gc`

An organized area of lymphoid tissue where activated B cells proliferate and undergo selection with other cells.

**Distinguish** — A germinal center response is distinct from a transient blood plasmablast peak.

Also indexed under · Germinal centre · GC

- Concept · [UBERON:0010754](https://purl.obolibrary.org/obo/UBERON_0010754) · germinal center (2026-11-05, checked 2026-12-27)

Questions · [Organization of a follicle](ATLAS.md#follicular-contact) · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence) · [Structure and output in antibody deficiency](ATLAS.md#node-output) · [Vaccination in different immune states](ATLAS.md#node-immunization)

Evidence · [node-tfh](EVIDENCE.md#node-tfh) · [node-binding](EVIDENCE.md#node-binding) · [node-overlap](EVIDENCE.md#node-overlap) · [node-persistence](EVIDENCE.md#node-persistence) · [node-affinity](EVIDENCE.md#node-affinity) · [node-yield](EVIDENCE.md#node-yield) · [node-b-yield](EVIDENCE.md#node-b-yield) · [node-all-lineages](EVIDENCE.md#node-all-lineages) · [tfr-location](EVIDENCE.md#tfr-location) · [tfr-igg](EVIDENCE.md#tfr-igg) · [node-evolution](EVIDENCE.md#node-evolution) · [mrna-node](EVIDENCE.md#mrna-node) · [graft-node](EVIDENCE.md#graft-node) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [tonsil-border](EVIDENCE.md#tonsil-border) · [node-two-years](EVIDENCE.md#node-two-years) · [node-superficial](EVIDENCE.md#node-superficial) · [node-cvid-structure](EVIDENCE.md#node-cvid-structure) · [node-cvid-plasma](EVIDENCE.md#node-cvid-plasma) · [node-cvid-detection](EVIDENCE.md#node-cvid-detection) · [tonsil-helper-one](EVIDENCE.md#tonsil-helper-one) · [tonsil-b-one](EVIDENCE.md#tonsil-b-one) · [tonsil-area-one](EVIDENCE.md#tonsil-area-one) · [tonsil-helper-two](EVIDENCE.md#tonsil-helper-two) · [tonsil-b-two](EVIDENCE.md#tonsil-b-two) · [tonsil-hypertrophy](EVIDENCE.md#tonsil-hypertrophy)

<a id="read.gc-appearance"></a>
### Germinal center appearance

*Host measurement · Atlas draft* · `read.gc-appearance`

The pathologist’s assessment of whether centers are visible and whether their boundaries and internal regions can be distinguished.

**Distinguish** — Well-defined and poorly defined centers can appear in the same specimen. Appearance alone cannot measure antibody production.

Also indexed under · Germinal center morphology

Questions · [Structure and output in antibody deficiency](ATLAS.md#node-output)

Evidence · [node-cvid-structure](EVIDENCE.md#node-cvid-structure) · [tonsil-area-one](EVIDENCE.md#tonsil-area-one)

<a id="read.gc-area"></a>
### Germinal center area

*Host measurement · Atlas draft* · `read.gc-area`

The area inside a germinal center boundary on a tissue section. A single tonsil may contribute many profiles.

**Distinguish** — A two-dimensional area cannot give the number of centers in the whole organ or the rate at which cells leave.

Also indexed under · GC area

Evidence · [tonsil-area-one](EVIDENCE.md#tonsil-area-one) · [tonsil-hypertrophy](EVIDENCE.md#tonsil-hypertrophy)

<a id="cell.goblet"></a>
### Goblet cell

*Cell or cell state · Atlas draft* · `cell.goblet`

An epithelial cell specialized in producing the mucins that contribute to mucus.

**Distinguish** — A cell count does not establish how much mucus reaches the surface or how fast it moves.

- Concept · [CL:0000160](https://purl.obolibrary.org/obo/CL_0000160) · goblet cell (2026-12-22, checked 2026-12-27)

Evidence · [bowel-epithelium](EVIDENCE.md#bowel-epithelium)

<a id="state.good"></a>
### Good syndrome

*Immune state · Atlas draft* · `state.good`

An acquired immune disorder associated with a thymic tumor, usually a thymoma, and low circulating immunoglobulins. Studies differ in the additional immune and clinical findings used for inclusion.

**Distinguish** — A thymic tumor by itself does not establish the syndrome. Replacement immunoglobulin can obscure the original serum concentration.

Also indexed under · Good’s syndrome · Good's syndrome · Thymoma with hypogammaglobulinemia

- Concept · [MONDO:0015696](https://purl.obolibrary.org/obo/MONDO_0015696) · Good syndrome (2026-12-01, checked 2026-12-27) · The clinical series used overlapping but distinct diagnostic criteria.

IUIS 2026 · [Acquired phenocopies](CONDITIONS.md#dx-state.good)

Clinical settings · [Good syndrome and thymic epithelial tumors](SETTINGS.md#thymic-tumors)

Questions · [Antibody measurements in Good syndrome](ATLAS.md#thymic-antibody)

Evidence · [good-response](EVIDENCE.md#good-response) · [thymic-humoral](EVIDENCE.md#thymic-humoral) · [good-clinical](EVIDENCE.md#good-clinical) · [good-igg](EVIDENCE.md#good-igg) · [good-history](EVIDENCE.md#good-history) · [good-selection](EVIDENCE.md#good-selection)

<a id="state.gout"></a>
### Gout

*Immune state · Atlas draft* · `state.gout`

A clinical disease associated with deposits of monosodium urate crystals and episodes of joint inflammation.

**Distinguish** — An elevated urate level on its own does not establish a symptomatic attack.

- Concept · [MONDO:0005393](https://purl.obolibrary.org/obo/MONDO_0005393) · gout (2026-12-01, checked 2026-12-27)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials)

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

Evidence · [urate-history](EVIDENCE.md#urate-history) · [urate-monocytes](EVIDENCE.md#urate-monocytes) · [gout-recurrence](EVIDENCE.md#gout-recurrence) · [gout-infection](EVIDENCE.md#gout-infection)

<a id="state.gvhd"></a>
### Graft-versus-host disease

*Immune state · Atlas draft* · `state.gvhd`

An illness after transplantation in which donor immune cells react against recipient tissues. Studies distinguish acute and chronic forms.

**Distinguish** — It is distinct from graft failure, relapse of the original condition and infection. These outcomes can occur in the same person.

Also indexed under · GVHD · Chronic GVHD

- Concept · [MONDO:0013730](https://purl.obolibrary.org/obo/MONDO_0013730) · graft versus host disease (2026-12-01, checked 2026-12-27)

Clinical settings · [Treatment of graft-versus-host disease](SETTINGS.md#gvhd)

Questions · [Control of acute graft-versus-host disease](ATLAS.md#acute-gvhd) · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd) · [Recovery years after transplantation](ATLAS.md#graft-survivors)

Evidence · [bmt0201-chronic](EVIDENCE.md#bmt0201-chronic) · [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [reach2-day](EVIDENCE.md#reach2-day) · [reach2-later](EVIDENCE.md#reach2-later) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-visit](EVIDENCE.md#reach3-visit) · [reach3-best](EVIDENCE.md#reach3-best) · [reach3-review](EVIDENCE.md#reach3-review) · [reach3-any](EVIDENCE.md#reach3-any) · [reach3-lee](EVIDENCE.md#reach3-lee) · [reach3-lee-any](EVIDENCE.md#reach3-lee-any) · [reach3-unspecified](EVIDENCE.md#reach3-unspecified) · [reach3-viral](EVIDENCE.md#reach3-viral) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation)

<a id="pt.g-csf"></a>
### Granulocyte colony-stimulating factor (G-CSF)

*Perturbation · First dictionary* · `pt.g-csf`

A growth factor given as a drug to raise the production of neutrophils in the bone marrow and their release to blood.

**Distinguish** — Mavorixafor (CXCR4 antagonist)

Also indexed under · GCSF · Filgrastim

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-pt.g-csf)

Clinical settings · [Congenital, cyclic and other chronic neutropenias](SETTINGS.md#neutropenia) · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic) · [Early preventive care after transplantation](SETTINGS.md#hct-prevent) · [Supportive care during chemotherapy for breast cancer](SETTINGS.md#chemotherapy)

Questions · [Counting fever during neutropenia](ATLAS.md#fever-comparators) · [Timing of neutrophil recovery](ATLAS.md#engraftment-time)

Evidence · [P01-H2](EVIDENCE.md#p01-h2) · [P01-P1](EVIDENCE.md#p01-p1) · [P01-H6](EVIDENCE.md#p01-h6) · [P01-P6](EVIDENCE.md#p01-p6) · [tc-grade4](EVIDENCE.md#tc-grade4) · [tc-febrile](EVIDENCE.md#tc-febrile) · [tc-admit](EVIDENCE.md#tc-admit) · [dale-response](EVIDENCE.md#dale-response) · [dale-marrow](EVIDENCE.md#dale-marrow) · [marrow-transit](EVIDENCE.md#marrow-transit) · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [french-sepsis](EVIDENCE.md#french-sepsis) · [french-adults](EVIDENCE.md#french-adults) · [scn-plasma](EVIDENCE.md#scn-plasma) · [scn-exam](EVIDENCE.md#scn-exam) · [marrow-anc](EVIDENCE.md#marrow-anc) · [marrow-fever](EVIDENCE.md#marrow-fever) · [marrow-antibiotics](EVIDENCE.md#marrow-antibiotics) · [lenograstim-anc](EVIDENCE.md#lenograstim-anc) · [lenograstim-illness](EVIDENCE.md#lenograstim-illness) · [wan-fungal](EVIDENCE.md#wan-fungal) · [wan-mortality](EVIDENCE.md#wan-mortality) · [tc-hk-fever](EVIDENCE.md#tc-hk-fever) · [tc-hk-admit](EVIDENCE.md#tc-hk-admit) · [tc-charts](EVIDENCE.md#tc-charts)

Prior inventory · [P01-H1](INVENTORY.md#p01-h1), [P01-H2](INVENTORY.md#p01-h2), [P01-H3](INVENTORY.md#p01-h3), [P01-H4](INVENTORY.md#p01-h4), [P01-H5](INVENTORY.md#p01-h5), [P01-H6](INVENTORY.md#p01-h6), [P01-H7](INVENTORY.md#p01-h7), [P01-H8](INVENTORY.md#p01-h8), [P01-P1](INVENTORY.md#p01-p1), [P01-P2](INVENTORY.md#p01-p2), [P01-P3](INVENTORY.md#p01-p3), [P01-P5](INVENTORY.md#p01-p5), [P01-P6](INVENTORY.md#p01-p6), [P01-P7](INVENTORY.md#p01-p7), [P01-P8](INVENTORY.md#p01-p8), [P01-P9](INVENTORY.md#p01-p9), [P01-P10](INVENTORY.md#p01-p10), [P01-C1](INVENTORY.md#p01-c1), [P01-C2](INVENTORY.md#p01-c2)

<a id="drug.gmcsf"></a>
### Granulocyte-macrophage colony-stimulating factor

*Perturbation · Atlas draft* · `drug.gmcsf`

A signaling protein used as a treatment in trials of immune dysfunction. Some studies assessed changes in monocyte markers.

**Distinguish** — Granulocyte colony-stimulating factor is a different protein. A change in a marker does not establish an effect on illness.

Also indexed under · GM-CSF · CSF2

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-drug.gmcsf)

Clinical settings · [Early preventive care after transplantation](SETTINGS.md#hct-prevent) · [New infections during intensive care](SETTINGS.md#secondary)

Questions · [Monocyte class II expression](ATLAS.md#monocyte-expression)

Evidence · [gm-expression](EVIDENCE.md#gm-expression) · [gm-ventilation](EVIDENCE.md#gm-ventilation) · [grid-acquisition](EVIDENCE.md#grid-acquisition) · [wan-fungal](EVIDENCE.md#wan-fungal) · [wan-mortality](EVIDENCE.md#wan-mortality)

<a id="read.granzyme"></a>
### Granzyme B activity in a cell sample

*Host measurement · Atlas draft* · `read.granzyme`

An enzyme activity measurement in a defined cell sample. Basal activity, activity after a stimulus and the increment over baseline are different summaries.

**Distinguish** — A bulk activity measurement cannot assign the signal to one cell type or establish delivery of granules to a target and subsequent cell death.

Also indexed under · Granzyme B · GrB · GrzB

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

Evidence · [granzyme-change](EVIDENCE.md#granzyme-change) · [granzyme-later](EVIDENCE.md#granzyme-later) · [four-season-granzyme](EVIDENCE.md#four-season-granzyme)

<a id="pt.grass"></a>
### Grass pollen immunotherapy

*Perturbation · Atlas draft* · `pt.grass`

An intervention for grass pollen allergy studied with natural seasonal exposure and controlled allergen challenges.

**Distinguish** — Route, duration of treatment and time after stopping therapy all matter for interpretation.

Also indexed under · grass pollen SCIT · grass pollen SLIT

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.grass)

Clinical settings · [Allergen exposure, avoidance and immunotherapy](SETTINGS.md#allergy)

Questions · [Allergic responses across tissues](ATLAS.md#grass-pollen) · [Allergy, airflow and recorded illness](ATLAS.md#rhinitis-outcomes)

Evidence · [grass-nose](EVIDENCE.md#grass-nose) · [grass-other](EVIDENCE.md#grass-other) · [grass-inhibition](EVIDENCE.md#grass-inhibition) · [gap-markers](EVIDENCE.md#gap-markers) · [gap-onset](EVIDENCE.md#gap-onset) · [gap-symptom](EVIDENCE.md#gap-symptom) · [gap-nose](EVIDENCE.md#gap-nose) · [gap-uri](EVIDENCE.md#gap-uri) · [grass-pediatric](EVIDENCE.md#grass-pediatric)

<a id="og.gbs"></a>
### Group B streptococcus

*Organism or syndrome · Atlas draft* · `og.gbs`

Streptococcus agalactiae, a bacterial species described in studies of maternal carriage and invasive disease in infancy.

**Distinguish** — Maternal carriage, antibodies in cord blood and invasive disease in the newborn are three distinct observations.

Also indexed under · GBS · Streptococcus agalactiae

Clinical settings · [Early invasive disease and maternal antibody](SETTINGS.md#newborn-illness)

Evidence · [gbs-matched-a](EVIDENCE.md#gbs-matched-a) · [gbs-matched-b](EVIDENCE.md#gbs-matched-b) · [gbs-surveillance](EVIDENCE.md#gbs-surveillance)

<a id="da.symptoms-attributed-to-immune-state"></a>
### Grouping by symptoms attributed to the immune state

*Design or analysis term · First dictionary* · `da.symptoms-attributed-to-immune-state`

A grouping of people by whether their presenting symptoms are attributed to the immune alteration under study. People grouped as asymptomatic may have had infections that were not attributed to it.

**Distinguish** — Asymptomatic parasitaemia; Asymptomatic tuberculosis disease; infection without symptoms

Also indexed under · Asymptomatic and symptomatic (New Zealand cohort)

Source wording · NZHS: "Patients were considered to be asymptomatic if their clinical presentation and reason for testing was unrelated to their hypogammaglobulinemia" \[Results, 'Patient Demographics and Definitions'; P05-P5\]

Evidence · [nz-response](EVIDENCE.md#nz-response)

Prior inventory · [P05-P5](INVENTORY.md#p05-p5), [P05-H5](INVENTORY.md#p05-h5)

<a id="is.haematological-malignancy"></a>
### Haematological malignancy

*Immune state · First dictionary* · `is.haematological-malignancy`

A cancer of blood-forming or lymphoid cells. The disease and its treatment can each lower immunity.

**Distinguish** — State after haematopoietic stem cell transplantation

Broader concept · [Malignancy](#is.malignancy)

- Broader category · [MONDO:0002334](https://purl.obolibrary.org/obo/MONDO_0002334) · hematopoietic and lymphoid system neoplasm (2026-12-01, checked 2026-12-27) · The atlas requires malignant disease. The reference includes a broader group of neoplasms.

Clinical settings · [Myeloma and broader blood cancer studies](SETTINGS.md#myeloma) · [Mucosal injury during intensive treatment](SETTINGS.md#conditioning)

Evidence · [bsi-class](EVIDENCE.md#bsi-class) · [bsi-duration](EVIDENCE.md#bsi-duration) · [asplenia-sepsis](EVIDENCE.md#asplenia-sepsis) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [ig-meta-current](EVIDENCE.md#ig-meta-current) · [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant)

Prior inventory · [P04-H8](INVENTORY.md#p04-h8), [P04-H10](INVENTORY.md#p04-h10), [P05-P14](INVENTORY.md#p05-p14)

<a id="is.haemophagocytic-lymphohistiocytosis"></a>
### Haemophagocytic lymphohistiocytosis

*Immune state · First dictionary* · `is.haemophagocytic-lymphohistiocytosis`

A syndrome of extreme immune activation with uncontrolled activity of macrophages and T cells, arising as an inborn error or secondary to another disease.

- Concept · [MONDO:0015540](https://purl.obolibrary.org/obo/MONDO_0015540) · hemophagocytic syndrome (2026-12-01, checked 2026-12-27) · The syndrome alone does not identify an inherited etiology.

Clinical settings · [Familial and primary hemophagocytic syndromes](SETTINGS.md#cytotoxic-disorders)

Questions · [Measures of response in primary HLH](ATLAS.md#hlh-activation)

Evidence · [hlh-concurrent](EVIDENCE.md#hlh-concurrent) · [hlh-timing](EVIDENCE.md#hlh-timing) · [hlh-fatal](EVIDENCE.md#hlh-fatal) · [ema-previous](EVIDENCE.md#ema-previous) · [ema-all](EVIDENCE.md#ema-all) · [ema-safety](EVIDENCE.md#ema-safety) · [ema-marker](EVIDENCE.md#ema-marker) · [real-hlh-initial](EVIDENCE.md#real-hlh-initial) · [real-hlh-ferritin](EVIDENCE.md#real-hlh-ferritin) · [real-hlh-chemokine](EVIDENCE.md#real-hlh-chemokine)

Prior inventory · [C3-O4](INVENTORY.md#c3-o4)

<a id="pt.hib"></a>
### Haemophilus influenzae type b conjugate vaccine

*Perturbation · Atlas draft* · `pt.hib`

An immunization that presents the type b capsular polysaccharide joined to a carrier protein.

**Distinguish** — An antibody measurement against the capsule does not observe invasive illness. Products and prior vaccine histories can differ.

Also indexed under · Hib conjugate vaccine · HibCV

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.hib)

Questions · [Antibody responses with an absent spleen](ATLAS.md#splenic-origins)

Evidence · [spleen-hib-all](EVIDENCE.md#spleen-hib-all) · [spleen-hib-birth](EVIDENCE.md#spleen-hib-birth) · [spleen-hib-surgery](EVIDENCE.md#spleen-hib-surgery) · [spleen-hib-infant](EVIDENCE.md#spleen-hib-infant)

<a id="design.hazard-ratio"></a>
### Hazard ratio

*Design or analysis term · Atlas draft* · `design.hazard-ratio`

A ratio of instantaneous event rates among people who have remained under observation and are still at risk. Its meaning depends on the event, reference group and model.

**Distinguish** — A hazard ratio is distinct from the ratio of the proportions ill by a fixed date. With changing hazards, a single summary can hide differences across time.

Also indexed under · HR · Adjusted hazard ratio · aHR

Questions · [Comparing eczema treatments](ATLAS.md#skin-comparators) · [Hospital records and infection](ATLAS.md#bowel-hospital)

Evidence · [lupus-recurrence](EVIDENCE.md#lupus-recurrence) · [uc-detection](EVIDENCE.md#uc-detection) · [silcaat-events](EVIDENCE.md#silcaat-events) · [silcaat-illness](EVIDENCE.md#silcaat-illness) · [esprit-events](EVIDENCE.md#esprit-events) · [esprit-illness](EVIDENCE.md#esprit-illness) · [lupus-adjustment](EVIDENCE.md#lupus-adjustment) · [celiac-register](EVIDENCE.md#celiac-register) · [celiac-healing](EVIDENCE.md#celiac-healing) · [abatacept-admissions](EVIDENCE.md#abatacept-admissions) · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [nkr-mortality](EVIDENCE.md#nkr-mortality) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events) · [mil-hbv-overall](EVIDENCE.md#mil-hbv-overall) · [junju-mbc-event](EVIDENCE.md#junju-mbc-event) · [junju-ab-event](EVIDENCE.md#junju-ab-event) · [activate-first](EVIDENCE.md#activate-first) · [activate-return](EVIDENCE.md#activate-return) · [bcg-respiratory](EVIDENCE.md#bcg-respiratory) · [prime-covid](EVIDENCE.md#prime-covid) · [prime-admit](EVIDENCE.md#prime-admit) · [stage1-progression](EVIDENCE.md#stage1-progression) · [checkpoint-admissions](EVIDENCE.md#checkpoint-admissions) · [metcovid-survival](EVIDENCE.md#metcovid-survival) · [step-stable](EVIDENCE.md#step-stable) · [step-mortality](EVIDENCE.md#step-mortality) · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [capsil-marker](EVIDENCE.md#capsil-marker) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [kilifi-repeat](EVIDENCE.md#kilifi-repeat) · [mf-cases](EVIDENCE.md#mf-cases) · [clarity-test](EVIDENCE.md#clarity-test) · [bowel-weighting](EVIDENCE.md#bowel-weighting) · [bowel-coded](EVIDENCE.md#bowel-coded) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-records](EVIDENCE.md#ad-records) · [zoe-admissions](EVIDENCE.md#zoe-admissions) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [cll-periods](EVIDENCE.md#cll-periods) · [themba-condition](EVIDENCE.md#themba-condition) · [artcc-aids](EVIDENCE.md#artcc-aids) · [artcc-current](EVIDENCE.md#artcc-current) · [icu-regulatory-first-cases](EVIDENCE.md#icu-regulatory-first-cases) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later) · [espresso-codes](EVIDENCE.md#espresso-codes) · [imperial-illness](EVIDENCE.md#imperial-illness) · [imperial-levels](EVIDENCE.md#imperial-levels) · [snds-second](EVIDENCE.md#snds-second) · [snds-other](EVIDENCE.md#snds-other) · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious)

<a id="event.ulcer-healing"></a>
### Healing of the index ulcer

*Clinical event · Atlas draft* · `event.ulcer-healing`

A study-defined clinical endpoint of closure or healing of the particular wound selected for follow-up.

**Distinguish** — Healing the index wound can coexist with a different wound on the same foot. A later recurrence requires prior healing.

Also indexed under · Wound closure · Ulcer recurrence

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [ulcer-healing](EVIDENCE.md#ulcer-healing) · [ulcer-competing](EVIDENCE.md#ulcer-competing) · [ulcer-recurrence](EVIDENCE.md#ulcer-recurrence) · [ulcer-amputation](EVIDENCE.md#ulcer-amputation)

<a id="read.health"></a>
### Health-related quality of life

*Host measurement · Atlas draft* · `read.health`

A structured summary of how a person experiences health across multiple domains. Utilities and symptom scales differ in range and direction.

**Distinguish** — A small average difference on one instrument cannot be transferred directly to another scale or to the fraction who feel fully recovered.

Also indexed under · HRQoL · EQ-5D · PROMIS

Questions · [Recovery years after transplantation](ATLAS.md#graft-survivors) · [Life after hospital discharge](ATLAS.md#covid-rehabilitation) · [Independence after sepsis](ATLAS.md#sepsis-recovery) · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

Evidence · [uganda-symptoms](EVIDENCE.md#uganda-symptoms) · [regain-three](EVIDENCE.md#regain-three) · [regain-later](EVIDENCE.md#regain-later) · [phosp-recovery](EVIDENCE.md#phosp-recovery) · [phosp-proteins](EVIDENCE.md#phosp-proteins) · [phosp-steroids](EVIDENCE.md#phosp-steroids) · [sepsis-reported](EVIDENCE.md#sepsis-reported) · [smooth-primary](EVIDENCE.md#smooth-primary) · [smooth-late](EVIDENCE.md#smooth-late) · [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [bmt0201-wellbeing](EVIDENCE.md#bmt0201-wellbeing)

<a id="is.healthy"></a>
### Healthy, no known immune alteration

*Immune state · First dictionary* · `is.healthy`

People the source describes as healthy or as a general-population sample, with no inborn error, acquired condition or disease named as altering immunity. How health was established differs by source.

**Distinguish** — Immune state not specified; a control group that shares the disease under study

Also indexed under · Healthy

Source wording · HFGP-200FG: "good health reported by this general population"; no Borrelia infection \[H2-O1\] \| NCT01981616 healthy-volunteer vaccine trial: healthy adults aged 18 to 39 years enrolled in a phase 1 trial \[P02-H4\] \| ZOE-50: adults aged 50 years or older; the trial excluded immunocompromised people \[P04-C1\]

Evidence · [P01-H6](EVIDENCE.md#p01-h6) · [marrow-transit](EVIDENCE.md#marrow-transit) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [peli-basal](EVIDENCE.md#peli-basal) · [peli-structure](EVIDENCE.md#peli-structure) · [bali-china](EVIDENCE.md#bali-china) · [zoe-clones](EVIDENCE.md#zoe-clones) · [pad-cellular](EVIDENCE.md#pad-cellular) · [vienna-new](EVIDENCE.md#vienna-new) · [hfgp-rounds](EVIDENCE.md#hfgp-rounds) · [hfgp-spread](EVIDENCE.md#hfgp-spread) · [hfgp-groups](EVIDENCE.md#hfgp-groups) · [hfgp-counts](EVIDENCE.md#hfgp-counts) · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [H2-O2](INVENTORY.md#h2-o2), [H2-O3](INVENTORY.md#h2-o3), [H2-O4](INVENTORY.md#h2-o4), [H3-O1](INVENTORY.md#h3-o1), [H3-O2](INVENTORY.md#h3-o2), [H3-O3](INVENTORY.md#h3-o3), [H3-O4](INVENTORY.md#h3-o4), [P01-H6](INVENTORY.md#p01-h6), [P01-C1](INVENTORY.md#p01-c1), [P01-C2](INVENTORY.md#p01-c2), [P02-H4](INVENTORY.md#p02-h4), [P02-H5](INVENTORY.md#p02-h5), [P02-C1](INVENTORY.md#p02-c1), [P03-H7](INVENTORY.md#p03-h7), [P03-H8](INVENTORY.md#p03-h8), [P03-H10](INVENTORY.md#p03-h10), [P04-C1](INVENTORY.md#p04-c1), [P04-C2](INVENTORY.md#p04-c2), [P04-C3](INVENTORY.md#p04-c3), [P05-P4](INVENTORY.md#p05-p4), [P05-H2](INVENTORY.md#p05-h2), [P05-H3](INVENTORY.md#p05-h3), [P05-H7](INVENTORY.md#p05-h7), [P05-H8](INVENTORY.md#p05-h8)

<a id="read.hai"></a>
### Hemagglutination inhibition

*Host measurement · Atlas draft* · `read.hai`

A serum assay reporting inhibition of red-cell agglutination by influenza antigens. A study may define response by a change in titer.

**Distinguish** — A rise, a fixed titer threshold and protection from illness are separate endpoints.

Also indexed under · HAI · HI titer · Haemagglutination inhibition

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [From enzyme activity to later illness](ATLAS.md#cellular-readouts) · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing) · [Influenza antibody in early life](ATLAS.md#placental-influenza) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion) · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv) · [Influenza schedules and illness](ATLAS.md#influenza-comparators) · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [Recall in 22q11.2 deletion syndrome](ATLAS.md#deletion-recall)

Evidence · [cvid-serology](EVIDENCE.md#cvid-serology) · [hiv-hai](EVIDENCE.md#hiv-hai) · [adcc-older](EVIDENCE.md#adcc-older) · [adcc-children](EVIDENCE.md#adcc-children) · [mali-titer](EVIDENCE.md#mali-titer) · [sa-titers](EVIDENCE.md#sa-titers) · [pooled-flu-pair](EVIDENCE.md#pooled-flu-pair) · [newdiabetes-influenza](EVIDENCE.md#newdiabetes-influenza) · [bela-serum](EVIDENCE.md#bela-serum) · [flu-age-persist](EVIDENCE.md#flu-age-persist) · [flu-age-serum](EVIDENCE.md#flu-age-serum) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [mf-first](EVIDENCE.md#mf-first) · [mf-second](EVIDENCE.md#mf-second) · [mf-all](EVIDENCE.md#mf-all) · [four-season-titer](EVIDENCE.md#four-season-titer) · [four-season-cases](EVIDENCE.md#four-season-cases) · [canada-hai](EVIDENCE.md#canada-hai) · [deletion-flu](EVIDENCE.md#deletion-flu) · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-independent](EVIDENCE.md#sot-independent) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tofa-start-flu](EVIDENCE.md#tofa-start-flu) · [tofa-continue-flu](EVIDENCE.md#tofa-continue-flu)

<a id="cell.hspc"></a>
### Hematopoietic stem and progenitor cells

*Cell or cell state · Atlas draft* · `cell.hspc`

A group containing self-renewing blood-forming stem cells and descendants with more restricted developmental options.

**Distinguish** — A marker-defined group can contain cells with different abilities to renew themselves or supply particular lineages.

Also indexed under · HSPC · Hematopoietic stem cell

- Example · [CL:0000037](https://purl.obolibrary.org/obo/CL_0000037) · hematopoietic stem cell (2026-12-22, checked 2026-12-27) · Stem cells make up only part of the broader stem and progenitor grouping.
- Example · [CL:0000837](https://purl.obolibrary.org/obo/CL_0000837) · hematopoietic multipotent progenitor cell (2026-12-22, checked 2026-12-27) · The grouping can also include progenitors more restricted than a multipotent cell.

Evidence · [femur-map](EVIDENCE.md#femur-map)

<a id="read.hgb"></a>
### Hemoglobin concentration

*Host measurement · Atlas draft* · `read.hgb`

Amount of the oxygen-carrying protein hemoglobin per volume of blood.

**Distinguish** — Blood volume, transfusion, red cell production and loss can all affect concentration. This measurement alone does not establish iron stores.

Also indexed under · haemoglobin · hemoglobin · Hgb

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

Evidence · [pnh-stable](EVIDENCE.md#pnh-stable) · [iron-hgb](EVIDENCE.md#iron-hgb) · [pdmc-hgb](EVIDENCE.md#pdmc-hgb) · [vexas-hematology](EVIDENCE.md#vexas-hematology)

<a id="pt.hepatitis-b-vaccine"></a>
### Hepatitis B vaccine

*Perturbation · First dictionary* · `pt.hepatitis-b-vaccine`

A vaccine against hepatitis B virus given by injection, so that the antigen is met away from the gut. It can serve as a test of the antibody response to a non-mucosal antigen.

**Distinguish** — Oral cholera vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.hepatitis-b-vaccine)

Clinical settings · [Kidney failure and dialysis](SETTINGS.md#renal-replacement) · [Vaccination in people living with HIV](SETTINGS.md#hiv-vaccine) · [Longer observation after vaccination](SETTINGS.md#vaccine-time)

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines) · [Hepatitis B memory across decades](ATLAS.md#hepb-decades) · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv) · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

Evidence · [gut-injected](EVIDENCE.md#gut-injected) · [adjuvant-signal](EVIDENCE.md#adjuvant-signal) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [alaska-35](EVIDENCE.md#alaska-35) · [alaska-35-boost](EVIDENCE.md#alaska-35-boost) · [alaska-41](EVIDENCE.md#alaska-41) · [alaska-41-boost](EVIDENCE.md#alaska-41-boost) · [alaska-core](EVIDENCE.md#alaska-core) · [alaska-disease](EVIDENCE.md#alaska-disease) · [bee-primary](EVIDENCE.md#bee-primary) · [bee-late](EVIDENCE.md#bee-late) · [bee-registry](EVIDENCE.md#bee-registry) · [mil-hbv-response](EVIDENCE.md#mil-hbv-response) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events) · [mil-hbv-chronic](EVIDENCE.md#mil-hbv-chronic) · [mil-hbv-overall](EVIDENCE.md#mil-hbv-overall) · [dialysis-passive](EVIDENCE.md#dialysis-passive) · [dialysis-hbv](EVIDENCE.md#dialysis-hbv) · [dialysis-as04](EVIDENCE.md#dialysis-as04) · [dialysis-as02](EVIDENCE.md#dialysis-as02) · [dialysis-attrition](EVIDENCE.md#dialysis-attrition) · [dialysis-incident](EVIDENCE.md#dialysis-incident) · [gut-trajectory](EVIDENCE.md#gut-trajectory)

Prior inventory · [P02-H5](INVENTORY.md#p02-h5)

<a id="event.hbv"></a>
### Hepatitis B virus infection

*Organism or syndrome · Atlas draft* · `event.hbv`

Infection with hepatitis B virus, ascertained here by each study’s serologic or clinical criteria.

**Distinguish** — Keep antibody to surface antigen, core antibody conversion, acute hepatitis and chronic infection separate.

Also indexed under · HBV · hepatitis B

Questions · [Hepatitis B memory across decades](ATLAS.md#hepb-decades) · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv) · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence)

Evidence · [alaska-core](EVIDENCE.md#alaska-core) · [alaska-disease](EVIDENCE.md#alaska-disease) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events) · [mil-hbv-chronic](EVIDENCE.md#mil-hbv-chronic) · [mil-hbv-overall](EVIDENCE.md#mil-hbv-overall) · [dialysis-passive](EVIDENCE.md#dialysis-passive) · [dialysis-hbv](EVIDENCE.md#dialysis-hbv) · [dialysis-attrition](EVIDENCE.md#dialysis-attrition) · [dialysis-incident](EVIDENCE.md#dialysis-incident)

<a id="mol.hepcidin"></a>
### Hepcidin

*Molecule or complex · Atlas draft* · `mol.hepcidin`

A peptide hormone that regulates how much iron enters the circulation from intestinal cells and stores.

**Distinguish** — Iron status, erythropoietic demand and inflammation can all affect the measurement.

- Encoding gene · [HGNC:15598](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:15598) · HAMP (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P81172
- Human protein · [UniProtKB:P81172](https://www.uniprot.org/uniprotkb/P81172/entry) · Hepcidin (Reviewed human record, checked 2026-12-27) · paired with HGNC:15598

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

Evidence · [iron-markers](EVIDENCE.md#iron-markers)

<a id="state.hae"></a>
### Hereditary angioedema with C1 inhibitor deficiency

*Immune state · Atlas draft* · `state.hae`

An inherited disorder associated with insufficient C1 inhibitor quantity or function and episodic swelling that involves bradykinin.

**Distinguish** — The mechanism differs from wheals in chronic urticaria. Other forms of hereditary angioedema can have normal C1 inhibitor measurements.

Also indexed under · HAE · hereditary angio-oedema

- Concept · [MONDO:0033946](https://purl.obolibrary.org/obo/MONDO_0033946) · hereditary angioedema with C1Inh deficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Complement deficiencies](CONDITIONS.md#dx-state.hae)

Clinical settings · [Hereditary angioedema with C1 inhibitor deficiency](SETTINGS.md#angioedema)

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

Evidence · [hae-protein](EVIDENCE.md#hae-protein) · [hae-attacks](EVIDENCE.md#hae-attacks) · [hae-respiratory](EVIDENCE.md#hae-respiratory) · [hae-recombinant](EVIDENCE.md#hae-recombinant) · [hae-rhinitis](EVIDENCE.md#hae-rhinitis)

<a id="og.herpes-simplex-virus"></a>
### Herpes simplex virus

*Organism or syndrome · First dictionary* · `og.herpes-simplex-virus`

A herpesvirus that causes oral and genital lesions, stays latent in nerve ganglia, and can spread across eczematous skin.

**Distinguish** — Varicella-zoster virus

Evidence · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [ad-flg-history](EVIDENCE.md#ad-flg-history)

Prior inventory · [P03-P9](INVENTORY.md#p03-p9), [P03-P16](INVENTORY.md#p03-p16), [P04-P8](INVENTORY.md#p04-p8)

<a id="ev.herpes-zoster"></a>
### Herpes zoster

*Clinical event · First dictionary* · `ev.herpes-zoster`

Disease caused by reactivation of latent varicella-zoster virus, typically a painful blistering rash in the area of one sensory nerve. Used where the source does not say how cases were confirmed.

**Distinguish** — varicella (new acquisition of the virus); Postherpetic neuralgia

Also indexed under · Shingles

Evidence · [P04-H7](EVIDENCE.md#p04-h7) · [P04-P10](EVIDENCE.md#p04-p10) · [sps-course](EVIDENCE.md#sps-course) · [lilac-infections](EVIDENCE.md#lilac-infections) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

Prior inventory · [P04-P10](INVENTORY.md#p04-p10), [P04-H7](INVENTORY.md#p04-h7), [P04-H8](INVENTORY.md#p04-h8), [P04-H11](INVENTORY.md#p04-h11)

<a id="ev.herpes-zoster-complications"></a>
### Herpes zoster complications

*Clinical event · First dictionary* · `ev.herpes-zoster-complications`

A composite of complications of a herpes zoster episode, as prespecified by a trial. The components differ by trial and may or may not include postherpetic neuralgia.

**Distinguish** — Postherpetic neuralgia; Confirmed herpes zoster

Evidence · [zoe-neuralgia](EVIDENCE.md#zoe-neuralgia)

Prior inventory · [P04-P4](INVENTORY.md#p04-p4), [P04-P9](INVENTORY.md#p04-p9)

<a id="ev.herpesviral-infection-total"></a>
### Herpesviral infection, any

*Clinical event · First dictionary* · `ev.herpesviral-infection-total`

Any infection attributed to a herpesvirus, counted from coded adverse-event terms or diagnoses, with oral herpes included unless the source says otherwise.

**Distinguish** — Clinically important herpesviral infection

Source wording · Adult seven-trial pool: any preferred term under the MedDRA high-level term "Herpesviral Infections" (ESM Table E2) \[P03-P5\]

Questions · [Viral events in eczema](ATLAS.md#skin-viral)

Evidence · [ad-pool-herpes](EVIDENCE.md#ad-pool-herpes) · [ad-records](EVIDENCE.md#ad-records) · [ad-meta-mono](EVIDENCE.md#ad-meta-mono) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight)

Prior inventory · [P03-P5](INVENTORY.md#p03-p5), [P03-P12](INVENTORY.md#p03-p12), [P03-P13](INVENTORY.md#p03-p13), [P03-P14](INVENTORY.md#p03-p14)

<a id="mol.hmgb1"></a>
### High mobility group box 1

*Molecule or complex · Atlas draft* · `mol.hmgb1`

A nuclear protein that can appear outside cells during stress, injury or activation. Studies measure circulating HMGB1 as one indicator of tissue injury and inflammation.

**Distinguish** — A concentration in blood cannot identify the tissue of origin or quantify permanent injury.

Also indexed under · HMGB1

- Encoding gene · [HGNC:4983](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:4983) · HMGB1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P09429
- Human protein · [UniProtKB:P09429](https://www.uniprot.org/uniprotkb/P09429/entry) · High mobility group protein B1 (Reviewed human record, checked 2026-12-27) · paired with HGNC:4983

Evidence · [metcovid-injury](EVIDENCE.md#metcovid-injury)

<a id="mol.fcer1"></a>
### High-affinity IgE receptor

*Molecule or complex · Atlas draft* · `mol.fcer1`

A receptor complex that binds IgE. Studies assess its abundance on individual cell types and the consequences of receptor engagement.

**Distinguish** — Surface receptor abundance, transcript abundance and the amount of free IgE are separate measurements.

Also indexed under · FcεRI · Fc epsilon RI · FceRI

- Concept · [GO:0032998](https://www.ebi.ac.uk/QuickGO/term/GO:0032998) · Fc-epsilon receptor I complex (2026-07-26, checked 2026-12-27)

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

Evidence · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis) · [prose-surface](EVIDENCE.md#prose-surface) · [prose-flares](EVIDENCE.md#prose-flares)

<a id="pt.enhanced-flu"></a>
### High-dose influenza vaccine

*Perturbation · Atlas draft* · `pt.enhanced-flu`

A seasonal influenza vaccine formulation with more antigen than the standard comparator in the study.

**Distinguish** — A higher antigen content is distinct from adding an adjuvant or returning for a second immunization.

Also indexed under · High-dose influenza vaccination · HD influenza vaccine

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.enhanced-flu)

Clinical settings · [Solid organ transplantation and respiratory illness](SETTINGS.md#organ)

Questions · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu)

Evidence · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-symptoms](EVIDENCE.md#sot-flu-symptoms) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit) · [sot-independent](EVIDENCE.md#sot-independent) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary) · [sot-boost-later](EVIDENCE.md#sot-boost-later) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness)

<a id="read.crohn-biopsy"></a>
### Histologic activity in Crohn’s disease

*Host measurement · Atlas draft* · `read.crohn-biopsy`

A microscopic score for inflammation and injury in sampled intestinal tissue, summarized across biopsy sites.

**Distinguish** — A complete endoscopic examination evaluates a different area. Neither score identifies which participants subsequently developed an infection.

Also indexed under · Global Histology Activity Score · GHAS

Evidence · [uniti-biopsy](EVIDENCE.md#uniti-biopsy)

<a id="hm.histologic-remission"></a>
### Histologic remission

*Host measurement · First dictionary* · `hm.histologic-remission`

Absence of microscopic inflammatory activity in intestinal biopsies, judged as a score below a set threshold on a histologic index.

**Distinguish** — minimal histologic disease activity (a looser threshold on the same indices); Endoscopic improvement; Mucosal healing, histologic plus endoscopic composite

Source wording · VARSITY: Geboes &lt;2 or RHI ≤2 (Peyrin-Biroulet 2021) \[P02-H1\]

Questions · [Definitions of remission](ATLAS.md#bowel-remission) · [When the observation period begins](ATLAS.md#inflammation-intervals)

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [varsity-early](EVIDENCE.md#varsity-early) · [espresso-periods](EVIDENCE.md#espresso-periods) · [espresso-codes](EVIDENCE.md#espresso-codes)

Prior inventory · [P02-H1](INVENTORY.md#p02-h1), [P02-H2](INVENTORY.md#p02-h2)

<a id="is.treated-hiv-infection"></a>
### HIV infection on antiretroviral therapy

*Immune state · First dictionary* · `is.treated-hiv-infection`

Infection with HIV in people who are taking antiretroviral therapy. How far immunity has recovered varies between people and is described by the CD4 T-cell count.

**Distinguish** — untreated HIV infection

- Broader category · [MONDO:0005109](https://purl.obolibrary.org/obo/MONDO_0005109) · HIV infectious disease (2026-12-01, checked 2026-12-27) · The reference identifies HIV infection. This atlas entry also specifies current antiretroviral therapy.

Clinical settings · [Continuing prevention during antiretroviral therapy](SETTINGS.md#hiv-prevention) · [HIV treatment and cell recovery](SETTINGS.md#hiv-count)

Questions · [Recovery by six months](ATLAS.md#cd4-landmark) · [Vaccination in different immune states](ATLAS.md#node-immunization) · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

Evidence · [costop-primary](EVIDENCE.md#costop-primary) · [costop-inflammation](EVIDENCE.md#costop-inflammation) · [costop-malaria](EVIDENCE.md#costop-malaria) · [hiv-hai](EVIDENCE.md#hiv-hai) · [hiv-follicle](EVIDENCE.md#hiv-follicle) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [costop-episodes](EVIDENCE.md#costop-episodes) · [costop-first](EVIDENCE.md#costop-first) · [costop-small](EVIDENCE.md#costop-small) · [themba-count](EVIDENCE.md#themba-count) · [themba-condition](EVIDENCE.md#themba-condition) · [artcc-gain](EVIDENCE.md#artcc-gain) · [artcc-aids](EVIDENCE.md#artcc-aids) · [artcc-current](EVIDENCE.md#artcc-current) · [costop-fabp](EVIDENCE.md#costop-fabp)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [C2-O3](INVENTORY.md#c2-o3), [C2-O4](INVENTORY.md#c2-o4), [C2-O5](INVENTORY.md#c2-o5)

<a id="mol.hladq"></a>
### HLA-DQ

*Molecule or complex · Atlas draft* · `mol.hladq`

A class II molecule assembled from an alpha and a beta chain. Specific forms can bind different peptides.

**Distinguish** — A genetic typing result, a peptide bound in tissue and circulating cells with a matching receptor are distinct.

Also indexed under · HLA-DQ2.5 · HLA-DQ8

- Broader category · [GO:0042613](https://www.ebi.ac.uk/QuickGO/term/GO:0042613) · MHC class II protein complex (2026-07-26, checked 2026-12-27) · The reference covers class II complexes beyond the indicated HLA type.

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

Evidence · [gut-display](EVIDENCE.md#gut-display) · [gluten-il2](EVIDENCE.md#gluten-il2) · [gluten-tetramer](EVIDENCE.md#gluten-tetramer) · [gluten-villus](EVIDENCE.md#gluten-villus)

<a id="mol.hladr"></a>
### HLA-DR

*Molecule or complex · Atlas draft* · `mol.hladr`

A member of the human class II antigen-presenting molecules. Expression on monocytes can be measured on each cell.

**Distinguish** — Counting HLA-DR molecules does not identify the bound peptides or establish a response by T cells.

Also indexed under · mHLA-DR · HLA DR

- Broader category · [GO:0042613](https://www.ebi.ac.uk/QuickGO/term/GO:0042613) · MHC class II protein complex (2026-07-26, checked 2026-12-27) · The reference covers class II complexes beyond the indicated HLA type.

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Class II function after transplantation](ATLAS.md#class-ii-recovery) · [Monocyte class II expression](ATLAS.md#monocyte-expression)

Evidence · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [mhc-transplant](EVIDENCE.md#mhc-transplant) · [gm-expression](EVIDENCE.md#gm-expression) · [gm-ventilation](EVIDENCE.md#gm-ventilation) · [grid-acquisition](EVIDENCE.md#grid-acquisition) · [neonatal-display](EVIDENCE.md#neonatal-display) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later)

<a id="read.admission"></a>
### Hospital readmission

*Host measurement · Atlas draft* · `read.admission`

A return to inpatient care after discharge. Studies may count people with a return or count each admission over follow-up.

**Distinguish** — Death can prevent subsequent observation. A composite of death or readmission differs from a count of infections.

Also indexed under · rehospitalization · readmittance

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

Evidence · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [pdmc-malawi](EVIDENCE.md#pdmc-malawi)

<a id="is.host-factor-for-ifd"></a>
### Host factor for invasive fungal disease

*Immune state · First dictionary* · `is.host-factor-for-ifd`

A characteristic of a person, such as recent neutropenia or receipt of a transplant, that a consensus case definition lists as clearly predisposing to invasive fungal disease and requires for its probable and possible classes.

**Distinguish** — risk factor; the immune function under study

Also indexed under · Host factor

Source wording · EORTC-MSG-CONSENSUS: "a characteristic of individuals clearly predisposed to, and not simply at risk of, an IFD" \[C1-O3\]

Prior inventory · [C1-O3](INVENTORY.md#c1-o3), [C1-O4](INVENTORY.md#c1-o4)

<a id="pt.mite-allergen"></a>
### House dust mite allergen immunotherapy

*Perturbation · Atlas draft* · `pt.mite-allergen`

An intervention intended to reduce reactivity to a dust mite allergen in people with allergic symptoms.

**Distinguish** — The target allergen, treatment route and clinical endpoints vary. Respiratory symptoms alone do not identify infection.

Also indexed under · Mite immunotherapy · HDM immunotherapy

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.mite-allergen)

Clinical settings · [Allergen exposure, avoidance and immunotherapy](SETTINGS.md#allergy)

Evidence · [mite-illness](EVIDENCE.md#mite-illness)

<a id="site.milk"></a>
### Human milk

*Tissue or compartment · Atlas draft* · `site.milk`

A secretion that can supply antibodies and other immune factors to the infant’s gastrointestinal tract.

**Distinguish** — A milk measurement alone does not establish an infant serum response or protection at another site.

- Broader category · [UBERON:0001913](https://purl.obolibrary.org/obo/UBERON_0001913) · milk (2026-11-05, checked 2026-12-27) · The atlas is restricted to human milk.

Questions · [Antibody in human milk](ATLAS.md#milk-antibodies)

Evidence · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity) · [dhaka-feeding](EVIDENCE.md#dhaka-feeding)

<a id="og.hpv"></a>
### Human papillomavirus

*Organism or syndrome · Atlas draft* · `og.hpv`

A group of viruses distinguished by type. These studies measured viral DNA at a sampled site or antibodies in blood.

**Distinguish** — A positive oral sample alone cannot establish persistent infection, tissue disease or a causal role in a tumor.

Also indexed under · HPV · Human papillomaviruses

Questions · [A blood response and an oral test](ATLAS.md#fanconi-antibodies)

Evidence · [fa-oral-baseline](EVIDENCE.md#fa-oral-baseline) · [fa-vaccine-follow](EVIDENCE.md#fa-vaccine-follow) · [fa-titer-prior](EVIDENCE.md#fa-titer-prior) · [fa-oral-titer](EVIDENCE.md#fa-oral-titer) · [fa-oral-test](EVIDENCE.md#fa-oral-test) · [fa-oral-new](EVIDENCE.md#fa-oral-new)

<a id="pt.hpv-vaccine"></a>
### Human papillomavirus vaccination

*Perturbation · Atlas draft* · `pt.hpv-vaccine`

A vaccine exposure directed at selected human papillomavirus types. The formulation, history of earlier vaccination and sampling interval affect the interpretation.

**Distinguish** — A vaccinated group can include several formulations and people with incomplete vaccination histories.

Also indexed under · HPV vaccination

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.hpv-vaccine)

Questions · [A blood response and an oral test](ATLAS.md#fanconi-antibodies)

Evidence · [fa-vaccine-follow](EVIDENCE.md#fa-vaccine-follow) · [fa-titer-prior](EVIDENCE.md#fa-titer-prior) · [fa-oral-titer](EVIDENCE.md#fa-oral-titer)

<a id="hm.humoral-vaccine-response"></a>
### Humoral vaccine response (fold rise)

*Host measurement · First dictionary* · `hm.humoral-vaccine-response`

A rise in antigen-specific antibody after vaccination that reaches a set multiple of the pre-vaccination value. A yes or no for each person; the multiple and the assay, binding or functional, are set by the source.

**Distinguish** — Antibody at or above a set threshold; Geometric mean concentration (GMC); Vaccine efficacy; protection against infection

Also indexed under · "Globally protected", "global responder" · Humoral vaccine response · Response to an oral vaccine

Source wording · ZOE-HSCT: a rise of 4-fold or more in anti-gE over the pre-vaccination value or the 97 mIU/mL cut-off \[P04-H4\] \| NCT01981616 healthy-volunteer vaccine trial: more than 4-fold rise in serum cholera toxin antibodies (abstract); in IgM, IgG or IgA anticholera antibodies (registry) \[P02-H4\] \| REIMS-PID-PCV13: "global responders": a two-fold IgG rise or a four-fold titre rise \[P05-H4\]

Questions · [Counting vaccine responders](ATLAS.md#zoster-responders)

Evidence · [cvid-serology](EVIDENCE.md#cvid-serology) · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [gut-oral](EVIDENCE.md#gut-oral) · [mhc-immunity](EVIDENCE.md#mhc-immunity) · [abatacept-toxoid](EVIDENCE.md#abatacept-toxoid) · [abatacept-threshold](EVIDENCE.md#abatacept-threshold) · [infant-thymus-antibody](EVIDENCE.md#infant-thymus-antibody) · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [mepari-vaccine](EVIDENCE.md#mepari-vaccine) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-older-antibody](EVIDENCE.md#zoe-older-antibody) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [nz-response](EVIDENCE.md#nz-response) · [tralo-mening](EVIDENCE.md#tralo-mening) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary)

Prior inventory · [P02-H4](INVENTORY.md#p02-h4), [P04-C2](INVENTORY.md#p04-c2), [P04-H4](INVENTORY.md#p04-h4), [P04-H9](INVENTORY.md#p04-h9), [P04-H10](INVENTORY.md#p04-h10), [P05-P13](INVENTORY.md#p05-p13), [P05-H4](INVENTORY.md#p05-h4), [P05-H5](INVENTORY.md#p05-h5)

<a id="drug.hydroxyurea"></a>
### Hydroxyurea

*Perturbation · Atlas draft* · `drug.hydroxyurea`

A treatment studied in sickle cell anemia for hematologic, organ and clinical outcomes.

**Distinguish** — Changes in blood variables and a change in a prespecified spleen imaging outcome are separate claims.

Also indexed under · hydroxycarbamide

- Ingredient · [RxNorm:5552](https://rxnav.nlm.nih.gov/REST/rxcui/5552/properties.json) · hydroxyurea (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.hydroxyurea)

Clinical settings · [Absent or impaired splenic function](SETTINGS.md#splenic)

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen)

Evidence · [baby-change](EVIDENCE.md#baby-change) · [baby-sepsis](EVIDENCE.md#baby-sepsis)

<a id="is.hypogammaglobulinaemia"></a>
### Hypogammaglobulinaemia

*Immune state · First dictionary* · `is.hypogammaglobulinaemia`

A serum IgG concentration below a lower limit set by the source, whatever the cause. Sources use different limits.

**Distinguish** — antibody deficiency defined by vaccine response; Inborn antibody deficiency; Trough IgG

Also indexed under · Hypogammaglobulinemia

Source wording · NZHS: IgG &lt; 7 g/l \[P05-P5\] \| DANISH-CLL-REGISTRY: "low" IgG, &lt;6.1 g/L; the cohort does not use the word \[P05-P6\] \| MGB-RPDR-CLL-NHL: IgG &lt;500 mg/dL \[P05-H6\]

Clinical settings · [CD19 deficiency in two families](SETTINGS.md#cd19) · [Primary antibody deficiencies and replacement](SETTINGS.md#pad) · [Chronic lymphocytic leukemia](SETTINGS.md#cll) · [Good syndrome and thymic epithelial tumors](SETTINGS.md#thymic-tumors) · [Maintenance treatment for multiple sclerosis](SETTINGS.md#ms-treatment)

Questions · [Clinical history and later care](ATLAS.md#antibody-histories)

Evidence · [P05-P7](EVIDENCE.md#p05-p7) · [P05-P6](EVIDENCE.md#p05-p6) · [ms-ig](EVIDENCE.md#ms-ig) · [rheum-igg](EVIDENCE.md#rheum-igg) · [rheum-challenge](EVIDENCE.md#rheum-challenge) · [rhino-duration](EVIDENCE.md#rhino-duration) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes) · [vienna-new](EVIDENCE.md#vienna-new) · [nz-response](EVIDENCE.md#nz-response) · [nz-decision](EVIDENCE.md#nz-decision) · [nz-pneumonia](EVIDENCE.md#nz-pneumonia) · [cll-serum](EVIDENCE.md#cll-serum) · [cvid-trough](EVIDENCE.md#cvid-trough) · [good-igg](EVIDENCE.md#good-igg) · [good-history](EVIDENCE.md#good-history) · [good-selection](EVIDENCE.md#good-selection) · [cd19-history](EVIDENCE.md#cd19-history) · [cll-nonbacterial](EVIDENCE.md#cll-nonbacterial)

Prior inventory · [P05-P5](INVENTORY.md#p05-p5), [P05-P6](INVENTORY.md#p05-p6), [P05-P7](INVENTORY.md#p05-p7), [P05-P10](INVENTORY.md#p05-p10), [P05-H5](INVENTORY.md#p05-h5), [P05-H6](INVENTORY.md#p05-h6), [P05-H8](INVENTORY.md#p05-h8)

<a id="is.idiopathic-or-autoimmune-neutropenia"></a>
### Idiopathic or autoimmune chronic neutropenia

*Immune state · First dictionary* · `is.idiopathic-or-autoimmune-neutropenia`

Chronic neutropenia with no congenital or cyclic cause found, including cases attributed to antibodies against neutrophils.

**Distinguish** — Severe congenital neutropenia

Source wording · FRENCH-SCN-REGISTRY: "Severe chronic primary neutropenia" in adults; the words idiopathic and autoimmune are not in the abstract \[P01-P10\]

Broader concept · [Severe chronic neutropenia](#is.severe-chronic-neutropenia)

Clinical settings · [Congenital, cyclic and other chronic neutropenias](SETTINGS.md#neutropenia)

Evidence · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [scn-plasma](EVIDENCE.md#scn-plasma)

Prior inventory · [P01-H5](INVENTORY.md#p01-h5), [P01-H7](INVENTORY.md#p01-h7), [P01-H8](INVENTORY.md#p01-h8), [P01-P7](INVENTORY.md#p01-p7), [P01-P10](INVENTORY.md#p01-p10)

<a id="is.igg-subclass-deficiency"></a>
### IgG subclass deficiency

*Immune state · First dictionary* · `is.igg-subclass-deficiency`

A low serum level of one or more IgG subclasses with a normal or near-normal total IgG, counted with the inborn antibody deficiencies when it comes with infections.

**Distinguish** — Common variable immunodeficiency; Hypogammaglobulinaemia

Broader concept · [Inborn antibody deficiency](#is.inborn-antibody-deficiency)

- Concept · [MONDO:0001901](https://purl.obolibrary.org/obo/MONDO_0001901) · selective IgG subclass deficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Predominantly antibody deficiencies](CONDITIONS.md#dx-is.igg-subclass-deficiency)

Clinical settings · [IgG subclass and specific antibody deficiencies](SETTINGS.md#subclasses)

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

Evidence · [subclass-igg](EVIDENCE.md#subclass-igg) · [subclass-crossover](EVIDENCE.md#subclass-crossover) · [subclass-severe](EVIDENCE.md#subclass-severe) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold)

Prior inventory · [P05-H4](INVENTORY.md#p05-h4)

<a id="hm.intestinal-biopsy-immune-cells"></a>
### Immune cells in intestinal biopsies

*Host measurement · First dictionary* · `hm.intestinal-biopsy-immune-cells`

The proportions of immune cell subsets among cells from intestinal biopsies, by flow cytometry or tissue staining, including the share that carries a given homing receptor and the size of lymphoid aggregates.

**Distinguish** — Blood leukocyte subset counts; Histologic remission

Evidence · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [gut-dendritic](EVIDENCE.md#gut-dendritic) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [bowel-b-cells](EVIDENCE.md#bowel-b-cells)

Prior inventory · [P02-H6](INVENTORY.md#p02-h6), [P02-H7](INVENTORY.md#p02-h7)

<a id="pt.checkpoint"></a>
### Immune checkpoint inhibitor therapy

*Perturbation · Atlas draft* · `pt.checkpoint`

Cancer treatment that interferes with inhibitory signaling, including regimens directed at CTLA-4, PD-1 or PD-L1.

**Distinguish** — Toxicity of the initial regimen and infection during treatment of an inflammatory adverse event have different causal histories.

Also indexed under · ICI · checkpoint blockade

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-pt.checkpoint)

Clinical settings · [Cancer therapy and treatment of inflammatory complications](SETTINGS.md#checkpoint)

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis) · [Cell changes and cancer treatment courses](ATLAS.md#checkpoint-courses)

Evidence · [ipi-icos](EVIDENCE.md#ipi-icos) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [colitis-care](EVIDENCE.md#colitis-care) · [checkpoint-cdi](EVIDENCE.md#checkpoint-cdi) · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap) · [checkpoint-recurrence](EVIDENCE.md#checkpoint-recurrence) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [checkpoint-admissions](EVIDENCE.md#checkpoint-admissions) · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [ipi-multiple](EVIDENCE.md#ipi-multiple) · [ipi-urinary](EVIDENCE.md#ipi-urinary) · [ipi-alone-records](EVIDENCE.md#ipi-alone-records) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records)

<a id="read.complex"></a>
### Immune complex handling

*Host measurement · Atlas draft* · `read.complex`

Movement and retention of antibody-bound material across blood and tissues. Tracer studies follow a defined model complex.

**Distinguish** — Signal lost from blood can reappear in a different compartment.

Also indexed under · Immune complex clearance · Immune complexes

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

Evidence · [complex-blood](EVIDENCE.md#complex-blood) · [complex-spleen](EVIDENCE.md#complex-spleen) · [complex-liver](EVIDENCE.md#complex-liver)

<a id="pt.monitoring"></a>
### Immune monitoring strategy

*Perturbation · Atlas draft* · `pt.monitoring`

Use of a measured immune response as part of a prespecified decision in a clinical study.

**Distinguish** — A marker can be associated with later events yet fail to improve outcomes when used to make decisions.

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-pt.monitoring)

Clinical settings · [CMV prevention after kidney, liver or lung transplantation](SETTINGS.md#organ-cmv)

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

Evidence · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [cmv-kidney-monitor](EVIDENCE.md#cmv-kidney-monitor) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [lung-strategy](EVIDENCE.md#lung-strategy)

<a id="is.not-specified"></a>
### Immune state not specified

*Immune state · First dictionary* · `is.not-specified`

No immune state of a study population is described, as in a definition document or a guidance statement written to apply across patient groups.

**Distinguish** — Healthy, no known immune alteration

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O2](INVENTORY.md#c3-o2), [C3-O3](INVENTORY.md#c3-o3), [C3-O4](INVENTORY.md#c3-o4)

<a id="state.ircolitis"></a>
### Immune-related enterocolitis

*Immune state · Atlas draft* · `state.ircolitis`

Inflammation of the bowel attributed to immune checkpoint therapy based on clinical, endoscopic or histological assessment.

**Distinguish** — Diarrhea has many causes. A positive stool test and immune-related inflammation can coexist.

Also indexed under · immune-mediated colitis · ICI colitis · irEC

Clinical settings · [Cancer therapy and treatment of inflammatory complications](SETTINGS.md#checkpoint)

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis)

Evidence · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [colitis-care](EVIDENCE.md#colitis-care) · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap)

<a id="pt.immunoglobulin-replacement"></a>
### Immunoglobulin (IgG) replacement

*Perturbation · First dictionary* · `pt.immunoglobulin-replacement`

Regular infusion of IgG pooled from donors, into a vein or under the skin, to supply antibodies that a person does not make.

**Distinguish** — Own antibody production

Also indexed under · IVIG · Immunoglobulin replacement therapy

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-pt.immunoglobulin-replacement)

Clinical settings · [IgG subclass and specific antibody deficiencies](SETTINGS.md#subclasses) · [Primary antibody deficiencies and replacement](SETTINGS.md#pad) · [Chronic lymphocytic leukemia](SETTINGS.md#cll) · [Myeloma and broader blood cancer studies](SETTINGS.md#myeloma)

Questions · [Replacement antibodies](ATLAS.md#replacement) · [Replacement in myeloma](ATLAS.md#myeloma-replacement) · [T cells and supplied antibodies](ATLAS.md#xla-followup) · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

Evidence · [P05-H1](EVIDENCE.md#p05-h1) · [P05-P9](EVIDENCE.md#p05-p9) · [P05-P7](EVIDENCE.md#p05-p7) · [pad-bacteria](EVIDENCE.md#pad-bacteria) · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [myeloma-serious](EVIDENCE.md#myeloma-serious) · [myeloma-invasive](EVIDENCE.md#myeloma-invasive) · [xla-followup](EVIDENCE.md#xla-followup) · [xla-pneumonia](EVIDENCE.md#xla-pneumonia) · [xla-periods](EVIDENCE.md#xla-periods) · [subclass-igg](EVIDENCE.md#subclass-igg) · [subclass-crossover](EVIDENCE.md#subclass-crossover) · [subclass-severe](EVIDENCE.md#subclass-severe) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [pad-serology](EVIDENCE.md#pad-serology) · [pad-cellular](EVIDENCE.md#pad-cellular) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [vienna-new](EVIDENCE.md#vienna-new) · [nz-decision](EVIDENCE.md#nz-decision) · [nz-pneumonia](EVIDENCE.md#nz-pneumonia) · [cll-serum](EVIDENCE.md#cll-serum) · [cll-before-after](EVIDENCE.md#cll-before-after) · [cll-periods](EVIDENCE.md#cll-periods) · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion) · [cvid-trough](EVIDENCE.md#cvid-trough) · [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier) · [ig-meta-current](EVIDENCE.md#ig-meta-current) · [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant) · [cd19-history](EVIDENCE.md#cd19-history) · [cll-nonbacterial](EVIDENCE.md#cll-nonbacterial)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P2](INVENTORY.md#p05-p2), [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4), [P05-P5](INVENTORY.md#p05-p5), [P05-P7](INVENTORY.md#p05-p7), [P05-P8](INVENTORY.md#p05-p8), [P05-P9](INVENTORY.md#p05-p9), [P05-P10](INVENTORY.md#p05-p10), [P05-P11](INVENTORY.md#p05-p11), [P05-P12](INVENTORY.md#p05-p12), [P05-P13](INVENTORY.md#p05-p13), [P05-P14](INVENTORY.md#p05-p14), [P05-P15](INVENTORY.md#p05-p15), [P05-H1](INVENTORY.md#p05-h1), [P05-H2](INVENTORY.md#p05-h2), [P05-H4](INVENTORY.md#p05-h4), [P05-H6](INVENTORY.md#p05-h6), [P05-H7](INVENTORY.md#p05-h7), [P05-H8](INVENTORY.md#p05-h8)

<a id="mol.iga"></a>
### Immunoglobulin A

*Molecule or complex · Atlas draft* · `mol.iga`

An antibody class found in blood and at mucosal surfaces.

**Distinguish** — A serum concentration is distinct from a measurement of secretion at a mucosal site.

Also indexed under · IgA

- Concept · [GO:0071745](https://www.ebi.ac.uk/QuickGO/term/GO:0071745) · IgA immunoglobulin complex (2026-07-26, checked 2026-12-27)

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies) · [Antibody in human milk](ATLAS.md#milk-antibodies) · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart) · [Variation within IgA deficiency](ATLAS.md#selective-iga) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

Evidence · [P05-P6](EVIDENCE.md#p05-p6) · [gut-oral](EVIDENCE.md#gut-oral) · [saliva-iga](EVIDENCE.md#saliva-iga) · [community-iga](EVIDENCE.md#community-iga) · [community-followup](EVIDENCE.md#community-followup) · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-saliva](EVIDENCE.md#cart-saliva) · [cart-residual](EVIDENCE.md#cart-residual) · [measles-total](EVIDENCE.md#measles-total) · [influenza-surface](EVIDENCE.md#influenza-surface) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes) · [mepari-vaccine](EVIDENCE.md#mepari-vaccine) · [pad-serology](EVIDENCE.md#pad-serology) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection)

<a id="mol.ige"></a>
### Immunoglobulin E

*Molecule or complex · Atlas draft* · `mol.ige`

An antibody class involved in recognition of allergens and in signaling through receptors on mast cells and basophils.

**Distinguish** — Detectable allergen-specific IgE establishes sensitization under the test definition. Clinical allergy requires additional evidence.

Also indexed under · IgE

- Concept · [GO:0071742](https://www.ebi.ac.uk/QuickGO/term/GO:0071742) · IgE immunoglobulin complex (2026-07-26, checked 2026-12-27)

Questions · [Eczema in children and adolescents](ATLAS.md#child-eczema) · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing) · [Specificity of oral tolerance](ATLAS.md#food-tolerance)

Evidence · [leap-serum](EVIDENCE.md#leap-serum) · [leap-specificity](EVIDENCE.md#leap-specificity) · [grass-inhibition](EVIDENCE.md#grass-inhibition) · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-return](EVIDENCE.md#mast-return) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis) · [prose-surface](EVIDENCE.md#prose-surface) · [prose-flares](EVIDENCE.md#prose-flares) · [adol-ige](EVIDENCE.md#adol-ige) · [gap-markers](EVIDENCE.md#gap-markers)

<a id="mol.igg"></a>
### Immunoglobulin G

*Molecule or complex · Atlas draft* · `mol.igg`

An antibody class commonly measured in serum and supplied by many replacement products.

**Distinguish** — A total IgG concentration cannot identify how much binds a particular antigen or who made it.

Also indexed under · IgG

- Concept · [GO:0071735](https://www.ebi.ac.uk/QuickGO/term/GO:0071735) · IgG immunoglobulin complex (2026-07-26, checked 2026-12-27)

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies) · [Vaccination in different immune states](ATLAS.md#node-immunization) · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine) · [Replacement antibodies](ATLAS.md#replacement) · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup) · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Variation within IgA deficiency](ATLAS.md#selective-iga) · [T cells and supplied antibodies](ATLAS.md#xla-followup) · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

Evidence · [P05-H1](EVIDENCE.md#p05-h1) · [P05-P9](EVIDENCE.md#p05-p9) · [P05-P7](EVIDENCE.md#p05-p7) · [gut-oral](EVIDENCE.md#gut-oral) · [community-serum](EVIDENCE.md#community-serum) · [tfr-igg](EVIDENCE.md#tfr-igg) · [infant-thymus-antibody](EVIDENCE.md#infant-thymus-antibody) · [nkr-antibody](EVIDENCE.md#nkr-antibody) · [nkr-mortality](EVIDENCE.md#nkr-mortality) · [capita-opsonic](EVIDENCE.md#capita-opsonic) · [marrow-influenza](EVIDENCE.md#marrow-influenza) · [marrow-clones](EVIDENCE.md#marrow-clones) · [cart-residual](EVIDENCE.md#cart-residual) · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [myeloma-serious](EVIDENCE.md#myeloma-serious) · [myeloma-invasive](EVIDENCE.md#myeloma-invasive) · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [ra-new](EVIDENCE.md#ra-new) · [ra-air](EVIDENCE.md#ra-air) · [rheum-igg](EVIDENCE.md#rheum-igg) · [rheum-challenge](EVIDENCE.md#rheum-challenge) · [siga-response](EVIDENCE.md#siga-response) · [siga-history](EVIDENCE.md#siga-history) · [siga-igg2](EVIDENCE.md#siga-igg2) · [siga-history-other](EVIDENCE.md#siga-history-other) · [siga-nasal](EVIDENCE.md#siga-nasal) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [xla-followup](EVIDENCE.md#xla-followup) · [xla-pneumonia](EVIDENCE.md#xla-pneumonia) · [xla-periods](EVIDENCE.md#xla-periods) · [myeloma-cohort-response](EVIDENCE.md#myeloma-cohort-response) · [myeloma-cohort-stage](EVIDENCE.md#myeloma-cohort-stage) · [measles-total](EVIDENCE.md#measles-total) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [subclass-late](EVIDENCE.md#subclass-late) · [subclass-igg](EVIDENCE.md#subclass-igg) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [renal-binding](EVIDENCE.md#renal-binding) · [influenza-surface](EVIDENCE.md#influenza-surface) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes) · [gbs-transfer](EVIDENCE.md#gbs-transfer) · [gbs-persistence](EVIDENCE.md#gbs-persistence) · [gbs-activity](EVIDENCE.md#gbs-activity) · [gbs-matched-a](EVIDENCE.md#gbs-matched-a) · [gbs-matched-b](EVIDENCE.md#gbs-matched-b) · [gbs-six](EVIDENCE.md#gbs-six) · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [liver-signal](EVIDENCE.md#liver-signal) · [marrow-antigen](EVIDENCE.md#marrow-antigen) · [marrow-repeat](EVIDENCE.md#marrow-repeat) · [pad-serology](EVIDENCE.md#pad-serology) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [vienna-new](EVIDENCE.md#vienna-new) · [cll-serum](EVIDENCE.md#cll-serum) · [cvid-trough](EVIDENCE.md#cvid-trough) · [graft-early-function](EVIDENCE.md#graft-early-function) · [renal-care-binding](EVIDENCE.md#renal-care-binding) · [renal-care-later](EVIDENCE.md#renal-care-later) · [dci-binding](EVIDENCE.md#dci-binding) · [rheum-conversion](EVIDENCE.md#rheum-conversion) · [good-response](EVIDENCE.md#good-response) · [thymic-humoral](EVIDENCE.md#thymic-humoral) · [good-igg](EVIDENCE.md#good-igg) · [cd19-recall](EVIDENCE.md#cd19-recall) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [cll-nonbacterial](EVIDENCE.md#cll-nonbacterial) · [gut-trajectory](EVIDENCE.md#gut-trajectory)

<a id="mol.igg4"></a>
### Immunoglobulin G4

*Molecule or complex · Atlas draft* · `mol.igg4`

A subclass of IgG measured during repeated antigen exposure and allergen immunotherapy.

**Distinguish** — A high concentration alone does not demonstrate that antibodies inhibit a response or that clinical tolerance has developed.

Also indexed under · IgG4

- Broader category · [GO:0071735](https://www.ebi.ac.uk/QuickGO/term/GO:0071735) · IgG immunoglobulin complex (2026-07-26, checked 2026-12-27) · The reference covers all IgG subclasses.

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance) · [Allergic responses across tissues](ATLAS.md#grass-pollen)

Evidence · [leap-serum](EVIDENCE.md#leap-serum) · [leap-specificity](EVIDENCE.md#leap-specificity) · [grass-other](EVIDENCE.md#grass-other) · [grass-inhibition](EVIDENCE.md#grass-inhibition) · [gap-markers](EVIDENCE.md#gap-markers)

<a id="mol.igm"></a>
### Immunoglobulin M

*Molecule or complex · Atlas draft* · `mol.igm`

An antibody class expressed as a receptor by many B cells and secreted into body fluids, often early in a response.

**Distinguish** — Its concentration does not establish whether a cell population can switch to another antibody class.

Also indexed under · IgM

- Concept · [GO:0071753](https://www.ebi.ac.uk/QuickGO/term/GO:0071753) · IgM immunoglobulin complex (2026-07-26, checked 2026-12-27)

Questions · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart) · [Variation within IgA deficiency](ATLAS.md#selective-iga)

Evidence · [gut-oral](EVIDENCE.md#gut-oral) · [switch-phenotype](EVIDENCE.md#switch-phenotype) · [switch-test](EVIDENCE.md#switch-test) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [siga-nasal](EVIDENCE.md#siga-nasal) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [measles-total](EVIDENCE.md#measles-total) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes)

<a id="event.lasting-impairment"></a>
### Impairment after critical illness

*Clinical event · Atlas draft* · `event.lasting-impairment`

A limitation in cognition, physical ability or daily activities documented during follow-up after critical illness.

**Distinguish** — Distinguish new limitations from earlier impairment. The population available for follow-up depends on survival.

Evidence · [sepsis-cognitive](EVIDENCE.md#sepsis-cognitive) · [sepsis-adl](EVIDENCE.md#sepsis-adl) · [sepsis-symptoms](EVIDENCE.md#sepsis-symptoms)

<a id="og.impetigo"></a>
### Impetigo

*Organism or syndrome · First dictionary* · `og.impetigo`

A superficial bacterial infection of the skin with crusting, reported in trials as a coded adverse-event term.

Evidence · [petite-impetigo](EVIDENCE.md#petite-impetigo) · [peds-terms](EVIDENCE.md#peds-terms)

Prior inventory · [P03-P17](INVENTORY.md#p03-p17)

<a id="event.symptom-improvement"></a>
### Improvement in recurrent illness

*Clinical event · Atlas draft* · `event.symptom-improvement`

A decrease in the frequency or burden of illness as assessed by the study.

**Distinguish** — Improvement during follow-up can accompany aging, co-treatment or changes in surveillance.

Evidence · [subclass-clinical](EVIDENCE.md#subclass-clinical)

<a id="pt.inactivated-vzv-vaccine"></a>
### Inactivated varicella-zoster virus vaccine

*Perturbation · First dictionary* · `pt.inactivated-vzv-vaccine`

A whole-virus varicella-zoster vaccine that cannot replicate, intended for people for whom a live vaccine is unsuitable.

**Distinguish** — Recombinant zoster vaccine (adjuvanted gE subunit); Live attenuated zoster vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.inactivated-vzv-vaccine)

Clinical settings · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination) · [Immune intervention during cancer care](SETTINGS.md#malignancy)

Questions · [Vaccine effect and immune markers](ATLAS.md#zoster-comparisons)

Evidence · [P04-H6](EVIDENCE.md#p04-h6) · [P04-H7](EVIDENCE.md#p04-h7) · [P04-P10](EVIDENCE.md#p04-p10) · [v212-titre](EVIDENCE.md#v212-titre) · [v212-spots](EVIDENCE.md#v212-spots) · [v212-zoster](EVIDENCE.md#v212-zoster) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [v212-cancer-illness](EVIDENCE.md#v212-cancer-illness)

Prior inventory · [P04-P9](INVENTORY.md#p04-p9), [P04-P10](INVENTORY.md#p04-p10), [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H7](INVENTORY.md#p04-h7), [P04-H8](INVENTORY.md#p04-h8)

<a id="is.inborn-antibody-deficiency"></a>
### Inborn antibody deficiency

*Immune state · First dictionary* · `is.inborn-antibody-deficiency`

An inborn error of immunity in which the main defect is reduced or absent production of antibodies. Also called primary antibody deficiency.

**Distinguish** — Hypogammaglobulinaemia; antibody deficiency acquired through another disease or its treatment

Also indexed under · Primary antibody deficiency · PAD

Clinical settings · [Primary antibody deficiencies and replacement](SETTINGS.md#pad)

Evidence · [P05-H1](EVIDENCE.md#p05-h1) · [P05-P9](EVIDENCE.md#p05-p9) · [cvid-serology](EVIDENCE.md#cvid-serology) · [cvid-tcells](EVIDENCE.md#cvid-tcells) · [pad-swabs](EVIDENCE.md#pad-swabs) · [pad-bacteria](EVIDENCE.md#pad-bacteria) · [rhino-duration](EVIDENCE.md#rhino-duration) · [nz-response](EVIDENCE.md#nz-response) · [cvid-trough](EVIDENCE.md#cvid-trough)

Prior inventory · [P05-P5](INVENTORY.md#p05-p5), [P05-P9](INVENTORY.md#p05-p9), [P05-P10](INVENTORY.md#p05-p10), [P05-H1](INVENTORY.md#p05-h1), [P05-H5](INVENTORY.md#p05-h5)

<a id="da.incidence"></a>
### Incidence (new cases over a period)

*Design or analysis term · First dictionary* · `da.incidence`

New cases of a disease arising in a specified population during a defined period. Reports express it as a count, a proportion of people or a rate per person-time, and these are not interchangeable.

**Distinguish** — Person with at least one event; Proportion of tested people positive; prevalence (existing cases at one time)

Also indexed under · Incidence

Source wording · WHO malaria terminology: "Number of newly diagnosed malaria cases during a defined period in a specified population" \[page 13\] \| DALE1993-SCN-RCT: "incidence" of infection-related events; the unit is not defined in the abstract \[P01-P1\] \| Karlqvist 2024 Swedish registers: first serious infection per 100 person-years, counted per treatment episode \[P02-P9\]

Evidence · [P01-P1](EVIDENCE.md#p01-p1) · [bowel-sweden](EVIDENCE.md#bowel-sweden)

Prior inventory · [P01-P1](INVENTORY.md#p01-p1), [P01-P2](INVENTORY.md#p01-p2), [P02-P6](INVENTORY.md#p02-p6), [P02-P9](INVENTORY.md#p02-p9)

<a id="da.incidence-proportion"></a>
### Incidence proportion

*Design or analysis term · First dictionary* · `da.incidence-proportion`

The share of people at risk who have at least one event within a fixed period.

**Distinguish** — People with an event per person-time; Events or episodes per person-time; Proportion of tested people positive; a count of episodes

Also indexed under · Incidence (Park abstract)

Source wording · PARK2016: "incidence": percentage of patients with an event within 100 days of HSCT \[C1-O1, C1-O2\]

Broader concept · [Incidence (new cases over a period)](#da.incidence)

Evidence · [P01-P6](EVIDENCE.md#p01-p6) · [P04-P10](EVIDENCE.md#p04-p10) · [P05-P6](EVIDENCE.md#p05-p6)

Prior inventory · [C1-O2](INVENTORY.md#c1-o2), [P01-P6](INVENTORY.md#p01-p6), [P02-P10](INVENTORY.md#p02-p10), [P04-P10](INVENTORY.md#p04-p10), [P05-P6](INVENTORY.md#p05-p6)

<a id="design.index-wound"></a>
### Index wound

*Design or analysis term · Atlas draft* · `design.index-wound`

The particular lesion selected for follow-up when a participant may have more than one wound.

**Distinguish** — A procedure on the same limb may involve a separate lesion. A person, a wound and a limb are different counting units.

Also indexed under · Index ulcer

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [ulcer-healing](EVIDENCE.md#ulcer-healing) · [ulcer-competing](EVIDENCE.md#ulcer-competing) · [ulcer-recurrence](EVIDENCE.md#ulcer-recurrence) · [ulcer-amputation](EVIDENCE.md#ulcer-amputation) · [ulcer-death](EVIDENCE.md#ulcer-death)

<a id="read.ifng-response"></a>
### Induced interferon gamma response

*Host measurement · Atlas draft* · `read.ifng-response`

The amount of interferon gamma released by stimulated cells, or the response relative to a control as classified by the study.

**Distinguish** — This describes a response in the sampled cells. The classification need not agree with antibody detection or with the number of cells secreting the cytokine.

Also indexed under · IFN-γ response · IFN gamma stimulation index

Questions · [The order of vaccination, testing and illness](ATLAS.md#thymic-booster)

Evidence · [thymic-cellular](EVIDENCE.md#thymic-cellular)

<a id="read.induced-rna"></a>
### Induced transcript response

*Host measurement · Atlas draft* · `read.induced-rna`

Change in the abundance of a specified RNA after a defined comparison in cells or tissue.

**Distinguish** — A transcript change does not directly measure the amount of protein secreted or the response of another cell.

Also indexed under · RNA induction

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

Evidence · [ureca-transcript](EVIDENCE.md#ureca-transcript) · [ureca-colds](EVIDENCE.md#ureca-colds) · [cold-nasal-time](EVIDENCE.md#cold-nasal-time)

<a id="mol.icos"></a>
### Inducible T-cell costimulator

*Molecule or complex · Atlas draft* · `mol.icos`

A receptor on T cells that participates in costimulation, including during interactions with B cells.

**Distinguish** — Increased expression can accompany activation in several T-cell populations and does not identify a unique lineage.

Also indexed under · ICOS · CD278

- Encoding gene · [HGNC:5351](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5351) · ICOS (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q9Y6W8
- Human protein · [UniProtKB:Q9Y6W8](https://www.uniprot.org/uniprotkb/Q9Y6W8/entry) · Inducible T-cell costimulator (Reviewed human record, checked 2026-12-27) · paired with HGNC:5351

Evidence · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [ipi-icos](EVIDENCE.md#ipi-icos) · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [tonsil-border](EVIDENCE.md#tonsil-border)

<a id="og.infected-dermatitis"></a>
### Infected dermatitis

*Organism or syndrome · First dictionary* · `og.infected-dermatitis`

Eczematous skin judged to be secondarily infected, reported in trials as the coded adverse-event term "dermatitis infected".

**Distinguish** — Eczema herpeticum

Evidence · [peds-terms](EVIDENCE.md#peds-terms) · [peli-events](EVIDENCE.md#peli-events) · [explore-terms](EVIDENCE.md#explore-terms)

Prior inventory · [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="event.postoperative"></a>
### Infection after surgery

*Clinical event · Atlas draft* · `event.postoperative`

An infection counted between a surgical procedure and the end of a defined observation period. Some studies require both a laboratory finding and treatment.

**Distinguish** — A definition that requires culture and treatment depends on when clinicians order tests, how they interpret the results and how long patients remain under observation.

Also indexed under · Postoperative infection

Questions · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [mott-illness](EVIDENCE.md#mott-illness) · [mott-day](EVIDENCE.md#mott-day) · [periop-illness](EVIDENCE.md#periop-illness)

<a id="ev.syndrome-defined-infection"></a>
### Infection counted by clinical syndrome

*Clinical event · First dictionary* · `ev.syndrome-defined-infection`

An infection outcome defined by the clinical syndrome or site, such as pneumonia or sepsis, with no requirement that an organism was identified. The syndrome itself is given by an organism or syndrome term.

**Distinguish** — Organism-confirmed infection; Infection reported as an adverse event

Broader concept · [Any infection](#ev.infection-any)

Evidence · [mhc-pneumonia](EVIDENCE.md#mhc-pneumonia) · [resection-pneumonia](EVIDENCE.md#resection-pneumonia) · [lad-pneumonia](EVIDENCE.md#lad-pneumonia) · [mhc-initial](EVIDENCE.md#mhc-initial) · [myeloma-invasive](EVIDENCE.md#myeloma-invasive) · [xla-pneumonia](EVIDENCE.md#xla-pneumonia) · [xla-usid](EVIDENCE.md#xla-usid) · [xla-earlier](EVIDENCE.md#xla-earlier) · [nz-pneumonia](EVIDENCE.md#nz-pneumonia) · [cvid-trough](EVIDENCE.md#cvid-trough)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P2](INVENTORY.md#p05-p2), [P05-P5](INVENTORY.md#p05-p5), [P05-P10](INVENTORY.md#p05-p10), [P05-P13](INVENTORY.md#p05-p13), [P05-P16](INVENTORY.md#p05-p16)

<a id="design.infection-density"></a>
### Infection density

*Design or analysis term · Atlas draft* · `design.infection-density`

Number of qualifying episodes divided by the total time at risk, often expressed per 100 patient-days. Under some definitions a patient can contribute several episodes.

**Distinguish** — The chance of at least one infection counts each person once and can account for death as a competing event.

Also indexed under · Infection incidence density

Questions · [Two sources of blood-forming cells](ATLAS.md#graft-source)

Evidence · [bmt0201-episodes](EVIDENCE.md#bmt0201-episodes) · [bmt0201-density](EVIDENCE.md#bmt0201-density) · [graft-early-illness](EVIDENCE.md#graft-early-illness)

<a id="ev.registry-reported-infection-history"></a>
### Infection ever reported to a registry

*Clinical event · First dictionary* · `ev.registry-reported-infection-history`

A type of infection entered in a patient registry as having occurred at some time in the person's life, without a date or the treatment status at the time.

**Distinguish** — an incident episode with a date and a treatment status; Episode as unit of count

Also indexed under · Reported infection (registry)

Source wording · USIDNET-XLA: an infection type entered in the registry at any time \[P05-P1\]

Evidence · [xla-usid](EVIDENCE.md#xla-usid) · [xla-earlier](EVIDENCE.md#xla-earlier)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P16](INVENTORY.md#p05-p16)

<a id="ev.reported-history"></a>
### Infection history

*Clinical event · Atlas draft* · `ev.reported-history`

A clinical history of earlier infections reported or recorded in a cohort. The stated study defines the observation period.

**Distinguish** — Ascertainment can be retrospective and incomplete. The number with a history cannot give an incidence rate.

Clinical settings · [22q11.2 deletion and earlier illness](SETTINGS.md#deletion-22q)

Evidence · [mhc-pneumonia](EVIDENCE.md#mhc-pneumonia) · [lad-pneumonia](EVIDENCE.md#lad-pneumonia) · [mhc-initial](EVIDENCE.md#mhc-initial) · [mhc-survivors](EVIDENCE.md#mhc-survivors) · [cd40-history](EVIDENCE.md#cd40-history) · [xhigm-pneumocystis](EVIDENCE.md#xhigm-pneumocystis) · [c1q-history](EVIDENCE.md#c1q-history) · [cgd-sites](EVIDENCE.md#cgd-sites) · [siga-history](EVIDENCE.md#siga-history) · [siga-history-other](EVIDENCE.md#siga-history-other) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [apeced-cmc](EVIDENCE.md#apeced-cmc) · [good-history](EVIDENCE.md#good-history) · [cd19-history](EVIDENCE.md#cd19-history) · [lad2-course](EVIDENCE.md#lad2-course) · [lad2-lifetime](EVIDENCE.md#lad2-lifetime) · [c1q-prehistory](EVIDENCE.md#c1q-prehistory) · [deletion-history](EVIDENCE.md#deletion-history) · [deletion-repeated](EVIDENCE.md#deletion-repeated) · [was-infections](EVIDENCE.md#was-infections) · [was-italy](EVIDENCE.md#was-italy)

<a id="event.inpatient-code"></a>
### Infection recorded during a hospital admission

*Clinical event · Atlas draft* · `event.inpatient-code`

An infectious disease diagnosis listed in an inpatient record, either as the main diagnosis or as an additional diagnosis when allowed by the study.

**Distinguish** — An infection recorded in hospital need not have prompted the admission. Neither the place nor time of acquisition follows from the code alone.

Also indexed under · Inpatient infectious disease diagnosis · Inpatient infection code

Questions · [When the observation period begins](ATLAS.md#inflammation-intervals)

Evidence · [espresso-codes](EVIDENCE.md#espresso-codes)

<a id="ev.infection-adverse-event"></a>
### Infection reported as an adverse event

*Clinical event · First dictionary* · `ev.infection-adverse-event`

An infection recorded through the adverse-event reporting of a trial and coded with a standard dictionary, with no case definition applied by the study.

**Distinguish** — Organism-confirmed infection; an infection endpoint with a case definition

Broader concept · [Any infection](#ev.infection-any)

Questions · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd)

Evidence · [P02-P3](EVIDENCE.md#p02-p3) · [P03-P8](EVIDENCE.md#p03-p8) · [caps-followup](EVIDENCE.md#caps-followup) · [newdiabetes-infection](EVIDENCE.md#newdiabetes-infection) · [mast-events](EVIDENCE.md#mast-events) · [lilac-infections](EVIDENCE.md#lilac-infections) · [lilac-registry](EVIDENCE.md#lilac-registry) · [hae-respiratory](EVIDENCE.md#hae-respiratory) · [hae-rhinitis](EVIDENCE.md#hae-rhinitis) · [petite-eczema](EVIDENCE.md#petite-eczema) · [petite-impetigo](EVIDENCE.md#petite-impetigo) · [petite-nose](EVIDENCE.md#petite-nose) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [gemini-clostridial](EVIDENCE.md#gemini-clostridial) · [peds-terms](EVIDENCE.md#peds-terms) · [peli-events](EVIDENCE.md#peli-events) · [explore-terms](EVIDENCE.md#explore-terms) · [ad-pool-overall](EVIDENCE.md#ad-pool-overall) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight) · [leap-uri](EVIDENCE.md#leap-uri) · [leap-lri](EVIDENCE.md#leap-lri) · [leap-ge](EVIDENCE.md#leap-ge) · [palisade-uri](EVIDENCE.md#palisade-uri) · [palisade-ge](EVIDENCE.md#palisade-ge) · [gap-nose](EVIDENCE.md#gap-nose) · [gap-uri](EVIDENCE.md#gap-uri) · [tralo-skin](EVIDENCE.md#tralo-skin) · [tralo-eczema](EVIDENCE.md#tralo-eczema) · [tralo-urti](EVIDENCE.md#tralo-urti) · [stardust-respiratory](EVIDENCE.md#stardust-respiratory) · [ipi-urinary](EVIDENCE.md#ipi-urinary) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-unspecified](EVIDENCE.md#reach3-unspecified) · [reach3-viral](EVIDENCE.md#reach3-viral) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation) · [transform-all](EVIDENCE.md#transform-all) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [transform-fungal](EVIDENCE.md#transform-fungal) · [transform-viral](EVIDENCE.md#transform-viral) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [ana-infections](EVIDENCE.md#ana-infections) · [ambition-infection](EVIDENCE.md#ambition-infection) · [visara-sinus](EVIDENCE.md#visara-sinus)

Prior inventory · [P01-P3](INVENTORY.md#p01-p3), [P02-P3](INVENTORY.md#p02-p3), [P02-P4](INVENTORY.md#p02-p4), [P02-P7](INVENTORY.md#p02-p7), [P03-P1](INVENTORY.md#p03-p1), [P03-P8](INVENTORY.md#p03-p8), [P03-P11](INVENTORY.md#p03-p11), [P03-P14](INVENTORY.md#p03-p14), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="ev.infection-requiring-hospitalization"></a>
### Infection requiring hospital admission

*Clinical event · First dictionary* · `ev.infection-requiring-hospitalization`

An infection for which a person was admitted to hospital, identified from a discharge diagnosis code or a clinical report.

**Distinguish** — Serious or severe infection adverse event; Death from sepsis

Also indexed under · Serious infection · Serious infection (Victorian cohort) · Severe infection (SCNIR, cyclic neutropenia)

Source wording · SCNIR: "hospitalization for infection requiring antibiotics (e.g., febrile neutropenia, pneumonia, bacteremia, and peritonitis)" \[P01-P5\] \| Singh S 2022 OptumLabs cohort: infection requiring hospitalization, by principal discharge diagnosis code \[P02-P6\] \| VICTORIA-CLL-IGRT: "multi-day infection-related hospitalizations" with an infection code \[P05-P8\]

Broader concept · [Serious, severe or major infection](#ev.serious-or-severe-infection)

Questions · [Infancy and the next season](ATLAS.md#infant-seasons) · [Hospital records and infection](ATLAS.md#bowel-hospital) · [Who returns for follow-up?](ATLAS.md#post-illness-selection)

Evidence · [lupus-admission](EVIDENCE.md#lupus-admission) · [lupus-recurrence](EVIDENCE.md#lupus-recurrence) · [rsv-admissions](EVIDENCE.md#rsv-admissions) · [rsv-surveillance](EVIDENCE.md#rsv-surveillance) · [lupus-adjustment](EVIDENCE.md#lupus-adjustment) · [abatacept-admissions](EVIDENCE.md#abatacept-admissions) · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [infant-thymus-admission](EVIDENCE.md#infant-thymus-admission) · [home-dialysis](EVIDENCE.md#home-dialysis) · [asplenia-sepsis](EVIDENCE.md#asplenia-sepsis) · [asplenia-children](EVIDENCE.md#asplenia-children) · [cgd-serious](EVIDENCE.md#cgd-serious) · [cart-infections-late](EVIDENCE.md#cart-infections-late) · [prime-admit](EVIDENCE.md#prime-admit) · [checkpoint-admissions](EVIDENCE.md#checkpoint-admissions) · [rsv-older-hospital](EVIDENCE.md#rsv-older-hospital) · [rsv-very-severe](EVIDENCE.md#rsv-very-severe) · [clarity-admissions](EVIDENCE.md#clarity-admissions) · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [bowel-coded](EVIDENCE.md#bowel-coded) · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [zoe-admissions](EVIDENCE.md#zoe-admissions) · [zoe-course](EVIDENCE.md#zoe-course) · [cll-periods](EVIDENCE.md#cll-periods) · [fi-kt-admission](EVIDENCE.md#fi-kt-admission) · [ch-sot-burden](EVIDENCE.md#ch-sot-burden) · [graft-early-illness](EVIDENCE.md#graft-early-illness) · [swibreg-first](EVIDENCE.md#swibreg-first) · [swibreg-late](EVIDENCE.md#swibreg-late) · [snds-rsv](EVIDENCE.md#snds-rsv) · [snds-care](EVIDENCE.md#snds-care) · [snds-one-year](EVIDENCE.md#snds-one-year) · [snds-second](EVIDENCE.md#snds-second) · [snds-next-birth](EVIDENCE.md#snds-next-birth) · [thymic-support](EVIDENCE.md#thymic-support) · [lad-admissions](EVIDENCE.md#lad-admissions) · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit) · [pawar-serious](EVIDENCE.md#pawar-serious) · [pawar-bacterial](EVIDENCE.md#pawar-bacterial)

Prior inventory · [P01-P5](INVENTORY.md#p01-p5), [P02-P5](INVENTORY.md#p02-p5), [P02-P6](INVENTORY.md#p02-p6), [P02-P9](INVENTORY.md#p02-p9), [P04-P4](INVENTORY.md#p04-p4), [P04-P5](INVENTORY.md#p04-p5), [P05-P4](INVENTORY.md#p05-p4), [P05-P8](INVENTORY.md#p05-p8)

<a id="v2.admission"></a>
### Infection-related admission

*Study distinction · Second dictionary* · `v2.admission`

A hospitalization attributed to infection by the study criteria.

**Distinguish** — Positive tests alone, first affected person or severity among previously admitted patients.

Evidence · [fi-kt-admission](EVIDENCE.md#fi-kt-admission) · [ch-sot-burden](EVIDENCE.md#ch-sot-burden)

Prior inventory · [P06-P2](INVENTORY.md#p06-p2), [P06-P4](INVENTORY.md#p06-p4)

<a id="ev.infection-related-event"></a>
### Infection-related event

*Clinical event · First dictionary* · `ev.infection-related-event`

A composite clinical outcome that groups events attributed to infection under one count.

**Distinguish** — Organism-confirmed infection; Person with at least one event; clinical parameters that a drug label lists separately

Source wording · DALE1993-SCN-RCT: trial abstract term for the clinical outcome; components not defined at abstract level \[P01-P1\]

Evidence · [P01-P1](EVIDENCE.md#p01-p1) · [tac-composite](EVIDENCE.md#tac-composite)

Prior inventory · [P01-P1](INVENTORY.md#p01-p1), [P01-P3](INVENTORY.md#p01-p3)

<a id="da.infections-per-infusion"></a>
### Infections per infusion (morbidity score)

*Design or analysis term · First dictionary* · `da.infections-per-infusion`

A score formed by dividing the number of infections by the number of infusions given.

**Distinguish** — infections per patient; Events or episodes per person-time

Also indexed under · Morbidity score (Toronto trial)

Source wording · TORONTO-CVID-DOSE: "infection/infusion" \[P05-P12\]

Questions · [Episodes, people and observation time](ATLAS.md#replacement-endpoints)

Evidence · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion)

Prior inventory · [P05-P12](INVENTORY.md#p05-p12)

<a id="event.safety-record"></a>
### Infectious event in safety reporting

*Clinical event · Atlas draft* · `event.safety-record`

A report in a trial, registry or surveillance system that collects suspected adverse events related to infection.

**Distinguish** — Some systems collect selected serious events. A report cannot by itself establish causation or supply an exposed denominator.

Also indexed under · Infectious adverse event

Questions · [Inflammation and treatment changes in VEXAS](ATLAS.md#vexas-course)

Evidence · [caps-followup](EVIDENCE.md#caps-followup) · [gout-infection](EVIDENCE.md#gout-infection) · [fmf-infections](EVIDENCE.md#fmf-infections) · [mkd-infections](EVIDENCE.md#mkd-infections) · [traps-infections](EVIDENCE.md#traps-infections) · [c5-global](EVIDENCE.md#c5-global) · [vitiligo-nose](EVIDENCE.md#vitiligo-nose) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [vexas-uk-safety](EVIDENCE.md#vexas-uk-safety) · [vexas-japan-events](EVIDENCE.md#vexas-japan-events) · [caps-registry-serious](EVIDENCE.md#caps-registry-serious) · [fcas-registry-serious](EVIDENCE.md#fcas-registry-serious) · [vexas-tocilizumab](EVIDENCE.md#vexas-tocilizumab) · [vexas-anakinra](EVIDENCE.md#vexas-anakinra) · [vexas-azacitidine](EVIDENCE.md#vexas-azacitidine)

<a id="mol.inflammasome"></a>
### Inflammasome

*Molecule or complex · Atlas draft* · `mol.inflammasome`

An intracellular protein assembly involved in inflammatory signaling and the maturation of cytokines such as IL-1β.

**Distinguish** — Detection of a component or a change in an inflammatory protein alone does not demonstrate assembly.

Also indexed under · NLRP3 inflammasome

- Example · [GO:0061702](https://www.ebi.ac.uk/QuickGO/term/GO:0061702) · canonical inflammasome complex (2026-07-26, checked 2026-12-27) · The ontology reference is specific to the canonical complex.

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

Evidence · [urate-monocytes](EVIDENCE.md#urate-monocytes)

<a id="is.inflammatory-bowel-disease"></a>
### Inflammatory bowel disease

*Immune state · First dictionary* · `is.inflammatory-bowel-disease`

Chronic immune-mediated inflammation of the intestine, comprising ulcerative colitis and Crohn's disease.

**Distinguish** — the drugs used to treat it, which are perturbation terms; infectious colitis

Also indexed under · IBD

- Concept · [MONDO:0005265](https://purl.obolibrary.org/obo/MONDO_0005265) · inflammatory bowel disease (2026-12-01, checked 2026-12-27)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy) · [Chronic intestinal disease and tissue findings](SETTINGS.md#mucosal-history)

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout) · [When the observation period begins](ATLAS.md#inflammation-intervals)

Evidence · [gut-dendritic](EVIDENCE.md#gut-dendritic) · [clarity-serology](EVIDENCE.md#clarity-serology) · [clarity-cell](EVIDENCE.md#clarity-cell) · [clarity-both](EVIDENCE.md#clarity-both) · [clarity-test](EVIDENCE.md#clarity-test) · [clarity-admissions](EVIDENCE.md#clarity-admissions) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [swibreg-crp](EVIDENCE.md#swibreg-crp) · [swibreg-first](EVIDENCE.md#swibreg-first) · [swibreg-late](EVIDENCE.md#swibreg-late) · [espresso-periods](EVIDENCE.md#espresso-periods) · [espresso-codes](EVIDENCE.md#espresso-codes)

Prior inventory · [P02-P6](INVENTORY.md#p02-p6), [P02-C1](INVENTORY.md#p02-c1), [P02-P10](INVENTORY.md#p02-p10), [P02-P11](INVENTORY.md#p02-p11), [P02-C3](INVENTORY.md#p02-c3)

<a id="read.nasal-mediator"></a>
### Inflammatory protein in nasal fluid

*Host measurement · Atlas draft* · `read.nasal-mediator`

A concentration measured in fluid collected from the surface of the nose. The time and site of collection are part of the measurement.

**Distinguish** — Local concentration can depend on dilution and secretion. A change in plasma need not occur at the same time.

Also indexed under · Nasal lining fluid cytokine

Questions · [Local and circulating responses](ATLAS.md#airway-timing)

Evidence · [flu27-fluid](EVIDENCE.md#flu27-fluid)

<a id="drug.infliximab"></a>
### Infliximab

*Perturbation · Atlas draft* · `drug.infliximab`

A monoclonal antibody against tumor necrosis factor used in the treatment of inflammatory disorders.

**Distinguish** — An observed comparison with another biologic can also reflect treatment history, co-therapy and indication.

Also indexed under · IFX

Broader concept · [Anti-TNF therapy](#pt.anti-tnf-therapy)

- Ingredient · [RxNorm:191831](https://rxnav.nlm.nih.gov/REST/rxcui/191831/properties.json) · infliximab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.infliximab)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy)

Questions · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

Evidence · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [clarity-serology](EVIDENCE.md#clarity-serology) · [clarity-cell](EVIDENCE.md#clarity-cell) · [clarity-both](EVIDENCE.md#clarity-both) · [clarity-test](EVIDENCE.md#clarity-test) · [clarity-admissions](EVIDENCE.md#clarity-admissions) · [bowel-tested](EVIDENCE.md#bowel-tested)

<a id="event.influenza"></a>
### Influenza

*Clinical event · Atlas draft* · `event.influenza`

Influenza can be a specified stimulus, laboratory detection or an illness meeting a clinical and laboratory definition. Read the observation for its role.

**Distinguish** — A surveillance episode and symptomatic laboratory-confirmed illness use different populations.

Also indexed under · Flu · Influenza illness

Clinical settings · [Household and community influenza surveillance](SETTINGS.md#influenza-exposure)

Questions · [Early inflammatory signals](ATLAS.md#early-signals) · [From effector to memory state](ATLAS.md#effector-memory) · [Expansion and activation in later life](ATLAS.md#older-influenza) · [Antibodies and effector cells](ATLAS.md#antibody-effector) · [Influenza antibody in early life](ATLAS.md#placental-influenza) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion) · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv) · [Influenza schedules and illness](ATLAS.md#influenza-comparators) · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [Cellular memory and symptoms](ATLAS.md#influenza-recall) · [Who returns for follow-up?](ATLAS.md#post-illness-selection)

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [P06-P1](EVIDENCE.md#p06-p1) · [P06-P3](EVIDENCE.md#p06-p3) · [hiv-flu](EVIDENCE.md#hiv-flu) · [adcc-older](EVIDENCE.md#adcc-older) · [adcc-age](EVIDENCE.md#adcc-age) · [adcc-household-test](EVIDENCE.md#adcc-household-test) · [adcc-household-symptoms](EVIDENCE.md#adcc-household-symptoms) · [adcc-children](EVIDENCE.md#adcc-children) · [mali-titer](EVIDENCE.md#mali-titer) · [mali-flu](EVIDENCE.md#mali-flu) · [mali-syndrome](EVIDENCE.md#mali-syndrome) · [nepal-cord](EVIDENCE.md#nepal-cord) · [nepal-flu](EVIDENCE.md#nepal-flu) · [sa-titers](EVIDENCE.md#sa-titers) · [sa-infant](EVIDENCE.md#sa-infant) · [sa-mothers-hiv](EVIDENCE.md#sa-mothers-hiv) · [pooled-flu-pair](EVIDENCE.md#pooled-flu-pair) · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity) · [dhaka-infant](EVIDENCE.md#dhaka-infant) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity) · [sa-fc-disease](EVIDENCE.md#sa-fc-disease) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [flu-watch-t](EVIDENCE.md#flu-watch-t) · [flu-watch-serology](EVIDENCE.md#flu-watch-serology) · [flu-watch-illness](EVIDENCE.md#flu-watch-illness) · [flu-age-serum](EVIDENCE.md#flu-age-serum) · [flu-age-illness](EVIDENCE.md#flu-age-illness) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [influenza-surface](EVIDENCE.md#influenza-surface) · [influenza-illness-time](EVIDENCE.md#influenza-illness-time) · [mf-cases](EVIDENCE.md#mf-cases) · [mf-young](EVIDENCE.md#mf-young) · [mf-relative](EVIDENCE.md#mf-relative) · [pandemic-cells](EVIDENCE.md#pandemic-cells) · [pandemic-illness](EVIDENCE.md#pandemic-illness) · [granzyme-later](EVIDENCE.md#granzyme-later) · [four-season-illness](EVIDENCE.md#four-season-illness) · [four-season-cases](EVIDENCE.md#four-season-cases) · [four-season-granzyme](EVIDENCE.md#four-season-granzyme) · [flu27-groups](EVIDENCE.md#flu27-groups) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers) · [flu27-later](EVIDENCE.md#flu27-later) · [fi-kt-admission](EVIDENCE.md#fi-kt-admission) · [fi-kt-mortality](EVIDENCE.md#fi-kt-mortality) · [canada-influenza](EVIDENCE.md#canada-influenza) · [uptake-illness](EVIDENCE.md#uptake-illness) · [clinic-influenza](EVIDENCE.md#clinic-influenza) · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-symptoms](EVIDENCE.md#sot-flu-symptoms) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness) · [srl-flu-season](EVIDENCE.md#srl-flu-season)

<a id="fn.engulf"></a>
### Ingest material into a cell

*Function · Atlas draft* · `fn.engulf`

Enclose particles or dying cells within a phagocyte.

**Distinguish** — A test should distinguish material attached to the surface from internalized material. Its later fate is a separate question.

Also indexed under · phagocytosis

Broader concept · [F07](ATLAS.md#f07)

- Concept · [GO:0006909](https://www.ebi.ac.uk/QuickGO/term/GO:0006909) · phagocytosis (2026-07-26, checked 2026-12-27)

Questions · [Coating and engulfment](ATLAS.md#coat-and-ingest) · [Patient cells and donor cells](ATLAS.md#cirrhosis-uptake)

Evidence · [dying-uptake](EVIDENCE.md#dying-uptake) · [complement-uptake](EVIDENCE.md#complement-uptake) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity) · [sa-fc-disease](EVIDENCE.md#sa-fc-disease) · [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) · [liver-uptake-course](EVIDENCE.md#liver-uptake-course) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay)

<a id="state.c1q"></a>
### Inherited C1q deficiency

*Immune state · Atlas draft* · `state.c1q`

An inborn complement disorder described in studies of inflammatory disease and infection histories.

**Distinguish** — Transient consumption of C1q during illness is a separate context.

Also indexed under · C1q deficiency

- Concept · [MONDO:0013343](https://purl.obolibrary.org/obo/MONDO_0013343) · C1Q deficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Complement deficiencies](CONDITIONS.md#dx-state.c1q)

Clinical settings · [Inherited C1q deficiency](SETTINGS.md#c1q)

Questions · [Complement recovery after transplantation](ATLAS.md#c1q-function)

Evidence · [c1q-history](EVIDENCE.md#c1q-history) · [c1q-classical](EVIDENCE.md#c1q-classical) · [c1q-recovery](EVIDENCE.md#c1q-recovery) · [c1q-early](EVIDENCE.md#c1q-early) · [c1q-prehistory](EVIDENCE.md#c1q-prehistory)

<a id="fn.neutralize"></a>
### Inhibit activity through antibody binding

*Function · Atlas draft* · `fn.neutralize`

Reduce a specified biological activity of the target in a functional test.

**Distinguish** — An assay response need not predict clinical benefit at every body site or time.

Broader concept · [F09](ATLAS.md#f09)

- Concept · [GO:0097282](https://www.ebi.ac.uk/QuickGO/term/GO:0097282) · immunoglobulin-mediated neutralization (2026-07-26, checked 2026-12-27)

Questions · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response) · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Infancy and the next season](ATLAS.md#infant-seasons) · [Antibody in human milk](ATLAS.md#milk-antibodies)

Evidence · [matisse-maternal](EVIDENCE.md#matisse-maternal) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity)

<a id="fn.prime"></a>
### Initiate an antigen-specific lymphocyte response

*Function · Atlas draft* · `fn.prime`

Make sampled antigen available to lymphocytes in a setting that supports recognition and subsequent activation.

**Distinguish** — A later serum antibody response also depends on many downstream processes. It does not isolate uptake, display or costimulation.

Broader concept · [F05](ATLAS.md#f05)

- Related process · [GO:0042110](https://www.ebi.ac.uk/QuickGO/term/GO:0042110) · T cell activation (2026-07-26, checked 2026-12-27) · The atlas focuses on the initial response of a lymphocyte to a particular antigen.

Questions · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines) · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation)

<a id="fn.trigger-inflammation"></a>
### Initiate an inflammatory response

*Function · Atlas draft* · `fn.trigger-inflammation`

Translate a change in the tissue environment into recruitment, mediator release or an inflammatory symptom.

**Distinguish** — Detecting a downstream cytokine or controlling symptoms need not identify the initiating sensor.

Broader concept · [F03](ATLAS.md#f03)

- Related process · [GO:0006954](https://www.ebi.ac.uk/QuickGO/term/GO:0006954) · inflammatory response (2026-07-26, checked 2026-12-27) · The atlas isolates the initiation of the response from its subsequent course.

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing) · [Inherited inflammatory flares](ATLAS.md#periodic-fevers) · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

Evidence · [mast-inducible](EVIDENCE.md#mast-inducible) · [mast-spontaneous](EVIDENCE.md#mast-spontaneous) · [mast-events](EVIDENCE.md#mast-events) · [mast-phase2](EVIDENCE.md#mast-phase2)

<a id="cell.ilc"></a>
### Innate lymphoid cell

*Cell or cell state · Atlas draft* · `cell.ilc`

A member of a group of lymphocytes that includes natural killer cells and several other cell populations with distinct functions in tissues.

**Distinguish** — The populations included depend on the study definition. A result for one group need not hold for another.

Also indexed under · ILC

- Concept · [CL:0001065](https://purl.obolibrary.org/obo/CL_0001065) · innate lymphoid cell (2026-12-22, checked 2026-12-27)

Evidence · [decidua-pairs](EVIDENCE.md#decidua-pairs)

<a id="v2.inpatient"></a>
### Inpatient outcome

*Study distinction · Second dictionary* · `v2.inpatient`

A result conditional on already having the infection and being admitted.

**Distinguish** — Population incidence or the risk of first admission.

Evidence · [P06-P3](EVIDENCE.md#p06-p3)

Prior inventory · [P06-P3](INVENTORY.md#p06-p3)

<a id="mol.integrin"></a>
### Integrin

*Molecule or complex · Atlas draft* · `mol.integrin`

A cell-surface receptor assembled from two subunits that can participate in adhesion and communication with surrounding tissue.

**Distinguish** — Subunit expression, occupation by a drug and migration through a blood vessel require different measurements.

Also indexed under · α4β7 · CD18 · ITGB2

- Concept · [GO:0008305](https://www.ebi.ac.uk/QuickGO/term/GO:0008305) · integrin complex (2026-07-26, checked 2026-12-27)

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking)

Evidence · [lad-india-skin](EVIDENCE.md#lad-india-skin) · [lad-india-chest](EVIDENCE.md#lad-india-chest) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [gut-dendritic](EVIDENCE.md#gut-dendritic) · [adhesion-directed](EVIDENCE.md#adhesion-directed) · [lad-cd18](EVIDENCE.md#lad-cd18) · [lad-cd11a](EVIDENCE.md#lad-cd11a)

<a id="mol.cd11a"></a>
### Integrin alpha-L

*Molecule or complex · Atlas draft* · `mol.cd11a`

The alpha subunit of the leukocyte adhesion receptor LFA-1. It pairs with CD18 on the cell surface.

**Distinguish** — CD11a and CD18 measurements concern parts of the same receptor and can be correlated in the same people.

Also indexed under · CD11a · ITGAL · LFA-1 alpha

- Encoding gene · [HGNC:6148](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6148) · ITGAL (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P20701
- Human protein · [UniProtKB:P20701](https://www.uniprot.org/uniprotkb/P20701/entry) · Integrin alpha-L (Reviewed human record, checked 2026-12-27) · paired with HGNC:6148

Questions · [Adhesion markers after treatment](ATLAS.md#adhesion-restoration)

Evidence · [lad-cd11a](EVIDENCE.md#lad-cd11a)

<a id="mol.cd18"></a>
### Integrin beta-2

*Molecule or complex · Atlas draft* · `mol.cd18`

A subunit shared by adhesion receptors on leukocytes. It pairs with CD11a to form LFA-1.

**Distinguish** — The amount detected on a circulating cell is distinct from functional binding or entry into tissue.

Also indexed under · CD18 · ITGB2 · β2 integrin subunit

- Encoding gene · [HGNC:6155](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6155) · ITGB2 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P05107
- Human protein · [UniProtKB:P05107](https://www.uniprot.org/uniprotkb/P05107/entry) · Integrin beta-2 (Reviewed human record, checked 2026-12-27) · paired with HGNC:6155

Questions · [Adhesion markers after treatment](ATLAS.md#adhesion-restoration)

Evidence · [lad-cd18](EVIDENCE.md#lad-cd18)

<a id="da.inter-individual-variability"></a>
### Inter-individual variability

*Design or analysis term · First dictionary* · `da.inter-individual-variability`

Variation in a measured response between people, as distinct from variation between cells, between repeat samples of one person, or from the assay.

**Distinguish** — variation between cells; variation due to cell-type composition; variation within a person over time; assay variation

Source wording · KANG2018-SLE-PBMC-IFNB: variation in expression between people, judged against synthetic replicates of the same person \[H1-O4\] \| HFGP-200FG: spread of supernatant concentration across people in one sampling year, tested as unequal variance against unstimulated culture \[H2-O2\]

Questions · [Variation across people](ATLAS.md#response-spread)

Evidence · [ifnb-variation](EVIDENCE.md#ifnb-variation) · [hfgp-spread](EVIDENCE.md#hfgp-spread)

Prior inventory · [H1-O4](INVENTORY.md#h1-o4), [H2-O2](INVENTORY.md#h2-o2)

<a id="mol.ifna"></a>
### Interferon alpha

*Molecule or complex · Atlas draft* · `mol.ifna`

A family of type I interferons. Several assays measure the concentration of these proteins or a downstream pattern of response in other cells.

**Distinguish** — An interferon-responsive transcript pattern can have more than one cellular source and can reflect other interferons.

Also indexed under · IFN-α · IFN alpha · IFNα

- Example gene · [HGNC:5417](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5417) · IFNA1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P0DY56 · Encodes the linked example P0DY56.
- Example gene · [HGNC:5423](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5423) · IFNA2 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01563 · Encodes the linked example P01563.
- Example protein · [UniProtKB:P01563](https://www.uniprot.org/uniprotkb/P01563/entry) · Interferon alpha-2 (Reviewed human record, checked 2026-12-27) · paired with HGNC:5423 · One example among several interferon alpha proteins. Group assays may combine subtypes.
- Example protein · [UniProtKB:P0DY56](https://www.uniprot.org/uniprotkb/P0DY56/entry) · Interferon alpha-1 (Reviewed human record, checked 2026-12-27) · paired with HGNC:5417 · One example among several interferon alpha proteins. Group assays may combine subtypes.

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation)

<a id="mol.ifnb"></a>
### Interferon beta

*Molecule or complex · Atlas draft* · `mol.ifnb`

A type I interferon encoded by IFNB1. The atlas distinguishes a study supplying this protein from a study measuring a response in a recipient cell.

**Distinguish** — An expression response can involve many cell types. It does not identify the amount or source of interferon produced within a person.

Also indexed under · IFN-β · IFN beta · IFNβ · IFNB1

- Encoding gene · [HGNC:5434](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5434) · IFNB1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01574
- Human protein · [UniProtKB:P01574](https://www.uniprot.org/uniprotkb/P01574/entry) · Interferon beta (Reviewed human record, checked 2026-12-27) · paired with HGNC:5434

Evidence · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

<a id="pt.interferon-gamma-blockade"></a>
### Interferon gamma blockade

*Perturbation · First dictionary* · `pt.interferon-gamma-blockade`

A drug that neutralizes interferon gamma.

**Distinguish** — Anti-TNF therapy

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-pt.interferon-gamma-blockade)

Clinical settings · [Familial and primary hemophagocytic syndromes](SETTINGS.md#cytotoxic-disorders)

Questions · [Measures of response in primary HLH](ATLAS.md#hlh-activation)

Evidence · [ema-previous](EVIDENCE.md#ema-previous) · [ema-all](EVIDENCE.md#ema-all) · [ema-safety](EVIDENCE.md#ema-safety) · [ema-marker](EVIDENCE.md#ema-marker) · [real-hlh-ferritin](EVIDENCE.md#real-hlh-ferritin) · [real-hlh-chemokine](EVIDENCE.md#real-hlh-chemokine)

Prior inventory · [C3-O4](INVENTORY.md#c3-o4)

<a id="hm.ifn-gamma-elispot"></a>
### Interferon gamma ELISPOT count

*Host measurement · First dictionary* · `hm.ifn-gamma-elispot`

The number of blood mononuclear cells that secrete interferon gamma when stimulated with an antigen in culture, counted as spots per set number of cells.

**Distinguish** — Antigen-specific CD4 T-cell frequency; Lymphocyte proliferation stimulation index

Source wording · V212-001: VZV-specific interferon-γ ELISPOT on blood mononuclear cells, spot-forming cells per 10^6 cells \[P04-H5\]

Broader concept · [Antigen-specific T-cell response ex vivo](#hm.antigen-specific-t-cell-response)

Questions · [Vaccine effect and immune markers](ATLAS.md#zoster-comparisons) · [Recovery after illness](ATLAS.md#clinical-recovery)

Evidence · [sps-recall](EVIDENCE.md#sps-recall) · [flu-watch-t](EVIDENCE.md#flu-watch-t) · [renal-recall](EVIDENCE.md#renal-recall) · [v212-spots](EVIDENCE.md#v212-spots) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [pad-cellular](EVIDENCE.md#pad-cellular)

Prior inventory · [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H8](INVENTORY.md#p04-h8), [P05-H2](INVENTORY.md#p05-h2), [P05-H7](INVENTORY.md#p05-h7)

<a id="read.ifng-spot"></a>
### Interferon gamma spots in a cellular assay

*Host measurement · Atlas draft* · `read.ifng-spot`

A count of cells releasing interferon gamma under the conditions of a specified cellular comparison.

**Distinguish** — An experiment using selected T cells and a count normalized to blood mononuclear cells have different reference populations. Neither is an antibody-secreting cell count.

Also indexed under · IFN-γ ELISpot

Questions · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [cross-skin](EVIDENCE.md#cross-skin) · [cmv-action](EVIDENCE.md#cmv-action) · [renal-recall](EVIDENCE.md#renal-recall) · [clarity-cell](EVIDENCE.md#clarity-cell) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells)

<a id="drug.ifng"></a>
### Interferon gamma therapy

*Perturbation · Atlas draft* · `drug.ifng`

Administration of interferon gamma as a treatment in human studies.

**Distinguish** — Measuring endogenous interferon gamma release is a different use of this protein.

Also indexed under · IFN gamma therapy

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.ifng)

Clinical settings · [Chronic granulomatous disease](SETTINGS.md#phagocytes)

Evidence · [cgd-function](EVIDENCE.md#cgd-function) · [cgd-serious](EVIDENCE.md#cgd-serious) · [cgd-repeats](EVIDENCE.md#cgd-repeats)

<a id="read.igra"></a>
### Interferon-gamma release assay

*Host measurement · Atlas draft* · `read.igra`

A blood test measuring a cellular response to selected tuberculosis antigens. An indeterminate result can reflect a problem with the control response.

**Distinguish** — The test alone does not distinguish active disease from infection without disease. Indeterminate and negative results have different meanings.

Also indexed under · IGRA · QuantiFERON

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

Evidence · [tb-controls](EVIDENCE.md#tb-controls) · [tb-screens](EVIDENCE.md#tb-screens) · [tb-pair](EVIDENCE.md#tb-pair) · [tb-incident](EVIDENCE.md#tb-incident)

<a id="mol.ifng"></a>
### Interferon-γ

*Molecule or complex · Atlas draft* · `mol.ifng`

A cytokine produced by several lymphocyte populations. Release after stimulation is used in some cell response assays.

**Distinguish** — A cytokine release test cannot establish that target cells were killed.

Also indexed under · IFN-γ · IFNG · Interferon gamma

- Encoding gene · [HGNC:5438](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5438) · IFNG (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01579
- Human protein · [UniProtKB:P01579](https://www.uniprot.org/uniprotkb/P01579/entry) · Interferon gamma (Reviewed human record, checked 2026-12-27) · paired with HGNC:5438

Questions · [From effector to memory state](ATLAS.md#effector-memory) · [Natural killer cell recovery](ATLAS.md#nk-recovery)

Evidence · [nk-release](EVIDENCE.md#nk-release) · [nk-cytokine](EVIDENCE.md#nk-cytokine) · [cmv-reactivity](EVIDENCE.md#cmv-reactivity) · [cvid-tcells](EVIDENCE.md#cvid-tcells) · [cross-skin](EVIDENCE.md#cross-skin) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [tb-controls](EVIDENCE.md#tb-controls) · [tb-screens](EVIDENCE.md#tb-screens) · [cmv-action](EVIDENCE.md#cmv-action) · [renal-recall](EVIDENCE.md#renal-recall) · [pandemic-cells](EVIDENCE.md#pandemic-cells) · [pandemic-illness](EVIDENCE.md#pandemic-illness) · [neonatal-plasma](EVIDENCE.md#neonatal-plasma) · [ureca-transcript](EVIDENCE.md#ureca-transcript) · [ureca-colds](EVIDENCE.md#ureca-colds) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity) · [icu-secretion-division](EVIDENCE.md#icu-secretion-division) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [thymic-cellular](EVIDENCE.md#thymic-cellular) · [ema-marker](EVIDENCE.md#ema-marker) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells)

<a id="mol.il1"></a>
### Interleukin-1

*Molecule or complex · Atlas draft* · `mol.il1`

A family name used for related inflammatory signals. Some reports describe IL-1 without distinguishing the particular form measured.

**Distinguish** — An unspecified IL-1 result should retain its original level of specificity.

Also indexed under · IL-1 · Interleukin 1

- Example gene · [HGNC:5991](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5991) · IL1A (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01583 · Encodes the linked example P01583.
- Example gene · [HGNC:5992](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5992) · IL1B (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01584 · Encodes the linked example P01584.
- Example protein · [UniProtKB:P01583](https://www.uniprot.org/uniprotkb/P01583/entry) · Interleukin-1 alpha (Reviewed human record, checked 2026-12-27) · paired with HGNC:5991 · One member of the family. Nonspecific wording in a report cannot be resolved to this form.
- Example protein · [UniProtKB:P01584](https://www.uniprot.org/uniprotkb/P01584/entry) · Interleukin-1 beta (Reviewed human record, checked 2026-12-27) · paired with HGNC:5992 · One member of the family. Nonspecific wording in a report cannot be resolved to this form.

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing)

Evidence · [cold-sites](EVIDENCE.md#cold-sites)

<a id="mol.il10"></a>
### Interleukin-10

*Molecule or complex · Atlas draft* · `mol.il10`

A cytokine involved in limiting inflammatory responses and regulating cellular activity.

**Distinguish** — The amount released after stimulation does not indicate how much suppression occurred in an organ.

Also indexed under · IL-10 · IL10

- Encoding gene · [HGNC:5962](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5962) · IL10 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P22301
- Human protein · [UniProtKB:P22301](https://www.uniprot.org/uniprotkb/P22301/entry) · Interleukin-10 (Reviewed human record, checked 2026-12-27) · paired with HGNC:5962

Questions · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [activate-immune](EVIDENCE.md#activate-immune) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [neonatal-stimulus](EVIDENCE.md#neonatal-stimulus) · [neonatal-rsv](EVIDENCE.md#neonatal-rsv) · [oulu-signals](EVIDENCE.md#oulu-signals) · [oulu-local-course](EVIDENCE.md#oulu-local-course) · [mott-serum](EVIDENCE.md#mott-serum) · [cardiac-reversing](EVIDENCE.md#cardiac-reversing) · [periop-paired](EVIDENCE.md#periop-paired)

<a id="mol.il17"></a>
### Interleukin-17A

*Molecule or complex · Atlas draft* · `mol.il17`

A cytokine produced by several lymphocyte populations and involved in communication with barrier tissues.

**Distinguish** — A count of responding cells, a concentration of secreted protein and the effect of receptor signaling describe different levels.

Also indexed under · IL-17A · IL17A · IL-17

- Encoding gene · [HGNC:5981](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5981) · IL17A (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q16552
- Human protein · [UniProtKB:Q16552](https://www.uniprot.org/uniprotkb/Q16552/entry) · Interleukin-17A (Reviewed human record, checked 2026-12-27) · paired with HGNC:5981

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

Evidence · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [psoriasis-clear](EVIDENCE.md#psoriasis-clear) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort)

<a id="mol.il1b"></a>
### Interleukin-1β

*Molecule or complex · Atlas draft* · `mol.il1b`

A particular interleukin-1 family cytokine. It can be measured as secreted protein, in cells or through the corresponding transcript.

**Distinguish** — Transcription, protein processing and extracellular release need separate measurements.

Also indexed under · IL-1β · IL-1 beta · IL1B · Interleukin-1 beta

- Encoding gene · [HGNC:5992](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:5992) · IL1B (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01584
- Human protein · [UniProtKB:P01584](https://www.uniprot.org/uniprotkb/P01584/entry) · Interleukin-1 beta (Reviewed human record, checked 2026-12-27) · paired with HGNC:5992

Questions · [Sensing a change in temperature](ATLAS.md#cold-sensing) · [Urate and sterile inflammation](ATLAS.md#urate-form) · [Inherited inflammatory flares](ATLAS.md#periodic-fevers) · [Early inflammatory signals](ATLAS.md#early-signals) · [Changing innate responsiveness](ATLAS.md#trained-responses)

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [cold-secretion](EVIDENCE.md#cold-secretion) · [icu-output](EVIDENCE.md#icu-output) · [urate-protein](EVIDENCE.md#urate-protein) · [urate-history](EVIDENCE.md#urate-history) · [urate-monocytes](EVIDENCE.md#urate-monocytes) · [gout-recurrence](EVIDENCE.md#gout-recurrence) · [gout-infection](EVIDENCE.md#gout-infection) · [fmf-control](EVIDENCE.md#fmf-control) · [fmf-infections](EVIDENCE.md#fmf-infections) · [mkd-control](EVIDENCE.md#mkd-control) · [mkd-infections](EVIDENCE.md#mkd-infections) · [traps-control](EVIDENCE.md#traps-control) · [traps-infections](EVIDENCE.md#traps-infections) · [fmf-extension](EVIDENCE.md#fmf-extension) · [fmf-extension-infection](EVIDENCE.md#fmf-extension-infection) · [activate-immune](EVIDENCE.md#activate-immune) · [flu27-later](EVIDENCE.md#flu27-later)

<a id="mol.il2"></a>
### Interleukin-2

*Molecule or complex · Atlas draft* · `mol.il2`

A cytokine involved in lymphocyte proliferation and regulation. It can be measured as a response or administered as a treatment.

**Distinguish** — A blood concentration need not reflect the amount available at the site of cell contact.

Also indexed under · IL-2 · IL2

- Encoding gene · [HGNC:6001](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6001) · IL2 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P60568
- Human protein · [UniProtKB:P60568](https://www.uniprot.org/uniprotkb/P60568/entry) · Interleukin-2 (Reviewed human record, checked 2026-12-27) · paired with HGNC:6001

Questions · [From effector to memory state](ATLAS.md#effector-memory)

Evidence · [gluten-il2](EVIDENCE.md#gluten-il2) · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [pandemic-cells](EVIDENCE.md#pandemic-cells) · [pandemic-illness](EVIDENCE.md#pandemic-illness) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells)

<a id="drug.il2"></a>
### Interleukin-2 as a treatment

*Perturbation · Atlas draft* · `drug.il2`

An externally supplied cytokine studied here for its effect on circulating lymphocytes in adults taking antiretroviral therapy.

**Distinguish** — A pharmacologic increase in circulating CD4 cells is different from the association between natural count recovery and prognosis.

Also indexed under · IL-2 · Interleukin 2

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.il2)

Clinical settings · [HIV treatment and cell recovery](SETTINGS.md#hiv-count)

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [silcaat-cd4](EVIDENCE.md#silcaat-cd4) · [silcaat-events](EVIDENCE.md#silcaat-events) · [silcaat-illness](EVIDENCE.md#silcaat-illness) · [esprit-cd4](EVIDENCE.md#esprit-cd4) · [esprit-events](EVIDENCE.md#esprit-events) · [esprit-illness](EVIDENCE.md#esprit-illness) · [il2-proliferation](EVIDENCE.md#il2-proliferation) · [il2-selected](EVIDENCE.md#il2-selected) · [il2-marker](EVIDENCE.md#il2-marker) · [il2-functional](EVIDENCE.md#il2-functional)

<a id="mol.il21"></a>
### Interleukin-21

*Molecule or complex · Atlas draft* · `mol.il21`

A cytokine produced by several populations including follicular helper T cells.

**Distinguish** — Expression of its RNA in a cluster does not measure secretion or B-cell response.

Also indexed under · IL-21 · IL21

- Encoding gene · [HGNC:6005](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6005) · IL21 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q9HBE4
- Human protein · [UniProtKB:Q9HBE4](https://www.uniprot.org/uniprotkb/Q9HBE4/entry) · Interleukin-21 (Reviewed human record, checked 2026-12-27) · paired with HGNC:6005

Evidence · [tonsil-border](EVIDENCE.md#tonsil-border)

<a id="mol.il22"></a>
### Interleukin-22

*Molecule or complex · Atlas draft* · `mol.il22`

A cytokine produced by several lymphocyte populations that can act on epithelial tissues.

**Distinguish** — Circulating antibody binding to IL-22, inhibition in a functional test and the response of an intact epithelium are different observations.

Also indexed under · IL-22 · IL22

- Encoding gene · [HGNC:14900](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:14900) · IL22 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q9GZX6
- Human protein · [UniProtKB:Q9GZX6](https://www.uniprot.org/uniprotkb/Q9GZX6/entry) · Interleukin-22 (Reviewed human record, checked 2026-12-27) · paired with HGNC:14900

Evidence · [apeced-activity](EVIDENCE.md#apeced-activity) · [apeced-exceptions](EVIDENCE.md#apeced-exceptions)

<a id="mol.il6"></a>
### Interleukin-6

*Molecule or complex · Atlas draft* · `mol.il6`

A cytokine measured in blood or tissue during a range of inflammatory responses.

**Distinguish** — A systemic concentration does not identify the stimulus or the tissue of origin.

Also indexed under · IL-6 · IL6

- Encoding gene · [HGNC:6018](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:6018) · IL6 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P05231
- Human protein · [UniProtKB:P05231](https://www.uniprot.org/uniprotkb/P05231/entry) · Interleukin-6 (Reviewed human record, checked 2026-12-27) · paired with HGNC:6018

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

Evidence · [costop-inflammation](EVIDENCE.md#costop-inflammation) · [icu-output](EVIDENCE.md#icu-output) · [resection-il6](EVIDENCE.md#resection-il6) · [adjuvant-signal](EVIDENCE.md#adjuvant-signal) · [activate-immune](EVIDENCE.md#activate-immune) · [bcg-responses](EVIDENCE.md#bcg-responses) · [phosp-proteins](EVIDENCE.md#phosp-proteins) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [neonatal-plasma](EVIDENCE.md#neonatal-plasma) · [skin-late-proteins](EVIDENCE.md#skin-late-proteins) · [oulu-signals](EVIDENCE.md#oulu-signals) · [periop-illness](EVIDENCE.md#periop-illness) · [icu-combined-course](EVIDENCE.md#icu-combined-course)

<a id="site.crypt"></a>
### Intestinal crypt

*Tissue or compartment · Atlas draft* · `site.crypt`

An inward fold of the intestinal epithelium containing progenitor cells and specialized descendants.

**Distinguish** — A crypt and the luminal surface sample different parts of an epithelial structure.

- Concept · [UBERON:0001983](https://purl.obolibrary.org/obo/UBERON_0001983) · crypt of Lieberkuhn (2026-11-05, checked 2026-12-27)

Evidence · [bowel-epithelium](EVIDENCE.md#bowel-epithelium)

<a id="mol.fabp2"></a>
### Intestinal fatty acid-binding protein

*Molecule or complex · Atlas draft* · `mol.fabp2`

A protein in intestinal epithelial cells, also called I-FABP. Some studies measure its concentration in blood as an indicator of cell damage.

**Distinguish** — A blood concentration is distinct from direct measurement of movement through the intestinal lining or detection of microbial material in blood.

Also indexed under · IFABP · I-FABP · FABP2

- Encoding gene · [HGNC:3556](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:3556) · FABP2 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P12104
- Human protein · [UniProtKB:P12104](https://www.uniprot.org/uniprotkb/P12104/entry) · Fatty acid-binding protein, intestinal (Reviewed human record, checked 2026-12-27) · paired with HGNC:3556

Questions · [Inflammation during preventive care](ATLAS.md#inflammation-followup)

Evidence · [costop-fabp](EVIDENCE.md#costop-fabp)

<a id="site.intestine"></a>
### Intestinal mucosa

*Tissue or compartment · Atlas draft* · `site.intestine`

The lining of the intestine together with its local cellular environment, sampled for example by biopsy.

**Distinguish** — Duodenum, colon, luminal contents and circulating markers have distinct meanings.

Also indexed under · Gut mucosa · Bowel · Intestinal biopsy

- Concept · [UBERON:0001242](https://purl.obolibrary.org/obo/UBERON_0001242) · intestinal mucosa (2026-11-05, checked 2026-12-27)

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking) · [Antigen display and recognition](ATLAS.md#antigen-display) · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines) · [Intestinal inflammation](ATLAS.md#gut-regulation) · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy) · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis) · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P02-P1](EVIDENCE.md#p02-p1) · [P02-P3](EVIDENCE.md#p02-p3) · [P02-P12](EVIDENCE.md#p02-p12) · [gut-activation](EVIDENCE.md#gut-activation) · [gut-display](EVIDENCE.md#gut-display) · [gut-machinery](EVIDENCE.md#gut-machinery) · [uc-detection](EVIDENCE.md#uc-detection) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [gut-dendritic](EVIDENCE.md#gut-dendritic) · [gluten-villus](EVIDENCE.md#gluten-villus) · [celiac-register](EVIDENCE.md#celiac-register) · [celiac-healing](EVIDENCE.md#celiac-healing) · [ipex-enteropathy](EVIDENCE.md#ipex-enteropathy) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [colitis-care](EVIDENCE.md#colitis-care) · [checkpoint-cdi](EVIDENCE.md#checkpoint-cdi) · [checkpoint-overlap](EVIDENCE.md#checkpoint-overlap) · [checkpoint-recurrence](EVIDENCE.md#checkpoint-recurrence) · [wash-early](EVIDENCE.md#wash-early) · [wash-late](EVIDENCE.md#wash-late) · [wash-symptoms](EVIDENCE.md#wash-symptoms) · [wash-growth](EVIDENCE.md#wash-growth) · [maled-length](EVIDENCE.md#maled-length) · [maled-height](EVIDENCE.md#maled-height) · [zinc-probes](EVIDENCE.md#zinc-probes) · [bowel-epithelium](EVIDENCE.md#bowel-epithelium) · [bowel-immune](EVIDENCE.md#bowel-immune) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [childhood-memory](EVIDENCE.md#childhood-memory) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [bowel-weighting](EVIDENCE.md#bowel-weighting) · [bowel-coded](EVIDENCE.md#bowel-coded) · [espresso-periods](EVIDENCE.md#espresso-periods) · [espresso-codes](EVIDENCE.md#espresso-codes) · [uniti-biopsy](EVIDENCE.md#uniti-biopsy) · [seavue-scope](EVIDENCE.md#seavue-scope) · [stardust-response](EVIDENCE.md#stardust-response) · [stardust-ulcers](EVIDENCE.md#stardust-ulcers)

<a id="ev.invasive-fungal-disease"></a>
### Invasive fungal disease

*Clinical event · First dictionary* · `ev.invasive-fungal-disease`

Disease in which a fungus invades deep tissue or blood. Also written invasive fungal infection; consensus definitions grade the certainty of diagnosis as proven, probable or possible.

**Distinguish** — Colonization or carriage; superficial fungal infection

Also indexed under · IFI; IFD

Source wording · PARK2016: "IFIs" in the trial abstract \[C1-O1\] \| EORTC-MSG-CONSENSUS: "invasive fungal disease" in the 2008 and 2020 papers; "IFIs" in the 2002 paper \[C1-O1, C1-O3, C1-O4\]

Questions · [Infection during marrow recovery](ATLAS.md#post-graft-infection)

Evidence · [hlh-fatal](EVIDENCE.md#hlh-fatal) · [park-ifd](EVIDENCE.md#park-ifd) · [wan-fungal](EVIDENCE.md#wan-fungal) · [wan-mortality](EVIDENCE.md#wan-mortality)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [C1-O3](INVENTORY.md#c1-o3), [C1-O4](INVENTORY.md#c1-o4)

<a id="event.gbs"></a>
### Invasive group B streptococcal disease in infancy

*Clinical event · Atlas draft* · `event.gbs`

Disease attributed to group B streptococcus at a normally sterile site in a young infant, within a specified follow-up interval.

**Distinguish** — Case-control studies can compare measurements at birth. Only a defined cohort under surveillance supplies the denominator for an incidence calculation.

Also indexed under · Invasive GBS disease

Clinical settings · [Early invasive disease and maternal antibody](SETTINGS.md#newborn-illness)

Questions · [Antibody function at birth](ATLAS.md#cord-function)

Evidence · [gbs-matched-a](EVIDENCE.md#gbs-matched-a) · [gbs-matched-b](EVIDENCE.md#gbs-matched-b) · [gbs-surveillance](EVIDENCE.md#gbs-surveillance)

<a id="event.invasive-disease"></a>
### Invasive pneumococcal disease

*Clinical event · Atlas draft* · `event.invasive-disease`

An episode in which the study documents pneumococcal involvement of a normally sterile site.

**Distinguish** — A pneumonia may be invasive or confined to the respiratory tract. One patient can have more than one episode.

Also indexed under · IPD

Evidence · [capita-invasive](EVIDENCE.md#capita-invasive) · [hct-ipd](EVIDENCE.md#hct-ipd)

<a id="ev.herpes-zoster-investigator-reported"></a>
### Investigator-reported herpes zoster

*Clinical event · First dictionary* · `ev.herpes-zoster-investigator-reported`

Herpes zoster recorded by an investigator as an adverse event, without the confirmation procedure applied to efficacy end points.

**Distinguish** — Confirmed herpes zoster

Source wording · ZOE-HSCT: serious adverse events by preferred term as reported by investigators; no case definition, confirmation rule or adjudication \[P04-P8\]

Broader concept · [Herpes zoster](#ev.herpes-zoster)

Evidence · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [zoe-serious](EVIDENCE.md#zoe-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

Prior inventory · [P03-P6](INVENTORY.md#p03-p6), [P04-P8](INVENTORY.md#p04-p8)

<a id="state.ipex"></a>
### IPEX syndrome

*Immune state · Atlas draft* · `state.ipex`

An inherited disorder of immune regulation associated with FOXP3 variants and a range of autoimmune and inflammatory manifestations.

**Distinguish** — Similar clinical syndromes can have other causes. The number of FOXP3-positive cells does not establish functional competence.

Also indexed under · immune dysregulation, polyendocrinopathy, enteropathy, X-linked

- Concept · [MONDO:0010580](https://purl.obolibrary.org/obo/MONDO_0010580) · immune dysregulation-polyendocrinopathy-enteropathy-X-linked syndrome (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Immune dysregulation](CONDITIONS.md#dx-state.ipex)

Clinical settings · [IPEX and APECED](SETTINGS.md#tolerance-disorders)

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function)

Evidence · [ipex-suppression](EVIDENCE.md#ipex-suppression) · [ipex-treatment](EVIDENCE.md#ipex-treatment) · [ipex-enteropathy](EVIDENCE.md#ipex-enteropathy) · [ipex-infections](EVIDENCE.md#ipex-infections) · [ipex-transplant](EVIDENCE.md#ipex-transplant)

<a id="drug.ipilimumab"></a>
### Ipilimumab

*Perturbation · Atlas draft* · `drug.ipilimumab`

An antibody targeting CTLA-4 used in cancer immunotherapy.

**Distinguish** — Monotherapy, combined checkpoint therapy and treatment of subsequent toxicity require separate records.

- Ingredient · [RxNorm:1094833](https://rxnav.nlm.nih.gov/REST/rxcui/1094833/properties.json) · ipilimumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.ipilimumab)

Clinical settings · [Cancer therapy and treatment of inflammatory complications](SETTINGS.md#checkpoint)

Questions · [Cell changes and cancer treatment courses](ATLAS.md#checkpoint-courses)

Evidence · [ipi-icos](EVIDENCE.md#ipi-icos) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [colitis-care](EVIDENCE.md#colitis-care) · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [ipi-multiple](EVIDENCE.md#ipi-multiple) · [ipi-urinary](EVIDENCE.md#ipi-urinary) · [ipi-alone-records](EVIDENCE.md#ipi-alone-records) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records)

<a id="pt.iron"></a>
### Iron supplementation

*Perturbation · Atlas draft* · `pt.iron`

An intervention that supplies additional iron, studied in relation to red cell recovery and iron regulation.

**Distinguish** — A change in an iron-related protein does not guarantee a change in hemoglobin or symptoms.

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.iron)

Evidence · [iron-markers](EVIDENCE.md#iron-markers) · [iron-hgb](EVIDENCE.md#iron-hgb)

<a id="pt.jak-inhibitor"></a>
### Janus kinase inhibitor

*Perturbation · First dictionary* · `pt.jak-inhibitor`

A small-molecule drug that inhibits one or more Janus kinases and so blocks signalling from several cytokine receptors.

**Distinguish** — Dupilumab (anti-IL-4 receptor α)

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-pt.jak-inhibitor)

Clinical settings · [Systemic treatment for atopic dermatitis](SETTINGS.md#eczema-systemic) · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing)

Evidence · [barrier-active](EVIDENCE.md#barrier-active) · [ad-bioday](EVIDENCE.md#ad-bioday) · [balance-pcv](EVIDENCE.md#balance-pcv) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-tt](EVIDENCE.md#beyond-tt) · [beyond-opa](EVIDENCE.md#beyond-opa) · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-start-flu](EVIDENCE.md#tofa-start-flu) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv) · [tofa-continue-flu](EVIDENCE.md#tofa-continue-flu) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

Prior inventory · [P03-H9](INVENTORY.md#p03-h9), [P03-P11](INVENTORY.md#p03-p11)

<a id="site.jejunum"></a>
### Jejunum

*Tissue or compartment · Atlas draft* · `site.jejunum`

Middle portion of the small intestine, between the duodenum and ileum.

**Distinguish** — An observation in a jejunal tissue section need not extend to every part of the bowel.

- Concept · [UBERON:0002115](https://purl.obolibrary.org/obo/UBERON_0002115) · jejunum (2026-11-05, checked 2026-12-27)

Evidence · [plasma-geography](EVIDENCE.md#plasma-geography) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [childhood-lineage](EVIDENCE.md#childhood-lineage)

<a id="read.joint-image"></a>
### Joint inflammation on imaging

*Host measurement · Atlas draft* · `read.joint-image`

Change in a study-defined inflammatory feature on joint imaging.

**Distinguish** — Imaging findings can precede symptoms or a clinical arthritis diagnosis.

Evidence · [ariaa-mri](EVIDENCE.md#ariaa-mri)

<a id="cell.keratinocyte"></a>
### Keratinocyte

*Cell or cell state · Atlas draft* · `cell.keratinocyte`

An epithelial cell of stratified surfaces such as the skin and oral mucosa. Keratinocytes contribute to barrier formation and repair.

**Distinguish** — A bulk skin RNA measurement includes other cells and need not reflect a change in a keratinocyte alone.

- Concept · [CL:0000312](https://purl.obolibrary.org/obo/CL_0000312) · keratinocyte (2026-12-22, checked 2026-12-27)

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [wound-program](EVIDENCE.md#wound-program) · [lupus-sources](EVIDENCE.md#lupus-sources) · [human-wound-map](EVIDENCE.md#human-wound-map)

<a id="site.kidney"></a>
### Kidney

*Tissue or compartment · Atlas draft* · `site.kidney`

An organ that filters blood and regulates fluid and solute balance. A transplanted kidney may be followed with blood and urine measurements.

**Distinguish** — Creatinine and estimated filtration reflect function. They do not identify a specific histologic cause of injury.

- Concept · [UBERON:0002113](https://purl.obolibrary.org/obo/UBERON_0002113) · kidney (2026-11-05, checked 2026-12-27)

Questions · [Detection and injury in the graft](ATLAS.md#bk-organ) · [Organ injury during acute illness](ATLAS.md#kidney-injury)

Evidence · [graft-mild](EVIDENCE.md#graft-mild) · [graft-acute](EVIDENCE.md#graft-acute) · [graft-course](EVIDENCE.md#graft-course) · [falciparum-creatinine](EVIDENCE.md#falciparum-creatinine) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [knowlesi-creatinine](EVIDENCE.md#knowlesi-creatinine) · [knowlesi-aki](EVIDENCE.md#knowlesi-aki) · [sepsis-creatinine](EVIDENCE.md#sepsis-creatinine) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ)

<a id="state.dialysis"></a>
### Kidney failure treated by dialysis

*Immune state · Atlas draft* · `state.dialysis`

A clinical setting involving altered kidney function, repeated treatment and a route for dialysis access.

**Distinguish** — An event associated with vascular access may have different causes from an event at a distant site.

Also indexed under · hemodialysis · haemodialysis

- Broader category · [MONDO:0004375](https://purl.obolibrary.org/obo/MONDO_0004375) · end stage renal failure (2026-12-01, checked 2026-12-27) · The disease term omits current dialysis treatment.

Clinical settings · [Kidney failure and dialysis](SETTINGS.md#renal-replacement) · [Kidney recipients after COVID-19 diagnosis](SETTINGS.md#kidney-course)

Questions · [Complement during dialysis](ATLAS.md#complement-circulation) · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance) · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence) · [Recovery after illness](ATLAS.md#clinical-recovery)

Evidence · [dialysis-complex](EVIDENCE.md#dialysis-complex) · [dialysis-capacity](EVIDENCE.md#dialysis-capacity) · [home-dialysis](EVIDENCE.md#home-dialysis) · [dialysis-passive](EVIDENCE.md#dialysis-passive) · [dialysis-hbv](EVIDENCE.md#dialysis-hbv) · [dialysis-as04](EVIDENCE.md#dialysis-as04) · [dialysis-as02](EVIDENCE.md#dialysis-as02) · [dialysis-attrition](EVIDENCE.md#dialysis-attrition) · [dialysis-incident](EVIDENCE.md#dialysis-incident) · [renal-survivors](EVIDENCE.md#renal-survivors) · [renal-recall](EVIDENCE.md#renal-recall) · [renal-binding](EVIDENCE.md#renal-binding) · [renal-care-binding](EVIDENCE.md#renal-care-binding) · [renal-care-matched](EVIDENCE.md#renal-care-matched) · [renal-care-later](EVIDENCE.md#renal-care-later) · [renal-care-december](EVIDENCE.md#renal-care-december) · [dci-binding](EVIDENCE.md#dci-binding) · [dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [dci-severe](EVIDENCE.md#dci-severe) · [imperial-response](EVIDENCE.md#imperial-response) · [imperial-repeats](EVIDENCE.md#imperial-repeats) · [imperial-illness](EVIDENCE.md#imperial-illness) · [imperial-levels](EVIDENCE.md#imperial-levels)

<a id="state.kidney"></a>
### Kidney transplant recipient

*Immune state · Atlas draft* · `state.kidney`

A person with a kidney graft. Immune treatment, preventive care and prior exposure can differ markedly across recipients and over time.

**Distinguish** — Transplant status does not specify the treatment regimen, baseline function or infection history.

Also indexed under · Renal transplant · KTR · Kidney transplantation

Clinical settings · [CMV prevention after kidney, liver or lung transplantation](SETTINGS.md#organ-cmv) · [Kidney graft regimens and the definition of infection](SETTINGS.md#transform) · [Kidney recipients after COVID-19 diagnosis](SETTINGS.md#kidney-course) · [Maintenance therapy and CMV after kidney transplantation](SETTINGS.md#organ-regimen) · [Maintenance treatment after kidney transplantation](SETTINGS.md#kidney-care) · [Solid organ transplantation and respiratory illness](SETTINGS.md#organ)

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation) · [Vaccination in different immune states](ATLAS.md#node-immunization) · [Cell response and later disease](ATLAS.md#transplant-response) · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes) · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting) · [Detection and injury in the graft](ATLAS.md#bk-organ) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [A cell count, a first response and recall](ATLAS.md#transplant-probes) · [A treatment name across three transplant studies](ATLAS.md#graft-regimen) · [Recovery after illness](ATLAS.md#clinical-recovery)

Evidence · [P06-P1](EVIDENCE.md#p06-p1) · [cmv-reactivity](EVIDENCE.md#cmv-reactivity) · [cmv-disease](EVIDENCE.md#cmv-disease) · [recovery-survival](EVIDENCE.md#recovery-survival) · [recovery-function](EVIDENCE.md#recovery-function) · [recovery-symptoms](EVIDENCE.md#recovery-symptoms) · [graft-node](EVIDENCE.md#graft-node) · [nkr-antibody](EVIDENCE.md#nkr-antibody) · [nkr-breakthrough](EVIDENCE.md#nkr-breakthrough) · [nkr-mortality](EVIDENCE.md#nkr-mortality) · [graft-mild](EVIDENCE.md#graft-mild) · [graft-acute](EVIDENCE.md#graft-acute) · [graft-course](EVIDENCE.md#graft-course) · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [cmv-kidney-monitor](EVIDENCE.md#cmv-kidney-monitor) · [bela-donor](EVIDENCE.md#bela-donor) · [bela-blasts](EVIDENCE.md#bela-blasts) · [bela-memory](EVIDENCE.md#bela-memory) · [bela-serum](EVIDENCE.md#bela-serum) · [bela-surveillance](EVIDENCE.md#bela-surveillance) · [bela-pooled](EVIDENCE.md#bela-pooled) · [renal-survivors](EVIDENCE.md#renal-survivors) · [renal-recall](EVIDENCE.md#renal-recall) · [renal-binding](EVIDENCE.md#renal-binding) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [fi-kt-admission](EVIDENCE.md#fi-kt-admission) · [fi-kt-mortality](EVIDENCE.md#fi-kt-mortality) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [srl-antigen](EVIDENCE.md#srl-antigen) · [srl-recurrence](EVIDENCE.md#srl-recurrence) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-courses](EVIDENCE.md#tac-courses) · [tac-cmv](EVIDENCE.md#tac-cmv) · [tac-use](EVIDENCE.md#tac-use) · [tac-mortality](EVIDENCE.md#tac-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths) · [recovac-positive](EVIDENCE.md#recovac-positive) · [recovac-new](EVIDENCE.md#recovac-new) · [amc-b](EVIDENCE.md#amc-b) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells) · [transform-dsa](EVIDENCE.md#transform-dsa) · [transform-new](EVIDENCE.md#transform-new) · [transform-on](EVIDENCE.md#transform-on) · [transform-stop](EVIDENCE.md#transform-stop) · [transform-all](EVIDENCE.md#transform-all) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [transform-fungal](EVIDENCE.md#transform-fungal) · [transform-viral](EVIDENCE.md#transform-viral) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-biopsy](EVIDENCE.md#transform-biopsy) · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome) · [transform-bk-any](EVIDENCE.md#transform-bk-any) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs)

<a id="cell.kupffer"></a>
### Kupffer cell

*Cell or cell state · Atlas draft* · `cell.kupffer`

A resident macrophage associated with blood channels in the liver.

**Distinguish** — Other liver cells can express receptors for antibody. An organ-level signal does not identify the cellular source.

- Concept · [CL:0000091](https://purl.obolibrary.org/obo/CL_0000091) · Kupffer cell (2026-12-22, checked 2026-12-27)

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [liver-signal](EVIDENCE.md#liver-signal)

<a id="read.detection"></a>
### Laboratory detection

*Clinical event · Atlas draft* · `read.detection`

A positive result for an organism or its material in a defined specimen, with or without clinical illness.

**Distinguish** — Repeated positive samples may come from the same episode. A positive specimen does not establish causation.

Also indexed under · PCR positivity · Positive swab

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies)

Evidence · [airway-swabs](EVIDENCE.md#airway-swabs) · [pad-swabs](EVIDENCE.md#pad-swabs) · [uc-detection](EVIDENCE.md#uc-detection) · [community-followup](EVIDENCE.md#community-followup) · [nkr-antibody](EVIDENCE.md#nkr-antibody) · [nkr-breakthrough](EVIDENCE.md#nkr-breakthrough) · [cvid-viral](EVIDENCE.md#cvid-viral) · [cvid-bacteria](EVIDENCE.md#cvid-bacteria) · [pad-bacteria](EVIDENCE.md#pad-bacteria) · [checkpoint-cdi](EVIDENCE.md#checkpoint-cdi) · [pdmc-status](EVIDENCE.md#pdmc-status) · [maled-length](EVIDENCE.md#maled-length) · [mali-detection](EVIDENCE.md#mali-detection) · [copd-exacerbation](EVIDENCE.md#copd-exacerbation) · [asthma-households](EVIDENCE.md#asthma-households) · [pcd-baseline](EVIDENCE.md#pcd-baseline) · [pcd-state](EVIDENCE.md#pcd-state) · [pcd-ever](EVIDENCE.md#pcd-ever) · [pcd-detections](EVIDENCE.md#pcd-detections) · [promise-samples](EVIDENCE.md#promise-samples) · [promise-persistence](EVIDENCE.md#promise-persistence) · [iowa-detection](EVIDENCE.md#iowa-detection)

<a id="read.lab-normal"></a>
### Laboratory normalization

*Host measurement · Atlas draft* · `read.lab-normal`

The first or any recorded time a measurement meets the study definition of returning to a specified range.

**Distinguish** — A clinician’s assessment, a prespecified cutoff and a relative decline can classify the same person differently. The first recorded result may not persist.

Also indexed under · Normalization of a laboratory marker

Evidence · [real-hlh-ferritin](EVIDENCE.md#real-hlh-ferritin) · [real-hlh-chemokine](EVIDENCE.md#real-hlh-chemokine)

<a id="read.ldh"></a>
### Lactate dehydrogenase

*Host measurement · Atlas draft* · `read.ldh`

An enzyme released during cell damage. In a hemolysis study its circulating level can reflect red cell breakdown.

**Distinguish** — Other tissues also release it. A fall in this marker alone cannot establish resolution of illness.

Also indexed under · LDH

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

Evidence · [pnh-activity](EVIDENCE.md#pnh-activity) · [pnh-damage](EVIDENCE.md#pnh-damage)

<a id="read.lm"></a>
### Lactulose to mannitol ratio

*Host measurement · Atlas draft* · `read.lm`

A paired sugar recovery measure used to characterize intestinal permeability and absorption.

**Distinguish** — The numerator and denominator can both change. Timing, collection completeness and standardization matter.

Also indexed under · lactulose:mannitol · L:M ratio · LMZ

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [maled-height](EVIDENCE.md#maled-height) · [zinc-probes](EVIDENCE.md#zinc-probes)

<a id="design.landmark"></a>
### Landmark analysis

*Design or analysis term · Atlas draft* · `design.landmark`

Follow-up for an outcome begins at a defined time when the earlier response can already be assessed. The analysis applies to people still eligible at that time.

**Distinguish** — People who died, left care or had no measurement before that point may be absent. Early events need a separate account.

Also indexed under · Landmark time · Start of outcome follow-up

Questions · [Recovery by six months](ATLAS.md#cd4-landmark)

Evidence · [themba-count](EVIDENCE.md#themba-count) · [themba-condition](EVIDENCE.md#themba-condition) · [artcc-gain](EVIDENCE.md#artcc-gain) · [artcc-aids](EVIDENCE.md#artcc-aids) · [artcc-current](EVIDENCE.md#artcc-current) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [renal-care-december](EVIDENCE.md#renal-care-december)

<a id="cell.langerhans"></a>
### Langerhans cell

*Cell or cell state · Atlas draft* · `cell.langerhans`

An antigen-presenting cell found in the epidermis.

**Distinguish** — The ability to stimulate recall in an assay does not tell how frequently the cell does so in intact skin.

- Concept · [CL:0000453](https://purl.obolibrary.org/obo/CL_0000453) · Langerhans cell (2026-12-22, checked 2026-12-27)

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing) · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [langerhans-recall](EVIDENCE.md#langerhans-recall) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [epidermal-contact](EVIDENCE.md#epidermal-contact) · [epidermal-division](EVIDENCE.md#epidermal-division) · [epidermal-trial](EVIDENCE.md#epidermal-trial)

<a id="read.length"></a>
### Length or height for age

*Host measurement · Atlas draft* · `read.length`

Linear size relative to a reference distribution for a child’s age and sex, often expressed as a z score.

**Distinguish** — A difference in average attained length does not establish growth velocity, a specific infection or an individual diagnosis.

Also indexed under · LAZ · HAZ · length-for-age · height-for-age

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [wash-growth](EVIDENCE.md#wash-growth) · [maled-length](EVIDENCE.md#maled-length) · [maled-height](EVIDENCE.md#maled-height)

<a id="da.lesional-and-non-lesional-skin"></a>
### Lesional and non-lesional skin sites

*Design or analysis term · First dictionary* · `da.lesional-and-non-lesional-skin`

Skin sites with and without active eczema in the same patient, sampled and analysed separately.

**Distinguish** — skin of healthy volunteers

Also indexed under · Lesional and non-lesional skin

Source wording · ADRN-09: sites with and without active eczema in the same patient, analysed in "two linear mixed models", one for each \[registry record, TEWL outcome description; P03-H1, P03-H2\]

Evidence · [P03-H1](EVIDENCE.md#p03-h1) · [peli-basal](EVIDENCE.md#peli-basal) · [bali-basal](EVIDENCE.md#bali-basal) · [adrn-intact](EVIDENCE.md#adrn-intact) · [adrn-curve](EVIDENCE.md#adrn-curve) · [explore-rna](EVIDENCE.md#explore-rna) · [explore-surface](EVIDENCE.md#explore-surface) · [bali-china](EVIDENCE.md#bali-china) · [barrier-active](EVIDENCE.md#barrier-active) · [barrier-granada](EVIDENCE.md#barrier-granada) · [tralo-tewl](EVIDENCE.md#tralo-tewl)

Prior inventory · [P03-H1](INVENTORY.md#p03-h1), [P03-H2](INVENTORY.md#p03-h2), [P03-H3](INVENTORY.md#p03-h3), [P03-H4](INVENTORY.md#p03-h4), [P03-H5](INVENTORY.md#p03-h5), [P03-H6](INVENTORY.md#p03-h6), [P03-H7](INVENTORY.md#p03-h7), [P03-H9](INVENTORY.md#p03-h9), [P03-H10](INVENTORY.md#p03-h10), [P03-H11](INVENTORY.md#p03-h11)

<a id="state.lad"></a>
### Leukocyte adhesion deficiency type I

*Immune state · Atlas draft* · `state.lad`

An inherited disorder affecting leukocyte adhesion and movement. The case series records blood findings and presentations in tissue separately.

**Distinguish** — The level of circulating cells alone cannot establish tissue recruitment.

Also indexed under · LAD-I · LAD1 · CD18 deficiency

- Concept · [MONDO:0007293](https://purl.obolibrary.org/obo/MONDO_0007293) · leukocyte adhesion deficiency 1 (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Phagocyte number and function](CONDITIONS.md#dx-state.lad)

Clinical settings · [Leukocyte adhesion disorders](SETTINGS.md#adhesion)

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment) · [Adhesion markers after treatment](ATLAS.md#adhesion-restoration)

Evidence · [lad-count](EVIDENCE.md#lad-count) · [lad-skin](EVIDENCE.md#lad-skin) · [lad-pneumonia](EVIDENCE.md#lad-pneumonia) · [lad-india-skin](EVIDENCE.md#lad-india-skin) · [lad-india-chest](EVIDENCE.md#lad-india-chest) · [adhesion-directed](EVIDENCE.md#adhesion-directed) · [lad-cd18](EVIDENCE.md#lad-cd18) · [lad-cd11a](EVIDENCE.md#lad-cd11a) · [lad-admissions](EVIDENCE.md#lad-admissions)

<a id="state.lad2"></a>
### Leukocyte adhesion deficiency type II

*Immune state · Atlas draft* · `state.lad2`

An inherited disorder affecting fucosylated ligands involved in leukocyte interactions with vessel walls.

**Distinguish** — It differs from type I adhesion deficiency, which affects β2 integrins.

Also indexed under · LAD-II · LAD2

- Concept · [MONDO:0009953](https://purl.obolibrary.org/obo/MONDO_0009953) · leukocyte adhesion deficiency type II (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Phagocyte number and function](CONDITIONS.md#dx-state.lad2)

Clinical settings · [Type II leukocyte adhesion deficiency](SETTINGS.md#adhesion-type-ii)

Questions · [Movement, blood counts and a changing history](ATLAS.md#adhesion-history)

Evidence · [lad2-skin](EVIDENCE.md#lad2-skin) · [lad2-kinetics](EVIDENCE.md#lad2-kinetics) · [lad2-blood](EVIDENCE.md#lad2-blood) · [lad2-course](EVIDENCE.md#lad2-course) · [lad2-lifetime](EVIDENCE.md#lad2-lifetime)

<a id="fn.protease-control"></a>
### Limit activation of circulating protease systems

*Function · Atlas draft* · `fn.protease-control`

Regulate enzyme cascades in plasma, including complement and contact activation, that can influence inflammation and tissue swelling.

**Distinguish** — A complement measurement is not a direct measurement of the mediator responsible for an episode of swelling.

Broader concept · [F11](ATLAS.md#f11)

- Example · [GO:0030449](https://www.ebi.ac.uk/QuickGO/term/GO:0030449) · regulation of complement activation (2026-07-26, checked 2026-12-27) · Complement is one of the plasma systems covered.

Questions · [Plasma regulation and tissue swelling](ATLAS.md#plasma-regulation)

Evidence · [hae-protein](EVIDENCE.md#hae-protein) · [hae-attacks](EVIDENCE.md#hae-attacks) · [hae-recombinant](EVIDENCE.md#hae-recombinant)

<a id="fn.allergen"></a>
### Limit reactions to a harmless exposure

*Function · Atlas draft* · `fn.allergen`

Maintain or acquire clinical nonreactivity to an environmental or food antigen even when recognition is measurable.

**Distinguish** — A positive sensitization test differs from illness on exposure. Reactions may reappear when ongoing treatment stops.

Broader concept · [F11](ATLAS.md#f11)

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance) · [Desensitization after treatment](ATLAS.md#allergy-withdrawal) · [Allergic responses across tissues](ATLAS.md#grass-pollen) · [Allergy, airflow and recorded illness](ATLAS.md#rhinitis-outcomes)

Evidence · [leap-serum](EVIDENCE.md#leap-serum) · [leap-negative](EVIDENCE.md#leap-negative) · [leap-positive](EVIDENCE.md#leap-positive) · [leap-specificity](EVIDENCE.md#leap-specificity) · [leap-avoidance](EVIDENCE.md#leap-avoidance) · [leap-teen](EVIDENCE.md#leap-teen) · [leap-other](EVIDENCE.md#leap-other) · [grass-nose](EVIDENCE.md#grass-nose) · [grass-other](EVIDENCE.md#grass-other) · [grass-inhibition](EVIDENCE.md#grass-inhibition) · [gap-markers](EVIDENCE.md#gap-markers)

<a id="fn.self-tolerance"></a>
### Limit responses against self

*Function · Atlas draft* · `fn.self-tolerance`

Constrain activation against the body’s own tissues through selection, suppression and other regulatory processes.

**Distinguish** — Failure of self-tolerance can be organ-specific. A positive autoantibody, cell-mediated injury and clinical organ failure are distinct.

Broader concept · [F11](ATLAS.md#f11)

- Related process · [GO:0002513](https://www.ebi.ac.uk/QuickGO/term/GO:0002513) · tolerance induction to self antigen (2026-07-26, checked 2026-12-27) · The atlas includes maintenance as well as initial induction of self-tolerance.

Questions · [Self-tolerance and mucosal disease](ATLAS.md#central-tolerance) · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation) · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation)

Evidence · [apeced-activity](EVIDENCE.md#apeced-activity) · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [stage1-progression](EVIDENCE.md#stage1-progression) · [ariaa-mri](EVIDENCE.md#ariaa-mri) · [apippra-primary](EVIDENCE.md#apippra-primary) · [apippra-alto](EVIDENCE.md#apippra-alto)

<a id="da.lineage-specific-perturbation"></a>
### Lineage-specific perturbation (label claim)

*Design or analysis term · First dictionary* · `da.lineage-specific-perturbation`

A statement that an agent acts on one blood cell lineage with little direct effect on the production or activity of other lineages.

**Distinguish** — specific to the cell count as against cell function

Also indexed under · Lineage-specific (label)

Source wording · NEUPOGEN-LABEL-PHARMACOLOGY: "minimal direct in vivo or in vitro effects on the production or activity of hematopoietic cell types other than the neutrophil lineage" \[P01-C1\]

Prior inventory · [P01-C1](INVENTORY.md#p01-c1)

<a id="drug.litifilimab"></a>
### Litifilimab

*Perturbation · Atlas draft* · `drug.litifilimab`

An antibody targeting BDCA2 studied in systemic and cutaneous lupus.

**Distinguish** — The drug comparison and a correlation between changes in biomarkers are different analyses.

Also indexed under · BIIB059

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.litifilimab)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials)

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [lilac-joints](EVIDENCE.md#lilac-joints) · [lilac-infections](EVIDENCE.md#lilac-infections) · [lilac-registry](EVIDENCE.md#lilac-registry)

<a id="pt.live-zoster-vaccine"></a>
### Live attenuated zoster vaccine

*Perturbation · First dictionary* · `pt.live-zoster-vaccine`

A vaccine containing live, weakened varicella-zoster virus.

**Distinguish** — Recombinant zoster vaccine (adjuvanted gE subunit); Inactivated varicella-zoster virus vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.live-zoster-vaccine)

Clinical settings · [Zoster prevention in later adulthood](SETTINGS.md#zoster-age)

Questions · [Recall in older adults](ATLAS.md#zoster-age)

Evidence · [vz-diversity](EVIDENCE.md#vz-diversity) · [sps-recall](EVIDENCE.md#sps-recall) · [sps-zoster](EVIDENCE.md#sps-zoster) · [sps-neuralgia](EVIDENCE.md#sps-neuralgia) · [zoe-clones](EVIDENCE.md#zoe-clones)

Prior inventory · [P04-C3](INVENTORY.md#p04-c3)

<a id="site.liver"></a>
### Liver

*Tissue or compartment · Atlas draft* · `site.liver`

An organ that receives and processes circulating material, including some immune complexes in tracer studies.

**Distinguish** — Entry, retention, release and degradation are different processes.

Also indexed under · Hepatic

- Concept · [UBERON:0002107](https://purl.obolibrary.org/obo/UBERON_0002107) · liver (2026-11-05, checked 2026-12-27)

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

Evidence · [complex-liver](EVIDENCE.md#complex-liver) · [xhigm-parasite](EVIDENCE.md#xhigm-parasite) · [cgd-sites](EVIDENCE.md#cgd-sites) · [prenatal-supply](EVIDENCE.md#prenatal-supply) · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [liver-signal](EVIDENCE.md#liver-signal) · [plasma-geography](EVIDENCE.md#plasma-geography)

<a id="read.perfusion"></a>
### Local skin perfusion

*Host measurement · Atlas draft* · `read.perfusion`

Blood flow in a defined area of skin, measured at rest or during a standardized physiological assessment.

**Distinguish** — A baseline reading, a local peak and total response over time summarize different quantities. A measurement on one limb need not represent another site or an internal organ.

Also indexed under · Skin microcirculation · Cutaneous blood flow

Questions · [Skin circulation and clinical course](ATLAS.md#sepsis-perfusion)

Evidence · [oulu-flow](EVIDENCE.md#oulu-flow) · [perfused-knee](EVIDENCE.md#perfused-knee) · [perfused-arm](EVIDENCE.md#perfused-arm)

<a id="cell.llpc"></a>
### Long-lived plasma cell

*Cell or cell state · Atlas draft* · `cell.llpc`

An antibody-secreting cell that persists over an extended interval. Studies use several combinations of markers and evidence of durable secretion to identify candidate populations.

**Distinguish** — Shared marker expression alone cannot establish the age or survival of one cell.

Also indexed under · LLPC

- Broader category · [CL:0000786](https://purl.obolibrary.org/obo/CL_0000786) · plasma cell (2026-12-22, checked 2026-12-27) · The atlas addresses persistence across marker definitions. The human marrow study and the narrower ontology definition use different surface phenotypes.

Evidence · [marrow-antigen](EVIDENCE.md#marrow-antigen)

<a id="event.lrt-reported"></a>
### Lower respiratory tract infection report

*Clinical event · Atlas draft* · `event.lrt-reported`

A study record of an illness assigned to the lower respiratory tract. The event can be based on a clinical assessment or a safety reporting term.

**Distinguish** — An adverse event label alone does not establish pneumonia, a particular organism or laboratory confirmation.

Also indexed under · Lower respiratory tract infection · LRTI

Evidence · [leap-lri](EVIDENCE.md#leap-lri)

<a id="site.lung"></a>
### Lung

*Tissue or compartment · Atlas draft* · `site.lung`

An organ supporting gas exchange. Airway caliber, lung tissue, circulation and respiratory muscle function all influence clinical tests.

**Distinguish** — A nasal or blood response cannot be used as a direct measurement of lung tissue or exercise tolerance.

- Concept · [UBERON:0002048](https://purl.obolibrary.org/obo/UBERON_0002048) · lung (2026-11-05, checked 2026-12-27)

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb) · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

Evidence · [cgd-sites](EVIDENCE.md#cgd-sites) · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [blantyre-imaging](EVIDENCE.md#blantyre-imaging) · [blantyre-average](EVIDENCE.md#blantyre-average) · [blantyre-individual](EVIDENCE.md#blantyre-individual) · [uganda-walk](EVIDENCE.md#uganda-walk) · [uganda-symptoms](EVIDENCE.md#uganda-symptoms) · [recovery-mortality](EVIDENCE.md#recovery-mortality) · [recovery-support](EVIDENCE.md#recovery-support) · [metcovid-volume](EVIDENCE.md#metcovid-volume) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-flares](EVIDENCE.md#cftr-flares) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [childhood-memory](EVIDENCE.md#childhood-memory) · [childhood-lineage](EVIDENCE.md#childhood-lineage) · [lung-strategy](EVIDENCE.md#lung-strategy) · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test)

<a id="event.lung-function"></a>
### Lung function after illness

*Clinical event · Atlas draft* · `event.lung-function`

Respiratory performance at follow-up, reported as a group level or as change within a person.

**Distinguish** — A stable group mean can coexist with loss of function in some participants. Only repeat measurements reveal those trajectories.

Evidence · [blantyre-average](EVIDENCE.md#blantyre-average) · [blantyre-individual](EVIDENCE.md#blantyre-individual)

<a id="state.lung-graft"></a>
### Lung transplantation

*Immune state · Atlas draft* · `state.lung-graft`

Receipt of a donor lung or lungs. Immune history, treatment and follow-up can differ across transplant programs.

**Distinguish** — A finding in blood may differ from one in the lung. A graft observation also needs a distinction between detection, tissue injury and organ function.

Also indexed under · Lung allograft recipient · LTx recipient

Clinical settings · [CMV prevention after kidney, liver or lung transplantation](SETTINGS.md#organ-cmv)

Questions · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)

Evidence · [lung-assay-visits](EVIDENCE.md#lung-assay-visits) · [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) · [lung-strategy](EVIDENCE.md#lung-strategy) · [lung-five-month](EVIDENCE.md#lung-five-month) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement) · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test)

<a id="site.lymph-node"></a>
### Lymph node

*Tissue or compartment · Atlas draft* · `site.lymph-node`

An organized lymphoid organ along lymphatic vessels where immune cells can meet. A biopsy samples a small part of its structure.

**Distinguish** — A superficial node in a reference series may have no known relation to a particular vaccination or site of illness.

Also indexed under · Lymph gland · LN

- Concept · [UBERON:0000029](https://purl.obolibrary.org/obo/UBERON_0000029) · lymph node (2026-11-05, checked 2026-12-27)

Questions · [Structure and output in antibody deficiency](ATLAS.md#node-output)

Evidence · [node-superficial](EVIDENCE.md#node-superficial) · [node-cvid-structure](EVIDENCE.md#node-cvid-structure) · [node-cvid-plasma](EVIDENCE.md#node-cvid-plasma) · [node-cvid-detection](EVIDENCE.md#node-cvid-detection)

<a id="site.lymphatic"></a>
### Lymphatic vessel

*Tissue or compartment · Atlas draft* · `site.lymphatic`

A channel carrying interstitial fluid and cells from tissue toward draining lymph nodes and eventually the bloodstream.

**Distinguish** — A cell beside a vessel differs from one in its lumen. A location alone gives no transit time.

Also indexed under · Lymphatics

- Concept · [UBERON:0001473](https://purl.obolibrary.org/obo/UBERON_0001473) · lymphatic vessel (2026-11-05, checked 2026-12-27)

Evidence · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic)

<a id="hm.t-cell-proliferation-index"></a>
### Lymphocyte proliferation stimulation index

*Host measurement · First dictionary* · `hm.t-cell-proliferation-index`

The ratio of the proliferation of blood cells cultured with an antigen to their proliferation without it.

**Distinguish** — Interferon gamma ELISPOT count; Antigen-specific CD4 T-cell frequency

Source wording · Hata 2002: in vitro CD4 T-cell proliferation in response to varicella-zoster virus, expressed as the mean stimulation index \[P04-H7\]

Broader concept · [Antigen-specific T-cell response ex vivo](#hm.antigen-specific-t-cell-response)

Questions · [Timing of reactivation](ATLAS.md#zoster-order)

Evidence · [P04-H7](EVIDENCE.md#p04-h7) · [bmt-proliferation](EVIDENCE.md#bmt-proliferation) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation)

Prior inventory · [P04-H7](INVENTORY.md#p04-h7), [P04-H11](INVENTORY.md#p04-h11)

<a id="read.lymph-prolif"></a>
### Lymphocyte proliferative response

*Host measurement · Atlas draft* · `read.lymph-prolif`

A measure of cell division or growth after a stimulus, expressed on the scale used by the study. A recall response can depend on previous exposure and the number of responding cells.

**Distinguish** — Some studies report an index and others a percentage below a reference limit. Neither directly measures expansion in a living tissue.

Also indexed under · Lymphoproliferation · Proliferation response

Questions · [Lymphocyte responses in Fanconi anemia](ATLAS.md#marrow-proliferation)

Evidence · [fa-proliferation](EVIDENCE.md#fa-proliferation) · [fa-mitogen](EVIDENCE.md#fa-mitogen) · [fa-adjustment](EVIDENCE.md#fa-adjustment)

<a id="is.lymphoma"></a>
### Lymphoma

*Immune state · First dictionary* · `is.lymphoma`

A malignancy of lymphocytes arising in lymphoid tissue; includes Hodgkin and non-Hodgkin lymphoma.

**Distinguish** — Chronic lymphocytic leukaemia

Broader concept · [Haematological malignancy](#is.haematological-malignancy)

- Concept · [MONDO:0005062](https://purl.obolibrary.org/obo/MONDO_0005062) · lymphoma (2026-12-01, checked 2026-12-27)

Clinical settings · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Evidence · [P04-H7](EVIDENCE.md#p04-h7) · [P04-P10](EVIDENCE.md#p04-p10) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis)

Prior inventory · [P04-P7](INVENTORY.md#p04-p7), [P04-P10](INVENTORY.md#p04-p10), [P04-H4](INVENTORY.md#p04-h4), [P04-H7](INVENTORY.md#p04-h7)

<a id="cell.macrophage"></a>
### Macrophage

*Cell or cell state · Atlas draft* · `cell.macrophage`

A cell that takes up material and responds to its local environment. Some studies generate macrophages from blood monocytes for an assay.

**Distinguish** — A cultured monocyte-derived macrophage may behave differently from a resident tissue cell.

Also indexed under · Monocyte-derived macrophage · MDM

- Concept · [CL:0000235](https://purl.obolibrary.org/obo/CL_0000235) · macrophage (2026-12-22, checked 2026-12-27)

Questions · [Removal of dying cells](ATLAS.md#clearing-debris)

Evidence · [skin-monocytes](EVIDENCE.md#skin-monocytes) · [uptake-cells](EVIDENCE.md#uptake-cells) · [uptake-serum](EVIDENCE.md#uptake-serum) · [uptake-without-serum](EVIDENCE.md#uptake-without-serum) · [dying-uptake](EVIDENCE.md#dying-uptake) · [complement-uptake](EVIDENCE.md#complement-uptake) · [skin-volume](EVIDENCE.md#skin-volume) · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic) · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [human-wound-map](EVIDENCE.md#human-wound-map) · [skin-phenotype](EVIDENCE.md#skin-phenotype)

<a id="fn.maintain-repertoire"></a>
### Maintain a diverse repertoire

*Function · Atlas draft* · `fn.maintain-repertoire`

Sustain lymphocytes that collectively recognize a broad range of antigens.

**Distinguish** — The number of cells and the diversity of their receptors can change independently.

Broader concept · [F01](ATLAS.md#f01)

- Related process · [GO:0002260](https://www.ebi.ac.uk/QuickGO/term/GO:0002260) · lymphocyte homeostasis (2026-07-26, checked 2026-12-27) · Homeostasis of lymphocyte numbers does not establish diversity of recognition.

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [New T cells and survival](ATLAS.md#thymus-replacement) · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

Evidence · [graft-repertoire](EVIDENCE.md#graft-repertoire) · [graft-late](EVIDENCE.md#graft-late) · [adult-overlap](EVIDENCE.md#adult-overlap)

<a id="fn.persist"></a>
### Maintain immunity between exposures

*Function · Atlas draft* · `fn.persist`

Retain antigen-specific cells or circulating antibodies after the initial response contracts.

**Distinguish** — A concentration measured once cannot establish duration or the source of continued production.

Broader concept · [F10](ATLAS.md#f10)

Questions · [Persistence in blood](ATLAS.md#b-cell-memory) · [Hepatitis B memory across decades](ATLAS.md#hepb-decades) · [Revaccination and clinical follow-up in HIV](ATLAS.md#hepb-hiv) · [Antibody persistence during dialysis](ATLAS.md#dialysis-persistence) · [Antibody before and after illness](ATLAS.md#measles-paired)

Evidence · [alaska-35](EVIDENCE.md#alaska-35) · [alaska-35-boost](EVIDENCE.md#alaska-35-boost) · [alaska-41](EVIDENCE.md#alaska-41) · [alaska-41-boost](EVIDENCE.md#alaska-41-boost) · [alaska-core](EVIDENCE.md#alaska-core) · [alaska-disease](EVIDENCE.md#alaska-disease) · [bee-late](EVIDENCE.md#bee-late) · [bee-registry](EVIDENCE.md#bee-registry) · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [subclass-late](EVIDENCE.md#subclass-late) · [dialysis-as04](EVIDENCE.md#dialysis-as04) · [dialysis-as02](EVIDENCE.md#dialysis-as02) · [dialysis-attrition](EVIDENCE.md#dialysis-attrition) · [dialysis-incident](EVIDENCE.md#dialysis-incident) · [flu-age-persist](EVIDENCE.md#flu-age-persist) · [varicella-gmc](EVIDENCE.md#varicella-gmc) · [varicella-earlier](EVIDENCE.md#varicella-earlier) · [measles-before](EVIDENCE.md#measles-before)

<a id="fn.tissue-memory"></a>
### Maintain local memory

*Function · Atlas draft* · `fn.tissue-memory`

Retain previously activated lymphocytes in tissues and support a response at the site of later exposure.

**Distinguish** — Finding a memory marker at one time does not track where the cell formed or how long it stayed.

Broader concept · [F10](ATLAS.md#f10)

Questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

Evidence · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [childhood-memory](EVIDENCE.md#childhood-memory)

<a id="fn.secrete-surface"></a>
### Maintain protective surface fluids

*Function · Atlas draft* · `fn.secrete-surface`

Produce and move fluids that hydrate a surface, carry soluble protective factors and permit removal of material.

**Distinguish** — A measurement of flow does not measure fluid composition, microbial burden or clinical disease.

Broader concept · [F02](ATLAS.md#f02)

Questions · [Saliva and oral health](ATLAS.md#salivary-flow) · [Symptoms and gland function](ATLAS.md#gland-response)

Evidence · [saliva-flow](EVIDENCE.md#saliva-flow) · [saliva-tears](EVIDENCE.md#saliva-tears) · [tractiss-flow](EVIDENCE.md#tractiss-flow)

<a id="fn.maintain-intestinal-barrier"></a>
### Maintain the intestinal barrier

*Function · First dictionary* · `fn.maintain-intestinal-barrier`

Keep the intestinal lining intact so that organisms and their products in the gut lumen do not pass into tissue and blood.

**Distinguish** — Maintain the skin barrier; Regulate intestinal inflammation; a direct measure of gut permeability

Broader concept · [F02](ATLAS.md#f02)

- Related process · [GO:0030277](https://www.ebi.ac.uk/QuickGO/term/GO:0030277) · maintenance of gastrointestinal epithelium (2026-07-26, checked 2026-12-27) · Maintenance includes protection of the lining. The atlas also tracks movement across it.

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury) · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes) · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [wash-early](EVIDENCE.md#wash-early) · [wash-late](EVIDENCE.md#wash-late) · [wash-symptoms](EVIDENCE.md#wash-symptoms) · [wash-growth](EVIDENCE.md#wash-growth) · [maled-length](EVIDENCE.md#maled-length) · [maled-height](EVIDENCE.md#maled-height) · [zinc-probes](EVIDENCE.md#zinc-probes)

<a id="fn.maintain-skin-barrier"></a>
### Maintain the skin barrier

*Function · First dictionary* · `fn.maintain-skin-barrier`

Keep the outer layers of the skin intact as a physical and chemical barrier that limits water loss and the entry of organisms and irritants.

**Distinguish** — Maintain the intestinal barrier; Colonization or carriage; Skin infection; antimicrobial defence in the skin

Broader concept · [F02](ATLAS.md#f02)

- Related process · [GO:0061436](https://www.ebi.ac.uk/QuickGO/term/GO:0061436) · establishment of skin barrier (2026-07-26, checked 2026-12-27) · Establishing a barrier and maintaining an established one differ.

Questions · [Skin permeability](ATLAS.md#skin-barrier) · [Eczema in children and adolescents](ATLAS.md#child-eczema) · [Thickness and permeability](ATLAS.md#child-skin-structure) · [Carriage and clinical disease](ATLAS.md#skin-carriage) · [Skin gene expression and clinical recovery](ATLAS.md#skin-transcripts) · [Filaggrin and the skin barrier](ATLAS.md#skin-inheritance) · [Comparing eczema treatments](ATLAS.md#skin-comparators) · [Water loss, skin RNA and treated infections](ATLAS.md#skin-il13) · [Counting skin infection](ATLAS.md#skin-outcomes) · [Viral events in eczema](ATLAS.md#skin-viral) · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

Evidence · [oulu-barrier](EVIDENCE.md#oulu-barrier) · [epidermal-recovery](EVIDENCE.md#epidermal-recovery)

<a id="fn.maintain-neutrophil-supply"></a>
### Maintain the supply of circulating neutrophils

*Function · First dictionary* · `fn.maintain-neutrophil-supply`

Produce neutrophils in the bone marrow and release them to blood so that their number in the circulation is sustained. Concerns how many cells are available, not what each cell can do.

**Distinguish** — Neutrophil function ex vivo; Recruit cells into tissue; cell survival and movement between compartments, which a blood count does not separate from production

Broader concept · [F01](ATLAS.md#f01)

- Related process · [GO:0001780](https://www.ebi.ac.uk/QuickGO/term/GO:0001780) · neutrophil homeostasis (2026-07-26, checked 2026-12-27) · The atlas separates supply to the circulating pool from the regulation of total numbers.

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply) · [Neutropenia over time](ATLAS.md#neutropenia-course) · [Neutrophils and the mouth](ATLAS.md#neutrophil-oral) · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery) · [Counting fever during neutropenia](ATLAS.md#fever-comparators) · [Recovery after cord blood transplantation](ATLAS.md#cord-blood) · [Timing of neutrophil recovery](ATLAS.md#engraftment-time) · [Infection during marrow recovery](ATLAS.md#post-graft-infection)

Evidence · [cord-neutrophils](EVIDENCE.md#cord-neutrophils) · [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc) · [marrow-anc](EVIDENCE.md#marrow-anc) · [lenograstim-anc](EVIDENCE.md#lenograstim-anc) · [bmt0201-count](EVIDENCE.md#bmt0201-count)

<a id="ev.malaria"></a>
### Malaria

*Clinical event · First dictionary* · `ev.malaria`

Illness or infection caused by Plasmodium parasites. Used where the source gives no case definition.

**Distinguish** — Clinical malaria (fever plus parasitaemia)

Evidence · [pdmc-hgb](EVIDENCE.md#pdmc-hgb) · [pdmc-status](EVIDENCE.md#pdmc-status) · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [falciparum-creatinine](EVIDENCE.md#falciparum-creatinine) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [knowlesi-creatinine](EVIDENCE.md#knowlesi-creatinine) · [knowlesi-aki](EVIDENCE.md#knowlesi-aki) · [uganda-density](EVIDENCE.md#uganda-density) · [uganda-temperature](EVIDENCE.md#uganda-temperature) · [uganda-illness](EVIDENCE.md#uganda-illness) · [mali-illness](EVIDENCE.md#mali-illness) · [costop-small](EVIDENCE.md#costop-small)

Prior inventory · [C2-O4](INVENTORY.md#c2-o4)

<a id="ev.malaria-case-who"></a>
### Malaria case (WHO surveillance sense)

*Clinical event · First dictionary* · `ev.malaria-case-who`

Malaria infection in a person whose blood parasites were confirmed by a diagnostic test. Whether symptoms are required depends on the surveillance setting.

**Distinguish** — Clinical malaria (fever plus parasitaemia); a suspected case

Also indexed under · Malaria case (WHO)

Source wording · WHO malaria terminology: "Occurrence of malaria infection in a person in whom the presence of malaria parasites in the blood has been confirmed by a diagnostic test" \[page 5; C2-O1\]

Broader concept · [Malaria](#ev.malaria)

<a id="ev.malaria-rebound"></a>
### Malaria rebound

*Clinical event · First dictionary* · `ev.malaria-rebound`

A period of malaria risk above that of comparable people who never had the intervention, following the end of a time-limited protective intervention.

**Distinguish** — loss or re-acquisition of immunity, which needs its own measurement

Also indexed under · Malaria rebound (WHO)

Source wording · WHO malaria terminology: infection "during a period of increased malaria risk after time-limited protection from malaria", relative to untreated people of the same age and population \[page 16\]

<a id="is.malignancy"></a>
### Malignancy

*Immune state · First dictionary* · `is.malignancy`

Any cancer. The disease and its treatment can each lower immunity, and a source may not say which applies.

**Distinguish** — Healthy, no known immune alteration

- Concept · [MONDO:0004992](https://purl.obolibrary.org/obo/MONDO_0004992) · cancer (2026-12-01, checked 2026-12-27)

Evidence · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [adult-thymus](EVIDENCE.md#adult-thymus) · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [ipi-multiple](EVIDENCE.md#ipi-multiple) · [ipi-urinary](EVIDENCE.md#ipi-urinary) · [ipi-alone-records](EVIDENCE.md#ipi-alone-records) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records)

Prior inventory · [P01-C1](INVENTORY.md#p01-c1)

<a id="cell.mzb"></a>
### Marginal zone B cell

*Cell or cell state · Atlas draft* · `cell.mzb`

A B cell assigned to the splenic marginal zone by its location or a stated marker combination.

**Distinguish** — A study may use a marker-defined population from tissue. The same surface profile in blood is a related observation.

Also indexed under · Splenic marginal zone B cell

- Example · [CL:0000845](https://purl.obolibrary.org/obo/CL_0000845) · marginal zone B cell of spleen (2026-12-22, checked 2026-12-27) · The reference includes anatomical and phenotypic criteria. The atlas also records marker-defined populations without direct localization.

Evidence · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division)

<a id="fn.coat"></a>
### Mark material for uptake

*Function · Atlas draft* · `fn.coat`

Deposit antibodies or complement products that can be recognized by cells that ingest material.

**Distinguish** — Detectable coating may precede binding and engulfment. It cannot establish completion of either step.

Also indexed under · opsonization · opsonisation

Broader concept · [F07](ATLAS.md#f07)

- Concept · [GO:0008228](https://www.ebi.ac.uk/QuickGO/term/GO:0008228) · opsonization (2026-07-26, checked 2026-12-27)

Questions · [Coating and engulfment](ATLAS.md#coat-and-ingest) · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine) · [Antibody function at birth](ATLAS.md#cord-function) · [Which definition makes someone a responder?](ATLAS.md#jak-responses)

Evidence · [dying-coat](EVIDENCE.md#dying-coat) · [pneumo-functional](EVIDENCE.md#pneumo-functional) · [capita-opsonic](EVIDENCE.md#capita-opsonic) · [gbs-activity](EVIDENCE.md#gbs-activity) · [beyond-opa](EVIDENCE.md#beyond-opa)

<a id="read.lineage-estimate"></a>
### Marker-based estimate of a cell population

*Host measurement · Atlas draft* · `read.lineage-estimate`

An estimate of the cells belonging to a lineage based on one or more molecular features.

**Distinguish** — A DNA-based estimate and the fraction staining for a protein can disagree when expression changes or cell definitions differ.

Evidence · [ipex-like-marker](EVIDENCE.md#ipex-like-marker) · [aire-regulators](EVIDENCE.md#aire-regulators)

<a id="pt.marne-cel"></a>
### Marnetegragene autotemcel

*Perturbation · Atlas draft* · `pt.marne-cel`

A treatment using a patient’s own modified blood-forming cells for severe leukocyte adhesion deficiency type I.

**Distinguish** — The treatment course includes conditioning and follow-up care. Before-and-after comparisons reflect changes in care and time as well as the cell product.

Also indexed under · Marne-cel · Kresladi · RP-L201

- Ingredient · [RxNorm:2740382](https://rxnav.nlm.nih.gov/REST/rxcui/2740382/properties.json) · marnetegragene autotemcel (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.marne-cel)

Clinical settings · [Leukocyte adhesion disorders](SETTINGS.md#adhesion)

Questions · [Adhesion markers after treatment](ATLAS.md#adhesion-restoration)

Evidence · [lad-cd18](EVIDENCE.md#lad-cd18) · [lad-cd11a](EVIDENCE.md#lad-cd11a) · [lad-admissions](EVIDENCE.md#lad-admissions)

<a id="cell.mast"></a>
### Mast cell

*Cell or cell state · Atlas draft* · `cell.mast`

A tissue-resident immune cell containing granules that can release mediators during allergic reactions and other tissue responses.

**Distinguish** — An immediate skin reaction also depends on vascular and local tissue properties. It is not a direct cell count.

- Concept · [CL:0000097](https://purl.obolibrary.org/obo/CL_0000097) · mast cell (2026-12-22, checked 2026-12-27)

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response) · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

Evidence · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-inducible](EVIDENCE.md#mast-inducible) · [mast-spontaneous](EVIDENCE.md#mast-spontaneous) · [mast-events](EVIDENCE.md#mast-events) · [mast-phase2](EVIDENCE.md#mast-phase2)

<a id="design.matched"></a>
### Matched case-control comparison

*Design or analysis term · Atlas draft* · `design.matched`

Investigators choose controls to resemble cases on specified features. The resulting comparison depends on how both groups were selected.

**Distinguish** — The fraction of cases in the selected sample is not an estimate of the frequency of disease in the source population.

Also indexed under · Matched case-control study

Evidence · [gbs-matched-a](EVIDENCE.md#gbs-matched-a) · [gbs-matched-b](EVIDENCE.md#gbs-matched-b) · [gbs-surveillance](EVIDENCE.md#gbs-surveillance)

<a id="pt.maternal-flu"></a>
### Maternal influenza vaccination

*Perturbation · Atlas draft* · `pt.maternal-flu`

Vaccination of a pregnant participant with immune and clinical follow-up that may include the infant.

**Distinguish** — Maternal and infant outcomes belong to different people. One birth cohort can contribute to multiple analyses.

Also indexed under · IIV3 in pregnancy

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.maternal-flu)

Clinical settings · [Vaccination in pregnancy and early life](SETTINGS.md#maternal)

Questions · [Influenza antibody in early life](ATLAS.md#placental-influenza) · [Antibody in human milk](ATLAS.md#milk-antibodies)

Evidence · [mali-titer](EVIDENCE.md#mali-titer) · [mali-flu](EVIDENCE.md#mali-flu) · [mali-syndrome](EVIDENCE.md#mali-syndrome) · [nepal-cord](EVIDENCE.md#nepal-cord) · [nepal-flu](EVIDENCE.md#nepal-flu) · [sa-titers](EVIDENCE.md#sa-titers) · [sa-infant](EVIDENCE.md#sa-infant) · [sa-mothers-hiv](EVIDENCE.md#sa-mothers-hiv) · [pooled-flu-pair](EVIDENCE.md#pooled-flu-pair) · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity) · [dhaka-infant](EVIDENCE.md#dhaka-infant) · [dhaka-feeding](EVIDENCE.md#dhaka-feeding) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity) · [sa-fc-disease](EVIDENCE.md#sa-fc-disease)

<a id="pt.maternal-rsv"></a>
### Maternal RSV vaccination

*Perturbation · Atlas draft* · `pt.maternal-rsv`

Vaccination during pregnancy studied through the parent’s immune response and subsequent illness in the infant.

**Distinguish** — An antibody administered directly to an infant is a distinct intervention with a different time origin.

Also indexed under · RSVpreF · MATISSE

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.maternal-rsv)

Clinical settings · [Vaccination in pregnancy and early life](SETTINGS.md#maternal)

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv)

Evidence · [matisse-transfer](EVIDENCE.md#matisse-transfer) · [matisse-maternal](EVIDENCE.md#matisse-maternal) · [matisse-severe-90](EVIDENCE.md#matisse-severe-90) · [matisse-severe-180](EVIDENCE.md#matisse-severe-180) · [matisse-primary](EVIDENCE.md#matisse-primary) · [matisse-primary-severe](EVIDENCE.md#matisse-primary-severe)

<a id="pt.maternal-gbs"></a>
### Maternal vaccination against group B streptococcus

*Perturbation · Atlas draft* · `pt.maternal-gbs`

An investigational immunization during pregnancy evaluated for maternal antibody responses and transfer to the infant.

**Distinguish** — Trials of different formulations and surveillance of naturally acquired antibodies use different populations and answer different questions.

Also indexed under · Maternal GBS vaccine · GBS6

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.maternal-gbs)

Questions · [Antibody function at birth](ATLAS.md#cord-function)

Evidence · [gbs-transfer](EVIDENCE.md#gbs-transfer) · [gbs-persistence](EVIDENCE.md#gbs-persistence) · [gbs-activity](EVIDENCE.md#gbs-activity) · [gbs-six](EVIDENCE.md#gbs-six)

<a id="read.ratio"></a>
### Maternal–infant antibody transfer ratio

*Host measurement · Atlas draft* · `read.ratio`

An infant or cord measurement divided by the corresponding maternal value from a defined time. Check which assay and sampling times were used.

**Distinguish** — A similar ratio can accompany very different absolute levels. An antibody activity ratio and a mass ratio are different.

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv) · [Influenza antibody in early life](ATLAS.md#placental-influenza)

Evidence · [matisse-transfer](EVIDENCE.md#matisse-transfer) · [nepal-cord](EVIDENCE.md#nepal-cord) · [pooled-flu-pair](EVIDENCE.md#pooled-flu-pair) · [gbs-transfer](EVIDENCE.md#gbs-transfer) · [gbs-six](EVIDENCE.md#gbs-six)

<a id="pt.mavorixafor"></a>
### Mavorixafor (CXCR4 antagonist)

*Perturbation · First dictionary* · `pt.mavorixafor`

An oral drug that blocks the chemokine receptor CXCR4 and so releases neutrophils and lymphocytes held in the bone marrow.

**Distinguish** — Granulocyte colony-stimulating factor (G-CSF)

- Ingredient · [RxNorm:2684021](https://rxnav.nlm.nih.gov/REST/rxcui/2684021/properties.json) · mavorixafor (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-pt.mavorixafor)

Clinical settings · [WHIM syndrome](SETTINGS.md#whim)

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

Evidence · [whim-count](EVIDENCE.md#whim-count) · [whim-lymph](EVIDENCE.md#whim-lymph) · [whim-episodes](EVIDENCE.md#whim-episodes) · [whim-score](EVIDENCE.md#whim-score)

Prior inventory · [P01-C3](INVENTORY.md#p01-c3)

<a id="hm.mayo-score"></a>
### Mayo score of ulcerative colitis activity

*Host measurement · First dictionary* · `hm.mayo-score`

A clinical score of ulcerative colitis activity that sums subscores for rectal bleeding, stool frequency, endoscopic findings and the physician's global assessment. Modified and partial versions leave out components.

**Distinguish** — Endoscopic improvement; Histologic remission; stool frequency as part of a definition of C. difficile infection

Also indexed under · Mayo score, modified Mayo score, disease activity

Source wording · VARSITY: four subscores (rectal bleeding, stool frequency, findings on endoscopy, physician's global assessment), total 0 to 12 \[registry\] \| Xu and Xie 2026 Shengjing cohort: "modified Mayo score" at admission; components not listed \[P02-P8\] \| GEMINI programme: "Mayo score" in Table 6 and "Partial Mayo score" in Table 1 (Colombel 2017) \[P02-P12\]

Evidence · [P02-P12](EVIDENCE.md#p02-p12) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal)

Prior inventory · [P02-P8](INVENTORY.md#p02-p8), [P02-P10](INVENTORY.md#p02-p10), [P02-P12](INVENTORY.md#p02-p12)

<a id="event.measles"></a>
### Measles

*Organism or syndrome · Atlas draft* · `event.measles`

A viral illness studied here in relation to prior immune memory and subsequent health after recovery.

**Distinguish** — Having measles, showing a change in a blood marker and developing a later unrelated illness are separate events.

Also indexed under · rubeola

Clinical settings · [Clinical history after measles](SETTINGS.md#post-measles) · [Health care work and community screening](SETTINGS.md#work-outbreak)

Questions · [Breadth of memory after measles](ATLAS.md#post-measles) · [Antibody before and after illness](ATLAS.md#measles-paired)

Evidence · [measles-breadth](EVIDENCE.md#measles-breadth) · [measles-total](EVIDENCE.md#measles-total) · [measles-bcells](EVIDENCE.md#measles-bcells) · [measles-later](EVIDENCE.md#measles-later) · [measles-admission](EVIDENCE.md#measles-admission) · [measles-berlin](EVIDENCE.md#measles-berlin) · [measles-before](EVIDENCE.md#measles-before) · [measles-donors](EVIDENCE.md#measles-donors) · [measles-pairs](EVIDENCE.md#measles-pairs) · [measles-workplace](EVIDENCE.md#measles-workplace) · [measles-convalescent](EVIDENCE.md#measles-convalescent) · [marrow-antigen](EVIDENCE.md#marrow-antigen) · [marrow-repeat](EVIDENCE.md#marrow-repeat)

<a id="pt.mmr"></a>
### Measles, mumps and rubella vaccination

*Perturbation · Atlas draft* · `pt.mmr`

Combined immunization studied here with paired childhood antibody samples.

**Distinguish** — A recently vaccinated child and a child recovering from natural measles have different exposure and sampling histories.

Also indexed under · MMR · MMR vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.mmr)

Questions · [Breadth of memory after measles](ATLAS.md#post-measles)

Evidence · [mmr-breadth](EVIDENCE.md#mmr-breadth)

<a id="read.mrd"></a>
### Measurable residual disease

*Host measurement · Atlas draft* · `read.mrd`

Evidence of persisting malignant cells by a stated test after treatment.

**Distinguish** — A negative result means disease below the method’s detection threshold in a sampled compartment. Later recurrence remains possible.

Also indexed under · MRD · minimal residual disease

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

Evidence · [eliana-response](EVIDENCE.md#eliana-response) · [eliana-relapse](EVIDENCE.md#eliana-relapse)

<a id="read.temperature"></a>
### Measured body temperature

*Host measurement · Atlas draft* · `read.temperature`

The numerical temperature observed at a visit, with the measurement site and time defined by the study.

**Distinguish** — The reading can differ from a report of recent fever. Neither establishes the cause of a fever.

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

Evidence · [uganda-temperature](EVIDENCE.md#uganda-temperature)

<a id="cell.melanocyte"></a>
### Melanocyte

*Cell or cell state · Atlas draft* · `cell.melanocyte`

A pigment-producing cell in skin and other tissues. It can be lost during vitiligo.

**Distinguish** — Visible return of pigment can involve survival, movement and function of cells.

- Concept · [CL:0000148](https://purl.obolibrary.org/obo/CL_0000148) · melanocyte (2026-12-22, checked 2026-12-27)

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

Evidence · [vitiligo-target](EVIDENCE.md#vitiligo-target)

<a id="cell.memory-b"></a>
### Memory B cell

*Cell or cell state · Atlas draft* · `cell.memory-b`

A B cell that persists after an earlier response and can respond again. Studies use surface markers or functional tests to identify these cells.

**Distinguish** — A memory cell measurement differs from the antibody already circulating in serum.

Also indexed under · Memory B lymphocyte

- Concept · [CL:0000787](https://purl.obolibrary.org/obo/CL_0000787) · memory B cell (2026-12-22, checked 2026-12-27)

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation) · [Class switching and selection](ATLAS.md#switch-selection) · [Memory B cells and antibody maturation](ATLAS.md#cd19-selection) · [Expansion and activation in later life](ATLAS.md#older-influenza) · [Persistence in blood](ATLAS.md#b-cell-memory) · [Breadth of memory after measles](ATLAS.md#post-measles) · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort) · [Recall in 22q11.2 deletion syndrome](ATLAS.md#deletion-recall) · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

Evidence · [cvid-memory](EVIDENCE.md#cvid-memory) · [switch-phenotype](EVIDENCE.md#switch-phenotype) · [switch-test](EVIDENCE.md#switch-test) · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [cd40-memory](EVIDENCE.md#cd40-memory) · [measles-bcells](EVIDENCE.md#measles-bcells) · [junju-mbc](EVIDENCE.md#junju-mbc) · [junju-serum](EVIDENCE.md#junju-serum) · [junju-mbc-event](EVIDENCE.md#junju-mbc-event) · [junju-ab-event](EVIDENCE.md#junju-ab-event) · [bela-memory](EVIDENCE.md#bela-memory) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b) · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division) · [cd19-memory](EVIDENCE.md#cd19-memory) · [deletion-memory](EVIDENCE.md#deletion-memory) · [amc-b](EVIDENCE.md#amc-b)

<a id="read.memory-b-fraction"></a>
### Memory B-cell fraction

*Host measurement · Atlas draft* · `read.memory-b-fraction`

Proportion of a specified B-cell population meeting a study’s memory phenotype or antigen-binding criterion.

**Distinguish** — Total, class-switched and antigen-specific memory fractions describe different subsets. Check the reference population for each percentage.

Evidence · [switch-phenotype](EVIDENCE.md#switch-phenotype) · [cd40-memory](EVIDENCE.md#cd40-memory) · [bela-memory](EVIDENCE.md#bela-memory) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [spleen-switch](EVIDENCE.md#spleen-switch)

<a id="cell.memory-t"></a>
### Memory T cell

*Cell or cell state · Atlas draft* · `cell.memory-t`

A T cell that retains features of an earlier response and can participate in a subsequent encounter. Studies distinguish several memory states.

**Distinguish** — A phenotype used to count memory cells does not by itself identify their antigen or show recall in an individual.

Also indexed under · Memory T lymphocyte

- Concept · [CL:0000813](https://purl.obolibrary.org/obo/CL_0000813) · memory T cell (2026-12-22, checked 2026-12-27)

Evidence · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [childhood-memory](EVIDENCE.md#childhood-memory)

<a id="og.meningitis-or-encephalitis"></a>
### Meningitis or encephalitis

*Organism or syndrome · First dictionary* · `og.meningitis-or-encephalitis`

Infection of the membranes around the brain or of the brain itself, counted as a clinical syndrome.

Evidence · [cart-infections-late](EVIDENCE.md#cart-infections-late) · [sickle-ipd](EVIDENCE.md#sickle-ipd)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P16](INVENTORY.md#p05-p16)

<a id="event.meningococcal"></a>
### Meningococcal disease

*Organism or syndrome · Atlas draft* · `event.meningococcal`

Illness due to Neisseria meningitidis. Surveillance can include bloodstream disease with or without meningitis.

**Distinguish** — A case series lacks the denominator of all people followed or exposed.

Also indexed under · Neisseria meningitidis · meningococcemia

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement) · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

Evidence · [c5-us-history](EVIDENCE.md#c5-us-history) · [c5-global](EVIDENCE.md#c5-global) · [menc-breakthrough](EVIDENCE.md#menc-breakthrough) · [menc-recall](EVIDENCE.md#menc-recall)

<a id="pt.menc"></a>
### Meningococcal serogroup C immunization

*Perturbation · Atlas draft* · `pt.menc`

A vaccine exposure used in studies of antibody persistence and recall. Prior conjugate priming and later test immunization have different roles.

**Distinguish** — A response measured in convalescence does not represent the pre-illness level.

Also indexed under · MenC vaccine · MCC vaccine

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.menc)

Clinical settings · [Longer observation after vaccination](SETTINGS.md#vaccine-time)

Questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

Evidence · [menc-child](EVIDENCE.md#menc-child) · [menc-adolescent](EVIDENCE.md#menc-adolescent) · [menc-breakthrough](EVIDENCE.md#menc-breakthrough) · [menc-recall](EVIDENCE.md#menc-recall)

<a id="pt.meningococcal"></a>
### Meningococcal vaccination

*Perturbation · Atlas draft* · `pt.meningococcal`

An immune probe using meningococcal antigens. The study defines which antibody response to measure.

**Distinguish** — A binding antibody response to vaccination and a clinical diagnosis concern distinct outcomes. Vaccine formulations can differ.

Also indexed under · Meningococcal vaccine

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.meningococcal)

Questions · [Two vaccine probes during treatment](ATLAS.md#tralo-vaccines)

Evidence · [tralo-mening](EVIDENCE.md#tralo-mening) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary)

<a id="site.mln"></a>
### Mesenteric lymph node

*Tissue or compartment · Atlas draft* · `site.mln`

A lymph node in the tissues supporting the bowel, receiving lymph from the intestinal region.

**Distinguish** — Cells sampled from a draining node and cells remaining in the bowel wall need not have the same composition.

Also indexed under · MLN

- Concept · [UBERON:0002509](https://purl.obolibrary.org/obo/UBERON_0002509) · mesenteric lymph node (2026-11-05, checked 2026-12-27)

Evidence · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity)

<a id="pt.methotrexate"></a>
### Methotrexate treatment

*Perturbation · Atlas draft* · `pt.methotrexate`

Exposure to methotrexate for control of an inflammatory condition in these comparisons. Some studies assigned a temporary interruption around vaccination.

**Distinguish** — A planned pause differs from a self-reported interruption. The vaccine response and control of the underlying condition require separate observations.

Also indexed under · MTX

- Ingredient · [RxNorm:6851](https://rxnav.nlm.nih.gov/REST/rxcui/6851/properties.json) · methotrexate (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-pt.methotrexate)

Clinical settings · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing) · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response) · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [ra-new](EVIDENCE.md#ra-new) · [ad-records](EVIDENCE.md#ad-records) · [vroom-interim](EVIDENCE.md#vroom-interim) · [vroom-binding](EVIDENCE.md#vroom-binding) · [vroom-later](EVIDENCE.md#vroom-later) · [vroom-activity](EVIDENCE.md#vroom-activity) · [vroom-flare](EVIDENCE.md#vroom-flare) · [vroom-infections](EVIDENCE.md#vroom-infections) · [vroom-hospital](EVIDENCE.md#vroom-hospital) · [berlin-activity](EVIDENCE.md#berlin-activity) · [rheum-conversion](EVIDENCE.md#rheum-conversion) · [rheum-activity](EVIDENCE.md#rheum-activity) · [ana-joints](EVIDENCE.md#ana-joints) · [ana-esr](EVIDENCE.md#ana-esr) · [ana-response](EVIDENCE.md#ana-response) · [ana-infections](EVIDENCE.md#ana-infections) · [ana-severe](EVIDENCE.md#ana-severe) · [ambition-response](EVIDENCE.md#ambition-response) · [ambition-swollen](EVIDENCE.md#ambition-swollen) · [ambition-pain](EVIDENCE.md#ambition-pain) · [ambition-crp](EVIDENCE.md#ambition-crp) · [ambition-infection](EVIDENCE.md#ambition-infection) · [ambition-serious](EVIDENCE.md#ambition-serious) · [visara-ppv](EVIDENCE.md#visara-ppv) · [visara-tt](EVIDENCE.md#visara-tt) · [visara-sinus](EVIDENCE.md#visara-sinus) · [psa-vaccine](EVIDENCE.md#psa-vaccine) · [balance-pcv](EVIDENCE.md#balance-pcv) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-tt](EVIDENCE.md#beyond-tt) · [beyond-opa](EVIDENCE.md#beyond-opa) · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-start-flu](EVIDENCE.md#tofa-start-flu) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv) · [tofa-continue-flu](EVIDENCE.md#tofa-continue-flu) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

<a id="drug.methylprednisolone"></a>
### Methylprednisolone

*Perturbation · Atlas draft* · `drug.methylprednisolone`

A glucocorticoid studied for its effects on inflammation during illness.

**Distinguish** — Different steroids, clinical indications and enrolled populations limit comparisons across trials.

- Ingredient · [RxNorm:6902](https://rxnav.nlm.nih.gov/REST/rxcui/6902/properties.json) · methylprednisolone (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-drug.methylprednisolone)

Clinical settings · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course)

Evidence · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [metcovid-injury](EVIDENCE.md#metcovid-injury) · [metcovid-survival](EVIDENCE.md#metcovid-survival) · [metcovid-volume](EVIDENCE.md#metcovid-volume)

<a id="state.mkd"></a>
### Mevalonate kinase deficiency

*Immune state · Atlas draft* · `state.mkd`

An inborn disorder in which recurrent inflammatory episodes can occur. Periodic fever trials select a particular clinical spectrum.

**Distinguish** — Do not pool results with those of other inherited fevers solely because they have similar symptoms.

Also indexed under · MKD · HIDS

- Concept · [MONDO:0017708](https://purl.obolibrary.org/obo/MONDO_0017708) · mevalonate kinase deficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Autoinflammatory disorders](CONDITIONS.md#dx-state.mkd)

Clinical settings · [Inherited autoinflammatory syndromes](SETTINGS.md#periodic-fever)

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

Evidence · [mkd-control](EVIDENCE.md#mkd-control) · [mkd-infections](EVIDENCE.md#mkd-infections)

<a id="pt.mf59"></a>
### MF59-adjuvanted influenza vaccination

*Perturbation · Atlas draft* · `pt.mf59`

Immunization with an influenza vaccine containing an oil-in-water adjuvant intended to enhance the immune response.

**Distinguish** — Comparisons with another active vaccine estimate relative efficacy. They do not measure efficacy against no vaccination.

Also indexed under · MF59 · Adjuvanted influenza vaccine

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.mf59)

Clinical settings · [Solid organ transplantation and respiratory illness](SETTINGS.md#organ) · [Seasonal vaccination across age groups](SETTINGS.md#influenza-vaccine)

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu)

Evidence · [mf-first](EVIDENCE.md#mf-first) · [mf-second](EVIDENCE.md#mf-second) · [mf-all](EVIDENCE.md#mf-all) · [mf-cases](EVIDENCE.md#mf-cases) · [mf-young](EVIDENCE.md#mf-young) · [mf-relative](EVIDENCE.md#mf-relative) · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-symptoms](EVIDENCE.md#sot-flu-symptoms) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit)

<a id="mol.mhcii"></a>
### MHC class II

*Molecule or complex · Atlas draft* · `mol.mhcii`

Cell-surface molecules that can display peptides for recognition by CD4 T cells. Human examples include HLA-DQ molecules.

**Distinguish** — Surface expression, display of a particular peptide and successful T-cell activation require separate evidence.

Also indexed under · MHC-II · MHCII · HLA class II · Major histocompatibility complex class II · HLA-DQ

- Concept · [GO:0042613](https://www.ebi.ac.uk/QuickGO/term/GO:0042613) · MHC class II protein complex (2026-07-26, checked 2026-12-27)

Questions · [Antigen display and recognition](ATLAS.md#antigen-display)

Evidence · [gut-activation](EVIDENCE.md#gut-activation) · [gut-display](EVIDENCE.md#gut-display) · [gut-machinery](EVIDENCE.md#gut-machinery) · [mhc-pneumonia](EVIDENCE.md#mhc-pneumonia) · [epidermal-contact](EVIDENCE.md#epidermal-contact)

<a id="state.mhc-def"></a>
### MHC class II deficiency

*Immune state · Atlas draft* · `state.mhc-def`

An inherited disorder with impaired expression of class II antigen-presenting molecules across multiple cell populations.

**Distinguish** — The systemic disorder is distinct from an assay of one peptide in one cell type.

Also indexed under · MHC-II deficiency · Bare lymphocyte syndrome type II

- Concept · [MONDO:0008855](https://purl.obolibrary.org/obo/MONDO_0008855) · MHC class II deficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Combined immune deficiencies](CONDITIONS.md#dx-state.mhc-def)

Clinical settings · [Deficient expression of MHC class II](SETTINGS.md#presentation)

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Class II function after transplantation](ATLAS.md#class-ii-recovery)

Evidence · [mhc-pneumonia](EVIDENCE.md#mhc-pneumonia) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [mhc-initial](EVIDENCE.md#mhc-initial) · [mhc-transplant](EVIDENCE.md#mhc-transplant) · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [mhc-immunity](EVIDENCE.md#mhc-immunity) · [mhc-survivors](EVIDENCE.md#mhc-survivors)

<a id="ev.mild-infection"></a>
### Mild infectious event

*Clinical event · First dictionary* · `ev.mild-infection`

An infectious event that the source grades as mild, as against severe, without stating the grading criteria.

**Distinguish** — Serious, severe or major infection; Oral infectious event; Person with at least one event

Also indexed under · Severe, mild and oral infectious events

Source wording · FRENCH-SCN-REGISTRY: class used by the registry; definition not in the abstract \[P01-P4\]

Broader concept · [Any infection](#ev.infection-any)

Evidence · [french-episodes](EVIDENCE.md#french-episodes)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4)

<a id="da.modified-total-vaccinated-cohort"></a>
### Modified total vaccinated cohort

*Design or analysis term · First dictionary* · `da.modified-total-vaccinated-cohort`

An efficacy analysis set limited to participants who received every dose of the assigned product and had no case of the disease before a set time after the last dose.

**Distinguish** — Total vaccinated cohort; Per-protocol immunogenicity cohort

Source wording · ZOE-HSCT: received both doses of the assigned product and had no confirmed zoster before 1 month after dose 2 \[P04-P1\]

Questions · [Who counts as a case?](ATLAS.md#zoster-populations)

Evidence · [P04-P1](EVIDENCE.md#p04-p1) · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-review](EVIDENCE.md#zoe-review) · [zoe-neuralgia](EVIDENCE.md#zoe-neuralgia) · [zoe-admissions](EVIDENCE.md#zoe-admissions) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-fifty](EVIDENCE.md#zoe-fifty) · [zoe-seventy](EVIDENCE.md#zoe-seventy)

Prior inventory · [P04-P1](INVENTORY.md#p04-p1), [P04-P2](INVENTORY.md#p04-p2), [P04-P3](INVENTORY.md#p04-p3), [P04-P4](INVENTORY.md#p04-p4), [P04-P6](INVENTORY.md#p04-p6), [P04-P7](INVENTORY.md#p04-p7), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4)

<a id="fn.checkpoint"></a>
### Modulate activation through inhibitory receptors

*Function · Atlas draft* · `fn.checkpoint`

Adjust the magnitude and duration of a lymphocyte response through inhibitory receptor signals.

**Distinguish** — Receptor expression, interrupted signaling, clinical immune toxicity and infection during treatment for that toxicity require different observations.

Broader concept · [F11](ATLAS.md#f11)

- Related process · [GO:0050868](https://www.ebi.ac.uk/QuickGO/term/GO:0050868) · negative regulation of T cell activation (2026-07-26, checked 2026-12-27) · The process covers several inhibitory routes and is specific to T cells.

Questions · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis) · [Cell changes and cancer treatment courses](ATLAS.md#checkpoint-courses)

Evidence · [ipi-icos](EVIDENCE.md#ipi-icos) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [ipi-multiple](EVIDENCE.md#ipi-multiple)

<a id="og.molluscum-contagiosum"></a>
### Molluscum contagiosum

*Organism or syndrome · First dictionary* · `og.molluscum-contagiosum`

A skin infection with a poxvirus that gives small raised lesions, reported in trials as a coded adverse-event term.

Evidence · [peds-terms](EVIDENCE.md#peds-terms) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms)

Prior inventory · [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17)

<a id="cell.monocyte"></a>
### Monocyte

*Cell or cell state · Atlas draft* · `cell.monocyte`

A circulating myeloid cell. Blood subsets can differ in how long they circulate and how they change during inflammation.

**Distinguish** — A blood monocyte and a tissue macrophage are distinct sampling populations.

Also indexed under · Classical monocyte · Nonclassical monocyte

- Concept · [CL:0000576](https://purl.obolibrary.org/obo/CL_0000576) · monocyte (2026-12-22, checked 2026-12-27)

Questions · [Cell turnover](ATLAS.md#cell-turnover) · [Sensing a change in temperature](ATLAS.md#cold-sensing) · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution) · [Monocyte class II expression](ATLAS.md#monocyte-expression)

Evidence · [monocyte-return](EVIDENCE.md#monocyte-return) · [cold-secretion](EVIDENCE.md#cold-secretion) · [skin-monocytes](EVIDENCE.md#skin-monocytes) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [resection-tnf](EVIDENCE.md#resection-tnf) · [resection-il6](EVIDENCE.md#resection-il6) · [urate-monocytes](EVIDENCE.md#urate-monocytes) · [exercise-monocytes](EVIDENCE.md#exercise-monocytes) · [gm-expression](EVIDENCE.md#gm-expression) · [gm-ventilation](EVIDENCE.md#gm-ventilation) · [neonatal-display](EVIDENCE.md#neonatal-display) · [ureca-transcript](EVIDENCE.md#ureca-transcript) · [ureca-colds](EVIDENCE.md#ureca-colds) · [macrophage-sites](EVIDENCE.md#macrophage-sites) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [ifnb-variation](EVIDENCE.md#ifnb-variation) · [hfgp-groups](EVIDENCE.md#hfgp-groups) · [skin-composition](EVIDENCE.md#skin-composition) · [critical-monocytes](EVIDENCE.md#critical-monocytes)

<a id="site.cilia"></a>
### Motile airway cilia

*Tissue or compartment · Atlas draft* · `site.cilia`

Structures on the surface of airway cells that move in a coordinated way to transport mucus.

**Distinguish** — Transport also depends on the properties of airway secretions and cough.

- Broader category · [GO:0031514](https://www.ebi.ac.uk/QuickGO/term/GO:0031514) · motile cilium (2026-07-26, checked 2026-12-27) · The atlas entry concerns motile cilia in the airway.

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

Evidence · [cilia-function](EVIDENCE.md#cilia-function) · [cilia-exacerbations](EVIDENCE.md#cilia-exacerbations)

<a id="fn.circulate"></a>
### Move cells between blood and tissues

*Function · Atlas draft* · `fn.circulate`

Change the distribution of immune cells among blood, lymphoid organs and other sites.

**Distinguish** — A changing blood count cannot identify a destination or distinguish redistribution from cell loss.

Broader concept · [F04](ATLAS.md#f04)

- Related process · [GO:0050900](https://www.ebi.ac.uk/QuickGO/term/GO:0050900) · leukocyte migration (2026-07-26, checked 2026-12-27) · The atlas distinguishes movement between blood and tissue from changes in cell number.

Questions · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes) · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution) · [Immune cells in the colon](ATLAS.md#gut-trafficking)

Evidence · [informs-count](EVIDENCE.md#informs-count) · [informs-all](EVIDENCE.md#informs-all) · [informs-respiratory](EVIDENCE.md#informs-respiratory) · [informs-steroids](EVIDENCE.md#informs-steroids) · [fingolimod-return](EVIDENCE.md#fingolimod-return) · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [exercise-monocytes](EVIDENCE.md#exercise-monocytes)

<a id="fn.clear-surfaces"></a>
### Move material along a surface

*Function · Atlas draft* · `fn.clear-surfaces`

Use coordinated transport of mucus to move trapped material along an epithelial surface.

**Distinguish** — Transport, airflow and the frequency of symptomatic exacerbations measure different properties.

Broader concept · [F02](ATLAS.md#f02)

- Concept · [GO:0120197](https://www.ebi.ac.uk/QuickGO/term/GO:0120197) · mucociliary clearance (2026-07-26, checked 2026-12-27)

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Ciliary transport](ATLAS.md#ciliary-transport) · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [airway-transport](EVIDENCE.md#airway-transport) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-correlation](EVIDENCE.md#cftr-correlation)

<a id="event.mucosal-candida"></a>
### Mucosal Candida disease

*Clinical event · Atlas draft* · `event.mucosal-candida`

Candida disease affecting a mucosal surface such as the mouth or throat. The record specifies whether disease was persistent or recurrent.

**Distinguish** — Clinical examination, coding and history capture different events. An oral diagnosis does not establish systemic disease.

Also indexed under · Oropharyngeal candidiasis

Evidence · [apeced-exceptions](EVIDENCE.md#apeced-exceptions) · [apeced-cmc](EVIDENCE.md#apeced-cmc) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort) · [saliva-disease](EVIDENCE.md#saliva-disease)

<a id="hm.mucosal-healing-composite"></a>
### Mucosal healing, histologic plus endoscopic composite

*Host measurement · First dictionary* · `hm.mucosal-healing-composite`

A composite outcome met only when both the histologic and the endoscopic criteria for improvement are met.

**Distinguish** — Endoscopic improvement; Histologic remission

Also indexed under · Endoscopic improvement, "mucosal healing"

Source wording · VARSITY: "mucosal healing" as a composite of histologic plus endoscopic improvement (Peyrin-Biroulet 2021) \[P02-H2\]

Questions · [What counts as mucosal healing?](ATLAS.md#crohn-monitoring)

Evidence · [varsity-both](EVIDENCE.md#varsity-both)

Prior inventory · [P02-H2](INVENTORY.md#p02-h2)

<a id="read.mucus"></a>
### Mucus clearance

*Host measurement · Atlas draft* · `read.mucus`

Movement of material along an airway surface over a specified observation period.

**Distinguish** — Airflow measurements, detection on a swab and an exacerbation are separate endpoints.

Also indexed under · Mucociliary clearance

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Ciliary transport](ATLAS.md#ciliary-transport) · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [airway-transport](EVIDENCE.md#airway-transport) · [cilia-function](EVIDENCE.md#cilia-function) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-correlation](EVIDENCE.md#cftr-correlation)

<a id="is.multiple-myeloma"></a>
### Multiple myeloma

*Immune state · First dictionary* · `is.multiple-myeloma`

A malignancy of plasma cells, in which production of normal antibodies is commonly reduced.

**Distinguish** — Hypogammaglobulinaemia

Broader concept · [Haematological malignancy](#is.haematological-malignancy)

- Concept · [MONDO:0009693](https://purl.obolibrary.org/obo/MONDO_0009693) · plasma cell myeloma (2026-12-01, checked 2026-12-27) · Human plasma cell myeloma.

Clinical settings · [Myeloma and broader blood cancer studies](SETTINGS.md#myeloma) · [Mucosal injury during intensive treatment](SETTINGS.md#conditioning) · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Questions · [Replacement in myeloma](ATLAS.md#myeloma-replacement)

Evidence · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [myeloma-serious](EVIDENCE.md#myeloma-serious) · [myeloma-invasive](EVIDENCE.md#myeloma-invasive) · [myeloma-cohort-response](EVIDENCE.md#myeloma-cohort-response) · [myeloma-cohort-stage](EVIDENCE.md#myeloma-cohort-stage) · [pal-myeloma](EVIDENCE.md#pal-myeloma) · [pal-fever](EVIDENCE.md#pal-fever) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier)

Prior inventory · [P04-P7](INVENTORY.md#p04-p7), [P04-H4](INVENTORY.md#p04-h4), [P05-P13](INVENTORY.md#p05-p13), [P05-P15](INVENTORY.md#p05-p15)

<a id="state.ms"></a>
### Multiple sclerosis

*Immune state · Atlas draft* · `state.ms`

A chronic immune-mediated disorder of the central nervous system. Its clinical form and disability level can affect comparisons between treatment groups.

**Distinguish** — Underlying disease, treatment exposure and measured antibody concentrations must be recorded separately.

Also indexed under · MS · Relapsing multiple sclerosis

- Concept · [MONDO:0005301](https://purl.obolibrary.org/obo/MONDO_0005301) · multiple sclerosis (2026-12-01, checked 2026-12-27)

Clinical settings · [Maintenance treatment for multiple sclerosis](SETTINGS.md#ms-treatment)

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal) · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes) · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

Evidence · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [ms-polysaccharide](EVIDENCE.md#ms-polysaccharide) · [ms-serious](EVIDENCE.md#ms-serious) · [ms-ig](EVIDENCE.md#ms-ig) · [informs-count](EVIDENCE.md#informs-count) · [informs-all](EVIDENCE.md#informs-all) · [informs-respiratory](EVIDENCE.md#informs-respiratory) · [informs-steroids](EVIDENCE.md#informs-steroids) · [fingolimod-return](EVIDENCE.md#fingolimod-return) · [fingolimod-synthesis](EVIDENCE.md#fingolimod-synthesis) · [adult-rte](EVIDENCE.md#adult-rte) · [adult-fever](EVIDENCE.md#adult-fever) · [adult-overlap](EVIDENCE.md#adult-overlap) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes)

<a id="og.mumps"></a>
### Mumps

*Organism or syndrome · Atlas draft* · `og.mumps`

A viral illness that can involve the salivary glands and other organs.

**Distinguish** — An assay targeting mumps antigens is a measure of immune recognition. It does not document new illness.

Also indexed under · Mumps virus

Evidence · [marrow-antigen](EVIDENCE.md#marrow-antigen)

<a id="og.mycobacterium-tuberculosis"></a>
### Mycobacterium tuberculosis

*Organism or syndrome · First dictionary* · `og.mycobacterium-tuberculosis`

The bacterium that causes tuberculosis. It can persist in the body for years without causing disease.

**Distinguish** — Non-tuberculous mycobacteria

Evidence · [tb-incident](EVIDENCE.md#tb-incident) · [tb-era](EVIDENCE.md#tb-era) · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [blantyre-imaging](EVIDENCE.md#blantyre-imaging) · [blantyre-average](EVIDENCE.md#blantyre-average) · [blantyre-individual](EVIDENCE.md#blantyre-individual) · [uganda-walk](EVIDENCE.md#uganda-walk) · [uganda-symptoms](EVIDENCE.md#uganda-symptoms)

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O2](INVENTORY.md#c3-o2), [C3-O4](INVENTORY.md#c3-o4), [H2-O1](INVENTORY.md#h2-o1)

<a id="da.mycologic-evidence"></a>
### Mycologic evidence

*Design or analysis term · First dictionary* · `da.mycologic-evidence`

Laboratory findings that indicate a fungus, from culture or microscopy of non-sterile samples or from antigen or nucleic acid tests, used as one element of a case definition. Not proof of tissue invasion.

**Distinguish** — proof of tissue invasion; a test whose sensitivity is unaffected by antifungal exposure; Proven invasive fungal disease

Source wording · EORTC-MSG-CONSENSUS: for mold disease: culture or microscopy of respiratory samples, galactomannan antigen, Aspergillus PCR \[C1-O3\]

Prior inventory · [C1-O3](INVENTORY.md#c1-o3)

<a id="drug.mmf"></a>
### Mycophenolate mofetil

*Perturbation · Atlas draft* · `drug.mmf`

A prodrug of mycophenolic acid used in regimens to prevent graft rejection.

**Distinguish** — Stopping one drug after transplantation changes the combination. A short interruption near vaccination tests a different question from sustained withdrawal.

Also indexed under · MMF

- Ingredient · [RxNorm:68149](https://rxnav.nlm.nih.gov/REST/rxcui/68149/properties.json) · mycophenolate mofetil (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.mmf)

Clinical settings · [Maintenance treatment after kidney transplantation](SETTINGS.md#kidney-care)

Questions · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes)

Evidence · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-courses](EVIDENCE.md#tac-courses) · [tac-cmv](EVIDENCE.md#tac-cmv) · [tac-use](EVIDENCE.md#tac-use) · [tac-mortality](EVIDENCE.md#tac-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths) · [recovac-positive](EVIDENCE.md#recovac-positive) · [recovac-new](EVIDENCE.md#recovac-new)

<a id="drug.mpa"></a>
### Mycophenolic acid

*Perturbation · Atlas draft* · `drug.mpa`

An inhibitor of purine synthesis used in maintenance therapy. Some trials studied mycophenolate sodium, while others grouped different formulations by their active moiety.

**Distinguish** — Check which formulation was assigned or continued. Mycophenolate mofetil is a prodrug and has its own entry.

Also indexed under · Mycophenolate sodium · MPA

- Ingredient · [RxNorm:7145](https://rxnav.nlm.nih.gov/REST/rxcui/7145/properties.json) · mycophenolic acid (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.mpa)

Clinical settings · [Kidney graft regimens and the definition of infection](SETTINGS.md#transform) · [Maintenance therapy and CMV after kidney transplantation](SETTINGS.md#organ-regimen)

Questions · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting) · [Detection and injury in the graft](ATLAS.md#bk-organ) · [A cell count, a first response and recall](ATLAS.md#transplant-probes) · [A treatment name across three transplant studies](ATLAS.md#graft-regimen)

Evidence · [srl-antigen](EVIDENCE.md#srl-antigen) · [recovac-positive](EVIDENCE.md#recovac-positive) · [recovac-new](EVIDENCE.md#recovac-new) · [amc-b](EVIDENCE.md#amc-b) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells) · [transform-dsa](EVIDENCE.md#transform-dsa) · [transform-new](EVIDENCE.md#transform-new) · [transform-on](EVIDENCE.md#transform-on) · [transform-stop](EVIDENCE.md#transform-stop) · [transform-all](EVIDENCE.md#transform-all) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [transform-fungal](EVIDENCE.md#transform-fungal) · [transform-viral](EVIDENCE.md#transform-viral) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-biopsy](EVIDENCE.md#transform-biopsy) · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome) · [transform-bk-any](EVIDENCE.md#transform-bk-any) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs)

<a id="cell.myeloid-progenitor"></a>
### Myeloid progenitor

*Cell or cell state · Atlas draft* · `cell.myeloid-progenitor`

A developing blood cell with capacity to give rise to cells of the myeloid lineages.

**Distinguish** — A progenitor in tissue differs from a mature cell counted in blood. Transcriptional classification alone does not prove its fate.

Also indexed under · Myeloid precursor

- Concept · [CL:0000839](https://purl.obolibrary.org/obo/CL_0000839) · myeloid lineage restricted progenitor cell (2026-12-22, checked 2026-12-27)

Evidence · [prenatal-supply](EVIDENCE.md#prenatal-supply) · [femur-map](EVIDENCE.md#femur-map)

<a id="cell.mdsc"></a>
### Myeloid-derived suppressor cells

*Cell or cell state · Atlas draft* · `cell.mdsc`

A heterogeneous group of myeloid cells studied for their capacity to reduce other cells’ responses. Clinical studies often first count cells with a specified set of markers.

**Distinguish** — Marker-defined abundance and suppressive function measured in an assay should be reported separately. Cells from people without sepsis can also show suppression in these comparisons.

Also indexed under · MDSC · Myeloid-derived suppressor cell

- Concept · [CL:0000889](https://purl.obolibrary.org/obo/CL_0000889) · myeloid suppressor cell (2026-12-22, checked 2026-12-27) · The class describes suppressive capacity. In the cohort, cell surface features defined the count and a smaller functional comparison measured suppression.

Questions · [Regulation during critical illness](ATLAS.md#regulation-in-icu)

Evidence · [icu-myeloid-time](EVIDENCE.md#icu-myeloid-time) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness)

<a id="cell.naive"></a>
### Naive T cell

*Cell or cell state · Atlas draft* · `cell.naive`

A mature T cell without prior activation by its cognate antigen. Studies often infer this state using a combination of markers.

**Distinguish** — A naive phenotype by itself does not date exit from the thymus or prove the absence of previous cell division.

- Concept · [CL:0000898](https://purl.obolibrary.org/obo/CL_0000898) · naive T cell (2026-12-22, checked 2026-12-27)

Questions · [New T cells and survival](ATLAS.md#thymus-replacement) · [Thymic output after early surgery](ATLAS.md#thymic-selection)

Evidence · [thymus-late](EVIDENCE.md#thymus-late) · [measles-bcells](EVIDENCE.md#measles-bcells) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-age](EVIDENCE.md#thymus-age) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [adult-rte](EVIDENCE.md#adult-rte) · [adult-thymus](EVIDENCE.md#adult-thymus) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [adult-overlap](EVIDENCE.md#adult-overlap) · [il2-proliferation](EVIDENCE.md#il2-proliferation) · [il2-selected](EVIDENCE.md#il2-selected) · [zoe-clones](EVIDENCE.md#zoe-clones)

<a id="read.nasal"></a>
### Nasal symptom score

*Host measurement · Atlas draft* · `read.nasal`

A study-defined summary of nasal symptoms following exposure or during daily activities.

**Distinguish** — A response after a controlled nasal assessment is distinct from seasonal symptom burden, medication use or airflow.

Also indexed under · TNSS

Questions · [Allergic responses across tissues](ATLAS.md#grass-pollen)

Evidence · [grass-nose](EVIDENCE.md#grass-nose) · [grass-pediatric](EVIDENCE.md#grass-pediatric)

<a id="event.nasopharyngitis"></a>
### Nasopharyngitis

*Organism or syndrome · Atlas draft* · `event.nasopharyngitis`

A syndrome of upper airway inflammation often recorded as an adverse event in treatment studies.

**Distinguish** — The name alone neither assigns an organism nor confirms a new infection.

Questions · [Allergy, airflow and recorded illness](ATLAS.md#rhinitis-outcomes)

Evidence · [vitiligo-nose](EVIDENCE.md#vitiligo-nose) · [lilac-registry](EVIDENCE.md#lilac-registry) · [hae-respiratory](EVIDENCE.md#hae-respiratory) · [hae-rhinitis](EVIDENCE.md#hae-rhinitis) · [petite-nose](EVIDENCE.md#petite-nose) · [gap-nose](EVIDENCE.md#gap-nose) · [stardust-respiratory](EVIDENCE.md#stardust-respiratory)

<a id="da.natural-history-period"></a>
### Natural history period

*Design or analysis term · First dictionary* · `da.natural-history-period`

Person-time during which people with a condition were followed without the treatment of interest, used as the untreated reference.

**Distinguish** — time before diagnosis; time off treatment after a treated period

Source wording · FRENCH-SCN-REGISTRY: person-time without G-CSF \[P01-P4\]

Evidence · [french-episodes](EVIDENCE.md#french-episodes)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4), [P04-P5](INVENTORY.md#p04-p5)

<a id="cell.nk"></a>
### Natural killer cell

*Cell or cell state · Atlas draft* · `cell.nk`

A lymphocyte whose activities include killing altered cells and producing cytokines. These activities can recover on different schedules.

**Distinguish** — Granule release, target lysis and cytokine production are distinct assays.

Also indexed under · NK · NK cell

- Concept · [CL:0000623](https://purl.obolibrary.org/obo/CL_0000623) · natural killer cell (2026-12-22, checked 2026-12-27)

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution) · [Natural killer cell recovery](ATLAS.md#nk-recovery) · [Delivery and target loss](ATLAS.md#granule-release) · [Antibodies and effector cells](ATLAS.md#antibody-effector)

Evidence · [nk-lysis](EVIDENCE.md#nk-lysis) · [nk-release](EVIDENCE.md#nk-release) · [nk-cytokine](EVIDENCE.md#nk-cytokine) · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [hlh-release](EVIDENCE.md#hlh-release) · [hlh-assays](EVIDENCE.md#hlh-assays) · [adcc-older](EVIDENCE.md#adcc-older) · [adcc-household-test](EVIDENCE.md#adcc-household-test) · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [decidua-pairs](EVIDENCE.md#decidua-pairs) · [decidua-share](EVIDENCE.md#decidua-share) · [decidua-granules](EVIDENCE.md#decidua-granules) · [decidua-release](EVIDENCE.md#decidua-release) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers)

<a id="event.neurologic-sequelae"></a>
### Neurological or hearing impairment after illness

*Clinical event · Atlas draft* · `event.neurologic-sequelae`

A neurological or auditory deficit assessed after acute illness by examination, testing or clinical review.

**Distinguish** — Hearing is one component of a broader outcome. Severity, timing and the fraction tested can change the reported frequency.

Evidence · [meningitis-late](EVIDENCE.md#meningitis-late) · [meningitis-audio](EVIDENCE.md#meningitis-audio) · [meningitis-survivors](EVIDENCE.md#meningitis-survivors)

<a id="cell.neutrophil"></a>
### Neutrophil

*Cell or cell state · Atlas draft* · `cell.neutrophil`

A granulocyte found in blood and at sites of inflammation. Its abundance, movement and activity can be measured separately.

**Distinguish** — A circulating count cannot determine tissue recruitment or performance per cell.

Also indexed under · Polymorphonuclear neutrophil · PMN

- Concept · [CL:0000775](https://purl.obolibrary.org/obo/CL_0000775) · neutrophil (2026-12-22, checked 2026-12-27)

Questions · [Circulating neutrophils](ATLAS.md#neutrophil-supply) · [Neutrophils and the mouth](ATLAS.md#neutrophil-oral) · [Cell turnover](ATLAS.md#cell-turnover) · [Cell responses after injury](ATLAS.md#trauma-response) · [Recruitment into tissue](ATLAS.md#cell-recruitment) · [Movement, blood counts and a changing history](ATLAS.md#adhesion-history) · [Local signals and cell arrival](ATLAS.md#local-signals) · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation) · [Patient cells and donor cells](ATLAS.md#cirrhosis-uptake) · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

Evidence · [P01-H2](EVIDENCE.md#p01-h2) · [P01-P1](EVIDENCE.md#p01-p1) · [P01-H6](EVIDENCE.md#p01-h6) · [P01-P6](EVIDENCE.md#p01-p6) · [turnover-mean](EVIDENCE.md#turnover-mean) · [turnover-half](EVIDENCE.md#turnover-half) · [skin-neutrophils](EVIDENCE.md#skin-neutrophils) · [lad-count](EVIDENCE.md#lad-count) · [whim-count](EVIDENCE.md#whim-count) · [tc-grade4](EVIDENCE.md#tc-grade4) · [bsi-duration](EVIDENCE.md#bsi-duration) · [resection-uptake](EVIDENCE.md#resection-uptake) · [lad2-skin](EVIDENCE.md#lad2-skin) · [lad2-kinetics](EVIDENCE.md#lad2-kinetics) · [skin-eotaxin](EVIDENCE.md#skin-eotaxin) · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) · [dying-coat](EVIDENCE.md#dying-coat) · [dying-uptake](EVIDENCE.md#dying-uptake) · [cgd-residual](EVIDENCE.md#cgd-residual) · [skin-age-clearance](EVIDENCE.md#skin-age-clearance) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake) · [step-cells](EVIDENCE.md#step-cells) · [neutrophil-acute-turnover](EVIDENCE.md#neutrophil-acute-turnover) · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [cord-neutrophils](EVIDENCE.md#cord-neutrophils) · [ulcer-neutrophils](EVIDENCE.md#ulcer-neutrophils) · [ulcer-elastase](EVIDENCE.md#ulcer-elastase) · [dale-response](EVIDENCE.md#dale-response) · [dale-marrow](EVIDENCE.md#dale-marrow) · [marrow-transit](EVIDENCE.md#marrow-transit) · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [french-episodes](EVIDENCE.md#french-episodes) · [french-sepsis](EVIDENCE.md#french-sepsis) · [french-adults](EVIDENCE.md#french-adults) · [scn-plasma](EVIDENCE.md#scn-plasma) · [scn-exam](EVIDENCE.md#scn-exam) · [scn-dental](EVIDENCE.md#scn-dental) · [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc) · [skin-composition](EVIDENCE.md#skin-composition) · [injury-receptor](EVIDENCE.md#injury-receptor) · [trauma-response-a](EVIDENCE.md#trauma-response-a) · [trauma-response-b](EVIDENCE.md#trauma-response-b) · [injury-counts](EVIDENCE.md#injury-counts) · [bmt0201-count](EVIDENCE.md#bmt0201-count) · [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) · [liver-uptake-course](EVIDENCE.md#liver-uptake-course) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay) · [liver-plasma-followup](EVIDENCE.md#liver-plasma-followup) · [lad2-blood](EVIDENCE.md#lad2-blood) · [c1q-early](EVIDENCE.md#c1q-early) · [elane-graft-count](EVIDENCE.md#elane-graft-count) · [adhesion-directed](EVIDENCE.md#adhesion-directed) · [lad-cd18](EVIDENCE.md#lad-cd18) · [lad-cd11a](EVIDENCE.md#lad-cd11a) · [skin-difference](EVIDENCE.md#skin-difference)

<a id="hm.pmn-clearance-difference"></a>
### Neutrophil clearance (difference between blisters)

*Host measurement · First dictionary* · `hm.pmn-clearance-difference`

The neutrophil number in a later blister minus that in an earlier blister of the same person. A net change between two lesions, not observed removal of cells.

**Distinguish** — measured apoptosis or uptake of neutrophils by macrophages; change within one lesion

Also indexed under · PMN clearance

Source wording · JENNER2014-UCL-CANTHARIDIN-BLISTER: "calculated as 72 h PMNs - 24 h PMNs", from two different blisters \[Results, 'Correlations in cells profiles from onset to resolution'; H3-O2\]

Evidence · [skin-difference](EVIDENCE.md#skin-difference)

Prior inventory · [H3-O2](INVENTORY.md#h3-o2)

<a id="hm.anc-response"></a>
### Neutrophil count response category

*Host measurement · First dictionary* · `hm.anc-response`

A classification of treated people as complete or partial responders, by whether the blood neutrophil count reaches a set level or rises by a set proportion.

**Distinguish** — a normal neutrophil count; recovery of cell function

Also indexed under · ANC response, complete or partial

Source wording · DALE1993-SCN-RCT: G-CSF label: complete: median ANC above 1,500/mm3; partial: 500 to 1,500/mm3 with an increase of at least 100% \[P01-H3\]

Broader concept · [Blood absolute neutrophil count](#hm.absolute-neutrophil-count)

Evidence · [dale-response](EVIDENCE.md#dale-response)

Prior inventory · [P01-H3](INVENTORY.md#p01-h3)

<a id="read.engraftment"></a>
### Neutrophil engraftment

*Host measurement · Atlas draft* · `read.engraftment`

Recovery of the circulating neutrophil count after transplantation according to the event definition and observation period of the study.

**Distinguish** — The incidence of recovery and time to recovery use different summaries. The count does not establish functional recovery of lymphocytes.

Also indexed under · Neutrophil recovery

Questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood) · [Timing of neutrophil recovery](ATLAS.md#engraftment-time) · [Infection during marrow recovery](ATLAS.md#post-graft-infection) · [Two sources of blood-forming cells](ATLAS.md#graft-source)

Evidence · [cord-neutrophils](EVIDENCE.md#cord-neutrophils) · [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc) · [marrow-anc](EVIDENCE.md#marrow-anc) · [lenograstim-anc](EVIDENCE.md#lenograstim-anc) · [bmt0201-count](EVIDENCE.md#bmt0201-count) · [c1q-early](EVIDENCE.md#c1q-early) · [elane-graft-count](EVIDENCE.md#elane-graft-count)

<a id="read.trap"></a>
### Neutrophil extracellular trap readout

*Host measurement · Atlas draft* · `read.trap`

An observation related to release of chromatin and associated neutrophil proteins outside the cell.

**Distinguish** — Detection of a component in a wound does not establish how the material was released, whether it was removed or whether it delayed healing.

Also indexed under · NET formation · NETosis

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [ulcer-neutrophils](EVIDENCE.md#ulcer-neutrophils)

<a id="hm.neutrophil-function-ex-vivo"></a>
### Neutrophil function ex vivo

*Host measurement · First dictionary* · `hm.neutrophil-function-ex-vivo`

What a person's neutrophils do in a laboratory assay, such as migrate, ingest, produce oxidants or kill.

**Distinguish** — Blood absolute neutrophil count

Evidence · [P01-H6](EVIDENCE.md#p01-h6) · [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) · [adhesion-directed](EVIDENCE.md#adhesion-directed)

Prior inventory · [P01-H6](INVENTORY.md#p01-h6), [P01-C1](INVENTORY.md#p01-c1)

<a id="hm.neutrophil-kinetics"></a>
### Neutrophil kinetics in vivo

*Host measurement · First dictionary* · `hm.neutrophil-kinetics`

Measures made in the living person of how long neutrophils stay in blood, how many sit at vessel walls, and how many enter a tissue site.

**Distinguish** — Blood absolute neutrophil count; Neutrophil function ex vivo; Bone marrow neutrophil production

Evidence · [marrow-transit](EVIDENCE.md#marrow-transit)

Prior inventory · [P01-C2](INVENTORY.md#p01-c2)

<a id="event.aids-condition"></a>
### New AIDS-defining condition

*Clinical event · Atlas draft* · `event.aids-condition`

A clinical condition that meets the study’s AIDS definition during follow-up. The list can include opportunistic infections, cancers and other diagnoses.

**Distinguish** — A new condition can occur in someone with an earlier AIDS diagnosis. Count all-cause deaths separately unless specified.

Also indexed under · AIDS event · New AIDS diagnosis

Questions · [Recovery by six months](ATLAS.md#cd4-landmark)

Evidence · [themba-condition](EVIDENCE.md#themba-condition) · [artcc-aids](EVIDENCE.md#artcc-aids) · [artcc-current](EVIDENCE.md#artcc-current)

<a id="read.post-autoimmune"></a>
### New autoimmunity after transplantation

*Host measurement · Atlas draft* · `read.post-autoimmune`

An event identified after a specified landmark among recipients at risk. A study can evaluate any new autoimmune event or a narrower category such as immune-mediated loss of blood cells.

**Distinguish** — The outcome is supporting context. It is distinct from an infection, and earlier death or missing lineage measurements can change who contributes.

Also indexed under · Post-transplant autoimmunity

Evidence · [was-post-autoimmune](EVIDENCE.md#was-post-autoimmune)

<a id="event.hbv-new"></a>
### New evidence of hepatitis B infection

*Clinical event · Atlas draft* · `event.hbv-new`

An interval change in hepatitis B markers that the study counts as evidence of infection.

**Distinguish** — The definition can require repeat testing. An isolated antibody result and acute hepatitis have different meanings.

Evidence · [alaska-core](EVIDENCE.md#alaska-core) · [mil-hbv-events](EVIDENCE.md#mil-hbv-events) · [mil-hbv-overall](EVIDENCE.md#mil-hbv-overall) · [dialysis-hbv](EVIDENCE.md#dialysis-hbv) · [dialysis-incident](EVIDENCE.md#dialysis-incident)

<a id="drug.nirsevimab"></a>
### Nirsevimab

*Perturbation · Atlas draft* · `drug.nirsevimab`

A long-acting antibody to respiratory syncytial virus given as passive immunization.

**Distinguish** — Activity from the supplied antibody is distinct from an infant’s own immune response.

Also indexed under · RSV monoclonal antibody · Passive RSV immunization

- Ingredient · [RxNorm:2642401](https://rxnav.nlm.nih.gov/REST/rxcui/2642401/properties.json) · nirsevimab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-drug.nirsevimab)

Clinical settings · [Infant passive immunization](SETTINGS.md#infant-passive)

Questions · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Infancy and the next season](ATLAS.md#infant-seasons)

Evidence · [rsv-neutralization](EVIDENCE.md#rsv-neutralization) · [rsv-admissions](EVIDENCE.md#rsv-admissions) · [rsv-surveillance](EVIDENCE.md#rsv-surveillance) · [rsv-very-severe](EVIDENCE.md#rsv-very-severe) · [snds-rsv](EVIDENCE.md#snds-rsv) · [snds-care](EVIDENCE.md#snds-care) · [snds-one-year](EVIDENCE.md#snds-one-year) · [snds-second](EVIDENCE.md#snds-second) · [snds-next-birth](EVIDENCE.md#snds-next-birth) · [snds-other](EVIDENCE.md#snds-other)

<a id="drug.nivolumab"></a>
### Nivolumab

*Perturbation · Atlas draft* · `drug.nivolumab`

A monoclonal antibody directed at the inhibitory receptor PD-1. The melanoma studies distinguish its use alone from combinations.

**Distinguish** — Treatment history before checkpoint therapy and care for subsequent inflammatory complications can both affect a comparison.

Also indexed under · Anti-PD-1 nivolumab

- Ingredient · [RxNorm:1597876](https://rxnav.nlm.nih.gov/REST/rxcui/1597876/properties.json) · nivolumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.nivolumab)

Clinical settings · [Cancer therapy and treatment of inflammatory complications](SETTINGS.md#checkpoint)

Questions · [Cell changes and cancer treatment courses](ATLAS.md#checkpoint-courses)

Evidence · [ipi-cd4](EVIDENCE.md#ipi-cd4) · [ipi-multiple](EVIDENCE.md#ipi-multiple) · [ipi-urinary](EVIDENCE.md#ipi-urinary) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records)

<a id="ev.non-bacterial-infection"></a>
### Non-bacterial infection

*Clinical event · First dictionary* · `ev.non-bacterial-infection`

An infection that the source classes as viral, fungal or otherwise not bacterial, without requiring that an organism was identified.

**Distinguish** — Bacterial infection; Organism-confirmed infection

Also indexed under · Bacterial and non-bacterial infection (CLL trial)

Source wording · CLL-IVIG-1988: "nonbacterial infection", not defined in the abstract \[P05-P7\]

Broader concept · [Any infection](#ev.infection-any)

Evidence · [cll-nonbacterial](EVIDENCE.md#cll-nonbacterial)

Prior inventory · [P05-P7](INVENTORY.md#p05-p7)

<a id="pt.cantharidin-blister-challenge"></a>
### Non-infectious skin blister challenge (cantharidin)

*Perturbation · First dictionary* · `pt.cantharidin-blister-challenge`

A chemical applied to a small area of skin to raise a blister, giving a local inflammatory response that is not driven by an organism or a defined antigen.

**Distinguish** — controlled human challenge with an organism; antigen challenge

Also indexed under · Non-infectious challenge

Source wording · JENNER2014-UCL-CANTHARIDIN-BLISTER: topical cantharidin, a chemical that raises a blister; "not driven by a defined antigen" \[H3-O2\]

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-pt.cantharidin-blister-challenge)

Evidence · [skin-time-course](EVIDENCE.md#skin-time-course) · [skin-volume](EVIDENCE.md#skin-volume) · [skin-age-clearance](EVIDENCE.md#skin-age-clearance) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake) · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition) · [skin-difference](EVIDENCE.md#skin-difference)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1), [H3-O2](INVENTORY.md#h3-o2), [H3-O3](INVENTORY.md#h3-o3), [H3-O4](INVENTORY.md#h3-o4)

<a id="da.non-inferiority-comparison"></a>
### Non-inferiority comparison

*Design or analysis term · First dictionary* · `da.non-inferiority-comparison`

A comparison designed to show that one group is not worse than another by more than a margin fixed in advance.

**Distinguish** — a test for a difference; equivalence of mechanism

Questions · [Two vaccine probes during treatment](ATLAS.md#tralo-vaccines)

Evidence · [tralo-tetanus](EVIDENCE.md#tralo-tetanus) · [tralo-mening](EVIDENCE.md#tralo-mening) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary)

Prior inventory · [P02-H4](INVENTORY.md#p02-h4), [P02-H5](INVENTORY.md#p02-h5)

<a id="ev.non-skin-infections-by-exclusion"></a>
### Non-skin infections (by exclusion)

*Clinical event · First dictionary* · `ev.non-skin-infections-by-exclusion`

All infection adverse events other than those coded under the high-level term for skin structures and soft tissue infections. Defined by coding, so it can include infections that involve the skin.

**Distinguish** — infections at sites other than the skin; Skin and soft tissue infections (coded high-level term)

Also indexed under · "Non-skin infections"

Source wording · Adult seven-trial pool: all infections other than those under the high-level term skin structures and soft tissue infections (Table 1 footnote e) \[P03-P15\]

Evidence · [ad-pool-other](EVIDENCE.md#ad-pool-other)

Prior inventory · [P03-P15](INVENTORY.md#p03-p15)

<a id="og.non-tuberculous-mycobacteria"></a>
### Non-tuberculous mycobacteria

*Organism or syndrome · First dictionary* · `og.non-tuberculous-mycobacteria`

Mycobacteria other than the Mycobacterium tuberculosis complex and Mycobacterium leprae, found in the environment and able to cause disease mainly when immunity or lung structure is impaired.

**Distinguish** — Mycobacterium tuberculosis

Prior inventory · [C3-O1](INVENTORY.md#c3-o1)

<a id="ev.ntm-infection-or-disease"></a>
### Non-tuberculous mycobacterial infection or disease

*Clinical event · First dictionary* · `ev.ntm-infection-or-disease`

Illness attributed to mycobacteria other than the Mycobacterium tuberculosis complex and Mycobacterium leprae, whether a source words it as infection or as disease.

**Distinguish** — Tuberculosis disease; Colonization or carriage

Also indexed under · NTM infection; NTM disease; colonization

Source wording · IDSA-2026-IMMUNOMODULATORS: "NTM infection" and "NTM disease" used without a stated distinction (pages 24 and 40) \[C3-O1\]

Prior inventory · [C3-O1](INVENTORY.md#c3-o1)

<a id="design.noninferiority"></a>
### Noninferiority comparison

*Design or analysis term · Atlas draft* · `design.noninferiority`

A comparison asking whether the data rule out a prespecified amount of disadvantage on a particular outcome scale.

**Distinguish** — Similar point estimates or a nonsignificant difference cannot establish noninferiority when the confidence limit crosses the margin.

Also indexed under · non-inferiority margin

Questions · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy)

Evidence · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-kidney-monitor](EVIDENCE.md#cmv-kidney-monitor) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication)

<a id="da.not-at-risk-window"></a>
### Not-at-risk window

*Design or analysis term · First dictionary* · `da.not-at-risk-window`

A period after an episode during which a new episode is not counted and the time is taken out of the denominator.

**Distinguish** — proof that the next episode is a new infection

Source wording · COSTOP: time after an episode until symptoms have gone and a repeat slide at the 14-day visit is negative, or 28 days \[C2-O1\]

Prior inventory · [C2-O1](INVENTORY.md#c2-o1)

<a id="drug.ocrelizumab"></a>
### Ocrelizumab

*Perturbation · Atlas draft* · `drug.ocrelizumab`

An antibody therapy directed against CD20, studied here in multiple sclerosis.

**Distinguish** — A vaccine-specific response, a total immunoglobulin level and a serious infection are distinct endpoints.

Also indexed under · Anti-CD20 therapy

- Ingredient · [RxNorm:1876366](https://rxnav.nlm.nih.gov/REST/rxcui/1876366/properties.json) · ocrelizumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.ocrelizumab)

Clinical settings · [Maintenance treatment for multiple sclerosis](SETTINGS.md#ms-treatment)

Questions · [Antibody responses during therapy](ATLAS.md#treatment-antibodies)

Evidence · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [ms-polysaccharide](EVIDENCE.md#ms-polysaccharide) · [ms-serious](EVIDENCE.md#ms-serious) · [ms-ig](EVIDENCE.md#ms-ig) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes)

<a id="design.odds"></a>
### Odds ratio

*Design or analysis term · Atlas draft* · `design.odds`

A comparison of the odds of an outcome or exposure between two groups. Odds use the number with a characteristic relative to the number without it.

**Distinguish** — The odds ratio is generally different from a risk ratio. Selecting people by outcome can support an odds comparison without yielding the probability of that outcome.

Also indexed under · OR · Adjusted odds ratio · aOR

Evidence · [pad-swabs](EVIDENCE.md#pad-swabs) · [informs-steroids](EVIDENCE.md#informs-steroids) · [neonate-thymus-illness](EVIDENCE.md#neonate-thymus-illness) · [pad-bacteria](EVIDENCE.md#pad-bacteria) · [dhaka-feeding](EVIDENCE.md#dhaka-feeding) · [sa-fc-disease](EVIDENCE.md#sa-fc-disease) · [ra-air](EVIDENCE.md#ra-air) · [pertussis-clinical](EVIDENCE.md#pertussis-clinical) · [flu-watch-illness](EVIDENCE.md#flu-watch-illness) · [tb-controls](EVIDENCE.md#tb-controls) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [step-relapse](EVIDENCE.md#step-relapse) · [step-later](EVIDENCE.md#step-later) · [thymus-age](EVIDENCE.md#thymus-age) · [prose-flares](EVIDENCE.md#prose-flares) · [uganda-illness](EVIDENCE.md#uganda-illness) · [asthma-households](EVIDENCE.md#asthma-households) · [cmv-kidney-replication](EVIDENCE.md#cmv-kidney-replication) · [four-season-cases](EVIDENCE.md#four-season-cases) · [four-season-granzyme](EVIDENCE.md#four-season-granzyme) · [tractiss-response](EVIDENCE.md#tractiss-response) · [ad-flg-history](EVIDENCE.md#ad-flg-history) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight) · [cll-before-after](EVIDENCE.md#cll-before-after) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness) · [infect-treg](EVIDENCE.md#infect-treg) · [dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [dci-severe](EVIDENCE.md#dci-severe) · [tc-hk-fever](EVIDENCE.md#tc-hk-fever) · [ipi-alone-records](EVIDENCE.md#ipi-alone-records) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records)

<a id="event.replacement-offer"></a>
### Offer of antibody replacement

*Clinical event · Atlas draft* · `event.replacement-offer`

A documented decision to offer or approve immunoglobulin replacement during follow-up. Symptoms, prior infections, antibody measurements and local eligibility rules may all contribute.

**Distinguish** — A treatment decision does not establish that a new infection occurred. It is also different from administering the treatment.

Also indexed under · Approval for immunoglobulin replacement

Questions · [Clinical history and later care](ATLAS.md#antibody-histories)

Evidence · [nz-decision](EVIDENCE.md#nz-decision)

<a id="drug.omalizumab"></a>
### Omalizumab

*Perturbation · Atlas draft* · `drug.omalizumab`

A monoclonal antibody directed against free IgE. Studies examine effects on free antibody, receptor expression and allergic disease.

**Distinguish** — The change in receptor expression can depend on which cell and tissue are sampled.

- Ingredient · [RxNorm:302379](https://rxnav.nlm.nih.gov/REST/rxcui/302379/properties.json) · omalizumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-drug.omalizumab)

Clinical settings · [Chronic airway disease and respiratory episodes](SETTINGS.md#airway-history)

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing)

Evidence · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-return](EVIDENCE.md#mast-return) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis) · [prose-surface](EVIDENCE.md#prose-surface) · [prose-flares](EVIDENCE.md#prose-flares) · [prose-illness](EVIDENCE.md#prose-illness)

<a id="pt.expanded-cord"></a>
### Omidubicel

*Perturbation · Atlas draft* · `pt.expanded-cord`

A cord blood graft containing an expanded progenitor cell component alongside other cells from the same cord blood unit.

**Distinguish** — The comparison between grafts changes more than the number of circulating neutrophils. It cannot isolate the effect of an individual cell type.

Also indexed under · NiCord · Omisirge

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.expanded-cord)

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic)

Questions · [Timing of neutrophil recovery](ATLAS.md#engraftment-time)

Evidence · [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc) · [cord-expanded-events](EVIDENCE.md#cord-expanded-events) · [cord-expanded-risk](EVIDENCE.md#cord-expanded-risk) · [cord-expanded-days](EVIDENCE.md#cord-expanded-days)

<a id="da.onset-phase-label"></a>
### Onset (proinflammatory) phase label

*Design or analysis term · First dictionary* · `da.onset-phase-label`

A study's name for its early sampling time after a challenge, taken to represent the build-up of inflammation. The hour chosen differs between studies.

**Distinguish** — time of blister formation; first symptoms; Resolution (resolving) phase label

Also indexed under · Onset; proinflammatory phase

Source wording · JENNER2014-UCL-CANTHARIDIN-BLISTER: the blister aspirated 24 hours after cantharidin application \[H3-O2\] \| EVANS2013-IMPERIAL-CANTHARIDIN-BLISTER: the blisters aspirated at 16 hours \[H3-O3\]

Evidence · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H3-O2](INVENTORY.md#h3-o2), [H3-O3](INVENTORY.md#h3-o3), [H3-O4](INVENTORY.md#h3-o4)

<a id="da.open-label-extension"></a>
### Open-label extension

*Design or analysis term · First dictionary* · `da.open-label-extension`

A period after the controlled phase of a trial in which all participants receive the active treatment and no randomized comparison remains.

**Distinguish** — the placebo-controlled period

Source wording · ADRN-09: period after day 42 when both arms received dupilumab \[P03-P8\]

Evidence · [P03-P8](EVIDENCE.md#p03-p8)

Prior inventory · [P03-P8](INVENTORY.md#p03-p8)

<a id="event.oi"></a>
### Opportunistic disease

*Clinical event · Atlas draft* · `event.oi`

A prespecified clinical condition considered an opportunistic event in the study population.

**Distinguish** — A composite of opportunistic disease and death also includes deaths from unrelated causes.

Also indexed under · Opportunistic illness

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration)

Evidence · [silcaat-events](EVIDENCE.md#silcaat-events) · [silcaat-illness](EVIDENCE.md#silcaat-illness) · [esprit-events](EVIDENCE.md#esprit-events) · [esprit-illness](EVIDENCE.md#esprit-illness) · [fmf-extension-infection](EVIDENCE.md#fmf-extension-infection)

<a id="read.opa"></a>
### Opsonophagocytic activity

*Host measurement · Atlas draft* · `read.opa`

A functional measure of how well antibodies together with other assay components support activity by phagocytes against a specified target.

**Distinguish** — The assay can reflect binding and recruitment of effectors together. It does not give the probability of clinical protection.

Also indexed under · OPA · opsonophagocytic titer

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine) · [Antibody function at birth](ATLAS.md#cord-function) · [Which definition makes someone a responder?](ATLAS.md#jak-responses)

Evidence · [pneumo-functional](EVIDENCE.md#pneumo-functional) · [capita-opsonic](EVIDENCE.md#capita-opsonic) · [gbs-activity](EVIDENCE.md#gbs-activity) · [beyond-opa](EVIDENCE.md#beyond-opa)

<a id="event.thrush"></a>
### Oral candidiasis

*Organism or syndrome · Atlas draft* · `event.thrush`

Clinically recognized Candida disease of the mouth, with case definitions ranging from adverse-event reports to examined lesions.

**Distinguish** — A report of thrush does not establish invasive disease. Oral colonization alone does not establish thrush.

Also indexed under · oropharyngeal candidiasis · oral thrush

Broader concept · [Candida](#og.candida)

Questions · [Saliva and oral health](ATLAS.md#salivary-flow) · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

Evidence · [apeced-cmc](EVIDENCE.md#apeced-cmc) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort) · [saliva-disease](EVIDENCE.md#saliva-disease)

<a id="pt.oral-cholera-vaccine"></a>
### Oral cholera vaccine

*Perturbation · First dictionary* · `pt.oral-cholera-vaccine`

A vaccine against cholera taken by mouth, so that the antigen is met at the gut mucosa. It can serve as a test of the antibody response to a mucosal antigen.

**Distinguish** — Hepatitis B vaccine

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.oral-cholera-vaccine)

Questions · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines)

Evidence · [gut-oral](EVIDENCE.md#gut-oral)

Prior inventory · [P02-H4](INVENTORY.md#p02-h4)

<a id="read.ofc"></a>
### Oral food challenge outcome

*Host measurement · Atlas draft* · `read.ofc`

A supervised study assessment of symptoms during oral exposure to a food. Each trial defines the amount and symptoms required for a positive result.

**Distinguish** — Passing one challenge does not establish indefinite tolerance or an absence of symptoms in daily life.

Also indexed under · OFC · DBPCFC

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance) · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

Evidence · [leap-negative](EVIDENCE.md#leap-negative) · [leap-positive](EVIDENCE.md#leap-positive) · [leap-avoidance](EVIDENCE.md#leap-avoidance) · [leap-teen](EVIDENCE.md#leap-teen) · [palisade-challenge](EVIDENCE.md#palisade-challenge) · [palisade-events](EVIDENCE.md#palisade-events) · [poised-early](EVIDENCE.md#poised-early) · [poised-late](EVIDENCE.md#poised-late) · [poised-basophils](EVIDENCE.md#poised-basophils)

<a id="event.hpv-oral"></a>
### Oral HPV DNA detection

*Clinical event · Atlas draft* · `event.hpv-oral`

A laboratory result indicating at least one tested papillomavirus type in an oral specimen. The unit can be a person ever positive, a new result or a repeat finding.

**Distinguish** — Repeated detection of any type can include different types. Even repeated detection of the same type leaves the interval between visits unobserved.

Also indexed under · Oral HPV positivity

Clinical settings · [Fanconi anemia and marrow failure](SETTINGS.md#fanconi)

Questions · [A blood response and an oral test](ATLAS.md#fanconi-antibodies)

Evidence · [fa-oral-baseline](EVIDENCE.md#fa-oral-baseline) · [fa-oral-test](EVIDENCE.md#fa-oral-test) · [fa-oral-new](EVIDENCE.md#fa-oral-new)

<a id="ev.oral-infection"></a>
### Oral infectious event

*Clinical event · First dictionary* · `ev.oral-infection`

An infectious event in the mouth, counted as a class separate from severe and mild infections, without stated criteria.

**Distinguish** — Serious, severe or major infection; Mild infectious event; Periodontitis; Oropharyngeal ulcers

Also indexed under · Severe, mild and oral infectious events

Source wording · FRENCH-SCN-REGISTRY: class used by the registry; definition not in the abstract \[P01-P4\]

Broader concept · [Any infection](#ev.infection-any)

Evidence · [french-episodes](EVIDENCE.md#french-episodes)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4)

<a id="site.mouth"></a>
### Oral mucosa

*Tissue or compartment · Atlas draft* · `site.mouth`

The tissue lining the mouth. It provides a site for studying barrier function and repair.

**Distinguish** — The baseline gene expression program differs from skin.

Also indexed under · Buccal mucosa

- Concept · [UBERON:0003729](https://purl.obolibrary.org/obo/UBERON_0003729) · mouth mucosa (2026-11-05, checked 2026-12-27)

Questions · [Neutrophils and the mouth](ATLAS.md#neutrophil-oral) · [Saliva and oral health](ATLAS.md#salivary-flow) · [Wound repair](ATLAS.md#wound-repair) · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

Evidence · [wound-program](EVIDENCE.md#wound-program) · [apeced-cmc](EVIDENCE.md#apeced-cmc) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort) · [wound-cover](EVIDENCE.md#wound-cover) · [wound-age-mouth](EVIDENCE.md#wound-age-mouth) · [pal-severe](EVIDENCE.md#pal-severe) · [pal-days](EVIDENCE.md#pal-days) · [pal-among](EVIDENCE.md#pal-among) · [pal-myeloma](EVIDENCE.md#pal-myeloma) · [pal-fever](EVIDENCE.md#pal-fever) · [pal-sarcoma](EVIDENCE.md#pal-sarcoma) · [pal-pain](EVIDENCE.md#pal-pain) · [saliva-flow](EVIDENCE.md#saliva-flow) · [saliva-carriage](EVIDENCE.md#saliva-carriage) · [saliva-disease](EVIDENCE.md#saliva-disease) · [tractiss-dryness](EVIDENCE.md#tractiss-dryness) · [french-episodes](EVIDENCE.md#french-episodes) · [scn-exam](EVIDENCE.md#scn-exam) · [scn-dental](EVIDENCE.md#scn-dental) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [fa-oral-baseline](EVIDENCE.md#fa-oral-baseline) · [fa-oral-test](EVIDENCE.md#fa-oral-test) · [fa-oral-new](EVIDENCE.md#fa-oral-new)

<a id="event.mucositis"></a>
### Oral mucositis

*Clinical event · Atlas draft* · `event.mucositis`

Injury and inflammation of the lining of the mouth, often graded by examination and the ability to eat.

**Distinguish** — Local tissue injury is different from candidiasis or a bloodstream infection.

Also indexed under · Oral mucosal injury

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

Evidence · [pal-severe](EVIDENCE.md#pal-severe) · [pal-days](EVIDENCE.md#pal-days) · [pal-among](EVIDENCE.md#pal-among) · [pal-myeloma](EVIDENCE.md#pal-myeloma) · [pal-fever](EVIDENCE.md#pal-fever) · [pal-sarcoma](EVIDENCE.md#pal-sarcoma) · [pal-pain](EVIDENCE.md#pal-pain)

<a id="read.mucositis"></a>
### Oral mucositis grade

*Host measurement · Atlas draft* · `read.mucositis`

A clinical grade summarizing mucosal injury and symptoms such as difficulty eating during cancer treatment.

**Distinguish** — Occurrence, duration among people affected, duration among all treated people and pain scores are distinct endpoints.

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

Evidence · [pal-severe](EVIDENCE.md#pal-severe) · [pal-days](EVIDENCE.md#pal-days) · [pal-among](EVIDENCE.md#pal-among) · [pal-myeloma](EVIDENCE.md#pal-myeloma) · [pal-fever](EVIDENCE.md#pal-fever) · [pal-sarcoma](EVIDENCE.md#pal-sarcoma) · [pal-pain](EVIDENCE.md#pal-pain)

<a id="drug.ruxolitinib"></a>
### Oral ruxolitinib

*Perturbation · Atlas draft* · `drug.ruxolitinib`

An oral inhibitor of Janus kinases 1 and 2. The transplant trials studied systemic treatment for graft-versus-host disease.

**Distinguish** — The cream contains the same active ingredient. Its treatment area, exposure and study populations differ.

Also indexed under · Systemic ruxolitinib · Ruxolitinib tablets

- Ingredient · [RxNorm:1193326](https://rxnav.nlm.nih.gov/REST/rxcui/1193326/properties.json) · ruxolitinib (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.ruxolitinib)

Clinical settings · [Treatment of graft-versus-host disease](SETTINGS.md#gvhd)

Questions · [Control of acute graft-versus-host disease](ATLAS.md#acute-gvhd) · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd)

Evidence · [reach2-day](EVIDENCE.md#reach2-day) · [reach2-later](EVIDENCE.md#reach2-later) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-visit](EVIDENCE.md#reach3-visit) · [reach3-best](EVIDENCE.md#reach3-best) · [reach3-review](EVIDENCE.md#reach3-review) · [reach3-any](EVIDENCE.md#reach3-any) · [reach3-lee](EVIDENCE.md#reach3-lee) · [reach3-lee-any](EVIDENCE.md#reach3-lee-any) · [reach3-unspecified](EVIDENCE.md#reach3-unspecified) · [reach3-viral](EVIDENCE.md#reach3-viral) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation)

<a id="ev.organism-detection"></a>
### Organism detection without clinical criteria

*Clinical event · First dictionary* · `ev.organism-detection`

A sample from a person that tests positive for an organism, counted without any requirement for symptoms or disease.

**Distinguish** — Organism-confirmed infection; Any infection

Evidence · [airway-swabs](EVIDENCE.md#airway-swabs) · [pad-swabs](EVIDENCE.md#pad-swabs) · [community-followup](EVIDENCE.md#community-followup) · [community-serum](EVIDENCE.md#community-serum) · [xhigm-parasite](EVIDENCE.md#xhigm-parasite) · [cvid-viral](EVIDENCE.md#cvid-viral) · [cvid-bacteria](EVIDENCE.md#cvid-bacteria) · [pad-bacteria](EVIDENCE.md#pad-bacteria) · [mali-detection](EVIDENCE.md#mali-detection) · [pcd-ever](EVIDENCE.md#pcd-ever) · [pcd-detections](EVIDENCE.md#pcd-detections) · [promise-persistence](EVIDENCE.md#promise-persistence) · [iowa-detection](EVIDENCE.md#iowa-detection) · [ureca-visits](EVIDENCE.md#ureca-visits) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen)

Prior inventory · [P04-H11](INVENTORY.md#p04-h11), [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4)

<a id="ev.organism-confirmed-infection"></a>
### Organism-confirmed infection

*Clinical event · First dictionary* · `ev.organism-confirmed-infection`

A clinical infection in which the causal organism was identified by a laboratory test on a sample from the patient.

**Distinguish** — Organism detection without clinical criteria; Clinically documented infection

Broader concept · [Any infection](#ev.infection-any)

Evidence · [pertussis-clinical](EVIDENCE.md#pertussis-clinical) · [flu-age-illness](EVIDENCE.md#flu-age-illness) · [measles-workplace](EVIDENCE.md#measles-workplace) · [ch-sot-people](EVIDENCE.md#ch-sot-people) · [ch-sot-icu](EVIDENCE.md#ch-sot-icu) · [ch-sot-deaths](EVIDENCE.md#ch-sot-deaths)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4)

<a id="ev.oropharyngeal-ulcers"></a>
### Oropharyngeal ulcers

*Clinical event · First dictionary* · `ev.oropharyngeal-ulcers`

Ulcers of the mouth and throat, counted by incidence, duration or severity as a clinical outcome.

**Distinguish** — Oral infectious event; Periodontal disease

Prior inventory · [P01-P2](INVENTORY.md#p01-p2)

<a id="og.otitis-media"></a>
### Otitis media

*Organism or syndrome · First dictionary* · `og.otitis-media`

Infection of the middle ear, counted as a clinical syndrome.

Evidence · [was-italy](EVIDENCE.md#was-italy)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P16](INVENTORY.md#p05-p16)

<a id="v2.challenge-outcome"></a>
### Outcome following controlled exposure

*Study distinction · Second dictionary* · `v2.challenge-outcome`

A volunteer result conditional on participation in an assigned exposure study.

**Distinguish** — A natural clinical event or the effect of assigning the baseline marker.

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [flu27-groups](EVIDENCE.md#flu27-groups) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers) · [flu27-later](EVIDENCE.md#flu27-later) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) · [cold-nasal-time](EVIDENCE.md#cold-nasal-time)

Prior inventory · [P06-H1](INVENTORY.md#p06-h1), [P06-H2](INVENTORY.md#p06-h2), [P06-H3](INVENTORY.md#p06-h3), [P06-H4](INVENTORY.md#p06-h4), [P06-H5](INVENTORY.md#p06-h5), [P06-H6](INVENTORY.md#p06-h6), [P06-H7](INVENTORY.md#p06-h7)

<a id="read.hlh-response"></a>
### Overall response in primary HLH

*Host measurement · Atlas draft* · `read.hlh-response`

A trial category combining complete response, partial response or qualifying improvement in clinical and laboratory features of hemophagocytic lymphohistiocytosis.

**Distinguish** — Check the required features and time window. This composite differs from normalization of one laboratory result and from survival.

Also indexed under · HLH improvement · HLH response

Evidence · [ema-previous](EVIDENCE.md#ema-previous) · [ema-all](EVIDENCE.md#ema-all)

<a id="hm.own-antibody-production"></a>
### Own antibody production

*Host measurement · First dictionary* · `hm.own-antibody-production`

Antibody that a person makes, as distinct from donor antibody received by infusion; read from the response to a vaccine antigen absent from donor products, or from a vaccine response or immunoglobulin level measured before replacement.

**Distinguish** — donor IgG in serum; Trough IgG

Also indexed under · Own production

Source wording · ROME-NAPLES-PAD-MRNA-VACCINE: response to a new-antigen vaccine \[P05-H2\] \| NZHS: immunoglobulin level before replacement \[P05-P5\] \| DANISH-CLL-REGISTRY: the person's own immunoglobulin levels near diagnosis, before any CLL treatment \[P05-P6\]

Questions · [Antibody concentration and function](ATLAS.md#antibody-function) · [Clinical history and later care](ATLAS.md#antibody-histories)

Evidence · [pad-serology](EVIDENCE.md#pad-serology) · [vienna-new](EVIDENCE.md#vienna-new) · [nz-response](EVIDENCE.md#nz-response)

Prior inventory · [P05-P5](INVENTORY.md#p05-p5), [P05-P6](INVENTORY.md#p05-p6), [P05-H2](INVENTORY.md#p05-h2), [P05-H5](INVENTORY.md#p05-h5), [P05-H8](INVENTORY.md#p05-h8)

<a id="read.burst"></a>
### Oxidative burst

*Host measurement · Atlas draft* · `read.burst`

A change in reactive oxygen production by cells such as neutrophils, measured with functional assays.

**Distinguish** — Residual activity between people and the change in activity after treatment are different comparisons.

Also indexed under · respiratory burst

Questions · [Activity after ingestion](ATLAS.md#after-engulfment) · [Patient cells and donor cells](ATLAS.md#cirrhosis-uptake)

Evidence · [cgd-function](EVIDENCE.md#cgd-function) · [cgd-residual](EVIDENCE.md#cgd-residual) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay) · [liver-plasma-followup](EVIDENCE.md#liver-plasma-followup)

<a id="design.paired-sera"></a>
### Paired serum samples

*Design or analysis term · Atlas draft* · `design.paired-sera`

Two serum measurements from the same person at defined times, such as before an exposure and during recovery.

**Distinguish** — A change is interpretable only among people with both samples. A single sample obtained during illness does not establish the earlier level.

Also indexed under · Paired sera · Acute and convalescent samples

Questions · [Antibody before and after illness](ATLAS.md#measles-paired)

Evidence · [measles-pairs](EVIDENCE.md#measles-pairs) · [measles-convalescent](EVIDENCE.md#measles-convalescent)

<a id="drug.palifermin"></a>
### Palifermin

*Perturbation · Atlas draft* · `drug.palifermin`

A form of keratinocyte growth factor studied for protection of oral epithelium during intensive cancer treatment.

**Distinguish** — Oral injury, symptom burden and infection are separate endpoints.

- Ingredient · [RxNorm:196319](https://rxnav.nlm.nih.gov/REST/rxcui/196319/properties.json) · palifermin (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-drug.palifermin)

Clinical settings · [Mucosal injury during intensive treatment](SETTINGS.md#conditioning)

Questions · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery)

Evidence · [pal-severe](EVIDENCE.md#pal-severe) · [pal-days](EVIDENCE.md#pal-days) · [pal-among](EVIDENCE.md#pal-among) · [pal-myeloma](EVIDENCE.md#pal-myeloma) · [pal-fever](EVIDENCE.md#pal-fever) · [pal-sarcoma](EVIDENCE.md#pal-sarcoma) · [pal-pain](EVIDENCE.md#pal-pain)

<a id="cell.paneth"></a>
### Paneth cell

*Cell or cell state · Atlas draft* · `cell.paneth`

A secretory epithelial cell typically found near the base of small intestinal crypts.

**Distinguish** — Its presence is a feature of the tissue. The amount of a secreted product requires a separate measurement.

- Concept · [CL:0000510](https://purl.obolibrary.org/obo/CL_0000510) · paneth cell (2026-12-22, checked 2026-12-27)

Evidence · [bowel-epithelium](EVIDENCE.md#bowel-epithelium)

<a id="state.pnh"></a>
### Paroxysmal nocturnal hemoglobinuria

*Immune state · Atlas draft* · `state.pnh`

An acquired blood disorder in which some circulating cells have impaired protection from complement-mediated damage.

**Distinguish** — Clinical response in this condition does not describe the effects of the same therapy in every indication.

Also indexed under · PNH · paroxysmal nocturnal haemoglobinuria

- Concept · [MONDO:0100244](https://purl.obolibrary.org/obo/MONDO_0100244) · paroxysmal nocturnal hemoglobinuria (2026-12-01, checked 2026-12-27)

Clinical settings · [Terminal complement inhibition in clinical care](SETTINGS.md#complement-treatment)

Questions · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

Evidence · [pnh-activity](EVIDENCE.md#pnh-activity) · [pnh-stable](EVIDENCE.md#pnh-stable) · [pnh-damage](EVIDENCE.md#pnh-damage) · [c5-us-history](EVIDENCE.md#c5-us-history)

<a id="read.particle-uptake"></a>
### Particle uptake by phagocytes

*Host measurement · Atlas draft* · `read.particle-uptake`

A measure of how much test material cells ingest, or what fraction of cells meet a defined uptake criterion. Some studies summarize uptake with a score.

**Distinguish** — Uptake of particles, removal of dying cells and the ability to degrade material after uptake are separate measurements.

Also indexed under · Particle ingestion · Phagocytic capacity · Phagocytosis score

Questions · [Responses after tissue injury](ATLAS.md#surgery-response) · [Patient cells and donor cells](ATLAS.md#cirrhosis-uptake)

Evidence · [resection-uptake](EVIDENCE.md#resection-uptake) · [sa-fc-activity](EVIDENCE.md#sa-fc-activity) · [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) · [liver-uptake-course](EVIDENCE.md#liver-uptake-course) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay)

<a id="mol.pd1"></a>
### PD-1

*Molecule or complex · Atlas draft* · `mol.pd1`

A receptor whose interaction with ligands including PD-L1 can restrain immune cell activity.

**Distinguish** — Detection of the receptor alone does not prove that signaling is active or establish a particular T-cell functional state.

Also indexed under · PDCD1 · CD279

- Encoding gene · [HGNC:8760](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:8760) · PDCD1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q15116
- Human protein · [UniProtKB:Q15116](https://www.uniprot.org/uniprotkb/Q15116/entry) · Programmed cell death protein 1 (Reviewed human record, checked 2026-12-27) · paired with HGNC:8760

Evidence · [colitis-care](EVIDENCE.md#colitis-care) · [checkpoint-admissions](EVIDENCE.md#checkpoint-admissions)

<a id="state.food-allergy"></a>
### Peanut allergy

*Immune state · Atlas draft* · `state.food-allergy`

Clinical reactivity to peanut established by study criteria such as a supervised food challenge or an adjudicated history.

**Distinguish** — Sensitization or a family history alone does not meet the same definition.

Also indexed under · peanut hypersensitivity

- Broader category · [MONDO:0700226](https://purl.obolibrary.org/obo/MONDO_0700226) · food allergy (2026-12-01, checked 2026-12-27) · The atlas term specifies clinical reactivity to peanut.

Clinical settings · [Allergen exposure, avoidance and immunotherapy](SETTINGS.md#allergy)

Questions · [Specificity of oral tolerance](ATLAS.md#food-tolerance) · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

Evidence · [leap-serum](EVIDENCE.md#leap-serum) · [leap-negative](EVIDENCE.md#leap-negative) · [leap-positive](EVIDENCE.md#leap-positive) · [leap-specificity](EVIDENCE.md#leap-specificity) · [leap-avoidance](EVIDENCE.md#leap-avoidance) · [leap-teen](EVIDENCE.md#leap-teen) · [palisade-challenge](EVIDENCE.md#palisade-challenge) · [palisade-events](EVIDENCE.md#palisade-events) · [poised-early](EVIDENCE.md#poised-early) · [poised-late](EVIDENCE.md#poised-late) · [poised-basophils](EVIDENCE.md#poised-basophils) · [palisade-uri](EVIDENCE.md#palisade-uri) · [palisade-ge](EVIDENCE.md#palisade-ge)

<a id="pt.peanut-oit"></a>
### Peanut oral immunotherapy

*Perturbation · Atlas draft* · `pt.peanut-oit`

An intervention studied in people already diagnosed with peanut allergy to assess change in the threshold for clinical reactions.

**Distinguish** — The threshold during treatment and a later challenge after withdrawal are distinct endpoints.

Also indexed under · peanut OIT

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.peanut-oit)

Clinical settings · [Allergen exposure, avoidance and immunotherapy](SETTINGS.md#allergy)

Questions · [Desensitization after treatment](ATLAS.md#allergy-withdrawal)

Evidence · [palisade-challenge](EVIDENCE.md#palisade-challenge) · [palisade-events](EVIDENCE.md#palisade-events) · [poised-early](EVIDENCE.md#poised-early) · [poised-late](EVIDENCE.md#poised-late) · [poised-basophils](EVIDENCE.md#poised-basophils) · [palisade-uri](EVIDENCE.md#palisade-uri) · [palisade-ge](EVIDENCE.md#palisade-ge)

<a id="drug.pegfilgrastim"></a>
### Pegfilgrastim

*Perturbation · Atlas draft* · `drug.pegfilgrastim`

A long-acting form of granulocyte colony-stimulating factor studied during myelosuppressive chemotherapy.

**Distinguish** — An effect on a laboratory-defined low count differs from an effect on clinically documented infection.

Also indexed under · Pegylated G-CSF

- Ingredient · [RxNorm:338036](https://rxnav.nlm.nih.gov/REST/rxcui/338036/properties.json) · pegfilgrastim (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Replacement, antibodies and tissue support](INTERVENTIONS.md#tx-drug.pegfilgrastim)

Clinical settings · [Supportive care during chemotherapy for breast cancer](SETTINGS.md#chemotherapy)

Questions · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery)

Evidence · [tc-grade4](EVIDENCE.md#tc-grade4) · [tc-febrile](EVIDENCE.md#tc-febrile) · [tc-admit](EVIDENCE.md#tc-admit)

<a id="drug.penicillin"></a>
### Penicillin prophylaxis

*Perturbation · Atlas draft* · `drug.penicillin`

A preventive antibacterial intervention evaluated in children with sickle cell anemia.

**Distinguish** — The timing of starting prevention and the decision to continue it after earlier preventive care are different study questions.

Also indexed under · penicillin V

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-drug.penicillin)

Clinical settings · [Absent or impaired splenic function](SETTINGS.md#splenic)

Questions · [Prevention at different ages](ATLAS.md#spleen-prevention)

Evidence · [props-early](EVIDENCE.md#props-early) · [props-later](EVIDENCE.md#props-later)

<a id="da.incidence-rate-people"></a>
### People with an event per person-time

*Design or analysis term · First dictionary* · `da.incidence-rate-people`

The number of people who had at least one event divided by the person-time of follow-up. Each person is counted once, however many events they had.

**Distinguish** — Events or episodes per person-time; Incidence proportion

Also indexed under · Incidence density · Patients with at least one event per 100 patient-years

Source wording · Huang J 2026 cohort: "incidence density": patients with the event per 100 person-years; not stated whether only first events count \[P02-P1\] \| Adult seven-trial pool: patients with at least one event per 100 patient-years; a patient is counted once; exposure-adjusted \[P03-P1\]

Broader concept · [Incidence (new cases over a period)](#da.incidence)

Evidence · [P02-P1](EVIDENCE.md#p02-p1) · [P03-P3](EVIDENCE.md#p03-p3) · [P04-P1](EVIDENCE.md#p04-p1) · [gemini-clostridial](EVIDENCE.md#gemini-clostridial) · [peds-pooled](EVIDENCE.md#peds-pooled) · [peds-terms](EVIDENCE.md#peds-terms) · [ad-pool-overall](EVIDENCE.md#ad-pool-overall) · [ad-pool-coded](EVIDENCE.md#ad-pool-coded) · [ad-pool-severe](EVIDENCE.md#ad-pool-severe) · [ad-pool-herpes](EVIDENCE.md#ad-pool-herpes) · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [ad-pool-other](EVIDENCE.md#ad-pool-other) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [costop-first](EVIDENCE.md#costop-first)

Prior inventory · [C2-O5](INVENTORY.md#c2-o5), [P02-P1](INVENTORY.md#p02-p1), [P02-P2](INVENTORY.md#p02-p2), [P02-P5](INVENTORY.md#p02-p5), [P02-P7](INVENTORY.md#p02-p7), [P03-P1](INVENTORY.md#p03-p1), [P03-P2](INVENTORY.md#p03-p2), [P03-P3](INVENTORY.md#p03-p3), [P03-P4](INVENTORY.md#p03-p4), [P03-P5](INVENTORY.md#p03-p5), [P03-P6](INVENTORY.md#p03-p6), [P03-P7](INVENTORY.md#p03-p7), [P03-P15](INVENTORY.md#p03-p15), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17), [P04-P1](INVENTORY.md#p04-p1), [P04-P3](INVENTORY.md#p04-p3), [P04-P4](INVENTORY.md#p04-p4), [P04-P5](INVENTORY.md#p04-p5), [P04-P7](INVENTORY.md#p04-p7), [P04-P9](INVENTORY.md#p04-p9), [P04-C1](INVENTORY.md#p04-c1)

<a id="read.tetramer"></a>
### Peptide–HLA multimer binding

*Host measurement · Atlas draft* · `read.tetramer`

Binding of a labeled complex to a compatible T-cell receptor can identify a subset of potentially antigen-reactive cells.

**Distinguish** — The assay covers specific peptide and HLA combinations. It does not directly measure cellular activity.

Also indexed under · tetramer · multimer

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

Evidence · [gluten-tetramer](EVIDENCE.md#gluten-tetramer) · [flu-age-clones](EVIDENCE.md#flu-age-clones)

<a id="da.per-protocol-immunogenicity-cohort"></a>
### Per-protocol immunogenicity cohort

*Design or analysis term · First dictionary* · `da.per-protocol-immunogenicity-cohort`

An analysis set for immune readouts limited to participants who followed the protocol and have results at the visit analysed.

**Distinguish** — Total vaccinated cohort; Modified total vaccinated cohort

Source wording · ZOE-HSCT: "adapted According-to-Protocol (ATP) cohort": received both doses, complied with the protocol and had results \[P04-H1\]

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [P04-H6](EVIDENCE.md#p04-h6) · [dialysis-as02](EVIDENCE.md#dialysis-as02) · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [v212-titre](EVIDENCE.md#v212-titre) · [v212-spots](EVIDENCE.md#v212-spots) · [zoe-older-antibody](EVIDENCE.md#zoe-older-antibody) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells) · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-tran-response](EVIDENCE.md#sot-tran-response)

Prior inventory · [P04-C2](INVENTORY.md#p04-c2), [P04-H1](INVENTORY.md#p04-h1), [P04-H2](INVENTORY.md#p04-h2), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4), [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H8](INVENTORY.md#p04-h8), [P04-H9](INVENTORY.md#p04-h9)

<a id="read.oral-dryness"></a>
### Perceived dry mouth

*Host measurement · Atlas draft* · `read.oral-dryness`

A person’s rating of how dry the mouth feels on a specified symptom scale.

**Distinguish** — Saliva volume and perceived dryness can change by different amounts. A combined endpoint that also counts relief of fatigue may improve without a change in dryness.

Also indexed under · Xerostomia · Oral dryness · Dry mouth

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

Evidence · [saliva-flow](EVIDENCE.md#saliva-flow) · [tractiss-response](EVIDENCE.md#tractiss-response) · [tractiss-dryness](EVIDENCE.md#tractiss-dryness)

<a id="mol.perforin"></a>
### Perforin

*Molecule or complex · Atlas draft* · `mol.perforin`

A protein within cytotoxic granules that participates in delivery of an effector response.

**Distinguish** — Stored protein abundance, granule release and a target-cell response measure different steps.

Also indexed under · PRF1

- Encoding gene · [HGNC:9360](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:9360) · PRF1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P14222
- Human protein · [UniProtKB:P14222](https://www.uniprot.org/uniprotkb/P14222/entry) · Perforin-1 (Reviewed human record, checked 2026-12-27) · paired with HGNC:9360

Questions · [Delivery and target loss](ATLAS.md#granule-release)

Evidence · [hlh-assays](EVIDENCE.md#hlh-assays) · [decidua-granules](EVIDENCE.md#decidua-granules)

<a id="ev.periodontal-disease"></a>
### Periodontal disease

*Clinical event · First dictionary* · `ev.periodontal-disease`

Disease of the gums and of the tissues that support the teeth. Used where a source reports it without a case definition.

**Distinguish** — Oral infectious event

Evidence · [scn-exam](EVIDENCE.md#scn-exam) · [scn-dental](EVIDENCE.md#scn-dental)

Prior inventory · [P01-P11](INVENTORY.md#p01-p11)

<a id="ev.periodontitis"></a>
### Periodontitis

*Clinical event · First dictionary* · `ev.periodontitis`

Chronic inflammatory disease of the tissues that support the teeth, with loss of alveolar bone and deepened pockets around the teeth.

**Distinguish** — gingivitis; edentulism

Also indexed under · Periodontitis (Ye 2011)

Source wording · SWEDEN-SCN: alveolar bone loss at more than three teeth with pockets over 4 mm at the same teeth (Ye 2011) \[P01-P9\]

Broader concept · [Periodontal disease](#ev.periodontal-disease)

Questions · [Neutrophils and the mouth](ATLAS.md#neutrophil-oral)

Evidence · [scn-exam](EVIDENCE.md#scn-exam)

Prior inventory · [P01-P9](INVENTORY.md#p01-p9)

<a id="site.blood"></a>
### Peripheral blood

*Tissue or compartment · Atlas draft* · `site.blood`

A circulating compartment sampled for cells, soluble molecules or both. The material retained depends on sample preparation.

**Distinguish** — Serum, plasma, whole blood and isolated blood cells have different contents.

Also indexed under · Circulation

- Broader category · [UBERON:0000178](https://purl.obolibrary.org/obo/UBERON_0000178) · blood (2026-11-05, checked 2026-12-27) · The reference includes blood sampled outside the peripheral circulation.

Questions · [Cell turnover](ATLAS.md#cell-turnover) · [Local and circulating responses](ATLAS.md#airway-timing) · [Lymphocytes in circulation](ATLAS.md#circulating-lymphocytes) · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution) · [Persistence in skin](ATLAS.md#resident-cells) · [Structure and output in antibody deficiency](ATLAS.md#node-output) · [Immune complex handling](ATLAS.md#complex-clearance)

Evidence · [P01-H2](EVIDENCE.md#p01-h2) · [P04-H1](EVIDENCE.md#p04-h1) · [P05-H1](EVIDENCE.md#p05-h1) · [P06-H2](EVIDENCE.md#p06-h2) · [P06-C2](EVIDENCE.md#p06-c2) · [turnover-mean](EVIDENCE.md#turnover-mean) · [turnover-half](EVIDENCE.md#turnover-half) · [monocyte-return](EVIDENCE.md#monocyte-return) · [cold-sites](EVIDENCE.md#cold-sites) · [lad-count](EVIDENCE.md#lad-count) · [node-overlap](EVIDENCE.md#node-overlap) · [complex-blood](EVIDENCE.md#complex-blood) · [complex-spleen](EVIDENCE.md#complex-spleen) · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [silcaat-cd4](EVIDENCE.md#silcaat-cd4) · [esprit-cd4](EVIDENCE.md#esprit-cd4) · [community-serum](EVIDENCE.md#community-serum) · [sepsis-output](EVIDENCE.md#sepsis-output) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [sepsis-secondary](EVIDENCE.md#sepsis-secondary) · [icu-output](EVIDENCE.md#icu-output) · [icu-secondary](EVIDENCE.md#icu-secondary) · [resection-tnf](EVIDENCE.md#resection-tnf) · [resection-uptake](EVIDENCE.md#resection-uptake) · [resection-il6](EVIDENCE.md#resection-il6) · [urate-protein](EVIDENCE.md#urate-protein) · [urate-history](EVIDENCE.md#urate-history) · [adjuvant-signal](EVIDENCE.md#adjuvant-signal) · [adjuvant-repeat](EVIDENCE.md#adjuvant-repeat) · [lad2-kinetics](EVIDENCE.md#lad2-kinetics) · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) · [informs-count](EVIDENCE.md#informs-count) · [fingolimod-return](EVIDENCE.md#fingolimod-return) · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [exercise-monocytes](EVIDENCE.md#exercise-monocytes) · [skin-remains](EVIDENCE.md#skin-remains) · [skin-origin](EVIDENCE.md#skin-origin) · [gluten-il2](EVIDENCE.md#gluten-il2) · [gluten-tetramer](EVIDENCE.md#gluten-tetramer) · [mhc-transplant](EVIDENCE.md#mhc-transplant) · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [mhc-immunity](EVIDENCE.md#mhc-immunity) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [tcr-expansion](EVIDENCE.md#tcr-expansion) · [tcr-specificity](EVIDENCE.md#tcr-specificity) · [tcr-contraction](EVIDENCE.md#tcr-contraction) · [vz-diversity](EVIDENCE.md#vz-diversity) · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [neonate-thymus-count](EVIDENCE.md#neonate-thymus-count) · [thymus-late](EVIDENCE.md#thymus-late) · [tcell-memory-share](EVIDENCE.md#tcell-memory-share) · [hiv-node-vaccines](EVIDENCE.md#hiv-node-vaccines) · [dialysis-complex](EVIDENCE.md#dialysis-complex) · [dialysis-capacity](EVIDENCE.md#dialysis-capacity) · [transfer-frequency](EVIDENCE.md#transfer-frequency) · [cmv-clearance-first](EVIDENCE.md#cmv-clearance-first) · [cmv-maintained](EVIDENCE.md#cmv-maintained) · [marrow-clones](EVIDENCE.md#marrow-clones) · [cart-b-loss](EVIDENCE.md#cart-b-loss) · [xla-response](EVIDENCE.md#xla-response) · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [flu-watch-t](EVIDENCE.md#flu-watch-t) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [ipex-like-marker](EVIDENCE.md#ipex-like-marker) · [tb-controls](EVIDENCE.md#tb-controls) · [phosp-proteins](EVIDENCE.md#phosp-proteins) · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [metcovid-injury](EVIDENCE.md#metcovid-injury) · [step-proteins](EVIDENCE.md#step-proteins) · [step-cells](EVIDENCE.md#step-cells) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [iron-markers](EVIDENCE.md#iron-markers) · [iron-hgb](EVIDENCE.md#iron-hgb) · [pdmc-hgb](EVIDENCE.md#pdmc-hgb) · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-age](EVIDENCE.md#thymus-age) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [adult-rte](EVIDENCE.md#adult-rte) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [prose-surface](EVIDENCE.md#prose-surface) · [prose-flares](EVIDENCE.md#prose-flares) · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [cmv-action](EVIDENCE.md#cmv-action) · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker) · [bela-donor](EVIDENCE.md#bela-donor) · [bela-blasts](EVIDENCE.md#bela-blasts) · [bela-memory](EVIDENCE.md#bela-memory) · [bela-serum](EVIDENCE.md#bela-serum) · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [flu-age-persist](EVIDENCE.md#flu-age-persist) · [flu-age-clones](EVIDENCE.md#flu-age-clones) · [renal-recall](EVIDENCE.md#renal-recall) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [neutrophil-acute-turnover](EVIDENCE.md#neutrophil-acute-turnover) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b) · [neonatal-plasma](EVIDENCE.md#neonatal-plasma) · [neonatal-display](EVIDENCE.md#neonatal-display) · [neonatal-stimulus](EVIDENCE.md#neonatal-stimulus) · [neonatal-rsv](EVIDENCE.md#neonatal-rsv) · [petite-tetanus](EVIDENCE.md#petite-tetanus) · [spleen-division](EVIDENCE.md#spleen-division) · [decidua-pairs](EVIDENCE.md#decidua-pairs) · [decidua-share](EVIDENCE.md#decidua-share) · [decidua-granules](EVIDENCE.md#decidua-granules) · [decidua-release](EVIDENCE.md#decidua-release) · [plasma-geography](EVIDENCE.md#plasma-geography) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [childhood-memory](EVIDENCE.md#childhood-memory) · [childhood-lineage](EVIDENCE.md#childhood-lineage) · [dale-response](EVIDENCE.md#dale-response) · [marrow-transit](EVIDENCE.md#marrow-transit) · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-other-cells](EVIDENCE.md#scnir-other-cells) · [scn-plasma](EVIDENCE.md#scn-plasma) · [adol-ige](EVIDENCE.md#adol-ige) · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [transplant-early](EVIDENCE.md#transplant-early) · [transplant-early-igg](EVIDENCE.md#transplant-early-igg) · [v212-titre](EVIDENCE.md#v212-titre) · [v212-spots](EVIDENCE.md#v212-spots) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [bmt-proliferation](EVIDENCE.md#bmt-proliferation) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [zoe-older-antibody](EVIDENCE.md#zoe-older-antibody) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells) · [zoe-clones](EVIDENCE.md#zoe-clones) · [pad-serology](EVIDENCE.md#pad-serology) · [pad-cellular](EVIDENCE.md#pad-cellular) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [vienna-new](EVIDENCE.md#vienna-new) · [nz-response](EVIDENCE.md#nz-response) · [cll-serum](EVIDENCE.md#cll-serum) · [cvid-trough](EVIDENCE.md#cvid-trough) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers) · [flu27-later](EVIDENCE.md#flu27-later) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) · [som-source-collection](EVIDENCE.md#som-source-collection) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [ifnb-variation](EVIDENCE.md#ifnb-variation) · [hfgp-rounds](EVIDENCE.md#hfgp-rounds) · [hfgp-spread](EVIDENCE.md#hfgp-spread) · [hfgp-groups](EVIDENCE.md#hfgp-groups) · [hfgp-counts](EVIDENCE.md#hfgp-counts) · [gap-markers](EVIDENCE.md#gap-markers) · [oulu-signals](EVIDENCE.md#oulu-signals) · [injury-receptor](EVIDENCE.md#injury-receptor) · [trauma-response-a](EVIDENCE.md#trauma-response-a) · [trauma-response-b](EVIDENCE.md#trauma-response-b) · [injury-counts](EVIDENCE.md#injury-counts) · [critical-monocytes](EVIDENCE.md#critical-monocytes) · [cmv-format](EVIDENCE.md#cmv-format) · [allo-later-cells](EVIDENCE.md#allo-later-cells) · [node-t-overlap](EVIDENCE.md#node-t-overlap) · [node-cvid-structure](EVIDENCE.md#node-cvid-structure) · [themba-count](EVIDENCE.md#themba-count) · [artcc-gain](EVIDENCE.md#artcc-gain) · [graft-early-cells](EVIDENCE.md#graft-early-cells) · [liver-patient-uptake](EVIDENCE.md#liver-patient-uptake) · [liver-uptake-course](EVIDENCE.md#liver-uptake-course) · [liver-plasma-assay](EVIDENCE.md#liver-plasma-assay) · [mott-output](EVIDENCE.md#mott-output) · [mott-serum](EVIDENCE.md#mott-serum) · [cardiac-reversing](EVIDENCE.md#cardiac-reversing) · [icu-secretion-division](EVIDENCE.md#icu-secretion-division) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [icu-myeloid-time](EVIDENCE.md#icu-myeloid-time) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness) · [icu-regulatory-first](EVIDENCE.md#icu-regulatory-first) · [icu-regulatory-first-cases](EVIDENCE.md#icu-regulatory-first-cases) · [infect-treg](EVIDENCE.md#infect-treg) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later) · [swibreg-crp](EVIDENCE.md#swibreg-crp) · [renal-care-binding](EVIDENCE.md#renal-care-binding) · [renal-care-later](EVIDENCE.md#renal-care-later) · [dci-binding](EVIDENCE.md#dci-binding) · [imperial-response](EVIDENCE.md#imperial-response) · [imperial-repeats](EVIDENCE.md#imperial-repeats) · [vroom-interim](EVIDENCE.md#vroom-interim) · [vroom-binding](EVIDENCE.md#vroom-binding) · [vroom-later](EVIDENCE.md#vroom-later) · [vroom-activity](EVIDENCE.md#vroom-activity) · [vroom-infections](EVIDENCE.md#vroom-infections) · [berlin-activity](EVIDENCE.md#berlin-activity) · [rheum-conversion](EVIDENCE.md#rheum-conversion) · [rheum-activity](EVIDENCE.md#rheum-activity) · [canada-hai](EVIDENCE.md#canada-hai) · [uptake-antibodies](EVIDENCE.md#uptake-antibodies) · [clinic-cd4](EVIDENCE.md#clinic-cd4) · [lung-assay-visits](EVIDENCE.md#lung-assay-visits) · [lung-five-month](EVIDENCE.md#lung-five-month) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement) · [lung-paired-sites](EVIDENCE.md#lung-paired-sites) · [lung-dual-test](EVIDENCE.md#lung-dual-test) · [fa-proliferation](EVIDENCE.md#fa-proliferation) · [fa-mitogen](EVIDENCE.md#fa-mitogen) · [fa-bcell](EVIDENCE.md#fa-bcell) · [fa-adjustment](EVIDENCE.md#fa-adjustment) · [thymic-cellular](EVIDENCE.md#thymic-cellular) · [cd19-memory](EVIDENCE.md#cd19-memory) · [lad2-blood](EVIDENCE.md#lad2-blood) · [was-chimerism](EVIDENCE.md#was-chimerism) · [was-platelets](EVIDENCE.md#was-platelets)

<a id="event.bowel-activity"></a>
### Persistence of intestinal symptoms

*Clinical event · Atlas draft* · `event.bowel-activity`

Continuing bowel symptoms or inflammation during the study’s observation window.

**Distinguish** — Diarrhea, persistent histological inflammation and an infection with an identified organism are distinct observations.

Evidence · [ipex-enteropathy](EVIDENCE.md#ipex-enteropathy) · [colitis-care](EVIDENCE.md#colitis-care)

<a id="event.hbv-persistence"></a>
### Persistent hepatitis B surface antigen

*Clinical event · Atlas draft* · `event.hbv-persistence`

Detection of surface antigen on successive visits separated here by at least six months.

**Distinguish** — This marker differs from antibody to the surface antigen after immunization.

Also indexed under · Persistent HBsAg

Evidence · [mil-hbv-chronic](EVIDENCE.md#mil-hbv-chronic)

<a id="da.person-with-event"></a>
### Person with at least one event

*Design or analysis term · First dictionary* · `da.person-with-event`

A participant counted once if they had the event at all; the unit of a proportion or of a time-to-first-event analysis.

**Distinguish** — Episode as unit of count

Also indexed under · Episode; participant; person-years

Source wording · COSTOP: participants with at least one episode, the unit of a time-to-first-event analysis \[C2-O5\]

Questions · [Episodes, people and observation time](ATLAS.md#replacement-endpoints)

Evidence · [P05-P6](EVIDENCE.md#p05-p6) · [ig-meta-current](EVIDENCE.md#ig-meta-current) · [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant) · [costop-first](EVIDENCE.md#costop-first)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O5](INVENTORY.md#c2-o5), [P02-P5](INVENTORY.md#p02-p5), [P05-P1](INVENTORY.md#p05-p1), [P05-P6](INVENTORY.md#p05-p6), [P05-P14](INVENTORY.md#p05-p14), [P05-P16](INVENTORY.md#p05-p16)

<a id="design.person-season"></a>
### Person-season

*Design or analysis term · Atlas draft* · `design.person-season`

One person observed during one defined season. The same person can contribute observations in several years.

**Distinguish** — Seasonal enrollments are not a count of distinct participants. Repeated observations can share previous exposures and responses.

Also indexed under · Participant-season · Seasonal enrollment

Questions · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

Evidence · [granzyme-change](EVIDENCE.md#granzyme-change) · [granzyme-later](EVIDENCE.md#granzyme-later) · [four-season-titer](EVIDENCE.md#four-season-titer) · [four-season-illness](EVIDENCE.md#four-season-illness) · [four-season-cases](EVIDENCE.md#four-season-cases) · [four-season-granzyme](EVIDENCE.md#four-season-granzyme)

<a id="da.person-time-at-risk"></a>
### Person-time at risk

*Design or analysis term · First dictionary* · `da.person-time-at-risk`

The summed follow-up time during which participants could have a new event counted, used as the denominator of a rate.

**Distinguish** — the number of participants; Not-at-risk window

Also indexed under · Episode; participant; person-years

Source wording · COSTOP: rates per 100 person-years at risk \[C2-O2\]

Evidence · [ch-sot-burden](EVIDENCE.md#ch-sot-burden) · [costop-episodes](EVIDENCE.md#costop-episodes) · [costop-first](EVIDENCE.md#costop-first) · [bmt0201-density](EVIDENCE.md#bmt0201-density) · [swibreg-first](EVIDENCE.md#swibreg-first) · [swibreg-late](EVIDENCE.md#swibreg-late) · [dci-diagnoses](EVIDENCE.md#dci-diagnoses) · [ana-rate](EVIDENCE.md#ana-rate)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [C2-O5](INVENTORY.md#c2-o5)

<a id="event.pertussis"></a>
### Pertussis

*Organism or syndrome · Atlas draft* · `event.pertussis`

Respiratory disease associated with Bordetella pertussis. Clinical reports here use laboratory testing in a defined case population.

**Distinguish** — A response to a vaccine component is a laboratory measurement. Test-negative controls and community controls may have different care-seeking patterns.

Also indexed under · whooping cough · Bordetella pertussis

Questions · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

Evidence · [pertussis-clinical](EVIDENCE.md#pertussis-clinical)

<a id="cell.phagocyte"></a>
### Phagocyte

*Cell or cell state · Atlas draft* · `cell.phagocyte`

A cell capable of engulfing material, including neutrophils and macrophages.

**Distinguish** — Different phagocytes can recognize different material and need not behave alike in blood and tissue.

- Concept · [CL:0000234](https://purl.obolibrary.org/obo/CL_0000234) · phagocyte (2026-12-22, checked 2026-12-27)

Questions · [Activity after ingestion](ATLAS.md#after-engulfment) · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

Evidence · [cgd-function](EVIDENCE.md#cgd-function) · [skin-age-clearance](EVIDENCE.md#skin-age-clearance) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake)

<a id="mol.oxidase"></a>
### Phagocyte NADPH oxidase

*Molecule or complex · Atlas draft* · `mol.oxidase`

A protein complex involved in generating reactive oxygen products in phagocytes.

**Distinguish** — Amount of a protein subunit, overall activity and clinical course are distinct observations.

Also indexed under · NOX2

- Broader category · [GO:0043020](https://www.ebi.ac.uk/QuickGO/term/GO:0043020) · NADPH oxidase complex (2026-07-26, checked 2026-12-27) · The atlas entry specifies a phagocyte complex.

Questions · [Activity after ingestion](ATLAS.md#after-engulfment)

Evidence · [cgd-function](EVIDENCE.md#cgd-function) · [cgd-residual](EVIDENCE.md#cgd-residual)

<a id="read.physical-performance"></a>
### Physical performance in acute care

*Host measurement · Atlas draft* · `read.physical-performance`

A structured assessment of what a person can do during admission or early recovery.

**Distinguish** — Performance in the assessment setting may differ from usual activities after discharge. Ability to complete the test affects who contributes.

Evidence · [sepsis-physical](EVIDENCE.md#sepsis-physical)

<a id="drug.pilocarpine"></a>
### Pilocarpine

*Perturbation · Atlas draft* · `drug.pilocarpine`

A muscarinic receptor agonist used in studies of gland secretion.

**Distinguish** — Increased flow during treatment does not establish repair of the gland or prevention of oral disease.

- Ingredient · [RxNorm:8328](https://rxnav.nlm.nih.gov/REST/rxcui/8328/properties.json) · pilocarpine (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-drug.pilocarpine)

Evidence · [saliva-flow](EVIDENCE.md#saliva-flow) · [saliva-tears](EVIDENCE.md#saliva-tears)

<a id="site.placenta"></a>
### Placenta

*Tissue or compartment · Atlas draft* · `site.placenta`

An organ at the maternal–fetal interface through which IgG can pass to the fetal circulation.

**Distinguish** — Maternal serum, cord blood, infant blood and breast milk require distinct sampling labels.

- Concept · [UBERON:0001987](https://purl.obolibrary.org/obo/UBERON_0001987) · placenta (2026-11-05, checked 2026-12-27)

Questions · [Antibody transfer before birth](ATLAS.md#placental-rsv) · [Influenza antibody in early life](ATLAS.md#placental-influenza)

Evidence · [matisse-transfer](EVIDENCE.md#matisse-transfer) · [matisse-maternal](EVIDENCE.md#matisse-maternal) · [nepal-cord](EVIDENCE.md#nepal-cord)

<a id="state.psoriasis"></a>
### Plaque psoriasis

*Immune state · Atlas draft* · `state.psoriasis`

An inflammatory skin disease with characteristic thickened plaques. Studies can follow lesional tissue and body surface signs over time.

**Distinguish** — Skin clearance does not establish the absence of inflammation elsewhere or the effect on an unrelated clinical event.

Also indexed under · psoriasis vulgaris

- Broader category · [MONDO:0005083](https://purl.obolibrary.org/obo/MONDO_0005083) · psoriasis (2026-12-01, checked 2026-12-27) · The studies here specify plaque psoriasis.

Clinical settings · [Systemic therapy for psoriasis](SETTINGS.md#psoriasis)

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

Evidence · [psoriasis-skin](EVIDENCE.md#psoriasis-skin) · [psoriasis-clear](EVIDENCE.md#psoriasis-clear) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral) · [psoriasis-long](EVIDENCE.md#psoriasis-long) · [psoriasis-serious](EVIDENCE.md#psoriasis-serious) · [psoriasis-cohort](EVIDENCE.md#psoriasis-cohort)

<a id="cell.plasma"></a>
### Plasma cell

*Cell or cell state · Atlas draft* · `cell.plasma`

A differentiated B-lineage cell specialized for antibody secretion. Tissue studies may also examine its surface molecules.

**Distinguish** — Antibody secretion does not establish presentation of a particular peptide to a T cell.

Also indexed under · Antibody-secreting plasma cell

- Concept · [CL:0000786](https://purl.obolibrary.org/obo/CL_0000786) · plasma cell (2026-12-22, checked 2026-12-27)

Questions · [Antigen display and recognition](ATLAS.md#antigen-display) · [Structure and output in antibody deficiency](ATLAS.md#node-output) · [Sustaining antibody production](ATLAS.md#secretion-persistence) · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart)

Evidence · [gut-display](EVIDENCE.md#gut-display) · [gut-machinery](EVIDENCE.md#gut-machinery) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [marrow-influenza](EVIDENCE.md#marrow-influenza) · [marrow-clones](EVIDENCE.md#marrow-clones) · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [cart-residual](EVIDENCE.md#cart-residual) · [plasma-geography](EVIDENCE.md#plasma-geography) · [marrow-antigen](EVIDENCE.md#marrow-antigen) · [marrow-repeat](EVIDENCE.md#marrow-repeat) · [node-cvid-plasma](EVIDENCE.md#node-cvid-plasma)

<a id="read.citrulline"></a>
### Plasma citrulline

*Host measurement · Atlas draft* · `read.citrulline`

A circulating amino acid used in some treatment cohorts as an indirect measure of functioning small intestinal epithelium.

**Distinguish** — Concentration is affected by factors beyond epithelial injury. It does not identify the source of a bloodstream infection.

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury)

Evidence · [gut-citrulline](EVIDENCE.md#gut-citrulline) · [gut-bloodstream](EVIDENCE.md#gut-bloodstream) · [bsi-class](EVIDENCE.md#bsi-class) · [bsi-duration](EVIDENCE.md#bsi-duration)

<a id="read.plasma-cytokine"></a>
### Plasma cytokine concentration

*Host measurement · Atlas draft* · `read.plasma-cytokine`

Amount of a signaling protein per volume of plasma at a specified visit.

**Distinguish** — Record the blood fraction explicitly. A serum result and a stimulated whole-blood response measure different material.

Also indexed under · Plasma cytokine

Questions · [Signals in early infancy](ATLAS.md#neonatal-response) · [Local and circulating responses](ATLAS.md#airway-timing) · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [gluten-il2](EVIDENCE.md#gluten-il2) · [neonatal-plasma](EVIDENCE.md#neonatal-plasma) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [periop-paired](EVIDENCE.md#periop-paired) · [periop-illness](EVIDENCE.md#periop-illness)

<a id="hm.hcap-18"></a>
### Plasma hCAP-18 (pro-LL-37) level

*Host measurement · First dictionary* · `hm.hcap-18`

The plasma concentration of hCAP-18, the propeptide from which the antimicrobial peptide LL-37 is cut, reported relative to a reference plasma.

**Distinguish** — the LL-37 peptide; Neutrophil function ex vivo

Also indexed under · hCAP-18 (pro-LL-37)

Source wording · SWEDEN-SCN: plasma level of the propeptide of LL-37, as percent of a reference \[P01-H7\]

Questions · [Neutrophils and the mouth](ATLAS.md#neutrophil-oral)

Evidence · [scn-plasma](EVIDENCE.md#scn-plasma)

Prior inventory · [P01-H7](INVENTORY.md#p01-h7)

<a id="cell.plasmablast"></a>
### Plasmablast

*Cell or cell state · Atlas draft* · `cell.plasmablast`

An activated antibody-secreting B-lineage cell that can appear transiently in blood during an immune response.

**Distinguish** — A transient rise cannot establish how long serum antibody or memory will persist.

Also indexed under · Circulating plasmablast

- Concept · [CL:0000980](https://purl.obolibrary.org/obo/CL_0000980) · plasmablast (2026-12-22, checked 2026-12-27)

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation) · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Structure and output in antibody deficiency](ATLAS.md#node-output) · [Expansion and activation in later life](ATLAS.md#older-influenza) · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion) · [Persistence in blood](ATLAS.md#b-cell-memory) · [Revaccination after transplantation](ATLAS.md#post-transplant-recall) · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

Evidence · [node-overlap](EVIDENCE.md#node-overlap) · [cvid-blasts](EVIDENCE.md#cvid-blasts) · [marrow-clones](EVIDENCE.md#marrow-clones) · [hct-recall-cells](EVIDENCE.md#hct-recall-cells) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [bela-donor](EVIDENCE.md#bela-donor) · [bela-blasts](EVIDENCE.md#bela-blasts) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b) · [plasma-geography](EVIDENCE.md#plasma-geography)

<a id="read.plasmablast-differentiation"></a>
### Plasmablast formation in a cell assay

*Host measurement · Atlas draft* · `read.plasmablast-differentiation`

The appearance of cells with a plasmablast phenotype under a specified comparison.

**Distinguish** — The assay measures differentiation in the preparation. It cannot directly count plasmablasts that formed in a living person.

Evidence · [bela-donor](EVIDENCE.md#bela-donor)

<a id="cell.pdc"></a>
### Plasmacytoid dendritic cell

*Cell or cell state · Atlas draft* · `cell.pdc`

A dendritic cell population studied for soluble signaling and antigen presentation in humans.

**Distinguish** — The name describes appearance. This cell is distinct from an antibody-secreting plasma cell.

Also indexed under · pDC

- Concept · [CL:0000784](https://purl.obolibrary.org/obo/CL_0000784) · plasmacytoid dendritic cell (2026-12-22, checked 2026-12-27)

Questions · [IgE and tissue sensitivity](ATLAS.md#allergen-sensing) · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [prose-surface](EVIDENCE.md#prose-surface) · [prose-flares](EVIDENCE.md#prose-flares) · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [lupus-sources](EVIDENCE.md#lupus-sources) · [neonatal-display](EVIDENCE.md#neonatal-display) · [bmt0201-graft](EVIDENCE.md#bmt0201-graft)

<a id="og.plasmodium"></a>
### Plasmodium (malaria parasites)

*Organism or syndrome · First dictionary* · `og.plasmodium`

A genus of protozoan parasites, carried by mosquitoes, that infect human red blood cells; Plasmodium falciparum causes most severe disease.

**Distinguish** — Clinical malaria (fever plus parasitaemia); Malaria

Clinical settings · [Malaria follow-up in community studies](SETTINGS.md#seasonal-malaria) · [Kidney outcomes during malaria illness](SETTINGS.md#malaria-renal)

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial) · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort) · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

Evidence · [costop-malaria](EVIDENCE.md#costop-malaria) · [rtss-clinical](EVIDENCE.md#rtss-clinical) · [rtss-severe](EVIDENCE.md#rtss-severe) · [junju-mbc](EVIDENCE.md#junju-mbc) · [junju-serum](EVIDENCE.md#junju-serum) · [junju-mbc-event](EVIDENCE.md#junju-mbc-event) · [junju-ab-event](EVIDENCE.md#junju-ab-event) · [falciparum-creatinine](EVIDENCE.md#falciparum-creatinine) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [knowlesi-creatinine](EVIDENCE.md#knowlesi-creatinine) · [knowlesi-aki](EVIDENCE.md#knowlesi-aki) · [uganda-density](EVIDENCE.md#uganda-density) · [uganda-temperature](EVIDENCE.md#uganda-temperature) · [uganda-illness](EVIDENCE.md#uganda-illness) · [mali-detection](EVIDENCE.md#mali-detection) · [mali-illness](EVIDENCE.md#mali-illness) · [costop-episodes](EVIDENCE.md#costop-episodes) · [costop-first](EVIDENCE.md#costop-first) · [costop-small](EVIDENCE.md#costop-small)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [C2-O4](INVENTORY.md#c2-o4), [C2-O5](INVENTORY.md#c2-o5)

<a id="read.platelet"></a>
### Platelet count

*Host measurement · Atlas draft* · `read.platelet`

The concentration of platelets in circulating blood. In transplant follow-up it can be reported as a count or the fraction crossing a specified threshold.

**Distinguish** — Platelet recovery is distinct from neutrophil engraftment, donor cell fraction or the recovery of a functional immune response.

Also indexed under · Thrombocyte count

Questions · [Cell origin and recovery in Wiskott–Aldrich syndrome](ATLAS.md#was-donor)

Evidence · [was-platelets](EVIDENCE.md#was-platelets)

<a id="pt.pneumococcal-conjugate-vaccine"></a>
### Pneumococcal conjugate vaccine

*Perturbation · First dictionary* · `pt.pneumococcal-conjugate-vaccine`

A pneumococcal vaccine in which capsular polysaccharides are linked to a carrier protein, so that the response draws on T-cell help.

**Distinguish** — Pneumococcal polysaccharide vaccine

Broader concept · [Pneumococcal vaccine](#pt.pneumococcal-vaccine)

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.pneumococcal-conjugate-vaccine)

Clinical settings · [Clinical endpoints in prevention trials among older adults](SETTINGS.md#prevention-older)

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine) · [Which definition makes someone a responder?](ATLAS.md#jak-responses) · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

Evidence · [capita-opsonic](EVIDENCE.md#capita-opsonic) · [capita-pneumonia](EVIDENCE.md#capita-pneumonia) · [capita-invasive](EVIDENCE.md#capita-invasive) · [capita-all](EVIDENCE.md#capita-all) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [balance-pcv](EVIDENCE.md#balance-pcv) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-opa](EVIDENCE.md#beyond-opa)

Prior inventory · [P05-H4](INVENTORY.md#p05-h4)

<a id="event.pneumococcus"></a>
### Pneumococcal disease

*Organism or syndrome · Atlas draft* · `event.pneumococcus`

Disease attributed to Streptococcus pneumoniae. Studies can define endpoints by site, invasiveness or a set of vaccine serotypes.

**Distinguish** — Pneumonia from any cause has a broader denominator of events. Colonization alone does not establish disease.

Also indexed under · pneumococcus · Streptococcus pneumoniae · invasive pneumococcal disease

Questions · [Prevention at different ages](ATLAS.md#spleen-prevention) · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine) · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

Evidence · [props-early](EVIDENCE.md#props-early) · [props-later](EVIDENCE.md#props-later) · [pneumo-binding](EVIDENCE.md#pneumo-binding) · [pneumo-functional](EVIDENCE.md#pneumo-functional) · [capita-opsonic](EVIDENCE.md#capita-opsonic) · [capita-pneumonia](EVIDENCE.md#capita-pneumonia) · [capita-invasive](EVIDENCE.md#capita-invasive) · [hct-ipd](EVIDENCE.md#hct-ipd) · [sickle-ipd](EVIDENCE.md#sickle-ipd) · [subclass-early](EVIDENCE.md#subclass-early) · [subclass-clinical](EVIDENCE.md#subclass-clinical)

<a id="pt.pneumococcal-polysaccharide-vaccine"></a>
### Pneumococcal polysaccharide vaccine

*Perturbation · First dictionary* · `pt.pneumococcal-polysaccharide-vaccine`

A pneumococcal vaccine of plain capsular polysaccharides, antigens to which antibody is made without T-cell help.

**Distinguish** — Pneumococcal conjugate vaccine

Broader concept · [Pneumococcal vaccine](#pt.pneumococcal-vaccine)

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.pneumococcal-polysaccharide-vaccine)

Questions · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine)

Evidence · [ms-polysaccharide](EVIDENCE.md#ms-polysaccharide) · [props-later](EVIDENCE.md#props-later) · [myeloma-challenge](EVIDENCE.md#myeloma-challenge) · [ra-capsule](EVIDENCE.md#ra-capsule) · [siga-response](EVIDENCE.md#siga-response) · [siga-history](EVIDENCE.md#siga-history) · [myeloma-cohort-response](EVIDENCE.md#myeloma-cohort-response) · [subclass-late](EVIDENCE.md#subclass-late) · [subclass-early](EVIDENCE.md#subclass-early) · [subclass-clinical](EVIDENCE.md#subclass-clinical) · [nz-response](EVIDENCE.md#nz-response) · [deletion-response](EVIDENCE.md#deletion-response) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-two](EVIDENCE.md#tac-two) · [visara-ppv](EVIDENCE.md#visara-ppv) · [psa-vaccine](EVIDENCE.md#psa-vaccine) · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv)

Prior inventory · [P05-H5](INVENTORY.md#p05-h5)

<a id="pt.pneumococcal-vaccine"></a>
### Pneumococcal vaccine

*Perturbation · First dictionary* · `pt.pneumococcal-vaccine`

A vaccine against capsular types of Streptococcus pneumoniae, of either the conjugate or the plain polysaccharide kind.

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.pneumococcal-vaccine)

Clinical settings · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Evidence · [pneumo-binding](EVIDENCE.md#pneumo-binding) · [pneumo-functional](EVIDENCE.md#pneumo-functional) · [siga-igg2](EVIDENCE.md#siga-igg2) · [siga-history-other](EVIDENCE.md#siga-history-other) · [hct-ipd](EVIDENCE.md#hct-ipd) · [deletion-pneumo](EVIDENCE.md#deletion-pneumo)

Prior inventory · [P05-P13](INVENTORY.md#p05-p13)

<a id="event.pjp"></a>
### Pneumocystis pneumonia

*Organism or syndrome · Atlas draft* · `event.pjp`

A pulmonary syndrome attributed to Pneumocystis jirovecii, a fungus. Studies vary in their confirmation criteria.

**Distinguish** — A record of exposure or detection alone does not establish pneumonia.

Also indexed under · PJP · PCP · Pneumocystis jirovecii pneumonia

Evidence · [xhigm-pneumocystis](EVIDENCE.md#xhigm-pneumocystis)

<a id="og.pneumonia"></a>
### Pneumonia

*Organism or syndrome · First dictionary* · `og.pneumonia`

Infection of the lung tissue, counted as a clinical syndrome whatever the organism.

**Distinguish** — Upper respiratory tract infection

Clinical settings · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course)

Questions · [Responses after tissue injury](ATLAS.md#surgery-response) · [Early stability and later illness](ATLAS.md#pneumonia-course)

Evidence · [mhc-pneumonia](EVIDENCE.md#mhc-pneumonia) · [resection-il6](EVIDENCE.md#resection-il6) · [resection-pneumonia](EVIDENCE.md#resection-pneumonia) · [lad-pneumonia](EVIDENCE.md#lad-pneumonia) · [skin-series-infection](EVIDENCE.md#skin-series-infection) · [mhc-initial](EVIDENCE.md#mhc-initial) · [capita-pneumonia](EVIDENCE.md#capita-pneumonia) · [capita-all](EVIDENCE.md#capita-all) · [cart-infections-late](EVIDENCE.md#cart-infections-late) · [myeloma-invasive](EVIDENCE.md#myeloma-invasive) · [siga-history](EVIDENCE.md#siga-history) · [xla-pneumonia](EVIDENCE.md#xla-pneumonia) · [step-proteins](EVIDENCE.md#step-proteins) · [step-cells](EVIDENCE.md#step-cells) · [step-stable](EVIDENCE.md#step-stable) · [step-relapse](EVIDENCE.md#step-relapse) · [step-later](EVIDENCE.md#step-later) · [step-mortality](EVIDENCE.md#step-mortality) · [flu-age-pneumonia](EVIDENCE.md#flu-age-pneumonia) · [french-episodes](EVIDENCE.md#french-episodes) · [xla-usid](EVIDENCE.md#xla-usid) · [xla-earlier](EVIDENCE.md#xla-earlier) · [nz-pneumonia](EVIDENCE.md#nz-pneumonia) · [cvid-trough](EVIDENCE.md#cvid-trough) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4), [P02-P3](INVENTORY.md#p02-p3), [P04-P8](INVENTORY.md#p04-p8), [P05-P1](INVENTORY.md#p05-p1), [P05-P2](INVENTORY.md#p05-p2), [P05-P4](INVENTORY.md#p05-p4), [P05-P5](INVENTORY.md#p05-p5), [P05-P10](INVENTORY.md#p05-p10), [P05-P13](INVENTORY.md#p05-p13), [P05-P16](INVENTORY.md#p05-p16)

<a id="read.polyfunction"></a>
### Polyfunctional cellular response

*Host measurement · Atlas draft* · `read.polyfunction`

The number or proportion of cells meeting a study definition for multiple measured functions in the same cell.

**Distinguish** — The definition depends on the panel and cell subset. It does not directly demonstrate target removal or clinical protection.

Also indexed under · polyfunctionality · multifunctional T cells

Questions · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

Evidence · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker)

<a id="read.polystrength"></a>
### Polyfunctional strength index

*Host measurement · Atlas draft* · `read.polystrength`

A study summary combining the fraction of individual cells releasing multiple cytokines and the measured intensity of those signals.

**Distinguish** — The index can change because more cells met the definition, their signals changed in strength, or both. It differs from a simple proportion of positive cells.

Also indexed under · PSI · Polyfunctionality strength index

Evidence · [ipi-multiple](EVIDENCE.md#ipi-multiple)

<a id="event.covid-pcr"></a>
### Positive SARS-CoV-2 test after vaccination

*Clinical event · Atlas draft* · `event.covid-pcr`

Detection of SARS-CoV-2 nucleic acid after the study’s specified postvaccination interval.

**Distinguish** — Testing may be prompted by symptoms, exposure or routine surveillance. A positive test does not by itself establish severity.

Also indexed under · SARS-CoV-2 detection · Breakthrough SARS-CoV-2 infection

Questions · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance)

Evidence · [clarity-test](EVIDENCE.md#clarity-test) · [imperial-illness](EVIDENCE.md#imperial-illness) · [imperial-levels](EVIDENCE.md#imperial-levels)

<a id="ev.ifd-possible"></a>
### Possible invasive fungal disease

*Clinical event · First dictionary* · `ev.ifd-possible`

Invasive fungal disease suspected on a host factor and a clinical feature when mycologic evidence was not found.

**Distinguish** — Probable invasive fungal disease; empirical antifungal treatment

Also indexed under · Possible IFD

Source wording · EORTC-MSG-CONSENSUS: a host factor and a clinical feature, with mycologic evidence not found \[C1-O3\] \| PARK2016: counted in a secondary endpoint only \[C1-O1\]

Broader concept · [Invasive fungal disease](#ev.invasive-fungal-disease)

Evidence · [park-ifd](EVIDENCE.md#park-ifd)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O3](INVENTORY.md#c1-o3), [C1-O4](INVENTORY.md#c1-o4)

<a id="design.panel-overlap"></a>
### Possible participant overlap between reports

*Design or analysis term · Atlas draft* · `design.panel-overlap`

Separate publications can draw tissue, blood or follow-up observations from some of the same people.

**Distinguish** — An unresolved overlap cannot be treated as proof of independent replication or proof that the groups are identical.

Also indexed under · Donor overlap

Evidence · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [childhood-memory](EVIDENCE.md#childhood-memory) · [childhood-lineage](EVIDENCE.md#childhood-lineage)

<a id="da.post-hoc-analysis"></a>
### Post hoc analysis

*Design or analysis term · First dictionary* · `da.post-hoc-analysis`

An analysis chosen after the data were seen, not specified in the protocol.

**Distinguish** — Exploratory end point

Evidence · [peds-terms](EVIDENCE.md#peds-terms) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-course](EVIDENCE.md#zoe-course)

Prior inventory · [P03-P17](INVENTORY.md#p03-p17), [P04-P5](INVENTORY.md#p04-p5), [P04-P6](INVENTORY.md#p04-p6), [P04-P7](INVENTORY.md#p04-p7), [P04-H4](INVENTORY.md#p04-h4)

<a id="event.long-covid"></a>
### Post-COVID-19 condition

*Organism or syndrome · Atlas draft* · `event.long-covid`

Persistent or new symptoms after acute COVID-19. Entry criteria, hospital history and time from infection vary across studies.

**Distinguish** — One ongoing symptom, a formal syndrome definition and a response to a global recovery question can identify different groups.

Also indexed under · long COVID · PASC

Questions · [Life after hospital discharge](ATLAS.md#covid-rehabilitation)

Evidence · [regain-three](EVIDENCE.md#regain-three) · [regain-later](EVIDENCE.md#regain-later) · [phosp-recovery](EVIDENCE.md#phosp-recovery) · [phosp-proteins](EVIDENCE.md#phosp-proteins)

<a id="event.post-tb"></a>
### Post-tuberculosis lung disease

*Organism or syndrome · Atlas draft* · `event.post-tb`

Persistent respiratory abnormalities after treatment of pulmonary tuberculosis, described using symptoms, imaging and physiological testing.

**Distinguish** — Persistent cough or an abnormal lung function test does not establish recurrent active tuberculosis.

Also indexed under · PTLD · post-TB lung disease

Broader concept · [Mycobacterium tuberculosis](#og.mycobacterium-tuberculosis)

Clinical settings · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course)

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

Evidence · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [blantyre-imaging](EVIDENCE.md#blantyre-imaging) · [blantyre-average](EVIDENCE.md#blantyre-average) · [blantyre-individual](EVIDENCE.md#blantyre-individual) · [uganda-walk](EVIDENCE.md#uganda-walk) · [uganda-symptoms](EVIDENCE.md#uganda-symptoms)

<a id="ev.postherpetic-neuralgia"></a>
### Postherpetic neuralgia

*Clinical event · First dictionary* · `ev.postherpetic-neuralgia`

Pain that persists or appears in the area of a herpes zoster rash long after the rash began. Sources set different pain thresholds and time points.

**Distinguish** — Zoster-associated pain; Confirmed herpes zoster

Source wording · ZOE-HSCT: registry: a count of participants, with no criterion given there \[P04-P4\] \| ZOE-HSCT: Curran 2022: clinically significant pain persisting beyond 3 months, a Kaplan-Meier estimate \[P04-P5\] \| V212-001: pain score 3 or greater persisting or appearing 90 days or more after rash onset \[P04-P9\]

Questions · [Recall in older adults](ATLAS.md#zoster-age)

Evidence · [sps-neuralgia](EVIDENCE.md#sps-neuralgia) · [zoe-neuralgia](EVIDENCE.md#zoe-neuralgia)

Prior inventory · [P04-P4](INVENTORY.md#p04-p4), [P04-P5](INVENTORY.md#p04-p5), [P04-P9](INVENTORY.md#p04-p9)

<a id="drug.prednisone"></a>
### Prednisone

*Perturbation · Atlas draft* · `drug.prednisone`

A systemic glucocorticoid studied in inflammatory conditions and acute respiratory illness.

**Distinguish** — Changes in blood proteins or leukocyte counts under treatment require separate interpretation from clinical events.

- Ingredient · [RxNorm:8640](https://rxnav.nlm.nih.gov/REST/rxcui/8640/properties.json) · prednisone (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-drug.prednisone)

Clinical settings · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course)

Evidence · [step-proteins](EVIDENCE.md#step-proteins) · [step-cells](EVIDENCE.md#step-cells) · [step-stable](EVIDENCE.md#step-stable) · [step-relapse](EVIDENCE.md#step-relapse) · [step-later](EVIDENCE.md#step-later) · [step-mortality](EVIDENCE.md#step-mortality)

<a id="pt.preemptive"></a>
### Preemptive antiviral strategy

*Perturbation · Atlas draft* · `pt.preemptive`

A trial policy in which surveillance for evidence of infection informs the decision to start treatment.

**Distinguish** — It differs from routine prophylaxis and from treatment begun after symptoms. The effects of a policy include testing and follow-up as well as drug exposure.

Study comparisons · [Infection prevention and monitoring](INTERVENTIONS.md#tx-pt.preemptive)

Clinical settings · [CMV prevention after kidney, liver or lung transplantation](SETTINGS.md#organ-cmv)

Evidence · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker) · [capsil-disease](EVIDENCE.md#capsil-disease)

<a id="fn.cross-present"></a>
### Present external material through class I

*Function · Atlas draft* · `fn.cross-present`

Display peptides derived from material acquired outside the presenting cell to CD8 T cells through class I molecules.

**Distinguish** — A CD8 response observed in a patient does not uniquely identify the cell or route of presentation.

Broader concept · [F05](ATLAS.md#f05)

- Concept · [GO:0042590](https://www.ebi.ac.uk/QuickGO/term/GO:0042590) · antigen processing and presentation of exogenous peptide antigen via MHC class I (2026-07-26, checked 2026-12-27)

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing)

Evidence · [cross-skin](EVIDENCE.md#cross-skin) · [melanoma-recall](EVIDENCE.md#melanoma-recall)

<a id="fn.limit-damage"></a>
### Preserve function during illness

*Function · Atlas draft* · `fn.limit-damage`

Limit the effect of illness on tissues and organs while a person recovers.

**Distinguish** — Evidence of disease tolerance requires comparison at comparable burden of infection. Better survival alone cannot establish that mechanism.

Broader concept · [F12](ATLAS.md#f12)

Questions · [Skin circulation and clinical course](ATLAS.md#sepsis-perfusion) · [Inflammation, survival and lung function](ATLAS.md#acute-survival) · [Early stability and later illness](ATLAS.md#pneumonia-course) · [Hearing after meningitis](ATLAS.md#meningitis-hearing) · [Organ injury during acute illness](ATLAS.md#kidney-injury) · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

Evidence · [recovery-mortality](EVIDENCE.md#recovery-mortality) · [recovery-support](EVIDENCE.md#recovery-support) · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [metcovid-injury](EVIDENCE.md#metcovid-injury) · [metcovid-survival](EVIDENCE.md#metcovid-survival) · [step-proteins](EVIDENCE.md#step-proteins) · [step-cells](EVIDENCE.md#step-cells) · [step-stable](EVIDENCE.md#step-stable) · [meningitis-fluid](EVIDENCE.md#meningitis-fluid) · [meningitis-late](EVIDENCE.md#meningitis-late) · [meningitis-malawi](EVIDENCE.md#meningitis-malawi)

<a id="fn.disease-tolerance"></a>
### Preserve health at a given burden of infection

*Function · Atlas draft* · `fn.disease-tolerance`

Limit illness or injury while carrying a comparable burden of infection. The relevant measure of health depends on the organ and time of observation.

**Distinguish** — Lower infection burden and reduced injury at a given burden can coexist. Immune tolerance to an antigen is a separate concept.

Also indexed under · Disease tolerance · Anti-disease immunity

Broader concept · [F12](ATLAS.md#f12)

Questions · [Illness at a given infection burden](ATLAS.md#disease-tolerance)

Evidence · [uganda-temperature](EVIDENCE.md#uganda-temperature)

<a id="fn.memory-breadth"></a>
### Preserve the breadth of prior recognition

*Function · Atlas draft* · `fn.memory-breadth`

Retain detectable recognition of a range of previously encountered antigens across time.

**Distinguish** — The number of recognized test targets is assay-dependent and does not directly count protected diseases.

Broader concept · [F10](ATLAS.md#f10)

Questions · [Breadth of memory after measles](ATLAS.md#post-measles) · [Immune breadth before a malaria season](ATLAS.md#malaria-memory-cohort)

Evidence · [mmr-breadth](EVIDENCE.md#mmr-breadth) · [measles-breadth](EVIDENCE.md#measles-breadth) · [measles-total](EVIDENCE.md#measles-total) · [measles-bcells](EVIDENCE.md#measles-bcells) · [junju-mbc](EVIDENCE.md#junju-mbc) · [junju-serum](EVIDENCE.md#junju-serum) · [junju-mbc-event](EVIDENCE.md#junju-mbc-event) · [junju-ab-event](EVIDENCE.md#junju-ab-event)

<a id="ev.presumptive-tb"></a>
### Presumptive tuberculosis

*Clinical event · First dictionary* · `ev.presumptive-tb`

A person with symptoms or signs that suggest tuberculosis disease, before a diagnosis is made. Not a case.

**Distinguish** — Tuberculosis infection without disease; Tuberculosis disease, clinically diagnosed; Tuberculosis disease, suspected

Also indexed under · TB case; person with presumptive TB (WHO)

Source wording · WHO-TB-SURVEILLANCE-2024: "A person with symptoms or signs suggestive of TB disease." (Table 3.2, page 13) \[C3-O2\]

Prior inventory · [C3-O2](INVENTORY.md#c3-o2)

<a id="state.pcd"></a>
### Primary ciliary dyskinesia

*Immune state · Atlas draft* · `state.pcd`

An inherited disorder of motile cilia. It is included here as a disorder of physical surface defense.

**Distinguish** — Impaired transport on one occasion can also follow acquired airway injury.

Also indexed under · PCD

- Concept · [MONDO:0016575](https://purl.obolibrary.org/obo/MONDO_0016575) · primary ciliary dyskinesia (2026-12-01, checked 2026-12-27)

Clinical settings · [Cystic fibrosis and primary ciliary dyskinesia](SETTINGS.md#airway-clearance)

Questions · [Ciliary transport](ATLAS.md#ciliary-transport)

Evidence · [cilia-function](EVIDENCE.md#cilia-function) · [cilia-exacerbations](EVIDENCE.md#cilia-exacerbations) · [pcd-baseline](EVIDENCE.md#pcd-baseline) · [pcd-state](EVIDENCE.md#pcd-state) · [pcd-ever](EVIDENCE.md#pcd-ever) · [pcd-care](EVIDENCE.md#pcd-care) · [pcd-detections](EVIDENCE.md#pcd-detections)

<a id="event.tonsillitis-history"></a>
### Prior episodes of tonsillitis

*Clinical event · Atlas draft* · `event.tonsillitis-history`

Episodes recorded before evaluation of the tonsils. The history can contribute to a decision to operate.

**Distinguish** — Total episodes before surgery differ from prospectively observed infections per child-year. Clinical histories may have different levels of documentation.

Also indexed under · Recurrent tonsillitis · Recurrent throat infection

Clinical settings · [Recurrent tonsillitis and surgical referral](SETTINGS.md#tonsil-history)

Questions · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence)

Evidence · [tonsil-episodes](EVIDENCE.md#tonsil-episodes) · [tonsil-history-two](EVIDENCE.md#tonsil-history-two)

<a id="is.prior-vzv-infection"></a>
### Prior varicella-zoster virus infection

*Immune state · First dictionary* · `is.prior-vzv-infection`

Having been infected with varicella-zoster virus in the past, so that the virus persists in latent form and virus-specific memory exists. The state from which herpes zoster can arise.

**Distinguish** — Herpes zoster; Reactivation of a latent infection

Clinical settings · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Evidence · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [zoe-clones](EVIDENCE.md#zoe-clones)

Prior inventory · [P04-P9](INVENTORY.md#p04-p9), [P04-C3](INVENTORY.md#p04-c3), [P04-H11](INVENTORY.md#p04-h11)

<a id="ev.ifd-probable"></a>
### Probable invasive fungal disease

*Clinical event · First dictionary* · `ev.ifd-probable`

Invasive fungal disease classed on three elements together: a host factor, a clinical feature and mycologic evidence, without proof from a sterile site.

**Distinguish** — Proven invasive fungal disease; Possible invasive fungal disease; a diagnosis in a patient without a listed host factor

Also indexed under · Probable IFD

Source wording · EORTC-MSG-CONSENSUS: at least 1 host factor, a clinical feature and mycologic evidence; for immunocompromised patients only, except endemic mycoses \[C1-O3\]

Broader concept · [Invasive fungal disease](#ev.invasive-fungal-disease)

Evidence · [park-ifd](EVIDENCE.md#park-ifd) · [wan-fungal](EVIDENCE.md#wan-fungal)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [C1-O3](INVENTORY.md#c1-o3), [C1-O4](INVENTORY.md#c1-o4)

<a id="mol.pct"></a>
### Procalcitonin

*Molecule or complex · Atlas draft* · `mol.pct`

A precursor of calcitonin that can rise in the blood during systemic inflammation.

**Distinguish** — Its behavior depends on the clinical setting and timing. A concentration alone cannot establish recovery or identify an organism.

Also indexed under · PCT

- Example gene · [HGNC:1437](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:1437) · CALCA (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01258 · Encodes the linked example P01258.
- Example protein · [UniProtKB:P01258](https://www.uniprot.org/uniprotkb/P01258/entry) · Calcitonin (Reviewed human record, checked 2026-12-27) · paired with HGNC:1437 · This reviewed entry includes the calcitonin precursor. A procalcitonin test differs from an assay of processed calcitonin.

Evidence · [step-proteins](EVIDENCE.md#step-proteins)

<a id="fn.process"></a>
### Process captured material for presentation

*Function · Atlas draft* · `fn.process`

Generate fragments of a protein that can be displayed by an antigen-presenting molecule.

**Distinguish** — A response to a preformed fragment bypasses some steps required for an intact protein.

Broader concept · [F05](ATLAS.md#f05)

- Broader category · [GO:0019882](https://www.ebi.ac.uk/QuickGO/term/GO:0019882) · antigen processing and presentation (2026-07-26, checked 2026-12-27) · The atlas separates antigen processing from display. The reference process encompasses both.

Questions · [From protein to T-cell recognition](ATLAS.md#protein-processing) · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs) · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

Evidence · [langerhans-recall](EVIDENCE.md#langerhans-recall) · [cmv-format](EVIDENCE.md#cmv-format)

<a id="fn.after-uptake"></a>
### Process material after engulfment

*Function · Atlas draft* · `fn.after-uptake`

Change ingested material through processes in the phagocyte, including oxidative activity.

**Distinguish** — Ingestion, an oxidative readout and the ultimate fate of the material are separate observations.

Broader concept · [F07](ATLAS.md#f07)

- Related process · [GO:0090382](https://www.ebi.ac.uk/QuickGO/term/GO:0090382) · phagosome maturation (2026-07-26, checked 2026-12-27) · Maturation of a phagosome is one step following uptake.

Questions · [Activity after ingestion](ATLAS.md#after-engulfment) · [Patient cells and donor cells](ATLAS.md#cirrhosis-uptake)

<a id="fn.produce-and-deploy-antibodies"></a>
### Produce and deploy antibodies

*Function · First dictionary* · `fn.produce-and-deploy-antibodies`

Generate antibodies, sustain their secretion, and have them bind, neutralize or recruit other effectors where they are needed.

**Distinguish** — Recall a previously encountered antigen; antibody supplied by replacement, which is not the person's own production; binding as against measured function

Broader concept · [F09](ATLAS.md#f09)

- Related process · [GO:0002377](https://www.ebi.ac.uk/QuickGO/term/GO:0002377) · immunoglobulin production (2026-07-26, checked 2026-12-27) · Production is one part of a function that also includes transfer and activity at a particular site.

Questions · [Replacement antibodies](ATLAS.md#replacement) · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Clinical history and later care](ATLAS.md#antibody-histories) · [Antibody responses during therapy](ATLAS.md#treatment-antibodies) · [Two vaccine probes during treatment](ATLAS.md#tralo-vaccines) · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Variation within IgA deficiency](ATLAS.md#selective-iga)

<a id="fn.secrete"></a>
### Produce and sustain antibody secretion

*Function · Atlas draft* · `fn.secrete`

Maintain a supply of antibody through secretion by differentiated cells.

**Distinguish** — A measured serum concentration also depends on distribution, clearance and antibody supplied from outside the body.

Broader concept · [F09](ATLAS.md#f09)

- Related process · [GO:0002377](https://www.ebi.ac.uk/QuickGO/term/GO:0002377) · immunoglobulin production (2026-07-26, checked 2026-12-27) · The atlas asks whether secretion persists after the initial response.

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence) · [Antibody after cellular therapy](ATLAS.md#antibody-after-cart) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion)

Evidence · [marrow-influenza](EVIDENCE.md#marrow-influenza) · [marrow-clones](EVIDENCE.md#marrow-clones) · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [cart-isotypes](EVIDENCE.md#cart-isotypes) · [cart-residual](EVIDENCE.md#cart-residual) · [influenza-secretion](EVIDENCE.md#influenza-secretion) · [marrow-antigen](EVIDENCE.md#marrow-antigen) · [marrow-repeat](EVIDENCE.md#marrow-repeat)

<a id="read.diabetes-progression"></a>
### Progression of glycemic disease

*Host measurement · Atlas draft* · `read.diabetes-progression`

Time to an abnormal glucose assessment or to a diabetes diagnosis under a prespecified study rule.

**Distinguish** — A composite can include people who have yet to develop clinical diabetes. Insulin secretion and glycemic stage describe different aspects of disease.

Evidence · [stage1-progression](EVIDENCE.md#stage1-progression)

<a id="read.arthritis-onset"></a>
### Progression to clinical arthritis

*Host measurement · Atlas draft* · `read.arthritis-onset`

The first time clinical joint findings or a diagnostic assessment meet the study definition.

**Distinguish** — The threshold may differ across reports. A time free of disease can also depend on whether starting treatment counts as an event.

Evidence · [apippra-primary](EVIDENCE.md#apippra-primary) · [apippra-alto](EVIDENCE.md#apippra-alto)

<a id="design.matched-therapy"></a>
### Propensity score matching

*Study distinction · Atlas draft* · `design.matched-therapy`

Comparing people with similar estimated probabilities of receiving a treatment based on measured characteristics.

**Distinguish** — Balance applies only to the measured variables, can be incomplete and may differ in each matched comparison.

Also indexed under · Propensity-matched cohort

Evidence · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf)

<a id="da.proportion-of-tested-people"></a>
### Proportion of tested people positive

*Design or analysis term · First dictionary* · `da.proportion-of-tested-people`

The share of people tested who were positive at the time of testing: a prevalence among those tested, with no follow-up time. It depends on who was tested.

**Distinguish** — Incidence proportion; People with an event per person-time; Incidence (new cases over a period)

Source wording · Xu and Xie 2026 Shengjing cohort: positivity and infection as shares of tested patients; untested patients were excluded \[P02-P8\] \| Clayton 2009 outpatient carriage study: carriage as a share of outpatients sampled \[P02-C1\] \| Allegretti 2026 colonoscopy screening study: detection as a share of people sampled at colonoscopy \[P02-C3\]

Evidence · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [bowel-tested](EVIDENCE.md#bowel-tested)

Prior inventory · [P02-P8](INVENTORY.md#p02-p8), [P02-C1](INVENTORY.md#p02-c1), [P02-C3](INVENTORY.md#p02-c3)

<a id="ev.ifd-proven"></a>
### Proven invasive fungal disease

*Clinical event · First dictionary* · `ev.ifd-proven`

Invasive fungal disease in which the fungus is shown in material from a normally sterile site or in blood, by microscopy, culture or a specified antigen or nucleic acid test. Needs no host factor.

**Distinguish** — Probable invasive fungal disease; a positive galactomannan or Aspergillus PCR test, which is mycologic evidence and does not make a case proven

Also indexed under · Proven IFD

Source wording · EORTC-MSG-CONSENSUS: fungus shown by microscopy or culture from a normally sterile site, blood culture, cryptococcal antigen, or tissue nucleic acid diagnosis \[C1-O3\]

Broader concept · [Invasive fungal disease](#ev.invasive-fungal-disease)

Evidence · [park-ifd](EVIDENCE.md#park-ifd) · [wan-fungal](EVIDENCE.md#wan-fungal)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [C1-O3](INVENTORY.md#c1-o3), [C1-O4](INVENTORY.md#c1-o4)

<a id="fn.costimulate"></a>
### Provide a second signal to a T cell

*Function · Atlas draft* · `fn.costimulate`

Provide signals in addition to antigen recognition that can influence T-cell activation and its consequences.

**Distinguish** — Binding the antigen receptor and providing costimulation are distinct events. A later antibody response integrates many steps.

Broader concept · [F05](ATLAS.md#f05)

- Concept · [GO:0031295](https://www.ebi.ac.uk/QuickGO/term/GO:0031295) · T cell costimulation (2026-07-26, checked 2026-12-27)

Questions · [Costimulation and downstream response](ATLAS.md#costimulation) · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation) · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [abatacept-toxoid](EVIDENCE.md#abatacept-toxoid) · [abatacept-threshold](EVIDENCE.md#abatacept-threshold) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [stage1-progression](EVIDENCE.md#stage1-progression) · [newdiabetes-cpeptide](EVIDENCE.md#newdiabetes-cpeptide) · [newdiabetes-infection](EVIDENCE.md#newdiabetes-infection) · [bela-donor](EVIDENCE.md#bela-donor) · [bela-blasts](EVIDENCE.md#bela-blasts) · [bela-memory](EVIDENCE.md#bela-memory) · [bela-serum](EVIDENCE.md#bela-serum)

<a id="fn.local-antibody"></a>
### Provide antibody at a mucosal surface

*Function · Atlas draft* · `fn.local-antibody`

Maintain antibodies at the interface between the external environment and epithelium. Local production and transfer from blood can both contribute.

**Distinguish** — A concentration measured in secretions cannot by itself specify the source or functional activity of those antibodies.

Broader concept · [F02](ATLAS.md#f02)

- Related process · [GO:0002414](https://www.ebi.ac.uk/QuickGO/term/GO:0002414) · immunoglobulin transcytosis in epithelial cells (2026-07-26, checked 2026-12-27) · Movement through epithelium is one route by which antibodies reach a surface.

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies) · [Antibody in human milk](ATLAS.md#milk-antibodies) · [Variation within IgA deficiency](ATLAS.md#selective-iga)

Evidence · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [cart-saliva](EVIDENCE.md#cart-saliva) · [siga-nasal](EVIDENCE.md#siga-nasal) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [influenza-surface](EVIDENCE.md#influenza-surface) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection)

<a id="fn.supplement"></a>
### Provide antibody from an external source

*Function · Atlas draft* · `fn.supplement`

Supply specific or pooled antibodies to a person independently of their own antibody production.

**Distinguish** — Circulating antibody after administration does not demonstrate formation of memory in the recipient.

Broader concept · [F09](ATLAS.md#f09)

Questions · [Starting and continuing replacement](ATLAS.md#cll-cycles) · [Episodes, people and observation time](ATLAS.md#replacement-endpoints) · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Replacement in myeloma](ATLAS.md#myeloma-replacement) · [T cells and supplied antibodies](ATLAS.md#xla-followup) · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

Evidence · [xla-followup](EVIDENCE.md#xla-followup) · [subclass-igg](EVIDENCE.md#subclass-igg) · [subclass-crossover](EVIDENCE.md#subclass-crossover) · [subclass-severe](EVIDENCE.md#subclass-severe)

<a id="og.pseudomonas-aeruginosa"></a>
### Pseudomonas aeruginosa

*Organism or syndrome · First dictionary* · `og.pseudomonas-aeruginosa`

A Gram-negative environmental bacterium that causes infections mainly in people with lowered defences.

Evidence · [pcd-ever](EVIDENCE.md#pcd-ever) · [pcd-detections](EVIDENCE.md#pcd-detections) · [promise-persistence](EVIDENCE.md#promise-persistence) · [iowa-detection](EVIDENCE.md#iowa-detection)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4)

<a id="read.pasi"></a>
### Psoriasis Area and Severity Index

*Host measurement · Atlas draft* · `read.pasi`

A score combining the area involved and the severity of skin findings. PASI 100 denotes complete improvement from the baseline score.

**Distinguish** — A percentage of participants meeting this criterion is distinct from percentage improvement in a score or in a set of RNA measurements.

Also indexed under · PASI · PASI 100

Evidence · [psoriasis-clear](EVIDENCE.md#psoriasis-clear)

<a id="state.psa"></a>
### Psoriatic arthritis

*Immune state · Atlas draft* · `state.psa`

An inflammatory arthritis associated with psoriasis.

**Distinguish** — The population in an arthritis trial can differ from participants enrolled by severity of skin disease.

Also indexed under · PsA

Questions · [Which definition makes someone a responder?](ATLAS.md#jak-responses)

Evidence · [psa-vaccine](EVIDENCE.md#psa-vaccine)

<a id="read.cmv-qft"></a>
### QuantiFERON-CMV

*Host measurement · Atlas draft* · `read.cmv-qft`

A CMV-specific blood test based on released interferon gamma. The kidney transplant analysis distinguishes reactive, nonreactive and indeterminate results.

**Distinguish** — An antigen response in whole blood and a count of responding cells use different units. Other CMV assays have their own decision criteria.

Also indexed under · QFT-CMV

Broader concept · [CMV-specific interferon release assay](#read.cmv)

Questions · [Cell response and later disease](ATLAS.md#transplant-response) · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)

Evidence · [cmv-reactivity](EVIDENCE.md#cmv-reactivity) · [cmv-disease](EVIDENCE.md#cmv-disease) · [lung-assay-visits](EVIDENCE.md#lung-assay-visits) · [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv) · [lung-five-month](EVIDENCE.md#lung-five-month) · [lung-assay-agreement](EVIDENCE.md#lung-assay-agreement) · [lung-dual-test](EVIDENCE.md#lung-dual-test)

<a id="pt.rabies-vaccine"></a>
### Rabies vaccination as an immune probe

*Perturbation · Atlas draft* · `pt.rabies-vaccine`

A vaccination used here to examine a primary and a secondary response to an antigen.

**Distinguish** — The outcome in these patients was a laboratory measurement. The study did not measure disease incidence after exposure.

Also indexed under · Rabies vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.rabies-vaccine)

Questions · [Memory B cells and antibody maturation](ATLAS.md#cd19-selection)

Evidence · [cd19-recall](EVIDENCE.md#cd19-recall) · [cd19-avidity](EVIDENCE.md#cd19-avidity)

<a id="da.randomized-withdrawal"></a>
### Randomized withdrawal

*Design or analysis term · First dictionary* · `da.randomized-withdrawal`

A trial in which people already taking a treatment are randomized to continue it or to stop. It shows what stopping does, in people who tolerated and stayed on the treatment.

**Distinguish** — a trial that starts the treatment in untreated people

Also indexed under · Withdrawal study · read.withdrawal

Questions · [Control of inflammatory flares](ATLAS.md#fever-control)

Evidence · [caps-activity](EVIDENCE.md#caps-activity) · [caps-suspected](EVIDENCE.md#caps-suspected) · [costop-episodes](EVIDENCE.md#costop-episodes) · [costop-first](EVIDENCE.md#costop-first) · [costop-small](EVIDENCE.md#costop-small)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [C2-O2](INVENTORY.md#c2-o2), [C2-O3](INVENTORY.md#c2-o3), [C2-O4](INVENTORY.md#c2-o4), [C2-O5](INVENTORY.md#c2-o5)

<a id="read.surface"></a>
### Re-epithelialization

*Host measurement · Atlas draft* · `read.surface`

Restoration of a continuous epithelial layer, assessed clinically or by examining tissue.

**Distinguish** — Wound contraction and closure of the surface can precede repair of deeper connective tissue.

Also indexed under · epithelial coverage · epithelialization

Evidence · [wound-cover](EVIDENCE.md#wound-cover) · [wound-age-skin](EVIDENCE.md#wound-age-skin)

<a id="ev.reactivation"></a>
### Reactivation of a latent infection

*Clinical event · First dictionary* · `ev.reactivation`

Return to activity of an organism that had persisted in the body in a latent state after an earlier infection, as distinct from a newly acquired infection. Activity found only by a test, without symptoms, has its own term.

**Distinguish** — Subclinical reactivation (detection only); Reinfection; Recurrence after treatment; a mechanism that was shown

Also indexed under · Reactivation · Reactivation (IDSA)

Source wording · ZOE-HSCT: zoster as disease from latent VZV \[trial reports\] \| Wilson 1992: reactivation defined as herpes zoster and/or subclinical viraemia \[P04-H11\] \| IDSA-2026-IMMUNOMODULATORS: TB disease on therapy "due to reactivation of prior M.tb infection", as opposed to new infection; no criterion stated \[mycobacterial manuscript, page 19; C3-O1\]

Evidence · [skin-series-infection](EVIDENCE.md#skin-series-infection) · [mhc-post-cmv](EVIDENCE.md#mhc-post-cmv) · [cmv-transfer-timing](EVIDENCE.md#cmv-transfer-timing) · [adult-fever](EVIDENCE.md#adult-fever) · [graft-cmv-events](EVIDENCE.md#graft-cmv-events) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation)

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O4](INVENTORY.md#c3-o4), [P04-H11](INVENTORY.md#p04-h11)

<a id="fn.rebuild-lymphocytes"></a>
### Rebuild a lymphocyte population

*Function · Atlas draft* · `fn.rebuild-lymphocytes`

Recover circulating lymphocytes after loss or treatment. New production, expansion, survival and movement all contribute.

**Distinguish** — Recovery in numbers does not specify the diversity or activity of the cells.

Broader concept · [F01](ATLAS.md#f01)

- Related process · [GO:0002260](https://www.ebi.ac.uk/QuickGO/term/GO:0002260) · lymphocyte homeostasis (2026-07-26, checked 2026-12-27) · Rebuilding a population after depletion differs from maintaining steady cell numbers.

Questions · [CD4 recovery and clinical benefit](ATLAS.md#cd4-restoration) · [Recovery by six months](ATLAS.md#cd4-landmark) · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [Recovery after cord blood transplantation](ATLAS.md#cord-blood) · [Two sources of blood-forming cells](ATLAS.md#graft-source) · [Cell origin and recovery in Wiskott–Aldrich syndrome](ATLAS.md#was-donor)

Evidence · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [themba-count](EVIDENCE.md#themba-count) · [artcc-gain](EVIDENCE.md#artcc-gain) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [bmt0201-circles](EVIDENCE.md#bmt0201-circles) · [graft-early-cells](EVIDENCE.md#graft-early-cells)

<a id="fn.recall-antigen"></a>
### Recall a previously encountered antigen

*Function · First dictionary* · `fn.recall-antigen`

Mount an antigen-specific response, through memory lymphocytes, when an antigen met before is met again or reappears from a latent infection.

**Distinguish** — Produce and deploy antibodies; a first response to a new antigen; a response measured at one visit; persistence of a response; clinical protection

Broader concept · [F10](ATLAS.md#f10)

- Concept · [GO:0090716](https://www.ebi.ac.uk/QuickGO/term/GO:0090716) · adaptive immune memory response (2026-07-26, checked 2026-12-27)

Questions · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Recall after transplantation](ATLAS.md#zoster-recall) · [Counting vaccine responders](ATLAS.md#zoster-responders) · [Who counts as a case?](ATLAS.md#zoster-populations) · [Vaccine effect and immune markers](ATLAS.md#zoster-comparisons) · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu) · [When does the booster comparison start?](ATLAS.md#organ-booster) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [A cell count, a first response and recall](ATLAS.md#transplant-probes) · [A treatment name across three transplant studies](ATLAS.md#graft-regimen)

Evidence · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [amc-b](EVIDENCE.md#amc-b) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells)

<a id="fn.recall-t"></a>
### Recall a T-cell response

*Function · Atlas draft* · `fn.recall-t`

Mobilize previously primed T cells on encountering a familiar antigen again.

**Distinguish** — Cells in blood may incompletely represent local tissue populations. Symptoms and infection require clinical assessment.

Broader concept · [F10](ATLAS.md#f10)

- Broader category · [GO:0090716](https://www.ebi.ac.uk/QuickGO/term/GO:0090716) · adaptive immune memory response (2026-07-26, checked 2026-12-27) · The atlas distinguishes recall in different lymphocyte populations.

Questions · [Timing of reactivation](ATLAS.md#zoster-order) · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial) · [Recall in older adults](ATLAS.md#zoster-age) · [Immune recall across older age groups](ATLAS.md#zoster-older) · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

Evidence · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [sps-recall](EVIDENCE.md#sps-recall) · [flu-challenge-memory](EVIDENCE.md#flu-challenge-memory) · [flu-watch-t](EVIDENCE.md#flu-watch-t) · [flu-watch-serology](EVIDENCE.md#flu-watch-serology) · [flu-watch-illness](EVIDENCE.md#flu-watch-illness) · [allo-later-cells](EVIDENCE.md#allo-later-cells)

<a id="fn.recall-b"></a>
### Recall an antibody response

*Function · Atlas draft* · `fn.recall-b`

Generate a subsequent antibody response after prior priming, often measured after repeat vaccination.

**Distinguish** — Recall takes time. Pre-existing activity at the moment of exposure is a separate property.

Broader concept · [F10](ATLAS.md#f10)

- Broader category · [GO:0090716](https://www.ebi.ac.uk/QuickGO/term/GO:0090716) · adaptive immune memory response (2026-07-26, checked 2026-12-27) · The atlas distinguishes recall in different lymphocyte populations.

Questions · [Persistence in blood](ATLAS.md#b-cell-memory) · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv) · [Influenza schedules and illness](ATLAS.md#influenza-comparators) · [Hepatitis B memory across decades](ATLAS.md#hepb-decades) · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall) · [Recall in 22q11.2 deletion syndrome](ATLAS.md#deletion-recall) · [Recall during B-cell recovery](ATLAS.md#recovered-recall) · [Revaccination after transplantation](ATLAS.md#post-transplant-recall) · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory) · [Antibody before and after illness](ATLAS.md#measles-paired)

Evidence · [alaska-35-boost](EVIDENCE.md#alaska-35-boost) · [alaska-41-boost](EVIDENCE.md#alaska-41-boost) · [menc-child](EVIDENCE.md#menc-child) · [menc-adolescent](EVIDENCE.md#menc-adolescent) · [trialnet-recall](EVIDENCE.md#trialnet-recall) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [hct-recall-cells](EVIDENCE.md#hct-recall-cells) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [newdiabetes-influenza](EVIDENCE.md#newdiabetes-influenza) · [newdiabetes-tetanus](EVIDENCE.md#newdiabetes-tetanus) · [kilifi-activity](EVIDENCE.md#kilifi-activity) · [kilifi-recall](EVIDENCE.md#kilifi-recall) · [measles-pairs](EVIDENCE.md#measles-pairs) · [measles-convalescent](EVIDENCE.md#measles-convalescent)

<a id="read.rte"></a>
### Recent thymic emigrant phenotype

*Host measurement · Atlas draft* · `read.rte`

A surface-marker pattern used to estimate the contribution of newly exported T cells to the peripheral pool.

**Distinguish** — A phenotype is an indirect indicator of developmental history. Relative frequency can recover before the absolute number.

Also indexed under · RTE · recent thymic emigrants

Questions · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal)

Evidence · [adult-rte](EVIDENCE.md#adult-rte)

<a id="read.repertoire"></a>
### Receptor repertoire breadth

*Host measurement · Atlas draft* · `read.repertoire`

How many distinct lymphocyte receptor sequences or receptor families are represented in a sample.

**Distinguish** — Sequencing depth, family definitions and cell number affect observed breadth. Breadth alone cannot establish effective recognition.

Also indexed under · TCR diversity · Vβ repertoire

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal) · [Tracking T-cell clones](ATLAS.md#tracking-clones)

Evidence · [scid-diversity](EVIDENCE.md#scid-diversity) · [vz-diversity](EVIDENCE.md#vz-diversity) · [graft-repertoire](EVIDENCE.md#graft-repertoire) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [adult-overlap](EVIDENCE.md#adult-overlap) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [graft-cmv-diversity](EVIDENCE.md#graft-cmv-diversity)

<a id="fn.recognize-cell"></a>
### Recognize an altered cell

*Function · Atlas draft* · `fn.recognize-cell`

Use interacting signals at a cell surface to discriminate among potential targets.

**Distinguish** — Receptor binding and activation are upstream of the fate of the target.

Broader concept · [F08](ATLAS.md#f08)

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery) · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

Evidence · [vitiligo-target](EVIDENCE.md#vitiligo-target) · [transfer-frequency](EVIDENCE.md#transfer-frequency)

<a id="fn.bind"></a>
### Recognize antigen by antibody binding

*Function · Atlas draft* · `fn.bind`

Bind a target through the variable region of an antibody.

**Distinguish** — Amount bound, strength of binding, inhibition of a biological activity and clinical protection are separate measurements.

Broader concept · [F09](ATLAS.md#f09)

- Broader category · [GO:0003823](https://www.ebi.ac.uk/QuickGO/term/GO:0003823) · antigen binding (2026-07-26, checked 2026-12-27) · This molecular function can be carried by molecules other than antibodies.

Questions · [Antibody-assisted clearance](ATLAS.md#opsonic-vaccine) · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [A blood response and an oral test](ATLAS.md#fanconi-antibodies) · [Antibody concentration and function](ATLAS.md#antibody-function) · [Antibody responses during therapy](ATLAS.md#treatment-antibodies) · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing) · [Which definition makes someone a responder?](ATLAS.md#jak-responses) · [Antibody measurements in Good syndrome](ATLAS.md#thymic-antibody) · [The order of vaccination, testing and illness](ATLAS.md#thymic-booster) · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response) · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes) · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting) · [Detection and injury in the graft](ATLAS.md#bk-organ) · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup) · [Weekly screening in dialysis](ATLAS.md#dialysis-surveillance) · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

Evidence · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [subclass-late](EVIDENCE.md#subclass-late) · [subclass-early](EVIDENCE.md#subclass-early) · [subclass-clinical](EVIDENCE.md#subclass-clinical) · [dialysis-passive](EVIDENCE.md#dialysis-passive) · [renal-care-binding](EVIDENCE.md#renal-care-binding) · [renal-care-later](EVIDENCE.md#renal-care-later) · [dci-binding](EVIDENCE.md#dci-binding) · [imperial-response](EVIDENCE.md#imperial-response) · [imperial-repeats](EVIDENCE.md#imperial-repeats) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-courses](EVIDENCE.md#tac-courses) · [tac-cmv](EVIDENCE.md#tac-cmv) · [tac-use](EVIDENCE.md#tac-use) · [tac-mortality](EVIDENCE.md#tac-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths) · [recovac-positive](EVIDENCE.md#recovac-positive) · [recovac-new](EVIDENCE.md#recovac-new) · [amc-primary](EVIDENCE.md#amc-primary) · [transform-dsa](EVIDENCE.md#transform-dsa) · [transform-new](EVIDENCE.md#transform-new) · [transform-on](EVIDENCE.md#transform-on) · [transform-stop](EVIDENCE.md#transform-stop) · [transform-all](EVIDENCE.md#transform-all) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [transform-fungal](EVIDENCE.md#transform-fungal) · [transform-viral](EVIDENCE.md#transform-viral) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-biopsy](EVIDENCE.md#transform-biopsy) · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome) · [transform-bk-any](EVIDENCE.md#transform-bk-any) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs) · [visara-ppv](EVIDENCE.md#visara-ppv) · [visara-tt](EVIDENCE.md#visara-tt) · [visara-sinus](EVIDENCE.md#visara-sinus) · [psa-vaccine](EVIDENCE.md#psa-vaccine) · [balance-pcv](EVIDENCE.md#balance-pcv) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-tt](EVIDENCE.md#beyond-tt) · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv)

<a id="pt.recombinant-zoster-vaccine"></a>
### Recombinant zoster vaccine (adjuvanted gE subunit)

*Perturbation · First dictionary* · `pt.recombinant-zoster-vaccine`

A non-live vaccine containing glycoprotein E of varicella-zoster virus with an adjuvant, given to raise immunity to the virus.

**Distinguish** — Inactivated varicella-zoster virus vaccine; Live attenuated zoster vaccine

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.recombinant-zoster-vaccine)

Clinical settings · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination) · [Zoster prevention in later adulthood](SETTINGS.md#zoster-age)

Questions · [Immune recall across older age groups](ATLAS.md#zoster-older)

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [P04-P1](EVIDENCE.md#p04-p1) · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-review](EVIDENCE.md#zoe-review) · [zoe-neuralgia](EVIDENCE.md#zoe-neuralgia) · [zoe-admissions](EVIDENCE.md#zoe-admissions) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-serious](EVIDENCE.md#zoe-serious) · [zoe-donor](EVIDENCE.md#zoe-donor) · [transplant-early](EVIDENCE.md#transplant-early) · [transplant-early-igg](EVIDENCE.md#transplant-early-igg) · [zoe-older-antibody](EVIDENCE.md#zoe-older-antibody) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells) · [zoe-fifty](EVIDENCE.md#zoe-fifty) · [zoe-seventy](EVIDENCE.md#zoe-seventy) · [zoe-clones](EVIDENCE.md#zoe-clones)

Prior inventory · [P04-P1](INVENTORY.md#p04-p1), [P04-P2](INVENTORY.md#p04-p2), [P04-P3](INVENTORY.md#p04-p3), [P04-P4](INVENTORY.md#p04-p4), [P04-P6](INVENTORY.md#p04-p6), [P04-P7](INVENTORY.md#p04-p7), [P04-P8](INVENTORY.md#p04-p8), [P04-P11](INVENTORY.md#p04-p11), [P04-C1](INVENTORY.md#p04-c1), [P04-C2](INVENTORY.md#p04-c2), [P04-C3](INVENTORY.md#p04-c3), [P04-H1](INVENTORY.md#p04-h1), [P04-H2](INVENTORY.md#p04-h2), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4), [P04-H9](INVENTORY.md#p04-h9), [P04-H10](INVENTORY.md#p04-h10)

<a id="ev.infection-code"></a>
### Recorded infection diagnosis

*Clinical event · Atlas draft* · `ev.infection-code`

An event found through diagnosis codes in clinical records. Ascertainment depends on the care setting, coding practices and study case list.

**Distinguish** — The code alone does not establish organism confirmation or the true date of onset.

Also indexed under · coded infection · hospital infection diagnosis

Evidence · [celiac-register](EVIDENCE.md#celiac-register) · [celiac-healing](EVIDENCE.md#celiac-healing)

<a id="read.barrier-return"></a>
### Recovery of epidermal barrier function

*Host measurement · Atlas draft* · `read.barrier-return`

Change in water loss or related skin measures during recovery from a defined barrier disturbance.

**Distinguish** — The early loss of integrity and the rate of recovery are separate readouts. The result depends on which reference value was used.

Also indexed under · Epidermal barrier recovery

Evidence · [flg-return](EVIDENCE.md#flg-return)

<a id="ev.recrudescence"></a>
### Recrudescence

*Clinical event · First dictionary* · `ev.recrudescence`

Reappearance of malaria parasitaemia after treatment, with the same parasite genotype as the original infection, because treatment did not clear the parasites.

**Distinguish** — Reinfection; Reactivation of a latent infection

Also indexed under · Recurrence; recrudescence; reinfection (WHO)

Source wording · WHO malaria terminology: requires the same genotype as the original infection \[page 20\]

Broader concept · [Recurrence after treatment](#ev.recurrence)

<a id="fn.respond-chemokine"></a>
### Recruit cells in response to a local signal

*Function · Atlas draft* · `fn.respond-chemokine`

Alter the number or position of nearby cells following release of a signaling molecule.

**Distinguish** — Tissue counts reflect the balance of entry, survival, multiplication and departure. Direct attraction requires additional evidence.

Broader concept · [F04](ATLAS.md#f04)

- Example · [GO:0030595](https://www.ebi.ac.uk/QuickGO/term/GO:0030595) · leukocyte chemotaxis (2026-07-26, checked 2026-12-27) · Directed movement is one component of local recruitment.

Questions · [Local signals and cell arrival](ATLAS.md#local-signals)

Evidence · [skin-eotaxin](EVIDENCE.md#skin-eotaxin) · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) · [skin-ccl5](EVIDENCE.md#skin-ccl5)

<a id="fn.recruit-cells-into-tissue"></a>
### Recruit cells into tissue

*Function · First dictionary* · `fn.recruit-cells-into-tissue`

Bring leukocytes from blood into a tissue site in response to local signals.

**Distinguish** — Resolve inflammation; Retain and organize cells at a site; Maintain the supply of circulating neutrophils

Broader concept · [F04](ATLAS.md#f04)

- Broader category · [GO:0050900](https://www.ebi.ac.uk/QuickGO/term/GO:0050900) · leukocyte migration (2026-07-26, checked 2026-12-27) · The direction and destination of movement matter in the atlas.

Questions · [Recruitment into tissue](ATLAS.md#cell-recruitment) · [Movement, blood counts and a changing history](ATLAS.md#adhesion-history) · [Adhesion markers after treatment](ATLAS.md#adhesion-restoration) · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

Evidence · [skin-neutrophils](EVIDENCE.md#skin-neutrophils) · [skin-monocytes](EVIDENCE.md#skin-monocytes) · [lad2-skin](EVIDENCE.md#lad2-skin) · [skin-composition](EVIDENCE.md#skin-composition) · [adhesion-directed](EVIDENCE.md#adhesion-directed)

<a id="fn.antibody-cell"></a>
### Recruit cells through bound antibody

*Function · Atlas draft* · `fn.antibody-cell`

Engage an effector cell through antibodies already bound to a target.

**Distinguish** — Antibody binding, effector activation and actual target loss can differ.

Also indexed under · antibody-dependent cellular cytotoxicity · ADCC

Broader concept · [F08](ATLAS.md#f08)

- Example · [GO:0001788](https://www.ebi.ac.uk/QuickGO/term/GO:0001788) · antibody-dependent cellular cytotoxicity (2026-07-26, checked 2026-12-27) · Cytotoxicity is one possible result of effector recruitment.

Questions · [Antibodies and effector cells](ATLAS.md#antibody-effector)

Evidence · [adcc-older](EVIDENCE.md#adcc-older) · [adcc-age](EVIDENCE.md#adcc-age) · [adcc-household-test](EVIDENCE.md#adcc-household-test)

<a id="ev.recurrence"></a>
### Recurrence after treatment

*Clinical event · First dictionary* · `ev.recurrence`

Reappearance of an infection or disease in a person after an earlier episode was treated, with no claim about whether the same organism persisted or a new one was acquired.

**Distinguish** — Reactivation of a latent infection; a repeat episode that was not classified

Also indexed under · Recurrence; recrudescence; reinfection (WHO) · Recurrent case; new episode (WHO)

Source wording · WHO malaria terminology: "Reappearance of asexual parasitaemia after treatment due to recrudescence, relapse (in P. vivax and P. ovale infections only) or a new infection" \[page 20\] \| WHO-TB-SURVEILLANCE-2024: recurrent case: previously treated, declared cured or treatment completed, and now diagnosed with a new episode (Table 3.6, page 14) \[C3-O2\]

Questions · [A treatment name across three transplant studies](ATLAS.md#graft-regimen)

Evidence · [checkpoint-recurrence](EVIDENCE.md#checkpoint-recurrence) · [step-relapse](EVIDENCE.md#step-relapse) · [zinc-recurrence](EVIDENCE.md#zinc-recurrence) · [srl-recurrence](EVIDENCE.md#srl-recurrence)

Prior inventory · [C3-O2](INVENTORY.md#c3-o2), [P02-P5](INVENTORY.md#p02-p5), [P02-P8](INVENTORY.md#p02-p8)

<a id="cell.red"></a>
### Red blood cell

*Cell or cell state · Atlas draft* · `cell.red`

A circulating cell that transports oxygen and is subject to turnover and filtration by organs including the spleen.

**Distinguish** — A count is affected by production, destruction, redistribution and transfusion.

Also indexed under · erythrocyte · RBC

- Concept · [CL:0000232](https://purl.obolibrary.org/obo/CL_0000232) · erythrocyte (2026-12-22, checked 2026-12-27)

Questions · [Splenic filtration](ATLAS.md#splenic-filter)

Evidence · [spleen-filter](EVIDENCE.md#spleen-filter) · [pnh-stable](EVIDENCE.md#pnh-stable) · [pnh-damage](EVIDENCE.md#pnh-damage) · [iron-markers](EVIDENCE.md#iron-markers) · [iron-hgb](EVIDENCE.md#iron-hgb) · [pdmc-hgb](EVIDENCE.md#pdmc-hgb)

<a id="read.inclusions"></a>
### Red cell inclusions and pits

*Host measurement · Atlas draft* · `read.inclusions`

Features of circulating erythrocytes used as indirect markers of splenic filtration. One example is a nuclear remnant called a Howell–Jolly body.

**Distinguish** — The counts are affected by the population of circulating cells and are indirect measures of organ function.

Also indexed under · Howell-Jolly bodies · pitted red cells

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen) · [Prevention at different ages](ATLAS.md#spleen-prevention)

Evidence · [baby-filtration](EVIDENCE.md#baby-filtration)

<a id="fn.regain"></a>
### Regain everyday function

*Function · Atlas draft* · `fn.regain`

Recover activities, mobility, participation and independence after illness.

**Distinguish** — Survival, test performance and patient-reported recovery use different denominators and answer distinct questions.

Broader concept · [F12](ATLAS.md#f12)

Questions · [Who returns for follow-up?](ATLAS.md#post-illness-selection) · [Recovery years after transplantation](ATLAS.md#graft-survivors) · [Lung function after tuberculosis](ATLAS.md#lung-after-tb) · [Life after hospital discharge](ATLAS.md#covid-rehabilitation) · [Early stability and later illness](ATLAS.md#pneumonia-course) · [Independence after sepsis](ATLAS.md#sepsis-recovery) · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare) · [Mucosal health and childhood growth](ATLAS.md#enteric-growth) · [Growth without recorded diarrhea](ATLAS.md#enteric-course)

Evidence · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [uganda-walk](EVIDENCE.md#uganda-walk) · [uganda-symptoms](EVIDENCE.md#uganda-symptoms) · [regain-three](EVIDENCE.md#regain-three) · [regain-later](EVIDENCE.md#regain-later) · [phosp-recovery](EVIDENCE.md#phosp-recovery) · [phosp-proteins](EVIDENCE.md#phosp-proteins) · [phosp-steroids](EVIDENCE.md#phosp-steroids) · [step-relapse](EVIDENCE.md#step-relapse) · [step-later](EVIDENCE.md#step-later) · [step-mortality](EVIDENCE.md#step-mortality) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [sepsis-physical](EVIDENCE.md#sepsis-physical) · [sepsis-reported](EVIDENCE.md#sepsis-reported) · [sepsis-cognitive](EVIDENCE.md#sepsis-cognitive) · [sepsis-adl](EVIDENCE.md#sepsis-adl) · [sepsis-states](EVIDENCE.md#sepsis-states) · [sepsis-symptoms](EVIDENCE.md#sepsis-symptoms) · [smooth-primary](EVIDENCE.md#smooth-primary) · [smooth-late](EVIDENCE.md#smooth-late) · [wash-growth](EVIDENCE.md#wash-growth) · [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [bmt0201-wellbeing](EVIDENCE.md#bmt0201-wellbeing) · [bmt0201-work](EVIDENCE.md#bmt0201-work)

<a id="fn.restore-organ"></a>
### Regain organ function

*Function · Atlas draft* · `fn.restore-organ`

Return toward a prior capacity for a defined organ function after illness, such as airflow or filtration.

**Distinguish** — A value in the population reference range need not be a return to that person’s prior function.

Broader concept · [F12](ATLAS.md#f12)

Questions · [Recovery after illness](ATLAS.md#clinical-recovery) · [Lung function after tuberculosis](ATLAS.md#lung-after-tb) · [Inflammation, survival and lung function](ATLAS.md#acute-survival) · [Hearing after meningitis](ATLAS.md#meningitis-hearing)

Evidence · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [blantyre-imaging](EVIDENCE.md#blantyre-imaging) · [blantyre-average](EVIDENCE.md#blantyre-average) · [blantyre-individual](EVIDENCE.md#blantyre-individual) · [graft-mild](EVIDENCE.md#graft-mild) · [graft-acute](EVIDENCE.md#graft-acute) · [graft-course](EVIDENCE.md#graft-course) · [metcovid-volume](EVIDENCE.md#metcovid-volume) · [meningitis-audio](EVIDENCE.md#meningitis-audio) · [meningitis-survivors](EVIDENCE.md#meningitis-survivors)

<a id="v2.detection"></a>
### Registry-recorded influenza episode

*Study distinction · Second dictionary* · `v2.detection`

A laboratory-confirmed episode known to surveillance under the study definition.

**Distinguish** — Unique people, infections that went undetected or admissions.

Evidence · [P06-P1](EVIDENCE.md#p06-p1)

Prior inventory · [P06-P1](INVENTORY.md#p06-p1)

<a id="design.regression-mean"></a>
### Regression to the mean

*Design or analysis term · Atlas draft* · `design.regression-mean`

When a noisy measurement or a temporarily high event count prompts inclusion, a repeat measurement will often be less extreme.

**Distinguish** — A decline after treatment starts can include this effect. Without a suitable comparison, the contribution of treatment is uncertain.

Also indexed under · Regression toward the mean

Questions · [Starting and continuing replacement](ATLAS.md#cll-cycles)

Evidence · [cll-before-after](EVIDENCE.md#cll-before-after)

<a id="fn.hydrate"></a>
### Regulate hydration of airway mucus

*Function · Atlas draft* · `fn.hydrate`

Maintain fluid and ion movement that permits mucus transport over the airway surface.

**Distinguish** — A measure of ion transport at another body site is an indirect indicator of events in the airway.

Broader concept · [F02](ATLAS.md#f02)

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [cftr-sweat](EVIDENCE.md#cftr-sweat) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-flares](EVIDENCE.md#cftr-flares) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [cftr-correlation](EVIDENCE.md#cftr-correlation)

<a id="fn.regulate-intestinal-inflammation"></a>
### Regulate intestinal inflammation

*Function · First dictionary* · `fn.regulate-intestinal-inflammation`

Limit immune activation in the wall of the intestine while keeping enough local defence to contain the organisms in the gut lumen.

**Distinguish** — Maintain the intestinal barrier; Resolve inflammation; control of intestinal infection; immune tolerance to an antigen

Broader concept · [F11](ATLAS.md#f11)

- Related process · [GO:0050728](https://www.ebi.ac.uk/QuickGO/term/GO:0050728) · negative regulation of inflammatory response (2026-07-26, checked 2026-12-27) · The atlas restricts this question to the bowel and the response at that site.

Questions · [Intestinal inflammation](ATLAS.md#gut-regulation) · [Definitions of remission](ATLAS.md#bowel-remission) · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy) · [What counts as mucosal healing?](ATLAS.md#crohn-monitoring) · [Carriage and symptomatic illness](ATLAS.md#bowel-detection) · [Hospital records and infection](ATLAS.md#bowel-hospital) · [When the observation period begins](ATLAS.md#inflammation-intervals)

Evidence · [swibreg-crp](EVIDENCE.md#swibreg-crp) · [swibreg-first](EVIDENCE.md#swibreg-first) · [swibreg-late](EVIDENCE.md#swibreg-late)

<a id="cell.treg"></a>
### Regulatory T cell

*Cell or cell state · Atlas draft* · `cell.treg`

A T-cell population that can restrain immune responses and help maintain self-tolerance. Many studies identify subsets through FOXP3 and additional features.

**Distinguish** — An immunophenotype is a proxy for cell identity. Frequency, lineage stability and suppressive activity require different measurements.

Also indexed under · Treg · regulatory T lymphocyte

- Concept · [CL:0000815](https://purl.obolibrary.org/obo/CL_0000815) · regulatory T cell (2026-12-22, checked 2026-12-27)

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function) · [Regulation during critical illness](ATLAS.md#regulation-in-icu) · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [ipex-suppression](EVIDENCE.md#ipex-suppression) · [ipex-like-marker](EVIDENCE.md#ipex-like-marker) · [ipex-treatment](EVIDENCE.md#ipex-treatment) · [ipex-enteropathy](EVIDENCE.md#ipex-enteropathy) · [ipex-infections](EVIDENCE.md#ipex-infections) · [ipex-transplant](EVIDENCE.md#ipex-transplant) · [aire-regulators](EVIDENCE.md#aire-regulators) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [il2-marker](EVIDENCE.md#il2-marker) · [il2-functional](EVIDENCE.md#il2-functional) · [epidermal-division](EVIDENCE.md#epidermal-division) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [icu-regulatory-first](EVIDENCE.md#icu-regulatory-first) · [icu-regulatory-first-cases](EVIDENCE.md#icu-regulatory-first-cases) · [infect-outcomes](EVIDENCE.md#infect-outcomes) · [infect-treg](EVIDENCE.md#infect-treg) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later)

<a id="read.regulatory-share"></a>
### Regulatory T-cell fraction

*Host measurement · Atlas draft* · `read.regulatory-share`

The percentage of a specified parent population with the features used to classify regulatory T cells in that study.

**Distinguish** — A larger share among CD4 cells may reflect loss of other CD4 cells. It cannot establish how much suppression each cell exerts.

Also indexed under · Regulatory T-cell percentage · Treg fraction

Questions · [Regulation during critical illness](ATLAS.md#regulation-in-icu)

Evidence · [icu-regulatory-first](EVIDENCE.md#icu-regulatory-first) · [icu-regulatory-first-cases](EVIDENCE.md#icu-regulatory-first-cases) · [infect-treg](EVIDENCE.md#infect-treg) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later)

<a id="pt.rehab"></a>
### Rehabilitation after illness

*Perturbation · Atlas draft* · `pt.rehab`

A structured intervention intended to improve physical function, symptoms or participation during recovery.

**Distinguish** — The intervention may have several components. Changes in walking or well-being do not isolate an immune mechanism.

Also indexed under · pulmonary rehabilitation · physical rehabilitation

Study comparisons · [Supportive care, activity and environment](INTERVENTIONS.md#tx-pt.rehab)

Questions · [Life after hospital discharge](ATLAS.md#covid-rehabilitation) · [Independence after sepsis](ATLAS.md#sepsis-recovery)

Evidence · [uganda-walk](EVIDENCE.md#uganda-walk) · [uganda-symptoms](EVIDENCE.md#uganda-symptoms) · [regain-three](EVIDENCE.md#regain-three) · [regain-later](EVIDENCE.md#regain-later) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [sepsis-physical](EVIDENCE.md#sepsis-physical) · [sepsis-reported](EVIDENCE.md#sepsis-reported)

<a id="ev.reinfection"></a>
### Reinfection

*Clinical event · First dictionary* · `ev.reinfection`

A new infection acquired after an earlier one was treated, distinguished from recrudescence by a different parasite genotype.

**Distinguish** — Recrudescence; Reactivation of a latent infection

Also indexed under · Recurrence; recrudescence; reinfection (WHO)

Source wording · WHO malaria terminology: told from recrudescence by genotype \[page 20\]

Broader concept · [Recurrence after treatment](#ev.recurrence)

<a id="design.relative-ve"></a>
### Relative vaccine efficacy

*Design or analysis term · Atlas draft* · `design.relative-ve`

An estimate of the proportional reduction in the study endpoint for one vaccine relative to another. Studies can compare risks, rates or hazards.

**Distinguish** — The reference may already protect against illness. A result near zero says little about efficacy compared with no vaccine.

Also indexed under · rVE

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response)

Evidence · [mf-cases](EVIDENCE.md#mf-cases) · [mf-relative](EVIDENCE.md#mf-relative)

<a id="fn.release-marrow"></a>
### Release cells from marrow

*Function · Atlas draft* · `fn.release-marrow`

Move mature cells from the marrow into the circulation. Retention and release can change without producing new cells.

**Distinguish** — A single blood count cannot identify the rate of production or release.

Broader concept · [F01](ATLAS.md#f01)

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

<a id="fn.release-granule"></a>
### Release cytotoxic granules

*Function · Atlas draft* · `fn.release-granule`

Deliver material from intracellular granules at a cell contact.

**Distinguish** — A marker of granule release does not establish the contents of those granules or the survival of the other cell.

Also indexed under · degranulate

Broader concept · [F08](ATLAS.md#f08)

- Broader category · [GO:0043299](https://www.ebi.ac.uk/QuickGO/term/GO:0043299) · leukocyte degranulation (2026-07-26, checked 2026-12-27) · The atlas specifies granule delivery by cytotoxic lymphocytes.

Questions · [Delivery and target loss](ATLAS.md#granule-release) · [From enzyme activity to later illness](ATLAS.md#cellular-readouts)

Evidence · [hlh-release](EVIDENCE.md#hlh-release) · [hlh-assays](EVIDENCE.md#hlh-assays) · [granzyme-change](EVIDENCE.md#granzyme-change)

<a id="fn.release-mediators"></a>
### Release mediators

*Function · First dictionary* · `fn.release-mediators`

Secrete cytokines and other soluble signals through which immune cells communicate with one another and with tissue.

**Distinguish** — Respond to a type I interferon signal; recognition of a microbial signal (sensing), the upstream step; mediator RNA as against secreted protein

Broader concept · [F04](ATLAS.md#f04)

- Related process · [GO:0001816](https://www.ebi.ac.uk/QuickGO/term/GO:0001816) · cytokine production (2026-07-26, checked 2026-12-27) · Cytokine production can include synthesis without secretion. Other soluble signals are also in scope.

Questions · [Early inflammatory signals](ATLAS.md#early-signals) · [Local and circulating responses](ATLAS.md#airway-timing) · [Variation across people](ATLAS.md#response-spread) · [Blood signals around surgery](ATLAS.md#signals-surgery) · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [flu27-later](EVIDENCE.md#flu27-later) · [skin-late-proteins](EVIDENCE.md#skin-late-proteins) · [mott-output](EVIDENCE.md#mott-output) · [mott-serum](EVIDENCE.md#mott-serum) · [cardiac-reversing](EVIDENCE.md#cardiac-reversing) · [periop-paired](EVIDENCE.md#periop-paired)

<a id="read.ra-remission"></a>
### Remission by an arthritis activity index

*Host measurement · Atlas draft* · `read.ra-remission`

A classification below a study-defined disease activity threshold. Indices differ in the joints examined and the weight given to blood inflammatory markers.

**Distinguish** — The Clinical Disease Activity Index uses clinical assessments. The erythrocyte sedimentation rate can influence DAS28, and C-reactive protein contributes to the Simplified Disease Activity Index.

Also indexed under · DAS28 · CDAI · SDAI · Rheumatoid arthritis remission

Questions · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [arthritis-indices](EVIDENCE.md#arthritis-indices)

<a id="fn.kill-cell"></a>
### Remove a cellular target

*Function · Atlas draft* · `fn.kill-cell`

Cause loss of a target cell through a cellular immune response.

**Distinguish** — Measured target damage, loss of detectable disease and recovery of intact tissue are different endpoints.

Also indexed under · cellular cytotoxicity

Broader concept · [F08](ATLAS.md#f08)

- Related process · [GO:0001909](https://www.ebi.ac.uk/QuickGO/term/GO:0001909) · leukocyte mediated cytotoxicity (2026-07-26, checked 2026-12-27) · Cytotoxic activity is one step. The atlas asks whether an identified target was removed.

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets) · [Early remission and later follow-up](ATLAS.md#target-remission)

Evidence · [vitiligo-target](EVIDENCE.md#vitiligo-target) · [eliana-response](EVIDENCE.md#eliana-response)

<a id="fn.efferocytosis"></a>
### Remove dying cells

*Function · Atlas draft* · `fn.efferocytosis`

Recognize and take up cells undergoing programmed death and dispose of their contents.

**Distinguish** — Disappearance from a sample can occur without demonstrating local ingestion or the final disposition of cargo.

Also indexed under · efferocytosis

Broader concept · [F07](ATLAS.md#f07)

- Concept · [GO:0043277](https://www.ebi.ac.uk/QuickGO/term/GO:0043277) · apoptotic cell clearance (2026-07-26, checked 2026-12-27)

Questions · [Removal of dying cells](ATLAS.md#clearing-debris) · [Coating and engulfment](ATLAS.md#coat-and-ingest) · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

Evidence · [dying-coat](EVIDENCE.md#dying-coat) · [dying-uptake](EVIDENCE.md#dying-uptake) · [complement-uptake](EVIDENCE.md#complement-uptake) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake)

<a id="fn.renew-cells"></a>
### Renew a circulating cell population

*Function · Atlas draft* · `fn.renew-cells`

Replace cells leaving a circulating pool with cells entering from production or other compartments.

**Distinguish** — A cell’s total lifespan, the time it spends in blood and the turnover time of a labeled population differ.

Broader concept · [F01](ATLAS.md#f01)

- Related process · [GO:0001776](https://www.ebi.ac.uk/QuickGO/term/GO:0001776) · leukocyte homeostasis (2026-07-26, checked 2026-12-27) · A new population can replace an old one while the overall count remains steady.

Questions · [Cell turnover](ATLAS.md#cell-turnover)

Evidence · [turnover-mean](EVIDENCE.md#turnover-mean) · [turnover-half](EVIDENCE.md#turnover-half) · [monocyte-return](EVIDENCE.md#monocyte-return)

<a id="event.repeat-rsv"></a>
### Repeat RSV infection

*Clinical event · Atlas draft* · `event.repeat-rsv`

A subsequent episode classified as a separate infection under a cohort’s testing or serological rule.

**Distinguish** — A later positive specimen alone cannot establish a distinct episode. Clinical severity uses a separate definition.

Also indexed under · RSV reinfection

Questions · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

Evidence · [kilifi-recall](EVIDENCE.md#kilifi-recall) · [kilifi-repeat](EVIDENCE.md#kilifi-repeat) · [kilifi-severe](EVIDENCE.md#kilifi-severe)

<a id="fn.replace-loss"></a>
### Replace tissue or blood lost during illness

*Function · Atlas draft* · `fn.replace-loss`

Restore cell mass and physiological reserves after injury, bleeding or destruction of blood cells.

**Distinguish** — A higher concentration can reflect redistribution, transfusion or fluid changes as well as new cell formation.

Broader concept · [F12](ATLAS.md#f12)

- Related process · [GO:0042060](https://www.ebi.ac.uk/QuickGO/term/GO:0042060) · wound healing (2026-07-26, checked 2026-12-27) · The local function also includes replacing blood cells lost during illness.

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

Evidence · [iron-markers](EVIDENCE.md#iron-markers) · [iron-hgb](EVIDENCE.md#iron-hgb) · [pdmc-hgb](EVIDENCE.md#pdmc-hgb) · [pdmc-status](EVIDENCE.md#pdmc-status) · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [pdmc-malawi](EVIDENCE.md#pdmc-malawi)

<a id="read.pain"></a>
### Reported pain intensity

*Host measurement · Atlas draft* · `read.pain`

Patient report of the intensity of pain on a specified scale and over a specified time.

**Distinguish** — Joint counts describe an examiner’s findings. An average pain change can differ from the number of people with a meaningful improvement.

Also indexed under · Pain visual analogue scale · Pain VAS

Questions · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [ambition-pain](EVIDENCE.md#ambition-pain)

<a id="event.respiratory-symptoms"></a>
### Reported respiratory symptoms

*Clinical event · Atlas draft* · `event.respiratory-symptoms`

A person reports respiratory symptoms during an interview or monitoring period. The study determines which complaints are counted.

**Distinguish** — A symptom report does not identify the cause. Only a subset of people may present for a clinical test.

Also indexed under · Respiratory complaints

Evidence · [clinic-symptoms](EVIDENCE.md#clinic-symptoms) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness)

<a id="da.resolution-phase-label"></a>
### Resolution (resolving) phase label

*Design or analysis term · First dictionary* · `da.resolution-phase-label`

A study's name for its later sampling time after a challenge, taken to represent the decline of inflammation. The hour chosen and the evidence offered for resolution differ between studies.

**Distinguish** — a blister that has healed or disappeared; falling inflammatory markers in blood; clinical recovery; Onset (proinflammatory) phase label

Also indexed under · Resolution; resolving phase

Source wording · JENNER2014-UCL-CANTHARIDIN-BLISTER: the blister aspirated at 72 hours, with fewer PMN than at 24 hours \[H3-O2\] \| EVANS2013-IMPERIAL-CANTHARIDIN-BLISTER: 40 hours, with CD163 on macrophages \[H3-O3\] \| MORRIS2010-UCL-CANTHARIDIN-BLISTER: "early" or "delayed", criteria not in the abstract \[H3-O1\]

Evidence · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H3-O1](INVENTORY.md#h3-o1), [H3-O2](INVENTORY.md#h3-o2), [H3-O3](INVENTORY.md#h3-o3), [H3-O4](INVENTORY.md#h3-o4)

<a id="fn.resolve-inflammation"></a>
### Resolve inflammation

*Function · First dictionary* · `fn.resolve-inflammation`

End an inflammatory response and return the tissue towards its resting state, including the removal of recruited neutrophils.

**Distinguish** — Recruit cells into tissue; Regulate intestinal inflammation; falling inflammatory markers in blood; clinical recovery

Broader concept · [F12](ATLAS.md#f12)

- Related process · [GO:0050728](https://www.ebi.ac.uk/QuickGO/term/GO:0050728) · negative regulation of inflammatory response (2026-07-26, checked 2026-12-27) · Lower inflammatory activity is one component of resolution.

Questions · [Resolving sterile inflammation](ATLAS.md#skin-resolution) · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [skin-time-course](EVIDENCE.md#skin-time-course) · [skin-volume](EVIDENCE.md#skin-volume) · [skin-age-clearance](EVIDENCE.md#skin-age-clearance) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake) · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-difference](EVIDENCE.md#skin-difference)

<a id="event.exacerbation"></a>
### Respiratory exacerbation

*Clinical event · Atlas draft* · `event.exacerbation`

A worsening of respiratory symptoms meeting a particular study definition. Some definitions require a change in care.

**Distinguish** — A symptomatic flare may have no identified organism. An antibiotic-treated episode is a selected subset.

Also indexed under · Pulmonary exacerbation · Respiratory flare · Airway exacerbation · Acute respiratory exacerbation

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Ciliary transport](ATLAS.md#ciliary-transport)

Evidence · [airway-flare](EVIDENCE.md#airway-flare) · [cvid-diary](EVIDENCE.md#cvid-diary) · [cilia-exacerbations](EVIDENCE.md#cilia-exacerbations) · [cftr-flares](EVIDENCE.md#cftr-flares) · [prose-flares](EVIDENCE.md#prose-flares) · [copd-exacerbation](EVIDENCE.md#copd-exacerbation) · [pcd-care](EVIDENCE.md#pcd-care) · [pcd-detections](EVIDENCE.md#pcd-detections)

<a id="ev.respiratory-illness"></a>
### Respiratory infection reported in clinical follow-up

*Clinical event · Atlas draft* · `ev.respiratory-illness`

An illness attributed to infection of the respiratory tract. The case definition may involve symptoms, a diagnosis or need for care.

**Distinguish** — A positive respiratory test, an exacerbation and an episode prompting care have distinct definitions.

Also indexed under · respiratory tract infection · sinopulmonary infection

Evidence · [lad-india-chest](EVIDENCE.md#lad-india-chest) · [informs-respiratory](EVIDENCE.md#informs-respiratory) · [cd40-history](EVIDENCE.md#cd40-history) · [capita-pneumonia](EVIDENCE.md#capita-pneumonia) · [capita-all](EVIDENCE.md#capita-all) · [cgd-sites](EVIDENCE.md#cgd-sites) · [vitiligo-nose](EVIDENCE.md#vitiligo-nose) · [pertussis-clinical](EVIDENCE.md#pertussis-clinical) · [bcg-respiratory](EVIDENCE.md#bcg-respiratory) · [prose-illness](EVIDENCE.md#prose-illness) · [asthma-lower](EVIDENCE.md#asthma-lower) · [influenza-illness-time](EVIDENCE.md#influenza-illness-time) · [rsv-challenge-illness](EVIDENCE.md#rsv-challenge-illness) · [kilifi-severe](EVIDENCE.md#kilifi-severe) · [rsv-older-cases](EVIDENCE.md#rsv-older-cases) · [rsv-older-hospital](EVIDENCE.md#rsv-older-hospital) · [zinc-respiratory](EVIDENCE.md#zinc-respiratory) · [ureca-colds](EVIDENCE.md#ureca-colds) · [mite-illness](EVIDENCE.md#mite-illness) · [tralo-urti](EVIDENCE.md#tralo-urti) · [sot-flu-symptoms](EVIDENCE.md#sot-flu-symptoms)

<a id="event.rsv"></a>
### Respiratory syncytial virus

*Organism or syndrome · Atlas draft* · `event.rsv`

A respiratory virus studied through antibody measurements, laboratory-confirmed episodes and records of illness attributed to RSV. The method of identification differs by study.

**Distinguish** — An antibody result, a positive respiratory sample and admission for RSV-associated illness are distinct.

Also indexed under · RSV · RSV-associated admission

Clinical settings · [Immune measurements at birth or in infancy](SETTINGS.md#newborn-response) · [Infant passive immunization](SETTINGS.md#infant-passive) · [Respiratory surveillance at different ages](SETTINGS.md#rsv-course)

Questions · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Infancy and the next season](ATLAS.md#infant-seasons) · [Antibody transfer before birth](ATLAS.md#placental-rsv) · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory)

Evidence · [rsv-neutralization](EVIDENCE.md#rsv-neutralization) · [rsv-admissions](EVIDENCE.md#rsv-admissions) · [rsv-surveillance](EVIDENCE.md#rsv-surveillance) · [matisse-transfer](EVIDENCE.md#matisse-transfer) · [matisse-maternal](EVIDENCE.md#matisse-maternal) · [matisse-severe-90](EVIDENCE.md#matisse-severe-90) · [matisse-severe-180](EVIDENCE.md#matisse-severe-180) · [matisse-primary](EVIDENCE.md#matisse-primary) · [matisse-primary-severe](EVIDENCE.md#matisse-primary-severe) · [rsv-challenge-illness](EVIDENCE.md#rsv-challenge-illness) · [rsv-challenge-b](EVIDENCE.md#rsv-challenge-b) · [kilifi-activity](EVIDENCE.md#kilifi-activity) · [kilifi-recall](EVIDENCE.md#kilifi-recall) · [kilifi-repeat](EVIDENCE.md#kilifi-repeat) · [kilifi-severe](EVIDENCE.md#kilifi-severe) · [rsv-serum-decay](EVIDENCE.md#rsv-serum-decay) · [rsv-older-cases](EVIDENCE.md#rsv-older-cases) · [rsv-older-hospital](EVIDENCE.md#rsv-older-hospital) · [rsv-very-severe](EVIDENCE.md#rsv-very-severe) · [neonatal-rsv](EVIDENCE.md#neonatal-rsv) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) · [snds-rsv](EVIDENCE.md#snds-rsv) · [snds-care](EVIDENCE.md#snds-care) · [snds-one-year](EVIDENCE.md#snds-one-year) · [snds-second](EVIDENCE.md#snds-second) · [snds-next-birth](EVIDENCE.md#snds-next-birth)

<a id="site.airway"></a>
### Respiratory tract

*Tissue or compartment · Atlas draft* · `site.airway`

Air passages in which secretions, transport, local testing and respiratory symptoms may be assessed.

**Distinguish** — Nasal detection, lower airway physiology and a clinical pneumonia diagnosis refer to different sites or outcomes.

Also indexed under · Airways · Nasal · Respiratory secretions

- Concept · [UBERON:0000065](https://purl.obolibrary.org/obo/UBERON_0000065) · respiratory tract (2026-11-05, checked 2026-12-27)

Questions · [Airway clearance](ATLAS.md#airway-clearance) · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies) · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration) · [Local and circulating responses](ATLAS.md#airway-timing) · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation) · [Variation within IgA deficiency](ATLAS.md#selective-iga) · [Antibody timing during influenza](ATLAS.md#respiratory-secretion) · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

Evidence · [airway-transport](EVIDENCE.md#airway-transport) · [airway-flare](EVIDENCE.md#airway-flare) · [airway-swabs](EVIDENCE.md#airway-swabs) · [cvid-diary](EVIDENCE.md#cvid-diary) · [pad-swabs](EVIDENCE.md#pad-swabs) · [recovery-symptoms](EVIDENCE.md#recovery-symptoms) · [cilia-function](EVIDENCE.md#cilia-function) · [cilia-exacerbations](EVIDENCE.md#cilia-exacerbations) · [community-iga](EVIDENCE.md#community-iga) · [community-followup](EVIDENCE.md#community-followup) · [lad-india-chest](EVIDENCE.md#lad-india-chest) · [informs-respiratory](EVIDENCE.md#informs-respiratory) · [cd40-history](EVIDENCE.md#cd40-history) · [cgd-sites](EVIDENCE.md#cgd-sites) · [adcc-household-symptoms](EVIDENCE.md#adcc-household-symptoms) · [matisse-severe-90](EVIDENCE.md#matisse-severe-90) · [matisse-severe-180](EVIDENCE.md#matisse-severe-180) · [matisse-primary](EVIDENCE.md#matisse-primary) · [matisse-primary-severe](EVIDENCE.md#matisse-primary-severe) · [mali-flu](EVIDENCE.md#mali-flu) · [mali-syndrome](EVIDENCE.md#mali-syndrome) · [nepal-flu](EVIDENCE.md#nepal-flu) · [sa-infant](EVIDENCE.md#sa-infant) · [sa-mothers-hiv](EVIDENCE.md#sa-mothers-hiv) · [cvid-viral](EVIDENCE.md#cvid-viral) · [cvid-bacteria](EVIDENCE.md#cvid-bacteria) · [pad-bacteria](EVIDENCE.md#pad-bacteria) · [dhaka-infant](EVIDENCE.md#dhaka-infant) · [dhaka-feeding](EVIDENCE.md#dhaka-feeding) · [siga-nasal](EVIDENCE.md#siga-nasal) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [siga-registry](EVIDENCE.md#siga-registry) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [pertussis-clinical](EVIDENCE.md#pertussis-clinical) · [flu-watch-illness](EVIDENCE.md#flu-watch-illness) · [bcg-respiratory](EVIDENCE.md#bcg-respiratory) · [prime-covid](EVIDENCE.md#prime-covid) · [prime-admit](EVIDENCE.md#prime-admit) · [grass-nose](EVIDENCE.md#grass-nose) · [grass-other](EVIDENCE.md#grass-other) · [cftr-transport](EVIDENCE.md#cftr-transport) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [prose-illness](EVIDENCE.md#prose-illness) · [lilac-registry](EVIDENCE.md#lilac-registry) · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [bronchial-sub](EVIDENCE.md#bronchial-sub) · [bronchial-symptoms](EVIDENCE.md#bronchial-symptoms) · [copd-exacerbation](EVIDENCE.md#copd-exacerbation) · [asthma-households](EVIDENCE.md#asthma-households) · [asthma-lower](EVIDENCE.md#asthma-lower) · [rhino-duration](EVIDENCE.md#rhino-duration) · [influenza-surface](EVIDENCE.md#influenza-surface) · [rsv-challenge-illness](EVIDENCE.md#rsv-challenge-illness) · [cftr-correlation](EVIDENCE.md#cftr-correlation) · [pcd-baseline](EVIDENCE.md#pcd-baseline) · [pcd-state](EVIDENCE.md#pcd-state) · [pcd-ever](EVIDENCE.md#pcd-ever) · [pcd-care](EVIDENCE.md#pcd-care) · [pcd-detections](EVIDENCE.md#pcd-detections) · [promise-samples](EVIDENCE.md#promise-samples) · [promise-persistence](EVIDENCE.md#promise-persistence) · [iowa-detection](EVIDENCE.md#iowa-detection) · [mepari2-tested](EVIDENCE.md#mepari2-tested) · [airway-cell-map](EVIDENCE.md#airway-cell-map) · [ureca-visits](EVIDENCE.md#ureca-visits) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [flu27-fluid](EVIDENCE.md#flu27-fluid) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) · [cold-nasal-time](EVIDENCE.md#cold-nasal-time) · [canada-influenza](EVIDENCE.md#canada-influenza) · [clinic-influenza](EVIDENCE.md#clinic-influenza)

<a id="ev.respiratory-virus-detection"></a>
### Respiratory virus detection during symptoms

*Clinical event · First dictionary* · `ev.respiratory-virus-detection`

A respiratory sample, taken while a person has symptoms, that tests positive for a virus by a nucleic acid test. Detection alone does not show that the virus caused the illness or that the infection is new.

**Distinguish** — infection caused by that virus; a new infection, because a test can stay positive for weeks; Diary-defined respiratory episode or exacerbation

Also indexed under · Detection of a virus

Source wording · ROYAL-FREE-CVID and TURKU-HYPOGAMMA: PCR-positive swab or sputum taken during symptoms \[P05-P3, P05-P4\]

Broader concept · [Organism detection without clinical criteria](#ev.organism-detection)

Evidence · [cvid-viral](EVIDENCE.md#cvid-viral) · [prose-illness](EVIDENCE.md#prose-illness) · [mepari2-tested](EVIDENCE.md#mepari2-tested) · [ureca-visits](EVIDENCE.md#ureca-visits) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness)

Prior inventory · [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4)

<a id="fn.sense-microbial"></a>
### Respond to a microbial signal

*Function · Atlas draft* · `fn.sense-microbial`

Detect material of microbial origin and generate a measurable response.

**Distinguish** — A downstream response in sampled blood also depends on cell composition, other signals and previous exposure.

Broader concept · [F03](ATLAS.md#f03)

- Related process · [GO:0009595](https://www.ebi.ac.uk/QuickGO/term/GO:0009595) · detection of biotic stimulus (2026-07-26, checked 2026-12-27) · Detection is one part of a measured response to material of microbial origin.

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Responses after tissue injury](ATLAS.md#surgery-response) · [Signals in early infancy](ATLAS.md#neonatal-response)

Evidence · [sepsis-output](EVIDENCE.md#sepsis-output) · [icu-output](EVIDENCE.md#icu-output) · [resection-tnf](EVIDENCE.md#resection-tnf)

<a id="fn.sense-injury"></a>
### Respond to a sterile tissue signal

*Function · Atlas draft* · `fn.sense-injury`

Recognize a change such as material released from injured cells or a change in its physical form.

**Distinguish** — Downstream inflammation can have more than one trigger. A soluble molecule and a crystal can produce different responses.

Broader concept · [F03](ATLAS.md#f03)

Questions · [Responses after tissue injury](ATLAS.md#surgery-response) · [Cell responses after injury](ATLAS.md#trauma-response) · [Urate and sterile inflammation](ATLAS.md#urate-form)

Evidence · [resection-tnf](EVIDENCE.md#resection-tnf) · [urate-protein](EVIDENCE.md#urate-protein) · [urate-history](EVIDENCE.md#urate-history) · [urate-monocytes](EVIDENCE.md#urate-monocytes) · [injury-receptor](EVIDENCE.md#injury-receptor) · [trauma-response-a](EVIDENCE.md#trauma-response-a) · [trauma-response-b](EVIDENCE.md#trauma-response-b)

<a id="fn.respond-to-type-i-interferon"></a>
### Respond to a type I interferon signal

*Function · First dictionary* · `fn.respond-to-type-i-interferon`

Change gene expression and cell state in cells that receive a type I interferon signal. Concerns the receiving cell, not the release of interferon or an antiviral effect.

**Distinguish** — Release mediators; interferon release; antiviral activity

Broader concept · [F04](ATLAS.md#f04)

- Broader category · [GO:0034340](https://www.ebi.ac.uk/QuickGO/term/GO:0034340) · response to type I interferon (2026-07-26, checked 2026-12-27) · The atlas describes changes in recipient cells.

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response) · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted)

<a id="fn.monitor-cellular"></a>
### Respond to cells bearing a recognized antigen

*Function · Atlas draft* · `fn.monitor-cellular`

Identify and respond to antigen associated with abnormal or infected cells through an antigen-specific cellular response.

**Distinguish** — Cytokine release measured after antigen exposure supports recognition. Direct removal of a target requires a different measurement.

Broader concept · [F08](ATLAS.md#f08)

Questions · [Cell response and later disease](ATLAS.md#transplant-response) · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery) · [A cellular test in a clinical decision](ATLAS.md#cmv-strategy) · [Blood testing after lung transplantation](ATLAS.md#lung-cmv) · [Timing of cellular recovery after liver transplant](ATLAS.md#liver-cmv)

Evidence · [cmv-reactivity](EVIDENCE.md#cmv-reactivity) · [transfer-frequency](EVIDENCE.md#transfer-frequency) · [cmv-action](EVIDENCE.md#cmv-action) · [cmv-days](EVIDENCE.md#cmv-days) · [cmv-meaningful](EVIDENCE.md#cmv-meaningful) · [cmv-component](EVIDENCE.md#cmv-component) · [capsil-cells](EVIDENCE.md#capsil-cells) · [capsil-marker](EVIDENCE.md#capsil-marker)

<a id="read.on-treatment"></a>
### Response among people continuing treatment

*Host measurement · Atlas draft* · `read.on-treatment`

A result measured among the subset still receiving a particular therapy and assessed at a later visit. The study specifies which clinical and laboratory criteria are required.

**Distinguish** — The number still evaluable can be much smaller than the number starting therapy. Reasons for stopping can be related to the outcome.

Also indexed under · On-treatment response · Completer analysis

Questions · [Inflammation and treatment changes in VEXAS](ATLAS.md#vexas-course)

Evidence · [vexas-continuing](EVIDENCE.md#vexas-continuing)

<a id="event.infection-response"></a>
### Response during treatment of established infection

*Clinical event · Atlas draft* · `event.infection-response`

Clinical or laboratory improvement according to a study rule, which may include partial and complete responses.

**Distinguish** — The denominator can include everyone treated or only those assessed. A response in one group cannot isolate a treatment effect.

Evidence · [transfer-response](EVIDENCE.md#transfer-response)

<a id="read.gvhd-response"></a>
### Response of graft-versus-host disease

*Host measurement · Atlas draft* · `read.gvhd-response`

A change in affected organs that meets the study’s criteria for a complete or partial response after treatment.

**Distinguish** — Some studies require a response on a particular day. A suitable response at any earlier visit can count for a best response even if disease later worsens.

Also indexed under · GVHD overall response · GVHD organ response

Questions · [Control of acute graft-versus-host disease](ATLAS.md#acute-gvhd) · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd)

Evidence · [reach2-day](EVIDENCE.md#reach2-day) · [reach2-later](EVIDENCE.md#reach2-later) · [reach3-visit](EVIDENCE.md#reach3-visit) · [reach3-best](EVIDENCE.md#reach3-best) · [reach3-review](EVIDENCE.md#reach3-review) · [reach3-any](EVIDENCE.md#reach3-any)

<a id="read.paired-vaccines"></a>
### Response to either of two vaccines

*Host measurement · Atlas draft* · `read.paired-vaccines`

A person-level classification for recipients who meet the response criterion for one or both of two vaccine probes.

**Distinguish** — The two vaccine criteria can differ. Failing both criteria is distinct from failing to respond to every antigen within a vaccine.

Also indexed under · Combined vaccine response · Response to at least one vaccine

Clinical settings · [Maintenance treatment after kidney transplantation](SETTINGS.md#kidney-care)

Questions · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes)

Evidence · [tac-two](EVIDENCE.md#tac-two) · [tac-use](EVIDENCE.md#tac-use) · [tac-mortality](EVIDENCE.md#tac-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths)

<a id="fn.close"></a>
### Restore epithelial coverage

*Function · Atlas draft* · `fn.close`

Re-establish a continuous surface after injury through coordinated changes in cell movement, proliferation and inflammation.

**Distinguish** — Closing a surface does not establish restoration of tissue architecture, strength, secretion or resistance to reinjury.

Broader concept · [F12](ATLAS.md#f12)

- Broader category · [GO:0042060](https://www.ebi.ac.uk/QuickGO/term/GO:0042060) · wound healing (2026-07-26, checked 2026-12-27) · Restoring a continuous epithelium is one part of wound healing.

Questions · [Wound repair](ATLAS.md#wound-repair) · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration) · [Limiting mucosal injury during treatment](ATLAS.md#oral-recovery) · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [wound-program](EVIDENCE.md#wound-program) · [wound-cover](EVIDENCE.md#wound-cover) · [wound-age-mouth](EVIDENCE.md#wound-age-mouth) · [wound-age-skin](EVIDENCE.md#wound-age-skin) · [pal-days](EVIDENCE.md#pal-days) · [pal-among](EVIDENCE.md#pal-among) · [human-wound-map](EVIDENCE.md#human-wound-map) · [oulu-barrier](EVIDENCE.md#oulu-barrier) · [epidermal-recovery](EVIDENCE.md#epidermal-recovery)

<a id="fn.limit-activation"></a>
### Restrain an ongoing inflammatory response

*Function · Atlas draft* · `fn.limit-activation`

Control the duration or intensity of immune activation during a continuing stimulus or after it subsides.

**Distinguish** — Falling blood markers can accompany direct drug effects, changes in cell populations or recovery. They do not by themselves demonstrate tissue protection.

Broader concept · [F11](ATLAS.md#f11)

- Related process · [GO:0050728](https://www.ebi.ac.uk/QuickGO/term/GO:0050728) · negative regulation of inflammatory response (2026-07-26, checked 2026-12-27) · A reduction in activity need not identify the process responsible for it.

Questions · [Inflammation and treatment changes in VEXAS](ATLAS.md#vexas-course) · [Measures of response in primary HLH](ATLAS.md#hlh-activation) · [Control of acute graft-versus-host disease](ATLAS.md#acute-gvhd) · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd) · [Control of inflammatory flares](ATLAS.md#fever-control) · [Inflammation during preventive care](ATLAS.md#inflammation-followup) · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis) · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

Evidence · [caps-activity](EVIDENCE.md#caps-activity) · [reach2-day](EVIDENCE.md#reach2-day) · [reach2-later](EVIDENCE.md#reach2-later) · [reach2-cmv](EVIDENCE.md#reach2-cmv) · [reach3-visit](EVIDENCE.md#reach3-visit) · [reach3-best](EVIDENCE.md#reach3-best) · [reach3-review](EVIDENCE.md#reach3-review) · [reach3-any](EVIDENCE.md#reach3-any) · [reach3-lee](EVIDENCE.md#reach3-lee) · [reach3-lee-any](EVIDENCE.md#reach3-lee-any) · [reach3-unspecified](EVIDENCE.md#reach3-unspecified) · [reach3-viral](EVIDENCE.md#reach3-viral) · [reach3-reactivation](EVIDENCE.md#reach3-reactivation) · [ana-joints](EVIDENCE.md#ana-joints) · [ana-esr](EVIDENCE.md#ana-esr) · [ana-response](EVIDENCE.md#ana-response) · [ana-infections](EVIDENCE.md#ana-infections) · [ana-severe](EVIDENCE.md#ana-severe) · [ana-safety](EVIDENCE.md#ana-safety) · [ana-rate](EVIDENCE.md#ana-rate) · [ana-background](EVIDENCE.md#ana-background) · [ambition-response](EVIDENCE.md#ambition-response) · [ambition-swollen](EVIDENCE.md#ambition-swollen) · [ambition-pain](EVIDENCE.md#ambition-pain) · [ambition-crp](EVIDENCE.md#ambition-crp) · [ambition-infection](EVIDENCE.md#ambition-infection) · [ambition-serious](EVIDENCE.md#ambition-serious) · [arthritis-indices](EVIDENCE.md#arthritis-indices) · [pawar-serious](EVIDENCE.md#pawar-serious) · [pawar-bacterial](EVIDENCE.md#pawar-bacterial)

<a id="fn.limit-injury"></a>
### Restrain inflammatory damage

*Function · Atlas draft* · `fn.limit-injury`

Reduce tissue injury associated with an immune response while preserving other components of function.

**Distinguish** — A decrease in inflammatory activity does not establish recovery of organ function or control of infection.

Broader concept · [F11](ATLAS.md#f11)

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

Evidence · [psoriasis-skin](EVIDENCE.md#psoriasis-skin)

<a id="fn.regulatory"></a>
### Restrain other immune cells

*Function · Atlas draft* · `fn.regulatory`

Limit the activity of responding immune cells through regulatory populations and signals.

**Distinguish** — Cell frequency or expression of a regulatory marker alone cannot demonstrate suppressive function.

Broader concept · [F11](ATLAS.md#f11)

- Related process · [GO:0002698](https://www.ebi.ac.uk/QuickGO/term/GO:0002698) · negative regulation of immune effector process (2026-07-26, checked 2026-12-27) · Restraint by a measured cell population is one way of limiting an effector response.

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function) · [Regulation during critical illness](ATLAS.md#regulation-in-icu) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [ipex-suppression](EVIDENCE.md#ipex-suppression) · [ipex-like-marker](EVIDENCE.md#ipex-like-marker) · [ipex-treatment](EVIDENCE.md#ipex-treatment) · [ipex-enteropathy](EVIDENCE.md#ipex-enteropathy) · [ipex-infections](EVIDENCE.md#ipex-infections) · [ipex-transplant](EVIDENCE.md#ipex-transplant) · [il2-selected](EVIDENCE.md#il2-selected) · [il2-functional](EVIDENCE.md#il2-functional) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity) · [icu-secretion-division](EVIDENCE.md#icu-secretion-division) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [icu-myeloid-time](EVIDENCE.md#icu-myeloid-time) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness) · [icu-regulatory-first](EVIDENCE.md#icu-regulatory-first) · [icu-regulatory-first-cases](EVIDENCE.md#icu-regulatory-first-cases) · [infect-treg](EVIDENCE.md#infect-treg) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later)

<a id="fn.innate-recall"></a>
### Retain a change in innate responsiveness

*Function · Atlas draft* · `fn.innate-recall`

Show an altered response to a later, sometimes unrelated stimulus after an earlier immune exposure. Studies use cellular, transcriptional or functional measurements to investigate this phenomenon.

**Distinguish** — Changes in circulating cell mixtures and concurrent adaptive responses can produce similar findings. Clinical benefit requires an outcome comparison.

Also indexed under · trained immunity · innate immune memory

Broader concept · [F10](ATLAS.md#f10)

Questions · [Changing innate responsiveness](ATLAS.md#trained-responses)

Evidence · [activate-immune](EVIDENCE.md#activate-immune) · [activate-first](EVIDENCE.md#activate-first) · [activate-return](EVIDENCE.md#activate-return) · [bcg-responses](EVIDENCE.md#bcg-responses) · [bcg-respiratory](EVIDENCE.md#bcg-respiratory)

<a id="fn.retain-and-organize-cells-at-a-site"></a>
### Retain and organize cells at a site

*Function · First dictionary* · `fn.retain-and-organize-cells-at-a-site`

Hold immune cells at a tissue site and arrange them into an organized structure, such as a granuloma, that walls off an organism.

**Distinguish** — Recruit cells into tissue; killing of an organism inside cells (cellular control)

Broader concept · [F04](ATLAS.md#f04)

Questions · [Persistence in skin](ATLAS.md#resident-cells)

Evidence · [skin-remains](EVIDENCE.md#skin-remains) · [skin-origin](EVIDENCE.md#skin-origin)

<a id="state.ra"></a>
### Rheumatoid arthritis

*Immune state · Atlas draft* · `state.ra`

A systemic inflammatory disorder that commonly affects the joints. Treatment cohorts often include people with different prior therapies.

**Distinguish** — A comparison by prescribed drug can reflect differences in disease severity, prior treatment and comorbidity.

Also indexed under · RA

- Concept · [MONDO:0008383](https://purl.obolibrary.org/obo/MONDO_0008383) · rheumatoid arthritis (2026-12-01, checked 2026-12-27)

Clinical settings · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Costimulation and downstream response](ATLAS.md#costimulation) · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing) · [Which definition makes someone a responder?](ATLAS.md#jak-responses) · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Inflammation before clinical arthritis](ATLAS.md#synovial-regulation) · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [abatacept-admissions](EVIDENCE.md#abatacept-admissions) · [abatacept-comparators](EVIDENCE.md#abatacept-comparators) · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [ra-new](EVIDENCE.md#ra-new) · [ra-air](EVIDENCE.md#ra-air) · [rheum-igg](EVIDENCE.md#rheum-igg) · [rheum-challenge](EVIDENCE.md#rheum-challenge) · [ariaa-mri](EVIDENCE.md#ariaa-mri) · [apippra-primary](EVIDENCE.md#apippra-primary) · [apippra-alto](EVIDENCE.md#apippra-alto) · [rheum-conversion](EVIDENCE.md#rheum-conversion) · [rheum-activity](EVIDENCE.md#rheum-activity) · [ana-joints](EVIDENCE.md#ana-joints) · [ana-esr](EVIDENCE.md#ana-esr) · [ana-response](EVIDENCE.md#ana-response) · [ana-infections](EVIDENCE.md#ana-infections) · [ana-severe](EVIDENCE.md#ana-severe) · [ana-safety](EVIDENCE.md#ana-safety) · [ana-rate](EVIDENCE.md#ana-rate) · [ana-background](EVIDENCE.md#ana-background) · [ambition-response](EVIDENCE.md#ambition-response) · [ambition-swollen](EVIDENCE.md#ambition-swollen) · [ambition-pain](EVIDENCE.md#ambition-pain) · [ambition-crp](EVIDENCE.md#ambition-crp) · [ambition-infection](EVIDENCE.md#ambition-infection) · [ambition-serious](EVIDENCE.md#ambition-serious) · [arthritis-indices](EVIDENCE.md#arthritis-indices) · [pawar-serious](EVIDENCE.md#pawar-serious) · [pawar-bacterial](EVIDENCE.md#pawar-bacterial) · [visara-ppv](EVIDENCE.md#visara-ppv) · [visara-tt](EVIDENCE.md#visara-tt) · [visara-sinus](EVIDENCE.md#visara-sinus) · [balance-pcv](EVIDENCE.md#balance-pcv) · [beyond-pcv](EVIDENCE.md#beyond-pcv) · [beyond-tt](EVIDENCE.md#beyond-tt) · [beyond-opa](EVIDENCE.md#beyond-opa) · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-start-flu](EVIDENCE.md#tofa-start-flu) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv) · [tofa-continue-flu](EVIDENCE.md#tofa-continue-flu) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

<a id="og.rhinovirus"></a>
### Rhinovirus

*Organism or syndrome · First dictionary* · `og.rhinovirus`

A respiratory virus that is the commonest cause of the common cold.

Questions · [Inflammation in the bronchial wall](ATLAS.md#airway-inflammation)

Evidence · [cvid-viral](EVIDENCE.md#cvid-viral) · [prose-illness](EVIDENCE.md#prose-illness) · [bronchial-epi](EVIDENCE.md#bronchial-epi) · [bronchial-sub](EVIDENCE.md#bronchial-sub) · [bronchial-symptoms](EVIDENCE.md#bronchial-symptoms) · [copd-exacerbation](EVIDENCE.md#copd-exacerbation) · [asthma-households](EVIDENCE.md#asthma-households) · [asthma-lower](EVIDENCE.md#asthma-lower) · [rhino-duration](EVIDENCE.md#rhino-duration) · [cold-nasal-time](EVIDENCE.md#cold-nasal-time)

Prior inventory · [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4)

<a id="da.idsa-no-known-risk"></a>
### Risk category: no known risk

*Design or analysis term · First dictionary* · `da.idsa-no-known-risk`

A guidance category for an immunomodulator meaning that evidence is insufficient to indicate an increased risk of an infection; it includes agents with no published data.

**Distinguish** — no risk; a measured low rate

Also indexed under · No known risk (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: "Insufficient evidence to indicate an increased risk of infection"; page 19 calls the same group "low or no identified risk" \[C3-O3\]

Prior inventory · [C3-O3](INVENTORY.md#c3-o3)

<a id="da.idsa-possible-risk"></a>
### Risk category: possible risk

*Design or analysis term · First dictionary* · `da.idsa-possible-risk`

A guidance category meaning that limited clinical reports or observational data suggest an infection risk but attribution to the drug is uncertain.

**Distinguish** — a rate between low and high

Also indexed under · Possible risk (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: limited clinical reports or observational data in which attribution to the drug is uncertain (introduction manuscript, page 16) \[C3-O3\]

Prior inventory · [C3-O3](INVENTORY.md#c3-o3)

<a id="da.idsa-probable-definite-risk"></a>
### Risk category: probable or definite risk

*Design or analysis term · First dictionary* · `da.idsa-probable-definite-risk`

A guidance category meaning a clinically meaningful increase in infection risk, supported by trial or population data, a regulatory label or strong mechanistic plausibility.

**Distinguish** — observed events; a high rate

Also indexed under · Probable/definite risk (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: "Clinically meaningful increased risk" supported by trial data, population-based studies, FDA label and/or "strong mechanistic plausibility"; also covers severe infections with low incidence \[C3-O3\]

Prior inventory · [C3-O3](INVENTORY.md#c3-o3), [C3-O4](INVENTORY.md#c3-o4)

<a id="da.idsa-theoretical-risk"></a>
### Risk designation: theoretical risk

*Design or analysis term · First dictionary* · `da.idsa-theoretical-risk`

A designation for infection risk inferred from a drug's class, target or mechanism when direct clinical evidence for that drug is absent or limited.

**Distinguish** — Risk category: probable or definite risk

Also indexed under · Theoretical risk (IDSA web page)

Source wording · IDSA-2026-IMMUNOMODULATORS: risk inferred from class, target or mechanism "when direct clinical evidence for the individual drug is absent or limited"; not in the manuscript tables \[IDSA web page; C3-O3, limits\]

Prior inventory · [C3-O3](INVENTORY.md#c3-o3)

<a id="da.idsa-mixed-heading"></a>
### Risk heading: mixed

*Design or analysis term · First dictionary* · `da.idsa-mixed-heading`

A heading over a class-level conclusion whose individual agents receive different risk categories. Not itself a risk category.

**Distinguish** — a fourth category

Also indexed under · "Mixed" (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: heading of two class-level conclusions whose agents receive different categories (pages 26 and 29) \[C3-O3\]

Prior inventory · [C3-O3](INVENTORY.md#c3-o3)

<a id="design.risk-set"></a>
### Risk set at the time of an event

*Design or analysis term · Atlas draft* · `design.risk-set`

The people still being observed who could have experienced the event at that time. A nested case–control study can choose comparison participants from this group.

**Distinguish** — The number of control selections need not count unique people. Under incidence density sampling the matched contrast can estimate a rate ratio.

Also indexed under · Incidence density sampling · Risk set sampling

Questions · [Antibody results before a diagnosis](ATLAS.md#dialysis-followup)

Evidence · [renal-care-matched](EVIDENCE.md#renal-care-matched)

<a id="drug.rituximab"></a>
### Rituximab

*Perturbation · Atlas draft* · `drug.rituximab`

An antibody targeting CD20 that reduces many B-cell populations. Studies have examined both existing and new antibody responses.

**Distinguish** — Pre-existing antibody, cells returning to the blood and a response to a new antigen need separate measurements.

Also indexed under · RTX · anti-CD20

- Ingredient · [RxNorm:121191](https://rxnav.nlm.nih.gov/REST/rxcui/121191/properties.json) · rituximab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-drug.rituximab)

Clinical settings · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid) · [Sjögren disease and oral findings](SETTINGS.md#dry-mouth)

Questions · [Symptoms and gland function](ATLAS.md#gland-response) · [New and familiar antigens during B-cell therapy](ATLAS.md#rituximab-responses) · [Recall during B-cell recovery](ATLAS.md#recovered-recall)

Evidence · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [ra-capsule](EVIDENCE.md#ra-capsule) · [ra-new](EVIDENCE.md#ra-new) · [ra-air](EVIDENCE.md#ra-air) · [rheum-igg](EVIDENCE.md#rheum-igg) · [rheum-challenge](EVIDENCE.md#rheum-challenge) · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [trialnet-recall](EVIDENCE.md#trialnet-recall) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [tractiss-response](EVIDENCE.md#tractiss-response) · [tractiss-dryness](EVIDENCE.md#tractiss-dryness) · [tractiss-flow](EVIDENCE.md#tractiss-flow) · [tractiss-systemic](EVIDENCE.md#tractiss-systemic) · [tractiss-events](EVIDENCE.md#tractiss-events)

<a id="pt.rtss"></a>
### RTS,S malaria vaccination

*Perturbation · Atlas draft* · `pt.rtss`

A preventive immunization studied in children for its effects on malaria illness, antibody and T-cell responses.

**Distinguish** — A trial of an initial series and a later booster must preserve the assigned comparison and time since vaccination.

Also indexed under · RTS,S/AS01 · RTS,S/AS01E

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.rtss)

Clinical settings · [Malaria follow-up in community studies](SETTINGS.md#seasonal-malaria)

Questions · [Memory after malaria immunization](ATLAS.md#malaria-memory-trial)

Evidence · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [rtss-clinical](EVIDENCE.md#rtss-clinical) · [rtss-severe](EVIDENCE.md#rtss-severe)

<a id="site.saliva"></a>
### Saliva

*Tissue or compartment · Atlas draft* · `site.saliva`

A mixture of glandular secretions and other material in the mouth. It can contain antibodies produced locally and molecules entering from blood.

**Distinguish** — Salivary measurements cannot be substituted for measurements from the nose or lower airway.

- Concept · [UBERON:0001836](https://purl.obolibrary.org/obo/UBERON_0001836) · saliva (2026-11-05, checked 2026-12-27)

Questions · [Antibodies at a mucosal surface](ATLAS.md#surface-antibodies) · [Saliva and oral health](ATLAS.md#salivary-flow) · [Symptoms and gland function](ATLAS.md#gland-response)

Evidence · [saliva-iga](EVIDENCE.md#saliva-iga) · [cart-saliva](EVIDENCE.md#cart-saliva) · [saliva-flow](EVIDENCE.md#saliva-flow) · [saliva-tears](EVIDENCE.md#saliva-tears) · [saliva-carriage](EVIDENCE.md#saliva-carriage) · [tractiss-flow](EVIDENCE.md#tractiss-flow)

<a id="read.saliva"></a>
### Salivary flow

*Host measurement · Atlas draft* · `read.saliva`

Volume of saliva produced per unit time under specified conditions, either resting or stimulated.

**Distinguish** — A symptom of dry mouth and an objective change in flow need separate assessment.

Also indexed under · salivary secretion · unstimulated salivary flow · stimulated salivary flow

Questions · [Saliva and oral health](ATLAS.md#salivary-flow) · [Symptoms and gland function](ATLAS.md#gland-response)

Evidence · [saliva-flow](EVIDENCE.md#saliva-flow) · [saliva-tears](EVIDENCE.md#saliva-tears) · [saliva-carriage](EVIDENCE.md#saliva-carriage) · [tractiss-flow](EVIDENCE.md#tractiss-flow)

<a id="da.sampling-round"></a>
### Sampling round of one cohort

*Design or analysis term · First dictionary* · `da.sampling-round`

One round of sample collection from a cohort in a given year, with some of the same people sampled in other rounds.

**Distinguish** — an independent population

Also indexed under · Cohort (2009, 2011, 2013)

Source wording · HFGP-200FG: "cohort" (2009, 2011, 2013): a sampling year of one cohort, with people in common across years \[H2-O1\]

Evidence · [hfgp-rounds](EVIDENCE.md#hfgp-rounds) · [hfgp-spread](EVIDENCE.md#hfgp-spread) · [hfgp-groups](EVIDENCE.md#hfgp-groups)

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [H2-O2](INVENTORY.md#h2-o2), [H2-O3](INVENTORY.md#h2-o3)

<a id="event.n-serology"></a>
### SARS-CoV-2 infection identified by serology

*Clinical event · Atlas draft* · `event.n-serology`

A study classifies an interval infection from antibody testing against the nucleocapsid protein in blood samples.

**Distinguish** — This method relies on producing and retaining detectable antibody. It can miss infection and does not by itself establish symptoms or their timing.

Also indexed under · N-serology · Anti-nucleocapsid surveillance

Questions · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response)

Evidence · [vroom-infections](EVIDENCE.md#vroom-infections)

<a id="pt.sars-cov-2-mrna-vaccine"></a>
### SARS-CoV-2 mRNA vaccine

*Perturbation · First dictionary* · `pt.sars-cov-2-mrna-vaccine`

A vaccine that delivers messenger RNA coding for the spike protein of SARS-CoV-2.

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.sars-cov-2-mrna-vaccine)

Clinical settings · [Good syndrome and thymic epithelial tumors](SETTINGS.md#thymic-tumors) · [Maintenance treatment after kidney transplantation](SETTINGS.md#kidney-care)

Questions · [The order of vaccination, testing and illness](ATLAS.md#thymic-booster)

Evidence · [saliva-iga](EVIDENCE.md#saliva-iga) · [mrna-node](EVIDENCE.md#mrna-node) · [graft-node](EVIDENCE.md#graft-node) · [nkr-antibody](EVIDENCE.md#nkr-antibody) · [nkr-breakthrough](EVIDENCE.md#nkr-breakthrough) · [nkr-mortality](EVIDENCE.md#nkr-mortality) · [pad-serology](EVIDENCE.md#pad-serology) · [pad-cellular](EVIDENCE.md#pad-cellular) · [good-response](EVIDENCE.md#good-response) · [thymic-response](EVIDENCE.md#thymic-response) · [thymic-humoral](EVIDENCE.md#thymic-humoral) · [thymic-cellular](EVIDENCE.md#thymic-cellular) · [thymic-cases](EVIDENCE.md#thymic-cases) · [recovac-positive](EVIDENCE.md#recovac-positive) · [recovac-new](EVIDENCE.md#recovac-new)

Prior inventory · [P05-H2](INVENTORY.md#p05-h2), [P05-H7](INVENTORY.md#p05-h7)

<a id="da.scheduled-testing"></a>
### Scheduled testing

*Design or analysis term · First dictionary* · `da.scheduled-testing`

Testing every participant at fixed times whether or not they have symptoms, so that positives without symptoms are found.

**Distinguish** — Symptom-led (passive) case ascertainment; Testing at hospital admission

Also indexed under · Scheduled and symptom-led testing

Source wording · Li 2025 four-hospital vedolizumab cohort: tests at fixed weeks and on suspicion \[P02-P10\]

Questions · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu)

Evidence · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [P02-P10](INVENTORY.md#p02-p10)

<a id="pt.influenza-vaccine"></a>
### Seasonal influenza vaccine

*Perturbation · First dictionary* · `pt.influenza-vaccine`

A vaccine against the influenza strains expected to circulate in a season.

Also indexed under · Flu vaccine

Study comparisons · [Influenza, COVID-19 and maternal vaccines](INTERVENTIONS.md#tx-pt.influenza-vaccine)

Clinical settings · [Vaccination in people living with HIV](SETTINGS.md#hiv-vaccine) · [Solid organ transplantation and respiratory illness](SETTINGS.md#organ) · [Seasonal vaccination across age groups](SETTINGS.md#influenza-vaccine)

Questions · [Exercise, blood cells and respiratory illness](ATLAS.md#short-redistribution) · [Expansion and activation in later life](ATLAS.md#older-influenza) · [From enzyme activity to later illness](ATLAS.md#cellular-readouts) · [Vaccination in adults living with HIV](ATLAS.md#influenza-hiv) · [Influenza schedules and illness](ATLAS.md#influenza-comparators) · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu) · [When does the booster comparison start?](ATLAS.md#organ-booster) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine)

Evidence · [node-tfh](EVIDENCE.md#node-tfh) · [node-binding](EVIDENCE.md#node-binding) · [node-overlap](EVIDENCE.md#node-overlap) · [node-persistence](EVIDENCE.md#node-persistence) · [node-affinity](EVIDENCE.md#node-affinity) · [cvid-serology](EVIDENCE.md#cvid-serology) · [cvid-tcells](EVIDENCE.md#cvid-tcells) · [cvid-blasts](EVIDENCE.md#cvid-blasts) · [cvid-memory](EVIDENCE.md#cvid-memory) · [hiv-hai](EVIDENCE.md#hiv-hai) · [hiv-flu](EVIDENCE.md#hiv-flu) · [node-yield](EVIDENCE.md#node-yield) · [node-b-yield](EVIDENCE.md#node-b-yield) · [node-all-lineages](EVIDENCE.md#node-all-lineages) · [hiv-follicle](EVIDENCE.md#hiv-follicle) · [hiv-node-change](EVIDENCE.md#hiv-node-change) · [node-evolution](EVIDENCE.md#node-evolution) · [adcc-older](EVIDENCE.md#adcc-older) · [marrow-influenza](EVIDENCE.md#marrow-influenza) · [marrow-clones](EVIDENCE.md#marrow-clones) · [xla-response](EVIDENCE.md#xla-response) · [newdiabetes-influenza](EVIDENCE.md#newdiabetes-influenza) · [bela-blasts](EVIDENCE.md#bela-blasts) · [bela-memory](EVIDENCE.md#bela-memory) · [bela-serum](EVIDENCE.md#bela-serum) · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [flu-age-plasma](EVIDENCE.md#flu-age-plasma) · [flu-age-persist](EVIDENCE.md#flu-age-persist) · [flu-age-clones](EVIDENCE.md#flu-age-clones) · [flu-age-serum](EVIDENCE.md#flu-age-serum) · [flu-age-illness](EVIDENCE.md#flu-age-illness) · [flu-age-pneumonia](EVIDENCE.md#flu-age-pneumonia) · [mf-first](EVIDENCE.md#mf-first) · [mf-second](EVIDENCE.md#mf-second) · [mf-all](EVIDENCE.md#mf-all) · [mf-cases](EVIDENCE.md#mf-cases) · [mf-young](EVIDENCE.md#mf-young) · [mf-relative](EVIDENCE.md#mf-relative) · [mepari-vaccine](EVIDENCE.md#mepari-vaccine) · [granzyme-change](EVIDENCE.md#granzyme-change) · [granzyme-later](EVIDENCE.md#granzyme-later) · [four-season-titer](EVIDENCE.md#four-season-titer) · [four-season-illness](EVIDENCE.md#four-season-illness) · [four-season-cases](EVIDENCE.md#four-season-cases) · [four-season-granzyme](EVIDENCE.md#four-season-granzyme) · [node-two-years](EVIDENCE.md#node-two-years) · [node-t-overlap](EVIDENCE.md#node-t-overlap) · [canada-hai](EVIDENCE.md#canada-hai) · [canada-influenza](EVIDENCE.md#canada-influenza) · [uptake-antibodies](EVIDENCE.md#uptake-antibodies) · [uptake-illness](EVIDENCE.md#uptake-illness) · [clinic-cd4](EVIDENCE.md#clinic-cd4) · [clinic-symptoms](EVIDENCE.md#clinic-symptoms) · [clinic-influenza](EVIDENCE.md#clinic-influenza) · [deletion-flu](EVIDENCE.md#deletion-flu) · [deletion-memory](EVIDENCE.md#deletion-memory) · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-symptoms](EVIDENCE.md#sot-flu-symptoms) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit) · [sot-independent](EVIDENCE.md#sot-independent) · [sot-tran-response](EVIDENCE.md#sot-tran-response) · [sot-tran-threshold](EVIDENCE.md#sot-tran-threshold) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary) · [sot-boost-later](EVIDENCE.md#sot-boost-later) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tofa-start-flu](EVIDENCE.md#tofa-start-flu) · [tofa-continue-flu](EVIDENCE.md#tofa-continue-flu)

Prior inventory · [P05-H3](INVENTORY.md#p05-h3)

<a id="event.secondary"></a>
### Secondary infection during acute care

*Clinical event · Atlas draft* · `event.secondary`

An infection recorded after an initial illness or admission according to the study’s timing and diagnostic criteria.

**Distinguish** — A treatment-based definition also reflects clinical practice. Survival and time at risk can differ.

Also indexed under · nosocomial infection · hospital-acquired infection

Clinical settings · [New infections during intensive care](SETTINGS.md#secondary)

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Monocyte class II expression](ATLAS.md#monocyte-expression) · [Regulation during critical illness](ATLAS.md#regulation-in-icu)

Evidence · [sepsis-output](EVIDENCE.md#sepsis-output) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [sepsis-secondary](EVIDENCE.md#sepsis-secondary) · [icu-output](EVIDENCE.md#icu-output) · [icu-secondary](EVIDENCE.md#icu-secondary) · [grid-acquisition](EVIDENCE.md#grid-acquisition) · [measles-later](EVIDENCE.md#measles-later) · [measles-berlin](EVIDENCE.md#measles-berlin) · [mott-illness](EVIDENCE.md#mott-illness) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness) · [icu-regulatory-first-cases](EVIDENCE.md#icu-regulatory-first-cases) · [infect-outcomes](EVIDENCE.md#infect-outcomes) · [infect-treg](EVIDENCE.md#infect-treg) · [infect-early](EVIDENCE.md#infect-early) · [infect-later](EVIDENCE.md#infect-later)

<a id="drug.secukinumab"></a>
### Secukinumab

*Perturbation · Atlas draft* · `drug.secukinumab`

An antibody against IL-17A evaluated here as an active comparator in plaque psoriasis trials.

**Distinguish** — The comparator has biological activity. Event rates cannot be interpreted as those of untreated disease.

- Ingredient · [RxNorm:1599788](https://rxnav.nlm.nih.gov/REST/rxcui/1599788/properties.json) · secukinumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.secukinumab)

Clinical settings · [Systemic therapy for psoriasis](SETTINGS.md#psoriasis)

Questions · [Skin improvement and mucosal outcomes](ATLAS.md#psoriasis-balance)

Evidence · [psoriasis-clear](EVIDENCE.md#psoriasis-clear) · [psoriasis-oral](EVIDENCE.md#psoriasis-oral)

<a id="fn.select-thymus"></a>
### Select developing T cells

*Function · Atlas draft* · `fn.select-thymus`

Retain developing T cells with appropriate recognition properties during maturation in the thymus.

**Distinguish** — An estimate of thymic output or a total blood count cannot identify which specific cells passed selection.

Broader concept · [F06](ATLAS.md#f06)

- Concept · [GO:0045061](https://www.ebi.ac.uk/QuickGO/term/GO:0045061) · thymic T cell selection (2026-07-26, checked 2026-12-27)

Questions · [Thymic output after early surgery](ATLAS.md#thymic-selection)

Evidence · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [infant-thymus-antibody](EVIDENCE.md#infant-thymus-antibody) · [infant-thymus-admission](EVIDENCE.md#infant-thymus-admission) · [neonate-thymus-count](EVIDENCE.md#neonate-thymus-count) · [neonate-thymus-illness](EVIDENCE.md#neonate-thymus-illness) · [thymus-late](EVIDENCE.md#thymus-late) · [aire-regulators](EVIDENCE.md#aire-regulators) · [thymus-lineages](EVIDENCE.md#thymus-lineages)

<a id="fn.select-clones"></a>
### Select responding clones

*Function · Atlas draft* · `fn.select-clones`

Favor some lymphocyte lineages over others during a response.

**Distinguish** — Sequence similarity, expansion at a particular time and confirmed antigen recognition are different ways to identify a responding population.

Broader concept · [F06](ATLAS.md#f06)

Questions · [Selection in a lymph node](ATLAS.md#b-cell-selection) · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence) · [Structure and output in antibody deficiency](ATLAS.md#node-output) · [Tracking T-cell clones](ATLAS.md#tracking-clones) · [Memory B cells and antibody maturation](ATLAS.md#cd19-selection) · [Vaccination in different immune states](ATLAS.md#node-immunization) · [Expansion and activation in later life](ATLAS.md#older-influenza)

Evidence · [node-overlap](EVIDENCE.md#node-overlap) · [node-all-lineages](EVIDENCE.md#node-all-lineages) · [tcr-expansion](EVIDENCE.md#tcr-expansion) · [tcr-specificity](EVIDENCE.md#tcr-specificity) · [tcr-contraction](EVIDENCE.md#tcr-contraction) · [vz-diversity](EVIDENCE.md#vz-diversity) · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [node-evolution](EVIDENCE.md#node-evolution) · [mrna-node](EVIDENCE.md#mrna-node) · [graft-node](EVIDENCE.md#graft-node) · [bela-memory](EVIDENCE.md#bela-memory) · [flu-age-clones](EVIDENCE.md#flu-age-clones) · [node-two-years](EVIDENCE.md#node-two-years) · [node-t-overlap](EVIDENCE.md#node-t-overlap)

<a id="state.siga"></a>
### Selective IgA deficiency

*Immune state · Atlas draft* · `state.siga`

A clinical laboratory phenotype with markedly low IgA and preservation of other major immunoglobulin classes under the study’s criteria.

**Distinguish** — Serum IgA alone does not quantify local compensatory activity, symptoms or responses to particular antigens.

Also indexed under · SIgAD · selective immunoglobulin A deficiency

- Concept · [MONDO:0001341](https://purl.obolibrary.org/obo/MONDO_0001341) · selective IgA deficiency disease (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Predominantly antibody deficiencies](CONDITIONS.md#dx-state.siga)

Clinical settings · [Selective IgA deficiency](SETTINGS.md#iga)

Questions · [Variation within IgA deficiency](ATLAS.md#selective-iga)

Evidence · [siga-response](EVIDENCE.md#siga-response) · [siga-history](EVIDENCE.md#siga-history) · [siga-igg2](EVIDENCE.md#siga-igg2) · [siga-history-other](EVIDENCE.md#siga-history-other) · [siga-nasal](EVIDENCE.md#siga-nasal) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [siga-registry](EVIDENCE.md#siga-registry)

<a id="og.sepsis"></a>
### Sepsis or septicaemia

*Organism or syndrome · First dictionary* · `og.sepsis`

A severe systemic illness caused by infection, or organisms in the blood with illness, as a source uses either word.

**Distinguish** — Death from sepsis; Blood culture drawn (proxy for infection)

Clinical settings · [New infections during intensive care](SETTINGS.md#secondary) · [Survival, recovery and organ support after sepsis](SETTINGS.md#sepsis-course)

Questions · [Cell responses after injury](ATLAS.md#trauma-response) · [Splenic filtration](ATLAS.md#splenic-filter) · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration) · [Skin circulation and clinical course](ATLAS.md#sepsis-perfusion) · [Independence after sepsis](ATLAS.md#sepsis-recovery) · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

Evidence · [sepsis-output](EVIDENCE.md#sepsis-output) · [sepsis-dr](EVIDENCE.md#sepsis-dr) · [sepsis-dr-change](EVIDENCE.md#sepsis-dr-change) · [sepsis-secondary](EVIDENCE.md#sepsis-secondary) · [gm-expression](EVIDENCE.md#gm-expression) · [gm-ventilation](EVIDENCE.md#gm-ventilation) · [grid-acquisition](EVIDENCE.md#grid-acquisition) · [asplenia-sepsis](EVIDENCE.md#asplenia-sepsis) · [asplenia-children](EVIDENCE.md#asplenia-children) · [baby-sepsis](EVIDENCE.md#baby-sepsis) · [myeloma-invasive](EVIDENCE.md#myeloma-invasive) · [sickle-ipd](EVIDENCE.md#sickle-ipd) · [sepsis-exercise](EVIDENCE.md#sepsis-exercise) · [sepsis-physical](EVIDENCE.md#sepsis-physical) · [sepsis-reported](EVIDENCE.md#sepsis-reported) · [sepsis-cognitive](EVIDENCE.md#sepsis-cognitive) · [sepsis-adl](EVIDENCE.md#sepsis-adl) · [sepsis-states](EVIDENCE.md#sepsis-states) · [sepsis-symptoms](EVIDENCE.md#sepsis-symptoms) · [smooth-primary](EVIDENCE.md#smooth-primary) · [smooth-late](EVIDENCE.md#smooth-late) · [sepsis-oxidation](EVIDENCE.md#sepsis-oxidation) · [sepsis-creatinine](EVIDENCE.md#sepsis-creatinine) · [aster-support](EVIDENCE.md#aster-support) · [scnir-cyclic](EVIDENCE.md#scnir-cyclic) · [french-sepsis](EVIDENCE.md#french-sepsis) · [lenograstim-illness](EVIDENCE.md#lenograstim-illness) · [oulu-barrier](EVIDENCE.md#oulu-barrier) · [oulu-intact](EVIDENCE.md#oulu-intact) · [oulu-flow](EVIDENCE.md#oulu-flow) · [oulu-course](EVIDENCE.md#oulu-course) · [oulu-stain](EVIDENCE.md#oulu-stain) · [oulu-biopsy-followup](EVIDENCE.md#oulu-biopsy-followup) · [oulu-signals](EVIDENCE.md#oulu-signals) · [oulu-local-course](EVIDENCE.md#oulu-local-course) · [oulu-collagen](EVIDENCE.md#oulu-collagen) · [perfused-knee](EVIDENCE.md#perfused-knee) · [perfused-arm](EVIDENCE.md#perfused-arm) · [perfused-course](EVIDENCE.md#perfused-course) · [injury-timing](EVIDENCE.md#injury-timing) · [trauma-shock-a](EVIDENCE.md#trauma-shock-a) · [trauma-shock-b](EVIDENCE.md#trauma-shock-b) · [injury-late](EVIDENCE.md#injury-late) · [critical-sepsis](EVIDENCE.md#critical-sepsis) · [icu-secretion-division](EVIDENCE.md#icu-secretion-division) · [icu-combined-course](EVIDENCE.md#icu-combined-course) · [icu-myeloid-time](EVIDENCE.md#icu-myeloid-time) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay) · [icu-myeloid-illness](EVIDENCE.md#icu-myeloid-illness) · [elane-graft-course](EVIDENCE.md#elane-graft-course)

Prior inventory · [P01-P5](INVENTORY.md#p01-p5), [P04-P8](INVENTORY.md#p04-p8), [P05-P1](INVENTORY.md#p05-p1), [P05-P13](INVENTORY.md#p05-p13), [P05-P16](INVENTORY.md#p05-p16)

<a id="event.shock"></a>
### Septic shock during clinical follow-up

*Clinical event · Atlas draft* · `event.shock`

A severe clinical syndrome attributed to infection with circulatory dysfunction, classified using the study’s own criteria.

**Distinguish** — Case definitions have changed over time. Separate shock present at enrollment from shock developing later and from subsequent mortality.

Also indexed under · Septic shock

Questions · [Cell responses after injury](ATLAS.md#trauma-response) · [Skin circulation and clinical course](ATLAS.md#sepsis-perfusion)

Evidence · [perfused-knee](EVIDENCE.md#perfused-knee) · [perfused-arm](EVIDENCE.md#perfused-arm) · [perfused-course](EVIDENCE.md#perfused-course) · [injury-timing](EVIDENCE.md#injury-timing) · [trauma-shock-a](EVIDENCE.md#trauma-shock-a) · [trauma-shock-b](EVIDENCE.md#trauma-shock-b) · [critical-sepsis](EVIDENCE.md#critical-sepsis)

<a id="ev.serious-infection-adverse-event"></a>
### Serious or severe infection adverse event

*Clinical event · First dictionary* · `ev.serious-infection-adverse-event`

An infection reported as an adverse event in a trial and classed as serious by regulatory criteria or graded severe by the investigator.

**Distinguish** — Infection requiring hospital admission; Infection reported as an adverse event

Also indexed under · Serious infection · Serious or severe infection

Source wording · Adult seven-trial pool: regulatory seriousness, or investigator-graded severity with significant impairment of functioning (ESM Table E2) \[P03-P4\] \| VARSITY and GEMINI programme: "serious infection": a serious adverse event \[P02-P4, P02-P7\]

Broader concept · [Serious, severe or major infection](#ev.serious-or-severe-infection)

Questions · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [P02-P3](EVIDENCE.md#p02-p3) · [P02-P12](EVIDENCE.md#p02-p12) · [ms-serious](EVIDENCE.md#ms-serious) · [vitiligo-serious](EVIDENCE.md#vitiligo-serious) · [psoriasis-serious](EVIDENCE.md#psoriasis-serious) · [flu-age-pneumonia](EVIDENCE.md#flu-age-pneumonia) · [tractiss-events](EVIDENCE.md#tractiss-events) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [gemini-clostridial](EVIDENCE.md#gemini-clostridial) · [ad-pool-severe](EVIDENCE.md#ad-pool-severe) · [zoe-serious](EVIDENCE.md#zoe-serious) · [seavue-serious](EVIDENCE.md#seavue-serious) · [ana-severe](EVIDENCE.md#ana-severe) · [ana-safety](EVIDENCE.md#ana-safety) · [ana-rate](EVIDENCE.md#ana-rate) · [ana-background](EVIDENCE.md#ana-background) · [ambition-serious](EVIDENCE.md#ambition-serious) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious)

Prior inventory · [P02-P3](INVENTORY.md#p02-p3), [P02-P4](INVENTORY.md#p02-p4), [P02-P7](INVENTORY.md#p02-p7), [P02-P12](INVENTORY.md#p02-p12), [P03-P4](INVENTORY.md#p03-p4), [P04-P8](INVENTORY.md#p04-p8)

<a id="ev.serious-or-severe-infection"></a>
### Serious, severe or major infection

*Clinical event · First dictionary* · `ev.serious-or-severe-infection`

An infection that the source grades as serious, severe or major. The criterion differs by source or is not stated; where it is hospital admission or regulatory seriousness, the narrower term applies.

**Distinguish** — Mild infectious event

Also indexed under · Serious infection · Serious infection (myeloma trial); major infection (2009 meta-analysis) · Severe infection (French registry, 2005) · Severe, mild and oral infectious events

Source wording · FRENCH-SCN-REGISTRY: "severe bacterial or fungal infections (septicemia, cellulitis, pneumonia, osteitis, and liver abscess)"; the two tagged registry abstracts give no definition \[quote: 2005 registry report, Design and Methods, held in the septic-death record P01-P8, which is not tagged here; abstracts: P01-P4, P01-P10\] \| MYELOMA-IVIG-1994 and RAANANI-2009-META: "serious infections" and "major infections", not defined in the abstracts \[P05-P13, P05-P15\] \| Kirchgesner 2022 claims cohorts: "serious infections", undefined in the abstract \[P02-P11\]

Broader concept · [Any infection](#ev.infection-any)

Questions · [Cell origin and recovery in Wiskott–Aldrich syndrome](ATLAS.md#was-donor)

Evidence · [ms-ig](EVIDENCE.md#ms-ig) · [fmf-infections](EVIDENCE.md#fmf-infections) · [mkd-infections](EVIDENCE.md#mkd-infections) · [traps-infections](EVIDENCE.md#traps-infections) · [fingolimod-synthesis](EVIDENCE.md#fingolimod-synthesis) · [cgd-repeats](EVIDENCE.md#cgd-repeats) · [eliana-late](EVIDENCE.md#eliana-late) · [myeloma-serious](EVIDENCE.md#myeloma-serious) · [ra-air](EVIDENCE.md#ra-air) · [rheum-igg](EVIDENCE.md#rheum-igg) · [myeloma-cohort-stage](EVIDENCE.md#myeloma-cohort-stage) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [subclass-severe](EVIDENCE.md#subclass-severe) · [ms-ig-classes](EVIDENCE.md#ms-ig-classes) · [cord-infection](EVIDENCE.md#cord-infection) · [french-episodes](EVIDENCE.md#french-episodes) · [french-adults](EVIDENCE.md#french-adults) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [cll-before-after](EVIDENCE.md#cll-before-after) · [ig-meta-earlier](EVIDENCE.md#ig-meta-earlier) · [ig-meta-current](EVIDENCE.md#ig-meta-current) · [lad2-lifetime](EVIDENCE.md#lad2-lifetime) · [c1q-prehistory](EVIDENCE.md#c1q-prehistory) · [deletion-history](EVIDENCE.md#deletion-history) · [was-infections](EVIDENCE.md#was-infections) · [was-mortality](EVIDENCE.md#was-mortality) · [caps-registry-serious](EVIDENCE.md#caps-registry-serious) · [fcas-registry-serious](EVIDENCE.md#fcas-registry-serious) · [ipi-alone-records](EVIDENCE.md#ipi-alone-records) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records) · [ema-safety](EVIDENCE.md#ema-safety) · [reach3-unspecified](EVIDENCE.md#reach3-unspecified) · [reach3-viral](EVIDENCE.md#reach3-viral)

Prior inventory · [P01-P4](INVENTORY.md#p01-p4), [P01-P10](INVENTORY.md#p01-p10), [P02-P11](INVENTORY.md#p02-p11), [P05-P5](INVENTORY.md#p05-p5), [P05-P7](INVENTORY.md#p05-p7), [P05-P11](INVENTORY.md#p05-p11), [P05-P13](INVENTORY.md#p05-p13), [P05-P14](INVENTORY.md#p05-p14), [P05-P15](INVENTORY.md#p05-p15)

<a id="read.seroconversion"></a>
### Seroconversion

*Host measurement · Atlas draft* · `read.seroconversion`

A change between two visits that meets a specified antibody criterion, such as crossing a threshold or achieving a fold rise.

**Distinguish** — A response criterion in a laboratory is different from a validated clinical correlate. The term also varies across studies.

Also indexed under · seroresponse

Questions · [Antibody measurements in Good syndrome](ATLAS.md#thymic-antibody) · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

Evidence · [sa-titers](EVIDENCE.md#sa-titers) · [flu-watch-serology](EVIDENCE.md#flu-watch-serology) · [bela-serum](EVIDENCE.md#bela-serum) · [clarity-serology](EVIDENCE.md#clarity-serology) · [rheum-conversion](EVIDENCE.md#rheum-conversion) · [good-response](EVIDENCE.md#good-response) · [thymic-response](EVIDENCE.md#thymic-response) · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-independent](EVIDENCE.md#sot-independent) · [sot-tran-response](EVIDENCE.md#sot-tran-response) · [recovac-new](EVIDENCE.md#recovac-new)

<a id="read.serum-trajectory"></a>
### Serum antibody trajectory

*Host measurement · Atlas draft* · `read.serum-trajectory`

The pattern of a defined serum antibody measurement over successive visits.

**Distinguish** — Use the same assay and reference visit to compare trajectories. The change in a titer does not identify how many cells have survived.

Evidence · [sps-course](EVIDENCE.md#sps-course) · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [rsv-serum-decay](EVIDENCE.md#rsv-serum-decay)

<a id="read.sba"></a>
### Serum bactericidal activity

*Host measurement · Atlas draft* · `read.sba`

The measured ability of serum antibodies with complement to support bacterial killing in a defined assay.

**Distinguish** — Titers depend on assay conditions and complement source. A laboratory threshold is distinct from a count of disease events.

Also indexed under · SBA · serum bactericidal antibody

Questions · [Recall and breakthrough illness](ATLAS.md#meningococcal-recall)

Evidence · [menc-child](EVIDENCE.md#menc-child) · [menc-adolescent](EVIDENCE.md#menc-adolescent) · [menc-recall](EVIDENCE.md#menc-recall)

<a id="read.creatinine"></a>
### Serum creatinine

*Host measurement · Atlas draft* · `read.creatinine`

A blood measurement influenced by kidney filtration, muscle mass and other factors. Change from a personal baseline can be informative.

**Distinguish** — An unchanged group median can conceal individual deterioration, and a single value does not identify the cause of injury.

Questions · [Organ injury during acute illness](ATLAS.md#kidney-injury)

Evidence · [graft-mild](EVIDENCE.md#graft-mild) · [graft-acute](EVIDENCE.md#graft-acute) · [graft-course](EVIDENCE.md#graft-course) · [falciparum-creatinine](EVIDENCE.md#falciparum-creatinine) · [falciparum-aki](EVIDENCE.md#falciparum-aki) · [knowlesi-creatinine](EVIDENCE.md#knowlesi-creatinine) · [knowlesi-aki](EVIDENCE.md#knowlesi-aki) · [sepsis-creatinine](EVIDENCE.md#sepsis-creatinine)

<a id="read.serum-cytokine"></a>
### Serum cytokine concentration

*Host measurement · Atlas draft* · `read.serum-cytokine`

Amount of a signaling protein in serum at a specified visit. A change can also be expressed relative to the original concentration.

**Distinguish** — Serum and plasma can differ even when collected during the same visit. A concentration in either fraction does not measure how much an isolated cell produces.

Also indexed under · Serum cytokine · Circulating cytokine in serum

Questions · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [adjuvant-signal](EVIDENCE.md#adjuvant-signal) · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [oulu-signals](EVIDENCE.md#oulu-signals) · [mott-serum](EVIDENCE.md#mott-serum) · [ema-marker](EVIDENCE.md#ema-marker)

<a id="hm.serum-immunoglobulin-concentration"></a>
### Serum immunoglobulin concentration

*Host measurement · First dictionary* · `hm.serum-immunoglobulin-concentration`

The concentration of total IgG, IgA or IgM in serum, without regard to antigen specificity or to whether the antibody is the person's own or from donors.

**Distinguish** — Binding antibody concentration; Own antibody production

Questions · [Antibody measurements in Good syndrome](ATLAS.md#thymic-antibody)

Evidence · [P05-P6](EVIDENCE.md#p05-p6) · [subclass-igg](EVIDENCE.md#subclass-igg) · [vienna-new](EVIDENCE.md#vienna-new) · [cll-serum](EVIDENCE.md#cll-serum) · [good-igg](EVIDENCE.md#good-igg)

Prior inventory · [P05-P2](INVENTORY.md#p05-p2), [P05-P5](INVENTORY.md#p05-p5), [P05-P6](INVENTORY.md#p05-p6), [P05-H6](INVENTORY.md#p05-h6), [P05-H8](INVENTORY.md#p05-h8)

<a id="read.neutralization"></a>
### Serum neutralizing activity

*Host measurement · Atlas draft* · `read.neutralization`

A functional measure of how strongly serum inhibits a defined biological interaction in a laboratory test.

**Distinguish** — A binding result alone cannot establish neutralization. The serum may contain passively supplied antibodies.

Also indexed under · Neutralizing antibody · Neutralisation · NAb

Questions · [Antibody response and inflammatory disease](ATLAS.md#methotrexate-response) · [Passive antibody in infancy](ATLAS.md#infant-antibody) · [Infancy and the next season](ATLAS.md#infant-seasons) · [When does the booster comparison start?](ATLAS.md#organ-booster) · [Antibody recall and repeat respiratory illness](ATLAS.md#rsv-memory) · [Antibody before and after illness](ATLAS.md#measles-paired)

Evidence · [rsv-neutralization](EVIDENCE.md#rsv-neutralization) · [matisse-transfer](EVIDENCE.md#matisse-transfer) · [matisse-maternal](EVIDENCE.md#matisse-maternal) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity) · [apeced-activity](EVIDENCE.md#apeced-activity) · [kilifi-activity](EVIDENCE.md#kilifi-activity) · [kilifi-recall](EVIDENCE.md#kilifi-recall) · [measles-before](EVIDENCE.md#measles-before) · [measles-donors](EVIDENCE.md#measles-donors) · [measles-pairs](EVIDENCE.md#measles-pairs) · [measles-convalescent](EVIDENCE.md#measles-convalescent) · [rsv-baseline-selection](EVIDENCE.md#rsv-baseline-selection) · [vroom-activity](EVIDENCE.md#vroom-activity) · [berlin-activity](EVIDENCE.md#berlin-activity) · [rheum-activity](EVIDENCE.md#rheum-activity) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary) · [sot-boost-later](EVIDENCE.md#sot-boost-later)

<a id="state.anemia"></a>
### Severe anemia during illness

*Immune state · Atlas draft* · `state.anemia`

A marked reduction in hemoglobin during illness, defined by a study threshold or clinical eligibility for transfusion.

**Distinguish** — Causes can coexist. A history of severe anemia does not specify iron deficiency, the mechanism of red cell loss or the presence of malaria.

Also indexed under · severe anaemia

Clinical settings · [Children returning home after severe illness](SETTINGS.md#postdischarge)

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

Evidence · [iron-markers](EVIDENCE.md#iron-markers) · [iron-hgb](EVIDENCE.md#iron-hgb) · [pdmc-hgb](EVIDENCE.md#pdmc-hgb) · [pdmc-status](EVIDENCE.md#pdmc-status) · [pdmc-events](EVIDENCE.md#pdmc-events) · [pdmc-periods](EVIDENCE.md#pdmc-periods) · [pdmc-malawi](EVIDENCE.md#pdmc-malawi)

<a id="is.severe-chronic-neutropenia"></a>
### Severe chronic neutropenia

*Immune state · First dictionary* · `is.severe-chronic-neutropenia`

A blood neutrophil count that stays, or cyclically falls, far below normal for months or longer, with causes grouped as congenital, cyclic or idiopathic. Sources set the count threshold and how it is confirmed.

**Distinguish** — Severe congenital neutropenia; neutropenia after chemotherapy

Also indexed under · SCN

Source wording · DALE1993-SCN-RCT: ANC below 0.5 × 10^9/L with recurrent infections, due to idiopathic, cyclic or congenital neutropenia \[P01-P1\] \| DALE1993-SCN-RCT: G-CSF label: ANC below 500/mm3 on three occasions in 6 months, or 5 consecutive days per cycle in cyclic neutropenia \[P01-H3\]

- Concept · [MONDO:1060264](https://purl.obolibrary.org/obo/MONDO_1060264) · severe chronic neutropenia (2026-12-01, checked 2026-12-27)

Clinical settings · [Congenital, cyclic and other chronic neutropenias](SETTINGS.md#neutropenia)

Questions · [Neutropenia over time](ATLAS.md#neutropenia-course)

Evidence · [P01-H2](EVIDENCE.md#p01-h2) · [P01-P1](EVIDENCE.md#p01-p1) · [dale-response](EVIDENCE.md#dale-response) · [dale-marrow](EVIDENCE.md#dale-marrow) · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [french-adults](EVIDENCE.md#french-adults)

Prior inventory · [P01-H1](INVENTORY.md#p01-h1), [P01-H2](INVENTORY.md#p01-h2), [P01-H3](INVENTORY.md#p01-h3), [P01-H4](INVENTORY.md#p01-h4), [P01-H5](INVENTORY.md#p01-h5), [P01-P1](INVENTORY.md#p01-p1), [P01-P2](INVENTORY.md#p01-p2), [P01-P3](INVENTORY.md#p01-p3), [P01-P7](INVENTORY.md#p01-p7), [P01-P10](INVENTORY.md#p01-p10)

<a id="state.scid"></a>
### Severe combined immunodeficiency

*Immune state · Atlas draft* · `state.scid`

A group of inborn disorders with profound defects of T-cell development or function and variable impairment of other immune cells.

**Distinguish** — A low T-cell screening result can also occur in other conditions.

Also indexed under · SCID

- Concept · [MONDO:0015974](https://purl.obolibrary.org/obo/MONDO_0015974) · severe combined immunodeficiency (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Combined immune deficiencies](CONDITIONS.md#dx-state.scid)

Clinical settings · [Severe combined immunodeficiency and congenital athymia](SETTINGS.md#tcell-development)

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution)

Evidence · [trec-screen](EVIDENCE.md#trec-screen) · [scid-rebuild](EVIDENCE.md#scid-rebuild) · [scid-survival](EVIDENCE.md#scid-survival) · [scid-diversity](EVIDENCE.md#scid-diversity) · [graft-repertoire](EVIDENCE.md#graft-repertoire) · [graft-late](EVIDENCE.md#graft-late)

<a id="is.severe-congenital-neutropenia"></a>
### Severe congenital neutropenia

*Immune state · First dictionary* · `is.severe-congenital-neutropenia`

Severe chronic neutropenia present from early life and caused by an inherited or newly arisen genetic defect of neutrophil production.

**Distinguish** — Cyclic neutropenia; Idiopathic or autoimmune chronic neutropenia; severe chronic neutropenia as a whole, which shares the abbreviation SCN

Broader concept · [Severe chronic neutropenia](#is.severe-chronic-neutropenia)

- Concept · [MONDO:0018542](https://purl.obolibrary.org/obo/MONDO_0018542) · severe congenital neutropenia (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Phagocyte number and function](CONDITIONS.md#dx-is.severe-congenital-neutropenia)

Clinical settings · [Congenital, cyclic and other chronic neutropenias](SETTINGS.md#neutropenia)

Evidence · [P01-H6](EVIDENCE.md#p01-h6) · [P01-P6](EVIDENCE.md#p01-p6) · [scnir-strata](EVIDENCE.md#scnir-strata) · [scnir-deaths](EVIDENCE.md#scnir-deaths) · [french-sepsis](EVIDENCE.md#french-sepsis) · [scn-plasma](EVIDENCE.md#scn-plasma) · [scn-exam](EVIDENCE.md#scn-exam) · [scn-dental](EVIDENCE.md#scn-dental)

Prior inventory · [P01-H5](INVENTORY.md#p01-h5), [P01-H6](INVENTORY.md#p01-h6), [P01-H7](INVENTORY.md#p01-h7), [P01-P6](INVENTORY.md#p01-p6), [P01-P7](INVENTORY.md#p01-p7), [P01-P8](INVENTORY.md#p01-p8), [P01-P9](INVENTORY.md#p01-p9), [P01-P11](INVENTORY.md#p01-p11)

<a id="ev.severe-malaria"></a>
### Severe malaria

*Clinical event · First dictionary* · `ev.severe-malaria`

Malaria with signs of severe illness or evidence of vital organ dysfunction. Sources differ on the criteria that count.

**Distinguish** — Uncomplicated malaria; hospital admission as a sign of organ dysfunction

Also indexed under · Severe malaria (trial); severe falciparum malaria (WHO)

Source wording · COSTOP: P. falciparum parasitaemia, no other obvious cause, and one or more listed criteria, one of which is hospital admission \[C2-O1\] \| WHO malaria terminology: "Acute falciparum malaria with signs of severe illness and/or evidence of vital organ dysfunction" \[page 21\]

Broader concept · [Malaria](#ev.malaria)

Questions · [Recovery after severe anemia](ATLAS.md#anemia-recovery)

Evidence · [rtss-severe](EVIDENCE.md#rtss-severe) · [iron-markers](EVIDENCE.md#iron-markers) · [iron-hgb](EVIDENCE.md#iron-hgb) · [pdmc-malawi](EVIDENCE.md#pdmc-malawi)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1)

<a id="v2.presentation"></a>
### Severity score at presentation

*Study distinction · Second dictionary* · `v2.presentation`

A blood expression score evaluated for contemporaneous severity in the named population.

**Distinguish** — Prospective prediction from a pre-illness biological measurement.

Evidence · [P06-C2](EVIDENCE.md#p06-c2) · [som-source-collection](EVIDENCE.md#som-source-collection)

Prior inventory · [P06-C1](INVENTORY.md#p06-c1), [P06-C2](INVENTORY.md#p06-c2)

<a id="state.sca"></a>
### Sickle cell anemia

*Immune state · Atlas draft* · `state.sca`

An inherited hemoglobin disorder in which splenic dysfunction can begin during infancy. The trials here specified their qualifying genotypes.

**Distinguish** — Age, prevention history, organ function and surgical removal of a spleen must be described separately.

Also indexed under · sickle cell anaemia · HbSS · SCA

- Broader category · [MONDO:0011382](https://purl.obolibrary.org/obo/MONDO_0011382) · sickle cell disease (2026-12-01, checked 2026-12-27) · This term names sickle cell anemia. The external code covers several sickling disorders.

Clinical settings · [Absent or impaired splenic function](SETTINGS.md#splenic)

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen) · [Prevention at different ages](ATLAS.md#spleen-prevention)

Evidence · [baby-imaging](EVIDENCE.md#baby-imaging) · [baby-filtration](EVIDENCE.md#baby-filtration) · [baby-change](EVIDENCE.md#baby-change) · [baby-sepsis](EVIDENCE.md#baby-sepsis) · [props-early](EVIDENCE.md#props-early) · [props-later](EVIDENCE.md#props-later) · [sickle-ipd](EVIDENCE.md#sickle-ipd)

<a id="read.ses-cd"></a>
### Simple Endoscopic Score for Crohn’s Disease

*Host measurement · Atlas draft* · `read.ses-cd`

A summary of visible changes across intestinal segments that incorporates ulcer size, ulcerated area, affected area and narrowing.

**Distinguish** — A proportional decline, a low final score and the disappearance of ulcers use different rules.

Also indexed under · SES-CD · Simple Endoscopic Score for Crohn disease

Questions · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy) · [What counts as mucosal healing?](ATLAS.md#crohn-monitoring)

Evidence · [seavue-scope](EVIDENCE.md#seavue-scope) · [stardust-response](EVIDENCE.md#stardust-response)

<a id="hm.single-cell-rna-expression"></a>
### Single-cell RNA expression

*Host measurement · First dictionary* · `hm.single-cell-rna-expression`

RNA counts per gene measured in individual cells by sequencing, which allows a response to be read separately in each cell type of a mixed sample.

**Distinguish** — Skin biopsy gene expression; Cytokine production by stimulated blood cells

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response) · [Variation across people](ATLAS.md#response-spread)

Evidence · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [prenatal-supply](EVIDENCE.md#prenatal-supply) · [airway-cell-map](EVIDENCE.md#airway-cell-map) · [tonsil-border](EVIDENCE.md#tonsil-border) · [thymus-epithelium](EVIDENCE.md#thymus-epithelium) · [plasma-geography](EVIDENCE.md#plasma-geography) · [human-wound-map](EVIDENCE.md#human-wound-map) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O1](INVENTORY.md#h1-o1), [H1-O2](INVENTORY.md#h1-o2), [H1-O3](INVENTORY.md#h1-o3), [H1-O4](INVENTORY.md#h1-o4)

<a id="da.singlet"></a>
### Singlet (genotype-assigned droplet)

*Design or analysis term · First dictionary* · `da.singlet`

A cell-containing droplet whose reads fit the genotype of a single donor, and which is therefore treated as one cell from that donor.

**Distinguish** — a verified single cell; Cell-containing droplet

Also indexed under · Cell-containing droplet; singlet

Source wording · KANG2018-SLE-PBMC-IFNB: a droplet whose reads fit one donor's genotype \[H1-O2\]

Evidence · [ifnb-cells](EVIDENCE.md#ifnb-cells)

Prior inventory · [H1-O2](INVENTORY.md#h1-o2)

<a id="og.sinusitis"></a>
### Sinusitis

*Organism or syndrome · First dictionary* · `og.sinusitis`

Infection or inflammation of the sinuses around the nose, counted as a clinical syndrome.

**Distinguish** — Upper respiratory tract infection

Questions · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara)

Evidence · [visara-sinus](EVIDENCE.md#visara-sinus)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P16](INVENTORY.md#p05-p16)

<a id="drug.sirolimus"></a>
### Sirolimus

*Perturbation · Atlas draft* · `drug.sirolimus`

An immunomodulatory agent studied here in inherited immune dysregulation, including changes in regulatory T-cell function during therapy.

**Distinguish** — Biological activity in an uncontrolled series does not establish comparative clinical benefit.

Also indexed under · rapamycin

- Ingredient · [RxNorm:35302](https://rxnav.nlm.nih.gov/REST/rxcui/35302/properties.json) · sirolimus (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.sirolimus)

Clinical settings · [Maintenance therapy and CMV after kidney transplantation](SETTINGS.md#organ-regimen)

Questions · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [A treatment name across three transplant studies](ATLAS.md#graft-regimen)

Evidence · [ipex-treatment](EVIDENCE.md#ipex-treatment) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [srl-antigen](EVIDENCE.md#srl-antigen) · [srl-recurrence](EVIDENCE.md#srl-recurrence)

<a id="state.sjogren"></a>
### Sjögren disease

*Immune state · Atlas draft* · `state.sjogren`

A systemic autoimmune disorder that often reduces secretion from salivary and lacrimal glands.

**Distinguish** — Dryness is a symptom with several possible causes. It can differ from a measured reduction in flow.

Also indexed under · Sjögren syndrome · Sjögren’s syndrome · Sjogren · primary Sjogren syndrome · sicca

- Concept · [MONDO:0010030](https://purl.obolibrary.org/obo/MONDO_0010030) · Sjogren syndrome (2026-12-01, checked 2026-12-27)

Clinical settings · [Sjögren disease and oral findings](SETTINGS.md#dry-mouth)

Questions · [Saliva and oral health](ATLAS.md#salivary-flow) · [Symptoms and gland function](ATLAS.md#gland-response)

Evidence · [saliva-flow](EVIDENCE.md#saliva-flow) · [saliva-tears](EVIDENCE.md#saliva-tears) · [saliva-carriage](EVIDENCE.md#saliva-carriage) · [saliva-disease](EVIDENCE.md#saliva-disease) · [tractiss-response](EVIDENCE.md#tractiss-response) · [tractiss-dryness](EVIDENCE.md#tractiss-dryness) · [tractiss-flow](EVIDENCE.md#tractiss-flow) · [tractiss-systemic](EVIDENCE.md#tractiss-systemic) · [tractiss-events](EVIDENCE.md#tractiss-events)

<a id="site.skin"></a>
### Skin

*Tissue or compartment · Atlas draft* · `site.skin`

A layered surface tissue. Water loss, blister fluid, biopsy findings and lesion histories sample different aspects of its function.

**Distinguish** — Intact, inflamed and experimentally injured skin have different baseline properties.

Also indexed under · Cutaneous · Epidermis

- Concept · [UBERON:0002097](https://purl.obolibrary.org/obo/UBERON_0002097) · skin of body (2026-11-05, checked 2026-12-27)

Questions · [Skin permeability](ATLAS.md#skin-barrier) · [Eczema in children and adolescents](ATLAS.md#child-eczema) · [Carriage and clinical disease](ATLAS.md#skin-carriage) · [Comparing eczema treatments](ATLAS.md#skin-comparators) · [Water loss, skin RNA and treated infections](ATLAS.md#skin-il13) · [Recruitment into tissue](ATLAS.md#cell-recruitment) · [Movement, blood counts and a changing history](ATLAS.md#adhesion-history) · [Local signals and cell arrival](ATLAS.md#local-signals) · [Persistence in skin](ATLAS.md#resident-cells) · [Wound repair](ATLAS.md#wound-repair) · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration) · [Skin circulation and clinical course](ATLAS.md#sepsis-perfusion) · [Resolving sterile inflammation](ATLAS.md#skin-resolution)

Evidence · [P03-H1](EVIDENCE.md#p03-h1) · [P03-P3](EVIDENCE.md#p03-p3) · [P03-P8](EVIDENCE.md#p03-p8) · [cold-symptoms](EVIDENCE.md#cold-symptoms) · [cold-sites](EVIDENCE.md#cold-sites) · [skin-neutrophils](EVIDENCE.md#skin-neutrophils) · [skin-monocytes](EVIDENCE.md#skin-monocytes) · [lad-skin](EVIDENCE.md#lad-skin) · [wound-program](EVIDENCE.md#wound-program) · [wound-time](EVIDENCE.md#wound-time) · [dermatitis-burden](EVIDENCE.md#dermatitis-burden) · [dermatitis-carriage](EVIDENCE.md#dermatitis-carriage) · [child-skin-infections](EVIDENCE.md#child-skin-infections) · [lad-india-skin](EVIDENCE.md#lad-india-skin) · [lad2-skin](EVIDENCE.md#lad2-skin) · [skin-eotaxin](EVIDENCE.md#skin-eotaxin) · [skin-eotaxin-receptor](EVIDENCE.md#skin-eotaxin-receptor) · [skin-ccl5](EVIDENCE.md#skin-ccl5) · [skin-remains](EVIDENCE.md#skin-remains) · [skin-series-infection](EVIDENCE.md#skin-series-infection) · [skin-origin](EVIDENCE.md#skin-origin) · [langerhans-recall](EVIDENCE.md#langerhans-recall) · [cross-skin](EVIDENCE.md#cross-skin) · [mhc-lineage](EVIDENCE.md#mhc-lineage) · [mhc-recognition](EVIDENCE.md#mhc-recognition) · [vitiligo-target](EVIDENCE.md#vitiligo-target) · [vitiligo-v1](EVIDENCE.md#vitiligo-v1) · [vitiligo-v2](EVIDENCE.md#vitiligo-v2) · [grass-other](EVIDENCE.md#grass-other) · [psoriasis-skin](EVIDENCE.md#psoriasis-skin) · [psoriasis-clear](EVIDENCE.md#psoriasis-clear) · [tb-screens](EVIDENCE.md#tb-screens) · [wound-cover](EVIDENCE.md#wound-cover) · [wound-age-skin](EVIDENCE.md#wound-age-skin) · [skin-time-course](EVIDENCE.md#skin-time-course) · [skin-volume](EVIDENCE.md#skin-volume) · [skin-age-clearance](EVIDENCE.md#skin-age-clearance) · [skin-age-uptake](EVIDENCE.md#skin-age-uptake) · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-return](EVIDENCE.md#mast-return) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis) · [mast-inducible](EVIDENCE.md#mast-inducible) · [lilac-skin](EVIDENCE.md#lilac-skin) · [lupus-sources](EVIDENCE.md#lupus-sources) · [ulcer-elastase](EVIDENCE.md#ulcer-elastase) · [ulcer-activity](EVIDENCE.md#ulcer-activity) · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic) · [epidermal-contact](EVIDENCE.md#epidermal-contact) · [epidermal-division](EVIDENCE.md#epidermal-division) · [epidermal-stain](EVIDENCE.md#epidermal-stain) · [human-wound-map](EVIDENCE.md#human-wound-map) · [peds-easi](EVIDENCE.md#peds-easi) · [adol-easi](EVIDENCE.md#adol-easi) · [adol-infections](EVIDENCE.md#adol-infections) · [peds-pooled](EVIDENCE.md#peds-pooled) · [peds-terms](EVIDENCE.md#peds-terms) · [peli-basal](EVIDENCE.md#peli-basal) · [peli-structure](EVIDENCE.md#peli-structure) · [peli-challenge](EVIDENCE.md#peli-challenge) · [peli-events](EVIDENCE.md#peli-events) · [bali-basal](EVIDENCE.md#bali-basal) · [bali-challenge](EVIDENCE.md#bali-challenge) · [adrn-intact](EVIDENCE.md#adrn-intact) · [adrn-curve](EVIDENCE.md#adrn-curve) · [explore-easi](EVIDENCE.md#explore-easi) · [explore-rna](EVIDENCE.md#explore-rna) · [explore-surface](EVIDENCE.md#explore-surface) · [explore-terms](EVIDENCE.md#explore-terms) · [bali-china](EVIDENCE.md#bali-china) · [barrier-active](EVIDENCE.md#barrier-active) · [barrier-granada](EVIDENCE.md#barrier-granada) · [ad-pool-coded](EVIDENCE.md#ad-pool-coded) · [ad-pool-composite](EVIDENCE.md#ad-pool-composite) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [ad-flg-history](EVIDENCE.md#ad-flg-history) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-records](EVIDENCE.md#ad-records) · [ad-meta-mono](EVIDENCE.md#ad-meta-mono) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight) · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition) · [skin-late-proteins](EVIDENCE.md#skin-late-proteins) · [gap-markers](EVIDENCE.md#gap-markers) · [oulu-barrier](EVIDENCE.md#oulu-barrier) · [oulu-intact](EVIDENCE.md#oulu-intact) · [oulu-flow](EVIDENCE.md#oulu-flow) · [oulu-stain](EVIDENCE.md#oulu-stain) · [oulu-signals](EVIDENCE.md#oulu-signals) · [oulu-local-course](EVIDENCE.md#oulu-local-course) · [oulu-collagen](EVIDENCE.md#oulu-collagen) · [epidermal-recovery](EVIDENCE.md#epidermal-recovery) · [perfused-knee](EVIDENCE.md#perfused-knee) · [perfused-arm](EVIDENCE.md#perfused-arm) · [flg-cohesion](EVIDENCE.md#flg-cohesion) · [flg-return](EVIDENCE.md#flg-return) · [tralo-tewl](EVIDENCE.md#tralo-tewl) · [tralo-transcript](EVIDENCE.md#tralo-transcript) · [tralo-skin](EVIDENCE.md#tralo-skin) · [tralo-eczema](EVIDENCE.md#tralo-eczema) · [skin-difference](EVIDENCE.md#skin-difference)

<a id="ev.skin-infection-coded-hlt"></a>
### Skin and soft tissue infections (coded high-level term)

*Clinical event · First dictionary* · `ev.skin-infection-coded-hlt`

Any adverse event whose preferred term falls under the coding-dictionary high-level term for skin structures and soft tissue infections.

**Distinguish** — Adjudicated skin infection

Also indexed under · Skin structures and soft tissue infections

Source wording · Adult seven-trial pool: any preferred term under that MedDRA high-level term (ESM Table E2) \[P03-P2\]

Broader concept · [Skin infection](#ev.skin-infection)

Questions · [Counting skin infection](ATLAS.md#skin-outcomes)

Evidence · [ad-pool-coded](EVIDENCE.md#ad-pool-coded)

Prior inventory · [P03-P2](INVENTORY.md#p03-p2)

<a id="hm.skin-biopsy-gene-expression"></a>
### Skin biopsy gene expression

*Host measurement · First dictionary* · `hm.skin-biopsy-gene-expression`

RNA levels in a skin biopsy, often summarized over a set of genes that differ between diseased and normal-appearing skin. A molecular readout of the tissue, not a physical measurement of the barrier.

**Distinguish** — Basal transepidermal water loss; Single-cell RNA expression

Questions · [Skin gene expression and clinical recovery](ATLAS.md#skin-transcripts) · [Water loss, skin RNA and treated infections](ATLAS.md#skin-il13)

Evidence · [cold-sites](EVIDENCE.md#cold-sites) · [psoriasis-skin](EVIDENCE.md#psoriasis-skin) · [explore-rna](EVIDENCE.md#explore-rna) · [tralo-transcript](EVIDENCE.md#tralo-transcript)

Prior inventory · [P03-H5](INVENTORY.md#p03-h5)

<a id="hm.skin-hydration"></a>
### Skin hydration

*Host measurement · First dictionary* · `hm.skin-hydration`

The water content of the outer layer of the skin, measured at the surface with a probe.

**Distinguish** — Basal transepidermal water loss

Evidence · [barrier-active](EVIDENCE.md#barrier-active)

Prior inventory · [P03-H9](INVENTORY.md#p03-h9)

<a id="ev.skin-infection"></a>
### Skin infection

*Clinical event · First dictionary* · `ev.skin-infection`

A clinical infection of the skin or soft tissue, however the source identifies it.

**Distinguish** — Staphylococcus aureus abundance on skin; Non-skin infections (by exclusion)

Evidence · [P03-P8](EVIDENCE.md#p03-p8) · [lad-skin](EVIDENCE.md#lad-skin) · [lad-india-skin](EVIDENCE.md#lad-india-skin) · [peds-terms](EVIDENCE.md#peds-terms) · [explore-terms](EVIDENCE.md#explore-terms) · [ad-pool-terms](EVIDENCE.md#ad-pool-terms) · [ad-flg-recurrence](EVIDENCE.md#ad-flg-recurrence) · [ad-bioday](EVIDENCE.md#ad-bioday) · [ad-records](EVIDENCE.md#ad-records) · [ad-meta-mono](EVIDENCE.md#ad-meta-mono) · [ad-meta-eight](EVIDENCE.md#ad-meta-eight) · [tralo-skin](EVIDENCE.md#tralo-skin)

Prior inventory · [P03-P8](INVENTORY.md#p03-p8), [P03-P10](INVENTORY.md#p03-p10), [P03-P11](INVENTORY.md#p03-p11), [P03-P12](INVENTORY.md#p03-p12), [P03-P13](INVENTORY.md#p03-p13), [P03-P14](INVENTORY.md#p03-p14), [P03-P16](INVENTORY.md#p03-p16), [P03-P17](INVENTORY.md#p03-p17), [P03-P18](INVENTORY.md#p03-p18)

<a id="read.allergy-test"></a>
### Skin test reactivity

*Host measurement · Atlas draft* · `read.allergy-test`

A measured local response to a small amount of allergen during diagnostic testing.

**Distinguish** — A positive response can occur in someone who tolerates exposure by another route.

Also indexed under · skin prick test · SPT

Questions · [Allergy, airflow and recorded illness](ATLAS.md#rhinitis-outcomes)

Evidence · [leap-negative](EVIDENCE.md#leap-negative) · [leap-positive](EVIDENCE.md#leap-positive) · [grass-other](EVIDENCE.md#grass-other) · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-return](EVIDENCE.md#mast-return) · [mast-dermatitis](EVIDENCE.md#mast-dermatitis) · [gap-markers](EVIDENCE.md#gap-markers)

<a id="site.enterocyte"></a>
### Small intestinal absorptive epithelium

*Tissue or compartment · Atlas draft* · `site.enterocyte`

The lining of the small bowel includes absorptive cells called enterocytes. Injury can alter both nutrient handling and barrier function.

**Distinguish** — An indirect marker of enterocyte mass does not measure passage of a particular organism.

Also indexed under · Enterocyte

- Broader category · [UBERON:0001902](https://purl.obolibrary.org/obo/UBERON_0001902) · epithelium of small intestine (2026-11-05, checked 2026-12-27) · The atlas focuses on the absorptive component of the epithelium.

Questions · [Intestinal injury during treatment](ATLAS.md#gut-injury)

Evidence · [gut-citrulline](EVIDENCE.md#gut-citrulline) · [gut-bloodstream](EVIDENCE.md#gut-bloodstream) · [bowel-epithelium](EVIDENCE.md#bowel-epithelium)

<a id="state.sot"></a>
### Solid organ transplantation

*Immune state · Atlas draft* · `state.sot`

Receipt of an organ such as a kidney, lung or liver. Studies may begin follow-up at transplant or later in care.

**Distinguish** — The organ, underlying disease, treatments and intensity of surveillance may all differ between groups.

Also indexed under · Solid organ recipient · SOT

Clinical settings · [Solid organ transplantation and respiratory illness](SETTINGS.md#organ)

Questions · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes) · [Antibodies against the graft](ATLAS.md#transplant-dsa) · [One trial, several CMV definitions](ATLAS.md#transplant-reporting) · [Vaccine responses after an organ transplant](ATLAS.md#organ-flu) · [When does the booster comparison start?](ATLAS.md#organ-booster) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [A cell count, a first response and recall](ATLAS.md#transplant-probes) · [Who returns for follow-up?](ATLAS.md#post-illness-selection)

Evidence · [ch-sot-burden](EVIDENCE.md#ch-sot-burden) · [ch-sot-people](EVIDENCE.md#ch-sot-people) · [ch-sot-icu](EVIDENCE.md#ch-sot-icu) · [ch-sot-deaths](EVIDENCE.md#ch-sot-deaths) · [sot-ha-response](EVIDENCE.md#sot-ha-response) · [sot-flu-any](EVIDENCE.md#sot-flu-any) · [sot-flu-symptoms](EVIDENCE.md#sot-flu-symptoms) · [sot-flu-screen](EVIDENCE.md#sot-flu-screen) · [sot-flu-admit](EVIDENCE.md#sot-flu-admit) · [sot-independent](EVIDENCE.md#sot-independent) · [sot-tran-response](EVIDENCE.md#sot-tran-response) · [sot-tran-threshold](EVIDENCE.md#sot-tran-threshold) · [sot-boost-primary](EVIDENCE.md#sot-boost-primary) · [sot-boost-later](EVIDENCE.md#sot-boost-later) · [sot-boost-illness](EVIDENCE.md#sot-boost-illness) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [srl-antigen](EVIDENCE.md#srl-antigen) · [srl-recurrence](EVIDENCE.md#srl-recurrence) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-courses](EVIDENCE.md#tac-courses) · [tac-cmv](EVIDENCE.md#tac-cmv) · [tac-use](EVIDENCE.md#tac-use) · [tac-mortality](EVIDENCE.md#tac-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths) · [amc-b](EVIDENCE.md#amc-b) · [amc-primary](EVIDENCE.md#amc-primary) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells) · [transform-dsa](EVIDENCE.md#transform-dsa) · [transform-new](EVIDENCE.md#transform-new) · [transform-on](EVIDENCE.md#transform-on) · [transform-stop](EVIDENCE.md#transform-stop) · [transform-all](EVIDENCE.md#transform-all) · [transform-bacterial](EVIDENCE.md#transform-bacterial) · [transform-fungal](EVIDENCE.md#transform-fungal) · [transform-viral](EVIDENCE.md#transform-viral) · [transform-cmv-ae](EVIDENCE.md#transform-cmv-ae) · [transform-cmv-form](EVIDENCE.md#transform-cmv-form) · [transform-syndrome](EVIDENCE.md#transform-syndrome) · [transform-biopsy](EVIDENCE.md#transform-biopsy) · [transform-bk-urine](EVIDENCE.md#transform-bk-urine) · [transform-bk-blood](EVIDENCE.md#transform-bk-blood) · [transform-bk-organ](EVIDENCE.md#transform-bk-organ) · [transform-cmv-term](EVIDENCE.md#transform-cmv-term) · [transform-cmv-signs](EVIDENCE.md#transform-cmv-signs) · [transform-cmv-syndrome](EVIDENCE.md#transform-cmv-syndrome) · [transform-bk-any](EVIDENCE.md#transform-bk-any) · [transform-bk-signs](EVIDENCE.md#transform-bk-signs)

<a id="is.solid-tumour-on-chemotherapy"></a>
### Solid tumour on chemotherapy

*Immune state · First dictionary* · `is.solid-tumour-on-chemotherapy`

A cancer of a solid organ in a person receiving cytotoxic chemotherapy, which lowers blood cell production and immune responses.

**Distinguish** — Haematological malignancy

Broader concept · [Malignancy](#is.malignancy)

Clinical settings · [Immune intervention during cancer care](SETTINGS.md#malignancy) · [Supportive care during chemotherapy for breast cancer](SETTINGS.md#chemotherapy)

Questions · [Supply during chemotherapy](ATLAS.md#chemotherapy-recovery) · [Counting fever during neutropenia](ATLAS.md#fever-comparators)

Evidence · [tc-grade4](EVIDENCE.md#tc-grade4) · [tc-febrile](EVIDENCE.md#tc-febrile) · [tc-admit](EVIDENCE.md#tc-admit) · [pal-sarcoma](EVIDENCE.md#pal-sarcoma) · [pal-pain](EVIDENCE.md#pal-pain) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [v212-cancer-illness](EVIDENCE.md#v212-cancer-illness) · [tc-hk-fever](EVIDENCE.md#tc-hk-fever) · [tc-hk-admit](EVIDENCE.md#tc-hk-admit) · [tc-charts](EVIDENCE.md#tc-charts)

Prior inventory · [P04-H8](INVENTORY.md#p04-h8)

<a id="read.somatic"></a>
### Somatic hypermutation

*Host measurement · Atlas draft* · `read.somatic`

Sequence changes acquired in antibody variable regions during B-cell responses. Measurements often use divergence from an inferred starting sequence.

**Distinguish** — Mutation number alone gives neither binding affinity nor proof of beneficial selection.

Also indexed under · SHM

Questions · [Class switching and selection](ATLAS.md#switch-selection)

Evidence · [switch-transcripts](EVIDENCE.md#switch-transcripts) · [node-evolution](EVIDENCE.md#node-evolution)

<a id="pt.graft-source"></a>
### Source of donor blood-forming cells

*Perturbation · Atlas draft* · `pt.graft-source`

Donated blood-forming cells can come from bone marrow, circulating blood or cord blood. A trial may compare sources.

**Distinguish** — Differences in graft composition, subsequent care and cell recovery cannot be separated by the source comparison alone.

Also indexed under · Graft source · Donor stem cell source

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.graft-source)

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic)

Questions · [Two sources of blood-forming cells](ATLAS.md#graft-source) · [Recovery years after transplantation](ATLAS.md#graft-survivors)

Evidence · [bmt0201-count](EVIDENCE.md#bmt0201-count) · [bmt0201-chronic](EVIDENCE.md#bmt0201-chronic) · [bmt0201-overall](EVIDENCE.md#bmt0201-overall) · [bmt0201-episodes](EVIDENCE.md#bmt0201-episodes) · [bmt0201-first](EVIDENCE.md#bmt0201-first) · [bmt0201-density](EVIDENCE.md#bmt0201-density) · [bmt0201-lineages](EVIDENCE.md#bmt0201-lineages) · [bmt0201-circles](EVIDENCE.md#bmt0201-circles) · [bmt0201-graft](EVIDENCE.md#bmt0201-graft) · [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [bmt0201-wellbeing](EVIDENCE.md#bmt0201-wellbeing) · [bmt0201-work](EVIDENCE.md#bmt0201-work) · [graft-early-cells](EVIDENCE.md#graft-early-cells) · [graft-early-function](EVIDENCE.md#graft-early-function) · [graft-early-illness](EVIDENCE.md#graft-early-illness)

<a id="read.spatial-transcripts"></a>
### Spatial gene expression

*Host measurement · Atlas draft* · `read.spatial-transcripts`

RNA abundance measured at known positions in a tissue section.

**Distinguish** — A position can contain several cells. Comparing RNA maps across time does not trace each migrating cell.

Also indexed under · Spatial transcriptomics

Evidence · [human-wound-map](EVIDENCE.md#human-wound-map)

<a id="design.spatial"></a>
### Spatial neighborhood

*Design or analysis term · Atlas draft* · `design.spatial`

A local group of cells or structures defined by positions in an image or a spatial expression map.

**Distinguish** — Proximity can suggest contact. Functional communication needs separate evidence.

Also indexed under · Colocalization · Co-localization

Evidence · [femur-map](EVIDENCE.md#femur-map) · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic) · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [epidermal-contact](EVIDENCE.md#epidermal-contact)

<a id="state.sad"></a>
### Specific antibody deficiency

*Immune state · Atlas draft* · `state.sad`

Impaired antibody responses to selected antigens despite preserved overall immunoglobulin concentrations in the classic presentation. Study criteria commonly include recurrent respiratory infections.

**Distinguish** — A single low measurement, an IgG subclass deficiency and loss of an initially measurable response are distinct findings.

Also indexed under · impaired polysaccharide responsiveness · SPAD · specific polysaccharide antibody deficiency

- Example · [MONDO:0019093](https://purl.obolibrary.org/obo/MONDO_0019093) · immunodeficiency due to selective anti-polysaccharide antibody deficiency (2026-12-01, checked 2026-12-27) · This identifier specifies impaired responses to polysaccharides. Study definitions and the antigens tested can differ.

IUIS 2026 · [Predominantly antibody deficiencies](CONDITIONS.md#dx-state.sad)

Clinical settings · [IgG subclass and specific antibody deficiencies](SETTINGS.md#subclasses)

Questions · [Specific antibody response and recurrent illness](ATLAS.md#subclass-response)

Evidence · [subclass-late](EVIDENCE.md#subclass-late) · [subclass-early](EVIDENCE.md#subclass-early) · [subclass-clinical](EVIDENCE.md#subclass-clinical) · [subclass-igg](EVIDENCE.md#subclass-igg) · [subclass-crossover](EVIDENCE.md#subclass-crossover) · [subclass-severe](EVIDENCE.md#subclass-severe)

<a id="read.spirometry"></a>
### Spirometry

*Host measurement · Atlas draft* · `read.spirometry`

Measurement of airflow and exhaled volume during respiratory maneuvers. FEV1 is the volume exhaled in the first second of a forced expiration. FVC is the forced vital capacity.

**Distinguish** — Airflow, vital capacity, airway anatomy and symptoms measure different aspects of respiratory health.

Also indexed under · FEV1 · FVC · forced expiratory volume

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb) · [Inflammation, survival and lung function](ATLAS.md#acute-survival)

Evidence · [blantyre-average](EVIDENCE.md#blantyre-average) · [blantyre-individual](EVIDENCE.md#blantyre-individual) · [metcovid-volume](EVIDENCE.md#metcovid-volume) · [cftr-volume](EVIDENCE.md#cftr-volume) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [cftr-correlation](EVIDENCE.md#cftr-correlation) · [pcd-ever](EVIDENCE.md#pcd-ever)

<a id="site.spleen"></a>
### Spleen

*Tissue or compartment · Atlas draft* · `site.spleen`

A lymphoid organ that samples circulating material. Tracer imaging can follow uptake and retention there.

**Distinguish** — A fall in the blood signal does not specify the organ receiving the material.

Also indexed under · Splenic

- Concept · [UBERON:0002106](https://purl.obolibrary.org/obo/UBERON_0002106) · spleen (2026-11-05, checked 2026-12-27)

Questions · [Immune complex handling](ATLAS.md#complex-clearance) · [Splenic filtration](ATLAS.md#splenic-filter) · [Antibody responses with an absent spleen](ATLAS.md#splenic-origins) · [Size and function of the spleen](ATLAS.md#infant-spleen) · [Prevention at different ages](ATLAS.md#spleen-prevention)

Evidence · [complex-spleen](EVIDENCE.md#complex-spleen) · [spleen-filter](EVIDENCE.md#spleen-filter) · [asplenia-sepsis](EVIDENCE.md#asplenia-sepsis) · [asplenia-children](EVIDENCE.md#asplenia-children) · [baby-imaging](EVIDENCE.md#baby-imaging) · [baby-filtration](EVIDENCE.md#baby-filtration) · [baby-change](EVIDENCE.md#baby-change) · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division) · [plasma-geography](EVIDENCE.md#plasma-geography) · [infant-memory-sites](EVIDENCE.md#infant-memory-sites) · [infant-treg-sites](EVIDENCE.md#infant-treg-sites) · [infant-treg-activity](EVIDENCE.md#infant-treg-activity) · [childhood-lineage](EVIDENCE.md#childhood-lineage) · [spleen-hib-all](EVIDENCE.md#spleen-hib-all) · [spleen-hib-birth](EVIDENCE.md#spleen-hib-birth) · [spleen-hib-surgery](EVIDENCE.md#spleen-hib-surgery) · [spleen-hib-infant](EVIDENCE.md#spleen-hib-infant) · [spleen-ica-history](EVIDENCE.md#spleen-ica-history)

<a id="site.splenic-marginal"></a>
### Splenic marginal zone

*Tissue or compartment · Atlas draft* · `site.splenic-marginal`

A region surrounding follicles in the human spleen, containing specialized B-cell populations.

**Distinguish** — The location is defined anatomically. Cells assigned a similar phenotype in blood need not occupy that region.

Also indexed under · Marginal zone of spleen

- Concept · [UBERON:0001251](https://purl.obolibrary.org/obo/UBERON_0001251) · marginal zone of spleen (2026-11-05, checked 2026-12-27)

Evidence · [spleen-switch](EVIDENCE.md#spleen-switch) · [spleen-division](EVIDENCE.md#spleen-division)

<a id="site.red-pulp"></a>
### Splenic red pulp

*Tissue or compartment · Atlas draft* · `site.red-pulp`

The region of the spleen through which blood cells pass and where macrophages encounter circulating material.

**Distinguish** — Red pulp filtration and lymphocyte responses in or around follicles are distinct functions.

Also indexed under · Red pulp

- Concept · [UBERON:0001250](https://purl.obolibrary.org/obo/UBERON_0001250) · red pulp of spleen (2026-11-05, checked 2026-12-27)

Evidence · [macrophage-sites](EVIDENCE.md#macrophage-sites)

<a id="read.splenic-retention"></a>
### Splenic retention

*Host measurement · Atlas draft* · `read.splenic-retention`

The fraction of cells or tracer held in the spleen over an observation interval.

**Distinguish** — Check whether the reference is all material initially available or only what the spleen had already taken up.

Evidence · [complex-spleen](EVIDENCE.md#complex-spleen) · [spleen-filter](EVIDENCE.md#spleen-filter)

<a id="read.spleen"></a>
### Splenic tracer uptake

*Host measurement · Atlas draft* · `read.spleen`

Accumulation of a circulating tracer in the spleen compared with a reference area or score.

**Distinguish** — Uptake, ultrasound volume and the removal of red cell inclusions measure partly different properties.

Also indexed under · liver-spleen scan

Questions · [Size and function of the spleen](ATLAS.md#infant-spleen)

Evidence · [baby-imaging](EVIDENCE.md#baby-imaging) · [baby-filtration](EVIDENCE.md#baby-filtration) · [baby-change](EVIDENCE.md#baby-change)

<a id="og.staphylococcus-aureus"></a>
### Staphylococcus aureus

*Organism or syndrome · First dictionary* · `og.staphylococcus-aureus`

A Gram-positive bacterium that colonizes the skin and nose and causes skin, soft tissue and invasive infections.

**Distinguish** — Staphylococcus aureus abundance on skin

Questions · [Carriage and clinical disease](ATLAS.md#skin-carriage)

Evidence · [dermatitis-burden](EVIDENCE.md#dermatitis-burden) · [dermatitis-carriage](EVIDENCE.md#dermatitis-carriage) · [iowa-detection](EVIDENCE.md#iowa-detection) · [explore-surface](EVIDENCE.md#explore-surface)

Prior inventory · [H2-O1](INVENTORY.md#h2-o1), [P01-H6](INVENTORY.md#p01-h6), [P01-P4](INVENTORY.md#p01-p4), [P03-H4](INVENTORY.md#p03-h4), [P03-H6](INVENTORY.md#p03-h6)

<a id="hm.s-aureus-abundance"></a>
### Staphylococcus aureus abundance on skin

*Host measurement · First dictionary* · `hm.s-aureus-abundance`

The amount of Staphylococcus aureus on a skin swab, measured by a quantitative molecular or culture method. A measure of colonization, not a diagnosis of infection.

**Distinguish** — Skin infection; Organism-confirmed infection

Also indexed under · \*S. aureus\* abundance

Source wording · ADRN-09: femA qPCR signal on a skin swab, in relative colony-forming units per cm² \[P03-H4\]

Evidence · [dermatitis-burden](EVIDENCE.md#dermatitis-burden) · [explore-surface](EVIDENCE.md#explore-surface)

Prior inventory · [P03-H4](INVENTORY.md#p03-h4), [P03-H6](INVENTORY.md#p03-h6)

<a id="is.after-allogeneic-hsct"></a>
### State after allogeneic stem cell transplantation

*Immune state · First dictionary* · `is.after-allogeneic-hsct`

The state after a person receives haematopoietic stem cells from a donor; immunity rebuilds from donor cells, and immunosuppression or graft-versus-host disease can add to the deficit.

**Distinguish** — State after autologous stem cell transplantation

Also indexed under · Allo-HCT · Allogeneic stem cell transplant

Broader concept · [State after haematopoietic stem cell transplantation](#is.after-hsct)

Clinical settings · [Wiskott–Aldrich syndrome before and after transplant](SETTINGS.md#wiskott) · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic) · [CMV follow-up after donor cell transplantation](SETTINGS.md#hct-cmv) · [Early preventive care after transplantation](SETTINGS.md#hct-prevent) · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood) · [Tracking T-cell clones](ATLAS.md#tracking-clones) · [Natural killer cell recovery](ATLAS.md#nk-recovery) · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

Evidence · [nk-lysis](EVIDENCE.md#nk-lysis) · [nk-release](EVIDENCE.md#nk-release) · [nk-cytokine](EVIDENCE.md#nk-cytokine) · [graft-infection](EVIDENCE.md#graft-infection) · [scid-rebuild](EVIDENCE.md#scid-rebuild) · [scid-survival](EVIDENCE.md#scid-survival) · [scid-diversity](EVIDENCE.md#scid-diversity) · [skin-origin](EVIDENCE.md#skin-origin) · [cmv-treatment-use](EVIDENCE.md#cmv-treatment-use) · [cmv-transfer-timing](EVIDENCE.md#cmv-transfer-timing) · [hct-recall-cells](EVIDENCE.md#hct-recall-cells) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [hct-pneumococcus](EVIDENCE.md#hct-pneumococcus) · [hct-ipd](EVIDENCE.md#hct-ipd) · [sickle-ipd](EVIDENCE.md#sickle-ipd) · [ipex-transplant](EVIDENCE.md#ipex-transplant) · [graft-cmv-events](EVIDENCE.md#graft-cmv-events) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [graft-cmv-diversity](EVIDENCE.md#graft-cmv-diversity) · [cord-neutrophils](EVIDENCE.md#cord-neutrophils) · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [cord-infection](EVIDENCE.md#cord-infection) · [zoe-donor](EVIDENCE.md#zoe-donor) · [ig-meta-transplant](EVIDENCE.md#ig-meta-transplant) · [park-ifd](EVIDENCE.md#park-ifd) · [marrow-anc](EVIDENCE.md#marrow-anc) · [marrow-fever](EVIDENCE.md#marrow-fever) · [marrow-antibiotics](EVIDENCE.md#marrow-antibiotics) · [wan-fungal](EVIDENCE.md#wan-fungal) · [wan-mortality](EVIDENCE.md#wan-mortality) · [c1q-recovery](EVIDENCE.md#c1q-recovery) · [c1q-early](EVIDENCE.md#c1q-early) · [was-mortality](EVIDENCE.md#was-mortality) · [was-chimerism](EVIDENCE.md#was-chimerism) · [was-platelets](EVIDENCE.md#was-platelets) · [was-post-autoimmune](EVIDENCE.md#was-post-autoimmune) · [elane-graft-count](EVIDENCE.md#elane-graft-count) · [elane-graft-course](EVIDENCE.md#elane-graft-course)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [P04-P11](INVENTORY.md#p04-p11)

<a id="is.after-autologous-hsct"></a>
### State after autologous stem cell transplantation

*Immune state · First dictionary* · `is.after-autologous-hsct`

The state after a person receives their own stored haematopoietic stem cells following high-dose treatment, usually for a malignancy.

**Distinguish** — State after allogeneic stem cell transplantation

Also indexed under · Auto-HSCT · Autologous stem cell transplant

Broader concept · [State after haematopoietic stem cell transplantation](#is.after-hsct)

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic) · [Early preventive care after transplantation](SETTINGS.md#hct-prevent) · [Mucosal injury during intensive treatment](SETTINGS.md#conditioning) · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Questions · [Recall after transplantation](ATLAS.md#zoster-recall)

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [P04-P1](EVIDENCE.md#p04-p1) · [P04-H6](EVIDENCE.md#p04-h6) · [P04-H7](EVIDENCE.md#p04-h7) · [P04-P10](EVIDENCE.md#p04-p10) · [gut-citrulline](EVIDENCE.md#gut-citrulline) · [gut-bloodstream](EVIDENCE.md#gut-bloodstream) · [pal-severe](EVIDENCE.md#pal-severe) · [pal-days](EVIDENCE.md#pal-days) · [pal-among](EVIDENCE.md#pal-among) · [pal-myeloma](EVIDENCE.md#pal-myeloma) · [pal-fever](EVIDENCE.md#pal-fever) · [adult-rte](EVIDENCE.md#adult-rte) · [adult-fever](EVIDENCE.md#adult-fever) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [adult-overlap](EVIDENCE.md#adult-overlap) · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-review](EVIDENCE.md#zoe-review) · [zoe-neuralgia](EVIDENCE.md#zoe-neuralgia) · [zoe-admissions](EVIDENCE.md#zoe-admissions) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-serious](EVIDENCE.md#zoe-serious) · [zoe-course](EVIDENCE.md#zoe-course) · [transplant-early](EVIDENCE.md#transplant-early) · [transplant-early-igg](EVIDENCE.md#transplant-early-igg) · [v212-titre](EVIDENCE.md#v212-titre) · [v212-spots](EVIDENCE.md#v212-spots) · [v212-zoster](EVIDENCE.md#v212-zoster) · [park-ifd](EVIDENCE.md#park-ifd)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [P04-P1](INVENTORY.md#p04-p1), [P04-P2](INVENTORY.md#p04-p2), [P04-P3](INVENTORY.md#p04-p3), [P04-P4](INVENTORY.md#p04-p4), [P04-P5](INVENTORY.md#p04-p5), [P04-P6](INVENTORY.md#p04-p6), [P04-P7](INVENTORY.md#p04-p7), [P04-P8](INVENTORY.md#p04-p8), [P04-P9](INVENTORY.md#p04-p9), [P04-P10](INVENTORY.md#p04-p10), [P04-H1](INVENTORY.md#p04-h1), [P04-H2](INVENTORY.md#p04-h2), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4), [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H7](INVENTORY.md#p04-h7), [P04-H9](INVENTORY.md#p04-h9), [P04-H10](INVENTORY.md#p04-h10)

<a id="is.after-hsct"></a>
### State after haematopoietic stem cell transplantation

*Immune state · First dictionary* · `is.after-hsct`

The period after a person's blood-forming system has been rebuilt from infused stem cells following conditioning treatment, while immune cell populations and immune memory recover.

**Distinguish** — solid organ transplantation

Also indexed under · HSCT · Hematopoietic stem cell transplantation

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic) · [Early preventive care after transplantation](SETTINGS.md#hct-prevent) · [Vaccination during recovery from transplantation](SETTINGS.md#hct-vaccination)

Questions · [A blood response and an oral test](ATLAS.md#fanconi-antibodies)

Evidence · [bmt-proliferation](EVIDENCE.md#bmt-proliferation) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [park-ifd](EVIDENCE.md#park-ifd) · [park-switch](EVIDENCE.md#park-switch) · [park-survival](EVIDENCE.md#park-survival) · [lenograstim-anc](EVIDENCE.md#lenograstim-anc) · [lenograstim-illness](EVIDENCE.md#lenograstim-illness) · [fa-titer-prior](EVIDENCE.md#fa-titer-prior) · [fa-oral-titer](EVIDENCE.md#fa-oral-titer)

Prior inventory · [C1-O1](INVENTORY.md#c1-o1), [C1-O2](INVENTORY.md#c1-o2), [P04-H11](INVENTORY.md#p04-h11)

<a id="v2.cell-response"></a>
### Stimulated blood-cell IL-1β response

*Study distinction · Second dictionary* · `v2.cell-response`

Protein output from a mixed blood-cell preparation under the assay comparison.

**Distinguish** — Plasma concentration, a particular cell of origin or a blood RNA score.

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [flu27-later](EVIDENCE.md#flu27-later)

Prior inventory · [P06-H2](INVENTORY.md#p06-h2), [P06-H5](INVENTORY.md#p06-h5)

<a id="read.cpeptide"></a>
### Stimulated C-peptide

*Host measurement · Atlas draft* · `read.cpeptide`

A peptide released when the body makes insulin. Its response during a metabolic test provides evidence of residual beta-cell secretion.

**Distinguish** — Preserved secretion is an organ outcome and does not in itself demonstrate restoration of self-tolerance.

Also indexed under · C peptide

Questions · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

Evidence · [newdiabetes-cpeptide](EVIDENCE.md#newdiabetes-cpeptide)

<a id="read.challenge-output"></a>
### Stimulated cytokine output

*Host measurement · Atlas draft* · `read.challenge-output`

The amount of a mediator released by sampled cells in response to a defined signal.

**Distinguish** — Output can change because of cell numbers, prior state, sample type and assay timing. It does not uniquely identify the sensor.

Also indexed under · functional stimulation

Questions · [Blood responses in critical illness](ATLAS.md#blood-responsiveness) · [Changing innate responsiveness](ATLAS.md#trained-responses)

Evidence · [sepsis-output](EVIDENCE.md#sepsis-output) · [icu-output](EVIDENCE.md#icu-output) · [resection-tnf](EVIDENCE.md#resection-tnf) · [resection-il6](EVIDENCE.md#resection-il6) · [urate-protein](EVIDENCE.md#urate-protein) · [activate-immune](EVIDENCE.md#activate-immune) · [bcg-responses](EVIDENCE.md#bcg-responses) · [neonatal-stimulus](EVIDENCE.md#neonatal-stimulus) · [neonatal-rsv](EVIDENCE.md#neonatal-rsv) · [mott-output](EVIDENCE.md#mott-output) · [mott-day](EVIDENCE.md#mott-day)

<a id="read.enteric"></a>
### Stool markers of mucosal inflammation

*Host measurement · Atlas draft* · `read.enteric`

Concentrations of markers such as myeloperoxidase or neopterin in stool, used to characterize intestinal inflammatory activity.

**Distinguish** — The markers capture different biological processes. They do not measure the same thing as intestinal permeability or clinical illness.

Also indexed under · neopterin · fecal myeloperoxidase

Questions · [Mucosal health and childhood growth](ATLAS.md#enteric-growth)

Evidence · [wash-early](EVIDENCE.md#wash-early) · [wash-late](EVIDENCE.md#wash-late)

<a id="cell.stromal"></a>
### Stromal cell

*Cell or cell state · Atlas draft* · `cell.stromal`

A cell of the supporting tissue of an organ. Stromal populations can organize local spaces and supply signals to neighboring cells.

**Distinguish** — The label covers several populations and its boundaries depend on the organ and study.

- Concept · [CL:0000499](https://purl.obolibrary.org/obo/CL_0000499) · stromal cell (2026-12-22, checked 2026-12-27)

Evidence · [femur-map](EVIDENCE.md#femur-map) · [airway-cell-map](EVIDENCE.md#airway-cell-map)

<a id="pt.case-management"></a>
### Structured post-discharge care

*Perturbation · Atlas draft* · `pt.case-management`

Planned support after hospitalization, which can include primary care coordination and follow-up of symptoms.

**Distinguish** — Programs may combine several interventions. The effect of offering a program differs from the effect of each component.

Study comparisons · [Supportive care, activity and environment](INTERVENTIONS.md#tx-pt.case-management)

Questions · [Specific symptoms and global health](ATLAS.md#sepsis-aftercare)

Evidence · [smooth-primary](EVIDENCE.md#smooth-primary) · [smooth-late](EVIDENCE.md#smooth-late)

<a id="event.cmv-mixed"></a>
### Study-defined CMV disease including antigenemia

*Clinical event · Atlas draft* · `event.cmv-mixed`

An endpoint that permits either a biopsy finding or a blood antigen criterion to qualify as CMV disease.

**Distinguish** — An event can qualify on laboratory grounds alone. Clinical illness or tissue invasion cannot be inferred for each case.

Also indexed under · CMV disease including laboratory events

Questions · [Blood testing after lung transplantation](ATLAS.md#lung-cmv)

Evidence · [lung-mixed-cmv](EVIDENCE.md#lung-mixed-cmv)

<a id="ev.subclinical-reactivation"></a>
### Subclinical reactivation (detection only)

*Clinical event · First dictionary* · `ev.subclinical-reactivation`

A latent organism found active again by a test on a sample, in a person without symptoms of the disease it causes. Detection, not disease.

**Distinguish** — Reactivation of a latent infection; Herpes zoster; Organism detection without clinical criteria; a newly acquired infection

Also indexed under · Reactivation

Source wording · Wilson 1992: subclinical VZV viraemia by polymerase chain reaction on blood mononuclear cells \[P04-H11\]

Broader concept · [Reactivation of a latent infection](#ev.reactivation)

Questions · [Timing of reactivation](ATLAS.md#zoster-order)

Evidence · [bmt-reactivation](EVIDENCE.md#bmt-reactivation)

Prior inventory · [P04-H11](INVENTORY.md#p04-h11)

<a id="ev.submicroscopic-malaria-infection"></a>
### Submicroscopic malaria infection

*Clinical event · First dictionary* · `ev.submicroscopic-malaria-infection`

A blood-stage malaria infection of such low density that conventional microscopy does not detect it.

**Distinguish** — absence of infection when a slide is negative; Asymptomatic parasitaemia

Also indexed under · Asymptomatic parasitaemia; submicroscopic infection (WHO)

Source wording · WHO malaria terminology: "Low-density blood-stage malaria infections that are not detected by conventional microscopy" \[page 14\]

Broader concept · [Organism detection without clinical criteria](#ev.organism-detection)

<a id="fn.thymic-output"></a>
### Supply newly formed T cells

*Function · Atlas draft* · `fn.thymic-output`

Support development and release of new T cells from the thymus into the peripheral pool.

**Distinguish** — Expansion of existing cells can restore a blood count without the same repertoire or developmental history.

Broader concept · [F01](ATLAS.md#f01)

- Related process · [GO:0033077](https://www.ebi.ac.uk/QuickGO/term/GO:0033077) · T cell differentiation in thymus (2026-07-26, checked 2026-12-27) · T cells can differentiate in the thymus before they appear in the circulation.

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [New T cells and survival](ATLAS.md#thymus-replacement) · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal) · [Thymic output after early surgery](ATLAS.md#thymic-selection)

Evidence · [trec-screen](EVIDENCE.md#trec-screen) · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-illness](EVIDENCE.md#thymus-illness) · [thymus-survival](EVIDENCE.md#thymus-survival) · [thymus-early-deaths](EVIDENCE.md#thymus-early-deaths) · [thymus-age](EVIDENCE.md#thymus-age) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [thymus-europe-deaths](EVIDENCE.md#thymus-europe-deaths) · [adult-rte](EVIDENCE.md#adult-rte) · [adult-fever](EVIDENCE.md#adult-fever) · [adult-thymus](EVIDENCE.md#adult-thymus) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers)

<a id="read.inhibit"></a>
### Suppressive function

*Host measurement · Atlas draft* · `read.inhibit`

The measured reduction in activation of a responding cell population in the presence of a candidate regulatory population.

**Distinguish** — The result can reflect both the regulatory cell and the responsiveness of the cell being regulated.

Also indexed under · suppression assay

Questions · [Counting regulatory cells and testing function](ATLAS.md#regulatory-function) · [Regulation during critical illness](ATLAS.md#regulation-in-icu) · [When a higher count includes regulatory cells](ATLAS.md#expansion-regulation)

Evidence · [ipex-suppression](EVIDENCE.md#ipex-suppression) · [ipex-treatment](EVIDENCE.md#ipex-treatment) · [il2-selected](EVIDENCE.md#il2-selected) · [il2-functional](EVIDENCE.md#il2-functional) · [icu-myeloid-assay](EVIDENCE.md#icu-myeloid-assay)

<a id="read.surface-expression"></a>
### Surface expression of a leukocyte protein

*Host measurement · Atlas draft* · `read.surface-expression`

A measure of protein detected on the outside of specified cells. The result may be a fraction of cells or an amount expressed relative to a reference.

**Distinguish** — Check the unit and reference group. Neither percentage alone establishes how the cell moves through tissue.

Also indexed under · Surface marker expression

Questions · [Adhesion markers after treatment](ATLAS.md#adhesion-restoration)

Evidence · [lad-cd18](EVIDENCE.md#lad-cd18) · [lad-cd11a](EVIDENCE.md#lad-cd11a)

<a id="design.surrogate"></a>
### Surrogate endpoint

*Design or analysis term · Atlas draft* · `design.surrogate`

A measurement used in place of the outcome of interest to estimate an intervention’s effect in a defined setting.

**Distinguish** — A person-level association with disease does not establish that the measure captures the treatment effect on disease. That requires separate evidence.

Also indexed under · Surrogacy · Surrogate outcome

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

Evidence · [varicella-marker](EVIDENCE.md#varicella-marker)

<a id="ev.suspected-infection"></a>
### Suspected infection

*Clinical event · Atlas draft* · `ev.suspected-infection`

An event considered possibly infectious under a study’s reporting criteria, without requiring confirmation.

**Distinguish** — Fever, use of medication or a decision to test may have other causes.

Evidence · [caps-suspected](EVIDENCE.md#caps-suspected)

<a id="event.clinical-stability"></a>
### Sustained clinical stability

*Clinical event · Atlas draft* · `event.clinical-stability`

The first period during which a patient meets the study’s clinical criteria continuously for the required interval.

**Distinguish** — A trial can measure time to this event. Stable vital signs and recovery of daily activities can occur at different times.

Evidence · [step-stable](EVIDENCE.md#step-stable)

<a id="read.sweat"></a>
### Sweat chloride concentration

*Host measurement · Atlas draft* · `read.sweat`

Chloride in sweat, used in cystic fibrosis research to assess a physiological effect of altered epithelial ion transport.

**Distinguish** — The test samples sweat ducts. Lung mucus transport and respiratory symptoms are separate measurements.

Questions · [Epithelial ion transport and breathing](ATLAS.md#airway-hydration)

Evidence · [cftr-sweat](EVIDENCE.md#cftr-sweat) · [cftr-nasal](EVIDENCE.md#cftr-nasal) · [cftr-correlation](EVIDENCE.md#cftr-correlation)

<a id="da.symptom-led-ascertainment"></a>
### Symptom-led (passive) case ascertainment

*Design or analysis term · First dictionary* · `da.symptom-led-ascertainment`

Finding cases only when a person's symptoms prompt a test or a visit to a health service. Infections without symptoms are missed, so a rate differs in meaning from one obtained by scheduled testing.

**Distinguish** — Scheduled testing; Testing at hospital admission; reports from other clinics

Also indexed under · Passive case detection (WHO) · Scheduled and symptom-led testing

Source wording · Dalal 2023 Boston cohort: tests for acute or worsening symptoms \[P02-P5\] \| WHO malaria terminology: passive case detection: among patients who, "on their own initiative, visit health services for diagnosis and treatment, usually for a febrile illness" \[page 9\] \| COSTOP: the trial combined scheduled slides with sick visits \[C2-O1\]

Evidence · [canada-influenza](EVIDENCE.md#canada-influenza) · [clinic-influenza](EVIDENCE.md#clinic-influenza)

Prior inventory · [C2-O1](INVENTORY.md#c2-o1), [P02-P5](INVENTORY.md#p02-p5)

<a id="event.infant-lri"></a>
### Symptomatic RSV lower respiratory infection in infancy

*Clinical event · Atlas draft* · `event.infant-lri`

An infant illness classified using symptoms and laboratory evidence of respiratory syncytial virus according to the study definition.

**Distinguish** — The combination of symptoms and detection is more specific than counting colds. Definitions of lower respiratory involvement can differ.

Also indexed under · Infant RSV LRTI

Questions · [Signals in early infancy](ATLAS.md#neonatal-response)

Evidence · [matisse-severe-90](EVIDENCE.md#matisse-severe-90) · [matisse-severe-180](EVIDENCE.md#matisse-severe-180) · [matisse-primary](EVIDENCE.md#matisse-primary) · [matisse-primary-severe](EVIDENCE.md#matisse-primary-severe) · [neonatal-rsv](EVIDENCE.md#neonatal-rsv)

<a id="read.challenge-illness"></a>
### Symptoms after controlled exposure

*Host measurement · Atlas draft* · `read.challenge-illness`

A symptom-defined response following assigned exposure, with detection assessed by the study’s own criteria.

**Distinguish** — A fraction among all exposed people differs from the fraction among those with a positive test. Neither is an estimate from routine community exposure.

Evidence · [rsv-challenge-illness](EVIDENCE.md#rsv-challenge-illness) · [flu27-groups](EVIDENCE.md#flu27-groups)

<a id="v2.symptom-subset"></a>
### Symptoms among infected participants

*Study distinction · Second dictionary* · `v2.symptom-subset`

Study-defined symptomatic status restricted to infected volunteers with the required measurement.

**Distinguish** — Acquisition in all exposed people or hospitalization after natural exposure.

Evidence · [P06-H2](EVIDENCE.md#p06-h2) · [flu27-groups](EVIDENCE.md#flu27-groups) · [flu27-later](EVIDENCE.md#flu27-later)

Prior inventory · [P06-H1](INVENTORY.md#p06-h1), [P06-H2](INVENTORY.md#p06-h2), [P06-H5](INVENTORY.md#p06-h5)

<a id="read.gvhd-symptoms"></a>
### Symptoms of chronic graft-versus-host disease

*Host measurement · Atlas draft* · `read.gvhd-symptoms`

The recipient’s report of symptoms associated with chronic graft-versus-host disease. On the Lee scale a lower score means less symptom burden.

**Distinguish** — The symptom score differs from the clinician’s diagnosis and from an overall assessment of quality of life.

Also indexed under · Lee chronic GVHD symptom scale · Chronic GVHD symptom burden

Questions · [Whose assessment, and which visit?](ATLAS.md#chronic-gvhd) · [Recovery years after transplantation](ATLAS.md#graft-survivors)

Evidence · [bmt0201-symptoms](EVIDENCE.md#bmt0201-symptoms) · [reach3-lee](EVIDENCE.md#reach3-lee) · [reach3-lee-any](EVIDENCE.md#reach3-lee-any)

<a id="da.synthetic-replicate"></a>
### Synthetic replicate

*Design or analysis term · First dictionary* · `da.synthetic-replicate`

A random subsample of one person's cells of one type, with counts summed into one profile, made to estimate variation within a single sample.

**Distinguish** — a second sample from the same person; a second person; Biological replicate (a person)

Source wording · KANG2018-SLE-PBMC-IFNB: a random subsample of one person's cells of one type, with counts summed into one profile \[H1-O4\]

Evidence · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O4](INVENTORY.md#h1-o4)

<a id="read.essdai"></a>
### Systemic activity in Sjögren disease

*Host measurement · Atlas draft* · `read.essdai`

The EULAR Sjögren’s Syndrome Disease Activity Index combines clinical assessments across organ and laboratory domains.

**Distinguish** — A systemic activity score, the measured output of a gland and the symptoms a patient reports answer separate questions.

Also indexed under · ESSDAI · EULAR Sjögren’s Syndrome Disease Activity Index

Questions · [Symptoms and gland function](ATLAS.md#gland-response)

Evidence · [tractiss-systemic](EVIDENCE.md#tractiss-systemic)

<a id="pt.systemic-steroid"></a>
### Systemic glucocorticoid therapy

*Perturbation · Atlas draft* · `pt.systemic-steroid`

Treatment with a glucocorticoid acting throughout the body. These drugs can change symptoms, immune measurements and infection ascertainment.

**Distinguish** — The reason for prescribing treatment, duration and other therapies can confound comparisons. Distinguish local steroid use.

Also indexed under · systemic corticosteroids · prednisolone · glucocorticoids

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-pt.systemic-steroid)

Clinical settings · [Cancer therapy and treatment of inflammatory complications](SETTINGS.md#checkpoint) · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid) · [Acute respiratory illness and later function](SETTINGS.md#pulmonary-course)

Questions · [Different signs of improvement in arthritis](ATLAS.md#anakinra-arthritis) · [Interpreting immune tests during therapy](ATLAS.md#screening-context) · [Inflammation and infection during cancer care](ATLAS.md#checkpoint-colitis) · [Inflammation, survival and lung function](ATLAS.md#acute-survival) · [Early stability and later illness](ATLAS.md#pneumonia-course)

Evidence · [tb-controls](EVIDENCE.md#tb-controls) · [tb-screens](EVIDENCE.md#tb-screens) · [tb-pair](EVIDENCE.md#tb-pair) · [colitis-care](EVIDENCE.md#colitis-care) · [melanoma-infection](EVIDENCE.md#melanoma-infection) · [checkpoint-admissions](EVIDENCE.md#checkpoint-admissions) · [recovery-mortality](EVIDENCE.md#recovery-mortality) · [recovery-support](EVIDENCE.md#recovery-support) · [phosp-steroids](EVIDENCE.md#phosp-steroids) · [metcovid-signals](EVIDENCE.md#metcovid-signals) · [metcovid-injury](EVIDENCE.md#metcovid-injury) · [metcovid-survival](EVIDENCE.md#metcovid-survival) · [step-proteins](EVIDENCE.md#step-proteins) · [step-cells](EVIDENCE.md#step-cells) · [step-stable](EVIDENCE.md#step-stable) · [step-relapse](EVIDENCE.md#step-relapse) · [step-later](EVIDENCE.md#step-later) · [step-mortality](EVIDENCE.md#step-mortality) · [vexas-crp-il6](EVIDENCE.md#vexas-crp-il6) · [vexas-continuing](EVIDENCE.md#vexas-continuing) · [ana-background](EVIDENCE.md#ana-background)

<a id="is.systemic-lupus-erythematosus"></a>
### Systemic lupus erythematosus

*Immune state · First dictionary* · `is.systemic-lupus-erythematosus`

A systemic autoimmune disease marked by autoantibodies against components of the cell nucleus and by inflammation in several organs.

Also indexed under · SLE · Lupus

- Concept · [MONDO:0007915](https://purl.obolibrary.org/obo/MONDO_0007915) · systemic lupus erythematosus (2026-12-01, checked 2026-12-27)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials) · [Clinical follow-up after a lupus diagnosis](SETTINGS.md#lupus-register)

Questions · [Cell-specific signal reception](ATLAS.md#interferon-response) · [Sources of a tissue interferon response](ATLAS.md#interferon-source) · [Removal of dying cells](ATLAS.md#clearing-debris) · [Immune complex handling](ATLAS.md#complex-clearance)

Evidence · [uptake-cells](EVIDENCE.md#uptake-cells) · [uptake-serum](EVIDENCE.md#uptake-serum) · [uptake-without-serum](EVIDENCE.md#uptake-without-serum) · [complex-blood](EVIDENCE.md#complex-blood) · [complex-spleen](EVIDENCE.md#complex-spleen) · [complex-liver](EVIDENCE.md#complex-liver) · [lupus-admission](EVIDENCE.md#lupus-admission) · [lupus-recurrence](EVIDENCE.md#lupus-recurrence) · [interferon-shared](EVIDENCE.md#interferon-shared) · [interferon-restricted](EVIDENCE.md#interferon-restricted) · [lupus-adjustment](EVIDENCE.md#lupus-adjustment) · [c1q-history](EVIDENCE.md#c1q-history) · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [lilac-joints](EVIDENCE.md#lilac-joints) · [lilac-infections](EVIDENCE.md#lilac-infections) · [lilac-registry](EVIDENCE.md#lilac-registry) · [lupus-sources](EVIDENCE.md#lupus-sources) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [ifnb-variation](EVIDENCE.md#ifnb-variation)

Prior inventory · [H1-O1](INVENTORY.md#h1-o1), [H1-O2](INVENTORY.md#h1-o2), [H1-O3](INVENTORY.md#h1-o3), [H1-O4](INVENTORY.md#h1-o4)

<a id="cell.t"></a>
### T cell

*Cell or cell state · Atlas draft* · `cell.t`

A lymphocyte whose receptor recognizes a particular molecular signal. T-cell subsets have different roles in coordination, regulation and cellular control.

**Distinguish** — Identifying a T cell does not establish its antigen specificity or current activity.

Also indexed under · T lymphocyte

- Concept · [CL:0000084](https://purl.obolibrary.org/obo/CL_0000084) · T cell (2026-12-22, checked 2026-12-27)

Questions · [Lymphocyte responses in Fanconi anemia](ATLAS.md#marrow-proliferation) · [Responses in antibody deficiency](ATLAS.md#antibody-response) · [Cellular memory and symptoms](ATLAS.md#influenza-recall)

Evidence · [gut-activation](EVIDENCE.md#gut-activation) · [cvid-tcells](EVIDENCE.md#cvid-tcells) · [trec-screen](EVIDENCE.md#trec-screen) · [exercise-lymphocytes](EVIDENCE.md#exercise-lymphocytes) · [langerhans-recall](EVIDENCE.md#langerhans-recall) · [melanoma-pair](EVIDENCE.md#melanoma-pair) · [sps-course](EVIDENCE.md#sps-course) · [flu-watch-t](EVIDENCE.md#flu-watch-t) · [flu-watch-serology](EVIDENCE.md#flu-watch-serology) · [flu-watch-illness](EVIDENCE.md#flu-watch-illness) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [renal-recall](EVIDENCE.md#renal-recall) · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [clarity-cell](EVIDENCE.md#clarity-cell) · [clarity-both](EVIDENCE.md#clarity-both) · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic) · [epidermal-contact](EVIDENCE.md#epidermal-contact) · [epidermal-trial](EVIDENCE.md#epidermal-trial) · [childhood-lineage](EVIDENCE.md#childhood-lineage) · [pad-cellular](EVIDENCE.md#pad-cellular) · [fa-proliferation](EVIDENCE.md#fa-proliferation) · [fa-mitogen](EVIDENCE.md#fa-mitogen) · [fa-adjustment](EVIDENCE.md#fa-adjustment) · [was-chimerism](EVIDENCE.md#was-chimerism) · [was-post-autoimmune](EVIDENCE.md#was-post-autoimmune)

<a id="hm.t-cell-activation-marker"></a>
### T-cell activation marker expression

*Host measurement · First dictionary* · `hm.t-cell-activation-marker`

The share of blood T cells that carry surface markers of activation, measured by flow cytometry without antigen stimulation.

**Distinguish** — Blood marker of systemic inflammation; Antigen-specific T-cell response ex vivo

Also indexed under · Marker of inflammation; of T-cell activation

Source wording · COSTOP: "markers of CD4 and CD8 T-cell activation": CD38 and HLA-DR on CD4 and CD8 T cells \[C2-O3\]

Evidence · [ipi-icos](EVIDENCE.md#ipi-icos) · [flu-age-activated](EVIDENCE.md#flu-age-activated) · [il2-marker](EVIDENCE.md#il2-marker) · [flu27-cell-markers](EVIDENCE.md#flu27-cell-markers)

Prior inventory · [C2-O3](INVENTORY.md#c2-o3)

<a id="mol.tcr"></a>
### T-cell receptor

*Molecule or complex · Atlas draft* · `mol.tcr`

A receptor on T cells involved in discriminating antigen. Sequence data can help track related cells.

**Distinguish** — An individual receptor chain only partly specifies antigen recognition. A sequence count and a cell count may differ.

Also indexed under · TCR

- Concept · [GO:0042101](https://www.ebi.ac.uk/QuickGO/term/GO:0042101) · T cell receptor complex (2026-07-26, checked 2026-12-27)

Questions · [Tracking T-cell clones](ATLAS.md#tracking-clones) · [From effector to memory state](ATLAS.md#effector-memory)

Evidence · [tcr-expansion](EVIDENCE.md#tcr-expansion) · [tcr-specificity](EVIDENCE.md#tcr-specificity) · [tcr-contraction](EVIDENCE.md#tcr-contraction) · [tcell-memory-share](EVIDENCE.md#tcell-memory-share) · [tcell-state](EVIDENCE.md#tcell-state) · [graft-cmv-overlap](EVIDENCE.md#graft-cmv-overlap) · [graft-cmv-diversity](EVIDENCE.md#graft-cmv-diversity) · [childhood-lineage](EVIDENCE.md#childhood-lineage) · [node-t-overlap](EVIDENCE.md#node-t-overlap)

<a id="read.trec"></a>
### T-cell receptor excision circles

*Host measurement · Atlas draft* · `read.trec`

DNA circles formed during receptor rearrangement. Their abundance in neonatal blood is used to screen for markedly reduced production of new T cells.

**Distinguish** — Cell division can dilute the circles. A normal result cannot rule out every defect of T-cell function.

Also indexed under · TREC · TRECs

Questions · [New T cells in infancy](ATLAS.md#infant-reconstitution) · [New T cells and survival](ATLAS.md#thymus-replacement) · [Rebuilding the adult T-cell pool](ATLAS.md#adult-renewal) · [Thymic output after early surgery](ATLAS.md#thymic-selection)

Evidence · [trec-screen](EVIDENCE.md#trec-screen) · [thymus-late](EVIDENCE.md#thymus-late) · [graft-late](EVIDENCE.md#graft-late) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [bmt0201-circles](EVIDENCE.md#bmt0201-circles)

<a id="read.peptide-response"></a>
### T-cell response to supplied peptides

*Host measurement · Atlas draft* · `read.peptide-response`

A cellular response measured when previously selected antigen fragments are supplied to a sample.

**Distinguish** — This readout can show recognition under the assay conditions. It cannot establish that an intact protein was acquired, processed and presented by the same cell in the body.

Also indexed under · Peptide response

Questions · [Test agreement and later illness](ATLAS.md#cmv-assay-pairs) · [Recognition of supplied fragments](ATLAS.md#peptide-readout)

Evidence · [clarity-cell](EVIDENCE.md#clarity-cell) · [clarity-both](EVIDENCE.md#clarity-both) · [cmv-format](EVIDENCE.md#cmv-format)

<a id="read.protein-response"></a>
### T-cell response to supplied protein

*Host measurement · Atlas draft* · `read.protein-response`

A cellular response elicited with a protein that presenting cells can take up and process into smaller fragments.

**Distinguish** — The output combines antigen handling with recognition and downstream cell activity. A contrast with supplied peptides does not isolate the contribution of each step.

Also indexed under · Protein recall response

Evidence · [cmv-format](EVIDENCE.md#cmv-format) · [allo-later-cells](EVIDENCE.md#allo-later-cells)

<a id="drug.tacrolimus"></a>
### Tacrolimus

*Perturbation · Atlas draft* · `drug.tacrolimus`

A calcineurin inhibitor used in studies of transplant immunosuppression.

**Distinguish** — Indication, concurrent drugs and treatment history affect interpretation. Topical use is distinct from systemic maintenance therapy.

- Ingredient · [RxNorm:42316](https://rxnav.nlm.nih.gov/REST/rxcui/42316/properties.json) · tacrolimus (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.tacrolimus)

Clinical settings · [Maintenance treatment after kidney transplantation](SETTINGS.md#kidney-care)

Questions · [Costimulation after kidney transplant](ATLAS.md#transplant-costimulation) · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [Who responded, who was treated and who died?](ATLAS.md#graft-response-outcomes) · [Antibody breadth during maintenance treatment](ATLAS.md#maintenance-vaccine) · [A treatment name across three transplant studies](ATLAS.md#graft-regimen)

Evidence · [bela-donor](EVIDENCE.md#bela-donor) · [bela-blasts](EVIDENCE.md#bela-blasts) · [bela-memory](EVIDENCE.md#bela-memory) · [bela-serum](EVIDENCE.md#bela-serum) · [bela-surveillance](EVIDENCE.md#bela-surveillance) · [srl-flu-change](EVIDENCE.md#srl-flu-change) · [srl-flu-breadth](EVIDENCE.md#srl-flu-breadth) · [srl-flu-any](EVIDENCE.md#srl-flu-any) · [srl-pneumo](EVIDENCE.md#srl-pneumo) · [srl-flu-season](EVIDENCE.md#srl-flu-season) · [srl-antigen](EVIDENCE.md#srl-antigen) · [tac-pneumo](EVIDENCE.md#tac-pneumo) · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-influenza](EVIDENCE.md#tac-influenza) · [tac-two](EVIDENCE.md#tac-two) · [tac-composite](EVIDENCE.md#tac-composite) · [tac-courses](EVIDENCE.md#tac-courses) · [tac-cmv](EVIDENCE.md#tac-cmv) · [tac-use](EVIDENCE.md#tac-use) · [tac-mortality](EVIDENCE.md#tac-mortality) · [tac-infection-deaths](EVIDENCE.md#tac-infection-deaths)

<a id="read.target-damage"></a>
### Target and adjacent cell injury

*Host measurement · Atlas draft* · `read.target-damage`

Damage to the cells under study and to nearby cells in the tissue preparation.

**Distinguish** — Loss of nearby cells alone does not establish that the same target was recognized on both populations.

Evidence · [vitiligo-target](EVIDENCE.md#vitiligo-target)

<a id="read.lysis"></a>
### Target cell lysis

*Host measurement · Atlas draft* · `read.lysis`

A laboratory endpoint measuring loss of integrity of a specified target cell in a functional assay.

**Distinguish** — Release of granules alone does not demonstrate death of the target.

Also indexed under · Cytotoxicity · Cell killing

Questions · [Natural killer cell recovery](ATLAS.md#nk-recovery) · [Delivery and target loss](ATLAS.md#granule-release)

Evidence · [nk-lysis](EVIDENCE.md#nk-lysis) · [hlh-assays](EVIDENCE.md#hlh-assays)

<a id="pt.targeted-immunomodulator"></a>
### Targeted immunomodulatory drug

*Perturbation · First dictionary* · `pt.targeted-immunomodulator`

A biologic or small-molecule drug that blocks a named cytokine, receptor, adhesion molecule or signalling enzyme of the immune system. The class under which the named agents sit.

**Distinguish** — Conventional systemic immunosuppressant; Antimicrobial chemoprophylaxis

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O3](INVENTORY.md#c3-o3)

<a id="mol.terminal"></a>
### Terminal complement complex

*Molecule or complex · Atlas draft* · `mol.terminal`

An assembly of C5b through C9. It can occur in soluble form or in association with a membrane.

**Distinguish** — Detecting a soluble complex does not establish formation of an active pore on a particular cell.

Also indexed under · C5b-9 · membrane attack complex

- Example · [GO:0005579](https://www.ebi.ac.uk/QuickGO/term/GO:0005579) · membrane attack complex (2026-07-26, checked 2026-12-27) · The membrane complex is one form. The atlas also distinguishes soluble measurements.

Questions · [Complement during dialysis](ATLAS.md#complement-circulation)

Evidence · [dialysis-complex](EVIDENCE.md#dialysis-complex)

<a id="da.testing-at-admission"></a>
### Testing at hospital admission

*Design or analysis term · First dictionary* · `da.testing-at-admission`

Testing people when they are admitted to hospital. Who is tested depends on who is admitted, so it is neither testing at fixed times nor testing led by symptoms.

**Distinguish** — Scheduled testing; Symptom-led (passive) case ascertainment

Also indexed under · Scheduled and symptom-led testing

Source wording · Huang J 2026 Crohn's disease companion cohort: stool taken within 48 hours of an admission \[P02-C2\]

Evidence · [bowel-crohn](EVIDENCE.md#bowel-crohn)

Prior inventory · [P02-P8](INVENTORY.md#p02-p8), [P02-C2](INVENTORY.md#p02-c2)

<a id="read.tetanus-titer"></a>
### Tetanus antibody positivity

*Host measurement · Atlas draft* · `read.tetanus-titer`

Proportion meeting the study definition of a positive antibody titer to tetanus vaccine antigen.

**Distinguish** — A positive titer at a visit does not establish a rise from a preceding sample or local immune function in skin.

Also indexed under · Tetanus antibody

Evidence · [petite-tetanus](EVIDENCE.md#petite-tetanus) · [deletion-tetanus](EVIDENCE.md#deletion-tetanus) · [tralo-tetanus](EVIDENCE.md#tralo-tetanus) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary) · [tac-tetanus](EVIDENCE.md#tac-tetanus)

<a id="pt.tetanus"></a>
### Tetanus toxoid vaccination

*Perturbation · Atlas draft* · `pt.tetanus`

A vaccine probe used to measure antibody or cellular responses to tetanus toxoid.

**Distinguish** — A post-vaccine level partly reflects previous immunity. A rise in antibody and a cellular recall response need different measurements.

Also indexed under · Tetanus vaccination · Tetanus booster

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.tetanus)

Questions · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Vaccine responses after kidney transplantation](ATLAS.md#graft-antibodies) · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [tac-tetanus](EVIDENCE.md#tac-tetanus) · [tac-two](EVIDENCE.md#tac-two) · [amc-tt](EVIDENCE.md#amc-tt) · [amc-tt-cells](EVIDENCE.md#amc-tt-cells) · [visara-tt](EVIDENCE.md#visara-tt) · [beyond-tt](EVIDENCE.md#beyond-tt)

<a id="design.report-threshold"></a>
### Threshold for listing adverse events

*Design or analysis term · Atlas draft* · `design.report-threshold`

A frequency rule that determines which events a study displays in a published list of nonserious events.

**Distinguish** — Absence from a thresholded table cannot show absence of events. The threshold governs display, not the clinical diagnosis or causal attribution.

Also indexed under · Reporting threshold

Evidence · [leap-uri](EVIDENCE.md#leap-uri) · [leap-lri](EVIDENCE.md#leap-lri) · [leap-ge](EVIDENCE.md#leap-ge) · [palisade-uri](EVIDENCE.md#palisade-uri) · [palisade-ge](EVIDENCE.md#palisade-ge) · [gap-nose](EVIDENCE.md#gap-nose) · [gap-uri](EVIDENCE.md#gap-uri)

<a id="pt.thymectomy"></a>
### Thymectomy

*Perturbation · Atlas draft* · `pt.thymectomy`

Removal of part or all of the thymus, sometimes during surgery for congenital heart disease.

**Distinguish** — A surgical comparison can also reflect anatomy, disease severity and other care. Partial removal differs from complete removal.

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.thymectomy)

Clinical settings · [Thymus removal during cardiac surgery](SETTINGS.md#thymus-surgery)

Evidence · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [infant-thymus-antibody](EVIDENCE.md#infant-thymus-antibody) · [infant-thymus-admission](EVIDENCE.md#infant-thymus-admission) · [neonate-thymus-count](EVIDENCE.md#neonate-thymus-count) · [neonate-thymus-illness](EVIDENCE.md#neonate-thymus-illness) · [thymus-late](EVIDENCE.md#thymus-late)

<a id="site.thymic-cortex"></a>
### Thymic cortex

*Tissue or compartment · Atlas draft* · `site.thymic-cortex`

Outer region of thymic lobules where early developing T cells interact with supporting cells.

**Distinguish** — The location of a cell gives one clue to its developmental stage. A static section cannot time its progress.

- Concept · [UBERON:0002123](https://purl.obolibrary.org/obo/UBERON_0002123) · cortex of thymus (2026-11-05, checked 2026-12-27)

Evidence · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [thymus-epithelium](EVIDENCE.md#thymus-epithelium)

<a id="cell.tec"></a>
### Thymic epithelial cell

*Cell or cell state · Atlas draft* · `cell.tec`

A supporting cell of the thymus involved in the development and selection of T cells.

**Distinguish** — Cortical and medullary epithelial cells have distinct positions and roles.

Also indexed under · TEC

- Concept · [CL:0002293](https://purl.obolibrary.org/obo/CL_0002293) · epithelial cell of thymus (2026-12-22, checked 2026-12-27)

Evidence · [thymus-epithelium](EVIDENCE.md#thymus-epithelium)

<a id="state.thymic-tumor"></a>
### Thymic epithelial tumor

*Immune state · Atlas draft* · `state.thymic-tumor`

A tumor arising from thymic epithelium. Cohorts can include people with thymoma or thymic carcinoma, with or without measurable residual disease.

**Distinguish** — An associated immune disorder, current tumor status and treatment received are three distinct characteristics.

Also indexed under · Thymoma · Thymic carcinoma · Thymic epithelial neoplasm

- Concept · [MONDO:0018079](https://purl.obolibrary.org/obo/MONDO_0018079) · thymic epithelial neoplasm (2026-12-01, checked 2026-12-27) · The vaccination reports combined several histologic types. The hospital cohort was restricted to thymoma.

Clinical settings · [Good syndrome and thymic epithelial tumors](SETTINGS.md#thymic-tumors)

Questions · [Antibody measurements in Good syndrome](ATLAS.md#thymic-antibody) · [The order of vaccination, testing and illness](ATLAS.md#thymic-booster)

Evidence · [good-response](EVIDENCE.md#good-response) · [thymic-response](EVIDENCE.md#thymic-response) · [thymic-humoral](EVIDENCE.md#thymic-humoral) · [thymic-cellular](EVIDENCE.md#thymic-cellular) · [thymic-cases](EVIDENCE.md#thymic-cases) · [thymic-support](EVIDENCE.md#thymic-support) · [good-clinical](EVIDENCE.md#good-clinical) · [good-igg](EVIDENCE.md#good-igg) · [good-history](EVIDENCE.md#good-history) · [good-selection](EVIDENCE.md#good-selection)

<a id="site.thymic-medulla"></a>
### Thymic medulla

*Tissue or compartment · Atlas draft* · `site.thymic-medulla`

Central region of thymic lobules containing more mature developing T cells and specialized antigen-presenting cells.

**Distinguish** — Medullary localization alone does not establish what happened to a particular self-reactive clone.

- Concept · [UBERON:0002124](https://purl.obolibrary.org/obo/UBERON_0002124) · medulla of thymus (2026-11-05, checked 2026-12-27)

Evidence · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [thymus-epithelium](EVIDENCE.md#thymus-epithelium)

<a id="read.thymus-image"></a>
### Thymic tissue on imaging

*Host measurement · Atlas draft* · `read.thymus-image`

Apparent size or composition of thymic tissue in a scan.

**Distinguish** — An increase in visible tissue and laboratory evidence of new T-cell production require different measurements.

Evidence · [adult-thymus](EVIDENCE.md#adult-thymus)

<a id="cell.thymocyte"></a>
### Thymocyte

*Cell or cell state · Atlas draft* · `cell.thymocyte`

A developing T cell in the thymus. Developmental stages differ in receptor expression, surface markers and position.

**Distinguish** — A thymocyte is distinct from a recent thymic emigrant already present in the blood.

- Concept · [CL:0000893](https://purl.obolibrary.org/obo/CL_0000893) · thymocyte (2026-12-22, checked 2026-12-27)

Evidence · [thymus-lineages](EVIDENCE.md#thymus-lineages)

<a id="site.thymus"></a>
### Thymus

*Tissue or compartment · Atlas draft* · `site.thymus`

A lymphoid organ in which T-cell precursors develop and undergo selection.

**Distinguish** — The size or presence of the organ alone cannot specify the output of new cells or the range of receptors.

- Concept · [UBERON:0002370](https://purl.obolibrary.org/obo/UBERON_0002370) · thymus (2026-11-05, checked 2026-12-27)

Questions · [New T cells and survival](ATLAS.md#thymus-replacement) · [Thymic output after early surgery](ATLAS.md#thymic-selection)

Evidence · [infant-thymus-count](EVIDENCE.md#infant-thymus-count) · [infant-thymus-antibody](EVIDENCE.md#infant-thymus-antibody) · [infant-thymus-admission](EVIDENCE.md#infant-thymus-admission) · [neonate-thymus-count](EVIDENCE.md#neonate-thymus-count) · [neonate-thymus-illness](EVIDENCE.md#neonate-thymus-illness) · [thymus-late](EVIDENCE.md#thymus-late) · [graft-late](EVIDENCE.md#graft-late) · [aire-regulators](EVIDENCE.md#aire-regulators) · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-illness](EVIDENCE.md#thymus-illness) · [thymus-survival](EVIDENCE.md#thymus-survival) · [thymus-early-deaths](EVIDENCE.md#thymus-early-deaths) · [adult-thymus](EVIDENCE.md#adult-thymus) · [adult-thymus-markers](EVIDENCE.md#adult-thymus-markers) · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [thymus-epithelium](EVIDENCE.md#thymus-epithelium)

<a id="pt.thymus-graft"></a>
### Thymus tissue implantation

*Perturbation · Atlas draft* · `pt.thymus-graft`

A restorative intervention studied in children born without functioning thymic tissue. Donor tissue provides a setting for T-cell development.

**Distinguish** — This differs from transplantation of blood-forming stem cells or transfer of mature lymphocytes.

Also indexed under · thymus transplantation

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.thymus-graft)

Clinical settings · [Severe combined immunodeficiency and congenital athymia](SETTINGS.md#tcell-development)

Questions · [New T cells and survival](ATLAS.md#thymus-replacement)

Evidence · [thymus-new](EVIDENCE.md#thymus-new) · [thymus-illness](EVIDENCE.md#thymus-illness) · [thymus-survival](EVIDENCE.md#thymus-survival) · [thymus-early-deaths](EVIDENCE.md#thymus-early-deaths) · [thymus-age](EVIDENCE.md#thymus-age) · [thymus-europe-counts](EVIDENCE.md#thymus-europe-counts) · [thymus-europe-deaths](EVIDENCE.md#thymus-europe-deaths)

<a id="pt.tick-borne-encephalitis-vaccine"></a>
### Tick-borne encephalitis vaccine

*Perturbation · First dictionary* · `pt.tick-borne-encephalitis-vaccine`

A vaccine against tick-borne encephalitis virus.

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.tick-borne-encephalitis-vaccine)

Evidence · [vienna-new](EVIDENCE.md#vienna-new)

Prior inventory · [P05-H8](INVENTORY.md#p05-h8)

<a id="read.time-threshold"></a>
### Time above a cell-count threshold

*Host measurement · Atlas draft* · `read.time-threshold`

Estimated duration for which a cell count exceeds the study cutoff during a defined observation period.

**Distinguish** — Time above threshold is different from a mean count and from a clinical event rate.

Also indexed under · TATANC

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

Evidence · [whim-count](EVIDENCE.md#whim-count) · [whim-lymph](EVIDENCE.md#whim-lymph)

<a id="read.trigger-time"></a>
### Time to an elicited symptom

*Host measurement · Atlas draft* · `read.trigger-time`

Elapsed time from a defined challenge to the onset of a specified symptom.

**Distinguish** — Time to the first symptom, time to maximal severity and duration are different observations.

Evidence · [cold-symptoms](EVIDENCE.md#cold-symptoms)

<a id="read.stability"></a>
### Time to clinical stability

*Host measurement · Atlas draft* · `read.stability`

Time until vital signs meet a study’s stability criteria for a specified duration.

**Distinguish** — Discharge, resolution on imaging, symptom recovery and absence of a subsequent infection are different outcomes.

Questions · [Early stability and later illness](ATLAS.md#pneumonia-course)

Evidence · [step-stable](EVIDENCE.md#step-stable)

<a id="design.first-event"></a>
### Time to first event

*Design or analysis term · Atlas draft* · `design.first-event`

The interval from a specified starting point to the first qualifying occurrence. People without an observed event may contribute time up to a censoring date.

**Distinguish** — A person contributes at most one event. An analysis of all episodes can keep counting subsequent illness in the same person.

Also indexed under · First occurrence · Time to event

Evidence · [costop-first](EVIDENCE.md#costop-first) · [cord-expanded-events](EVIDENCE.md#cord-expanded-events) · [cord-expanded-risk](EVIDENCE.md#cord-expanded-risk) · [gap-onset](EVIDENCE.md#gap-onset)

<a id="drug.tisa"></a>
### Tisagenlecleucel

*Perturbation · Atlas draft* · `drug.tisa`

A CD19-directed cellular therapy studied in relapsed or refractory B-cell malignancy.

**Distinguish** — Different products, underlying cancers and prior treatment histories require separate interpretation.

Also indexed under · CTL019 · tisagenlecleucel

- Ingredient · [RxNorm:1986438](https://rxnav.nlm.nih.gov/REST/rxcui/1986438/properties.json) · tisagenlecleucel (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-drug.tisa)

Clinical settings · [CD19-directed cellular therapy](SETTINGS.md#cart)

Questions · [Early remission and later follow-up](ATLAS.md#target-remission)

Evidence · [eliana-response](EVIDENCE.md#eliana-response) · [eliana-aplasia](EVIDENCE.md#eliana-aplasia) · [eliana-relapse](EVIDENCE.md#eliana-relapse) · [eliana-early](EVIDENCE.md#eliana-early) · [eliana-late](EVIDENCE.md#eliana-late)

<a id="read.spatial-cell"></a>
### Tissue cell map

*Host measurement · Atlas draft* · `read.spatial-cell`

Locations of cells classified by markers or expression in a tissue section.

**Distinguish** — A section samples only part of an organ. Neighboring cells need not have interacted.

Also indexed under · Spatial imaging · Multiplex tissue imaging

Evidence · [femur-map](EVIDENCE.md#femur-map) · [bowel-epithelium](EVIDENCE.md#bowel-epithelium) · [bowel-immune](EVIDENCE.md#bowel-immune) · [dermal-depth](EVIDENCE.md#dermal-depth) · [dermal-lymphatic](EVIDENCE.md#dermal-lymphatic) · [thymus-lineages](EVIDENCE.md#thymus-lineages) · [epidermal-contact](EVIDENCE.md#epidermal-contact) · [thymus-epithelium](EVIDENCE.md#thymus-epithelium) · [liver-signal](EVIDENCE.md#liver-signal)

<a id="cell.trm"></a>
### Tissue-resident memory T cell

*Cell or cell state · Atlas draft* · `cell.trm`

A memory T cell maintained at a tissue site with limited recirculation. Persistence can be investigated through the origin of cells after transplantation.

**Distinguish** — A surface phenotype alone does not demonstrate long-term residence or exclude later movement.

Also indexed under · TRM · resident memory

- Broader category · [CL:0000813](https://purl.obolibrary.org/obo/CL_0000813) · memory T cell (2026-12-22, checked 2026-12-27) · The reference class includes memory T cells outside tissue-resident populations.

Questions · [Persistence in skin](ATLAS.md#resident-cells) · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

Evidence · [skin-remains](EVIDENCE.md#skin-remains) · [skin-origin](EVIDENCE.md#skin-origin) · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [checkpoint-sites](EVIDENCE.md#checkpoint-sites) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [epidermal-division](EVIDENCE.md#epidermal-division) · [childhood-memory](EVIDENCE.md#childhood-memory)

<a id="state.traps"></a>
### TNF receptor-associated periodic syndrome

*Immune state · Atlas draft* · `state.traps`

An inherited autoinflammatory disorder involving TNF receptor 1 and recurring inflammatory attacks.

**Distinguish** — The affected receptor, a measured cytokine and the target of treatment can differ.

Also indexed under · TRAPS · TNFRSF1A

- Concept · [MONDO:0007727](https://purl.obolibrary.org/obo/MONDO_0007727) · TNF receptor 1-associated periodic fever syndrome (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Autoinflammatory disorders](CONDITIONS.md#dx-state.traps)

Clinical settings · [Inherited autoinflammatory syndromes](SETTINGS.md#periodic-fever)

Questions · [Inherited inflammatory flares](ATLAS.md#periodic-fevers)

Evidence · [traps-control](EVIDENCE.md#traps-control) · [traps-infections](EVIDENCE.md#traps-infections)

<a id="drug.tocilizumab"></a>
### Tocilizumab

*Perturbation · Atlas draft* · `drug.tocilizumab`

An antibody therapy that blocks signaling through the interleukin-6 receptor.

**Distinguish** — An acute-phase protein affected by this pathway can change even when the clinical outcome of interest remains unresolved.

- Ingredient · [RxNorm:612865](https://rxnav.nlm.nih.gov/REST/rxcui/612865/properties.json) · tocilizumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-drug.tocilizumab)

Clinical settings · [VEXAS and concurrent marrow disease](SETTINGS.md#vexas) · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Two vaccine probes during IL-6 receptor treatment](ATLAS.md#visara) · [Measuring a change during IL-6 receptor blockade](ATLAS.md#toci-arthritis)

Evidence · [vexas-crp-il6](EVIDENCE.md#vexas-crp-il6) · [vexas-tocilizumab](EVIDENCE.md#vexas-tocilizumab) · [ambition-response](EVIDENCE.md#ambition-response) · [ambition-swollen](EVIDENCE.md#ambition-swollen) · [ambition-pain](EVIDENCE.md#ambition-pain) · [ambition-crp](EVIDENCE.md#ambition-crp) · [ambition-infection](EVIDENCE.md#ambition-infection) · [ambition-serious](EVIDENCE.md#ambition-serious) · [arthritis-indices](EVIDENCE.md#arthritis-indices) · [pawar-serious](EVIDENCE.md#pawar-serious) · [pawar-bacterial](EVIDENCE.md#pawar-bacterial) · [visara-ppv](EVIDENCE.md#visara-ppv) · [visara-tt](EVIDENCE.md#visara-tt) · [visara-sinus](EVIDENCE.md#visara-sinus)

<a id="drug.tofacitinib"></a>
### Tofacitinib

*Perturbation · Atlas draft* · `drug.tofacitinib`

A Janus kinase inhibitor studied in rheumatoid arthritis.

**Distinguish** — Starting treatment, comparing ongoing regimens and temporarily interrupting treatment answer different questions.

- Ingredient · [RxNorm:1357536](https://rxnav.nlm.nih.gov/REST/rxcui/1357536/properties.json) · tofacitinib (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.tofacitinib)

Clinical settings · [Therapy for rheumatoid arthritis and related conditions](SETTINGS.md#rheumatoid)

Questions · [Starting treatment and interrupting treatment](ATLAS.md#jak-timing)

Evidence · [tofa-start-ppv](EVIDENCE.md#tofa-start-ppv) · [tofa-start-flu](EVIDENCE.md#tofa-start-flu) · [tofa-continue-ppv](EVIDENCE.md#tofa-continue-ppv) · [tofa-continue-flu](EVIDENCE.md#tofa-continue-flu) · [oral-surveillance-serious](EVIDENCE.md#oral-surveillance-serious) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

<a id="mol.tlr"></a>
### Toll-like receptor

*Molecule or complex · Atlas draft* · `mol.tlr`

One of a family of sensing receptors that can change cellular activity in response to particular molecular patterns.

**Distinguish** — The readout of a whole-blood response also depends on the cells present and the downstream response they can mount.

Also indexed under · TLR · Toll like receptor

- Example gene · [HGNC:11850](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:11850) · TLR4 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:O00206 · Encodes the linked example O00206.
- Example gene · [HGNC:15633](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:15633) · TLR9 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q9NR96 · Encodes the linked example Q9NR96.
- Example protein · [UniProtKB:O00206](https://www.uniprot.org/uniprotkb/O00206/entry) · Toll-like receptor 4 (Reviewed human record, checked 2026-12-27) · paired with HGNC:11850 · One receptor examined in the infant study. The family includes additional members.
- Example protein · [UniProtKB:Q9NR96](https://www.uniprot.org/uniprotkb/Q9NR96/entry) · Toll-like receptor 9 (Reviewed human record, checked 2026-12-27) · paired with HGNC:15633 · One receptor examined in the infant study. The family includes additional members.

Evidence · [neonatal-display](EVIDENCE.md#neonatal-display) · [neonatal-stimulus](EVIDENCE.md#neonatal-stimulus) · [neonatal-rsv](EVIDENCE.md#neonatal-rsv)

<a id="site.tonsil"></a>
### Tonsil

*Tissue or compartment · Atlas draft* · `site.tonsil`

Organized lymphoid tissue at the entrance to the upper aerodigestive tract. Removed tissue can be compared with blood from the same person.

**Distinguish** — The reason for surgery can influence the composition of the tissue. A tonsil is distinct from the nearby nasal surface.

Also indexed under · tonsillar tissue

- Concept · [UBERON:0002372](https://purl.obolibrary.org/obo/UBERON_0002372) · tonsil (2026-11-05, checked 2026-12-27)

Clinical settings · [Recurrent tonsillitis and surgical referral](SETTINGS.md#tonsil-history)

Questions · [Selection after recurrent tonsillitis](ATLAS.md#tonsil-recurrence) · [Memory at respiratory surfaces](ATLAS.md#pertussis-recall)

Evidence · [pertussis-tonsil](EVIDENCE.md#pertussis-tonsil) · [pertussis-nasal](EVIDENCE.md#pertussis-nasal) · [tonsil-border](EVIDENCE.md#tonsil-border) · [tonsil-episodes](EVIDENCE.md#tonsil-episodes) · [tonsil-helper-one](EVIDENCE.md#tonsil-helper-one) · [tonsil-b-one](EVIDENCE.md#tonsil-b-one) · [tonsil-area-one](EVIDENCE.md#tonsil-area-one) · [tonsil-history-two](EVIDENCE.md#tonsil-history-two) · [tonsil-helper-two](EVIDENCE.md#tonsil-helper-two) · [tonsil-b-two](EVIDENCE.md#tonsil-b-two) · [tonsil-hypertrophy](EVIDENCE.md#tonsil-hypertrophy)

<a id="pt.topical-corticosteroid"></a>
### Topical corticosteroid

*Perturbation · First dictionary* · `pt.topical-corticosteroid`

A corticosteroid applied to the skin to reduce local inflammation.

**Distinguish** — systemic corticosteroid

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-pt.topical-corticosteroid)

Clinical settings · [Topical care in eczema and vitiligo](SETTINGS.md#topical)

Evidence · [child-all-infections](EVIDENCE.md#child-all-infections) · [child-skin-infections](EVIDENCE.md#child-skin-infections) · [epidermal-trial](EVIDENCE.md#epidermal-trial) · [petite-coexposure](EVIDENCE.md#petite-coexposure) · [petite-tetanus](EVIDENCE.md#petite-tetanus) · [petite-eczema](EVIDENCE.md#petite-eczema) · [petite-impetigo](EVIDENCE.md#petite-impetigo) · [petite-nose](EVIDENCE.md#petite-nose) · [peds-easi](EVIDENCE.md#peds-easi) · [barrier-granada](EVIDENCE.md#barrier-granada)

Prior inventory · [P03-H11](INVENTORY.md#p03-h11), [P03-P3](INVENTORY.md#p03-p3)

<a id="pt.pimecrolimus"></a>
### Topical pimecrolimus

*Perturbation · Atlas draft* · `pt.pimecrolimus`

A calcineurin inhibitor applied to skin in studies of atopic dermatitis.

**Distinguish** — An assigned strategy can include additional treatment for disease flares. Exposure to other agents may differ between groups.

Also indexed under · Pimecrolimus

- Ingredient · [RxNorm:321952](https://rxnav.nlm.nih.gov/REST/rxcui/321952/properties.json) · pimecrolimus (07-Dec-2026, checked 2026-12-27) · The intervention specifies a topical product. The code identifies its active ingredient.

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-pt.pimecrolimus)

Clinical settings · [Topical care in eczema and vitiligo](SETTINGS.md#topical)

Questions · [Cell contact in the epidermis](ATLAS.md#skin-presentation)

Evidence · [epidermal-trial](EVIDENCE.md#epidermal-trial) · [epidermal-stain](EVIDENCE.md#epidermal-stain) · [petite-coexposure](EVIDENCE.md#petite-coexposure) · [petite-tetanus](EVIDENCE.md#petite-tetanus) · [petite-eczema](EVIDENCE.md#petite-eczema) · [petite-impetigo](EVIDENCE.md#petite-impetigo) · [petite-nose](EVIDENCE.md#petite-nose)

<a id="drug.rux-cream"></a>
### Topical ruxolitinib

*Perturbation · Atlas draft* · `drug.rux-cream`

A topical Janus kinase inhibitor studied in patients with vitiligo and other skin conditions.

**Distinguish** — The route and extent of skin treatment matter. Systemic treatment is a different exposure.

Also indexed under · ruxolitinib cream

- Ingredient · [RxNorm:1193326](https://rxnav.nlm.nih.gov/REST/rxcui/1193326/properties.json) · ruxolitinib (07-Dec-2026, checked 2026-12-27) · The intervention specifies a topical product. The code identifies its active ingredient.

Study comparisons · [Steroids and skin treatments](INTERVENTIONS.md#tx-drug.rux-cream)

Clinical settings · [Topical care in eczema and vitiligo](SETTINGS.md#topical)

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

Evidence · [vitiligo-v1](EVIDENCE.md#vitiligo-v1) · [vitiligo-v2](EVIDENCE.md#vitiligo-v2) · [vitiligo-nose](EVIDENCE.md#vitiligo-nose) · [vitiligo-serious](EVIDENCE.md#vitiligo-serious)

<a id="read.ch50"></a>
### Total hemolytic complement activity

*Host measurement · Atlas draft* · `read.ch50`

A functional serum readout integrating several classical and terminal complement components.

**Distinguish** — A low value can have several causes. It cannot localize a specific abnormality without clinical and additional laboratory information.

Also indexed under · CH50

Questions · [Complement recovery after transplantation](ATLAS.md#c1q-function) · [Terminal complement and red cell injury](ATLAS.md#terminal-complement)

Evidence · [pnh-activity](EVIDENCE.md#pnh-activity) · [c1q-recovery](EVIDENCE.md#c1q-recovery)

<a id="read.total-ige"></a>
### Total IgE concentration

*Host measurement · Atlas draft* · `read.total-ige`

The concentration of circulating immunoglobulin E measured across specificities. A treatment comparison can report a difference between groups in the median change.

**Distinguish** — Total IgE cannot identify the antigen being recognized. A blood measurement and a change in a skin score occur at different levels of observation.

Also indexed under · Serum IgE · Total immunoglobulin E · Total serum IgE

Evidence · [adol-ige](EVIDENCE.md#adol-ige)

<a id="da.total-vaccinated-cohort"></a>
### Total vaccinated cohort

*Design or analysis term · First dictionary* · `da.total-vaccinated-cohort`

An analysis set of all participants who received at least one dose of the assigned product.

**Distinguish** — Modified total vaccinated cohort; Per-protocol immunogenicity cohort

Source wording · ZOE-HSCT: everyone vaccinated: received at least the first dose \[P04-P3\]

Questions · [Who counts as a case?](ATLAS.md#zoster-populations)

Evidence · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-serious](EVIDENCE.md#zoe-serious)

Prior inventory · [P04-P3](INVENTORY.md#p04-p3), [P04-P8](INVENTORY.md#p04-p8), [P04-H3](INVENTORY.md#p04-h3)

<a id="pt.toxoid"></a>
### Toxoid immunization

*Perturbation · Atlas draft* · `pt.toxoid`

Exposure to an inactivated toxin antigen in a vaccine, often used to assess recall in previously immunized people.

**Distinguish** — A rise depends on prior priming and baseline titer. Thresholds and fold-change criteria vary across trials.

Also indexed under · tetanus toxoid · diphtheria toxoid · Td immunization

Study comparisons · [Vaccines against bacterial disease](INTERVENTIONS.md#tx-pt.toxoid)

Questions · [Two vaccine probes during treatment](ATLAS.md#tralo-vaccines) · [Recall during B-cell recovery](ATLAS.md#recovered-recall) · [Revaccination after transplantation](ATLAS.md#post-transplant-recall)

Evidence · [ms-toxoid](EVIDENCE.md#ms-toxoid) · [abatacept-toxoid](EVIDENCE.md#abatacept-toxoid) · [abatacept-threshold](EVIDENCE.md#abatacept-threshold) · [ra-tetanus](EVIDENCE.md#ra-tetanus) · [myeloma-cohort-response](EVIDENCE.md#myeloma-cohort-response) · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [trialnet-recall](EVIDENCE.md#trialnet-recall) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [hct-recall-cells](EVIDENCE.md#hct-recall-cells) · [hct-recall-serum](EVIDENCE.md#hct-recall-serum) · [newdiabetes-tetanus](EVIDENCE.md#newdiabetes-tetanus) · [tralo-tetanus](EVIDENCE.md#tralo-tetanus) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary) · [beyond-tt](EVIDENCE.md#beyond-tt)

<a id="pt.tralokinumab"></a>
### Tralokinumab (anti-IL-13)

*Perturbation · First dictionary* · `pt.tralokinumab`

An antibody that neutralizes interleukin 13.

**Distinguish** — Dupilumab (anti-IL-4 receptor α)

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

- Ingredient · [RxNorm:2589225](https://rxnav.nlm.nih.gov/REST/rxcui/2589225/properties.json) · tralokinumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-pt.tralokinumab)

Clinical settings · [Systemic treatment for atopic dermatitis](SETTINGS.md#eczema-systemic)

Questions · [Water loss, skin RNA and treated infections](ATLAS.md#skin-il13) · [Two vaccine probes during treatment](ATLAS.md#tralo-vaccines)

Evidence · [ad-bioday](EVIDENCE.md#ad-bioday) · [tralo-tewl](EVIDENCE.md#tralo-tewl) · [tralo-transcript](EVIDENCE.md#tralo-transcript) · [tralo-skin](EVIDENCE.md#tralo-skin) · [tralo-eczema](EVIDENCE.md#tralo-eczema) · [tralo-tetanus](EVIDENCE.md#tralo-tetanus) · [tralo-mening](EVIDENCE.md#tralo-mening) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary) · [tralo-urti](EVIDENCE.md#tralo-urti)

Prior inventory · [P03-P11](INVENTORY.md#p03-p11)

<a id="hm.tewl-after-tape-stripping"></a>
### Transepidermal water loss after tape stripping

*Host measurement · First dictionary* · `hm.tewl-after-tape-stripping`

Transepidermal water loss measured after set numbers of adhesive tape strips, alone or summarized with the value before stripping as an area under the curve; a test of how easily the stratum corneum is disrupted.

**Distinguish** — Basal transepidermal water loss

Also indexed under · TEWL area under the curve (stratum corneum integrity)

Source wording · ADRN-09: TEWL before and after 5, 10 and 15 tape strips, summarized by the trapezoidal rule \[P03-H3\] \| PELISTAD: percent change from baseline in TEWL after 5 tape strips on lesional skin \[P03-H7\]

Questions · [Thickness and permeability](ATLAS.md#child-skin-structure)

Evidence · [peli-challenge](EVIDENCE.md#peli-challenge) · [bali-challenge](EVIDENCE.md#bali-challenge) · [adrn-curve](EVIDENCE.md#adrn-curve) · [flg-cohesion](EVIDENCE.md#flg-cohesion)

Prior inventory · [P03-H3](INVENTORY.md#p03-h3), [P03-H7](INVENTORY.md#p03-h7), [P03-H8](INVENTORY.md#p03-h8), [P03-H10](INVENTORY.md#p03-h10)

<a id="fn.transfer"></a>
### Transfer antibodies between parent and infant

*Function · Atlas draft* · `fn.transfer`

Provide an infant with antibodies made by the parent. Placental transfer of IgG and secretion into milk are distinct routes.

**Distinguish** — Antibody in a newborn cannot be assumed to reflect the newborn’s own production or a specific duration of protection.

Broader concept · [F09](ATLAS.md#f09)

- Example · [GO:0002416](https://www.ebi.ac.uk/QuickGO/term/GO:0002416) · IgG immunoglobulin transcytosis in epithelial cells mediated by FcRn immunoglobulin receptor (2026-07-26, checked 2026-12-27) · This process concerns IgG transport. Transfer in milk also includes other molecules.

Questions · [Antibody function at birth](ATLAS.md#cord-function) · [Antibody transfer before birth](ATLAS.md#placental-rsv) · [Influenza antibody in early life](ATLAS.md#placental-influenza) · [Antibody in human milk](ATLAS.md#milk-antibodies)

Evidence · [matisse-transfer](EVIDENCE.md#matisse-transfer) · [mali-titer](EVIDENCE.md#mali-titer) · [nepal-cord](EVIDENCE.md#nepal-cord) · [sa-titers](EVIDENCE.md#sa-titers) · [pooled-flu-pair](EVIDENCE.md#pooled-flu-pair) · [dhaka-milk](EVIDENCE.md#dhaka-milk) · [dhaka-milk-activity](EVIDENCE.md#dhaka-milk-activity) · [dhaka-feeding](EVIDENCE.md#dhaka-feeding) · [gbs-transfer](EVIDENCE.md#gbs-transfer) · [gbs-persistence](EVIDENCE.md#gbs-persistence) · [gbs-six](EVIDENCE.md#gbs-six)

<a id="pt.transfer-tcells"></a>
### Transfer of antigen-specific T cells

*Perturbation · Atlas draft* · `pt.transfer-tcells`

Administration of T cells selected for a defined clinical indication in a transplant recipient.

**Distinguish** — A rise in detectable cells, less need for other treatment and resolution of organ disease are distinct outcomes.

Also indexed under · adoptive T-cell therapy · virus-specific T cells

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.transfer-tcells)

Clinical settings · [CMV follow-up after donor cell transplantation](SETTINGS.md#hct-cmv)

Questions · [Cell transfer and clinical response](ATLAS.md#adoptive-recovery)

Evidence · [transfer-frequency](EVIDENCE.md#transfer-frequency) · [transfer-response](EVIDENCE.md#transfer-response) · [cmv-treatment-use](EVIDENCE.md#cmv-treatment-use) · [cmv-transfer-timing](EVIDENCE.md#cmv-transfer-timing)

<a id="v2.recipient"></a>
### Transplant recipient in clinical follow-up

*Study distinction · Second dictionary* · `v2.recipient`

An immunologically altered clinical population defined by the study’s organ and eligibility criteria.

**Distinguish** — Healthy volunteers or all recipient populations pooled across settings.

Evidence · [P06-P1](EVIDENCE.md#p06-p1) · [P06-P3](EVIDENCE.md#p06-p3) · [fi-kt-admission](EVIDENCE.md#fi-kt-admission) · [ch-sot-burden](EVIDENCE.md#ch-sot-burden)

Prior inventory · [P06-P1](INVENTORY.md#p06-p1), [P06-P2](INVENTORY.md#p06-p2), [P06-P3](INVENTORY.md#p06-p3), [P06-P4](INVENTORY.md#p06-p4)

<a id="fn.complex-disposal"></a>
### Transport and remove immune complexes

*Function · Atlas draft* · `fn.complex-disposal`

Handle aggregates of bound antigen and antibody across blood, liver, spleen and other tissues.

**Distinguish** — Disappearance from plasma can reflect redistribution and need not represent destruction.

Broader concept · [F07](ATLAS.md#f07)

- Concept · [GO:0002434](https://www.ebi.ac.uk/QuickGO/term/GO:0002434) · immune complex clearance (2026-07-26, checked 2026-12-27)

Questions · [Immune complex handling](ATLAS.md#complex-clearance)

Evidence · [complex-blood](EVIDENCE.md#complex-blood) · [complex-spleen](EVIDENCE.md#complex-spleen) · [complex-liver](EVIDENCE.md#complex-liver)

<a id="design.treatment-selection"></a>
### Treatment choice after illness

*Design or analysis term · Atlas draft* · `design.treatment-selection`

An illness or a laboratory finding can influence who starts, stops or restarts therapy. This can create a difference in outcomes between observed treatment periods even without a treatment effect.

**Distinguish** — Comparing the same person over time reduces differences between people. It cannot remove a change in health that led to treatment.

Also indexed under · Confounding by indication · Treatment selection · Time-varying confounding

Questions · [Starting and continuing replacement](ATLAS.md#cll-cycles)

Evidence · [vienna-new](EVIDENCE.md#vienna-new) · [nz-response](EVIDENCE.md#nz-response) · [nz-decision](EVIDENCE.md#nz-decision) · [nz-pneumonia](EVIDENCE.md#nz-pneumonia) · [cll-serum](EVIDENCE.md#cll-serum) · [cll-before-after](EVIDENCE.md#cll-before-after) · [cll-periods](EVIDENCE.md#cll-periods)

<a id="read.stop"></a>
### Treatment discontinuation after an adverse event

*Host measurement · Atlas draft* · `read.stop`

Stopping the study drug after a recorded adverse event, as classified in the study.

**Distinguish** — Someone who stopped the assigned treatment may still contribute follow-up. This measure can include noninfectious reasons.

Also indexed under · Study drug discontinuation

Questions · [Antibodies against the graft](ATLAS.md#transplant-dsa)

Evidence · [transform-stop](EVIDENCE.md#transform-stop)

<a id="da.treatment-episode"></a>
### Treatment episode

*Design or analysis term · First dictionary* · `da.treatment-episode`

A continuous period on one treatment, used as the unit of analysis. One person can contribute more than one.

**Distinguish** — Person with at least one event; Episode as unit of count

Source wording · Karlqvist 2024 Swedish registers: unit of analysis; one person can contribute more than one \[P02-P9\]

Clinical settings · [VEXAS and concurrent marrow disease](SETTINGS.md#vexas)

Questions · [Inflammation and treatment changes in VEXAS](ATLAS.md#vexas-course) · [Cell changes and cancer treatment courses](ATLAS.md#checkpoint-courses)

Evidence · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [ad-bioday](EVIDENCE.md#ad-bioday) · [vexas-continuing](EVIDENCE.md#vexas-continuing) · [vexas-uk-safety](EVIDENCE.md#vexas-uk-safety) · [ipi-alone-records](EVIDENCE.md#ipi-alone-records) · [ipi-combo-records](EVIDENCE.md#ipi-combo-records) · [vexas-tocilizumab](EVIDENCE.md#vexas-tocilizumab) · [vexas-anakinra](EVIDENCE.md#vexas-anakinra) · [vexas-azacitidine](EVIDENCE.md#vexas-azacitidine)

Prior inventory · [P02-P9](INVENTORY.md#p02-p9), [P03-P11](INVENTORY.md#p03-p11)

<a id="hm.trough-igg"></a>
### Trough IgG

*Host measurement · First dictionary* · `hm.trough-igg`

Serum IgG concentration measured just before the next dose of immunoglobulin replacement, the lowest point of the dosing interval.

**Distinguish** — Own antibody production; IgG at any time after a first dose; Functional antibody activity

Source wording · ROYAL-FREE-CVID: "Serum IgG level measured immediately before the next immunoglobulin replacement is administered" \[Table II, footnote; P05-P3\]

Broader concept · [Serum immunoglobulin concentration](#hm.serum-immunoglobulin-concentration)

Questions · [Episodes, people and observation time](ATLAS.md#replacement-endpoints)

Evidence · [P05-H1](EVIDENCE.md#p05-h1) · [cvid-trough](EVIDENCE.md#cvid-trough)

Prior inventory · [P05-P2](INVENTORY.md#p05-p2), [P05-P3](INVENTORY.md#p05-p3), [P05-P4](INVENTORY.md#p05-p4), [P05-P10](INVENTORY.md#p05-p10), [P05-H1](INVENTORY.md#p05-h1)

<a id="mol.tryptase"></a>
### Tryptase

*Molecule or complex · Atlas draft* · `mol.tryptase`

A family of proteases abundant in mast cell granules. Blood measurements are used to investigate mast cell burden or activation in context.

**Distinguish** — Baseline concentration, a transient increase during an event and the number of cells in a particular skin sample are distinct.

- Example gene · [HGNC:12019](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:12019) · TPSAB1 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:Q15661 · Encodes the linked example Q15661.
- Example gene · [HGNC:14120](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:14120) · TPSB2 (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P20231 · Encodes the linked example P20231.
- Example protein · [UniProtKB:P20231](https://www.uniprot.org/uniprotkb/P20231/entry) · Tryptase beta-2 (Reviewed human record, checked 2026-12-27) · paired with HGNC:14120 · Example of a human mast-cell tryptase. Interpretation of a total concentration does not require resolution to one form.
- Example protein · [UniProtKB:Q15661](https://www.uniprot.org/uniprotkb/Q15661/entry) · Tryptase alpha/beta-1 (Reviewed human record, checked 2026-12-27) · paired with HGNC:12019 · Example of a human mast-cell tryptase. Interpretation of a total concentration does not require resolution to one form.

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

Evidence · [mast-receptor](EVIDENCE.md#mast-receptor) · [mast-inducible](EVIDENCE.md#mast-inducible) · [mast-spontaneous](EVIDENCE.md#mast-spontaneous)

<a id="read.tst"></a>
### Tuberculin skin test

*Host measurement · Atlas draft* · `read.tst`

An in vivo assessment of delayed cutaneous reactivity to tuberculin, interpreted using a defined threshold and clinical context.

**Distinguish** — A skin response, a blood assay and an adjudicated episode of tuberculosis are different endpoints.

Also indexed under · TST · Mantoux test

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

Evidence · [tb-controls](EVIDENCE.md#tb-controls) · [tb-screens](EVIDENCE.md#tb-screens) · [tb-pair](EVIDENCE.md#tb-pair) · [tb-incident](EVIDENCE.md#tb-incident)

<a id="ev.tb-disease"></a>
### Tuberculosis disease

*Clinical event · First dictionary* · `ev.tb-disease`

Illness caused by Mycobacterium tuberculosis, with clinical, radiologic or laboratory findings. Surveillance counts each occurrence in a person as a case.

**Distinguish** — Tuberculosis infection without disease; Presumptive tuberculosis

Also indexed under · TB case; person with presumptive TB (WHO)

Source wording · WHO-TB-SURVEILLANCE-2024: TB case: "The occurrence of TB disease in a person." (Table 3.3, page 14) \[C3-O2\]

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

Evidence · [tb-incident](EVIDENCE.md#tb-incident) · [tb-era](EVIDENCE.md#tb-era) · [blantyre-symptoms](EVIDENCE.md#blantyre-symptoms) · [blantyre-imaging](EVIDENCE.md#blantyre-imaging)

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O2](INVENTORY.md#c3-o2), [C3-O4](INVENTORY.md#c3-o4)

<a id="ev.tb-disease-confirmed"></a>
### Tuberculosis disease, bacteriologically confirmed

*Clinical event · First dictionary* · `ev.tb-disease-confirmed`

Tuberculosis disease in which the organism was shown by a laboratory test on a specimen. Sources differ on which tests count.

**Distinguish** — Tuberculosis disease, suspected; Tuberculosis disease, clinically diagnosed

Also indexed under · Bacteriologically confirmed (WHO) · TB disease, confirmed or suspected (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: confirmed: M.tb identified by culture or molecular testing (page 9) \[C3-O1\] \| WHO-TB-SURVEILLANCE-2024: "A person from whom a biological specimen is positive by a WHO-recommended rapid diagnostic test, culture, or smear microscopy." \[Table 3.4, page 14; C3-O2\]

Broader concept · [Tuberculosis disease](#ev.tb-disease)

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O2](INVENTORY.md#c3-o2)

<a id="ev.tb-disease-clinically-diagnosed"></a>
### Tuberculosis disease, clinically diagnosed

*Clinical event · First dictionary* · `ev.tb-disease-clinically-diagnosed`

Tuberculosis disease that does not meet the criteria for bacteriological confirmation but that a medical practitioner has diagnosed and decided to treat with a full course.

**Distinguish** — Tuberculosis disease, suspected; a diagnosis without a treatment decision; Tuberculosis disease, bacteriologically confirmed

Also indexed under · Clinically diagnosed (WHO)

Source wording · WHO-TB-SURVEILLANCE-2024: criteria for bacteriological confirmation not met; a practitioner has diagnosed TB disease and decided to give a full course of treatment \[C3-O2\]

Broader concept · [Tuberculosis disease](#ev.tb-disease)

Prior inventory · [C3-O2](INVENTORY.md#c3-o2)

<a id="ev.tb-disease-suspected"></a>
### Tuberculosis disease, suspected

*Clinical event · First dictionary* · `ev.tb-disease-suspected`

Tuberculosis disease reported on compatible clinical or radiologic findings when microbiological tests are not positive.

**Distinguish** — Tuberculosis disease, bacteriologically confirmed; Tuberculosis disease, clinically diagnosed; Presumptive tuberculosis

Also indexed under · TB disease, confirmed or suspected (IDSA)

Source wording · IDSA-2026-IMMUNOMODULATORS: suspected: compatible clinical or radiologic findings, microbiology not positive (page 9) \[C3-O1\]

Broader concept · [Tuberculosis disease](#ev.tb-disease)

Prior inventory · [C3-O1](INVENTORY.md#c3-o1)

<a id="ev.tb-infection"></a>
### Tuberculosis infection without disease

*Clinical event · First dictionary* · `ev.tb-infection`

A state in which a person shows an immune response to Mycobacterium tuberculosis antigens on a skin or blood test and has no clinical or radiologic sign of tuberculosis disease. Formerly called latent.

**Distinguish** — Tuberculosis disease; Conversion of a tuberculosis immune test; direct detection of the organism; a new infection; exposure; Asymptomatic tuberculosis disease

Also indexed under · Asymptomatic (two senses) · M.tb infection; latent TB infection (IDSA) · TB infection (WHO)

Source wording · IDSA-2026-IMMUNOMODULATORS: asymptomatic, no radiologic or clinical findings of TB disease, positive tuberculin skin test or interferon gamma release assay (page 9) \[C3-O1\] \| WHO-TB-SURVEILLANCE-2024: "A state of persistent immune response to stimulation by M. tuberculosis antigens with no evidence of the clinical manifestations of TB disease." \[C3-O2\]

Questions · [Interpreting immune tests during therapy](ATLAS.md#screening-context)

Evidence · [tb-screens](EVIDENCE.md#tb-screens) · [tb-pair](EVIDENCE.md#tb-pair) · [tb-incident](EVIDENCE.md#tb-incident)

Prior inventory · [C3-O1](INVENTORY.md#c3-o1), [C3-O2](INVENTORY.md#c3-o2), [C3-O4](INVENTORY.md#c3-o4)

<a id="mol.tnf"></a>
### Tumor necrosis factor

*Molecule or complex · Atlas draft* · `mol.tnf`

A cytokine made by several cell types during inflammation. A blood concentration and the amount produced by sampled cells answer different questions.

**Distinguish** — Production, receptor engagement and effects on tissue require separate observations.

Also indexed under · TNF · TNF-α · TNF-alpha

- Encoding gene · [HGNC:11892](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:11892) · TNF (UniProtKB cross-reference, checked 2026-12-27) · paired with UniProtKB:P01375
- Human protein · [UniProtKB:P01375](https://www.uniprot.org/uniprotkb/P01375/entry) · Tumor necrosis factor (Reviewed human record, checked 2026-12-27) · paired with HGNC:11892

Questions · [Early signals after vaccination](ATLAS.md#adjuvant-response) · [Blood signals around surgery](ATLAS.md#signals-surgery)

Evidence · [sepsis-output](EVIDENCE.md#sepsis-output) · [icu-output](EVIDENCE.md#icu-output) · [resection-tnf](EVIDENCE.md#resection-tnf) · [urate-protein](EVIDENCE.md#urate-protein) · [adjuvant-signal](EVIDENCE.md#adjuvant-signal) · [rtss-tcells](EVIDENCE.md#rtss-tcells) · [activate-immune](EVIDENCE.md#activate-immune) · [mott-output](EVIDENCE.md#mott-output) · [mott-serum](EVIDENCE.md#mott-serum) · [mott-day](EVIDENCE.md#mott-day) · [cardiac-reversing](EVIDENCE.md#cardiac-reversing) · [periop-paired](EVIDENCE.md#periop-paired) · [periop-illness](EVIDENCE.md#periop-illness)

<a id="state.t1d"></a>
### Type 1 diabetes

*Immune state · Atlas draft* · `state.t1d`

A form of diabetes in which loss of insulin-producing beta cells is often associated with islet autoimmunity.

**Distinguish** — Islet autoantibodies, glucose intolerance, clinical diagnosis and residual insulin production describe different stages or outcomes.

Also indexed under · T1D · autoimmune diabetes

- Concept · [MONDO:0005147](https://purl.obolibrary.org/obo/MONDO_0005147) · type 1 diabetes mellitus (2026-12-01, checked 2026-12-27)

Clinical settings · [Targeted treatment in distinct inflammatory conditions](SETTINGS.md#inflammatory-trials)

Questions · [Recall during B-cell recovery](ATLAS.md#recovered-recall) · [Self-tolerance and residual insulin production](ATLAS.md#islet-regulation)

Evidence · [trialnet-existing](EVIDENCE.md#trialnet-existing) · [trialnet-recall](EVIDENCE.md#trialnet-recall) · [trialnet-b-count](EVIDENCE.md#trialnet-b-count) · [stage1-regulators](EVIDENCE.md#stage1-regulators) · [stage1-progression](EVIDENCE.md#stage1-progression) · [newdiabetes-cpeptide](EVIDENCE.md#newdiabetes-cpeptide) · [newdiabetes-infection](EVIDENCE.md#newdiabetes-infection) · [newdiabetes-influenza](EVIDENCE.md#newdiabetes-influenza) · [newdiabetes-tetanus](EVIDENCE.md#newdiabetes-tetanus)

<a id="read.ifngs"></a>
### Type I interferon gene expression score

*Host measurement · Atlas draft* · `read.ifngs`

A summary of expression across a study-defined set of genes that respond to interferons.

**Distinguish** — It does not quantify a single secreted interferon or identify the cell that made it.

Also indexed under · IFNGS · interferon signature

Questions · [Sources of a tissue interferon response](ATLAS.md#interferon-source)

Evidence · [lilac-skin](EVIDENCE.md#lilac-skin) · [lilac-rna](EVIDENCE.md#lilac-rna) · [lilac-correlation](EVIDENCE.md#lilac-correlation) · [lupus-sources](EVIDENCE.md#lupus-sources)

<a id="is.ulcerative-colitis"></a>
### Ulcerative colitis

*Immune state · First dictionary* · `is.ulcerative-colitis`

Chronic inflammatory bowel disease in which inflammation is confined to the mucosa of the colon and rectum.

**Distinguish** — Crohn's disease

Also indexed under · UC

Broader concept · [Inflammatory bowel disease](#is.inflammatory-bowel-disease)

- Concept · [MONDO:0005101](https://purl.obolibrary.org/obo/MONDO_0005101) · ulcerative colitis (2026-12-01, checked 2026-12-27)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy) · [Chronic intestinal disease and tissue findings](SETTINGS.md#mucosal-history)

Questions · [Hospital records and infection](ATLAS.md#bowel-hospital)

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P02-P1](EVIDENCE.md#p02-p1) · [P02-P3](EVIDENCE.md#p02-p3) · [P02-P12](EVIDENCE.md#p02-p12) · [uc-detection](EVIDENCE.md#uc-detection) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [checkpoint-cd8](EVIDENCE.md#checkpoint-cd8) · [varsity-early](EVIDENCE.md#varsity-early) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [bowel-b-cells](EVIDENCE.md#bowel-b-cells) · [bowel-quiescent](EVIDENCE.md#bowel-quiescent) · [bowel-colonoscopy](EVIDENCE.md#bowel-colonoscopy) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-weighting](EVIDENCE.md#bowel-weighting) · [gemini-clostridial](EVIDENCE.md#gemini-clostridial) · [bowel-coded](EVIDENCE.md#bowel-coded) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [varsity-both](EVIDENCE.md#varsity-both)

Prior inventory · [P02-H1](INVENTORY.md#p02-h1), [P02-H2](INVENTORY.md#p02-h2), [P02-H3](INVENTORY.md#p02-h3), [P02-H6](INVENTORY.md#p02-h6), [P02-H7](INVENTORY.md#p02-h7), [P02-P1](INVENTORY.md#p02-p1), [P02-P2](INVENTORY.md#p02-p2), [P02-P3](INVENTORY.md#p02-p3), [P02-P4](INVENTORY.md#p02-p4), [P02-P5](INVENTORY.md#p02-p5), [P02-P6](INVENTORY.md#p02-p6), [P02-P7](INVENTORY.md#p02-p7), [P02-P8](INVENTORY.md#p02-p8), [P02-C1](INVENTORY.md#p02-c1), [P02-P9](INVENTORY.md#p02-p9), [P02-P10](INVENTORY.md#p02-p10), [P02-P11](INVENTORY.md#p02-p11), [P02-P12](INVENTORY.md#p02-p12), [P02-C3](INVENTORY.md#p02-c3)

<a id="site.cord"></a>
### Umbilical cord blood

*Tissue or compartment · Atlas draft* · `site.cord`

Blood obtained from the fetal circulation at delivery. Studies compare it with maternal serum or later infant samples.

**Distinguish** — A concentration at birth cannot establish how long a response persists.

- Concept · [UBERON:0012168](https://purl.obolibrary.org/obo/UBERON_0012168) · umbilical cord blood (2026-11-05, checked 2026-12-27)

Questions · [Signals in early infancy](ATLAS.md#neonatal-response) · [Antibody function at birth](ATLAS.md#cord-function)

Evidence · [nepal-cord](EVIDENCE.md#nepal-cord) · [gbs-transfer](EVIDENCE.md#gbs-transfer) · [gbs-persistence](EVIDENCE.md#gbs-persistence) · [gbs-activity](EVIDENCE.md#gbs-activity) · [gbs-matched-a](EVIDENCE.md#gbs-matched-a) · [gbs-matched-b](EVIDENCE.md#gbs-matched-b) · [neonatal-display](EVIDENCE.md#neonatal-display) · [ureca-transcript](EVIDENCE.md#ureca-transcript) · [ureca-colds](EVIDENCE.md#ureca-colds)

<a id="pt.cord-graft"></a>
### Umbilical cord blood transplantation

*Perturbation · Atlas draft* · `pt.cord-graft`

A donor blood-forming cell transplant using cells collected from umbilical cord blood. A transplant may use one collected unit or more than one.

**Distinguish** — The number of units and total cell count describe the graft. Engraftment, recovery of lymphocyte function and illness describe different outcomes in the recipient.

Also indexed under · Cord blood transplant · UCBT

Study comparisons · [Cell therapies, grafts and surgery](INTERVENTIONS.md#tx-pt.cord-graft)

Clinical settings · [Blood-forming cell transplantation](SETTINGS.md#hematopoietic)

Questions · [Recovery after cord blood transplantation](ATLAS.md#cord-blood)

Evidence · [cord-neutrophils](EVIDENCE.md#cord-neutrophils) · [cord-lymphocytes](EVIDENCE.md#cord-lymphocytes) · [cord-infection](EVIDENCE.md#cord-infection) · [cord-expanded-anc](EVIDENCE.md#cord-expanded-anc) · [cord-expanded-events](EVIDENCE.md#cord-expanded-events) · [cord-expanded-risk](EVIDENCE.md#cord-expanded-risk) · [cord-expanded-days](EVIDENCE.md#cord-expanded-days)

<a id="ev.uncomplicated-malaria"></a>
### Uncomplicated malaria

*Clinical event · First dictionary* · `ev.uncomplicated-malaria`

Symptomatic malaria parasitaemia without signs of severity or of vital organ dysfunction.

**Distinguish** — Clinical malaria (fever plus parasitaemia); Severe malaria

Also indexed under · Uncomplicated malaria (WHO)

Source wording · WHO malaria terminology: "Symptomatic malaria parasitaemia without signs of severity or evidence of vital organ dysfunction" \[page 23\]

Broader concept · [Malaria](#ev.malaria)

<a id="da.unstimulated-control-culture"></a>
### Unstimulated control culture

*Design or analysis term · First dictionary* · `da.unstimulated-control-culture`

A portion of the same person's cells cultured for the same time without the stimulus, used as the reference for the stimulated portion.

**Distinguish** — a healthy control person; a value measured in blood before culture

Also indexed under · Control · Unstimulated; basal

Source wording · KANG2018-SLE-PBMC-IFNB: "control": the untreated aliquot of the same donor's PBMC, cultured for the same time and pooled separately \[H1-O1\] \| HFGP-200FG: "unstimulated", "basal": the same person's PBMC cultured without a stimulus \[H2-O2\]

Evidence · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [ifnb-cells](EVIDENCE.md#ifnb-cells) · [hfgp-spread](EVIDENCE.md#hfgp-spread)

Prior inventory · [H1-O1](INVENTORY.md#h1-o1), [H1-O2](INVENTORY.md#h1-o2), [H1-O3](INVENTORY.md#h1-o3), [H2-O1](INVENTORY.md#h2-o1), [H2-O2](INVENTORY.md#h2-o2)

<a id="drug.upadacitinib"></a>
### Upadacitinib

*Perturbation · Atlas draft* · `drug.upadacitinib`

A Janus kinase inhibitor represented in arthritis vaccine studies and clinical dermatology follow-up.

**Distinguish** — A response during ongoing therapy cannot identify what would have happened without it.

- Ingredient · [RxNorm:2196092](https://rxnav.nlm.nih.gov/REST/rxcui/2196092/properties.json) · upadacitinib (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Drugs acting within cells](INTERVENTIONS.md#tx-drug.upadacitinib)

Questions · [Which definition makes someone a responder?](ATLAS.md#jak-responses)

Evidence · [ad-bioday](EVIDENCE.md#ad-bioday) · [balance-pcv](EVIDENCE.md#balance-pcv)

<a id="og.upper-respiratory-tract-infection"></a>
### Upper respiratory tract infection

*Organism or syndrome · First dictionary* · `og.upper-respiratory-tract-infection`

Infection of the nose, throat or sinuses, counted as a clinical syndrome or a coded adverse-event term whatever the organism.

**Distinguish** — Pneumonia

Clinical settings · [Immune measurements at birth or in infancy](SETTINGS.md#newborn-response)

Evidence · [gout-infection](EVIDENCE.md#gout-infection) · [siga-history-other](EVIDENCE.md#siga-history-other) · [siga-nasal-history](EVIDENCE.md#siga-nasal-history) · [lilac-registry](EVIDENCE.md#lilac-registry) · [subclass-clinical](EVIDENCE.md#subclass-clinical) · [hae-respiratory](EVIDENCE.md#hae-respiratory) · [ureca-colds](EVIDENCE.md#ureca-colds) · [peli-events](EVIDENCE.md#peli-events) · [leap-uri](EVIDENCE.md#leap-uri) · [palisade-uri](EVIDENCE.md#palisade-uri) · [gap-uri](EVIDENCE.md#gap-uri) · [tralo-urti](EVIDENCE.md#tralo-urti)

Prior inventory · [P01-P3](INVENTORY.md#p01-p3), [P02-P3](INVENTORY.md#p02-p3)

<a id="mol.urate"></a>
### Urate

*Molecule or complex · Atlas draft* · `mol.urate`

A product of human purine metabolism present in body fluids. Monosodium urate crystals can form in tissues.

**Distinguish** — Dissolved urate, crystals and a symptomatic gout flare represent different levels of observation.

Also indexed under · uric acid · MSU

Questions · [Urate and sterile inflammation](ATLAS.md#urate-form)

Evidence · [urate-protein](EVIDENCE.md#urate-protein) · [urate-history](EVIDENCE.md#urate-history) · [urate-monocytes](EVIDENCE.md#urate-monocytes)

<a id="read.lactulose"></a>
### Urinary lactulose recovery

*Host measurement · Atlas draft* · `read.lactulose`

The amount or proportion of the intestinal probe lactulose recovered in urine over a study interval.

**Distinguish** — An individual probe can change without a clear difference in a ratio that incorporates a second probe. Neither directly detects movement of bacteria across tissue.

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

Evidence · [zinc-probes](EVIDENCE.md#zinc-probes)

<a id="og.urinary-tract-infection"></a>
### Urinary tract infection

*Organism or syndrome · First dictionary* · `og.urinary-tract-infection`

Infection of the bladder or kidneys, counted as a clinical syndrome or a coded adverse-event term.

Evidence · [ipi-urinary](EVIDENCE.md#ipi-urinary)

Prior inventory · [P01-P3](INVENTORY.md#p01-p3)

<a id="event.antiviral-use"></a>
### Use of infection-directed therapy

*Clinical event · Atlas draft* · `event.antiviral-use`

Receipt of treatment for infection or a study-defined signal for early intervention.

**Distinguish** — A decision to treat depends on surveillance and treatment criteria. It can precede clinically apparent disease.

Also indexed under · Antiviral treatment decision

Evidence · [cmv-treatment-use](EVIDENCE.md#cmv-treatment-use)

<a id="pt.ustekinumab"></a>
### Ustekinumab (anti-IL-12/23)

*Perturbation · First dictionary* · `pt.ustekinumab`

An antibody to the subunit shared by interleukin 12 and interleukin 23.

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

- Ingredient · [RxNorm:847083](https://rxnav.nlm.nih.gov/REST/rxcui/847083/properties.json) · ustekinumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Signals between cells](INTERVENTIONS.md#tx-pt.ustekinumab)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy)

Questions · [Clinical and endoscopic remission in Crohn’s disease](ATLAS.md#crohn-therapy) · [What counts as mucosal healing?](ATLAS.md#crohn-monitoring)

Evidence · [bowel-crohn](EVIDENCE.md#bowel-crohn) · [uniti-biopsy](EVIDENCE.md#uniti-biopsy) · [seavue-remission](EVIDENCE.md#seavue-remission) · [seavue-scope](EVIDENCE.md#seavue-scope) · [seavue-serious](EVIDENCE.md#seavue-serious) · [stardust-response](EVIDENCE.md#stardust-response) · [stardust-ulcers](EVIDENCE.md#stardust-ulcers) · [stardust-respiratory](EVIDENCE.md#stardust-respiratory) · [cal-ust-tnf](EVIDENCE.md#cal-ust-tnf) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo)

Prior inventory · [P02-C2](INVENTORY.md#p02-c2)

<a id="pt.new-antigen-vaccination"></a>
### Vaccination with a new antigen

*Perturbation · First dictionary* · `pt.new-antigen-vaccination`

A vaccine whose antigen the person has not met before, so that antibody measured afterwards was made by that person as a first response.

**Distinguish** — booster response; antibody carried in donor IgG

Also indexed under · New antigen

Source wording · ROME-NAPLES-PAD-MRNA-VACCINE: Spike in an mRNA vaccine \[P05-H2\] \| VIENNA-HYPOGAMMA: tick-borne encephalitis virus vaccine, with the infused lots checked for low specific antibody \[P05-H8\]

Study comparisons · [Diagnostic and experimental probes](INTERVENTIONS.md#tx-pt.new-antigen-vaccination)

Questions · [A cell count, a first response and recall](ATLAS.md#transplant-probes)

Evidence · [ra-new](EVIDENCE.md#ra-new) · [vienna-new](EVIDENCE.md#vienna-new) · [amc-primary](EVIDENCE.md#amc-primary)

Prior inventory · [P05-H2](INVENTORY.md#p05-h2), [P05-H8](INVENTORY.md#p05-h8)

<a id="da.vaccine-efficacy"></a>
### Vaccine efficacy

*Design or analysis term · First dictionary* · `da.vaccine-efficacy`

The proportional reduction in the rate of a clinical event in vaccinated people compared with unvaccinated people: one minus the rate ratio.

**Distinguish** — Vaccine response rate

Source wording · ZOE-HSCT: 1 minus the rate ratio for first confirmed zoster \[P04-P1\]

Evidence · [P04-P1](EVIDENCE.md#p04-p1) · [varicella-country](EVIDENCE.md#varicella-country) · [measles-workplace](EVIDENCE.md#measles-workplace) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [v212-zoster](EVIDENCE.md#v212-zoster) · [v212-cancer-illness](EVIDENCE.md#v212-cancer-illness) · [zoe-fifty](EVIDENCE.md#zoe-fifty) · [zoe-seventy](EVIDENCE.md#zoe-seventy)

Prior inventory · [P04-P1](INVENTORY.md#p04-p1), [P04-P3](INVENTORY.md#p04-p3), [P04-P7](INVENTORY.md#p04-p7), [P04-P9](INVENTORY.md#p04-p9), [P04-C1](INVENTORY.md#p04-c1)

<a id="da.vaccine-response-rate"></a>
### Vaccine response rate

*Design or analysis term · First dictionary* · `da.vaccine-response-rate`

The share of vaccinated people who meet a stated response definition for antibody or T cells.

**Distinguish** — Vaccine efficacy

Source wording · ZOE-HSCT: share of people who meet the response definition for antibody or CD4 T cells \[P04-H9, P04-H2\]

Evidence · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [pad-cellular](EVIDENCE.md#pad-cellular) · [reims-threshold](EVIDENCE.md#reims-threshold) · [reims-fold](EVIDENCE.md#reims-fold) · [tralo-tetanus](EVIDENCE.md#tralo-tetanus) · [tralo-mening](EVIDENCE.md#tralo-mening) · [tralo-trial-summary](EVIDENCE.md#tralo-trial-summary) · [sot-ha-response](EVIDENCE.md#sot-ha-response)

Prior inventory · [P02-H4](INVENTORY.md#p02-h4), [P02-H5](INVENTORY.md#p02-h5), [P04-C2](INVENTORY.md#p04-c2), [P04-H2](INVENTORY.md#p04-h2), [P04-H4](INVENTORY.md#p04-h4), [P04-H9](INVENTORY.md#p04-h9), [P04-H10](INVENTORY.md#p04-h10), [P05-H4](INVENTORY.md#p05-h4), [P05-H7](INVENTORY.md#p05-h7)

<a id="event.varicella"></a>
### Varicella

*Clinical event · Atlas draft* · `event.varicella`

The primary clinical illness caused by varicella-zoster virus. Research reports often count a first confirmed case after a specified interval following vaccination.

**Distinguish** — Subsequent reactivation as shingles is a different clinical event. A compatible rash may be unconfirmed.

Also indexed under · Chickenpox · Chicken pox · Breakthrough varicella

Clinical settings · [Childhood vaccination against varicella](SETTINGS.md#varicella)

Questions · [Sustaining antibody production](ATLAS.md#secretion-persistence)

Evidence · [varicella-phase-b](EVIDENCE.md#varicella-phase-b) · [varicella-marker](EVIDENCE.md#varicella-marker) · [varicella-country](EVIDENCE.md#varicella-country) · [varicella-clinical](EVIDENCE.md#varicella-clinical)

<a id="og.varicella-zoster-virus"></a>
### Varicella-zoster virus

*Organism or syndrome · First dictionary* · `og.varicella-zoster-virus`

The herpesvirus that causes varicella on first infection, stays latent in nerve ganglia, and causes herpes zoster when it reactivates.

**Distinguish** — Herpes simplex virus

Also indexed under · VZV · Varicella zoster virus

Questions · [Recall after transplantation](ATLAS.md#zoster-recall) · [Timing of reactivation](ATLAS.md#zoster-order) · [Recall in older adults](ATLAS.md#zoster-age)

Evidence · [P04-H1](EVIDENCE.md#p04-h1) · [P04-P1](EVIDENCE.md#p04-p1) · [P04-H6](EVIDENCE.md#p04-h6) · [P04-H7](EVIDENCE.md#p04-h7) · [P04-P10](EVIDENCE.md#p04-p10) · [vz-diversity](EVIDENCE.md#vz-diversity) · [marrow-varicella](EVIDENCE.md#marrow-varicella) · [sps-recall](EVIDENCE.md#sps-recall) · [sps-zoster](EVIDENCE.md#sps-zoster) · [sps-neuralgia](EVIDENCE.md#sps-neuralgia) · [sps-course](EVIDENCE.md#sps-course) · [lilac-infections](EVIDENCE.md#lilac-infections) · [varicella-gmc](EVIDENCE.md#varicella-gmc) · [varicella-positive](EVIDENCE.md#varicella-positive) · [varicella-phase-b](EVIDENCE.md#varicella-phase-b) · [varicella-marker](EVIDENCE.md#varicella-marker) · [varicella-country](EVIDENCE.md#varicella-country) · [varicella-earlier](EVIDENCE.md#varicella-earlier) · [varicella-clinical](EVIDENCE.md#varicella-clinical) · [zoe-sets](EVIDENCE.md#zoe-sets) · [zoe-cells](EVIDENCE.md#zoe-cells) · [zoe-cell-response](EVIDENCE.md#zoe-cell-response) · [zoe-antibody-age](EVIDENCE.md#zoe-antibody-age) · [zoe-antibody-diagnosis](EVIDENCE.md#zoe-antibody-diagnosis) · [zoe-cell-diagnosis](EVIDENCE.md#zoe-cell-diagnosis) · [zoe-diagnosis](EVIDENCE.md#zoe-diagnosis) · [zoe-all](EVIDENCE.md#zoe-all) · [zoe-review](EVIDENCE.md#zoe-review) · [zoe-neuralgia](EVIDENCE.md#zoe-neuralgia) · [zoe-admissions](EVIDENCE.md#zoe-admissions) · [zoe-background](EVIDENCE.md#zoe-background) · [zoe-serious](EVIDENCE.md#zoe-serious) · [zoe-course](EVIDENCE.md#zoe-course) · [zoe-donor](EVIDENCE.md#zoe-donor) · [transplant-early](EVIDENCE.md#transplant-early) · [transplant-early-igg](EVIDENCE.md#transplant-early-igg) · [v212-titre](EVIDENCE.md#v212-titre) · [v212-spots](EVIDENCE.md#v212-spots) · [v212-zoster](EVIDENCE.md#v212-zoster) · [v212-cancer-marker](EVIDENCE.md#v212-cancer-marker) · [v212-cancer-illness](EVIDENCE.md#v212-cancer-illness) · [bmt-proliferation](EVIDENCE.md#bmt-proliferation) · [bmt-reactivation](EVIDENCE.md#bmt-reactivation) · [zoe-older-antibody](EVIDENCE.md#zoe-older-antibody) · [zoe-older-cells](EVIDENCE.md#zoe-older-cells) · [zoe-fifty](EVIDENCE.md#zoe-fifty) · [zoe-seventy](EVIDENCE.md#zoe-seventy) · [zoe-clones](EVIDENCE.md#zoe-clones) · [oral-surveillance-zoster](EVIDENCE.md#oral-surveillance-zoster)

Prior inventory · [P04-P1](INVENTORY.md#p04-p1), [P04-P2](INVENTORY.md#p04-p2), [P04-P3](INVENTORY.md#p04-p3), [P04-P4](INVENTORY.md#p04-p4), [P04-P5](INVENTORY.md#p04-p5), [P04-P6](INVENTORY.md#p04-p6), [P04-P7](INVENTORY.md#p04-p7), [P04-P8](INVENTORY.md#p04-p8), [P04-P9](INVENTORY.md#p04-p9), [P04-P10](INVENTORY.md#p04-p10), [P04-P11](INVENTORY.md#p04-p11), [P04-C1](INVENTORY.md#p04-c1), [P04-C2](INVENTORY.md#p04-c2), [P04-C3](INVENTORY.md#p04-c3), [P04-H1](INVENTORY.md#p04-h1), [P04-H2](INVENTORY.md#p04-h2), [P04-H3](INVENTORY.md#p04-h3), [P04-H4](INVENTORY.md#p04-h4), [P04-H5](INVENTORY.md#p04-h5), [P04-H6](INVENTORY.md#p04-h6), [P04-H7](INVENTORY.md#p04-h7), [P04-H8](INVENTORY.md#p04-h8), [P04-H9](INVENTORY.md#p04-h9), [P04-H10](INVENTORY.md#p04-h10), [P04-H11](INVENTORY.md#p04-h11)

<a id="pt.vedolizumab"></a>
### Vedolizumab (anti-α4β7 integrin)

*Perturbation · First dictionary* · `pt.vedolizumab`

An antibody to the α4β7 integrin that limits the homing of lymphocytes to the gut, given for inflammatory bowel disease.

**Distinguish** — Anti-TNF therapy

Also indexed under · VDZ

Broader concept · [Targeted immunomodulatory drug](#pt.targeted-immunomodulator)

- Ingredient · [RxNorm:1538097](https://rxnav.nlm.nih.gov/REST/rxcui/1538097/properties.json) · vedolizumab (07-Dec-2026, checked 2026-12-27) · Ingredient only. Formulation and treatment schedule are study-specific.

Study comparisons · [Cell activation, numbers and movement](INTERVENTIONS.md#tx-pt.vedolizumab)

Clinical settings · [Biologic treatment and inflammatory bowel disease](SETTINGS.md#bowel-therapy)

Questions · [Immune cells in the colon](ATLAS.md#gut-trafficking) · [Responses to oral and injected antigens](ATLAS.md#gut-vaccines) · [Recognition of supplied fragments](ATLAS.md#peptide-readout) · [Intestinal inflammation](ATLAS.md#gut-regulation)

Evidence · [P02-H2](EVIDENCE.md#p02-h2) · [P02-P1](EVIDENCE.md#p02-p1) · [P02-P3](EVIDENCE.md#p02-p3) · [P02-P12](EVIDENCE.md#p02-p12) · [gut-oral](EVIDENCE.md#gut-oral) · [gut-injected](EVIDENCE.md#gut-injected) · [uc-detection](EVIDENCE.md#uc-detection) · [gut-integrin-t](EVIDENCE.md#gut-integrin-t) · [gut-integrin-plasma](EVIDENCE.md#gut-integrin-plasma) · [gut-dendritic](EVIDENCE.md#gut-dendritic) · [clarity-serology](EVIDENCE.md#clarity-serology) · [clarity-cell](EVIDENCE.md#clarity-cell) · [clarity-both](EVIDENCE.md#clarity-both) · [clarity-test](EVIDENCE.md#clarity-test) · [clarity-admissions](EVIDENCE.md#clarity-admissions) · [varsity-early](EVIDENCE.md#varsity-early) · [varsity-scope](EVIDENCE.md#varsity-scope) · [varsity-remission](EVIDENCE.md#varsity-remission) · [varsity-withdrawal](EVIDENCE.md#varsity-withdrawal) · [varsity-adverse](EVIDENCE.md#varsity-adverse) · [bowel-b-cells](EVIDENCE.md#bowel-b-cells) · [bowel-silent](EVIDENCE.md#bowel-silent) · [bowel-tested](EVIDENCE.md#bowel-tested) · [bowel-weighting](EVIDENCE.md#bowel-weighting) · [gemini-clostridial](EVIDENCE.md#gemini-clostridial) · [bowel-coded](EVIDENCE.md#bowel-coded) · [bowel-multinational](EVIDENCE.md#bowel-multinational) · [bowel-sweden](EVIDENCE.md#bowel-sweden) · [varsity-both](EVIDENCE.md#varsity-both) · [cal-ust-vedo](EVIDENCE.md#cal-ust-vedo) · [cal-vedo-tnf](EVIDENCE.md#cal-vedo-tnf) · [gut-trajectory](EVIDENCE.md#gut-trajectory)

Prior inventory · [P02-H1](INVENTORY.md#p02-h1), [P02-H2](INVENTORY.md#p02-h2), [P02-H3](INVENTORY.md#p02-h3), [P02-H4](INVENTORY.md#p02-h4), [P02-H5](INVENTORY.md#p02-h5), [P02-H6](INVENTORY.md#p02-h6), [P02-H7](INVENTORY.md#p02-h7), [P02-P1](INVENTORY.md#p02-p1), [P02-P2](INVENTORY.md#p02-p2), [P02-P3](INVENTORY.md#p02-p3), [P02-P4](INVENTORY.md#p02-p4), [P02-P5](INVENTORY.md#p02-p5), [P02-P6](INVENTORY.md#p02-p6), [P02-P7](INVENTORY.md#p02-p7), [P02-P8](INVENTORY.md#p02-p8), [P02-P9](INVENTORY.md#p02-p9), [P02-P10](INVENTORY.md#p02-p10), [P02-P11](INVENTORY.md#p02-p11), [P02-P12](INVENTORY.md#p02-p12)

<a id="state.vexas"></a>
### VEXAS syndrome

*Immune state · Atlas draft* · `state.vexas`

An acquired inflammatory disorder associated with a somatic change in blood-forming cells. Systemic inflammation and abnormal blood counts can occur together.

**Distinguish** — The term refers to a clinical syndrome. A symptom score, a biochemical response and a blood count measure different parts of it.

Also indexed under · Vacuoles, E1 enzyme, X-linked, autoinflammatory, somatic syndrome

- Concept · [MONDO:0026777](https://purl.obolibrary.org/obo/MONDO_0026777) · VEXAS syndrome (2026-12-01, checked 2026-12-27) · Use for the confirmed clinical syndrome. The registry denominator also includes people who were only suspected of having it.

IUIS 2026 · [Acquired phenocopies](CONDITIONS.md#dx-state.vexas)

Clinical settings · [VEXAS and concurrent marrow disease](SETTINGS.md#vexas)

Questions · [Inflammation and treatment changes in VEXAS](ATLAS.md#vexas-course)

Evidence · [vexas-crp-il6](EVIDENCE.md#vexas-crp-il6) · [vexas-crp-il1](EVIDENCE.md#vexas-crp-il1) · [vexas-continuing](EVIDENCE.md#vexas-continuing) · [vexas-hematology](EVIDENCE.md#vexas-hematology) · [vexas-uk-safety](EVIDENCE.md#vexas-uk-safety) · [vexas-japan-marker](EVIDENCE.md#vexas-japan-marker) · [vexas-japan-events](EVIDENCE.md#vexas-japan-events) · [vexas-tocilizumab](EVIDENCE.md#vexas-tocilizumab) · [vexas-anakinra](EVIDENCE.md#vexas-anakinra) · [vexas-azacitidine](EVIDENCE.md#vexas-azacitidine)

<a id="read.villus"></a>
### Villus height to crypt depth ratio

*Host measurement · Atlas draft* · `read.villus`

An architectural measurement in the small intestine. Villus shortening or deeper crypts can reduce the ratio.

**Distinguish** — A one-time biopsy cannot measure all aspects of absorptive function or protection.

Also indexed under · Vh:Cd · villous height to crypt depth

Questions · [Recognizing a dietary antigen](ATLAS.md#gluten-recognition)

Evidence · [gluten-villus](EVIDENCE.md#gluten-villus) · [celiac-healing](EVIDENCE.md#celiac-healing)

<a id="event.node-virus"></a>
### Viral detection in a lymph node

*Clinical event · Atlas draft* · `event.node-virus`

Evidence of a virus in a sampled lymph node. The result pertains to that specimen and the test used.

**Distinguish** — Detection alone does not date infection or show that the virus caused the tissue changes.

Also indexed under · Lymph node viral detection

Evidence · [node-cvid-detection](EVIDENCE.md#node-cvid-detection)

<a id="state.vitiligo"></a>
### Vitiligo

*Immune state · Atlas draft* · `state.vitiligo`

A condition with localized loss of skin pigmentation involving loss or impairment of melanocytes.

**Distinguish** — A pigment score is a tissue response measure. It does not directly measure a change in cellular cytotoxicity.

- Concept · [MONDO:0008661](https://purl.obolibrary.org/obo/MONDO_0008661) · vitiligo (2026-12-01, checked 2026-12-27)

Clinical settings · [Topical care in eczema and vitiligo](SETTINGS.md#topical)

Questions · [Cell loss and visible recovery](ATLAS.md#skin-targets)

Evidence · [vitiligo-target](EVIDENCE.md#vitiligo-target) · [vitiligo-v1](EVIDENCE.md#vitiligo-v1) · [vitiligo-v2](EVIDENCE.md#vitiligo-v2) · [vitiligo-nose](EVIDENCE.md#vitiligo-nose) · [vitiligo-serious](EVIDENCE.md#vitiligo-serious)

<a id="read.walk"></a>
### Walking performance

*Host measurement · Atlas draft* · `read.walk`

Distance walked under standardized test conditions. The incremental shuttle walk and timed walk have different stopping rules.

**Distinguish** — Improvement can reflect training, motivation, muscle function and cardiopulmonary reserve. It does not locate a biological change in the lung.

Also indexed under · ISWT · incremental shuttle walk test

Questions · [Lung function after tuberculosis](ATLAS.md#lung-after-tb)

Evidence · [uganda-walk](EVIDENCE.md#uganda-walk)

<a id="read.tewl-wound"></a>
### Water loss during epidermal repair

*Host measurement · Atlas draft* · `read.tewl-wound`

Change in water passing through a healing skin surface over a defined area and time. A decline can reflect restoration of the permeability barrier.

**Distinguish** — A visibly closed wound can still lose excess water. Compare the same measurement site, interval and analysis population.

Also indexed under · Wound TEWL · Transepidermal water loss after injury

Questions · [Barrier recovery during sepsis](ATLAS.md#epidermal-restoration)

Evidence · [oulu-barrier](EVIDENCE.md#oulu-barrier) · [epidermal-recovery](EVIDENCE.md#epidermal-recovery)

<a id="pt.wash"></a>
### Water, sanitation and hygiene intervention

*Perturbation · Atlas draft* · `pt.wash`

A household or community program that changes water access or treatment, sanitation or hygiene practices.

**Distinguish** — Assignment to a program, adoption of practices and actual changes in exposure are distinct.

Also indexed under · WASH · WSH

Study comparisons · [Supportive care, activity and environment](INTERVENTIONS.md#tx-pt.wash)

Clinical settings · [Enteric illness and growth in early life](SETTINGS.md#growth)

Evidence · [wash-early](EVIDENCE.md#wash-early) · [wash-late](EVIDENCE.md#wash-late) · [wash-symptoms](EVIDENCE.md#wash-symptoms) · [wash-growth](EVIDENCE.md#wash-growth)

<a id="read.uas"></a>
### Weekly urticaria activity score

*Host measurement · Atlas draft* · `read.uas`

A seven-day summary of itch and wheals, ranging from 0 to 42 in these trials. Lower values indicate less activity.

**Distinguish** — A score at or below six, a score of zero and a negative physical provocation test describe different outcomes.

Also indexed under · UAS7

Questions · [Mast cells in chronic urticaria](ATLAS.md#mast-cell-response)

Evidence · [mast-spontaneous](EVIDENCE.md#mast-spontaneous) · [mast-phase2](EVIDENCE.md#mast-phase2)

<a id="design.weighting"></a>
### Weighting for treatment selection

*Design or analysis term · Atlas draft* · `design.weighting`

A way to compare observed groups by giving participants different contributions according to how likely their recorded treatment was, given measured characteristics.

**Distinguish** — Balance on recorded characteristics leaves open differences in unmeasured disease severity, recording and care. Sparse groups can make the estimate imprecise.

Also indexed under · IPTW · Inverse probability of treatment weighting · Marginal structural model

Questions · [Hospital records and infection](ATLAS.md#bowel-hospital)

Evidence · [bowel-weighting](EVIDENCE.md#bowel-weighting)

<a id="is.whim-syndrome"></a>
### WHIM syndrome

*Immune state · First dictionary* · `is.whim-syndrome`

An inborn error of immunity in which mature neutrophils and lymphocytes are held back in the bone marrow, giving low blood counts; named for warts, hypogammaglobulinaemia, infections and myelokathexis.

**Distinguish** — Severe congenital neutropenia

- Concept · [MONDO:0023880](https://purl.obolibrary.org/obo/MONDO_0023880) · WHIM syndrome (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Intrinsic and innate immunity](CONDITIONS.md#dx-is.whim-syndrome)

Clinical settings · [WHIM syndrome](SETTINGS.md#whim)

Questions · [Marrow release and circulating supply](ATLAS.md#marrow-release)

Evidence · [whim-count](EVIDENCE.md#whim-count) · [whim-lymph](EVIDENCE.md#whim-lymph) · [whim-episodes](EVIDENCE.md#whim-episodes) · [whim-score](EVIDENCE.md#whim-score)

Prior inventory · [P01-C3](INVENTORY.md#p01-c3)

<a id="state.was"></a>
### Wiskott–Aldrich syndrome

*Immune state · Atlas draft* · `state.was`

An inherited disorder affecting immune function and platelets. Clinical expression varies, and studies can separate a phenotype dominated by thrombocytopenia.

**Distinguish** — The diagnostic category at entry, severity before treatment and the donor fraction afterward are different descriptors.

Also indexed under · Wiskott-Aldrich syndrome · WAS syndrome

- Concept · [MONDO:0010518](https://purl.obolibrary.org/obo/MONDO_0010518) · Wiskott-Aldrich syndrome (2026-12-01, checked 2026-12-27) · The Italian registry also reported a distinct thrombocytopenia phenotype.

IUIS 2026 · [Combined deficiencies with other features](CONDITIONS.md#dx-state.was)

Clinical settings · [Wiskott–Aldrich syndrome before and after transplant](SETTINGS.md#wiskott)

Questions · [Cell origin and recovery in Wiskott–Aldrich syndrome](ATLAS.md#was-donor)

Evidence · [was-infections](EVIDENCE.md#was-infections) · [was-mortality](EVIDENCE.md#was-mortality) · [was-chimerism](EVIDENCE.md#was-chimerism) · [was-platelets](EVIDENCE.md#was-platelets) · [was-post-autoimmune](EVIDENCE.md#was-post-autoimmune) · [was-italy](EVIDENCE.md#was-italy)

<a id="da.within-person-contrast"></a>
### Within-person contrast

*Design or analysis term · First dictionary* · `da.within-person-contrast`

A comparison of periods or conditions within the same people, as in a crossover or an on-treatment against off-treatment comparison, so that each person is their own reference.

**Distinguish** — Between-arm difference (controlled); Change from baseline (uncontrolled)

Evidence · [P05-H1](EVIDENCE.md#p05-h1) · [P05-P9](EVIDENCE.md#p05-p9) · [cll-periods](EVIDENCE.md#cll-periods) · [cvid-per-infusion](EVIDENCE.md#cvid-per-infusion) · [ifnb-donors](EVIDENCE.md#ifnb-donors) · [skin-phenotype](EVIDENCE.md#skin-phenotype) · [skin-composition](EVIDENCE.md#skin-composition)

Prior inventory · [H1-O1](INVENTORY.md#h1-o1), [H3-O2](INVENTORY.md#h3-o2), [H3-O3](INVENTORY.md#h3-o3), [H3-O4](INVENTORY.md#h3-o4), [P05-P8](INVENTORY.md#p05-p8), [P05-P9](INVENTORY.md#p05-p9), [P05-P12](INVENTORY.md#p05-p12), [P05-H1](INVENTORY.md#p05-h1)

<a id="read.work-status"></a>
### Work status at follow-up

*Host measurement · Atlas draft* · `read.work-status`

Whether a participant reports paid or other specified work at a study visit. Definitions can include part-time work.

**Distinguish** — A survey at one time does not establish continuous employment, the cause of job changes or recovery among people unable to respond.

Also indexed under · Return to work · Occupational functioning

Questions · [Recovery years after transplantation](ATLAS.md#graft-survivors)

Evidence · [bmt0201-work](EVIDENCE.md#bmt0201-work)

<a id="site.edge"></a>
### Wound edge

*Tissue or compartment · Atlas draft* · `site.edge`

The boundary of an injured area where intact tissue meets the wound and new epithelial coverage begins.

**Distinguish** — A biopsy of the margin does not describe the entire bed of the wound or the health of the person.

- Related structure · [UBERON:0002097](https://purl.obolibrary.org/obo/UBERON_0002097) · skin of body (2026-11-05, checked 2026-12-27) · The atlas term specifies the moving margin of an injury in skin or another tissue. The reference identifies only the organ in the skin example.

Evidence · [human-wound-map](EVIDENCE.md#human-wound-map)

<a id="read.protease"></a>
### Wound protease measurement

*Host measurement · Atlas draft* · `read.protease`

A determination of the amount or activity of protein-cleaving enzymes in material from a wound.

**Distinguish** — The concentration of one enzyme differs from the combined activity of several enzymes. A blood measurement and a wound measurement are not interchangeable.

Also indexed under · Wound elastase · Protease activity

Questions · [A wound, a limb and a person](ATLAS.md#infected-wound)

Evidence · [ulcer-elastase](EVIDENCE.md#ulcer-elastase) · [ulcer-activity](EVIDENCE.md#ulcer-activity)

<a id="read.repair"></a>
### Wound repair

*Host measurement · Atlas draft* · `read.repair`

Restoration of a tissue after injury, assessed with defined measures such as time to closure or change in local tissue state.

**Distinguish** — Expression of wound-associated genes, a decline in inflammatory cells and clinical closure are different outcomes.

Also indexed under · Wound healing · Wound closure

Questions · [Wound repair](ATLAS.md#wound-repair)

Evidence · [wound-program](EVIDENCE.md#wound-program) · [wound-time](EVIDENCE.md#wound-time) · [vitiligo-v1](EVIDENCE.md#vitiligo-v1) · [vitiligo-v2](EVIDENCE.md#vitiligo-v2) · [wound-cover](EVIDENCE.md#wound-cover) · [wound-age-mouth](EVIDENCE.md#wound-age-mouth) · [ulcer-before](EVIDENCE.md#ulcer-before) · [ulcer-healing](EVIDENCE.md#ulcer-healing) · [oulu-barrier](EVIDENCE.md#oulu-barrier) · [oulu-flow](EVIDENCE.md#oulu-flow) · [epidermal-recovery](EVIDENCE.md#epidermal-recovery)

<a id="is.x-linked-agammaglobulinaemia"></a>
### X-linked agammaglobulinaemia

*Immune state · First dictionary* · `is.x-linked-agammaglobulinaemia`

An inborn error caused by variants in the BTK gene, in which B cells fail to mature and almost no antibody of any class is made.

**Distinguish** — Common variable immunodeficiency

Broader concept · [Inborn antibody deficiency](#is.inborn-antibody-deficiency)

- Concept · [MONDO:0010421](https://purl.obolibrary.org/obo/MONDO_0010421) · Bruton-type agammaglobulinemia (2026-12-01, checked 2026-12-27)

IUIS 2026 · [Predominantly antibody deficiencies](CONDITIONS.md#dx-is.x-linked-agammaglobulinaemia)

Clinical settings · [Primary antibody deficiencies and replacement](SETTINGS.md#pad)

Questions · [T cells and supplied antibodies](ATLAS.md#xla-followup)

Evidence · [xla-response](EVIDENCE.md#xla-response) · [xla-followup](EVIDENCE.md#xla-followup) · [xla-pneumonia](EVIDENCE.md#xla-pneumonia) · [xla-periods](EVIDENCE.md#xla-periods) · [xla-usid](EVIDENCE.md#xla-usid) · [xla-earlier](EVIDENCE.md#xla-earlier) · [turku-respiratory](EVIDENCE.md#turku-respiratory) · [pad-serology](EVIDENCE.md#pad-serology) · [pad-cellular](EVIDENCE.md#pad-cellular)

Prior inventory · [P05-P1](INVENTORY.md#p05-p1), [P05-P2](INVENTORY.md#p05-p2), [P05-P4](INVENTORY.md#p05-p4), [P05-P16](INVENTORY.md#p05-p16), [P05-H2](INVENTORY.md#p05-h2), [P05-H7](INVENTORY.md#p05-h7)

<a id="pt.yellow-fever-vaccine"></a>
### Yellow fever vaccination

*Perturbation · Atlas draft* · `pt.yellow-fever-vaccine`

A vaccine used in longitudinal studies to track T-cell responses over time.

**Distinguish** — The number of responding clones is specific to the assay, sampled compartment and exposure history.

Also indexed under · YF vaccination

Study comparisons · [Other vaccines](INTERVENTIONS.md#tx-pt.yellow-fever-vaccine)

Questions · [From effector to memory state](ATLAS.md#effector-memory)

Evidence · [tcr-expansion](EVIDENCE.md#tcr-expansion) · [tcr-specificity](EVIDENCE.md#tcr-specificity) · [tcr-contraction](EVIDENCE.md#tcr-contraction) · [tcell-memory-share](EVIDENCE.md#tcell-memory-share) · [tcell-state](EVIDENCE.md#tcell-state)

<a id="pt.zinc"></a>
### Zinc supplementation

*Perturbation · Atlas draft* · `pt.zinc`

Provision of additional zinc in a clinical or nutritional comparison.

**Distinguish** — A treatment assignment does not establish a deficiency at baseline. Uptake, tissue recovery and reported symptoms are separate outcomes.

Study comparisons · [Allergen exposure and nutrition](INTERVENTIONS.md#tx-pt.zinc)

Clinical settings · [Children returning home after severe illness](SETTINGS.md#postdischarge)

Questions · [Intestinal permeability and later symptoms](ATLAS.md#intestinal-probes)

Evidence · [zinc-probes](EVIDENCE.md#zinc-probes) · [zinc-recurrence](EVIDENCE.md#zinc-recurrence) · [zinc-respiratory](EVIDENCE.md#zinc-respiratory)

<a id="ev.zoster-associated-pain"></a>
### Zoster-associated pain

*Clinical event · First dictionary* · `ev.zoster-associated-pain`

Pain during an episode of herpes zoster, scored for intensity or duration by the patient.

**Distinguish** — Postherpetic neuralgia

Source wording · ZOE-HSCT: duration of severe "worst" pain: Zoster Brief Pain Inventory score 3 or greater \[P04-P4\]

Evidence · [sps-course](EVIDENCE.md#sps-course) · [zoe-course](EVIDENCE.md#zoe-course)

Prior inventory · [P04-P4](INVENTORY.md#p04-p4), [P04-P5](INVENTORY.md#p04-p5)
