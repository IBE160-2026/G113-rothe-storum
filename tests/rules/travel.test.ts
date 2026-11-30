// FR-4 FR-6 FR-7 FR-9 travel and route queries: every row of the I/O matrix in
// .docs/implementation-artifacts/spec-1-4-travel-and-route-queries.md.
// Inputs are deep-frozen and compared with a structuredClone taken before the
// call (see ./helpers.ts).
import { describe, expect, it } from "vitest";
import { loadContent } from "../../src/content/load";
import { apply, startJourney, travel } from "../../src/rules/apply";
import {
  daysRemaining,
  routesFrom,
  travelPreview,
} from "../../src/rules/queries";
import { shortestDaysHome } from "../../src/rules/travel";
import type {
  Content,
  GameState,
  RouteView,
  TransportMode,
  TravelPreview,
} from "../../src/rules/types";
import { applyFrozen, deepFreeze, smallContent, started } from "./helpers";

/** A fresh journey with some fields overridden, as a frozen state. */
function stateWith(content: Content, patch: Partial<GameState>): GameState {
  const fresh = started(apply(null, startJourney({ name: "Ada" }), content));
  return deepFreeze({ ...fresh, ...patch });
}

/** Runs routesFrom on frozen inputs and asserts that neither input changed. */
function routesFrozen(state: GameState, content: Content): RouteView[] {
  const before = structuredClone({ state, content });
  const views = routesFrom(deepFreeze(state), content);
  expect({ state, content }).toEqual(before);
  return views;
}

function option(views: RouteView[], to: string, mode: TransportMode) {
  const found = views
    .find((v) => v.to === to)
    ?.options.find((o) => o.mode === mode);
  if (found === undefined) throw new Error(`no option ${to} by ${mode}`);
  return found;
}

