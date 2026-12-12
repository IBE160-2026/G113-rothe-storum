# Review table: Rome questions (Story 5.2, batch 2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 2 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/rome.json`, in the shape set by the Story 5.1 spec (#143/#146). Batch 2 (Rome, Istanbul, New York, Sydney) is the buffer proposal on #140. It follows the same process as batch 1 (`spec-5-2-trivia-content-batch-1.md` on `story-5-2-copenhagen-paris`), but batch 2 has no spec of its own yet.

## Process

1. **Drafting (2026-12-10).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. The draft used the lessons from batch 1: answers evenly spread, wrong options from the same category or country, years and emperors in order, and no earlier question giving away a later one. Christian Storum approved the draft without changes.
2. **AI fact-check, four rounds.** Two subagents, A and B, checked the questions without seeing each other's verdicts. A checked against the listed source, B against other sources. Round 1 covered all 15 questions. Rounds 2–4 re-checked only the questions changed after the round before. Christian approved every change before the next round.
3. **Source check without Wikipedia (2026-12-10).** A third subagent, which did not see the checkers' verdicts, ran in parallel with round 1. It fetched one source that is not Wikipedia for each question (see "Source check" below).
4. **Final check by Christian Storum (2026-12-10, done).** Christian went through the final set (question, all four options and the correct answer) and approved all 15 (☑ in the last column).
5. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked on 2026-12-10 against the 5.1 schema on `origin/story-5-1-work-rules` (`aeb7133`), in a temporary copy outside the repository. `loadContent()` loads `rome.json` without a validation error. Of the 5.1 content tests, the one that requires an empty questions folder fails as expected; the other 142 pass. The whole unit-test suite was not run. The two sight answers appear word for word in their sight facts in `content/sights.json`: "Titus" (`rome-colosseum`) and "Michelangelo" (`rome-vatican-museums`).

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | Which Roman pasta dish is made with egg, pecorino cheese, guanciale and black pepper? | Carbonara | https://www.turismoroma.it/en/page/tradititional-carbonara | R1 FIX; R2 FIX; R3 OK | R1–R3 OK (turismoroma.it) | R1: explanation names pecorino and guanciale (A: the Wikipedia source calls it "typical of the Lazio region", not Roman). R2: "the Lazio region" removed, because it gave away q10 (A); source changed to Turismo Roma, which says "traditional Roman cuisine" | ☑ |
| q02 | Which emperor opened the Colosseum with its inaugural games? (sight: rome-colosseum) | Titus | https://en.wikipedia.org/wiki/Inaugural_games_of_the_Colosseum | R1 OK; R2 FIX; R3 OK | R1 FIX; R2–R3 OK (History.com) | R1: "completed in AD 80 under" → "opened" (B: Titus dedicated it, final work under Domitian). R2: "100 days of games" removed (A); prompt about the inaugural games, source changed to their article | ☑ |
| q03 | Which country lies entirely within the city of Rome? | Vatican City | https://en.wikipedia.org/wiki/Vatican_City | OK | OK (WorldAtlas) | None | ☑ |
| q04 | According to legend, which animal fed the twins Romulus and Remus? | A she-wolf | https://en.wikipedia.org/wiki/Romulus_and_Remus | OK | OK (worldhistory.org, Livy via Univ. of Chicago) | None | ☑ |
| q05 | Which river flows through Rome? | The Tiber | https://en.wikipedia.org/wiki/Tiber | OK | OK (turismoroma.it) | None | ☑ |
| q06 | What do visitors traditionally throw into the Trevi Fountain? | A coin | https://en.wikipedia.org/wiki/Trevi_Fountain | OK | OK (turismoroma.it) | None | ☑ |
| q07 | Which animals live in a sanctuary among the ancient ruins of Largo di Torre Argentina? | Cats | https://en.wikipedia.org/wiki/Largo_di_Torre_Argentina | R1 FIX; R2 OK | R1–R2 OK (Atlas Obscura, NPR, Europe for Visitors) | R1: "Stray cats" → "A cat sanctuary … cares for the cats" (A) | ☑ |
| q08 | What was the Pantheon in Rome originally built as? | A temple | https://en.wikipedia.org/wiki/Pantheon,_Rome | OK | OK (pantheonroma.com, turismoroma.it) | None | ☑ |
| q09 | Which sweet Roman bun, packed with whipped cream, is traditionally eaten for breakfast? | Maritozzo | https://www.wantedinrome.com/news/maritozzo-a-sweet-tradition-in-rome.html | R1 FIX; R2 FIX; R3 OK | R1–R3 OK (Wanted in Rome, going.com) | R1: "split" and "soft" removed (A). R2: "often" → "traditionally" (B: the habit has declined); source changed to Wanted in Rome, because the Wikipedia page does not mention breakfast (A) | ☑ |
| q10 | Rome's football derby, the Derby della Capitale, is played between AS Roma and which club? | Lazio | https://en.wikipedia.org/wiki/Derby_della_Capitale | OK | OK (asroma.com, FourFourTwo) | None | ☑ |
| q11 | Who painted the ceiling of the Sistine Chapel, from 1508 to 1512? (sight: rome-vatican-museums) | Michelangelo | https://en.wikipedia.org/wiki/Sistine_Chapel_ceiling | R1–R2 OK | R1–R2 OK (museivaticani.va) | R1: "on the route through" → "part of the Vatican Museums" (source check) | ☑ |
| q12 | Which Roman leader was killed on the Ides of March in 44 BC? | Julius Caesar | https://en.wikipedia.org/wiki/Assassination_of_Julius_Caesar | R1–R2 OK | R1–R2 OK (History.com, National Geographic) | R1: "at a meeting of the Senate" → "by a group of senators" (source check) | ☑ |
| q13 | According to tradition, on how many hills was ancient Rome built? | Seven | https://en.wikipedia.org/wiki/Seven_hills_of_Rome | R1–R2 OK | R1–R2 OK (TheCollector, WorldAtlas) | R1: "grew up on" → "was built on", per the source (A, source check) | ☑ |
| q14 | Which scooter do the two leads ride through Rome in the film Roman Holiday? | A Vespa | https://en.wikipedia.org/wiki/Vespa | R1–R3 FIX; R4 OK | R1–R2 OK; R3 FIX; R4 OK (Piaggio, Goodwood) | R2: "famous" → "boosted Vespa sales" (A). R3: "1953" removed from the prompt (the source says 1952, the year of filming); "side-saddle" removed (B found no source outside Wikipedia) | ☑ |
| q15 | Which birds gather in huge swirling flocks over Rome on winter evenings? | Starlings | https://www.wantedinrome.com/news/romes-starlings-kinetic-artists-or-urban-pests.html | R1 REJECT; R2 OK; R3 FIX; R4 OK | R1–R4 OK (NPR/KPBS, Euronews, The Local) | R1: source Common_starling never mentions Rome (A) → NPR story; prompt "fill Rome's sky" → "gather … over Rome" (B). R3: source changed to Fox Weather (B); its article covers one weekend only (A). R4: source changed to Wanted in Rome (wintering since 1925–26, arrival before sunset) | ☑ |

