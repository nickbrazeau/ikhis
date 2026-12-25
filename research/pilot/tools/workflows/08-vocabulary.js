export const meta = {
  name: 'ikhis-pilot-vocabulary',
  description: 'Build the IKHIS pilot vocabulary and tag every observation with it, then check the vocabulary and tags adversarially',
  phases: [
    { title: 'Curate', detail: 'one curator merges the terms raised by the entries into a vocabulary and tags every observation' },
    { title: 'Check', detail: 'a checker tries to break the vocabulary: duplicates, study facts in definitions, wrong or missing tags' },
  ],
}

const ROOT = '/path/to/ikhis'
const PILOT = ROOT + '/research/pilot'
const BUILD = 'Rscript ' + PILOT + '/tools/build_index.R ' + PILOT

const DESIGNS = [
  'HOST: controlled human infection',
  'HOST: non-infectious human challenge',
  'HOST: vaccine response in vivo',
  'HOST: ex vivo or in vitro assay of human samples',
  'HOST: drug effect measured in treated people',
  'HOST: laboratory measurement without an imposed perturbation',
  'PATHOGEN: infections under immune-modifying therapy',
  'PATHOGEN: infections in an inborn error of immunity',
  'PATHOGEN: infections in an acquired immune deficiency or disease state',
  'CONTEXT',
]

