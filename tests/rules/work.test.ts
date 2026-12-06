// FR-15 FR-16 work and FR-13 Decision P (Story 5.1, spec-5-1). The real
// content has no question sequence yet (Story 5.2), so these tests give the
// small fixture or the real content a generated sequence through
// parseContent, which also runs the schema. Every action runs through
// applyFrozen (see ./helpers.ts).
import { describe, expect, it } from "vitest";
import {
  loadContent,
  parseContent,
  type RawContent,
} from "../../src/content/load";
import {
  spendCityDay,
  startJourney,
  travel,
  workShift,
} from "../../src/rules/apply";
import { evaluateEnd } from "../../src/rules/end";
import {
  answerFeedback,
  cityDayStatus,
  shiftQuestions,
  shiftResult,
  shiftStatus,
} from "../../src/rules/queries";
import type { Content, GameState } from "../../src/rules/types";
import { checkShift } from "../../src/rules/work";
import {
  applyFrozen,
  deepFreeze,
  fixture,
  play,
  realRaw,
  sequenceFor,
  started,
  stateWith,
} from "./helpers";

const WORK = { questionsPerShift: 5, payPerCorrect: 24, daysPerShift: 1 };

/** The correct answers for questions `from`…`from + 4` of `sequenceFor`. */
const right = (from: number) =>
  Array.from({ length: 5 }, (_, k) => (from + k) % 4);

/** Raw content with work values and the given sequences. */
function withWork(
  raw: RawContent,
  sequences: ReturnType<typeof sequenceFor>[],
): RawContent {
  const config = raw.config as Record<string, unknown>;
  return {
    ...raw,
    config: { ...config, work: WORK },
    questions: { sequences },
  };
}

/** The small fixture with work at alpha only (beta-town has none). */
function smallWork(): Content {
  return deepFreeze(
    parseContent(
      withWork(fixture("valid-small.json"), [
        sequenceFor("alpha", ["alpha-one", "alpha-two"]),
      ]),
    ),
  );
}

/** At alpha after one city day there, with some fields overridden. */
function atAlpha(content: Content, patch: Partial<GameState> = {}): GameState {
  return stateWith(content, {
    position: "alpha",
    money: 200,
    daysUsed: 2,
    cityDays: { alpha: 1 },
    stamps: [{ id: "alpha", day: 2 }],
    ...patch,
  });
}

