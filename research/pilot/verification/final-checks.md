# Final checks, and the fixes that followed · IKHIS pilot

**Review of 24 December 2026 UTC, completed from the saved review files on 25 December.** This log records the state at each review. Later corrections and the separate sixth assessment appear in [the results](../README.md). The reviewers were automated. Human adjudication is pending.

The text of the checks is archived in [round 1](../tools/workflows/09-final-checks-round1.js), [round 2](../tools/workflows/09-final-checks.js) and [the correction pass](../tools/workflows/10-apply-fixes.js). The [review results](../data/verification_results.json) retain the reports under `check`, `apply` and `verify`. The earlier results for `check/facts` and `verify/vocab` are under `earlier`. Findings are numbered from zero in the stored reports. The action notes below include the earlier reviewer's account and the subsequent checks.

## 1. What was run

| Round | Check | What the agent did | Problems | Error / inconsistency / cosmetic | Second agent: confirmed / partly / refuted |
|---|---|---|---|---|---|
| 1 | Facts | Compared every statement in the pilot README and the critique with the files | 31 | 3 / 21 / 7 | not run |
| 2 | Consistency | Compared the entries, checks, records, tables and generated views with each other | 25 | 3 / 20 / 2 | 16 / 9 / 0 |
| 2 | Facts | Compared every statement in the pilot README and the critique with the files, after the round 1 corrections | 17 | 0 / 8 / 9 | 12 / 5 / 0 |
| 2 | Vocab | Rechecked the vocabulary checker's changes, a sample of tag rows and a sample of definitions | 20 | 2 / 10 / 8 | 15 / 4 / 1 |
| 2 | Lookup test | Answered 12 questions from INDEX.md and DICTIONARY.md, opening an entry only where they pointed | 8 reader problems | | scored by the orchestrator against a key written beforehand |
| 2 | Cold read | Read the pilot README and the critique once, as the owner would | 25 passages | | not run |

Round 1 covered the two reports before the vocabulary was complete. A second reviewer challenged each round 2 finding about consistency, vocabulary and the reports. The lookup test used a key written in advance. The cold reader opened only the two reports before giving feedback.

## 2. What round 2 found, and what was done with each finding

**Applied** means the designated changes were made. **Fixed in a script** includes method documentation. Partial changes and decisions reserved for NFB are named. Items describe the then-current report. The final rewrite condensed and reordered it.

### 2.1 Consistency across files

25 problems: 3 errors, 20 inconsistencies, 2 cosmetic. The second agent confirmed 16, confirmed 9 in part and refuted none.

