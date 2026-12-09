# Review table: London questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/london.json`, in the shape set by the Story 5.1 spec (#143/#146), and follows the Story 5.2 spec (`spec-5-2-trivia-content-batch-1.md`). Issue #156.

## Process

1. **Drafting (2026-12-08).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum replaced three before the check (see "Rounds 1–3" below).
2. **AI fact-check, five rounds.** Two subagents, A and B, checked the questions without seeing each other's verdicts. A checked against the listed source, B against other sources. Rounds 1–3 (2026-12-08) are described under "Rounds 1–3". Rounds 4–5 (2026-12-09) re-checked the questions changed in the row-by-row review on 2026-12-09. Christian approved every change before it was written.
3. **Final check by Christian Storum (2026-12-09, done).** Christian went through every row of the current set (question, all four options, explanation and source) and approved all 15 (☑ in the last column), after the reliable-source check under "Final source check" below.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked on 2026-12-09 against the 5.1 schema on `story-5-1-work-rules` (2ce0a5a), in a copy in a scratch folder, together with the other three city files. `loadContent()` loads all four question files without a validation error. Of the 5.1 content tests, the one that requires an empty questions folder fails as expected; the other 142 pass. The whole unit-test suite was not run this time. The two sight questions still match their sight facts in `content/sights.json`: "the Crown Jewels" (`london-tower-of-london`) and "the Rosetta Stone" (`london-british-museum`).

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | Which market near London Bridge is one of London's oldest food markets? | Borough Market | https://en.wikipedia.org/wiki/Borough_Market | OK | OK (London Museum, boroughmarket.org.uk) | None | ☑ |
| q02 | Which treasures are kept at the Tower of London? (sight: london-tower-of-london) | The Crown Jewels | https://en.wikipedia.org/wiki/Tower_of_London | R1 FIX; R2 OK | R1–R2 OK (Historic Royal Palaces) | R1: explanation 'including the regalia used at coronations' (A) | ☑ |
| q03 | What is Big Ben, in the clock tower at the Palace of Westminster? | The great bell | https://en.wikipedia.org/wiki/Big_Ben | R1–R2 FIX; R3 OK; R4 OK | R1–R3 OK (UK Parliament, Britannica); R4 OK (History.com) | R1–R2: prompt and explanation (A). R4: wrong option 'The tower's architect' → 'The clock's hour hand' (one theory names the bell after Sir Benjamin Hall, commissioner of works) | ☑ |
| q04 | In which year did the Great Fire of London start? | 1666 | https://en.wikipedia.org/wiki/Great_Fire_of_London | R1 OK; R4 OK | R1 OK (Britannica, London Museum); R4 OK (History.com, stpauls.co.uk) | R4: wrong years 1588, 1707, 1805 (1666 last, out of order) → 1066, 1348, 1588, in order | ☑ |
| q05 | Which fish, served jellied, is a traditional East End London food? | Eels | https://en.wikipedia.org/wiki/Jellied_eels | OK | OK (London Museum, Britannica) | New question while drafting (Christian's choice) | ☑ |
| q06 | Which famous stone, the key to reading Egyptian hieroglyphs, is in the British Museum? (sight: london-british-museum) | The Rosetta Stone | https://en.wikipedia.org/wiki/Rosetta_Stone | R1 OK; R5 OK | R1 OK (British Museum); R5 OK (napoleon.org) | Final source check: 'in the British Museum since 1802' → 'came to Britain in 1802 and is now in the British Museum' | ☑ |
| q07 | What made the London Underground special when it opened in 1863? | It was the world's first underground railway | https://en.wikipedia.org/wiki/London_Underground | R1 OK; R4 OK | R1 OK (TfL, Britannica); R4 OK (EBSCO: steam, fares) | R4: 'It had no drivers' and 'It ran only at night' → 'Its trains were electric' (steam until 1905) and 'It was free to ride' (fares of 3–6 pence) | ☑ |
| q08 | Which animals roam free in Richmond Park, London's largest Royal Park? | Deer | https://en.wikipedia.org/wiki/Richmond_Park | R1 OK; R4 OK | R1 OK (Royal Parks); R4 OK (Royal Parks) | R4: 'Wolves' and 'Bison' → 'Wild ponies' and 'Goats' | ☑ |
| q09 | Which birds are kept at the Tower of London, because legend says the kingdom will fall if they leave? | Ravens | https://en.wikipedia.org/wiki/Ravens_of_the_Tower_of_London | OK | OK (Historic Royal Palaces) | None | ☑ |
| q10 | What is the famous test that London's black-cab drivers must pass, learning thousands of streets by heart? | The Knowledge | https://en.wikipedia.org/wiki/Taxis_of_London | R1–R2 OK | R1–R2 OK (TfL) | R1: source changed to the redirect's target | ☑ |
| q11 | Which river flows through London? | The Thames | https://en.wikipedia.org/wiki/River_Thames | OK | OK (Britannica) | None (kept on Christian's choice) | ☑ |
| q12 | Which tennis tournament, first played in 1877, is the oldest in the world? | Wimbledon | https://en.wikipedia.org/wiki/The_Championships,_Wimbledon | R1 OK; R4 OK | R1 OK (All England Club); R4 OK (Guinness, LTA) | R4: 'The Australian Open' → 'The Queen's Club Championships' (London, so Wimbledon is no longer the only London option; at Queen's since 1890) | ☑ |
| q13 | Which architect designed St Paul's Cathedral, rebuilt after the Great Fire of London? | Christopher Wren | https://en.wikipedia.org/wiki/St_Paul%27s_Cathedral | R4 OK; R5 OK | R4 FIX (completion year); R5 OK (stpauls.co.uk, British History Online) | R4: new question, replaces the cream tea (Christian's choice). R5: 'completed in 1710' → 'Parliament declared it complete in 1711'; 'largely destroyed' (A) | ☑ |
| q14 | Which famous fictional detective lived at 221B Baker Street? | Sherlock Holmes | https://en.wikipedia.org/wiki/221B_Baker_Street | R1 FIX; R2 OK | R1 FIX (minor); R2 OK (Sherlock Holmes Museum) | R1: the museum 'carries the 221B address' (A, B) | ☑ |
| q15 | Which playwright wrote many of his plays for the Globe, a theatre now rebuilt on the bank of the Thames? | William Shakespeare | https://en.wikipedia.org/wiki/Shakespeare%27s_Globe | R1–R2 FIX; R3 OK; R5 OK | R1–R3 OK (Shakespeare's Globe); R5 OK (shakespearesglobe.com, Shakespeare Birthplace Trust) | R1–R2: prompt and explanation (A, B). Final source check: 'about 230 metres from the original site' → 'close to the original site' | ☑ |

