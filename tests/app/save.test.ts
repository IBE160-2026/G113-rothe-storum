// Story 6.1 save format (FR-20, AD-8): `{ schemaVersion: 1, state }`. A save
// is used only when its shape, version and ids all fit the loaded content;
// everything else is unreadable (null), so the app discards it with a message.
import { describe, expect, it } from "vitest";
import { parseSave, SCHEMA_VERSION, toSave } from "../../src/app/save";
import { loadContent } from "../../src/content/load";
import {
  apply,
  spendCityDay,
  startJourney,
  travel,
} from "../../src/rules/apply";
import type { Action, GameState } from "../../src/rules/types";

const content = loadContent();

function play(...actions: Action[]): GameState {
  let game: GameState | null = null;
  for (const action of actions) {
    const result = apply(game, action, content);
    if (!result.ok) throw new Error(`rejected: ${result.reason}`);
    game = result.state;
  }
  if (game === null) throw new Error("no actions");
  return game;
}

/** Ingrid in Paris after a city day with a sight: every saved field is set. */
const paris = play(
  startJourney({ name: "Ingrid" }),
  travel({ to: "paris", mode: "plane" }),
  spendCityDay({ sightIds: ["paris-louvre"] }),
);

/** The stored object, loosely typed so a test can break any part of it. */
interface LooseSave {
  schemaVersion: unknown;
  note?: unknown;
  state: {
    [key: string]: unknown;
    stamps: { id: string }[];
    album: { id: string }[];
    cityDays: Record<string, number>;
  };
}

/** The stored JSON for `paris`, with one change. */
function stored(change: (save: LooseSave) => void): string {
  const save = JSON.parse(toSave(paris)) as LooseSave;
  change(save);
  return JSON.stringify(save);
}

describe("FR-20 save format", () => {
  it("writes { schemaVersion: 1, state } with the whole game", () => {
    expect(JSON.parse(toSave(paris))).toEqual({
      schemaVersion: SCHEMA_VERSION,
      state: paris,
    });
    expect(SCHEMA_VERSION).toBe(1);
  });

  it("round-trips a journey in progress unchanged", () => {
    expect(paris.album).toHaveLength(1);
    expect(paris.cityDays).toEqual({ paris: 1 });
    expect(parseSave(toSave(paris), content)).toEqual(paris);
  });

  it("round-trips an ended journey (outcome and fail reason)", () => {
    const ended: GameState = {
      ...paris,
      outcome: "failed",
      failReason: "stranded",
    };
    expect(parseSave(toSave(ended), content)).toEqual(ended);
  });

  it("accepts an already parsed value as well as JSON text", () => {
    expect(parseSave(JSON.parse(toSave(paris)), content)).toEqual(paris);
  });

  it("round-trips Work's fields in the middle of a shift (FR-16, #146)", () => {
    const midShift = {
      ...paris,
      questionsUsed: { paris: 3, london: 5 },
      lastAnswer: { at: "paris", question: 2, choice: 1 },
    } as GameState;
    expect(parseSave(toSave(midShift), content)).toEqual(midShift);
  });

  it("ignores other unknown keys", () => {
    const raw = stored((save) => {
      save.state.extra = true;
      save.note = "extra";
    });
    expect(parseSave(raw, content)).toEqual(paris);
  });

  it.each([
    ["corrupt JSON", "{not json"],
    ["an empty string", ""],
    ["JSON null", "null"],
    ["a number", "42"],
    ["no schemaVersion", JSON.stringify({ state: paris })],
    ["schemaVersion 2", stored((s) => (s.schemaVersion = 2))],
    ["schemaVersion as text", stored((s) => (s.schemaVersion = "1"))],
    ["no state", JSON.stringify({ schemaVersion: 1 })],
    ["a missing field", stored((s) => delete s.state.money)],
    ["money as text", stored((s) => (s.state.money = "1270"))],
    ["negative money", stored((s) => (s.state.money = -5))],
    ["fractional days", stored((s) => (s.state.daysUsed = 2.5))],
    ["an unknown outcome", stored((s) => (s.state.outcome = "won"))],
    ["an unknown position", stored((s) => (s.state.position = "oslo"))],
    ["an unknown stamp id", stored((s) => (s.state.stamps[0].id = "oslo"))],
    ["home as a stamp", stored((s) => (s.state.stamps[0].id = "home"))],
    ["an unknown sight", stored((s) => (s.state.album[0].id = "paris-moon"))],
    ["an unknown cityDays key", stored((s) => (s.state.cityDays.oslo = 1))],
    ["a mode with no values", stored((s) => (s.state.mode = "nomad"))],
    [
      "questionsUsed above 15",
      stored((s) => (s.state.questionsUsed = { paris: 16 })),
    ],
    [
      "negative questionsUsed",
      stored((s) => (s.state.questionsUsed = { paris: -1 })),
    ],
    [
      "fractional questionsUsed",
      stored((s) => (s.state.questionsUsed = { paris: 2.5 })),
    ],
    [
      "questionsUsed as text",
      stored((s) => (s.state.questionsUsed = { paris: "3" })),
    ],
    [
      "an unknown questionsUsed key",
      stored((s) => (s.state.questionsUsed = { oslo: 3 })),
    ],
    [
      "home as a questionsUsed key",
      stored((s) => (s.state.questionsUsed = { home: 3 })),
    ],
    [
      "a lastAnswer away from the position",
      stored((s) => {
        s.state.questionsUsed = { london: 3 };
        s.state.lastAnswer = { at: "london", question: 2, choice: 1 };
      }),
    ],
    [
      "a lastAnswer for an uncounted question",
      stored((s) => {
        s.state.questionsUsed = { paris: 3 };
        s.state.lastAnswer = { at: "paris", question: 4, choice: 1 };
      }),
    ],
    [
      "a lastAnswer without questionsUsed",
      stored((s) => {
        s.state.lastAnswer = { at: "paris", question: 0, choice: 1 };
      }),
    ],
    [
      "a choice above 3",
      stored((s) => {
        s.state.questionsUsed = { paris: 1 };
        s.state.lastAnswer = { at: "paris", question: 0, choice: 4 };
      }),
    ],
  ])("rejects %s", (_name, raw) => {
    expect(parseSave(raw, content)).toBeNull();
  });
});
