# Release readiness — core (Epics 1–4)

**As of 2026-11-28 20:00**, `main` = `44df8b0` (#93, #96 and #98 merged at 19:00). Compiled by Claude Code for Thomas from GitHub (PR states, CI) and a trial merge; to be updated as PRs merge. Code freeze: Sunday 13 December; submission: Tuesday 15 December (sprint plan).

## Stories

| Story | State | Where | Blocked by |
|---|---|---|---|
| 1.1–1.6 | ✅ merged | `main` | — |
| 1.7 Travel and travel home | ✅ merged (#73, `31c519b`) | `main` (sprint status on `main` still says "review"; #83 sets it to done) | — |
| 2.1 City day rules, 2.2 Fact cards and content | ✅ merged | `main` | — |
| 2.3 Arrival card and city-day card | 🟡 review fixes done (`6f02ffa`, `5bd0982`), `main` merged in, re-review requested | #83 | Christian's re-review |
| 2.4 City day and Day complete | 🟡 draft; the app integration is done and tested | #91 (on #83) | #92 `daysUsedAfter` (Christian), then review |
| 2.5 Passport and album | ⬜ not started | — | Christian |
| 3.1 End rules | ✅ merged | `main` | — |
| 3.2 Call home and Can't-continue | 🟠 spec only | #94 (draft) | Two UX decisions (Thomas): D1, and Can't-continue vs the arrival card |
| 3.3 Journey summary | 🟡 ready (no reviewer requested yet) | #101 | Thomas's review |
| 4.1 Journey and balance tests | ✅ merged | `main` | — |
| 4.2 E2e tests | 🟡 draft: UJ-1 to the end screen, home early, the 30-day limit, UJ-2 to Rome; CI e2e job | #95 (on #91) | #83 and #91; "expected summary" after #101; UJ-2 after #94/3.2 |
| 4.3 Accessibility pass | 🟡 #96 and #98 merged; #99 (report) approved, review notes done; #103 follows up #98 | from `main` | Merge of #99 and #103; the 2.5/3.2 screens; `document.title` per screen |
| 4.4 Playtest and report | ⬜ not started | — | A playable core (2.3, 2.4, 3.3 merged; 3.2 for UJ-2) |
| 4.5 README and repository | 🟡 first pass (draft) | #102 | Final check last |

Fixes and tests outside the stories: #93 (#82, flaky grid test) merged.

## Trial merge of #101 into the 4.2 chain (2026-11-28, scratch, not pushed)

`main` + #83 + #91 + #95 + #101 merged in a scratch worktree:
- **Conflicts:** additive in `MapScreen.tsx` (header comment), `Icon.tsx` (new icons on both sides), the FR map and `EXPECTED_ROWS` (both sides moved rows out of Flagged: FR-7 8, FR-8 10) and `sprint-status.yaml`. One real merge in `App.tsx`: the `map` case of #101 (`JourneySummary`, the reduced menu) needs the `cityDay` case and `onPlanDay={openCityDay}` from #91, about ten lines.
- **After resolving:** typecheck and lint clean; `npm test` 523/529. The 6 failures are #101's app tests in `JourneySummary.test.tsx`, whose journey now meets the arrival card after the trip to Copenhagen (the same change #83 made in 1.7's travel tests); with "Just passing through" added there: **529/529**.
- **E2e:** 17/19. UJ-1 (phone and desktop) expects the temporary headline "What an adventure."; the summary says "What an adventure, Ingrid.". #95 is updated after #101 and can then assert the whole expected summary (4.2 AC).

## Recommended integration order

1. ~~#93, #96, #98~~ — merged 2026-11-28 19:00.
2. **#83** (2.3) — review fixes done; it has merged #103's branch, so #83 and #103 can go in either order. **#99** and **#103** — approved / small.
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
