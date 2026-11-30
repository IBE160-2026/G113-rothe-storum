---
title: 'Story 4.6 — Playtest build'
type: 'feature'
created: '2026-11-30'
status: 'ready-for-dev'
baseline_commit: 'b97321c'
route: 'direct'
context:
  - '{project-root}/.docs/planning-artifacts/sprint-change-proposal-2026-11-30.md'
  - '{project-root}/.docs/test-report/playtest-plan.md'
  - '{project-root}/.docs/test-report/playtest-report.md'
  - '{project-root}/.docs/implementation-artifacts/epic-4-context.md'
---

## Intent

A separate build that records each playtest journey on the phone. The facilitator gets exact game facts for the observation sheet, and can keep their eyes on the player. SM-2 and SM-2b are still decided by the facilitator, and the questions are still asked aloud (Decision Q, sprint change proposal 2026-11-30). Owner: Christian. Reviewer: Thomas (Story 4.4 is shared, #11).

## Boundaries

- **The normal build is untouched.** `npm run build` contains no playtest code or strings, and every existing unit and e2e test passes without changes.
- **No change to game behaviour.** Nothing in `src/rules/` or `content/` changes, and no screen the player sees during the journey changes.
- **Nothing leaves the phone.** No network request, no form service, no backend (NFR-3, NFR-9).
- **The facilitator's phone.** The build is played on the facilitator's phone (decided by Christian 2026-11-30), opened from the laptop preview on the same network. The record never has to be sent from a player's phone.
- **Never recorded:** the traveller name, the user-agent or phone model, IP, location, free text.
- **Not in scope:** question sheets in the app (tier B), hosting, QR codes, taps on greyed-out routes, time per screen.

## Design

### Turning it on

- `vite build --mode playtest --outDir dist-playtest`. In `src/ui/App.tsx`, `import.meta.env.MODE === "playtest"` selects a lazy-loaded `PlaytestShell` around `Screens`. Vite replaces `MODE` at build time, so the normal bundle drops the branch and the `src/playtest/` chunk (shown in a scratch build: +12 bytes, no playtest strings).
- `package.json`: `build:playtest`, `preview:playtest` (port 4174), `test:e2e:playtest`.
- The commit hash is passed at build time as `VITE_COMMIT` (from `git rev-parse --short HEAD` in the script) and shown on the setup and export screens.

### Screens (facilitator only, in English like the rest of the app, NFR-6)

1. **Setup:** five buttons P1–P5, phone kind (iPhone / Android) and browser (Safari / Chrome / Other), chosen by the facilitator. The commit hash is shown. "Hand over" starts the normal Start screen.
2. **The journey:** the normal game, unchanged.
3. **Export:** reached from "New journey" on the Journey summary or in the menu after the end (both call `toStart` today, `App.tsx:219` and `App.tsx:254`). Shows the record as JSON and as one Markdown row with the same columns as the Players table in `playtest-report.md`. The game-fact columns are filled in; the facilitator columns are left empty. "Copy" uses the Clipboard API where it exists, with a selectable text area as the fallback (the laptop preview is plain HTTP). "Delete and finish" clears every `worldbound.playtest.*` key and the stored traveller name, then returns to Setup.
4. **Interrupted session:** if a record without an end exists when the page loads, Setup is replaced by "Session P_ was interrupted at [time] (last event: …)". The choices are "Export" (for a player who stopped, or a session the facilitator ended) and "Discard".

### The record

```ts
interface PlaytestRecord {
  version: 1;
  player: "P1" | "P2" | "P3" | "P4" | "P5";
  phone: "iPhone" | "Android";
  browser: "Safari" | "Chrome" | "Other";
  commit: string;
  startedAt: string;          // ISO time when the facilitator tapped "Hand over"
  journeyStartedAt?: string;  // the first state with a game
  endedAt?: string;           // the Journey summary or Can't-continue was shown
  reloads: number;            // page loads while this record was open
  events: PlaytestEvent[];    // each with `t`, seconds since journeyStartedAt
  result?: { outcome: string; failReason?: string; stamps: number; daysUsed: number; moneyLeft: number };
}
// PlaytestEvent: leg {from, to, mode, price, days} · cityDay {at, sights: n} · callHome · rejected {code}
```

- **The recorder** (`src/playtest/recorder.ts`) is a pure `diffEvents(prev, next, content)` plus a `useJourneyRecorder()` hook that watches `useJourney().state`. It needs no change to `src/app/store.ts`. The mode of a leg is the route option whose price and days match the change in money and days; a test fails if any route ever has two options with the same pair.
- **Storage:** `src/app/storage.ts` gets `readPlaytestRecord()`, `writePlaytestRecord()` and `clearPlaytest()` with the key `worldbound.playtest.record`. This keeps AD-8 (one storage module) as written. The record is written after every event, so a reload loses the journey (Decision L) but not the record. The normal build never calls these functions.
- **The traveller name:** `startJourney` carries `name`. The recorder never reads it, and a test checks that the serialized record does not contain the name used in the journey.

## Acceptance Criteria

1. **Normal build unchanged:** `npm run build` output contains no `worldbound.playtest` string and no `src/playtest` chunk. All existing Vitest and e2e tests pass unchanged, and `tests/playwrightConfig.test.ts` is not edited.
2. **Setup:** the playtest build opens on Setup; the journey cannot start until a player id, phone kind and browser are chosen.
3. **Recording:** after UJ-1 (`tests/e2e/helpers.ts`), the record's legs (from, to, mode), stamps, days used and money left match the Journey summary and the route choices made.
4. **No name:** a journey started with the name "Testname" produces a record that does not contain "Testname".
5. **Reload:** a reload mid-journey shows "Session P_ was interrupted", with `reloads` at 1. "Export" shows the record so far, and "Discard" returns to Setup.
6. **Failed journey:** a journey that ends through the Can't-continue sheet is recorded with its `failReason`, and the export is reached as in AC 3.
7. **Export and delete:** the Markdown row has the Players table's columns in order. After "Delete and finish", no `worldbound.playtest.*` key and no `worldbound.lastName` remain.
8. **Phone layout:** Setup, Export and Interrupted work at 375 × 812 with no horizontal scroll and 44 px targets (NFR-4, NFR-5).
9. **Blocked storage:** when storage is blocked the build still works; Setup says the record lasts only until a reload.

## Tests

- **Vitest:** `recorder` (scripted journeys give the expected events; the unique (price, days) guard over `content/routes.json`; no name in the record), the storage functions with an injected backend and with blocked storage, and `PlaytestShell` in jsdom (`vi.stubEnv("MODE", "playtest")` with `vi.resetModules()`; `tests/ui/main.test.tsx:40` already uses `vi.resetModules()`).
- **Playwright, flag off:** one new spec on the normal build: no playtest key after a journey, and the served JS has no `worldbound.playtest` string.
- **Playwright, flag on:** a separate `playwright.playtest.config.ts` that builds `dist-playtest` and serves on 4174, covering AC 2–8 in Chromium and in WebKit on CI.
- **CI:** one more step in `ci.yml` runs `test:e2e:playtest`; check that the e2e job stays within its 20-minute limit.
- **Manual:** one real phone on the laptop preview before go/no-go (Wed 2 Dec), noted in `playtest-report.md`.

## Docs touched

- The PRD, `epics.md` and `ARCHITECTURE-SPINE.md`, as in the sprint change proposal.
- `playtest-plan.md` and `playtest-report.md` (Story 4.4), as in the proposal, section 4.4. Made in the code PR after #102 is merged, since #102 changes both files.
- `README.md`: one line on the playtest build, coordinated with #102.
- `sprint-status.yaml`: on `main` after the merge.

## Risks

- **A late merge moves the freeze.** Go/no-go is Wed 2 Dec; if it is not merged and checked on a phone by then, the playtest runs on paper.
- **#100 (Back on the Journey summary leaves the page):** the record is already stored, so it survives; the facilitator reloads and exports from the Interrupted screen.
- **The gate in `App.tsx`** is the only shared code. The test for AC 1 protects it.
