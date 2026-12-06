---
title: 'Story 4.6 — Playtest build'
type: 'feature'
created: '2026-11-30'
status: 'done'
baseline_commit: 'b97321c'
route: 'direct'
context:
  - '{project-root}/.docs/planning-artifacts/sprint-change-proposal-2026-11-30.md'
  - '{project-root}/.docs/test-report/playtest-plan.md'
  - '{project-root}/.docs/test-report/playtest-report.md'
  - '{project-root}/.docs/implementation-artifacts/epic-4-context.md'
---

## Intent

> **Part 2 is specified and built in [`spec-4-6-digital-playtest.md`](spec-4-6-digital-playtest.md)** (2026-12-02): consent and the questions on the phone, the observation sheet on the laptop. For the digital test it replaces Decision Q ("questions asked aloud") and the "never free text" boundary below.

A separate, optional build that records each playtest journey on the phone and sends it to the facilitator's laptop. The approved paper protocol is what counts for Story 4.4; the record is support and a check of the game facts on the observation sheet. SM-2 and SM-2b are still decided by the facilitator, and the questions are still asked aloud (Decision Q, sprint change proposal 2026-11-30; *replaced for the digital test by `spec-4-6-digital-playtest.md`: the player answers on the phone*). Owner: Christian. Reviewer: Thomas (Story 4.4 is shared, #11).

## Boundaries

