// Story 4.6 part 2 (spec-4-6-digital-playtest): the strict schemas of the
// answers and the sheet, their size limits, and the merged Players row.
import { describe, expect, it } from "vitest";
import {
  MAX_EVENTS,
  MAX_RECORD_BYTES,
  MAX_SHEET_BYTES,
  mergedAnswers,
  parseRecord,
  parseSheet,
  PLAYERS_COLUMNS,
  playersRow,
  q3Text,
  SCREENS,
  type PlaytestEvent,
  type PlaytestRecord,
  type PlaytestSheet,
} from "../../src/playtest/record";

const ID = "0123456789abcdef0123456789abcdef";
const T = "2026-12-03T10:05:00.000Z";
const leg = (
  from: string,
  to: string,
  mode: "bus" | "plane",
): PlaytestEvent => ({
  type: "leg",
  t: 10,
  from,
  to,
  mode,
  price: 70,
  days: 1,
});
const RECORD: PlaytestRecord = {
  version: 1,
  sessionId: ID,
  player: "P2",
  device: "own",
  phone: "Android",
  browser: "Chrome",
  commit: "abc1234",
  startedAt: "2026-12-03T10:00:00.000Z",
  consentAt: "2026-12-03T10:00:20.000Z",
  seenBefore: false,
  journeyStartedAt: "2026-12-03T10:01:00.000Z",
  endedAt: T,
  reloads: 0,
  events: [
    leg("home", "copenhagen", "bus"),
    { type: "rejected", t: 12, code: "NOT_ENOUGH_MONEY" },
    leg("copenhagen", "home", "plane"),
  ],
  result: {
    outcome: "goalNotReached",
    stamps: 0,
    daysUsed: 3,
    moneyLeft: 1200,
  },
};
const SHEET: PlaytestSheet = { version: 1, sessionId: ID, updatedAt: T };
const names = (id: string) =>
  ({ home: "Bergen", copenhagen: "Copenhagen" })[id] ?? id;
const cells = (row: string) =>
  row
    .trim()
    .replace(/^\||\|$/g, "")
    .split("|")
    .map((c) => c.trim());
const at = (row: string, column: (typeof PLAYERS_COLUMNS)[number]) =>
  cells(row)[PLAYERS_COLUMNS.indexOf(column)];

describe("Story 4.6 part 2 answers schema", () => {
  it("accepts a full set of answers", () => {
    expect(
      parseRecord({
        ...RECORD,
        answers: {
          q1: "Samle stempler og komme hjem",
          sm2b: "yes",
          sm2bLegs: [0, 2],
          q3Open: "Det var vanskelig å finne kartet",
          q3: ["map", "other"],
          q3Other: "Kartet var lite",
          q4: 4,
          doneAt: T,
        },
      }),
    ).not.toBeNull();
  });

  it("refuses text over 200 characters, a new line, and unknown fields", () => {
    const with_ = (answers: object) => parseRecord({ ...RECORD, answers });
    expect(with_({ q1: "x".repeat(200) })).not.toBeNull();
    expect(with_({ q1: "x".repeat(201) })).toBeNull();
    expect(with_({ q1: "line\nbreak" })).toBeNull();
    expect(with_({ q3: ["other"], q3Other: "y".repeat(201) })).toBeNull();
    expect(with_({ name: "Testname" })).toBeNull();
    expect(with_({ q4: 6 })).toBeNull();
    expect(with_({ q4: 0 })).toBeNull();
  });

  it("keeps the rules of the screens: Q1, Q3 and the SM-2b legs", () => {
    const with_ = (answers: object) => parseRecord({ ...RECORD, answers });
    expect(with_({ q1: "x", q1DontKnow: true })).toBeNull();
    expect(with_({ q3: ["nothing", "map"] })).toBeNull();
    expect(with_({ q3: [] })).toBeNull();
    expect(with_({ q3: ["map"], q3Other: "x" })).toBeNull();
    // Q3a before Q3b: the open answer alone is fine, ticks need it first.
    expect(with_({ q3Open: "nei" })).not.toBeNull();
    expect(with_({ q3: ["map"] })).toBeNull();
    expect(with_({ q3Open: "kartet", q3: ["map"] })).not.toBeNull();
    expect(with_({ q3Open: "" })).toBeNull();
    expect(with_({ q3Open: "x".repeat(201) })).toBeNull();
    expect(with_({ q3Open: "line\nbreak" })).toBeNull();
    // Legs only after yes, and only indices of leg events.
    expect(with_({ sm2b: "no", sm2bLegs: [0] })).toBeNull();
    expect(with_({ sm2b: "yes", sm2bLegs: [1] })).toBeNull();
    expect(with_({ sm2b: "yes", sm2bLegs: [9] })).toBeNull();
    expect(with_({ sm2b: "yes", sm2bLegs: [2] })).not.toBeNull();
  });

  it("a record at the event limit with the longest answers is under MAX_RECORD_BYTES", () => {
    const events = Array.from(
      { length: MAX_EVENTS },
      (_, i): PlaytestEvent => ({
        type: "leg",
        t: 36000 + i,
        from: "x".repeat(40),
        to: "x".repeat(40),
        mode: "unknown",
        price: 10000,
        days: 10,
      }),
    );
    const record = {
      ...RECORD,
      sessionId: ID + ID,
      events,
      stoppedEarly: "noProgress3",
      answers: {
        q1: '"'.repeat(200),
        sm2b: "yes",
        sm2bLegs: events.map((_, i) => i),
        q3Open: '"'.repeat(200),
        q3: ["map", "travelChoice", "money", "days", "cityDay", "other"],
        q3Other: "\\".repeat(200),
        q4: 5,
        doneAt: T,
      },
    };
    expect(parseRecord(record)).not.toBeNull();
    expect(
      new TextEncoder().encode(JSON.stringify(record)).length,
    ).toBeLessThan(MAX_RECORD_BYTES);
  });
});

