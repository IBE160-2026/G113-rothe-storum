// FR-15 work.unlock (Story 5.3): `shiftUnlock(state, content, moneyBefore)`
// names what a shift's pay brought within reach for the Shift result. UJ-3
// (PRD §2.4) on the real content with a TEST sequence for Tokyo: €240 after
// the Senso-ji city day, Sydney €300 is the cheapest fare from Tokyo.
import { describe, expect, it } from "vitest";
import { parseContent } from "../../src/content/load";
import { answerQuestion } from "../../src/rules/apply";
import { shiftUnlock } from "../../src/rules/queries";
import { homeUnreachableAfter } from "../../src/rules/travel";
import type { Action, GameState } from "../../src/rules/types";
import {
  deepFreeze,
  play,
  realRaw,
  sequenceFor,
  stateWith,
  withSequences,
} from "./helpers";

const content = deepFreeze(
  parseContent(
    withSequences(realRaw(), [
      sequenceFor("tokyo", ["tokyo-senso-ji", "tokyo-skytree"]),
    ]),
  ),
);

/** Five answers from question `from`; `ok(k)` picks right (`i % 4`) or wrong. */
function shift(
  from: number,
  ok: (k: number) => boolean = () => true,
): Action[] {
  return Array.from({ length: 5 }, (_, k) =>
    answerQuestion({ choice: ok(k) ? (from + k) % 4 : (from + k + 1) % 4 }),
  );
}

function amiraIn(patch: Partial<GameState> = {}): GameState {
  return stateWith(content, {
    position: "tokyo",
    money: 240,
    daysUsed: 15,
    cityDays: { tokyo: 1 },
    album: [{ id: "tokyo-senso-ji", day: 15 }],
    ...patch,
  });
}

describe("FR-15 work.unlock after a shift (Story 5.3)", () => {
  it("UJ-3 first shift: €240 → €336 brings Sydney (€300) within reach", () => {
    const after = play(
      amiraIn(),
      shift(0, (k) => k !== 0),
      content,
    );
    expect(after.money).toBe(336);
    expect(shiftUnlock(after, content, 240)).toEqual({
      target: "sydney",
      price: 300,
      reached: true,
      gap: 0,
    });
  });

  it("UJ-3 second shift: €336 → €456 brings Istanbul (€450) within reach", () => {
    const first = play(
      amiraIn(),
      shift(0, (k) => k !== 0),
      content,
    );
    const second = play(first, shift(5), content);
    expect(second.money).toBe(456);
    expect(shiftUnlock(second, content, 336)).toMatchObject({
      target: "istanbul",
      price: 450,
      reached: true,
    });
  });

  it("dashed: when no fare came within reach, the cheapest still above money and the gap", () => {
    // 1 of 5 right: €240 → €264, Sydney still €36 away.
    const after = play(
      amiraIn(),
      shift(0, (k) => k === 0),
      content,
    );
    expect(after.money).toBe(264);
    expect(shiftUnlock(after, content, 240)).toEqual({
      target: "sydney",
      price: 300,
      reached: false,
      gap: 36,
    });
  });

  it("is null when every fare from here was already affordable before the shift", () => {
    const after = play(amiraIn({ money: 700 }), shift(0), content);
    expect(shiftUnlock(after, content, 700)).toBeNull();
  });

  it("leaves out fares that would arrive after the last day", () => {
    // On the last day nothing can be reached by travel at all.
    const state = amiraIn({ money: 336, daysUsed: 30 });
    expect(shiftUnlock(state, content, 240)).toBeNull();
  });

  it("skips a destination already stamped: Sydney stamped, the gap goes to Istanbul", () => {
    const after = play(
      amiraIn({ stamps: [{ id: "sydney", day: 10 }] }),
      shift(0, (k) => k !== 0),
      content,
    );
    expect(after.money).toBe(336);
    expect(shiftUnlock(after, content, 240)).toEqual({
      target: "istanbul",
      price: 450,
      reached: false,
      gap: 114,
    });
  });

  it("never names home: €580 → €604 brings only the €600 flight home within reach, so no line", () => {
    const after = play(
      amiraIn({ money: 580 }),
      shift(0, (k) => k === 0),
      content,
    );
    expect(after.money).toBe(604);
    expect(shiftUnlock(after, content, 580)).toBeNull();
  });

  it("never names a trip after which home is out of reach", () => {
    let hit = 0;
    for (let daysUsed = 15; daysUsed < 30; daysUsed++) {
      const state = amiraIn({ money: 336, daysUsed });
      if (!homeUnreachableAfter(state, "sydney", 1, content)) continue;
      hit++;
      expect(shiftUnlock(state, content, 240)?.target).not.toBe("sydney");
    }
    expect(hit).toBeGreaterThan(0);
  });

  it("is null once the journey has ended", () => {
    const state = amiraIn({ outcome: "failed", failReason: "outOfDays" });
    expect(shiftUnlock(state, content, 100)).toBeNull();
  });
});
