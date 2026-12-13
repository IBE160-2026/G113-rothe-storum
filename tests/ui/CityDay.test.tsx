// @vitest-environment jsdom
// Story 2.4 (FR-8, FR-10, FR-21, FR-22, UX-DR1, UX-DR6, UX-DR7): City day and
// Day complete, one describe per acceptance criterion (epics.md). States come
// from apply() on the real content, and the expected values from the rules
// queries, never from the test (AD-3). The flow tests go through the real
// store, so "End the day" is a real `spendCityDay`.
import { readFileSync } from "node:fs";
import { act, fireEvent, render, screen, within } from "@testing-library/react";
import { useEffect, type Dispatch } from "react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { ContentProvider } from "../../src/app/content";
import { JourneyProvider, useJourney } from "../../src/app/store";
import { loadContent } from "../../src/content/load";
import {
  apply,
  spendCityDay,
  startJourney,
  travel,
} from "../../src/rules/apply";
import {
  cityDayPlan,
  cityDayStatus,
  daysRemaining,
} from "../../src/rules/queries";
import type { Action, GameState } from "../../src/rules/types";
import { copy } from "../../src/ui/copy";
import { CityDayFlow } from "../../src/ui/screens/CityDayFlow";
import { CityDayScreen } from "../../src/ui/screens/CityDayScreen";
import { DayCompleteScreen } from "../../src/ui/screens/DayCompleteScreen";

const content = loadContent();
const sightsAt = (destId: string) =>
  content.sights.filter((s) => s.destId === destId);
const [tivoli, nyhavn] = sightsAt("copenhagen");
const istanbulSights = sightsAt("istanbul");
const [eiffel, louvre] = sightsAt("paris");

/** A running journey with overrides, as the other UI tests build states. */
function journey(overrides: Partial<GameState> = {}): GameState {
  const result = apply(null, startJourney({ name: "Ada" }), content);
  if (!result.ok) throw new Error("startJourney rejected");
  return { ...result.state, ...overrides };
}

function renderScreen(game: GameState) {
  const onBack = vi.fn();
  const onEnd = vi.fn();
  render(
    <ContentProvider>
      <CityDayScreen game={game} onBack={onBack} onEnd={onEnd} />
    </ContentProvider>,
  );
  return { onBack, onEnd };
}

let dispatch: Dispatch<Action> = () => {};
let current: () => GameState | null = () => null;
/** Hands the store to the test after each render (an effect, not render). */
function Harness({
  onDone,
  onStore,
}: {
  onDone: () => void;
  onStore: (store: ReturnType<typeof useJourney>) => void;
}) {
  const journeyStore = useJourney();
  useEffect(() => onStore(journeyStore));
  return <CityDayFlow onDone={onDone} />;
}

/** The real store: Bergen → Copenhagen by bus, then City day there. */
function renderFlowInCopenhagen() {
  const onDone = vi.fn();
  render(
    <ContentProvider>
      <JourneyProvider>
        <Harness
          onDone={onDone}
          onStore={(store) => {
            dispatch = store.dispatch;
            current = () => store.state.game;
          }}
        />
      </JourneyProvider>
    </ContentProvider>,
  );
  act(() => {
    dispatch(startJourney({ name: "Ada" }));
    dispatch(travel({ to: "copenhagen", mode: "bus" }));
  });
  return onDone;
}

const toggle = (name: string, price: number) =>
  screen.getByRole("button", {
    name: copy.cityDay.toggleLabel(name, price),
  });

beforeEach(() => {
  window.history.replaceState(null, "");
});

