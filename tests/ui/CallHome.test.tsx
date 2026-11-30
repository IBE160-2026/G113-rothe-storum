// @vitest-environment jsdom
// Story 3.2 Call home sheet (FR-12; AD-10: describe blocks start with the FR
// id). The app tests play the travel-only path on the real content that
// makes call home offered: Bergen → Istanbul (plane, €250), → Sydney (plane,
// €600), → Istanbul (plane, €600): €50 left, 5 days used, 0 stamps, and every
// route from Istanbul costs more than €50. The sheet's stamp variant is
// rendered on its own with callHomeStatus() of a prepared UJ-2 state, since
// stamps need city days (Story 2.4).
import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { StrictMode, createRef, useState } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { ContentProvider } from "../../src/app/content";
import { JourneyProvider, useJourney } from "../../src/app/store";
import { createDeviceStorage } from "../../src/app/storage";
import { loadContent } from "../../src/content/load";
import { apply, startJourney, travel } from "../../src/rules/apply";
import { callHomeStatus } from "../../src/rules/queries";
import type { GameState, PlaceId } from "../../src/rules/types";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";
import { MapScreen } from "../../src/ui/screens/MapScreen";
import { CallHomeSheet } from "../../src/ui/sheets/CallHomeSheet";

const content = loadContent();

function startOnMap({ strict = false } = {}) {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  const app = <App storage={storage} />;
  render(strict ? <StrictMode>{app}</StrictMode> : app);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

async function fly(to: string, price: number) {
  fireEvent.click(screen.getByRole("button", { name: new RegExp(`^${to}`) }));
  fireEvent.click(screen.getByRole("radio", { name: /^Plane/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.plane, price),
    }),
  );
  await screen.findByRole("dialog", { name: copy.arrival.welcome(to) });
}

async function passThrough() {
  fireEvent.click(
    screen.getByRole("button", { name: copy.arrival.passThrough }),
  );
  await waitFor(() =>
    expect(
      screen.queryByRole("button", { name: copy.arrival.passThrough }),
    ).not.toBeInTheDocument(),
  );
}

/** Ends in Istanbul with €50 and the arrival card still open. */
async function travelUntilOffered() {
  await fly("Istanbul", 250);
  await passThrough();
  await fly("Sydney", 600);
  await passThrough();
  await fly("Istanbul", 600);
}

const callHomeDialog = () =>
  screen.findByRole("dialog", { name: copy.call.title });

const mapHeading = () =>
  screen.getByRole("heading", { level: 1, name: copy.map.heading });

/** Lets queued timers and popstate events run. */
const settle = () => act(() => new Promise((r) => setTimeout(r, 30)));

beforeEach(() => {
  window.history.replaceState(null, "");
});

afterEach(() => {
  vi.restoreAllMocks();
});

