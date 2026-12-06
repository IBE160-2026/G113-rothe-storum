// Working a shift (FR-15, FR-16, Story 5.1). `checkShift` is the one check
// that `apply`, the shift queries and the end rules (Decision P) use, so they
// can never disagree (AD-3). Pure: never mutates its inputs and never throws
// for a player action, even when `answers` is not an array of numbers (AD-4).
// end.ts imports this module, so it must not import end.ts (#38).
import { destinationAt } from "./cityDay";
import { daysRemaining } from "./days";
import type {
  Content,
  GameState,
  Question,
  QuestionSequence,
  ReasonCode,
  Result,
  WorkValues,
} from "./types";

export type ShiftCheck =
  | { ok: true; work: WorkValues; questions: Question[] }
  | { ok: false; reason: ReasonCode };

/** This destination's question sequence, or `undefined` (Decision O). */
export function sequenceAt(
  state: GameState,
  content: Content,
): QuestionSequence | undefined {
  return content.questions.find((q) => q.destId === state.position);
}

/** Questions already asked here in this journey (0 when none, FR-16). */
export function questionsUsedAt(state: GameState): number {
  return state.questionsUsed?.[state.position] ?? 0;
}

/**
 * Checks a shift against a running journey. The first failure in the fixed
 * order JOURNEY_ENDED, AT_HOME, NO_WORK_HERE, NO_CITY_DAY_HERE,
 * NO_QUESTIONS_LEFT, NOT_ENOUGH_DAYS is the reason (spec-5-1 R2). Money never
 * blocks a shift. NO_JOURNEY is `apply`'s job, since the queries always have a
 * state. On success it returns the next shift's questions in order.
 */
export function checkShift(state: GameState, content: Content): ShiftCheck {
  if (state.outcome !== null) return { ok: false, reason: "JOURNEY_ENDED" };
  if (destinationAt(state, content) === undefined) {
    return { ok: false, reason: "AT_HOME" };
  }
  const sequence = sequenceAt(state, content);
  const work = content.config.work;
  // The schema requires `work` as soon as a sequence exists; without it there
  // is no work anywhere.
  if (sequence === undefined || work === undefined) {
    return { ok: false, reason: "NO_WORK_HERE" };
  }
  if ((state.cityDays[state.position] ?? 0) < 1) {
    return { ok: false, reason: "NO_CITY_DAY_HERE" };
  }
  const used = questionsUsedAt(state);
  const questions = sequence.questions.slice(
    used,
    used + work.questionsPerShift,
  );
  if (questions.length < work.questionsPerShift) {
    return { ok: false, reason: "NO_QUESTIONS_LEFT" };
  }
  if (daysRemaining(state, content) < work.daysPerShift) {
    return { ok: false, reason: "NOT_ENOUGH_DAYS" };
  }
  return { ok: true, work, questions };
}

/**
 * Valid answers: an array with one whole option index 0–3 per question of the
 * shift, in order. Anything else is `undefined`.
 */
function validAnswers(answers: unknown, count: number): number[] | undefined {
  if (!Array.isArray(answers) || answers.length !== count) return undefined;
  const values: unknown[] = answers;
  if (
    !values.every(
      (a): a is number =>
        typeof a === "number" && Number.isInteger(a) && a >= 0 && a <= 3,
    )
  ) {
    return undefined;
  }
  return values as number[];
}

/** Correct answers in a shift; `undefined` when the answers are invalid. */
export function correctAnswers(
  questions: readonly Question[],
  answers: unknown,
): number | undefined {
  const valid = validAnswers(answers, questions.length);
  if (valid === undefined) return undefined;
  return questions.filter((q, i) => q.correct === valid[i]).length;
}

/**
 * Works a shift as one result: money rises by `correct × payPerCorrect`, days
 * used by `daysPerShift`, and this destination's questions used by
 * `questionsPerShift`. Stamps, album, city days and position do not change: a
 * shift gives no stamp and costs no stay. The end rules run afterwards in
 * `apply` through `evaluateEnd` in end.ts.
 */
export function applyWorkShift(
  state: GameState,
  answers: unknown,
  content: Content,
): Result {
  const check = checkShift(state, content);
  if (!check.ok) return check;
  const correct = correctAnswers(check.questions, answers);
  if (correct === undefined) return { ok: false, reason: "INVALID_ANSWERS" };
  const { work } = check;
  return {
    ok: true,
    state: {
      ...state,
      money: state.money + correct * work.payPerCorrect,
      daysUsed: state.daysUsed + work.daysPerShift,
      questionsUsed: {
        ...state.questionsUsed,
        [state.position]: questionsUsedAt(state) + work.questionsPerShift,
      },
    },
  };
}
