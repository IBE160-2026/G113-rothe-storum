---
title: 'Story 4.6 part 2 — The digital playtest'
type: 'feature'
created: '2026-12-02'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
baseline_commit: 'be1c6c0908efcd08ec8a48eeab8c9ab78e001cf2'
context:
  - '{project-root}/.docs/implementation-artifacts/spec-4-6-playtest-build.md'
  - '{project-root}/.docs/test-report/playtest-plan.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The playtest (Story 4.4) runs on paper: the facilitator reads the questions aloud and writes every observation by hand, then copies it all into `playtest-report.md`. Christian and Thomas want the whole test digital. Thomas approved it in writing in a Teams message to Christian (21:01, Christian's screenshot of 2026-12-02): «Ja du får gjøre det.» … «Jeg godkjenner at vi skal gjøre alt digitalt, dette gjelder alt som er i tilknytning til dette vi holder på med, utvikling av spill, oppgave og annet arbeid.»

**Approach:** Extend the playtest build (part 1, `src/playtest/`, `tools/playtest/`). On the phone: a consent screen before the game and the four questions after it, answered by the player. On the laptop: the observation sheet as a page of ticks and choices next to the live record (spec-4-6 part 2, AC 13–17, extended). The report script merges everything into full Players rows. All five players use this same build; paper stays as the fallback for a single session.

## Boundaries & Constraints

**Always:**
- The normal build is untouched: `npm run build` has no playtest code or strings, and all existing tests pass unchanged (AC 1 of part 1).
- No change to `src/rules/`, `content/` or any game screen. New screens live in `src/playtest/` and appear only in `--mode playtest`, before the game starts and after the Journey summary.
- Nothing goes to the internet. Phone → laptop only, through the existing preview server and token.
- Player-facing text is Norwegian, using the fixed wording in `playtest-plan.md` → "Language". The facilitator's screens stay English.
- Questions come one per screen, in the plan's order (Q1 goal → Q2 SM-2b → Q3 → Q4), with no way back. Each answer is saved and sent as soon as it is given.
- Free text is allowed only in Q1 (one line, ≤ 200 characters), Q3 "Annet" (optional, ≤ 200) and the laptop's optional notes. Each such field says «Ikke skriv navnet ditt» (laptop: "No names"). Free text never leaves the laptop and is deleted with the records once the report is written.
- The laptop sheet page, its data and its save endpoint answer only the laptop itself (loopback) with the token. Everything else gets 403, and a normal preview gets 404.
- Every record and sheet is checked with a strict zod schema and a size limit.

**Never:** a form service or hosting; the traveller name or any personal data in a record or sheet; the player seeing the laptop clocks; editing the record's own values on the laptop; editing `sprint-status.yaml` on the branch (#104).

**Decisions (Christian, 2026-12-02):**
- Q1: one line of free text (recall, not recognition). Q2: Ja / Nei / Vet ikke; after Ja, «Når? Hvilken rute?» is answered by ticking among the player's own legs from the record. Q3: several ticks from «Nei, ingenting» · kartet · reisevalg (pris og dager) · pengene · dagene · bydagen · stemplene · ringe hjem · knappene / hvor jeg skulle trykke · Annet (optional text). Q4: 1–5 as buttons.
- Consent: the facilitator reads it aloud, and the player confirms Ja / Nei on the phone. Then «Har du sett eller spilt Worldbound før?» Ja / Nei on the phone.
- SM-2b counts the player's answer on the phone.
- All five players run on the same digital build. Christian opens and merges the PR himself after CI.
- The consent gets one more sentence, added after the approved consent line and the two #136 sentences, and written into the plan's Language table: «Svarene dine på spørsmålene etter spillet lagres bare på testlederens maskin og slettes når rapporten er skrevet.»
- Q1 has a «Vet ikke» button: the player can go on without typing, stored as `q1DontKnow: true`, and it counts as goal not understood.
- The Q3 list is accepted as written; Christian confirms Thomas agrees (his written approval covers the digital test).
- The spec stays one build (about 2,850 tokens, above the 1,600 guideline): Christian chose to keep it in one go. The I/O matrix and the matrix test audit guard against lost details.

