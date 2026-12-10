# Playtest report (Story 4.4)

**Status:** run on 2026-12-02 (five players, digital method). Players are P1–P5 only; no names, initials or phone models.

**Outcome:** SM-2 **pass** (5 of 5 finished without help). SM-2b **fail** (1 of 5 answered yes). The §9.3 lever applies: the balance test with 21 days passes on the frozen commit; the decision is to **keep 30 days** as a documented deviation from Decision J (below). The playtest itself ran with 30 days; 21 days was only tried in the balance test.

- Date: 2026-12-02, evening (P1–P2 at one place, P3–P5 at two others; the laptop on the facilitator's phone hotspot throughout)
- Build (commit hash, `git rev-parse --short HEAD`, clean `git status`): `dd880d3` (the merge of #137), clean `git status` in a separate worktree at the tag
- Playtest build: yes, tag `playtest-v2` on `dd880d3`; every record carries `commit: dd880d3`
- Method: digital (tag `playtest-v2`: consent, questions on the phone and the observation sheet on the laptop, `playtest-plan.md` → "Digital protocol"), the same for all five. Sessions finished on paper after a tooling fault: none
- Whose phone: all five played on the facilitator's phone, not their own (the plan prefers own phones where possible). It was the simplest set-up, and the players preferred not to open an unfamiliar link on their own phones; the facilitator was also most comfortable keeping an unreleased test build, which could have a bug, off the players' phones and their personal data (Christian, 2026-12-06, after Thomas's review of #138).
- Answer source per player (phone / paper; `npm run playtest:report` prints it): P1 phone, P2 phone, P3 phone, P4 phone, P5 phone
- Facilitator / note-taker: Christian (both), with Claude Code watching the laptop's record folder
- Counting rules confirmed by (both, before the test): Thomas ☑ (2026-11-30, on #134) Christian ☑ (2026-11-29, on #109)
  - Renewed for the 2026-11-30 additions (the playtest-build row and the SM-2b sentence, Story 4.6): Thomas ☑ (2026-12-01, on #136) Christian ☑ (2026-12-01, approved the text in this PR)
  - Renewed for the digital test (SM-2b: the approved question asked unchanged, the player's own answer recorded on the phone; Q1 «Vet ikke» = not understood; a tooling fault is finished on paper and stays valid; `spec-4-6-digital-playtest.md`): Thomas ☑ (2026-12-02, approved the fixed #137 to Christian outside GitHub; his GitHub review still showed "changes requested" on `d154703` at merge. Confirmed on GitHub on 2026-12-06: [approval on `05424ac`](https://github.com/IBE160-2026/G113-rothe-storum/pull/137#pullrequestreview-6212674026)) Christian ☑ (2026-12-02, on #137)
- Questions asked in: Norwegian, fixed wording in `playtest-plan.md` (approved by both, before the test): Thomas ☑ (2026-11-30, approved #131 on `402d9b5`; question 4 changed to his wording in `ad8156f`) Christian ☑ (2026-11-30, author of #131, incl. question 4 in the past tense)
  - Renewed for the 2026-11-30 additions (the two consent sentences, Story 4.6): Thomas ☑ (2026-12-01, on #136) Christian ☑ (2026-12-01, approved the text in this PR)
  - Renewed for the digital test's wording (the new consent sentence «Svarene dine …», the buttons on the phone, Q3 asked open first, answer recorded word for word; the list only to categorise afterwards, and the Q4 labels, `playtest-plan.md` → "Language"): Thomas ☑ (2026-12-02, approved the fixed #137 to Christian outside GitHub; his GitHub review still showed "changes requested" on `d154703` at merge. Confirmed on GitHub on 2026-12-06: [approval on `05424ac`](https://github.com/IBE160-2026/G113-rothe-storum/pull/137#pullrequestreview-6212674026)) Christian ☑ (2026-12-02, on #137)
- Discarded sessions (and why): none. Excluded (no consent or seen before): none. Before P1, an old test session from the 2026-12-01 hotspot check (build `efc9639`) was still stored in the phone's normal tab and was sent again; it was not a player, it was deleted from the laptop, and all five players ran in a fresh private tab.
- Phone check of the playtest build (2026-12-01, Christian, with Claude Code watching the laptop's record folder): iPhone, Vivaldi and Safari (private tab), build `95559b4`, home Wi-Fi. Laptop connected; the record arrived after every step and matched the journey; Export "Saved on the laptop ✓"; Delete and finish, then the intro showed for the next player. Finding: the Players row and record boxes on Export were too small to read on the phone (fixed in #136). Also checked the same day over the iPhone's own hotspot (build `efc9639`, laptop at `172.20.10.6`), with the hotspot phone also the playing phone (Vivaldi): Laptop connected, and the hand-over, two legs and a city day arrived. So the playtest can run on the hotspot alone if the campus network blocks traffic between devices. The campus network itself is not checked yet. All test records were deleted afterwards.
- Phone check of the digital build (2026-12-02, Christian, with Claude Code watching the laptop's record folder): iPhone, Vivaldi, build `a5652fd`, home Wi-Fi. Consent, «sett før?», a full journey (goal reached), Q1–Q4 including the Q2 legs, and the hand-back all arrived on the laptop; Export "Saved on the laptop ✓"; the laptop sheet saved the ticks at once, and `playtest:report` built a full P1 row from the record and the sheet. Finding: the phone must be on the same network as the laptop (the first attempt failed until it was). Vivaldi on iOS is recorded as browser "Other". All test records were deleted afterwards.
- Phone re-check after Thomas's review of #137 (2026-12-02, Christian, with Claude Code watching the laptop's record folder): iPhone, Vivaldi, home Wi-Fi, the two-step Q3. Q3a showed the open question alone with no list; the list came only after «Neste». The open answer arrived on the laptop word for word, before the ticks, and the report row showed it first («Nei» — the map). The hand-back and the sheet ticks arrived. All test records were deleted afterwards.

## Results

| Measure | Threshold | Result | Pass? |
|---|---|---|---|
| SM-2 finished without help | ≥ 4 of 5 | 5 of 5 | pass |
| SM-2b answered yes (all 5 asked; "don't know" = no) | ≥ 3 of 5 | 1 of 5 | **fail** |
| Reached the goal (reported, not a threshold) | — | 2 of 5 | — |

## Players

The rows come from `npm run playtest:report` (the phone record merged with the laptop sheet). The free text was checked for names before quoting; there were none. Vivaldi on iOS is recorded as browser "Other" and is written as Vivaldi here. "Q1 goal understood" quotes the answer. Judged by Christian (2026-12-02, on #138; Thomas to confirm): P1 no, P2 no, P3 no, P4 partly (planning within money and time, but not the 5 stamps), P5 yes (5 stamps, within budget, home). So 1 of 5 understood the goal fully, 1 partly.

| Player | Phone kind / browser | Finished? | Help given | Finished without help? | Where it stopped | Outcome | Stamps · days used · money left | Transport per leg | Actions not allowed | Q1 goal understood | SM-2b (word for word) | Q3 confusing | Q4 play again (1–5) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | iPhone / Vivaldi (facilitator's phone) | yes | none | yes | — | home, goal not reached | 2 · 7 · €654 | Bergen → Copenhagen train; Copenhagen → Paris train; Paris → Rome train; Rome → London plane; London → Bergen plane | none recorded | «Bli kjent med byer i europa» | yes; Bergen → Copenhagen train | «Synes det gikk greit» — travel choices (price and days), the money, the days | 4 |
| P2 | iPhone / Vivaldi (facilitator's phone) | yes | none | yes | — | home, goal not reached | 0 · 4 · €1360 | Bergen → Copenhagen bus; Copenhagen → Bergen bus | none recorded | «Beslutsomhet og standhaftighet» | no | «Poenget» — travel choices (price and days) | 1 |
| P3 | iPhone / Vivaldi (facilitator's phone) | yes | none | yes | — | called home, goal not reached | 3 · 16 · €98 | Bergen → Copenhagen bus; Copenhagen → Istanbul plane; Istanbul → Tokyo plane; Tokyo → Sydney plane; call home | none recorded | «Kan være mange ting. Geografi, lære om kjente severdigheter og økonomi» | don't know (= no) | «Nei, men litt forvirrende når man ikke vet meningen med spillet» — travel choices (price and days), the money, the city day | 1 |
| P4 | iPhone / Vivaldi (facilitator's phone) | yes | none | yes | — | goal reached | 5 · 16 · €455 | Bergen → Copenhagen bus; Copenhagen → Istanbul plane; Istanbul → Rome bus; Rome → Paris bus; Paris → London bus; London → Bergen plane | none recorded | «Planlegging og måloppnåelse innenfor gitte begrensninger (økonomi og tid)» | don't know (= no) | «Nei.» — travel choices (price and days), the money, the days | 4 |
| P5 | iPhone / Vivaldi (facilitator's phone) | yes | none | yes | — | goal reached | 5 · 17 · €235 | Bergen → Copenhagen bus; Copenhagen → Istanbul plane; Istanbul → Rome bus; Rome → Paris train; Paris → London train; London → Copenhagen plane; Copenhagen → Bergen bus | none recorded | «Å reise flest steder, få passet påskrevet 5 ganger, alt innenfor budsjettet. reise hjem?» | no | «Nei» — travel choices (price and days), the money, the days, the city day, the stamps | 1 |

## Decision (§9.3, if SM-2b fails)

- Balance test with 21 days on the frozen commit: **4 of 4 pass** on `dd880d3` (tag `playtest-v2`), 2026-12-02, with `"totalDays": 21` set in `content/config.json` (not committed), `npx vitest run tests/balance`, then `git checkout -- content/config.json`. The same run with the committed 30 days: 4 of 4 pass. For the decision: the three players who travelled far used 16, 16 and 17 of the 30 days (P3, P4, P5), so with 30 days none of them felt short of time.
- Decision: **30 days kept**, a documented deviation from Decision J (§9.3 says to adopt 21 days when SM-3 holds). Proposed by Christian in the final-week plan (#140), approved by Thomas on 2026-12-06 (#140 review, #142). Reasons given there: Work gives the spare days a price, and switching to 21 days would mean rewriting many scripted test journeys days before the freeze. The SM-2b finding stays open: the core does not fix it, and whether Work changes it is a hypothesis that has not been measured. The PRD (§9.3, Decision J) is updated through #142 (Christian). "Slower routes" were not tried.

## If SM-2 fails

- Not applicable: SM-2 passed (5 of 5).

## Findings and issues

Bugs get an issue each; a UX problem gets one when at least 2 players met it. Issues are created only after both have approved this list (CLAUDE.md).

| Finding | Kind (bug / UX) | Players | Issue |
|---|---|---|---|
| How a city day gives stamps is not clear; the city is hard to read after a visit | UX | P1 (understood it only by the third city), P2 (never tried a city day), P3 (could not read the city after a visit); P3 and P5 also ticked «Bydagen» in Q3 | #144 (approved by Christian 2026-12-02 and Thomas on #138) |
| The goal is not clear to everyone (Q1 answers are vague for P1, P2 and P3; P3: «litt forvirrende når man ikke vet meningen med spillet») | UX | P1, P2, P3 | #145 (approved by Christian 2026-12-02 and Thomas on #138) |
| The clock is not felt: 4 of 5 did not choose a faster, dearer route because of the days (SM-2b), and the far travellers used only 16–17 of 30 days | UX (balance) | P2, P3, P4, P5 | handled by the §9.3 decision, no separate issue |
| Low wish to play again: Q4 = 1 for three players | UX | P2, P3, P5 | reported only (follows from the two findings above) |
| Q3b: after the open answer «Nei», three players still ticked several categories (P4 three, P5 five), so the ticks read as "what the game was about", not "what was confusing". The open answer is the reliable one; the ticks are not counted as confusion | tooling (the question flow) | P1, P3, P4, P5 | no issue (note for a later test) |
| Tooling: an old session from the day before was still stored in the phone's normal tab; the facilitator used a fresh private tab | tooling | — | no issue |
| Tooling: the hand-back reached the laptop late when Delete and finish was tapped straight after it (P1, P3); no data was lost | tooling | P1, P3 | no issue |
| Tooling: the sheet's "bugs or layout" box was ticked with «No» / «none» as the note when there was no bug (P1–P3); read as no bug | tooling (sheet wording) | P1, P2, P3 | no issue |

## Links

- Plan: `playtest-plan.md`
- FR → test map: `fr-test-map.md` (SM-2, SM-2b evidence)
- Balance test: `tests/balance/`
