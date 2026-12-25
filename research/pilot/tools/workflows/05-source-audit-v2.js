export const meta = {
  name: 'ikhis-pilot-source-audit',
  description: 'Adversarial source audit of IKHIS pilot entries: every observation record and every number checked against the cached sources, corrected in place and logged',
  phases: [{ title: 'Audit', detail: 'one adversarial auditor per entry or check bundle re-reads every result in the source' }],
}

const ROOT = '/path/to/ikhis'
const PILOT = ROOT + '/research/pilot'
const FETCH = 'python3 -I ' + PILOT + '/tools/fetch_source.py --cache ' + PILOT + '/.cache/sources'
const VALIDATE = 'python3 -I ' + PILOT + '/tools/validate_pilot.py ' + PILOT + ' --trace'

const ALL = [
  { id: 'P01', kind: 'entry', path: 'entries/P01-neutrophil-supply.md', label: 'pilot entry P01 (maintaining neutrophil supply; severe chronic neutropenia)' },
  { id: 'P02', kind: 'entry', path: 'entries/P02-intestinal-immune-regulation.md', label: 'pilot entry P02 (intestinal immune regulation; ulcerative colitis treated with vedolizumab or anti-TNF, C. difficile outcomes)' },
  { id: 'P03', kind: 'entry', path: 'entries/P03-skin-barrier.md', label: 'pilot entry P03 (skin barrier; atopic dermatitis treated with dupilumab, skin infection outcomes)' },
  { id: 'P04', kind: 'entry', path: 'entries/P04-immune-recall-after-transplant.md', label: 'pilot entry P04 (recalling an antigen after autologous transplantation; zoster vaccination trials)' },
  { id: 'P05', kind: 'entry', path: 'entries/P05-antibody-function.md', label: 'pilot entry P05 (antibody function; antibody deficiency and IgG replacement)' },
  { id: 'H', kind: 'bundle', path: 'checks/host-measurement-checks.md', label: 'the host measurement check bundle (checks H1 to H3)' },
  { id: 'C', kind: 'bundle', path: 'checks/clinical-definition-checks.md', label: 'the clinical definition check bundle (checks C1 to C3)' },
]

const wanted = (args && Array.isArray(args.ids) && args.ids.length) ? args.ids : ALL.map(x => x.id)
const EXTRA = {}
if (args && args.model) EXTRA.model = args.model
if (args && args.effort) EXTRA.effort = args.effort
const ITEMS = ALL.filter(x => wanted.includes(x.id))

const COMMON = `You are an adversarial source auditor on IKHIS, a research atlas of human immune functions built from published clinical and human-immunology literature. Repository root: ${ROOT}. Today is 2026-12-24 (UTC).

FIRST read ${PILOT}/METHOD.md in full. It defines the two arms (HOST and PATHOGEN), the evidence rules, the linkage ladder, the entry template and the observation record. The verification rules you work under are given below in this message.

SCOPE RULE (strict). This is a literature review of host responses and clinical outcomes. Work only with what was measured in people or in human samples, the study design and the statistics. Never write out how an infectious agent is produced, modified, cultured, dosed or administered, even when a paper describes it. For a challenge study write only: controlled human challenge with <organism>.

HOW TO READ SOURCES.
- Snapshots are in ${PILOT}/.cache/sources/<ID>/ : fulltext.txt (PMC full text, tables rendered row by row between [TABLE] and [/TABLE]), abstract.txt (PubMed record), record.txt (ClinicalTrials.gov record with posted results), or a text file named after a URL. ${PILOT}/.cache/sources/manifest.json lists every snapshot, its ids and its access level. IDSA 2026 guidance manuscripts are text files in ${PILOT}/.cache/idsa/ with =====PAGE n===== markers.
- Find a result with grep -n on the number or a distinctive word, then open the lines around it with the Read tool. For a table, read the header rows and the whole row.
- To snapshot a source that is not in the cache run:  ${FETCH} <PMC id | PMID | NCT id | direct file URL>
- Do NOT use curl, WebFetch or any other tool on pmc.ncbi.nlm.nih.gov, the europepmc.org website, ashpublications.org, pnas.org or nejm.org. They refuse automated reading. Never try to get around a 403 or a bot check on any site. APIs are fine: eutils.ncbi.nlm.nih.gov, www.ebi.ac.uk/europepmc/webservices, clinicaltrials.gov/api, dailymed.nlm.nih.gov/dailymed/services.
- Text obtained through WebFetch or a similar tool is not a snapshot: such tools return fragments and paraphrase. A record that rests only on such text is unverifiable here, unless the same result is printed in a snapshot of the same study (registry record, abstract, label), in which case re-anchor the record to that snapshot.
- Never supply or correct a number from memory. Every value you confirm or write must be one you read in a snapshot during this session.

VERDICTS (one per observation record, written into its verification field).
- confirmed : every part of the record was found at the stated place in a snapshot of the stated source, and the quote is verbatim. For an abstract-only source this means it matches the abstract.
- corrected (<fields changed>) : something was wrong or imprecise and you fixed it from the source. Classify each correction as MATERIAL (a reader would take away a different number, unit, denominator, direction, population, time point, design or arm) or MINOR (locator, quote trimming, wording, access label, an interval added, a derived number relabelled).
- disputed (<why, ten words at most>) : the source can be read two ways, or two reports of one study disagree, and the snapshots do not settle it. Put both readings in the record's limits field.
- unverifiable (<why>) : no snapshot contains the result (source blocked, text came through a fetch tool, data only in a figure or an unread supplement).

WRITING. Short plain sentences. No filler, no em dashes. Do not give treatment advice.`