| # | Grade | Second agent | Finding | What was done | Status |
|---|---|---|---|---|---|
| 0 | error | confirmed | A lookup lists only records tagged with the exact term. | `tools/build_index.R` rewritten: a term now also lists the records of its narrower terms and names them, and the dictionary names each term's broader term | fixed in a script |
| 1 | error | confirmed | The table lists rows that the entries themselves say are not independent populations, and rows that are not populations at all. | INDEX section 10 now opens by saying that a row is one study-family string and not always an independent population | fixed in a script |
| 2 | inconsistency | partly | All Records ids exist and equal the ids cited in the Key numbers. | Link rows edited so that host measurement, clinical event, study family and cited records agree: P01 links 3, 5 and 8; P02 links 3, 4, 6, 7 and 8; P03 link 7; P05 link 1. P04 link 8 was settled under finding 4 | applied |
| 3 | error | confirmed | The finding is stated as support, but the cited records do not give a usable estimate. | The finding of P01 link 5 stays `supports`. A sentence added to its Certainty cell says that it rests on the direction two abstracts state in words, that the one printed estimate cannot be interpreted as printed, and that on a strict reading the row is inconclusive | left for the owner |
| 4 | inconsistency | confirmed | One study has a different family string in different files. | P03 (15 strings, 29 records) and P04 (9 strings, 25 records) now carry one short key per study family in the records, the entry tables, the link cells and `link_summary`. In P02 the link cells were brought to the record keys. Two meta-analyses in P03 gained rows in the Study families table. The vocabulary's source wordings were brought to the same keys | applied |
| 5 | inconsistency | partly | The registry number is in the data but not shown. | INDEX section 10 now shows a registry id of any kind that a record holds (COSTOP). The SCNIR number is in the P01 Study families table and in no record, so it is still not shown | fixed in a script |
| 6 | inconsistency | confirmed | Section 11 is driven by the verification field only. | INDEX section 11 now also lists records with another verdict that hold text labelled unverified | fixed in a script |
| 7 | inconsistency | confirmed | Two different findings are merged in one count. | INDEX section 9 now counts `not reported` and `not tested` in separate columns. Left for the owner: the uneven use of the two values across entries, and a certainty of `unrated` for rows that were never analysed | applied in part |
| 8 | inconsistency | partly | The kind does not fit METHOD section 10 on its face in five rows. | Notes added to the Certainty cells of P01 link 6 and P05 links 3 and 4 that say why the kind is arguable. No kind was changed. The rule is left for the owner | applied in part |
| 9 | inconsistency | confirmed | +D is given by different rules in different entries. | +D needs a written rule before it can be applied evenly. Nothing changed | left for the owner |
| 10 | inconsistency | partly | Arm order is unlabelled or opposite to the column header. | Arm labels added in 11 cells of P03 and 2 of P05, each checked against the record's result field | applied |
| 11 | inconsistency | partly | The entry's own term row defines mucosal healing as the composite (25.6% vs 6.7%) and says to keep it apart from histologic remission. | P02 Bottom line and link 2 now say histologic remission or endoscopic improvement where they said "healing". The applier found five further uses of the bare word in prose that were not on its list; they stand | applied in part |
| 12 | inconsistency | confirmed | The definition and the keep-apart item are the same thing. | P02, raised-term row for incidence density: the keep-apart cell now names the other measures | applied |
| 13 | inconsistency | partly | The words are used with no definition and are not raised as a term. | P05 now defines how the New Zealand cohort grouped symptoms. The mapping points to the new term and to P05-P5 and P05-H5. | applied |
| 14 | inconsistency | confirmed | The definition equals METHOD level L3. By it, P04 links 5 and 7 (classed L3) would be correlate analyses, while only P04 link 2 is classed L4m. | The dictionary now distinguishes an analysis of the intervention effect from an association with risk. Removed the tag on P04-H7. The original method and the L4m rating of the other analysis remain open for review. | applied in part |
| 15 | inconsistency | confirmed | One phrase covers three different populations. | P05: five places now name the registry they mean (USIDNET, the earlier United States XLA registry, the Massachusetts hospital data registry) | applied |
| 16 | inconsistency | partly | The obs table and the JSON use these three family keys. | P01 Study families table: the context row now names its three family keys | applied |
| 17 | inconsistency | confirmed | The METHOD section 5 template holds one family. | P02 front matter now has `family: F11` and `family_secondary: F04`. The METHOD template lists the key, and INDEX section 2 lists P02 under F04 as a second family | applied |
| 18 | inconsistency | confirmed | All five entries carry a key 'link_summary' that the template does not list. | The METHOD template now describes `link_summary`. One item was added in P01 (link 6), P02 (link 3), P03 (link 4) and P05 (link 5), and two in P04 (links 4 and 7), so that each link a Bottom line cites has one | applied |
| 19 | inconsistency | partly | Six entries are named, five exist. | The method now distinguishes the planned six from the five completed during the original run. Its expectations and expected levels remain unchanged. P06 is a separate assessment. | applied |
| 20 | inconsistency | confirmed | The source wording is cited from a record that is not tagged with the term. | The two wording cells now distinguish records that supply definitions from records that actually carry the tags. | applied |
| 21 | inconsistency | partly | The lookup does not lead to P05-H5, the record behind the link that the P05 Bottom line leans on. | The P05-H5 tags now include own antibody production and grouping by attributed symptoms. The definition covers the pretreatment vaccine result. The original verifier swapped the suggested text for items 21 and 22. Actions here follow the subject of each finding. | applied |
| 22 | cosmetic | confirmed | Two committee names are given for case confirmation. | P04: the prose and record P04-P2 no longer say that the label's committee and the registry's committee are one body. The record's verdict is now `corrected (measurement_or_case_definition; final check)` The earlier verification text for this item appeared under item 21. | applied |
| 23 | inconsistency | confirmed | The row does not say that these 96 are the subset with IgG tests. | P05: the row of P05-H6 now says that these 96 are the people with IgG tests among 259 given replacement | applied |
| 24 | cosmetic | confirmed | Small format differences across files. | Header "Study family" in all five Study families tables, and "None" as the one spelling for a link with no family. Left: the case and punctuation of Certainty cells and the format of IDSA page locators | applied in part |

Status counts: applied 14; applied in part 5; fixed in a script 4; left for the owner 2.

### 2.2 Vocabulary and tags

20 problems: 2 errors, 10 inconsistencies, 8 cosmetic. The second agent confirmed 15, confirmed 4 in part and refuted 1.