const COMMON = `You are working on IKHIS, a research atlas and dictionary of human immune functions built from published clinical and human-immunology literature. Repository root: ${ROOT}. Today is 2026-12-24 (UTC).

FIRST read ${PILOT}/METHOD.md in full, then the function map in ${ROOT}/research/BLUEPRINT.md (the twelve function families F01 to F12).

SCOPE RULE (strict). This is a vocabulary for host responses and clinical outcomes. Work only with what was measured in people or in human samples, the study design and the statistics. Never write out how an infectious agent is produced, modified, cultured, dosed or administered. For a challenge study write only: controlled human challenge with <organism>.

THE MATERIAL (all under ${PILOT}):
- entries/P01 to P05 (*.md): each has a front-matter "function", a section "## Dictionary terms raised" (a table: Term | Definition as the source uses it | Keep apart from) and observation tables.
- checks/host-measurement-checks.md and checks/clinical-definition-checks.md: three checks each (H1 to H3, C1 to C3), every check with its own "Dictionary terms raised" table.
- data/*.observations.json: the observation records (fields in METHOD.md section 6).
- Two compact reading files, copied mechanically from the files above so that you do not have to load everything:
    ${PILOT}/.cache/stages/vocab/raised_terms.md          every "Dictionary terms raised" table, labelled by the entry or check that raised it, with each entry's function, family and setting
    ${PILOT}/.cache/stages/vocab/observations_compact.md  one short block per observation record (design, study family, population, perturbation or immune state, comparator, measurement or case definition, result); long fields are cut and end with [...]
  Start from these two. Open an entry, a check or a record whenever a compact row is not enough to decide. Do not edit the compact files.
Entry P06 does not exist. Do not create content for it.

THE THREE TABLES YOU ${'${ROLE}'} (CSV, UTF-8, comma separated, every field quoted with double quotes, a header row):

1. ${PILOT}/data/terms.csv with the columns  term_id,type,label,definition,parent,keep_apart_from,source_wording,raised_in
 - type is one of: function | immune state | perturbation | host measurement | clinical event | organism or syndrome | design or analysis term
 - term_id is a prefix, a dot and a slug in lower-case ASCII with hyphens. Prefixes: fn (function), is (immune state), pt (perturbation), hm (host measurement), ev (clinical event), og (organism or syndrome), da (design or analysis term). Example: ev.herpes-zoster-confirmed
 - label: sentence case, eight words at most, one meaning.
 - definition: 40 words at most. The meaning only. No study results, no numbers from a study, no trial names, no drug brand names.
 - parent: for a function, its family code (F01 to F12, one code). For other types, the term_id of a broader term in this table, or empty.
 - keep_apart_from: neighbouring concepts a reader could confuse with this one, separated by "; ". Where the neighbour is in this table, use its label exactly.
 - source_wording: how sources word or operationalise the term where that differs from the definition or between sources. At most three variants, each as "<source or study family>: <wording of 25 words at most> [<observation id or locator>]", separated by " | ". Empty when there is nothing to add.
 - raised_in: where the term comes from, separated by ";": P01 to P05, H1 to H3, C1 to C3 (the check, not the bundle), or "tags" when you created it only to tag observations.
 - Immune state means how immunity was altered in the people studied (an inborn error, an acquired condition, a disease state, or none: healthy). Perturbation means what was imposed or given (a drug, a vaccine, a challenge, an ex vivo stimulus).

2. ${PILOT}/data/observation_tags.csv with the columns  obs_id,design_type,term_ids
 - one row per observation record in data/*.observations.json, no more and no fewer;
 - design_type is exactly one of:
${DESIGNS.map(d => '     ' + d).join('\n')}
   Classify the result, not the paper (METHOD.md section 1). A HOST record takes a HOST type, a PATHOGEN record a PATHOGEN type, a CONTEXT record CONTEXT. For PATHOGEN the type names why immunity is altered in the people who had the events. If an inborn or acquired state and a therapy are both present, choose the alteration that the comparison in that record is about, and tag the other as a term.
 - term_ids: term ids separated by ";". Every record gets at least one immune state term (use a term for healthy volunteers where that applies). A record gets a perturbation term when something was imposed or given. A HOST record gets at least one host measurement term. A PATHOGEN record gets at least one clinical event term. Add an organism or syndrome term only where the source names the organism or the syndrome. Add a design or analysis term where the record turns on it (for example an analysis population or a kind of endpoint).

3. ${PILOT}/data/term_sources.csv with the columns  source,raised_term,term_id
 - one row for every row of every "Dictionary terms raised" table: source is P01 to P05, H1 to H3 or C1 to C3; raised_term is the first cell exactly as written; term_id is the vocabulary term it maps to. Two raised terms may map to one term_id. One raised term that holds two meanings maps to two rows.

RULES FOR THE VOCABULARY.
- One term, one meaning. Merge raised terms from different entries only when they mean the same thing. When sources use one word for different things (for example an event defined by a test in one study and by a diagnosis plus treatment in another), keep one term for the shared core and record each operational definition in source_wording, or make separate terms when the meanings differ in kind (detection versus clinical infection; a person with an event versus an episode).
- Keep apart, as separate terms: detection or carriage, clinical infection, and organism-confirmed infection; first event, recurrence and reactivation; a binding antibody measurement and a functional antibody measurement; a cell count and a cell function; a response rate and protection.
- Do not invent meanings. A definition must follow from the entries, the checks, the records or the function map. If you add general knowledge to make a definition usable, keep it to what a textbook glossary would say and do not add numbers.
- Function terms: one per entry (from its front matter) plus those the check bundles name. Give each its family as parent.

After writing, run:  ${BUILD}
It builds INDEX.md and DICTIONARY.md and lists problems (unknown ids, observations without tags, design types or term types outside the lists, definitions over 40 words, function terms without a family). Fix the tables until it reports no problems. Do not edit INDEX.md or DICTIONARY.md by hand, and do not edit the entries, the checks or the observation records.`

const CURATE = COMMON.replace('${ROLE}', 'WRITE') + `

YOUR TASK: curate the vocabulary and tag every observation.

1. Read the two compact files in full. Open entries, checks and records for the detail they leave out.
2. Draft the term list: every raised term mapped (term_sources.csv), merged or split by the rules above; then the terms the tags need (immune states, perturbations, measurements, events, organisms). Write terms.csv and term_sources.csv to disk as soon as they are drafted, before you start tagging, so that the work survives an interruption.
3. Tag every observation. Write observation_tags.csv file by file (P01, then P02, and so on) and save after each.
4. Run the build until it reports no problems.
5. Read DICTIONARY.md once as a reader who knows immunology but not these entries. Fix definitions that are unclear, circular, or that smuggle in a study result.

Return the structured summary. merged lists raised terms from different sources that you mapped to one term; split lists raised terms you divided into more than one; hard_cases lists terms where the sources disagree on meaning and how you handled each.`

