---
title: 'Story 2.3 — Arrival fact card'
type: 'feature'
created: '2026-11-28'
status: 'in-progress'
baseline_commit: 'b571375a9465d95437b8be513db72e36ef4acd0d'
route: 'direct'
context:
  - '{project-root}/.docs/implementation-artifacts/epic-2-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
---

## Intent

**Problem:** A trip ends without any sense of place. FR-5 asks for a fact card on arrival, and the player cannot reread it later (FR-5, UX-DR1, UX-DR3).

**Approach:** Build the Arrival fact card as a sheet component first (this milestone), from `main` and without touching rules, content or schema. Wire it into the Map when Story 1.7 (PR #73) is merged, and add the street drawings once their ownership is decided.

Owner: Thomas (team split, PR #76 / #11).

## Acceptance Criteria (epics.md, Story 2.3)

| AC | Requirement | Status / evidence |
|---|---|---|
| 1 | On arrival at a destination, the card shows destination, day, money and the fact card, with "Plan the day" | ✅ Through the app: `tests/ui/ArrivalFlow.test.tsx` (AC1, 3 tests), e2e `arrival.spec.ts`, `travel.spec.ts`; component: `ArrivalSheet.test.tsx` |
| 2 | At the destination, reopening shows the same fact card | ✅ Through the app: `ArrivalFlow.test.tsx` (AC2), e2e `arrival.spec.ts`; components: `ArrivalSheet.test.tsx`, `CityDayCard.test.tsx` |

## Decisions (Thomas, 2026-11-28)

- **City-day card in 2.3 (option A):** Story 2.3 builds the full city-day card on the Map ("You're in {city}", "City day in {city} — {price}", stamp hint, "Plan the day", "About {city}"), because it is the entry to both the fact card (AC 2) and City day. The "Call home" button on it is Story 3.2 (Christian); the [EXT] work variant is not built.
- **Street drawings:** Christian owns the content schema and the `streetDrawing` data (`content/destinations.json`, `src/content/schema.ts`, `src/rules/types.ts`); Thomas owns rendering the drawing behind the Arrival fact card and the integration.
- **Story 2.4** waits until #77 (Polaroid) and #80 (Stamp) are merged; their components are not duplicated.

## Done in this milestone

- `src/ui/sheets/ArrivalSheet.tsx` (+ css), two modes:
  - **arrival:** eyebrow "You've arrived · Day {day} of {N} · {money}", "Welcome to {city}" / repeat "Back in {city}", trip pill "{Mode} from {from} · {days} · {price}", fact card ("About {city}" caption, 4 px ochre edge), "Plan the day" (unavailable with the reason when the city day is not possible), cost line, "Just passing through", stamp line.
  - **read:** the same fact card, no pill and no buttons; × closes.
- Availability, reason and stay price come from `cityDayStatus()` (AD-3). "Stamped" is the game state. The trip pill uses the option the player confirmed (UI state, passed in by the caller).
- Dialog semantics as the other sheets: `role="dialog"`, `aria-modal`, initial focus on the headline, `wrapTab` (#49), Esc and ×.
- `src/ui/components/CityDayCard.tsx` (+ css): the city-day card with eyebrow, title with the stay price from `cityDayStatus()`, stamp hint (first / repeat), "Plan the day" (unavailable with its reason) and "About {city}" (`aria-haspopup="dialog"`, reports its button so focus can return to it). Renders nothing at home.
- Street drawing rendering (2026-11-28, after the ownership decision): `ArrivalSheet` takes an optional `streetDrawing` content path and draws it at the top of the layer (375 × 520 safe area). EXPERIENCE asks for `currentColor` strokes in `ink` / `ink-dark`; an `<img>` cannot inherit that, so the SVG is a CSS mask filled with `--color-ink` and follows the theme. Decorative (`aria-hidden`). Checked in Chrome at 375 × 812, light and dark, with a sight SVG standing in (no street SVG exists yet). The SVGs need a transparent background, as EXPERIENCE says.
- `src/ui/components/Icon.tsx`: a `stamp` icon stand-in for the card's hint (DESIGN: ochre stamp icon).
- `src/ui/copy.ts`: `arrival.*` from EXPERIENCE → Copy (`arrival`, `arrival.repeat`, `arrival.unavailable` = `map.card.unavailable`) and `map.card.*` (`map.card`, `map.card.repeat`).

## Map integration (2026-11-28, after #73 was merged)

- `main` merged in (`553637a`); conflicts in `copy.ts` and `sprint-status.yaml` kept both sides.
- `MapScreen` (`48ed49e`): one sheet state (`route` / `arrival` / `about`) and **one** `useBackToClose` for all of them, so the route sheet's late `popstate` after a confirmed trip cannot close the arrival card that replaces it (the deferred push from the #73 review, finding 1). A trip to a destination opens the arrival card with the trip pill from the confirmed option; a trip home or one that ends the journey does not. Closing returns focus to the Map headline; "About {city}" returns it to the button.
- The city-day card sits above the resting panel at a destination (none at home).
- "Plan the day" goes through `MapScreen`'s `onPlanDay`; the App passes it in Story 2.4 (#91), which opens City day. Until #91 is merged the button does nothing, so #83 and #91 are meant to be merged one after the other.
- Story 1.7's travel tests now close the arrival card after a trip (1.7 AC1: "the arrival flow starts"); no assertion was removed.
- Also from Christian's review of #73: **#90** one `dayLabel()` helper (the route row showed "arrive Day 31" on a trip that uses the last day; requirements analysis on #90), **#89** Travel home's before/after boxes read "to" instead of an `aria-label` on a `<p>`, and "Not enough days" (#64) marked as confirmed.

## Dependencies (not done; no workaround in code)

Summary: **#73** for all wiring into the Map; ~~Christian's `streetDrawing` schema and data~~ (done, #106); **#77 / #80** only for Story 2.4, not for 2.3; **Story 3.2** for the card's "Call home" button.

1. ~~Opening after travel~~ and 2. ~~City-day card on the Map~~: done (see Map integration).
3. ~~**Street drawings**~~: done in #106 (`spec-gh-106-street-drawings.md`): a required `streetDrawing` field (`assets/streets/<id>.svg`) on every destination, 8 AI-generated SVG line drawings in `public/assets/streets/` (script in `tools/street-drawings/`), and `MapScreen` passes `destination.streetDrawing` to `ArrivalSheet`. Christian's NFR-8 check of the drawings is recorded in `public/assets/streets/README.md`.
4. **"Plan the day"** opens City day, which is Story 2.4. In 2.3 the caller decides; the component only reports the tap.

## Not in 2.3

City day screen and Day complete (2.4), the home-unreachable warning on the city day (2.4, Decision M), stamps and album (2.5).

## Verification after the Map integration (2026-11-28, Node 24.21.0, macOS 13.7.8)

- `npm run lint`: exit 0; `npm test`: **493/493** twice; `npm run build`: ok
- e2e: **5/5** with `PW_CHANNEL=chrome` (new `arrival.spec.ts`: arrival card, browser Back, About {city}, Esc, focus, no horizontal scroll at 375 px; `travel.spec.ts` with the arrival step)
- Mutation checks: no arrival card after travel → 10 fail; "About" in arrival mode → 1; no day cap → 1 (#90, days used 29); no "to" → 1 (#89)
- Manual: screenshots at 375 × 812, light and dark: the arrival card after Bergen → Copenhagen, and the Map with the city-day card

## Verification of the component milestone (2026-11-28, Node 24.21.0, macOS 13.7.8, worktree `story-2-3-arrival`, base `b571375`)

- `npm run lint`: exit 0
- `npm test`: 25 files, **416/416** (405 + 11 new: ArrivalSheet 6, CityDayCard 5), twice. After merging `main` (`7a3e499`, #74–#77, #80, #81, #84) and the street drawing: **457/457** twice (13 new in 2.3)
- `npm run build`: ok
- e2e: 3/3 (existing; no screen uses the card yet), local Chrome (#22)
- Mutation check (street drawing): without `aria-hidden` 1 test fails
- Mutation checks: an always-active "Plan the day" fails 1 test (sheet) and 1 test (card); buttons in read mode fail 1 test
- Not checked in a browser: no screen renders the sheet or the card yet (dependency 1)

## AI Involvement

Implemented by Claude Code (Opus 5.5) on Thomas's instruction to start the safe, independent part of 2.3. The dependencies above were raised for Thomas's decision rather than worked around.