// Small fixture: home–alpha plane €100/1 d and bus €40/2 d, alpha–beta-town
// train €80/1 d; alpha stay €50; 10 days; call home 3 days; goal 2 stamps.
describe("FR-15 work a shift", () => {
  it("offers no work anywhere while content has no question sequence (Decision O)", () => {
    const content = loadContent();
    expect(content.questions).toEqual([]);
    for (const d of content.destinations) {
      const state = stateWith(content, {
        position: d.id,
        cityDays: { [d.id]: 1 },
      });
      expect(shiftStatus(state, content)).toMatchObject({
        available: false,
        reason: "NO_WORK_HERE",
        questionsLeft: 0,
        maxPay: 0,
      });
      expect(
        applyFrozen(state, workShift({ answers: right(0) }), content),
      ).toEqual({
        ok: false,
        reason: "NO_WORK_HERE",
      });
    }
  });

  it("pays €24 per correct answer and costs 1 day: 4 of 5 correct gives €96", () => {
    const content = smallWork();
    const state = atAlpha(content);
    const answers = right(0);
    answers[2] = (answers[2]! + 1) % 4;
    const next = started(applyFrozen(state, workShift({ answers }), content));
    expect(next).toEqual({
      ...state,
      money: 296,
      daysUsed: 3,
      questionsUsed: { alpha: 5 },
    });
  });

  it("gives no stamp, no album entry and no city day", () => {
    const content = smallWork();
    const state = atAlpha(content);
    const next = started(
      applyFrozen(state, workShift({ answers: right(0) }), content),
    );
    expect(next.stamps).toEqual(state.stamps);
    expect(next.album).toEqual(state.album);
    expect(next.cityDays).toEqual(state.cityDays);
    expect(next.position).toBe("alpha");
  });

  it("money never blocks a shift: €0 can still work", () => {
    const content = smallWork();
    const state = atAlpha(content, { money: 0 });
    const next = started(
      applyFrozen(state, workShift({ answers: right(0) }), content),
    );
    expect(next.money).toBe(120);
  });

  it.each([
    [
      "JOURNEY_ENDED",
      { outcome: "failed", failReason: "stranded" } as Partial<GameState>,
    ],
    ["AT_HOME", { position: "home" } as Partial<GameState>],
    [
      "NO_WORK_HERE",
      {
        position: "beta-town",
        cityDays: { "beta-town": 1 },
      } as Partial<GameState>,
    ],
    ["NO_CITY_DAY_HERE", { cityDays: {} } as Partial<GameState>],
    [
      "NO_QUESTIONS_LEFT",
      { questionsUsed: { alpha: 15 } } as Partial<GameState>,
    ],
    ["NOT_ENOUGH_DAYS", { daysUsed: 10 } as Partial<GameState>],
  ])(
    "is unavailable with %s, the same in checkShift, shiftStatus and apply",
    (reason, patch) => {
      const content = smallWork();
      const state = atAlpha(content, patch);
      expect(checkShift(state, content)).toEqual({ ok: false, reason });
      expect(shiftStatus(state, content)).toMatchObject({
        available: false,
        reason,
        homeUnreachable: false,
      });
      expect(shiftQuestions(state, content)).toEqual([]);
      expect(
        applyFrozen(state, workShift({ answers: right(0) }), content),
      ).toEqual({
        ok: false,
        reason,
      });
    },
  );

  it("checks in the fixed order: no city day comes before no questions left and no days", () => {
    const content = smallWork();
    const state = atAlpha(content, {
      cityDays: {},
      questionsUsed: { alpha: 15 },
      daysUsed: 10,
    });
    expect(checkShift(state, content)).toEqual({
      ok: false,
      reason: "NO_CITY_DAY_HERE",
    });
    const noDays = atAlpha(content, {
      questionsUsed: { alpha: 15 },
      daysUsed: 10,
    });
    expect(checkShift(noDays, content)).toEqual({
      ok: false,
      reason: "NO_QUESTIONS_LEFT",
    });
  });

  it.each([
    ["too few answers", [0, 1, 2, 3]],
    ["too many answers", [0, 1, 2, 3, 0, 1]],
    ["an option out of range", [0, 1, 2, 3, 4]],
    ["a negative option", [0, 1, 2, 3, -1]],
    ["an option that is not whole", [0, 1, 2, 3, 0.5]],
    ["a string", [0, 1, 2, 3, "0"]],
    ["not an array", "01230"],
    ["null", null],
  ])(
    "rejects %s with INVALID_ANSWERS and never throws (AD-4)",
    (_, answers) => {
      const content = smallWork();
      const state = atAlpha(content);
      expect(
        applyFrozen(
          state,
          { type: "workShift", answers: answers as number[] },
          content,
        ),
      ).toEqual({ ok: false, reason: "INVALID_ANSWERS" });
    },
  );

  it("checks availability before the answers", () => {
    const content = smallWork();
    const state = atAlpha(content, { cityDays: {} });
    expect(
      applyFrozen(state, { type: "workShift", answers: [] }, content),
    ).toEqual({ ok: false, reason: "NO_CITY_DAY_HERE" });
  });

  it("the queries agree with apply (AD-3)", () => {
    const content = smallWork();
    const state = atAlpha(content, { daysUsed: 6 });
    expect(shiftStatus(state, content)).toEqual({
      available: true,
      reason: null,
      questionsLeft: 15,
      questionsPerShift: 5,
      payPerCorrect: 24,
      maxPay: 120,
      daysUsedAfter: 7,
      homeUnreachable: false,
    });
    const questions = shiftQuestions(state, content);
    expect(questions.map((q) => q.id)).toEqual([
      "alpha-q01",
      "alpha-q02",
      "alpha-q03",
      "alpha-q04",
      "alpha-q05",
    ]);
    expect(answerFeedback(state, content, 2, 2)).toEqual({
      correct: true,
      correctOption: 2,
    });
    expect(answerFeedback(state, content, 2, 0)).toEqual({
      correct: false,
      correctOption: 2,
    });
    expect(answerFeedback(state, content, 5, 0)).toBeUndefined();
    const answers = [0, 1, 0, 0, 0];
    const applied = started(
      applyFrozen(state, workShift({ answers }), content),
    );
    expect(shiftResult(state, answers, content)).toEqual({
      ok: true,
      reason: null,
      correct: 3,
      pay: 72,
      moneyAfter: applied.money,
      daysUsedAfter: applied.daysUsed,
      outcome: null,
      failReason: null,
    });
    expect(shiftResult(state, [0], content)).toMatchObject({
      ok: false,
      reason: "INVALID_ANSWERS",
      correct: 0,
      pay: 0,
      moneyAfter: state.money,
      daysUsedAfter: state.daysUsed,
    });
  });

  it("warns when home is out of reach after the shift, and never blocks", () => {
    const content = smallWork();
    // 2 days left: after the shift 1 day, and the fastest way home is 1 day.
    expect(
      shiftStatus(atAlpha(content, { daysUsed: 8 }), content).homeUnreachable,
    ).toBe(false);
    // 1 day left: after the shift 0 days, so home is out of reach.
    const last = atAlpha(content, { daysUsed: 9 });
    expect(shiftStatus(last, content)).toMatchObject({
      available: true,
      homeUnreachable: true,
    });
  });
});