describe("Story 2.4 AC1 / FR-8 FR-21 sights and the running total", () => {
  it("updates the total from cityDayPlan as up to 2 sights are toggled", () => {
    const game = journey({ position: "paris", money: 1270, daysUsed: 5 });
    renderScreen(game);
    const stay = cityDayPlan(game, [], content).stay ?? 0;
    const both = cityDayPlan(game, [eiffel.id, louvre.id], content);

    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.cityDay.title("Paris"),
      }),
    ).toHaveFocus();
    expect(
      screen.getByRole("button", { name: copy.cityDay.endDay(stay) }),
    ).toBeInTheDocument();

    fireEvent.click(toggle(eiffel.name, eiffel.price));
    expect(toggle(eiffel.name, eiffel.price)).toHaveAttribute(
      "aria-pressed",
      "true",
    );
    fireEvent.click(toggle(louvre.name, louvre.price));
    expect(both.ok).toBe(true);
    expect(
      screen.getByRole("button", {
        name: copy.cityDay.endDay(both.total ?? 0),
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        copy.cityDay.totalLive(both.total ?? 0, both.moneyAfter ?? 0),
      ),
    ).toHaveAttribute("aria-live", "polite");
    // Before/after boxes: visible text, the arrow read as "to" (#89).
    const moneyBox = screen
      .getByText(copy.cityDay.price(both.moneyAfter ?? 0))
      .closest("p");
    expect(moneyBox).not.toHaveAttribute("aria-label");
    expect(moneyBox?.textContent).toBe(
      `${copy.cityDay.price(1270)}→ ${copy.beforeAfter.to} ${copy.cityDay.price(both.moneyAfter ?? 0)}`,
    );
    const dayBox = screen.getByText(copy.cityDay.day(7)).closest("p");
    expect(dayBox?.textContent).toBe(
      `${copy.cityDay.day(6)}→ ${copy.beforeAfter.to} ${copy.cityDay.day(7)}${copy.cityDay.ofTotal(30)}`,
    );

    fireEvent.click(toggle(eiffel.name, eiffel.price));
    expect(toggle(eiffel.name, eiffel.price)).toHaveAttribute(
      "aria-pressed",
      "false",
    );
  });

  it("shows an unaffordable sight with its reason, and it cannot be added", () => {
    const stay = cityDayStatus(
      journey({ position: "paris" }),
      content,
    ).stayPrice;
    const game = journey({ position: "paris", money: (stay ?? 0) + 10 });
    const view = cityDayPlan(game, [], content).sights.find(
      (s) => s.id === eiffel.id,
    );
    expect(view).toMatchObject({
      available: false,
      reason: "NOT_ENOUGH_MONEY",
    });
    const { onEnd } = renderScreen(game);

    const add = toggle(eiffel.name, eiffel.price);
    expect(add).toHaveAttribute("aria-disabled", "true");
    expect(add).toHaveAccessibleDescription(
      copy.cityDay.sightUnavailable(view?.moneyLeft ?? 0),
    );
    fireEvent.click(add);
    expect(add).toHaveAttribute("aria-pressed", "false");
    fireEvent.click(
      screen.getByRole("button", { name: copy.cityDay.endDay(stay ?? 0) }),
    );
    expect(onEnd).toHaveBeenCalledExactlyOnceWith([]);
  });

  it("charges nothing before End the day", () => {
    renderFlowInCopenhagen();
    const before = current();
    fireEvent.click(toggle(nyhavn.name, nyhavn.price));
    fireEvent.click(toggle(tivoli.name, tivoli.price));
    expect(current()).toBe(before);
    expect(screen.getAllByText("€1,430").length).toBeGreaterThan(0);
  });
});

describe("Story 2.4 AC2 / FR-8 home-unreachable warning (Decision M)", () => {
  it("warns from cityDayStatus and keeps End the day available", () => {
    // The first day count at which a city day in Sydney still fits but home
    // is out of reach afterwards, as the rules say.
    const daysUsed = Array.from({ length: 30 }, (_, d) => d).find((d) => {
      const s = cityDayStatus(
        journey({ position: "sydney", money: 1500, daysUsed: d }),
        content,
      );
      return s.available && s.homeUnreachable;
    });
    expect(daysUsed).toBeDefined();
    const game = journey({ position: "sydney", money: 1500, daysUsed });
    const { onEnd } = renderScreen(game);

    expect(screen.getByText(copy.cityDay.warning)).toBeInTheDocument();
    const end = screen.getByRole("button", { name: /^End the day/ });
    expect(end).not.toHaveAttribute("aria-disabled");
    fireEvent.click(end);
    expect(onEnd).toHaveBeenCalledTimes(1);
  });

  it("shows no warning when home stays reachable", () => {
    renderScreen(journey({ position: "paris", money: 1270, daysUsed: 5 }));
    expect(screen.queryByText(copy.cityDay.warning)).not.toBeInTheDocument();
  });
});

