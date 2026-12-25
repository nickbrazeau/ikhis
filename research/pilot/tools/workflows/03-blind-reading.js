export const meta = {
  name: 'ikhis-pilot-independent-read',
  description: 'Blind second reading of the six IKHIS pilot questions from the primary sources, without the earlier draft or the entries',
  phases: [{ title: 'Independent read', detail: 'one blind reader per pilot question' }],
}

const ROOT = '/path/to/ikhis'
const PILOT = ROOT + '/research/pilot'
const FETCH = 'python3 -I ' + PILOT + '/tools/fetch_source.py --cache ' + PILOT + '/.cache/sources'

const COMMON = `You are an independent reader for IKHIS, a research atlas of human immune functions built from published clinical and human-immunology literature. Repository root: ${ROOT}. Today is 2026-12-24 (UTC). Your reading will be compared with another reviewer's entry on the same question, so it must be yours alone.

BLINDING (strict). You may open only: ${PILOT}/METHOD.md, the source cache under ${PILOT}/.cache/, and your own output file. Do NOT open any other file under ${ROOT}/research/ (no plan, blueprint, protocol, examples or first-review documents, and nothing under ${PILOT}/entries, ${PILOT}/data, ${PILOT}/checks, ${PILOT}/verification or ${PILOT}/readings other than your own file). Do not open ${ROOT}/README.md or anything under ${ROOT}/output.

FIRST read ${PILOT}/METHOD.md sections 1 to 4 and 6 to 7. They define the two arms (HOST and PATHOGEN), the evidence rules and the linkage ladder L0 to L4.

SCOPE RULE (strict). This is a literature review of host responses and clinical outcomes. Record only what was measured in people or in human samples, the study design and the statistics. Never write out how an infectious agent is produced, modified, cultured, dosed or administered. For a challenge study write only: controlled human challenge with <organism>.

HOW TO READ SOURCES.
- Snapshots already fetched are in ${PILOT}/.cache/sources/<ID>/ : fulltext.txt (PMC full text, tables rendered row by row between [TABLE] and [/TABLE]), abstract.txt (PubMed record), record.txt (ClinicalTrials.gov record with posted results). manifest.json in that folder lists every snapshot and its access level.
- To snapshot another source run:  ${FETCH} <PMC id | PMID | NCT id | direct file URL> [more ids]
  Use the PMC id whenever one exists, because a PMID gives the abstract only.
- IDSA 2026 guidance manuscripts on infections associated with immunomodulatory therapies are text files in ${PILOT}/.cache/idsa/ with =====PAGE n===== markers (introduction, viral, fungal, mycobacterial; the bacterial and parasitic manuscript is not released yet).
- To search the literature, first call ToolSearch with the query: select:mcp__claude_ai_PubMed__search_articles,mcp__claude_ai_PubMed__get_article_metadata,mcp__claude_ai_PubMed__find_related_articles,mcp__claude_ai_PubMed__convert_article_ids,mcp__claude_ai_Clinical_Trials__get_trial_details,WebSearch
  PubMed queries must be short keyword queries, not sentences.
- Do NOT use curl, WebFetch or any other tool on pmc.ncbi.nlm.nih.gov, the europepmc.org website, ashpublications.org, pnas.org or nejm.org. They refuse automated reading. Never try to get around a 403 or a bot check. If a source cannot be read by the routes above, read it at abstract level and say so.
- Copy every number from text you opened in this session. Never supply a number from memory.

HOW TO DO THE READING (in this order, and save your answers as you go).
1. Start with the source or sources marked READ FIRST. Identify the population. Write the strongest claim those sources support, in one sentence, and one other possible explanation for the finding. Save this first reading before going on.
2. Read the other named sources. Record a result only when it is a distinct reported result. Link papers that describe the same people into one study family.
3. Reverse the question. Write what the other arm establishes on its own, if anything. Decide the linkage level (L0 to L4, plus D for discordance) and give the reason: are the same people in both, did the measurement precede the event, are the outcomes compatible?
4. Write the exact sentence that changes after reading both arms (before and after), or say why none changes. Classify the change as added evidence, narrower claim, conflict or no change.
5. Make a short search of your own (three to eight queries) for a counterpart in the other arm and for results pointing the other way. Log the queries.
6. If an IDSA 2026 manuscript covers the exact agent and infection, record what it says with the page number after you have written your own reading. Otherwise write outside the scope of the current release.

Write plainly, in short sentences, with no em dashes. Give no treatment advice.

OUTPUT FILE: write your reading to the path given below, with these sections in this order:
# <id> independent reading (machine reader B, blind to the draft)
1. Function in plain language, and the setting
2. First reading: strongest supported claim from the READ FIRST sources, how well supported, and one alternative explanation
3. The other arm: what it establishes alone, and how well supported
4. Linkage: shared participants, time order, compatibility of outcomes; level on the ladder with the reason
5. The sentence that changed after reading both arms (before, after, type of change), or why none changed
6. Contrary results, the biggest remaining uncertainty and what would resolve it
7. Expert assessment: page-located statement, or outside scope
8. Terms that need a dictionary definition, as seen from each direction
9. Result rows: a table with the columns Study and locator | Population or preparation, comparison and time | Measurement or case definition | People, events or person-time | Estimate, units and uncertainty | Main limitation. One row per distinct result, 6 to 14 rows. Write abstract only in the first column when the full methods were unavailable.
10. Searches run, sources that could not be read, and anything you were unsure about

Then return the structured summary requested by the output schema.`