describe("FR-12 call home sheet in the app", () => {
  it("opens by itself once the arrival card closes, with the cost first (no stamps)", async () => {
    startOnMap();
    await travelUntilOffered();
    // D4: the arrival card comes first; no Call home over it.
    await settle();
    expect(
      screen.queryByRole("dialog", { name: copy.call.title }),
    ).not.toBeInTheDocument();

    await passThrough();
    const sheet = await callHomeDialog();
    expect(
      within(sheet).getByRole("heading", { name: copy.call.title }),
    ).toHaveFocus();
    expect(sheet).toHaveAttribute("aria-modal", "true");
    expect(screen.getByRole("main")).toHaveAttribute("inert");
    // call.noStamps: 0 stamps, nothing to remove, no ring.
    expect(
      within(sheet).getByText(copy.call.noStamps.cost(7)),
    ).toBeInTheDocument();
    expect(
      within(sheet).getByText(copy.call.endsWithoutGoal),
    ).toBeInTheDocument();
    expect(sheet.querySelector('[data-row="day"]')).toHaveTextContent(
      "Day 6 → to 13",
    );
    expect(
      within(sheet).getByText(copy.call.noStamps.stamps),
    ).toBeInTheDocument();
    expect(sheet.querySelector("[data-removed]")).toBeNull();
    expect(sheet.querySelector('[data-row="home"]')).toHaveTextContent(
      "Fly home to Bergen",
    );
    expect(
      within(sheet).getByRole("button", { name: copy.call.notNow }),
    ).toBeInTheDocument();
    expect(
      within(sheet).getByRole("button", { name: copy.call.primary }),
    ).not.toHaveAttribute("aria-disabled");
  });

  it("Not now closes it, focus goes to the Map headline, and it does not reopen by itself", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    const sheet = await callHomeDialog();

    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.call.notNow }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(mapHeading()).toHaveFocus();
    await settle();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();

    // Leaving the Map and coming back remounts it: still no auto-open.
    fireEvent.click(screen.getByRole("button", { name: copy.menu.open }));
    fireEvent.click(screen.getByRole("button", { name: /^How to play/ }));
    fireEvent.click(
      screen.getByRole("button", { name: copy.intro.backToJourney }),
    );
    await settle();
    expect(
      screen.queryByRole("dialog", { name: copy.call.title }),
    ).not.toBeInTheDocument();
    // The offer itself stays: the card still has the button.
    expect(
      screen.getByRole("button", { name: copy.map.card.callHome }),
    ).toBeInTheDocument();
  });

  it("Esc closes it like Not now", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    const sheet = await callHomeDialog();
    fireEvent.keyDown(sheet, { key: "Escape" });
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(mapHeading()).toHaveFocus();
  });

  it("reopens from Call home on the city-day card, and focus returns to it", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    fireEvent.click(
      within(await callHomeDialog()).getByRole("button", {
        name: copy.call.notNow,
      }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );

    const button = screen.getByRole("button", { name: copy.map.card.callHome });
    fireEvent.click(button);
    const sheet = await callHomeDialog();
    expect(
      within(sheet).getByRole("heading", { name: copy.call.title }),
    ).toHaveFocus();
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.call.notNow }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(button).toHaveFocus();
  });

  it("in the route sheet, Call home replaces the primary and swaps the content; Not now swaps back (D1)", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    fireEvent.click(
      within(await callHomeDialog()).getByRole("button", {
        name: copy.call.notNow,
      }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );

    fireEvent.click(screen.getByRole("button", { name: /^Rome/ }));
    const route = screen.getByRole("dialog", {
      name: copy.route.header("Istanbul", "Rome"),
    });
    expect(
      within(route).queryByRole("button", { name: copy.route.choose }),
    ).not.toBeInTheDocument();
    expect(
      within(route).getByText(copy.route.noneFits("Istanbul", 50)),
    ).toBeInTheDocument();
    fireEvent.click(
      within(route).getByRole("button", { name: copy.call.primary }),
    );

    // The same dialog now holds the Call home content; one sheet only.
    expect(screen.getAllByRole("dialog")).toHaveLength(1);
    const swapped = screen.getByRole("dialog", { name: copy.call.title });
    expect(
      within(swapped).getByRole("heading", { name: copy.call.title }),
    ).toHaveFocus();
    expect(
      within(swapped).getByText(copy.call.endsWithoutGoal),
    ).toBeInTheDocument();

    fireEvent.click(
      within(swapped).getByRole("button", { name: copy.call.notNow }),
    );
    const back = screen.getByRole("dialog", {
      name: copy.route.header("Istanbul", "Rome"),
    });
    expect(
      within(back).getByRole("heading", {
        name: copy.route.header("Istanbul", "Rome"),
      }),
    ).toHaveFocus();
  });

  it("confirming shows the summary: Called home, Goal not reached", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    fireEvent.click(
      within(await callHomeDialog()).getByRole("button", {
        name: copy.call.primary,
      }),
    );

    expect(
      await screen.findByRole("heading", {
        level: 1,
        name: copy.sum.notReached.headline,
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByText(copy.sum.notReached.calledHome),
    ).toBeInTheDocument();
    expect(screen.getByText(copy.sum.notReached.goal)).toBeInTheDocument();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
  });

  it("confirming from the route sheet also ends on the summary", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    fireEvent.click(
      within(await callHomeDialog()).getByRole("button", {
        name: copy.call.notNow,
      }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    fireEvent.click(screen.getByRole("button", { name: /^Tokyo/ }));
    fireEvent.click(
      within(
        screen.getByRole("dialog", {
          name: copy.route.header("Istanbul", "Tokyo"),
        }),
      ).getByRole("button", { name: copy.call.primary }),
    );
    fireEvent.click(
      within(screen.getByRole("dialog", { name: copy.call.title })).getByRole(
        "button",
        { name: copy.call.primary },
      ),
    );
    expect(
      await screen.findByText(copy.sum.notReached.calledHome),
    ).toBeInTheDocument();
  });

  it("a new journey resets once-per-stay: the sheet opens by itself again at the same place", async () => {
    startOnMap();
    await travelUntilOffered();
    await passThrough();
    fireEvent.click(
      within(await callHomeDialog()).getByRole("button", {
        name: copy.call.primary,
      }),
    );
    fireEvent.click(
      await screen.findByRole("button", { name: copy.sum.footer.newJourney }),
    );
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );

    await travelUntilOffered();
    await passThrough();
    expect(await callHomeDialog()).toBeInTheDocument();
  });

  it("in StrictMode the auto-open pushes one history entry, and Back closes it", async () => {
    startOnMap({ strict: true });
    await travelUntilOffered();
    await settle();
    const push = vi.spyOn(window.history, "pushState");
    await passThrough();
    await callHomeDialog();
    await settle();
    expect(push).toHaveBeenCalledTimes(1);
    expect(
      screen.getByRole("dialog", { name: copy.call.title }),
    ).toBeInTheDocument();

    window.history.back();
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    await settle();
    expect(push).toHaveBeenCalledTimes(1);
  });
});