describe("Story 4.6 part 2 sheet schema", () => {
  it("is strict: unknown fields, names or long notes are refused", () => {
    expect(parseSheet(SHEET)).not.toBeNull();
    expect(parseSheet({ ...SHEET, name: "Testname" })).toBeNull();
    expect(
      parseSheet({ ...SHEET, notes: { other: "x".repeat(201) } }),
    ).toBeNull();
    expect(parseSheet({ ...SHEET, notes: { player: "x" } })).toBeNull();
    expect(parseSheet({ ...SHEET, help: "maybe" })).toBeNull();
    expect(parseSheet({ ...SHEET, sessionId: "../x" })).toBeNull();
  });

  it("a sheet with every field at its largest is under MAX_SHEET_BYTES", () => {
    const note = '"'.repeat(200);
    const sheet = {
      ...SHEET,
      recordMatches: false,
      valid: "discarded",
      discardReason: "toolingNoPaper",
      help: "given",
      helpGiven: Array.from({ length: 20 }, () => ({
        kind: "readAloud",
        screen: "cantContinue",
      })),
      helpOutside: true,
      stoppedAt: "cantContinue",
      stopReason: "noProgress3",
      notAllowed: Array.from({ length: MAX_EVENTS }, (_, i) => ({
        event: i + 10000,
        reasonEnough: false,
      })),
      hesitation: [...SCREENS],
      bugs: [...SCREENS],
      notes: Object.fromEntries(
        [
          "difference",
          "discard",
          "help",
          "stopped",
          "notAllowed",
          "hesitation",
          "bugs",
          "other",
        ].map((k) => [k, note]),
      ),
      paperAnswers: {
        q1: note,
        sm2b: "yes",
        sm2bLegs: Array.from({ length: MAX_EVENTS }, (_, i) => i + 10000),
        q3: ["map", "travelChoice", "money", "days", "other"],
        q3Other: note,
        q4: 5,
      },
    };
    expect(parseSheet(sheet)).not.toBeNull();
    expect(new TextEncoder().encode(JSON.stringify(sheet)).length).toBeLessThan(
      MAX_SHEET_BYTES,
    );
  });
});

