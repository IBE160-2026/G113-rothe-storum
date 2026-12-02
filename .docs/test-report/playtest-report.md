# Playtest report (Story 4.4)

**Status:** template — **not run yet.** Fill in after the playtest (see `playtest-plan.md`). Players are P1–P5 only; no names, initials or phone models.

**Outcome:** (one line: SM-2 pass/fail, SM-2b pass/fail, the lever decision if any)

- Date:
- Build (commit hash, `git rev-parse --short HEAD`, clean `git status`):
- Playtest build: yes / no (tag `playtest-v1`, commit; the players played the playtest bundle of that commit)
- Method: digital (tag `playtest-v2`: consent, questions on the phone and the observation sheet on the laptop, `playtest-plan.md` → "Digital protocol") / part-1 build plus paper / paper only. Sessions finished on paper after a tooling fault:
- Answer source per player (phone / paper; `npm run playtest:report` prints it): 
- Facilitator / note-taker:
- Counting rules confirmed by (both, before the test): Thomas ☑ (2026-11-30, on #134) Christian ☑ (2026-11-29, on #109)
  - Renewed for the 2026-11-30 additions (the playtest-build row and the SM-2b sentence, Story 4.6): Thomas ☑ (2026-12-01, on #136) Christian ☑ (2026-12-01, approved the text in this PR)
  - Renewed for the digital test (SM-2b: the approved question asked unchanged, the player's own answer recorded on the phone; Q1 «Vet ikke» = not understood; a tooling fault is finished on paper and stays valid; `spec-4-6-digital-playtest.md`): Thomas ☑ (2026-12-02, approved the fixed #137 to Christian outside GitHub; his GitHub review still showed "changes requested" on `d154703` at merge) Christian ☑ (2026-12-02, on #137)
- Questions asked in: Norwegian, fixed wording in `playtest-plan.md` (approved by both, before the test): Thomas ☑ (2026-11-30, approved #131 on `402d9b5`; question 4 changed to his wording in `ad8156f`) Christian ☑ (2026-11-30, author of #131, incl. question 4 in the past tense)
  - Renewed for the 2026-11-30 additions (the two consent sentences, Story 4.6): Thomas ☑ (2026-12-01, on #136) Christian ☑ (2026-12-01, approved the text in this PR)
  - Renewed for the digital test's wording (the new consent sentence «Svarene dine …», the buttons on the phone, Q3 asked open first, answer recorded word for word; the list only to categorise afterwards, and the Q4 labels, `playtest-plan.md` → "Language"): Thomas ☑ (2026-12-02, approved the fixed #137 to Christian outside GitHub; his GitHub review still showed "changes requested" on `d154703` at merge) Christian ☑ (2026-12-02, on #137)
- Discarded sessions (and why):
- Phone check of the playtest build (2026-12-01, Christian, with Claude Code watching the laptop's record folder): iPhone, Vivaldi and Safari (private tab), build `95559b4`, home Wi-Fi. Laptop connected; the record arrived after every step and matched the journey; Export "Saved on the laptop ✓"; Delete and finish, then the intro showed for the next player. Finding: the Players row and record boxes on Export were too small to read on the phone (fixed in #136). Also checked the same day over the iPhone's own hotspot (build `efc9639`, laptop at `172.20.10.6`), with the hotspot phone also the playing phone (Vivaldi): Laptop connected, and the hand-over, two legs and a city day arrived. So the playtest can run on the hotspot alone if the campus network blocks traffic between devices. The campus network itself is not checked yet. All test records were deleted afterwards.
- Phone check of the digital build (2026-12-02, Christian, with Claude Code watching the laptop's record folder): iPhone, Vivaldi, build `a5652fd`, home Wi-Fi. Consent, «sett før?», a full journey (goal reached), Q1–Q4 including the Q2 legs, and the hand-back all arrived on the laptop; Export "Saved on the laptop ✓"; the laptop sheet saved the ticks at once, and `playtest:report` built a full P1 row from the record and the sheet. Finding: the phone must be on the same network as the laptop (the first attempt failed until it was). Vivaldi on iOS is recorded as browser "Other". All test records were deleted afterwards.
- Phone re-check after Thomas's review of #137 (2026-12-02, Christian, with Claude Code watching the laptop's record folder): iPhone, Vivaldi, home Wi-Fi, the two-step Q3. Q3a showed the open question alone with no list; the list came only after «Neste». The open answer arrived on the laptop word for word, before the ticks, and the report row showed it first («Nei» — the map). The hand-back and the sheet ticks arrived. All test records were deleted afterwards.

## Results

| Measure | Threshold | Result | Pass? |
|---|---|---|---|
| SM-2 finished without help | ≥ 4 of 5 | _ of 5 | |
| SM-2b answered yes (all 5 asked; "don't know" = no) | ≥ 3 of 5 | _ of 5 | |
| Reached the goal (reported, not a threshold) | — | _ of 5 | — |

## Players

| Player | Phone kind / browser | Finished? | Help given | Finished without help? | Where it stopped | Outcome | Stamps · days used · money left | Transport per leg | Actions not allowed | Q1 goal understood | SM-2b (word for word) | Q3 confusing | Q4 play again (1–5) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | | | | | | |
| P2 | | | | | | | | | | | | | |
| P3 | | | | | | | | | | | | | |
| P4 | | | | | | | | | | | | | |
| P5 | | | | | | | | | | | | | |

## Decision (§9.3, if SM-2b fails)

- Balance test with 21 days on the frozen commit: (result, commit hash, command from the plan)
- Decision: (21 days adopted / 30 days kept and slower routes tried), decided by:

## If SM-2 fails

- Screens where players stopped, with an issue each (after both have approved):
- New test date, with new players:

## Findings and issues

Bugs get an issue each; a UX problem gets one when at least 2 players met it. Issues are created only after both have approved this list (CLAUDE.md).

| Finding | Kind (bug / UX) | Players | Issue |
|---|---|---|---|
| | | | |

## Links

- Plan: `playtest-plan.md`
- FR → test map: `fr-test-map.md` (SM-2, SM-2b evidence)
- Balance test: `tests/balance/`
