// @vitest-environment jsdom
// Story 2.5 through the app (FR-3, FR-13, FR-22, UX-DR1, UX-DR2): the three
// openers of the Passport and the way back to each (spec-2-5, I/O matrix):
// the Map's strip (Stamps tab), Menu → "Album" (Album tab) and Day complete →
// "View album" (Album tab, back to the same Day complete). "‹ Map" (from Day
// complete "‹ Back", #194), Esc and browser Back return to the opener, and no history entry is left behind.
import {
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
import { resetBackToClose } from "../../src/ui/hooks/useBackToClose";
import dayComplete from "../../src/ui/screens/DayCompleteScreen.module.css";

function startOnMap() {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
  // #100: the journey guard, pushed at the start, stays below every screen.
  push.mockClear();
}

const strip = () => screen.getByRole("button", { name: /^Explorer passport/ });
const passportHeading = () =>
  screen.findByRole("heading", { level: 1, name: copy.passport.mode.explorer });
const selectedTab = () =>
  screen
    .getAllByRole("tab")
    .find((t) => t.getAttribute("aria-selected") === "true");
const mapHeading = () =>
  screen.getByRole("heading", { level: 1, name: copy.map.heading });

/** Bergen → Copenhagen by bus, Plan the day, Nyhavn, End the day. */
async function toDayComplete() {
  fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
  fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.bus, 70),
    }),
  );
  fireEvent.click(
    within(
      screen.getByRole("dialog", { name: copy.arrival.welcome("Copenhagen") }),
    ).getByRole("button", { name: copy.arrival.planDay }),
  );
  await screen.findByRole("heading", {
    level: 1,
    name: copy.cityDay.title("Copenhagen"),
  });
  fireEvent.click(screen.getByRole("button", { name: /^Nyhavn/ }));
  fireEvent.click(screen.getByRole("button", { name: /^End the day/ }));
  expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(
    copy.dayComplete.titleFirst("Copenhagen"),
  );
}

let push: ReturnType<typeof vi.spyOn>;
let back: ReturnType<typeof vi.spyOn>;

beforeEach(() => {
  resetBackToClose();
  window.history.replaceState(null, "");
  push = vi.spyOn(window.history, "pushState");
  back = vi.spyOn(window.history, "back");
});

afterEach(() => {
  vi.restoreAllMocks();
});

/** Every pushed entry has been popped again. */
async function historySettled() {
  await waitFor(() =>
    expect(back.mock.calls.length).toBe(push.mock.calls.length),
  );
}

describe("Story 2.5 opener: the Map's passport strip", () => {
  it("FR-3 opens the Passport on the Stamps tab; ‹ Map returns with focus on the strip", async () => {
    startOnMap();
    fireEvent.click(strip());

    expect(await passportHeading()).toHaveFocus();
    expect(selectedTab()).toHaveAccessibleName(/^Stamps/);
    expect(document.title).toBe(copy.passport.pageTitle);

    fireEvent.click(screen.getByRole("button", { name: copy.passport.back }));
    await waitFor(() => expect(strip()).toHaveFocus());
    expect(mapHeading()).toBeInTheDocument();
    await historySettled();
  });

  it("browser Back and Esc return to the Map, with focus on the strip", async () => {
    startOnMap();
    fireEvent.click(strip());
    await passportHeading();
    window.history.back();
    await waitFor(() => expect(strip()).toHaveFocus());

    fireEvent.click(strip());
    await passportHeading();
    fireEvent.keyDown(document.activeElement ?? document.body, {
      key: "Escape",
    });
    await waitFor(() => expect(strip()).toHaveFocus());
    await historySettled();
  });
});

describe("Story 2.5 opener: Menu → Album", () => {
  it("FR-22 opens the Passport on the Album tab; back returns to the Map, focus on Menu", async () => {
    startOnMap();
    fireEvent.click(screen.getByRole("button", { name: copy.menu.open }));
    fireEvent.click(screen.getByRole("button", { name: copy.menu.album }));

    expect(await passportHeading()).toHaveFocus();
    expect(selectedTab()).toHaveAccessibleName(/^Album/);
    expect(screen.getByText(copy.polaroid.empty)).toBeVisible();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();

    window.history.back();
    await waitFor(() =>
      expect(
        screen.getByRole("button", { name: copy.menu.open }),
      ).toHaveFocus(),
    );
    expect(mapHeading()).toBeInTheDocument();
    await historySettled();
  });
});