const ITEMS = [
  {
    id: 'P01',
    question: 'In people with severe chronic neutropenia, what did a treatment that raises the circulating neutrophil count establish about the neutrophil supply and about clinical infections? What do the clinical events tell us about what neutrophils contribute?',
    sources: `READ FIRST (HOST side): Dale DC et al. Blood 1993;81:2496-2502. PMID 8490166, PMC4120868. Randomized phase III trial of filgrastim in severe chronic neutropenia. ACCESS: abstract only by machine (snapshot PMID8490166/abstract.txt). Other public reports of the same trial may give more numbers, for example the FDA-approved filgrastim label through the DailyMed web service (https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=filgrastim then .../spls/<setid>.xml) and open-access papers in PMC.
THEN: your own search for clinical evidence on infections in chronic neutropenia (registries, cohorts) that you can read in full through PMC.`,
  },
  {
    id: 'P02',
    question: 'When reports describe Clostridioides difficile in people with ulcerative colitis who receive vedolizumab or anti-TNF therapy, what exactly was counted? What did these treatments do to intestinal tissue inflammation? Do the two kinds of result explain each other?',
    sources: `READ FIRST (PATHOGEN side): Huang J et al. Dig Liver Dis 2026. PMID 42897030. Retrospective cohort. ACCESS: abstract only (snapshot PMID42897030/abstract.txt).
THEN: Sands BE et al. N Engl J Med 2019;381:1215-26 (VARSITY). PMID 31553834, abstract only, plus the registry record NCT02497469 with posted results (snapshot NCT02497469/record.txt). Peyrin-Biroulet L et al. Gastroenterology 2021. PMID 34144047, abstract only. Then your own search.`,
  },
  {
    id: 'P03',
    question: 'In atopic dermatitis, what does a physical measure of skin barrier function under treatment establish, and what happened to clinical skin infections under the same treatment? Do the two explain each other?',
    sources: `READ FIRST (HOST side): the ADRN-09 randomized trial, PMC10716365 (full text snapshot present).
THEN: Eichenfield LF et al. Am J Clin Dermatol 2019, PMC6533236 (full text snapshot present): infections in seven randomized dupilumab trials. Then your own search.`,
  },
  {
    id: 'P04',
    question: 'After autologous haematopoietic stem cell transplantation, what can a clinical event (herpes zoster) and its reduction by vaccination tell us about immune recall? What did the vaccine do to measured immune responses, and were those responses related to who developed zoster?',
    sources: `READ FIRST (PATHOGEN side): Bastidas A et al. JAMA 2019;322:123-133 (ZOE-HSCT). PMC6618796: front matter and abstract only by API (snapshot PMC6618796/fulltext.txt). Registry record NCT01610414 with posted results (snapshot NCT01610414/record.txt, long: grep it). Facts already read verbatim from the journal page on 2026-12-24 through a web-fetch tool: 1846 autologous HSCT recipients; recombinant zoster vaccine (n = 922) or placebo (n = 924); at least 1 herpes zoster episode was confirmed in 49 vaccine and 135 placebo recipients (incidence, 30 and 94 per 1000 person-years, respectively), an incidence rate ratio (IRR) of 0.32 (95% CI, 0.22-0.44; P < .001). Table 2, modified total vaccinated cohort: vaccine 870 recipients, 49 cases, 1633.1 person-years, 30.0 per 1000 person-years; placebo 851 recipients, 135 cases, 1431.9 person-years, 94.3 per 1000 person-years.
THEN: Stadtmauer EA et al. 2021, the immunogenicity report of the same trial, PMC8828160 (full text snapshot present). Then your own search.`,
  },
  {
    id: 'P05',
    question: 'In people with inborn or acquired antibody deficiency, what do clinical histories, immunoglobulin replacement and vaccine-response studies establish about what antibodies contribute to defence against infection?',
    sources: `READ FIRST (PATHOGEN side): Quinti I et al. J Clin Immunol 2011, PMID 21365217 (abstract only) and Lucas M et al. J Allergy Clin Immunol 2010, PMID 20471071 (abstract only).
THEN: Friedmann D et al. J Allergy Clin Immunol Pract 2020, PMID 32330665 (abstract only): influenza vaccination in common variable immunodeficiency. Ameratunga R et al. Front Immunol 2019, PMC6652801 (full text snapshot present): natural history of untreated primary hypogammaglobulinaemia. Cooperative Group for the Study of Immunoglobulin in CLL, N Engl J Med 1988;319:902-907, PMID 2901668 (abstract only): randomized trial in an acquired disorder. Then your own search.`,
  },
  {
    id: 'P06',
    question: 'In healthy adults given a controlled human influenza challenge, how do measurements in blood cells before exposure and early responses in the volunteers relate to who became ill? What clinical evidence from people with altered immunity bears on the same function?',
    sources: `READ FIRST (HOST side): Papargyris L et al. Nat Med 2026;32:2556-2569, PMC13375583 (full text snapshot present).
THEN: Ganesan A et al. Immunity 2025;58:2104-2119, PMC13109016 (full text snapshot present): multi-cohort blood signature and infection severity. Then your own search for clinical comparisons in people whose early antiviral or inflammatory responses were altered before infection.`,
  },
]

const SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    reading_path: { type: 'string' },
    function_statement: { type: 'string' },
    first_arm_claim: { type: 'string' },
    first_arm_alternative: { type: 'string' },
    other_arm_claim: { type: 'string' },
    linkage: { type: 'string' },
    linkage_reason: { type: 'string' },
    sentence_before: { type: 'string' },
    sentence_after: { type: 'string' },
    change_type: { type: 'string', enum: ['added evidence', 'narrower claim', 'conflict', 'no change'] },
    biggest_uncertainty: { type: 'string' },
    n_result_rows: { type: 'integer' },
    unreadable_sources: { type: 'array', items: { type: 'string' } },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['id', 'reading_path', 'function_statement', 'first_arm_claim', 'first_arm_alternative', 'other_arm_claim', 'linkage', 'linkage_reason', 'sentence_before', 'sentence_after', 'change_type', 'biggest_uncertainty', 'n_result_rows', 'unreadable_sources'],
}

phase('Independent read')
const results = await parallel(ITEMS.map((it) => () =>
  agent(COMMON + '\n\nYOUR QUESTION (' + it.id + '): ' + it.question + '\n\nNAMED SOURCES:\n' + it.sources + '\n\nYour output file: ' + PILOT + '/readings/' + it.id + '-independent-read.md', {
    label: 'read:' + it.id,
    phase: 'Independent read',
    schema: SCHEMA,
    agentType: 'general-purpose',
  })
))
const out = results.map((r, i) => r ? r : { id: ITEMS[i].id, failed: true })
log('independent read finished: ' + out.filter((r) => !r.failed).length + ' of ' + ITEMS.length + ' returned')
return out
