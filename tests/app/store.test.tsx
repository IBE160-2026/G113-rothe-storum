// @vitest-environment jsdom
// Journey store (Story 1.5, AD-2, AD-3): every change goes through apply();
// a rejected action keeps the game and records the reason code.
import { act, render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { ContentProvider } from "../../src/app/content";
import {
  initialJourneyState,
  journeyReducer,
  JourneyProvider,
  useJourney,
} from "../../src/app/store";
import { loadContent } from "../../src/content/load";
import { startJourney, travel } from "../../src/rules/apply";
import type { GameState } from "../../src/rules/types";

const content = loadContent();

describe("AD-2 journey store", () => {
  it("starts with no journey", () => {
    expect(initialJourneyState).toEqual({ game: null, rejection: null });
  });

  it("starts a journey through apply (FR-1)", () => {
    const next = journeyReducer(
      initialJourneyState,
      startJourney({ name: "  Ingrid  " }),
      content,
    );
    expect(next.rejection).toBeNull();
    expect(next.game).toMatchObject({
      travellerName: "Ingrid",
      position: "home",
      money: 1500,
      daysUsed: 0,
    });
  });

  it("keeps the state and records the reason when apply rejects", () => {
    const next = journeyReducer(
      initialJourneyState,
      travel({ to: "copenhagen", mode: "bus" }),
      content,
    );
    expect(next).toEqual({
      game: null,
      rejection: { reason: "NO_JOURNEY", seq: 1 },
    });
  });

  it("gives a repeated rejection a new object and a higher seq", () => {
    const first = journeyReducer(
      initialJourneyState,
      travel({ to: "copenhagen", mode: "bus" }),
      content,
    );
    const second = journeyReducer(
      first,
      travel({ to: "copenhagen", mode: "bus" }),
      content,
    );
    expect(second.rejection).toEqual({ reason: "NO_JOURNEY", seq: 2 });
    expect(second.rejection).not.toBe(first.rejection);
  });

  it("clears the reason after an accepted action", () => {
    const rejected = {
      game: null,
      rejection: { reason: "NO_JOURNEY" as const, seq: 1 },
    };
    const next = journeyReducer(rejected, startJourney({ name: "" }), content);
    expect(next.rejection).toBeNull();
    expect(next.game?.travellerName).toBe("Traveller");
  });

  it("provides state and dispatch to the tree", () => {
    let api: ReturnType<typeof useJourney> | undefined;
    function Probe() {
      api = useJourney();
      return <p>{api.state.game?.travellerName ?? "none"}</p>;
    }
    render(
      <ContentProvider>
        <JourneyProvider>
          <Probe />
        </JourneyProvider>
      </ContentProvider>,
    );
    expect(screen.getByText("none")).toBeInTheDocument();

    act(() => api?.dispatch(startJourney({ name: "Ada" })));
    expect(screen.getByText("Ada")).toBeInTheDocument();
  });

  it("keeps the context value stable across re-renders without a change", () => {
    const seen: ReturnType<typeof useJourney>[] = [];
    function Probe() {
      seen.push(useJourney());
      return null;
    }
    // A fresh element each time, so React really re-renders the providers.
    const tree = () => (
      <ContentProvider>
        <JourneyProvider>
          <Probe />
        </JourneyProvider>
      </ContentProvider>
    );
    const { rerender } = render(tree());
    rerender(tree());
    expect(seen.length).toBeGreaterThanOrEqual(2);
    expect(seen.at(-1)).toBe(seen[0]);
  });

  it("throws a clear error outside JourneyProvider", () => {
    function Probe() {
      useJourney();
      return null;
    }
    expect(() => render(<Probe />)).toThrow(
      "useJourney() must be used inside <JourneyProvider>",
    );
  });
});

describe("FR-20 restore and commit (Story 6.1)", () => {
  const started = journeyReducer(
    initialJourneyState,
    startJourney({ name: "Ada" }),
    content,
  );
  const saved: GameState = {
    ...(started.game as GameState),
    position: "copenhagen",
    money: 1430,
    daysUsed: 2,
  };

  it("restore replaces the game and clears the rejection, without apply", () => {
    const rejected = journeyReducer(
      started,
      travel({ to: "tokyo", mode: "bus" }),
      content,
    );
    expect(rejected.rejection).not.toBeNull();
    const next = journeyReducer(
      rejected,
      { type: "restore", game: saved },
      content,
    );
    expect(next).toEqual({ game: saved, rejection: null });
    expect(next.game).toBe(saved);
  });

  function renderWithCommit(onCommit?: (game: GameState) => void) {
    let api: ReturnType<typeof useJourney> | undefined;
    function Probe() {
      api = useJourney();
      return null;
    }
    render(
      <ContentProvider>
        <JourneyProvider onCommit={onCommit}>
          <Probe />
        </JourneyProvider>
      </ContentProvider>,
    );
    return () => {
      if (!api) throw new Error("no store");
      return api;
    };
  }

  it("calls onCommit after accepted actions only, never for a rejection or a restore", () => {
    const commits: GameState[] = [];
    const store = renderWithCommit((game) => commits.push(game));
    expect(commits).toEqual([]);

    act(() => store().dispatch(startJourney({ name: "Ada" })));
    expect(commits).toHaveLength(1);
    expect(commits[0]).toBe(store().state.game);

    act(() => store().dispatch(travel({ to: "tokyo", mode: "bus" })));
    expect(store().state.rejection).not.toBeNull();
    expect(commits).toHaveLength(1);

    act(() => store().dispatch({ type: "restore", game: saved }));
    expect(store().state.game).toBe(saved);
    expect(commits).toHaveLength(1);

    act(() => store().dispatch(travel({ to: "home", mode: "bus" })));
    expect(commits).toHaveLength(2);
    expect(commits[1]).toMatchObject({ position: "home", daysUsed: 4 });
  });

  it("works with no onCommit (the playtest build saves nothing)", () => {
    const store = renderWithCommit();
    act(() => store().dispatch(startJourney({ name: "Ada" })));
    expect(store().state.game?.travellerName).toBe("Ada");
  });
});
