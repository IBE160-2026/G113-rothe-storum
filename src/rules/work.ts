// Working a shift (FR-15, FR-16, Story 5.1). A shift is answered one question
// at a time: each answer is stored at once, so leaving the quiz or reloading
// never asks the same question again (FR-16), and the answer is shown only
// after it is stored. `checkShift` is the one check that `apply`, the shift
// queries and the end rules (Decision P) use, so they can never disagree
// (AD-3). Pure: never mutates its inputs and never throws for a player
// action, even when `choice` is not a number (AD-4). end.ts imports this
// module, so it must not import end.ts, apply.ts or queries.ts (#38).
import { destinationAt } from "./cityDay";
import { daysRemaining } from "./days";
import { questionsUsedAt, shiftOpen } from "./shiftOpen";
import type {
  Content,
  GameState,
  Question,
  QuestionSequence,
  ReasonCode,
  Result,
} from "./types";

export { questionsUsedAt, shiftOpen } from "./shiftOpen";

export type ShiftCheck =
  | {
      ok: true;
      /** The question the next answer is for. */
      question: Question;
      /** Its index in the sequence. */
      index: number;
      /** This answer starts a shift, so it counts the shift's days. */
      opensShift: boolean;
    }
  | { ok: false; reason: ReasonCode };

/** This destination's question sequence, or `undefined` (Decision O). */
export function sequenceAt(
  state: GameState,
  content: Content,
): QuestionSequence | undefined {
  return content.questions.find((q) => q.destId === state.position);
}

/**
 * Whether the next question can be answered here and now. In an open shift
 * only an ended journey stops it: the shift's day is already counted. Before
 * a shift, the first failure in the fixed order JOURNEY_ENDED, AT_HOME,
 * NO_WORK_HERE, NO_CITY_DAY_HERE, NO_QUESTIONS_LEFT, NOT_ENOUGH_DAYS is the
 * reason (spec-5-1 R2). Money never blocks a shift. NO_JOURNEY is `apply`'s
 * job, since the queries always have a state.
 */
export function checkShift(state: GameState, content: Content): ShiftCheck {
  if (state.outcome !== null) return { ok: false, reason: "JOURNEY_ENDED" };
  if (destinationAt(state, content) === undefined) {
    return { ok: false, reason: "AT_HOME" };
  }
  const sequence = sequenceAt(state, content);
  if (sequence === undefined) return { ok: false, reason: "NO_WORK_HERE" };
  const used = questionsUsedAt(state);
  if (shiftOpen(state, content)) {
    const question = sequence.questions[used];
    // The schema makes every sequence a whole number of shifts, so an open
    // shift always has its next question.
    if (question === undefined) {
      return { ok: false, reason: "NO_QUESTIONS_LEFT" };
    }
    return { ok: true, question, index: used, opensShift: false };
  }
  const work = content.config.work;
  if ((state.cityDays[state.position] ?? 0) < 1) {
    return { ok: false, reason: "NO_CITY_DAY_HERE" };
  }
  const question = sequence.questions[used];
  if (
    question === undefined ||
    sequence.questions.length - used < work.questionsPerShift
  ) {
    return { ok: false, reason: "NO_QUESTIONS_LEFT" };
  }
  if (daysRemaining(state, content) < work.daysPerShift) {
    return { ok: false, reason: "NOT_ENOUGH_DAYS" };
  }
  return { ok: true, question, index: used, opensShift: true };
}

/** A valid choice: a whole option index 0–3. */
function validChoice(choice: unknown): choice is number {
  return (
    typeof choice === "number" &&
    Number.isInteger(choice) &&
    choice >= 0 &&
    choice <= 3
  );
}

/**
 * Answers the next question as one result. The first answer of a shift adds
 * `daysPerShift` to days used; every answer adds 1 to this destination's
 * questions used and `payPerCorrect` to money when it is correct, and is
 * stored as `lastAnswer`. Stamps, album, city days and position do not
 * change: a shift gives no stamp and costs no stay. The end rules run
 * afterwards in `apply`, and wait while the shift is open (end.ts).
 */
export function applyAnswerQuestion(
  state: GameState,
  choice: unknown,
  content: Content,
): Result {
  const check = checkShift(state, content);
  if (!check.ok) return check;
  if (!validChoice(choice)) return { ok: false, reason: "INVALID_ANSWERS" };
  const { payPerCorrect, daysPerShift } = content.config.work;
  const correct = check.question.correct === choice;
  return {
    ok: true,
    state: {
      ...state,
      money: state.money + (correct ? payPerCorrect : 0),
      daysUsed: state.daysUsed + (check.opensShift ? daysPerShift : 0),
      questionsUsed: {
        ...state.questionsUsed,
        [state.position]: check.index + 1,
      },
      lastAnswer: { at: state.position, question: check.index, choice },
    },
  };
}
