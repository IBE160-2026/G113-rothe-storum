# Release readiness — core (Epics 1–4)

**As of 2026-11-30, late evening**, `main` = `a52157b` (#114, #133, #124, #132 and #112 merged today; CI green; only logs since `bbab6d8`). Compiled by Claude Code for Thomas from GitHub (PR states, reviews, CI) and scratch runs (not pushed). This is a snapshot; it is brought up to date once more right before #102 is merged. Code freeze: Sunday 13 December; submission: Tuesday 15 December. **Planned human playtest:** 3–5 December; everything it needs is on `main` (#109, #131).

## What a player can do today

| Part of the game | On `main` | Only on a PR branch |
|---|---|---|
| Start, intro, New journey | ✅ | — |
| Map, route sheet, travel, arrival card | ✅ (with the street drawings, #112) | — |
| City day, Day complete, earning stamps | ✅ (#91) | — |
| Passport and album | ✅ (#124) | — |
| Call home, Can't-continue | ✅ (#114) | — |
| Journey summary | ✅ (#101, merged 29.11) | — |
| Goal reached | ✅ (UJ-1 to the summary in e2e on CI) | — |
| New journey after the end | ✅ (from the summary and its reduced menu) | — |

**`main` has the whole core** (start → travel → arrival → city days → stamps → Passport and album → Call home / Can't-continue → Journey summary → new journey). No human playtest has been run.

## Stories

| Story | State | Where | Waiting for |
|---|---|---|---|
| 1.1–1.7, 2.1, 2.2, 2.4, 3.1, 3.3, 4.1, 4.2, 4.4 (plan); #92 (`daysUsedAfter`), #104 (process) | ✅ merged | `main` (#101, #108, #111, #127, #91, #95, #105, #109 on 29.11) | — |
| 2.3 Arrival card | ✅ merged (#83, street drawings #112 `549bc3a`, approved by Thomas on `e5a2539`); the recognisable street motifs accepted as a documented deviation (#106) | `main` | — |
| 2.5 Passport and album | ✅ merged (#124 `c2b11db`, approved by Thomas on `d30fd84`) | `main` | — |
| 3.2 Call home and Can't-continue | ✅ merged (#114 `9b67279`); the 1-day spoken label (#117) merged (#133 `34cb924`) | `main` | — |
| 4.3 Accessibility pass | ✅ #96, #98, #99, #103, #107, #110, #127, #105, #133, #132 (`3661fba`) and the Can't-continue headline merged | `main` | — |
| 4.4 Playtest | 🟡 plan, counting rules, report template (#109) and the Norwegian wording (#131) merged; both have ticked the counting rules and the wording (#134, #102); recruitment message drafted (#102). **No human playtest has been run** | `main`; #134, #102 | the human steps below; five players, 3–5 December |
| 4.5 README and repository | 🟡 README complete for this stage; fresh-clone check on 30.11 (602 unit, 55 e2e, about 2.5 min); repository check done (below) | #102 (Thomas) | Christian's review; a run by someone outside the team (AC1) |

## Trial integration of everything (2026-11-29, scratch, not pushed)

`main` (`9418196`) + #108 + #111 + #112 + #101 + #91 (`b2b0d5e`) + #105 + #95 + #114 (`0438ba8`) + #124 (`a4bf517`) + #127, with the conflicts resolved as in the handoff on #114:
- lint and typecheck clean, `npm test` **598/598**, build ok
- `PW_CHANNEL=chrome npx playwright test` **46/46** (local Chrome)

**Played through the real UI** (e2e, 375 × 812, also at 1280 × 800 for the journeys):
- travel and arrival;
- City day with sights and spending;
- stamps, Passport and album;
- Call home (offered, Not now, confirmed);
- Can't-continue (out of days, stranded);
- goal reached (UJ-1 with the full summary);
- home early;
- out of days;
- out of money in Rome (UJ-2 through Call home to "Almost there.", 3 stamps, 17 days, €20, "Called home");
- New journey after the end;
- browser Back, Esc, ×, scrim and keyboard only.

**Conflicts found:**
- **The real ones:** `App.tsx` (#91 with #101, then #114, then #124), `MapScreen.tsx`, `MenuSheet.tsx`, `copy.ts`.
- **Silent ones, caught by `tsc` and the tests:**
  - `Icon.tsx` defines `compass` and `info` twice (#101 and #124);
  - `EXPECTED_ROWS` needs FR-1 9, FR-8 12 and FR-9 7;
  - one test in #124 expects no menu after the end, against 3.3 D5;
  - four tests in #95 expect the temporary end screen.

None of these is a product defect.

**Accessibility of the new screens at 320 px with 200 % text** (light and dark):
- Call home, the summary, the reduced menu and Passport (both tabs): no sideways scroll.
- Can't-continue: the headline is 326 px of 320 (#114, Christian).
- Day complete: fixed in #91 (`b2b0d5e`).
- Route sheet and chips: fixed in #127.

## Recommended merge order

1. **#134** (Christian's ticks in `playtest-report.md`): reviewed by Thomas (no blocking findings, 30.11); formal approval after Thomas confirms `4c85ba5`. #102 contains its commit, so either order merges cleanly.
2. **#102**: Christian's review. It holds Thomas's ticks and the recruitment message, so it should be on `main` before the first session.

## Before the first playtest session

| Step | State | Evidence or who |
|---|---|---|
| The core on `main` (2.4, 3.2, 3.3; 2.5 nice to have) | ✅ | #91, #114, #101, #124 merged |
| `npm ci`, lint, types, `npm test`, build and e2e green on `main` | ✅ | `bbab6d8`: 602 unit, 55 e2e (local Chrome); CI 59 e2e with WebKit (run 46494780049); fresh clone of #102 `2812fdc` (code of `a52157b`): the same. Run by Claude Code |
| The preview build answers on the local network | ✅ | `bbab6d8`: `npm run preview -- --host --port 4173 --strictPort`, `http://<laptop-ip>:4173` answered 200 from another address on the Mac. Not a phone |
| Balance test, 30 and 21 days (the §9.3 lever ready) | ✅ on `bbab6d8` | 4/4 both, run by Claude Code; rerun on the frozen commit if it differs |
| Counting rules confirmed (`playtest-report.md`) | ✅ | Christian ☑ (#109, #134); Thomas ☑ (#134 review, 30.11; tick in #102) |
| Norwegian wording approved | ✅ | Christian ☑ (#131, #134); Thomas ☑ (APPROVE of #131 on `402d9b5`, his question 4 wording in `ad8156f`) |
| Freeze the commit, write it on every sheet | ☐ | both |
| Open the test page from one phone the day before, on the playtest network (hotspot as fallback) | ☐ | facilitator |
| The recruitment message | 🟡 drafted | in `playtest-plan.md` (#102); both approve, fill in times and place, then send |
| Five first-time players, a facilitator and a note-taker, time and place | ☐ | both |

## After the playtest: to code freeze (Sun 13 Dec) and submission (Tue 15 Dec)

From the sprint plan and the acceptance criteria of 4.4 and 4.5. None of this can be done before the playtest.

| Step | Who |
|---|---|
| Fill in `playtest-report.md` the same day; SM-2 and SM-2b against the thresholds | facilitator, both |
| If SM-2b fails: the §9.3 lever (balance test with 21 days on the frozen commit) and the decision logged | both |
| Findings: one issue per bug, one per UX problem seen with at least 2 players, after both approve the list | both |
| Fixes for those issues, then code freeze on 13 December | owner of each area |
| The README run by someone outside the team, in under 10 minutes; any gap fixed (4.5 AC1) | both |
| Repository check again on the final commit (no secrets, build output or `node_modules`; credits) | both |
| Reflection report (#126) | Christian (draft), both |
| Final logs, `sprint-status.yaml` on `main`, tag the release, submit | both |

**Repository check on 30.11 (#102 `2812fdc`, Claude Code):** no tracked `node_modules`, `dist` or `.env`; no keys or tokens found by a pattern search; every sight and street photo that needs attribution is credited (README, `public/assets/streets/README.md`); `technology.md` is labelled as an external reference.

## Tests and results (2026-11-29 and 30)

| Where | Lint, types | Unit | Build | E2e |
|---|---|---|---|---|
| `main` `d0201cb` (fresh clone, README only, 75 s) | ok | 519 | ok | 20 |
| `main` `0be3f31` (#91, #95, #105, #109 in) | CI green | — | ok | CI e2e job green (Chromium + WebKit) |
| #91 `af49f3c` | ok | 539 | ok | 22; CI green |
| #105 `79d135a` | ok | 542 | ok | 22; CI green |
| #95 `fc33ad3` | ok | 541 | ok | 41 local; **45 on CI** (with WebKit) |
| #114, #124 (Christian's heads, 28.11) | ok | 532, 538 | ok | 18, 20 |
| Trial integration of all (scratch, 29.11 afternoon) | ok | 598 | ok | 46 |
| `main` `bbab6d8` (30.11, everything merged; scratch worktree) | ok | 602 (+ balance 4/4 at 30 and 21 days) | ok | 55 local; **59 on CI** (with WebKit) |
| Fresh clone of #102 `2812fdc` (code of `main` `a52157b`), README steps only, 152 s | ok | 602 | ok | 55 |

**Flaky once:** `tests/rules/callHome.test.ts` ("query and apply agree") timed out once under full load and passed alone (22/22). This is the same pattern as the earlier `travelPreview` timeout. Reported to Christian.

## Known limitations

- **Not tested:** Firefox; Safari on a real iPhone (WebKit runs on Linux in CI only); a screen reader by a person (VoiceOver); the README by someone outside the team.
- **At 320 px with 200 % text** some long words are broken inside a word (`overflow-wrap`, #110): "Da y" in the day chip, "COPENH AGEN" on a Polaroid. They stay readable, with no sideways scroll. Not changed before the playtest.
- **Open UX questions:**
  - Day complete is skipped when a city day ends the journey (spec 2.4);
  - there is no copy for "you already picked 2 sights";
  - "Money's tight" is not built.
- **Not in scope:** Epics 5–7.

## AI contribution and human review

- Code, tests and documents on Thomas's branches were written by Claude Code (Opus 5.5) on Thomas's instructions, and on Christian's branches by Claude Code on Christian's.
- Every PR is reviewed by the other person before merge. Reviews written with AI help say so; a formal approval names who decided.
- Every test result in this file was run by Claude, not by a person. No human playtest has been run.
- **Formal reviews by Thomas on 30.11** (technical check by Claude Code, decision by Thomas): APPROVE #114 `3c828be`, #128 `d87f2e2`, #129 `2549c11`, #131 `402d9b5`; REQUEST_CHANGES #112 `af68219` (WebKit performance). #124 `5e85824`: reviewed, approval after `main` with #114 is merged in and verified.
- **Proposed UX decisions (Thomas, 30.11, since confirmed):** #120 Passport copy as in the approved spec ("0 to go" as a follow-up); #121 shortened Album fact accepted (full text in the Polaroid sheet); #116 both texts accepted; #122 a follow-up visual defect, not a playtest blocker; #117 the 1-day screen-reader label fixed before delivery (done: merged in #133); #52 no change to the illustration strategy before the playtest.
- **Decided on 30.11 evening:** Thomas approved Decisions O and P (#130), #124 (`d30fd84`) and #112 (`e5a2539`), and accepted the recognisable street motifs as a documented deviation (#106). Christian merged #112 and #132.
- **Review of #134 on `4c85ba5`** (30.11, COMMENT by Thomas, technical check by Claude Code): no blocking findings; the formal approval waits for Thomas's confirmation of that commit.
- **Decided on 30.11 late evening:** Thomas confirmed the counting rules as written in `playtest-plan.md` (#134 review).
- **#134 approved** by Thomas on `4c85ba5` (30.11).
- **#135 (Story 4.6 playtest build, Christian), decided by Thomas on 30.11:** the package is accepted with five clarifications (the paper protocol stays authoritative and sufficient; players use their own phones where possible; only a recording or export failure can justify repeating an attempt, game failures stay in the results; no claim of anonymity; no-go on paper if not merged and checked on a real phone by 2 December). Changes requested on `2726a07` to match them. **The paper playtest goes ahead regardless of #135.** **Merged 01.12** (`67c59ca`, after Thomas approved `f5c9ec0`). Part 1 of the build is #136 (in review). Go/no-go for the build: merged and checked on a real phone by Wed 2 December, otherwise paper.
- **Decisions still open:** both: approve the recruitment message and freeze the playtest commit.
