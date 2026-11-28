---
title: 'Story 3.2 — Call home and can''t-continue sheets'
type: 'feature'
created: '2026-11-28'
status: 'ready-for-dev'
route: 'dispatch'
baseline_commit: '0f57e75df5f0c01f8137fa44069526fde4248bda'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/implementation-artifacts/epic-3-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The rules can offer call home and end a journey away from home (Story 3.1), but the player never sees either: there is no way to call home, and a failed journey jumps straight to the end screen without saying why (FR-12, FR-13, UX-DR3, UX-DR7).

**Approach:** Add a Call home sheet (opens by itself once per stay, reopens from "Call home" in the route sheet) and a Can't-continue sheet (no way to dismiss; "See your journey" opens the end screen). Every value comes from `callHomeStatus()` and the game state; the UI computes no rule.

**Depends on:** PR #73 (Story 1.7) merged; Story 3.3 (journey summary) merged first, by decision D6 in its spec. Implementation starts from the merge commit of both, and `baseline_commit` is updated then.

## Decisions (Christian, 2026-11-28)

| # | Question | Decision | Why |
|---|---|---|---|
| D1 | Call home from the route sheet: stacked over it (EXPERIENCE, mockup CH1b) or inside it | **Inside it:** "Call home" swaps the route sheet's content to the Call home content, as Travel home does; "Not now" there swaps back. The auto-opened sheet is its own sheet with the same content. **Needs Thomas's OK as UX owner** (asked on the PR); it is a visible deviation from CH1b. | One history entry per sheet. Stacking would need a history controller that closes only the top sheet, since `useBackToClose` closes every sheet with an entry on one `popstate`, and that hook is shared with the Polaroid sheet. |
| D2 | "Call home" on the city-day card | **Deferred to Story 2.4**, which builds the card (`deferred-work.md`). 3.2 puts the persistent button in the route sheet only. | The card does not exist yet. |

## Boundaries & Constraints

**Always:** `callHomeStatus().offered` decides whether call home is shown, `available` whether "Call home" commits; confirm goes through `dispatch(callHome())`. The day and stamp lines come from `days`, `stampsLost`, `daysUsedAfter` and the last stamp. Modal sheet pattern (role, `aria-modal`, initial focus on the headline, Tab wraps, inert behind), English copy in `src/ui/copy.ts`, tokens only, 44 px targets, nothing by colour alone.

**Never:** no change in `src/rules/`; no new sheet over the Arrival fact card or City day (the auto-open waits until no other card or sheet is open on the Map); no animation of the emptied slot (only a static dashed ring; EXPERIENCE → Motion has no row for it); no "Call home" on the city-day card (D2); no sheet stacked over another (D1).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Offer starts | Trip to Rome leaves €20, every route unavailable, 7 days fit | Map, then the Call home sheet opens once by itself: cost sentence, "Calling home ends your journey without the goal.", "Day 11 → 18", "Stamps 4 → 3 (Rome removed)", "Slot 4 empties", "Fly home to Bergen" | N/A |
| Not now | Sheet open | Closes, focus to the Map headline; it does not reopen by itself until the player arrives somewhere new (a city day in the same city does not count) | N/A |
| Reopen | Route sheet from Rome while call home is offered | "Call home" replaces the primary and swaps to the Call home content; "Not now" swaps back to the routes (D1) | N/A |
| Confirm | "Call home" | `apply(callHome)`; the end screen shows "Called home", "Goal not reached" | N/A |
| No stamps | 0 stamps, offered | `call.noStamps` copy, "Stamps 0 — nothing to remove", no ring | N/A |
| Stranded | Trip ends with call home offered and 6 days left | Can't-continue: "Calling home takes 7 days — you only have 6 days left.", "This journey can't be completed.", day bar (6 solid, end rule, "+1") labelled "Day 30 is the last day", "1 day too many" | N/A |
| Out of days | Journey failed, `failReason` `outOfDays` | "You're out of days in {city}.", "This journey can't be completed.", no day bar | N/A |
| Can't dismiss | Can't-continue open | No ×; Esc and scrim do nothing; "See your journey" opens the end screen | Back: see Design Notes |
| Ends from a trip | Confirmed trip ends the journey away from home | Can't-continue opens with initial focus on its headline, not on the Map | N/A |
| Next journey | "New journey" after a failed journey, then that journey fails too | Can't-continue shows again before the end screen | N/A |

</frozen-after-approval>

## Code Map

Paths after PR #73 (now in `../Worldbound-1-7`):

