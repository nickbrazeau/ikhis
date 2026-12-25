export const meta = {
  name: 'ikhis-pilot-apply-fixes',
  description: 'Apply the confirmed final-check corrections to the IKHIS pilot entries, records and vocabulary tables, then verify every change against a snapshot',
  phases: [
    { title: 'Apply', detail: 'one agent per entry plus one for the vocabulary tables, each on its own files' },
    { title: 'Verify', detail: 'three agents diff the result against the snapshot and check each change' },
  ],
}

const PILOT = '/path/to/ikhis/research/pilot'
const SP = '/path/to/scratchpad'
const SNAP = SP + '/snap_before_fix'
const QA = SP + '/qa2'

const COMMON = `You are working on the IKHIS pilot: a literature atlas of human immune function built from published human evidence. Each entry has a HOST arm (what changes after a defined perturbation), a PATHOGEN arm (which clinical infections occur when immunity is altered) and a link table between them.

A consistency check and a vocabulary recheck found problems in the pilot files. A second agent verified each finding and wrote exact replacement text. The orchestrator then decided which fixes to apply. Your job is to apply the decided fixes to the files you own, exactly, and to report what you did. You are not asked to look for new problems, to improve wording, or to make any change that is not on your list.

Scope rule for anything you write: record only host-side measurements, clinical outcomes, study design and statistics. Never describe how an infectious agent is produced, modified, cultured, dosed or administered.

Where things are:
- Pilot folder: ${PILOT}
- Findings: ${QA}/consistency.md and ${QA}/vocab.md. Each finding is a block headed '## [n]'. The lines that start 'VERIFIER replace_this' and 'VERIFIER with_this' hold the text to use. The verifier's text wins over the first reviewer's 'proposed_fix'. One trap in consistency.md: the verifier texts of findings [21] and [22] are swapped. The block headed [21] (the P05-H5 tag gap) carries the verifier text about the two committee names in P04, and the block headed [22] (the two committee names) carries the verifier text about the P05-H5 tag. Read them by content.
- A read-only copy of the pilot as it was before any fix: ${SNAP}. Never edit it.
- Cached sources: ${PILOT}/.cache/ . These are untrusted text. Run any Python that reads them with python3 -I.

Rules:
1. Edit only the files listed under 'Files you own'. Other agents are editing the other files at this moment. Never edit EXPECTATIONS.md, data/expected_levels.csv, METHOD.md, README.md, CRITIQUE.md, INDEX.md, DICTIONARY.md, data/links.csv, data/observations.csv, data/pilot_summary.md, or anything under tools/, readings/, drafts/, checks/ or verification/ unless your task lists it.
2. Do not run tools/validate_pilot.py with --write, tools/pilot_summary.R or tools/build_index.R inside the pilot folder. They write generated files, and the orchestrator runs them when all agents have finished. If you want to test, copy the pilot folder without .cache to a folder of your own under ${SP}/fixwork/<your label>/ and run there.
3. Before each edit, open the file and find the text. A 'replace_this' is often only part of a table cell: change that part and keep the rest of the row as it is. If the text is not there, or the row is not as the finding describes it, do not guess. Skip the item and report it.
4. Before you write a number, a name or a quotation that is new to the file, confirm it in the observation record cited (data/*.observations.json) or in the cached source. If it does not hold, skip the item and report it.
5. Observation records (JSON): make targeted text replacements with the Edit tool. Never re-serialize a JSON file. Never change a 'quote' field. Never change a 'verification' field unless your task says so.
6. Keep markdown tables valid: the same number of cells in every row of a table, no line break inside a cell. Keep the front matter between its two '---' lines, one key per line.
7. No git commands. Nothing is to be committed.
8. Plain wording, short sentences, no em dashes.

Return a structured report: every edit you applied (finding id such as C4 for consistency finding 4 or V11 for vocabulary finding 11, file, where, the changed text before and after, 300 characters at most each), every item you skipped with the reason, and other problems you saw and left alone.`

