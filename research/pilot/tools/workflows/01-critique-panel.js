export const meta = {
  name: 'ikhis-critique-panel',
  description: 'Three independent critics evaluate the earlier IKHIS restart plan through domain, methods and product lenses',
  phases: [{ title: 'Critique', detail: 'three critics with distinct lenses read the plan documents' }],
}

const ROOT = '/path/to/ikhis'

const BRIEF = `BACKGROUND. IKHIS is a research project being restarted by its owner (NFB, a physician-scientist working largely alone with AI agents). An earlier assistant wrote a restart plan. You are asked for a critical, independent evaluation of that plan. Be specific and candid. Praise only what earns it.

THE OWNER'S BRIEF (paraphrased closely from the owner's own words).
- Build a comprehensive atlas and dictionary of the human immune system from two perspectives, called arms.
- Arm 1, HOST, the artificial experimental arm: artificial immune perturbations, through human challenge studies and cell culture or assay challenges, and how the host responds.
- Arm 2, PATHOGEN, the natural experimental arm: publicly available clinical data on infections that arise when patients receive immunomodulatory therapy, or in people with congenital or acquired immunodeficiency, used as a window on how immune functions work.
- This is a complete overhaul. Earlier methods (a signed host-response network, ensembles, a respiratory-virus restriction) are not binding and are to be treated with scepticism.
- The owner then agreed with this recommendation: organize IKHIS around human immune functions; each entry should be readable from either direction (HOST: what changes after a defined experimental perturbation? PATHOGEN: what clinical infections occur when immunity is altered? Integration: how convincingly do those observations explain each other?). The owner added: we are not limited to respiratory viruses; start from first principles and build a plan to proceed.
- The owner now wants to run the pilot on all six proposed entries.

THE PLAN TO EVALUATE (read all of these in full):
${ROOT}/README.md
${ROOT}/research/PLAN.md
${ROOT}/research/BLUEPRINT.md
${ROOT}/research/PROTOCOL.md
${ROOT}/research/FIRST_REVIEW.md
${ROOT}/research/READER.md
${ROOT}/research/SOURCE_REVIEW.md
${ROOT}/research/EXAMPLES.md

Do NOT open anything under ${ROOT}/research/pilot/ except where a path under ${ROOT}/research/pilot/.cache/ is named below. Your evaluation must be independent of later work.

Stay at the level of study design, evidence synthesis, clinical immunology and information design. Do not describe laboratory methods for handling infectious agents.

For every weakness give the evidence: the file and a short quote or a precise description of the passage. Give a severity (critical: the plan cannot deliver the owner's goal unless fixed; major: it will waste substantial effort or mislead; minor) and a concrete fix. Where you think a component is good, say keep. Do not pad: 6 to 12 weaknesses and 3 to 6 strengths is the right size. Finish with the three changes you would make before starting the pilot.`

