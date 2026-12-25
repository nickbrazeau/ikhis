# Pilot expectations and decision rules

**Written 2026-12-24 UTC by the orchestrating reviewer, after the extraction and blind-reading agents were launched and before any of their output was read. The agents did not see this file.** It was held outside the repository until extraction finished. Its SHA-256 at the time of writing is recorded in the pilot README.

The earlier plan declared every pilot outcome acceptable in advance. These expectations give the pilot a way to be wrong. The thresholds are defaults for NFB to change.

## Expected linkage level per entry

Levels are defined in `METHOD.md` section 4.

| Entry | Role | Expected level | Why |
|---|---|---|---|
| P01 Neutrophil supply | Positive control | L2 | One randomized trial reports both the count response and infection-related events at group level. No person-level or mediation analysis is expected. |
| P02 Intestinal immune regulation | Open | L1, possibly L2 within the trial family | The cohort and the trial are different populations. The trial family may report tissue outcomes and infection adverse events together, but not for *C. difficile* specifically. |
| P03 Skin barrier | Open | L1 | The barrier measurement and the infection counts come from different trials. |
| P04 Immune recall after transplantation | Open | L2 | One trial reports immune responses and clinical efficacy at group level. A published correlate analysis is not expected. |
| P05 Antibody function | Positive control | L2 or higher | A randomized replacement trial plus inborn and acquired cohorts. Person-level trough analyses may reach L3. |
| P06 Early inflammatory coordination | Open | L1 across arms | The person-level association is inside the HOST arm. The clinical counterpart comes from other populations. |

## What would count against the method or the format

1. **The ladder fails its positive controls.** If P01 or P05 is rated below L2 by both the extractor and the blind reader, the ladder or the extraction is not capturing well-established links and must be revised before any further entry.
2. **Integration adds nothing.** If no more than two of the six entries produce a "sentence that changes" that narrows a claim or exposes a conflict, as judged by the verifier and not the writer, the integration prose has not earned its place. The fallback is two cross-indexed one-arm catalogues with a gap map.
3. **The experimental arm is hollow.** If, apart from P06, no entry holds a challenge or ex vivo observation that reaches at least L1 with a clinical observation, Arm 1 as NFB defined it is not yet represented and the next round should be chosen to fix that.
4. **The record is unreliable.** If the verifier corrects or disputes more than one observation in five, or the blind reader and the extractor disagree on the linkage level for more than two entries, the record definition or the instructions need redesign before scaling.
5. **The sources are out of reach.** If more than one third of the observations behind the bottom lines rest on abstract-only reading, the pilot's conclusions are provisional until NFB supplies the full texts.
