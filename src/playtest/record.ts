// Story 4.6: the playtest record (spec-4-6 → The record). One record per
// player and session. It is shared by the phone (the playtest build), the
// laptop endpoint (tools/playtest/server.ts) and the report script
// (tools/playtest/report.ts), so all three check the same shape.
// Never recorded: the traveller name, the user-agent or phone model, IP or
// location (spec-4-6 → Boundaries). Free text is recorded only in the
// player's answers after the game (Q1, the Q3 open answer and Q3 «Annet», at
// most 200 characters each) and in the facilitator's sheet on the laptop; it never leaves the
// laptop and is deleted with the records (spec-4-6-digital-playtest, P6).
//
// Part 2 (spec-4-6-digital-playtest): the consent, the questions after the
// game and the facilitator's observation sheet (`playtestSheetSchema`).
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

/**
 * Free text: one line, at most 200 characters (Q1, the Q3 open answer,
 * Q3 «Annet», sheet notes).
 */
export const MAX_TEXT = 200;
const oneLine = z
  .string()
  .min(1)
  .max(MAX_TEXT)
  .regex(/^\P{Cc}*$/u);

/**
 * Why the facilitator stopped a session early ("Stop session → questions"
 * on the phone, and "Where it stopped" on the sheet).
 */
export const STOP_REASONS = [
  "askedToStop",
  "noProgress3",
  "total25",
  "bug",
] as const;
export type StopReason = (typeof STOP_REASONS)[number];
export const STOP_REASON_TEXT: Record<StopReason, string> = {
  askedToStop: "asked to stop",
  noProgress3: "3 minutes without progress",
  total25: "25 minutes in total",
  bug: "bug or crash",
};

/**
 * Q3b: the ticks, in order. They only categorise the open answer to
 * «Var noe forvirrende eller vanskelig å finne?» (Q3a, `q3Open`), and are
 * shown only after it (Thomas, decision 3).
 */
export const Q3_OPTIONS = [
  { id: "nothing", label: "Nei, ingenting", english: "nothing" },
  { id: "map", label: "Kartet", english: "the map" },
  {
    id: "travelChoice",
    label: "Reisevalg (pris og dager)",
    english: "travel choices (price and days)",
  },
  { id: "money", label: "Pengene", english: "the money" },
  { id: "days", label: "Dagene", english: "the days" },
  { id: "cityDay", label: "Bydagen", english: "the city day" },
  { id: "stamps", label: "Stemplene", english: "the stamps" },
  { id: "callHome", label: "Ringe hjem", english: "call home" },
  {
    id: "buttons",
    label: "Knappene / hvor jeg skulle trykke",
    english: "the buttons / where to tap",
  },
  { id: "other", label: "Annet", english: "other" },
] as const;
export type Q3Option = (typeof Q3_OPTIONS)[number]["id"];
const q3Ids = Q3_OPTIONS.map((o) => o.id) as [Q3Option, ...Q3Option[]];

/** The player's answers to Q1–Q4 (on the phone) or the paper ones (sheet). */
export const answersSchema = z
  .strictObject({
    /** Q1 «Hva var målet med spillet?», in the player's words. */
    q1: oneLine.optional(),
    /** Q1 «Vet ikke»: counts as goal not understood. */
    q1DontKnow: z.literal(true).optional(),
    /** Q2 SM-2b. «Vet ikke» counts as no. */
    sm2b: z.enum(["yes", "no", "dontKnow"]).optional(),
    /** After «Ja»: indices of the leg events in `events` that were ticked. */
    sm2bLegs: z.array(whole.nonnegative()).max(MAX_EVENTS).optional(),
    /** Q3a, asked open first: the player's answer word for word, «nei» too. */
    q3Open: oneLine.optional(),
    /** Q3b: the categories, ticked after the open answer. */
    q3: z.array(z.enum(q3Ids)).min(1).max(q3Ids.length).optional(),
    q3Other: oneLine.optional(),
    q4: whole.min(1).max(5).optional(),
    /** Q4 was answered: the questions are finished. */
    doneAt: isoTime.optional(),
  })
  .refine((a) => !(a.q1 && a.q1DontKnow), "q1 or q1DontKnow, not both")
  .refine(
    (a) => !a.q3 || new Set(a.q3).size === a.q3.length,
    "no repeated Q3 tick",
  )
  .refine(
    (a) => !a.q3?.includes("nothing") || a.q3.length === 1,
    "«Nei, ingenting» stands alone",
  )
  .refine(
    (a) => a.q3Other === undefined || !!a.q3?.includes("other"),
    "q3Other only with «Annet»",
  )
  .refine(
    (a) => a.sm2bLegs === undefined || a.sm2b === "yes",
    "legs only after yes",
  );
