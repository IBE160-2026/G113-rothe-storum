# Review table: Tokyo questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/tokyo.json`, in the shape set by the Story 5.1 spec (#143/#146), and follows the Story 5.2 spec (`spec-5-2-trivia-content-batch-1.md`).

## Process

1. **Drafting (2026-12-08).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum approved the set except the two animal questions, and replaced them twice: first the tanuki (q04) and Hachikō (q13) with the black-headed gull and the crows' rubbish nets, which were checked in round 1; then, after round 1, the gull and the crows with the tanuki and the Mount Takao flying squirrel. Christian chose from lists that Claude brainstormed.
2. **AI fact-check (2026-12-08), four rounds.** Two subagents, A and B, checked every question without seeing each other's verdicts. A checked against the listed source, B against other sources. Round 1 covered all 15 questions; rounds 2–4 re-checked only the questions changed after each round. Christian approved each set of corrections before Claude applied them.
3. **Final check by Christian Storum (pending).** Christian checks every row below and ticks the last column before merge. Nothing in this file records that approval yet.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Not yet run against the real schema. The 5.1 schema is on `story-5-1-work-rules` (#146), not on this branch. Claude ran a local script that mirrors the 5.1 rules: 15 questions with ids `tokyo-q01`…`q15` in order, 4 distinct options, `correct` in 0–3, `source` a URL, `topic` a kebab id, exactly 2 questions with different `sightId`s. It passed. The answers of the two sight questions appear in their sight facts in `content/sights.json`: "Kaminarimon, or Thunder Gate" (`tokyo-senso-ji`) and "634 metres" (`tokyo-skytree`). The real schema test runs when this branch is brought up to date with #146.

## Review table

- Questions: `content/questions/tokyo.json` (15 questions, drafted by Claude Code, Opus 5.5, 2026-12-08).
- Checker A: an independent subagent that checked each question against its listed source.
- Checker B: an independent subagent that checked each question against other sources (Britannica, the Tokyo Metropolitan Government, gotokyo.org, JNTO, JR Central, the Japan Sumo Association, Guinness World Records, the National Museum of Nature and Science, Japan Heritage, the Forestry Agency, the Japan Times).
- The checkers did not see each other's verdicts. Neither rejected a question, and all 15 marked answers were confirmed by both.
- Christian Storum checks every row (column "Christian") before merge. Thomas Rothe reviews the PR independently.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | What is Japanese onigiri? | A rice ball, often wrapped in seaweed | https://en.wikipedia.org/wiki/Onigiri | OK | OK | None | ☐ |
| q02 | What is the large gate at the entrance to Senso-ji called? (sight: tokyo-senso-ji) | The Thunder Gate (Kaminarimon) | https://en.wikipedia.org/wiki/Sens%C5%8D-ji | OK | OK (gotokyo.org) | None | ☐ |
| q03 | What was Tokyo called before 1868? | Edo | https://en.wikipedia.org/wiki/Edo | Rounds 1–3: OK | Round 1: OK, the emperor moved after the renaming. Round 2: OK, but "the emperor moved there" hints at q10. Round 3: OK (Britannica) | Round 1: explanation reordered (renamed, then the emperor moved). Round 2: emperor sentence removed (hint at q10) | ☐ |
| q04 | Which wild animal lives in the Imperial Palace grounds in central Tokyo? | The raccoon dog (tanuki) | https://www.kahaku.go.jp/albums/abm.php?d=1240&f=abm00000827.pdf&n=BNMNS_A340201.pdf | Round 2: FIX, the Wikipedia source does not mention the palace. Round 3: OK (Japan Times, read via search snippets; the page blocks automated fetching). Round 4: FIX, the new link is dead; the same paper is live at the listed URL | Rounds 2–4: OK (National Museum of Nature and Science papers 2008 and 2016; Japan Times 2016) | New question (Christian's choice, replaces the gull). Round 2: source changed to the Japan Times, prompt narrowed to the palace grounds, "from folk tales" removed. Round 3: source changed to the museum's 2008 paper. Round 4: dead link replaced by the live copy (Claude confirmed HTTP 200, PDF) | ☐ |
| q05 | What is real wasabi made from? | The grated root of a plant | https://en.wikipedia.org/wiki/Wasabi | Round 1: FIX, "much is horseradish coloured green" not in the source. Round 2: OK | Rounds 1–2: OK (Britannica) | Explanation: the root is a rhizome, a root-like stem; outside Japan most sushi restaurants serve horseradish and mustard (A) | ☐ |
| q06 | How tall is Tokyo Skytree? (sight: tokyo-skytree) | 634 metres | https://en.wikipedia.org/wiki/Tokyo_Skytree | OK | OK (tokyo-skytree.jp) | None | ☐ |
| q07 | In which year did the first shinkansen (bullet train) line, between Tokyo and Osaka, open? | 1964 | https://en.wikipedia.org/wiki/T%C5%8Dkaid%C5%8D_Shinkansen | OK | OK (JR Central) | None | ☐ |
| q08 | Which is Japan's highest mountain, seen from Tokyo on clear days? | Mount Fuji | https://en.wikipedia.org/wiki/Mount_Fuji | OK | OK (JNTO) | None | ☐ |
| q09 | Tokyo's Toyosu Market, which took over from Tsukiji in 2018, is famous for selling what? | Fish and seafood | https://en.wikipedia.org/wiki/Toyosu_Market | Round 1: FIX, "early-morning" not in the source. Round 2: OK | Rounds 1–2: OK (gotokyo.org, the market's own site) | "early-morning" removed (A) | ☐ |
| q10 | Who lives in the Imperial Palace in central Tokyo? | The Emperor of Japan | https://en.wikipedia.org/wiki/Tokyo_Imperial_Palace | Round 1: FIX, "the seat of the shoguns" not in the source. Round 2: FIX, "Edo Castle" gives away q03 if q10 came first | Rounds 1–2: OK (Japan Times 2021: Emperor Naruhito lives in the palace grounds) | Round 1: "used by the Tokugawa shoguns" (A). Round 2 finding not applied: the sequence is fixed (5.1, R4), so q03 is always answered before q10 | ☐ |
| q11 | What does the Japanese greeting konnichiwa mean? | Hello | https://en.wiktionary.org/wiki/%E4%BB%8A%E6%97%A5%E3%81%AF | Round 1: FIX, the source is a disambiguation page. Round 2: FIX, the new source is a redirect. Round 3: OK | Rounds 1–3: OK (JNTO, dictionaries) | Round 1: source changed to Wiktionary, explanation trimmed. Round 2: source changed to the redirect's target (今日は); explanation "a daytime greeting meaning 'good day' or 'good afternoon', used like 'hello'" | ☐ |
| q12 | What is hanami? | Viewing the cherry blossoms in spring | https://en.wikipedia.org/wiki/Hanami | OK | OK (gotokyo.org) | "such as Ueno and Shinjuku Gyoen" cut to "such as Ueno Park" while drafting, so that the explanation does not point to q15 | ☐ |
| q13 | Which gliding animal can be seen at night in the forests of Mount Takao, in western Tokyo? | The Japanese giant flying squirrel | https://www.kankyo1.metro.tokyo.lg.jp/naturepark/english/know/park/introduction/toritu/meiji/animals_and_plants.html | Round 2: FIX, the Wikipedia source does not mention the squirrel. Round 3: FIX (minor), "western Tokyo" and "musasabi" not in the source. Round 4: OK | Rounds 2–4: OK (Tokyo Metropolitan Government, Japan Heritage, Forestry Agency; Mount Takao is in Hachiōji, western Tokyo) | New question (Christian's choice, replaces the crows). Round 2: source changed to the Tokyo Metropolitan Government page. Round 3: "musasabi" removed; "western Tokyo" kept on B's sources | ☐ |
| q14 | Which sport holds its big Tokyo tournaments at the Ryōgoku Kokugikan arena? | Sumo | https://en.wikipedia.org/wiki/Ry%C5%8Dgoku_Kokugikan | Round 1: OK, "six tournaments" not in the source. Round 2: OK | Rounds 1–2: OK (Japan Sumo Association) | Explanation: "all three Tokyo grand sumo tournaments, in January, May and September" (A) | ☐ |
| q15 | Which Tokyo station does Guinness World Records name the world's busiest? | Shinjuku | https://en.wikipedia.org/wiki/Shinjuku_Station | OK | OK (guinnessworldrecords.com) | None. No passenger figure given, because the checkers' figures differ (see below) | ☐ |

