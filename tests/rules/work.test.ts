// FR-15 FR-16 work and FR-13 Decision P (Story 5.1, spec-5-1). A shift is
// answered one question at a time (Christian's review of #143, point 1). The
// real content has no question sequence yet (Story 5.2), so these tests give
// the small fixture or the real content a TEST sequence through parseContent,
// which also runs the schema. Every action runs through applyFrozen (see
// ./helpers.ts).
import { describe, expect, it } from "vitest";
import { loadContent, parseContent } from "../../src/content/load";
import {
  answerQuestion,
  callHome,
  spendCityDay,
  startJourney,
  travel,
} from "../../src/rules/apply";
import { evaluateEnd } from "../../src/rules/end";
import {
  callHomeStatus,
  cityDayStatus,
  lastAnswer,
  nextQuestion,
  routesFrom,
  shiftStatus,
  stuckPrompt,
} from "../../src/rules/queries";
import type { Action, Content, GameState } from "../../src/rules/types";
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
  withSequences,
} from "./helpers";

/** The correct choice of question `i` in `sequenceFor`. */
const right = (i: number) => i % 4;
/** A wrong choice for question `i`. */
const wrong = (i: number) => (i + 1) % 4;

/** Five answers from question `from`, as actions; `ok` picks right or wrong. */
function shift(
  from: number,
  ok: (k: number) => boolean = () => true,
): Action[] {
  return Array.from({ length: 5 }, (_, k) =>
    answerQuestion({ choice: ok(k) ? right(from + k) : wrong(from + k) }),
  );
}

