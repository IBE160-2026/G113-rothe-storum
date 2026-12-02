// Story 4.6 (spec-4-6 → Tests): the recorder on scripted journeys with the
// real rules and content. The record's legs, stamps, days and money must
// match what the rules did (AC 3), the mode must be found from the route
// even where the same (price, days) pair exists on another route, and the
// traveller name is never in the record (AC 4).
import { describe, expect, it } from "vitest";
import { loadContent } from "../../src/content/load";
import {
  initialJourneyState,
  journeyReducer,
  type JourneyState,
} from "../../src/app/store";
import {
  diffEvents,
  legMode,
  type RecordedEvent,
} from "../../src/playtest/recorder";
import { parseRecord, type PlaytestRecord } from "../../src/playtest/record";
import type { Action } from "../../src/rules/types";

const content = loadContent();

/** Plays the actions and collects what the recorder saw. */
function play(actions: Action[]) {
  let state: JourneyState = initialJourneyState;
  const events: RecordedEvent[] = [];
  let started = 0;
  let ended = null;
  for (const action of actions) {
    const next = journeyReducer(state, action, content);
    const diff = diffEvents(state, next, content);
    if (diff.started) started++;
    events.push(...diff.events);
    if (diff.ended) ended = diff.ended;
    state = next;
  }
  return { state, events, started, ended };
}

const travel = (to: string, mode: "plane" | "train" | "bus"): Action => ({
  type: "travel",
  to,
  mode,
});
const day = (...sightIds: string[]): Action => ({
  type: "spendCityDay",
  sightIds,
});

// UJ-1 (epic-4-context, tests/e2e/journeys.spec.ts): 16 days, 5 stamps, €423.
const UJ1: Action[] = [
  { type: "startJourney", name: "Testname" },
  travel("copenhagen", "bus"),
  day(),
  travel("paris", "bus"),
  day("paris-eiffel-tower", "paris-louvre"),
  travel("london", "bus"),
  day(),
  travel("rome", "plane"),
  day(),
  travel("istanbul", "bus"),
  day(),
  travel("home", "plane"),
];

describe("Story 4.6 recorder", () => {
  it("AC 3: UJ-1 gives the legs, city days and result the rules produced", () => {
    const { state, events, started, ended } = play(UJ1);
    expect(started).toBe(1);
    const legs = events.filter((e) => e.type === "leg");
    expect(legs.map((l) => [l.from, l.to, l.mode])).toEqual([
      ["home", "copenhagen", "bus"],
      ["copenhagen", "paris", "bus"],
      ["paris", "london", "bus"],
      ["london", "rome", "plane"],
      ["rome", "istanbul", "bus"],
      ["istanbul", "home", "plane"],
    ]);
    const cityDays = events.filter((e) => e.type === "cityDay");
    expect(cityDays.map((c) => [c.at, c.sights])).toEqual([
      ["copenhagen", 0],
      ["paris", 2],
      ["london", 0],
      ["rome", 0],
      ["istanbul", 0],
    ]);
    expect(ended).toEqual({
      outcome: "goalReached",
      stamps: 5,
      daysUsed: 16,
      moneyLeft: 423,
    });
    expect(state.game?.money).toBe(423);
  });

  it("UJ-2: records call home and the journey's end at home", () => {
    // UJ-2 (tests/e2e/journeys.spec.ts): Rome with €20, then call home.
    const { events, ended } = play([
      { type: "startJourney", name: "Jonas" },
      travel("new-york", "plane"),
      day(),
      day(),
      day(),
      travel("paris", "plane"),
      day(),
      travel("london", "train"),
      day(),
      travel("rome", "plane"),
      day(),
      { type: "callHome" },
    ]);
    expect(events.filter((e) => e.type === "cityDay")).toHaveLength(6);
    expect(events.at(-1)).toEqual({ type: "callHome" });
    expect(ended?.outcome).toBe("goalNotReached");
    expect(ended?.failReason).toBeUndefined();
  });

  it("records a failed journey with its reason", () => {
    // The 30-day script in journeys.spec.ts (Ada): buses Copenhagen ↔ Paris
    // until the last bus uses the last two days, out of days in Copenhagen.
    const actions: Action[] = [
      { type: "startJourney", name: "" },
      travel("copenhagen", "bus"),
    ];
    for (let i = 0; i < 14; i++) {
      actions.push(travel(i % 2 === 0 ? "paris" : "copenhagen", "bus"));
    }
    const { ended } = play(actions);
    expect(ended).toEqual({
      outcome: "failed",
      failReason: "outOfDays",
      stamps: 0,
      daysUsed: 30,
      moneyLeft: 450,
    });
  });

  it("records a rejected action by its reason code", () => {
    const { events } = play([
      { type: "startJourney", name: "" },
      travel("copenhagen", "bus"),
      travel("sydney", "plane"),
    ]);
    expect(events.at(-1)).toEqual({ type: "rejected", code: "NO_ROUTE" });
  });

  it("guard: (price, days) is unique within each route of content/routes.json", () => {
    for (const route of content.routes) {
      const pairs = route.modes.map((m) => `${m.price}/${m.days}`);
      expect(new Set(pairs).size, route.between.join("–")).toBe(pairs.length);
    }
  });

  it("finds the mode from the route when the pair repeats on another route", () => {
    // €110 / 1 day is the train home–Copenhagen and the plane London–Paris.
    expect(legMode("home", "copenhagen", 110, 1, content)).toBe("train");
    expect(legMode("paris", "london", 110, 1, content)).toBe("plane");
    expect(legMode("home", "copenhagen", 999, 1, content)).toBe("unknown");
  });

  it("AC 4: the record never contains the traveller name", () => {
    const { events, ended } = play(UJ1);
    const record: PlaytestRecord = {
      version: 1,
      sessionId: "0123456789abcdef0123456789abcdef",
      player: "P1",
      device: "facilitator",
      phone: "iPhone",
      browser: "Safari",
      commit: "abc1234",
      startedAt: "2026-12-01T08:00:00.000Z",
      journeyStartedAt: "2026-12-01T08:00:05.000Z",
      endedAt: "2026-12-01T08:20:00.000Z",
      reloads: 0,
      events: events.map((e, i) => ({ ...e, t: i })),
      result: ended ?? undefined,
    };
    expect(parseRecord(record)).not.toBeNull();
    expect(JSON.stringify(record)).not.toContain("Testname");
    // The schema is strict: a name field is refused, not kept.
    expect(parseRecord({ ...record, travellerName: "Testname" })).toBeNull();
  });
});