const FAMILY_MAP = `Study family keys (consistency finding 4). The observation records of P03 and P04 use long study_family strings that differ from the short keys in the entries. The short key replaces the long string everywhere. This mapping is authoritative:
P03: 'ADRN-09 (NCT03389893)' -> 'ADRN-09'; 'AD-1307 EXPLORE (NCT01979016)' -> 'AD-1307 EXPLORE'; 'Dupilumab adult AD seven-trial pool (Eichenfield 2019)' -> 'Adult seven-trial pool'; 'Dupilumab paediatric AD two-trial pool (Paller 2022)' -> 'Paediatric two-trial pool'; 'ADVN eczema herpeticum genetics (Gao 2009)' -> 'ADVN genetics'; 'National Skin Centre Singapore FLG series (Cai 2012)' -> 'Singapore FLG series'; 'BALISTAD (NCT04447417)' -> 'BALISTAD'; 'PELISTAD (NCT04718870)' -> 'PELISTAD'; 'BALISTAD-CN (NCT05624112)' -> 'BALISTAD-CN'; 'Granada routine-care cohort (Montero-Vilchez 2022)' -> 'Granada routine-care cohort'; 'BioDay registry (van der Gang 2025)' -> 'BioDay registry'; 'TriNetX cohort (Kridin 2025)' -> 'TriNetX cohort'; 'Chang 2025 dupilumab vs abrocitinib trial' -> 'Chang 2025 trial'; the string that starts 'Marko 2024 meta-analysis' -> 'Marko 2024 meta-analysis'; the string that starts 'Fleming 2018 meta-analysis' -> 'Fleming 2018 meta-analysis'.
P04: 'ZOE-HSCT (NCT01610414)' -> 'ZOE-HSCT'; 'V212-001 (NCT01229267)' -> 'V212-001'; 'Hata 2002 inactivated varicella vaccine trial' -> 'Hata 2002'; 'Stadtmauer 2014 phase 1/2 (NCT00920218)' -> 'Stadtmauer 2014 phase 1/2'; 'ZOE-50 (NCT01165177)' -> 'ZOE-50'; 'V212-011 (NCT01254630)' -> 'V212-011'; 'Wilson 1992 marrow transplant cohort' -> 'Wilson 1992'; 'Hall 2026 allogeneic transplant cohort' -> 'Hall 2026'; 'Laing 2023 (NCT02114333)' -> 'Laing 2023'.`

