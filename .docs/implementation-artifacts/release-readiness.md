# Release readiness

**As of 2026-12-12, morning (DRAFT)**, `main` = `850ddda`. Feature freeze: **Sunday 13 December at 17:00**. Submission: **Tuesday 15 December**. Compiled by Claude Code for Christian and Thomas from GitHub and the session logs; the state on 6 December is in git history (`26461b3`).

> **Draft.** The sections marked *(fill in Sunday)* are updated after tonight's merges and the README run on Sunday. Every test number names the commit it was run on; numbers on the final commit are run again before the tag.

## What a player can do today (`main`)

| Part of the game | State |
|---|---|
| Start, intro, New journey, Continue journey after a reload (Story 6.1, autosave) | ✅ |
| Map, route sheet, travel, arrival card with the street drawings | ✅ |
| City day, Day complete, stamps, Passport and album | ✅ |
| Work in all eight cities: one question at a time, pay per right answer, the shift keeps going after a reload (Epic 5) | ✅ (#146, #168, #161, #181) |
| Rank titles on the summary (Tourist / Globetrotter / Worldbound) | ✅ (5.3); the Worldbound threshold depends on #148 |
| Call home, Can't-continue, Journey summary, new journey after the end | ✅ |
| Online edition (GitHub Pages) | ✅ https://ibe160-2026.github.io/G113-rothe-storum/ |

**How the online edition works:** `.github/workflows/pages.yml` builds `main` after the same lint and tests as CI, and publishes it to GitHub Pages. The journey is saved in the browser (`localStorage`); nothing leaves the device. Tag `v1.0-core` (`6f904c9`, 10.12) marks the core with autosave and Pages, before Work.

## Stories

| Story | State | Waiting for |
|---|---|---|
| Epics 1–3 (1.1–1.7, 2.1–2.5, 3.1–3.3) | ✅ done | — |
| 4.1 Journey and balance tests, 4.2 e2e, 4.6 playtest build | ✅ done | — |
| 4.3 Accessibility pass | 🟡 in progress | a VoiceOver pass by a person (#166 for the Work screens) |
| 4.4 Playtest and test report | 🟡 in progress | report merged (#138); 30 days kept as a documented deviation (Decision R) |
| 4.5 README and repository check | 🟡 in progress | the run by someone outside the team, Sunday before the freeze (#187, observation template); the repository check on the final commit |
| 5.1 Work rules, 5.2 trivia content (batch 1 and 2), 5.3 Work UI and rank titles | ✅ done | — |
| 6.1 Autosave and Continue journey | ✅ done | — |
| 6.2 Nomad, Epic 7 | ⬜ backlog | out of scope before submission (#140) |

## Open PRs on 12.12 morning

| PR | What | Closes | State *(fill in tonight)* |
|---|---|---|---|
| #148 branch `gh-148-balance-work` | balance test with Work in all eight cities; finding: 8 stamps cannot be reached at €24, 7 can | #148 | waiting for Thomas: yes/no to option D (Worldbound at 7 stamps) |
| #184 | map with Natural Earth land shapes and a Europe inset | #160, #122 | review |
| #183 | resumed shift without the earnings pill | #167 | review |
| #186 | two sight facts corrected (Colosseum, Empire State Building) | #172 | review |
| #188 | outdated docs after Epic 5 | #163, #125 | review |
| #182 | Epic 5 context and quiz picture lessons | — | review |
| #170 (Thomas) | Thomas's manual check in Chrome on Mac | — | review |
| #185 | retrospective Epics 1–6 (draft) | — | review |
| #187 | observation template for the README run | — | review |
| #126 | reflection report (draft) | — | in progress until Tuesday |

## Merged and cut tonight *(fill in Sat 12.12 evening)*

| PR / item | Merged (commit) or cut | Why cut, and where it is documented |
|---|---|---|
| | | |

## Tests and results

| Where | Lint, types | Unit | E2e | Playtest e2e | Run by |
|---|---|---|---|---|---|
| `gh-148-balance-work` (`39edc48`) | ok | 890 (balance 8/8) | 64 (Chromium + desktop, local) | 16 | Claude, 12.12 |
| `gh-172-sight-facts` (#186) | ok | 887 (content 157) | CI green | — | Claude and CI, 12.12 |
| Final commit before the tag *(fill in Sunday)* | | | CI (with WebKit) | | |
| README run by someone outside the team *(fill in Sunday)* | — | — | — | — | the tester; observed by one of us |

**Mutation check of the balance test (12.12):** with the pay raised to €25 only the "8 stamps never arrive home" case fails, so the test does guard the finding.

## Known limitations

These issues stay open after submission and are documented, not fixed:

| Issue | What |
|---|---|
| #166 | VoiceOver on the Work screens not checked by a person |
| #151 | Two Backs with no tap in between leave the game: Chrome 158 on a Mac and Safari on iPhone (7.12), and Chrome 158 on Android, a Samsung Galaxy S25 Ultra (12.12, README run, #187). The browsers skip a history entry added without a tap; not worked around. Autosave (6.1) keeps the journey: "Continue journey" on Start. Closed as a known limitation |
| #118 | Story 3.2: manual keyboard check and screenshot of out-of-days |
| #119 | Story 2.4: two tests postponed from Story 3.2 |
| #165 | no Playwright e2e for a Work shift (UJ-3) with the first city |
| #180 | the UJ-3 test uses a TEST sequence for Tokyo, not the real question file |
| #175 | map labels are about 9.5 px on 320 px screens (NFR-5) |
| #149 | the Start card of an ended journey reads like an ongoing one |
| #144 | UX: how a city day gives a stamp is not clear (playtest) |
| #145 | UX: the goal of the game is not clear to everyone (playtest) |

**Not tested:** Firefox; Safari on a real iPhone (WebKit runs in CI only).

**Balance (#148):** at €24 pay with Work in all eight cities, the most stamps a player can bring home is 7; the cheapest 8-stamp route is €45 short. *(Fill in: the decision, D or A.)*

## Steps to submission

| When | What | Who |
|---|---|---|
| Sat 12.12 | last merges; `sprint-status.yaml` on `main` after each merge | both |
| Sun 13.12 morning | the README run by someone outside the team (#187); fix what it finds before the freeze | one of us observes |
| Sun 13.12 before 17:00 | docs PR: README status, this file, numbers in the reflection report; feature freeze at 17:00 | Christian |
| Mon 14.12 | the repository check on the final commit; full test run; the release tag | both |
| Tue 15.12 | reflection report finished (the reflection is our own, #126); final logs; submit | both |

## AI contribution and human review

- Code, tests and documents were written by Claude Code (Opus 5.5) on the instructions of the person who owns the branch; every PR is reviewed by the other person before merge.
- Every test result in this file was run by Claude or CI, not by a person. The human playtest (2.12) and the README run (13.12) are run by people.
- Decisions about the game (for example #148) are made by Christian and Thomas; Claude proposes options and shows the evidence.
