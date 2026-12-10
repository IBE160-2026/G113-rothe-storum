// @vitest-environment jsdom
// Story 1.7 through the app (FR-6, FR-7, AD-2, UX-DR2):
// AC 1: confirming a mode applies `travel`; the map updates position, money
//       and the day counter, and the arrival flow starts: the Arrival fact
//       card (Story 2.3) opens over the Map after a trip to a destination.
// AC 2: a route to Bergen shows Travel home; "Not now" changes nothing; the
//       confirmed trip home ends the journey on the Journey summary (Story 3.3).
// #65: no history entry is left behind, even when the trip ends the journey.
import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { createDeviceStorage } from "../../src/app/storage";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";

function startOnMap() {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

const chip = (city: string) =>
  screen.getByRole("button", { name: new RegExp(`^${city}`) });
const radio = (mode: string) =>
  screen.getByRole("radio", { name: new RegExp(`^${mode}`) });

/** Travels, then closes the arrival card with "Just passing through". */
async function travelTo(city: string, mode: string, primary: string) {
  fireEvent.click(chip(city));
  fireEvent.click(radio(mode));
  fireEvent.click(screen.getByRole("button", { name: primary }));
  // Story 2.3: a trip to a destination opens the Arrival fact card.
  const arrival = screen.getByRole("dialog", {
    name: copy.arrival.welcome(city),
  });
  fireEvent.click(
    within(arrival).getByRole("button", { name: copy.arrival.passThrough }),
  );
  await waitFor(() =>
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
  );
}

beforeEach(() => {
  window.history.replaceState(null, "");
});

afterEach(() => {
  vi.restoreAllMocks();
});

describe("Story 1.7 AC1 / FR-6 confirm travel", () => {
  it("travels Bergen → Copenhagen by bus and updates position, money and day", async () => {
    startOnMap();
    await travelTo(
      "Copenhagen",
      "Bus",
      copy.route.primary(copy.route.verb.bus, 70),
    );

    expect(screen.getByText(copy.status.day(3, 30))).toBeInTheDocument();
    expect(screen.getByText(copy.status.left(28))).toBeInTheDocument();
    expect(screen.getByText("€1,430")).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: copy.map.panelTitle("Copenhagen") }),
    ).toBeInTheDocument();
    expect(
      screen
        .getByTestId("world-map")
        .querySelector('[data-place="copenhagen"]'),
    ).toHaveAttribute("data-state", "current");
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toHaveFocus();
    expect(screen.getByRole("main")).not.toHaveAttribute("inert");
  });
});

describe("Story 1.7 AC2 / FR-7 travel home", () => {
  it("Not now returns to the route sheet and nothing changes", () => {
    startOnMap();
    // At home the routes lead away; travel first so Bergen is a route.
    return travelTo(
      "Copenhagen",
      "Bus",
      copy.route.primary(copy.route.verb.bus, 70),
    ).then(() => {
      fireEvent.click(chip("Bergen"));
      fireEvent.click(radio("Train"));
      fireEvent.click(
        screen.getByRole("button", { name: copy.route.continueHome(110) }),
      );
      expect(screen.getByText(copy.home.stamps(0, 5))).toBeInTheDocument();
      fireEvent.click(screen.getByRole("button", { name: copy.home.notNow }));

      expect(
        screen.getByRole("dialog", { name: "Copenhagen → Bergen" }),
      ).toBeInTheDocument();
      expect(screen.getByText("€1,430")).toBeInTheDocument();
      expect(screen.getByText(copy.status.day(3, 30))).toBeInTheDocument();
    });
  });

  it("the confirmed trip home ends the journey on the journey summary", async () => {
    startOnMap();
    await travelTo(
      "Copenhagen",
      "Bus",
      copy.route.primary(copy.route.verb.bus, 70),
    );
    fireEvent.click(chip("Bergen"));
    fireEvent.click(radio("Train"));
    fireEvent.click(
      screen.getByRole("button", { name: copy.route.continueHome(110) }),
    );
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.home.primary(copy.home.verb.train, 110),
      }),
    );

    expect(
      await screen.findByRole("heading", {
        name: copy.sum.notReached.headline,
      }),
    ).toHaveFocus();
    expect(screen.getByText(copy.sum.notReached.goal)).toBeInTheDocument();
    expect(
      screen.queryByText(copy.sum.notReached.calledHome),
    ).not.toBeInTheDocument();

    fireEvent.click(
      screen.getByRole("button", { name: copy.sum.footer.newJourney }),
    );
    // Both screens have "New journey"; assert what only Start has (#73 review).
    expect(
      screen.queryByRole("heading", { name: copy.sum.notReached.headline }),
    ).not.toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: copy.start.howToPlay }),
    ).toBeInTheDocument();
  });
});

