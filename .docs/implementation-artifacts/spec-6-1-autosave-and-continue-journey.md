---
title: 'Story 6.1 — Autosave and continue journey'
type: 'feature'
created: '2026-12-07'
status: 'done'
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
- [x] `src/app/save.ts` + `tests/app/save.test.ts` -- validator and serializer; `describe("FR-20 save format")`: round trip, every unreadable case in the matrix, extra keys ignored.
- [x] `src/app/storage.ts` + test -- journey methods, quota throw, blocked storage.
- [x] `src/app/store.ts` + test -- restore message; `onCommit` fires on accepted actions only.
- [x] `src/ui/copy.ts`, `StartScreen` -- card, confirm, banner, storage-off line, per X1b/X1c and DESIGN tokens.
- [x] `src/ui/App.tsx` -- wiring above.
- [x] `tests/e2e/autosave.spec.ts` (375×812) -- play a trip, reload, see the card, Continue, Map at the same city/day/money; Start over; corrupt save; axe on the card and confirm.
- [x] Docs: `fr-test-map.md` FR-20 rows; EXPERIENCE row 289 (the reload decision); `storage.ts` and `store.ts` header comments (no longer "never saved"); PRD §1/§9.7 and AD-8 wording that says the core does not save (one sentence each, pointing to Decision S).

**Acceptance Criteria:**
- Given a journey on Day 4 in Paris, when the page is reloaded and Continue is tapped, then money, days, stamps, album and position are identical and the next travel works.
- Given a saved journey, when the app opens, then the intro is not shown even on a device where the intro flag is missing.
- Given the playtest build, when actions are taken, then `worldbound.journey` is never written.
- Given `src/rules/` and `content/`, when the PR diff is listed, then neither has changed.

## Implementation Notes

- `loadJourney()` returns the stored text as it is (typed `unknown | null`); `parseSave` accepts that text or an already parsed value and does the `JSON.parse` itself, so corrupt JSON is just one more unreadable case.
- `parseSave` also rejects a `mode` with no values in `content.config.modes` (today `nomad`), since `daysTotal` needs them.
- The store keeps a private `restored` flag beside `JourneyState` (whose shape is unchanged), so `onCommit` skips the restored game without reading refs during render (lint `react-hooks/refs`).
- The save is read once at mount without writing; an unreadable save is removed by an effect (idempotent under StrictMode).
- "Continue journey" and "Start over" both mark the intro as seen: the player is returning, so the intro stays skipped afterwards too.
- After an unreadable save the name field starts empty (X1c, "isn't guessed"); the stored last name is kept, not cleared.
- `start.storageOff` shows only in the normal build; the playtest build has no autosave, so the line would be wrong there.
- axe in e2e: `@axe-core/playwright` (~4.14.1) is a new devDependency; the project had no axe before.
- FR-20 rows in `fr-test-map.md` go in their own section after "Flagged", because the guard reads only the main table and accepts SM-1 FRs only there.
- Existing tests that reloaded to check the intro flag or the last name (`tests/ui/App.test.tsx` AC2, `tests/e2e/first-visit.spec.ts`) now remove `worldbound.journey` first; `tests/e2e/pre-playtest.spec.ts` "a reload ends the journey" became "after a reload, Start over starts fresh with the name".
- The PRD and AD-8 sentences cite Decision S in §9.11, which is added by the course-correction PR (#142, branch `course-correction-142`), not yet on `main` at the time of writing; merged as #147 (`f0e993e`) on 2026-12-07.
- Step-3 matrix audit (Claude, orchestrator): the matrix row "Continue: the Call home auto-open does not repeat" had no test. Added `tests/ui/Autosave.test.tsx` › "a journey where call home is offered continues without the Call home sheet opening by itself" and its `fr-test-map.md` row; checked that it fails with `setCallHomeAutoShownAt(saved.position)` removed.

## Spec Change Log

## Review Triage Log

Review pass 1 (2026-12-07): blind hunter (BH, 12 findings), edge case hunter (EC, 5), verification gap (VG, 2 + other). Verdicts by Claude (orchestrator), checked against the code.

| # | Finding | Verdict | Evidence | Route |
|---|---|---|---|---|
| 1 | VG1, BH5: no test restores a `failed` journey (Can't-continue sheet first) | medium | Pre-verified gap; only `goalNotReached` restores are tested | patch |
| 2 | VG2: the unreadable banner clearing on journey start is not tested | low | Pre-verified gap; same-session path only | defer |
| 3 | BH1: zod strips Work's `questionsUsed`/`lastAnswer` on restore | medium | True once #146 lands; `satisfies z.ZodType<GameState>` does not catch missing optional keys. No loss today (no such fields on `main`) | patch (header names the 5.1 duty) |
| 4 | BH2, EC1: no cross-field checks (outcome/failReason, days past total, duplicate stamps) | low | Saves are written only from `apply` results; only a hand-edited save or a changed `totalDays` reaches it, and the game does not crash (odd sheet only) | rejected (unlikely, fix adds guards) |
| 5 | BH3, EC2: a failed write (quota) leaves the previous save on disk | low | Real, but a save is about 1 kB and the probe catches blocked storage | rejected (unlikely, fix adds a branch) |
| 6 | EC3: `removeItem` throwing leaves a corrupt save, so the banner repeats | low | Needs a backend that reads but cannot remove | rejected (unlikely) |
| 7 | BH4, EC4: two tabs overwrite each other's save | low | Real, last write wins; rare on a phone | rejected (unlikely, fix adds a listener); noted as a known limitation |
| 8 | BH6, EC5: an ended journey's card reads like one in progress | low | Behaviour is the approved intent (an ended journey is saved; Continue shows the summary); only the copy is open | rejected (per intent); raised to Christian as a possible follow-up |
| 9 | BH7: Dismiss on the banner drops focus to `<body>` | low | `StartScreen.tsx` has no focus target after dismiss; met by every keyboard user who dismisses | patch |
| 10 | BH8: `loadJourney(): unknown \| null` hides the contract | low | The adapter returns `string \| null` | patch |
| 11 | BH9: new CSS uses px instead of space tokens | false | The px values follow mockup X1b, as in `JourneySummary.module.css` (36 px values); colours use tokens | rejected |
| 12 | BH10: the Call home test waits a fixed 30 ms | low | Same `settle()` pattern as `CallHome.test.tsx`; the mutation check shows it fails without the fix | rejected |
| 13 | BH11: StrictMode idempotence is not tested | low | The read is pure and the clear is idempotent; the commit effect compares identity | rejected |
| 14 | BH12, VG other: map rows for e2e/axe; lockfile not in the reviewed diff | low | The lockfile was excluded from the review diff by the orchestrator, and VG checked it resolves 4.14.1 | rejected |

## Verification

**Commands:**
- `npm run lint && npm run build && npm test` -- expected: lint, typecheck and unit tests green
- `npm run test:e2e` -- expected: all specs green, including `autosave.spec.ts`
- `git diff --stat origin/main -- src/rules content` -- expected: empty
