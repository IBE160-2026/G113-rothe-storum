---
title: 'Story 3.3 — Journey summary and new journey'
type: 'feature'
created: '2026-11-27'
status: 'done'
baseline_commit: '8f89d6d5240f2c2f755df3172982f4656203312c'
route: 'direct'
context:
  - '{project-root}/.docs/implementation-artifacts/epic-3-context.md'
  - '{project-root}/.docs/implementation-artifacts/spec-polaroid-and-polaroid-sheet.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
  - '{project-root}/.docs/planning-artifacts/architecture/architecture-worldbound-nomad-2026-11-13/ARCHITECTURE-SPINE.md'
---

## Intent

**Problem:** When the rules end a journey, Story 1.7 (PR #73) shows `TemporaryJourneyEnd`: a headline, the outcome and "New journey", but no stamps, album, days or money. The player cannot see what the journey achieved, so FR-14 is not met, and the FR test map still has "pending Story 3.3" rows for FR-14 (#67).

**Approach:** Replace `TemporaryJourneyEnd` with a `JourneySummary` screen that shows everything the rules already decided (`outcome`, `failReason`, `calledHome`, `stamps`, `album`, `daysUsed`, `money`) with the EXPERIENCE `sum.*` copy and the DESIGN → Journey summary layout. "New journey" returns to the Start screen with the last name prefilled. The rules layer is not touched: the summary only reads `GameState` and content.

**Covers:** FR-7 (arriving home shows the summary), FR-11 (goal line), FR-13 (only summary and "New journey" after the end), FR-14.

## Dependencies (all merged 2026-11-28)

- **PR #73 (Story 1.7, Thomas), `31c519b`:** adds `TemporaryJourneyEnd` and the `game.outcome` branch in `App.tsx`, which this story replaces.
- **PR #80, `a001c01`:** `Stamp` and `StampSlot`.
- **PR #77, `5c73b15`:** `Polaroid`, `EmptyPolaroid`, `PolaroidSheet`, `usePolaroidSheet` and `resolveAlbumEntry`.
- **PR #81, `a99baa3`:** `stampAngle` per destination in the content and schema (#78, part 1).
- The spec was written before they were merged (agreed in #11). `baseline_commit` is `main` after all of them.
- Story 3.2 (spec on PR #94) builds on this story: it puts the Can't-continue sheet in front of the summary (D6).

## Acceptance criteria (from epics.md, Story 3.3)

1. **Given** an ended journey, **when** the summary shows, **then** it shows the traveller name, stamps with destination names, the photo album, days used, money left, "Goal reached"/"Goal not reached", "Called home" when relevant, and the failure reason when relevant. A called-home journey shows "{stamps}, safely home." with no "next time" clause (Decision N, #66).
2. **Given** the summary, **when** the player taps "New journey", **then** the Start screen opens with the last name prefilled, and no other game action is possible from the summary.

## Decisions (Christian, 2026-11-27)

D1–D6 were decided by the story owner on 2026-11-27 and D7–D9 on 2026-11-28 (after the spec review against `main`), each following the recommendation.

| # | Question | Decision | Why |
|---|---|---|---|
| D1 | Polaroid size on the summary (deferred item BH9 from PR #77) | **Decided: 118 px is the width of the whole print**, not the photo height. `<Polaroid size="summary">` gives exactly that (PR #77, `56f0e4d`). | The J1 mockup sets `.albumstrip .polaroid{width:118px}` (`mockups/screens-core.html`). This settles BH9 with the design files, as the deferred item in PR #77 asks. |
| D2 | Who builds the 50 px stamp? `epic-3-context.md` says 3.3 uses "the stamp and polaroid components from 2.5", but #11 puts 3.3 before 2.5. | **Decided (Christian, 2026-11-27):** `Stamp` and `StampSlot` come in their own small PR before 3.3 (`spec-stamp-and-stamp-slot.md`, branch `stamp-component`). 3.3 uses them at 50 px, and 2.5 at 80 px. | The order changed in #11. Building it once avoids two stamp implementations. This is a deviation from the epic context. |
| D3 | Stamp angle: DESIGN asks for a fixed `stampAngle` per destination from content data, but `content/destinations.json` has none. | **Decided (Christian, 2026-11-27): 0°**, built into `Stamp`. Follow-up issue for `stampAngle` in content and schema (AD-7): #78. **Changed (Christian, 2026-11-28): use the angle.** #81 added `stampAngle` to the content, so 3.3 adds an `angle` prop to `Stamp` and passes each destination's `stampAngle` (#78, part 2). | 2026-11-27: adding a content field meant a schema change and content review, not needed for FR-14. 2026-11-28: that part is done in #81; the prop is a small change in a shared component that 2.4 and 2.5 also use, and avoids a separate PR. |
| D4 | Back on the summary "does nothing" (EXPERIENCE → Back). | **Decided: defer**, as Story 1.6 did for Back on the Map: Back leaves the page, as today. Record it as a deviation for the later navigation story. | Trapping Back needs a history strategy shared with the Map. Doing it for one screen only would be inconsistent. → Resolved 2026-12-07 by #100 (`spec-gh-100-back-trap.md`). |
| D5 | Reduced menu on the summary: "How to play" and "New journey". `MenuSheet` has only "How to play" today. | **Decided: add an optional `onNewJourney` prop.** The row is shown only when the journey has ended, and it goes straight to Start with no confirm (nothing can be lost). The in-journey "New journey" with its data-loss confirm stays out of scope. | EXPERIENCE says the confirm is for "a journey in progress". After the end there is nothing to lose. |
| D6 | Failed journeys before Story 3.2 (Can't-continue sheet). | **Decided: show the summary directly** for `failed`. 3.2 later puts the sheet in front of it with "See your journey". | `TemporaryJourneyEnd` is removed in full here, so there is no second temporary screen. |
| D7 | Empty album: `EmptyPolaroid` has the fixed text "Your next photo goes here", but EXPERIENCE → Empty album gives the summary "No photos this time. Sights are optional." | **Decided (Christian, 2026-11-28): `EmptyPolaroid` gets an optional `text` prop** (default `copy.polaroid.empty`). The summary shows the dashed tile with `sum.album`; the Album tab is unchanged. | One tile component, and the summary copy follows EXPERIENCE without showing two texts. |
| D8 | `sum.stats` has "{name}'s journey", but the spec and the J1/J2 mockups place it nowhere. | **Decided (Christian, 2026-11-28): accessible name only.** The summary's `<main>` gets `aria-label` "{name}'s journey" only when a name was given, otherwise "Your journey" (EXPERIENCE → `{name}`; corrected 2026-11-28 after review R1, see Spec Change Log). Nothing new on screen. | The name is already visible on the cover and in the headline; this uses the EXPERIENCE string without adding a line the mockups do not have. |
| D9 | Called home can leave 0 stamps (1 stamp, penalty 1), and "{stamps}, safely home." would read "0 stamps, safely home." | **Decided (Christian, 2026-11-28): "No stamps, safely home."**, still with no "next time" clause (Decision N). | Same wording as the 0-stamp travel case. |

## Scope

**In:** `JourneySummary` screen; reduced menu row (D5); `sum.*` copy in `src/ui/copy.ts`; the `angle` prop on `Stamp` (D3, #78 part 2); removal of `TemporaryJourneyEnd`, its test and the temporary `copy.end` strings; updating the #73 tests that read the temporary screen; FR-14 rows in the FR test map (#67).

**Out:** Can't-continue sheet (3.2); Passport and Album screens (2.5); Back trapping (D4); the in-journey "New journey" confirm; e2e for a full journey (4.2); the EXT "+N" stamp overflow (core cannot reach 6 stamps).

## Content of the summary (EXPERIENCE → Journey summary, DESIGN → Journey summary)

From top to bottom:

1. **Eyebrow:** "Journey complete · home in Bergen", or failed "Journey over · in {city}" (`sum.eyebrow`), where `{city}` is the current position's name.
2. **Headline with icon** in `{typography.display}`:
   - Goal reached: "What an adventure." (with a name: "What an adventure, {name}.")
   - Goal not reached at home: "Almost there."
   - Failed: "The adventure ends here."
3. **Lede:**
   - Reached: "{daysUsed} days, {stamps}, safely home — a true {modeWord}."
   - Not reached by travel: "{stamps}, safely home — next time, {5 − n} more.", or with 0 stamps "No stamps, safely home — next time, 5 more."
   - Called home (any number of stamps): "{stamps}, safely home." with no "next time" clause (Decision N); with 0 stamps "No stamps, safely home." (D9).
   - Failed: "{reason} Every route teaches something — try again?", with `{reason}` = "Stranded in {city} — no way home in time." or "Out of days in {city}."
4. **Goal line:** solid with icon and "Goal reached", or dashed with icon and "Goal not reached". Plus the **"Called home" tag** when `calledHome` is true (not interactive).
5. **Passport card:** a band in the Explorer cover tokens with the three-row cover info (mode / name, default "Traveller" / count "n/5"), then a wrapping row of five 50 px places: earned stamps (`Stamp` with the destination name below) and empty slots (`StampSlot`). An emptied slot after call home stays empty. No crossed-out stamps.
6. **Two stat tiles** in `{typography.serif-md}`, tabular numerals: "{daysUsed} days used" "of {N}", and "{money} left over".
7. **Album strip:** one `Polaroid size="summary"` per album entry (D1). Tapping one opens the `PolaroidSheet`, which closes back to the summary. With an empty album: `<EmptyPolaroid text={sum.album} />`, one dashed tile reading "No photos this time. Sights are optional." (D7).
8. **Tip** (at most one, `sum.tip`): called home "Next time, keep enough for a ticket out before your last city day."; stranded "Calling home takes {D} days. If you're low on money, call by Day {N − D + 1} so you still make it.", with D = `config.callHome.days` (7, giving "Day 24"); other outcomes have no tip.
9. **Footer:** "Every journey starts fresh from Bergen with €1,500." and `button-primary` "New journey".

Number and plural formats ("1 stamp", "3 stamps", money with €) follow EXPERIENCE → Format rules and the existing helpers in `copy.ts`. Values N (30), 5, €1,500 and the call-home days (7) come from `content.config`, not from the copy. The `<main>` carries `aria-label` "{name}'s journey" (D8).

The header has the logo and the menu button, as on the Map. The menu (D5) opens over the summary, which is then `inert`; closing it returns focus to the menu button. "How to play" opens the intro in its in-journey variant (no new copy), and leaving the intro returns to the summary.

## Code map

- `src/ui/screens/JourneySummary.tsx` (+ `.module.css`): new. Props: `game`, `onNewJourney`, `onOpenMenu`, `menuButtonRef`, `inert` (as `MapScreen`); content through `useContent()`. Reads only `GameState` and content. Uses `usePolaroidSheet()`; `<main>` is inert while either the menu or the Polaroid sheet is open.
- `src/ui/components/Polaroid.tsx`: `EmptyPolaroid` gets an optional `text` prop, default `copy.polaroid.empty` (D7); the header comment that only the Album tab uses it is updated.
- `src/ui/components/Stamp.tsx`: reused from #80 (D2), `<Stamp code={iata} label="{city} stamp" angle={stampAngle} size={50} />` and `<StampSlot numeral={i} size={50} />`. New optional `angle` prop in degrees, default 0 so existing callers are unchanged; the comment about 0° on line 4 is updated (D3). The stamp labels are new strings in `copy.ts`.
- `src/ui/App.tsx`: the `game.outcome !== null` branch (`:97`) renders `JourneySummary` instead of `TemporaryJourneyEnd`. "New journey" sets the Start screen; the name is prefilled from `App`'s own state, read from `storage.lastName()` (`App.tsx:34`).
- `src/ui/sheets/MenuSheet.tsx`: optional `onNewJourney` (D5); the header comment (`:2`) is updated.
- Comments and names that still mention the temporary end screen: `src/ui/screens/MapScreen.tsx:15`, `tests/ui/Travel.test.tsx:6` and the test name at `:102`.
- `src/ui/copy.ts`: `sum.eyebrow`, `sum.reached`, `sum.notReached`, `sum.failed`, `sum.stats`, `sum.album`, `sum.tip`, `sum.footer`. Remove #73's temporary `copy.end` block in full: EXPERIENCE uses the `end.*` keys for the Can't-continue sheet, which Story 3.2 adds (`end.stranded`, `end.outOfDays`).
- Tests from #73 that read the temporary screen, to update to the summary: `tests/ui/Travel.test.tsx:121–129` and `:167` (`copy.end.*`), and `tests/e2e/travel.spec.ts` ("Almost there.", "Goal not reached", then "New journey" to Start).
- Removed: `src/ui/screens/TemporaryJourneyEnd.tsx`, `.module.css`, and `tests/ui/TemporaryJourneyEnd.test.tsx`.
- `.docs/test-report/fr-test-map.md`: FR-14 rows point to the new tests (#67). FR-7 and FR-13 rows are updated where they named the temporary screen. In "Flagged", the FR-7 entry ("Arriving home shows the journey summary") moves to the main table, and the FR-1 entry keeps only the passport part (owner Story 2.5), with a new main-table row for the name on the summary.
- `tests/traceability.test.ts`: raise `EXPECTED_ROWS` for FR-1 and FR-7 by one each, and FR-14 by one for the split failure-reason row (review R3), and remove the `PENDING` / `PENDING_ALLOWED` exception and its header comment, so a later "pending" row fails.

## Tests

`tests/ui/JourneySummary.test.tsx`, with `describe` blocks named after the FR ids (AD-10):

- **FR-14 / UJ-1, goal reached:** 16 days, 5 stamps, €423, 2 polaroids. Expect "What an adventure.", the lede with "a true explorer", solid "Goal reached", five stamps with city names, no tip and no "Called home" tag.
- **FR-14 / UJ-2, called home:** Jonas, 17 days, 3 stamps (New York, Paris, London), €20. Expect "Almost there.", "3 stamps, safely home." with no "next time", "Goal not reached", the "Called home" tag, two empty slots and the called-home tip.
- **FR-13, stranded and out of days:** the failed eyebrow with the city, the reason line, "Goal not reached", and the stranded tip only for `stranded`.
- **FR-11, not reached by travel:** 3 stamps by travel gives "next time, 2 more." and no tag. 0 stamps gives "No stamps, safely home — next time, 5 more."
- **Called home with 0 stamps (D9):** "No stamps, safely home." with no "next time", and the "Called home" tag.
- **Accessible name (D8):** the summary's `main` is named "Jonas's journey", and "Your journey" with no name.
- **Empty album (D7):** one dashed tile with "No photos this time. Sights are optional." and not "Your next photo goes here"; in `tests/ui/Polaroid.test.tsx`, `EmptyPolaroid` without `text` keeps "Your next photo goes here".
- **No name:** "What an adventure." without a name, and the cover shows "Traveller".
- **New journey (AC 2):** tapping it shows the Start screen with the last name prefilled. The summary has no travel, city-day or call-home control.
- **Rejected start after a journey (#50, `deferred-work.md`):** with an ended journey in the store, a rejected `startJourney` from the Start screen keeps the player off the Map. This is the first story where `game !== null` can reach Start.
- **Stamp angle (D3):** in `tests/ui/Stamp.test.tsx`, `angle={-10}` rotates the stamp by −10°, and no `angle` keeps 0°. On the summary, each stamp uses its destination's `stampAngle`.
- **Polaroid:** tapping one opens the sheet, and closing it returns focus to the polaroid.
- **Menu (D5):** after the end, the menu has "How to play" and "New journey", and "New journey" goes straight to Start.
- **Not colour alone:** the goal line has words and an icon in both states.

Mutation checks to record in Verification: removing the Decision N branch of the lede, and showing the tip for every outcome, must each make a test fail.

Manual: screenshots at 375 px, light and dark, of UJ-1, UJ-2 and stranded; no horizontal scroll.

## Verification

Implemented 2026-11-28 by a Claude Code (Opus 5.5) implementation agent from this spec, in the worktree on branch `story-3-3-summary`. Not committed; not yet reviewed by a person.

**Files:**
- new: `src/ui/screens/JourneySummary.tsx` + `.module.css`, `tests/ui/JourneySummary.test.tsx` (22 tests)
- changed: `src/ui/App.tsx`, `src/ui/copy.ts` (`sum.*`, `menu.newJourney`; `end.*` removed), `src/ui/components/Stamp.tsx` (`angle`), `src/ui/components/Polaroid.tsx` (`EmptyPolaroid text`), `src/ui/components/Icon.tsx` (`compass`, `phone`, `info`), `src/ui/sheets/MenuSheet.tsx` (`onNewJourney`), the comment in `src/ui/screens/MapScreen.tsx`, `tests/ui/Travel.test.tsx`, `tests/e2e/travel.spec.ts`, `tests/ui/Stamp.test.tsx`, `tests/ui/Polaroid.test.tsx`, `tests/traceability.test.ts`, `.docs/test-report/fr-test-map.md`, `.docs/implementation-artifacts/deferred-work.md` (#50 and BH9 marked done, D4 recorded)
- removed: `src/ui/screens/TemporaryJourneyEnd.tsx`, `.module.css`, `tests/ui/TemporaryJourneyEnd.test.tsx`

**Deviations from the spec text:**
- **Days tile split as in the J1 mockup:** value "16 days" over "used of 30", not "16 days used" over "of 30". At 375 px "16 days used" in `serif-md` wrapped to two lines in its half-width tile (found in the screenshots). Read together it is the same sentence as `sum.stats`.
- **No "Empty" word under empty slots** (the J2 mockup has it): the spec and DESIGN → Stamp slot add "Empty" only on the Stamps page. Empty slots show their numeral and are hidden from screen readers; the cover's "3/5" carries the count.
- **No "Photo album · 2 photos" caption** over the album strip (J1 mockup): it is not in the spec or EXPERIENCE copy.
- **The #50 test lives in `JourneySummary.test.tsx`** with its own `startJourney` wrapper (the same as `App.startRejected.test.tsx`), which passes through unchanged for every other test.
- **The traceability self-test** now shows that a "pending Story 3.3" row fails as a missing test file.
- **City names under the 50 px stamps are `aria-hidden`**, since each stamp's accessible name is already "{city} stamp".
- **Icons:** `compass` (cover band), `phone` (Called home tag) and `info` (tip) are new inline stand-ins in `Icon.tsx`, like the existing ones.

**Commands (all run 2026-11-28 in the worktree after `npm ci`):**
- `npm test`: 28 files, 493/493 passed
- `npm run lint` (ESLint + Prettier check) and `npm run build`: no errors
- `npm run test:e2e`: 4/4 passed, including the updated `travel.spec.ts` (summary lede, "Goal not reached", "New journey" to Start, no horizontal scroll)

**Mutation checks** (by hand, `JourneySummary.tsx` restored from a backup each time):
- lede without the Decision N branch (called home gets the "next time" lede): 2 tests fail (UJ-2, and called home with 0 stamps)
- the called-home tip for every outcome: 3 tests fail (UJ-1, out of days, 3 stamps by travel)

**Manual:** screenshots at 375 × 812, light and dark, of UJ-1, UJ-2 and stranded, through a temporary Vite harness page that was deleted afterwards. `scrollWidth` was 375 in all six. The first round found the two layout problems above (stamps wrapping 4 + 1, the days value wrapping); both were fixed and checked again in a second round.

## Review Triage Log

Review on 2026-11-28 by three context-free sub-agents (Blind Hunter, Edge Case Hunter, Verification Gap) on the diff since `baseline_commit`, plus Claude's own read of the diff. Each claim was checked against the code before a verdict.

| # | Source | Finding | Verdict | Evidence | Route |
|---|---|---|---|---|---|
| R1 | Claude | D8 uses "Traveller's journey" with no name, but EXPERIENCE → `{name}` says "{name}'s journey" only when a name is set, otherwise "Your journey". | medium | EXPERIENCE.md:108. The spec's D8 (Claude's recommendation) was wrong; the code follows the spec. | Christian (2026-11-28): fix. D8 corrected, code and test patched. |
| R2 | Claude | Days tile reads "16 days" / "used of 30" instead of EXPERIENCE `sum.stats` "{daysUsed} days used" / "of {N}". | low | Deviation recorded in Verification; follows the J1 mockup, which the agent says fits at 375 px. | Christian (2026-11-28): keep the mockup split; deviation stays recorded in Verification. |
| R3 | Blind | FR-14 failure-reason row maps only the stranded test; the out-of-days test is unmapped. | low | `fr-test-map.md:115` names only `stranded: …`. Deleting the out-of-days test would not fail the guard. | patch |
| R4 | Blind | Empty stamp slots are `aria-hidden`, but their `<li>` is not, so the list announces blank items. | medium | `JourneySummary.tsx`: slot `<li>` has no `aria-hidden`; `StampSlot` without label hides only itself. | patch |
| R5 | Blind | `travelBus` in the test is `async` but awaits nothing. | low | `JourneySummary.test.tsx:366`; direct deletion. | patch |
| R6 | Blind, Edge | `failed` with `failReason: null` would read "Out of days". | false | `rules/end.ts:49,56` always sets the reason with `failed`; not reachable. | reject |
| R7 | Blind, Edge | An album whose entries all fail to resolve shows "No photos this time". | false | Album ids come only from `spendCityDay` with content sight ids (`INVALID_SIGHTS` otherwise); not reachable. | reject |
| R8 | Blind | Footer start money is fixed to Explorer. | low | Only Explorer exists in core content; Nomad is [EXT]. Fix adds a mode choice. | reject |
| R9 | Blind | Nomad copy and band class are untested. | low | Needed for the `JourneyMode` record type; [EXT] story adds tests. | reject |
| R10 | Blind | Spec and sprint status disagree (in-review / in-progress). | false | Mid-workflow state; step 5 syncs the sprint status. | reject |
| R11 | Blind | D4 deviation is not a GitHub issue; no `Closes #78` / `#67` planned. | low | Process: issues and PR text are proposed with the session log, with Christian's approval (CLAUDE.md). | reject (handled at wrap-up) |
| R12 | Blind | Traceability self-test reports a pending row only as a missing file. | low | Still fails, with the file named; an extra check adds complexity. | reject |
| R13 | Blind | Raw px in `JourneySummary.module.css`. | low | Same practice as `RouteSheet.module.css` (13 raw px) for mockup values; no named harm. | reject |
| R14 | Blind | MenuSheet deferred item keeps a stale reason. | low | Pre-existing item, not caused by this story. | defer |
| R15 | Blind | No test of menu and Polaroid sheet together; no-game-action test only without photos. | low | Each sheet is tested alone; `inert` is one expression. | reject |
| R16 | Blind | Focus goes to the headline after "How to play". | low | Same as every screen mount (Map, Start); spec does not ask otherwise. | reject |
| R17 | Blind | Spec `context` lacks epics.md and the PRD. | — | Fix is a spec edit. | reject |
| R18 | Blind | `state.game !== null && ended` in App is redundant; goal line has a touch-size min-height. | false / low | The null check narrows the type for `game={state.game}`; the min-height only adds vertical space to a non-interactive line (cosmetic, no harm named). | reject |
| R19 | Verification | No test pins `size="summary"` (D1). | low | Filed as defer: visual, covered by the manual screenshots. | defer |

## Spec Change Log

- 2026-11-28, review R1: D8 said "Traveller's journey" when no name was given, which contradicts EXPERIENCE.md:108 ("Your journey"). Claude's recommendation was wrong; Christian approved the fix. Amended D8 and the D8 test line; patched `copy.sum.stats.journey`, `JourneySummary.tsx` and the test instead of a full revert and re-derivation, since the change is one string and its condition. KEEP: everything else in the implementation.

## AI involvement

Spec drafted by Claude Code (Opus 5.5) on 2026-11-27 from epics.md, epic-3-context.md, EXPERIENCE.md, DESIGN.md, the J1/J2/CH3 mockups, PRD FR-7/11/13/14 and the open PRs #73 and #77. Claude recommended D1–D6, and Christian decided all six on 2026-11-27 (each as recommended). On 2026-11-28 Claude reviewed the spec against the code on `main` before implementation: it added the missing Code Map entries (traceability test, Flagged rows, stale comments, menu props, the tip's call-home days from config) and raised three open points, which Christian decided as D7–D9 (each as recommended).
