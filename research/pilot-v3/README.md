# Third pilot: do different methods agree?

**26 December 2026 UTC** · [Rules](protocol/AMENDMENT-1.md) · [Reading guide](protocol/READING.md) · [Questions](protocol/claims.tsv) · [Searches](protocol/search-amended.tsv)

> **Bottom line.** This pilot has no findings yet. Agents settled the rules, and NFB hasn't checked the individual decisions. The questions, rules, searches and program are finished and locked. The studies still have to be searched for, chosen and read, by a person or by an AI system that can read clinical studies.

The pilot picks studies especially for triangulation: six questions, with up to three studies each that use different methods where possible. It asks whether those methods point to the same answer, and whether two readers working from the same rules get the same result. In F04 and F06, no two studies are expected to answer the question with different methods, so those two can only show whether a result repeats.

## Where it stands

| Part | Status |
|---|---|
| Six questions | Done. Drafted by Codex, unchanged since |
| Missing rules | Done. Settled by agents, because NFB handed them the reviewing and arbitrating. NFB hasn't checked the individual decisions |
| Searches | Done. Rewritten by an agent to drop trial names, places and years. Not run |
| Program | Done. It picks the studies, labels each pair, checks every table and writes the report |
| Practice on invented studies | Done three times. In the last run, two readers wrote the same code and number for all nine studies and nine pairs, and two screeners picked the same studies. A few sentences were then added to settle their remaining doubts, and nobody has practised with those |
| **Searching, choosing and reading the studies** | **Not started** |
| Results | None |
| Review by a clinician | Not started |
| Expanding the atlas | On hold, whatever this pilot finds |

**Why the reading hasn't started.** A safety check stopped Claude just as it was about to start on the studies. Claude hasn't retried that part or given it to another agent. Whether a person or another AI system takes it on is NFB's decision.

## How to finish it

Paste this into Codex or another AI system, or hand it to a person:

```text
Finish the third IKHIS pilot in research/pilot-v3. Follow protocol/READING.md from step 1.
Give the screener, each reader and the arbitrator to a different agent or person.
After every step, the coordinator runs: python3 -I research/pilot-v3/tools/pilot.py
Commit after the search and after every --freeze, so that git keeps a dated copy of each step.
Don't change a locked file. If a rule doesn't work, follow section 9 of protocol/AMENDMENT-1.md.
Once results/RESULTS.md is written and the program says that it matches the tables, update the status
table in research/pilot-v3/README.md and say there who or what filled each role. Then stop.
```

## What's here

| File | Use it to |
|---|---|
| [protocol/AMENDMENT-1.md](protocol/AMENDMENT-1.md) | See who decided each rule, and why |
| [protocol/RULINGS.md](protocol/RULINGS.md) | Read the arbitrators' decisions in full, with the objections |
| [protocol/READING.md](protocol/READING.md) | Do the work, step by step |
| [protocol/ranges.tsv](protocol/ranges.tsv) | See when an effect counts as negligible |
| [protocol/search.tsv](protocol/search.tsv) | See the original searches, kept for the record |
| [tools/pilot.py](tools/pilot.py) | Check the tables, see the next step and write the report |
| [tools/search.py](tools/search.py) | Run the searches once. It saves record numbers only |
| [tools/test_pilot.py](tools/test_pilot.py) | Test the program on invented studies |

The program and its tests run offline with Python 3.10 or later. The search and fetching papers need the internet.

```sh
python3 -I research/pilot-v3/tools/test_pilot.py
python3 -I research/pilot-v3/tools/pilot.py
```
