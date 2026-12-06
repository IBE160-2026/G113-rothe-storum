---
title: 'Story 4.2 — End-to-end tests on a phone viewport'
type: 'test'
created: '2026-11-28'
status: 'done'
baseline_commit: '4a8ec0e (story-2-4-city-day, #91)'
route: 'direct'
context:
  - '{project-root}/.docs/implementation-artifacts/epic-4-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
---

## Intent

Play UJ-1 and UJ-2 through the real UI at 375 × 812, so the screens and the rules are proven to work together (SM-2 prep, NFR-4, UX-DR8). Owner: Thomas (team split #11 / #76). Reviewer: Christian.

**Base:** the branch builds on #91 (Story 2.4), which builds on #83 (Story 2.3), because UJ-1 needs the arrival card and City day. The PR targets `story-2-4-city-day` so its diff shows only Story 4.2; it is retargeted to `main` once #83 and #91 are merged.

## Acceptance Criteria (epics.md, Story 4.2)

> Given Playwright with a 375 × 812 viewport, when `npm run test:e2e` runs, then UJ-1 and UJ-2 complete through the UI with the expected summary, and no page has horizontal scroll.

| Part | Status | Evidence |
|---|---|---|
| UJ-1 completes through the UI | ✅ to the Journey summary (Story 3.3) | `journeys.spec.ts` › UJ-1 Ingrid |
| UJ-1 "expected summary" | ✅ (2026-11-29, after #101): "What an adventure, Ingrid.", "16 days, 5 stamps, safely home — a true explorer.", "Goal reached", the five stamps by name, "16 days used of 30", "€423 left over", the two Paris polaroids. Home early and the 30-day limit check their summary lines too | same |
| UJ-2 completes through the UI | ✅ (since #114, Story 3.2): to Rome with €20 on Day 11, where every route and the city day are unavailable with their reasons; Call home opens by itself once ("Not now" keeps him there), then Call home from the city-day card ends the journey | `journeys.spec.ts` › UJ-2 Jonas (phone, desktop; WebKit phone on CI) |
| UJ-2 "Almost there." summary | ✅ "Almost there." (focused), "3 stamps, safely home.", "Goal not reached", "Called home", "17 days used of 30", "€20 left over", no horizontal scroll | same |
| The stranded edge case | ✅ (Story 3.2): stranded in Sydney by travel alone (Day 25, €140): the Can't-continue sheet with the stranded headline and the day bar, no horizontal scroll, Esc does nothing, "See your journey" opens the summary | `cant-continue.spec.ts` › stranded (phone only) |
| No horizontal scroll | ✅ `noHorizontalScroll()` (`helpers.ts`) checks the page **and** every scroll container (a sheet's body scrolls sideways when a row is too wide) **and** text wider than its box. Called with each route sheet open (`travel()`), on City day and Day complete in every journey, at the end screens, on the Polaroid sheet, and in dark mode (phone, up to Day complete). A probe with a 500 px row in the route sheet: the page-only check passed, the helper failed (2026-11-29). | `helpers.ts`, `journeys.spec.ts`, `accessibility.spec.ts`, `pre-playtest.spec.ts` |

## Test data (documented, not computed by the tests)

The tests click and read what the screens show. The numbers come from:
- **UJ-1, UJ-2:** epic-4-context.md → Requirements & Constraints (the scripts).
- **Home early:** Bergen → Copenhagen bus €70, city day €90, train home €110: 1 stamp, goal not reached.
- **The 30-day limit:** Bergen → Copenhagen bus, then 13 buses Copenhagen ↔ Paris (€70, 2 days each) to Paris on Day 29 with €520, then the bus to Copenhagen uses Days 29–30: failed, out of days in Copenhagen. Checked against `apply` on the real content before writing the test (a probe that was not committed).

## What is covered

- `tests/e2e/journeys.spec.ts`: UJ-1; home early (goal not reached, New journey to Start); the 30-day limit (out of days, the route row says "arrive Day 30" and never "Day 31", #90); UJ-2 to Rome (unaffordable routes and city day with reasons, FR-9), then Call home and the "Almost there." summary (since #114). Phone **and** desktop.
- `tests/e2e/cant-continue.spec.ts` (Story 3.2): the stranded edge case through the real UI.
- `tests/e2e/accessibility.spec.ts` (groundwork for 4.3): keyboard only from Start to Day complete and back (Tab order, radio group arrows, Space/Enter, focus on each new headline, focus back on the opener after a sheet); the running total's live region text; browser Back and Esc from Day complete; reduced motion (the stamp has no animation) and without it; dark mode (theme token, no horizontal scroll).
- `tests/e2e/pre-playtest.spec.ts` (**Story 4.4 preparation**, not a human playtest; see #109): the last days in Paris (a city day on Day 29 without the home warning, a warned one on Day 30, then out of days), a reload ends the journey (Decision L) and New journey starts fresh, and a second journey after the end starts fresh.
- `tests/e2e/accessibility.spec.ts` also closes a Polaroid on Day complete with browser Back, × and the scrim: each closes only the sheet, focus returns to the print, and the next Back leaves for the Map (#95 review, finding 7).
- `tests/e2e/helpers.ts`: the shared steps (`start`, `travel`, `pickMode`, `arrived`, `passThrough`, `cityDay`, `expectStatus`, `noHorizontalScroll`). Modes are picked by tapping the row, as a player does, not with `check({ force: true })`; amounts are matched exactly; names are escaped in RegExps.
- `playwright.config.ts`: a `desktop` project (1280 × 800, no touch) for the journeys; `forbidOnly` on CI, `retries: 0`, explicit time limits; a `webkit-phone` project for the journeys on CI. `tests/playwrightConfig.test.ts` checks these settings.
- CI: an `e2e` job (20 min limit) runs `npm run test:e2e` with Playwright's Chromium and WebKit on Ubuntu, and uploads `test-results/` when it fails (epic-4-context left this to 4.2).

The earlier specs stay: `start`, `first-visit`, `map`, `travel`, `arrival`, `city-day`.

## Defects found

1. **Closing a Polaroid sheet on Day complete went to the Map** (keyboard test). Root cause: a `popstate` reached every `useBackToClose` instance. Fixed on #91 (`35effd0`, one owner per popstate) and merged in here. Product defect in Thomas's UI code.
2. Two test defects in the first draft of `accessibility.spec.ts` (fixed before commit): a "Plan the day" selector that also matched the inert Map behind the arrival card (Playwright's role query does not drop `inert` content), and a focus helper that did not read a radio's `<label>`.

## Browsers and limits

- **Tested:** Google Chrome (local, `PW_CHANNEL=chrome`) at 375 × 812 with touch, and at 1280 × 800; light and dark; reduced motion on and off.
- **WebKit:** only on CI (Ubuntu), journeys only, `webkit-phone` project. Playwright 1.65 has no WebKit or Firefox for macOS 13, so it is not run locally. WebKit on Linux is not iOS Safari on a phone: that still needs a person with an iPhone.
- **Not tested:** Firefox.
- 200 % text, tablet widths and contrast measurements are Story 4.3.

## Verification (2026-11-28, Node 24.21.0, macOS 13.7.8, Chrome)

- 2026-11-28: `npm run test:e2e` 19/19 at the time.
- **2026-11-29, local Chrome:** 36 tests in 14 files (32 phone, 4 desktop), two runs in a row green, 47–49 s. The CI count adds the WebKit journeys; see the PR for the CI run.
- **2026-12-06, close-out (`main` `e5251b3`, local Chrome, `PW_CHANNEL=chrome`):** `npm run test:e2e` 57/57 in 28 s, UJ-2 and the stranded case included. CI on `e5251b3` (2026-12-02) green, with the WebKit phone journeys. The UJ-2 test title and the file comment in `journeys.spec.ts` updated from "up to Rome … blocked" (no change to the assertions). All parts of the acceptance criterion are met; Story 4.2 goes to `done` after the close-out PR is merged.
- A wrong amount (€424 for €423) makes UJ-1 fail, so the assertions can fail.

## Review Triage Log (close-out, 2026-12-06)

Reviewed inline by Claude Code against the diff, not by the three subagent layers of the build workflow (a docs and test-title change; Thomas's PR review is the independent check).

| # | Finding | Verdict | Evidence / route |
|---|---|---|---|
| 1 | "CI on `e5251b3` ran the WebKit journeys" may be unverified | false | `gh run view`: job `e2e` success, 61 passed, `[webkit-phone]` UJ-1, 30-day limit and UJ-2 among them |
| 2 | The **Base** paragraph still says the PR targets `story-2-4-city-day` | low | History of the original PR (#95, merged); its fix edits this spec → rejected |
| 3 | The Verification heading carries the first date only (2026-11-28) | low | Each line has its own date; its fix edits this spec → rejected |

## AI Involvement

Written by Claude Code (Opus 5.5) on Thomas's instruction for an extended Story 4.2 session. The journeys' numbers come from the documented scripts; the AI probed the 30-day path through `apply` before using it and found the Polaroid/Back defect through the keyboard test. Nothing here is a human test result: Thomas's and Christian's own checks are separate.

**Close-out (2026-12-06):** Claude Code (Opus 5.5), on Christian's instruction, found that UJ-2 and the stranded case had been completed by the Story 3.2 work (#114) while this spec still said "blocked". It ran the e2e suite and updated this spec and the UJ-2 test's title and comment. It wrote no new test. Thomas (owner) reviews the PR.
