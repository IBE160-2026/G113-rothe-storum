---
title: 'daysUsedAfter in cityDayPlan() for Story 2.4 (#92)'
type: 'feature'
created: '2026-11-28'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/planning-artifacts/architecture/architecture-worldbound-nomad-2026-11-13/ARCHITECTURE-SPINE.md'
  - '{project-root}/.docs/implementation-artifacts/spec-gh-71-travel-preview.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The City day screen in Story 2.4 (draft PR #91, Thomas) shows the before/after box "Day X → Day Y" before the player taps "End the day" (EXPERIENCE → Running total). `CityDayPlan` has `moneyAfter` but no day after the city day, so #91 computes `daysUsed + 1` in the UI. That is a rule in the UI, against AD-3. Thomas decided on 2026-11-28 that the rules layer owns this value (#92).

**Approach:** Add `daysUsedAfter: number | null` to `CityDayPlan` and compute it in `cityDayPlan()`, following `travelPreview().daysUsedAfter` (#71/#74). Decisions by Christian Storum (CSE), 2026-11-28:

- **Ok plan:** `daysUsedAfter` is `daysUsed` of the state that `apply(state, spendCityDay({ sightIds }), content)` returns. In the core that is `daysUsed + 1` (FR-8). The query reads it from `apply` instead of adding 1 itself, so the value cannot drift from the rule (same reasoning as #71). With [EXT] night departures (FR-23) the value then changes in the rules only.
- **Plan not ok at a destination:** `daysUsedAfter` is today's `daysUsed`, unchanged, as `travelPreview()` does for a rejected trip. The UI can always show a day.
- **At home:** `null`, like `stay`, `total` and `moneyAfter`.
- Tests in `tests/rules/cityDay.test.ts`: named cases plus a check in the existing AD-3 agreement grid. `ARCHITECTURE-SPINE.md` and `fr-test-map.md` updated where they describe `cityDayPlan`.
- Not in this change: replacing `daysUsed + 1` in `CityDayScreen.tsx` (#91, Thomas, after merge) and `sprint-status.yaml` (only on main, #104/#108).
- Branch `gh-92-days-used-after`. PR with `Closes #92`, reviewed by Thomas.

</frozen-after-approval>

## Implementation Notes

- `src/rules/types.ts`: `daysUsedAfter: number | null` on `CityDayPlan`, after `moneyAfter`, with a doc comment (meaning, rejected plan, home, UI label `min(daysUsedAfter + 1, N)`).
- `src/rules/queries.ts`: `cityDayPlan()` returns `daysUsedAfter: null` at home. At a destination it starts from `state.daysUsed` and, when `ok`, reads `daysUsed` from `apply(state, spendCityDay({ sightIds: [...sightIds] }), content)`. `queries.ts` already imported `apply` for `travelPreview` (#71), so no new dependency or cycle.
- Decision (mine): `apply` gets the caller's `sightIds` as given, not the de-duplicated `selected` set, so it sees exactly what `checkCityDay` saw. A first draft passed `[...selected]`; corrected before testing.
- `tests/rules/cityDay.test.ts`:
  - the two `toEqual` plans now include `daysUsedAfter` (1 for the empty draft at alpha, `null` at home);
  - new: "gives the day after the city day, with or without sights" (day 3 → 4, literal values);
  - new: "keeps today's day when the plan is rejected" for `NOT_ENOUGH_DAYS`, `NOT_ENOUGH_MONEY` and `INVALID_SIGHTS`;
  - the AD-3 agreement grid (small and real content) now checks `daysUsedAfter` against `apply` in every cell: `result.state.daysUsed` when ok, `state.daysUsed` when rejected, `null` at home.
- Mutation check, run by hand in this session (sed edit of `queries.ts`, `npx vitest run tests/rules/cityDay.test.ts`, restored from a backup):
  - `daysUsed + 1` always (ignores a rejected plan): 5 tests fail.
  - Never reading `apply` (`daysUsed` when ok): 4 tests fail.
- `ARCHITECTURE-SPINE.md`: the `cityDayPlan` row in the queries table names `daysUsedAfter`.
- `.docs/test-report/fr-test-map.md`: one FR-8 row for the new named test. `EXPECTED_ROWS` FR-8 went from 8 to 9 in `tests/traceability.test.ts`. #91 may also change FR-8 rows; whichever merges second resolves that line.
- `sprint-status.yaml` is not touched (#104/#108). No story status changes from this PR.
- Verified before review: `npm test` 32 files, 498/498. `npm run lint` and `npm run build` pass. `playwright test` 15/15. The mutation counts above are from this point.
- After the review patches: `npm test` 500/500, lint and build pass (the `it.each` table is typed `[string, Partial<GameState>, string[]]`, since `as const` made `album` readonly and failed `tsc`), `playwright test` 15/15. `EXPECTED_ROWS` FR-8 is now 10 (two new rows).

## Review Triage Log

Blind Hunter, one pass (10 findings; floor N = 4 from about 13.5 kB):

| # | Finding | Verdict | Route | Evidence / action |
|---|---|---|---|---|
| 1 | The plan does not say when the city day ends the journey (out of days) | medium | defer | Real: `apply` runs `withEnd`, so an ok plan on the last day ends the run. Not part of #92 (only `daysUsedAfter`). Entry in `deferred-work.md` for Story 2.4. |
| 2 | `ok` true but `apply` rejecting falls back silently to today's day | low | reject | `ok` comes from `checkCityDay`, the same check `applySpendCityDay` runs, and the AD-3 grid asserts agreement over both contents. A throw in a query would add a new failure mode for a state no test reaches. |
| 3 | No named test for the last day (N−1 → N) | low | patch | Added to "gives the day after…": day 9 → 10 in valid-small, `ok: true`. |
| 4 | Rejected cases miss `ALREADY_IN_ALBUM` and `JOURNEY_ENDED`; the test is not traced | low | patch | Both cases added. New FR-8 row in `fr-test-map.md`, `EXPECTED_ROWS` FR-8 9 → 10. |
| 5 | The ok test does not assert `ok` | low | patch | Uses `toMatchObject({ ok: true, daysUsedAfter })`. |
| 6 | The `cityDayPlan` JSDoc does not list the new value | low | patch | "days used after (#92)" added. |
| 7 | "`null` only at home" also covers an invalid position | false | reject | Same contract and wording as `stay`, `total` and `moneyAfter` ("The next three are `null` only at home"). `position` is a `PlaceId` that `apply` only sets from content. |
| 8 | Spec front matter still `in-progress`; no follow-up link for #91 | false | reject | `status` is set to `done` in Finalize (now). The #91 follow-up is in the frozen intent and in #92 ("Etterpå (Thomas)"). |
| 9 | `src/ui/dayLabel.ts` does not name `cityDayPlan().daysUsedAfter` | low | reject | Its header already lists `daysUsedAfter` as an input and City day as a user. Wiring City day is #91's change (Thomas); editing the UI file here would only add a conflict with #91. Mentioned in the PR. |
| 10 | EXPERIENCE.md does not say the day box comes from the rules | false | reject | Where a value comes from is architecture, recorded in ARCHITECTURE-SPINE (AD-3, queries table). EXPERIENCE describes what the box shows, which does not change. |
