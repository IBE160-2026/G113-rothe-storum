---
title: 'Story 5.3 — Work shift UI, rank titles and transport icons'
type: 'feature'
created: '2026-12-08'
status: 'ready-for-dev'
baseline_commit: '2ce0a5ab108558ca54ba0256362a7f685c8461a9'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/implementation-artifacts/spec-5-1-shift-and-question-sequence-rules.md'
  - '{project-root}/.docs/implementation-artifacts/epic-5-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** 5.1 (#146) gives Work its rules, but the player cannot reach them: there is no shift offer, no quiz and no result screen, the Map still opens call home by itself when a shift could save the journey, the Journey summary has no rank title (FR-25), and the transport icons are stand-ins. 5.2's content may not merge before this screen exists (5.2 D2).

**Approach:** Build the Work screens from EXPERIENCE.md (city-day card work variant, Shift question, Shift result) on 5.1's queries, add the rank title to the Journey summary, swap in the chosen small transport icons, and bring EXPERIENCE.md in line with 5.1 and the PRD (UJ-3 with two shifts, the missing strings). One spec for all three (Christian, 2026-12-08, step 1). Lead Christian, reviewer Thomas.

**Decisions (Christian, 2026-12-08, step 2):**
- **D1 — One spec, kept whole above 1,600 tokens.**
- **D2 — The "how you travelled" stamp row is deferred.** The state keeps no trip history, so the row would change 5.1's `travel`, 6.1's `save.ts` and need Thomas's review. 5.3 ships only the small icons (route sheet, Travel home, arrival pill); the row, the large icons and the stamp badges are a buffer item for Thomas's Thursday stop (`deferred-work.md`).
- **D3 — A city without work shows a quiet hint.** After a city day there, the normal "Plan the day" card adds one hint line: "No work in {city} on this trip." (`NO_WORK_HERE`, new `work.unavailable` string).
- **D4 — The rank title is a mark next to "Goal reached".** A second line in the summary's marks row, "Rank: {title}", with the stamp icon, styled like the "Called home" tag. The lede ("a true explorer") is unchanged.

## Boundaries & Constraints

**Always:**
- AD-1/AD-3: the UI reads `shiftStatus`, `nextQuestion`, `lastAnswer`, `stuckPrompt` and dispatches `answerQuestion({ choice })`; it never checks an answer, computes pay or decides availability. New derived values (rank title, unlock target) are pure queries in `src/rules/queries.ts`.
- The rules pay per answer and add the day at the first answer (5.1 R3). The UI keeps both status chips at their shift-start values until the Shift result (EXPERIENCE → Work → Earnings pill), using a presentational snapshot taken at "Start a shift".
- Back during a question does nothing; the Shift result's "Back to the map" returns to the Map (EXPERIENCE → Back navigation).
- No timer, no countdown, no casino effects; targets ≥ 44 px; right/wrong by icon plus text, never colour alone; 375 px without horizontal scroll; light and dark themes.
- Copy in `src/ui/copy.ts` only, from EXPERIENCE.md → Copy templates; every new string goes into EXPERIENCE.md in the same PR.
- Rank title as FR-25: shown only on the summary of a `goalReached` journey; the stamp thresholds come from content (`goalStamps`, number of destinations), not new constants.

**Never:** no change to 5.1's rule behaviour, `config.work`, `totalDays` or the question schema (5.2 D1 owns `pictures`); no question files (5.2); no accommodation tiers or night-departure rows (cut, PRD §9.2); no sound; no edit of `sprint-status.yaml` on this branch (#104).

</frozen-after-approval>

## Code Map