const STEPS = (it) => `YOUR TASK: audit ${it.label} against its sources. Another reader drafted it. Assume each record is wrong until you have seen the result in the source yourself. A quote that the validator finds verbatim can still sit under the wrong arm, time point, unit or population, so read the passage and the table row around every number.

FILES
- The ${it.kind === 'entry' ? 'entry' : 'bundle'}: ${PILOT}/${it.path}
- Its observation records: ${PILOT}/data/${it.id}.observations.json
- Validator: ${VALIDATE}
  It prints, for all files, quotes not found verbatim and prose sentences that state a result with no observation id. Read only the lines about ${it.id}. Never pass --write.
- Other auditors are working on other entries at the same time. Edit only the files named here for ${it.id}.
- Copies of the drafts are kept in ${PILOT}/drafts/. Do not edit or read those. Do not read ${PILOT}/readings/ (a separate adjudicator uses it after you).

STEP 1. RECORDS. For every observation record, open a snapshot of the stated source and check, in this order:
 a. each value in result, uncertainty and n, digit by digit;
 b. the unit and the kind of quantity: people, episodes, person-time, samples or cells; a rate, a risk, a ratio or a difference; mean or median; 90% or 95% interval;
 c. the order of the contrast and which arm each number belongs to;
 d. the time point or window, and the analysis population (all randomized, per protocol, a sub-cohort, a subgroup);
 e. whether the result is adjusted or crude, prespecified or post hoc, as the record says;
 f. the quote: verbatim, 40 words at most, contains the key number; passages joined with [...] are each verbatim;
 g. the locator: a person could find the place from it;
 h. access: says truthfully how the source was read (full text, abstract only, registry record, label, guidance manuscript, secondary restatement), and says so when a number came through a fetch tool;
 i. arm and design: HOST, PATHOGEN or CONTEXT follows METHOD.md section 1 (classify the result, not the paper);
 j. study_family: every report of one trial or cohort carries the same family string, and two different populations never share one;
 k. any number the drafter derived by arithmetic is labelled as derived and is right. Recompute it.
Errors to hunt for: swapped arms; patients counted as episodes or the reverse; a percentage called a rate; cumulative incidence called incidence rate; patient-months against patient-years; a subgroup reported as the whole; the article and the registry record of one trial disagreeing; a number that exists in the source but describes something else; an abstract number that the full text contradicts; rounding that changes the value; a P value or interval attached to the wrong comparison.
When two snapshots of one study disagree, do not pick one silently. Record both in limits and mark the record disputed, unless a stated difference in population or data cut-off explains it.
If a stated source has no snapshot that contains the result, try once to fetch it by the allowed routes. If it still cannot be read the verdict is unverifiable.

STEP 2. FIX. Correct the record in the JSON file and set its verification field. Keep obs_id values stable. Keep the file a valid JSON array with exactly the fields of METHOD.md section 6 (check with: python3 -I -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" <path>). Then make the ${it.kind === 'entry' ? 'entry' : 'bundle'} agree with the corrected records: every table row and every sentence that carries the number.

STEP 3. TRACE. ${it.kind === 'entry'
  ? 'Go through the entry from the Bottom line to the end of Contrary or complicating evidence, tables included.'
  : 'Go through the whole bundle: the summary table, the three checks and their tables.'} Every number that reports a result must (i) carry an observation id, (ii) equal the record, with the same unit, denominator and arm order, and (iii) not be stated more strongly in the prose than in the record, for example "reduced" for a difference whose interval includes no difference. Fix what fails. A result number with no record gets one only if you find it in a snapshot: add a record with the next free number in its series and cite it. If you cannot find it, delete the number from the prose or mark it "unverified (draft claim)" as METHOD.md rule 2 says. ${it.kind === 'entry'
  ? 'In Expert assessment, check every quoted IDSA statement against the page cited. In the Audit trail, check the draft-claim table: each row marked confirmed or corrected must be supported by the locator it gives.'
  : 'Check each one-sentence verdict in the summary table, and each statement under "What this measurement or definition can and cannot show", against what the source reports, and tone down any that go beyond it. No second reviewer follows you on this bundle. In the Audit trail, check the draft-claim table: each row marked confirmed or corrected must be supported by the locator it gives.'}

STEP 4. SIBLINGS. For each observation ${it.kind === 'entry' ? 'cited in the Bottom line' : 'cited in the summary table (or the first record of each check if none is cited there)'}, list the sibling results that the same source reports for that outcome: other time points, definitions, analysis populations, adjusted and crude models, other arms. Give their values. Say on what basis this one is reported (prespecified primary, the only one in the abstract, the drafter's choice). If a sibling would change what a reader takes away, add it to the table with a record and say so in your report.

LIMITS OF YOUR ROLE. You check and correct facts and their traceability. ${it.kind === 'entry'
  ? 'Do not change the front-matter linkage or status, and do not change the reasoning in the INTEGRATION section beyond numbers and wording that a corrected record forces. Put every point about interpretation in flags_for_adjudicator.'
  : 'Keep the structure of the bundle.'} Do not delete a section or reorder sections.

STEP 5. REPORT. Write ${PILOT}/verification/${it.id}-source-audit.md with these parts:
 # ${it.id} source audit
 One paragraph: the counts and the most important thing found.
 ## Records           table: Obs | Verdict | Where found (snapshot and line or table) | Change (before -> after) | Note
 ## Prose and table fixes   table: Where | Before | After | Why
 ## Sibling results   table: Obs | Siblings in the source | Basis for the one reported | Changes the reading?
 ## Draft-claim table check
 ## Cannot be verified here   table: Obs | What a person needs to open
 ## Flags for the ${it.kind === 'entry' ? 'adjudicator' : 'owner'}
Finish by running the validator. Your file must show no problems, and each of your quotes must be found verbatim or be explained in the report.

Return the structured summary. Counts must add up: confirmed + corrected_material + corrected_minor + disputed + unverifiable = n_records_final. A record with both material and minor corrections counts once, as material.`

const SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    n_records_start: { type: 'integer' },
    n_records_final: { type: 'integer' },
    confirmed: { type: 'integer' },
    corrected_material: { type: 'integer' },
    corrected_minor: { type: 'integer' },
    disputed: { type: 'integer' },
    unverifiable: { type: 'integer' },
    records_added: { type: 'integer' },
    corrections: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          obs_id: { type: 'string' },
          fields: { type: 'string' },
          before: { type: 'string' },
          after: { type: 'string' },
          severity: { type: 'string', enum: ['material', 'minor'] },
          evidence: { type: 'string' },
        },
        required: ['obs_id', 'fields', 'before', 'after', 'severity', 'evidence'],
      },
    },
    disputed_items: { type: 'array', items: { type: 'object', properties: { obs_id: { type: 'string' }, issue: { type: 'string' } }, required: ['obs_id', 'issue'] } },
    unverifiable_items: { type: 'array', items: { type: 'object', properties: { obs_id: { type: 'string' }, reason: { type: 'string' }, needs: { type: 'string' } }, required: ['obs_id', 'reason', 'needs'] } },
    prose_fixes: { type: 'integer' },
    prose_fix_examples: { type: 'array', items: { type: 'object', properties: { where: { type: 'string' }, before: { type: 'string' }, after: { type: 'string' } }, required: ['where', 'before', 'after'] } },
    untraced_numbers: {
      type: 'object',
      properties: { found: { type: 'integer' }, given_id: { type: 'integer' }, record_added: { type: 'integer' }, removed_or_marked: { type: 'integer' } },
      required: ['found', 'given_id', 'record_added', 'removed_or_marked'],
    },
    bottom_line_records: { type: 'integer' },
    bottom_line_abstract_only: { type: 'integer' },
    sibling_findings: { type: 'array', items: { type: 'object', properties: { obs_id: { type: 'string' }, siblings: { type: 'string' }, basis: { type: 'string' }, changes_reading: { type: 'boolean' } }, required: ['obs_id', 'siblings', 'basis', 'changes_reading'] } },
    draft_claim_issues: { type: 'array', items: { type: 'string' } },
    flags_for_adjudicator: { type: 'array', items: { type: 'string' } },
    validator_tail: { type: 'string' },
    report_path: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['id', 'n_records_start', 'n_records_final', 'confirmed', 'corrected_material', 'corrected_minor', 'disputed', 'unverifiable', 'records_added', 'corrections', 'disputed_items', 'unverifiable_items', 'prose_fixes', 'untraced_numbers', 'bottom_line_records', 'bottom_line_abstract_only', 'sibling_findings', 'flags_for_adjudicator', 'report_path', 'problems'],
}

phase('Audit')
log('Auditing: ' + ITEMS.map(x => x.id).join(', '))
const results = await parallel(ITEMS.map(it => () =>
  agent(COMMON + '\n\n' + STEPS(it) + '\n\nIn the structured output, bottom_line_records is the number of distinct observation ids cited in the ' + (it.kind === 'entry' ? 'Bottom line' : 'summary table') + ', and bottom_line_abstract_only is how many of those rest on an abstract-only source.', {
    label: 'audit:' + it.id, phase: 'Audit', schema: SCHEMA, agentType: 'general-purpose', ...EXTRA,
  }).then(r => r || { id: it.id, failed: true })
))
return results
