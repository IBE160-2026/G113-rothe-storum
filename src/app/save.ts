// The saved journey format (Story 6.1; FR-20, AD-8): `{ schemaVersion, state }`
// under `worldbound.journey`. A save is validated before use: the shape of
// `GameState` (zod), `schemaVersion === 1`, and ids that exist in the loaded
// content (`position`, stamp ids, album sight ids, `cityDays` keys) and a mode
// that the content has values for. Anything else is unreadable and returns
// null; the caller removes it and shows `start.unreadable`.
//
// Work's optional fields (Story 5.1, #146) are part of the format, so a
// reload never resets the questions answered in a city (FR-16): a save
// without them is still version 1. `questionsUsed` keys must be destinations
// and its counts 0–15 (the questions in a sequence). `lastAnswer` is valid
// only as the answer just stored: at the current position, for the last
// question counted there. Other unknown keys are ignored: zod strips them.
// Version 1 has no migrations: a save with any other `schemaVersion` is
// discarded.
import { z } from "zod";
import type { Content, GameState } from "../rules/types";

export const SCHEMA_VERSION = 1;

const wholeNonNegative = z.number().int().min(0);
/** Questions in one destination's sequence (spec-5-1, Decision O). */
const QUESTIONS_PER_SEQUENCE = 15;

const gameStateSchema = z.object({
  mode: z.enum(["explorer", "nomad"]),
  travellerName: z.string(),
  nameGiven: z.boolean(),
  position: z.string(),
  money: wholeNonNegative,
  daysUsed: wholeNonNegative,
  stamps: z.array(z.object({ id: z.string(), day: wholeNonNegative })),
  album: z.array(z.object({ id: z.string(), day: wholeNonNegative })),
  cityDays: z.record(z.string(), wholeNonNegative),
  calledHome: z.boolean(),
  outcome: z.enum(["goalReached", "goalNotReached", "failed"]).nullable(),
  failReason: z.enum(["outOfDays", "stranded"]).nullable(),
  questionsUsed: z
    .record(z.string(), wholeNonNegative.max(QUESTIONS_PER_SEQUENCE))
    .optional(),
  lastAnswer: z
    .object({
      at: z.string(),
      question: wholeNonNegative.max(QUESTIONS_PER_SEQUENCE - 1),
      choice: wholeNonNegative.max(3),
    })
    .optional(),
}) satisfies z.ZodType<GameState>;

const saveSchema = z.object({
  schemaVersion: z.literal(SCHEMA_VERSION),
  state: gameStateSchema,
});

/** The JSON stored for a game. */
export function toSave(game: GameState): string {
  return JSON.stringify({ schemaVersion: SCHEMA_VERSION, state: game });
}

/**
 * The saved game, or null when the save cannot be used. `raw` is what the
 * storage adapter read: the stored JSON text, or an already parsed value.
 */
export function parseSave(raw: unknown, content: Content): GameState | null {
  let value = raw;
  if (typeof raw === "string") {
    try {
      value = JSON.parse(raw);
    } catch {
      return null;
    }
  }
  const parsed = saveSchema.safeParse(value);
  if (!parsed.success) return null;
  const game = parsed.data.state;

  const destinations = new Set(content.destinations.map((d) => d.id));
  const places = new Set([content.home.id, ...destinations]);
  const sights = new Set(content.sights.map((s) => s.id));
  const known =
    Object.hasOwn(content.config.modes, game.mode) &&
    places.has(game.position) &&
    game.stamps.every((s) => destinations.has(s.id)) &&
    game.album.every((a) => sights.has(a.id)) &&
    Object.keys(game.cityDays).every((id) => destinations.has(id)) &&
    Object.keys(game.questionsUsed ?? {}).every((id) => destinations.has(id)) &&
    (game.lastAnswer === undefined ||
      (game.lastAnswer.at === game.position &&
        game.questionsUsed?.[game.position] === game.lastAnswer.question + 1));
  return known ? game : null;
}
