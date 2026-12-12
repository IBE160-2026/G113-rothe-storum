# Review table: Tokyo questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/tokyo.json`, in the shape set by the Story 5.1 spec (#143/#146), and follows the Story 5.2 spec (`spec-5-2-trivia-content-batch-1.md`).

## Process

1. **Drafting (2026-12-08).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum approved the set except the two animal questions, which he replaced twice from lists Claude brainstormed (see "Rounds 1–4" below).
2. **AI fact-check, seven rounds.** Two subagents, A and B, checked the questions without seeing each other's verdicts. A checked against the listed source, B against other sources. Rounds 1–4 (2026-12-08) are described under "Rounds 1–4". Rounds 5–7 (2026-12-09) re-checked the questions changed in the row-by-row review on 2026-12-09. Christian approved every change before it was written.
3. **Final check by Christian Storum (2026-12-09, done).** Christian went through every row of the current set (question, all four options, explanation and source) and approved all 15 (☑ in the last column), after the reliable-source check under "Final source check" below.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked on 2026-12-09 against the 5.1 schema on `story-5-1-work-rules` (2ce0a5a), in a copy in a scratch folder, together with the other three city files. `loadContent()` loads all four question files without a validation error. Of the 5.1 content tests, the one that requires an empty questions folder fails as expected; the other 142 pass. The whole unit-test suite was not run this time. The two sight questions still match their sight facts in `content/sights.json`: "Kaminarimon, or Thunder Gate" (`tokyo-senso-ji`) and "634 metres" (`tokyo-skytree`).

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | What is Japanese onigiri? | A rice ball, often wrapped in seaweed | https://en.wikipedia.org/wiki/Onigiri | OK | OK | None | ☑ |
| q02 | What is the large gate at the entrance to Senso-ji called? (sight: tokyo-senso-ji) | The Thunder Gate | https://en.wikipedia.org/wiki/Sens%C5%8D-ji | R1 OK; R5 OK | R1 OK (gotokyo.org); R5 OK (MLIT) | R5: '(Kaminarimon)' removed from the answer (only option with a Japanese name); 'The Golden Gate' → 'The Lotus Gate'. Explanation keeps 'Kaminarimon, or Thunder Gate' | ☑ |
| q03 | What was Tokyo called before 1868? | Edo | https://en.wikipedia.org/wiki/Edo | R1–R3 OK | R1–R3 OK (Britannica) | R1: explanation reordered. R2: emperor sentence removed (hint at q10) | ☑ |
| q04 | Which wild animal lives in the Imperial Palace grounds in central Tokyo? | The raccoon dog | https://www.kahaku.go.jp/albums/abm.php?d=1240&f=abm00000827.pdf&n=BNMNS_A340201.pdf | R2 FIX; R3 OK; R4 FIX (dead link); R5 OK | R2–R4 OK; R5 OK (AIP) | New question in R2 (Christian's choice). R2–R4: source changed to the museum paper. R5: '(tanuki)' removed from the answer; red panda and koala → brown bear and Japanese serow | ☑ |
| q05 | What is real wasabi made from? | The grated root of a plant | https://en.wikipedia.org/wiki/Wasabi | R1 FIX; R2 OK; R7 OK | R1–R2 OK (Britannica); R7 OK (TMG) | R1: rhizome; horseradish substitute (A). Final source check: 'most sushi restaurants … horseradish and mustard' → 'the green paste served as wasabi is often made mainly from horseradish' | ☑ |
| q06 | How tall is Tokyo Skytree? (sight: tokyo-skytree) | 634 metres | https://en.wikipedia.org/wiki/Tokyo_Skytree | R1 OK; R7 OK | R1 OK (tokyo-skytree.jp); R7 OK (official site, Guinness) | Final source check: 'the tallest tower in Japan' → 'the world's tallest tower' (official site and Guinness) | ☑ |
| q07 | In which year did the first shinkansen (bullet train) line, between Tokyo and Osaka, open? | 1964 | https://en.wikipedia.org/wiki/T%C5%8Dkaid%C5%8D_Shinkansen | R1 OK; R5 OK, 'just before' not in source | R1 OK (JR Central); R5 OK (JR Central, Britannica snippet) | R5: wrong option 1945 → 1959 (construction began then; no line opened). R6: 'just before the Tokyo Olympics' → 'in time for the Tokyo Olympics' (A) | ☑ |
| q08 | Which is Japan's highest mountain, seen from Tokyo on clear days? | Mount Fuji | https://en.wikipedia.org/wiki/Mount_Fuji | R1 OK; R5 OK | R1 OK (JNTO); R5 OK (JNTO, GO TOKYO) | R5: answer moved from A to D | ☑ |
| q09 | Tokyo's Toyosu Market, which took over from Tsukiji in 2018, is famous for selling what? | Fish and seafood | https://en.wikipedia.org/wiki/Toyosu_Market | R1 FIX; R2 OK | R1–R2 OK (gotokyo.org) | R1: 'early-morning' removed (A) | ☑ |
| q10 | Before 1868, Edo Castle stood where Tokyo's Imperial Palace is today. Who had their seat there? | The Tokugawa shoguns | https://sankan.kunaicho.go.jp/multilingual/lang/en/koukyo/index.html | R5 FIX (old question: answer given away); R6 FIX (listed source lacks 'seat' and 1868); R7 OK | R5 answer given away; R6 OK (japan-guide.com, Imperial Household Agency); R7 OK | R5: new question; the old 'Who lives in the Imperial Palace?' gave 'Emperor' away, and an Edo Castle draft was given away by q03. R7: source changed from Wikipedia to the Imperial Household Agency, then http → https | ☑ |
| q11 | What does the Japanese greeting konnichiwa mean? | Hello | https://en.wiktionary.org/wiki/%E4%BB%8A%E6%97%A5%E3%81%AF | R1–R2 FIX; R3 OK | R1–R3 OK (JNTO, dictionaries) | R1–R2: source changed to Wiktionary | ☑ |
| q12 | What is hanami? | Viewing the cherry blossoms in spring | https://en.wikipedia.org/wiki/Hanami | OK | OK (gotokyo.org) | None | ☑ |
| q13 | Which gliding animal can be seen at night in the forests of Mount Takao, in western Tokyo? | The giant flying squirrel | https://www.kankyo1.metro.tokyo.lg.jp/naturepark/english/know/park/introduction/toritu/meiji/animals_and_plants.html | R2–R3 FIX; R4 OK; R5 OK | R2–R4 OK; R5 OK (Japan Heritage) | New question in R2 (Christian's choice). R5: 'Japanese' removed from the answer (only option with it); 'The sugar glider' → 'The Japanese dormouse' (does not glide) | ☑ |
| q14 | Which sport holds its big Tokyo tournaments at the Ryōgoku Kokugikan arena? | Sumo | https://en.wikipedia.org/wiki/Ry%C5%8Dgoku_Kokugikan | R1–R2 OK; R5 OK | R1–R2 OK (Japan Sumo Association); R5 OK (JNTO) | R1: three tournaments (A). R5: answer moved from A to B | ☑ |
| q15 | Which Tokyo station does Guinness World Records name the world's busiest? | Shinjuku | https://en.wikipedia.org/wiki/Shinjuku_Station | OK | OK (guinnessworldrecords.com) | None | ☑ |

