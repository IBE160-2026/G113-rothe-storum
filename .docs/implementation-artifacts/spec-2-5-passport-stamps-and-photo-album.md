---
title: 'Story 2.5 — Passport, stamps and photo album (UI)'
type: 'feature'
created: '2026-11-28'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
baseline_commit: '4e8c4f833c8f6f6beb73c553421631bddfa9eddd'
context:
  - '{project-root}/.docs/implementation-artifacts/spec-stamp-and-stamp-slot.md'
  - '{project-root}/.docs/implementation-artifacts/spec-polaroid-and-polaroid-sheet.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The player earns stamps and album photos (Story 2.1 rules, 2.4 screens) but cannot open a passport to see them. The map strip only shows a count, and the Day complete "View album" button does not exist yet (FR-3 stamps on map, FR-22, UX-DR1).

**Approach:** Add a Passport screen with Stamps and Album tabs (mockups P1, P2). It opens from the passport strip on the Map (Stamps), from Menu → "Album" (Album) and from Day complete → "View album" (Album). "‹ Map", Esc and browser Back return to the opener. The strip is rebuilt from `StampSlot`/`Stamp` (#79). Built on `story-2-4-city-day` (#91), like 3.2 on 3.3 (Christian, 2026-11-28), for the `useBackToClose` fix `35effd0` and Day complete.

**Decisions (Christian, 2026-11-28):**
- D1, base: stacked on `story-2-4-city-day` (#91).
- D2, map marker: the circle with a check stays. Where the map draws a name label (current position or a pointer target), a stamped place gets a second, muted line, "stamped" (DESIGN → loupe labels). Overlapping Europe markers get no label, as in 1.6. The map key still says "Stamped".
- D3, copy: the P1/P2 copy that is not in EXPERIENCE (cover goal line, "Stamps {n}/{goal}", the tabs, "{k} to go", "{n} photos · one per sight", "Empty", the rule note, the second line of the empty album, `document.title` "Passport — Worldbound") is taken from the mockup. It is marked [ASSUMPTION] in `copy.ts` and in EXPERIENCE, and an issue for approval follows (as in 3.2 D5).
- D4, top row: as City day. "‹ Map" and the status line, with no logo or menu.
- D5, FR-3: covered by UI tests whose names start with "FR-3", with no row in the SM-1 map, because FR-3 is not SM-1. FR-22 and FR-1 (name on the passport) are moved from Flagged into the table.

## Boundaries & Constraints

**Always:** Every value comes from `GameState`, `Content` and the rules queries (AD-2, AD-3). Reuse `Stamp`, `StampSlot`, `Polaroid`, `EmptyPolaroid`, `resolveAlbumEntry` and `usePolaroidSheet` unchanged. All copy goes in `copy.ts`. State is never colour alone (NFR-5). Tabs follow EXPERIENCE → Tabs (`tablist`, `aria-selected`, `aria-controls`, arrow keys). Targets ≥ 44 px. Light and dark from tokens.

**Never:** No changes in `src/rules/`, `content/` or `sprint-status.yaml`. No new variants of Stamp or Polaroid. Do not add a Stamp `angle` prop: #101 (3.3) adds it, so the stamps here are drawn at 0° until #101 merges. No Nomad, "+N" badge or other [EXT] work. No changes to 2.4's City day logic.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| New journey | 0 stamps, empty album | Stamps: five numbered "Empty" slots, slot 1 "Next city day". Album: one wide `EmptyPolaroid` tile and no prints. Counts are 0 | N/A |
| Stamps earned | CPH day 3, PAR day 6 | Two 80 px stamps in earn order, each with its city and "Day N". Slot 3 is the next slot. Strip reads `EXPLORER · 2/5`; its name lists both cities | N/A |
| Album | 2 album entries | One Polaroid per entry, in album order, each exactly once. A tap opens the Polaroid sheet; × or Back returns focus to that print | Entry whose sight is missing from content: skipped |
| Opener: Map strip | strip tapped | Passport on the Stamps tab; "‹ Map" or Back → Map, with focus on the strip | N/A |
| Opener: Menu | "Album" tapped | Passport on the Album tab; back → Map | N/A |
| Opener: Day complete | "View album" | Passport on the Album tab; back → the same Day complete (stamp, prints) | N/A |
| Back with sheet open | Polaroid sheet open, Back | Only the sheet closes; Passport stays | N/A |
| Journey ended | outcome set | Menu has no "Album" (FR-13). The Passport is never shown over the end screens | N/A |

</frozen-after-approval>

## Code Map

- `src/ui/App.tsx` -- add `passport` to `Screen`, with `tab`, its own `useBackToClose` and focus back to the strip or the Menu button. On the 2.4 branch the `cityDay` case and `cityDayBack` are the pattern.
- `src/ui/screens/CityDayFlow.tsx` -- hosts the Passport over Day complete with a local state and its own `useBackToClose`, so `before` survives. Its Esc listener must not fire while the Passport is open.
- `src/ui/screens/DayCompleteScreen.tsx` -- add the "View album" secondary button (`dc.actions`). Prop `onViewAlbum`.
- `src/ui/components/StatusBar.tsx` + `.module.css` -- strip becomes one `<button>` (46 px). It gets the mode word with the count, five 28 px `StampSlot` or 30 px `Stamp` (`code` = `iata`, `aria-hidden`), and a chevron. Its name is `copy.status.stripLabel`. Prop `onOpenPassport`. It is also used on Day complete, where the strip is not a button.
- `src/ui/screens/MapScreen.tsx` -- passes `onOpenPassport` and `passportButtonRef` through.
- `src/ui/sheets/MenuSheet.tsx` -- optional `onAlbum` row after "How to play" (EXPERIENCE → menu, mockup MENU; corrected during implementation), passed only while the journey runs.
- `src/ui/screens/PassportScreen.tsx` + `.module.css` (new) -- back row, cover, tabs, Stamps page (3-column grid, 80 px stamps or 72 px slots), Album grid (`Polaroid size="album"`, alternating tilt). It uses `usePolaroidSheet()` and focuses the `h1` on mount.
- `src/ui/components/WorldMap.tsx` -- D2: the `stamped` sub-label under the name `<text>` (second `<text>` or `<tspan>`), class in `WorldMap.module.css`.
- `src/ui/copy.ts` -- `passport.*` block.
- Tests: `tests/ui/Passport.test.tsx`, `tests/ui/PassportApp.test.tsx` (new) and `tests/e2e/passport.spec.ts` (new). Update the strip queries in `MapScreen.test.tsx`, `CityDayApp.test.tsx` and `city-day.spec.ts` (`img` → `button`).
- `.docs/test-report/fr-test-map.md`, `tests/traceability.test.ts` -- D5. FR-22 goes from 4 to +N rows, and FR-1 from 7 to +1. The Flagged rows for FR-22 and FR-1 ("Stories 2.5, 3.3", rewritten to keep only the 3.3 part) are moved into the table.

## Tasks & Acceptance

**Execution:**
- [x] `src/ui/copy.ts` -- `passport` copy per D3, plus [ASSUMPTION] in EXPERIENCE → Copy templates (new row `passport`) -- one source for copy.
- [x] `src/ui/screens/PassportScreen.tsx` + css -- the screen as above -- P1/P2.
- [x] `src/ui/components/StatusBar.tsx` + css -- strip as a button from StampSlot/Stamp -- #79, UX-DR1.
- [x] `src/ui/App.tsx`, `MapScreen.tsx`, `MenuSheet.tsx` -- openers, history, focus return.
- [x] `src/ui/screens/CityDayFlow.tsx`, `DayCompleteScreen.tsx` -- "View album" and back to Day complete.
- [x] `src/ui/components/WorldMap.tsx` -- D2 sub-label -- FR-3 text on the map.
- [x] Tests for every matrix row, plus tab arrow keys, light and dark screenshots at 375 px in `.docs/test-report/screenshots/story-2-5/`, and updates to the FR map and `EXPECTED_ROWS`.

**Acceptance Criteria:**
- Given stamps earned, when the Map and Passport are shown, then stamped destinations are marked by shape or icon plus text, and the strip shows the count.
- Given the photo album, when it is opened, then each visited sight appears exactly once with photo and fact, and the album is empty at the start of a journey.
- Given the Passport cover, then it shows the mode, the traveller name (FR-1, default "Traveller"), the count and the goal line.

## Implementation Notes

Implemented 2026-11-28 by an implementation subagent from this spec, on `story-2-5-passport-album` (base `4e8c4f8`). Reviewed in pass 1 (see Review Triage Log); the review fixes are listed under "After review".

- **Files:**
  - new: `src/ui/screens/PassportScreen.tsx` and `.module.css`, `tests/ui/Passport.test.tsx` (18 tests), `tests/ui/PassportApp.test.tsx` (7), `tests/e2e/passport.spec.ts` (3), 16 screenshots in `.docs/test-report/screenshots/story-2-5/`
  - changed: `App.tsx`, `CityDayFlow.tsx`, `DayCompleteScreen.tsx` and `.module.css`, `MapScreen.tsx`, `MenuSheet.tsx`, `StatusBar.tsx` and `.module.css`, `WorldMap.tsx` and `.module.css`, `Icon.tsx` (`compass`, `info`, `chevron`), `copy.ts` (`passport.*`, `menu.album`, `map.stampedLabel`, `dayComplete.viewAlbum`), EXPERIENCE → Copy templates (row `passport`, [ASSUMPTION]), `fr-test-map.md`, `traceability.test.ts` (FR-1 7 → 8, FR-22 4 → 8), `contrast.spec.ts` (the Passport's two tabs, light and dark)
  - test queries updated: `MapScreen.test.tsx`, `CityDayApp.test.tsx`, `city-day.spec.ts` (strip `img` → `button`), and `CityDay.test.tsx` ("no stamp moment" now looks for the 96 px stamp only, since the strip draws 30 px stamps)
- **How the openers work:** App has a `passport` screen with its own `useBackToClose`; "‹ Map" closes silently and goes to the Map, Back runs `onBack`. Focus returns through a `returnFocus` ref and an App effect that runs after the Map's own headline focus. From Day complete, `CityDayFlow` hosts the Passport with a second `useBackToClose`; Day complete stays mounted with `hidden`, so `before`, the prints and the "View album" focus target survive. The flow's Esc listener returns early while the Passport is open (a ref set in the same handler), and the Passport's own Esc listener goes back.
- **Deviations and choices (to confirm in review):**
  - **The strip follows DESIGN → Slim strip**, a surface strip with a navy cover tab, not the old all-navy strip, so `StampSlot`/`Stamp` keep their default colours (no variant). It fits on one line at 375 px only with 2 px slot gaps and a 4 px right padding (checked in Chromium, light and dark); at 320 px or 200 % text the cover tab and the slot row wrap apart, with the chevron kept beside the slots.
  - **The empty album's second line sits under the `EmptyPolaroid` tile**, not inside it as in P2, because `EmptyPolaroid` is reused unchanged and takes no children.
  - **The empty tile always ends the album** (P2 shows it after the prints); on an empty album it is the only item.
  - **The stamp moment does not replay** when Day complete is shown again: `display: none` → visible restarts a CSS animation, so the class is dropped on `animationend` (`stampLanded`). With reduced motion there is no animation.
  - **"View album" is a `text-link`** under "Back to the map" (DESIGN → Day complete), not a second button style.
  - **Tabs:** besides the arrow keys, Home and End also move; activation is automatic. Both panels are rendered (the unselected one `hidden`), so `aria-controls` always points at an element. The panel has `tabIndex={0}`.
  - **The cover's `h1` is the mode row** ("Explorer passport", caps by CSS); it is focused on mount. The P1 count is shown as "Stamps **2/5**".
  - **"{k} to go" shows "0 to go"** once the goal is reached (Math.max); no string for that case exists.
  - **"Day {N}" in the goal line and "Day {n}" on stamps use a no-break space**, so the number never wraps alone (seen in the first screenshot).
  - **Map sub-label:** at the current position in Europe, "stamped" can touch a neighbouring marker (Paris, screenshot `map-strip-2-stamps-*`); D2 asks for it there, so it is left as is.
- **Mutation checks** (by hand, restored from a backup each time): without the `passportOpenRef` guard in `CityDayFlow`, 1 test fails (Esc on the Passport over Day complete left for the Map); without the App's focus return, 3 fail.
- **After review (pass 1):**
  - Fixes from the same subagent: findings 1 (`setLanded(true)` on "View album"), 2 (test that the stamp does not land again), 3 (assertion that Day complete is hidden) and 4 (the "stamped" line above the marker at the bottom edge, with a Sydney test).
  - Claude corrected the implementation's Menu order: "Album" now comes after "How to play" (EXPERIENCE → menu, mockup MENU). The spec's Code Map had said "before".
  - Claude's own mutation run (8 mutations, each file restored and compared byte for byte):

    | Mutation | Failing tests |
    |---|---|
    | Esc guard removed | 1 |
    | Album print duplicated | 5 |
    | Next slot off by one | 2 |
    | "stamped" on every label | 1 |
    | Strip without its opener | 4 |
    | "Album" also after the end | 1 |
    | Focus return removed | 3 |
    | Day complete not hidden | **0** at first |

    The last one exposed finding 22: the new assertion was empty, because it searched by the exact name, and the heading's name also includes the screen-reader suffix. Claude made the search match the start of the name, and after that 1 test fails.
  - "0 to go" (finding 9) has been added to the D3 approval list.
- **Not done here:** the issue for D3 copy approval (after the user approves the list), the session log, commit and push.

### Verification run (2026-11-28)

- `npm run lint`: ESLint and Prettier pass
- `npm test`: 36 files, **536/536** (511 before + 25 new); after review **538/538** (Claude, final run)
- `npm run build`: ok
- `PW_CHANNEL=chrome npm run test:e2e`: **20/20** (also after review), including `passport.spec.ts` (3) and the extended `contrast.spec.ts`
- Screenshots at 375 px, light and dark, taken with a scratch Playwright script against `vite preview` (not committed): Map strip empty and with 2 stamps, P1 empty and filled, P2 empty and filled, Day complete with "View album". `scrollWidth` 375 in both schemes.

## Spec Change Log

**2026-12-12 — #194, the Passport's back label from Day complete (Christian: "ja, gjør A for #194").** In the README run on 12 December, the tester opened the album with "View album" and pressed "‹ Map", expecting the Map; it returned to Day complete, as this spec decided. The behaviour is kept; the label now says where it goes. `PassportScreen` has a `backTo` prop (`"map"` by default, `"dayComplete"` from `CityDayFlow`), and from Day complete the button reads "‹ Back" (`copy.passport.backDayComplete`). Esc and browser Back are unchanged. EXPERIENCE → IA → Back navigation and Back control updated. Tests: `PassportApp.test.tsx` asserts "‹ Back" and no "‹ Map" from Day complete; the Map opener still finds "Map"; `passport.spec.ts` clicks "Back". Mutation check by Claude: without `backTo="dayComplete"`, 2 tests fail.

**2026-11-30 — merge of `main` (after #91 and #101) and #123 (Christian: "kjør på").**
- Merge conflicts resolved in `App.tsx`, `copy.ts`, `MenuSheet.tsx` and `fr-test-map.md`:
  - Menu order "How to play", "Album" (while the journey runs), "New journey" (only after it has ended, 3.3 D5), per EXPERIENCE → menu.
  - The Passport is never shown once the journey has ended; the Journey summary (3.3) takes the place of the temporary end screen, which `main` removed. The I/O row "Journey ended" holds: the reduced menu has no "Album".
  - `fr-test-map.md`: both FR-1 rows kept (Passport cover, Journey summary); the "Flagged" row each branch left for the other is gone. `EXPECTED_ROWS` FR-1 is 9 (7 + one per branch; the auto-merge kept 8).
- Auto-merged but broken, fixed by hand: `Icon.tsx` had `compass` and `info` twice (one each from 2.5 and 3.3). Kept 2.5's `compass` (same path as `i-compass` in the mockup) and 3.3's `info`. The Journey summary cover therefore uses 2.5's compass.
- `PassportApp.test.tsx` "journey ended" test rewritten for the Journey summary: no strip, the Menu has "New journey" and no "Album".
- #123: the **Never** clause on `angle` applied "until #101 merges". #101 is merged, so `PassportScreen.tsx` (80 px) and `StatusBar.tsx` (30 px) now pass `angle={destination.stampAngle}` (DESIGN → Stamp → Angle, NFR-1). Day complete's 96 px landing stamp stays at 0°, as on `main` (DayCompleteScreen header). Tests in `Passport.test.tsx` check the rotation; mutation check by Claude: removing either `angle` fails 1 test each.
- Screenshots retaken with a scratch Playwright spec (deleted after use), same state and 2× size as before: `map-strip-2-stamps-*`, `p1-stamps-filled-*`, `day-complete-view-album-*`.
- Verified after the merge and #123: lint ok, `npm test` 571/571, build ok, `PW_CHANNEL=chrome npm run test:e2e` 44/44.

## Review Triage Log

Pass 1 (Blind Hunter, Edge Case Hunter, Verification Gap; verified by Claude against the tree).

| # | Source | Finding | Verdict | Evidence / route |
|---|---|---|---|---|
| 1 | ECH, VG-other | Stamp lands again if "View album" is pressed within 600 ms: `display:none` cancels the animation, so `animationend` never fires | medium | `.screen[hidden]{display:none}` with `onAnimationEnd` only. Patch: mark it landed when the Passport opens |
| 2 | VG gap 1, BH | No test that the stamp moment does not replay after the Passport | medium | No `animationEnd` or `stampLanded` in `tests/`. Patch: test |
| 3 | VG gap 2 | No Vitest check that Day complete is hidden under the Passport; only e2e, which CI does not run | medium | `PassportApp.test.tsx` queries are scoped to the Passport. Patch: assertion |
| 4 | ECH | "stamped" under Sydney is clipped below the viewBox | medium | Sydney y 123.9; name at 131.3, sub-label at 138.3 > 132 (`VIEW.y + height`). Patch: put it above the marker when it would overflow |
| 5 | BH | `.foot` `align-items:center` shrinks "Back to the map" | false | `controls.primary` has `width:100%`; screenshot `day-complete-view-album-light.png` shows a full-width button |
| 6 | BH | `onAnimationEnd` may fire for child animations | false | `Stamp.module.css` has no animation; the only one is `land` on the wrapper |
| 7 | BH, ECH | Stamp with missing destination: strip shows a slot, Passport shows a stamp | false | Stamps come only from `spendCityDay` at a content destination; the content schema validates ids |
| 8 | BH | Strip shows 5 slots, Passport `max(goal, stamps)` | low | More than 5 stamps: strip still reads `n/5`; the "+N" badge is [EXT] (spec Never). Rejected |
| 9 | BH | "0 to go" is invented copy; `goal - stamps` in UI | low | Reachable (5 stamps before home). Not code: added to the D3 approval list. Arithmetic is display formatting, not a rule |
| 10 | BH | EXPERIENCE row writes 5 and Bergen literally | false | EXPERIENCE writes "5" and "Bergen" literally throughout (a11y, intro); consistent with the doc |
| 11 | BH | Nomad string added despite "no Nomad" | false | `copy.passport.mode` is keyed by `GameState["mode"]`; the type needs both keys. No Nomad behaviour added |
| 12 | BH | Sub-label 7 px too small | false | Same `font-size: 7px` as the existing name `.label` (1.6), scaled by the SVG the same way |
| 13 | BH | No non-visual "stamped" text for Europe / SR users | false | Strip name lists stamped cities (test "FR-3 the map strip reads…"); route sheet says "You already have your {to} stamp." (1.6 tests) |
| 14 | BH | Brittle selectors (`width='96'`, `span[style]`) | low | Works and is pinned to DESIGN sizes; fix needs test ids in shared components. Rejected |
| 15 | BH | Tests hard-code 30, 1500 − 70 − 102 against their header | low | Values are the fixture/real content; rejected as cosmetic |
| 16 | BH | `setTimeout(30)` waits in app tests | low | Same pattern as 2.4's `CityDayApp.test.tsx`; rejected |
| 17 | BH | Strip button name gives no action | false | EXPERIENCE → a11y defines the strip name exactly; the role "button" carries the action |
| 18 | BH | Spec Code Map stale (+N, City day) | rejected | Fix is a spec edit |
| 19 | VG-other | Story 2.5 e2e checks are not in CI | false | Repo policy (`ci.yml`: e2e local until Story 4.2); not this story |
| 20 | ECH | Empty tile says "next photo" when every sight is in the album | low | Needs 12+ city days; adds a branch. Rejected |
| 22 | Claude (mutation) | The assertion for finding 3 searched for the exact name `titleFirst`, but the heading's name also includes `titleFirstSr`, so the search never matched | medium | The mutation `hidden={false}` passed (0 failures). Fixed by Claude: the search now matches the start of the name. The mutation now fails 1 test |
| 21 | ECH | `passport` screen with `game === null` falls through to the Map | false | `game` is null only before the first journey; the Passport opens only from a running journey and no action clears `game` |

## Design Notes

**Why the Passport lives inside CityDayFlow when opened from Day complete:** App replaces the whole screen. If App hosted the Passport, CityDayFlow would unmount and lose `before`, so "back to Day complete" would be impossible. Two `useBackToClose` instances (Passport + Polaroid sheet) need `35effd0`, which is why the branch is stacked on #91.

## Verification

**Commands:**
- `npm run lint && npm test && npm run build` -- expected: all pass
- `PW_CHANNEL=chrome npm run test:e2e` -- expected: all pass, including `passport.spec.ts` at 375 px

**Manual checks:**
- Screenshots of P1 and P2, empty and filled, light and dark, compared with the mockups.