**Decisions after the advanced elicitation (Christian, 2026-12-02, "apply everything as recommended"):**
- **Every player gets the questions**, also one stopped early (3 min, 25 min, asks to stop): the facilitator taps "Stop session → questions" on the phone (a facilitator-only control, not in the game's screens). It sets `endedAt` without a `result` and records the stop.
- **Q2 with no legs:** after Ja, if the record has no legs, Next works without a tick. Legs are shown in Norwegian (e.g. «Bergen → København, tog»).
- **Excluded players** (consent Nei, seen before Ja) see «Takk!» and «Gi telefonen tilbake» before Export, never the facilitator's screen.
- **Counting rule for faults (replaces the #136 row for the digital test):** a fault in the game itself is "not finished" and stays in the results. A fault in the playtest tooling (the record, the questions on the phone, or the laptop sheet) → the facilitator finishes that session on paper (questions aloud from the card, observations on a printed sheet), and the session stays valid; it is discarded only if it cannot be finished on paper. Both renew their confirmation of the changed counting rules before the first session.
- **Go/no-go:** the digital test is used only if this build is merged and checked on a real phone by the evening before the first session; otherwise all five players run part 1 plus paper. The frozen build gets the tag `playtest-v2`.
- **Build order:** phone screens and the record first, then the report merge, then the laptop sheet. If the sheet is not ready by the go/no-go, the observations go on paper for all five; the phone questions stay digital for all five.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Happy path | Hand over → consent Ja → seen before Nei → UJ-1 → New journey | Q1–Q4 on the phone, then «Gi telefonen tilbake», then Export. The record holds consent, answers and result; the laptop file equals it | N/A |
| No consent | Consent Nei | «Takk likevel» on the phone, then Export. Record `excluded: "noConsent"`, no game | Not counted as a player |
| Seen before | Seen before Ja | «Takk!», then Export. Record `excluded: "seenBefore"` | Not counted as a player |
| SM-2b Ja | Q2 Ja | The leg list shows every leg from the record; at least one must be ticked | Next stays unavailable until one is ticked |
| Reload in questions | Reload after Q2 is answered | Opens on Q3; Q1–Q2 are kept; `reloads` unchanged | — |
| Laptop not reachable | Phone cannot send | Questions and Export still work; Export says "Not sent" | Copy row as fallback |
| Sheet from phone | Phone opens the sheet URL | 403 | — |
| Q1 empty | Player taps «Vet ikke» | Stored as `q1DontKnow: true` | Next needs text or «Vet ikke» |
| Long text | > 200 characters | The field stops at 200 | Schema refuses longer |
| Stopped early | Facilitator taps "Stop session → questions" mid-journey | Q1–Q4 follow; record has `endedAt`, no `result`, and the stop | — |
| Q2 Ja, no legs | Record has no leg | Next works without a tick | — |
| Excluded hand-back | Consent Nei or seen before Ja | «Takk!» and «Gi telefonen tilbake», then Export | — |
| Reload before the game | Reload on consent or seen-before | Back on that screen; `reloads` unchanged | — |
| Tooling fault | The questions or the sheet fail mid-session | Facilitator finishes on paper; session valid; the sheet's "answers taken on paper" marks the source | Discard only if paper is impossible too |

</frozen-after-approval>

## Code Map

- `src/playtest/PlaytestShell.tsx` -- phases `setup | game | export | interrupted`; add `consent`, `questions`, `handBack`. `onJourneyOver` (from `App.tsx` `toStart`) must lead to `questions`, not `export`. `initial` state: a record with `endedAt` and unfinished answers resumes at the next unanswered question; `excluded` or finished answers → Export. Reload counting stays as decision D1.
- `src/playtest/record.ts` -- strict schema, `appendEvents`, `playersRow`, `PLAYERS_COLUMNS`. Add optional `consentAt`, `excluded`, `answers`. Keep `version: 1` (no real records exist yet).
- `src/playtest/sender.ts` -- reuse as is.
- `src/ui/App.tsx` -- `renderGame` already passes `onJourneyOver`; no change expected.
- `tools/playtest/server.ts` -- `createRecordMiddleware` (token, `readBody`, atomic write). Add the loopback-only sheet routes here; `req.socket.remoteAddress` is `127.0.0.1` or `::1` (or `::ffff:127.0.0.1`) for the laptop.
- `tools/playtest/report.ts` -- `readRecords` already skips `.sheet.json`; add the merge and the two counts.
- `vite.config.ts` -- playtest mode only: add a second entry `sheet.html` (`build.rollupOptions.input`). The normal build keeps `index.html` only.
- `tests/e2e-playtest/playtest.spec.ts`, `playwright.playtest.config.ts` -- extend, using the existing helpers in `tests/e2e/helpers.ts`.
- Do not change `src/rules/`, `content/`, `src/ui/screens/*`, `src/ui/sheets/*`.

## Tasks & Acceptance

**Execution:**
Order: phone and record first, then the report, then the laptop sheet (decision above).

- [x] `src/playtest/record.ts` -- add `consentAt`, `stoppedEarly` (reason: asked to stop / 3 min / 25 min / bug or crash), `excluded: "noConsent" | "seenBefore"`, `answers` (`q1` ≤ 200 / `q1DontKnow`, `sm2b: "yes" | "no" | "dontKnow"`, `sm2bLegs` = indices of leg events, `q3Open` ≤ 200 = the open Q3 answer word for word (added after Thomas's review of #137, see the change log), `q3` = list of option ids (only with `q3Open` on the phone), `q3Other` ≤ 200, `q4` 1–5, `doneAt`), `Q3_OPTIONS` with Norwegian labels, and the sheet schema with its enums (screens, help kinds, discard reasons, stop reasons). Keep every record ≤ `MAX_RECORD_BYTES`. Update the header comment: free text is now recorded, only in the answers (P6).
- [x] `src/playtest/Consent.tsx`, `src/playtest/Questions.tsx` (+ CSS modules) -- the phone screens: Norwegian text, NFR-4 targets ≥ 44 px, no horizontal scroll at 375 px, focus on each new heading. Q3 (amended after Thomas's review of #137): first Q3a, the open question alone with one line of free text (no «Vet ikke», no options shown), saved word for word as `q3Open`; then Q3b, «Hva handlet det om? Kryss av alt som passer.» with the ticks, only to categorise it. In Q3b «Nei, ingenting» clears the other ticks and they clear it; Next needs at least one tick. Q4: tap a number, then Next. Q1: Next stays visible above the keyboard at 375 px; «Vet ikke» is a secondary button. The player never sees "(= nei)" or other facilitator notes (P11).
- [x] `src/playtest/PlaytestShell.tsx` -- the new phases and resume logic (a reload on consent or seen-before returns there, no reload counted); the "Stop session → questions" control, visible only to the facilitator during the game (a small fixed button with a confirm step); Export shows the answers; "Delete and finish" also clears the answers.
- [x] `sheet.html`, `src/playtest/sheet/` -- the laptop page (React): picks the newest active session automatically and shows its P-number large (others selectable), clocks (since the journey start and the last event), the record read-only with a "matches" tick, rejected events with "reason enough?", the answers read-only, and the facilitator fields as ticks and choices with optional notes. Optional "answers taken on paper" fields (Q1–Q4) with source `paper`, for a tooling fault (P9). The "since last event" clock is labelled a hint: rejected taps are not progress. Poll every 2 s; save on every change.
- [x] `tools/playtest/server.ts` -- `GET /__playtest/sheet` (the page), `GET /__playtest/sessions` (records + sheets as JSON), `PUT /__playtest/sheet?s=<sessionId>` (writes `<sessionId>.sheet.json`); loopback + token, schema, size limit, atomic write; `PUT` needs an existing `<sessionId>.json` (else 404). Block `/sheet.html` and the data routes from other addresses. The sheet's JS bundle under `/assets/` stays public, which is fine because it holds no data.
- [x] `tools/playtest/report.ts` -- one full Players row per valid player (not excluded, not discarded) from record + sheet; counts: SM-2 (finished without help) and SM-2b (yes) out of valid players; excluded and discarded sessions listed; the answer source (phone / paper) per player. Two valid records for one P-number → print an error and stop, never pick one silently.
- [x] Tests -- unit: schema, resume logic, the sheet routes (loopback, 403, 404 in a normal preview), the report merge. jsdom: Consent and Questions, including the Q3/Q4 rules (and, after #137, no Q3 option in the DOM on Q3a, `q3Open` word for word incl. «nei», a reload between Q3a and Q3b resuming at Q3b). A test that every Norwegian string on the phone (consent, seen-before, Q1–Q4, the Q4 scale) equals the plan's Language table (P7). Playtest e2e: the happy path and every matrix row, the sheet page saving on the laptop, and no `answers` left in storage after "Delete and finish".
- [x] Docs -- `playtest-plan.md`: a "Digital protocol" section with the digital facilitator card (the consent line, the P_ sentence and both data sentences («Spillet registrerer …», «Svarene dine …») read aloud, and the two data sentences also shown on the phone's consent screen, all **before** the Ja / Nei tap → seen-before on the phone → script → game → questions on the phone → sheet), the changed counting rules (SM-2b counts the phone answer; the tooling-fault rule), go/no-go and the tag `playtest-v2`, paper as the per-session fallback, the new consent sentence in the Language table and the Q3 list; replace «SM-2b counts the spoken answer» for the digital test. `playtest-report.md`: method line, answer source, and a new renewed-confirmation line for both (☐ Thomas ☐ Christian) for the changed counting rules. `spec-4-6-playtest-build.md`: Boundaries "never free text" points to this spec; a pointer to it; Decision Q ("questions asked aloud") marked as replaced for the digital test. `README.md`: one line on the sheet page. Before the report quotes Q1, the Q3 open answer (added after #137) or «Annet», the facilitator checks them for names (plan).

**Acceptance Criteria:**
- Given the playtest build, when one player goes through setup, consent, UJ-1, the questions and the sheet, then `npm run playtest:report` prints that player's full Players row with no empty game or answer column.
- Given the normal build, when built and served, then no consent, question or sheet code or string is in `dist/`, and every existing test passes unchanged.
- Given the sheet page, when the facilitator ticks a field, then `<sessionId>.sheet.json` holds it within 2 seconds.

## Design Notes

The facilitator's sheet is mostly ticks, because the record and the answers already hold the game facts. "Finished without help" is derived (finished and no help), and shown rather than typed. Faults follow the counting-rule decision in the frozen block: game fault → not finished; tooling fault → finish on paper, valid unless paper is impossible.

## Verification

**Commands:**
- `npm run lint && npx tsc -b && npm test` -- all green
- `npm run build` then search `dist/` for `__playtest`, `Questions`, `sheet` -- no hit
- `PW_CHANNEL=chrome npm run test:e2e && PW_CHANNEL=chrome npm run test:e2e:playtest` -- all green

**Manual checks:**
- A real-phone run by Christian over the hotspot: consent, a short journey, the questions, Export, and the sheet on the laptop.

## Implementation Notes

Built by Claude Code (Opus 5.5, dispatched subagent) on 2026-12-02 in the worktree `story-4-6-digital-playtest`, not yet committed or reviewed by a person.

- **Code:** `src/playtest/record.ts` (answers, stop, consent and sheet schemas, `SHEET_FIELDS`, `Q3_OPTIONS`, `mergedAnswers`, `playersRow(record, names, sheet?)`), `progress.ts` (`resumePhase`, `nextQuestion`), `phoneText.ts` (every Norwegian phone string), `Consent.tsx`, `Questions.tsx`, `PhoneScreens.module.css`, `PlaytestShell.tsx` (phases `consent`, `seenBefore`, `questions`, `handBack`; `StopControl`; answers on Export), `sheet.html` + `src/playtest/sheet/` (page, saver), `tools/playtest/server.ts` (`createSheetMiddleware`, `readSessions`, `isLoopback`), `tools/playtest/report.ts` (merge, counts, duplicate stop), `vite.config.ts` (`build.rolldownOptions.input` in playtest mode only; `rollupOptions` is deprecated in Vite 8).
- **After the coordinator's review (2026-12-02):** the data sentences are read aloud and shown before «Ja»/«Nei»; a reload on the hand-back stays there until `handedBackAt`; the sheet picks the newest hand-over; `//`-paths are collapsed before the guards; the report warns on reloads / no end, lists missing SM-2b answers and the sheets' findings, and prints a duplicate P-number as a message.
- **Choices made where the spec was open:** seen-before is its own phase (`seenBefore`) and field (`seenBefore: boolean`), so a reload can return to it. The stop control is a faint 44 px ■ in the bottom-left corner (checked in screenshots and by the e2e journeys: it blocks no game target). Paper answers fill only the questions the phone lacks; the source is `phone`, `paper` or `phone + paper`, printed below the table, not as a new column. Without a sheet the facilitator columns stay empty, so the part-1 row test is unchanged. `/sheet.html` is never served directly (403 from other addresses, 404 on the laptop); the page is served only at `/__playtest/sheet`. Interrupted keeps only Export / Discard (a reload during play is an invalid session).
- **Tests changed:** the playtest e2e and `tests/ui/PlaytestShell.test.tsx` go through the consent and the questions now (the seed records gained `consentAt`/`seenBefore`; the ended-record reload test gained finished answers). Shared e2e steps moved to `tests/e2e-playtest/helpers.ts`. No normal-build test was edited; `tests/e2e/playtest-sheet-off.spec.ts` is new.

- **Accepted deviation (review pass 1, #19):** in a normal preview, `GET /__playtest/sheet`, `/__playtest/sessions` and `/sheet.html` get the game's `index.html` (200) from Vite's SPA fallback, not 404. `PUT /__playtest/sheet` is 404, and no sheet code or data exists in the normal build. Same reasoning as part 1's deviation 5 (AC 12).

## Spec Change Log

- **2026-12-02, review pass 1 (Blind Hunter, Acceptance Auditor): consent order.** The Docs task put the P_ sentence and the data sentences after the Ja tap, so the player consented before hearing how the answers are stored. Amended (outside the frozen block): all consent sentences are read before the tap, and the two data sentences are on the consent screen. Routed as a patch, not a full re-derivation, because the fix is text in the plan and on one screen. KEEP: everything else in the implementation; all 674 unit and 15 playtest e2e tests passed before this pass.

- **2026-12-02, Thomas's review of #137 (CHANGES_REQUESTED on d154703), approved by Christian:** decisions 1–4 (1: SM-2b answered on the phone, the facilitator asks the approved question unchanged; 2: Q1 «Vet ikke» never counts as understood; 3: Q3 asked open first, answer recorded word for word, the list only to categorise afterwards, options not shown before the answer; 4: all five digital, paper stays a valid fallback, ACs unchanged). Changes: Q3 split into Q3a (open, `answers.q3Open`) and Q3b (ticks); the facilitator reads each question aloud; report and sheet show the open answer first. The optional laptop Q3 categorisation Thomas allowed was not built. Note: the frozen block's Q3 line (several ticks) and its "Reload in questions → Opens on Q3" row are read as Q3a / Q3b from here on; the frozen text itself is unchanged. The refine "q3 only with q3Open" is on the phone record, not on the shared answers schema, so paper answers on the sheet may still hold ticks alone. Review of this change (one reviewer subagent, Edge Case Hunter + Acceptance Auditor): 1 should-fix patched (the paper fallback on the sheet had no field for the Q3 open answer, so a valid paper session lost the player's words; it now has «Q3 open answer, word for word», covered by the paper e2e test), 1 nit patched (a misleading test comment in `progress.test.ts`).

## Review Triage Log

Review pass 1 (2026-12-02): Blind Hunter (BH), Edge Case Hunter (EC), Verification Gap (VG), Acceptance Auditor (AA). Each claim was checked against the code before a verdict.

| # | Layer | Finding | Verdict | Evidence | Route |
|---|---|---|---|---|---|
| 1 | BH, AA | Data sentences heard only after the Ja tap | high | Plan card step 3 (Ja) before step 5 (data sentences); `Consent.tsx` shows only the consent line | patch (spec Docs task amended, see change log) |
| 2 | BH, AA | Reload on hand-back shows Export to the player | medium | `progress.ts:30` returns `export` for `excluded` / `doneAt` | patch |
| 3 | BH, AA, EC, VG | Sheet auto-pick jumps to a stale older session | high | `SheetPage.tsx:908` `list.find(active)`; `active()` ignores discarded and interrupted | patch |
| 4 | VG | Reopening the sheet not tested to keep saved ticks | medium (gap) | No test drives a sheet reload | patch |
| 5 | VG | `createSheetSaver` order untested | medium (gap) | No `saver` test | patch |
| 6 | VG | Corrupt or misnamed sheet files untested | medium (gap) | `reportMerge.test.ts` writes only valid sheets | patch |
| 7 | BH, AA | Reloaded or unfinished records counted as valid without warning | medium | `formatReport` excludes only `excluded` and `valid: discarded` | patch (warning) |
| 8 | BH | Missing SM-2b answers counted as "no" silently | medium | `sm2b` counts only `"yes"` | patch |
| 9 | EC, AA | Duplicate player ends in a stack trace | low | `main()` has no catch | patch |
| 10 | BH | Sheet notes, `recordMatches` difference and help outside never reach the report | medium | Not read by `playersRow` / `formatReport` | patch |
| 11 | EC, AA | `//sheet.html` skips the block | low | `new URL("//sheet.html", base)` gives host `sheet.html`, path `/` | patch |
| 12 | BH | AC 2 has no automated string check for the new code | low | Only a manual grep in Verification | patch |
| 13 | AA, BH | P7 string test does not check rows | medium | `planText.test.ts` matches any «…» quote | patch |
| 14 | BH | `epic-4-context.md` contradicts the digital protocol | medium | Still "questions stay oral", "by 2 Dec", old fault rule | patch |
| 15 | BH | `epic-4-context.md` dropped unrelated detail (UJ scripts, keyboard, breakpoints) | false | The epic context is a compiled digest; the detail is still in `epics.md`, the PRD and the UX docs | reject |
| 16 | BH | Part-1 spec "Not in scope: question sheets" not annotated | low | Line unchanged | patch |
| 17 | BH | A Nei player's minimal record kept without saying so | low | `onHandOver` sends the record before consent | patch (plan text) |
| 18 | BH | No renewed confirmation for the changed wording | medium | Only the counting rules got a renewal line | patch |
| 19 | AA, BH | Normal preview answers the sheet GETs with the game's `index.html` (200), not 404 | low | Vite's SPA fallback; PUT is 404 and no data is served | accepted deviation, recorded in Implementation Notes |
| 20 | EC | Menu "New journey" mid-journey reaches the questions without `endedAt` | false | The menu offers New journey only when the journey has ended (`App.tsx:272`) | reject |
| 21 | EC | Same menu path leaves the sheet without an end time | false | Same refutation as 20 | reject |
| 22 | AA | Schema does not tie `excluded`, `seenBefore` and `consentAt` together | low | Only a hand-edited file could break it; the fix adds refinements | reject |
| 23 | AA | Paper `sm2bLegs` not checked against the record | low | The report drops unknown indices; facilitator picks from a list | reject |
| 24 | AA | Code Map says `rollupOptions` | low | Implementation Notes record `rolldownOptions` (Vite 8) | reject (spec edit only) |
| 25 | BH | Q1 has no facilitator verdict (understood yes/no) | low | The paper sheet had the same field; not caused by this change | reject (pre-existing protocol) |
| 26 | BH | Stop control: no focus move, trap or Escape | low | Players use touch; the control asks for a reason and a confirm; the fix adds code | reject |
| 27 | BH, EC | Saver never retries a failed PUT; no `beforeunload` | low | Saves go to the laptop itself (localhost); "Not saved" is shown | reject |
| 28 | EC | Two sheet tabs can overwrite each other | low | One facilitator, one tab; fix adds versioning | reject |
| 29 | EC | Overlapping polls can reorder | low | Localhost polls return in milliseconds | reject |
| 30 | EC | `isLoopback` misses other 127.x addresses | false | The laptop connects as 127.0.0.1 or ::1 | reject |
| 31 | EC | Printed sheet address wrong if the port changes | false | `preview:playtest` uses `--strictPort` | reject |
| 32 | EC | Orphaned sheet without a record dropped silently | low | PUT needs an existing record (404), so it cannot arise through the page | reject |
| 33 | EC | Paper Q1 of only spaces counts as answered | low | Unlikely; fix adds a branch | reject |
| 34 | EC | Cut inside a surrogate pair at 200 | low | Emoji at exactly 200 in a note is unlikely | reject |
| 35 | EC | Sheet schema accepts contradicting fields | low | Only hand-edited files; the page never writes them | reject |
| 36 | EC | Part-1 records resume at the wrong screen | false | No part-1 records exist on any phone (all test records deleted 2026-12-01) | reject |
| 37 | BH | `PLACE_NO` / `MODE_NO` outside the P7 test | low | Place and mode names are content, not protocol wording; every mode is mapped | reject |