Answers in order: A C A D B C B D C D B A D B C (A 3, B 4, C 4, D 4). R = round.

## Round 5 (2026-12-09)

Christian asked for the same improvements as in Copenhagen and Paris. Claude went through all 15 questions with all four options and pointed out:

- **Answer given away by the wording:** q10 ("Imperial Palace" gives "Emperor"; "The shogun" was easy to rule out), q02 and q04 (only the answer had a Japanese name in brackets), q13 (only the answer had "Japanese" in its name, in a question about Tokyo).
- **Wrong options easy to rule out:** "The Golden Gate" (q02), the koala and the red panda (q04), the sugar glider (q13), 1945 (q07).
- **Answer distribution:** A 5, B 4, C 4, D 2, with both D answers in the animal questions.
- **Giveaways between questions:** none found. q04 mentions the Imperial Palace before q10, and q12 mentions Ueno Park before q15 (where Ueno is a wrong option), but neither gives an answer away.

Christian approved all proposals. Before they were written, a separate subagent checked the new facts on fetched pages: the brown bear in Japan lives only on Hokkaido, the serow in mountain forests, the dormouse does not glide, colugos live in Southeast Asia, Senso-ji has no Lotus, Dragon or Moon Gate (senso-ji.jp), and no shinkansen line opened in 1959. That the snow monkey and the serow are absent from the palace grounds is only inferred: the palace paper names only a mole and a bat as the wild small mammals there. q08 and q14 were reordered so that the answers became A 3, B 4, C 4, D 4.

