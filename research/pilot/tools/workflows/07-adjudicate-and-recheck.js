export const meta = {
  name: 'ikhis-pilot-adjudicate',
  description: 'Adjudicate IKHIS pilot entries against the blind independent readings, fix the linkage level, add the link table, then recheck everything the adjudicator changed',
  phases: [
    { title: 'Adjudicate', detail: 'one adjudicator per entry reconciles the audited entry with the blind reading' },
    { title: 'Recheck', detail: 'a second checker verifies every change the adjudicator made and the internal consistency of the entry' },
  ],
}

const ROOT = '/path/to/ikhis'
const PILOT = ROOT + '/research/pilot'
const FETCH = 'python3 -I ' + PILOT + '/tools/fetch_source.py --cache ' + PILOT + '/.cache/sources'
const VALIDATE = 'python3 -I ' + PILOT + '/tools/validate_pilot.py ' + PILOT + ' --trace'

const ALL = [
  { id: 'P01', path: 'entries/P01-neutrophil-supply.md', label: 'pilot entry P01 (maintaining neutrophil supply; severe chronic neutropenia)' },
  { id: 'P02', path: 'entries/P02-intestinal-immune-regulation.md', label: 'pilot entry P02 (intestinal immune regulation; ulcerative colitis treated with vedolizumab or anti-TNF, C. difficile outcomes)' },
  { id: 'P03', path: 'entries/P03-skin-barrier.md', label: 'pilot entry P03 (skin barrier; atopic dermatitis treated with dupilumab, skin infection outcomes)' },
  { id: 'P04', path: 'entries/P04-immune-recall-after-transplant.md', label: 'pilot entry P04 (recalling an antigen after autologous transplantation; zoster vaccination trials)' },
  { id: 'P05', path: 'entries/P05-antibody-function.md', label: 'pilot entry P05 (antibody function; antibody deficiency and IgG replacement)' },
]
const wanted = (args && Array.isArray(args.ids) && args.ids.length) ? args.ids : ALL.map(x => x.id)
const ITEMS = ALL.filter(x => wanted.includes(x.id))
const RECHECK_EXTRA = {}
if (args && args.recheckModel) RECHECK_EXTRA.model = args.recheckModel
if (args && args.recheckEffort) RECHECK_EXTRA.effort = args.recheckEffort

const COMMON = `You are working on IKHIS, a research atlas of human immune functions built from published clinical and human-immunology literature. Repository root: ${ROOT}. Today is 2026-12-24 (UTC).

FIRST read ${PILOT}/METHOD.md in full. It defines the two arms (HOST and PATHOGEN), the evidence rules, the linkage ladder (section 4), the entry template (section 5), the observation record (section 6), verification (section 9) and the link table (section 10).

SCOPE RULE (strict). This is a literature review of host responses and clinical outcomes. Work only with what was measured in people or in human samples, the study design and the statistics. Never write out how an infectious agent is produced, modified, cultured, dosed or administered, even when a paper describes it. For a challenge study write only: controlled human challenge with <organism>.

HOW TO READ SOURCES.
- Snapshots are in ${PILOT}/.cache/sources/<ID>/ : fulltext.txt (PMC full text, tables rendered row by row between [TABLE] and [/TABLE]), abstract.txt (PubMed record), record.txt (ClinicalTrials.gov record with posted results), or a text file named after a URL. ${PILOT}/.cache/sources/manifest.json lists every snapshot, its ids and its access level. IDSA 2026 guidance manuscripts are text files in ${PILOT}/.cache/idsa/ with =====PAGE n===== markers.
- Find a result with grep -n on the number or a distinctive word, then open the lines around it with the Read tool. For a table, read the header rows and the whole row.
- To snapshot a source that is not in the cache run:  ${FETCH} <PMC id | PMID | NCT id | direct file URL>
- Do NOT use curl, WebFetch or any other tool on pmc.ncbi.nlm.nih.gov, the europepmc.org website, ashpublications.org, pnas.org or nejm.org. They refuse automated reading. Never try to get around a 403 or a bot check on any site. APIs are fine: eutils.ncbi.nlm.nih.gov, www.ebi.ac.uk/europepmc/webservices, clinicaltrials.gov/api, dailymed.nlm.nih.gov/dailymed/services.
- Text obtained through WebFetch or a similar tool is not a snapshot: such tools return fragments and paraphrase. A number that rests only on such text is unverifiable here.
- Never supply or correct a number from memory. Every value you confirm or write must be one you read in a snapshot during this session.
- Other agents are working on other entries at the same time. Edit only the files named for your entry.

WRITING. Write for a clinician-scientist. Lead with what is known, then the limits. Short plain sentences, no filler, no rhetorical flourishes, no em dashes. Do not give treatment advice.`

