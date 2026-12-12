// FR-25 rank title (Story 5.3, PRD §4.16, Decision U). `rankTitle` reads the
// final state: only a journey that reached the goal has a title, by its
// stamps, with the thresholds from content (`goalStamps`,
// `worldboundStamps`). The real content has 8 destinations, a goal of 5 and
// Worldbound at 7: no journey brings 8 stamps home at €24 a shift (#148).
import { describe, expect, it } from "vitest";
import { loadContent } from "../../src/content/load";
import { rankTitle } from "../../src/rules/queries";
import type { GameState } from "../../src/rules/types";
import { deepFreeze, stateWith } from "./helpers";

const content = deepFreeze(loadContent());
const ids = content.destinations.map((d) => d.id);

function ended(stamps: number, patch: Partial<GameState>): GameState {
  return stateWith(content, {
    position: "home",
    stamps: ids.slice(0, stamps).map((id, i) => ({ id, day: i + 2 })),
    ...patch,
  });
}

describe("FR-25 rank title on the journey summary", () => {
  it("the real content has 8 destinations, a goal of 5 stamps and Worldbound at 7", () => {
    expect(ids).toHaveLength(8);
    expect(content.config.goalStamps).toBe(5);
    expect(content.config.worldboundStamps).toBe(7);
  });

  it.each([
    [5, "tourist"],
    [6, "globetrotter"],
    [7, "worldbound"],
    [8, "worldbound"],
  ] as const)("goal reached with %i stamps gives %s", (stamps, title) => {
    const state = ended(stamps, { outcome: "goalReached" });
    expect(rankTitle(state, content)).toBe(title);
  });

  it("without worldboundStamps, Worldbound needs every destination", () => {
    const config = { ...content.config };
    delete config.worldboundStamps;
    const noThreshold = { ...content, config };
    expect(rankTitle(ended(7, { outcome: "goalReached" }), noThreshold)).toBe(
      "globetrotter",
    );
    expect(rankTitle(ended(8, { outcome: "goalReached" }), noThreshold)).toBe(
      "worldbound",
    );
  });

  it("gives no title when the goal was not reached, whatever the stamps", () => {
    for (const stamps of [0, 3, 4]) {
      expect(
        rankTitle(ended(stamps, { outcome: "goalNotReached" }), content),
      ).toBeNull();
    }
  });

  it("gives no title after call home (Decision N)", () => {
    const state = ended(4, { outcome: "goalNotReached", calledHome: true });
    expect(rankTitle(state, content)).toBeNull();
  });

  it("gives no title to a failed journey or one still running", () => {
    expect(
      rankTitle(
        ended(6, {
          position: "rome",
          outcome: "failed",
          failReason: "stranded",
        }),
        content,
      ),
    ).toBeNull();
    expect(rankTitle(ended(6, { position: "rome" }), content)).toBeNull();
  });

  it("takes its thresholds from content: a goal of 6 makes 6 stamps a Tourist", () => {
    const six = deepFreeze({
      ...content,
      config: { ...content.config, goalStamps: 6, worldboundStamps: 8 },
    });
    const state = ended(6, { outcome: "goalReached" });
    expect(rankTitle(state, six)).toBe("tourist");
    expect(rankTitle(ended(7, { outcome: "goalReached" }), six)).toBe(
      "globetrotter",
    );
  });

  it("changes nothing in the state", () => {
    const state = ended(8, { outcome: "goalReached" });
    const before = structuredClone(state);
    rankTitle(state, content);
    expect(state).toEqual(before);
  });
});
