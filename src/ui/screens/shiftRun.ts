// The presentational record of one shift (Story 5.3; EXPERIENCE → State
// Model → Presentational state). Taken at "Start a shift" and never saved:
// the status chips stay at `moneyBefore` and `daysUsedBefore` until the
// Shift result (EXPERIENCE → Earnings pill), and `results` keeps whether
// each answer of this shift was right, as `lastAnswer()` reported it, for
// the progress dots and "{n} of 5 correct". The rules already paid every
// answer (spec-5-1 R3); nothing here decides anything.

export interface ShiftRun {
  /** Money when the shift started (or was continued). */
  moneyBefore: number;
  /** Days used when the shift started (or was continued). */
  daysUsedBefore: number;
  /**
   * One entry per answered question of this shift, in order: right or
   * wrong, or `null` for an answer from before a resume (Design Notes: the
   * state does not keep earlier answers).
   */
  results: (boolean | null)[];
  /** The shift was already open when this screen took over (6.1 reload). */
  resumed: boolean;
}

/** The state of one progress dot. */
export type DotState =
  "correct" | "missed" | "answered" | "current" | "pending";

/** The dots of a shift with `total` questions, from the answers so far. */
export function dotStates(
  results: readonly (boolean | null)[],
  total: number,
  current: number | null,
): DotState[] {
  return Array.from({ length: total }, (_, i): DotState => {
    const result = results[i];
    if (result === true) return "correct";
    if (result === false) return "missed";
    if (result === null) return "answered";
    return i === current ? "current" : "pending";
  });
}