Answers in order: C B D A B C A D B A C D C A B (A 4, B 4, C 4, D 3). R = round.

## Round 1 (2026-12-10)

Both checkers checked all 15 questions, and the source check ran in parallel.

- **A:** 9 OK, 5 FIX (q01, q07, q09, q14: explanations beyond the listed source), 1 REJECT (q15: the starling article never names Rome).
- **B:** 14 OK, 1 FIX (q02: Titus dedicated the Colosseum in AD 80, but History.com says its final stages were completed under Domitian).
- **Source check:** all 15 answers confirmed; explanation claims not supported in q01, q02, q09, q11, q12 and q13.

No checker found a giveaway between questions or a stereotype. All 15 marked answers were confirmed by both checkers.

## Round 2 (2026-12-10)

Both checkers re-checked the 9 changed questions (q01, q02, q07, q09, q11, q12, q13, q14, q15). B: all OK, with two suggestions (q09 "traditionally", q15 a newer source). A: 4 FIX:

- **q01:** Claude's round-1 fix put "the Lazio region" in the explanation, which gave away q10 (answer: Lazio). Claude had said in the draft that no explanation before q10 names the region; the fix broke that.
- **q02:** "100 days of games" is not in the Wikipedia source, and "opened" goes beyond its "completed".
- **q09:** the Wikipedia page does not mention breakfast.
- **q14:** the source gives 1952, not 1953, and does not say "famous around the world".

## Round 3 (2026-12-10)

Christian approved the fixes and asked to take in B's suggestions for q09 and q15. Both checkers re-checked q01, q02, q09, q14 and q15. q01, q02 and q09 were OK from both. A gave a FIX on q15 (the Fox Weather article covers one weekend, not every winter); B gave a FIX on q14 (no source outside Wikipedia for "side-saddle"; in the film Hepburn also drives with Peck behind).

## Round 4 (2026-12-10)

Both checkers re-checked q14 and q15: both OK.

## Source check without Wikipedia (2026-12-10)