describe("FR-4 FR-6 FR-7 FR-9 travel", () => {
  describe("route query", () => {
    it("lists Copenhagen's routes from the real content", () => {
      const content = deepFreeze(loadContent());
      const state = stateWith(content, {
        position: "copenhagen",
        money: 500,
        daysUsed: 10,
      });
      const views = routesFrozen(state, content);
      expect(views.map((v) => v.to)).toEqual([
        "home",
        "paris",
        "london",
        "istanbul",
      ]);
      expect(views.map((v) => v.options.map((o) => o.mode))).toEqual([
        ["plane", "train", "bus"],
        ["plane", "train", "bus"],
        ["plane"],
        ["plane"],
      ]);
      expect(option(views, "home", "bus")).toEqual({
        mode: "bus",
        price: 70,
        days: 2,
        arrivalDay: 12,
        available: true,
        reason: null,
        homeUnreachable: false,
      });
      for (const o of views.flatMap((v) => v.options)) {
        expect(o.arrivalDay).toBe(10 + o.days);
        expect(o.available).toBe(true);
        expect(o.reason).toBeNull();
        expect(o.homeUnreachable).toBe(false);
      }
    });

    it("lists the fixture's routes from alpha in content order", () => {
      const content = smallContent();
      const views = routesFrozen(
        stateWith(content, { position: "alpha" }),
        content,
      );
      expect(views).toEqual([
        {
          to: "home",
          options: [
            {
              mode: "plane",
              price: 100,
              days: 1,
              arrivalDay: 1,
              available: true,
              reason: null,
              homeUnreachable: false,
            },
            {
              mode: "bus",
              price: 40,
              days: 2,
              arrivalDay: 2,
              available: true,
              reason: null,
              homeUnreachable: false,
            },
          ],
        },
        {
          to: "beta-town",
          options: [
            {
              mode: "train",
              price: 80,
              days: 1,
              arrivalDay: 1,
              available: true,
              reason: null,
              homeUnreachable: false,
            },
          ],
        },
      ]);
    });
  });

  describe("travel", () => {
    it("travels home to alpha by bus", () => {
      const content = smallContent();
      const state = stateWith(content, {});
      const result = applyFrozen(
        state,
        travel({ to: "alpha", mode: "bus" }),
        content,
      );
      expect(result).toEqual({
        ok: true,
        state: {
          ...state,
          money: 460,
          daysUsed: 2,
          position: "alpha",
          outcome: null,
        },
      });
    });

    it("leaves stamps, album, cityDays and calledHome unchanged", () => {
      const content = smallContent();
      const state = stateWith(content, {
        stamps: [{ id: "alpha", day: 1 }],
        album: [{ id: "alpha-sight", day: 1 }],
        cityDays: { alpha: 1 },
        calledHome: true,
      });
      const next = started(
        applyFrozen(state, travel({ to: "alpha", mode: "plane" }), content),
      );
      expect(next.stamps).toEqual(state.stamps);
      expect(next.album).toEqual(state.album);
      expect(next.cityDays).toEqual(state.cityDays);
      expect(next.calledHome).toBe(true);
    });

    it("allows money equal to the price", () => {
      const content = smallContent();
      const state = stateWith(content, { money: 100 });
      expect(
        option(routesFrozen(state, content), "alpha", "plane").available,
      ).toBe(true);
      const next = started(
        applyFrozen(state, travel({ to: "alpha", mode: "plane" }), content),
      );
      expect(next.money).toBe(0);
    });

    it("allows days equal to the days remaining", () => {
      const content = smallContent();
      const state = stateWith(content, { daysUsed: 8 });
      expect(daysRemaining(state, content)).toBe(2);
      expect(
        option(routesFrozen(state, content), "alpha", "bus").available,
      ).toBe(true);
      const next = started(
        applyFrozen(state, travel({ to: "alpha", mode: "bus" }), content),
      );
      expect(next.daysUsed).toBe(10);
      expect(daysRemaining(next, content)).toBe(0);
    });
  });

  describe("rejected", () => {
    it.each([
      {
        name: "too expensive",
        patch: { money: 99 },
        mode: "plane" as const,
        reason: "NOT_ENOUGH_MONEY",
      },
      {
        name: "too long",
        patch: { daysUsed: 9 },
        mode: "bus" as const,
        reason: "NOT_ENOUGH_DAYS",
      },
      {
        name: "both too expensive and too long",
        patch: { money: 39, daysUsed: 9 },
        mode: "bus" as const,
        reason: "NOT_ENOUGH_MONEY",
      },
    ])("$name: $reason in query and apply", ({ patch, mode, reason }) => {
      const content = smallContent();
      const state = stateWith(content, patch);
      const o = option(routesFrozen(state, content), "alpha", mode);
      expect(o.available).toBe(false);
      expect(o.reason).toBe(reason);
      expect(
        applyFrozen(state, travel({ to: "alpha", mode }), content),
      ).toEqual({ ok: false, reason });
    });

    it.each([
      { position: "home", to: "beta-town", mode: "train" as const },
      { position: "alpha", to: "home", mode: "train" as const },
      { position: "home", to: "nowhere", mode: "plane" as const },
      { position: "home", to: "home", mode: "plane" as const },
    ])("$position → $to by $mode: NO_ROUTE", ({ position, to, mode }) => {
      const content = smallContent();
      const state = stateWith(content, { position });
      expect(applyFrozen(state, travel({ to, mode }), content)).toEqual({
        ok: false,
        reason: "NO_ROUTE",
      });
    });

    it("rejects travel with no journey", () => {
      expect(
        applyFrozen(
          null,
          travel({ to: "alpha", mode: "plane" }),
          smallContent(),
        ),
      ).toEqual({ ok: false, reason: "NO_JOURNEY" });
    });

    it("rejects everything but startJourney after the journey ended", () => {
      const content = smallContent();
      const state = stateWith(content, { outcome: "goalNotReached" });
      expect(
        applyFrozen(state, travel({ to: "alpha", mode: "plane" }), content),
      ).toEqual({ ok: false, reason: "JOURNEY_ENDED" });
      // JOURNEY_ENDED comes before NO_ROUTE.
      expect(
        applyFrozen(state, travel({ to: "nowhere", mode: "bus" }), content),
      ).toEqual({ ok: false, reason: "JOURNEY_ENDED" });
      const options = routesFrozen(state, content).flatMap((v) => v.options);
      expect(options).toHaveLength(2);
      for (const o of options) {
        expect(o.available).toBe(false);
        expect(o.reason).toBe("JOURNEY_ENDED");
      }
      const restarted = started(
        applyFrozen(state, startJourney({ name: "Bo" }), content),
      );
      expect(restarted.outcome).toBeNull();
      expect(restarted.position).toBe("home");
    });
  });

  describe("home-unreachable warning", () => {
    it("warns but stays available when home is out of reach after travel", () => {
      const content = smallContent();
      const state = stateWith(content, { position: "alpha", daysUsed: 8 });
      expect(shortestDaysHome("beta-town", content)).toBe(2);
      const o = option(routesFrozen(state, content), "beta-town", "train");
      expect(o).toMatchObject({ available: true, homeUnreachable: true });
      expect(
        applyFrozen(state, travel({ to: "beta-town", mode: "train" }), content)
          .ok,
      ).toBe(true);
    });

    it("never warns for travel home", () => {
      const content = smallContent();
      const state = stateWith(content, { position: "alpha", daysUsed: 8 });
      const views = routesFrozen(state, content);
      expect(option(views, "home", "plane")).toMatchObject({
        available: true,
        homeUnreachable: false,
      });
      expect(option(views, "home", "bus").homeUnreachable).toBe(false);
    });

    it("does not warn when the fastest way home just fits", () => {
      const content = smallContent();
      // beta-town on day 8, then 2 days home (train 1 + plane 1) = day 10.
      const state = stateWith(content, { position: "alpha", daysUsed: 7 });
      expect(
        option(routesFrozen(state, content), "beta-town", "train")
          .homeUnreachable,
      ).toBe(false);
    });

    it("uses the fewest days per route, ignoring money", () => {
      const content = smallContent();
      // Money for nothing: the warning still uses the plane's 1 day.
      const state = stateWith(content, {
        position: "alpha",
        daysUsed: 7,
        money: 80,
      });
      expect(
        option(routesFrozen(state, content), "beta-town", "train")
          .homeUnreachable,
      ).toBe(false);
    });

    it("treats no path home as unreachable", () => {
      const raw = smallContent();
      const content = deepFreeze({
        ...raw,
        routes: raw.routes.filter((r) => r.between.includes("beta-town")),
      });
      expect(shortestDaysHome("beta-town", content)).toBe(Infinity);
      const state = stateWith(content, { position: "alpha" });
      expect(
        option(routesFrozen(state, content), "beta-town", "train"),
      ).toMatchObject({ available: true, homeUnreachable: true });
    });

    it("uses each route's fastest mode and the true shortest path", () => {
      const raw = smallContent();
      // The slow mode is listed first, and a slow direct route home is listed
      // before the faster path via alpha.
      const content = deepFreeze({
        ...raw,
        routes: [
          {
            between: ["home", "alpha"] as [string, string],
            modes: [
              { mode: "bus" as const, price: 40, days: 3 },
              { mode: "plane" as const, price: 100, days: 1 },
            ],
          },
          {
            between: ["home", "beta-town"] as [string, string],
            modes: [{ mode: "bus" as const, price: 30, days: 5 }],
          },
          {
            between: ["alpha", "beta-town"] as [string, string],
            modes: [{ mode: "train" as const, price: 80, days: 1 }],
          },
        ],
      });
      expect(shortestDaysHome("alpha", content)).toBe(1);
      expect(shortestDaysHome("beta-town", content)).toBe(2);
      // alpha on day 7 → beta-town on day 8; 2 days home just fit.
      const fits = stateWith(content, { position: "alpha", daysUsed: 7 });
      expect(
        option(routesFrozen(fits, content), "beta-town", "train")
          .homeUnreachable,
      ).toBe(false);
      const late = stateWith(content, { position: "alpha", daysUsed: 8 });
      expect(
        option(routesFrozen(late, content), "beta-town", "train")
          .homeUnreachable,
      ).toBe(true);
    });

    it("finds the shortest path home in the real content", () => {
      const content = deepFreeze(loadContent());
      expect(shortestDaysHome("home", content)).toBe(0);
      expect(shortestDaysHome("copenhagen", content)).toBe(1);
      expect(shortestDaysHome("sydney", content)).toBe(2);
    });
  });

  describe("arriving home", () => {
    it("ends the journey with goalNotReached and 0 stamps", () => {
      const content = smallContent();
      const state = stateWith(content, { position: "alpha", daysUsed: 3 });
      const next = started(
        applyFrozen(state, travel({ to: "home", mode: "plane" }), content),
      );
      expect(next).toMatchObject({
        position: "home",
        money: 400,
        daysUsed: 4,
        outcome: "goalNotReached",
        failReason: null,
      });
    });

    it("ends the journey with goalReached when stamps meet the goal", () => {
      const content = smallContent();
      const state = stateWith(content, {
        position: "alpha",
        daysUsed: 8,
        stamps: [
          { id: "alpha", day: 2 },
          { id: "beta-town", day: 5 },
        ],
      });
      expect(content.config.goalStamps).toBe(2);
      const next = started(
        applyFrozen(state, travel({ to: "home", mode: "bus" }), content),
      );
      expect(next).toMatchObject({
        position: "home",
        daysUsed: 10,
        outcome: "goalReached",
        failReason: null,
      });
    });

    it("ends the journey with goalNotReached one stamp short of the goal", () => {
      const content = smallContent();
      const state = stateWith(content, {
        position: "alpha",
        daysUsed: 8,
        stamps: [{ id: "alpha", day: 2 }],
      });
      expect(content.config.goalStamps).toBe(2);
      const next = started(
        applyFrozen(state, travel({ to: "home", mode: "bus" }), content),
      );
      expect(next).toMatchObject({
        position: "home",
        daysUsed: 10,
        outcome: "goalNotReached",
        failReason: null,
      });
    });

    it("rejects further travel after arriving home", () => {
      const content = smallContent();
      const home = started(
        apply(
          stateWith(content, { position: "alpha" }),
          travel({ to: "home", mode: "plane" }),
          content,
        ),
      );
      expect(
        applyFrozen(home, travel({ to: "alpha", mode: "plane" }), content),
      ).toEqual({ ok: false, reason: "JOURNEY_ENDED" });
    });
  });

  describe("query and apply agree (AD-3)", () => {
    const small = smallContent();
    const real = deepFreeze(loadContent());
    const places = (content: Content) => [
      content.home.id,
      ...content.destinations.map((d) => d.id),
    ];
    const cases = [small, real].flatMap((content) =>
      places(content).flatMap((position) =>
        [0, 40, 99, 100, 250, 1500].flatMap((money) =>
          [0, 7, 8, 9, 10, 28, 29, 30].flatMap((daysUsed) =>
            [null, "goalNotReached" as const].map((outcome) => ({
              content,
              state: stateWith(content, { position, money, daysUsed, outcome }),
            })),
          ),
        ),
      ),
    );

    it("gives the same reason for every option, and accepts every available one", () => {
      let checked = 0;
      for (const { content, state } of cases) {
        for (const view of routesFrom(state, content)) {
          for (const o of view.options) {
            const result = apply(
              state,
              travel({ to: view.to, mode: o.mode }),
              content,
            );
            if (o.available) {
              expect(o.reason).toBeNull();
              expect(result.ok).toBe(true);
            } else {
              expect(result).toEqual({ ok: false, reason: o.reason });
              // Warning and unavailable rows are exclusive.
              expect(o.homeUnreachable).toBe(false);
            }
            checked++;
          }
        }
      }
      expect(checked).toBeGreaterThan(1000);
    });
  });

  describe("travel preview (#71, AD-3)", () => {
    /** Runs travelPreview on frozen inputs and asserts neither input changed. */
    function previewFrozen(
      state: GameState,
      to: string,
      mode: TransportMode,
      content: Content,
    ): TravelPreview {
      const before = structuredClone({ state, content });
      const preview = travelPreview(deepFreeze(state), to, mode, content);
      expect({ state, content }).toEqual(before);
      return preview;
    }

    it("shows money, days and stamps after a trip that goes on", () => {
      const content = smallContent();
      const state = stateWith(content, {
        position: "home",
        money: 500,
        daysUsed: 2,
        stamps: [{ id: "alpha", day: 1 }],
      });
      // Home → alpha by bus is €40 and 2 days in valid-small.json.
      expect(previewFrozen(state, "alpha", "bus", content)).toEqual({
        ok: true,
        reason: null,
        moneyAfter: 460,
        daysUsedAfter: 4,
        stampsAfter: 1,
        outcome: null,
        failReason: null,
      });
    });

    it("shows goalReached for a trip home with enough stamps", () => {
      const content = smallContent();
      const state = stateWith(content, {
        position: "alpha",
        daysUsed: 8,
        stamps: [
          { id: "alpha", day: 2 },
          { id: "beta-town", day: 5 },
        ],
      });
      expect(content.config.goalStamps).toBe(2);
      expect(previewFrozen(state, "home", "bus", content)).toMatchObject({
        ok: true,
        daysUsedAfter: 10,
        stampsAfter: 2,
        outcome: "goalReached",
        failReason: null,
      });
    });

    it("shows goalNotReached for a trip home one stamp short", () => {
      const content = smallContent();
      const state = stateWith(content, {
        position: "alpha",
        daysUsed: 8,
        stamps: [{ id: "alpha", day: 2 }],
      });
      expect(previewFrozen(state, "home", "bus", content)).toMatchObject({
        ok: true,
        stampsAfter: 1,
        outcome: "goalNotReached",
        failReason: null,
      });
    });

    it.each([
      {
        name: "too little money",
        patch: { position: "home", money: 0 },
        to: "alpha",
        reason: "NOT_ENOUGH_MONEY",
      },
      {
        name: "too few days",
        patch: { position: "home", daysUsed: 30 },
        to: "alpha",
        reason: "NOT_ENOUGH_DAYS",
      },
      {
        name: "no route",
        patch: { position: "home" },
        to: "home",
        reason: "NO_ROUTE",
      },
      {
        name: "an ended journey",
        patch: { position: "alpha", outcome: "goalNotReached" as const },
        to: "home",
        reason: "JOURNEY_ENDED",
      },
    ])(
      "rejects a trip with $name: $reason, values unchanged, no outcome",
      ({ patch, to, reason }) => {
        const content = smallContent();
        const state = stateWith(content, {
          ...patch,
          stamps: [{ id: "alpha", day: 1 }],
        });
        expect(previewFrozen(state, to, "bus", content)).toEqual({
          ok: false,
          reason,
          moneyAfter: state.money,
          daysUsedAfter: state.daysUsed,
          stampsAfter: 1,
          outcome: null,
          failReason: null,
        });
      },
    );

    it("agrees with apply on every trip, including every outcome and fail reason", () => {
      const small = smallContent();
      const real = deepFreeze(loadContent());
      const seen = new Set<string>();
      let checked = 0;
      for (const content of [small, real]) {
        const goal = content.config.goalStamps;
        const stampSets = [0, goal - 1, goal].map((n) =>
          content.destinations
            .slice(0, n)
            .map((d, i) => ({ id: d.id, day: i })),
        );
        const places = [
          content.home.id,
          ...content.destinations.map((d) => d.id),
        ];
        for (const position of places)
          for (const money of [0, 40, 99, 100, 250, 1500])
            for (const daysUsed of [0, 8, 9, 10, 27, 28, 29, 30])
              for (const stamps of stampSets)
                for (const outcome of [null, "goalNotReached" as const]) {
                  const state = stateWith(content, {
                    position,
                    money,
                    daysUsed,
                    stamps,
                    outcome,
                  });
                  // Depends only on the state, so once per state is enough.
                  const views = routesFrom(state, content);
                  for (const { between, modes } of content.routes)
                    for (const to of between)
                      for (const { mode } of modes) {
                        const preview = travelPreview(state, to, mode, content);
                        const result = apply(
                          state,
                          travel({ to, mode }),
                          content,
                        );
                        const after = result.ok ? result.state : state;
                        expect(preview).toEqual({
                          ok: result.ok,
                          reason: result.ok ? null : result.reason,
                          moneyAfter: after.money,
                          daysUsedAfter: after.daysUsed,
                          stampsAfter: after.stamps.length,
                          outcome: result.ok ? after.outcome : null,
                          failReason: result.ok ? after.failReason : null,
                        });
                        // Independent of the mapping above: travel never
                        // changes stamps, and only an accepted trip can end.
                        expect(preview.stampsAfter).toBe(stamps.length);
                        if (!preview.ok) expect(preview.outcome).toBeNull();
                        // The query agrees with the route view too.
                        const viewed = views
                          .find((v) => v.to === to)
                          ?.options.find((o) => o.mode === mode);
                        if (viewed !== undefined) {
                          expect(preview.ok).toBe(viewed.available);
                          if (preview.ok) {
                            expect(preview.daysUsedAfter).toBe(
                              viewed.arrivalDay,
                            );
                            expect(preview.moneyAfter).toBe(
                              money - viewed.price,
                            );
                          }
                        }
                        seen.add(
                          preview.ok
                            ? `${preview.outcome}/${preview.failReason}`
                            : `rejected/${preview.reason}`,
                        );
                        checked++;
                      }
                }
      }
      expect(checked).toBeGreaterThan(10_000);
      // The cases reach every outcome a trip can give, so the agreement above
      // is not only tested on journeys that go on.
      expect([...seen].sort()).toEqual(
        [
          "failed/outOfDays",
          "failed/stranded",
          "goalNotReached/null",
          "goalReached/null",
          "null/null",
          "rejected/JOURNEY_ENDED",
          "rejected/NOT_ENOUGH_DAYS",
          "rejected/NOT_ENOUGH_MONEY",
          "rejected/NO_ROUTE",
        ].sort(),
      );
      // Over 10,000 combinations against the real content. Before #88 it took
      // 6.3-6.7 s in CI (runs 46140599879 and 46142075142), over the default
      // 5 s, and 1.5-4.9 s locally depending on the machine. Computing the
      // route view once per state (#88) cut it by about a quarter, but keep
      // the 30 s limit: CI runners vary. The extra time only lifts the
      // limit; the test checks the same cases.
    }, 30_000);
  });

  describe("action creator", () => {
    it("builds a travel action", () => {
      expect(travel({ to: "alpha", mode: "bus" })).toEqual({
        type: "travel",
        to: "alpha",
        mode: "bus",
      });
    });
  });
});