describe("FR-16 question sequence", () => {
  it("asks the 15 questions once each, in order, across three shifts, also after travelling away and back", () => {
    const content = smallWork();
    let state = atAlpha(content, { daysUsed: 0, money: 500 });
    const asked: string[] = [];
    for (let shift = 0; shift < 3; shift++) {
      asked.push(...shiftQuestions(state, content).map((q) => q.id));
      state = play(state, [workShift({ answers: right(shift * 5) })], content);
      if (shift === 0) {
        state = play(
          state,
          [
            travel({ to: "beta-town", mode: "train" }),
            travel({ to: "alpha", mode: "train" }),
          ],
          content,
        );
      }
    }
    expect(asked).toEqual(
      Array.from(
        { length: 15 },
        (_, i) => `alpha-q${String(i + 1).padStart(2, "0")}`,
      ),
    );
    expect(state.questionsUsed).toEqual({ alpha: 15 });
    expect(state.money).toBe(500 - 160 + 3 * 120);
    expect(shiftStatus(state, content)).toMatchObject({
      available: false,
      reason: "NO_QUESTIONS_LEFT",
      questionsLeft: 0,
    });
  });

  it("a new journey starts with no questions used", () => {
    const content = smallWork();
    const worked = play(
      atAlpha(content),
      [workShift({ answers: right(0) })],
      content,
    );
    const fresh = started(
      applyFrozen(worked, startJourney({ name: "Ada" }), content),
    );
    expect(fresh.questionsUsed).toBeUndefined();
    expect(
      shiftStatus(
        { ...fresh, position: "alpha", cityDays: { alpha: 1 } },
        content,
      ).questionsLeft,
    ).toBe(15);
  });

  it("a state without questionsUsed (a save from before Work) reads as none used", () => {
    const content = smallWork();
    const state = atAlpha(content);
    expect(state.questionsUsed).toBeUndefined();
    expect(shiftQuestions(state, content)[0]?.id).toBe("alpha-q01");
  });
});

