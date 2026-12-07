---
title: 'Story 6.1 — Autosave and continue journey'
type: 'feature'
created: '2026-12-07'
status: 'ready-for-dev'
baseline_commit: 'cacaf2e6e142dd5709572d0a9ef77b4ab8c06060'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/implementation-artifacts/epic-6-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The game goes online on GitHub Pages, where a phone that reloads a background tab loses the journey: the core saves nothing (Decision L). PRD Decision S moves FR-20 ahead of Work into `v1.0-core`.

**Approach:** After every accepted action, save the `GameState` as `{ schemaVersion: 1, state }` under `worldbound.journey` through the one storage adapter. On open, a valid save shows the Saved journey card on Start (mockup X1b): "Continue journey" restores it, and "New journey" asks first. A save that fails validation is removed and shows the unreadable banner (X1c). Rules, content and balance are unchanged.

**Covers:** FR-20 (all three consequences), AD-8, and FR-2 (the intro is skipped with a saved journey).

## Boundaries & Constraints

**Always:**
- Only `src/app/storage.ts` touches `localStorage`. Every access uses try/catch and the in-memory fallback. Keys are `worldbound.*` only, because the Pages origin is shared.
- A save is validated before use (zod, `src/app/save.ts`): the shape of `GameState`, `schemaVersion === 1`, and ids that exist in the loaded content (`position`, stamp ids, album sight ids, `cityDays` keys). Unknown extra keys are ignored, so Work's optional `questionsUsed` and `lastAnswer` (#146) need no new version.
- Restoring goes through the store (`JourneyProvider`), never through `apply`: a store-only `restore` message replaces `game` and clears `rejection`.
- A journey that has ended is saved too. "Continue journey" then shows the Journey summary, or first the Can't-continue sheet when it failed (EXPERIENCE → Reload, [EXT]).
- Copy goes in `copy.ts` with the EXPERIENCE keys (`start.ext` "Welcome back", `start.unreadable`, `start.storageOff`, the `menu` confirm strings, "Continue journey").

**Never:**
- No change under `src/rules/` or `content/`, and no change to config values.
- No saving of UI state (screen, sheets, drafts, focus, `endSeen`, `callHomeAutoShownAt`).
- No autosave in the playtest build (`PlaytestShell` keeps its own storage per player).
- No mode cards or Nomad (6.2 is "Won't"). No Pages workflow in this spec: it is a separate PR, also due Wed 9.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected | Error handling |
|---|---|---|---|
| Save | accepted action | `worldbound.journey` = `{1, game}` | a write that throws keeps the game running |
| Rejected action | rejection | save unchanged | — |
| Open with a valid save | journey in progress | Start: "Welcome back", card (passport band with name, city, "Day N of 30", money, N of 5 stamps), Continue (primary), New journey with the line "Starting over replaces this journey. We'll ask first." The intro is not shown | — |
| Continue | card | Map at the saved position; the arrival card and Call home auto-open do not repeat | — |
| New journey, then Keep my journey | confirm | back to the card, unchanged; focus on the confirm title, never on a button | — |
| New journey, then Start over | confirm | save removed; Start form with the name prefilled; the next start saves the new journey | — |
| Corrupt JSON, wrong version, unknown id | stored | key removed, `start.unreadable` banner over an empty form; intro flag and name kept | no crash |
| Storage blocked | `backend` null | no card, `start.storageOff` line; the game plays in memory | — |

## Decisions (Christian Storum, 2026-12-07)

- **Reload:** the Start card shows on every open, a reload included (one path, as FR-20 and UJ-6 say). EXPERIENCE "Reload mid-journey [EXT]" is updated to match in this PR. Rejected: a reload goes straight to the Map through a `sessionStorage` marker (two paths).
- **Menu:** no "New journey" row in the in-journey Menu. Starting over goes through Start's confirm. MenuSheet is unchanged. Rejected: adding the Menu confirm (a larger story before Thursday's cut).

