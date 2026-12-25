export const meta = {
  name: 'ikhis-pilot-extract',
  description: 'Re-run of the IKHIS pilot drafting step for the items named in args.ids (used for the clinical definition check bundle after a usage-limit stop)',
  phases: [{ title: 'Extract', detail: 'one extractor per entry or check bundle reads sources and writes the entry' }],
}

const ROOT = '/path/to/ikhis'
const PILOT = ROOT + '/research/pilot'
const FETCH = 'python3 -I ' + PILOT + '/tools/fetch_source.py --cache ' + PILOT + '/.cache/sources'

const COMMON = `You are a careful clinical-immunology evidence reviewer working on IKHIS, a research atlas of human immune functions built from published clinical and human-immunology literature. Repository root: ${ROOT}. Today is 2026-12-24 (UTC).

FIRST read ${PILOT}/METHOD.md in full. It defines the two arms (HOST and PATHOGEN), the evidence rules, the linkage ladder L0 to L4, the entry template and the observation record. Follow it exactly.

SCOPE RULE (strict). This is a literature review of host responses and clinical outcomes. Record only what was measured in people or in human samples, the study design and the statistics. Never write out how an infectious agent is produced, modified, cultured, dosed or administered, even when a paper describes it. For a challenge study write only: controlled human challenge with <organism>.

HOW TO READ SOURCES.
- Snapshots already fetched are in ${PILOT}/.cache/sources/<ID>/ : fulltext.txt (PMC full text, tables rendered row by row between [TABLE] and [/TABLE]), abstract.txt (PubMed record), record.txt (ClinicalTrials.gov record with posted results). The file manifest.json in that folder lists every snapshot and its access level.
- To snapshot another source run:  ${FETCH} <PMC id | PMID | NCT id | direct file URL> [more ids]
  It prints the path of the text file. Use the PMC id whenever one exists, because a PMID gives the abstract only (the tool follows a PMID to PMC automatically when PubMed lists one).
- IDSA 2026 guidance manuscripts on infections associated with immunomodulatory therapies (released 22-23 Dec 2026) are text files in ${PILOT}/.cache/idsa/ with =====PAGE n===== markers: introduction, viral, fungal and mycobacterial. The bacterial and parasitic manuscript is not released yet. Use grep -n -i to find an agent or infection, then read the surrounding page and cite the page.
- To search the literature, first call ToolSearch with the query: select:mcp__claude_ai_PubMed__search_articles,mcp__claude_ai_PubMed__get_article_metadata,mcp__claude_ai_PubMed__find_related_articles,mcp__claude_ai_PubMed__convert_article_ids,mcp__claude_ai_Clinical_Trials__search_trials,mcp__claude_ai_Clinical_Trials__get_trial_details,WebSearch
  PubMed queries must be short keyword queries (about five terms), not sentences.
- Do NOT use curl, WebFetch or any other tool on pmc.ncbi.nlm.nih.gov, the europepmc.org website, ashpublications.org, pnas.org or nejm.org. They refuse automated reading. Never try to get around a 403 or a bot check on any site. APIs are fine: eutils.ncbi.nlm.nih.gov, www.ebi.ac.uk/europepmc/webservices, clinicaltrials.gov/api, dailymed.nlm.nih.gov/dailymed/services.
- If a source cannot be read by these routes, read it at abstract level, label it abstract only, and list under Open questions exactly what a person needs to open (which table or figure, to check which number).
- Copy every number from text you opened in this session (snapshot or tool result). Never supply a number from memory. Open the snapshot with the Read tool or grep -n and read the table rows themselves.

WRITING. Write for a clinician-scientist. Lead with what is known, then the limits. Short plain sentences, no filler, no rhetorical flourishes, no em dashes. A sentence that only says what cannot be concluded belongs in the entry only when it prevents a specific misreading. Do not give treatment advice.`