- `src/rules/queries.ts` (l. 226–312, from #146) — `shiftStatus`, `nextQuestion`, `lastAnswer`, `stuckPrompt`: reuse as is. Add `rankTitle` and `shiftUnlock` here; `routesFrom` (l. 39) gives prices for the unlock target.
- `src/rules/types.ts` — `ShiftStatus`, `QuestionView`, `AnswerView`, `Outcome`, `ReasonCode` (5 Work codes). Add `RankTitle` and `ShiftUnlock` types.
- `src/ui/App.tsx` — `Screen` union (l. 50–60) and the end handling (Can't-continue sheet, summary). Add `{ name: "shift" }` and `{ name: "shiftResult" }`.
- `src/ui/screens/MapScreen.tsx:123–125` — the auto-open uses `callHomeStatus().offered`; change it to `stuckPrompt(game, content) === "callHome"` (5.1 R6). The manual "Call home" button stays on `offered`.
- `src/ui/components/CityDayCard.tsx` — header says "Not here: the [EXT] work variant"; add it (DESIGN.md l. 864: "Work a shift", meta line, `button-small` "Start a shift", `text-link` "Plan another day · €80").
- `src/ui/cityDayReason.ts` — pattern for a new `src/ui/workReason.ts` (reason code → copy line).
- `src/ui/screens/DayCompleteScreen.tsx` — layout the Shift result reuses (DESIGN.md l. 954, without a stamp).
- `src/ui/sheets/PolaroidSheet.tsx` — opened by "You saw this in your album" when `nextQuestion().sightId` is in `game.album`.
- `src/ui/hooks/useBackToClose.ts`, `src/ui/sheets/CantContinueSheet.tsx` — the existing "Back does nothing" pattern.
- `src/ui/screens/JourneySummary.tsx:150–165` — the marks row (goal line, Called home tag): where the rank title goes.
- `src/ui/components/Icon.tsx` — single-path `PATHS`, `plane` filled. The new icons are several stroked paths (viewBox 24, stroke 1.5, round caps): give transport modes a path list and drop the `filled` case. Sources: `.docs/content-review/style-test-transport-icons/final/{plane,train,bus}.svg` on `origin/story-5-2-copenhagen-paris`.
- `tests/rules/helpers.ts:34` — `sequenceFor(destId, sightIds)`; UI tests add it through `vi.mock("../../src/content/load")` as in `tests/ui/CantContinue.test.tsx:26`.
- EXPERIENCE.md — l. 179–182 (work copy), 271–280 (Work components), 418–430 (UJ-3), 474 (commit table still says `startShift/answer/finishShift`; 5.1 has one `answerQuestion` per question).
- `ARCHITECTURE-SPINE.md:72` → Rules API listing — has none of the Work queries yet (#146 did not add them): add 5.1's four, `answerQuestion` and the two new ones.
- `.docs/test-report/fr-test-map.md` → "Extension FRs" — add FR-25 and the FR-15 UI tests.
- Not on this branch yet: PR #147's PRD/epics (FR-25), `epic-5-context.md` (on the 5.2 branch). Its "Technical Decisions" (three actions, pay at finish) are older than 5.1 and are superseded by the 5.1 spec.

## Tasks & Acceptance

**Execution:**
- [ ] Branch: merge `origin/main` into `story-5-3-work-ui` (brings #147: FR-25, epics), with approval — the spec cites them
- [ ] `src/rules/types.ts`, `src/rules/queries.ts` -- `rankTitle(state, content): "tourist" | "globetrotter" | "worldbound" | null` (null unless `goalReached`; all destinations stamped → worldbound; more than `goalStamps` → globetrotter) and `shiftUnlock(state, content, moneyBefore): { target, price, reached: boolean, gap } | null` (cheapest route option from here priced above `moneyBefore` and within money → reached; else cheapest still above money → gap; none → null) -- FR-25, work.unlock
- [ ] `tests/rules/rank.test.ts`, `tests/rules/workUi.test.ts` -- `describe("FR-25 …")`: 5/6/7/8 stamps, goalNotReached and called home give null; `shiftUnlock` on UJ-3 (€240 → €336, Sydney €300 reached) and the dashed case
- [ ] `src/ui/copy.ts`, `src/ui/workReason.ts` -- `work.*`, `work.unlock`, `work.left` (singular "1 more shift"), `work.unavailable` + the D3 string, `rank.*` (D4: "Rank: {title}"), a11y answer names, `titles.shift`
- [ ] `src/ui/components/CityDayCard.tsx` (+ css) -- work variant when a city day was spent here: offer with `shiftStatus` values, "Start a shift", "Plan another day · {price}"; "Continue the shift" when `open`; unavailable reason line; the D3 hint; `homeUnreachable` warning as for city days
- [ ] `src/ui/screens/ShiftScreen.tsx` (+ css) -- question card, progress dots (icon + text), four answer rows, feedback box (`role="status"`, focus), earnings pill, "Next question", "You saw this in your album" → Polaroid sheet and back; Back does nothing
- [ ] `src/ui/screens/ShiftResultScreen.tsx` (+ css) -- "{n} of 5 correct · +€X", money and day before → after, unlock line (solid/dashed), work left, "Back to the map"
- [ ] `src/ui/App.tsx`, `src/ui/screens/MapScreen.tsx` -- shift screens in the flow; `stuckPrompt` for the auto-open
- [ ] `src/ui/screens/JourneySummary.tsx` (+ css) -- rank title as a mark (D4)
- [ ] `src/ui/components/Icon.tsx` -- the chosen small plane/train/bus icons (D2: small set only)
- [ ] `tests/ui/ShiftScreen.test.tsx`, `tests/ui/CityDayCard.test.tsx`, `tests/ui/MapScreen.test.tsx`, `tests/ui/JourneySummary.test.tsx` -- with a mocked TEST sequence: UJ-3-style shift end to end in jsdom, Back does nothing, chips frozen, each unavailable reason, auto-open suppressed while a shift is available, rank title
- [ ] EXPERIENCE.md -- UJ-3 with two shifts (€240 → €336 → €456, Day 18 → 19 → 20, then Sydney with €156), remove "(Comfort stay)"; new strings; the commit table matches `answerQuestion`; Shift result note "the chips catch up here" instead of "applied when the shift finishes"
- [ ] `ARCHITECTURE-SPINE.md`, `.docs/test-report/fr-test-map.md` -- the new queries; FR-25 and FR-15 UI rows

**Acceptance Criteria:**
- Given no question files (today's content), when any journey is played, then no screen shows a shift, every existing unit and e2e test passes unchanged, and the Map's call home auto-open behaves as before.
- Given a TEST sequence for the current city and a city day spent there, when the player starts a shift and answers 4 of 5 right, then each answer shows its feedback before "Next question", the chips do not change until the result, and the result shows "4 of 5 correct · +€96", the money and day before → after, the unlock line and "Work left in {city}: 10 questions, enough for 2 more shifts."
- Given an answered question, then all four rows are locked and `aria-disabled`, the pick and the right answer are named in text, and focus is on the feedback box.
- Given each `shiftStatus` reason, then the card shows its EXPERIENCE.md string, and with no city day here "Plan the day" stays primary.
- Given call home offered and a shift available, when the Map opens, then the Call home sheet does not open by itself and both actions stay reachable.
- Given a shift whose last answer ends the journey, when the player leaves the Shift result, then the existing Can't-continue/summary flow follows.
- Given a reached goal with 5, 6–7 or 8 stamps, then the summary shows "Tourist", "Globetrotter" or "Worldbound" as text; any other outcome shows none.
- Given the route sheet, Travel home and the arrival pill, then they show the chosen icons at 16–22 px in both themes.

## Design Notes

- **A resumed shift** (only once 6.1/#150 is merged: a reload lands on the Map with a shift open). The UI snapshot is gone and the state does not keep earlier answers. Chosen: the card says "Continue the shift", earlier dots show "Answered" (neutral), and the result drops "{n} of 5" for "Shift complete · {city}", with money and day after only. No rules change. `save.ts` on #150 already keeps `questionsUsed` and `lastAnswer`.
- **E2E:** real content has no question files until 5.2 merges (D2), so 5.3's tests are jsdom tests with a mocked sequence. The Playwright shift test (UJ-3 on the phone viewport) is added in the PR that merges the first city.

## Verification

**Commands:**
- `npm test` -- green, the new FR-25/FR-15 tests included
- `npm run lint && npm run build` -- no errors
- `npm run test:e2e` and `npm run test:e2e:playtest` -- green, unchanged

**Manual checks:**
- With a local TEST question file (not committed): UJ-3 in Tokyo at 375 px, light and dark, VoiceOver reads the answer names and the feedback.

## Implementation Notes

## Spec Change Log

## Review Triage Log

## AI Involvement

Spec drafted by Claude Code (Opus 5.5) for Christian on 2026-12-08 with bmad-build, from the 5.1 spec (#143/#146), the 5.2 spec and epic context (5.2 branch), the transport-icon style test, PRD FR-25 and §9.11 on `main` (#147), and EXPERIENCE.md/DESIGN.md. Claude found that the trip history for the "how you travelled" row does not exist in the state, and that EXPERIENCE.md's commit table and epic context still describe pay at the end of a shift.
