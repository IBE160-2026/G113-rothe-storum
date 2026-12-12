# Release checklist — `v1.0-core`

**As of 2026-12-10**, `main` = `a96b9fc`. Compiled by Claude Code (Opus 5.5) for Christian from GitHub (PR states, CI) and a trial integration (scratch, not pushed). For review stop 2 on Thursday 10 December (`sprint-plan.md` → Final week), where Thomas reviews and the tag is set. This file is a plan and a record. The tag is set by a person after the review, not by this PR.

## What `v1.0-core` is

The core game (Epics 1–4) plus autosave (Story 6.1, FR-20), online on GitHub Pages (PRD §9.11 Decision S). It is the fallback edition: if Work batch 1 is not green and reviewed by Saturday 12 December, `v1.0-core` is what gets submitted.

**Stop rule** (`sprint-plan.md`): if 6.1 is not merged by Thursday 10 December in the evening, it is cut, and `v1.0-core` is the core alone.

## What goes in

| PR | What | Head tested | CI | Review |
|---|---|---|---|---|
| #150 | Story 6.1: autosave and "Continue journey" (FR-20, AD-8) | `2e14eb9` | green | approved by Thomas at `53662ef` (a merge of `main`; re-run CI before merge) |
| #153 | GitHub Pages workflow: publishes `main` (#141, Decision S) | `d2463a2` | green | approved by Thomas (`d2463a2`) |
| #152 | #100: Back stays in the journey on the Map, Can't-continue and the summary | `bf1c371` | green | approved by Thomas (`bf1c371`) |
| #159 | 4.5: README status as of 8 December | `9075990` | green | approved by Thomas (`9075990`) |

## What stays out until the tag is set

Work, which is built behind the tag (PRD §9.2):
- #146 (5.1 rules)
- #168 (5.3 screens; stacked on #146)
- #161 (5.2 content; draft)

**None of these may be merged before `v1.0-core` is tagged**, otherwise Work ends up in the fallback edition.

**Deviation:** #143 (the 5.1 spec) was merged on 2026-12-09 as `054c971`, before this checklist was read. It is docs only (the spec and `release-readiness.md`), with no code, so the `v1.0-core` build is unchanged.

## Trial integration (2026-12-09, scratch, not pushed)

`main` `1b5627e` + #153 + #152 + #159 + #150, at the heads above:
- `npm test`: 752 passed (56 files)
- `npm run lint` and `npm run build`: clean
- `npm run test:e2e`: 63 passed
- `npm run test:e2e:playtest`: 16 passed

All tests were run by Claude Code on the Mac (local Chrome), not on CI.

**One conflict:** #150 conflicts with `main` in the shared session log `.logs/albion812/910-2026-12-06-18-04-14-final-week-plan.md`. It is a log only, not code. Merge `main` into #150 and keep both versions of the log before it is merged.

## Merge order

1. #159 (README; docs only)
2. #152 (Back)
3. #153 (Pages). The first run publishes `main`. GitHub Pages is already set to "GitHub Actions" as its source.
4. #150 (6.1), after the log conflict is resolved and CI is green again.
5. This PR.

## Before the tag

| Step | Who | State |
|---|---|---|
| The four PRs above reviewed and merged | Thomas (review), Christian (merge) | ☑ 2026-12-10: #159, #152, #153, #150 and #169 merged (`311a998`) |
| CI green on `main` after the last merge | both | ☑ 2026-12-10: CI and Pages green on `dd7d69f` |
| The Pages URL answers: https://ibe160-2026.github.io/G113-rothe-storum/ | Christian | ☑ 2026-12-10: HTTP 200 |
| A short play on a real phone from the Pages URL: start, travel, a city day, reload, "Continue journey" | Christian | ☑ 2026-12-10: iPhone, Vivaldi (WebKit), `311a998`. All 8 steps OK, including Back closing a sheet and staying in the journey on the Map. Known map-label overlap in Copenhagen (#122). |
| Tag the merge commit: `git tag -a v1.0-core -m "v1.0-core: core + autosave"` and `git push origin v1.0-core` | Christian, after Thomas's go | ☑ 2026-12-10, `v1.0-core` on `6f904c9` (Thomas's go on #140) |
| `sprint-status.yaml` on `main` (6.1 done), in a separate `docs: sprint status` commit (#104) | Christian | ☑ 2026-12-10: `7536af8` |

### Manual check in Chrome on a Mac (Thomas, reported 2026-12-10)

Played by Thomas in Google Chrome on macOS. This is desktop Chrome, **not an Android phone**: no Android phone was available.

- **Build:** Claude Code served a local build on http://localhost:4180/. It was `main` `054c971` with #159, #152, #153 and #150 merged in (`586a9d5`, scratch, not pushed). The game code (`src`, `content`, `tests`) is identical to `main` `311a998`.
- **Environment:** Claude Code checked that Chrome 158.0.8127.108 was installed, on macOS 13.7.8. Thomas did not report the versions.

| Check | Result |
|---|---|
| Start a journey | ☑ pass |
| Travel between cities | ☑ pass |
| City days, activities and stamps | ☑ pass |
| In-game menus and Back controls | ☑ pass |
| A completed journey and the summary | ☑ pass |
| Bugs, slowness or confusing behaviour | none seen |
| The browser's Back button (#151) | **not tested** |
| Reload and "Continue journey" | **not tested** in Chrome; covered by Christian's iPhone check above and by e2e |

Thomas: "Det fungerte som det skulle, etter hva jeg kunne forvente."

**Automated checks on the same game code (the trial integration of 2026-12-09, not the build above; Claude Code, local Chrome):**
- lint and build: clean;
- `npm test`: 752 passed;
- `npm run test:e2e`: 63 passed;
- `npm run test:e2e:playtest`: 16 passed.

After the tag: Work PRs may be merged in the order 5.1 (#146), then 5.2 (#161), then 5.3 (#168, retargeted to `main`).

## Known limitations of `v1.0-core`

- **Not tested:** VoiceOver by a person (4.3); Firefox; Android on a real phone (none was available; desktop Chrome on a Mac was played instead, see above).
- **Two Backs in a row leave the game (#151, open).** Christian ran #151's steps on 2026-12-07: one Back is always caught, but two Backs in a row without a tap in between left the game in Chrome on a Mac (on the Map and on the summary) and in Safari on an iPhone (on the Map). Chrome skips a history entry added without user activation, so #100 cannot catch the second Back. Autosave (6.1) is the mitigation: the player gets "Continue journey" and loses nothing. Chrome on Android is not tested. WebKit on a real iPhone is covered only by the short play above (Vivaldi on iOS, 2026-12-10).
- **The README run by someone outside the team** (4.5 AC1) has not been done.
- **Not in this edition:** Work (Epic 5) and everything in the buffer (PRD §9.2).

## AI contribution and human review

- This checklist and the trial integration were made by Claude Code (Opus 5.5) for Christian on 2026-12-09.
- Christian approved the content of the checklist before it was written.
- The decision to tag is Thomas's and Christian's, at review stop 2.