- `src/rules/queries.ts:149` `callHomeStatus()`, `src/rules/apply.ts:46` `callHome()` -- the only sources; do not change.
- `src/ui/screens/MapScreen.tsx` -- `confirmTravel()` is the pattern for the confirm (silent `back.close`, `flushSync` dispatch). Auto-open lives here: presentational state "auto-open done for this stay" (EXPERIENCE → State Model), reset only when `position` changes, so a city day in the same city (Story 2.4) does not reopen it.
- `src/ui/sheets/RouteSheet.tsx:94` `noneFits`, `:280` -- where "Call home" replaces the primary (CH1a). The `view` state and `TravelHome` swap are the pattern for D1.
- `src/ui/sheets/sheet.module.css` -- the shared shell from #77; new sheets use it.
- `src/ui/hooks/useBackToClose.ts` -- one entry per open sheet; `close({ silent })`.
- `src/ui/sheets/focusTrap.ts` `wrapTab` -- Tab wraps.
- `src/ui/components/StampSlot` in `Stamp.tsx` -- the emptied slot.
- `src/ui/App.tsx:97` -- the `outcome !== null` branch: keep `MapScreen` mounted with the Can't-continue sheet while `outcome === "failed"` and the player has not pressed "See your journey" (presentational state in `App`, reset on "New journey").
- `src/ui/copy.ts` -- add `call`, `call.noStamps`, `end.stranded`, `end.outOfDays` from EXPERIENCE → Copy. #73's `end.*` keys are the summary strings; keep them apart.
- `src/ui/components/Icon.tsx` -- add `phone`.

## Tasks & Acceptance

**Execution:**
- [ ] `src/ui/sheets/CallHome.tsx` + css -- new content component: cost block, no-stamp variant, "Not now" (secondary) and "Call home" (primary, unavailable with its reason if `available` is false) -- FR-12. Used by both the sheet below and the route sheet (D1).
- [ ] `src/ui/sheets/CallHomeSheet.tsx` -- new: the auto-opened modal sheet around `CallHome`, on the shared shell -- FR-12.
- [ ] `src/ui/sheets/CantContinueSheet.tsx` + css -- new: stranded and out-of-days content, day bar, one primary -- FR-13.
- [ ] `src/ui/screens/MapScreen.tsx` -- auto-open once per stay, confirm, focus return -- FR-12.
- [ ] `src/ui/sheets/RouteSheet.tsx` -- "Call home" button and the content swap (D1) -- FR-12.
- [ ] `src/ui/App.tsx` -- Can't-continue before the end screen -- FR-13.
- [ ] `src/ui/copy.ts`, `Icon.tsx` -- copy and icon.
- [ ] `tests/ui/CallHome.test.tsx`, `tests/ui/CantContinue.test.tsx` -- every matrix row, with `describe` starting "FR-12" / "FR-13".
- [ ] `.docs/test-report/fr-test-map.md`, `tests/traceability.test.ts` -- FR-12 and FR-13 UI rows.

**Acceptance Criteria:**
- Given call home becomes offered, when the player is on the Map, then the Call home sheet opens once by itself and states that calling home ends the journey without the goal; "Not now" closes it and a "Call home" button stays while the condition holds.
- Given the journey ended away from home, when the rules set the outcome, then the Can't-continue sheet shows the stranded or out-of-days copy, cannot be dismissed, and "See your journey" opens the summary.

## Design Notes

- **Back on Can't-continue:** EXPERIENCE says Back does nothing. Story 3.3 (D4) and Story 1.6 deferred trapping Back until a shared history strategy exists; 3.2 does the same, so Back leaves the page, as on the summary. Record it as a deviation.
- **Day labels:** "Day {day} → {dayAfter}" uses the same rule as #73 (`min(… + 1, N)`). When call home uses the very last day this shows one day too few; #90 decides the fix for every label at once.
- **No secondary "Call home":** EXPERIENCE also describes a secondary button for when some row still fits, but `callHomeOffered()` (`src/rules/callHome.ts:17`) is true only when every mode on every route from here costs more than the player has, so every row is unavailable whenever call home is offered. Only the replacing primary is built.
- **Stranded numbers:** the days left are `daysRemaining()`, the overflow is `callHomeStatus().days − daysRemaining()` (display only, both values from the rules), and the last day is `daysTotal()`. Use the `{days}` form ("1 day", "6 days").
- **Arrival card (Story 2.3, #83):** if it is merged first, the Call home auto-open waits until it is closed. Assumption, to confirm with Thomas: the Can't-continue sheet takes priority over the arrival card, since the journey has ended.
- **Map behind Can't-continue:** the Map stays mounted and inert. Its chips then read the rules' `JOURNEY_ENDED` reason ("Not available"); acceptable, since they are behind the scrim.

## Verification

**Commands:**
- `npm run lint` -- exit 0
- `npm test` -- all pass, new FR-12/FR-13 tests included
- `npm run build` -- ok
- `PW_CHANNEL=chrome npm run test:e2e` -- existing tests still pass (the UJ-2 e2e test is Story 4.2)

**Manual checks:**
- At 375 px, light and dark: CH1a, CH1b, CH2 against `mockups/screens-final.html`; keyboard only through both sheets; VoiceOver in Chrome reads the cost block and the day bar in words.