Both checkers then checked the 7 changed questions (q02, q04, q07, q08, q10, q13, q14). Both confirmed all answers. Both found that q10 in its first new form ("…stands on the site of which old castle?", Edo Castle) was given away by q03, because the other three options were named after other cities.

## Round 6 (2026-12-09)

q10 was rewritten ("Before 1868, Edo Castle stood where Tokyo's Imperial Palace is today. Who had their seat there?"), with the Emperor as a tempting wrong option, and q07's explanation was changed to "in time for the Tokyo Olympics" (A). B: OK (japan-guide.com, the Imperial Household Agency). A: FIX, because the listed Wikipedia source says "used by", not "seat", gives 1869, not 1868, and does not say that the emperors lived in Kyoto before, so the Emperor option could be defended from that page alone.

## Round 7 (2026-12-09)

After the final source check, q10's source was changed to the Imperial Household Agency, which names the Tokugawa shoguns, 1868 and Kyoto as the capital before. q05's and q06's explanations were changed (see below). Both checkers checked q05, q06 and q10: all OK. B suggested an optional addition to q06 ("the Burj Khalifa is taller, but counts as a building"); it was not added, because B had the Guinness definition of a tower only from search results. The q10 URL was changed from http to https on A's note; Claude confirmed the https page (HTTP 200).

## Final source check (2026-12-09)

Before ticking, a third subagent, which did not see the earlier verdicts, fetched one source that is **not Wikipedia** for each question. All 15 answers were confirmed. Two explanations went beyond their sources: q05 said that "most sushi restaurants" outside Japan serve a substitute made from "horseradish and mustard" (no source found for "most" or for mustard), and q06 said "the tallest tower in Japan" (the sources say "the world's tallest tower"). Both were rewritten to what the sources say. As for Paris, the `source` field keeps the Wikipedia page, except for q04, q10 and q13.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://www.kikkoman.com/en/culture/foodforum/close-up-japan/30-3.html | rice balls wrapped in nori, fillings such as grilled salmon (also MAFF) |
| q02 | https://www.gotokyo.org/en/spot/14/index.html | the entrance is the Kaminarimon; red lantern, 'thunder gate' |
| q03 | https://www.edo-tokyo-museum.or.jp/en/about/ | Meiji Restoration 1868; Edo renamed Tokyo ('Eastern capital') |
| q04 | https://www.kahaku.go.jp/albums/abm.php?d=1240&f=abm00000827.pdf&n=BNMNS_A340201.pdf | raccoon dog (タヌキ) diet in the Imperial Palace grounds, 2006–07 (the listed source) |
| q05 | https://www.nippon.com/en/japan-glances/jg00140/ | the rhizome is eaten, finely grated; outside Japan often mainly horseradish (japan.travel) |
| q06 | https://en.tokyo-skytree.jp/about/timeline/ | 634 m; Guinness 'world's tallest tower'; opening 22 May 2012 (also guinnessworldrecords.com) |
| q07 | https://www.nippon.com/en/features/h00078/ | Tokyo–Osaka service from 1 October 1964; Olympics from 10 October |
| q08 | https://www.japan.travel/en/fuji-guide/mt-fuji-more-than-a-mountain/ | 3,776 m, tallest peak in Japan; seen from Tokyo on clear days (gotokyo.org) |
| q09 | https://www.nippon.com/en/articles/-/14579 | Toyosu opened 11 October 2018, after Tsukiji; tuna auction (gotokyo.org) |
| q10 | https://sankan.kunaicho.go.jp/multilingual/lang/en/koukyo/index.html | residence of the Tokugawa Shoguns; handed over in 1868; the Emperors' residence since 1868 (the listed source) |
| q11 | https://jisho.org/search/konnichiwa | 'hello; good day; good afternoon' (also japan.travel) |
| q12 | https://www.gotokyo.org/en/story/guide/the-japanese-cherry-blossom-trees/index.html | 'flower viewing' under cherry trees in spring; Ueno Park |
| q13 | https://www.kankyo1.metro.tokyo.lg.jp/naturepark/english/know/park/introduction/toritu/meiji/animals_and_plants.html | the giant flying squirrel on Mt. Takao; nocturnal; glides on flaps of skin (the listed source) |
| q14 | https://www.japan.travel/en/spot/383/ | three Tokyo tournaments, January, May and September, at Ryogoku Kokugikan |
| q15 | https://www.guinnessworldrecords.com/world-records/busiest-station | Shinjuku is the busiest railway station (2,704,703 a day, 2022) |

