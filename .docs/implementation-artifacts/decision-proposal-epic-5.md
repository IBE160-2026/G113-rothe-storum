# Decision proposal: before the Work epic (issues #6, #7, #8)

**Date:** 2026-11-30 · **Proposed by:** Christian Storum, with Claude Code · **To confirm:** Thomas Rothe, in the PR review · **Status:** proposed

## Why now

- Epic 5 (Work) says "Decide PRD Open Question 6 first", and Story 5.1 must "confirm the FR-13 [EXT] stranded assumption" (`epics.md` → Epic 5).
- S4 (Mon 7 – Sun 13 Dec) is the only sprint for extension work, and only if S3 is green (`sprint-plan.md`). Settling these questions now means S4 can start on the stories straight away.
- None of the open PRs (#102, #112, #114, #124, #126, #128, #129) touches the PRD, so this change does not conflict with them.

What the assessment guide requires, and what is a recommendation: nothing in the guide requires Work. The guide rewards traceable decisions (process and AI governance, 30%), so this note records the options as well as the choice. The recommendations below are Claude's. Christian chose the strict reading for #8.

## #6 — PRD OQ6: work only where the question sequence is ready → Decision O

**Question.** Should work be offered only at a destination whose full question sequence is merged and reviewed (instructor suggestion, `tilbakemelding-prd.md` §4.3)?

| Option | For | Against |
|---|---|---|
| **A. Yes, per destination (chosen)** | Work ships one city at a time; tests use small sequences (NFR-7); fits a one-week S4 | A journey can meet cities without work; needs a "no work here" string |
| B. All 8 destinations at once | One rule everywhere | 120 questions through the three NFR-8 steps in one week |
| C. Partial sequences allowed | Content can grow gradually | Changes shift counts per tier (15 = 5 × 3 = 3 × 5, addendum §5) |

**Consequences:**
- FR-15 gets the rule, and FR-16's "exactly 15 questions" applies to destinations with work.
- The content schema must allow a destination without a question sequence (Story 5.1/5.2).
- EXPERIENCE.md `work.unavailable` has no string for "no work in this city". It is added in Story 5.3, together with the UJ-3 update (#9).
- Content order (recommendation, not part of the decision): first London and Paris. Players earn money there before long-haul flights, and Tokyo and Sydney are only reachable with work (PRD OQ1). The balance test must then know which destinations have work.

## #8 — FR-13: a shift prevents "stranded" → Decision P (strict reading)

**Today** (`src/rules/end.ts`, rule 2): when call home is offered but does not fit days remaining, the journey ends as `stranded` at once.

**Assumption in the PRD:** "once work exists, the journey is not stranded while a shift is available".

| Reading | Rule | For | Against |
|---|---|---|---|
| **Strict (chosen)** | Not stranded while a shift is available *here and now* (city day spent here, questions left, days remaining > 0) | One-step check; easy to test; same as the assumption text | A player who arrives broke, without a city day here, is stranded even if a city day + shift could rescue them |
| Wider | Also not stranded if an affordable city day here would unlock a shift | Fairer to the player | Two-step lookahead in the end rule; more edge cases |

**Gap found:** FR-13's "Out of days" lists the actions that keep a journey going (travel, city day, call home) but not shifts. Without "no available shift", the journey could end while the player can still work. The PRD now adds it.

**Never stuck:** every shift uses one day and some questions, so a chain of shifts always ends in travel, call home, "stranded" or "out of days" (§4.8).

**For Story 5.1:** `evaluateEnd` gets a `checkShift(state, content).ok` condition in rule 2 (stranded) and rule 3 (out of days). Tests: stranded with no shift (core behaviour unchanged), not stranded with a shift available, broke on arrival without a city day (strict reading: stranded), last question used (stranded or out of days).

## #7 — PRD OQ7: direction of night departures → deferred

**Question.** Routes are bidirectional. Do night departures run both ways, or only in the direction addendum §5 lists?

**Proposal:** defer the decision. Night departures are in Epic 7 ("if time allows"), after Work, Save and Nomad (PRD §9.2), and S4 only has room for Epic 5. Until a decision is made, the listed direction applies, as EXPERIENCE.md and DESIGN.md already assume. Then no document has to change now. If Epic 7 starts, decide before the story, and rerun the balance test (both directions make the game even easier, OQ2).

## Changed in this PR

- `prd.md`: FR-13, FR-15, FR-16, §9.9 (Decisions O and P), §11 OQ6/OQ7, §12, revision log.
- Not changed: addendum values, the code (the core behaviour of FR-13 is the same), `epics.md`, EXPERIENCE.md.