describe("Story 2.5 opener: Day complete → View album", () => {
  it("FR-22 opens the Album tab with the new print; ‹ Back returns to the same Day complete", async () => {
    startOnMap();
    await toDayComplete();
    const viewAlbum = screen.getByRole("button", {
      name: copy.dayComplete.viewAlbum,
    });
    fireEvent.click(viewAlbum);

    expect(await passportHeading()).toHaveFocus();
    // Day complete is hidden under the Passport, not just covered. Its
    // heading's name carries the screen-reader suffix (titleFirstSr), so
    // match on the start of the name.
    const doneTitle = copy.dayComplete.titleFirst("Copenhagen");
    expect(
      screen.queryByRole("heading", {
        name: (accessibleName) => accessibleName.startsWith(doneTitle),
      }),
    ).toBeNull();
    expect(selectedTab()).toHaveAccessibleName(/^Album/);
    const album = screen.getByRole("tabpanel", { name: /^Album/ });
    expect(
      within(album).getByRole("button", {
        name: /^Nyhavn canal tour, Copenhagen/,
      }),
    ).toBeInTheDocument();
    // The Stamps tab shows the new stamp.
    fireEvent.click(screen.getByRole("tab", { name: /^Stamps/ }));
    expect(
      screen.getByRole("img", { name: copy.passport.stampLabel("Copenhagen") }),
    ).toBeInTheDocument();

    // #194: from Day complete the button says "‹ Back", not "‹ Map", since
    // it returns to Day complete (README run, 2026-12-12).
    expect(
      screen.queryByRole("button", { name: copy.passport.back }),
    ).toBeNull();
    fireEvent.click(
      screen.getByRole("button", { name: copy.passport.backDayComplete }),
    );
    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(
      copy.dayComplete.titleFirst("Copenhagen"),
    );
    expect(viewAlbum).toHaveFocus();
    // The same Day complete: its stamp and print are still there.
    expect(
      screen.getByRole("button", { name: /^Nyhavn canal tour, Copenhagen/ }),
    ).toBeInTheDocument();
    await new Promise((resolve) => setTimeout(resolve, 30));
    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(
      copy.dayComplete.titleFirst("Copenhagen"),
    );
  });

  it("the stamp moment does not replay after View album and ‹ Back", async () => {
    startOnMap();
    await toDayComplete();
    const wrapper = () =>
      document.querySelector("svg[viewBox='0 0 50 50'][width='96']")
        ?.parentElement;
    expect(wrapper()).toHaveClass(dayComplete.stamp);

    // No animationend: View album is pressed while the stamp still lands.
    fireEvent.click(
      screen.getByRole("button", { name: copy.dayComplete.viewAlbum }),
    );
    await passportHeading();
    fireEvent.click(
      screen.getByRole("button", { name: copy.passport.backDayComplete }),
    );
    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(
      copy.dayComplete.titleFirst("Copenhagen"),
    );
    expect(wrapper()).not.toHaveClass(dayComplete.stamp);
    expect(wrapper()).toHaveClass(dayComplete.stampLanded);
  });

  it("browser Back and Esc return to Day complete; the next Back goes to the Map", async () => {
    startOnMap();
    await toDayComplete();
    const done = copy.dayComplete.titleFirst("Copenhagen");
    const viewAlbum = () =>
      screen.getByRole("button", { name: copy.dayComplete.viewAlbum });

    fireEvent.click(viewAlbum());
    await passportHeading();
    window.history.back();
    await waitFor(() => expect(viewAlbum()).toHaveFocus());
    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(done);

    fireEvent.click(viewAlbum());
    await passportHeading();
    fireEvent.keyDown(document.activeElement ?? document.body, {
      key: "Escape",
    });
    await waitFor(() => expect(viewAlbum()).toHaveFocus());
    await new Promise((resolve) => setTimeout(resolve, 30));
    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(done);

    window.history.back();
    expect(
      await screen.findByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
    await historySettled();
  });

  it("FR-22 Back with a Polaroid sheet open closes only the sheet; the photo costs nothing", async () => {
    startOnMap();
    await toDayComplete();
    fireEvent.click(
      screen.getByRole("button", { name: copy.dayComplete.viewAlbum }),
    );
    await passportHeading();
    // Bergen → Copenhagen (€70) and the city day with Nyhavn (€102).
    const status = copy.passport.statusLine(4, 30, 1500 - 70 - 102);
    expect(screen.getByText(status)).toBeInTheDocument();
    const print = within(
      screen.getByRole("tabpanel", { name: /^Album/ }),
    ).getByRole("button", { name: /^Nyhavn canal tour, Copenhagen/ });
    fireEvent.click(print);
    expect(screen.getByRole("dialog")).toBeInTheDocument();

    window.history.back();
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    await new Promise((resolve) => setTimeout(resolve, 30));
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.passport.mode.explorer,
      }),
    ).toBeInTheDocument();
    expect(print).toHaveFocus();
    expect(screen.getByText(status)).toBeInTheDocument();
  });
});

describe("Story 2.5 / FR-13 journey ended", () => {
  it("the ended journey shows the Journey summary: no passport strip, and its Menu has no Album", async () => {
    startOnMap();
    fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
    fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.route.primary(copy.route.verb.bus, 70),
      }),
    );
    fireEvent.click(
      screen.getByRole("button", { name: copy.arrival.passThrough }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    fireEvent.click(screen.getByRole("button", { name: /^Bergen/ }));
    fireEvent.click(screen.getByRole("radio", { name: /^Train/ }));
    fireEvent.click(
      screen.getByRole("button", { name: copy.route.continueHome(110) }),
    );
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.home.primary(copy.home.verb.train, 110),
      }),
    );

    // Story 3.3: the Journey summary replaces the Map once the journey ends.
    expect(
      await screen.findByRole("heading", {
        name: copy.sum.notReached.headline,
      }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: /^Explorer passport/ }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: copy.passport.mode.explorer }),
    ).not.toBeInTheDocument();
    // The reduced menu (D5, FR-13): "How to play" and "New journey", no Album.
    fireEvent.click(screen.getByRole("button", { name: copy.menu.open }));
    const menu = await screen.findByRole("dialog", { name: copy.menu.title });
    expect(
      within(menu).getByRole("button", { name: copy.menu.newJourney }),
    ).toBeInTheDocument();
    expect(
      within(menu).queryByRole("button", { name: copy.menu.album }),
    ).not.toBeInTheDocument();
  });
});
