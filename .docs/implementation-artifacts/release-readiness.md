# Release readiness — core (Epics 1–4)

**As of 2026-11-28 23:00**, `main` = `eb96504`: #93, #96, #98, #99, #83, #103 and #107 merged by Christian. A fresh clone of `main`, following the README only: `npm install`, `npm test` 494/494, build, lint, e2e 15/15 in 73 s. Compiled by Claude Code for Thomas from GitHub (PR states, CI) and a trial merge; to be updated as PRs merge. Code freeze: Sunday 13 December; submission: Tuesday 15 December (sprint plan).

## Stories

| Story | State | Where | Blocked by |
|---|---|---|---|
| 1.1–1.6 | ✅ merged | `main` | — |
| 1.7 Travel and travel home | ✅ merged (#73, `31c519b`) | `main` (sprint status on `main` still says "review"; #83 sets it to done) | — |
| 2.1 City day rules, 2.2 Fact cards and content | ✅ merged | `main` | — |
| 2.3 Arrival card and city-day card | ✅ merged (#83, `1ad7182`); street drawings still to come | `main` | #106 (Christian: `streetDrawing` schema and 8 SVGs); then one line in `MapScreen` (Thomas) |
| 2.4 City day and Day complete | 🟡 draft; `main` merged in (`ec8ea67`), only 2.4 in the diff | #91 | #92 `daysUsedAfter` (Christian), then review |
| 2.5 Passport and album | ⬜ not started | — | Christian |
| 3.1 End rules | ✅ merged | `main` | — |
| 3.2 Call home and Can't-continue | 🟠 spec only | #94 (draft) | Two UX decisions (Thomas): D1, and Can't-continue vs the arrival card |
| 3.3 Journey summary | 🟡 ready; `main` merged in by Christian (`2f0de00`), the arrival-card test changes done; checked by Thomas's session: lint, `npm test` 513/513, build, e2e 16/16 | #101 | Thomas's review decision |
| 4.1 Journey and balance tests | ✅ merged | `main` | — |
| 4.2 E2e tests | 🟡 draft: UJ-1 to the end screen, home early, the 30-day limit, UJ-2 to Rome; CI e2e job | #95 (on #91) | #83 and #91; "expected summary" after #101; UJ-2 after #94/3.2 |
| 4.3 Accessibility pass | 🟡 #96, #98, #99, #103, #107 merged; #110 long words at 200 % (ready); #105 `document.title` (draft, on #91); a regression audit after the sync found only the 320 px / 200 % overflows fixed in #110 and #91 | `main`; #110; #105 on #91 | #110 review; #105 after #91 and #101; the 2.5/3.2 screens |
| 4.4 Playtest and report | 🟡 plan, script, observation sheet and report template (#109, draft); automated pre-playtest checks in #95 (`pre-playtest.spec.ts`); the §9.3 lever is ready (balance test passes with 21 days). **No human playtest yet** | #109, #95 | 2.4, 3.3 and **3.2** merged (without Call home a player out of money is stuck); five players |
| 4.5 README and repository | 🟡 first pass (draft) | #102 | Final check last |

Fixes and tests outside the stories: #93 (#82, flaky grid test) merged.

## Trial integration of everything (2026-11-28 21:00, scratch, not pushed)

`main` (`81983a4`) + #83 (`15b11f8`) + #91 (`0706c02`) + #95 (`9bfa784`) + #101 (`8172b58`):
- Conflicts as below (one `App.tsx` merge, the rest additive).
- `npm test` **530/530**, lint and typecheck clean.
- `npm run test:e2e` **23/23** with three small changes, each already verified:
  1. `JourneySummary.test.tsx › playToSummary` (#101) closes the arrival card ("Just passing through") after the trip to Copenhagen.
  2. `summary-200.spec.ts` (#101) closes it when there is one (the same pattern as `text-200.spec.ts`, #103).
  3. `journeys.spec.ts` (#95) asserts the real Journey summary for UJ-1: "What an adventure, Ingrid.", "Goal reached", 16 days, €423, the five stamps by name, the two photos; home early reads "1 stamp, safely home — next time, 4 more.".
- Accessibility of the summary in that build: text contrast 0 failures (light/dark), no horizontal scroll and no target under 44 px at 320–1280 px with 100 % and 200 % text; the Polaroid no longer splits words (#101's `c1df345`).

The playable core then runs end to end in the browser: Start → travel → arrival card → City day with sights → stamp → more cities → travel home → Journey summary → New journey. Not yet: Call home and Can't-continue (3.2), Passport/album (2.5).

## Earlier trial merge of #101 into the 4.2 chain (2026-11-28 19:00, scratch, not pushed)

`main` + #83 + #91 + #95 + #101 merged in a scratch worktree:
- **Conflicts:** additive in `MapScreen.tsx` (header comment), `Icon.tsx` (new icons on both sides), the FR map and `EXPECTED_ROWS` (both sides moved rows out of Flagged: FR-7 8, FR-8 10) and `sprint-status.yaml`. One real merge in `App.tsx`: the `map` case of #101 (`JourneySummary`, the reduced menu) needs the `cityDay` case and `onPlanDay={openCityDay}` from #91, about ten lines.
- **After resolving:** typecheck and lint clean; `npm test` 523/529. The 6 failures are #101's app tests in `JourneySummary.test.tsx`, whose journey now meets the arrival card after the trip to Copenhagen (the same change #83 made in 1.7's travel tests); with "Just passing through" added there: **529/529**.
- **E2e:** 17/19. UJ-1 (phone and desktop) expects the temporary headline "What an adventure."; the summary says "What an adventure, Ingrid.". #95 is updated after #101 and can then assert the whole expected summary (4.2 AC).

## Process (#104)

`sprint-status.yaml` is changed only on `main` after a merge (Christian's #104, branch `gh-104-sprint-status-on-main`). Thomas's open PRs (#91, #95, #102, #105, #107) no longer change it.

## Recommended integration order

1. ~~#93, #96, #98, #99, #83, #103~~ — merged 2026-11-28.
2. **#110** (long words, 4.3) and **#108** (Christian's sprint-status rule) — ready, independent. ~~#107~~ merged.
3. **#101** (3.3) — after Thomas's review. If #83 is merged first, #101 merges `main` and adds "Just passing through" to `playToSummary` (`JourneySummary.test.tsx`); the rest merges cleanly.
4. **#92** (Christian, small rules change) → **#91** (2.4): merge `main`, resolve `App.tsx` as above, switch the day box to `daysUsedAfter`, mark ready.
5. **#95** (4.2): retarget to `main`, update UJ-1's end to the Journey summary and assert it, mark ready.
6. (4.3 is #99 and #103, see step 2.)
7. **#94 → 3.2** after the two UX decisions; then UJ-2 in #95's follow-up, and 4.3 over the new sheets.
8. **2.5** (Christian), then **4.4 playtest** (both), then **4.5** final check (both).

## Not yet tested

- Firefox, WebKit and iOS Safari (no Playwright browsers on macOS 13).
- A screen reader (VoiceOver) by a person.
- The README by someone outside the team.
- The playtest (4.4).

## Shortest safe path to a complete submission

Merge 2.3 → 3.3 → 2.4 (with #92) → 4.2 this week, so UJ-1 is playable and tested end to end on `main`. Decide D1 and the Can't-continue priority so 3.2 can be built; then UJ-2 in e2e. 2.5 (album) can follow in parallel. Playtest as soon as UJ-1 and UJ-2 run on `main`, then the final README check. Nothing in Epics 5–7.

## Test plan for the screens still to come (Stories 3.2 and 2.5)

When they are merged, Thomas adds (4.2 / 4.3):

| Screen | E2e (4.2) | Accessibility (4.3) |
|---|---|---|
| Call home sheet (3.2) | UJ-2 to the end: Rome with €20 on Day 11 → the sheet opens by itself once → "Call home" → summary "Almost there.", "3 stamps, safely home.", "Called home", Rome removed (epic-4-context UJ-2). "Not now" keeps the offer on the route sheet / city-day card | Dialog name and focus; Esc/Back = "Not now"; the cost before the confirm is in text; contrast and 44 px targets (`contrast.spec`, `touch-targets.spec`); 200 % text |
| Can't-continue sheet (3.2) | The UJ-2 edge case: the same position at 24 days used → "The adventure ends here.", stranded in Rome, 4 stamps kept | No close control; Esc/Back do nothing (EXPERIENCE → Back navigation); focus on its headline; the day bar's overflow is in words, not colour alone |
| Passport and album (2.5) | Open from the strip and from Day complete's "View album"; the stamps of UJ-1 and its two photos | Tabs with arrow keys; stamps named "{city} stamp"; empty slots named; `document.title` (#105 pattern); 200 % text and 320 px |

Also when they exist: `document.title` for the Journey summary and the Passport (#105 pattern), and the summary's stats in `contrast.spec` and `text-200.spec`.
