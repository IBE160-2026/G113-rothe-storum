# Epic 6 Context: Save and resume [EXT]

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Let a journey survive a closed tab or a reload: the game saves the journey in the browser after every committed action and, when the player comes back, offers "Continue journey" or "New journey". The game now goes online on GitHub Pages, where a phone that reloads a background tab would otherwise lose the journey, so autosave moves ahead of Work and ships as part of the `v1.0-core` fallback edition (core + autosave). This deliberately revisits the earlier group decision to keep saving out of the core. Only Story 6.1 is in scope; Nomad mode (6.2) will not be built this time. The epic has no detailed acceptance criteria in the epics file yet; the 6.1 spec defines them.

## Stories

- Story 6.1: Autosave and continue journey (in scope, final week)
- ~~Story 6.2: Nomad mode~~ (Won't this time)

## Requirements & Constraints

- The journey is saved in the browser after every completed (committed) action.
- Reopening the game with a saved journey offers "Continue journey" or "New journey".
- A saved journey that cannot be read (corrupt, or a different schema version) is discarded with a message; the game never crashes.
- If browser storage is unavailable, the game still runs (in-memory fallback) and Start shows one calm line saying the browser can't save the journey; the intro then shows every time.
- Privacy: storage holds only game state, the intro flag and the optional traveller name (plus the sound setting if that ever ships); nothing leaves the device. No accounts, no backend, no keys.
- 6.1 must not change the rules layer or game balance; it is small by design so it can be tagged as the fallback edition before Work starts.
- Schedule/cut rule: lead Christian, reviewer Thomas. If 6.1 is not merged by Thursday 10 December in the evening, it is cut and `v1.0-core` is the core alone. The Pages workflow is planned alongside it (by Wednesday 9).
- Tests are traceable: rules/unit `describe` blocks start with the FR id (`FR-20 ...`); the PR names Story 6.1 and FR-20. Reload/continue should be covered by Playwright e2e on the 375 × 812 viewport.

## Technical Decisions

- **One storage adapter:** only `src/app/storage.ts` touches browser storage. Every access is wrapped in try/catch with a working in-memory fallback. No `localStorage` calls anywhere else (the playtest record already follows this).
- **Save format:** `{ schemaVersion, state }`. Version 1 discards any save whose `schemaVersion` differs; no migrations until a second version exists.
- **Key prefix (shared origin):** on Pages the origin `ibe160-2026.github.io` is shared by every site in the organisation. All game keys stay under the `worldbound.*` prefix, and autosave never reads or clears keys outside it.
- **Rules stay pure:** `src/rules/` must not import storage, `window`, `src/app/` or React (lint-enforced). Saving and loading belong in `src/app/` (store/storage), not in rules.
- **What is saved:** only game state, which changes only through `apply(state, action, content)`. Saving hooks on successful commits; rejected actions leave state unchanged, so there is nothing new to save. Presentational state (current screen, open sheet and its step, drafts, zoom, banners, focus, "arrival card shown", "call-home auto-open done") is never saved.
- **Ended journeys:** once `outcome` is set, every action except `startJourney` is rejected. A restored ended journey should land on the Journey summary.
- **Copy and tokens:** all new strings go through `src/ui/copy.ts` using the EXPERIENCE copy keys; colours/spacing via `tokens.css`; CSS Modules, no UI kit.
- **Hosting:** the README run path stays local (`npm run dev`). A GitHub Actions workflow publishes the normal build of `main` to GitHub Pages under a sub-path, so Vite `base` is set for the Pages build only; local run and tests are unchanged. The playtest build is never published.

## UX & Interaction Patterns

- **Start with a saved journey:** "Welcome back" plus a read-only Saved journey card (cover band with passport mode, name and stamp count; detail line with city, "Day N of 30", money; five 26 px stamp slots with "N of 5 stamps"; 2 px `ink` border, `rounded.2xl`). The intro is skipped.
- "Continue journey" is the primary action and lands where the player left off (the Map, or the Journey summary for an ended journey). An in-progress shift would resume at its next question once Work exists.
- "New journey" with a saved journey asks first, with the existing Confirm block (data-loss confirm: the safe action is primary): "{journeyRef} ({city}, Day {day}, {stamps}) will be lost. It can't be brought back." with "Keep my journey" (primary) / "Start over". "Keep my journey" returns to the card unchanged; "Start over" opens the start form with the name prefilled. Initial focus never lands on a button in a confirm.
- **Unreadable save:** info banner "We couldn't read your saved journey, so it's been cleared. Fresh start!" over an empty start form; the intro flag is kept.
- **Storage off:** "This browser can't save your journey." (marked as an assumption in the UX spec); no saved card.
- Use the glossary wording exactly: "Continue journey", not "Resume".

## Cross-Story Dependencies

- Builds on the existing storage adapter (intro flag, last traveller name, playtest record), the Start screen (1.5), the menu New journey confirm, and the Journey summary (3.3).
- Must not change the core rules that passed the playtest; it is tagged into `v1.0-core` before Work (Epic 5) starts.
- Work (5.1–5.3) adds shift state (question index per destination, current shift) to game state later. Under the "discard on mismatched `schemaVersion`" rule, that change would either bump the version (discarding saves from `v1.0-core`) or need the v1 schema to tolerate it; decide in the 6.1 spec.
- The Pages workflow ships with `v1.0-core` and is the reason autosave matters online.
