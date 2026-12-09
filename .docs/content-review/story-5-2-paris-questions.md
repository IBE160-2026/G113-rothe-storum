# Review table: Paris questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decision T). It covers the 15 questions in `content/questions/paris.json`, in the shape set by the Story 5.1 spec (#143/#146).

## Process

1. **Drafting (2026-12-07).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each.
2. **AI fact-check, two rounds (round 1 on 2026-12-07, round 2 on 2026-12-09).** Round 1: Two subagents, A and B, checked every question without seeing each other's verdicts. A checked against the listed source; B against other sources (Britannica, the Élysée, louvre.fr, RATP, paris.fr, UNESCO and others; several official sites refused direct fetches, so B relied on search snippets there). Neither rejected a question, and all 15 marked answers were confirmed by both. Claude applied the corrections in the column "Change after check". Round 2 re-checked the 9 questions changed on 2026-12-09 (see "Round 2" below).
3. **Final check by Christian Storum (2026-12-09, done).** Christian went through every row of the current set (question, all four options, explanation and source) and approved all 15 (☑ in the last column), after the reliable-source check under "Final source check" below.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked against the 5.1 schema on `story-5-1-work-rules` (2ce0a5a) together with `copenhagen.json`: both files load. The same two 5.1 tests that require an empty questions folder fail as expected; all 742 other unit tests pass.

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | What shape is a croissant? | A crescent | https://en.wikipedia.org/wiki/Croissant | OK | OK | None | ☑ |
| q02 | The Eiffel Tower was built for which event? (sight: paris-eiffel-tower) | The 1889 World's Fair | https://en.wikipedia.org/wiki/Eiffel_Tower | R1 OK; '1900 Olympic Games' distractor hints at q15; R2 OK | R1 OK; R2 OK (fr.wikipedia) | R1: Distractor '1900 Olympic Games' → '1924 Olympic Games' (A). R2: Wrong option 'The crowning of Napoleon' → 'The 1878 World's Fair' | ☑ |
| q03 | Which river flows through Paris? | The Seine | https://en.wikipedia.org/wiki/Seine | R1 OK; R2 FIX: UNESCO not in the listed source | R1 FIX (minor): only a central stretch of the banks is UNESCO-listed; R2 OK (fr.wikipedia) | R1: Explanation: 'a stretch of its banks in the city centre' (B). R2: New wrong options (French rivers); explanation: 37 bridges instead of UNESCO (A) | ☑ |
| q04 | Which bird is a national symbol of France? | The rooster | https://en.wikipedia.org/wiki/Gallic_rooster | FIX: 'unofficial' not in source | OK | Explanation: 'a national symbol … mascot at football and rugby' (A) | ☑ |
| q05 | In which year did the Louvre open as a public museum? (sight: paris-louvre) | 1793 | https://en.wikipedia.org/wiki/Louvre | R1 OK; R2 OK | R1 OK; R2 OK (fr.wikipedia) | New wrong years (1993 was absurd); answer moved to C | ☑ |
| q06 | Which painting by Leonardo da Vinci hangs in the Louvre? | The Mona Lisa | https://en.wikipedia.org/wiki/Mona_Lisa | R1 FIX: not in the Louvre without breaks since 1797; painter attributions unsourced; R2 OK; all three other paintings elsewhere | R1 FIX: away 1800–04, 1911–13 and in wartime; R2 FIX: first display 1797 or 1798 disputed (fr.wikipedia, louvre.fr) | R1: Explanation: 'went on display in the Louvre in 1797'; painters sentence dropped (A, B). R2: New wrong options (Leonardo works not in the Louvre); explanation 'since the time of the French Revolution' (B) | ☑ |
| q07 | Which French treat is made of two small almond biscuits with a filling between them? | The macaron | https://en.wikipedia.org/wiki/Macaron | FIX (minor): 'confection'/meringue shells, not biscuits | OK | Explanation: 'meringue shells' (A) | ☑ |
| q08 | In which year did a fire badly damage Notre-Dame cathedral? | 2019 | https://en.wikipedia.org/wiki/Notre-Dame_de_Paris_fire | R1 FIX (minor): most of the roof, not all; R2 OK | R1 FIX (minor): spire and most of the roof; R2 OK (fr.wikipedia) | R1: Explanation: 'the spire and most of the roof' (A, B). R2: Wrong years now in order; answer moved to D | ☑ |
| q09 | Which Paris fortress and prison was stormed on 14 July 1789? | The Bastille | https://en.wikipedia.org/wiki/Storming_of_the_Bastille | R1 OK; R2 OK; Les Invalides raided that day, not an option | R1 OK (own knowledge, no source fetched); R2 OK (fr.wikipedia) | New wrong options (Paris places) | ☑ |
| q10 | In the film Ratatouille, which animal dreams of becoming a chef in Paris? | A rat | https://en.wikipedia.org/wiki/Ratatouille_(film) | OK | OK (own knowledge, no source fetched) | None | ☑ |
| q11 | Which famous avenue runs from the Place de la Concorde to the Arc de Triomphe? | The Champs-Élysées | https://en.wikipedia.org/wiki/Champs-%C3%89lys%C3%A9es | R1 OK; R2 OK | R1 OK; R2 OK (fr.wikipedia) | New prompt 'runs from the Place de la Concorde' (12 avenues meet at the Arc); new wrong options (Paris streets); new explanation (Elysian Fields) | ☑ |
| q12 | Escargots are a classic French dish. What are they? | Snails | https://en.wikipedia.org/wiki/Escargot | OK; 'Shrimps' → 'Shrimp' | OK; 'Shrimps' → 'Shrimp' | Option 'Shrimp' (A, B) | ☑ |
| q13 | Which cycling race traditionally ends in Paris? | The Tour de France | https://en.wikipedia.org/wiki/Tour_de_France | R1 FIX: 2024 is the only exception; R2 OK | R1 FIX: 2024 is the only exception; R2 OK (fr.wikipedia) | R1: Explanation: only exception 2024 (A, B). R2: Prompt 'ends in Paris' instead of 'finishes on the Champs-Élysées' | ☑ |
| q14 | Which French singer, born in Paris, is famous for "La Vie en rose"? | Édith Piaf | https://en.wikipedia.org/wiki/%C3%89dith_Piaf | R1 FIX: 'made it famous in the 1940s' not in source; R2 OK | R1 OK; R2 OK (fr.wikipedia) | R1: Explanation: 'wrote the words … in 1945' (A). R2: New wrong options (French singers not born in Paris) | ☑ |
| q15 | In which year did the first line of the Paris Metro open? | 1900 | https://en.wikipedia.org/wiki/Paris_M%C3%A9tro | FIX (minor): source gives 1863 only as the origin of the name | OK | Explanation: name from London's Metropolitan Railway, 1863 (A). Final check: London origin of the name removed; 'short for chemin de fer métropolitain' (CNRTL) | ☑ |