describe("FR-13 Decision P a shift prevents stranded (strict reading)", () => {
  it("a city day that leaves call home offered but not fitting continues while a shift is available", () => {
    // Without work this is the core's stranded case (end.test.ts).
    const content = smallWork();
    const state = stateWith(content, {
      position: "alpha",
      money: 89,
      daysUsed: 7,
    });
    const next = started(
      applyFrozen(state, spendCityDay({ sightIds: [] }), content),
    );
    expect(next).toMatchObject({ money: 39, daysUsed: 8, outcome: null });
    expect(shiftStatus(next, content).available).toBe(true);
    // A shift with all correct buys the bus home (€40, 2 days).
    const worked = play(next, [workShift({ answers: right(0) })], content);
    expect(worked).toMatchObject({ money: 159, daysUsed: 9, outcome: null });
  });

  it("broke on arrival without a city day here is stranded, even where work exists", () => {
    const content = smallWork();
    const state = stateWith(content, {
      position: "alpha",
      money: 30,
      daysUsed: 8,
    });
    expect(evaluateEnd(state, content)).toMatchObject({
      outcome: "failed",
      failReason: "stranded",
    });
  });

  it("the last questions used up, broke and call home not fitting, is stranded", () => {
    const content = smallWork();
    const state = atAlpha(content, {
      money: 30,
      daysUsed: 8,
      questionsUsed: { alpha: 15 },
    });
    expect(evaluateEnd(state, content)).toMatchObject({
      outcome: "failed",
      failReason: "stranded",
    });
  });

  it("is not out of days while a shift is available", () => {
    // Call home costs €50 here, so it is offered and fits but cannot be paid:
    // with no travel and no city day affordable, the core ends outOfDays.
    const base = smallWork();
    const content = deepFreeze({
      ...base,
      config: {
        ...base.config,
        callHome: { ...base.config.callHome, price: 50 },
      },
    });
    const working = atAlpha(content, { money: 30, daysUsed: 5 });
    expect(evaluateEnd(working, content).outcome).toBeNull();
    const noWork = atAlpha(content, {
      money: 30,
      daysUsed: 5,
      questionsUsed: { alpha: 15 },
    });
    expect(evaluateEnd(noWork, content)).toMatchObject({
      outcome: "failed",
      failReason: "outOfDays",
    });
  });

  it("the journey still ends: the shift that uses the last questions ends it stranded", () => {
    // Every answer wrong, so the money stays at €0; call home never fits once
    // 2 days are left. The first two shifts go on because a shift is still
    // available; the third uses the last questions and ends the journey.
    const content = smallWork();
    const wrong = (from: number) => right(from).map((a) => (a + 1) % 4);
    let state = atAlpha(content, { money: 0, daysUsed: 5 });
    state = play(
      state,
      [workShift({ answers: wrong(0) }), workShift({ answers: wrong(5) })],
      content,
    );
    expect(state).toMatchObject({ money: 0, daysUsed: 7, outcome: null });
    const last = started(
      applyFrozen(state, workShift({ answers: wrong(10) }), content),
    );
    expect(last).toMatchObject({
      daysUsed: 8,
      questionsUsed: { alpha: 15 },
      outcome: "failed",
      failReason: "stranded",
    });
  });
});

describe("FR-15 FR-16 UJ-3 Amira works two shifts in Tokyo (real content)", () => {
  it("€240 after the Senso-ji city day, 4 and 5 correct → €456, the plane to Sydney → €156, a Sydney city day affordable", () => {
    const content = deepFreeze(
      parseContent(
        withWork(realRaw(), [
          sequenceFor("tokyo", ["tokyo-senso-ji", "tokyo-skytree"]),
        ]),
      ),
    );
    const state = stateWith(content, {
      position: "tokyo",
      money: 240,
      daysUsed: 15,
      cityDays: { tokyo: 1 },
      album: [{ id: "tokyo-senso-ji", day: 15 }],
    });
    const first = right(0);
    first[0] = (first[0]! + 1) % 4;
    const after = play(
      state,
      [workShift({ answers: first }), workShift({ answers: right(5) })],
      content,
    );
    expect(after).toMatchObject({ money: 456, daysUsed: 17 });
    const sydney = play(
      after,
      [travel({ to: "sydney", mode: "plane" })],
      content,
    );
    expect(sydney).toMatchObject({ position: "sydney", money: 156 });
    expect(cityDayStatus(sydney, content)).toMatchObject({
      available: true,
      stayPrice: 85,
    });
  });
});