export type PlaytestAnswers = z.infer<typeof answersSchema>;

export const playtestRecordSchema = z
  .strictObject({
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
    /** The player tapped «Ja» on the consent screen. */
    consentAt: isoTime.optional(),
    /** «Har du sett eller spilt Worldbound før?» on the phone. */
    seenBefore: z.boolean().optional(),
    /** Not one of the players: no consent, or seen the game before. */
    excluded: z.enum(["noConsent", "seenBefore"]).optional(),
    /**
     * The facilitator left the hand-back screen («Takk!» / «Gi telefonen
     * tilbake») for Export; until then a reload returns to the hand-back.
     */
    handedBackAt: isoTime.optional(),
    /** The facilitator tapped "Stop session → questions" during the game. */
    stoppedEarly: z.enum(STOP_REASONS).optional(),
    reloads: whole.nonnegative(),
    events: z.array(eventSchema).max(MAX_EVENTS),
    answers: answersSchema.optional(),
    result: z
      .strictObject({
        outcome: z.enum(["goalReached", "goalNotReached", "failed"]),
        failReason: z.enum(["outOfDays", "stranded"]).optional(),
        stamps: whole.nonnegative(),
        daysUsed: whole.nonnegative(),
        moneyLeft: whole,
      })
      .optional(),
  })
  .refine(
    (r) =>
      (r.answers?.sm2bLegs ?? []).every((i) => r.events[i]?.type === "leg"),
    "sm2bLegs must point at leg events",
  )
  // On the phone the tick list comes only after the open Q3 answer (Q3a →
  // Q3b, Thomas, decision 3). Paper answers on the sheet may hold ticks alone.
  .refine(
    (r) => r.answers?.q3 === undefined || r.answers.q3Open !== undefined,
    "q3 only after q3Open",
  );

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

// ---------------------------------------------------------------------------
// The facilitator's observation sheet on the laptop (spec-4-6-digital-playtest).
// Saved as `<sessionId>.sheet.json` next to the record. Mostly ticks and
// choices: the record and the answers already hold the game facts.

/** The sheet's save path on the playtest preview (laptop only). */
export const SHEET_PATH = "/__playtest/sheet";
/** Records and sheets as JSON for the sheet page (laptop only). */
export const SESSIONS_PATH = "/__playtest/sessions";
/** The sheet endpoint refuses bodies over this size (413). */
export const MAX_SHEET_BYTES = 32 * 1024;

/**
 * The field names of the observation sheet, in the order of the table in
 * `playtest-plan.md` → "Observation sheet". A test compares them (AC 13).
 */
export const SHEET_FIELDS = [
  "Player",
  "Phone kind and browser",
  "Build (commit hash)",
  "Seen Worldbound before?",
  "Start and end time",
  "Session valid?",
  "Finished?",
  "Help given",
  "Finished without help?",
  "Where it stopped (if not finished)",
  "Outcome",
  "Stamps, days used, money left",
  "Transport per leg",
  "Actions not allowed (what they tried)",
  "Moments of hesitation",
  "Bugs or layout problems",
  "Q1 goal understood",
  "SM-2b answer (word for word)",
  "Q3 confusing",
  "Q4 play again (1–5)",
] as const;

/** Where something happened: the game's screens and sheets. */
export const SCREENS = [
  "start",
  "intro",
  "map",
  "route",
  "arrival",
  "cityDay",
  "passport",
  "callHome",
  "cantContinue",
  "summary",
  "menu",
  "other",
] as const;
export type ScreenId = (typeof SCREENS)[number];
export const SCREEN_TEXT: Record<ScreenId, string> = {
  start: "Start",
  intro: "How to play",
  map: "Map",
  route: "Route sheet",
  arrival: "Arrival",
  cityDay: "City day",
  passport: "Passport / album",
  callHome: "Call home",
  cantContinue: "Can't continue",
  summary: "Journey summary",
  menu: "Menu",
  other: "Other",
};

/** Kinds of help (playtest-plan.md → Counting rules: "help given"). */
export const HELP_KINDS = [
  "namedButton",
  "namedRule",
  "namedGoal",
  "readAloud",
  "pointed",
  "other",
] as const;
export type HelpKind = (typeof HELP_KINDS)[number];
export const HELP_TEXT: Record<HelpKind, string> = {
  namedButton: "named a button",
  namedRule: "named a rule",
  namedGoal: "named the goal",
  readAloud: "read a button aloud",
  pointed: "pointed",
  other: "other help",
};