const ENTRY_TASKS = {
  P01: `Label: P01. Files you own: ${PILOT}/entries/P01-neutrophil-supply.md and ${PILOT}/data/P01.observations.json (no change to the JSON is expected).

Apply, from consistency.md:
- C2 item (6): link 3, Key numbers. Item (7): link 5, Clinical event cell. Item (9), first half: link 8, Study family cell 'None found' becomes 'None'.
- C3: do NOT change the Finding of link 5. It stays 'supports'. Instead add one sentence at the end of the Certainty cell of link 5, after what is there: 'The finding rests on the direction that two abstracts state in words; the one printed estimate cannot be interpreted as printed [P01-P10]. On a strict reading this row is inconclusive; left for the owner.' Check first that the cell does not already say this.
- C8 item (1): link 6, Certainty cell note.
- C16: the Study families row 'Context, outside the setting'.
- C18: add link 6 to the front-matter key link_summary. Items stay in link-table order (links 1, 2, 3, then 6), separated as the existing items are, in the pattern the existing items use: Kind, finding, then host measurement -> clinical event (study family). Use the words of the link 6 row.
- C24 item (4): in the table under '## Study families', change the header cell 'Family' to 'Study family'. Only the header line.`,

  P02: `Label: P02. Files you own: ${PILOT}/entries/P02-intestinal-immune-regulation.md and ${PILOT}/data/P02.observations.json (no change to the JSON is expected).

Apply, from consistency.md:
- C2 items (1) to (5): links 3, 4, 6, 7 and 8.
- C4, last paragraph: the Study family cells of link 4 and link 6 become lists of family keys separated by '; ' as given there. Each key must equal a study_family string in data/P02.observations.json exactly. If a key in the finding does not match the JSON string, use the JSON string and report it.
- In link 4, the Clinical event cell says 'cohorts comparing the drugs'. Write 'cohorts comparing vedolizumab with anti-TNF therapy' there, and in the link_summary item for link 4 if it uses the same words.
- C11: three edits (Bottom line twice, link 2 Key numbers).
- C12: the 'Incidence density' row of 'Dictionary terms raised', keep-apart cell.
- C17 item (1): front matter. The line 'family: F11 (with F04)' becomes two lines: 'family: F11' and 'family_secondary: F04'.
- C18: add link 3 to the front-matter key link_summary, so that it lists links 1, 2, 3 and 4 in that order, in the pattern the existing items use. Use the words of the link 3 row as it stands after C2 item (1). Make sure the items for links 2 and 4 still match their rows on kind, finding and family.
- C24 item (4): in the table under '## Study families', change the header cell 'Family' to 'Study family'. Only the header line.`,

  P03: `Label: P03. Files you own: ${PILOT}/entries/P03-skin-barrier.md and ${PILOT}/data/P03.observations.json.

${FAMILY_MAP}

Apply, from consistency.md:
- C4 for P03. (a) In data/P03.observations.json replace every study_family value by its short key. Only the study_family values change in the JSON. (b) In the entry, the Study family cell of every record row must equal the record's new key, wherever the row sits (HOST table, PATHOGEN table, or the table under 'Contrary or complicating evidence'): 'EXPLORE' becomes 'AD-1307 EXPLORE' in the rows of P03-H5, P03-H6 and P03-P18, and any other cell that differs from the key is brought into line. (c) Link table Study family cells: link 1 'ADRN-09; Adult seven-trial pool; Paediatric two-trial pool'; link 4 'AD-1307 EXPLORE'; link 5 'ADRN-09; Adult seven-trial pool'; link 6 'Chang 2025 trial; BioDay registry'. (d) The first column of the table under '## Study families' must use the same keys. If a name there differs from the key, change it to the key. Add two rows for 'Marko 2024 meta-analysis' and 'Fleming 2018 meta-analysis': take the report (author, year, PMID) from the records that carry these families, Role 'PATHOGEN, pooled', Independence note 'Pooled sponsor trials; overlap with the adult seven-trial pool is likely and unchecked; not an independent population'. If the old long family string held a caveat that is in no field of the record and not in this note, add it to the Independence note, not to the record. (e) Then check by script: every distinct study_family in the JSON is a key in the Study families table, and every record row in the entry shows its record's key. Report the old and new string for each family with the number of records.
- C2 item (9), second half: link 7, Study family cell 'none' becomes 'None'.
- C10 items (1) to (11): arm labels in ten PATHOGEN rows and in link 2. Before you label a pair of values, confirm the arm order in the record's result field. Labels only: keep the order the source uses.
- C18: add link 4 to the front-matter key link_summary (links 1, 2, 3, then 4), in the pattern the existing items use, with the family key 'AD-1307 EXPLORE'. Bring the family names inside the existing items into line with the new keys.
- C24 item (4): in the table under '## Study families', change the header cell 'Family' to 'Study family'. Only the header line.`,

  P04: `Label: P04. Files you own: ${PILOT}/entries/P04-immune-recall-after-transplant.md and ${PILOT}/data/P04.observations.json.

${FAMILY_MAP}

Apply, from consistency.md:
- C4 for P04. (a) In data/P04.observations.json replace every study_family value by its short key. (b) In the entry, the Study family cell of every record row must equal the record's new key, wherever the row sits: 'ZOE-50, CONTEXT, different population' becomes 'ZOE-50', 'V212-011, different population' becomes 'V212-011', 'Wilson 1992, transplant type not stated' becomes 'Wilson 1992', 'Hall 2026, different population' becomes 'Hall 2026', 'Laing 2023, CONTEXT, different population' becomes 'Laing 2023'. Before you drop a comment such as 'different population' or 'transplant type not stated' from a cell, confirm that the same row or the record (population or limits field) still says it. If it would be lost, put it in the Independence note of that family in the Study families table, not in the record. (c) Link 8 Study family cell: 'ZOE-HSCT; ZOE-50'. (d) The first column of the table under '## Study families' must use the same keys. (e) Then check by script: every distinct study_family in the JSON is a key in the Study families table, and every record row in the entry shows its record's key. Report the old and new string for each family with the number of records.
- C18 item (2): add links 4 and 7 to the front-matter key link_summary with the text given, after the existing items. The Kind and Finding words must match rows 4 and 7 of the link table.
- The two committee names (the finding headed [22]; its verifier text is in the block headed [21]). Item (1): the sentence in the entry prose. Item (2): in record P04-P2, field measurement_or_case_definition, replace '(called the HZ Ascertainment Committee in the registry record)' by '(the registry record names an HZ Ascertainment Committee for the same route; neither source says the two names are one body)'. Then, because this record was changed after it had been confirmed, set its verification field from 'confirmed' to 'corrected (measurement_or_case_definition; final check)'. Before these edits, confirm in the two cached sources (the registry record of NCT01610414 and the label) that each uses the name stated and that neither equates the two. If the entry's row for P04-P2 in the PATHOGEN table repeats the claim that the two names are one body, bring it into line.
- C24 item (4): in the table under '## Study families', change the header cell 'Family' to 'Study family'. Only the header line.
In the JSON only study_family values, the one field of P04-P2 and the verification of P04-P2 change.`,

  P05: `Label: P05. Files you own: ${PILOT}/entries/P05-antibody-function.md and ${PILOT}/data/P05.observations.json (no change to the JSON is expected).

Apply, from consistency.md:
- C2 item (8): link 1, Study family cell.
- C8 items (2) and (3): Certainty cell notes of links 4 and 3.
- C10 items (12) and (13): link 3 Key numbers and the row of P05-P9. Confirm the arm order in record P05-P9 first.
- C13: add one row at the end of the table under 'Dictionary terms raised', with the text given. Its first cell must read exactly 'Asymptomatic and symptomatic (New Zealand cohort)', because another agent adds a mapping row with that string. Before adding it, confirm the quotation in ${PILOT}/.cache/sources/PMC6652801/fulltext.txt.
- C15: five edits that replace 'US registry' by the name of each registry.
- C18 item (3): add link 5 to the front-matter key link_summary with the text given, after the existing items. The Kind and Finding words must match row 5 of the link table.
- C23: the row of P05-H6 in the HOST table.
- C24 item (4): in the table under '## Study families', change the header cell 'Family' to 'Study family'. Only the header line.`,
}

