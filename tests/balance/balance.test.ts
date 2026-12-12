// SM-3 balance over the real content (Story 4.1). An exhaustive search that
// drives the game only through `apply` from startJourney, so the rules, not a
// copy of them, decide what fits. It asserts the SM-3 thresholds, not prices:
// a price change that breaks the design fails here (SM-C2: never lower prices
// to make it pass).
//
// Search: a state is keyed by position, set of stamps and days used, and only
// the state with the most money per key is kept (more money never removes an
// option, and the album and city days follow from the stamps in each run).
// Days used rise with every move, so the keys are expanded in order of days
// used. A move is a travel by any mode, then optionally one city day at an
// unstamped destination. A city day is never repeated and the search may pass
// through a city without one (stopovers). A journey counts only when `apply`
// ends it at home, which the rules allow only within the days total.
//
// Call home is not a move: a journey counts only when it travels home (PRD
// addendum §6 model). That model is complete, because a journey ended by call
// home never reaches the goal (PRD Decision N, #66).
import { describe, expect, it } from "vitest";
import { loadContent } from "../../src/content/load";
import {
  answerQuestion,
  apply,
  spendCityDay,
  startJourney,
  travel,
} from "../../src/rules/apply";
import type { Action, Content, GameState } from "../../src/rules/types";
import { deepFreeze } from "../rules/helpers";

const EUROPE = ["copenhagen", "istanbul", "london", "paris", "rome"].join(",");

interface SearchResult {
  /** Sorted stamp sets that ended `goalReached`, with the best money left. */
  goalSets: Map<string, number>;
  /** Sorted stamp sets that arrived home with 6 or more stamps. */
  sixPlusHome: string[];
}

function stampSet(state: GameState): string {
  return state.stamps
    .map((s) => s.id)
    .sort()
    .join(",");
}

function keyOf(state: GameState): string {
  return `${state.position}|${stampSet(state)}|${String(state.daysUsed)}`;
}

/**
 * `withWork`: right after a city day at a destination with a question
 * sequence, the search also tries 1, 2 or 3 shifts with every answer right
 * (the most Work can pay). It never works on a later visit, and that loses
 * nothing: a shift costs a day and no stay, so a later shift moved to right
 * after the first city day keeps the days used, pays sooner and still meets
 * its preconditions. So the search gives the true maximum of what Work
 * allows (Story 5.1, Christian's review of #143, #148).
 */
function search(
  content: Content,
  withSights: boolean,
  withWork = false,
): SearchResult {
  const goalSets = new Map<string, number>();
  const sixPlusHome: string[] = [];
  const start = apply(null, startJourney({ name: "Balance" }), content);
  if (!start.ok) throw new Error(`startJourney rejected: ${start.reason}`);

  // buckets[daysUsed]: key → best state.
  const buckets: Map<string, GameState>[] = [];
  const keep = (state: GameState) => {
    const bucket = (buckets[state.daysUsed] ??= new Map());
    const key = keyOf(state);
    const best = bucket.get(key);
    if (best === undefined || state.money > best.money) bucket.set(key, state);
  };
  const record = (state: GameState) => {
    if (state.position !== content.home.id) return; // failed away from home
    if (state.stamps.length >= 6) sixPlusHome.push(stampSet(state));
    if (state.outcome === "goalReached") {
      const set = stampSet(state);
      goalSets.set(set, Math.max(goalSets.get(set) ?? -1, state.money));
    }
  };
  /** Keeps a running state, or records an ended one. */
  const next = (state: GameState) => {
    if (state.outcome === null) keep(state);
    else record(state);
  };

  const neighbours = (place: string) =>
    content.routes.flatMap(({ between: [a, b], modes }) =>
      a === place
        ? modes.map((m) => travel({ to: b, mode: m.mode }))
        : b === place
          ? modes.map((m) => travel({ to: a, mode: m.mode }))
          : [],
    );
  const cityDay = (place: string): Action =>
    spendCityDay({
      sightIds: withSights
        ? content.sights.filter((s) => s.destId === place).map((s) => s.id)
        : [],
    });

  keep(start.state);
  for (let day = 0; day < buckets.length; day++) {
    for (const state of buckets[day]?.values() ?? []) {
      for (const action of neighbours(state.position)) {
        const moved = apply(state, action, content);
        if (!moved.ok) continue;
        next(moved.state);
        const arrived = moved.state;
        if (
          arrived.outcome !== null ||
          arrived.stamps.some((s) => s.id === arrived.position)
        ) {
          continue;
        }
        const stayed = apply(arrived, cityDay(arrived.position), content);
        if (!stayed.ok) continue;
        next(stayed.state);
        if (!withWork) continue;
        const sequence = content.questions.find(
          (q) => q.destId === arrived.position,
        );
        let worked = stayed.state;
        for (const question of sequence?.questions ?? []) {
          if (worked.outcome !== null) break;
          const answered = apply(
            worked,
            answerQuestion({ choice: question.correct }),
            content,
          );
          if (!answered.ok) break;
          worked = answered.state;
          // After each whole shift (the shift is closed again).
          const used = worked.questionsUsed?.[worked.position] ?? 0;
          if (used % content.config.work.questionsPerShift === 0) next(worked);
        }
      }
    }
  }
  return { goalSets, sixPlusHome };
}

