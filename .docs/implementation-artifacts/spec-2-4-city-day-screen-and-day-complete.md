---
title: 'Story 2.4 — City day screen and day complete'
type: 'feature'
created: '2026-11-28'
status: 'in-progress'
baseline_commit: 'b49ee4bc'
route: 'direct'
context:
  - '{project-root}/.docs/implementation-artifacts/epic-2-context.md'
  - '{project-root}/.docs/implementation-artifacts/spec-polaroid-and-polaroid-sheet.md'
  - '{project-root}/.docs/implementation-artifacts/spec-stamp-and-stamp-slot.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
---

## Intent

**Problem:** The rules for a city day exist (Story 2.1), but the player cannot plan one, see the cost before committing, or see the stamp land (FR-8, FR-10, FR-21, FR-22, UX-DR1, UX-DR6, UX-DR7).

**Approach:** Build City day and Day complete as screens on `main`, with every value from the rules queries (`cityDayPlan`, `cityDayStatus`) and the commit through `spendCityDay` in the store (AD-2, AD-3). Reuse Christian's `Polaroid`, `usePolaroidSheet` and `Stamp` (#77, #80). Wire the entry ("Plan the day") into the App after Story 1.7 (#73) and Story 2.3 (#83), which change the same files.

Owner: Thomas (team split, #11 / #76). Reviewer: Christian.

## Acceptance Criteria (epics.md, Story 2.4)

| AC | Requirement | Status / evidence (`tests/ui/CityDay.test.tsx`) |
|---|---|---|
| 1 | Toggling up to 2 sights updates "End the day — €X" from rules queries; unaffordable sights show their reason; nothing is charged before "End the day" | ✅ AC1 (3 tests) |
| 2 | The home-unreachable warning (`cityday.warning`) from a rules query; "End the day" stays available (Decision M) | ✅ AC2 (2 tests) |
| 3 | "Back to map" before ending the day changes no money or days | ✅ AC3 |
| 4 | "End the day" → Day complete with the stamp (first city day), new polaroids; animation skipped with reduced motion | ✅ AC4 (3 tests) |
| 5 | A sight already in the album shows "In your album", is not selectable, and opens its Polaroid sheet for free | ✅ AC5 |

All five pass at the component and flow level, through the real store, and in the app since the integration below (`tests/ui/CityDayApp.test.tsx`, e2e `city-day.spec.ts`).

## Done

- `src/ui/screens/CityDayScreen.tsx` (+ css):
  - "‹ Map", `StatusBar`, "City day · planning", "A day in {city}" (repeat: "Back in {city}" + "No new stamp this time"), the stay line;
  - the warning line when `cityDayStatus().homeUnreachable`;
  - one sight card per `cityDayPlan().sights`: drawing, name, price, the fact (2 lines), an Add/Added toggle with `aria-pressed` and a name including the price. When unavailable: dashed card, block icon and "Not enough left after your stay — you'd have €N" (`moneyLeft`), `aria-disabled`. In-album sight: an "{sight} — in your album" line that opens its Polaroid sheet;
  - the running total footer: "Today: stay €X + {sight} €Y", total, money and day before/after boxes, a polite live region "Total €X, money after €Y", and "End the day — €X" (`aria-disabled` unless `plan.ok`).
- `src/ui/screens/DayCompleteScreen.tsx` (+ css):
  - first city day: the 96 px `Stamp` lands (600 ms, ease-out, `aria-hidden`, no animation with `prefers-reduced-motion`); eyebrow "{city} stamp added to your passport", headline "{city}, stamped." which also announces "{city} stamp added to your passport. {n} of 5." to screen readers, lede with "{n} of 5 … {toGo} to go" (5 of 5: "now get home to Bergen");
  - repeat visit: "Day complete", "Another day in {city}.", no stamp;
  - the summary card (Spent today with the stay and sights, Money left, It's now Day N with days left), "New in album" polaroids (omitted with no sights), "Back to the map"; focus on the headline and `document.title` "Day complete — Worldbound" (EXPERIENCE → Focus on change).
- `src/ui/screens/CityDayFlow.tsx`: connects the two screens to the store; "End the day" dispatches `spendCityDay`, and Day complete shows once the state has changed (accepted). A rejected day keeps City day with its draft.
- `src/ui/copy.ts`: `cityDay.*` and `dayComplete.*` from EXPERIENCE → Copy (cityday, cityday.repeat, cityday.sightUnavailable, cityday.warning, dc.first, dc.fifth, dc.repeat, dc.actions, a11y).
- FR map: the two FR-8 UI rows owned by Story 2.4 moved from Flagged into the table (FR-8 8 → 10).
- No change to `src/rules/`, `content/` or schema; no copy of Polaroid or Stamp.

## App integration (2026-11-28, after #73 was merged)

- This branch builds on #83 (`096ffd4` merges `story-2-3-arrival`), so **#83 is merged first**, then this PR.
- `App` (`9267de6`): "Plan the day" (arrival card or city-day card) opens `CityDayFlow`; "‹ Map", "Back to the map", Esc and browser Back return to the Map, which focuses its headline. The flow has one history entry (an App-level `useBackToClose`). A city day that ends the journey shows the end screen, as after travel.
- `useBackToClose.whenSettled`: "Plan the day" on the arrival card waits for the card's late `popstate` before City day pushes its entry. **Found in Chrome:** without it, that `popstate` popped City day's entry at once and the player was back on the Map. The e2e test fails without it; jsdom does not show the problem.
- Shared `dayLabel()` (#90) and `ToArrow` (#89) from #83 replace the local versions.

### Defect found by Story 4.2 and fixed here (2026-11-28, `35effd0`)

Closing a Polaroid sheet on Day complete (×, Esc or scrim) also took the player to the Map. **Root cause:** the sheet closes through `history.back()`, and that `popstate` reached every `useBackToClose` instance, so the App's City day flow took it for a Back. **Fix:** each `popstate` now belongs to exactly one instance: the oldest pending `close()`, otherwise the topmost entry (a real Back). A push waits while any close is pending. API unchanged; `tests/setup.ts` resets the shared state after each test. **Tests:** a Day complete regression test (× and Esc) and two hook tests; mutations fail 1 and 6 tests.

### Sight drawings at 4:3 (2026-11-28, `910a949`, #46)

The sight cards cropped the 4:3 drawings to squares (82 × 82, and 48 × 48 on the album line, `object-fit: cover`). Now 109 × 82 and 48 × 36 with `contain` (EXPERIENCE → Content assets). All 16 drawings checked in Chrome in light and dark mode; results on #46.

## Dependencies (not done; no workaround in code)

1. ~~Entry and return~~: done (see App integration).
2. **"View album"** on Day complete opens the Passport on the Album tab: Story 2.5 (Christian). Not shown until then.
3. **The stamp's rest angle** from `stampAngle` (#78 part 2, Christian; the content field is merged in #81). The stamp lands at 0° until `Stamp` takes the angle.

## Deviations and open points for decision

- **Day after the city day:** `cityDayPlan()` has no day field, so the "Day X → Day Y" box uses `daysUsed + 2` (one core city day, FR-8). That is a small rule in the UI (AD-3). **Decision (Thomas, 2026-11-28):** the rules layer owns it; issue **#92** asks Christian for `daysUsedAfter` in `CityDayPlan`, and the box switches to it before merge.
- **Day label on the last day (#90, from Christian's review of #73):** `min(daysUsed + 1, N)` can show "Day 30 → Day 30" when the day used is the last one. The same label rule is used here; it follows the UX decision on #90 (Thomas) and a shared helper.
- **Screen reader, before/after boxes (#89):** fixed here on 2026-11-28 (`3aee03f`) the way Christian proposed for Travel home: no `aria-label` on the `<p>`; the arrow is `aria-hidden` and a visually hidden "to" is read instead. Chrome's accessibility tree: "€1,270 to €1,190", "Day 6 to Day 7 of 30".
- **"Money's tight"** (`cityday.tight`, an [ASSUMPTION] copy line, not in the ACs) needs a rules query for the cheapest fare out of the city; not built.
- **Top stack:** DESIGN asks for the full passport cover on City day and Day complete; the existing `StatusBar` strip is used (a full cover is new UI that overlaps #79, Christian's StatusBar work).
- **Sounds** (stamp thud, closing chime) are not built.
- **Open question, a city day that ends the journey (Christian's review of #91, finding 4; not decided):** when the city day uses the last day (out of days) or leaves the player stranded, the end screen replaces City day at once, so Day complete (the stamp landing, "Spent today") is never shown for that day. EXPERIENCE and the Story 3.2 spec give Can't-continue priority (D4), but neither says whether Day complete comes first. **Current behaviour:** no Day complete; City day's history entry is popped (fixed 2026-11-29, finding 1). **Needs:** a UX decision by Thomas, after #114 is merged, so it is decided together with Can't-continue.
- **Open question, the third sight (finding 5; not decided):** with two sights chosen, the other sights show the generic "Not available" (the rules' `INVALID_SIGHTS`), and "Pick up to 2" stands above the list. EXPERIENCE has no copy for "you already picked 2". Kept as it is; new copy needs approval.

## Verification (2026-11-28, Node 24.21.0, macOS 13.7.8, worktree `story-2-4-city-day`, base `b49ee4b`)

- `npm run lint`: exit 0
- `npm test`: 27 files, **454/454** (444 + 10 new). In one of three full runs the known flaky rules test `cityDay.test.ts` grid (#82, unchanged here) failed; alone it passes 52/52.
- `npm run build`: ok
- e2e: 3/3 (existing; no route to the new screens yet), `PW_CHANNEL=chrome`
- Mutation checks (one per AC): unavailable sight addable → 1 fails; warning hidden → 1; "‹ Map" charging → 1; no stamp on the first day → 1; reduced-motion rule removed → 1; album sight as a toggle → 1
- Manual, Chrome at 375 × 812, light and dark, through a temporary harness page that was not committed (the screens have no route yet): the plan with a selected sight, low money in Rome (unavailable Vatican Museums with its reason), the warning in Sydney, a repeat visit in Paris (album line), Day complete with stamp, summary and polaroid; no horizontal scroll. Keyboard only: Tab from the headline to the toggles and "End the day", Space toggles, Enter ends the day and focus lands on the Day complete headline; the polaroid opens its sheet and Esc closes it.

### Update 2026-11-28 (after Christian's approval of #73)

- `npm run lint`: exit 0; `npm run build`: ok; `CityDay.test.tsx` 10/10.
- `npm test`: 453/454 in three full runs; the one failure each time is the known rules test `cityDay.test.ts › … grid over real content` hitting Vitest's 5 s timeout (#82). Alone it passes (1.7 s, 52/52). `src/rules/` and `tests/rules/` are unchanged on this branch; #82 needs the same treatment as #84 (Christian).

### Verification after the App integration (2026-11-28)

- `npm run lint`: exit 0; `npm test`: **507/507** twice; `npm run build`: ok
- e2e: **6/6** with `PW_CHANNEL=chrome`, including `city-day.spec.ts` (arrival → Plan the day → a sight → End the day — €102 → Day complete with the stamp, reduced motion → Back to the map with "1 of 5 stamps: Copenhagen" → a second city day, browser Back → Map; no horizontal scroll at 375 px)
- Mutation checks: without `whenSettled` the e2e test fails in Chrome; without the flow's history entry the Back test fails

## AI Involvement

Implemented by Claude Code (Opus 5.5) on Thomas's instruction to start Story 2.4 while #73 is in review. The AI found the missing day field in `cityDayPlan()`, the rules query that "Money's tight" would need, and the overlap with #79, and raised them as open points instead of adding rules or new shared UI.
