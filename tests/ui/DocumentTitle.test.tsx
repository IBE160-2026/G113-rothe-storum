// @vitest-environment jsdom
// Story 4.3 (EXPERIENCE → Focus on change: "document.title updates" on every
// screen change): Start, Intro, Map, City day and Day complete each set the
// page title, through the real app.
import {
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";
import { createDeviceStorage } from "../../src/app/storage";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";

beforeEach(() => {
  window.history.replaceState(null, "");
  window.localStorage.clear();
  document.title = "";
});

describe("Story 4.3 document.title per screen", () => {
  it("follows the screens from Start to Day complete and back to the Map", async () => {
    const storage = createDeviceStorage(window.localStorage);
    render(<App storage={storage} />);
    expect(document.title).toBe(copy.start.title);

    fireEvent.click(screen.getByRole("button", { name: copy.start.howToPlay }));
    expect(document.title).toBe(copy.titles.intro);
    fireEvent.click(screen.getByRole("button", { name: copy.intro.close }));
    expect(document.title).toBe(copy.start.title);

    storage.markIntroSeen();
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );
    expect(document.title).toBe(copy.titles.map);

    fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
    fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.route.primary(copy.route.verb.bus, 70),
      }),
    );
    // A sheet keeps the title of the screen under it.
    expect(document.title).toBe(copy.titles.map);
    fireEvent.click(
      within(
        screen.getByRole("dialog", {
          name: copy.arrival.welcome("Copenhagen"),
        }),
      ).getByRole("button", { name: copy.arrival.planDay }),
    );
    await waitFor(() =>
      expect(document.title).toBe(copy.titles.cityDay("Copenhagen")),
    );

    fireEvent.click(
      screen.getByRole("button", { name: copy.cityDay.endDay(90) }),
    );
    expect(document.title).toBe(copy.titles.dayComplete);
    fireEvent.click(
      screen.getByRole("button", { name: copy.dayComplete.backToMap }),
    );
    expect(document.title).toBe(copy.titles.map);
  });

  it("the end screen sets its own title (#105 review)", async () => {
    // Home early with no stamp: the journey ends on the Map, whose title
    // must not stay.
    const storage = createDeviceStorage(window.localStorage);
    storage.markIntroSeen();
    render(<App storage={storage} />);
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );
    expect(document.title).toBe(copy.titles.map);
    fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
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
    fireEvent.click(screen.getByRole("button", { name: /^Bergen/ }));
    fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
    fireEvent.click(screen.getByRole("button", { name: /^Continue/ }));
    fireEvent.click(
      await screen.findByRole("button", { name: /^Take the bus home/ }),
    );

    expect(
      await screen.findByRole("heading", {
        level: 1,
        name: copy.sum.notReached.headline,
      }),
    ).toBeInTheDocument();
    expect(document.title).toBe(copy.titles.journeySummary);
  });
});