## Final source check (2026-12-09)

Before ticking, a third subagent, which did not see the earlier verdicts, fetched one source that is **not Wikipedia** for each question. 14 of 15 were confirmed as written; for q15 the explanation said as fact that the name "Métro" came from London's Metropolitan Railway, which the sources only call a possibility. Christian asked for a reliable source for the name: the French national dictionary (CNRTL, TLFi) says *métro* is short for *chemin de fer métropolitain*, and a borrowing from English only "peut-être" (perhaps), without naming London. The explanation now says only that.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://www.dictionary.com/browse/croissant | French, literally "crescent"; named for its shape |
| q02 | https://www.asce.org/about-civil-engineering/history-and-heritage/historic-landmarks/eiffel-tower | built for the 1889 Paris exhibition; world's tallest until 1930 |
| q03 | https://www.paris.fr/pages/paris-et-ses-ponts-toute-une-histoire-7466 | 37 bridges on the 13 km of the Seine in Paris (to the Channel: worldatlas.com) |
| q04 | https://www.elysee.fr/en/french-presidency/the-rooster | the rooster is the emblem of France, also at sporting events |
| q05 | https://www.history.com/this-day-in-history/august-10/louvre-museum-opens | royal palace; opened as a museum on 10 August 1793 |
| q06 | https://www.louvre.fr/en/oeuvre-notices/mona-lisa-portrait-lisa-gherardini-wife-francesco-del-giocondo | in the collections shown at the Louvre since the French Revolution |
| q07 | https://www.kingarthurbaking.com/recipes/italian-meringue-macarons-recipe | almond meringue shells sandwiched around a filling |
| q08 | https://www.paris.fr/pages/cinq-ans-apres-notre-dame-de-paris-s-apprete-a-rouvrir-ses-portes-29209 | fire on 15 April 2019, spire and roof frame destroyed; reopened 7–8 December 2024 |
| q09 | https://www.elysee.fr/en/french-presidency/bastille-day-14-july | the Bastille stormed on 14 July 1789; the national day since 1880 |
| q10 | https://www.pixar.com/ratatouille | "A rat named Remy dreams of becoming a great chef" in Paris |
| q11 | https://www.historyhit.com/locations/avenue-des-champs-elysees/ | from the Arc de Triomphe to the Place de la Concorde; 1,910 m; "Elysian fields" |
| q12 | https://www.tastefrance.com/recipes/french-classics/escargots-de-bourgogne-french-snails-parsley-butter | snails with garlic and parsley butter |
| q13 | https://www.paris.fr/en/pages/tour-de-france-2025-the-butte-montmartre-invites-itself-for-a-grand-finale-in-paris-31253 | first Champs-Élysées finish on 20 July 1975 (2026 finish there: slowtwitch.com) |
| q14 | https://www.universalis.fr/encyclopedie/edith-piaf/2-la-vie-en-rose/ | Piaf wrote "La Vie en rose" in May 1945; born in Paris (paris.fr) |
| q15 | https://www.cnrtl.fr/etymologie/m%C3%A9tro | métro: short for (chemin de fer) métropolitain; line 1 opened 19 July 1900 for the World's Fair (ebsco.com) |

