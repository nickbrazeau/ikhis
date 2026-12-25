# Supplemental screen calibration · 25 December 2026 UTC

**Purpose.** Decide which reports merit a full-text check when starting from a title and abstract. This exercise covers the 29 original records and no others. It follows the primary screen. The designers have seen that screen. An abstract may omit an eligible analysis. Do not infer the contents of an article. This check is intentionally sensitive and does not establish final eligibility.

Use only the supplied title and abstract text for each record, including any indication that the abstract is unavailable. Do not read earlier decisions or other reviewers’ work. Do not perform a new search. Record aggregate evidence only. Never describe experimental procedures, recommend therapies or quote the source.

## Relevance

| Entry | Target population and response | Corresponding clinical event |
|---|---|---|
| P01 | Congenital or severe chronic neutropenia and neutrophil supply or function | Naturally occurring infection |
| P02 | Ulcerative colitis and vedolizumab, including mixed IBD reports that may contain these patients | Intestinal infection |
| P03 | Atopic dermatitis and skin barrier function under dupilumab | Clinical skin infection |
| P04 | Autologous transplant recipients with zoster-related cellular or antibody measurements | Clinical zoster |
| P05 | Common variable immunodeficiency and antibody production or levels | Respiratory infection |
| P06 | Solid organ recipients with a cellular or cytokine response relevant to influenza | Natural influenza |

## Three independent decisions

1. **scope** · Use `yes` for an original human result concerning the population and function, even if there is no clinical event or the response is absent. Use `no` for explicit reviews, wrong populations, unrelated cell types, solely model work or unrelated functions. Use `unclear` for uncertain human eligibility or unavailable abstracts. A reply with no accessible data is unclear. If scope is no, enter `na` in both fields below. If no abstract is supplied use `unclear` in all three fields.
2. **response** · Use `controlled` only when the abstract explicitly describes a human challenge or a functional response of human samples with a stated reference condition, including a comparator group for the relevant assay. Use `possible` for a functional assay or an imposed barrier stress with the reference condition or details missing. A stimulation index reported without its denominator is possible. Use `none` where the report describes only a vaccine or treatment response, binding, staining, serum levels or basal characterization without a candidate functional contrast. Use `unclear` if the abstract is insufficient to distinguish these. Assignment to a drug or vaccine need not exclude a separate assay comparison.
3. **joint** · Independently of response, use `yes` if the text reports testing a relation of a marker to the specified natural clinical event in individuals, including a null association. Use `possible` if a relation to protection is stated but its unit is uncertain. Use `none` for two marginal summaries, adverse reactions alone, therapy response, seroconversion, or no such relation described. Use `unclear` if the abstract is insufficient to decide. A history of infection in one case alone does not establish a test of association.

## Action derived by the program

- If scope is no, set aside.
- If scope is yes and either response is controlled or joint is yes, prioritize full-text review.
- In other cases, if scope is unclear or either field is possible or unclear, retrieve to decide.
- Otherwise set aside. This refers to the defined target only. A report can remain useful as adjacent evidence.

Report exact agreement on each field, the three action levels and the binary decision to retrieve. Show both positive overlap and how many of the previously identified eligible reports would be overlooked, together with the number requiring retrieval. Always retain an eligible full-text finding even if the abstract screen misses it. The eligible cases are known anchors, not a validation set. The two screens use different materials and answer different questions.

Return a tab-separated file with fields `entry`, `pmid`, `scope`, `response`, `joint`, `reason`. Give one short reason per hit. State limits and prior exposure in a separate brief note.
