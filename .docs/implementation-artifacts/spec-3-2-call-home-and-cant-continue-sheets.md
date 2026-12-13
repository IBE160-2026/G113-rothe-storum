---
title: 'Story 3.2 — Call home and can''t-continue sheets'
type: 'feature'
created: '2026-11-28'
status: 'done'
route: 'dispatch'
baseline_commit: 'b2dd32848f8be0e8f5dc2fd14cef9ff37b326ef5'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/implementation-artifacts/epic-3-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The rules can offer call home and end a journey away from home (Story 3.1), but the player never sees either: there is no way to call home, and a failed journey goes straight to the summary without saying why (FR-12, FR-13, UX-DR3, UX-DR7).

**Approach:** Add a Call home sheet (opens by itself once per stay; reopens from "Call home" on the city-day card and in the route sheet) and a Can't-continue sheet (cannot be dismissed; "See your journey" opens the Journey summary). Every value comes from the rules queries and the game state; the UI computes no rule.

**Depends on:** Story 3.3 (PR #101). This branch (`story-3-2-call-home`) is stacked on `story-3-3-summary` (D3); the PR targets `main` once #101 is merged, after merging `main` in.

## Decisions (Christian)

| # | Question | Decision | Why |
|---|---|---|---|
| D1 (28.11, confirmed 28.11 evening) | Call home from the route sheet: stacked over it (CH1b) or inside it | **Inside it:** "Call home" swaps the route sheet's content to the Call home content, as Travel home does; "Not now" swaps back. The auto-opened sheet is its own sheet with the same content. Visible deviation from EXPERIENCE (Navigation model, CH1b); Thomas confirms as UX owner in review. | MapScreen keeps one sheet state and one `useBackToClose` (its pattern). The hook on `main` cannot stack; the fix Thomas mentioned is only on unmerged #91. |
| D2 (revised 28.11 evening) | "Call home" on the city-day card | **In 3.2.** `CityDayCard` is on `main` (#83) and leaves the button to 3.2. The earlier deferral to 2.4 is withdrawn. | The card now exists (Thomas, comment on #94). |
| D3 (28.11 evening) | 3.3 not merged yet | **Stack on the 3.3 branch**; keep 3.3's D6 (summary first, 3.2 puts the sheet in front). | Tests check the real summary; no rework after #101. |
| D4 (28.11 evening) | Order against the Arrival fact card | **Arrival card first, Can't-continue wins:** the Call home auto-open waits until the arrival card is closed; a trip that ends the journey shows Can't-continue and no arrival card. | EXPERIENCE: never over the Arrival card; an ended journey has no arrival. |
| D5 (28.11 evening) | CH2 day-bar strings missing from EXPERIENCE → Copy | **Take them from mockup CH2:** eyebrow "Call home" (stranded only), "Days left {n}", "Call home needs {n}", and the bar's spoken label shortened to "Days {first} to {N} are left. Calling home needs {days}, {over} too many." Marked [ASSUMPTION] in `copy.ts`; a matching row is added to EXPERIENCE → Copy (`end.stranded`). | The mockup is the UX source for CH2; the shorter label avoids listing every day past N. |

## Boundaries & Constraints

**Always:** `callHomeStatus().offered` decides whether call home is shown; confirm goes through `dispatch(callHome())`. Cost lines come from `days`, `stampsLost`, `daysUsedAfter` and the last stamp; day labels through `dayLabel()`. Modal sheet pattern (role, `aria-modal`, initial focus on the headline, Tab wraps, inert behind), English copy in `src/ui/copy.ts` with the EXPERIENCE keys, tokens only, 44 px targets, nothing by colour alone.

**Never:** no change in `src/rules/`; no sheet stacked over another (D1); no Call home over the Arrival card (D4); no animation of the emptied slot (static dashed ring only); no edit of `sprint-status.yaml` on this branch (#104).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Offer starts | A trip leaves every route from here unaffordable, 7 days fit | Arrival card first; when it closes, the Call home sheet opens once by itself: cost sentence, "Calling home ends your journey without the goal.", "Day {day} → {dayAfter}", "Stamps {n} → {n−1} ({city} removed)", "Slot {n} empties", "Fly home to Bergen" | N/A |
| Not now | Sheet open | Closes, focus to the Map headline; does not reopen by itself during this stay, also after leaving the Map and coming back (menu → How to play, City day) | N/A |
| Reopen (card) | Offered, city-day card | "Call home" button on the card opens the sheet; focus returns to it on close | N/A |
| Reopen (route sheet) | Offered, route sheet from here | "Call home" replaces the primary; it swaps to the Call home content; "Not now" swaps back (D1) | N/A |
| Confirm | "Call home" | The summary shows "Called home", "Goal not reached" | N/A |
| No stamps | 0 stamps, offered | `call.noStamps` copy, "Stamps 0 — nothing to remove", no ring | N/A |
| Stranded | Journey failed, `stranded`, 6 days left | Can't-continue: "Calling home takes 7 days — you only have 6 days left.", "This journey can't be completed.", day bar "Day {N} is the last day", "1 day too many" | N/A |
| Out of days | Journey failed, `outOfDays` | "You're out of days in {city}.", "This journey can't be completed.", no day bar | N/A |
| Can't dismiss | Can't-continue open | No ×; Esc and scrim do nothing; "See your journey" opens the summary | Back: Design Notes |
| Ends from a trip | Confirmed trip ends the journey away from home | Can't-continue opens, focus on its headline; no arrival card (D4) | N/A |
| Next journey | "New journey" after a failed journey, which fails too | Can't-continue shows again before the summary | N/A |

</frozen-after-approval>

## Code Map

- `src/rules/queries.ts` `callHomeStatus()`, `daysRemaining()`, `daysTotal()`; `src/rules/apply.ts` `callHome()` -- the only sources; do not change.
- `src/ui/screens/MapScreen.tsx` -- one `Sheet` union + one `back`; add `{ kind: "callHome" }`. `confirmTravel()` is the confirm pattern (silent `back.close`, `flushSync` dispatch); its `apply(...)` result also tells whether the trip ends the journey (then no arrival card, D4). The auto-open must cover: after the arrival card closes, and on Map mount (return from City day, Story 2.4). `useBackToClose` forbids pushing from an effect without a guard: StrictMode (`src/main.tsx`) must not push twice.
- `src/ui/App.tsx` -- "auto-open done for this stay" (the place id) lives here so it survives MapScreen remounts; also "See your journey pressed" (reset on New journey). For `outcome === "failed"` and not pressed, render MapScreen (inert) with the Can't-continue sheet instead of `JourneySummary`.
- `src/ui/sheets/RouteSheet.tsx` -- `view` state and the `TravelHome` swap are the D1 pattern; `noneFits` is always true when offered (`callHome.ts` `callHomeOffered`), so only the replacing primary is built.
- `src/ui/sheets/TravelHome.tsx` -- model for the `CallHome` content component (headline ref, before/after boxes).
- `src/ui/components/CityDayCard.tsx` -- add the optional "Call home" button (`map.card.callHome`); update the header comment.
- `src/ui/sheets/sheet.module.css`, `focusTrap.ts` `wrapTab`, `Stamp.tsx` `StampSlot` -- reuse.
- `src/ui/copy.ts` -- add `call`, `call.noStamps`, `end.stranded`, `end.outOfDays` (EXPERIENCE → Copy, lines 157–162); `Icon.tsx` already has `phone`.
- Mockups CH1a, CH1b, CH2: `.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/mockups/screens-final.html`.
- Test seam: `tests/ui/JourneySummary.test.tsx` renders with a prepared `GameState`; for App flows to failed states use an existing seam in `src/app/store.ts`/`content.tsx` or a test content fixture. Travel alone reaches "offered" on real content (Istanbul plane → Sydney plane → Istanbul plane: €50, 0 stamps); failed states need city days.

## Tasks & Acceptance

**Execution:**
- [x] `src/ui/sheets/CallHome.tsx` + css -- content: cost block, no-stamp variant, "Not now" (secondary), "Call home" (primary) -- FR-12.
- [x] `src/ui/sheets/CallHomeSheet.tsx` -- auto/reopened modal sheet around `CallHome` on the shared shell -- FR-12.
- [x] `src/ui/sheets/CantContinueSheet.tsx` + css -- stranded / out-of-days content, day bar, one primary; no close path -- FR-13.
- [x] `src/ui/screens/MapScreen.tsx`, `src/ui/App.tsx` -- auto-open once per stay, confirm, Can't-continue before the summary, focus -- FR-12, FR-13.
- [x] `src/ui/sheets/RouteSheet.tsx`, `src/ui/components/CityDayCard.tsx` -- persistent "Call home" -- FR-12.
- [x] `src/ui/copy.ts`, `EXPERIENCE.md` → Copy `end.stranded` -- copy; D5 strings added to the EXPERIENCE row as [ASSUMPTION].
- [x] `tests/ui/CallHome.test.tsx`, `tests/ui/CantContinue.test.tsx` -- every matrix row; `describe` names start "FR-12" / "FR-13"; one StrictMode test that the auto-open pushes one history entry.
- [x] `tests/e2e/call-home.spec.ts` -- 375 px: the travel-only path, auto-open, Not now, reopen from card and route sheet, confirm → summary.
- [x] `.docs/test-report/fr-test-map.md`, `tests/traceability.test.ts` -- FR-12/FR-13 UI rows, `EXPECTED_ROWS`, remove the FR-12 Flagged row.
- [x] `.docs/implementation-artifacts/epic-3-context.md` -- 3.2 dependencies as they are now (from #94, updated).

**Acceptance Criteria:**
- Given call home becomes offered, when the player is on the Map, then the Call home sheet opens once by itself and states that calling home ends the journey without the goal; "Not now" closes it and a "Call home" button stays while the condition holds (city-day card and route sheet).
- Given the journey ended away from home, when the rules set the outcome, then the Can't-continue sheet shows the stranded or out-of-days copy, cannot be dismissed, and "See your journey" opens the summary.

## Design Notes

- **Back on Can't-continue:** EXPERIENCE says Back does nothing. Like 3.3 (D4, #100), 3.2 does not trap Back; it leaves the page. Recorded deviation; #100 covers both. → Resolved 2026-12-07 by #100 (`spec-gh-100-back-trap.md`).
- **Stranded numbers:** left = `daysRemaining()`, over = `callHomeStatus().days − daysRemaining()` (display only), last day = `daysTotal()`; `{days}` form ("1 day", "6 days").
- **Map behind Can't-continue:** stays mounted and inert; chips read `JOURNEY_ENDED` behind the scrim, acceptable.
- **`available` vs `offered`:** with `callHome.price` 0, offered + fits means available; if `available` is ever false the primary is unavailable with its reason.

## Verification

**Commands:**
- `npm run lint`, `npm test`, `npm run build` -- exit 0, new FR-12/FR-13 tests included
- `PW_CHANNEL=chrome npm run test:e2e` -- all pass, including `call-home.spec.ts`

**Manual checks:**
- 375 px, light and dark: CH1a, CH1b (swapped), CH2 against the mockups; screenshots in `.docs/test-report/screenshots/story-3-2/`; keyboard only through both sheets.
- Mutation checks: drop the "once per stay" guard; let Esc close Can't-continue; show the arrival card on a failed trip -- each must fail a test.

## Implementation Notes

- **Auto-open:** one effect in `MapScreen` opens the sheet when the offer is pending (`callHomeStatus().offered` and App's `callHomeAutoShownAt` is not this place), no sheet is open and the menu is closed. That covers both the arrival card closing and a Map mount. The push goes through a 0 ms timer that the effect cleanup cancels, so StrictMode's double mount pushes one entry. A direct push in the effect fails the mount test (`FR-12 call home auto-open on Map mount`); the after-arrival case is an update, so StrictMode does not double it.
- **Once per stay** is the place id, reset on every `startJourney` together with "See your journey pressed". While call home is offered no route can be paid, so the player cannot leave the place until the journey ends.
- **Call home sheet × / eyebrow:** the sheet has the shell's × (DESIGN → Modal sheet; mockup CH1b). Mockup CH1b's eyebrow ("No route fits your €20") is not in EXPERIENCE → Copy, so it is left out.
- **No-stamp variant:** no slot row at all (no ring, no "Slot n empties").
- **0 days left (stranded on the last day):** the bar has no solid cells and the spoken label is `end.stranded.barLabelNone` [ASSUMPTION]; the headline then reads "… you only have 0 days left.".
- **Can't-continue role:** `dialog` (EXPERIENCE → Modal sheet), not CH2's `alertdialog`.
- **Icon:** a `home` stand-in was added to `Icon.tsx` for "Fly home to Bergen".
- **Test seam for failed journeys:** `tests/ui/CantContinue.test.tsx` wraps `loadContent` to shorten `totalDays` (11: stranded, 4: out of days) on the real content.
- **Screenshots** (`.docs/test-report/screenshots/story-3-2/`, light + dark, 375 px): CH1a, CH1b auto-opened and swapped, the city-day card with "Call home", and CH2 stranded on the real content (Rome plane, 7 Rome↔Istanbul buses, Istanbul → Sydney plane: Day 25, €140). The out-of-days sheet has no screenshot, because the real content needs city days to reach it. **Added 2026-12-12 (#118):** `ch2-out-of-days-light.png` and `ch2-out-of-days-dark.png` (buses between Copenhagen and Paris until Day 29, then the last bus to Copenhagen), and the keyboard-only pass through both sheets by Christian in Chrome: all steps passed, with a note on B2 (`.docs/test-report/keyboard-118-2026-12-12.md`).
- **Mutation checks run:** dropping the once-per-stay guard, letting Esc close Can't-continue, showing the arrival card on a failed trip, and pushing directly from the effect each fail at least one test.
- **Review patches (pass 1):** tests for the new-journey reset, stranded with 0 days left, no card button when not offered, the scrim; required `callHomeAutoShownAt`/`onCallHomeAutoShown`; `tests/e2e/cant-continue.spec.ts` (375 px, stranded by travel only); FR-9 row; EXPERIENCE rows for `call.unavailable` and `barLabelNone`.
- **Mutation checks re-run by the main session after the patches (2026-11-28):** no reset on New journey → 1 test fails; arrival card on a failed trip → 2 fail; once-per-stay guard dropped → 3 fail; Esc calls "See your journey" → 1 fails. Files restored and compared byte for byte.
- **After the patches:** `npm run lint` ok, `npm test` 532/532, `npm run build` ok, `PW_CHANNEL=chrome npm run test:e2e` 18/18.

## Spec Change Log

- 2026-11-28 (evening, before implementation): spec moved from PR #94 to `story-3-2-call-home` (stacked on 3.3). D2 reversed, D1 reason updated, D3 and D4 added (Christian); baseline moved to `b2dd328`.

## Review Triage Log

Review pass 1 (2026-11-28): Blind Hunter (BH), Edge Case Hunter (EC), Verification Gap (VG). Each finding was checked against the code by the main session.

| # | Finding | Verdict | Evidence | Route |
|---|---|---|---|---|
| VG1 | New-journey reset of `callHomeAutoShownAt` untested | medium | Only two-journey test never auto-opens; deleting the reset passes all tests | patch (test) |
| VG2 / BH8 | Stranded with 0 days left (`barLabelNone`) never rendered | medium | Reachable: `evaluateEnd` checks stranded first; no test hits the branch | patch (test) |
| VG3 | City-day card "Call home" absence when not offered untested | medium | Unconditional `onCallHome` would soft-lock the Map (sheet renders only when offered); no test fails | patch (test) |
| VG4 | `MapScreen.stampViews` (name, order) only tested with 0 stamps | medium (unverified on Map path) | App paths reach the offer with 0 stamps; stamps need city days (2.4); no store seam | defer |
| EC1 / EC10 | Optional `callHomeAutoShownAt`/`onCallHomeAutoShown`: without them the sheet reopens every time; mount test does not check once-per-stay | low | Only callers are App (passes both) and the `MountLater` harness (passes neither) | patch (required props, harness asserts no reopen) |
| BH18 / EC9 | Scrim check in "cannot be dismissed" skips silently if the sibling is missing | low | `if (scrim)` guard in the test | patch |
| BH7 | No browser test of Can't-continue at 375 px; day bar is the widest layout | medium | Stranded is reachable by travel only (implementer's screenshot path) | patch (e2e) |
| BH6 | FR-9 Flagged row still names 3.2 though the call-home part is tested | low | Test "an unavailable call home cannot be confirmed and says why" exists | patch (map row) |
| BH14 | `call.unavailable`, `end.stranded.barLabelNone` shipped without an EXPERIENCE row | low | Strings only in `copy.ts`; `call.close` follows the existing "Close" pattern, so not added | patch (doc) |
| BH19 | City day return (mount auto-open) only tested synthetically | medium (unverified) | City day (2.4) not on this branch | defer |
| BH1 | Screenshots missing from diff | false | The diff file excluded `*.png`; 10 PNGs exist in `.docs/test-report/screenshots/story-3-2/` | reject |
| BH2 | Mutation and keyboard results not recorded | false | Mutations listed in Implementation Notes and re-run by the main session (step 5); the keyboard pass is stated as not done, not claimed | reject |
| BH3 | Absolute local paths in the spec | low | Fix edits this spec; the Workspace line is dispatch context and is removed before commit | reject (spec edit) |
| BH4 | Spec Change Log misses D5; empty triage heading | low | Fix edits this spec | reject (spec edit) |
| BH5 | Some tests and the e2e file have no FR-map row | false | The map has one row per consequence, not per test; every consequence row points at a running test | reject |
| BH9 / EC7 | `over` unguarded; negative length throws | false | Stranded only when `callHome.days > daysRemaining()` (`end.ts`), so `over ≥ 1` | reject |
| BH10 / EC5 | Non-stranded failure shown as out of days | false | `outcome` "failed" is only set with "stranded" or "outOfDays" (`end.ts`) | reject |
| BH11 / EC2 / EC3 | Copy assumes `stampPenalty` 1 | low | Content sets 1; EXPERIENCE copy is written for one stamp; generalising adds branches | reject |
| EC4 | "No money needed" if `callHome.price` > 0 | low | Content sets 0; EXPERIENCE copy is fixed text | reject |
| EC6 | 1 day left reads "Days 11 to 11 are left" | low | Real but screen-reader only; fix needs a new branch and new copy (raised with Christian) | reject |
| EC8 | Headline could say "-1 days left" | false | Travel and city days never exceed the total, so `daysRemaining()` ≥ 0 | reject |
| BH12 | Hard-coded px in new CSS breaks "tokens only" | false | Existing sheets do the same (RouteSheet 13, ArrivalSheet 4 px values); colours and type are tokens | reject |
| BH13 | Secondary button style in three files | low | RouteSheet's copy predates this story; refactor, no named harm now | reject |
| BH15 | Esc/×/scrim in the swapped Call home view close the whole sheet | false | EXPERIENCE → Back navigation: on a swapped sheet "Not now" goes back, × and scrim close the sheet | reject |
| BH16 | Route sheet "Call home" styled secondary | false | Mockup CH1a `btn2` and DESIGN line 863 (`button-secondary`) | reject |
| BH17 | Effect depends on unstable `back.open` | false | `open` is a `useCallback` in `useBackToClose.ts` | reject |
| BH7b | `waitForTimeout(200)` negative wait in e2e | low | Slows the test by 200 ms; no flake shown | reject |