/** Why a session is discarded (playtest-plan.md → Counting rules). */
export const DISCARD_REASONS = [
  "wifi",
  "phoneLocked",
  "reload",
  "playerLeft",
  "toolingNoPaper",
  "other",
] as const;
export type DiscardReason = (typeof DISCARD_REASONS)[number];
export const DISCARD_TEXT: Record<DiscardReason, string> = {
  wifi: "Wi-Fi dropped",
  phoneLocked: "the phone locked and the game reloaded",
  reload: "an accidental reload",
  playerLeft: "the player had to leave",
  toolingNoPaper: "tooling fault, and paper was impossible too",
  other: "other",
};

const note = oneLine.optional();

export const playtestSheetSchema = z.strictObject({
  version: z.literal(1),
  sessionId: sessionIdSchema,
  updatedAt: isoTime,
  /** "matches what I saw on the summary"; false: the difference is a finding. */
  recordMatches: z.boolean().optional(),
  valid: z.enum(["yes", "discarded"]).optional(),
  discardReason: z.enum(DISCARD_REASONS).optional(),
  help: z.enum(["none", "given"]).optional(),
  helpGiven: z
    .array(
      z.strictObject({ kind: z.enum(HELP_KINDS), screen: z.enum(SCREENS) }),
    )
    .max(20)
    .optional(),
  /** Help outside the game (phone, Wi-Fi, zoom): not help, but noted. */
  helpOutside: z.boolean().optional(),
  stoppedAt: z.enum(SCREENS).optional(),
  stopReason: z.enum(STOP_REASONS).optional(),
  /** "Reason enough?" for each rejected event, by its index in `events`. */
  notAllowed: z
    .array(
      z.strictObject({
        event: whole.nonnegative(),
        reasonEnough: z.boolean(),
      }),
    )
    .max(MAX_EVENTS)
    .optional(),
  hesitation: z.array(z.enum(SCREENS)).max(SCREENS.length).optional(),
  bugs: z.array(z.enum(SCREENS)).max(SCREENS.length).optional(),
  /** Optional notes; each says "No names" on the page. */
  notes: z
    .strictObject({
      difference: note,
      discard: note,
      help: note,
      stopped: note,
      notAllowed: note,
      hesitation: note,
      bugs: note,
      other: note,
    })
    .optional(),
  /** Answers taken on paper after a tooling fault (source: paper, P9). */
  paperAnswers: answersSchema.optional(),
});

export type PlaytestSheet = z.infer<typeof playtestSheetSchema>;

/** Parses a stored or received sheet; `null` if it is not a valid sheet. */
export function parseSheet(value: unknown): PlaytestSheet | null {
  const result = playtestSheetSchema.safeParse(value);
  return result.success ? result.data : null;
}

/** Reached the Journey summary and was not stopped by the facilitator. */
export function finished(record: PlaytestRecord): boolean {
  return record.result !== undefined && record.stoppedEarly === undefined;
}

export type AnswerSource = "phone" | "paper" | "phone + paper" | "none";

/**
 * The answers to report: the phone's per question, and the paper ones only
 * where the phone has none (a tooling fault mid-questions).
 */
export function mergedAnswers(
  record: PlaytestRecord,
  sheet?: PlaytestSheet | null,
): { answers: PlaytestAnswers; source: AnswerSource } {
  const phone = record.answers ?? {};
  const paper = sheet?.paperAnswers ?? {};
  const groups = [
    ["q1", "q1DontKnow"],
    ["sm2b", "sm2bLegs"],
    // Its own group: a fault between Q3a and Q3b keeps the phone's open
    // answer and takes the ticks from paper.
    ["q3Open"],
    ["q3", "q3Other"],
    ["q4"],
  ] as const;
  const answers: Record<string, unknown> = {};
  const used = new Set<"phone" | "paper">();
  for (const keys of groups) {
    const has = (a: PlaytestAnswers) => keys.some((k) => a[k] !== undefined);
    const from = has(phone) ? phone : has(paper) ? paper : null;
    if (!from) continue;
    used.add(from === phone ? "phone" : "paper");
    for (const k of keys) if (from[k] !== undefined) answers[k] = from[k];
  }
  const source: AnswerSource =
    used.size === 2
      ? "phone + paper"
      : used.has("phone")
        ? "phone"
        : used.has("paper")
          ? "paper"
          : "none";
  return { answers: answers as PlaytestAnswers, source };
}