const CHECK = COMMON.replace('${ROLE}', 'CHECK AND CORRECT') + `

YOUR TASK: check the vocabulary and the tags, and correct them. A curator has written the three tables. Assume they contain errors.

1. Vocabulary (terms.csv). For every term check: the definition is a meaning and not a finding (no study result, number, trial or brand name); it is not circular; it fits the wording of the sources it came from (open the entry or check that raised it); type and prefix agree; the parent is right; keep_apart_from names real neighbours. Look for pairs of terms that mean the same thing and should merge, and for single terms that hide two meanings and should split: detection versus clinical infection; a person with an event versus an episode; binding versus functional antibody; count versus function; response rate versus protection.
2. Mapping (term_sources.csv). Every row of every "Dictionary terms raised" table in the five entries and the six checks has a row, with the first cell copied exactly, and maps to a term whose definition matches what that table says.
3. Tags (observation_tags.csv). Check every row against its observation record: the design type follows METHOD.md section 1 and the list; each term is supported by the record's own text (population, perturbation_or_immune_state, measurement_or_case_definition, result); nothing the record is about is missing; an organism or syndrome is tagged only where the source names it. Check all rows, not a sample.
4. Correct the tables in place. Run the build until it reports no problems.
5. Write ${PILOT}/verification/vocabulary-check.md: counts; a table of term changes (Term | Problem | Change); a table of tag changes (Observation | Problem | Change); merges and splits you made; anything left for the owner to decide.

Return the structured summary.`

const CURATE_SCHEMA = {
  type: 'object',
  properties: {
    n_terms: { type: 'integer' },
    terms_by_type: { type: 'string' },
    n_raised_terms_mapped: { type: 'integer' },
    n_observations_tagged: { type: 'integer' },
    merged: { type: 'array', items: { type: 'string' } },
    split: { type: 'array', items: { type: 'string' } },
    hard_cases: { type: 'array', items: { type: 'string' } },
    build_output_tail: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['n_terms', 'terms_by_type', 'n_raised_terms_mapped', 'n_observations_tagged', 'merged', 'split', 'hard_cases', 'build_output_tail', 'problems'],
}
const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    n_terms_start: { type: 'integer' },
    n_terms_final: { type: 'integer' },
    terms_changed: { type: 'integer' },
    terms_merged: { type: 'integer' },
    terms_split: { type: 'integer' },
    definitions_with_study_facts_fixed: { type: 'integer' },
    mapping_rows_missing_or_wrong: { type: 'integer' },
    tag_rows_checked: { type: 'integer' },
    tag_rows_changed: { type: 'integer' },
    design_types_changed: { type: 'integer' },
    examples: { type: 'array', items: { type: 'object', properties: { what: { type: 'string' }, before: { type: 'string' }, after: { type: 'string' }, why: { type: 'string' } }, required: ['what', 'before', 'after', 'why'] } },
    for_owner: { type: 'array', items: { type: 'string' } },
    build_output_tail: { type: 'string' },
    report_path: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['n_terms_start', 'n_terms_final', 'terms_changed', 'terms_merged', 'terms_split', 'definitions_with_study_facts_fixed', 'mapping_rows_missing_or_wrong', 'tag_rows_checked', 'tag_rows_changed', 'design_types_changed', 'examples', 'for_owner', 'build_output_tail', 'report_path', 'problems'],
}

const EXTRA = {}
if (args && args.checkModel) EXTRA.model = args.checkModel
if (args && args.checkEffort) EXTRA.effort = args.checkEffort

phase('Curate')
const curated = await agent(CURATE, { label: 'curate:vocabulary', phase: 'Curate', schema: CURATE_SCHEMA, agentType: 'general-purpose' })
if (!curated) {
  log('The curator returned nothing; the check is skipped')
  return { curated: null, checked: null }
}
phase('Check')
const checked = await agent(CHECK, { label: 'check:vocabulary', phase: 'Check', schema: CHECK_SCHEMA, agentType: 'general-purpose', ...EXTRA })
return { curated, checked }
