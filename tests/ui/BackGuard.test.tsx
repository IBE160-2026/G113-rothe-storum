// @vitest-environment jsdom
// #100 (spec-gh-100, D4 of Stories 1.6, 3.2, 3.3): the journey guard. Browser
// Back on the Map with nothing open, on the Can't-continue sheet and on the
// Journey summary keeps the player (EXPERIENCE → IA → Back navigation). These
// tests use jsdom's real history: back() pops an entry and sends popstate
// later, as a browser does. Every test starts from a marked base entry, so
// `history.state` shows whether only the guard was left behind.
// - Out of days (4-day journey, as in CantContinue.test.tsx): Bergen →
//   Copenhagen → Paris by bus ends the journey away from home.
// - Rejected start (#50, as in App.startRejected.test.tsx): the action
//   creator asks for "nomad", which core content does not have.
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

const journey = vi.hoisted(() => ({ totalDays: 30 }));
const reject = vi.hoisted(() => ({ on: false }));

vi.mock("../../src/content/load", async (importOriginal) => {
  const actual =
    await importOriginal<typeof import("../../src/content/load")>();
  return {
    ...actual,
    loadContent: () => {
      const content = actual.loadContent();
      return {
        ...content,
        config: {
          ...content.config,
          modes: {
            ...content.config.modes,
            explorer: {
              ...content.config.modes.explorer,
              totalDays: journey.totalDays,
            },
          },
        },
      };
    },
  };
});

vi.mock("../../src/rules/apply", async (importOriginal) => {
  const actual = await importOriginal<typeof import("../../src/rules/apply")>();
  return {
    ...actual,
    startJourney: (payload: { name: string }) =>
      actual.startJourney(reject.on ? { ...payload, mode: "nomad" } : payload),
  };
});

const BASE = { backGuardTestBase: true };

let push: ReturnType<typeof vi.spyOn>;
let back: ReturnType<typeof vi.spyOn>;

beforeEach(() => {
  window.localStorage.clear();
  window.history.replaceState(BASE, "");
  push = vi.spyOn(window.history, "pushState");
  back = vi.spyOn(window.history, "back");
});

afterEach(() => {
  journey.totalDays = 30;
  reject.on = false;
  vi.restoreAllMocks();
});

/** Lets every pending popstate (and a deferred push) arrive. */
const settle = () => act(() => new Promise((r) => setTimeout(r, 30)));

/** Browser Back: pops one entry; its popstate arrives later. */
async function pressBack() {
  act(() => {
    window.history.back();
  });
  await settle();
}

/** Entries the app has on the history stack: pushes minus back() calls. */
const entries = () => push.mock.calls.length - back.mock.calls.length;

function startOnMap() {
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

const mapHeading = () =>
  screen.queryByRole("heading", { level: 1, name: copy.map.heading });
const startButton = () =>
  screen.queryByRole("button", { name: copy.start.howToPlay });

function trip(to: string, price: number) {
  fireEvent.click(screen.getByRole("button", { name: new RegExp(`^${to}`) }));
  fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.bus, price),
    }),
  );
}

/**
 * `history.length` right after the first start: the guard was pushed on the
 * base entry, which drops every forward entry, so this is base index + 2.
 */
let lengthWithOneGuard = 0;

/** 4-day journey: Copenhagen, pass through, then Paris ends it. */
async function playOutOfDays() {
  journey.totalDays = 4;
  startOnMap();
  lengthWithOneGuard = window.history.length;
  trip("Copenhagen", 70);
  fireEvent.click(
    await screen.findByRole("button", { name: copy.arrival.passThrough }),
  );
  await waitFor(() =>
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
  );
  trip("Paris", 70);
  await settle();
  return screen.getByRole("dialog", {
    name: copy.end.outOfDays.headline("Paris"),
  });
}

