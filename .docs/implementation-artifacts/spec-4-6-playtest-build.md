---
title: 'Story 4.6 — Playtest build'
type: 'feature'
created: '2026-11-30'
status: 'ready-for-dev'
baseline_commit: 'b97321c'
route: 'direct'
context:
  - '{project-root}/.docs/planning-artifacts/sprint-change-proposal-2026-11-30.md'
  - '{project-root}/.docs/test-report/playtest-plan.md'
  - '{project-root}/.docs/test-report/playtest-report.md'
  - '{project-root}/.docs/implementation-artifacts/epic-4-context.md'
---

## Intent

A separate, optional build that records each playtest journey on the phone and sends it to the facilitator's laptop. The approved paper protocol is what counts for Story 4.4; the record is support and a check of the game facts on the observation sheet. SM-2 and SM-2b are still decided by the facilitator, and the questions are still asked aloud (Decision Q, sprint change proposal 2026-11-30). Owner: Christian. Reviewer: Thomas (Story 4.4 is shared, #11).

## Boundaries

- **The normal build is untouched.** `npm run build` contains no playtest code or strings, and every existing unit and e2e test passes without changes.
- **No change to game behaviour.** Nothing in `src/rules/` or `content/` changes, and no screen the player sees during the journey changes.
- **Nothing goes to the internet.** The record is sent only to the facilitator's laptop on the local network, through the preview server that already serves the game. No form service, no hosted backend (NFR-3, NFR-9). Copy and paste on the export screen stays as the fallback.
- **The phones.** The players use their own phones where possible, with the facilitator's phone as the alternative (Thomas's review of #135). Either phone opens the laptop preview on the same network, and the record reaches the laptop without anything being sent from phone to phone. The phone used is noted per player.
- **Never recorded:** the traveller name, the user-agent or phone model, IP, location, free text.
- **Not in scope:** question sheets in the app (tier B), hosting, QR codes in the app, a live view on the laptop, taps on greyed-out routes, time per screen.

## Design

### Turning it on

- `vite build --mode playtest --outDir dist-playtest`. In `src/ui/App.tsx`, `import.meta.env.MODE === "playtest"` selects a lazy-loaded `PlaytestShell` around `Screens`. Vite replaces `MODE` at build time, so the normal bundle drops the branch and the `src/playtest/` chunk (shown in a scratch build: +12 bytes, no playtest strings).
- `package.json`: `build:playtest`, `preview:playtest` (port 4174, `--mode playtest --host`), `test:e2e:playtest` and `playtest:report`.
- The commit hash is passed at build time as `VITE_COMMIT` (from `git rev-parse --short HEAD` in the script) and shown on the setup and export screens.

### Screens (facilitator only, in English like the rest of the app, NFR-6)