## Round 1 (2026-12-08)

Both checkers checked all 15 questions; the animal questions were then the black-headed gull (q04, Tokyo's official bird and the Yurikamome line) and the crows' rubbish nets (q13). A gave 5 FIX (q05, q09, q10, q11, q13), all about explanations or sources the listed page did not support. B gave none. Both noted that the wrong option "The crow" in q04 pointed at q13's answer. For q13, Claude found Tokyo sources for the nets (Shinjuku ward, Inagi City). Before the corrections were applied, Christian asked for other animal questions, and chose the tanuki (q04) and the Mount Takao flying squirrel (q13) from a new list. The gull and crow corrections therefore fell away.

## Round 2 (2026-12-08)

Both checkers re-checked q03, q04, q05, q09, q10, q11, q13 and q14. All answers were confirmed. A found that the Wikipedia sources for q04 and q13 do not mention the Imperial Palace or Mount Takao, and that the q11 source is a redirect. B found a hint between questions: q03's "the emperor moved there" came before q10 asks who lives in the palace.

## Round 3 (2026-12-08)

Both checkers re-checked q03, q04, q11 and q13. All OK, except a minor FIX from A on q13. A could not fetch the Japan Times page (403) and checked it through search snippets, so the source for q04 was changed to the museum's own paper.

## Round 4 (2026-12-08)

Both checkers re-checked q04 and q13: both OK from B; q13 OK from A. A found that the link Claude had given for q04 redirects to a 404, and found the same paper live on the museum's site. Claude confirmed the live link (HTTP 200, PDF) and replaced it; the question text did not change.

## Stereotype check (Tokyo, Decision S)

Both checkers looked for stereotyped or exoticising content in every round and found none. The set leaves out geisha, ninja, samurai, anime and "weird Japan" framing on purpose. It covers food (onigiri, wasabi, Toyosu), nature (the tanuki, the flying squirrel, Mount Fuji), history (Edo, the shinkansen), everyday life (konnichiwa, Shinjuku Station) and two sights. Sumo (q14) is the closest the set comes to a postcard motif; both checkers judged it factual: a current sport with its tournaments in Tokyo. The crow nets were the checkers' favourite everyday detail, and were replaced only because Christian wanted a different animal.

## Other findings from the checks

- **q15 passenger numbers**: A's source gives 3.59 million a day (2018); B's Guinness page gives 2,704,703 (2022). The explanation says "millions of passengers a day" and gives no figure.
- **q03 source**: the Wikipedia Edo article carries a warning that parts of it may be AI-generated text (A). The facts the question uses are basic, and B confirmed them in Britannica. The source is kept.
- **q13 wrong option "The fruit bat"**: the Bonin flying fox lives on the Ogasawara Islands, which are part of Tokyo (B). The prompt names Mount Takao and gliding, and bats fly, so the option stays clearly wrong.
- **Picture limits** (for the 5 pictures, D3; Claude's notes, not yet checked by A or B): the Skytree (2012) is a modern building, and Japanese copyright law is understood to allow pictures of buildings, which is to be confirmed when the pictures are made. This is not legal advice. The Kaminarimon lantern carries lettering, including a donor's name, so draw it without the lettering.