/** The legs of a record with their index in `events` (Q2 «Når? Hvilken rute?»). */
export function legsOf(
  record: PlaytestRecord,
): { index: number; from: string; to: string; mode: string }[] {
  return record.events.flatMap((e, index) =>
    e.type === "leg" ? [{ index, from: e.from, to: e.to, mode: e.mode }] : [],
  );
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

function withNote(text: string, extra: string | undefined): string {
  return extra ? `${text} (${extra})` : text;
}

/**
 * Q3 for the report and the facilitator's screens: the open answer first,
 * word for word in «», then the categories, e.g.
 * «det var vanskelig å finne kartet» — the map. Without an open answer
 * (paper, or an older record) only the categories. `label` picks the
 * English text (report, Export) or the Norwegian one (the sheet).
 */
export function q3Text(
  answers: PlaytestAnswers,
  label: "english" | "label" = "english",
): string {
  const categories = (answers.q3 ?? [])
    .map((id) => {
      const option = Q3_OPTIONS.find((o) => o.id === id);
      const text = option?.[label] ?? id;
      return id === "other" && answers.q3Other
        ? `${text}: «${answers.q3Other}»`
        : text;
    })
    .join(", ");
  const open = answers.q3Open ? `«${answers.q3Open}»` : "";
  return [open, categories].filter(Boolean).join(" — ");
}

/** The answer columns, from the phone or the paper answers. */
function answerColumns(
  record: PlaytestRecord,
  answers: PlaytestAnswers,
  placeName: (id: string) => string,
) {
  const q1 = answers.q1DontKnow
    ? "don't know (not understood)"
    : answers.q1
      ? `«${answers.q1}»`
      : "";
  let sm2b = "";
  if (answers.sm2b === "yes") {
    const legs = (answers.sm2bLegs ?? [])
      .map((i) => record.events[i])
      .flatMap((e) =>
        e?.type === "leg"
          ? [`${placeName(e.from)} → ${placeName(e.to)} ${e.mode}`]
          : [],
      );
    sm2b = legs.length ? `yes; ${legs.join(", ")}` : "yes";
  } else if (answers.sm2b === "no") sm2b = "no";
  else if (answers.sm2b === "dontKnow") sm2b = "don't know (= no)";
  const q3 = q3Text(answers);
  return {
    "Q1 goal understood": q1,
    "SM-2b (word for word)": sm2b,
    "Q3 confusing": q3,
    "Q4 play again (1–5)": answers.q4 === undefined ? "" : String(answers.q4),
  };
}

/** The facilitator columns, from the sheet (empty without one). */
function sheetColumns(record: PlaytestRecord, sheet: PlaytestSheet | null) {
  if (!sheet) {
    return {
      "Finished?": "",
      "Help given": "",
      "Finished without help?": "",
      "Where it stopped": "",
      "Actions not allowed": "",
    };
  }
  const done = finished(record);
  const notes = sheet.notes ?? {};
  const help =
    sheet.help === "none"
      ? "none"
      : sheet.help === "given"
        ? withNote(
            (sheet.helpGiven ?? [])
              .map((h) => `${HELP_TEXT[h.kind]} (${SCREEN_TEXT[h.screen]})`)
              .join("; ") || "given",
            notes.help,
          )
        : "";
  let stopped = "";
  if (!done) {
    const reason = sheet.stopReason ?? record.stoppedEarly;
    const parts = [
      sheet.stoppedAt ? SCREEN_TEXT[sheet.stoppedAt] : "",
      reason ? STOP_REASON_TEXT[reason] : "",
    ].filter(Boolean);
    stopped = withNote(parts.join(", "), notes.stopped);
  }
  const verdicts = new Map(
    (sheet.notAllowed ?? []).map((n) => [n.event, n.reasonEnough]),
  );
  const rejected = record.events.flatMap((e, i) => {
    if (e.type !== "rejected") return [];
    const enough = verdicts.get(i);
    const verdict =
      enough === undefined
        ? ""
        : enough
          ? ": reason enough"
          : ": reason not enough";
    return [`${e.code}${verdict}`];
  });
  return {
    "Finished?": done ? "yes" : "no",
    "Help given": help,
    "Finished without help?":
      sheet.help === undefined
        ? ""
        : done && sheet.help === "none"
          ? "yes"
          : "no",
    "Where it stopped": stopped,
    "Actions not allowed": withNote(
      rejected.join("; ") || "none recorded",
      notes.notAllowed,
    ),
  };
}

/**
 * One row for the Players table. The game facts and the answers come from
 * the record (or the paper answers on the sheet); the facilitator's columns
 * come from the sheet and stay empty without one (Thomas's clarification 1:
 * the record is a check, not the source). The phone used (own or
 * facilitator's) is noted with the phone kind (Thomas's clarification 2).
 */
export function playersRow(
  record: PlaytestRecord,
  placeName: (id: string) => string,
  sheet: PlaytestSheet | null = null,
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
    ...sheetColumns(record, sheet),
    Outcome: outcomeText(record.result),
    "Stamps · days used · money left": numbers,
    "Transport per leg": transportText(record, placeName),
    ...answerColumns(record, mergedAnswers(record, sheet).answers, placeName),
  };
  return `| ${PLAYERS_COLUMNS.map((c) => cell(values[c])).join(" | ")} |`;
}