/** The small fixture with work at alpha only (beta-town has none). */
function smallWork(): Content {
  return deepFreeze(
    parseContent(
      withSequences(fixture("valid-small.json"), [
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
  it("offers work only in the cities with a reviewed question file (Decision O, Story 5.2)", () => {
    const content = loadContent();
    const withWork = new Set(content.questions.map((s) => s.destId));
    // Batch 1 and batch 2 (Story 5.2): all eight cities have a reviewed file.
    expect([...withWork].sort()).toEqual([
      "copenhagen",
      "istanbul",
      "london",
      "new-york",
      "paris",
      "rome",
      "sydney",
      "tokyo",
    ]);
    for (const d of content.destinations) {
      if (withWork.has(d.id)) {
        const state = stateWith(content, {
          position: d.id,
          cityDays: { [d.id]: 1 },
        });
        expect(shiftStatus(state, content), d.id).toMatchObject({
          available: true,
          questionsLeft: 15,
        });
        continue;
      }
      const state = stateWith(content, {
        position: d.id,
        cityDays: { [d.id]: 1 },
      });
      expect(shiftStatus(state, content)).toMatchObject({
        available: false,
        reason: "NO_WORK_HERE",
        open: false,
        questionsLeft: 0,
        maxPay: 0,
        daysUsedAfter: null,
      });
      expect(nextQuestion(state, content)).toBeNull();
      expect(
        applyFrozen(state, answerQuestion({ choice: 0 }), content),
      ).toEqual({ ok: false, reason: "NO_WORK_HERE" });
    }
  });

  it("pays €24 per correct answer and costs 1 day: 4 of 5 correct gives €96", () => {
    const content = smallWork();
    const state = atAlpha(content);
    const next = play(
      state,
      shift(0, (k) => k !== 2),
      content,
    );
    expect(next).toEqual({
      ...state,
      money: 296,
      daysUsed: 3,
      questionsUsed: { alpha: 5 },
      lastAnswer: { at: "alpha", question: 4, choice: right(4) },
    });
  });

  it("counts the shift's day once, at the first answer", () => {
    const content = smallWork();
    const first = play(atAlpha(content), shift(0).slice(0, 1), content);
    expect(first).toMatchObject({ daysUsed: 3, money: 224 });
    const second = play(first, shift(0).slice(1, 2), content);
    expect(second).toMatchObject({ daysUsed: 3, money: 248 });
  });

  it("gives no stamp, no album entry and no city day", () => {
    const content = smallWork();
    const state = atAlpha(content);
    const next = play(state, shift(0), content);
    expect(next.stamps).toEqual(state.stamps);
    expect(next.album).toEqual(state.album);
    expect(next.cityDays).toEqual(state.cityDays);
    expect(next.position).toBe("alpha");
  });

  it("money never blocks a shift: €0 can still work", () => {
    const content = smallWork();
    const next = play(atAlpha(content, { money: 0 }), shift(0), content);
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
        open: false,
        daysUsedAfter: null,
        homeUnreachable: false,
      });
      expect(nextQuestion(state, content)).toBeNull();
      expect(
        applyFrozen(state, answerQuestion({ choice: 0 }), content),
      ).toEqual({ ok: false, reason });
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
    ["an option out of range", 4],
    ["a negative option", -1],
    ["an option that is not whole", 0.5],
    ["a string", "0"],
    ["null", null],
    ["missing", undefined],
  ])("rejects %s with INVALID_ANSWERS and never throws (AD-4)", (_, choice) => {
    const content = smallWork();
    const state = atAlpha(content);
    expect(
      applyFrozen(
        state,
        { type: "answerQuestion", choice: choice as number },
        content,
      ),
    ).toEqual({ ok: false, reason: "INVALID_ANSWERS" });
  });

  it("checks availability before the choice", () => {
    const content = smallWork();
    const state = atAlpha(content, { cityDays: {} });
    expect(
      applyFrozen(
        state,
        { type: "answerQuestion", choice: 9 as number },
        content,
      ),
    ).toEqual({ ok: false, reason: "NO_CITY_DAY_HERE" });
  });

  it("shows the question without its answer, and the answer only once it is stored (AD-3)", () => {
    const content = smallWork();
    const state = atAlpha(content, { daysUsed: 6 });
    expect(shiftStatus(state, content)).toEqual({
      available: true,
      reason: null,
      open: false,
      answeredInShift: 0,
      questionsLeft: 15,
      questionsPerShift: 5,
      payPerCorrect: 24,
      maxPay: 120,
      daysUsedAfter: 7,
      homeUnreachable: false,
    });
    const question = nextQuestion(state, content);
    expect(question).toEqual({
      id: "alpha-q01",
      prompt: "Test question 1 about alpha?",
      options: ["A", "B", "C", "D"],
      topic: "food",
      sightId: null,
      picture: {
        image: "assets/quiz/alpha-food.svg",
        imageAlt: "Line drawing of a test food.",
      },
      number: 1,
    });
    expect(question).not.toHaveProperty("correct");
    expect(lastAnswer(state, content)).toBeNull();

    const answered = play(state, [answerQuestion({ choice: 2 })], content);
    expect(lastAnswer(answered, content)).toEqual({
      questionId: "alpha-q01",
      choice: 2,
      correct: false,
      correctOption: 0,
      explanation: "A test explanation.",
    });
    expect(shiftStatus(answered, content)).toMatchObject({
      available: true,
      open: true,
      answeredInShift: 1,
      questionsLeft: 14,
      daysUsedAfter: 7,
    });
    expect(nextQuestion(answered, content)).toMatchObject({
      id: "alpha-q02",
      number: 2,
    });
  });

  it("warns when home is out of reach after starting the shift, and never blocks", () => {
    const content = smallWork();
    // 2 days left: after the shift 1 day, and the fastest way home is 1 day.
    expect(
      shiftStatus(atAlpha(content, { daysUsed: 8 }), content).homeUnreachable,
    ).toBe(false);
    // 1 day left: after the shift 0 days, so home is out of reach.
    expect(
      shiftStatus(atAlpha(content, { daysUsed: 9 }), content),
    ).toMatchObject({ available: true, homeUnreachable: true });
  });
});

describe("FR-15 FR-16 an open shift", () => {
  it("blocks travel, a city day and call home until its last answer, in apply and in the queries", () => {
    const content = smallWork();
    // €30 and 5 days left: call home is offered and fits before the shift.
    const before = atAlpha(content, { money: 30, daysUsed: 5 });
    expect(callHomeStatus(before, content).available).toBe(true);
    const open = play(before, shift(0).slice(0, 2), content);
    for (const action of [
      travel({ to: "home", mode: "bus" }),
      spendCityDay({ sightIds: [] }),
      callHome(),
    ]) {
      expect(applyFrozen(open, action, content)).toEqual({
        ok: false,
        reason: "SHIFT_IN_PROGRESS",
      });
    }
    for (const route of routesFrom(open, content)) {
      for (const option of route.options) {
        expect(option).toMatchObject({
          available: false,
          reason: "SHIFT_IN_PROGRESS",
        });
      }
    }
    expect(cityDayStatus(open, content)).toMatchObject({
      available: false,
      reason: "SHIFT_IN_PROGRESS",
    });
    expect(callHomeStatus(open, content)).toMatchObject({
      available: false,
      reason: "SHIFT_IN_PROGRESS",
    });
    expect(stuckPrompt(open, content)).toBeNull();

    const done = play(open, shift(0).slice(2), content);
    expect(shiftStatus(done, content).open).toBe(false);
    expect(
      applyFrozen(done, travel({ to: "home", mode: "bus" }), content).ok,
    ).toBe(true);
    expect(cityDayStatus(done, content).available).toBe(true);
  });

  it("leaving the quiz or reloading never asks an answered question again, so a shift pays at most €120", () => {
    const content = smallWork();
    const state = atAlpha(content, { money: 0 });
    const two = play(state, shift(0).slice(0, 2), content);
    // A save in the middle of the quiz, read back (6.1): JSON round trip.
    const reloaded = deepFreeze(JSON.parse(JSON.stringify(two)) as GameState);
    expect(nextQuestion(reloaded, content)?.id).toBe("alpha-q03");
    // Repeating an earlier right answer only answers the next question.
    const again = play(
      reloaded,
      [answerQuestion({ choice: right(0) })],
      content,
    );
    expect(again).toMatchObject({
      money: 48,
      questionsUsed: { alpha: 3 },
    });
    const done = play(again, shift(0).slice(3), content);
    expect(done.money).toBeLessThanOrEqual(120);
    expect(done.questionsUsed).toEqual({ alpha: 5 });
  });

  it("a shift that uses the last day pays every answer before the journey ends", () => {
    // 1 day left and €0. The first answer uses the last day; the journey goes
    // on until the fifth, then ends out of days with all five paid.
    const content = smallWork();
    const state = atAlpha(content, { money: 0, daysUsed: 9 });
    const four = play(state, shift(0).slice(0, 4), content);
    expect(four).toMatchObject({ daysUsed: 10, money: 96, outcome: null });
    const last = started(applyFrozen(four, shift(0)[4]!, content));
    expect(last).toMatchObject({
      money: 120,
      daysUsed: 10,
      outcome: "failed",
      failReason: "outOfDays",
    });
  });

  it("other actions drop the stored answer", () => {
    const content = smallWork();
    const done = play(atAlpha(content), shift(0), content);
    expect(lastAnswer(done, content)).not.toBeNull();
    const moved = play(
      done,
      [travel({ to: "beta-town", mode: "train" })],
      content,
    );
    expect(moved.lastAnswer).toBeUndefined();
    const back = play(moved, [travel({ to: "alpha", mode: "train" })], content);
    expect(lastAnswer(back, content)).toBeNull();
  });
});

describe("FR-16 question sequence", () => {
  it("asks the 15 questions once each, in order, across three shifts, also after travelling away and back", () => {
    const content = smallWork();
    let state = atAlpha(content, { daysUsed: 0, money: 500 });
    const asked: string[] = [];
    for (let s = 0; s < 3; s++) {
      for (const action of shift(s * 5)) {
        asked.push(nextQuestion(state, content)!.id);
        state = play(state, [action], content);
      }
      if (s === 0) {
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
    const worked = play(atAlpha(content), shift(0), content);
    const fresh = started(
      applyFrozen(worked, startJourney({ name: "Ada" }), content),
    );
    expect(fresh.questionsUsed).toBeUndefined();
    expect(fresh.lastAnswer).toBeUndefined();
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
    expect(nextQuestion(state, content)?.id).toBe("alpha-q01");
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
    const worked = play(next, shift(0), content);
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

  it("broke on returning to a city with an earlier city day and questions left, the journey goes on", () => {
    // A city day and one shift at alpha earlier; now €80 at beta-town, the
    // train back costs all of it, and 2 days remain after it (call home: 3).
    const content = smallWork();
    const state = stateWith(content, {
      position: "beta-town",
      money: 80,
      daysUsed: 7,
      cityDays: { alpha: 1 },
      stamps: [{ id: "alpha", day: 2 }],
      questionsUsed: { alpha: 5 },
    });
    const back = started(
      applyFrozen(state, travel({ to: "alpha", mode: "train" }), content),
    );
    expect(back).toMatchObject({ money: 0, daysUsed: 8, outcome: null });
    expect(nextQuestion(back, content)?.id).toBe("alpha-q06");
    // Without questions left the same return is stranded.
    const usedUp = stateWith(content, {
      ...state,
      questionsUsed: { alpha: 15 },
    });
    expect(
      started(
        applyFrozen(usedUp, travel({ to: "alpha", mode: "train" }), content),
      ),
    ).toMatchObject({ outcome: "failed", failReason: "stranded" });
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

  it("call home fits and a shift is available: the journey goes on with both, and the Map does not push call home", () => {
    const content = smallWork();
    const state = atAlpha(content, { money: 30, daysUsed: 5 });
    expect(evaluateEnd(state, content).outcome).toBeNull();
    expect(callHomeStatus(state, content).available).toBe(true);
    expect(shiftStatus(state, content).available).toBe(true);
    expect(stuckPrompt(state, content)).toBeNull();
    const usedUp = atAlpha(content, {
      money: 30,
      daysUsed: 5,
      questionsUsed: { alpha: 15 },
    });
    expect(stuckPrompt(usedUp, content)).toBe("callHome");
    expect(stuckPrompt(atAlpha(content), content)).toBeNull();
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

  it("the journey still ends: the answer that uses the last questions ends it stranded", () => {
    // Every answer wrong, so the money stays at €0; call home never fits once
    // 2 days are left. The first two shifts go on because a shift is still
    // available; the last answer of the third ends the journey.
    const content = smallWork();
    let state = atAlpha(content, { money: 0, daysUsed: 5 });
    state = play(
      state,
      [...shift(0, () => false), ...shift(5, () => false)],
      content,
    );
    expect(state).toMatchObject({ money: 0, daysUsed: 7, outcome: null });
    state = play(state, shift(10, () => false).slice(0, 4), content);
    expect(state).toMatchObject({ daysUsed: 8, outcome: null });
    const last = started(
      applyFrozen(state, shift(10, () => false)[4]!, content),
    );
    expect(last).toMatchObject({
      daysUsed: 8,
      questionsUsed: { alpha: 15 },
      outcome: "failed",
      failReason: "stranded",
    });
  });
});

describe("Story 5.2 D1 the picture with each question", () => {
  /** The question after answering `answered` questions at alpha. */
  function questionAfter(answered: number) {
    const content = smallWork();
    let state = atAlpha(content, { daysUsed: 2, money: 0 });
    for (let i = 0; i < answered; i++) {
      state = play(state, [answerQuestion({ choice: 0 })], content);
    }
    return nextQuestion(state, content);
  }

  it("shows the quiz drawing a question names", () => {
    expect(questionAfter(1)?.picture).toEqual({
      image: "assets/quiz/alpha-animal.svg",
      imageAlt: "Line drawing of a test animal.",
    });
  });

  it("shows the sight's own polaroid with a sight question (D3)", () => {
    expect(questionAfter(3)).toMatchObject({
      sightId: "alpha-one",
      picture: {
        image: "assets/sights/alpha-one.svg",
        imageAlt: "Line drawing of Alpha One",
      },
    });
  });

  it("shows no picture with a question that names none", () => {
    expect(questionAfter(4)?.picture).toBeNull();
  });
});

describe("FR-15 FR-16 UJ-3 Amira works two shifts in Tokyo (real content)", () => {
  it("€240 after the Senso-ji city day, 4 and 5 correct → €456, the plane to Sydney → €156, a Sydney city day affordable", () => {
    // The real content with a TEST sequence for Tokyo (no real questions yet).
    const content = deepFreeze(
      parseContent(
        withSequences(realRaw(), [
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
    const after = play(
      state,
      [...shift(0, (k) => k !== 0), ...shift(5)],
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