const LENSES = [
  {
    key: 'domain',
    prompt: `YOUR LENS: clinical immunology and infectious diseases.
Questions to answer. Does the scientific framing capture what makes the two-arm idea powerful, namely that infections arising under a defined immune alteration reveal which immune functions matter for which kinds of infection, and that controlled perturbation shows what a function does? Do the six pilot questions and six side checks actually test that premise, or do they mostly test curation hygiene? Which classic, well-documented pairings of an immune alteration with a characteristic pattern of clinical infection (from inborn errors of immunity and from targeted immunomodulatory drugs) are absent from the pilot, and does that matter? Is Arm 1 as the owner defined it (challenge studies and cell or assay perturbation) adequately represented, or have drug-trial biomarkers displaced it? Is the twelve-family function map sound: compare it with how the field already organizes immune function, for example the tables of the IUIS classification of inborn errors of immunity and the mechanism-based framework in the IDSA 2026 guidance introduction, whose text is at ${ROOT}/research/pilot/.cache/idsa/idsa-immunomod-introduction-paper-12.22.2026.txt (read the section headed A Mechanism-based Framework for Infectious Risk and Table 1). What is missing, merged or misplaced? Are there scientific statements in the plan that are wrong, naive or overcautious? The plan designates the IDSA dashboard as the expert authority: how much of the pilot does that guidance actually cover, and was it used?`,
  },
  {
    key: 'methods',
    prompt: `YOUR LENS: evidence synthesis and epidemiological methods.
Questions to answer. Is the review protocol rigorous where it needs to be and light where it can be? Judge its rules on study families and independence, the separation of four comparisons (effect on a measurement, effect on events, marker to event association, mediation), handling of missingness, and the proposed evaluation of whether the two-arm format helps readers. Which parts are over-engineered for a pilot, and which are under-specified (for example no fixed schema, no named levels for the strength of a link between arms, no rule for choosing among many results in a paper, no search strategy that could be reproduced)? Is the six-week plan with a curator and two part-time reviewers realistic for a single owner working with AI agents, and how should independent reading be adapted honestly to that reality? Is the claim-checking of the worked examples adequate: how many quantitative claims in FIRST_REVIEW.md and EXAMPLES.md come from abstracts only, and how many were independently verified? Does the plan have a way to be wrong, that is, a result that would make the owner abandon or reshape the two-arm format? Compare with established practice (Cochrane handbook, PRISMA-ScR, GRADE, evidence gap maps, triangulation) only where the comparison changes a recommendation.`,
  },
  {
    key: 'product',
    prompt: `YOUR LENS: knowledge engineering and usability of the atlas and dictionary as a product.
Questions to answer. After this plan, what exists that a reader could use? Count the documents, estimate their overlap, and say whether a newcomer could find the definition of an entry, a blank template and a worked example without reading everything. Is there a data model: identifiers, controlled values, a machine-checkable link from every number to its source? Is research before software being confused with no structure? Compare with the earlier atlas in this repository, which had a schema and release process: read ${ROOT}/atlas/README.md, ${ROOT}/atlas/data/schema.sql and the head of ${ROOT}/atlas/data/DATA_DICTIONARY.md, and ${ROOT}/data_dictionary/README.md. What should be reused from them and what should not? Is the dictionary (terms) distinct enough from the atlas (function entries) and from the evidence records to be maintained? How would this scale from 6 entries to 100 without the prose collapsing under its own qualifications? Judge the writing itself as product: is the positive content (what is known) findable, or buried under statements of what cannot be concluded? What is the smallest structured format that would keep the plan's good rules and make entries checkable?`,
  },
]

const SCHEMA = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    overall_verdict: { type: 'string' },
    strengths: { type: 'array', items: { type: 'string' } },
    weaknesses: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          issue: { type: 'string' },
          evidence: { type: 'string' },
          severity: { type: 'string', enum: ['critical', 'major', 'minor'] },
          fix: { type: 'string' },
        },
        required: ['issue', 'evidence', 'severity', 'fix'],
      },
    },
    component_verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          component: { type: 'string' },
          verdict: { type: 'string', enum: ['keep', 'modify', 'drop'] },
          reason: { type: 'string' },
        },
        required: ['component', 'verdict', 'reason'],
      },
    },
    top_changes: { type: 'array', items: { type: 'string' } },
  },
  required: ['lens', 'overall_verdict', 'strengths', 'weaknesses', 'component_verdicts', 'top_changes'],
}

phase('Critique')
const results = await parallel(LENSES.map((l) => () =>
  agent(BRIEF + '\n\n' + l.prompt + '\n\nReturn the structured evaluation requested by the output schema. Set lens to ' + l.key + '.', {
    label: 'critic:' + l.key,
    phase: 'Critique',
    schema: SCHEMA,
    agentType: 'general-purpose',
  })
))
return results.map((r, i) => r ? r : { lens: LENSES[i].key, failed: true })