const KINDS = `Kind: L1 separate populations; L2 one study family, group level (the perturbation's effect on the host measurement and on the clinical event are both reported in that family); L3 same people, measurement before the event, with a risk set that includes those who stayed well; L4m formal mediation or correlate-of-protection model; L4r an intervention that restores or removes the function itself, compared with no such intervention.
 Finding: supports | against | inconclusive (tested, but too imprecise or too biased to say) | not reported (data collected, analysis unpublished) | not tested.`

const ADJ = (it) => `YOUR TASK: adjudicate ${it.label}.

Two machine readers have read the same question independently. A drafter wrote the entry and its observation records, and a source auditor (a different language model) has since checked every record against the sources and corrected it. A second reader, blind to the entry and to any earlier draft, wrote an independent reading. Neither reader is the authority. The source decides. Your job is to reconcile them, settle how strongly the two arms are linked, and leave an entry a clinician-scientist can rely on, with every disagreement on the record.

FILES
- Entry: ${PILOT}/${it.path}
- Observation records: ${PILOT}/data/${it.id}.observations.json
- Source audit report: ${PILOT}/verification/${it.id}-source-audit.md
- Independent reading: ${PILOT}/readings/${it.id}-independent-read.md  (its SHA-256 is recorded in ${PILOT}/readings/SHA256SUMS)
- Validator: ${VALIDATE}   (read only the lines about ${it.id}; never pass --write)
Do not read ${PILOT}/drafts/ or other entries.

STEP 0. PRESERVE. Before changing anything run:
  mkdir -p ${PILOT}/.cache/stages/post-audit && cp ${PILOT}/${it.path} ${PILOT}/data/${it.id}.observations.json ${PILOT}/.cache/stages/post-audit/
Then run shasum -a 256 on the independent reading and compare it with the line in SHA256SUMS. Record in your report whether it matches. Never edit the reading. Note the entry's front-matter linkage as it stands now: that is the drafter's level.

STEP 1. CHECK THE AUDITOR. The audit report lists the corrections the auditor made. For every correction it calls material, open the snapshot and confirm the corrected value yourself. If the auditor was wrong, restore the right value in the record and the entry and log it. Deal with each item under "Flags for the adjudicator".

STEP 2. COMPARE. Read the entry, then the independent reading, each in full. List every difference that bears on the bottom line, the linkage level, the specificity signature or the contrary evidence:
 a. the linkage level and the reason given;
 b. the sentence that changes when both arms are read, and its type;
 c. a study family or source used by one reader and not the other;
 d. a result both report with a different value, unit, denominator, population or time point;
 e. an alternative explanation or contrary result raised by one only;
 f. a source one reader read in full and the other only as an abstract.
Classify each difference: FACT (the sources can settle it), COVERAGE (one reader found something the other did not) or JUDGEMENT (same facts, different reading).

STEP 3. SETTLE.
- FACT: open the snapshot and decide. Fix the entry and the record. Set the record's verification to corrected (<fields>; adjudication).
- COVERAGE: import what has a source and changes or qualifies the bottom line, the level, the specificity signature or the contrary evidence. Verify each imported number in a snapshot yourself, add an observation record (next free number in its series; verification confirmed, or unverifiable (<why>) if it cannot be checked) and cite it. Import at most six records. List the rest in the Reconciliation log as not imported.
- JUDGEMENT: do not split the difference. State both positions fairly, adopt one in the entry and say why, and list it for the human adjudicator.

STEP 4. LEVEL (METHOD.md section 4, exactly as written). Give the entry the highest level for which evidence of that kind exists for this entry's function in this entry's setting, whatever the test showed, with +D if comparable results disagree. Section 4 leaves some choices open. Each time you have to make one, name it in level_choices_not_settled_by_method: for example which study families count as this entry's setting, whether a test that came out against the link earns the level, whether an intervention is specific enough to the function to count as L4, or what counts as "comparable results" for +D. These choices are findings about the method, so be exact.

STEP 5. LINK TABLE (METHOD.md section 10). One level per entry hides two things: an entry holds several links of different kinds, and a link that was tested is not thereby supported. Under INTEGRATION, directly after the "Level and reason" bullet, insert a table with one row per link between a named host measurement and a named clinical event, most important first, three to eight rows:
 | Link | Host measurement | Clinical event | Study family | Kind | Finding | Key numbers | Certainty |
 ${KINDS}
 Key numbers: the estimates with their observation ids.
 Certainty: high | moderate | low, with a reason of a few words, from the signalling questions in step 6 and the precision of the estimate. For an L4r row say what else the intervention changes besides the named function.
Then compose link_summary for the front matter: the one to three rows that carry the bottom line, each written as "<Kind> <finding>: <measurement> -> <event> (<family>)", separated by semicolons.

STEP 6. SIGNALLING QUESTIONS. For each observation cited in the Bottom line, answer yes, partly, no or cannot tell, with a reason of one line:
 1. Is the comparison protected from confounding by indication? (Randomized, or the immune state was not a clinician's choice.)
 2. Were events found in the same way and with the same intensity in the groups compared?
 3. Was everyone at risk counted from a defined starting point, with no selection on survival or response?
 4. Was this the prespecified result, or one of several that could have been reported?
For a HOST laboratory result read question 2 as "was the measurement made the same way and at the same times in the groups compared" and question 3 as "does the analysed group include everyone assigned, or only those with samples".

STEP 7. WORDING. Check every interpretive sentence in the Bottom line, INTEGRATION and Contrary or complicating evidence against the link table and the evidence rules:
 - a causal verb (lowered, prevented, restored, caused) only for a randomized comparison of the thing named;
 - "associated with" for an individual-level relation only where an L3 analysis exists;
 - "compatible with" for L1;
 - no organism named from a syndrome; detection kept apart from clinical infection;
 - missing kept apart from zero;
 - one study family counted once; guidance that cites a trial not counted as another population;
 - an estimate whose interval includes no difference is not called a reduction or an increase.
Fix sentences that claim too much. Also fix the reverse: where a well-supported finding is buried under caveats, state it plainly first and put the limit after it. The Bottom line must lead with what is known. Keep each Bottom line bullet to two sentences where you can, three at most.

STEP 8. DOES READING BOTH ARMS CHANGE ANYTHING? Rewrite "The sentence that changes when both are read" if reconciliation changed it. Then judge it yourself, as a sceptic: would a careful reader of the HOST evidence alone, or of the PATHOGEN evidence alone, have made a claim that the other arm shows to be wrong or too broad? Answer in integration_changes_claim with one of: narrower claim | conflict | added evidence only | no change. If the two-arm reading only adds a caveat that either arm's own limitations already imply, that is "added evidence only" or "no change", not a narrower claim. Give the claim before and after, and the observation ids that force the change.

STEP 9. CLASSIFY HOST EVIDENCE. For every HOST record give its design type: drug effect measured in treated patients | vaccine response in vivo | ex vivo assay on human samples | non-infectious human challenge | controlled human infection | natural history laboratory measurement | other.

STEP 10. WRITE.
- The entry. In the front matter set linkage (step 4), add a line "link_summary: ..." after it (step 5) and set status: machine-verified. Update the Bottom line, INTEGRATION and any other section the reconciliation touched. Keep the section order of METHOD.md section 5 and keep the prose of the template sections within about 2000 words. Every number in the prose keeps its observation id. At the very end of the file append:
   ## Reconciliation log
   One line with the date, the reading's SHA-256 and whether it matched.
   A table: Item | Entry said | Independent reading said | Type | Resolution | Evidence (snapshot and place)
   ### Not imported      (coverage items left out, one line each)
   ### For the human adjudicator      (judgement differences and anything you could not settle, each with the two positions and what would settle it)
- The records. A valid JSON array with exactly the fields of METHOD.md section 6 (check with: python3 -I -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" <path>).
- The report ${PILOT}/verification/${it.id}-adjudication.md with these parts: # ${it.id} adjudication; a summary paragraph; ## Auditor corrections checked (table: Obs | Auditor's change | Confirmed or reversed | Evidence); ## Level (the drafter's level, the independent reader's level, your decision, and each choice the method did not settle); ## Signalling questions (table: Obs | Q1 | Q2 | Q3 | Q4 | Reason); ## Wording fixes (table: Before | After | Rule); ## Imports and corrections (table: Obs | What | Evidence); ## Does reading both arms change anything (your step 8 judgement with reasons).
- Run the validator. Your entry must show no problems and none of your quotes may be missing.

Return the structured summary.`