- **The normal build is untouched.** `npm run build` contains no playtest code or strings, and every existing unit and e2e test passes without changes.
- **No change to game behaviour.** Nothing in `src/rules/` or `content/` changes, and no screen the player sees during the journey changes.
- **Nothing goes to the internet.** The record is sent only to the facilitator's laptop on the local network, through the preview server that already serves the game. No form service, no hosted backend (NFR-3, NFR-9). Copy and paste on the export screen stays as the fallback.
- **The phones.** The players use their own phones where possible, with the facilitator's phone as the alternative (Thomas's review of #135). Either phone opens the laptop preview on the same network, and the record reaches the laptop without anything being sent from phone to phone. The phone used is noted per player.
- **Never recorded:** the traveller name, the user-agent or phone model, IP, location, free text. *(Free text: replaced for the digital test by `spec-4-6-digital-playtest.md`, which allows it only in Q1, Q3 «Annet» and the laptop's notes.)*
- **Not in scope:** question sheets in the app (tier B; *replaced for the digital test by `spec-4-6-digital-playtest.md`: the questions are on the phone*), hosting, QR codes in the app, a live view on the laptop, taps on greyed-out routes, time per screen.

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
  exportedAt?: string;        // Export was opened from Interrupted (review D1)
  reloads: number;            // page loads during play: before endedAt and exportedAt (review D1)
  events: PlaytestEvent[];    // each with `t`, seconds since journeyStartedAt; at most 300 (review P4)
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

## Implementation notes (part 1, 2026-12-01)

Built by Claude Code (Opus 5.5) for Christian after Thomas approved #135 on `f5c9ec0`. Part 1 only (AC 1–12); part 2 is not started.

**Code map**

- `src/playtest/record.ts`: the zod schema of `PlaytestRecord` (strict, so unknown fields such as a name are refused), the Players columns and `playersRow`. Shared by the phone, the endpoint and the report script; no DOM or Node APIs.
- `src/playtest/recorder.ts`: `diffEvents` (pure) and `useJourneyRecorder`.
- `src/playtest/sender.ts`: sends the whole record after every event, one request at a time (only the newest waits), and a `HEAD` probe for "Laptop connected".
- `src/playtest/PlaytestShell.tsx` (+ `.module.css`): Setup, Export and Interrupted.
- `src/app/storage.ts`: `createPlaytestStorage()` with `readPlaytestRecord`, `writePlaytestRecord` and `clearPlaytest` (AD-8).
- `src/ui/App.tsx`: the gate, and `onJourneyOver` for "New journey" after the end.
- `tools/playtest/server.ts`: the Vite plugin and the endpoint. `tools/playtest/report.ts`: `npm run playtest:report`.
- Tests: `tests/playtest/` (recorder, record limits, sender, endpoint, report), `tests/app/storage.test.ts`, `tests/ui/PlaytestShell.test.tsx`, `tests/e2e/playtest-off.spec.ts`, `tests/e2e-playtest/playtest.spec.ts` with `playwright.playtest.config.ts`.

**Deviations from the design above, and why**

1. **The commit** is set in `vite.config.ts` (`define`, playtest mode only), not passed as `VITE_COMMIT` from the npm script, so the script works on every shell. It gets `-dirty` when the working tree has changes, so a build from an unfrozen tree is visible on Setup and in the record.
2. **"Laptop connected"** needs a check, and the endpoint is write-only. A `HEAD` request with the token answers 204 and reads nothing.
3. **A new device storage for every session.** `createDeviceStorage` keeps what it wrote in memory, so after "Delete and finish" the old instance would still say the intro was seen. The shell creates a new one at every hand-over.
4. **The session id** comes from `crypto.getRandomValues`, since `crypto.randomUUID` needs a secure context and the laptop preview is plain HTTP.
5. **AC 12:** the normal preview answers `PUT /__playtest/record` with 404. A `GET` gets `index.html` (200), as every unknown path does in Vite's preview, so there is still no endpoint.
6. **Players row:** only Player, Phone kind / browser (with own or facilitator's phone), Outcome, the numbers and Transport per leg are filled in. "Finished?" and "Actions not allowed" are left to the facilitator; the record's `rejected` events stay in the JSON.
7. **Node code** (the plugin and the report script) is in `tools/playtest/`, not `src/`, so the app's type check never sees Node APIs. The report runs with Node's own type stripping (`node tools/playtest/report.ts`); `tsconfig.node.json` and `tsconfig.test.json` gain `allowImportingTsExtensions`.
8. **The playtest e2e specs** are in `tests/e2e-playtest/`, so `npm run test:e2e` never picks them up, and run with one worker because they share the server and the record folder.
9. **Reloads (review D1, Christian 2026-12-01):** only page loads during play count. A record with `endedAt`, or with `exportedAt` (set when Export is opened from Interrupted), opens Export again on a reload, and `reloads` stays the same. This replaces "page loads while this record was open".
10. **At most 300 events (review P4).** The body limit is 64 kB, and 300 of the longest valid events stay under it (`tests/playtest/record.test.ts`); 500 did not (83 kB). "Not allowed" taps stop being recorded at 200 events, so the legs and city days of a 30-day journey (at most about 61) always fit.
11. **"Saved on the laptop ✓" (review P1)** shows only when the laptop confirmed the record on the screen. Until then Export says "Sending to the laptop…".
12. **Setup without `?k=` (review P6)** says "No laptop link: open the address the laptop printed", not "Laptop not reachable". `PLAYTEST_TOKEN` must be 16–128 lowercase hex, or the preview refuses to start (P5).

**Verified (2026-12-01, by Claude Code, not by a person)**

- `npm run lint`, `npx tsc -b`, `npm test` (623, of which 21 new), `npm run build`.
- After the review patches: `npm test` 638 (15 more), `npm run lint`, `npx tsc -b`, `npm run build` (no playtest string in `dist/`), `PW_CHANNEL=chrome npx playwright test` 56, `npm run test:e2e:playtest` 5 in Chromium. The new tests for P3 and P14 were checked by removing each fix: each test then failed. WebKit was tried locally and not run (the browser is not installed).
- `PW_CHANNEL=chrome npx playwright test`: 56 (55 before, plus `playtest-off.spec.ts`).
- `PW_CHANNEL=chrome npm run test:e2e:playtest`: 5 in Chromium. WebKit runs on CI only (no WebKit for macOS 13 locally).
- By hand with `curl` against `preview:playtest`: 403 without the token, 204 for `HEAD` and a valid record, 400 for an invalid one, 413 over 64 kB, 405 for `GET`; the file landed in `PLAYTEST_DIR`.
- The normal `dist/` has no `worldbound.playtest`, `__playtest` or `PlaytestShell` string and no playtest chunk.

**Not done yet**

- ~~**The real phone** on the laptop preview before go/no-go (Wed 2 Dec). It must be done by a person and noted in `playtest-report.md`.~~ Done by Christian on 2026-12-01 (build `95559b4`) and 2026-12-02 (digital build `a5652fd`), noted in `playtest-report.md`. Confirmed by Thomas on #137 (2026-12-06).
- ~~**`playtest-plan.md` and `playtest-report.md`** (proposal §4.4, including the renewed ticks) and **the README line**~~: done 2026-12-01 in #136 after #102 was merged. ~~The two renewed ticks in `playtest-report.md` are still for Thomas and Christian to tick.~~ Both ticked on 2026-12-02; Thomas confirmed on GitHub on 2026-12-06 ([approval on `05424ac`](https://github.com/IBE160-2026/G113-rothe-storum/pull/137#pullrequestreview-6212674026)).
- ~~**Part 2** (AC 13–17).~~ Done in `spec-4-6-digital-playtest.md` (#137, merged 2026-12-02).

## Review Findings (2026-12-01)

BMAD code review of `62c643a` (part 1) with four independent reviewer subagents: Blind Hunter, Edge Case Hunter, Verification Gap and Acceptance Auditor. Christian approved running them. Each claim was checked against the code before triage. Christian chose option 1 for D1 and asked for every patch.

- [x] [Review][Decision] What counts as a reload — An ended record's reload on Export was not counted, but a reload on Export after Interrupted was. Christian chose option 1: only reloads during play count (deviation 9).
- [x] [Review][Patch] P1 "Saved on the laptop ✓" could belong to an earlier send [src/playtest/sender.ts, src/playtest/PlaytestShell.tsx]
- [x] [Review][Patch] P2 No unit tests for the sender (order, noToken, failed, sent) [tests/playtest/sender.test.ts]
- [x] [Review][Patch] P3 Same temp file name for two simultaneous PUTs from one session (500) [tools/playtest/server.ts]
- [x] [Review][Patch] P4 The 1000-event limit exceeded the 64 kB body limit [src/playtest/record.ts]
- [x] [Review][Patch] P5 `PLAYTEST_TOKEN` was not checked against the format the phone accepts [tools/playtest/server.ts]
- [x] [Review][Patch] P6 Setup said "not reachable" when the page was opened without `?k=` [src/playtest/PlaytestShell.tsx]
- [x] [Review][Patch] P7 Export did not show the build commit [src/playtest/PlaytestShell.tsx]
- [x] [Review][Patch] P8 `vite.config.ts` imported the playtest server module in every normal build, dev and test run [vite.config.ts]
- [x] [Review][Patch] P9 CI skipped the playtest e2e when the normal e2e failed, and both shared `test-results/` [.github/workflows/ci.yml, playwright.playtest.config.ts]
- [x] [Review][Patch] P10 Fixture P1's events did not match its result; now the recorder's UJ-1 events [tests/fixtures/playtest/0f1e2d3c4b5a69788796a5b4c3d2e1f0.json]
- [x] [Review][Patch] P11 The spine put the plugin in `vite.config.ts` [ARCHITECTURE-SPINE.md:217]
- [x] [Review][Patch] P12 No test of a reload after the end [tests/ui/PlaytestShell.test.tsx]
- [x] [Review][Patch] P13 `journeyStartedAt` and `t` were never asserted [tests/e2e-playtest/playtest.spec.ts]
- [x] [Review][Patch] P14 No test of a large body without `Content-Length` [tests/playtest/server.test.ts]
- [x] [Review][Patch] P15 `playtest:report` never ran as a Node command [tests/playtest/report.test.ts]
- [x] [Review][Defer] No assertion that `record.commit` is a real hash and not "unknown" [tests/e2e-playtest/playtest.spec.ts] — deferred: low; the commit shows on Setup and Export before every session.
- [x] [Review][Defer] The CI e2e job's 20-minute limit is not measured with the playtest step [.github/workflows/ci.yml] — deferred: check the time on the first CI run of the PR.
- [x] [Review][Defer] `playtest-plan.md`, `playtest-report.md` and the README line [.docs/test-report/] — deferred: wait for #102 (see "Not done yet").

**Rejected**

- `GET /__playtest/record` gives 200 on the normal preview: documented as deviation 5; the fix would change the spec.
- The AC 1 test reads only the scripts the page loads: `dist/assets` was checked by hand, and a leaked chunk would be named in the main bundle.
- No Vitest test of the 404 on the normal preview: `tests/e2e/playtest-off.spec.ts` covers it against the real preview.
- `tests/app/storage.test.ts` was edited: false; no existing assertion changed, only a block was added.
- `persistent` stays true when `setItem` throws: the record is small, quota is unlikely, and the laptop keeps a copy.
- "Reached the Journey summary" counts Can't continue: it follows the spec's definition of `endedAt`.
- Two rows when a player restarts: that is real data; the facilitator sees both.
- `App.tsx` ignores its `storage` prop in playtest mode: no caller passes it.
- No jsdom test of the App's game wiring: the playtest e2e covers it on every CI run.
- No "try again" for the laptop check on Setup: a reload does it.
- An old `keepalive` PUT arriving after the next page's first send: rare, and the next send repairs it.
- No 4-6 line in `sprint-status.yaml`: correct, by #104 it is added on `main` after merge.
- "Actions not allowed" is left empty: deviation 6.

Status after the review: part 1 is reviewed and patched. The spec stays `in-review` because Thomas's PR review and part 2 (AC 13–17) are still open. After merge, `sprint-status.yaml` on `main` gets 4-6 as `in-progress` until part 2 is done.