| # | Grade | Second agent | Finding | What was done | Status |
|---|---|---|---|---|---|
| 0 | error | confirmed | Wrong tag. The term means testing every participant at fixed times. | Added Testing at hospital admission, mapped it to P02, retagged P02-C2 and P02-P8 and distinguished the two neighbouring terms. | applied |
| 1 | error | confirmed | Wrong source. The wording is not from the 2024 surveillance guidance. | Attributed the WHO tuberculosis wording to the correct web page. | applied |
| 2 | inconsistency | confirmed | The definition change is right, but it left a gap. | Added a separate term, mapping and tag for the blood markers in C2-O3. | applied |
| 3 | inconsistency | confirmed | Arguable. The record does not say people were sampled once. | Corrected the account of P02-C1 in the log. The sampling schedule is unknown. | applied |
| 4 | inconsistency | confirmed | The checker's rule is applied unevenly. It removed organisms from C1-O1 because the result reports no organism. | Removed the organism tag on C1-O3. The organism is named as a test target only. | applied |
| 5 | inconsistency | confirmed | The C2-O5 removal is right. But the same test (tag the result, not the paper) shows a missed tag. | Added the non-inferiority tag to P02-H4. | applied |
| 6 | inconsistency | refuted | Arguable. The fact is right for P05-H4. But the change writes into two definitions that one term covers binding and functional assays. | The second review refuted this. The choice about splitting response definitions remains in the vocabulary log. | not applied |
| 7 | cosmetic | partly | Arguable. The record supports the Dalal form. | Revised the definition to distinguish the illness from a clinical decision to treat it. | applied |
| 8 | cosmetic | confirmed | Arguable. The checker removed a clause the entry does not say, then added another one. | Removed the unsupported purpose clause from the intestinal regulation definition. | applied |
| 9 | cosmetic | partly | Two small flaws in the checker's rewrites. | Rewrote the circular organism definition. Whether definitions may comment on the sources remains open. | applied in part |
| 10 | inconsistency | confirmed | The claim does not hold. A sample of 39 terms found six more source wordings whose locator or source is wrong or incomplete. | Rechecked all quoted strings with a record ID, repaired locators and changed the earlier account of the check. The follow-up also checks source snapshots. | applied |
| 11 | inconsistency | confirmed | The quoted sentence is not in record P03-H1, or in any record. | Added the registry outcome locator to the first wording for basal water loss. | applied |
| 12 | inconsistency | partly | P03-H1 is the lesional record only and does not say "separate models". | The label for the skin comparison now cites the registry analysis and identifies the two models. | applied |
| 13 | inconsistency | confirmed | "septic death" is not SCNIR wording and is not in P01-P6. | Attributed septic death to the French registry separately from sepsis death. A rule about comments on sources in definitions is pending. | applied in part |
| 14 | cosmetic | confirmed | The quoted words are not in record H1-O3. They are real: they are in the paper snapshot. | The biological replicate wording now cites the Results passage alongside H1-O3. | applied |
| 15 | cosmetic | confirmed | The locator is incomplete. C1-O4 holds the 2008 wording and the 2002 title only. | The fungal disease wording cites C1-O1, C1-O3 and C1-O4. | applied |
| 16 | inconsistency | confirmed | "with or without identification of an organism" does not follow from any record. | Removed the unsupported clause about identifying an organism and clarified the wording for the pooled analysis. | applied |
| 17 | cosmetic | partly | Near-circular: the label is restated. The second half is a fact about one source, not a meaning. | Defined infection-related events as a composite outcome. | applied |
| 18 | cosmetic | confirmed | The checker added the term Proportion of tested people positive and named it as a neighbour of Incidence proportion. | Added the proportion of tested people positive as a neighbouring concept for incidence. | applied |
| 19 | cosmetic | confirmed | Two tags are probably true but rest on words the record does not hold. | Added a source for the registry population and qualified the water-loss wording. The abstract does not specify measurement order. No number was added to the observation. | applied in part |

Status counts: applied 16; applied in part 3; not applied 1.

### 2.3 Facts in the pilot README and the critique

The reviewer found eight inconsistencies and nine editorial issues. The actions reflect the earlier rewrite. The final report retained the qualifications and condensed the structure. Since then, the dictionary has grown from 279 to 282 terms and the primary-source follow-up has clarified several old flags.

| # | Document | Grade | Second agent | Finding | What was done |
|---|---|---|---|---|---|
| 0 | README | inconsistency | partly | Overstatement, and three wordings for one fact. | README sections 3 and 7 now say the rules were written before any output had been read, and say what was already on disk |
| 1 | README | inconsistency | confirmed | Contradicts EXPECTATIONS.md, and 'No agent' is too broad. | README sections 3 and 7 now say the file stayed outside the repository until the rechecks were done, and which agents ran with it present |
| 2 | README | inconsistency | confirmed | Missing qualifier. The counts are right. But the scoreboard shows that 4 of the 11 supported links cite no HOST record, and that includes the two strongest links in the pilot. | README bottom line 3 now names the four supported links that cite no HOST record |
| 3 | README | inconsistency | partly | The 34 is right but the generalisation is one-sided. | README rule 4a and section 5 now give the counts of fields touched without the one-sided reading |
| 4 | README | inconsistency | confirmed | Two inaccuracies. Five auditors, not two, labelled every correction minor. | README section 5: five of seven auditors labelled every correction minor; what the adjudicators objected to is stated per entry |
| 5 | README | cosmetic | partly | 'With the stage named' holds only for corrections made at adjudication or recheck. | README section 4 caption: which corrected records name a stage. The scoreboard now computes the counts |
| 6 | README | cosmetic | confirmed | Missing qualifier. The number matches the scoreboard. | README rule 5 cell: the auditors' two ways of counting are stated |
| 7 | README | cosmetic | confirmed | Three small mismatches with the sources. The expected level is reworded. | README section 2, P02 cells: expected level, second family, and the comparison the cohorts make |
| 8 | README | cosmetic | confirmed | 'Machine-verified' is the status of the five entries only. | README header: the entries are machine-verified, the two bundles source-audited only |
| 9 | critique | inconsistency | partly | Overstatement. No checked number was wrong. | Critique, first bullet: "every number that was checked was right", with the open P value named |
| 10 | critique | inconsistency | confirmed | 12 is right. The 8 and 4 split is not supported. | Critique, row 5 of "What to replace": the 12 added records described as ten and two |
| 11 | critique | inconsistency | partly | The evidence does not carry the conclusion as worded. | Critique, row 2: the count of corrections is given for the limits field, which is where they fell |
| 12 | critique | cosmetic | confirmed | 145 terms carry source wording. 138 of them cite a record ID. | The correction then distinguished record IDs from WHO pages. In the final vocabulary, 142 terms cite record IDs and seven others cite the WHO terminology. |
| 13 | critique | cosmetic | confirmed | The root README does not use that word or an equivalent. | Critique, last bullet: the root README calls the brief's study optional, not superseded |
| 14 | critique | cosmetic | confirmed | Slight understatement of what the methods critic read. | Critique, last bullet: the methods critic read the text and form fields of pages 7 and 8 |
| 15 | critique | cosmetic | confirmed | Slightly too broad, and at odds with the 'What to keep' table, which keeps the plan's function codes. | Critique, second bullet and row 2: no identifiers of its own beyond the family codes |
| 16 | critique | cosmetic | confirmed | Two different files are both called README.md in one sentence. | Critique header: the root README and the pilot README are told apart |

