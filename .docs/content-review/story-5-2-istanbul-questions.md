# Review table: Istanbul questions (Story 5.2, batch 2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 2 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/istanbul.json`, in the shape set by the Story 5.1 spec (#143/#146). Batch 2 (Rome, Istanbul, New York, Sydney) is the buffer proposal on #140. It follows the same process as batch 1 (`spec-5-2-trivia-content-batch-1.md` on `story-5-2-copenhagen-paris`) and as Rome (`story-5-2-rome-questions.md`), but batch 2 has no spec of its own yet.

## Process

1. **Drafting (2026-12-10).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each, using the lessons from batch 1 and Rome. Christian Storum approved the draft without changes.
2. **AI fact-check, four rounds.** Two subagents, A and B, checked the questions without seeing each other's verdicts. A checked against the listed source, B against other sources. Round 1 covered all 15 questions. Rounds 2–4 re-checked only the questions changed after the round before. Christian approved every change before the next round.
3. **Source check without Wikipedia (2026-12-10).** A third subagent, which did not see the checkers' verdicts, ran in parallel with round 1. It fetched one source that is not Wikipedia for each question (see "Source check" below).
4. **Final check by Christian Storum (2026-12-10, done).** Christian went through the final set (question, all four options and the correct answer) and approved all 15 (☑ in the last column).
5. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked on 2026-12-10 against the 5.1 schema on `origin/story-5-1-work-rules` (`aeb7133`), in a temporary copy outside the repository, together with `rome.json`. `loadContent()` loads both files without a validation error. Of the 5.1 content tests, the one that requires an empty questions folder fails as expected; the other 142 pass. The whole unit-test suite was not run. The two sight answers appear in their sight facts in `content/sights.json`: "the Ottoman sultans" (`istanbul-topkapi-palace`; the option starts with a capital "The") and "1348" (`istanbul-galata-tower`).

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | Which sweet, made of layers of filo pastry, chopped nuts and syrup, is a famous Istanbul treat? | Baklava | https://en.wikipedia.org/wiki/Baklava | R1–R2 OK | R1–R2 OK (Hürriyet Daily News, National Geographic) | R1: "thin layers" → "layers" (source check) | ☑ |
| q02 | Who lived in Topkapı Palace for nearly 400 years? (sight: istanbul-topkapi-palace) | The Ottoman sultans | https://en.wikipedia.org/wiki/Topkap%C4%B1_Palace | R1 FIX; R2–R3 OK | R1–R3 OK (History Hit, istanbul.com) | R1: explanation "from the 1400s until the 1850s" (A: "nearly 400 years" not in the source). R2: "for nearly 400 years, until the 1850s", because "from the 1400s" hinted at q04 (A, B) | ☑ |
| q03 | Which strait runs through Istanbul, dividing the city between Europe and Asia? | The Bosphorus | https://en.wikipedia.org/wiki/Bosphorus | OK | OK (goturkiye.com) | None | ☑ |
| q04 | In which year did the Ottomans conquer Constantinople? | 1453 | https://en.wikipedia.org/wiki/Fall_of_Constantinople | OK | OK (History.com, worldhistory.org) | None | ☑ |
| q05 | What was Hagia Sophia first built as, in the 6th century? | A church | https://en.wikipedia.org/wiki/Hagia_Sophia | OK | OK (goturkiye.com, UNESCO) | None | ☑ |
| q06 | Which animals are so loved in Istanbul that a 2016 documentary followed seven of them through the city's streets? | Cats | https://en.wikipedia.org/wiki/Kedi_(2016_film) | R1–R2 OK; R3 FIX; R4 OK | R1–R4 OK (Time, BFI, TRT World) | R1: "which locals feed and look after" → "cared for by the people of the city" (source check). R2: "many of which are cared for by local people" (A). R3: "many" → "some" (A: some of the cats are feral) | ☑ |
| q07 | Which Istanbul mosque is popularly known as the Blue Mosque? | Sultan Ahmed Mosque | https://en.wikipedia.org/wiki/Blue_Mosque,_Istanbul | R1 FIX; R2 OK | R1–R2 OK (goturkiye.com) | R1: "for the blue tiles inside" removed from the prompt; explanation "after the blue colours of its interior decoration" (A: the source names painted motifs); source changed to the page the old URL redirected to | ☑ |
| q08 | Which Istanbul market is also known as the Egyptian Bazaar? | The Spice Bazaar | https://en.wikipedia.org/wiki/Spice_Bazaar | R1 FIX; R2 OK; R3 FIX; R4 OK | R1 FIX; R2 FIX; R3–R4 OK (istanbul.com, Hürriyet Daily News) | R1: "after goods that once came from Egypt" → the Turkish name and the revenues from Ottoman Egypt (A, B: sources disagree on the name). R2: "built in 1660" → "in the 1660s" (B: finished 1664). R3: "Construction began in 1660, and revenues from Ottoman Egypt helped pay for it" (A, B) | ☑ |
| q09 | Which ring-shaped bread, covered in sesame seeds, is sold from street carts all over Istanbul? | Simit | https://en.wikipedia.org/wiki/Simit | OK | OK (goturkiye.com) | None | ☑ |
| q10 | Which sea mammals can often be seen swimming in the Bosphorus? | Dolphins | https://goturkiye.com/istanbul/dolphins-in-the-bosphorus | R1 REJECT; R2 OK | R1 FIX; R2 OK (phys.org/AFP, Daily Sabah, Cambridge JMBA) | R1: the Wikipedia source never mentions dolphins (A) → Go Türkiye; "Seals" → "Sea lions", because Mediterranean monk seals live in the Sea of Marmara (B); explanation "can be seen … especially from the many ferries" | ☑ |
| q11 | Which Istanbul football club plays in yellow and red? | Galatasaray | https://en.wikipedia.org/wiki/Galatasaray_S.K._(football) | R1 FIX; R2–R3 OK | R1–R3 OK (Daily Sabah, RSSSF) | R1: "Their rivals Fenerbahçe wear yellow and navy" removed (A, source check: no fetched support); "founded in Istanbul in 1905". R2: moved from q12 to q11 (B: the Galata Tower question right before it pointed at Galatasaray by name) | ☑ |
| q12 | In which year did the Genoese build the Galata Tower, to defend their colony? (sight: istanbul-galata-tower) | 1348 | https://en.wikipedia.org/wiki/Galata_Tower | R1–R3 OK | R1–R3 OK (History Hit, Harvard exhibit) | R1: wrong option 1204 → 1153 (an earlier tower on the site was destroyed in 1204); prompt "did the Genoese build … to defend their colony"; explanation "main tower of their colony's fortifications" (source check: "part of the walls" only implied). R2: moved from q11 to q12 | ☑ |
| q13 | Which city replaced Istanbul as Turkey's capital in 1923? | Ankara | https://en.wikipedia.org/wiki/Ankara | R1–R2 OK | R1–R2 OK (Hürriyet Daily News, iletisim.gov.tr) | R1: "In October 1923, just before the Republic of Turkey was proclaimed" (A: capital on 13 October, Republic on 29 October) | ☑ |
| q14 | What is a hamam, found all over Istanbul? | A public bath | https://en.wikipedia.org/wiki/Hammam | R1 FIX; R2 OK | R1–R2 OK (goturkiye.com, istanbul.com) | R1: source URL changed to the redirect's target (A); "A steam bath" → "A public bath" (source check: "steam bath" not on any page outside Wikipedia) | ☑ |
| q15 | Which sea does the Bosphorus link to the Black Sea, on Istanbul's doorstep? | The Sea of Marmara | https://en.wikipedia.org/wiki/Sea_of_Marmara | R1 FIX; R2 OK | R1–R2 OK (goturkiye.com, WorldAtlas) | R1: "lies just south of Istanbul" → "on Istanbul's doorstep" (A, source check) | ☑ |