describe("#100 Back on the Map", () => {
  it("stays on the Map, same state, focus not moved", async () => {
    startOnMap();
    await settle();
    expect(entries()).toBe(1);
    expect(window.history.state).toEqual({ worldboundSheet: true });
    const focused = document.activeElement;
    const day = screen.getByText(copy.status.day(1, 30));

    await pressBack();

    expect(mapHeading()).toBeInTheDocument();
    expect(screen.getByText(copy.status.day(1, 30))).toBe(day);
    expect(document.activeElement).toBe(focused);
    // Re-pushed: still exactly one guard entry.
    expect(entries()).toBe(1);
    expect(window.history.state).toEqual({ worldboundSheet: true });
  });

  it("stays on the Map after Back twice", async () => {
    startOnMap();
    await pressBack();
    await pressBack();
    expect(mapHeading()).toBeInTheDocument();
    expect(entries()).toBe(1);
  });

  it("closes an open route sheet first (as today); a second Back also stays", async () => {
    startOnMap();
    fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
    expect(screen.getByRole("dialog")).toBeInTheDocument();
    expect(entries()).toBe(2);

    await pressBack();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(mapHeading()).toBeInTheDocument();
    expect(entries()).toBe(1);

    await pressBack();
    expect(mapHeading()).toBeInTheDocument();
    expect(entries()).toBe(1);
  });

  it("closes the Menu sheet (no entry of its own), focus on Menu, guard kept", async () => {
    startOnMap();
    await settle();
    const menuButton = screen.getByRole("button", { name: copy.menu.open });
    fireEvent.click(menuButton);
    expect(screen.getByRole("dialog")).toBeInTheDocument();

    await pressBack();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(mapHeading()).toBeInTheDocument();
    expect(menuButton).toHaveFocus();
    expect(entries()).toBe(1);
    expect(window.history.state).toEqual({ worldboundSheet: true });
  });
});

describe("#100 Back on the Can't-continue sheet and the Journey summary", () => {
  it("Can't-continue stays; only See your journey moves on; the summary stays", async () => {
    const sheet = await playOutOfDays();
    expect(entries()).toBe(1);

    await pressBack();
    expect(sheet).toBeInTheDocument();
    expect(entries()).toBe(1);

    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.end.seeJourney }),
    );
    const headline = await screen.findByRole("heading", {
      level: 1,
      name: copy.sum.failed.headline,
    });

    await pressBack();
    expect(headline).toBeInTheDocument();
    await pressBack();
    expect(headline).toBeInTheDocument();
    expect(entries()).toBe(1);
  });

  it("New journey goes to Start with the guard popped; the next journey has exactly one guard", async () => {
    const sheet = await playOutOfDays();
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.end.seeJourney }),
    );
    fireEvent.click(
      await screen.findByRole("button", { name: copy.sum.footer.newJourney }),
    );
    expect(startButton()).toBeInTheDocument();
    await settle();
    expect(entries()).toBe(0);
    expect(window.history.state).toEqual(BASE);

    // Back on Start: nobody owns an entry, so the app does not react.
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    expect(startButton()).toBeInTheDocument();

    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );
    await settle();
    expect(mapHeading()).toBeInTheDocument();
    expect(entries()).toBe(1);
    expect(window.history.state).toEqual({ worldboundSheet: true });
    // One guard right above the base entry, not two.
    expect(window.history.length).toBe(lengthWithOneGuard);
  });

  it("New journey from the reduced menu pops the guard too", async () => {
    const sheet = await playOutOfDays();
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.end.seeJourney }),
    );
    fireEvent.click(
      await screen.findByRole("button", { name: copy.menu.open }),
    );
    expect(entries()).toBe(1); // the menu has no entry of its own
    const menu = screen.getByRole("dialog");
    fireEvent.click(
      within(menu).getByRole("button", { name: copy.menu.newJourney }),
    );
    expect(startButton()).toBeInTheDocument();
    await settle();
    expect(entries()).toBe(0);
    expect(window.history.state).toEqual(BASE);
  });
});

describe("#100 rejected start (#50)", () => {
  it("stays on Start with no guard left behind", async () => {
    reject.on = true;
    startOnMap();
    expect(startButton()).toBeInTheDocument();
    expect(mapHeading()).not.toBeInTheDocument();
    await settle();
    expect(entries()).toBe(0);
    expect(window.history.state).toEqual(BASE);
  });
});

describe("#100 in-journey Intro", () => {
  it("Back from Menu → How to play returns to the Map, guard kept", async () => {
    startOnMap();
    fireEvent.click(screen.getByRole("button", { name: copy.menu.open }));
    fireEvent.click(
      within(screen.getByRole("dialog")).getByRole("button", {
        name: copy.menu.howToPlay,
      }),
    );
    expect(mapHeading()).not.toBeInTheDocument();
    await settle();
    expect(entries()).toBe(1);

    await pressBack();
    expect(mapHeading()).toBeInTheDocument();
    expect(entries()).toBe(1);
    expect(window.history.state).toEqual({ worldboundSheet: true });
  });
});