const RECHECK = (it) => `YOUR TASK: recheck ${it.label} after adjudication.

A drafter wrote this entry. A source auditor checked every record against the sources. An adjudicator has just reconciled the entry with an independent reading, changed wording, added a link table and may have added records. Nobody has checked the adjudicator's changes. You check them, and you check that the finished entry is internally consistent. Be adversarial: assume each change is wrong until you have seen it in the source.

FILES
- Finished entry: ${PILOT}/${it.path}
- Finished records: ${PILOT}/data/${it.id}.observations.json
- State before adjudication: ${PILOT}/.cache/stages/post-audit/ (same two file names)
- Adjudication report: ${PILOT}/verification/${it.id}-adjudication.md
- Source audit report: ${PILOT}/verification/${it.id}-source-audit.md
- Validator: ${VALIDATE}   (read only the lines about ${it.id}; never pass --write)
Do not read ${PILOT}/drafts/, ${PILOT}/readings/ or other entries.

STEP 1. DIFF. Run diff on the two versions of the entry. Compare the two versions of the records: which records were added and which fields changed. A short Python script run with -I is fine; keep it outside the repository, in your scratch or temp directory.

STEP 2. CHECK EVERY CHANGE. For each added record, each changed field, and each number or quoted statement added or changed in the entry (the link table and the Reconciliation log included), open the snapshot and check it as a source auditor would: value, unit, denominator, order of the contrast, time point, analysis population, verbatim quote of 40 words at most. Fix what is wrong in the record and in the entry, and set the record's verification field (confirmed | corrected (<fields>; recheck) | disputed (<why>) | unverifiable (<why>)).

STEP 3. CONSISTENCY. Check, and fix where wrong:
 - every number in the Bottom line carries an observation id and equals its record;
 - the front-matter linkage, the level named in the Bottom line and the "Level and reason" bullet agree;
 - link_summary matches rows of the link table;
 - each link-table row's Kind fits its definition, and each Finding fits the numbers in its row (an interval that includes no difference is inconclusive unless the row says why it is not):
   ${KINDS}
 - the Specificity signature keeps its three lists apart, and nothing listed as not different is really not reported;
 - status is machine-verified, every section of METHOD.md section 5 is present and in order, and the Reconciliation log is the last section.
If you think a Kind, a Finding or the front-matter level is wrong, change it only when the definition plainly requires it, and report the change with your reason. If it is a matter of judgement, leave it and list it under remaining_concerns.

STEP 4. READ AS THE OWNER. Read the Bottom line and INTEGRATION once as a clinician-scientist who has not seen the sources. List up to five places where the text is unclear or ambiguous, or says more or less than the tables support. Fix those that are errors of fact or logic. List the rest.

STEP 5. REPORT. Write ${PILOT}/verification/${it.id}-recheck.md with: # ${it.id} recheck; a summary paragraph with counts; ## Changes checked (table: What changed | Checked against | Verdict | Fix); ## Consistency (what was checked, what was fixed); ## Remaining concerns. Finish by running the validator. The entry must show no problems.

Return the structured summary.`

