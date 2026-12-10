// Whether a Work shift is open (Story 5.1). A leaf module: it imports only
// types, so travel.ts, cityDay.ts and callHome.ts can block their actions
// while a shift is open without an import cycle through work.ts (#38).
import type { GameState } from "./types";
import type { Content } from "./types";

/** Questions already asked here in this journey (0 when none, FR-16). */
export function questionsUsedAt(state: GameState): number {
  return state.questionsUsed?.[state.position] ?? 0;
}

/**
 * A shift has started here and not all its questions are answered. Needs no
 * state field of its own: the 15 questions divide into whole shifts (schema),
 * so a count that is not a whole number of shifts is an open shift, also in a
 * save made in the middle of the quiz.
 */
export function shiftOpen(state: GameState, content: Content): boolean {
  return questionsUsedAt(state) % content.config.work.questionsPerShift !== 0;
}
