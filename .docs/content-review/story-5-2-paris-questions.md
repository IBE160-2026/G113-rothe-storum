# Review table: Paris questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decision T). It covers the 15 questions in `content/questions/paris.json`, in the shape set by the Story 5.1 spec (#143/#146).

## Process

1. **Drafting (2026-12-07).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each.
2. **AI fact-check (2026-12-07).** Two subagents, A and B, checked every question without seeing each other's verdicts. A checked against the listed source; B against other sources (Britannica, the Élysée, louvre.fr, RATP, paris.fr, UNESCO and others; several official sites refused direct fetches, so B relied on search snippets there). Neither rejected a question, and all 15 marked answers were confirmed by both. Claude applied the corrections in the column "Change after check".
3. **Final check by Christian Storum (pending).** Christian checks every row below and ticks the last column before merge. Nothing in this file records that approval yet.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked against the 5.1 schema on `story-5-1-work-rules` (2ce0a5a) together with `copenhagen.json`: both files load. The same two 5.1 tests that require an empty questions folder fail as expected; all 742 other unit tests pass.

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | What shape is a croissant? | A crescent | https://en.wikipedia.org/wiki/Croissant | OK | OK | None | ☐ |
| q02 | The Eiffel Tower was built for which event? (sight: paris-eiffel-tower) | The 1889 World's Fair | https://en.wikipedia.org/wiki/Eiffel_Tower | OK; '1900 Olympic Games' distractor hints at q15 | OK | Distractor '1900 Olympic Games' → '1924 Olympic Games' (A) | ☐ |
| q03 | Which river flows through Paris? | The Seine | https://en.wikipedia.org/wiki/Seine | OK | FIX (minor): only a central stretch of the banks is UNESCO-listed | Explanation: 'a stretch of its banks in the city centre' (B) | ☐ |
| q04 | Which bird is a national symbol of France? | The rooster | https://en.wikipedia.org/wiki/Gallic_rooster | FIX: 'unofficial' not in source | OK | Explanation: 'a national symbol … mascot at football and rugby' (A) | ☐ |
| q05 | In which year did the Louvre open as a public museum? (sight: paris-louvre) | 1793 | https://en.wikipedia.org/wiki/Louvre | OK | OK | None | ☐ |
| q06 | Which painting by Leonardo da Vinci hangs in the Louvre? | The Mona Lisa | https://en.wikipedia.org/wiki/Mona_Lisa | FIX: not in the Louvre without breaks since 1797; painter attributions unsourced | FIX: away 1800–04, 1911–13 and in wartime | Explanation: 'went on display in the Louvre in 1797'; painters sentence dropped (A, B) | ☐ |
| q07 | Which French treat is made of two small almond biscuits with a filling between them? | The macaron | https://en.wikipedia.org/wiki/Macaron | FIX (minor): 'confection'/meringue shells, not biscuits | OK | Explanation: 'meringue shells' (A) | ☐ |
| q08 | In which year did a fire badly damage Notre-Dame cathedral? | 2019 | https://en.wikipedia.org/wiki/Notre-Dame_de_Paris_fire | FIX (minor): most of the roof, not all | FIX (minor): spire and most of the roof | Explanation: 'the spire and most of the roof' (A, B) | ☐ |
| q09 | Which Paris fortress and prison was stormed on 14 July 1789? | The Bastille | https://en.wikipedia.org/wiki/Storming_of_the_Bastille | OK | OK (own knowledge, no source fetched) | None | ☐ |
| q10 | In the film Ratatouille, which animal dreams of becoming a chef in Paris? | A rat | https://en.wikipedia.org/wiki/Ratatouille_(film) | OK | OK (own knowledge, no source fetched) | None | ☐ |
| q11 | Which famous avenue leads up to the Arc de Triomphe? | The Champs-Élysées | https://en.wikipedia.org/wiki/Champs-%C3%89lys%C3%A9es | OK | OK | None | ☐ |
| q12 | Escargots are a classic French dish. What are they? | Snails | https://en.wikipedia.org/wiki/Escargot | OK; 'Shrimps' → 'Shrimp' | OK; 'Shrimps' → 'Shrimp' | Option 'Shrimp' (A, B) | ☐ |
| q13 | Which cycling race traditionally finishes on the Champs-Élysées? | The Tour de France | https://en.wikipedia.org/wiki/Tour_de_France | FIX: 2024 is the only exception | FIX: 2024 is the only exception | Explanation: only exception 2024 (A, B) | ☐ |
| q14 | Which French singer, born in Paris, is famous for "La Vie en rose"? | Édith Piaf | https://en.wikipedia.org/wiki/%C3%89dith_Piaf | FIX: 'made it famous in the 1940s' not in source | OK | Explanation: 'wrote the words … in 1945' (A) | ☐ |
| q15 | In which year did the first line of the Paris Metro open? | 1900 | https://en.wikipedia.org/wiki/Paris_M%C3%A9tro | FIX (minor): source gives 1863 only as the origin of the name | OK | Explanation: name from London's Metropolitan Railway, 1863 (A) | ☐ |

## Pictures (for the 5 Paris pictures)

From checker A, with sources (not legal advice):

- **Eiffel Tower:** daytime pictures only. The tower is in the public domain, but its night lighting (1989) is a protected work.
- **Louvre:** no picture centred on the glass pyramid (I. M. Pei, completed 1989). French freedom of panorama excludes commercial use, and Commons notes that the architect may claim copyright. Use the old palace façade, or a wide view where the pyramid is minor.
- **Notre-Dame and Arc de Triomphe:** out of copyright; avoid the 2024 interior furnishings and Christo's 2021 wrapping of the Arc.

## Other findings from the checks

- **Balance** (B): 3 of 15 questions are about food. Kept, because the city's pictures include local food (Decision T).
- **q09 and q10** (B): checked from B's own knowledge, without a fetched source; A confirmed both against the listed source.