/**
 * Plays the travel-only path through the store with no Map mounted, then
 * mounts the Map: the case of coming back to the Map with the offer pending
 * (from City day, Story 2.4), where the auto-open runs on mount.
 */
function MountLater() {
  const { state, dispatch } = useJourney();
  const [shown, setShown] = useState(false);
  const [autoShownAt, setAutoShownAt] = useState<PlaceId | null>(null);
  if (shown && state.game !== null) {
    return (
      <MapScreen
        onOpenMenu={() => {}}
        menuButtonRef={createRef()}
        inert={false}
        callHomeAutoShownAt={autoShownAt}
        onCallHomeAutoShown={setAutoShownAt}
      />
    );
  }
  return (
    <button
      type="button"
      onClick={() => {
        dispatch(startJourney({ name: "" }));
        dispatch(travel({ to: "istanbul", mode: "plane" }));
        dispatch(travel({ to: "sydney", mode: "plane" }));
        dispatch(travel({ to: "istanbul", mode: "plane" }));
        setShown(true);
      }}
    >
      play
    </button>
  );
}

describe("FR-12 call home auto-open on Map mount", () => {
  it("in StrictMode pushes one history entry on mount, and Back closes the sheet", async () => {
    render(
      <StrictMode>
        <ContentProvider>
          <JourneyProvider>
            <MountLater />
          </JourneyProvider>
        </ContentProvider>
      </StrictMode>,
    );
    const push = vi.spyOn(window.history, "pushState");
    fireEvent.click(screen.getByRole("button", { name: "play" }));
    await callHomeDialog();
    await settle();
    expect(push).toHaveBeenCalledTimes(1);
    expect(
      screen.getByRole("dialog", { name: copy.call.title }),
    ).toBeInTheDocument();

    window.history.back();
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    // Once per stay, also on mount: it does not reopen by itself.
    await settle();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
  });
});

function started(overrides: Partial<GameState>): GameState {
  const result = apply(null, startJourney({ name: "Jonas" }), content);
  if (!result.ok) throw new Error("startJourney rejected");
  return { ...result.state, ...overrides };
}