Run in parallel with round 1. All 15 answers confirmed. For questions whose source or explanation changed after round 1, the table also lists the page the checkers fetched later. Britannica refused automated fetching on every page.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://www.turismoroma.it/en/page/tradititional-carbonara | "traditional Roman cuisine"; guanciale, Roman pecorino, eggs, pepper (now the listed source) |
| q02 | https://www.history.com/articles/colosseum | "Titus officially dedicated the Colosseum in A.D. 80"; final stages completed under Domitian |
| q03 | https://www.worldatlas.com/maps/vatican | the world's smallest country, an enclave surrounded by Rome (secondary site) |
| q04 | https://penelope.uchicago.edu/~grout/encyclopaedia_Romana/miscellanea/museums/shewolf.html | Livy: a she-wolf gave the exposed twins her teats |
| q05 | https://www.turismoroma.it/en/page/river-tiber | runs through the city and flows into the Tyrrhenian Sea at Ostia |
| q06 | https://www.turismoroma.it/en/places/trevi-fountain | a coin means "you will definitely return to Rome" |
| q07 | https://www.europeforvisitors.com/rome/sights/torre-argentina-cat-sanctuary.htm | cats live in the excavated temples; the Torre Argentina Cat Sanctuary (1993) cares for them (secondary site) |
| q08 | https://www.pantheonroma.com/ | an ancient temple, now the Basilica di Santa Maria ad Martyres |
| q09 | https://www.wantedinrome.com/news/maritozzo-a-sweet-tradition-in-rome.html | "packed full of whipped cream"; "typically eaten in Rome for breakfast" (now the listed source) |
| q10 | https://www.fourfourtwo.com/us/features/history-politics-and-death-how-lazio-roma-became-italys-fiercest-rivalry | the Derby della Capitale; the Stadio Olimpico, which Lazio and Roma share |
| q11 | https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/cappella-sistina/volta.html | Michelangelo; contract 8 May 1508, completed by 31 October 1512 |
| q12 | https://www.history.com/articles/julius-caesar | the Ides of March (15 March 44 BC); senators stabbed him 23 times |
| q13 | https://www.thecollector.com/seven-hills-of-rome/ | Rome built around seven hills; the Palatine the first settled (secondary site) |
| q14 | https://wide.piaggiogroup.com/en/articles/events/happy-70th-birthday-roman-holiday/index.html | the Vespa the film's "co-star"; Hepburn and Peck rode it (fetched by B in rounds 2 and 4) |
| q15 | https://www.euronews.com/2022/02/01/visit-rome-in-winter-for-a-chance-to-see-this-stunning-natural-wonder | starlings come to Rome "between October and February every year" and roost in the city (fetched by B in round 4) |

**Thinner evidence, no change needed:**

- **q09:** the breakfast habit has declined since the 1970s (B, citing Katie Parla); "traditionally" covers it.
- **q14:** "boosted Vespa sales" rests on an uncited Wikipedia sentence and Goodwood ("said to have encouraged over 100,000 Vespa purchases"); Piaggio's own page gives no figures.
- **q15:** there are fewer flocks now than before (B, Euronews, a researcher quoted by National Geographic); "every winter" still holds.
- **q03, q07, q13:** secondary sites, because Britannica and Atlas Obscura refused fetching.

## Stereotype check

Both checkers looked for stereotyped content about Italy, Italians or any community in every round and found none. The set covers food, football, a film scooter, legend, history and animals, and none of it characterises Italians as people. It leaves out the Mafia, gestures and "la dolce vita" clichés.

## Other findings from the checks

- **Colosseum sight fact** (`content/sights.json`): "completed in AD 80 under Emperor Titus". Wikipedia says the same, but History.com says Titus dedicated it in AD 80 and that the final stages were completed under Domitian (B, source check). The sight fact is core content reviewed in Story 2.2 and is left as is; q02 now asks who opened it, and "Titus" is still in the fact. **Corrected 2026-12-12 (#172):** the fact now says "opened by Emperor Titus in AD 80" (History.com: "In A.D. 80, Vespasian's son Titus opened the Colosseum"; Wikipedia, Inaugural games of the Colosseum), so it no longer claims the completion; "Titus" is still in the fact.
- **q04 woodpecker:** in some versions of the legend a woodpecker also fed the twins (A, B). It must never be added as a wrong option.
- **q07 and q12:** Julius Caesar was killed in the Curia of Pompey, which lies in Largo di Torre Argentina. q07's explanation leaves this out so that it does not give away q12 (Claude's choice when drafting; B asked about it in round 3).
- **q14 Ducati and Moto Guzzi** are best known for motorcycles, so Lambretta is the only strong wrong option (B). Both made scooters in the 1950s; accepted as is.
- **Picture limits** (for the 3 new pictures and the 2 reused sight polaroids, D3 as revised and approved for batch 2 on #140; Claude's notes, not checked by A or B): no film still from Roman Holiday or picture of its actors, and no picture centred on a copyrighted modern work. The Colosseum, the Pantheon and the she-wolf statue are in the public domain, but photos of them may carry their own licence: draw them after freely licensed photos.
