# Epic 4 Context: Verified, accessible and runnable core

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Prove the core game works and can be handed over, without adding features. The rules and the two core user journeys (UJ-1 Ingrid wins, UJ-2 Jonas calls home) are automated as rules tests and phone-viewport end-to-end tests, and a balance test over the real content protects the price design. An accessibility, theme and responsive pass makes the game usable on a phone, with a keyboard and with a screen reader. Five first-time players test it, supported by an optional playtest build that records each journey so the facilitator's observation sheet can be checked against exact game facts. The README and repository are checked so an examiner can run the game and the tests without asking the team. This epic is the evidence for the quality, UX, README and repository assessment criteria.

## Stories

- Story 4.1: Journey and balance tests (rules)
- Story 4.2: End-to-end tests on a phone viewport
- Story 4.3: Accessibility, themes and responsive pass
- Story 4.4: Playtest and test report
- Story 4.5: README, runnability and repository check
- Story 4.6: Playtest build

## Requirements & Constraints

- **Rules verified:** every testable consequence of FR-1, FR-4, FR-6 – FR-14 and FR-21 – FR-22 maps to at least one named passing test; the report shows the FR → test mapping.
- **Balance (Explorer, €1,500, 30 days, no work, real content):** ≥ 3 five-destination sets win without sights, ≥ 1 wins with a full album, no 6-stamp journey fits €1,500. Never lower prices to make tests pass. Expected UJ outcomes: UJ-1 ends home, 16 days used, €423, 5 stamps, 2 photos, goal reached; UJ-2 ends by call home with 3 stamps, €20, goal not reached (call home never reaches the goal).
- **E2E:** `npm run test:e2e` plays UJ-1 and UJ-2 through the UI at 375 × 812; no page scrolls horizontally.
- **Accessibility/responsive:** every screen and sheet at 375 px, tablet and PC, light and dark; targets ≥ 44 px; text contrast ≥ 4.5:1, non-text state ≥ 3:1; nothing by colour alone; works at 200 % text; zoom never disabled. 4.3 ends with a short manual test report (checked / failed / fixed).
- **Playtest:** 5 first-time players on phones, one journey each without help. Finish rate ≥ 4 of 5; ≥ 3 of 5 answer yes to "Did you at least once choose a faster and pricier (or slower and cheaper) transport mode because of the days?". If that fails, rerun the balance test at 21 days, adopt 21 days if balance still holds, otherwise keep 30 and try slower routes; log the decision. In the digital test (spec-4-6-digital-playtest, approved by Thomas 2026-12-02) the player answers the questions on the phone in the approved Norwegian wording, and SM-2b counts that answer; on paper the questions stay oral.
- **Playtest build (support instrument only):** optional; the approved paper protocol is what counts and the build must never delay the playtest (the digital test only if merged and checked on a real phone by the evening before the first session, tag `playtest-v2`; otherwise part 1 plus paper). The normal build must contain no playtest code and behave exactly as before. Records legs (from, to, mode, price, days), city days, call home, outcome, stamps, days used and money left, with times, keyed by P1–P5; the traveller name is never recorded, and the record is not called anonymous. A reload shows an interrupted-session screen with export/discard. Export shows the record plus one row for the report's Players table; "Delete" removes every `worldbound.*` key so the next player sees the intro. The record goes only to the facilitator's laptop over the local network, never the internet; if the laptop is unreachable, game and export still work. Part 2 (built, spec-4-6-digital-playtest): consent and seen-before on the phone, Q1–Q4 on the phone after the game, and the observation sheet as a laptop-only page with the approved fields in the approved order, saving every change, the record shown alongside; paper stays the fallback for a single session. Rejected: form services or hosted backends, unmoderated or pre-sent hosted links.
- **Runnable:** someone outside the team, using only the README, runs the game and tests on a clean machine in under 10 minutes; no accounts, keys, paid services or backend.
- **README and repository:** describes the app, prerequisites (Node ^22.22.2 || ^24.15.0 || ≥ 26), exact commands (including Playwright browser install and the playtest build line), folder structure, links to planning and process docs; external reference material (e.g. `architecture/technology.md`) labelled; photo credits where licences require. No secrets, `.env`, build output (`dist/`, `dist-playtest/`), `node_modules` or stray files; raw playtest JSON is never committed.

## Technical Decisions

- **Traceability:** rules test `describe` blocks start with their FR id; every PR names its story and FR ids, is reviewed by the other team member, and passes tests.
- **Test locations:** `tests/rules/`, `tests/balance/`, `tests/e2e/`, `tests/ui/`, `tests/content/`, `tests/fixtures/`. Journey and balance tests use real content.
- **Rules API in tests:** drive state only via `apply(state, action, content)` and its action creators; read availability via queries; read the end from state (`outcome`, `failReason`, `calledHome`); assert `ReasonCode`s, never copy. Rules are deterministic; money and days are integers.
- **Themes and copy:** colours only from `tokens.css` (fix contrast by changing tokens); copy only in `copy.ts`.
- **Playtest build:** `vite build --mode playtest` adds `src/playtest/`, lazy-loaded only in that mode behind a build-time gate. All storage access, including `worldbound.playtest.*` keys, goes through `src/app/storage.ts`. A preview-server plugin (`tools/playtest/server.ts`, loaded by `vite.config.ts` in playtest mode only) receives the record and writes it outside the repo (`~/Documents/Worldbound-playtest/records/`); the observation sheet page answers only on loopback. Scripts: `build:playtest`, `preview:playtest`, `test:e2e:playtest`, `playtest:report`. Facilitator screens reuse existing tokens; no rule, content or existing screen changes.
- **CI:** GitHub Actions runs lint, test and build on PRs and `main`, plus an e2e step for the playtest build. Hosting remains deferred.

## UX & Interaction Patterns

- **Back model** (Esc = browser/Android back): closes the topmost sheet; does nothing on Map, Can't-continue or Summary; City day, Passport and Day complete return to Map.
- **Keyboard and focus:** reading-order tabbing, visible focus ring; focus moves to the new `h1` on screen change and `document.title` updates; sheets are modal with focus trap, inert background and focus return.
- **Map:** SVG is `aria-hidden`; HTML buttons and destination chips form the accessible path.
- **Not colour alone:** unavailable = icon + reason + `aria-disabled`; warnings use glyph + "Heads up"; goal state always in words.
- **Reduced motion:** stamp, sheet and zoom animations instant; numbers never count up.
- **Layout:** 375 px reference, centred ~480 px column above that; at 200 % text, chips wrap and panels scroll.

## Cross-Story Dependencies

- 4.1 is done; its balance test provides the 21-day lever for 4.4 (balance already holds at 21 days on current content).
- 4.6 exists only to support 4.4 and leaves 4.4's acceptance criteria unchanged; it must merge and pass a real-phone check before the frozen playtest tag. Its additions to the playtest plan and report (consent sentences; counting rule for the digital test: a fault in the game is not finished, a fault in the playtest tooling is finished on paper and stays valid, discarded only if paper is impossible too; build/tag line) require both team members to renew their confirmations.
- 4.5 comes last and verifies commands and docs from all other stories, including the e2e run and the playtest build line.
- Playtest results gate Epic 5: no extension work while core tests or the playtest fail.