1. **Setup:** five buttons P1–P5, whose phone it is (own / facilitator's), phone kind (iPhone / Android) and browser (Safari / Chrome / Other), chosen by the facilitator. The commit hash is shown, and whether the laptop can be reached ("Laptop connected" or "Laptop not reachable: the record stays on this phone"). "Hand over" starts the normal Start screen.
2. **The journey:** the normal game, unchanged.
3. **Export:** reached from "New journey" on the Journey summary or in the menu after the end (both call `toStart` today, `App.tsx:219` and `App.tsx:254`). Shows the record as JSON and as one Markdown row with the same columns as the Players table in `playtest-report.md`. The game-fact columns are filled in; the facilitator columns are left empty. "Copy" uses the Clipboard API where it exists, with a selectable text area as the fallback (the laptop preview is plain HTTP). "Delete and finish" clears every `worldbound.*` key (the record, the stored traveller name and the intro flag), then returns to Setup.
4. **Interrupted session:** if a record without an end exists when the page loads, Setup is replaced by "Session P_ was interrupted at [time] (last event: …)". The choices are "Export" (for a player who stopped, or a session the facilitator ended) and "Discard".

### Sending the record to the laptop

- **Where:** a small Vite plugin in `vite.config.ts`, active only when `mode === "playtest"`, adds `configurePreviewServer` middleware (the hook exists in Vite 8.3.8). `npm run preview:playtest` serves the game and receives records; no extra server. The normal `build`, `dev` and `preview` never load it.
- **When:** after every event the phone sends the whole record (`PUT /__playtest/record`, JSON). The same session id overwrites the same file, so a lost request is repaired by the next one, and a phone that dies mid-session still leaves the record on the laptop.
- **Where it lands:** `~/Documents/Worldbound-playtest/records/<sessionId>.json` by default (`PLAYTEST_DIR` overrides it, and the e2e tests use a temporary folder). It is outside the repo, so it cannot be committed by mistake.
- **Guards** (the endpoint is reachable from the local network):
  - A random token is generated when the preview starts and printed in the terminal as part of the address (`http://<laptop-ip>:4174/?k=<token>`). Requests without it get 403.
  - The body must be under 64 kB (413) and must parse with a zod schema of `PlaytestRecord` (400).
  - The server builds the file name from the validated session id. The client sends no path.
  - The endpoint only writes. There is no listing and no read.
- **The token on the phone:** the playtest build reads `k` from the address on every load (a reload keeps the address), so nothing extra is stored.
- **On the phone:** the export screen shows "Saved on the laptop ✓" with the time of the last successful send, or "Not sent: copy the row below" if sending fails. "Delete and finish" is always available.
- **The report:** `npm run playtest:report` reads the record folder and prints one Players-table row per record, with the game-fact columns filled in, plus a count of "reached the Journey summary" and "goal reached". SM-2 and SM-2b are not counted, because they depend on what the facilitator saw and heard.

### Preparing the phone (goes into `playtest-plan.md`)

The first point applies to every phone; the rest apply to the facilitator's phone, and are asked of the player only where they agree.

- **A new private tab for every player.** It starts with no intro flag, no stored name and no form history, and closing it removes them. This fixes a gap: in a normal tab the intro flag (`worldbound.introSeen`) would make players 2–5 skip the intro.
- **Predictive text off.** The keyboard can learn the previous player's name even with `autoComplete="off"` (`NameField.tsx:77`).
- **Auto-lock off, the charger on and Do Not Disturb on**, so the screen does not lock and the tab is not reloaded.
- **Guided Access (iPhone) or app pinning (Android)**, so the player cannot leave the browser by accident.
- **Network:** the laptop and the phone on the same network, checked the day before. If eduroam blocks traffic between devices, the fallback is the phone's own hotspot with the laptop connected to it.

### Part 2 (optional): the observation sheet on the laptop

Added at Christian's request after Thomas's review. Thomas Rothe approved it as optional on 30 November (decision 8 in #135): the paper protocol still counts, the tool is optional, the counting rules, consent and privacy are unchanged, nothing new is required before the playtest, and the playtest on 3–5 December is not delayed. Part 2 is built after part 1 and can be dropped without touching it.

- **What it is:** the approved observation sheet as a page on the facilitator's laptop, `http://localhost:4174/__playtest/sheet?k=<token>`. It has the same fields in the same order with the same names as `playtest-plan.md` → "Observation sheet". The **medium** changes from paper to laptop; the protocol, the questions and the counting rules do not. Printed sheets stay in the bag as the fallback.
- **Who fills in what:**
  - **Typed by the facilitator, as on paper:** seen Worldbound before, session valid (and why not), finished, help given (what was said, on which screen), finished without help, where it stopped, actions not allowed, moments of hesitation, bugs or layout problems, Q1, the SM-2b answer word for word (and "When? Which route?"), Q3 and Q4.
  - **Shown from the record, next to the facilitator's fields:** outcome, stamps, days used, money left, transport per leg, start and end time and reloads. The facilitator ticks "matches what I saw on the summary" or writes the difference, which is a finding (Thomas's clarification 1: the record is a check, not the source).
- **Help for the 3-minute and 25-minute rules:** the page shows the time since the journey started and since the last recorded action. It is only on the laptop and never visible to the player. "No progress" is still the facilitator's judgement, because an action is not the same as progress.
- **Saving:** every change is saved at once, as `<sessionId>.sheet.json` next to the record. `npm run playtest:report` merges the two files into one full Players row, facilitator columns included.
- **Guards:** the page and its save endpoint answer only requests from the laptop itself (loopback address) and need the token. The phone and the rest of the network get 403. The body is checked with a zod schema and a size limit. Each free-text field says "No names". The sheet files are deleted with the records once the report is written.
- **If the laptop fails mid-session:** the facilitator carries on on paper, and the session stays valid.

### The record

```ts
interface PlaytestRecord {
  version: 1;
  sessionId: string;         // random, created on Setup
  player: "P1" | "P2" | "P3" | "P4" | "P5";
  device: "own" | "facilitator";
  phone: "iPhone" | "Android";
  browser: "Safari" | "Chrome" | "Other";
  commit: string;
  startedAt: string;          // ISO time when the facilitator tapped "Hand over"
  journeyStartedAt?: string;  // the first state with a game
  endedAt?: string;           // the Journey summary or Can't-continue was shown
  reloads: number;            // page loads while this record was open
  events: PlaytestEvent[];    // each with `t`, seconds since journeyStartedAt
  result?: { outcome: string; failReason?: string; stamps: number; daysUsed: number; moneyLeft: number };
}
// PlaytestEvent: leg {from, to, mode, price, days} · cityDay {at, sights: n} · callHome · rejected {code}
```

- **The recorder** (`src/playtest/recorder.ts`) is a pure `diffEvents(prev, next, content)` plus a `useJourneyRecorder()` hook that watches `useJourney().state`. It needs no change to `src/app/store.ts`. The route of a leg is found from `from` and `to`, and the mode is that route's option whose price and days match the change in money and days. The pairs are unique within each route but not across routes (9 repeat across routes), so the route must be found first. A test fails if any route ever has two options with the same pair.
- **Storage:** `src/app/storage.ts` gets `readPlaytestRecord()`, `writePlaytestRecord()` and `clearPlaytest()` with the key `worldbound.playtest.record`. This keeps AD-8 (one storage module) as written. The record is written after every event, so a reload loses the journey (Decision L) but not the record. The normal build never calls these functions.
- **The traveller name:** `startJourney` carries `name`. The recorder never reads it, and a test checks that the serialized record does not contain the name used in the journey.

## Acceptance Criteria

1. **Normal build unchanged:** `npm run build` output contains no `worldbound.playtest` string and no `src/playtest` chunk. All existing Vitest and e2e tests pass unchanged, and `tests/playwrightConfig.test.ts` is not edited.
2. **Setup:** the playtest build opens on Setup; the journey cannot start until a player id, phone kind and browser are chosen.
3. **Recording:** after UJ-1 (`tests/e2e/helpers.ts`), the record's legs (from, to, mode), stamps, days used and money left match the Journey summary and the route choices made.
4. **No name:** a journey started with the name "Testname" produces a record that does not contain "Testname".
5. **Reload:** a reload mid-journey shows "Session P_ was interrupted", with `reloads` at 1. "Export" shows the record so far, and "Discard" returns to Setup.
6. **Failed journey:** a journey that ends through the Can't-continue sheet is recorded with its `failReason`, and the export is reached as in AC 3.
7. **Export and delete:** the Markdown row has the Players table's columns in order. After "Delete and finish", no `worldbound.*` key remains, so the next player sees the intro.
8. **Phone layout:** Setup, Export and Interrupted work at 375 × 812 with no horizontal scroll and 44 px targets (NFR-4, NFR-5).
9. **Blocked storage:** when storage is blocked the build still works; Setup says the record lasts only until a reload.
10. **Sent to the laptop:** after UJ-1 the file `<sessionId>.json` in `PLAYTEST_DIR` equals the record on the phone, and the export shows "Saved on the laptop ✓". A request without the token gets 403, an oversized body 413 and an invalid record 400. With the endpoint unreachable, the journey and the export work as before and show "Not sent".
11. **The report script:** `npm run playtest:report` on a folder with two fixture records prints two rows matching the Players table and the two counts.
12. **The normal preview has no endpoint:** `npm run preview` answers `/__playtest/record` with 404.

**Part 2 (optional, decision 8):**

13. **Same sheet:** the page has the observation sheet's fields in the plan's order and with its names. A test compares them with the table in `playtest-plan.md`.
14. **Record next to the sheet:** for a session after UJ-1 the page shows the record's outcome, stamps, days, money and legs. The facilitator can tick "matches" or write a difference, and the record's own values cannot be edited.
15. **Saved and merged:** typing in a field saves `<sessionId>.sheet.json` within 2 seconds. `playtest:report` prints one full row, with the facilitator columns filled in from the sheet.
16. **Laptop only:** the page and the save endpoint answer 403 to a request from another address or without the token, and 404 in a normal preview.
17. **Times:** the page shows the minutes since the journey started and since the last action, and these are not shown on the phone.

## Tests

- **Vitest:** `recorder` (scripted journeys give the expected events; the guard that (price, days) is unique within each route of `content/routes.json`; a leg whose pair also exists on another route is still mapped to the right mode; no name in the record), the storage functions with an injected backend and with blocked storage, and `PlaytestShell` in jsdom (`vi.stubEnv("MODE", "playtest")` with `vi.resetModules()`; `tests/ui/main.test.tsx:40` already uses `vi.resetModules()`).
- **Playwright, flag off:** one new spec on the normal build: no playtest key after a journey, and the served JS has no `worldbound.playtest` string.
- **Playwright, flag on:** a separate `playwright.playtest.config.ts` that builds `dist-playtest` and serves it with `preview:playtest` on 4174 with `PLAYTEST_DIR` set to a temporary folder. It covers AC 2–10 in Chromium and in WebKit on CI.
- **Vitest for the plugin:** the middleware with a fake request: token, size, schema, file name, overwrite of the same session id, and 404 in a normal preview (AC 12). The report script on fixture records (AC 11).
- **Part 2:** Vitest for the sheet schema, the loopback and token guard, and the merge in `playtest:report`. One Playwright case covers playing UJ-1 on the phone page, filling in the sheet on `localhost` and checking the merged row. A test reads the field table in `playtest-plan.md` (AC 13).
- **CI:** one more step in `ci.yml` runs `test:e2e:playtest`; check that the e2e job stays within its 20-minute limit.
- **Manual:** one real phone on the laptop preview before go/no-go (Wed 2 Dec), noted in `playtest-report.md`.

## Docs touched

- The PRD, `epics.md` and `ARCHITECTURE-SPINE.md`, as in the sprint change proposal.
- `playtest-plan.md` and `playtest-report.md` (Story 4.4), as in the proposal, section 4.4. Made in the code PR after #102 is merged, since #102 changes both files.
- `README.md`: one line on the playtest build, coordinated with #102.
- `sprint-status.yaml`: on `main` after the merge.

## Risks

- **A late merge moves the freeze.** Go/no-go is Wed 2 Dec; if it is not merged and checked on a phone by then, the playtest runs on paper.
- **#100 (Back on the Journey summary leaves the page):** the record is already stored and sent, so it survives; the facilitator reloads and exports from the Interrupted screen.
- **The endpoint is open to the local network** while the preview runs. The token, the size limit, the schema and write-only mitigate this; the phone's own hotspot avoids a shared network entirely. Stop the preview after the last session.
- **Private tabs and storage:** if a browser blocks storage in private tabs, AC 9 applies and the laptop copy still holds the record.
- **The gate in `App.tsx`** is the only shared code. The test for AC 1 protects it.
- **Part 2 risks:**
  - Typing on a laptop while watching the player can pull the facilitator's eyes away, as paper does. A note-taker types while the facilitator watches, where possible.
  - If the laptop shuts down, everything typed so far is on disk, and the rest goes on paper.
  - Part 2 is built only once part 1 is green. If it is not ready by Wed 2 Dec, part 1 ships without it.
