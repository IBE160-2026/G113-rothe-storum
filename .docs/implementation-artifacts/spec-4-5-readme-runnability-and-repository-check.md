---
title: 'Story 4.5 — README, runnability and repository check'
type: 'docs'
created: '2026-11-28'
status: 'in-progress'
baseline_commit: '262aab1'
route: 'direct'
context:
  - '{project-root}/.docs/implementation-artifacts/epic-4-context.md'
  - '{project-root}/.docs/reference/sensorveiledning-ibe160-del1.txt'
---

## Intent

An examiner can run the game and the tests from the README alone, and the repository holds only what belongs there (SM-4, NFR-3, assessment criteria 6 and 7). Owner: both (#11). This is a first pass by Thomas; the final check comes last, after the other stories (epic-4-context: "4.5 comes last").

## Acceptance Criteria (epics.md, Story 4.5)

| AC | Status |
|---|---|
| 1 A clean machine or folder: someone outside the team follows only the README; the game runs and the tests pass in under 10 minutes; gaps fixed | ❌ **Run 2026-12-12, not met** (see the observation below): Windows 11, commit `5cdd7f2`; README had no clone step and no order of steps, so help was needed twice, and setup and tests took about 18 minutes without the play. Gaps fixed in README (Quick start). Earlier equivalent check by Claude Code on 2026-11-30: a fresh clone of #102 `2812fdc` on a Mac, 152 s with a warm npm cache |
| 2 The repository: no secrets, build output or `node_modules`; the README describes the app, the folder structure and links to planning and process; external references labelled; photo credits | ✅ (2026-11-30) for #102 `2812fdc`: no tracked `dist/`, `node_modules/` or `.env`, no keys or tokens found by a pattern search; `.gitignore` covers them. README: the game (PRD §1), what it is built with, status, prerequisites, scripts, structure, tests, adding a destination, credits for sight and street drawings, the playtest build, the AI and review workflow, documentation links; `architecture/technology.md` labelled as an external reference. **Repeated 2026-12-14 on `main` `e98f470`, ✅:** the same pattern search found no secrets; no tracked `dist/`, `node_modules/` or `.env`; README has Project structure and Documentation sections linking the PRD, architecture, epics, sprint plan, UX, test reports and logs; `technology.md` still labelled as external; all 32 sight and quiz images credited in README and the 6 street drawings in `public/assets/streets/README.md`, which README links. The largest tracked file is the 2.9 MB pitch deck (kept). In a clean worktree: `npm ci`, lint, `npm test` 930/930, build, `npm run test:e2e` 66/66. `npm audit` found two dev-only findings via ESLint (`cross-spawn` critical, `minimatch` low), fixed in a separate PR |

## Changes in this story (README)

- The game in three sentences (from PRD §1), what it is built with, and a status line (core on `main`; playtest, the outside run and the reflection report still to come) that links `sprint-status.yaml` and `release-readiness.md`.
- Node 24.21.0 added to the tested versions; the npm 11 install-scripts warning explained; the fresh-clone check recorded.
- A **Tests** section: what each test folder checks, the FR test map and the traceability guard, how to run one file; the e2e job with WebKit in CI.
- Adding a destination: step 7 for the fixed id tables in the content test.
- A **Playtest build** section and a **How we work (AI and review)** section.
- Documentation links: UX, sprint status and specs, FR test map, the accessibility report, the playtest plan and report, release readiness, the assessment guide, and `architecture/technology.md` labelled as not about this project.

## Still to do (before the deadline)

- The run by someone outside the team (AC1) was done on 12 December and did not meet AC1 (see the observation below); the gaps are fixed in README. The repository check on the final commit (AC2) was done on 2026-12-14 (see the table).
- "How to play" is covered by the game description; a screenshot is not required by the acceptance criteria and is not added.

## README run by someone outside the team (AC1): observation

**Run:** Saturday 12 December 2026, 20.36–21.22, a day earlier than planned because the tester was available. A person outside the team (pseudonym "Jespenskov Wedowski") on Windows 11 with Edge, over Teams with screen sharing; Christian observed and timed. Commit tested `5cdd7f2`. The filled-in form, with Christian's notes verbatim: [`readme-run-2026-12-12.md`](../test-report/readme-run-2026-12-12.md).

**Result**
- Attempt 1 stopped at step 1: README had no `git clone` step, and the tester never cloned. The clone commands were given in the Teams chat, and the run restarted.
- Attempt 2: `npm test` passed (the count was not noted), and `npm run test:e2e` passed 66. The game was played for 29 minutes; the first city after about 1.5.
- Stopwatch 45:38. Without the play beyond the first city: about 18 minutes, over the 10 in AC1.
- Help was needed twice: the clone commands, and what to run after Install.
- **Verdict (Christian):** AC1 not met. "Not met. tester started enjoying the game."

**Gaps fixed in this PR:** README → Prerequisites names Git and the Windows PowerShell setting; a numbered **Quick start** (clone, install, play and how to stop, tests) comes before Install. The fixes have not been tried by an outside tester.

**Quick start, checked by Claude Code (2026-12-12, about 22:45; not an outside tester):** a fresh `git clone` in an empty folder, then `git checkout story-4-5-readme-test` (`38c910e`, so that Quick start is in the README), with an empty npm cache and an empty Playwright browser folder (`npm_config_cache` and `PLAYWRIGHT_BROWSERS_PATH` set to new folders). macOS, Node 26.8.1, npm 11.19.0, fast home network. Every Quick start command in order: clone and `cd`, `npm install` (2 s, exit 0), `npx playwright install chromium` (14 s), `npm test` 930/930 (9 s), `npm run dev` answered on http://localhost:5173 with the Worldbound page (checked with `curl`, not played) and was stopped, `npm run test:e2e` 66/66 (23 s). About 1 minute in all. This shows the commands work in this order; it does not replace a run by someone outside the team (AC1).

**Optional Android check (#151):** on a Samsung Galaxy S25 Ultra (Android 17, Chrome 158), double Back on the Map left the game. Can't-continue and Journey summary were not tried. The result is copied to #151, which stays open.

## AI Involvement

README changes and the checks by Claude Code (Opus 5.5) on Thomas's instruction; Christian reviews the PR (4.5 is shared).