const ADJ_SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    reading_hash_matches: { type: 'boolean' },
    level_drafter: { type: 'string' },
    level_independent: { type: 'string' },
    level_adjudicated: { type: 'string' },
    level_agreement: { type: 'string', enum: ['same', 'same base level, differs on +D', 'different base level'] },
    level_reason: { type: 'string' },
    level_choices_not_settled_by_method: { type: 'array', items: { type: 'string' } },
    link_rows: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          measurement: { type: 'string' },
          event: { type: 'string' },
          family: { type: 'string' },
          kind: { type: 'string', enum: ['L1', 'L2', 'L3', 'L4m', 'L4r'] },
          finding: { type: 'string', enum: ['supports', 'against', 'inconclusive', 'not reported', 'not tested'] },
          certainty: { type: 'string', enum: ['high', 'moderate', 'low'] },
          key_numbers: { type: 'string' },
        },
        required: ['measurement', 'event', 'family', 'kind', 'finding', 'certainty', 'key_numbers'],
      },
    },
    link_summary: { type: 'string' },
    auditor_material_corrections_checked: { type: 'integer' },
    auditor_material_corrections_reversed: { type: 'integer' },
    differences: {
      type: 'object',
      properties: { fact: { type: 'integer' }, coverage: { type: 'integer' }, judgement: { type: 'integer' } },
      required: ['fact', 'coverage', 'judgement'],
    },
    fact_differences: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          item: { type: 'string' },
          entry_said: { type: 'string' },
          reading_said: { type: 'string' },
          who_was_right: { type: 'string', enum: ['entry', 'reading', 'neither', 'both (different populations or definitions)', 'cannot tell'] },
          evidence: { type: 'string' },
        },
        required: ['item', 'entry_said', 'reading_said', 'who_was_right', 'evidence'],
      },
    },
    coverage_imports: { type: 'array', items: { type: 'object', properties: { what: { type: 'string' }, obs_id: { type: 'string' } }, required: ['what', 'obs_id'] } },
    judgement_differences: {
      type: 'array',
      items: {
        type: 'object',
        properties: { item: { type: 'string' }, entry_position: { type: 'string' }, reading_position: { type: 'string' }, adopted: { type: 'string' }, why: { type: 'string' } },
        required: ['item', 'entry_position', 'reading_position', 'adopted', 'why'],
      },
    },
    integration_changes_claim: { type: 'string', enum: ['narrower claim', 'conflict', 'added evidence only', 'no change'] },
    claim_before: { type: 'string' },
    claim_after: { type: 'string' },
    claim_change_reason: { type: 'string' },
    overclaims_fixed: { type: 'integer' },
    underclaims_fixed: { type: 'integer' },
    wording_examples: { type: 'array', items: { type: 'object', properties: { before: { type: 'string' }, after: { type: 'string' }, rule: { type: 'string' } }, required: ['before', 'after', 'rule'] } },
    signalling: {
      type: 'array',
      items: {
        type: 'object',
        properties: { obs_id: { type: 'string' }, q1: { type: 'string' }, q2: { type: 'string' }, q3: { type: 'string' }, q4: { type: 'string' } },
        required: ['obs_id', 'q1', 'q2', 'q3', 'q4'],
      },
    },
    host_design_types: { type: 'array', items: { type: 'object', properties: { obs_id: { type: 'string' }, type: { type: 'string' } }, required: ['obs_id', 'type'] } },
    records_corrected: { type: 'integer' },
    records_added: { type: 'integer' },
    bottom_line_host: { type: 'string' },
    bottom_line_pathogen: { type: 'string' },
    bottom_line_integration: { type: 'string' },
    for_human: { type: 'array', items: { type: 'string' } },
    method_findings: { type: 'array', items: { type: 'string' } },
    report_path: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['id', 'reading_hash_matches', 'level_drafter', 'level_independent', 'level_adjudicated', 'level_agreement', 'level_reason', 'level_choices_not_settled_by_method', 'link_rows', 'link_summary', 'auditor_material_corrections_checked', 'auditor_material_corrections_reversed', 'differences', 'fact_differences', 'coverage_imports', 'judgement_differences', 'integration_changes_claim', 'claim_before', 'claim_after', 'claim_change_reason', 'overclaims_fixed', 'underclaims_fixed', 'signalling', 'host_design_types', 'records_corrected', 'records_added', 'bottom_line_host', 'bottom_line_pathogen', 'bottom_line_integration', 'for_human', 'method_findings', 'report_path', 'problems'],
}