describe("SM-3 FR-6 FR-8 FR-11 FR-21 balance (real content)", () => {
  const content = deepFreeze(loadContent());

  it("at least 3 five-stamp sets reach the goal without sights, Europe among them", () => {
    const { goalSets, sixPlusHome } = search(content, false);
    expect(goalSets.has(EUROPE)).toBe(true);
    expect(goalSets.size).toBeGreaterThanOrEqual(3);
    expect(sixPlusHome).toEqual([]);
    for (const set of goalSets.keys()) {
      expect(set.split(",")).toHaveLength(content.config.goalStamps);
    }
  });

  it("detects a breaking price: a €200 Rome stay leaves fewer than 3 sets", () => {
    const pricey = deepFreeze({
      ...content,
      destinations: content.destinations.map((d) =>
        d.id === "rome" ? { ...d, costFactor: 4.0 } : d,
      ),
    });
    expect(search(pricey, false).goalSets.size).toBeLessThan(3);
  });

  it("detects six-stamp journeys: a €5 base stay lets one arrive home", () => {
    const cheap = deepFreeze({
      ...content,
      config: { ...content.config, baseAccommodationPrice: 5 },
    });
    expect(search(cheap, false).sixPlusHome).not.toEqual([]);
  });

  it("at least 1 set reaches the goal with a full photo album, Europe among them", () => {
    const { goalSets, sixPlusHome } = search(content, true);
    expect(goalSets.has(EUROPE)).toBe(true);
    expect(goalSets.size).toBeGreaterThanOrEqual(1);
    expect(sixPlusHome).toEqual([]);
    for (const set of goalSets.keys()) {
      expect(set.split(",")).toHaveLength(content.config.goalStamps);
    }
  });
});

/** The number of stamps in each set, highest first. */
function stampCounts(sets: Iterable<string>): number[] {
  return [...new Set([...sets].map((set) => set.split(",").length))].sort(
    (a, b) => b - a,
  );
}

// #148: Work in all eight cities on the real questions (#161, #181), every
// answer right. Measured on 2026-12-12 at €24 per answer: goal sets with 5, 6
// and 7 stamps, never 8; the cheapest 8-stamp journey costs €2,985 and is €45
// short. These cases pin that finding: if content later makes 8 reachable,
// the rank titles (FR-25, Decision U) must be looked at again. Decision (D,
// Thomas on #148): Worldbound at `config.worldboundStamps` = 7, which the
// search shows is reachable.
describe("SM-3 FR-15 FR-25 balance with Work in all eight cities (real content, #148)", () => {
  const content = deepFreeze(loadContent());
  let cached: { base: SearchResult; work: SearchResult; album: SearchResult };
  // Three exhaustive searches, run once: about 5 s alone, more under a full run.
  const searches = () =>
    (cached ??= {
      base: search(content, false),
      work: search(content, false, true),
      album: search(content, true, true),
    });

  it("every destination has a real question sequence", () => {
    const withQuestions = content.questions.map((q) => q.destId).sort();
    expect(withQuestions).toEqual(content.destinations.map((d) => d.id).sort());
  });

  it("Work keeps every goal set of the core", () => {
    const { base, work } = searches();
    for (const set of base.goalSets.keys()) {
      expect(work.goalSets.has(set)).toBe(true);
    }
  }, 60_000);

  it("7 stamps reach the goal, also with a full photo album", () => {
    const { work, album } = searches();
    expect(stampCounts(work.goalSets.keys())).toContain(7);
    expect(stampCounts(album.goalSets.keys())).toContain(7);
  }, 60_000);

  it("the Worldbound threshold (7) is a journey a player can make", () => {
    const { work } = searches();
    expect(content.config.worldboundStamps).toBe(7);
    expect(stampCounts(work.goalSets.keys())).toContain(
      content.config.worldboundStamps,
    );
  }, 60_000);

  it("8 stamps (every destination) never arrive home (#148)", () => {
    const { work, album } = searches();
    const homeCounts = stampCounts([...work.sixPlusHome, ...album.sixPlusHome]);
    expect(homeCounts).not.toContain(content.destinations.length);
    expect(stampCounts(work.goalSets.keys())).not.toContain(8);
  }, 60_000);
});