const ENTRY_TASK = (it) => `YOUR TASK: write pilot entry ${it.id} (${it.title}).

Function family: ${it.family}. Starting arm: ${it.start}. Setting: ${it.setting}.
The question, in both directions: ${it.question}

NAMED SOURCES (start here; fetch any that are not yet in the cache):
${it.sources}

WORK TO DO:
${it.tasks}

CLAIMS MADE IN AN EARLIER UNVERIFIED DRAFT. Check each one against a source you can read. Mark it confirmed (give the locator), corrected (give the right value and locator), unverified (source blocked or not found; keep the claim, say what must be opened) or not found (the source was read and does not say this). Put the table in the entry's Audit trail and return it in your structured output:
${it.claims.map((c, i) => (i + 1) + '. ' + c).join('\n')}

OUTPUT FILES.
1. ${PILOT}/entries/${it.file}.md : the entry, following the template in METHOD.md section 5 exactly (front matter, then every section in order). Set status to machine-drafted. Aim for 900 to 1700 words of prose plus the tables. Every number in the prose carries its observation id in square brackets.
2. ${PILOT}/data/${it.id}.observations.json : a JSON array of observation records with exactly the fields in METHOD.md section 6. Aim for 8 to 16 observations: the ones the entry's argument rests on, covering both arms and the study-family structure. Set verification to unverified for all of them (a separate verifier will check). Validate the file by running: python3 -I -c "import json,sys; d=json.load(open(sys.argv[1])); print(len(d))" <path>

RULES OF THUMB.
- Choose the linkage level from the ladder by what kind of evidence exists, and justify it in one or two sentences. If levels differ between sub-settings, give the entry the highest level that is actually supported and state the others in the Integration section.
- The Specificity signature must separate three lists: reported as increased or reduced; reported as not different; not reported or not assessable. Use each source's own wording and resolution.
- Study families: reports of one trial or cohort (article, registry record, companion papers, pooled analyses, labels, guidance that cites it) form one family and count once.
- Search for the missing arm and for at least one contrary or complicating result. Log every search (tool, query, date, hits) in the Audit trail. Spend your effort on reading full texts closely, not on breadth: about 6 to 12 searches is typical.
- When you finish, re-read your entry once against the observation records and fix any number that does not match.

Return the structured summary requested by the output schema. bottom_line fields repeat the three Bottom line bullets. notable_findings lists up to six things a reader of the earlier draft would not have known. problems lists anything that went wrong (tools, access, ambiguity).`

const CHECK_TASK = (it) => `YOUR TASK: write the ${it.title} for the pilot (${it.id}1 to ${it.id}3).

These are three short checks, not full entries. Each tests whether the dictionary can record one kind of measurement or clinical definition faithfully. No paired study from the other arm is required.

THE THREE CHECKS:
${it.sources}

WORK TO DO FOR EACH CHECK:
${it.tasks}

CLAIMS MADE IN AN EARLIER UNVERIFIED DRAFT. Check each against a source you can read and mark it confirmed, corrected, unverified or not found, with locator:
${it.claims.map((c, i) => (i + 1) + '. ' + c).join('\n')}

OUTPUT FILES.
1. ${PILOT}/checks/${it.file}.md with this structure: a title line; a three-row summary table (Check | Source and access | Verdict in one sentence); then one section per check with these subsections in order: Source and access; The dictionary question; What the source reports (a table with the columns Obs | Who or what, n | Design and contrast | Measurement or case definition, time | Result (uncertainty) | Locator); What this measurement or definition can and cannot show; Function family informed and whether a counterpart in the other arm exists (two or three sentences from a quick search, not built out); Dictionary terms raised (Term | Definition as the source uses it | Keep apart from). End the file with Open questions and pending checks and an Audit trail (search log; draft-claim check table).
2. ${PILOT}/data/${it.id}.observations.json : a JSON array of observation records with exactly the fields in METHOD.md section 6, ids ${it.id}1-O1, ${it.id}1-O2, ${it.id}2-O1 and so on, 2 to 4 records per check, verification set to unverified. Validate it with: python3 -I -c "import json,sys; d=json.load(open(sys.argv[1])); print(len(d))" <path>

Every number in the prose carries its observation id in square brackets. In the structured output, put a one-sentence verdict for the three checks into bottom_line_host, bottom_line_pathogen and bottom_line_integration respectively (check 1, check 2, check 3), and set linkage to n/a.`

