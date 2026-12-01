// Story 4.6 (review finding P4): the event limit and the size limit agree.
// A record at the event limit is still under the laptop's body limit, and
// repeated "not allowed" taps never push out the legs and city days.
import { describe, expect, it } from "vitest";
import {
  appendEvents,
  MAX_EVENTS,
  MAX_RECORD_BYTES,
  parseRecord,
  type PlaytestEvent,
  type PlaytestRecord,
} from "../../src/playtest/record";

const BASE: PlaytestRecord = {
  version: 1,
  sessionId: "0123456789abcdef0123456789abcdef".repeat(2),
  player: "P1",
  device: "facilitator",
  phone: "Android",
  browser: "Other",
  commit: "0123456789abcdef0123456789abcdef-dirty",
  startedAt: "2026-12-03T10:00:00.000Z",
  journeyStartedAt: "2026-12-03T10:01:00.000Z",
  endedAt: "2026-12-03T11:00:00.000Z",
  exportedAt: "2026-12-03T11:00:00.000Z",
  reloads: 99,
  events: [],
  result: {
    outcome: "failed",
    failReason: "outOfDays",
    stamps: 10,
    daysUsed: 30,
    moneyLeft: -1000,
  },
};

const longId = "x".repeat(40);
const leg = (t: number): PlaytestEvent => ({
  type: "leg",
  t,
  from: longId,
  to: longId,
  mode: "unknown",
  price: 10000,
  days: 10,
});
const rejected = (t: number): PlaytestEvent => ({
  type: "rejected",
  t,
  code: "X".repeat(40),
});

describe("Story 4.6 record limits", () => {
  it("a record of MAX_EVENTS of the longest events is under MAX_RECORD_BYTES", () => {
    const events = Array.from({ length: MAX_EVENTS }, (_, i) =>
      leg(36000 + i / 10),
    );
    const record = { ...BASE, events };
    expect(parseRecord(record)).not.toBeNull();
    expect(
      new TextEncoder().encode(JSON.stringify(record)).length,
    ).toBeLessThan(MAX_RECORD_BYTES);
  });

  it("not-allowed taps stop being recorded first; legs still fit", () => {
    let events: PlaytestEvent[] = [];
    for (let i = 0; i < 2000; i++) events = appendEvents(events, [rejected(i)]);
    expect(events.length).toBeLessThan(MAX_EVENTS);
    for (let i = 0; i < 61; i++) events = appendEvents(events, [leg(i)]);
    expect(events.filter((e) => e.type === "leg")).toHaveLength(61);
    expect(events.length).toBeLessThanOrEqual(MAX_EVENTS);
    expect(parseRecord({ ...BASE, events })).not.toBeNull();
  });

  it("never goes past MAX_EVENTS", () => {
    let events: PlaytestEvent[] = [];
    for (let i = 0; i < MAX_EVENTS + 50; i++)
      events = appendEvents(events, [leg(i)]);
    expect(events).toHaveLength(MAX_EVENTS);
  });
});