describe("#65 no history entry left behind", () => {
  it("pushes one entry per sheet and pops it once, also when the trip ends the journey", async () => {
    const push = vi.spyOn(window.history, "pushState");
    const back = vi.spyOn(window.history, "back");
    startOnMap();
    // #100: the journey guard, pushed at the start, stays below every sheet.
    push.mockClear();
    // jsdom fires back()'s popstate later; wait for it, so the next sheet
    // pushes its entry at once (opened earlier, it pushes after the popstate,
    // see the #73 review tests below).
    const popped = new Promise((resolve) =>
      window.addEventListener("popstate", resolve, { once: true }),
    );
    await travelTo(
      "Copenhagen",
      "Bus",
      copy.route.primary(copy.route.verb.bus, 70),
    );
    await popped;
    expect(push).toHaveBeenCalledTimes(1);
    expect(back).toHaveBeenCalledTimes(1);

    fireEvent.click(chip("Bergen"));
    fireEvent.click(radio("Bus"));
    fireEvent.click(
      screen.getByRole("button", { name: copy.route.continueHome(70) }),
    );
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.home.primary(copy.home.verb.bus, 70),
      }),
    );
    await screen.findByRole("heading", { name: copy.sum.notReached.headline });
    expect(push).toHaveBeenCalledTimes(2);
    // Exactly one back per pushed entry: never twice (that would leave the app).
    expect(back).toHaveBeenCalledTimes(2);
  });
});

// #73 review, findings 1 and 2 (Christian's repro, 2026-11-27): history.back()
// is stubbed so the test decides when its popstate arrives, as in a real
// browser where it comes a few ms (30 ms on an iPhone) after back().
describe("#73 review: the late popstate after a confirmed trip", () => {
  const pop = () =>
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });

  /**
   * Confirms Bergen → Copenhagen by bus; the route sheet's back() popstate is
   * still pending, and the arrival card (Story 2.3) has replaced the sheet.
   */
  function confirmCopenhagen() {
    fireEvent.click(chip("Copenhagen"));
    fireEvent.click(radio("Bus"));
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.route.primary(copy.route.verb.bus, 70),
      }),
    );
    const arrival = screen.getByRole("dialog", {
      name: copy.arrival.welcome("Copenhagen"),
    });
    expect(
      within(arrival).getByRole("heading", {
        name: copy.arrival.welcome("Copenhagen"),
      }),
    ).toHaveFocus();
    return arrival;
  }

  beforeEach(() => {
    vi.spyOn(window.history, "back").mockImplementation(() => {});
  });

  it("control: after the popstate, closing the arrival card lets a route sheet open", () => {
    startOnMap();
    const arrival = confirmCopenhagen();
    pop();
    fireEvent.click(
      within(arrival).getByRole("button", { name: copy.arrival.passThrough }),
    );
    pop(); // the arrival card's own back()
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    fireEvent.click(chip("Bergen"));
    expect(screen.getByRole("dialog")).toBeInTheDocument();
  });

  it("finding 1: the arrival card, opened before the pending popstate, stays open", () => {
    const push = vi.spyOn(window.history, "pushState");
    startOnMap();
    push.mockClear(); // #100: the journey guard, pushed at the start
    confirmCopenhagen();
    pop(); // the route sheet's late popstate
    expect(
      screen.getByRole("dialog", { name: copy.arrival.welcome("Copenhagen") }),
    ).toBeInTheDocument();
    // The arrival card's entry is pushed after the route sheet's is gone,
    // so Back still closes it.
    expect(push).toHaveBeenCalledTimes(2);
    pop();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
  });

  it("finding 2: the late popstate does not move focus", () => {
    startOnMap();
    const arrival = confirmCopenhagen();
    const title = within(arrival).getByRole("heading", {
      name: copy.arrival.welcome("Copenhagen"),
    });
    pop();
    expect(title).toHaveFocus();
  });
});