describe("Story 4.6 part 2 merged Players row", () => {
  it("fills every column from the record, the phone answers and the sheet", () => {
    const record: PlaytestRecord = {
      ...RECORD,
      answers: {
        q1: "Samle stempler",
        sm2b: "yes",
        sm2bLegs: [2],
        q3Open: "det var vanskelig å finne kartet",
        q3: ["map", "other"],
        q3Other: "Knappen",
        q4: 4,
        doneAt: T,
      },
    };
    const sheet: PlaytestSheet = {
      ...SHEET,
      valid: "yes",
      help: "none",
      notAllowed: [{ event: 1, reasonEnough: true }],
    };
    const row = playersRow(record, names, sheet);
    expect(cells(row)).toHaveLength(PLAYERS_COLUMNS.length);
    expect(at(row, "Finished?")).toBe("yes");
    expect(at(row, "Help given")).toBe("none");
    expect(at(row, "Finished without help?")).toBe("yes");
    expect(at(row, "Where it stopped")).toBe("");
    expect(at(row, "Actions not allowed")).toBe(
      "NOT_ENOUGH_MONEY: reason enough",
    );
    expect(at(row, "Q1 goal understood")).toBe("«Samle stempler»");
    expect(at(row, "SM-2b (word for word)")).toBe(
      "yes; Copenhagen → Bergen plane",
    );
    // The open answer first, word for word, then the categories.
    expect(at(row, "Q3 confusing")).toBe(
      "«det var vanskelig å finne kartet» — the map, other: «Knappen»",
    );
    expect(parseRecord(record)).not.toBeNull();
    expect(at(row, "Q4 play again (1–5)")).toBe("4");
  });

  it("a stopped session: not finished, the stop reason and screen", () => {
    const record: PlaytestRecord = {
      ...RECORD,
      result: undefined,
      stoppedEarly: "noProgress3",
      answers: {
        q1DontKnow: true,
        sm2b: "dontKnow",
        q3Open: "nei",
        q3: ["nothing"],
        q4: 1,
        doneAt: T,
      },
    };
    const row = playersRow(record, names, {
      ...SHEET,
      help: "given",
      helpGiven: [{ kind: "pointed", screen: "route" }],
      stoppedAt: "route",
    });
    expect(at(row, "Finished?")).toBe("no");
    expect(at(row, "Help given")).toBe("pointed (Route sheet)");
    expect(at(row, "Finished without help?")).toBe("no");
    expect(at(row, "Where it stopped")).toBe(
      "Route sheet, 3 minutes without progress",
    );
    expect(at(row, "Q1 goal understood")).toBe("don't know (not understood)");
    expect(at(row, "SM-2b (word for word)")).toBe("don't know (= no)");
    expect(at(row, "Q3 confusing")).toBe("«nei» — nothing");
  });

  it("Q3 without an open answer (paper) prints only the categories", () => {
    expect(q3Text({ q3: ["map", "other"], q3Other: "Knappen" })).toBe(
      "the map, other: «Knappen»",
    );
    expect(q3Text({ q3Open: "kartet" })).toBe("«kartet»");
    expect(q3Text({ q3Open: "kartet", q3: ["map"] }, "label")).toBe(
      "«kartet» — Kartet",
    );
    expect(q3Text({})).toBe("");
  });

  it("paper answers fill only what the phone lacks, and the source says so", () => {
    const record: PlaytestRecord = {
      ...RECORD,
      answers: { q1: "Komme hjem" },
    };
    const sheet: PlaytestSheet = {
      ...SHEET,
      paperAnswers: { q1: "ignored", sm2b: "no", q3: ["days"], q4: 2 },
    };
    const { answers, source } = mergedAnswers(record, sheet);
    expect(answers).toEqual({
      q1: "Komme hjem",
      sm2b: "no",
      q3: ["days"],
      q4: 2,
    });
    expect(source).toBe("phone + paper");
    expect(mergedAnswers({ ...RECORD }, sheet).source).toBe("paper");
    expect(mergedAnswers(record, null).source).toBe("phone");
    expect(mergedAnswers({ ...RECORD }, null).source).toBe("none");
  });

  it("a fault between Q3a and Q3b: the phone's open answer, the paper's ticks", () => {
    const record: PlaytestRecord = {
      ...RECORD,
      answers: { q1: "Komme hjem", sm2b: "no", q3Open: "kartet" },
    };
    const sheet: PlaytestSheet = {
      ...SHEET,
      paperAnswers: { q3: ["map"], q4: 3 },
    };
    const { answers, source } = mergedAnswers(record, sheet);
    expect(answers).toEqual({
      q1: "Komme hjem",
      sm2b: "no",
      q3Open: "kartet",
      q3: ["map"],
      q4: 3,
    });
    expect(source).toBe("phone + paper");
    expect(at(playersRow(record, names, sheet), "Q3 confusing")).toBe(
      "«kartet» — the map",
    );
  });
});
