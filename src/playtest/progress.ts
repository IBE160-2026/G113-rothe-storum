// Story 4.6 part 2 (spec-4-6-digital-playtest): where a record stands, so a
// page load opens the right screen. Pure, so it is tested on its own.
// Only a page load during play counts as a reload (decision D1 of part 1):
// a reload on the consent, the seen-before question, the questions after
// the game or the hand-back screen returns to that screen without counting.
// The hand-back screen («Takk!» / «Gi telefonen tilbake») stays until the
// facilitator taps through to Export (`handedBackAt`), so a reload never
// shows the facilitator's Export to the player.
import type { PlaytestAnswers, PlaytestRecord } from "./record";

/**
 * Q3 is asked in two steps (Thomas, decision 3): "3a" is the open question
 * in the player's own words, "3b" the tick list that only categorises it.
 */
export type Question = 1 | 2 | "3a" | "3b" | 4;

/**
 * The next unanswered question, or null when all four are answered. A
 * reload between Q3a and Q3b (q3Open set, q3 not) resumes at Q3b.
 */
export function nextQuestion(
  answers: PlaytestAnswers | undefined,
): Question | null {
  const a = answers ?? {};
  if (a.q1 === undefined && !a.q1DontKnow) return 1;
  if (a.sm2b === undefined) return 2;
  if (a.q3 === undefined && a.q3Open === undefined) return "3a";
  if (a.q3 === undefined) return "3b";
  if (a.q4 === undefined || a.doneAt === undefined) return 4;
  return null;
}

export type ResumePhase =
  | "consent"
  | "seenBefore"
  | "interrupted"
  | "questions"
  | "handBack"
  | "export";

/** The screen a stored record opens on; `countReload` only during play. */
export function resumePhase(record: PlaytestRecord): {
  phase: ResumePhase;
  countReload: boolean;
} {
  if (record.exportedAt || record.handedBackAt) {
    return { phase: "export", countReload: false };
  }
  if (record.excluded || record.answers?.doneAt) {
    return { phase: "handBack", countReload: false };
  }
  if (record.endedAt) return { phase: "questions", countReload: false };
  if (!record.consentAt) return { phase: "consent", countReload: false };
  if (record.seenBefore === undefined) {
    return { phase: "seenBefore", countReload: false };
  }
  return { phase: "interrupted", countReload: true };
}