</frozen-after-approval>

## Code Map

- `src/app/storage.ts` -- `createDeviceStorage`: add `loadJourney(): unknown | null`, `saveJourney(json)`, `clearJourney()` (key `worldbound.journey`); same memory-overrides-backend pattern. `clearPlaytest` already removes `worldbound.*`.
- `src/app/save.ts` (new) -- `parseSave(raw, content): GameState | null` (zod + id checks), `toSave(game)`. Imports types from `src/rules/types.ts` only.
- `src/app/store.ts` -- `journeyReducer` with a store message `{ type: "restore"; game }` beside `Action`; `JourneyProvider` with an optional `onCommit(game)` called when `game` changes (identity) after an accepted action.
- `src/ui/App.tsx` -- `Screens`: read the save once at mount; new screen state for the card and the confirm; Continue dispatches restore, then `setScreen(map)`, with `endSeen=false` and `callHomeAutoShownAt=position` so the sheet does not reopen. Only the non-playtest `App` path passes `onCommit`.
- `src/ui/screens/StartScreen.tsx` + `.module.css` -- props `saved?: SavedSummary`, `notice?: "unreadable" | "storageOff"`, `onContinue`; the confirm block inline (X1b "replaces the buttons above").
- `src/ui/components/Stamp.tsx` -- reuse `StampSlot` for the five 26 px slots.
- `src/ui/dayLabel.ts`, `src/rules/queries.ts` (`daysTotal`) -- "Day N of 30" with no new arithmetic.
- `tests/app/storage.test.ts`, `tests/app/store.test.tsx` -- extend; follow the existing `describe("AD-8 …")` style.
- `tests/e2e/helpers.ts:62` -- the `localStorage` seeding pattern for e2e.
- `.docs/test-report/fr-test-map.md` -- FR-20 rows (FR-20 is not in `SM1_FRS`; do not touch `EXPECTED_ROWS`).

## Tasks & Acceptance

**Execution:**
- [ ] `src/app/save.ts` + `tests/app/save.test.ts` -- validator and serializer; `describe("FR-20 save format")`: round trip, every unreadable case in the matrix, extra keys ignored.
- [ ] `src/app/storage.ts` + test -- journey methods, quota throw, blocked storage.
- [ ] `src/app/store.ts` + test -- restore message; `onCommit` fires on accepted actions only.
- [ ] `src/ui/copy.ts`, `StartScreen` -- card, confirm, banner, storage-off line, per X1b/X1c and DESIGN tokens.
- [ ] `src/ui/App.tsx` -- wiring above.
- [ ] `tests/e2e/autosave.spec.ts` (375×812) -- play a trip, reload, see the card, Continue, Map at the same city/day/money; Start over; corrupt save; axe on the card and confirm.
- [ ] Docs: `fr-test-map.md` FR-20 rows; EXPERIENCE row 289 (the reload decision); `storage.ts` and `store.ts` header comments (no longer "never saved"); PRD §1/§9.7 and AD-8 wording that says the core does not save (one sentence each, pointing to Decision S).

**Acceptance Criteria:**
- Given a journey on Day 4 in Paris, when the page is reloaded and Continue is tapped, then money, days, stamps, album and position are identical and the next travel works.
- Given a saved journey, when the app opens, then the intro is not shown even on a device where the intro flag is missing.
- Given the playtest build, when actions are taken, then `worldbound.journey` is never written.
- Given `src/rules/` and `content/`, when the PR diff is listed, then neither has changed.

## Implementation Notes

## Spec Change Log

## Review Triage Log

## Verification

**Commands:**
- `npm run lint && npm run build && npm test` -- expected: lint, typecheck and unit tests green
- `npm run test:e2e` -- expected: all specs green, including `autosave.spec.ts`
- `git diff --stat origin/main -- src/rules content` -- expected: empty
