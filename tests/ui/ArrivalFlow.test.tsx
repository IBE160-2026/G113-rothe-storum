// @vitest-environment jsdom
// Story 2.3 through the app (FR-5, UX-DR1, UX-DR2, UX-DR3):
// AC 1: after a trip to a destination, the arrival card shows the
//       destination, day, money and the fact card, with "Plan the day".
// AC 2: at the destination, "About {city}" on the city-day card reopens the
//       same fact card (read mode).
// Every value comes from the rules through the real store (AD-2, AD-3).
import {
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { createDeviceStorage } from "../../src/app/storage";
import { loadContent } from "../../src/content/load";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";

const content = loadContent();
const copenhagen = content.destinations.find((d) => d.id === "copenhagen");
const copenhagenFact = copenhagen?.fact ?? "";

/** The street drawing in the card's layer, behind the dialog (#106). */
function streetDrawingBehind(card: HTMLElement): string | null {
  return (
    card.parentElement
      ?.querySelector("[data-street-drawing]")
      ?.getAttribute("data-street-drawing") ?? null
  );
}

function startOnMap() {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

/** Bergen → Copenhagen by bus (UJ-1): €70, 2 days. */
function travelToCopenhagen() {
  fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
  fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.bus, 70),
    }),
  );
}

beforeEach(() => {
  window.history.replaceState(null, "");
});

afterEach(() => {
  vi.restoreAllMocks();
});

describe("Story 2.3 AC1 / FR-5 arrival card after travel", () => {
  it("shows destination, day, money, the trip and the fact card, with Plan the day", () => {
    startOnMap();
    expect(screen.queryByText(/^City day in/)).not.toBeInTheDocument();
    travelToCopenhagen();

    const card = screen.getByRole("dialog", {
      name: copy.arrival.welcome("Copenhagen"),
    });
    expect(
      within(card).getByRole("heading", {
        name: copy.arrival.welcome("Copenhagen"),
      }),
    ).toHaveFocus();
    expect(
      within(card).getByText(copy.arrival.eyebrow(3, 30, 1430)),
    ).toBeInTheDocument();
    expect(
      within(card).getByText(copy.arrival.trip("bus", "Bergen", 2, 70)),
    ).toBeInTheDocument();
    expect(within(card).getByText(copenhagenFact)).toBeInTheDocument();
    expect(
      within(card).getByRole("button", { name: copy.arrival.planDay }),
    ).toBeInTheDocument();
    expect(screen.getByRole("main")).toHaveAttribute("inert");
    expect(streetDrawingBehind(card)).toBe("assets/streets/copenhagen.svg");
    expect(streetDrawingBehind(card)).toBe(copenhagen?.streetDrawing);
  });

  it("Just passing through closes it; the city-day card stays on the map", async () => {
    startOnMap();
    travelToCopenhagen();
    fireEvent.click(
      screen.getByRole("button", { name: copy.arrival.passThrough }),
    );

    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toHaveFocus();
    expect(
      screen.getByRole("region", {
        name: copy.map.card.title("Copenhagen", 90),
      }),
    ).toBeInTheDocument();
    // Story 3.2: no "Call home" while call home is not offered (FR-12).
    expect(
      screen.queryByRole("button", { name: copy.map.card.callHome }),
    ).not.toBeInTheDocument();
  });

  it("closes on browser Back and leaves no history entry behind", async () => {
    const push = vi.spyOn(window.history, "pushState");
    const back = vi.spyOn(window.history, "back");
    startOnMap();
    push.mockClear(); // #100: the journey guard, pushed at the start
    travelToCopenhagen();
    // The route sheet's back() and its popstate come first; then the
    // arrival card pushes its own entry (deferred push, #73 review).
    await waitFor(() => expect(push).toHaveBeenCalledTimes(2));
    window.history.back();
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(back).toHaveBeenCalledTimes(2);
  });
});

describe("Story 2.3 AC2 / FR-5 reopening the fact card", () => {
  it("About {city} on the city-day card shows the same fact card", async () => {
    startOnMap();
    travelToCopenhagen();
    fireEvent.click(
      screen.getByRole("button", { name: copy.arrival.passThrough }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );

    const about = screen.getByRole("button", {
      name: copy.map.card.about("Copenhagen"),
    });
    fireEvent.click(about);
    const card = screen.getByRole("dialog", {
      name: copy.arrival.about("Copenhagen"),
    });
    expect(within(card).getByText(copenhagenFact)).toBeInTheDocument();
    expect(within(card).getAllByRole("button")).toHaveLength(1);
    expect(streetDrawingBehind(card)).toBe("assets/streets/copenhagen.svg");

    fireEvent.click(
      within(card).getByRole("button", { name: copy.arrival.close }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(about).toHaveFocus();
  });
});