describe("Story 2.4 AC3 / FR-8 back to the map", () => {
  it("changes no money or days", () => {
    const onDone = renderFlowInCopenhagen();
    const before = current();
    fireEvent.click(toggle(nyhavn.name, nyhavn.price));
    fireEvent.click(screen.getByRole("button", { name: copy.cityDay.back }));
    expect(onDone).toHaveBeenCalledTimes(1);
    expect(current()).toBe(before);
  });
});

describe("Story 2.4 AC4 / FR-10 FR-22 Day complete", () => {
  it("shows the stamp on the first city day and the new polaroids", () => {
    renderFlowInCopenhagen();
    fireEvent.click(toggle(nyhavn.name, nyhavn.price));
    const plan = cityDayPlan(current() as GameState, [nyhavn.id], content);
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.cityDay.endDay(plan.total ?? 0),
      }),
    );

    const after = current() as GameState;
    expect(after.stamps.map((s) => s.id)).toEqual(["copenhagen"]);
    const heading = screen.getByRole("heading", { level: 1 });
    expect(heading).toHaveFocus();
    expect(heading).toHaveTextContent(
      copy.dayComplete.titleFirst("Copenhagen") +
        copy.dayComplete.titleFirstSr("Copenhagen", 1, 5),
    );
    expect(document.title).toBe(copy.titles.dayComplete);
    // The stamp is decorative; the headline carries the meaning.
    const stamp = document.querySelector("svg[viewBox='0 0 50 50']");
    expect(stamp?.closest("[aria-hidden='true']")).not.toBeNull();
    expect(screen.getByText(copy.dayComplete.ledeFirst(1, 5))).toBeVisible();
    const moneyRow = screen.getByText(copy.dayComplete.moneyLeft).parentElement;
    expect(moneyRow).toHaveTextContent(copy.dayComplete.amount(after.money));
    const nowRow = screen.getByText(copy.dayComplete.now).closest("div");
    expect(nowRow).toHaveTextContent(
      copy.dayComplete.daysLeft(daysRemaining(after, content)),
    );
    expect(nowRow).toHaveTextContent(copy.dayComplete.day(after.daysUsed + 1));

    const album = screen.getByRole("region", {
      name: copy.dayComplete.newInAlbum,
    });
    expect(
      within(album).getByRole("button", {
        name: copy.polaroid.label(nyhavn.name, "Copenhagen", after.daysUsed),
      }),
    ).toBeInTheDocument();
  });

  it("spends exactly the stay plus the chosen sights (Spent today, #91 review)", () => {
    // Copenhagen on Day 3 with €1,430 (UJ-1): stay €90, Tivoli €20, Nyhavn
    // €12, so €122 today and €1,308 left. Literal numbers, so reading the stay
    // or the money from the wrong state fails here.
    const before = journey({
      position: "copenhagen",
      money: 1430,
      daysUsed: 2,
    });
    const result = apply(
      before,
      spendCityDay({ sightIds: [tivoli.id, nyhavn.id] }),
      content,
    );
    if (!result.ok) throw new Error("city day rejected");
    render(
      <ContentProvider>
        <DayCompleteScreen
          before={before}
          game={result.state}
          onDone={vi.fn()}
        />
      </ContentProvider>,
    );

    const spentRow = screen.getByText(copy.dayComplete.spent).closest("div");
    expect(spentRow).toHaveTextContent(
      "Stay €90 + Tivoli Gardens €20 + Nyhavn canal tour €12",
    );
    expect(spentRow?.querySelector("dd")).toHaveTextContent("€122");
    const moneyRow = screen
      .getByText(copy.dayComplete.moneyLeft)
      .closest("div");
    expect(moneyRow?.querySelector("dd")).toHaveTextContent("€1,308");
  });

  it("the fifth stamp says to get home, not how many to go", () => {
    // Four stamps, then a first city day in Istanbul: 5 of 5 (FR-10).
    const before = journey({
      position: "istanbul",
      money: 900,
      daysUsed: 12,
      stamps: ["copenhagen", "paris", "london", "rome"].map((id, i) => ({
        id,
        day: i + 3,
      })),
    });
    const result = apply(
      before,
      spendCityDay({ sightIds: [istanbulSights[0].id] }),
      content,
    );
    if (!result.ok) throw new Error("city day rejected");
    expect(result.state.stamps).toHaveLength(5);
    expect(result.state.outcome).toBeNull();
    render(
      <ContentProvider>
        <DayCompleteScreen
          before={before}
          game={result.state}
          onDone={vi.fn()}
        />
      </ContentProvider>,
    );

    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(
      "Istanbul, stamped. Istanbul stamp added to your passport. 5 of 5.",
    );
    // The visible eyebrow says the same, so a screen reader hears it once,
    // in the headline (VoiceOver UJ-1 pass, 2026-12-12).
    const eyebrow = screen.getByText("Istanbul stamp added to your passport");
    expect(eyebrow).toBeVisible();
    expect(eyebrow).toHaveAttribute("aria-hidden", "true");
    expect(
      screen.getByText(
        "A full day, well spent. That's 5 of 5 — now get home to Bergen.",
      ),
    ).toBeVisible();
    expect(screen.queryByText(/to go\./)).not.toBeInTheDocument();
  });

  it("skips the landing animation with reduced motion", () => {
    const css = readFileSync(
      "src/ui/screens/DayCompleteScreen.module.css",
      "utf8",
    );
    expect(css).toMatch(
      /@media \(prefers-reduced-motion: reduce\) \{\s*\.stamp \{\s*animation: none;/,
    );
  });

  it("has no stamp moment on a repeat visit and no polaroid without sights", () => {
    const first = apply(
      journey({ position: "copenhagen", money: 1430, daysUsed: 2 }),
      spendCityDay({ sightIds: [] }),
      content,
    );
    if (!first.ok) throw new Error("first city day rejected");
    const second = apply(first.state, spendCityDay({ sightIds: [] }), content);
    if (!second.ok) throw new Error("second city day rejected");
    expect(second.state.stamps).toHaveLength(1);
    const onDone = vi.fn();
    render(
      <ContentProvider>
        <DayCompleteScreen
          before={first.state}
          game={second.state}
          onDone={onDone}
        />
      </ContentProvider>,
    );

    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.dayComplete.titleRepeat("Copenhagen"),
      }),
    ).toHaveFocus();
    expect(screen.getByText(copy.dayComplete.ledeRepeat)).toBeVisible();
    // The 96 px landing stamp; the strip draws its stamps at 30 px (2.5).
    expect(
      document.querySelector("svg[viewBox='0 0 50 50'][width='96']"),
    ).toBeNull();
    expect(
      screen.queryByRole("region", { name: copy.dayComplete.newInAlbum }),
    ).not.toBeInTheDocument();
    fireEvent.click(
      screen.getByRole("button", { name: copy.dayComplete.backToMap }),
    );
    expect(onDone).toHaveBeenCalledTimes(1);
  });
});

describe("Story 2.4 AC5 / FR-22 a sight already in the album", () => {
  it("is an album line, not selectable, and opens its Polaroid sheet for free", () => {
    vi.spyOn(window.history, "back").mockImplementation(() => {});
    const game = journey({
      position: "paris",
      money: 870,
      daysUsed: 8,
      stamps: [{ id: "paris", day: 6 }],
      album: [{ id: eiffel.id, day: 6 }],
      cityDays: { paris: 1 },
    });
    const { onEnd } = renderScreen(game);

    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.cityDay.titleRepeat("Paris"),
      }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", {
        name: copy.cityDay.toggleLabel(eiffel.name, eiffel.price),
      }),
    ).not.toBeInTheDocument();
    const line = screen.getByRole("button", {
      name: copy.cityDay.inAlbumOpen(eiffel.name),
    });
    fireEvent.click(line);
    expect(
      screen.getByRole("dialog", { name: eiffel.name }),
    ).toBeInTheDocument();
    expect(onEnd).not.toHaveBeenCalled();
    // Free: the plan with the album sight costs only the stay.
    const plan = cityDayPlan(game, [eiffel.id], content);
    expect(plan.total).toBe(plan.stay);
    vi.restoreAllMocks();
  });
});
