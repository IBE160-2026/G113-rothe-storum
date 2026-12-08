# Review table: London questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/london.json`, in the shape set by the Story 5.1 spec (#143/#146), and follows the Story 5.2 spec (`spec-5-2-trivia-content-batch-1.md`). Issue #156.

## Process

1. **Drafting (2026-12-08).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum replaced three before the check: pie and mash with "liquor" (q05, a confusing name), Cockney rhyming slang (q10) and the Notting Hill Carnival (q14). He chose jellied eels, the Knowledge and Sherlock Holmes from options that Claude brainstormed. Claude also changed q12's wrong options to other tennis tournaments, because the Queen's Club Championships, another old London tournament, could have been argued as an answer.
2. **AI fact-check (2026-12-08), three rounds.** Two subagents, A and B, checked every question without seeing each other's verdicts. A checked against the listed source, B against other sources. Round 1 covered all 15 questions; rounds 2 and 3 re-checked only the questions changed after each round. Christian approved each set of corrections before Claude applied them.
3. **Final check by Christian Storum (pending).** Christian checks every row below and ticks the last column before merge. Nothing in this file records that approval yet.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Not yet run against the real schema. The 5.1 schema is on `story-5-1-work-rules` (#146), not on this branch. Claude ran a local script that mirrors the 5.1 rules: 15 questions with ids `london-q01`…`q15` in order, 4 distinct options, `correct` in 0–3, `source` a URL, `topic` a kebab id, exactly 2 questions with different `sightId`s. It passed. The answers of the two sight questions appear in their sight facts in `content/sights.json`: "the Crown Jewels" (`london-tower-of-london`) and "the Rosetta Stone" (`london-british-museum`). The real schema test runs when this branch is brought up to date with #146.

## Review table

- Questions: `content/questions/london.json` (15 questions, drafted by Claude Code, Opus 5.5, 2026-12-08).
- Checker A: an independent subagent that checked each question against its listed source.
- Checker B: an independent subagent that checked each question against other sources (Historic Royal Palaces, the British Museum, the Royal Parks, Transport for London, UK Parliament, the All England Club, Shakespeare's Globe, the London Museum, the National Trust, Britannica, Time Out, History Today).
- The checkers did not see each other's verdicts. Neither rejected a question, and all 15 marked answers were confirmed by both.
- Christian Storum checks every row (column "Christian") before merge. Thomas Rothe reviews the PR independently.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | Which market near London Bridge is one of London's oldest food markets? | Borough Market | https://en.wikipedia.org/wiki/Borough_Market | OK | OK (London Museum, boroughmarket.org.uk: first recorded in 1276) | None | ☐ |
| q02 | Which treasures are kept at the Tower of London? (sight: london-tower-of-london) | The Crown Jewels | https://en.wikipedia.org/wiki/Tower_of_London | Round 1: FIX, "of the United Kingdom" and "used at coronations" not in the source. Round 2: OK | Rounds 1–2: OK (Historic Royal Palaces) | Explanation: "home to the Crown Jewels, including the regalia used at coronations" (A) | ☐ |
| q03 | What is Big Ben, in the clock tower at the Palace of Westminster? | The great bell | https://en.wikipedia.org/wiki/Big_Ben | Round 1: FIX, the name is not used for the clock in the source; the building is the Palace of Westminster. Round 2: FIX (minor), "home of the UK Parliament" not in the source. Round 3: OK | Rounds 1–3: OK (UK Parliament, Britannica) | Round 1: prompt "Houses of Parliament" → "Palace of Westminster, home of the UK Parliament"; explanation: bell, also used for the tower, now the Elizabeth Tower (A). Round 2: ", home of the UK Parliament" removed (A) | ☐ |
| q04 | In which year did the Great Fire of London start? | 1666 | https://en.wikipedia.org/wiki/Great_Fire_of_London | OK | OK (Britannica, London Museum) | None | ☐ |
| q05 | Which fish, served jellied, is a traditional East End London food? | Eels | https://en.wikipedia.org/wiki/Jellied_eels | OK | OK (London Museum, Britannica) | New question (Christian's choice, replaces pie and mash "liquor") | ☐ |
| q06 | Which famous stone, the key to reading Egyptian hieroglyphs, is in the British Museum? (sight: london-british-museum) | The Rosetta Stone | https://en.wikipedia.org/wiki/Rosetta_Stone | OK | OK (British Museum) | None | ☐ |
| q07 | What made the London Underground special when it opened in 1863? | It was the world's first underground railway | https://en.wikipedia.org/wiki/London_Underground | OK | OK (Transport for London, Britannica) | None | ☐ |
| q08 | Which animals roam free in Richmond Park, London's largest Royal Park? | Deer | https://en.wikipedia.org/wiki/Richmond_Park | OK | OK (Royal Parks: about 630 red and fallow deer) | None | ☐ |
| q09 | Which birds are kept at the Tower of London, because legend says the kingdom will fall if they leave? | Ravens | https://en.wikipedia.org/wiki/Ravens_of_the_Tower_of_London | OK | OK (Historic Royal Palaces); the legend is likely Victorian (see below) | None | ☐ |
| q10 | What is the famous test that London's black-cab drivers must pass, learning thousands of streets by heart? | The Knowledge | https://en.wikipedia.org/wiki/Taxis_of_London | Round 1: OK, but the source URL (The_Knowledge) redirects. Round 2: OK | Rounds 1–2: OK (Transport for London) | New question (Christian's choice, replaces Cockney rhyming slang). Round 1: source changed to the redirect's target page | ☐ |
| q11 | Which river flows through London? | The Thames | https://en.wikipedia.org/wiki/River_Thames | OK | OK (Britannica) | None | ☐ |
| q12 | Which tennis tournament, first played in 1877, is the oldest in the world? | Wimbledon | https://en.wikipedia.org/wiki/The_Championships,_Wimbledon | OK | OK (All England Club, Britannica) | Wrong options changed while drafting to the US Open, Roland-Garros and the Australian Open | ☐ |
| q13 | In a traditional English cream tea, what is served with clotted cream and jam? | Scones | https://en.wikipedia.org/wiki/Cream_tea | Round 1: FIX, "people in Britain" overgeneralises; the source ties cream teas to England. Round 2: OK | Round 1: OK, notes the same mild generalisation. Round 2: OK (Britannica, National Trust) | Prompt: "In a traditional English cream tea, …" (A) | ☐ |
| q14 | Which famous fictional detective lived at 221B Baker Street? | Sherlock Holmes | https://en.wikipedia.org/wiki/221B_Baker_Street | Round 1: FIX, the museum carries the 221B address but is elsewhere on the block. Round 2: OK | Round 1: FIX (minor), same point. Round 2: OK (Sherlock Holmes Museum, Time Out) | New question (Christian's choice, replaces the Notting Hill Carnival). Round 1: "the Sherlock Holmes Museum on Baker Street carries the 221B address" (A, B) | ☐ |
| q15 | Which playwright wrote many of his plays for the Globe, a theatre now rebuilt on the bank of the Thames? | William Shakespeare | https://en.wikipedia.org/wiki/Shakespeare%27s_Globe | Round 1: FIX, "first performed" not in the source. Round 2: FIX (minor), the source says built for his plays, not "his" theatre. Round 3: OK | Round 1: OK. Round 2: FIX, the Globe dates from 1599, so only many of his plays. Round 3: OK (Shakespeare's Globe, Britannica) | Round 1: explanation "for which Shakespeare wrote his plays". Round 2: prompt rewritten; Ben Jonson replaced by George Bernard Shaw (some of Jonson's plays were staged at the Globe); explanation "many of his plays" (A, B) | ☐ |

## Round 1 (2026-12-08)

Both checkers checked all 15 questions. A gave 5 FIX (q02, q03, q13, q14, q15), all about explanations or prompts the listed source did not support, and noted the redirect for q10. B gave 1 FIX (q14, minor). Both noted q13's "people in Britain" as a generalisation.

## Round 2 (2026-12-08)

Both checkers re-checked q02, q03, q10, q13, q14 and q15. All answers were confirmed. A gave a minor FIX on q03 and q15; B a FIX on q15 (the Globe was built in 1599, after Shakespeare's earliest plays).

## Round 3 (2026-12-08)

Both checkers re-checked q03 and q15: both OK. B confirmed that Marlowe (died 1593), Wilde and Shaw did not write for the Globe, so none of them is a second defensible answer.

## Stereotype check

Both checkers looked for stereotyped content about Britain or any community in every round and found none, after q13 was narrowed from "people in Britain" to "a traditional English cream tea". The set leaves out rain, "bad British food", tea-obsession jokes and the Royal Family as a theme of its own. Christian replaced the Notting Hill Carnival question (q14) before the check; it was not flagged by any checker, because it never reached them.

## Other findings from the checks

- **Tower of London sight fact** (`content/sights.json`): "Crown Jewels of the United Kingdom". The Wikipedia source for q02 says "of England" (A). The sight fact is core content reviewed in Story 2.2 and is left as is; q02's explanation no longer names the kingdom.
- **q09 raven legend**: the Tower's historian considers the legend likely Victorian (B). The question presents it as a legend, so it stands.
- **q01 dates**: the market itself claims 1014; the first record is from 1276 (B). The question says only "one of London's oldest food markets".
- **q15 opening date**: sources differ between 22 May and 12 June 1997 (B). The explanation says only "1997".
- **Picture limits** (for the 5 pictures, D3; Claude's notes, not yet checked by A or B): no picture of a living person or of the Crown Jewels' display. The Rosetta Stone is an ancient object in the public domain, but photos of it may carry their own licence: draw it after a freely licensed photo.