**Thinner evidence, no change needed:** that the three other Leonardo paintings (q06) are not in the Louvre, the 2024 finish in Nice and the 2025 finish on the Champs-Élysées (q13), and the year 2007 for *Ratatouille* (q10) were confirmed in this check only from search results or the checker's own knowledge. Both round 2 checkers confirmed the q06 and q13 points from fetched pages (Wikipedia). "Almond biscuits" in q07 is a loose everyday term for the almond-meringue shells, but accurate enough.

## Pictures (for the 5 Paris pictures)

From checker A, with sources (not legal advice):

- **Eiffel Tower:** daytime pictures only. The tower is in the public domain, but its night lighting (1989) is a protected work.
- **Louvre:** no picture centred on the glass pyramid (I. M. Pei, completed 1989). French freedom of panorama excludes commercial use, and Commons notes that the architect may claim copyright. Use the old palace façade, or a wide view where the pyramid is minor.
- **Notre-Dame and Arc de Triomphe:** out of copyright; avoid the 2024 interior furnishings and Christo's 2021 wrapping of the Arc.

## Other findings from the checks

- **Balance** (B): 3 of 15 questions are about food. Kept, because the city's pictures include local food (Decision T).
- **q09 and q10** (B): checked from B's own knowledge, without a fetched source; A confirmed both against the listed source.

## Round 2 (2026-12-09)

Christian asked for the same improvements as in Copenhagen. Claude pointed out that several wrong options were from other countries or easy to rule out (q02, q03, q05, q06, q09, q11, q14), and proposed new ones from the same city or category; Christian approved them before they were written.

- **q13:** the prompt said the race "finishes on the Champs-Élysées", q11's answer. Since the questions are asked in the fixed order q01→q15, q13 comes after q11 and gave nothing away; "ends in Paris" is kept because it is harmless.
- **q11:** the prompt names the Place de la Concorde, because 12 avenues meet at the Arc de Triomphe.
- **Answers:** now C A B D C A C D A D B C D A B (A 4, B 3, C 4, D 4). The year options stay in order.
- **q10 (Ratatouille) unchanged.** It is about a film, not a living animal. Claude looked for a sourced replacement and found none: the beehives on the roof of the Palais Garnier are not on English or French Wikipedia, and "the poodle is France's national dog" is not supported (Wikipedia: the breed most likely comes from Germany). Christian can still replace it.
- Both checkers re-checked the 9 changed questions. Both confirmed all answers and the new wrong options, and found no giveaway. Checker B fetched a source for every question this round. The two fixes (q03 from A, q06 from B) only remove an unsupported or disputed claim and were not checked again.

