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

| AC | Status (2026-11-28) |
|---|---|
| 1 A clean machine or folder: someone outside the team follows only the README; the game runs and the tests pass in under 10 minutes; gaps fixed | ⏳ **Equivalent check done** (a fresh clone of `main` in an empty folder on this Mac, following the README only): install, `npm test` 474/474, build, lint, e2e 4/4 with `PW_CHANNEL=chrome`, in about 50 s with a warm npm cache. **Not done:** a person outside the team; a machine without a warm cache. Gap found and documented: npm 11's install-scripts warning |
| 2 The repository: no secrets, build output or `node_modules`; the README describes the app, the folder structure and links to planning and process; external references labelled; photo credits | ✅ for `main` today: no tracked `dist/`, `node_modules/` or `.env` files, none in the history, no key-like strings in files or history; `.gitignore` covers them. README: the game (PRD §1), status, prerequisites, scripts, structure, tests, the AI and review workflow, documentation links; `architecture/technology.md` labelled as an external reference; photo credits table (Christian, 2.2) |

## Changes in this pass (README)

- The game in three sentences (from PRD §1) and a status line that points at `sprint-status.yaml` instead of claiming unmerged screens.
- Node 24.21.0 added to the tested versions; the npm 11 install-scripts warning explained; the fresh-clone check recorded.
- A **Tests** section: what each test folder checks, the FR test map and the traceability guard, how to run one file.
- A **How we work (AI and review)** section: BMAD planning, one spec and PR per story, review by the other member, CI, session logs, `CLAUDE.md`.
- Documentation links: UX, sprint status and specs, FR test map, the assessment guide, and `architecture/technology.md` labelled as not about this project.

## Still to do (before the deadline)

- The CI sentence ("e2e is not part of CI yet") changes when #95 is merged; #95 updates it.
- A screenshot and a short "how to play" once the core screens are merged.
- The final run by someone outside the team, and the playtest and test reports (4.4).

## AI Involvement

README changes and the checks by Claude Code (Opus 5.5) on Thomas's instruction; Christian reviews the PR (4.5 is shared).