### 2.4 Lookup test

Twelve questions, written before the index existed in its final form: eight that the atlas should answer, two it should not (6 and 10), and two that need a view the index may not have (11 and 12). All 12 answers agree with the key. The index led directly to nine, after a detour to one, and the two absent topics were correctly reported as not in the atlas. Absence could be shown only by scanning the tables, because the index then had no scope note.

| # | Question | Route the agent reported | Agrees with the key |
|---|---|---|---|
| 1 | In ulcerative colitis, is C. difficile infection more or less frequent on vedolizumab than on anti-TNF therapy, and is any host measurement linked to it? | index led directly | yes |
| 2 | Starting from the measurement side: which records measure transepidermal water loss, under what perturbation, and has that measurement been related to infections? | index led directly | yes |
| 3 | Which links are of kind L4r (an intervention that restores or removes the function itself), and what did each find? | index led directly | yes: the six L4r rows |
| 4 | What does the atlas mean by "serious infection", and do its sources define it the same way? | index led directly | yes |
| 5 | What evidence does the atlas hold on people with X-linked agammaglobulinaemia? | index led directly | yes |
| 6 | What does the atlas say about hepatitis B reactivation during anti-CD20 therapy? | not in the atlas | yes: not in the atlas |
| 7 | Does the atlas treat the effect of stopping cotrimoxazole on malaria in people with HIV as evidence about immune function? Why or why not? | index led directly | yes |
| 8 | Which entries or checks hold records about herpes zoster? | index led directly | yes |
| 9 | Which of the twelve function families have no entry yet? | index led directly | yes |
| 10 | What does the atlas say about Pneumocystis pneumonia during corticosteroid treatment? | not in the atlas | yes: not in the atlas |
| 11 | Which records come from an assay on isolated human cells or other human samples outside the body, and is any of them linked to a clinical event? | index led there after a detour | yes, after a detour through two perturbation terms |
| 12 | For which links were the data collected but the analysis never published? | index led directly | yes: the four `not reported` rows |

Problems the lookup agent met as a reader:

| # | Problem | What was done |
|---|---|---|
| 1 | Link vocabulary is not defined in the two start files. | INDEX section 9 now defines kind, finding, certainty and +D |
| 2 | The link table in INDEX section 9 has no link numbers, yet its own cells say 'as in link 1' and 'Same'. | INDEX section 9 now shows link numbers and separate columns for `not reported` and `not tested`. Key numbers are still only in the entry |
| 3 | INDEX section 3 (kind of evidence) gives counts only, with no observation ids. | INDEX section 3 now lists the records behind each count. A record still has one design type; the read-out is a separate tag (scoreboard, section 7b) |
| 4 | In entry P03, five of the eight TEWL records the index points to (P03-H7 to P03-H11) are not in the HOST table. | Entry layout: nine P03 records are tabulated only under "Contrary or complicating evidence". Proposed for version 0.3: one generated table per arm |
| 5 | Terms I looked for and could not find: systemic corticosteroid, Pneumocystis, hepatitis B virus, anti-CD20 or B-cell depletion. | The index now opens with a scope note: it covers the five entries and six checks only, and a term that is not listed has no record. There is still no list of topics not covered |
| 6 | 'Serious infection' has no headword. It is split across 'Serious or severe infection adverse event', 'Serious, severe or major infection' and 'Infection requiring hospital admission', and the rule for choosing sits inside one definition. | The follow-up added a dictionary table listing all 23 phrases with multiple mappings, including “serious infection”. |
| 7 | The index files the COSTOP malaria records (C2-O1, O2, O4, O5) as PATHOGEN observations under the immune state 'HIV infection on antiretroviral therapy', and section 3 counts them as infections in an acquired immune deficiency. | The scope note tells the reader to read a check's own verdict before using its records as evidence about a function. The filing of the check records is unchanged |
| 8 | Herpes zoster is split across seven event terms in INDEX section 7 that do not sort together, from 'Clinically important herpesviral infection' to 'Zoster-associated pain'. | A broader term now lists the records of its narrower terms, and record ids sort in natural order. The organism tag on P03-P6 is left for the owner. Long rows stand |

### 2.5 Cold read

The cold reader raised 25 passages. These responses document the earlier rewrite. The final report uses shorter sections and a separate source follow-up, so numbers and locations below refer to that rewrite.

