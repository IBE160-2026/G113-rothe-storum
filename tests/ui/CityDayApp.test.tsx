// @vitest-environment jsdom
// Story 2.4 through the app, wired after #73 and #83 (FR-8, FR-10, FR-22,
// UX-DR1): "Plan the day" on the arrival card or the city-day card opens City
// day; "End the day" spends the city day through the store, Day complete
// shows the stamp, and "Back to the map" returns to a Map that shows it.
// "‹ Map" changes nothing. UJ-1, steps 4–5 (EXPERIENCE → Key flows).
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

/** Bergen → Copenhagen by bus (UJ-1 step 3): €1,430 and Day 3 after. */
function travelToCopenhagen() {
  fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
  fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.bus, 70),
    }),
  );
}

/** A bus to `city` from the route sheet, then "Just passing through". */
async function busAndPassThrough(city: string) {
  fireEvent.click(screen.getByRole("button", { name: new RegExp(`^${city}`) }));
  fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.bus, 70),
    }),
  );
  fireEvent.click(
    await screen.findByRole("button", { name: copy.arrival.passThrough }),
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

describe("Story 2.4 in the app / UJ-1 steps 4–5", () => {
  it("arrival → Plan the day → End the day — €90 → Day complete → the Map shows the stamp", async () => {
    startOnMap();
    travelToCopenhagen();
    fireEvent.click(
      within(
        screen.getByRole("dialog", {
          name: copy.arrival.welcome("Copenhagen"),
        }),
      ).getByRole("button", { name: copy.arrival.planDay }),
    );

    // City day opens once the arrival card's back() has popped, and the late
    // popstate does not send it back to the Map (UX-DR2, whenSettled).
    expect(
      await screen.findByRole("heading", {
        level: 1,
        name: copy.cityDay.title("Copenhagen"),
      }),
    ).toHaveFocus();
    await new Promise((resolve) => setTimeout(resolve, 50));
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.cityDay.title("Copenhagen"),
      }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    fireEvent.click(
      screen.getByRole("button", { name: copy.cityDay.endDay(90) }),
    );

    const heading = screen.getByRole("heading", { level: 1 });
    expect(heading).toHaveTextContent(
      copy.dayComplete.titleFirst("Copenhagen"),
    );
    expect(heading).toHaveFocus();
    fireEvent.click(
      screen.getByRole("button", { name: copy.dayComplete.backToMap }),
    );

    await waitFor(() =>
      expect(
        screen.getByRole("heading", { level: 1, name: copy.map.heading }),
      ).toHaveFocus(),
    );
    expect(screen.getByText(copy.status.day(4, 30))).toBeInTheDocument();
    expect(screen.getByText("€1,340")).toBeInTheDocument();
    expect(
      screen.getByRole("button", {
        name: copy.status.stripLabel(1, 5, ["Copenhagen"]),
      }),
    ).toBeInTheDocument();
    // Story 5.2: Copenhagen has real work, so after a city day there the
    // card is the work variant (Story 5.3), with another city day as its
    // second action.
    const card = screen.getByRole("region", { name: copy.work.title });
    expect(
      within(card).getByRole("button", { name: copy.work.start }),
    ).toBeInTheDocument();
    expect(
      within(card).getByRole("button", { name: copy.work.planAnother(90) }),
    ).toBeInTheDocument();
  });

  it("Plan the day on the city-day card opens City day; ‹ Map changes nothing", async () => {
    startOnMap();
    travelToCopenhagen();
    fireEvent.click(
      screen.getByRole("button", { name: copy.arrival.passThrough }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );

    fireEvent.click(
      within(
        screen.getByRole("region", {
          name: copy.map.card.title("Copenhagen", 90),
        }),
      ).getByRole("button", { name: copy.map.card.planDay }),
    );
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.cityDay.title("Copenhagen"),
      }),
    ).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: /^Tivoli/ }));
    fireEvent.click(screen.getByRole("button", { name: copy.cityDay.back }));

    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toHaveFocus();
    expect(screen.getByText(copy.status.day(3, 30))).toBeInTheDocument();
    expect(screen.getByText("€1,430")).toBeInTheDocument();
    expect(
      screen.getByText(copy.map.card.hintFirst("Copenhagen")),
    ).toBeInTheDocument();
  });

  it("browser Back and Esc on City day return to the Map, with nothing charged", async () => {
    const push = vi.spyOn(window.history, "pushState");
    const back = vi.spyOn(window.history, "back");
    startOnMap();
    // #100: the journey guard, pushed at the start, stays until Start.
    push.mockClear();
    travelToCopenhagen();
    fireEvent.click(
      screen.getByRole("button", { name: copy.arrival.passThrough }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    const planDay = () =>
      fireEvent.click(
        within(
          screen.getByRole("region", {
            name: copy.map.card.title("Copenhagen", 90),
          }),
        ).getByRole("button", { name: copy.map.card.planDay }),
      );

    planDay();
    await screen.findByRole("heading", {
      level: 1,
      name: copy.cityDay.title("Copenhagen"),
    });
    window.history.back();
    expect(
      await screen.findByRole("heading", { level: 1, name: copy.map.heading }),
    ).toHaveFocus();

    planDay();
    await screen.findByRole("heading", {
      level: 1,
      name: copy.cityDay.title("Copenhagen"),
    });
    fireEvent.keyDown(document.activeElement ?? document.body, {
      key: "Escape",
    });
    await screen.findByRole("heading", { level: 1, name: copy.map.heading });
    await waitFor(() =>
      expect(back.mock.calls.length).toBe(push.mock.calls.length),
    );
    expect(screen.getByText("€1,430")).toBeInTheDocument();
    expect(screen.getByText(copy.status.day(3, 30))).toBeInTheDocument();
  });

  it("closing a polaroid on Day complete stays on Day complete (× and Esc)", async () => {
    startOnMap();
    travelToCopenhagen();
    fireEvent.click(
      within(
        screen.getByRole("dialog", {
          name: copy.arrival.welcome("Copenhagen"),
        }),
      ).getByRole("button", { name: copy.arrival.planDay }),
    );
    await screen.findByRole("heading", {
      level: 1,
      name: copy.cityDay.title("Copenhagen"),
    });
    fireEvent.click(screen.getByRole("button", { name: /^Nyhavn/ }));
    fireEvent.click(screen.getByRole("button", { name: /^End the day/ }));
    const done = copy.dayComplete.titleFirst("Copenhagen");
    const print = () =>
      screen.getByRole("button", { name: /^Nyhavn canal tour, Copenhagen/ });

    for (const close of ["×", "Esc"]) {
      fireEvent.click(print());
      const sheet = await screen.findByRole("dialog");
      if (close === "×") {
        fireEvent.click(
          within(sheet).getByRole("button", { name: copy.polaroid.close }),
        );
      } else {
        fireEvent.keyDown(sheet, { key: "Escape" });
      }
      await waitFor(() =>
        expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
      );
      await new Promise((resolve) => setTimeout(resolve, 30));
      expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(done);
      expect(print()).toHaveFocus();
    }
    // Browser Back now leaves Day complete for the Map (its own entry).
    window.history.back();
    expect(
      await screen.findByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
  });

  it("a city day that ends the journey pops City day's history entry (#91 review)", async () => {
    // Out of days in Paris (the pre-playtest e2e script): 14 buses reach Day
    // 29 with €520; the second city day there uses the last day.
    const push = vi.spyOn(window.history, "pushState");
    const back = vi.spyOn(window.history, "back");
    startOnMap();
    // #100: the journey guard, pushed at the start, stays until Start.
    push.mockClear();
    await busAndPassThrough("Copenhagen");
    for (let i = 0; i < 13; i++) {
      await busAndPassThrough(i % 2 === 0 ? "Paris" : "Copenhagen");
    }
    expect(screen.getByText(copy.status.day(29, 30))).toBeInTheDocument();
    // The first city day in Paris is on the core card; the second is on the
    // work variant, since Paris has real work (Story 5.2, 5.3).
    fireEvent.click(
      within(
        screen.getByRole("region", {
          name: copy.map.card.title("Paris", 80),
        }),
      ).getByRole("button", { name: copy.map.card.planDay }),
    );
    fireEvent.click(
      await screen.findByRole("button", { name: copy.cityDay.endDay(80) }),
    );
    fireEvent.click(
      screen.getByRole("button", { name: copy.dayComplete.backToMap }),
    );
    await screen.findByRole("heading", { level: 1, name: copy.map.heading });
    fireEvent.click(
      within(screen.getByRole("region", { name: copy.work.title })).getByRole(
        "button",
        { name: copy.work.planAnother(80) },
      ),
    );
    fireEvent.click(
      await screen.findByRole("button", { name: copy.cityDay.endDay(80) }),
    );

    // Story 3.2 (D4): Can't-continue first, then the Journey summary.
    fireEvent.click(
      await screen.findByRole("button", { name: copy.end.seeJourney }),
    );
    expect(
      await screen.findByRole("heading", {
        level: 1,
        name: copy.sum.failed.headline,
      }),
    ).toBeInTheDocument();
    // Every entry pushed for a sheet or City day is popped again.
    await waitFor(() =>
      expect(back.mock.calls.length).toBe(push.mock.calls.length),
    );

    // Back on Start no longer jumps to the Map (or the Journey summary).
    fireEvent.click(
      screen.getByRole("button", { name: copy.sum.footer.newJourney }),
    );
    expect(
      screen.getByRole("button", { name: copy.start.newJourney }),
    ).toBeInTheDocument();
    // A Back arrives (synchronously, so nothing is left to chance): no
    // instance owns an entry any more, so nothing reacts.
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    expect(
      screen.getByRole("button", { name: copy.start.newJourney }),
    ).toBeInTheDocument();
  });
});