**Thinner evidence, no change needed:**

- **q08:** "about 100 km" is in the listed source (checker A, round 5) and in a UNESCO search snippet, but not on a fetched non-Wikipedia page.
- **q03:** one Tokyo museum page found in search gives 1869 for the renaming; the Edo-Tokyo Museum gives 1868.
- **q06:** the public opening date (22 May 2012) is on the official timeline as the opening of Tokyo Skytree Town.
- **q11:** Jisho is a dictionary site built on an open dictionary dataset; JNTO gives "Good afternoon".

## Stereotype check (Tokyo, Decision S)

Both checkers looked for stereotyped or exoticising content in every round and found none. The set leaves out geisha, ninja, samurai, anime and "weird Japan" framing on purpose. It covers food (onigiri, wasabi, Toyosu), nature (the tanuki, the flying squirrel, Mount Fuji), history (Edo, the shinkansen), everyday life (konnichiwa, Shinjuku Station) and two sights. Sumo (q14) is the closest the set comes to a postcard motif; both checkers judged it factual: a current sport with its tournaments in Tokyo. The crow nets were the checkers' favourite everyday detail, and were replaced only because Christian wanted a different animal.

Round 5 and the final source check found nothing new. The new q10 is about the Tokugawa shoguns, a historical fact about the site, not a samurai motif.

## Other findings from the checks