Answers in order: C B D C A B D B A A C B D A C (A 4, B 4, C 4, D 3). R = round.

## Round 1 (2026-12-10)

Both checkers checked all 15 questions, and the source check ran in parallel.

- **A:** 7 OK, 7 FIX (q02, q07, q08, q11 [then q12], q13, q14, q15), 1 REJECT (q10: the listed Bosphorus page never mentions dolphins).
- **B:** 13 OK, 2 FIX (q08: sources disagree on why it is called Egyptian; q10: "Seals" can be argued, because Mediterranean monk seals live in the Sea of Marmara and a monk-seal cave was found on Istanbul's Princes' Islands in 2022).
- **Source check:** all 15 answers confirmed; explanation claims not supported in q01, q02, q06, q10, q11 (then q12), q12 (then q11), q14 and q15.

All 15 marked answers were confirmed by both checkers. Neither found a stereotype or a religious-sensitivity problem; both said to keep q05 neutral and not to add the 2020 reconversion of Hagia Sophia.

## Round 2 (2026-12-10)

Both checkers re-checked the 11 changed questions. A: 10 OK, 1 FIX (q06: not all the cats are cared for). B: 10 OK, 1 FIX (q08: finished in 1664). Both found that q02's "from the 1400s" hinted at q04's 1453, and B found that the Galata Tower question right before the Galatasaray question could lead a guesser by the name.

## Round 3 (2026-12-10)

The football and Galata Tower questions swapped places (football q11, Galata Tower q12); q02, q06 and q08 were reworded. Both checkers re-checked the five questions. q02, q11 and q12 were OK from both. A gave small FIXes on q06 ("many" → "some") and q08 ("in the 1660s" → begun in 1660); B suggested "partly paid for" in q08.

## Round 4 (2026-12-10)

Both checkers re-checked q06 and q08: both OK. Claude checked that no earlier question mentions cats, Egypt or the bazaar.

## Source check without Wikipedia (2026-12-10)

