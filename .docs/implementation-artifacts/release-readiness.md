# Release readiness

**As of 2026-12-13, morning (DRAFT)**, `main` = `0f1a0f1`. Feature freeze: **Sunday 13 December at 17:00**. Submission: **Tuesday 15 December**. Compiled by Claude Code for Christian and Thomas from GitHub, the session logs and a test run on `0f1a0f1`; earlier states are in git history (`26461b3` for 6 December).

> **Draft.** The sections marked *(fill in after the merges)* are filled in on the final commit, after Thomas has merged the open PRs on Sunday. Every test number names the commit it was run on; numbers on the final commit are run again before the tag.

## What a player can do today (`main`)

| Part of the game | State |
|---|---|
| Start, intro, New journey, Continue journey after a reload (Story 6.1, autosave) | ✅ |
| Map with Natural Earth land shapes and a Europe inset, route sheet, travel, arrival card with the street drawings | ✅ (#184) |
| City day, Day complete, stamps, Passport and album | ✅ |
| Work in all eight cities: one question at a time, pay per right answer, the shift keeps going after a reload (Epic 5) | ✅ (#146, #168, #161, #181, #183) |
| Rank titles on the summary: Tourist (5 stamps), Globetrotter (6), Worldbound (7–8) | ✅ (5.3; Worldbound moved from 8 to 7 stamps in #189, see Balance) |
| Call home, Can't-continue, Journey summary, new journey after the end | ✅ |
| Online edition (GitHub Pages) | ✅ https://ibe160-2026.github.io/G113-rothe-storum/ |

**How the online edition works:** `.github/workflows/pages.yml` builds `main` after the same lint and tests as CI, and publishes it to GitHub Pages. The journey is saved in the browser (`localStorage`); nothing leaves the device, and every player starts their own journey. Tag `v1.0-core` (`6f904c9`, 10.12) marks the core with autosave and Pages, before Work.

## Stories

| Story | State | Waiting for |
|---|---|---|
| Epics 1–3 (1.1–1.7, 2.1–2.5, 3.1–3.3) | ✅ done | — |
| 4.1 Journey and balance tests, 4.2 e2e, 4.4 playtest and test report, 4.6 playtest build | ✅ done | — |
| 4.3 Accessibility pass | ✅ done on the branch | merge of #192: the Day complete fix, the UJ-1 VoiceOver pass (12.12) and the Passport pass (7a, 13.12, `66b5890`). The Work screens were checked in #191 (#166). |
| 4.5 README and repository check | 🟡 in progress | merge of #187. The README run by someone outside the team was done on 12.12: **AC1 not met** (Christian's assessment, see Tests). Still to do: the repository check on the final commit (AC2) |
| 5.1 Work rules, 5.2 trivia content (batch 1 and 2), 5.3 Work UI and rank titles | ✅ done | — |
| 6.1 Autosave and Continue journey | ✅ done | — |
| 6.2 Nomad, Epic 7 | ⬜ backlog | out of scope before submission (#140) |

## Open PRs on 13.12 morning

All have green CI. A trial merge of #187, #192, #193, #195 and #196 on top of `main` on 12.12 had no conflicts (see Tests). Reviewer for all: Thomas.

| PR | What | Closes | Merge order |
|---|---|---|---|
| #187 | the README run 12.12 (AC1 not met), Quick start in the README, the fresh-clone check | — | 1 |
| #192 | Day complete read twice by VoiceOver (fix and test); VoiceOver passes for UJ-1 and the Passport; spec 4.3 done | — | 2 |
| #193 | manual keyboard check and screenshots of out-of-days | #118 | 2 |
| #195 | "‹ Back" on a Passport opened from Day complete; #151 recorded as a known limitation | #194 | 2 |
| #196 | screenshot of the game in the README and an updated status line | — | 3 (after #187) |
| #185 | retrospective Epics 1–6 (draft) | — | review; Christian's own assessments still to come |
| #126 | reflection report, part 2 (draft) | — | in progress until Tuesday; the reflection is the group's own |

## Merged on 12.12

| PR | What | Merge commit |
|---|---|---|
| #170 (Thomas) | Thomas's manual check in Chrome on a Mac | `35dc13c` |
| #182 | Epic 5 context and quiz picture lessons | `0fd689c` |
| #183 | resumed shift without the earnings pill (#167) | `ca66189` |
| #184 | map with Natural Earth land shapes and a Europe inset (#160, #122) | `246dbbd` |
| #186 | two sight facts corrected (#172) | `6c99123` |
| #188 | outdated docs after Epic 5 (#163, #125) | `6660efc` |
| #189 | balance test with Work in all eight cities; Worldbound at 7 stamps (#148) | `a401cb9` |
| #191 | VoiceOver check of the Work screens (#166) | `5cdd7f2` |

**Cut:** nothing was cut from the plan for the freeze. #149 (the Start card of an ended journey) is not fixed and is listed as a known limitation.

**Schedule change:** the last merges were moved from Saturday evening (Stop 4) to Sunday 13.12 before the freeze. Christian's decision on 12.12 evening, recorded in `sprint-plan.md` (`38c910e`, #187); Thomas has not confirmed it yet.

## Merged on 13.12 *(fill in after the merges)*

| PR | Merge commit |
|---|---|
| | |

## Tests and results

| Where | Lint, types | Unit | E2e | Playtest e2e | Run by |
|---|---|---|---|---|---|
| `main` `0f1a0f1` | ok | 930/930 | 66 (local) | 16 | Claude, 13.12 morning |
| Trial merge of #187, #192, #193, #195 on `main` (12.12) | — | 930/930 | 66 | 16 | Claude, 12.12 |
| Quick start from a fresh clone (`c10d826`, macOS, Node 26.8.1, empty npm cache and Playwright folder) | — | 930/930 | 66 | — | Claude, 12.12; not a run by a person outside the team |
| README run by someone outside the team (`5cdd7f2`, Windows 11, Edge) | — | passed (count not noted) | 66 | — | the tester, 12.12, 45:38 on the stopwatch; **AC1 not met** (no `git clone` step in the README at the time, help needed after Install). Report: `.docs/test-report/readme-run-2026-12-12.md` (#187) |
| Final commit before the tag *(fill in after the merges)* | | | CI (with WebKit) | | |

**Mutation checks:** with the pay raised to €25 only the "8 stamps never arrive home" case fails, so the balance test guards the finding (12.12). Without `backTo="dayComplete"` two tests fail in #195 (12.12).

**Manual tests by people:** the playtest (2.12, Story 4.4); Thomas's check in Chrome on a Mac (#170); VoiceOver on Christian's iPhone (iOS 27.2.1, Safari): the Work screens (12.12, #191), UJ-1 (12.12, #192) and the Passport (13.12, #192); the keyboard check in Chrome (12.12, #193); double Back on Android (12.12, #151).

## Known limitations

These issues stay open after submission and are documented, not fixed:

| Issue | What |
|---|---|
| #151 | Two Backs with no tap in between leave the game: Chrome 158 on a Mac and Safari on iPhone (7.12), Chrome 158 on Android, a Samsung Galaxy S25 Ultra (12.12), and the two-finger Z in VoiceOver on iPhone (12.12). The browsers skip a history entry added without a tap; not worked around. Autosave (6.1) keeps the journey: "Continue journey" on Start. Recorded as a known limitation in #195; closed as not planned after that merge |
| #149 | the Start card of an ended journey reads like an ongoing one ("Welcome back", "Continue journey"); "New journey" starts a new one |
| #190 | the visible text is not part of the accessible name of the answer buttons and the passport strip (WCAG 2.5.3, voice control) |
| #119 | Story 2.4: two tests postponed from Story 3.2 |
| #165 | no Playwright e2e for a Work shift (UJ-3) with the first city |
| #180 | the UJ-3 test uses a TEST sequence for Tokyo, not the real question file |
| #175 | map labels are about 9.5 px on 320 px screens (NFR-5) |
| #144 | UX: how a city day gives a stamp is not clear (playtest) |
| #145 | UX: the goal of the game is not clear to everyone (playtest) |

Closed by the open PRs when merged: #118 (#193) and #194 (#195).

**Not tested:** Firefox. Safari on a real iPhone only by hand (the VoiceOver passes); the automated WebKit run is in CI only.

**Balance (#148, decided):** at €24 pay with Work in all eight cities, the most stamps a player can bring home is 7; the cheapest 8-stamp route is €45 short. Thomas approved option D: Worldbound is given at 7 stamps (`config.worldboundStamps`, #189, `a401cb9`).

## Steps to submission

| When | What | Who |
|---|---|---|
| Sun 13.12 before 17:00 | review and merge in the order above; `sprint-status.yaml` on `main` after each merge (4.3 → done after #192); feature freeze at 17:00 | Thomas |
| Sun 13.12 after the merges | this file and the README status filled in on the final commit | Christian, with Claude |
| Mon 14.12 | the repository check on the final commit (AC2); full test run; the release tag | both |
| Tue 15.12 | reflection report finished (the reflection is our own, #126); final logs; submit | both |

## AI contribution and human review

- Code, tests and documents were written by Claude Code (Opus 5.5) on the instructions of the person who owns the branch; every PR is reviewed by the other person before merge.
- Every automated test result in this file was run by Claude or CI, not by a person. The playtest (2.12), the README run (12.12) and the manual checks listed above were done by people, and their sheets are copied verbatim into the reports.
- Decisions about the game (for example #148) are made by Christian and Thomas; Claude proposes options and shows the evidence.