## Round 1: the earlier table

The table as it stood after round 1, before the changes on 2026-12-09.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check |
|---|---|---|---|---|---|---|
| q01 | What shape is a croissant? | A crescent | https://en.wikipedia.org/wiki/Croissant | OK | OK | None |
| q02 | The Eiffel Tower was built for which event? (sight: paris-eiffel-tower) | The 1889 World's Fair | https://en.wikipedia.org/wiki/Eiffel_Tower | OK; '1900 Olympic Games' distractor hints at q15 | OK | Distractor '1900 Olympic Games' → '1924 Olympic Games' (A) |
| q03 | Which river flows through Paris? | The Seine | https://en.wikipedia.org/wiki/Seine | OK | FIX (minor): only a central stretch of the banks is UNESCO-listed | Explanation: 'a stretch of its banks in the city centre' (B) |
| q04 | Which bird is a national symbol of France? | The rooster | https://en.wikipedia.org/wiki/Gallic_rooster | FIX: 'unofficial' not in source | OK | Explanation: 'a national symbol … mascot at football and rugby' (A) |
| q05 | In which year did the Louvre open as a public museum? (sight: paris-louvre) | 1793 | https://en.wikipedia.org/wiki/Louvre | OK | OK | None |
| q06 | Which painting by Leonardo da Vinci hangs in the Louvre? | The Mona Lisa | https://en.wikipedia.org/wiki/Mona_Lisa | FIX: not in the Louvre without breaks since 1797; painter attributions unsourced | FIX: away 1800–04, 1911–13 and in wartime | Explanation: 'went on display in the Louvre in 1797'; painters sentence dropped (A, B) |
| q07 | Which French treat is made of two small almond biscuits with a filling between them? | The macaron | https://en.wikipedia.org/wiki/Macaron | FIX (minor): 'confection'/meringue shells, not biscuits | OK | Explanation: 'meringue shells' (A) |
| q08 | In which year did a fire badly damage Notre-Dame cathedral? | 2019 | https://en.wikipedia.org/wiki/Notre-Dame_de_Paris_fire | FIX (minor): most of the roof, not all | FIX (minor): spire and most of the roof | Explanation: 'the spire and most of the roof' (A, B) |
| q09 | Which Paris fortress and prison was stormed on 14 July 1789? | The Bastille | https://en.wikipedia.org/wiki/Storming_of_the_Bastille | OK | OK (own knowledge, no source fetched) | None |
| q10 | In the film Ratatouille, which animal dreams of becoming a chef in Paris? | A rat | https://en.wikipedia.org/wiki/Ratatouille_(film) | OK | OK (own knowledge, no source fetched) | None |
| q11 | Which famous avenue leads up to the Arc de Triomphe? | The Champs-Élysées | https://en.wikipedia.org/wiki/Champs-%C3%89lys%C3%A9es | OK | OK | None |
| q12 | Escargots are a classic French dish. What are they? | Snails | https://en.wikipedia.org/wiki/Escargot | OK; 'Shrimps' → 'Shrimp' | OK; 'Shrimps' → 'Shrimp' | Option 'Shrimp' (A, B) |
| q13 | Which cycling race traditionally finishes on the Champs-Élysées? | The Tour de France | https://en.wikipedia.org/wiki/Tour_de_France | FIX: 2024 is the only exception | FIX: 2024 is the only exception | Explanation: only exception 2024 (A, B) |
| q14 | Which French singer, born in Paris, is famous for "La Vie en rose"? | Édith Piaf | https://en.wikipedia.org/wiki/%C3%89dith_Piaf | FIX: 'made it famous in the 1940s' not in source | OK | Explanation: 'wrote the words … in 1945' (A) |
| q15 | In which year did the first line of the Paris Metro open? | 1900 | https://en.wikipedia.org/wiki/Paris_M%C3%A9tro | FIX (minor): source gives 1863 only as the origin of the name | OK | Explanation: name from London's Metropolitan Railway, 1863 (A) |
