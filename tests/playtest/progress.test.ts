// Story 4.6 part 2 (spec-4-6-digital-playtest → I/O matrix): where a stored
// record opens on a page load. Only a load during play counts as a reload.
import { describe, expect, it } from "vitest";
import { nextQuestion, resumePhase } from "../../src/playtest/progress";
import type { PlaytestRecord } from "../../src/playtest/record";

const BASE: PlaytestRecord = {
  version: 1,
  sessionId: "0123456789abcdef0123456789abcdef",
  player: "P1",
  device: "own",
  phone: "iPhone",
  browser: "Safari",
  commit: "abc1234",
  startedAt: "2026-12-03T10:00:00.000Z",
  reloads: 0,
  events: [],
};
const T = "2026-12-03T10:05:00.000Z";

describe("Story 4.6 part 2 resume logic", () => {
  it("reload before the game: back on consent or seen-before, not counted", () => {
    expect(resumePhase(BASE)).toEqual({ phase: "consent", countReload: false });
    expect(resumePhase({ ...BASE, consentAt: T })).toEqual({
      phase: "seenBefore",
      countReload: false,
    });
  });

  it("a load during play is a counted reload (Interrupted)", () => {
    expect(resumePhase({ ...BASE, consentAt: T, seenBefore: false })).toEqual({
      phase: "interrupted",
      countReload: true,
    });
  });

  it("an ended record with unfinished answers resumes the questions", () => {
    const ended = { ...BASE, consentAt: T, seenBefore: false, endedAt: T };
    expect(resumePhase(ended)).toEqual({
      phase: "questions",
      countReload: false,
    });
    // Stopped early: no result, still the questions.
    expect(resumePhase({ ...ended, stoppedEarly: "askedToStop" }).phase).toBe(
      "questions",
    );
  });

  it("excluded or finished answers: the hand-back until the facilitator leaves it", () => {
    const done = {
      ...BASE,
      consentAt: T,
      seenBefore: false,
      endedAt: T,
      answers: {
        q1: "x",
        sm2b: "no" as const,
        q3Open: "nei",
        q3: ["nothing" as const],
        q4: 2,
        doneAt: T,
      },
    };
    const excluded = [
      { ...BASE, excluded: "noConsent" as const },
      {
        ...BASE,
        consentAt: T,
        seenBefore: true,
        excluded: "seenBefore" as const,
      },
      done,
    ];
    for (const record of excluded) {
      expect(resumePhase(record)).toEqual({
        phase: "handBack",
        countReload: false,
      });
      expect(resumePhase({ ...record, handedBackAt: T })).toEqual({
        phase: "export",
        countReload: false,
      });
    }
    expect(resumePhase({ ...BASE, exportedAt: T }).phase).toBe("export");
  });

  it("the next question follows the plan's order", () => {
    expect(nextQuestion(undefined)).toBe(1);
    expect(nextQuestion({ q1DontKnow: true })).toBe(2);
    expect(nextQuestion({ q1: "x", sm2b: "yes", sm2bLegs: [] })).toBe("3a");
    // A reload between Q3a and Q3b resumes at Q3b (the ticks).
    expect(nextQuestion({ q1: "x", sm2b: "no", q3Open: "nei" })).toBe("3b");
    expect(
      nextQuestion({ q1: "x", sm2b: "no", q3Open: "kartet", q3: ["map"] }),
    ).toBe(4);
    // Ticks without an open answer (the phone record's schema rejects this,
    // so only the bare function sees it) still move on to Q4.
    expect(nextQuestion({ q1: "x", sm2b: "no", q3: ["map"] })).toBe(4);
    expect(
      nextQuestion({ q1: "x", sm2b: "no", q3: ["map"], q4: 5, doneAt: T }),
    ).toBeNull();
  });
});
