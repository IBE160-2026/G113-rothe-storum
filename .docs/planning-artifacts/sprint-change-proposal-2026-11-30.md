# Sprint Change Proposal: a playtest build that records the journey (Story 4.6)

- **Date:** 2026-11-30
- **Trigger:** preparing the Story 4.4 playtest (3–5 Dec). The observation sheet asks the facilitator to write down transport per leg, stamps, days, money and outcome by hand while also watching for help and the 3-minute rule. Three research passes with Claude Code subagents (hosting and questionnaire; method and privacy; technical design) were run on 2026-11-30 and are summarised in the session log `.logs/albion812/`.
- **Decision asked for:** tier A only. A separate playtest build records the journey on the phone; the questions stay oral, exactly as approved in #131, #134 and #102. The build is optional and the approved paper protocol is what counts; the record is support and a check. The players use their own phones where possible, with the facilitator's phone as the alternative, and the record is sent automatically to the facilitator's laptop on the local network.
- **Workflow:** `bmad-correct-course`, batch mode
- **Status:** approved by CSE 2026-11-30. Approved by Thomas Rothe with five clarifications in his review of #135 (2026-11-30, see History); this version applies them.

## History

1. **First:** CSE chose tier A, then the facilitator's phone instead of the players' own. The first version of PR #135 kept the record on the phone, with copy and paste as the only way out.
2. **Then:** CSE asked for the record to be sent to the laptop automatically, and for a check for gaps. Claude added the send through the preview server (Vite's `configurePreviewServer`, checked in Vite 8.3.8) and found four gaps with the facilitator's phone. The main one: the intro flag would stay on the phone, so players 2–5 would skip the intro. The fixes are a new private tab for each player, "Delete" clearing every `worldbound.*` key, and the phone preparation in §4.4.

3. **Thomas's review of `2726a07`** (changes requested): he approved the package, including the send to the laptop and the phone preparation, with five clarifications:
   - the build is optional and the approved paper protocol is what counts;
   - players use their own phones where possible, with the facilitator's phone as the alternative;
   - only an error in the record or export can justify re-running an otherwise valid session, and an error in the game still counts as "not finished";
   - participants get clear information, and the record is not called anonymous;
   - the build never delays the playtest.

   CSE accepted the phone clarification. With the send to the laptop, the record no longer gets stuck on the player's phone, which was the reason for the facilitator's phone.

4. **Then:** CSE asked for the observation sheet on the laptop in this PR ("the laptop option"). It is added as an optional **part 2** (decision 8), with the same fields and protocol, paper as the fallback, and the record shown next to the sheet as a check.

## 1. Issue summary

SM-2 and SM-2b are decided by what the facilitator sees and hears, and the plan keeps it that way. But half the observation sheet is facts the game already knows: which route and mode each leg used, stamps, days used, money left, the outcome, and when the journey started and ended. Writing those down by hand is slow and error-prone, and it takes the facilitator's eyes off the player at the moments that matter for "help given" and "no progress for 3 minutes".

Two more gaps came out of the research:

- **Reloads are invisible.** A reload loses the journey (Decision L) and makes the session invalid, but nothing records that it happened.
- **SM-2b cannot be checked against what the player did.** "When? Which route?" after a yes is written from memory.

**Evidence:**
- `playtest-plan.md`, "Observation sheet": 8 of the 19 fields are game facts.
- `src/rules/types.ts:154-170`: `GameState` has no leg history, so the summary cannot show the legs either.
- `content/routes.json`: within each route, every option has a unique (price, days) pair (21 routes, 30 options, 0 duplicates within a route). Across routes, 9 pairs repeat, so the recorder first finds the route from `from` and `to` and then the option by price and days. Thomas checked and corrected this in his review of #135.
- Scratch build (Vite 8.3.8): a build-time gate kept all playtest code out of the normal bundle (+12 bytes, no playtest strings).

**Rejected in the research (not part of this proposal):**
- **Tier B, question sheets in the app.** It would change the SM-2b instrument after both confirmed it, and players who do not finish never reach the sheets.
- **A form service or a hosted backend.** It sends data to a third party over the internet (NFR-9) and adds a data processor. Sending to the facilitator's own laptop on the local network avoids both.
- **An unmoderated link.** Nobody could count help, apply the 3-minute rule or discard invalid sessions, so SM-2 could not be measured.
- **A hosted link sent before the session.** It needs hosting (GitHub Pages needs an admin), and a player who opens it early has seen the game. The local link, opened on the player's phone at the start of the session, needs neither, and the record still reaches the laptop.

## 2. Impact analysis

- **Epic 4:** a new **Story 4.6 Playtest build** (test instrument). Story 4.4's acceptance criteria are unchanged; its plan and report gain a few lines (section 4). Two of those lines touch what both confirmed before the test: the consent sentence (part of the Norwegian wording, #131) and one counting rule. Both ticks in `playtest-report.md` are therefore renewed for the new lines (section 4.4). Stories 4.2, 4.3 and 4.5 are not affected, except that Story 4.5's README gains one command.
- **Epics 1–3 and 5:** not affected. No rule, content file or existing screen changes.
- **PRD:** NFR-9 gains one sentence for the playtest build. SM-2 and SM-2b are unchanged. A new Decision Q in §9.10. SM-C1 is respected: this is a test instrument that players of the delivered game never see, not a feature.
- **Architecture:** AD-8 is kept as written (only `src/app/storage.ts` touches storage); the playtest log gets its functions there. A note on the build mode goes under AD-10 or the Deferred list. Hosting stays deferred.
- **UX (DESIGN.md, EXPERIENCE.md):** not affected. The facilitator screens exist only in the playtest build and reuse the existing tokens.
- **Technical:** about 350–400 lines of source and 300 of tests:
  - `src/playtest/`;
  - a preview-server plugin in `vite.config.ts`, active only in playtest mode;
  - `scripts/playtest-report.ts`;
  - about 10–15 lines in `src/ui/App.tsx`, and a few in `src/app/storage.ts`, `package.json`, the ignore files and `ci.yml`.

## 3. Recommended approach

**Direct adjustment, minor-to-moderate scope:** one new story in Epic 4, no rollback, no change to MVP scope.

- **Effort:** about 1 day for part 1, and about half a day more for part 2, plus 1–2 hours of review each. Part 2 is built after part 1 and is dropped if it is not ready by Wed 2 Dec.
- **Risk:** low for the delivered game, because the default build contains none of it and all existing tests run unchanged. Medium for the schedule, because it must be merged before the frozen commit.
- **Timeline:**

| When | What |
|---|---|
| Mon 30 Nov / Tue 1 Dec morning | CSE approves this proposal and the spec; Thomas approves them in one PR (**touchpoint 1**) |
| Tue 1 Dec | Built in a worktree with `bmad-build`, reviewed by independent review agents, CI green, PR opened |
| Wed 2 Dec | Thomas reviews the code PR (**touchpoint 2**), merge, tag the frozen commit, check on one real phone |
| Wed 2 Dec, evening | **Go/no-go.** If the playtest build is not merged and checked on a phone, run on paper exactly as planned today |

## 4. Detailed change proposals

### 4.1 Epics: new Story 4.6

`epics.md`, after Story 4.5:

```
NEW:
### Story 4.6: Playtest build

As the facilitator of the playtest,
I want a separate build that records each journey on the phone,
So that the observation sheet can be checked against exact game facts.

**Covers:** SM-2, SM-2b (support only; neither is decided by the app), NFR-9, Story 4.4

**Acceptance Criteria:**

**Given** the normal build (`npm run build`)
**When** the game runs
**Then** it contains no playtest code and behaves exactly as before

**Given** the playtest build and a facilitator who has chosen a player id (P1–P5)
**When** the player plays one journey
**Then** each leg (from, to, mode, price, days), city day, call home, outcome, stamps, days used and money left are recorded with times, and the traveller name is never recorded

**Given** a reload during a session
**When** the page loads again
**Then** the facilitator sees that session P_ was interrupted and can export or discard it

**Given** the end of a session
**When** the facilitator opens the export
**Then** it shows the record and one row for the Players table in `playtest-report.md`, and "Delete" removes all playtest data and the stored traveller name from the phone
```

Rationale: the instrument gets its own story, spec, PR and review, so Story 4.4's approved acceptance criteria stay as they are.

### 4.2 PRD

**NFR-9, §5:**

```
OLD: - **NFR-9 No personal data:** the game collects and sends no personal data. Browser storage holds only game state, the intro flag, the optional traveller name (FR-1), and the sound setting (FR-24); none of it leaves the device.
NEW: - **NFR-9 No personal data:** the game collects and sends no personal data. Browser storage holds only game state, the intro flag, the optional traveller name (FR-1), and the sound setting (FR-24); none of it leaves the device. The separate playtest build (Story 4.6) also keeps a session record without the traveller name (identified only by P1–P5; the legs and the outcome) on the phone used for the session, and sends it only to the facilitator's laptop over the local network, never to the internet; it is not part of the delivered game.
```

**New §9.10 Decisions Before the Playtest (2026-11-30):**

```
NEW:
- **Q. A playtest build records the journey; the questions stay oral.** A separate build (`vite build --mode playtest`) lets the facilitator choose P1–P5, records each leg, the outcome and any reload on the phone, and shows an export for the report. SM-2 and SM-2b are still decided by the facilitator, and the questions are still asked aloud in the approved Norwegian wording. The build is optional: the approved paper protocol is what counts for Story 4.4, the observation sheet is filled in as approved, and the record is support and a check. The players use their own phones where possible, with the facilitator's phone as the alternative, and the phone used is noted per player. The game runs in a new private tab, and the record is sent only to the facilitator's laptop over the local network (through the preview server), never to the internet. The record is a test instrument (SM-C1), and the delivered build contains none of it. As an optional part 2, approved by Thomas Rothe on 30 November (decision 8 in #135, on the condition that the paper protocol still counts and nothing new is required before the playtest), the same preview also serves the observation sheet as a page on the facilitator's laptop (localhost only), with the same fields and order as the paper sheet, which stays as the fallback. If the build is not merged and checked on a real phone by 2 December, the playtest runs on paper only; the build never delays the playtest. Proposed by Christian Storum with Claude Code (sprint change proposal 2026-11-30), approved by Thomas Rothe with five clarifications in the #135 review (2026-11-30). **Rejected:** question sheets in the app (they change the SM-2b instrument after it was confirmed, and non-finishers never reach them), a form service or hosted backend (the data would go to a third party over the internet, NFR-9), an unmoderated link (SM-2 cannot be observed), and a hosted link sent before the session (it needs hosting, and a player who opens it early has seen the game).
```

**§13 Revision log:** one entry for 2026-11-30 (Decision Q, NFR-9 sentence; not changed: SM-2, SM-2b, rules, content).

### 4.3 Architecture (`ARCHITECTURE-SPINE.md`)

- **AD-8:** unchanged. The spec puts the playtest read, write and clear functions in `src/app/storage.ts`, with their own `worldbound.playtest.*` keys. The normal build never calls them, so the bundler drops them.
- **New note under Deferred, next to Hosting:** "Playtest build (2026-11-30, Story 4.6): `vite build --mode playtest` adds `src/playtest/`, lazy-loaded only in that mode. Hosting is still optional; the playtest runs on the laptop preview as in `playtest-plan.md`."

### 4.4 Playtest plan and report (Story 4.4)

These edits are made in the Story 4.6 code PR, after #102 is merged, because #102 also changes both files.

**The confirmations are renewed.** Item 6 (a new counting rule) and item 7 (a new consent sentence) change text that both confirmed before the test: the counting rules (#109, #134, #102) and the Norwegian wording (#131, #134, #102). The SM-2b question itself is unchanged. The code PR therefore adds a line under each tick in `playtest-report.md` ("renewed for the 2026-11-30 additions: Thomas ☐ Christian ☐"), and both tick it in that PR before the first session (Thomas's review of #135).

`playtest-plan.md`:
1. **Status line:** the approved paper protocol is what counts. The playtest build is optional support, used only if it is merged and checked on a real phone by Wed 2 Dec; otherwise paper only.
2. **Preparing the phone** (new, from the spec): a new private tab for each player in every case. On the facilitator's phone also predictive text off, auto-lock off, the charger on, Do Not Disturb on, and Guided Access or app pinning. On the player's own phone the player is asked to open a private tab and turn on Do Not Disturb. Fallback network: a hotspot.
3. **Setup → Phones:** "the players' own phones if possible" is kept. The facilitator's phone with the playtest build is the alternative, and which phone was used (own or facilitator's) is noted per player with the phone kind and browser.
4. **Setup → Build:** `npm run build:playtest` and `npm run preview:playtest`, at the frozen tag. Write the tag and the commit hash on every sheet.
5. **Facilitator card:** new step "choose P_ on the setup screen, then hand over the phone"; the end step "open the export, copy the row, tap Delete".
6. **Counting rules:** one new row. "The playtest build fails (crash in the record or export)" counts as a **discarded session**, not a failed player; only an error in the record or the export can justify re-running an otherwise valid session. If the error is in the game itself, the session counts as "not finished" as before and stays in the results, also when it happens in the playtest build. One added sentence: SM-2b counts the spoken answer, not the record; a mismatch is reported as a finding. (A new journey can only be started after the journey has ended, `App.tsx:254`, so a restart mid-journey needs no rule.)
7. **Consent and privacy:** before starting, the player is told clearly what is recorded (routes, transport, money, days and times, not the name), that taking part is voluntary, that they can stop at any time and withdraw later by giving their P-number, and how the data is kept and deleted. The record is never called anonymous, since a P-number can be linked to a person by the facilitator. The Norwegian consent adds: «Du er spiller nummer P_. Du kan be om å bli tatt ut senere ved å oppgi nummeret.» New consent sentence: «Spillet registrerer selv hvilke ruter du velger, men ikke navnet ditt. Det havner bare på testlederens maskin og slettes når rapporten er skrevet.» (English source line added too.) The record is deleted from the phone after each session, and the record files on the laptop when the report is written; the raw JSON is never committed.
8. **Observation sheet:** filled in as approved, either on paper or on the optional laptop page (part 2 in the spec). Both have the same fields in the same order. Printed sheets are always brought as the fallback. The record is support and a check: the game facts the facilitator saw are compared with the record, and any difference is noted as a finding, not corrected silently.

`playtest-report.md`: a line for the build used (playtest build at tag `playtest-v1`, commit hash), and a note that players played the playtest bundle of that commit.

### 4.5 Other artifacts

- `package.json`: `build:playtest`, `preview:playtest`, `test:e2e:playtest`.
- `.gitignore`, `.prettierignore`, `eslint.config.js`: `dist-playtest/`.
- `.github/workflows/ci.yml`: one more e2e step for the playtest build.
- `README.md` (Story 4.5, Thomas's draft in #102): one line on the playtest build. Coordinated with Thomas so #102 is not blocked.
- `sprint-status.yaml`: `4-6-playtest-build: backlog`, edited on `main` after this proposal is merged (#104 rule).

## 5. Implementation handoff

- **Scope:** minor-to-moderate. One new story, no replan.
- **Spec:** `.docs/implementation-artifacts/spec-4-6-playtest-build.md` (drafted with this proposal).
- **Build:** Claude Code with `bmad-build` in a worktree, one implementing agent and independent review agents. CSE follows the work; Thomas reviews the code PR.
- **Owner:** CSE. **Reviewer:** Thomas Rothe.
- **Success criteria:**
  - The default build and all existing tests are unchanged (bundle check and the existing e2e suite).
  - A full UJ-1 journey in the playtest build produces a record whose legs, stamps, days and money match the Journey summary.
  - The record never contains the traveller name.
  - A reload mid-journey shows the interrupted-session screen.
  - The record arrives on the laptop by itself, and the export says so; without the laptop, copy and paste still works.
  - Delete leaves no `worldbound.*` key, so the next player sees the intro.
  - Checked on one real phone before go/no-go.
  - Part 2, if approved: the laptop sheet has the plan's fields in order, saves every change, and `playtest:report` gives full rows.

## Not part of this proposal

- **Hosting** (GitHub Pages needs an admin; Cloudflare Pages needs a personal account). Tier A works on the laptop preview as planned, so this can be decided separately.
- **`architecture/technology.md`** describes another project (`pytagoras-website-v2`). It is a known external reference; Story 4.5's acceptance criteria already require it to be labelled, so no separate change is proposed.
