// Shared helpers for the rules tests. Inputs are deep-frozen and compared with
// a structuredClone taken before the call, so a mutation fails twice (a
// TypeError in strict mode, or a diff).
import { readdirSync, readFileSync } from "node:fs";
import { expect } from "vitest";
import { parseContent, type RawContent } from "../../src/content/load";
import { apply, startJourney } from "../../src/rules/apply";
import type { Action, Content, GameState, Result } from "../../src/rules/types";

/** The real content files as raw JSON, before parsing, as the loader sees them. */
export function realRaw(): RawContent {
  const dir = new URL("../../content/", import.meta.url);
  const read = (file: string) =>
    JSON.parse(readFileSync(new URL(file, dir), "utf8")) as unknown;
  const questions = Object.fromEntries(
    readdirSync(new URL("questions/", dir))
      .filter((f) => f.endsWith(".json"))
      .map((f) => [f.replace(/\.json$/, ""), read(`questions/${f}`)]),
  );
  return {
    config: read("config.json"),
    destinations: read("destinations.json"),
    routes: read("routes.json"),
    sights: read("sights.json"),
    questions,
  };
}

/**
 * A TEST sequence of 15 questions for `destId`, never real content (Story
 * 5.2 writes those). The correct option of question i is `i % 4`; questions 4
 * and 10 are the sight questions.
 */
/** The 3 TEST pictures of `sequenceFor`, shown by questions 1, 2 and 3. */
export const TEST_PICTURES = ["food", "animal", "landmark"] as const;

export function sequenceFor(destId: string, sightIds: [string, string]) {
  return {
    destId,
    pictures: TEST_PICTURES.map((id) => ({
      id,
      image: `assets/quiz/${destId}-${id}.svg`,
      imageAlt: `Line drawing of a test ${id}.`,
      source: "https://example.org/test-photo",
      author: "Claude (AI), after a photo by a test photographer",
      licence: "CC BY-SA 4.0",
    })),
    questions: Array.from({ length: 15 }, (_, i) => ({
      id: `${destId}-q${String(i + 1).padStart(2, "0")}`,
      prompt: `Test question ${String(i + 1)} about ${destId}?`,
      options: ["A", "B", "C", "D"],
      correct: i % 4,
      source: "https://example.org/test-fixture",
      ...(i === 0 ? { explanation: "A test explanation.", topic: "food" } : {}),
      ...(i === 3 ? { sightId: sightIds[0], topic: "sight" } : {}),
      ...(i === 9 ? { sightId: sightIds[1], topic: "sight" } : {}),
      ...(i < 3 ? { picture: TEST_PICTURES[i] } : {}),
    })),
  };
}

/** Raw content with these test sequences, keyed by destination like the files. */
export function withSequences(
  raw: RawContent,
  sequences: ReturnType<typeof sequenceFor>[],
): RawContent {
  return {
    ...raw,
    questions: Object.fromEntries(sequences.map((s) => [s.destId, s])),
  };
}

/** A freshly parsed fixture from tests/fixtures/content/ (as in content.test.ts). */
export function fixture(name: string): RawContent {
  const url = new URL(`../fixtures/content/${name}`, import.meta.url);
  return JSON.parse(readFileSync(url, "utf8")) as RawContent;
}

export function deepFreeze<T>(value: T): T {
  if (value !== null && typeof value === "object") {
    for (const child of Object.values(value)) deepFreeze(child);
    Object.freeze(value);
  }
  return value;
}

export function smallContent(): Content {
  return deepFreeze(parseContent(fixture("valid-small.json")));
}

/** Runs apply on frozen inputs and asserts that neither input changed. */
export function applyFrozen(
  state: GameState | null,
  action: Action,
  content: Content,
): Result {
  const before = structuredClone({ state, content });
  deepFreeze(state);
  deepFreeze(content);
  const result = apply(state, action, content);
  expect({ state, content }).toEqual(before);
  return result;
}

export function started(result: Result): GameState {
  if (!result.ok) throw new Error(`expected ok, got ${result.reason}`);
  return result.state;
}

/** Runs actions in order through applyFrozen; each must succeed. */
export function play(
  state: GameState,
  actions: Action[],
  content: Content,
): GameState {
  return actions.reduce(
    (s, action) => started(applyFrozen(s, action, content)),
    state,
  );
}

/** A fresh journey with some fields overridden, as a frozen state. */
export function stateWith(
  content: Content,
  patch: Partial<GameState>,
): GameState {
  const fresh = started(apply(null, startJourney({ name: "Ada" }), content));
  return deepFreeze({ ...fresh, ...patch });
}
