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

**Gate (#140, Thomas 2026-12-06):** Work batch 1 is a conditional target behind `v1.0-core`. The code for this story starts only when this spec is approved, and it merges only when it is green and reviewed by the batch 1 stop. If it is not, the submission is `v1.0-core` without Work.

## Boundaries

- **The core behaviour does not change while no destination has a question sequence.** Every existing rule, unit, balance and e2e test passes without changes to its assertions. Work only exists where content gives it (Decision O), and today no destination has a sequence.
- **No new gameplay values outside content.** The shift length, the pay per correct answer and the days per shift come from `content/config.json` (AD-5, NFR-7).
- **30 days are kept** (#140, Thomas 2026-12-06). This story does not touch `totalDays`. Whether Work changes SM-2b is a hypothesis; this story makes no claim about it.
- **Not in scope:** accommodation tiers (FR-17: every shift has 5 questions, PRD §9.2), night departures (FR-23, Decision E's budget case cannot occur yet), the question texts and their fact check (5.2), the quiz screen and copy (5.3), rank titles (5.3), the balance test with Work (batch 1 stop), autosave (6.1).
- **AD-1 and AD-3 hold.** Everything is in `src/rules/`, pure and synchronous. The UI never checks an answer or computes pay; it calls the queries below.

## Rules

### R1 — Where work exists (FR-15, FR-16, Decision O)

A destination has work when content has a question sequence for it. A sequence is exactly 15 questions in a fixed order. Each question has 4 options and exactly one correct option. Home never has work. A destination without a sequence has no work, and the reason is `NO_WORK_HERE`.

### R2 — When a shift is available (FR-15, Decision C)

`checkShift(state, content)` returns the first failure in this fixed order:

| Order | Condition | Reason |
|---|---|---|
| 1 | The journey has ended | `JOURNEY_ENDED` |
| 2 | At home | `AT_HOME` |
| 3 | No question sequence here | `NO_WORK_HERE` |
| 4 | No city day here in this journey (`cityDays[position]` is 0 or missing) | `NO_CITY_DAY_HERE` |
| 5 | Fewer questions left here than a shift needs (no partial shift, PRD §12) | `NO_QUESTIONS_LEFT` |
| 6 | Days remaining < days per shift | `NOT_ENOUGH_DAYS` |

Money never blocks a shift (it costs no money). A shift that leaves home unreachable is allowed and carries `homeUnreachable: true`, the same as a city day (Decision M).

### R3 — Working a shift (FR-15, FR-16)

`apply(state, workShift({ answers }), content)`:

- `answers` is an array with exactly one option index (0–3) per question in the shift, in order. Anything else (wrong length, not whole numbers, out of range, not an array) is rejected with `INVALID_ANSWERS`, after the R2 checks.
- The shift takes the next `questionsPerShift` questions of this destination's sequence, starting at `questionsUsed[position]` (0 when the field or the entry is missing).
- Correct answers = the answers equal to each question's correct option.
- Money rises by `correct × payPerCorrect`. Days used rise by `daysPerShift`. `questionsUsed[position]` rises by `questionsPerShift`.
- Stamps, album, city days, position and `calledHome` do not change. A shift gives no stamp and costs no stay (PRD glossary).
- The end rules run afterwards, as for every action (`withEnd`).

With the content values (`questionsPerShift` 5, `payPerCorrect` 24, `daysPerShift` 1) a destination supports exactly three shifts, and one shift pays €0–€120.

### R4 — The sequence never repeats (FR-16)

Within a journey each question is asked at most once: the next shift at a destination starts where the previous one stopped, also after travelling away and coming back. A new journey has no `questionsUsed` field, so none are used. When the sequence is used up, `checkShift` gives `NO_QUESTIONS_LEFT`, which 5.3 shows as "no more work in this city".

### R5 — Decision P in the end rules (FR-13 [EXT], strict reading)

In `evaluateEnd`, with `shiftAvailable = checkShift(state, content).ok`:

- **Rule 2 (stranded):** call home offered and not fitting **and no shift available** → `failed`/`stranded`.
- **Rule 3 (out of days):** no call home, no travel, no city day **and no shift available** → `failed`/`outOfDays`.
- A city day that would first unlock a shift does not count: a player who arrives without money for travel or a city day here, and without a city day spent here, is stranded as in the core.
- The journey still always ends: every shift uses a day and five questions.

`end.ts` imports `checkShift` from the new `work.ts`, so `work.ts` must not import `end.ts` (#38).

## Design

### Content

`content/config.json` gains the work values. `Config.work` is optional in the type and the schema, so content without any sequence (the test fixtures) needs none; the schema requires it as soon as one sequence exists:

```json
"work": { "questionsPerShift": 5, "payPerCorrect": 24, "daysPerShift": 1 }
```

`content/questions.json` (new) holds the sequences: `{ "sequences": [{ "destId": "paris", "questions": [ … 15 … ] }] }`. A question as the rules see it:

```ts
interface Question {
  id: string;              // `{destId}-q{01..15}`, lowercase
  prompt: string;
  options: [string, string, string, string];
  correct: 0 | 1 | 2 | 3;
  sightId?: string;        // set on the 2 sight questions (FR-16)
}
```

5.2 adds the fields its fact check needs (source, explanation) to the same objects. The content schema (`src/content/schema.ts`) checks, with one error listing every problem (as today):

- a sequence only for a known destination, at most one per destination, never for home;
- exactly 15 questions, unique ids, 4 non-empty distinct options, `correct` in 0–3;
- exactly 2 questions with a `sightId`, each naming a different sight of that destination (whether the answer appears in the sight's fact is part of 5.2's fact check, not the schema);
- an empty `sequences` array is valid (no work anywhere, today's state).

The loader returns `Content.questions: QuestionSequence[]`. The game always loads `content/questions.json`, which ships with `{ "sequences": [] }`. In `parseContent` the `questions` input is optional and missing means no sequences, so the existing fixtures need no change.

### State

`GameState` gains an optional `questionsUsed?: Record<PlaceId, number>`. Missing means none used. `startJourney` does not set it, so the core state and every existing state assertion stay as they are; the first shift adds it.

**Autosave (6.1, Christian):** the save loader must accept a state without `questionsUsed` (a save from before Work, or a journey that never worked) and must not drop the field when it is there.

### Action, reasons, queries

- `Action` gains `{ type: "workShift"; answers: number[] }` and the creator `workShift({ answers })`.
- `ReasonCode` gains `NO_WORK_HERE`, `NO_CITY_DAY_HERE`, `NO_QUESTIONS_LEFT` and `INVALID_ANSWERS`. Copy for each is 5.3's.
- `shiftStatus(state, content): ShiftStatus` — what the Map and city-day card show:

```ts
interface ShiftStatus {
  available: boolean;          // exactly checkShift(...).ok
  reason: ReasonCode | null;
  questionsLeft: number;       // 0 where there is no work
  questionsPerShift: number;
  payPerCorrect: number;
  maxPay: number;              // questionsPerShift × payPerCorrect
  daysUsedAfter: number;       // daysUsed + daysPerShift, also when unavailable
  homeUnreachable: boolean;    // false when unavailable
}
```

- `shiftQuestions(state, content): Question[]` — the questions of the next shift, in order; `[]` when the shift is unavailable.
- `answerFeedback(state, content, index, choice): { correct: boolean; correctOption: number }` — for the quiz screen, which must show the correct answer after each question (FR-15) without checking it itself (AD-3). It reads the same question `apply` will use.
- `shiftResult(state, answers, content)` — the preview before the player confirms: `{ ok, reason, correct, pay, moneyAfter, daysUsedAfter, outcome, failReason }`, exactly what `apply(workShift)` decides, as `travelPreview` does for travel (#71).

## Acceptance Criteria

1. **Given** content with no question sequences **when** any journey is played **then** every existing test passes without assertion changes, `shiftStatus` is unavailable with `NO_WORK_HERE` at every destination, and the end rules behave exactly as today.
2. **Given** a destination with a sequence and a city day spent there **when** the player works a shift with 4 of 5 correct **then** money rises by €96, days used by 1, `questionsUsed` by 5, and nothing else changes (UJ-3's first shift).
3. **Given** the same destination **when** three shifts have been worked **then** a fourth is unavailable with `NO_QUESTIONS_LEFT`, and the 15 questions were asked once each in sequence order, also with travel away and back between shifts.
4. **Given** each condition in R2's table **then** `checkShift`, `shiftStatus` and `apply(workShift)` give the same reason, in the table's order.
5. **Given** invalid `answers` (wrong length, out of range, not whole, not an array) **then** `apply` rejects with `INVALID_ANSWERS` and never throws (AD-4).
6. **Decision P:**
   - stranded with no shift available: unchanged from the core;
   - call home offered but not fitting, with a shift available: the journey goes on;
   - broke on arrival with no city day here (a sequence exists): stranded (strict reading);
   - the last questions used up, with no money for travel or a city day: stranded or out of days as R5 says;
   - out of days not reached while a shift is still available.
7. **Previews agree:** for every case in 2–6, `shiftStatus`, `shiftQuestions`, `answerFeedback` and `shiftResult` agree with `apply` (AD-3).
8. **Content:** the schema rejects each rule in Design → Content with a `ContentError` naming the file and path, and accepts `{ "sequences": [] }`.
9. **UJ-3 (PRD §2.4)** as a rules test with a fixture sequence for Tokyo: €240 after the Senso-ji city day, shifts with 4 and 5 correct → €456, plane to Sydney → €156, city day in Sydney affordable.
10. **Traceability:** the tests are named by FR (`describe("FR-15 …")`, `"FR-16 …"`, `"FR-13 Decision P …"`). The FR-13 Decision P rows go into the checked table of `fr-test-map.md` (FR-13 in `EXPECTED_ROWS` rises from 16 to 21). FR-15 and FR-16 are [EXT] and not SM-1 FRs, which the guard allows only, so they are listed in a separate "Extension FRs" section of the map, outside the guard.

## Tests

- `tests/rules/work.test.ts`: R1–R4 and AC 2–5, 7, 9, with a fixture content (`tests/fixtures/`) that gives two destinations a sequence (NFR-7: small, reviewable fixtures; the real content stays empty until 5.2).
- `tests/rules/end.test.ts`: the Decision P cases (AC 6) added next to the existing stranded and out-of-days tests.
- `tests/content/`: the schema cases (AC 8).
- The balance test (`tests/balance/`) runs unchanged on the real content (no sequences). The balance test with Work is part of the batch 1 stop, once 5.2 has content.
- `npm test`, `npm run lint`, `npm run build` and the e2e suite stay green on CI.

## Dependencies and order

1. This spec approved by Christian (stop 1 or the morning after).
2. 5.1 code on its own branch (Tue–Wed), PR by Wednesday 9.
3. 5.2 content uses the `Question` shape; 5.3 uses the queries and the four reason codes.
4. 6.1 autosave: the missing-`questionsUsed` rule above.

## AI Involvement

Spec drafted by Claude Code (Opus 5.5) for Thomas from the PRD (FR-13, FR-15, FR-16, §9.9), the decision note for Epic 5 and the final-week plan (#140). Thomas owns the story (#140); Christian reviews it.
