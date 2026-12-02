// Story 4.6: the playtest record (spec-4-6 → The record). One record per
// player and session. It is shared by the phone (the playtest build), the
// laptop endpoint (tools/playtest/server.ts) and the report script
// (tools/playtest/report.ts), so all three check the same shape.
// Never recorded: the traveller name, the user-agent or phone model, IP,
// location or free text (spec-4-6 → Boundaries).
//
// No DOM and no Node APIs here: the module runs in the browser and in Node.
import { z } from "zod";

export const PLAYERS = ["P1", "P2", "P3", "P4", "P5"] as const;
export type PlayerId = (typeof PLAYERS)[number];

/** The laptop's token in `?k=`: lowercase hex (the phone and the server agree). */
export const TOKEN_PATTERN = /^[0-9a-f]{16,128}$/;

/** Random, created on Setup; lowercase hex, so it is safe as a file name. */
export const sessionIdSchema = z.string().regex(/^[0-9a-f]{16,64}$/);

const seconds = z.number().nonnegative();
const placeId = z.string().regex(/^[a-z0-9-]{1,40}$/);
const whole = z.number().int();

const eventSchema = z.discriminatedUnion("type", [
  z.strictObject({
    type: z.literal("leg"),
    t: seconds,
    from: placeId,
    to: placeId,
    /** "unknown" if no option on the route matches the change (never in content). */
    mode: z.enum(["plane", "train", "bus", "unknown"]),
    price: whole,
    days: whole,
  }),
  z.strictObject({
    type: z.literal("cityDay"),
    t: seconds,
    at: placeId,
    sights: whole.nonnegative(),
  }),
  z.strictObject({ type: z.literal("callHome"), t: seconds }),
  z.strictObject({
    type: z.literal("rejected"),
    t: seconds,
    code: z.string().regex(/^[A-Z_]{1,40}$/),
  }),
]);

const isoTime = z.iso.datetime();

/**
 * At most this many events. 300 of the longest events stay well under
 * MAX_RECORD_BYTES (a test checks it), so a valid record is never refused
 * for its size.
 */
export const MAX_EVENTS = 300;
/**
 * Room kept for legs, city days and call home (a 30-day journey has at most
 * about 61): "not allowed" taps are recorded only below this.
 */
const REJECTED_LIMIT = MAX_EVENTS - 100;

/**
 * Adds new events to a record's events within MAX_EVENTS. Repeated "not
 * allowed" taps stop being recorded first, so the legs and city days that
 * the record checks always fit.
 */
export function appendEvents<E extends { type: string }>(
  events: readonly E[],
  added: readonly E[],
): E[] {
  const next = [...events];
  for (const event of added) {
    const limit = event.type === "rejected" ? REJECTED_LIMIT : MAX_EVENTS;
    if (next.length < limit) next.push(event);
  }
  return next;
}

export const playtestRecordSchema = z.strictObject({
  version: z.literal(1),
  sessionId: sessionIdSchema,
  player: z.enum(PLAYERS),
  device: z.enum(["own", "facilitator"]),
  phone: z.enum(["iPhone", "Android"]),
  browser: z.enum(["Safari", "Chrome", "Other"]),
  commit: z.string().regex(/^[0-9a-z-]{1,40}$/),
  startedAt: isoTime,
  journeyStartedAt: isoTime.optional(),
  endedAt: isoTime.optional(),
  /** Export was opened from Interrupted: later page loads are not the player's. */
  exportedAt: isoTime.optional(),
  reloads: whole.nonnegative(),
  events: z.array(eventSchema).max(MAX_EVENTS),
  result: z
    .strictObject({
      outcome: z.enum(["goalReached", "goalNotReached", "failed"]),
      failReason: z.enum(["outOfDays", "stranded"]).optional(),
      stamps: whole.nonnegative(),
      daysUsed: whole.nonnegative(),
      moneyLeft: whole,
    })
    .optional(),
});

