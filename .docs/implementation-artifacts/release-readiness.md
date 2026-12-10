# Release readiness

**As of 2026-12-06, late evening**, `main` = `26461b3` (CI green; #138, #139 and #140 merged). Since 30.11: #134, #102, #135, #136 and #137 merged (the optional playtest build, Story 4.6); the human playtest ran on 2 December (#138); the final-week plan (#140) approved by Thomas with changes and merged. Compiled by Claude Code for Thomas from GitHub. Code freeze: Sunday 13 December; submission: Tuesday 15 December.

## Final week (plan #140, approved by Thomas with changes on 6.12)

| Priority | What | Who | State |
|---|---|---|---|
| 1 | Close Epic 4: 4.3 VoiceOver pass by a person, 4.4 deviation documented, 4.5 outside README run | Thomas (4.3), Christian (#142), both (4.5) | open |
| 2 | Autosave (6.1) and the core online (GitHub Pages, #141); tag `v1.0-core` only when its checks pass | Christian | not started; Pages not verified |
| 3 | Work batch 1 (Copenhagen, Paris, London, Rome): 5.1 rules (Thomas), 5.2 content and 5.3 quiz screen (Christian) | both | 5.1 spec in review |
| — | Work batch 2 | — | **out of scope** before submission (Thomas, #140) |
| 4 | Documentation, retrospective, reflection report (#126), submission | both | reflection report is a draft; whether AI help is allowed for it is not yet clarified with the course |

**Before submission (from the sprint plan, 4.4 and 4.5):** the report merged (#138); the findings' two UX issues created (#144, #145); the README run by someone outside the team in under 10 minutes; the repository check on the final commit; final logs and `sprint-status.yaml` on `main`; the release tag; submit.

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

**`main` has the whole core** (start → travel → arrival → city days → stamps → Passport and album → Call home / Can't-continue → Journey summary → new journey). The human playtest ran on 2 December with five players (#138).

## Stories

| Story | State | Where | Waiting for |
|---|---|---|---|
| 1.1–1.7, 2.1, 2.2, 2.4, 3.1, 3.3, 4.1, 4.2, 4.4 (plan); #92 (`daysUsedAfter`), #104 (process) | ✅ merged | `main` (#101, #108, #111, #127, #91, #95, #105, #109 on 29.11) | — |
| 2.3 Arrival card | ✅ merged (#83, street drawings #112 `549bc3a`, approved by Thomas on `e5a2539`); the recognisable street motifs accepted as a documented deviation (#106) | `main` | — |
| 2.5 Passport and album | ✅ merged (#124 `c2b11db`, approved by Thomas on `d30fd84`) | `main` | — |
| 3.2 Call home and Can't-continue | ✅ merged (#114 `9b67279`); the 1-day spoken label (#117) merged (#133 `34cb924`) | `main` | — |
| 4.3 Accessibility pass | ✅ #96, #98, #99, #103, #107, #110, #127, #105, #133, #132 (`3661fba`) and the Can't-continue headline merged | `main` | — |
| 4.2 End-to-end tests | ✅ code since #114; the close-out of the spec approved (#139 `5131865`) | `main` | — |
| 4.4 Playtest | 🟡 run 2.12, five players, digital method on tag `playtest-v2` (`dd880d3`): **SM-2 pass** (5 of 5 without help), **SM-2b fail** (1 of 5), goal reached 2 of 5. Report merged (#138). §9.3: **30 days kept** as a documented deviation from Decision J (Thomas, #140 and #142, 6.12); 21 days was not used in the test | `main` | the deviation written into the PRD (#142, Christian) |
| 4.5 README and repository | 🟡 README merged (#102); fresh-clone check on 30.11 (602 unit, 55 e2e, about 2.5 min) | `main` | a run by someone outside the team (AC1); the repository check again on the final commit |
| 4.6 Playtest build (optional) | ✅ merged (#136, #137); used for all five players | `main` | Christian sets `done` on `main` |
| 5.1 Work rules (Thomas) | 🟡 spec approved with changes by Christian (#143); the changes made in the spec and the code (#146: one answer at a time, per-city question files; 744 unit, 57 e2e, 16 playtest e2e; no destination has work until 5.2 adds content); batch 1 is conditional behind `v1.0-core` (#140) | #143, #146 | Christian's re-check of point 1 and review of #146 (Mon 7.12) |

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
| Fresh clone of `main` `26461b3` (6.12, with the playtest build), README steps only, 142 s | ok | 684 | ok | 57 |
| #146 Story 5.1 after Christian's review (`b073a2f`, worktree) | ok | 744 | ok | 57; playtest e2e 16 |

**Flaky once:** `tests/rules/callHome.test.ts` ("query and apply agree") timed out once under full load and passed alone (22/22). This is the same pattern as the earlier `travelPreview` timeout. Reported to Christian.

## Known limitations

- **Not tested:** Firefox; Safari on a real iPhone (WebKit runs on Linux in CI only); a screen reader by a person (VoiceOver); the README by someone outside the team.
- **At 320 px with 200 % text** some long words are broken inside a word (`overflow-wrap`, #110): "Da y" in the day chip, "COPENH AGEN" on a Polaroid. They stay readable, with no sideways scroll. Not changed before the playtest.
- **Open UX questions:**
  - Day complete is skipped when a city day ends the journey (spec 2.4);
  - there is no copy for "you already picked 2 sights";
  - "Money's tight" is not built.
- **Not in scope before submission** (#140): Work batch 2 (Istanbul, New York, Tokyo, Sydney), Nomad (6.2), Epic 7. Work batch 1 (5.1–5.3) is conditional behind `v1.0-core`.

## AI contribution and human review

- Code, tests and documents on Thomas's branches were written by Claude Code (Opus 5.5) on Thomas's instructions, and on Christian's branches by Claude Code on Christian's.
- Every PR is reviewed by the other person before merge. Reviews written with AI help say so; a formal approval names who decided.
- Every test result in this file was run by Claude, not by a person. The human playtest (2.12) was run by Christian as facilitator and note-taker (#138).
- **Formal reviews by Thomas on 30.11** (technical check by Claude Code, decision by Thomas): APPROVE #114 `3c828be`, #128 `d87f2e2`, #129 `2549c11`, #131 `402d9b5`; REQUEST_CHANGES #112 `af68219` (WebKit performance). #124 `5e85824`: reviewed, approval after `main` with #114 is merged in and verified.
- **Proposed UX decisions (Thomas, 30.11, since confirmed):** #120 Passport copy as in the approved spec ("0 to go" as a follow-up); #121 shortened Album fact accepted (full text in the Polaroid sheet); #116 both texts accepted; #122 a follow-up visual defect, not a playtest blocker; #117 the 1-day screen-reader label fixed before delivery (done: merged in #133); #52 no change to the illustration strategy before the playtest.
- **Decided on 30.11 evening:** Thomas approved Decisions O and P (#130), #124 (`d30fd84`) and #112 (`e5a2539`), and accepted the recognisable street motifs as a documented deviation (#106). Christian merged #112 and #132.
- **Review of #134 on `4c85ba5`** (30.11, COMMENT by Thomas, technical check by Claude Code): no blocking findings; the formal approval waits for Thomas's confirmation of that commit.
- **Decided on 30.11 late evening:** Thomas confirmed the counting rules as written in `playtest-plan.md` (#134 review).
- **#134 approved** by Thomas on `4c85ba5` (30.11).
- **#135 (Story 4.6 playtest build, Christian), decided by Thomas on 30.11:** the package is accepted with five clarifications (the paper protocol stays authoritative and sufficient; players use their own phones where possible; only a recording or export failure can justify repeating an attempt, game failures stay in the results; no claim of anonymity; no-go on paper if not merged and checked on a real phone by 2 December). Changes requested on `2726a07` to match them. **The paper playtest goes ahead regardless of #135.** **Merged 01.12** (`67c59ca`, after Thomas approved `f5c9ec0`). Part 1 of the build is #136 (in review). Go/no-go for the build: merged and checked on a real phone by Wed 2 December, otherwise paper.
- **Decisions still open:** both: approve the recruitment message and freeze the playtest commit.