Run in parallel with round 1. All 15 answers confirmed. For questions whose wording changed after round 1, the table also lists the page the checkers fetched later. Britannica, UNESCO (whc.unesco.org) and topkapisarayi.gov.tr could not be fetched.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://www.wusf.org/2025-06-07/a-baklava-crawl-in-the-turkish-city-thats-obsessed-with-the-pastry | "several layers of phyllo dough, filled with nuts and soaked in syrup or honey" (NPR story) |
| q02 | https://www.historyhit.com/locations/topkapi-palace/ | the sultans' residence from the 1460s until 1853; a museum in 1924 (fetched by B in rounds 2–3) |
| q03 | https://goturkiye.com/istanbul/bosphorus | "divides the city of İstanbul in half, with one half of the city in Asia and the other in Europe" |
| q04 | https://www.history.com/topics/middle-east/ottoman-empire | in 1453 Mehmed II seized Constantinople, ending the Byzantine Empire |
| q05 | https://goturkiye.com/istanbul/hagia-sophia | built as a church under Emperor Justinian; Mehmed II had it converted into a mosque |
| q06 | https://www.timeout.com/movies/kedi | Kedi, 2016, Ceyda Torun; "we follow seven especially brazen subjects" |
| q07 | https://goturkiye.com/istanbul/blue-mosque | Sultanahmet Camii, "better known as the 'Blue Mosque'" for its blue İznik tiles |
| q08 | https://www.istanbul.com/en/spice-bazaar | Mısır Çarşısı, "Egyptian Bazaar"; built 1660–1664; endowment fed by customs revenues from Egypt (secondary site; fetched by B in round 4) |
| q09 | https://goturkiye.com/branding/press-releases/iconic-street-food-from-istanbul | "a ring-shaped bread covered with sesame seeds", sold from street carts |
| q10 | https://phys.org/news/2024-07-dolphin-cruises-istanbul-treasure-bosphorus.html | the strait is home to two dolphin species; WWF tracks its resident dolphins (AFP) |
| q11 | https://thesefootballtimes.co/2019/02/12/ali-sami-yen-the-iconic-founding-father-of-galatasaray/ | "the now iconic red and yellow" (football magazine) |
| q12 | https://www.muze.gen.tr/muze-detay/galatakulesi | the Genoese built the current tower in 1348–49 at the top of the walls (museum guide site) |
| q13 | https://www.hurriyetdailynews.com/ankara-marks-102-years-as-turkiyes-capital-with-official-ceremonies-214639 | Ankara designated the new capital in 1923, replacing Istanbul |
| q14 | https://istanbul.com/en/city-life/must-see-turkish-baths-in-istanbul | a bath with hot and cold water; seven historic Istanbul hamams (secondary site) |
| q15 | https://goturkiye.com/seas/marmara-sea | the Marmara Sea "is connected to the Black Sea by the Strait of İstanbul (Bosphorus)" |

**Thinner evidence, no change needed:**

- **q02:** "nearly 400 years" is derived (1460s/1478 to 1853/1856, about 375–395 years) on Wikipedia; Britannica (search snippet) and muze.gen.tr say "nearly four centuries", istanbul.com "more than 400".
- **q10:** Go Türkiye frames the dolphins as "migrating through the Bosphorus"; phys.org and the Cambridge study say bottlenose dolphins live there all year. "Often seen" is a slight stretch (A).
- **q08:** the origin of the name is not settled (Hürriyet Daily News); "helped pay for it" leaves room for that.
- **q01, q08, q12, q14:** secondary sites, because official sites refused fetching or did not cover the claim.

## Stereotype and religion check

Both checkers looked for stereotyped content about Turkey, Turks or any community, and for religious-sensitivity problems, in every round. They found none. The set leaves out belly dancing, carpet sellers, the fez and coffee-cup fortune telling. q05 (Hagia Sophia) and q07 (the Blue Mosque) are worded neutrally; q05 says only that Hagia Sophia "later became a mosque", without its years as a museum (1934–2020) or the 2020 reconversion, on the advice of both checkers in round 1. Street dogs were left out of q06, so that it has only one defensible answer.

## Other findings from the checks

- **Topkapı sight fact** (`content/sights.json`): "for nearly 400 years" is not stated on Wikipedia but is supported by Britannica and muze.gen.tr ("nearly four centuries"). The museum year differs: Wikipedia (decree of 3 April 1924) and istanbul.com say 1924, goturkiye.com says 1923. The sight fact is core content reviewed in Story 2.2 and is left as is.
- **q02 → q04:** "for nearly 400 years, until the 1850s" still lets a player work out a start in the 1450s–60s, which points to 1453. Both checkers called this a weak, arithmetic-only hint, and 1453 is well known; accepted.
- **q10 monk seals:** "Seals" must never be a wrong option for the Bosphorus or the Sea of Marmara.
- **q05 and q06:** Hagia Sophia's famous cat (Gli) is not mentioned in q05, so it does not give away q06 (B asked in round 4).
- **q12 dates:** Wikipedia gives a building window of 1335–1349 and 1348 as the date; none of the wrong options is near it.
- **Picture limits** (for the 3 new pictures and the 2 reused sight polaroids, D3 as revised and approved for batch 2 on #140; Claude's notes, not checked by A or B): no people, no worshippers inside the mosques, and no club crests or kits. The Blue Mosque, Hagia Sophia and the Galata Tower are old enough to be in the public domain, but photos of them may carry their own licence: draw them after freely licensed photos.