| # | Document and place | Problem | What was done |
|---|---|---|---|
| 0 | README: Bottom line, point 2, first sentence (also the recommendation in point 5 and the rule [...] | Neither document says what a triggered rule commits the project to. | README section 3 now has a table of the consequence written for each rule and what I propose. For rule 2 I propose to follow the fallback |
| 1 | README: Bottom line, point 4, first sentence (also section 6, decision 1, and CRITIQUE.md [...] | My definition is never quoted, so I cannot test the claim against my own words. | README bottom line 4 and decision 1 quote the owner's first wording of Arm 1 and the two wider wordings |
| 2 | README: Bottom line, point 3, first sentence (repeated in CRITIQUE.md, 'What to replace', row 4) | The body supports less. The drafter and the blind reader worked to the same rule and agreed on the base level in 4 of 5 entries. | "Not reproducible" replaced by "depends on how its rule is worded", in both documents, with the 4 of 5 and 3 of 5 |
| 3 | README: Section 3, rule table, rule 2, threshold cell (and 'triggered as written' in bottom line [...] | 'The verifier' is not one of the five roles the README names. | Rule 2 row: the rule's own words are quoted, and the cell says on whose count it was triggered. A line says rule 4 has two halves |
| 4 | README: Section 3, rule table, rule 5, last cell (and bottom line point 2) | The cell does not say which count is the rule. | Rule 5 row: the rule's own words are quoted and the verdict reads "depends on the reading", with each count named |
| 5 | README: Bottom line, point 5, last sentence (and section 6) | The count does not match what the two documents ask of me. | README section 6: the decision to continue comes first; three carried-over questions and two requests are listed apart from the six decisions |
| 6 | README: Bottom line, point 2, second sentence (the test is first named in section 5, row 5, and [...] | The README never says what the test is. Its name, 'sentence that changes', first appears in section 5, and only CRITIQUE.md describes it. | README bottom line 2 states the test of integration in one sentence. The critique's row gives the result and points to decision 4 |
| 7 | README: Section 3, 'How to read', Rule 4a (against section 5, rows 7 and 10) | Two contradictions. First, the method has 'its own definition' of material in one sentence and needs one in the next, and section 5 then says 'Material' was left to each auditor. | README rule 4a note: the definition is quoted, the material count is called too low by at least five, and the two remedies are told apart |
| 8 | README: Bottom line, point 1 | The body supports a narrower claim. The mechanical check matches quotes, not numbers. | README bottom line 1 claims that every quote can be traced, says what the two exceptions are, and says "rechecker" |
| 9 | README: Section 2, first table and the legend under it (the same labels appear in bottom line [...] | '+D' is never defined in either document. 'Base level' (bottom line 3, rule 4b) is never defined. | README section 2 has a table that defines level, base level, +D, CONTEXT, the family codes and the kinds of link |
| 10 | README: Section 6, decision 2 | This is a statement, not a question, and the options are not set out. | Decision 2 is a question, names the five stopped agents and says what the review covers |
| 11 | README: Bottom line, point 5 | This recommendation appears only here. Section 5 does not list it, section 6 does not ask about it, and no basis is given (EXPECTATIONS.md ties it to rule 3). | "Choose the next entries from the HOST side" replaced by the consequence fixed for rule 3, with its two conditions |
| 12 | README: Section 7, last bullet (also CRITIQUE.md, 'What to replace', row 13) | The recommendation is to continue, and CRITIQUE.md measures the plan against a route 'from 6 entries to 100'. | README section 7 has a cost table by stage and the cost of one whole entry. No price is attached |
| 13 | critique: Bottom line, first bullet (and third bullet) | Both halves go past the evidence in the same bullet. | Critique, first and third bullets reworded as proposed; the two files are named |
| 14 | critique: 'What to replace', row 7, last cell | This is one of four weaknesses rated Critical, and it is left partly fixed with no next step. | Critique, row 7: what version 0.3 does and does not do, and that the missing block is a question for the owner |
| 15 | README: Bottom line, point 3, third and fourth sentences | I read this twice. 'That replaces it' states as done what decision 3 still asks. | README bottom line 3 reworded: "proposed in its place", the certainty of all 11 supported links, and which 16 rows |
| 16 | README: Header line (also bottom line points 1 and 4, and the checks/ row in section 1) | 'Check bundle' is used three times before section 1 names the six checks. | README header and section 1 say what the six side checks are and what each found |
| 17 | README: Section 4, first table, last two columns, and the note under the table | The percentages have no visible denominator. | README section 4 table gives the audit rates with their counts, and the note says why the denominators differ |
| 18 | README: Section 4, last paragraph | 'The recheck included' can mean that the recheck found errors or that errors were found in the recheck. | README section 4, last paragraph: where the 53 items and the 45 concerns are |
| 19 | README: Section 3, first paragraph (and section 6, decision 6) | Three things do not hold together. 'The session log' has no path, and no other file under the pilot folder mentions it. | README section 3: the session log is kept outside the repository, the file stayed out until the rechecks, and a commit made now proves no order |
| 20 | README: Section 2, second table, rows P02, P04 and P05 (and the Setting cell for P05 in the first [...] | Three cells I read twice. P02: 'the drugs' follows a sentence about vedolizumab and adalimumab, but these cohorts compare vedolizumab with anti-TNF therapy. | README section 2, second table: the P02, P04 and P05 cells rewritten with cohorts, subgroup, units and denominators |
| 21 | README: Section 5, rows 1 and 2 (also the paragraph after the bottom line, and section 3, 'Rule [...] | 'Section 4' here is section 4 of METHOD.md, the ladder. | Pointers now read "METHOD.md, section 4" and "METHOD.md, section 10"; the scoreboard, the validator and the token counts are introduced |
| 22 | critique: Title and header line (also README bottom line point 4 and README section 3, first [...] | Two different files are called README.md in these two sentences: the repository's root README, which is part of the plan, and the pilot's README. | The two README files are told apart; the author is "I" throughout; the earlier plan is named once |
| 23 | critique: 'What to replace', row 8, last cell (against README section 4, 'Vocabulary check') | The README says the check 'edited 18 of 277 terms'. | README and critique both say 277 terms before the vocabulary check and 279 after, and that both missing mapping rows were added |
| 24 | critique: 'What this evaluation did not cover', third bullet | This is the one passage in the two documents that I would call padding. | Critique, last bullet cut to two sentences |

Could the reader settle each decision from the two documents as they stood?

| Decision | Answer | What was missing |
|---|---|---|
| 1 | partly | My own first wording of Arm 1, quoted. The README says that read strictly it leaves out drug effects and vaccine responses, but CRITIQUE.md quotes the plan PDF as 'a controlled challenge, an intervention or an assay in human cells' and METHOD.md section 1 lists drug and vaccine. With the wording on the page I could answer both halves. No recommendation is given. |
| 2 | partly | Whether 'a model and setting approved for that material' exists and how it is obtained. If it does not, the only option is a person, and then I need the hours. I can agree to read the entries myself. I cannot decide how entry 6 gets written. |
| 3 | yes | Nothing I need. The page gives the case for the change, the weakness of the replacement (16 of 39 rows arguable) and the cost (entry template and every index). One row of the link table shown as an example would make it easier. |
| 4 | partly | What was fixed in advance to follow if rule 2 was triggered. EXPECTATIONS.md says the integration prose 'has not earned its place' and names a fallback: two cross-indexed one-arm catalogues with a gap map. Neither document repeats this or says whether it still stands. No recommendation is given among keep, define and drop, and no worked 'before' and 'after' sentence is shown. |
| 5 | no | What a triggered rule leads to. Section 3 gives each threshold and result but no consequence, and the row does not say whether I am to confirm the defaults or set new ones. Rules 1, 2 and 4b measure the entry level and the 'sentence that changes' test, which decisions 3 and 4 may remove, so the rules for the next round must be rewritten before thresholds can be set. |
| 6 | partly | What the commit would contain. `output/` is not described in either document (it holds the two plan PDFs), `research/` holds the earlier plan as well as the pilot, and the page does not say that the cached source copies stay out (METHOD.md section 7 says they are local and not committed). The reason given does not help: a commit made now cannot prove the order of work done earlier. |

The final rewrite did not have a second independent cold read.

## 3. The fixes, and their check

I turned the confirmed findings into one list of decided edits per entry and one for the vocabulary, with the exact text where the second agent had given it. Six agents applied them, each to its own files, against a snapshot of the pilot folder taken beforehand. Three more agents then compared every changed line or cell with the snapshot and gave one verdict per item.

| Applier | Edits applied | Items reported as not needed or skipped | Other problems it saw |
|---|---|---|---|
| P01 | 8 | 0 | 7 |
| P02 | 16 | 0 | 5 |
| P03 | 42 | 3 | 7 |
| P04 | 21 | 3 | 6 |
| P05 | 14 | 0 | 8 |
| vocab | 52 | 9 | 14 |
| All | 153 | 15 | 47 |

| Verifier | Changed lines or cells seen | Verdicts | correct | wrong | not applied | unintended change |
|---|---|---|---|---|---|---|
| entries-P01-P02-P03 | 74 | 45 | 45 | 0 | 0 | 0 |
| entries-P04-P05 | 49 | 26 | 25 | 1 | 0 | 0 |
| vocab | 188 | 40 | 38 | 2 | 0 | 0 |
| All | | 111 | 108 | 3 | 0 | 0 |

Verdicts other than correct, and what was done:

| Group | Finding | Where | Verdict | Detail | What was done |
|---|---|---|---|---|---|
| entries-P04-P05 | Not a task item: P05 link_summary item 1 against link 1 [...] | Front matter, line 9, key link_summary, first item | wrong | Not an applier error: both decided texts were applied as given, but they do not agree with each other. Item 1 still ends '(CLL-IVIG-1988)'. Link 1's Study family cell now reads 'CLL-IVIG-1988; pooled analyses COCHRANE-2026-HAEM-IG and RAANANI-2009-META'. Kind and finding match; family does not. The applier reported this. The text to replace occurs once in the file. Tried on a private copy: all four items then match [...] | Matched the P05 summary to the study family and both pooled analyses in link 1. |
| vocab | V19: second source wording added to hm.tewl-basal | row hm.tewl-basal, cell source_wording, second variant | wrong | The applier added the decided text exactly, with the short key 'Chang 2025 trial', and reported this problem itself. The fault is in the decided wording, not in how it was applied. The text fails the check against the cached source: the abstract (PMID 40246083) does mention tape strips ('Skin tape strips were collected for four-dimensional data-independent acquisition-based proteomics'), so 'no word on tape [...] | Specified that the sequence of the measurement relative to tape stripping was unknown. |
| vocab | V19: the same wording as quoted in the appended report [...] | line 156, row hm.tewl-basal of the 'Changes' table in the appended section | wrong | The row quotes the second variant as it now stands in terms.csv. It reports the cell faithfully, so it is wrong only through the wording itself. Change it together with the cell, or the report will quote a text the table no longer holds. The string occurs once in the file. The rest of the row, including the reason 'its abstract gives water loss with no qualifier', is accurate. | Made the same correction in the vocabulary report. |

All three replacements were present at recovery. The prior reviewer also adjusted the P01 clinical event label, two P02 comparisons, the P03 registration and contrast order, P04 committee names, the P05 registry wording and a P04-H7 tag. Counts of edits and verdicts differ because one verdict can cover many table cells.

The subsequent check removed a scheduled-testing tag from P02-C3 and corrected two dictionary quotations on the first pass. The subsequent direct text check is recorded in the [vocabulary log](vocabulary-check.md#follow-up-on-25-december-2026-utc). It tightened the quote and identifier checks, updated the P01 first link's time window, and separated new evidence from the original review. See the [source update](source-update.md) and [vocabulary log](vocabulary-check.md).

Mechanical checks reported by the verifiers:

- entries-P01-P02-P03: JSON parses: data/P01.observations.json ok (22 records), data/P02.observations.json ok (22), data/P03.observations.json ok (29). Same ids in the same order as the snapshot; no duplicate id.
- entries-P01-P02-P03: 'quote' fields: 0 of 73 differ from the snapshot.
- entries-P01-P02-P03: 'verification' fields: 0 of 73 differ from the snapshot (the P04-P2 exception is not in this group).
- entries-P01-P02-P03: JSON fields changed: P01 and P02 files are byte-identical to the snapshot, as expected. P03: 29 values changed, all study_family, all following the authoritative mapping; nothing else.
- entries-P01-P02-P03: Markdown tables: every row has as many cells as its header. P01 13 tables, P02 11 tables, P03 15 tables; 0 rows off. No table line holds an escaped pipe.
- entries-P01-P02-P03: Front matter: one 'key: value' per line, no key twice, no continuation line. P01 10 keys; P02 11 keys (family_secondary added as decided); P03 10 keys.
- entries-P01-P02-P03: P03 study families: 15 of 15 distinct study_family values in the JSON are first-column keys of the table under '## Study families' (16 rows; the other row is 'Other open-label reports').
- entries-P01-P02-P03: P03 record rows: 20 of 20 rows in the HOST and PATHOGEN tables have a Study family cell equal to the record's key. 10 of 10 record rows under 'Contrary or complicating evidence' show the key in the Source cell (that table has no Study family column). All 29 records have a row.
- entries-P01-P02-P03: link_summary: P01 4 items = link rows 1, 2, 3, 6; P02 4 items = rows 1, 2, 3, 4; P03 4 items = rows 1, 2, 3, 4. Each item matches its row on kind, finding and family. Items are in link-table order.
- entries-P01-P02-P03: Extra, link-table families: in all three entries every name in a Study family cell is a JSON study_family string or 'None', and every record cited in a row belongs to a family named in that row. 0 problems.
- entries-P01-P02-P03: Extra, decided texts: 52 exact-text checks, 0 failed (old text in the snapshot, gone from the file, decided text present once).
- entries-P01-P02-P03: Extra, word-level diff of all 45 changed or added entry lines: every edit belongs to a task item; no other word moved. No added trailing space, tab, carriage return or em dash; each file still ends with a newline.
- entries-P01-P02-P03: Extra, project validator on scratch copies: 0 problems for the snapshot, 0 for the snapshot plus the six group files, 0 for a copy of the whole live pilot taken at 17:46. 147 records, 147 quotes found, all records cited.
- entries-P01-P02-P03: Extra, rebuild on scratch copies with a copy of the live tools: pilot_summary.R and build_index.R run and report no problem. links.csv keeps 39 rows; 17 cells change in this group's rows (P01 links 3, 5, 8; P02 links 3, 4, 6, 7, 8; P03 links 1, 4, 5, 6, 7); no Kind, Finding or Certainty value changes. 'Links that cite no HOST record' goes from 15 to 13 of 39. No old long P03 family string is left [...]
- entries-P01-P02-P03: Pilot folder untouched by this check: the six group files have the same SHA-256 at 17:25, 17:38 and 17:50; no file in the pilot folder was modified after 17:20; nothing in the pilot or snapshot folder was edited; git was not used.
- entries-P04-P05: JSON parses: PASS. data/P04.observations.json 25 records, data/P05.observations.json 24 records, no duplicate keys.
- entries-P04-P05: 'quote' fields against the snapshot: PASS. 0 differ in P04, 0 in P05.
- entries-P04-P05: 'verification' fields against the snapshot: PASS. Only P04-P2 differs and it reads 'corrected (measurement_or_case_definition; final check)'.
- entries-P04-P05: JSON fields changed are only those the task allows: PASS. P04 has 27 changed fields (25 study_family, P04-P2 measurement_or_case_definition, P04-P2 verification); record order and key order are unchanged. data/P05.observations.json is byte-identical to the snapshot (SHA-256 7e298b45...ca07e4).
- entries-P04-P05: Replay (snapshot plus the decided texts, compared byte for byte with the current file): PASS for both entries and the P04 JSON. So there is no unintended change. Every decided string used was first found verbatim in consistency.md.
- entries-P04-P05: Markdown table rows have the header's cell count: PASS. P04 entry 10 tables, P05 entry 17 tables, separator lines intact; the new P05 term row has 3 cells.
- entries-P04-P05: Front matter has one key per line: PASS. 10 keys on 10 lines in both entries, same keys and order as the snapshot; only link_summary changed.
- entries-P04-P05: P04 study_family keys: PASS. 9 of 9 distinct JSON values are first-column keys of the table under '## Study families' (and the reverse); 25 of 25 record rows show their record's key. P05, checked as well: 20 of 20 and 24 of 24. P03 is outside this group.
- entries-P04-P05: link_summary against the link table, P04: PASS. 5 items equal rows 1, 2, 3, 4, 7 on kind, finding and family, in link-table order.
- entries-P04-P05: link_summary against the link table, P05: FAIL on family for item 1. Items 2, 3, 4 equal rows 2, 3, 5. Item 1 equals row 1 on kind and finding, but its family is '(CLL-IVIG-1988)' and the row's cell is 'CLL-IVIG-1988; pooled analyses COCHRANE-2026-HAEM-IG and RAANANI-2009-META'. Order (rows 1, 2, 3, 5) is right. Fix text is in the last verdict.
- entries-P04-P05: Extra, validate_pilot.py without --write on a private copy with the cache: PASS. 0 problems, 147 of 147 quotes exact, no untraced sentence; verdict counts 81 confirmed, 60 corrected, 4 disputed, 2 unverifiable (P04: 13, 10, 0, 2).
- entries-P04-P05: Extra, rebuild in the private copy only (validate_pilot.py --write, pilot_summary.R, build_index.R): PASS. No problems reported; links.csv has 39 rows, P04 link 8 family 'ZOE-HSCT; ZOE-50', Records, Kind, Finding and Certainty word unchanged for all 16 rows of P04 and P05.
- entries-P04-P05: Extra, raised terms against data/term_sources.csv (read only): PASS. Every P04 and P05 mapping row has an entry row with exactly that first cell, including 'Asymptomatic and symptomatic (New Zealand cohort)'.
- entries-P04-P05: Extra, file stability: PASS. The SHA-256 of the four group files was the same at the start and at the end of this check (17:25 to 17:36 local).
- vocab: Term ids in observation_tags.csv: PASS. All 147 rows use only ids that exist in terms.csv (0 unknown, no empty or repeated id inside a cell).
- vocab: Term ids in term_sources.csv: PASS. All 156 mapping rows point to ids that exist in terms.csv (0 unknown).
- vocab: Duplicate term ids: PASS. None among 282 ids, and no duplicate label.
- vocab: Definitions over 40 words: PASS. None; the longest has 39 words (ev.reactivation, not changed); the ten changed or new definitions have 10 to 36 words.
- vocab: Labels in changed keep_apart_from cells: PASS. 8 cells (5 changed, 3 in new rows) hold 23 items: 15 are exact table labels and 8 are plain free text; none is a near-miss or a case variant of a label.
- vocab: P05 raised terms: PASS. Each of the 19 P05 mapping rows has a row with exactly that first cell in the 'Dictionary terms raised' table of the P05 entry (17 raised rows), including the new one at entry line 214. Over all sources, 156 mapping rows match 127 raised rows with none missing either way.
- vocab: Build: PASS. Pilot copied without .cache to a temporary directory; `Rscript tools/build_index.R` wrote INDEX.md (470 lines) and DICTIONARY.md (323 lines), ended with status 0 and listed no problems.
- vocab: CSV format (extra): PASS. All three tables have no byte order mark, LF line ends, one final newline and every field quoted; headers are unchanged, row order is kept and no row was removed.
- vocab: Source wording form (extra): PASS. 210 variants in 149 terms; each has the form '<source>: <wording> [<locator>]'; no cell has more than three variants; the longest wording has 24 words; every record id cited exists.
- vocab: Tag table (extra): PASS. One row for each of the 147 records, no duplicate row, design_type column unchanged; every row still has an immune state, and HOST and PATHOGEN rows still have their host measurement or clinical event.
- vocab: Family keys (extra): PASS. None of the 24 long P03 and P04 family names of the mapping remains in any of the three tables.
- vocab: Report file (extra): PASS. diff -u shows 106 added lines and no removed line; lines 1 to 121 are byte-identical to the snapshot; every table row has the same number of cells as its header (9 tables, 130 rows).
- vocab: Other files (extra): PASS. Only the four files of this group were modified after 17:05 (tables at 17:11, report at 17:18); no observation record, entry or tool was touched by this applier.

## 4. Left for the owner

The [review list](review-list.md) collects the questions from adjudication and the concerns from rechecking. Start with the unresolved comparisons in the [source update](source-update.md). The [vocabulary log](vocabulary-check.md) also records decisions about tag scope.

## 5. What was not rechecked

The lookup answers and reader scores describe an earlier version. The original readers did not repeat their reviews after the fixes. Automated checks verify text, identifiers, arithmetic and file consistency. They cannot establish that a comparison is clinically appropriate. P06 did not undergo the original blind-reading procedure.