- **q15 passenger numbers**: A's source gives 3.59 million a day (2018); B's Guinness page gives 2,704,703 (2022). The explanation says "millions of passengers a day" and gives no figure.
- **q03 source**: the Wikipedia Edo article carries a warning that parts of it may be AI-generated text (A). The facts the question uses are basic, and B confirmed them in Britannica. The source is kept.
- **q13 wrong option "The fruit bat"**: the Bonin flying fox lives on the Ogasawara Islands, which are part of Tokyo (B). The prompt names Mount Takao and gliding, and bats fly, so the option stays clearly wrong.
- **Picture limits** (for the 5 pictures, D3; Claude's notes, not yet checked by A or B): the Skytree (2012) is a modern building, and Japanese copyright law is understood to allow pictures of buildings, which is to be confirmed when the pictures are made. This is not legal advice. The Kaminarimon lantern carries lettering, including a donor's name, so draw it without the lettering.

## Rounds 1–4 (2026-12-08)

Drafting and rounds 1–4: Christian replaced the two animal questions twice: first the tanuki (q04) and Hachikō (q13) with the black-headed gull and the crows' rubbish nets, which were checked in round 1; then, after round 1, the gull and the crows with the tanuki and the Mount Takao flying squirrel. Round 1 covered all 15 questions; rounds 2–4 re-checked only the questions changed after each round. Neither checker rejected a question, and all 15 marked answers were confirmed by both.

### Round 1 (2026-12-08)

Both checkers checked all 15 questions; the animal questions were then the black-headed gull (q04, Tokyo's official bird and the Yurikamome line) and the crows' rubbish nets (q13). A gave 5 FIX (q05, q09, q10, q11, q13), all about explanations or sources the listed page did not support. B gave none. Both noted that the wrong option "The crow" in q04 pointed at q13's answer. For q13, Claude found Tokyo sources for the nets (Shinjuku ward, Inagi City). Before the corrections were applied, Christian asked for other animal questions, and chose the tanuki (q04) and the Mount Takao flying squirrel (q13) from a new list. The gull and crow corrections therefore fell away.

### Round 2 (2026-12-08)

Both checkers re-checked q03, q04, q05, q09, q10, q11, q13 and q14. All answers were confirmed. A found that the Wikipedia sources for q04 and q13 do not mention the Imperial Palace or Mount Takao, and that the q11 source is a redirect. B found a hint between questions: q03's "the emperor moved there" came before q10 asks who lives in the palace.

### Round 3 (2026-12-08)

Both checkers re-checked q03, q04, q11 and q13. All OK, except a minor FIX from A on q13. A could not fetch the Japan Times page (403) and checked it through search snippets, so the source for q04 was changed to the museum's own paper.

### Round 4 (2026-12-08)

Both checkers re-checked q04 and q13: both OK from B; q13 OK from A. A found that the link Claude had given for q04 redirects to a 404, and found the same paper live on the museum's site. Claude confirmed the live link (HTTP 200, PDF) and replaced it; the question text did not change.

### Rounds 1–4: the earlier table

The table as it stood after round 4, before the changes on 2026-12-09.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check |
|---|---|---|---|---|---|---|
| q01 | What is Japanese onigiri? | A rice ball, often wrapped in seaweed | https://en.wikipedia.org/wiki/Onigiri | OK | OK | None |
| q02 | What is the large gate at the entrance to Senso-ji called? (sight: tokyo-senso-ji) | The Thunder Gate (Kaminarimon) | https://en.wikipedia.org/wiki/Sens%C5%8D-ji | OK | OK (gotokyo.org) | None |
| q03 | What was Tokyo called before 1868? | Edo | https://en.wikipedia.org/wiki/Edo | Rounds 1–3: OK | Round 1: OK, the emperor moved after the renaming. Round 2: OK, but "the emperor moved there" hints at q10. Round 3: OK (Britannica) | Round 1: explanation reordered (renamed, then the emperor moved). Round 2: emperor sentence removed (hint at q10) |
| q04 | Which wild animal lives in the Imperial Palace grounds in central Tokyo? | The raccoon dog (tanuki) | https://www.kahaku.go.jp/albums/abm.php?d=1240&f=abm00000827.pdf&n=BNMNS_A340201.pdf | Round 2: FIX, the Wikipedia source does not mention the palace. Round 3: OK (Japan Times, read via search snippets; the page blocks automated fetching). Round 4: FIX, the new link is dead; the same paper is live at the listed URL | Rounds 2–4: OK (National Museum of Nature and Science papers 2008 and 2016; Japan Times 2016) | New question (Christian's choice, replaces the gull). Round 2: source changed to the Japan Times, prompt narrowed to the palace grounds, "from folk tales" removed. Round 3: source changed to the museum's 2008 paper. Round 4: dead link replaced by the live copy (Claude confirmed HTTP 200, PDF) |
| q05 | What is real wasabi made from? | The grated root of a plant | https://en.wikipedia.org/wiki/Wasabi | Round 1: FIX, "much is horseradish coloured green" not in the source. Round 2: OK | Rounds 1–2: OK (Britannica) | Explanation: the root is a rhizome, a root-like stem; outside Japan most sushi restaurants serve horseradish and mustard (A) |
| q06 | How tall is Tokyo Skytree? (sight: tokyo-skytree) | 634 metres | https://en.wikipedia.org/wiki/Tokyo_Skytree | OK | OK (tokyo-skytree.jp) | None |
| q07 | In which year did the first shinkansen (bullet train) line, between Tokyo and Osaka, open? | 1964 | https://en.wikipedia.org/wiki/T%C5%8Dkaid%C5%8D_Shinkansen | OK | OK (JR Central) | None |
| q08 | Which is Japan's highest mountain, seen from Tokyo on clear days? | Mount Fuji | https://en.wikipedia.org/wiki/Mount_Fuji | OK | OK (JNTO) | None |
| q09 | Tokyo's Toyosu Market, which took over from Tsukiji in 2018, is famous for selling what? | Fish and seafood | https://en.wikipedia.org/wiki/Toyosu_Market | Round 1: FIX, "early-morning" not in the source. Round 2: OK | Rounds 1–2: OK (gotokyo.org, the market's own site) | "early-morning" removed (A) |
| q10 | Who lives in the Imperial Palace in central Tokyo? | The Emperor of Japan | https://en.wikipedia.org/wiki/Tokyo_Imperial_Palace | Round 1: FIX, "the seat of the shoguns" not in the source. Round 2: FIX, "Edo Castle" gives away q03 if q10 came first | Rounds 1–2: OK (Japan Times 2021: Emperor Naruhito lives in the palace grounds) | Round 1: "used by the Tokugawa shoguns" (A). Round 2 finding not applied: the sequence is fixed (5.1, R4), so q03 is always answered before q10 |
| q11 | What does the Japanese greeting konnichiwa mean? | Hello | https://en.wiktionary.org/wiki/%E4%BB%8A%E6%97%A5%E3%81%AF | Round 1: FIX, the source is a disambiguation page. Round 2: FIX, the new source is a redirect. Round 3: OK | Rounds 1–3: OK (JNTO, dictionaries) | Round 1: source changed to Wiktionary, explanation trimmed. Round 2: source changed to the redirect's target (今日は); explanation "a daytime greeting meaning 'good day' or 'good afternoon', used like 'hello'" |
| q12 | What is hanami? | Viewing the cherry blossoms in spring | https://en.wikipedia.org/wiki/Hanami | OK | OK (gotokyo.org) | "such as Ueno and Shinjuku Gyoen" cut to "such as Ueno Park" while drafting, so that the explanation does not point to q15 |
| q13 | Which gliding animal can be seen at night in the forests of Mount Takao, in western Tokyo? | The Japanese giant flying squirrel | https://www.kankyo1.metro.tokyo.lg.jp/naturepark/english/know/park/introduction/toritu/meiji/animals_and_plants.html | Round 2: FIX, the Wikipedia source does not mention the squirrel. Round 3: FIX (minor), "western Tokyo" and "musasabi" not in the source. Round 4: OK | Rounds 2–4: OK (Tokyo Metropolitan Government, Japan Heritage, Forestry Agency; Mount Takao is in Hachiōji, western Tokyo) | New question (Christian's choice, replaces the crows). Round 2: source changed to the Tokyo Metropolitan Government page. Round 3: "musasabi" removed; "western Tokyo" kept on B's sources |
| q14 | Which sport holds its big Tokyo tournaments at the Ryōgoku Kokugikan arena? | Sumo | https://en.wikipedia.org/wiki/Ry%C5%8Dgoku_Kokugikan | Round 1: OK, "six tournaments" not in the source. Round 2: OK | Rounds 1–2: OK (Japan Sumo Association) | Explanation: "all three Tokyo grand sumo tournaments, in January, May and September" (A) |
| q15 | Which Tokyo station does Guinness World Records name the world's busiest? | Shinjuku | https://en.wikipedia.org/wiki/Shinjuku_Station | OK | OK (guinnessworldrecords.com) | None. No passenger figure given, because the checkers' figures differ (see below) |