const ITEMS = [
  {
    id: 'P01', kind: 'entry', file: 'P01-neutrophil-supply', title: 'Maintaining neutrophil supply',
    family: 'F01 Renewal (supply and maintain immune cells)', start: 'HOST',
    setting: 'Severe chronic neutropenia (congenital, cyclic, idiopathic); blood and marrow',
    question: 'When a treatment raised circulating neutrophil counts, what clinical change did the study establish? In reverse, what does the trial term infection-related event, and the natural history of infections in chronic neutropenia, tell us about what the neutrophil supply contributes?',
    sources: `- Dale DC et al. Blood 1993;81:2496-2502. PMID 8490166, PMC4120868. Randomized phase III trial of filgrastim in severe chronic neutropenia. ACCESS: abstract only by machine (PMC withholds the body; the publisher refuses automated reading). Snapshot: PMID8490166/abstract.txt.
- Other public reports of the same trial may give numbers: the FDA-approved filgrastim label (Clinical Studies section on severe chronic neutropenia) through the DailyMed web service (https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=filgrastim then https://dailymed.nlm.nih.gov/dailymed/services/v2/spls/<setid>.xml), and open-access papers in PMC that restate the trial with a citation. These are the same study family, not replication.
- Open-access reports from the Severe Chronic Neutropenia International Registry and similar cohorts (find through PubMed, fetch through PMC).`,
    tasks: `1. HOST observations: the change in circulating neutrophil count under filgrastim (trial abstract, label, other readable reports), marrow maturation findings, dose range, responders. Search for any direct measurement of how neutrophils perform per cell in treated patients (a function test rather than a count).
2. PATHOGEN observations: infection-related events and antibiotic use in the trial at the level you can read; then the natural history of infections in severe congenital, cyclic and idiopathic neutropenia from registry or cohort reports with denominators (what kinds of infection at which sites, how often, deaths from sepsis before and during treatment), and what long-term treatment did to infections.
3. Specificity signature: which infection types and sites the sources attribute to neutropenia, which they report as persisting despite treatment, and which are not reported.
4. Integration: decide the level. Look specifically for (a) any person-level or dose-response analysis relating the achieved neutrophil count to later infections, and (b) evidence that some infection-related outcomes persist although counts normalize, which would separate cell count from cell function. Give at least two concrete alternative explanations for the trial result.
5. Name, without building it out, the contrast class of disorders with normal neutrophil counts and impaired neutrophil function, as a pointer for a later entry.
6. Expert assessment: confirm by grep that granulocyte colony-stimulating factor is outside the IDSA 2026 guidance. Find the current IUIS classification of inborn errors of immunity (search PubMed for the 2024 update published in J Clin Immunol) and record which table covers congenital neutropenias, at abstract level if needed.`,
    claims: [
      'Dale et al. (Blood 1993) randomized 123 participants with idiopathic, cyclic or congenital neutropenia.',
      '63 were assigned to immediate filgrastim and 60 to initial observation.',
      'One immediately assigned participant was withdrawn for ineligibility, so the initial comparison uses 62 and 60.',
      '58 of the original observation group later contributed treated follow-up.',
      'Time represented: five months in the immediate-treatment group (A) and four months in the observation group (B); clinical events are reported per month.',
      'Median absolute neutrophil count 6.10 versus 0.21 x 10^9 cells/L (Table 2).',
      'Median number of infection-related events per month 0.20 versus 0.50 (Table 4).',
      'The tables mark differences for these two comparisons at P <= 0.001 and give no confidence interval for the difference in medians.',
      'The paper reports changes in marrow maturation in the subset with paired samples (Table 3).',
      'The composite outcome included fever and several clinical syndromes recorded from diaries and medical records.',
    ],
  },
  {
    id: 'P02', kind: 'entry', file: 'P02-intestinal-immune-regulation', title: 'Regulating intestinal inflammation',
    family: 'F11 Regulation (set limits on immune activation), with F04 Coordination (positioning of immune cells)', start: 'PATHOGEN',
    setting: 'Ulcerative colitis treated with vedolizumab or anti-TNF therapy; intestinal mucosa',
    question: 'When a report describes Clostridioides difficile in people receiving these immunomodulators, did investigators count test positivity or clinical infection? What did the treatments do to intestinal tissue, and can that explain any difference in infections?',
    sources: `- Huang J et al. Dig Liver Dis 2026. PMID 42897030. Retrospective cohort, vedolizumab versus anti-TNF, C. difficile. ACCESS: abstract only. Snapshot: PMID42897030/abstract.txt.
- Sands BE et al. N Engl J Med 2019;381:1215-26 (VARSITY). PMID 31553834. Randomized trial, vedolizumab versus adalimumab. ACCESS: abstract only, plus the registry record NCT02497469 with posted results (snapshot NCT02497469/record.txt, includes outcome measures and adverse-event tables).
- Peyrin-Biroulet L et al. Gastroenterology 2021. PMID 34144047. VARSITY histologic outcomes. ACCESS: abstract only.
- IDSA 2026 guidance manuscripts in the idsa cache.`,
    tasks: `1. PATHOGEN observations: the cohort's two endpoints with people, person-years, incidence densities and adjusted hazard ratios; what clinical infection versus nucleic acid positivity meant as far as the abstract says. From the VARSITY registry record: the adverse-event rows for C. difficile and for infections overall, with the group labels resolved to treatments, numbers affected and at risk, and the reporting threshold for non-serious events. Then search for other comparative evidence on C. difficile or enteric infection with vedolizumab versus anti-TNF (pooled trial safety analyses, claims or registry cohorts, meta-analyses) and read at least one in full text. Add one context observation on C. difficile in ulcerative colitis irrespective of biologic therapy.
2. HOST observations: the tissue outcomes of VARSITY (histologic remission by each index and time point, endoscopic outcomes) from the abstracts and the registry record; then defined-perturbation studies of what vedolizumab changes in human immunity, in particular randomized healthy-volunteer studies using vaccines given by different routes as probes, and mucosal immune-cell studies in treated patients. Read at least one in full text.
3. Specificity signature for this pair of drug classes as far as the sources go: enteric infections, C. difficile, other infections.
4. Integration: decide the level. Address disease activity as a common driver of both testing and infection, detection versus disease, prior biologic exposure, and precision. Say what analysis would connect tissue healing to later infection in the same people.
5. Expert assessment: grep the IDSA manuscripts for vedolizumab, integrin, and TNF inhibitors. Record, with page numbers and quotes of at most 40 words, what the released manuscripts say about these classes that bears on this entry, and state that C. difficile belongs to the unreleased bacterial manuscript. Do not infer any rating.`,
    claims: [
      'Among 214 people with negative baseline tests, investigators reported clinical infection and nucleic acid positivity separately (PMID 42897030).',
      'For vedolizumab versus anti-TNF therapy the adjusted hazard ratios were 0.95 (95% CI 0.41-2.22) for clinical infection and 1.40 (0.62-3.19) for positivity.',
      'There were 22 people with the infection endpoint and 33 with positive tests among 156 receiving vedolizumab (202 person-years), and eight and eight among 58 people on anti-TNF (53 person-years).',
      'VARSITY compared vedolizumab and adalimumab, reported endoscopic outcomes at week 52 and described exposure-adjusted infection event rates.',
      'VARSITY histology report: at week 14, 16.7% versus 7.3% met the Geboes criterion for remission, a difference of 9.4 percentage points (95% CI 4.9-13.9).',
      'The histology report used two histologic indices at weeks 14 and 52 as exploratory tissue endpoints.',
    ],
  },
  {
    id: 'P03', kind: 'entry', file: 'P03-skin-barrier', title: 'Maintaining the skin barrier',
    family: 'F02 Interfaces (maintain physical and chemical barriers)', start: 'HOST',
    setting: 'Atopic dermatitis treated with dupilumab; skin',
    question: 'Does a direct physical measurement of barrier function under treatment help explain a local clinical outcome, namely fewer skin infections? In reverse, what do skin infections in treated and untreated patients say about what the barrier does?',
    sources: `- ADRN-09 randomized trial of dupilumab versus placebo with skin measurements. PMC10716365. ACCESS: full text (snapshot present).
- Eichenfield LF et al. Am J Clin Dermatol 2019. PMC6533236. Pooled analysis of infections in seven randomized dupilumab trials. ACCESS: full text (snapshot present; Table 1 is the key table).
- Guttman-Yassky E et al. J Allergy Clin Immunol 2019. PMID 30194992. Lesional skin transcriptome, dupilumab versus placebo. Fetch (check for a PMC copy).
- Callewaert C et al. J Invest Dermatol 2020. PMID 31252032. Skin microbiome under dupilumab. Fetch (check for a PMC copy).
- NCT01979016: the trial record said to link the two previous reports. Fetch.
- PMID 30348333: reference on measuring transepidermal water loss. Fetch.`,
    tasks: `1. HOST observations: ADRN-09 design, registry id, people per group, the water-loss results by skin site, lesion status and visit with numbers and uncertainty, baseline imbalance, and the other readouts in that trial (for example organism abundance on swabs, lipids). State whether ADRN-09 reported clinical skin infections. Add the transcriptome and microbiome results as other HOST readouts and settle whether they are one trial family.
2. PATHOGEN observations: from the pooled analysis, the unit of analysis, Table 1 rows for overall infections, coded and adjudicated non-herpetic skin infections, serious or severe infections and the herpesviral rows; the definition of an adjudicated skin infection; and the list of the seven component trials with their registry ids. Check whether ADRN-09 or the transcriptome trial is among the seven.
3. Specificity signature: what fell, what did not change, what rose, what was not reported, in the source's categories.
4. A natural-experiment counterpart for the barrier itself: inborn barrier alterations such as filaggrin loss-of-function variants and reported skin infection outcomes in atopic dermatitis. Search, fetch one or two open sources and record one or two observations with denominators.
5. Integration: decide the level. Search for any study in which a change in a barrier measurement preceded skin infection outcomes in the same people. Give concrete alternative explanations (control of the underlying disease, reduced bacterial colonization, less scratching, less topical steroid or antibiotic use, ascertainment).
6. Expert assessment: grep the IDSA manuscripts for dupilumab, IL-4 and IL-13 and record with page numbers what is there, or that the pairing is outside the released manuscripts.`,
    claims: [
      'ADRN-09 measured transepidermal water loss (Figure 7) and analysed 71 adults.',
      'The authors describe a modest reduction in basal water loss from lesional skin at six weeks with dupilumab; early differences varied by visit and the groups differed at baseline.',
      'The pooled analysis covered seven randomized trials in 2,932 adults; Table 1 compares exposure-adjusted numbers of patients with at least one event.',
      'Dupilumab combined versus placebo: any infection 1.00 (95% CI 0.89-1.12); coded non-herpetic skin and soft tissue infection 0.44 (0.29-0.66); adjudicated non-herpetic skin infection 0.55 (0.42-0.71).',
      'A 54-person randomized study measured lesional skin RNA over 16 weeks of dupilumab or placebo, and the treated profile shifted toward the non-lesional profile (PMID 30194992).',
      'A skin swab analysis reported reduced abundance of Staphylococcus aureus during treatment (PMID 31252032), and the trial record NCT01979016 links both publications.',
    ],
  },
  {
    id: 'P04', kind: 'entry', file: 'P04-immune-recall-after-transplant', title: 'Recalling an antigen after transplantation',
    family: 'F10 Memory (maintain and recall a response)', start: 'PATHOGEN',
    setting: 'Adults after autologous haematopoietic stem cell transplantation; herpes zoster',
    question: 'What does herpes zoster after transplantation, and its reduction by vaccination, tell us about immune recall? What did vaccination do to measured immune responses, and were those responses related to who later developed zoster?',
    sources: `- Bastidas A et al. JAMA 2019;322:123-133 (ZOE-HSCT). PMC6618796. ACCESS by API: front matter and abstract only (snapshot PMC6618796/fulltext.txt). The registry record NCT01610414 has posted results (snapshot NCT01610414/record.txt, long: grep it for the outcome you need).
- Facts already read from the journal page https://jamanetwork.com/journals/jama/fullarticle/2737683 on 2026-12-24 through a web-fetch tool (verbatim portions; label them full text via WebFetch, partial, and cross-check them against the registry record): abstract: 1846 autologous HSCT recipients; recombinant zoster vaccine (n = 922) or placebo (n = 924); at least 1 herpes zoster episode was confirmed in 49 vaccine and 135 placebo recipients (incidence, 30 and 94 per 1000 person-years, respectively), an incidence rate ratio (IRR) of 0.32 (95% CI, 0.22-0.44; P < .001). Table 2, modified total vaccinated cohort: vaccine 870 recipients, 49 confirmed cases, 1633.1 person-years, 30.0 per 1000 person-years; placebo 851 recipients, 135 cases, 1431.9 person-years, 94.3 per 1000 person-years.
- Stadtmauer EA et al. 2021, immunogenicity report of the same trial. PMC8828160. ACCESS: full text (snapshot present).`,
    tasks: `1. PATHOGEN observations: the efficacy result, the case definition and how cases were confirmed, the participant flow from randomized to the efficacy cohort, the secondary clinical outcomes that the registry record or abstract report (for example postherpetic neuralgia, other complications, hospitalization). Treat the placebo-arm incidence as the natural-history readout of this immune state. Add one context observation, clearly labelled as a different population, on zoster incidence in the placebo arm of a general-population trial of the same vaccine, at abstract level. Record what the sources say about antiviral prophylaxis during follow-up, because it changes the event rate directly.
2. HOST observations: humoral and cell-mediated responses by time point with the number of people in each immune subset, and how each subset relates to the efficacy cohort.
3. Integration: decide the level. Find out whether anyone analysed post-vaccination responses in relation to later zoster in the same people, in this trial or in any population given this vaccine. Look for an independent study family that tested the same idea in the same setting with a different vaccine product, and record it as replication at the level of the concept.
4. Specificity: the event is reactivation of a latent infection and not a new acquisition. State what the trial does and does not report about other infections.
5. Expert assessment: this is not an immunomodulator risk question. Grep the IDSA viral manuscript for zoster vaccination statements and record with page numbers whether anything bears on this entry.`,
    claims: [
      'In ZOE-HSCT the clinical event was confirmed herpes zoster.',
      'The study randomized vaccination within a transplant population and does not estimate the effect of transplantation itself.',
      'The immunology report describes antibody and cellular responses in overlapping but differently defined analysis populations.',
      'The immunology report explicitly distinguishes the results it presents from a separate assessment of correlates of protection.',
    ],
  },
  {
    id: 'P05', kind: 'entry', file: 'P05-antibody-function', title: 'Maintaining antibody function',
    family: 'F09 Antibody function (produce and deploy antibodies)', start: 'PATHOGEN',
    setting: 'Inborn antibody deficiency (X-linked agammaglobulinaemia, common variable immunodeficiency) and acquired antibody deficiency (chronic lymphocytic leukaemia), examined separately',
    question: 'What do recurrent infections, immunoglobulin replacement and vaccine-response studies establish about what antibodies contribute? Keep a person own production, the concentration achieved on replacement and directly measured antibody activity apart.',
    sources: `- Quinti I et al. J Clin Immunol 2011. PMID 21365217. Multicentre prospective cohort of primary antibody deficiencies on replacement. ACCESS: abstract only.
- Lucas M et al. J Allergy Clin Immunol 2010. PMID 20471071. Infection outcomes in CVID in relation to immunoglobulin therapy over 22 years. ACCESS: abstract only.
- Friedmann D et al. J Allergy Clin Immunol Pract 2020. PMID 32330665. Influenza vaccination in CVID. ACCESS: abstract only.
- Ameratunga R et al. Front Immunol 2019. PMC6652801. Natural history of untreated primary hypogammaglobulinaemia. ACCESS: full text (snapshot present).
- Cooperative Group for the Study of Immunoglobulin in CLL. N Engl J Med 1988;319:902-907. PMID 2901668. Randomized trial. ACCESS: abstract only.
- PMC10354121: USIDNET registry study of X-linked agammaglobulinaemia. Fetch.
- PMC6029543: Danish cohort of chronic lymphocytic leukaemia before treatment. Fetch.
- PMC7185402: UK study of respiratory exacerbations and viral detection in CVID. Fetch.`,
    tasks: `1. PATHOGEN observations, kept separate by setting: inborn without B cells (registry), inborn CVID (cohorts), acquired (leukaemia cohort and trial). For each: the event definition, the unit (people, episodes, person-time), the denominator and what replacement status was at the time. Extract the randomized trial result for bacterial and for non-bacterial infections. Search for evidence on how the concentration achieved on replacement relates to infections (for example a meta-analysis relating trough IgG to pneumonia incidence) and read it at the level available.
2. Specificity signature: which infections dominate in antibody deficiency according to these sources, which continue on replacement, which replacement did not reduce, and which are not reported.
3. HOST observations: defined-perturbation measurements of antibody function in these patients (responses to diagnostic or seasonal vaccination by serology, plasmablasts or T cells; functional antibody assays if any), and the serum IgG level achieved on replacement as a measured host variable.
4. Integration: decide the level for each sub-setting and for the entry. Address structural lung disease, T-cell abnormalities in CVID, selection on prior infections, treatment era and antibiotic prophylaxis as alternatives.
5. A third route to the same function is antibody deficiency induced by B-cell-depleting therapy. Grep the IDSA 2026 manuscripts (start with the introduction) for B-cell depletion, hypogammaglobulinaemia and encapsulated bacteria, and record page-located statements as expert context only.
6. Find the current IUIS classification of inborn errors of immunity (2024 update, J Clin Immunol) and record which table covers predominantly antibody deficiencies, at abstract level if needed.`,
    claims: [
      'USIDNET study of X-linked agammaglobulinaemia: among 240 registry patients, 222 had a reported infection history; the registry recorded 1,054 infections; 221 were receiving IgG replacement.',
      'Danish CLL cohort: in 2,905 patients the one-year cumulative incidence of a first blood culture before treatment or death was 12%; a complete-data model in 1,204 patients associated low IgA with that endpoint (cause-specific hazard ratio 1.61, 95% CI 1.19-2.19).',
      'Randomized immunoglobulin trial in CLL: among 84 patients, 23 bacterial infection episodes with replacement versus 42 with placebo over a planned year; no significant difference in non-bacterial infection.',
      'UK CVID study: 69 people completed 90 days of diaries with 170 symptom-defined episodes; 41 people contributed swabs during 54 symptomatic episodes; a virus was detected in 30 of the 54.',
      'CVID influenza vaccination study: most healthy controls but only one patient with CVID mounted a plasmablast response, while most patients showed a T-cell response.',
      'The New Zealand natural history study reported weak correspondence between vaccine responses and symptoms or prognosis in primary hypogammaglobulinaemia.',
      'The multicentre prospective study (PMID 21365217) followed patients with two different diagnoses.',
    ],
  },
  {
    id: 'P06', kind: 'entry', file: 'P06-early-inflammatory-coordination', title: 'Coordinating an early inflammatory response',
    family: 'F04 Coordination (communicate and position immune responses), with F03 Sensing', start: 'HOST',
    setting: 'Healthy adult volunteers in a controlled human influenza challenge, with paired blood-cell assays; counterpart clinical evidence from people with altered early antiviral immunity',
    question: 'How do a response in isolated blood cells before exposure, early local and systemic responses, and later symptoms relate in the same volunteers? In reverse, what clinical evidence from people whose early antiviral or inflammatory coordination is altered bears on the same function?',
    sources: `- Papargyris L et al. Nat Med 2026;32:2556-2569. PMC13375583. Controlled human influenza challenge with paired cell studies. ACCESS: full text (snapshot present).
- Ganesan A et al. Immunity 2025;58:2104-2119. PMC13109016. Multi-cohort blood signature and infection severity. ACCESS: full text (snapshot present).
- PMID 25977264: controlled adult RSV challenge with antibody measurements. Fetch (check for a PMC copy).
- PMID 18658112: Proud D et al. 2008, rhinovirus challenge with nasal transcript measurements. Fetch (check for a PMC copy).`,
    tasks: `1. HOST observations from the influenza challenge study, in host-side wording only: number of volunteers and how they were selected, compartments sampled and timing, how infected, symptomatic and asymptomatic groups were defined and how many were in each, the key quantitative results with uncertainty (timing and size of early innate responses by outcome group, correlations with symptom scores, later natural killer and CD8 T-cell activation, the pre-challenge ex vivo responsiveness of blood cells with the readouts used and people per group), which analyses were prespecified, and how multiplicity was handled.
2. Two more challenge study families, one key result each: the RSV challenge (what related to acquiring infection versus illness among those infected) and the rhinovirus challenge (sham-controlled timing of the nasal response).
3. PATHOGEN counterpart: search for human natural experiments in which early antiviral or inflammatory coordination was altered before infection, such as inborn errors of type I interferon immunity or autoantibodies against type I interferons in people with severe influenza or other severe viral respiratory disease, and record two to four observations with denominators where available (read at least two in full text). Also grep the IDSA viral manuscript for respiratory viral infection statements on agents that blunt cytokine signalling (for example JAK inhibitors, IL-6 blockade) and record them with page numbers as expert context.
4. Integration: decide the level. Address the apparent tension directly: among healthy volunteers a faster and larger innate response accompanied symptoms, while natural experiments associate absent early interferon activity with severe disease. Are these the same outcome and the same range of the function? Separate infection, symptoms and severity, and variation within the normal range from absence.
5. The multi-cohort signature paper: what a baseline blood state associated with severity can and cannot contribute to this entry, the number of cohorts and samples, and the dependence between its cohorts and other studies used here.`,
    claims: [
      'A controlled human influenza study reported cell responsiveness before challenge, local and systemic responses and later symptoms among 27 volunteers (PMID 42387215).',
      'The subset defined by later illness was not assigned at baseline.',
      'Stronger early responses accompanied symptoms as well as later cellular activation.',
      'Ganesan et al.: 12,026 blood samples in 68 cohorts, relating a previously described signature to baseline factors, severity and treatment response.',
      'RSV challenge (PMID 25977264): serum and nasal antibodies were measured before challenge; associations with acquiring infection differed from findings on illness among those infected.',
      'Proud et al. (PMID 18658112): no detectable expression change at the early nasal sampling point and widespread transcriptional change at the later one; the comparison included sham controls.',
    ],
  },
  {
    id: 'H', kind: 'checks', file: 'host-measurement-checks', title: 'HOST measurement checks',
    sources: `H1. A paired primary-cell response. Kang HM et al. Nat Biotechnol 2018. PMC5784859 (full text snapshot present). Dictionary question: can a reader recover the donor count and the paired comparison behind a cell-type-specific RNA result, keeping the number of measured cells separate from the number of people?
H2. Secreted proteins in a mixed sample. Li Y et al. Nat Med 2016, doi 10.1038/nm.4139 (Human Functional Genomics Project, 200FG cohort). Find its PMID and PMC id and fetch it. Dictionary question: what is known about the source cell of a cytokine measured in a mixed blood-cell preparation and what would be inferred? Preserve between-person variation and the study population.
H3. A non-infectious human challenge. Morris T et al. Proc Natl Acad Sci USA 2010;107:8842-8847. PMID 20421472, PMC2889345. ACCESS: abstract only (PMC withholds the body; the publisher refuses automated reading). Dictionary question: can the record distinguish an early response from later resolution in the sampled tissue? Do the check at abstract level, then find one open-access human in vivo inflammation time-course study that you can read in full (a skin blister or comparable sterile challenge model) and complete the check on it.`,
    tasks: `1. Record the biological unit (people, samples, cells), the measurement layer (RNA, secreted protein, cell count, lipid mediator), the compartment and the time points, with the numbers behind one or two key results and their uncertainty.
2. State what the measurement directly shows and what would be inference.
3. Name the function family from ${ROOT}/research/BLUEPRINT.md (section The first function map) that the measurement informs.
4. In two or three sentences from a quick search, say whether a PATHOGEN-arm counterpart exists for the function. Do not build it out.`,
    claims: [
      'Kang et al.: stimulated and control peripheral blood mononuclear cell samples from eight people with lupus support comparisons of cell-type-specific transcription.',
      '200FG: the investigators profiled cytokine production in blood cell samples from 197 people.',
      'PMID 20421472 is a time course of inflammation in human skin, a non-infectious human challenge that distinguishes an early response from later resolution.',
    ],
  },
  {
    id: 'C', kind: 'checks', file: 'clinical-definition-checks', title: 'Clinical definition checks',
    sources: `C1. Fungal disease in transplant recipients. Park S et al. J Infect 2016;73:496-505. PMID 27394404 (abstract only, snapshot present), and the EORTC/MSGERC consensus definitions of invasive fungal disease, Donnelly JP et al. Clin Infect Dis 2020, PMC7486838 (full text snapshot present). Dictionary questions: which categories entered the trial's primary and secondary endpoints; which version of the consensus definitions can a 2010-2015 trial have used, and does the abstract say; do host characteristics enter the case definition, and what does that mean when the question is host susceptibility?
C2. Parasitic disease during treated HIV infection. The COSTOP malaria report, PMC4732005 (full text snapshot present), its immunology substudy, PMC7336573 (full text snapshot present), and WHO malaria terminology (find the current WHO malaria terminology document through WebSearch and use a direct PDF link with the fetch tool if one is available; otherwise use what the search returns and say so). Dictionary questions: how was a malaria episode defined, how were repeat episodes handled, and what unit was analysed; what was randomized, and why does that matter before reading an event rate as an immune effect; what did the immunology substudy measure, in whom, with what overlap with the trial, and did it relate measurements to later episodes in the same people?
C3. Mycobacterial disease. The IDSA 2026 mycobacterial manuscript and the introduction manuscript (text in the idsa cache), and WHO tuberculosis terminology (find through WebSearch as above). Dictionary questions: how do the sources word tuberculosis infection, tuberculosis disease and reactivation, and clinical diagnosis versus bacteriological confirmation; how does the IDSA guidance define its three risk categories, and how does it treat infection versus disease and tuberculosis versus non-tuberculous mycobacteria? This is a definition check only: give at most two page-located examples of how the category wording is applied, and no table of agent-specific ratings.`,
    tasks: `1. Quote the source's own outcome wording (at most 40 words per quote) with locator, and record the population that contributed to it.
2. Record the unit of analysis and whether repeat events in one person were possible.
3. State what the definition can and cannot show about an immune function, and whether the intervention acts on the organism directly.
4. Name the function family from ${ROOT}/research/BLUEPRINT.md that a later entry would attach to, or say unassigned.`,
    claims: [
      'Park et al.: the primary endpoint combined proven and probable invasive fungal infection, and a broader secondary endpoint also included possible cases.',
      'COSTOP: the clinical study required fever and a positive blood slide and accounted for repeat episodes.',
      'COSTOP randomized an antimicrobial prevention strategy, which can change the event rate directly, and a parallel biomarker result cannot establish immune mediation.',
      'IDSA 2026 release: viral, fungal and mycobacterial manuscripts are available and the bacterial and parasitic manuscript is forthcoming.',
      'The IDSA guidance uses three categories (no known risk, possible risk, probable/definite risk), is expert guidance based on structured literature review and clinical judgment, and does not use formal GRADE ratings.',
      'The first IDSA release covers 234 targeted agents approved in the US through December 2025, with English-language PubMed searches for 2017-2025.',
    ],
  },
]

const SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    entry_path: { type: 'string' },
    observations_path: { type: 'string' },
    n_observations: { type: 'integer' },
    linkage: { type: 'string' },
    bottom_line_host: { type: 'string' },
    bottom_line_pathogen: { type: 'string' },
    bottom_line_integration: { type: 'string' },
    draft_claims: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          status: { type: 'string', enum: ['confirmed', 'corrected', 'unverified', 'not found'] },
          evidence: { type: 'string' },
        },
        required: ['claim', 'status', 'evidence'],
      },
    },
    blocked_sources: {
      type: 'array',
      items: {
        type: 'object',
        properties: { source: { type: 'string' }, needed: { type: 'string' } },
        required: ['source', 'needed'],
      },
    },
    notable_findings: { type: 'array', items: { type: 'string' } },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['id', 'entry_path', 'observations_path', 'n_observations', 'linkage', 'bottom_line_host', 'bottom_line_pathogen', 'bottom_line_integration', 'draft_claims', 'blocked_sources', 'notable_findings'],
}

phase('Extract')
const RUN = (args && Array.isArray(args.ids) && args.ids.length) ? ITEMS.filter((it) => args.ids.includes(it.id)) : []
log('drafting: ' + RUN.map((it) => it.id).join(', '))
const results = await parallel(RUN.map((it) => () =>
  agent(COMMON + '\n\n' + (it.kind === 'entry' ? ENTRY_TASK(it) : CHECK_TASK(it)), {
    label: 'extract:' + it.id,
    phase: 'Extract',
    schema: SCHEMA,
    agentType: 'general-purpose',
  })
))
const out = results.map((r, i) => r ? r : { id: RUN[i].id, failed: true })
log('extract finished: ' + out.filter((r) => !r.failed).length + ' of ' + RUN.length + ' items returned')
return out