describe("FR-12 call home sheet content", () => {
  /** UJ-2: Jonas in Rome with €20 after 10 days, 4 stamps. */
  const jonas = started({
    position: "rome",
    money: 20,
    daysUsed: 10,
    stamps: ["new-york", "paris", "london", "rome"].map((id, i) => ({
      id,
      day: i + 2,
    })),
  });

  function renderSheet(game: GameState) {
    const status = callHomeStatus(game, content);
    const onConfirm = vi.fn();
    const onClose = vi.fn();
    const stamps = game.stamps.map((s) => {
      const dest = content.destinations.find((d) => d.id === s.id);
      return {
        id: s.id,
        name: dest?.name ?? s.id,
        code: dest?.iata ?? "",
        angle: dest?.stampAngle ?? 0,
      };
    });
    render(
      <ContentProvider>
        <CallHomeSheet
          status={status}
          daysUsed={game.daysUsed}
          daysTotal={30}
          stamps={stamps}
          goalStamps={5}
          homeName="Bergen"
          money={game.money}
          onClose={onClose}
          onConfirm={onConfirm}
        />
      </ContentProvider>,
    );
    return { status, onConfirm, onClose };
  }

  it("UJ-2: shows 7 days and one stamp, Day 11 → 18, Stamps 4 → 3 (Rome removed), Slot 4 empties", () => {
    const { status } = renderSheet(jonas);
    expect(status.offered).toBe(true);
    const sheet = screen.getByRole("dialog", { name: copy.call.title });
    expect(within(sheet).getByText(/^This costs/)).toHaveTextContent(
      copy.call.cost(7, 1),
    );
    expect(
      within(sheet).getByText(copy.call.endsWithoutGoal),
    ).toBeInTheDocument();
    expect(sheet.querySelector('[data-row="day"]')).toHaveTextContent(
      "Day 11 → to 18",
    );
    expect(sheet.querySelector('[data-row="stamps"]')).toHaveTextContent(
      "Stamps 4 → to 3 (Rome removed)",
    );
    expect(sheet.querySelector('[data-row="stamps"]')).toHaveTextContent(
      "Slot 4 empties",
    );
    // The removed stamp: one static dashed ring, not colour alone.
    const removed = sheet.querySelectorAll("[data-removed]");
    expect(removed).toHaveLength(1);
    expect(sheet.querySelector('[data-row="home"]')).toHaveTextContent(
      "Fly home to Bergen",
    );
  });

  it("the primary confirms, Not now and × close; Tab wraps inside", () => {
    const { onConfirm, onClose } = renderSheet(jonas);
    const sheet = screen.getByRole("dialog", { name: copy.call.title });
    const primary = within(sheet).getByRole("button", {
      name: copy.call.primary,
    });
    fireEvent.click(primary);
    expect(onConfirm).toHaveBeenCalledTimes(1);
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.call.notNow }),
    );
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.call.close }),
    );
    expect(onClose).toHaveBeenCalledTimes(2);

    primary.focus();
    fireEvent.keyDown(primary, { key: "Tab" });
    expect(
      within(sheet).getByRole("button", { name: copy.call.close }),
    ).toHaveFocus();
  });

  it("an unavailable call home cannot be confirmed and says why", () => {
    const game = jonas;
    const status = { ...callHomeStatus(game, content) };
    const onConfirm = vi.fn();
    render(
      <CallHomeSheet
        status={{ ...status, available: false, reason: "NOT_ENOUGH_MONEY" }}
        daysUsed={game.daysUsed}
        daysTotal={30}
        stamps={[]}
        goalStamps={5}
        homeName="Bergen"
        money={game.money}
        onClose={() => {}}
        onConfirm={onConfirm}
      />,
    );
    const primary = screen.getByRole("button", { name: copy.call.primary });
    expect(primary).toHaveAttribute("aria-disabled", "true");
    fireEvent.click(primary);
    expect(onConfirm).not.toHaveBeenCalled();
    expect(
      screen.getByText(copy.call.unavailable("NOT_ENOUGH_MONEY", 20)),
    ).toBeInTheDocument();
  });
});