export type PlaytestRecord = z.infer<typeof playtestRecordSchema>;
export type PlaytestEvent = PlaytestRecord["events"][number];
export type PlaytestResult = NonNullable<PlaytestRecord["result"]>;

/** The laptop endpoint refuses bodies over this size (413). */
export const MAX_RECORD_BYTES = 64 * 1024;

/** The endpoint path on the playtest preview server. */
export const RECORD_PATH = "/__playtest/record";

/** Parses a stored or received record; `null` if it is not a valid record. */
export function parseRecord(value: unknown): PlaytestRecord | null {
  const result = playtestRecordSchema.safeParse(value);
  return result.success ? result.data : null;
}

/**
 * The columns of the Players table in `.docs/test-report/playtest-report.md`,
 * in order. A test compares them with the table (AC 7).
 */
export const PLAYERS_COLUMNS = [
  "Player",
  "Phone kind / browser",
  "Finished?",
  "Help given",
  "Finished without help?",
  "Where it stopped",
  "Outcome",
  "Stamps · days used · money left",
  "Transport per leg",
  "Actions not allowed",
  "Q1 goal understood",
  "SM-2b (word for word)",
  "Q3 confusing",
  "Q4 play again (1–5)",
] as const;

const OUTCOME_TEXT: Record<PlaytestResult["outcome"], string> = {
  goalReached: "goal reached",
  goalNotReached: "home, goal not reached",
  failed: "failed",
};

const FAIL_TEXT: Record<NonNullable<PlaytestResult["failReason"]>, string> = {
  outOfDays: "out of days",
  stranded: "stranded",
};

/** The Outcome column: filled in only once the journey has ended. */
export function outcomeText(result: PlaytestResult | undefined): string {
  if (!result) return "";
  const text = OUTCOME_TEXT[result.outcome];
  return result.failReason ? `${text} (${FAIL_TEXT[result.failReason]})` : text;
}

/** "Bergen → Copenhagen bus; Copenhagen → Paris bus; …", or call home. */
export function transportText(
  record: PlaytestRecord,
  placeName: (id: string) => string,
): string {
  const parts: string[] = [];
  for (const event of record.events) {
    if (event.type === "leg") {
      parts.push(
        `${placeName(event.from)} → ${placeName(event.to)} ${event.mode}`,
      );
    } else if (event.type === "callHome") {
      parts.push("call home");
    }
  }
  return parts.join("; ");
}

/** Removes characters that would break a Markdown table cell. */
function cell(text: string): string {
  return text.replace(/[|\r\n]/g, " ").trim();
}

/**
 * One row for the Players table. Only the game-fact columns are filled in;
 * the facilitator's columns stay empty, because they depend on what the
 * facilitator saw and heard (Thomas's clarification 1: the record is a check,
 * not the source). The phone used (own or facilitator's) is noted with the
 * phone kind (Thomas's clarification 2).
 */
export function playersRow(
  record: PlaytestRecord,
  placeName: (id: string) => string,
): string {
  const phone = `${record.phone} / ${record.browser} (${
    record.device === "own" ? "own phone" : "facilitator's phone"
  })`;
  const numbers = record.result
    ? `${record.result.stamps} · ${record.result.daysUsed} · €${record.result.moneyLeft}`
    : "";
  const values: Record<(typeof PLAYERS_COLUMNS)[number], string> = {
    Player: record.player,
    "Phone kind / browser": phone,
    "Finished?": "",
    "Help given": "",
    "Finished without help?": "",
    "Where it stopped": "",
    Outcome: outcomeText(record.result),
    "Stamps · days used · money left": numbers,
    "Transport per leg": transportText(record, placeName),
    "Actions not allowed": "",
    "Q1 goal understood": "",
    "SM-2b (word for word)": "",
    "Q3 confusing": "",
    "Q4 play again (1–5)": "",
  };
  return `| ${PLAYERS_COLUMNS.map((c) => cell(values[c])).join(" | ")} |`;
}