const RECHECK_SCHEMA = {
  type: 'object',
  properties: {
    id: { type: 'string' },
    changes_checked: { type: 'integer' },
    changes_wrong_and_fixed: { type: 'integer' },
    records_added_by_adjudicator: { type: 'integer' },
    records_added_confirmed: { type: 'integer' },
    errors_found: {
      type: 'array',
      items: {
        type: 'object',
        properties: { where: { type: 'string' }, before: { type: 'string' }, after: { type: 'string' }, evidence: { type: 'string' } },
        required: ['where', 'before', 'after', 'evidence'],
      },
    },
    consistency_fixes: { type: 'array', items: { type: 'string' } },
    kind_or_finding_changes: { type: 'array', items: { type: 'object', properties: { link: { type: 'string' }, before: { type: 'string' }, after: { type: 'string' }, why: { type: 'string' } }, required: ['link', 'before', 'after', 'why'] } },
    remaining_concerns: { type: 'array', items: { type: 'string' } },
    final_linkage: { type: 'string' },
    final_link_summary: { type: 'string' },
    validator_tail: { type: 'string' },
    report_path: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['id', 'changes_checked', 'changes_wrong_and_fixed', 'records_added_by_adjudicator', 'records_added_confirmed', 'errors_found', 'consistency_fixes', 'kind_or_finding_changes', 'remaining_concerns', 'final_linkage', 'final_link_summary', 'report_path', 'problems'],
}

log('Adjudicating: ' + ITEMS.map(x => x.id).join(', '))
const results = await pipeline(
  ITEMS,
  (it) => agent(COMMON + '\n\n' + ADJ(it), {
    label: 'adjudicate:' + it.id, phase: 'Adjudicate', schema: ADJ_SCHEMA, agentType: 'general-purpose',
  }).then(adj => ({ id: it.id, adjudication: adj })),
  (prev, it) => {
    if (!prev || !prev.adjudication) {
      log('No adjudication result for ' + it.id + '; recheck skipped')
      return { id: it.id, adjudication: null, recheck: null }
    }
    return agent(COMMON + '\n\n' + RECHECK(it), {
      label: 'recheck:' + it.id, phase: 'Recheck', schema: RECHECK_SCHEMA, agentType: 'general-purpose', ...RECHECK_EXTRA,
    }).then(re => ({ id: it.id, adjudication: prev.adjudication, recheck: re }))
  },
)
return results.map((r, i) => r || { id: ITEMS[i].id, failed: true })