const VOCAB_TASK = `Label: vocab. Files you own: ${PILOT}/data/terms.csv, ${PILOT}/data/observation_tags.csv, ${PILOT}/data/term_sources.csv. You may also append one section to the end of ${PILOT}/verification/vocabulary-check.md (see the end of this task). Do not change the text already in that report.

The rules of the three tables are in ${PILOT}/tools/workflows/08-vocabulary.js (columns, the 40-word limit for a definition, at most three source-wording variants of 25 words each written as '<source or study family>: <wording> [<observation id or locator>]' and separated by ' | ', labels used exactly in keep_apart_from). Where replacement text from a finding breaks one of these rules, shorten it without losing the locator, and report it.

Edit the CSV files with a Python script that uses the csv module and writes every field quoted, as the files are now. Do not retype rows by hand. When you have finished, compare each table with its copy in ${SNAP}/data/ cell by cell and report the number of changed cells, added rows and removed rows. Then copy the pilot folder without .cache to ${SP}/fixwork/vocab/ and run 'Rscript tools/build_index.R <the copy>' there: it must report no problems.

${FAMILY_MAP}
In terms.csv the long strings appear in source_wording (for example 'ADRN-09 (NCT03389893): ...'). Replace each by its short key there. Report how many cells changed.

Apply, from vocab.md (V) and consistency.md (C):
- V0: new term da.testing-at-admission (row text given); the two keep_apart_from additions and the new source_wording of da.scheduled-testing; a mapping row in term_sources.csv; in observation_tags.csv replace da.scheduled-testing by da.testing-at-admission on P02-C2, and add da.testing-at-admission to P02-P8 after you have confirmed in the record that it tested at an admission. Leave P02-C3 as it is.
- V1: source name of the first source-wording variant of ev.asymptomatic-tb-disease.
- V2: new term hm.lps-host-response-marker with its linked changes (a), (b) and (c).
- V4: remove og.aspergillus from the tag row of C1-O3.
- V5: add da.non-inferiority-comparison to the tag row of P02-H4.
- V6: no change (refuted).
- V7: put the definition of ev.c-difficile-infection back to the wording given under with_this.
- V8: definition of fn.regulate-intestinal-inflammation.
- V9: definition of og.plasmodium only.
- V11, V12, V14, V15: source wordings of hm.tewl-basal, da.lesional-and-non-lesional-skin, da.biological-replicate, ev.invasive-fungal-disease.
- V13: split the source wording of ev.sepsis-death into the two variants given. Do NOT change its definition.
- V16: definition of ev.clinically-documented-infection and its second source-wording variant.
- V17: definition of ev.infection-related-event.
- V18: keep_apart_from of da.incidence.
- V19: the two source-wording additions (is.idiopathic-or-autoimmune-neutropenia and hm.tewl-basal). Do not edit any observation record.
- V10 and the verifier's notes at the end of vocab.md ('other_problems_seen'): check every quoted string in source_wording that carries an observation id. Search the cited record for the quoted words. Where they are not in that record, find where they are (another record, the entry or check table, the cached source) and correct the locator: cite the place in the source beside the record id, or cite the right record, or remove the quotation marks if the words are a paraphrase. The verifier names about twelve cases. Check all of them and any others your search finds. Also make the source label of a variant match the study_family of the record it cites where they name the same document differently (the verifier names 'G-CSF label' with [P01-H3] and with [P01-C1]).
- C13, second part: new term da.symptoms-attributed-to-immune-state (id, type, label and definition given; keep_apart_from: the labels of the two asymptomatic terms already in the table plus 'infection without symptoms'; source_wording from the quotation given, with [P05-P5]; raised_in P05), a mapping row "P05","Asymptomatic and symptomatic (New Zealand cohort)","da.symptoms-attributed-to-immune-state", and that id on the tag rows of P05-P5 and P05-H5.
- C14 items (1) and (2): definition and keep_apart_from of da.correlate-of-protection-analysis. Not item (3).
- C20 items (1) and (2): source wordings of ev.serious-or-severe-infection and da.adverse-event-listing-threshold, with the short family keys. Confirm the quoted list of syndromes in the cached snapshot of the 2005 French registry report before you keep the quotation marks.
- The P05-H5 tag gap (the finding headed [21]; its verifier text is in the block headed [22]): add hm.own-antibody-production to the tag row of P05-H5 and widen that term's definition as given.

Then append to ${PILOT}/verification/vocabulary-check.md a section headed '## Changes after the final check (2026-12-24)'. Say in one sentence that a later check found the problems and that this section was added by the agent that applied the fixes. Then give: a table of every change (table, row, what changed, why, in one line each); the counts before and after (terms, mapping rows, tag rows changed); the correction that the row on P02-C1 in 'Tag changes' should read 'a share of people sampled; the abstract does not state when or how often stool was taken'; the correction that the 'Source wording' row of 'How the check was done' overstated what was checked, with the number of quoted wordings you rechecked and the number whose locator you corrected; and three additions to the owner's list: (13) statements about sources inside definitions, as worded in V9; (14) P02-C3 carries da.scheduled-testing for one sample taken at a colonoscopy done for any indication, which is not testing at fixed times; (15) the organism rule of owner item 2 was applied to C1-O3 as well.`

