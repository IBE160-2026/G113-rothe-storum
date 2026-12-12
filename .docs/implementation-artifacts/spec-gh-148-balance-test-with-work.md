---
title: 'gh-148: balance test with Work in all eight cities, and "Worldbound" at 7 stamps'
type: 'chore'
created: '2026-12-12'
status: 'review'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/planning-artifacts/prds/prd-worldbound-nomad-2026-10-12/prd.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The rank title "Worldbound" (8 stamps, FR-25, Decision U) assumes 8 stamps can be reached within €1,500 and 30 days (#148). The only check with Work (#146) used TEST sequences in four cities; since #161 and #181 all eight destinations have real questions.

Measured on `main` `6dfcdba` (2026-12-12), Work in all 8 cities, every answer right; reproduced by an independent review:
- At €24 per correct answer: goal sets with 5, 6, 7 stamps (56, 28, 8); with a full album 56, 28, 6. **No 8.** The cheapest 8-stamp journey (unlimited money) takes 18 days and costs €2,985; 12 days of work earn at most €1,440, so it is **€45 short**. Money is the limit, not days.
- The best 7-stamp journey arrives home with €850 left, room for about 35 wrong answers. 7 is hard but reachable for a real player; 8 at €25 would be one route with no mistakes, no sights and €15 left.

**Approach (option D, Christian, 2026-12-12, after elicitation):** keep the economy (€24) and move the top title to what the game can reach: 5 → "Tourist", 6 → "Globetrotter", 7 or more → "Worldbound". The threshold is a content value, `config.worldboundStamps` (7). The balance test gets cases on the real content that show 7 is reachable (also with a full album) and 8 is not. Rejected: B (pay €25: a balance change for an unplayable route, against SM-C2), E (a rule capping the journey at 7: same outcome as D, since 8 is already unreachable, but a new rule, UI and tests), cutting a destination (far too large), more start money (breaks SM-3).

**This deviates from the agreed plan.** #148 and `sprint-plan.md` (Risks) say "if it is not reachable, the title is kept and the finding is recorded" (option A). D keeps the finding and changes only a label (Decision U: "a label only and changes no rule"). The deviation is recorded in the PRD (FR-25, Decision U, Revision Log), the sprint plan and the PR, and needs Thomas's approval.

## Boundaries & Constraints

**Always:**
- **Ask Thomas for a yes/no on D before implementing** (P1), and **merge only after he approves the PR** (cut rule #147). If he says no or does not answer by tonight, the titles stay and only the balance test and the finding are merged (option A).
- Drive the game only through `apply`. The four SM-3 cases without Work stay unchanged.
- The threshold comes from content, never a constant in `src/` (as `rankTitle` says today).
- The new balance cases get an explicit time-out (60 s, as today).
- Run e2e and playtest-e2e before the PR is opened (P4).

**Never:**
- Change prices, pay, days, questions per shift or any rule. `rankTitle` stays a label (FR-25, NFR-2).
- Weaken a test to make it pass: change only the expected title for 7 stamps.
- Edit `sprint-status.yaml` (#104) or the `.working/` mockups.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Work keeps every core option | real content, search without and with Work | every goal set without Work also reaches the goal with Work | N/A |
| Worldbound is reachable | real content (€24) with Work | at least one 7-stamp goal set | N/A |
| Also with a full album | real content with Work and sights | at least one 7-stamp goal set | N/A |
| 8 is not reachable (the finding) | real content with Work, with and without sights | no 8-stamp goal set | fails if content later makes 8 reachable: re-check the titles |
| Titles | goal reached with 5 / 6 / 7 / 8 stamps | Tourist / Globetrotter / Worldbound / Worldbound | no title without the goal, as today |
| Content without the field | config without `worldboundStamps` (test fixtures) | threshold = number of destinations (today's rule) | N/A |
| Invalid threshold | `worldboundStamps` ≤ `goalStamps` or > number of destinations | content load fails with a clear message | zod check, like the other content checks |

</frozen-after-approval>

## Code Map

- `content/config.json` -- add `"worldboundStamps": 7`. No other value changes.
- `src/content/schema.ts` -- optional `worldboundStamps` (positive int), checked against `goalStamps` and the number of destinations.
- `src/rules/types.ts` -- config type; the `RankTitle` comment at line 489.
- `src/rules/queries.ts:322–340` -- `rankTitle`: `worldbound` at `config.worldboundStamps ?? destinations.length`; comment.
- `tests/rules/rank.test.ts:22–35` -- 7 → worldbound; assert the real threshold is 7.
- `tests/ui/JourneySummary.test.tsx:357` -- 7 → Worldbound.
- A content test for the new check (the valid fixture without the field still loads; a threshold ≤ goal fails).
- `tests/balance/balance.test.ts` -- replace the last `it` (TEST sequences, four cities) with the matrix cases on the real content; correct the "lower bound" comment (Design Notes).
- `.docs/test-report/fr-test-map.md:208` -- "5 → Tourist, 6 → Globetrotter, 7–8 → Worldbound"; balance rows in "Extension FRs" (not in the SM-1 rows, whose count `tests/traceability.test.ts:35` pins).
- `prd.md:379` (FR-25), §9.11 Decision U (outcome and deviation), Revision Log line.
- `sprint-plan.md:90` -- Risks row outcome and deviation.
- `EXPERIENCE.md:186` -- rank row: "Globetrotter" (6) / "Worldbound" (7–8).
- Brief, `epic-5-context.md`, `sprint-change-proposal-2026-12-07.md`, `spec-5-*` -- historical; leave.

## Tasks & Acceptance

**Execution:**
- [x] Ask Thomas (comment on #148) for yes/no on D before code.
- [x] Config, schema, type, `rankTitle` -- threshold from content.
- [x] `rank.test.ts`, `JourneySummary.test.tsx`, content test -- 7 → Worldbound, the new check.
- [x] `tests/balance/balance.test.ts` -- matrix cases with a 60 s time-out; comment fix.
- [x] `fr-test-map.md`, `prd.md`, `sprint-plan.md`, `EXPERIENCE.md` -- titles, finding, decision and deviation.

**Acceptance Criteria:**
- Given the real content at €24, when `npx vitest run tests/balance` runs, then all cases pass: 7 reachable (also with a full album), 8 not.
- Given a journey that reaches the goal with 7 stamps, then the summary shows "Rank: Worldbound".
- Given the whole suite, then lint, `tsc -b`, `npm test`, `npm run test:e2e` and `npm run test:e2e:playtest` pass.
- Given the PR, then it names the deviation from the plan, asks Thomas to approve, gives the €45 finding, and says `sprint-status.yaml` needs no change.

## Implementation Notes

- Thomas said yes to D on #148 (2026-12-12 11:02). Implemented the same day.
- `worldboundStamps` is checked in two places: above `goalStamps` inside `configSchema` (one file), and at most the number of destinations as a cross-file check (`checkWorldbound`, run when config and destinations are valid).
- Extra tests beyond the Code Map: `rankTitle` without the field falls back to every destination; a balance case that the threshold in content (7) is a reachable goal set. The goal-of-6 case in `rank.test.ts` now sets `worldboundStamps: 8` so 7 stays Globetrotter there.
- `epic-5-context.md` rank line updated (Thomas's note in the review of #182), unlike the other historical files.
- Verified (Claude, local): lint, `tsc -b`, `npm test` 930/930, `test:e2e` 66/66, `test:e2e:playtest` 16/16. Mutation: `worldboundStamps: 8` fails exactly the four 7-stamp cases (rank, summary, real-content threshold, balance threshold).

## Spec Change Log

- 2026-12-12 -- Approach changed from B (pay €25) to D (Worldbound at 7) after advanced elicitation (reframe, morphological analysis, subtraction, map vs territory, cascading failure). Christian approved. P2 (fallback) and P3 (sights honesty) from the first elicitation fall away: D needs no balance change, and 7 is reachable with a full album.

## Review Triage Log

| # | Finding (independent review of option B, 2026-12-12) | Verdict | Action under D |
|---|---|---|---|
| R1 | 18 failing tests in 5 files at €25 | high | moot: pay stays €24 |
| R2 | The approach deviates from #148 / sprint plan | high | Intent and docs name the deviation |
| R3 | `prd.md` and `DESIGN.md` state €24 amounts | medium | moot: amounts unchanged |
| R4 | No SM-3 rows in `fr-test-map.md`; SM-1 row count is pinned | medium | rows in the extension section |
| R5 | New cases need a time-out | low | 60 s time-out |
| R6 | Mutation AC needs a manual config edit | low | the "8 not reachable" case is the guard |

## Design Notes

**Why the search is exact** (confirmed by the review). Every answer right is the most Work can pay. A shift costs a day and no stay, so moving a later shift right after the first city day keeps the days total, gives the money sooner, and its preconditions still hold; travel needs only `days ≤ remaining`. A second city day gives no stamp. So the search's answer is the true maximum.

**Why D, not E.** With €24 the economy already stops at 7 stamps, so a rule capping the journey at 7 changes no outcome; it only adds code. Moving the label is the subtraction.

**Why an optional content field.** `rankTitle` takes its thresholds from content today (`goalStamps`, the number of destinations). `worldboundStamps` keeps that, and falling back to the number of destinations leaves the test fixtures and today's rule for small content unchanged.

## Verification

**Commands:**
- `npx vitest run tests/balance tests/rules/rank.test.ts tests/ui/JourneySummary.test.tsx` -- expected: all pass.
- `npm run lint && npx tsc -b && npm test && npm run test:e2e && npm run test:e2e:playtest` -- expected: green.
