---
title: 'Back stays in the journey: Map, Can''t-continue and Journey summary (#100)'
type: 'feature'
created: '2026-12-07'
status: 'done'
route: 'dispatch'
baseline_commit: 'cacaf2e6e142dd5709572d0a9ef77b4ab8c06060'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
  - '{project-root}/.docs/implementation-artifacts/spec-3-3-journey-summary-and-new-journey.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** EXPERIENCE → IA → Back navigation says browser/Android Back on the Map with nothing open "stays on the Map", on the Can't-continue sheet and on the Journey summary "does nothing". Today all three leave the page, and with no saving (Decision L) one accidental Back loses the whole journey. Stories 1.6, 3.2 and 3.3 deferred this (D4, #100) because it needs one history strategy shared by every root surface, not a per-screen fix.

**Approach:** One "journey guard" history entry owned by App for as long as a journey is running or ended. It is pushed when the player begins a journey and popped silently when the player leaves for Start (or the playtest Export). A Back that pops the guard pushes it again and changes nothing on screen, so the Map, the Can't-continue sheet and the summary keep the player. The guard reuses `useBackToClose`, so it sits under every sheet and screen entry and their existing Back behaviour is unchanged.

## Boundaries & Constraints

**Always:** Back on a sheet, City day, Day complete or Passport behaves exactly as today (their entries are above the guard). Esc behaviour is unchanged. History never grows: one guard entry at most, re-pushed only after it was popped. Starting a new journey after one ended leaves one guard, not two. Start keeps the browser default (Back leaves).

**Never:** No router, no per-screen URLs, no `beforeunload` warning. No change to the rules layer, content or `sprint-status.yaml` (#104: only on main after merge). No Back handling for the first-visit Intro (EXPERIENCE row "back to Start") — out of scope.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Map root | Journey running, nothing open, Back | Map stays, same state, focus not moved | N/A |
| Map, Back twice | Back, then Back again | Still on the Map | Chromium may skip a guard pushed without user activation; see Design Notes |
| Sheet open | Route sheet open, Back | Sheet closes, Map stays (as today); a second Back also stays | N/A |
| Can't-continue | Journey failed, sheet shown, Back | Sheet stays; only "See your journey" moves on | N/A |
| Summary | Journey ended, Back | Summary stays | N/A |
| New journey | Summary → "New journey" → Start | Guard popped silently; Back on Start leaves (browser default) | N/A |
| Next journey | Start → New journey again | Exactly one guard entry again | N/A |
| Rejected start | `startJourney` rejected (#50) | Player stays on Start; no guard left behind | N/A |
| In-journey Intro | Map → Menu → How to play, Back | Back to the Map (EXPERIENCE: "back to where it was opened") | N/A |
| Playtest build | Journey over → Export | Guard popped; no stale `setScreen` on later Back | N/A |

</frozen-after-approval>

## Code Map

- `src/ui/hooks/useBackToClose.ts` -- shared history stack (`stack`, `pending`, `ownerOf`), `open`/`close({silent})`/`whenSettled`; push waits while a close is pending; unmount pops a left-behind entry (#65). Reuse as-is; change only if a test shows it cannot re-push from inside `onBack`.
- `src/ui/App.tsx` (`Screens`) -- screen state; `cityDayBack` / `passportBack` already use the hook; `beginJourney()` (event-handler path, also via `leaveIntro("firstVisit")`), the `starting` render resolution, `toStart()`, `onJourneyOver`, in-journey intro via `howToPlay`. Home of the new guard.
- `src/ui/sheets/CantContinueSheet.tsx:13-14` -- comment "Back is not trapped… (#100)"; update.
- `src/ui/screens/MapScreen.tsx:1-33` -- header comment on Back; update if it says Back leaves.
- `tests/setup.ts` -- `resetBackToClose()` after each test; keep.
- `tests/ui/useBackToClose.test.tsx`, `tests/ui/JourneySummary.test.tsx` (`renderSummary`, `history.replaceState` in `beforeEach`), `tests/ui/PassportApp.test.tsx` -- patterns for dispatching `popstate` in jsdom.
- `tests/e2e/map.spec.ts`, `tests/e2e/call-home.spec.ts` -- Playwright `page.goBack()` patterns; `city-day.spec.ts:49-54` asserts `history.state.worldboundSheet` on top (guard must not break it).
- `.docs/implementation-artifacts/deferred-work.md:37-39` -- D4 entry; mark done.

## Tasks & Acceptance

**Execution:**
- [x] `src/ui/App.tsx` -- add `journeyGuard = useBackToClose(onGuardBack)`; open it in `beginJourney()`; close it silently whenever the screen becomes Start (covers `toStart`, rejected start); `onGuardBack` re-opens the guard and, on the in-journey Intro, returns to the Map; update the header comment -- one strategy for all root surfaces (D4).
- [x] `src/ui/sheets/CantContinueSheet.tsx`, `src/ui/screens/MapScreen.tsx` -- correct the Back comments.
- [x] `tests/ui/BackGuard.test.tsx` (new) -- jsdom tests for every I/O row except the playtest and Chromium rows, using a real `history` with dispatched `popstate`.
- [x] `tests/e2e/back.spec.ts` (new) -- Chromium at 375 px: Back on Map stays; Back on summary stays; New journey → Start → Back leaves to `about:blank`.
- [x] `.docs/implementation-artifacts/deferred-work.md` -- mark the D4 entry done (#100).

**Acceptance Criteria:**
- Given any existing unit or e2e test, when the suite runs, then it passes without loosening its assertions.
- Given a journey that ended and a new one started from the summary, when the history is inspected, then it holds exactly one guard entry plus at most one entry per open sheet/screen.

## Design Notes

Guard state: push `{ worldboundSheet: true }` as today (the hook does it), so `city-day.spec.ts` keeps passing; the guard is just the bottom instance in `stack`.

Chromium's history-manipulation intervention skips entries pushed without user activation when the user presses Back. The first guard is pushed in a click handler; the re-push in `popstate` is not, so a rapid second Back may still leave. Any tap on the page activates the entry again. Record what the e2e run shows in Implementation Notes; do not work around it with timers or loops.

## Verification

**Commands:**
- `npm run lint` -- expected: no warnings
- `npx tsc -b` -- expected: no errors
- `npm test` -- expected: all pass, new BackGuard tests included
- `npm run test:e2e` -- expected: all pass, `back.spec.ts` included

**Manual checks (if no CLI):**
- Phone or Chrome device mode: Back on Map, Can't-continue and summary stays; after "New journey", Back on Start leaves.

## Implementation Notes

- `useBackToClose` is reused unchanged: `open()` from inside `onBack` re-pushes at once (the instance has already left `stack`, and no close is pending).
- The "close on Start" effect is keyed on the `screen` object, not `screen.name`. A rejected start resolves Start → "starting" → Start during one render, so the name never changes in a commit and a `screen.name` dependency left the guard behind (caught by the BackGuard rejected-start test; mutation re-checked).
- `toStart` also closes the guard silently before `onJourneyOver`, so the playtest Export leaves no guard (the unmount cleanup of #65 would pop it too). The Menu sheet has no history entry, so "New journey" from the reduced menu pops only the guard. `npm run test:e2e:playtest` passes (16).
- Existing tests that count `pushState` / `back()` now clear the `pushState` spy right after the journey starts (the guard is a deliberate, long-lived entry); their assertions are otherwise unchanged: `ArrivalFlow`, `CityDayApp` (2), `PassportApp` (helper), `Travel` (2). `ArrivalFlow` needed it because `waitFor(push × 2)` otherwise passed one push early, before the arrival card's entry.
- `JourneySummary.tsx` header said Back is not trapped (D4); corrected too.
- Chromium (Playwright `page.goBack()`): two Backs on the Map in a row, with and without a wait, and with a tap in between, all stayed on the Map. Playwright's `goBack` may not apply the history-manipulation intervention the way the browser's Back button does, so the rapid-second-Back case is not proven on a real phone; manual check still open.
- Mutation checks: without `journeyGuard.open()` 7 of 8 BackGuard tests fail and `back.spec.ts` fails at its first Back; with `screen.name` as the effect key, the rejected-start test fails.
- Verification: `npm run lint` clean, `npx tsc -b` clean, `npm test` 692/692 (3 runs), `npm run test:e2e` 58/58, `npm run test:e2e:playtest` 16/16.
- Step-03 matrix audit (orchestrator): the playtest row had no covering test, and following it found a bug. `toStart` closes the guard and the playtest shell unmounts the game at once, so the close's `popstate` reached no `useBackToClose` instance and its id stayed in the module-level `pending`. Every later `open()` (the next player's guard and every sheet) then waited for a popstate that never came, so browser Back no longer closed sheets for player 2 and later. Fix: one module-level `popstate` listener in `useBackToClose.ts` that calls `ownerOf(event)`, so each popstate settles its owner even with no instance mounted. Covered by the new `useBackToClose.test.tsx` test "#100: a popstate after every instance unmounted…" (failed before the fix, passes after). Change in `useBackToClose.ts` goes beyond "reuse as-is" in the Code Map, as the Code Map allowed when a test shows the need.
- After the fix: `npm test` 693/693, `npx tsc -b` and `npm run lint` clean. The first full `npm run test:e2e` run had 29 failures across unrelated specs (Start, touch targets, 200 % text); the two failing specs passed alone, and two further full runs passed 58/58, with `test:e2e:playtest` 16/16. Not reproduced; most likely load on the machine from parallel sessions. Recorded, not hidden.
- Review pass 1 patches (R1, R4, R5, R8): `onGuardBack` closes the Menu sheet when it is open (focus to Menu) and returns; new BackGuard test. `back.spec.ts` asserts after each Back that the guard is on top and the entry count did not grow, using Chromium's Navigation API (`navigation.currentEntry.index`, `navigation.entries().length`): plain `history.length` also counts forward entries left by closed sheets, which the guard's re-push drops, so it shrank (4 → 3) with correct behaviour. `act()` around `close()` in the hook test. "Resolved by #100" appended in `spec-3-2` (line 91) and `spec-3-3` (D4).
- Final verification after the patches: `npm run lint` clean, `npx tsc -b` clean, `npm test` 694/694, `npm run test:e2e` 58/58, `npm run test:e2e:playtest` 16/16.
- Manual test 2026-12-07 (Christian; results in #151): Chrome 158 on macOS and Safari on iPhone. A single Back is always caught, and so is Back, tap, Back. Two Backs in a row with no tap in between leave the game in Chrome, however slow (a 5 s pause too), and in Safari on the Map. Correction to the Design Notes and the comments: the limit is "a second Back with no user activation in between", not "a rapid second Back". Not fixable in a clean way (Chromium's anti back-trap intervention); the real mitigation is autosave (Story 6.1). Android pending (#151).
- Android 2026-12-12 (README run, #187; Christian observed): on a Samsung Galaxy S25 Ultra, Android 17, Chrome 158, two quick Backs on the Map left the game. Can't-continue and the Journey summary were not tried. Kept as a known limitation (Christian: "før #151 som kjent begrensning"); #151 closed as not planned.

## Spec Change Log

## Review Triage Log

Pass 1 (Blind Hunter BH, Edge Case Hunter EC, Verification Gap VG; triage by the orchestrator, 2026-12-07):

| # | Layer | Finding | Verdict | Evidence | Route |
|---|---|---|---|---|---|
| R1 | BH1, EC1 | Back with the Menu sheet open now does nothing (menu has no entry; the guard re-pushes and the menu stays). | medium | `MenuSheet` pushes no entry, so the popstate belongs to the guard; `onGuardBack` only re-pushes. EXPERIENCE: Back closes the topmost sheet. Before #100 Back left the page. | patch |
| R2 | BH2 | Playtest matrix row has no App-level test. | low | The mechanism (close, unmount, late popstate) is pinned by the new `useBackToClose` test; an App test needs the playtest shell, which only builds in playtest mode. | reject |
| R3 | BH3 | First-visit path (Intro "Let's go" → `beginJourney`) untested. | false | Same `beginJourney()` call as the tested path; no different outcome shown. | reject |
| R4 | BH4 | `back.spec.ts` assertions are weak: no `history.state` / `history.length` check. | low | `toBeAttached()` passes even if the guard was pushed twice; asserting the guard state and a stable length is a direct addition. | patch |
| R5 | BH5 | Older specs still say Back leaves the page (`spec-3-2:91`, `spec-3-3` D4). | low | Text is stale now; a one-line "resolved by #100" note is a direct addition and keeps BMAD artifacts consistent. | patch |
| R6 | BH6 | The rapid-second-Back caveat is not tracked as an issue. | low | Issues are proposed with the session log and need Christian's approval (CLAUDE.md), as in 3.3 R11. | reject (handled at wrap-up) |
| R7 | BH7 | Module-level listener duplicates under Vite HMR. | false | On re-run, the old listener calls the old `ownerOf` on the old arrays, which nothing uses; dev only, no wrong owner. | reject |
| R8 | BH8 | New hook test calls `close()` outside `act()`. | low | Direct correction. | patch |
| R9 | BH9 | Start test uses a synthetic popstate; `startOnMap` name in the rejected-start test. | low | No defect shown; naming only. | reject |
| R10 | BH10 | Back from the in-journey Intro does not return focus to the Menu button. | false | Same as the visible "Back to my journey" control (`leaveIntro("inJourney")`), which also focuses the Map headline. | reject |
| R11 | EC2, EC8 | Forward onto a closed sheet's entry is read as a Back on the guard; it re-pushes, and history grows. | low | Real but needs the Forward button (none on Android, rare in a phone game); a fix needs depth tracking in `history.state`. | reject |
| R12 | EC3, EC9 | Forward on Start onto the popped guard leaves an orphan entry; one Back does nothing visible. | low | Same Forward precondition; harmless (no state lost). | reject |
| R13 | EC4 | Reload mid-journey leaves stale entries; Back on Start needs an extra press. | low | Pre-existing for open sheets; now one entry more. No data loss (reload already ends the journey); `replaceState` cannot remove entries below. | reject |
| R14 | EC5 | New journey while a close is pending pushes the guard later, without user activation. | low | The pending window is the few ms between `back()` and its popstate; a human click cannot land in it. | reject |
| R15 | EC6 | A foreign popstate could settle a pending close. | false | The app has no hash links or other history users. | reject |
| R16 | EC7 | BackGuard: a cleanup `back()` popstate could land in the next test. | maybe-false | Would show as wrong push counts; 4 full runs passed. Settled by running BackGuard with `--sequence.shuffle` repeatedly. Low if true. | reject |
| R17 | VG | No verification gaps. | — | — | — |