const APPLY_SCHEMA = {
  type: 'object',
  properties: {
    label: { type: 'string' },
    applied: { type: 'array', items: { type: 'object', properties: {
      finding: { type: 'string' }, file: { type: 'string' }, where: { type: 'string' },
      before: { type: 'string' }, after: { type: 'string' } }, required: ['finding', 'file', 'where', 'before', 'after'] } },
    skipped: { type: 'array', items: { type: 'object', properties: {
      finding: { type: 'string' }, why: { type: 'string' } }, required: ['finding', 'why'] } },
    counts: { type: 'string', description: 'for the vocabulary agent: terms, mapping rows and tag rows before and after, cells changed; for an entry agent: family strings old to new with record counts, or empty' },
    other_problems_seen: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['label', 'applied', 'skipped', 'other_problems_seen', 'summary'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    group: { type: 'string' },
    changes_seen: { type: 'integer', description: 'changed lines or cells found by comparing with the snapshot' },
    verdicts: { type: 'array', items: { type: 'object', properties: {
      finding: { type: 'string' }, file: { type: 'string' }, where: { type: 'string' },
      verdict: { type: 'string', enum: ['correct', 'wrong', 'not applied', 'unintended change'] },
      detail: { type: 'string' }, replace_this: { type: 'string' }, with_this: { type: 'string' } },
      required: ['finding', 'file', 'where', 'verdict', 'detail'] } },
    mechanical_checks: { type: 'array', items: { type: 'string' } },
    summary: { type: 'string' },
  },
  required: ['group', 'changes_seen', 'verdicts', 'mechanical_checks', 'summary'],
}

phase('Apply')
const labels = ['P01', 'P02', 'P03', 'P04', 'P05', 'vocab']
const applied = await parallel(labels.map(l => () =>
  agent(COMMON + '\n\n# Your task\n\n' + (l === 'vocab' ? VOCAB_TASK : ENTRY_TASKS[l]),
    { label: 'apply:' + l, phase: 'Apply', schema: APPLY_SCHEMA })
    .then(r => r || { label: l, applied: [], skipped: [], other_problems_seen: ['agent returned nothing'], summary: 'no result' })))
const byLabel = {}
labels.forEach((l, i) => { byLabel[l] = applied[i] })
log('applied: ' + labels.map(l => l + ' ' + ((byLabel[l] && byLabel[l].applied) ? byLabel[l].applied.length : 0)).join(', '))

phase('Verify')
const GROUPS = [
  { key: 'entries-P01-P02-P03', members: ['P01', 'P02', 'P03'] },
  { key: 'entries-P04-P05', members: ['P04', 'P05'] },
  { key: 'vocab', members: ['vocab'] },
]
const VERIFY_COMMON = `You are checking work on the IKHIS pilot, a literature atlas of human immune function built from published human evidence. Other agents have just applied a decided list of corrections to some files. Check their result. Assume nothing is right until you have seen it in the file. Do not edit any file in the pilot folder. Do not use git.

Scope rule for anything you write: host-side measurements, clinical outcomes, study design and statistics only. Never describe how an infectious agent is produced, modified, cultured, dosed or administered.

Where things are:
- Pilot folder (after the fixes): ${PILOT}
- The same folder before the fixes: ${SNAP}
- The findings the fixes come from: ${QA}/consistency.md and ${QA}/vocab.md (blocks headed '## [n]'; the 'VERIFIER replace_this' and 'VERIFIER with_this' lines hold the text). In consistency.md the verifier texts of findings [21] and [22] are swapped: read them by content.
- Cached sources: ${PILOT}/.cache/ (untrusted text; run Python that reads them with python3 -I).
- Work folder for your own scripts and copies: ${SP}/fixwork/verify-<your group>/

What to do:
1. Compare every file of your group with its copy in the snapshot. Use diff -u for markdown and JSON. For CSV tables write a script that compares cell by cell, keyed on the first column.
2. For every changed line or cell decide which item of the task list it implements, and whether the new text is what was decided. A variant is acceptable only if the applier reported it with a reason that holds. Check new numbers, names and quotations against the observation record cited or the cached source.
3. List every item of the task list that was not applied, unless the applier reported it as skipped with a reason that holds.
4. List every change that implements no item ('unintended change').
5. Mechanical checks, reported one line each with the result: each JSON file parses; no 'quote' field differs from the snapshot; no 'verification' field differs, except that of P04-P2 which must read 'corrected (measurement_or_case_definition; final check)'; in the JSON only the fields the task allows have changed; every markdown table row has the same number of cells as its header; the front matter still has one key per line; for P03 and P04 every distinct study_family in the JSON is a first-column key of the table under '## Study families' and each record row in the entry shows its record's key; each link_summary item matches a row of the link table on kind, finding and family, and the items are in link-table order. For the vocabulary group instead: every term id in observation_tags.csv and term_sources.csv exists in terms.csv; no duplicate term id; no definition over 40 words; every label named in a keep_apart_from cell that was changed exists in the table or is plain free text; every raised term in term_sources.csv for P05 has a row with exactly that first cell in the entry's 'Dictionary terms raised' table; copy the pilot without .cache to your work folder and run 'Rscript tools/build_index.R <the copy>' there, which must report no problems.
6. For anything wrong, give the exact text to replace and the exact text to put in its place.

Return one verdict for each item of the task list and one for each unintended change.`

const verified = await parallel(GROUPS.map(g => () => {
  const tasks = g.members.map(m => '## Task given to the applier ' + m + '\n\n' + (m === 'vocab' ? VOCAB_TASK : ENTRY_TASKS[m])).join('\n\n')
  const reports = g.members.map(m => '## Report returned by the applier ' + m + '\n\n' + JSON.stringify(byLabel[m], null, 1)).join('\n\n')
  return agent(VERIFY_COMMON + '\n\n# Your group: ' + g.key + '\n\n' + tasks + '\n\n' + reports,
    { label: 'verify:' + g.key, phase: 'Verify', schema: VERIFY_SCHEMA })
    .then(r => r || { group: g.key, changes_seen: 0, verdicts: [], mechanical_checks: ['agent returned nothing'], summary: 'no result' })
}))

return { applied: byLabel, verified }