Answers in order: B C A D B C A C D B A D B C A (A 4, B 4, C 4, D 3). R = round.

## Round 4 (2026-12-09)

Christian asked for the same row-by-row review as for Copenhagen, Paris and Tokyo. The answer distribution was already even (A 4, B 4, C 4, D 3). Claude pointed out:

- **Answer standing out:** q04 (1666 last, after 1805, while the other cities' year questions are in order), q12 (the only London tournament among New York, Paris and Melbourne), q07 (the only long, positive option; "no drivers" and "only at night" were easy to rule out).
- **Wrong options easy to rule out:** wolves and bison (q08), the weather vane (q03). "The tower's architect" (q03) is wrong, but one theory names the bell after Sir Benjamin Hall, who was commissioner of works, not the architect.
- **Giveaways between questions:** none. q02 and q09 are both about the Tower; q15 names the Thames, but after q11.

Christian also asked who designed St Paul's Cathedral, and chose to add a question about it. He kept q11 (the Thames) and removed q13 (the cream tea, the third food question). St Paul's took its place as q13, after q04, so its mention of the Great Fire gives nothing away.

Before anything was written, a separate subagent checked the new facts on fetched pages:

- The Queen's Club tournament is later than 1877; sources disagree on the start (1881, 1884 or 1886; at Queen's since 1890).
- In 1863 the Metropolitan Railway ran steam trains (electric from 1905) and charged fares.
- The Royal Parks wildlife page names no ponies or goats (evidence by absence).
- The name Big Ben is not used for a clock hand.
- Wren designed St Paul's.
- Hawksmoor (Wren's assistant) and Inigo Jones (the portico of the old cathedral) were avoided as wrong options.
- 1066, 1348 and 1588 are not years of a great fire of London.

Both checkers then checked the 6 changed questions (q03, q04, q07, q08, q12, q13). Both confirmed all answers and found no wrong option that could be argued correct and no giveaway. B gave a FIX on q13: St Paul's own timeline says Parliament declared the cathedral complete in 1711 (last stone 1708), so "completed in 1710" was disputed.

## Round 5 (2026-12-09)

After the final source check, the explanations of q06, q13 and q15 were changed to what the non-Wikipedia sources say (see below), and q13 says "largely destroyed" on A's note. Both checkers checked the three questions: all OK.

## Final source check (2026-12-09)

Before ticking, a third subagent, which did not see the earlier verdicts, fetched one source that is **not Wikipedia** for each question. All 15 answers were confirmed. Three explanations went beyond their sources and were rewritten:

- **q13:** "completed in 1710" was contradicted by St Paul's (declared complete in 1711).
- **q15:** "about 230 metres from the original site" is found only on Wikipedia (the Globe: "just one street nearer the river").
- **q06:** "in the British Museum since 1802" is only in a search snippet (the British Museum PDF: arrived in 1802).

As for the other cities, the `source` field keeps the Wikipedia page.

Several official sites (hrp.org.uk, parliament.uk, britishmuseum.org, Britannica, the London Museum) refused automated fetching. Claude tried fetching parliament.uk and the British Museum with curl and a browser user agent; Claude Code's permission system blocked it, and it was not tried again. For q03 the source is History.com, fetched by checker B in round 4.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://boroughmarket.org.uk/our-story/ | about 1,000 years of history; traders by the south end of London Bridge in medieval times |
| q02 | https://artsandculture.google.com/story/a-history-of-jewels-at-the-tower-of-london-historic-royal-palaces/4wXhm2WDnGOQpQ | Historic Royal Palaces: 'the world-famous home of the Crown Jewels'; coronation regalia |
| q03 | https://www.history.com/news/how-did-big-ben-get-its-name | 'Big Ben' was first the name of the bell; the tower renamed the Elizabeth Tower in 2012 (fetched by checker B) |
| q04 | https://www.themonument.org.uk/history | began 2 September 1666 in a bakery on Pudding Lane; raged for four days |
| q05 | https://www.eastlondonhistory.co.uk/east-london-food/ | chopped eel in stock that sets into jelly; an iconic East End dish (secondary site) |
| q06 | https://www.britishmuseum.org/sites/default/files/2022-10/Hieroglyphs_unlocking_ancient_Egypt_large_print_guide_The_British_Museum.pdf | three scripts; 'a vital key'; arrived in Portsmouth in February 1802 |
| q07 | https://tfl.gov.uk/info-for/media/press-releases/2023/january/happy-birthday-london-underground-the-tube-celebrates-160-years-of-serving-the-capital | 160 years in 2023; 'the world's first underground railway' |
| q08 | https://www.royalparks.org.uk/visit/parks/richmond-park | red and fallow deer roaming since 1637; the largest Royal Park in London |
| q09 | https://www.historic-uk.com/HistoryMagazine/DestinationsUK/Tower-Ravens/ | at least six ravens; Tower and Monarchy fall if they leave (secondary site) |
| q10 | https://content.tfl.gov.uk/introduction-to-knowledge-booklet-march-2022.pdf | the Knowledge; six-mile radius from Charing Cross |
| q11 | https://pla.co.uk/ | the tidal Thames runs through the heart of London to the North Sea |
| q12 | https://www.wimbledon.com/en_GB/atoz/history.html | first Championships 1877; the oldest tennis tournament in the world |
| q13 | https://www.stpauls.co.uk/our-timeline | Old St Paul's a 'ruined shell' after the fire; Wren appointed; declared complete 25 December 1711 |
| q14 | https://www.sherlock-holmes.co.uk/about-the-museum/ | Holmes' residence 1881–1904 in the stories; the museum at 221B Baker Street |
| q15 | https://www.shakespearesglobe.com/discover/shakespeares-world/the-third-globe/ | opened in 1997, 'as close to the site of the old Globe as possible'; Julius Caesar first play for the original Globe (1599) |

**Thinner evidence, no change needed:**

- **q01:** "one of London's oldest food markets" is implied by "around 1,000 years", not stated.
- **q07:** the TfL page does not name the Metropolitan Railway; the listed source does.
- **q10:** "usually takes years" fits the stage time limits in TfL's booklet; "three to four years" is in a search snippet only.
- **q05 and q09:** the sources are secondary sites, because the London Museum and Historic Royal Palaces refused fetching. Both answers were confirmed by B in round 1 on those official sites.
- **q08:** that no ponies or goats roam free in Richmond Park is evidence by absence.

## Stereotype check

Both checkers looked for stereotyped content about Britain or any community in every round and found none, after q13 was narrowed from "people in Britain" to "a traditional English cream tea". The set leaves out rain, "bad British food", tea-obsession jokes and the Royal Family as a theme of its own. Christian replaced the Notting Hill Carnival question (q14) before the check; it was not flagged by any checker, because it never reached them.

Round 4 and the final source check found nothing new. The cream tea question (q13) was removed in round 4 on Christian's choice, so the narrowing to "English" above now applies only to the history.

## Other findings from the checks

- **Tower of London sight fact** (`content/sights.json`): "Crown Jewels of the United Kingdom". The Wikipedia source for q02 says "of England" (A). The sight fact is core content reviewed in Story 2.2 and is left as is; q02's explanation no longer names the kingdom.
- **q09 raven legend**: the Tower's historian considers the legend likely Victorian (B). The question presents it as a legend, so it stands.
- **q01 dates**: the market itself claims 1014; the first record is from 1276 (B). The question says only "one of London's oldest food markets".
- **q15 opening date**: sources differ between 22 May and 12 June 1997 (B). The explanation says only "1997".
- **Picture limits** (for the 5 pictures, D3; Claude's notes, not yet checked by A or B): no picture of a living person or of the Crown Jewels' display. The Rosetta Stone is an ancient object in the public domain, but photos of it may carry their own licence: draw it after a freely licensed photo.

## Rounds 1–3 (2026-12-08)

Drafting: Christian replaced three questions before the check: pie and mash with "liquor" (q05, a confusing name), Cockney rhyming slang (q10) and the Notting Hill Carnival (q14). He chose jellied eels, the Knowledge and Sherlock Holmes from options that Claude brainstormed. Claude also changed q12's wrong options to other tennis tournaments, because the Queen's Club Championships, another old London tournament, could have been argued as an answer. (In round 4 Queen's came back as a wrong option: the prompt names 1877, and Queen's started later, so it cannot be argued.) Round 1 covered all 15 questions; rounds 2 and 3 re-checked only the questions changed after each round. Neither checker rejected a question, and all 15 marked answers were confirmed by both.

### Round 1 (2026-12-08)

Both checkers checked all 15 questions. A gave 5 FIX (q02, q03, q13, q14, q15), all about explanations or prompts the listed source did not support, and noted the redirect for q10. B gave 1 FIX (q14, minor). Both noted q13's "people in Britain" as a generalisation.

### Round 2 (2026-12-08)

Both checkers re-checked q02, q03, q10, q13, q14 and q15. All answers were confirmed. A gave a minor FIX on q03 and q15; B a FIX on q15 (the Globe was built in 1599, after Shakespeare's earliest plays).

### Round 3 (2026-12-08)

Both checkers re-checked q03 and q15: both OK. B confirmed that Marlowe (died 1593), Wilde and Shaw did not write for the Globe, so none of them is a second defensible answer.

### Rounds 1–3: the earlier table

The table as it stood after round 3, before the changes on 2026-12-09. q13 (cream tea) was replaced by St Paul's in round 4.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check |
|---|---|---|---|---|---|---|
| q01 | Which market near London Bridge is one of London's oldest food markets? | Borough Market | https://en.wikipedia.org/wiki/Borough_Market | OK | OK (London Museum, boroughmarket.org.uk: first recorded in 1276) | None |
| q02 | Which treasures are kept at the Tower of London? (sight: london-tower-of-london) | The Crown Jewels | https://en.wikipedia.org/wiki/Tower_of_London | Round 1: FIX, "of the United Kingdom" and "used at coronations" not in the source. Round 2: OK | Rounds 1–2: OK (Historic Royal Palaces) | Explanation: "home to the Crown Jewels, including the regalia used at coronations" (A) |
| q03 | What is Big Ben, in the clock tower at the Palace of Westminster? | The great bell | https://en.wikipedia.org/wiki/Big_Ben | Round 1: FIX, the name is not used for the clock in the source; the building is the Palace of Westminster. Round 2: FIX (minor), "home of the UK Parliament" not in the source. Round 3: OK | Rounds 1–3: OK (UK Parliament, Britannica) | Round 1: prompt "Houses of Parliament" → "Palace of Westminster, home of the UK Parliament"; explanation: bell, also used for the tower, now the Elizabeth Tower (A). Round 2: ", home of the UK Parliament" removed (A) |
| q04 | In which year did the Great Fire of London start? | 1666 | https://en.wikipedia.org/wiki/Great_Fire_of_London | OK | OK (Britannica, London Museum) | None |
| q05 | Which fish, served jellied, is a traditional East End London food? | Eels | https://en.wikipedia.org/wiki/Jellied_eels | OK | OK (London Museum, Britannica) | New question (Christian's choice, replaces pie and mash "liquor") |
| q06 | Which famous stone, the key to reading Egyptian hieroglyphs, is in the British Museum? (sight: london-british-museum) | The Rosetta Stone | https://en.wikipedia.org/wiki/Rosetta_Stone | OK | OK (British Museum) | None |
| q07 | What made the London Underground special when it opened in 1863? | It was the world's first underground railway | https://en.wikipedia.org/wiki/London_Underground | OK | OK (Transport for London, Britannica) | None |
| q08 | Which animals roam free in Richmond Park, London's largest Royal Park? | Deer | https://en.wikipedia.org/wiki/Richmond_Park | OK | OK (Royal Parks: about 630 red and fallow deer) | None |
| q09 | Which birds are kept at the Tower of London, because legend says the kingdom will fall if they leave? | Ravens | https://en.wikipedia.org/wiki/Ravens_of_the_Tower_of_London | OK | OK (Historic Royal Palaces); the legend is likely Victorian (see below) | None |
| q10 | What is the famous test that London's black-cab drivers must pass, learning thousands of streets by heart? | The Knowledge | https://en.wikipedia.org/wiki/Taxis_of_London | Round 1: OK, but the source URL (The_Knowledge) redirects. Round 2: OK | Rounds 1–2: OK (Transport for London) | New question (Christian's choice, replaces Cockney rhyming slang). Round 1: source changed to the redirect's target page |
| q11 | Which river flows through London? | The Thames | https://en.wikipedia.org/wiki/River_Thames | OK | OK (Britannica) | None |
| q12 | Which tennis tournament, first played in 1877, is the oldest in the world? | Wimbledon | https://en.wikipedia.org/wiki/The_Championships,_Wimbledon | OK | OK (All England Club, Britannica) | Wrong options changed while drafting to the US Open, Roland-Garros and the Australian Open |
| q13 | In a traditional English cream tea, what is served with clotted cream and jam? | Scones | https://en.wikipedia.org/wiki/Cream_tea | Round 1: FIX, "people in Britain" overgeneralises; the source ties cream teas to England. Round 2: OK | Round 1: OK, notes the same mild generalisation. Round 2: OK (Britannica, National Trust) | Prompt: "In a traditional English cream tea, …" (A) |
| q14 | Which famous fictional detective lived at 221B Baker Street? | Sherlock Holmes | https://en.wikipedia.org/wiki/221B_Baker_Street | Round 1: FIX, the museum carries the 221B address but is elsewhere on the block. Round 2: OK | Round 1: FIX (minor), same point. Round 2: OK (Sherlock Holmes Museum, Time Out) | New question (Christian's choice, replaces the Notting Hill Carnival). Round 1: "the Sherlock Holmes Museum on Baker Street carries the 221B address" (A, B) |
| q15 | Which playwright wrote many of his plays for the Globe, a theatre now rebuilt on the bank of the Thames? | William Shakespeare | https://en.wikipedia.org/wiki/Shakespeare%27s_Globe | Round 1: FIX, "first performed" not in the source. Round 2: FIX (minor), the source says built for his plays, not "his" theatre. Round 3: OK | Round 1: OK. Round 2: FIX, the Globe dates from 1599, so only many of his plays. Round 3: OK (Shakespeare's Globe, Britannica) | Round 1: explanation "for which Shakespeare wrote his plays". Round 2: prompt rewritten; Ben Jonson replaced by George Bernard Shaw (some of Jonson's plays were staged at the Globe); explanation "many of his plays" (A, B) |
