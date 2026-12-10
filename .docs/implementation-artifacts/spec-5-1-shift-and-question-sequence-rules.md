---
title: 'Story 5.1 — Shift and question sequence rules'
type: 'feature'
created: '2026-12-06'
status: 'in-review'
baseline_commit: 'c6c9686'
route: 'direct'
context:
  - '{project-root}/.docs/planning-artifacts/prds/prd-worldbound-nomad-2026-10-12/prd.md'
  - '{project-root}/.docs/planning-artifacts/epics.md'
  - '{project-root}/.docs/implementation-artifacts/decision-proposal-epic-5.md'
  - '{project-root}/.docs/brainstorming/brainstorm-final-week-epics-5-7-2026-12-06/final-week-plan-2026-12-06.md'
---

## Intent

The rules for Work (PRD §4.9): a shift turns one day into money through a five-question quiz, and each destination with work has a fixed sequence of 15 questions. The rules also confirm the FR-13 [EXT] assumption with the strict reading (Decision P): a shift that is available here and now keeps the journey from ending. Owner: Thomas. Reviewer: Christian (final-week plan, #140, decision 8). Content (5.2) and the quiz screen (5.3) are Christian's and build on the types and queries defined here.

**Gate (#140, Thomas 2026-12-06):** Work batch 1 is a conditional target behind `v1.0-core`. The code (#146) merges only when this spec is approved and the code is green and reviewed by the batch 1 stop. If it is not, the submission is `v1.0-core` without Work.

**Revised 2026-12-06 after Christian's review** (approve-with-changes on #143; point 1 marked re-check): a shift is answered one question at a time (R3), the question files are one per city with the fields 5.2 needs (Design → Content), `config.work` is required with stricter bounds, call home is not pushed while a shift is possible (R6), and the queries never send an unanswered question's answer to the screen.

## Boundaries

- **The core behaviour does not change while no destination has a question sequence.** No test of core behaviour changes. The changes to existing test files are: the six content fixtures gain the required `work` values in their config; `EXPECTED_ROWS` FR-13 rises from 16 to 23 for the Decision P rows. Every other existing assertion is unchanged (`startJourney.test.ts` included: `questionsUsed` and `lastAnswer` are optional and a new journey has neither). Work only exists where content gives it (Decision O), and today no destination has a sequence.
- **No new gameplay values outside content.** The shift length, the pay per correct answer and the days per shift come from `content/config.json` (AD-5, NFR-7).
- **30 days are kept** (#140, Thomas 2026-12-06). This story does not touch `totalDays`. Whether Work changes SM-2b is a hypothesis; this story makes no claim about it.
- **Not in scope:** accommodation tiers (FR-17: every shift has 5 questions, PRD §9.2), night departures (FR-23, Decision E's budget case cannot occur yet), the question texts and their fact check (5.2), the quiz screen, its copy and the Map line that uses `stuckPrompt` (5.3), rank titles (5.3), autosave (6.1).
- **AD-1 and AD-3 hold.** Everything is in `src/rules/`, pure and synchronous. The UI never checks an answer or computes pay, and never receives an answer before it is stored.

## Rules

### R1 — Where work exists (FR-15, FR-16, Decision O)

A destination has work when content has a question sequence for it. A sequence is exactly 15 questions in a fixed order. Each question has 4 options and exactly one correct option. Home never has work. A destination without a sequence has no work, and the reason is `NO_WORK_HERE`.

### R2 — When a shift can start (FR-15, Decision C)

When no shift is open, `checkShift(state, content)` returns the first failure in this fixed order:

| Order | Condition | Reason |
|---|---|---|
| 1 | The journey has ended | `JOURNEY_ENDED` |
| 2 | At home | `AT_HOME` |
| 3 | No question sequence here | `NO_WORK_HERE` |
| 4 | No city day here in this journey (`cityDays[position]` is 0 or missing) | `NO_CITY_DAY_HERE` |
| 5 | Fewer questions left here than a shift needs (no partial shift, PRD §12) | `NO_QUESTIONS_LEFT` |
| 6 | Days remaining < days per shift | `NOT_ENOUGH_DAYS` |

While a shift is open, only an ended journey stops the next answer (the shift's day is already counted). Money never blocks a shift. Starting a shift that leaves home unreachable is allowed and carries `homeUnreachable: true`, the same as a city day (Decision M).

### R3 — Answering one question at a time (FR-15, FR-16)

`apply(state, answerQuestion({ choice }), content)` answers the next question here:

- `choice` must be a whole option index 0–3; anything else is rejected with `INVALID_ANSWERS`, after the R2 checks, and never throws (AD-4).
- The question is the sequence's question at `questionsUsed[position]` (0 when the field or the entry is missing).
- The **first answer of a shift** adds `daysPerShift` to days used. Every answer adds `payPerCorrect` to money when it is right, adds 1 to `questionsUsed[position]`, and is stored as `lastAnswer: { at, question, choice }`.
- A shift is **open** while `questionsUsed[position]` is not a whole number of shifts. That needs no new field: the schema makes 15 divisible by `questionsPerShift`, so a save in the middle of the quiz continues at the next unanswered question.
- **While a shift is open,** travel, a city day and call home are rejected with `SHIFT_IN_PROGRESS` (after `JOURNEY_ENDED`, before their other reasons), and the queries that show them (`routesFrom`, `cityDayStatus`, `callHomeStatus`) say the same. After the last answer of the shift they are available again as before.
- Stamps, album, city days, position and `calledHome` do not change. A shift gives no stamp and costs no stay (PRD glossary).
- Every other action drops `lastAnswer`, so the quiz never shows an old answer.

Because each answer is stored before the next question is shown, leaving the quiz or reloading never asks an answered question again, and a shift pays at most `questionsPerShift × payPerCorrect` (€120). With the content values a destination supports exactly three shifts.

### R4 — The sequence never repeats (FR-16)

Within a journey each question is asked at most once: the next question at a destination is the one after the last answered, also after travelling away and coming back. A new journey has no `questionsUsed` field, so none are used. When the sequence is used up, `checkShift` gives `NO_QUESTIONS_LEFT`, which 5.3 shows as "no more work in this city". `questionsUsed` stays a counter, not a list of ids: in the final week a question is corrected where it stands and never moved.

### R5 — Decision P in the end rules (FR-13 [EXT], strict reading)

In `evaluateEnd`, with `shiftAvailable = checkShift(state, content).ok` (true while a shift is open):

- **An open shift:** the state is returned as is, so a shift that uses the last day pays all its answers before the journey can end.
- **Rule 2 (stranded):** call home offered and not fitting **and no shift available** → `failed`/`stranded`.
- **Rule 3 (out of days):** no call home, no travel, no city day **and no shift available** → `failed`/`outOfDays`.
- A city day that would first unlock a shift does not count: a player who arrives without money for travel or a city day here, and without a city day spent here, is stranded as in the core.
- A player who returns broke to a city with an earlier city day and questions left goes on: a shift is available here and now.
- The journey still always ends: every shift uses at least a day (`daysPerShift ≥ 1`) and its questions.

`end.ts` imports `checkShift` from `work.ts`. `work.ts` imports only `cityDay.ts`, `days.ts` and the leaf `shiftOpen.ts`, never `apply.ts`, `end.ts` or `queries.ts` (#38). `travel.ts`, `cityDay.ts` and `callHome.ts` read `shiftOpen.ts` for the block.

### R6 — Call home is not pushed while a shift is possible (UJ-3)

`stuckPrompt(state, content)` gives `"callHome"` only when call home is offered **and** no question can be answered here (no shift available or open); otherwise `null`. The Map opens call home by itself only on `"callHome"` (5.3 changes that one line in `MapScreen.tsx`). When call home fits and a shift is available, both stay possible and the player chooses.

## Design

### Content

`content/config.json` has the work values. `Config.work` is **required**; the schema checks positive whole numbers, `daysPerShift ≥ 1` and that `questionsPerShift` divides the 15 questions into whole shifts:

```json
"work": { "questionsPerShift": 5, "payPerCorrect": 24, "daysPerShift": 1 }
```

The questions are **one file per destination**, `content/questions/<destId>.json` (spine, Content files), so 5.2 can ship one city per PR without conflicts. The loader reads the folder with `import.meta.glob`; the file name must equal the file's `destId`; an empty folder (only `.gitkeep`) means no work anywhere. A file:

```ts
interface QuestionSequence {
  destId: string;                 // equals the file name
  questions: Question[];          // exactly 15, in order
}
interface Question {
  id: string;                     // `{destId}-q01` … `-q15`, in order
  prompt: string;                 // quiz card; ignored by the rules
  options: [string, string, string, string]; // quiz card; ignored by the rules
  correct: 0 | 1 | 2 | 3;         // the only field the rules read
  source: string;                 // URL, required: the NFR-8 review table; ignored by the rules
  explanation?: string;           // shown after the answer; ignored by the rules
  topic?: string;                 // lowercase kebab, e.g. food, animal, sight: the card's picture (5.3); ignored by the rules
  sightId?: string;               // the 2 sight questions (FR-16); ignored by the rules
}
```

The schema (`src/content/schema.ts`) checks, with one error listing every problem as today, each named by file and path (`questions/paris.json: questions[2].source: …`):

- a file only for a known destination, never for home, named after its `destId`;
- exactly 15 questions, ids in order, 4 non-empty distinct options, `correct` in 0–3, `source` a URL, `topic` a kebab id, no unknown fields;
- exactly 2 questions with a `sightId`, each naming a different sight of that destination (whether the answer appears in the sight's fact is 5.2's fact check, not the schema).

The loader returns `Content.questions: QuestionSequence[]`, in file-name order. In `parseContent` the `questions` input is optional and missing means no files, so the test fixtures need no question files.

### State

`GameState` gains two optional fields, so a new journey and a save from before Work need neither:

- `questionsUsed?: Record<PlaceId, number>` — questions answered per destination. Missing means none.
- `lastAnswer?: { at: PlaceId; question: number; choice: number }` — the stored answer to the most recent question.

**Autosave (6.1, Christian):** the save loader accepts a state without either field and keeps them when they are there, also in the middle of a shift (`questionsUsed` values are whole numbers 0–15 for known destinations; the 6.1 spec validates them).

### Action, reasons, queries

- `Action` gains `{ type: "answerQuestion"; choice: number }` and the creator `answerQuestion({ choice })`.
- `ReasonCode` gains `NO_WORK_HERE`, `NO_CITY_DAY_HERE`, `NO_QUESTIONS_LEFT`, `INVALID_ANSWERS` and `SHIFT_IN_PROGRESS`. Copy for each is 5.3's.
- `shiftStatus(state, content): ShiftStatus` — what the Map, the city-day card and the quiz show: `available` (exactly what `apply(answerQuestion)` accepts with a valid choice), `reason`, `open`, `answeredInShift`, `questionsLeft`, `questionsPerShift`, `payPerCorrect`, `maxPay`, `daysUsedAfter` (today's when open, `daysUsed + daysPerShift` when a shift can start, `null` when no shift is available, as `cityDayPlan`) and `homeUnreachable`.
- `nextQuestion(state, content): QuestionView | null` — the question the next answer is for, **without `correct`**, `source` or `explanation`: `{ id, prompt, options, topic, sightId, number }` (`number` is 1–5 in the shift).
- `lastAnswer(state, content): AnswerView | null` — after the answer is stored: `{ questionId, choice, correct, correctOption, explanation }`; `null` when the last action was not an answer.
- `stuckPrompt(state, content): "callHome" | null` — R6.

## Acceptance Criteria

1. **Given** content with no question files **when** any journey is played **then** no test of core behaviour changes, `shiftStatus` is unavailable with `NO_WORK_HERE` at every destination, and the end rules behave exactly as today.
2. **Given** a destination with a sequence and a city day spent there **when** the player answers a shift with 4 of 5 right **then** money rises by €96, days used by 1 (at the first answer), `questionsUsed` by 5, and nothing else but `lastAnswer` changes (UJ-3's first shift).
3. **Given** the same destination **when** three shifts have been answered **then** a fourth cannot start (`NO_QUESTIONS_LEFT`), and the 15 questions were asked once each in sequence order, also with travel away and back between shifts.
4. **Given** each condition in R2's table **then** `checkShift`, `shiftStatus`, `nextQuestion` and `apply(answerQuestion)` agree, in the table's order.
5. **Given** an invalid `choice` (out of range, negative, not whole, not a number, missing) **then** `apply` rejects with `INVALID_ANSWERS` and never throws (AD-4).
6. **An open shift:** travel, a city day and call home are rejected with `SHIFT_IN_PROGRESS` in `apply` and in the queries until the last answer; afterwards they are available again.
7. **No double pay:** leaving the quiz or reloading in the middle of a shift (a JSON round trip of the state) never asks an answered question again, and a shift pays at most €120. A shift that uses the last day pays every answer before the journey ends.
8. **Decision P:**
   - stranded with no shift available: unchanged from the core;
   - call home offered but not fitting, with a shift available: the journey goes on;
   - broke on arrival with no city day here (a sequence exists): stranded (strict reading);
   - broke on returning to a city with an earlier city day and questions left: the journey goes on;
   - the last questions used up, with no money for travel or a city day: stranded;
   - call home fits and a shift is available: both stay possible, and `stuckPrompt` is `null`;
   - out of days not reached while a shift is still available;
   - the answer that uses the last questions can end the journey.
9. **The screen never sees an answer early:** `nextQuestion` has no `correct`; `lastAnswer` gives it only after the answer is stored.
10. **Content:** the schema rejects each rule in Design → Content with a `ContentError` naming the file and path, and accepts an empty folder.
11. **UJ-3 (PRD §2.4)** as a rules test on the real content with a TEST sequence for Tokyo: €240 after the Senso-ji city day, shifts with 4 and 5 right → €456, plane to Sydney → €156, city day in Sydney affordable.
12. **Balance before Friday:** with TEST sequences for the batch 1 cities, Copenhagen, Paris, Tokyo and London (Decision S, Thomas 2026-12-07 on #147), and every answer right, every goal set of the core stays reachable and six or more stamps can reach home. Measured on 2026-12-07: goal sets 4 → 60, and the search found journeys home with at most 7 stamps (with Rome instead of Tokyo on 2026-12-06: 4 → 59, at most 7). The search works only right after the first city day in a city, so these are lower bounds of what Work allows. The numbers are for tuning `payPerCorrect` before 5.2's content; the test asserts only the two statements.
13. **Traceability:** the tests are named by FR (`describe("FR-15 …")`, `"FR-16 …"`, `"FR-13 Decision P …"`). The FR-13 Decision P rows go into the checked table of `fr-test-map.md` (FR-13 in `EXPECTED_ROWS` 16 → 23). FR-15 and FR-16 are [EXT] and not SM-1 FRs, which the guard allows only, so they are listed in a separate "Extension FRs" section of the map, outside the guard.

## Tests

- `tests/rules/work.test.ts`: R1–R6 and AC 1–9, 11, with the small fixture or the real content plus TEST sequences from `tests/rules/helpers.ts` (`sequenceFor`; the real content stays empty until 5.2).
- `tests/content/questions.test.ts`: AC 10.
- `tests/balance/balance.test.ts`: AC 12 (the core assertions are unchanged).
- `npm test`, `npm run lint`, `npm run build`, the e2e suite and the playtest e2e stay green on CI.

## Dependencies and order

1. This spec approved by Christian (re-check of point 1 on Monday 7.12).
2. #146 (the code) reviewed in the same round; merged by Wednesday 9.
3. 5.2 writes `content/questions/<destId>.json` with the `Question` shape; 5.3 uses `shiftStatus`, `nextQuestion`, `lastAnswer`, `stuckPrompt` and the five reason codes.
4. 6.1 autosave: the two optional fields above.

## AI Involvement

Spec drafted by Claude Code (Opus 5.5) for Thomas from the PRD (FR-13, FR-15, FR-16, §9.9), the decision note for Epic 5 and the final-week plan (#140), and revised after Christian's review of #143. Thomas owns the story (#140); Christian reviews it.
