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

| AC | Status (2026-11-30) |
|---|---|
| 1 A clean machine or folder: someone outside the team follows only the README; the game runs and the tests pass in under 10 minutes; gaps fixed | ⏳ **Equivalent check done** (a fresh clone of #102 `2812fdc`, the code of `main` `a52157b`, in an empty folder on this Mac, following the README only): `npm install`, `npm test` 602/602, build, lint, e2e 55/55 with `PW_CHANNEL=chrome`, in 152 s with a warm npm cache. **Not done:** a person outside the team; a machine without a warm cache. Gap found and documented: npm 11's install-scripts warning |
| 2 The repository: no secrets, build output or `node_modules`; the README describes the app, the folder structure and links to planning and process; external references labelled; photo credits | ✅ for #102 `2812fdc`: no tracked `dist/`, `node_modules/` or `.env`, no keys or tokens found by a pattern search; `.gitignore` covers them. README: the game (PRD §1), what it is built with, status, prerequisites, scripts, structure, tests, adding a destination, credits for sight and street drawings, the playtest build, the AI and review workflow, documentation links; `architecture/technology.md` labelled as an external reference. To be repeated on the final commit |

## Changes in this story (README)

- The game in three sentences (from PRD §1), what it is built with, and a status line (core on `main`; playtest, the outside run and the reflection report still to come) that links `sprint-status.yaml` and `release-readiness.md`.
- Node 24.21.0 added to the tested versions; the npm 11 install-scripts warning explained; the fresh-clone check recorded.
- A **Tests** section: what each test folder checks, the FR test map and the traceability guard, how to run one file; the e2e job with WebKit in CI.
- Adding a destination: step 7 for the fixed id tables in the content test.
- A **Playtest build** section and a **How we work (AI and review)** section.
- Documentation links: UX, sprint status and specs, FR test map, the accessibility report, the playtest plan and report, release readiness, the assessment guide, and `architecture/technology.md` labelled as not about this project.

## Still to do (before the deadline)

- The run by someone outside the team (AC1), planned for Sunday 13 December before the freeze (see the observation below), and the repository check again on the final commit (AC2).
- "How to play" is covered by the game description; a screenshot is not required by the acceptance criteria and is not added.

## README run by someone outside the team (AC1): observation

**Planned:** Sunday 13 December, before the 17:00 feature freeze, so that a code gap can still be fixed. This moves the run from Monday 14 December in `sprint-plan.md` (Final week); after the freeze only documentation, logs and `sprint-status.yaml` change, so nothing that affects install, tests or the game. The commit tested is recorded below, and the repository check on the final commit (AC2) confirms the code is the same.

**Rules for the run**
- The tester gets only the repository link, https://github.com/IBE160-2026/G113-rothe-storum, and follows only `README.md`. No spoken explanation.
- Git and a Node.js version from README → Prerequisites are installed beforehand; the clock starts at `git clone`.
- One team member observes (in person or by screen share), times each step and notes every pause or question. If help is needed, give it, and write down exactly what was said: it is a README gap.
- The tester is named only with consent; otherwise by role (for example "student in another IBE160 group").

**The run**

| Field | Value |
|---|---|
| Date and time | |
| Tester (role, name only with consent) | |
| Observer | |
| Commit tested (`git rev-parse --short HEAD`) | |
| OS and version | |
| `node -v` / `npm -v` | |
| Browser used to play | |
| Network (home, campus, mobile) | |

| # | Step (README section) | Start | End | Minutes | Result | Pauses, questions, help |
|---|---|---|---|---|---|---|
| 1 | `git clone …` and `cd` into the folder | | | | | |
| 2 | `npm install` (Install) | | | | | |
| 3 | `npx playwright install chromium` (Install; on macOS 13 see the Chrome note) | | | | | |
| 4 | `npm test` (Scripts) | | | | tests passed: | |
| 5 | `npm run dev`, open http://localhost:5173, start a journey and travel once | | | | | |
| 6 | `npm run test:e2e` (Scripts) | | | | tests passed: | |
| | **Total** (AC1: under 10 minutes) | | | | | |

**Findings**

| # | What happened | README gap or code defect | Fixed in (commit or PR) |
|---|---|---|---|
| | | | |

**Verdict:** AC1 ☐ met ☐ met after fixes ☐ not met. Short reason:

**The tester's own words (optional):** what was unclear, what would have helped.

### Optional, after the README run: double Back on an Android phone (#151)

Not part of AC1 and not timed. #151 asks whether a quick second Back can leave the game on a real phone; Thomas's check covered Chrome on a Mac only, not Android (#170). If the tester has an Android phone:

1. Open the online edition in Chrome on the phone: https://ibe160-2026.github.io/G113-rothe-storum/
2. Start a journey and stay on the Map. Press Back twice quickly. Expected: the player stays on the Map; the game is not left.
3. If there is time, do the same on the Can't-continue sheet and on the Journey summary.

| Field | Value |
|---|---|
| Phone model, Android version | |
| Chrome version | |
| Map: double Back | ☐ stays ☐ leaves the game |
| Can't-continue: double Back | ☐ stays ☐ leaves ☐ not tried |
| Journey summary: double Back | ☐ stays ☐ leaves ☐ not tried |
| Notes | |

The result is copied to #151; if every tried screen stays, #151 can be closed.

## AI Involvement

README changes and the checks by Claude Code (Opus 5.5) on Thomas's instruction; Christian reviews the PR (4.5 is shared).
