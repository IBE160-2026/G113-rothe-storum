---
title: 'Story 4.2 — End-to-end tests on a phone viewport'
type: 'test'
created: '2026-11-28'
status: 'in-progress'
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
| UJ-1 completes through the UI | ✅ to the end screen | `journeys.spec.ts` › UJ-1 Ingrid |
| UJ-1 "expected summary" | ⏳ partly: the end screen shows "What an adventure." and "Goal reached"; the summary's stamps, album, days used and money left are Story 3.3. Travel home shows €673 → €423 and "Goal will be reached" before the flight | same |
| UJ-2 completes through the UI | ⛔ **blocked by Story 3.2** (Call home sheet): played up to Rome with €20 on Day 11, where every route and the city day are unavailable with their reasons; call home cannot be tested before it exists | `journeys.spec.ts` › UJ-2 Jonas up to Rome |
| UJ-2 "Almost there." summary and the stranded edge case | ⛔ Stories 3.2 / 3.3 | — |
| No horizontal scroll | ✅ checked at every stop of every journey, phone and desktop, light and dark | `journeys.spec.ts`, `accessibility.spec.ts` |

## Test data (documented, not computed by the tests)

The tests click and read what the screens show. The numbers come from:
- **UJ-1, UJ-2:** epic-4-context.md → Requirements & Constraints (the scripts).
- **Home early:** Bergen → Copenhagen bus €70, city day €90, train home €110: 1 stamp, goal not reached.
- **The 30-day limit:** Bergen → Copenhagen bus, then 13 buses Copenhagen ↔ Paris (€70, 2 days each) to Paris on Day 29 with €520, then the bus to Copenhagen uses Days 29–30: failed, out of days in Copenhagen. Checked against `apply` on the real content before writing the test (a probe that was not committed).

## What is covered

- `tests/e2e/journeys.spec.ts`: UJ-1; home early (goal not reached, New journey to Start); the 30-day limit (out of days, the route row says "arrive Day 30" and never "Day 31", #90); UJ-2 to Rome (unaffordable routes and city day with reasons, FR-9). Phone **and** desktop.
- `tests/e2e/accessibility.spec.ts` (groundwork for 4.3): keyboard only from Start to Day complete and back (Tab order, radio group arrows, Space/Enter, focus on each new headline, focus back on the opener after a sheet); the running total's live region text; browser Back and Esc from Day complete; reduced motion (the stamp has no animation) and without it; dark mode (theme token, no horizontal scroll).
- `playwright.config.ts`: a `desktop` project (1280 × 800, no touch) for the journeys.
- CI: an `e2e` job runs `npm run test:e2e` with Playwright's Chromium on Ubuntu (epic-4-context left this to 4.2).

The earlier specs stay: `start`, `first-visit`, `map`, `travel`, `arrival`, `city-day`.

## Defects found

1. **Closing a Polaroid sheet on Day complete went to the Map** (keyboard test). Root cause: a `popstate` reached every `useBackToClose` instance. Fixed on #91 (`35effd0`, one owner per popstate) and merged in here. Product defect in Thomas's UI code.
2. Two test defects in the first draft of `accessibility.spec.ts` (fixed before commit): a "Plan the day" selector that also matched the inert Map behind the arrival card (Playwright's role query does not drop `inert` content), and a focus helper that did not read a radio's `<label>`.

## Browsers and limits

- **Tested:** Google Chrome (local, `PW_CHANNEL=chrome`) at 375 × 812 with touch, and at 1280 × 800; light and dark; reduced motion on and off.
- **Not tested here:** Firefox and WebKit. Playwright 1.65 does not support them on macOS 13 (`npx playwright install firefox|webkit` fails: "does not support … on mac13"). iOS Safari on a phone is not tested by these runs.
- 200 % text, tablet widths and contrast measurements are Story 4.3.

## Verification (2026-11-28, Node 24.21.0, macOS 13.7.8, Chrome)

- `npm run test:e2e` (all specs): **19/19**, three runs in a row (15 phone, 4 desktop), 42–48 s
- A wrong amount (€424 for €423) makes UJ-1 fail, so the assertions can fail.

## AI Involvement

Written by Claude Code (Opus 5.5) on Thomas's instruction for an extended Story 4.2 session. The journeys' numbers come from the documented scripts; the AI probed the 30-day path through `apply` before using it and found the Polaroid/Back defect through the keyboard test. Nothing here is a human test result: Thomas's and Christian's own checks are separate.
