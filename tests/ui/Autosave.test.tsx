// @vitest-environment jsdom
// Story 6.1 autosave and continue journey, through the whole app (FR-20,
// FR-2, AD-8). A "reload" is a new App on the same localStorage. The saved
// games are made by apply on the real content, never by hand, except where a
// test needs a broken save.
import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { beforeEach, describe, expect, it } from "vitest";
import { parseSave, toSave } from "../../src/app/save";
import { createDeviceStorage } from "../../src/app/storage";
import { loadContent } from "../../src/content/load";
import {
  apply,
  spendCityDay,
  startJourney,
  travel,
} from "../../src/rules/apply";
import { callHomeStatus } from "../../src/rules/queries";
import type { Action, GameState } from "../../src/rules/types";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";

const content = loadContent();
const KEY = "worldbound.journey";

function play(...actions: Action[]): GameState {
  let game: GameState | null = null;
  for (const action of actions) {
    const result = apply(game, action, content);
    if (!result.ok) throw new Error(`rejected: ${result.reason}`);
    game = result.state;
  }
  return game as GameState;
}

/** Ingrid in Paris on Day 4 with €1,143, one stamp and the Louvre. */
const paris = play(
  startJourney({ name: "Ingrid" }),
  travel({ to: "paris", mode: "plane" }),
  spendCityDay({ sightIds: [] }),
  spendCityDay({ sightIds: ["paris-louvre"] }),
);

const storage = () => createDeviceStorage(window.localStorage);
const button = (name: string | RegExp) => screen.getByRole("button", { name });
const savedCard = () => screen.getByRole("group", { name: /^Saved journey:/ });

/** A new page load with `game` saved. */
function openWith(game: GameState) {
  window.localStorage.setItem(KEY, toSave(game));
  return render(<App storage={storage()} />);
}

beforeEach(() => {
  window.localStorage.clear();
});

describe("FR-20 autosave after every accepted action", () => {
  it("saves the new journey as { schemaVersion: 1, state } as soon as it starts", () => {
    storage().markIntroSeen();
    render(<App storage={storage()} />);
    expect(window.localStorage.getItem(KEY)).toBeNull();

    fireEvent.change(screen.getByRole("textbox", { name: /Your name/ }), {
      target: { value: "Ada" },
    });
    fireEvent.click(button(copy.start.newJourney));
    const stored = JSON.parse(window.localStorage.getItem(KEY) ?? "null");
    expect(stored.schemaVersion).toBe(1);
    expect(stored.state).toMatchObject({
      travellerName: "Ada",
      position: "home",
      money: 1500,
      daysUsed: 0,
    });
  });

  it("saves no UI state: only the game", () => {
    storage().markIntroSeen();
    render(<App storage={storage()} />);
    fireEvent.click(button(copy.start.newJourney));
    const stored = JSON.parse(window.localStorage.getItem(KEY) ?? "null");
    expect(Object.keys(stored)).toEqual(["schemaVersion", "state"]);
    expect(Object.keys(stored.state).sort()).toEqual(Object.keys(paris).sort());
  });
});

describe("FR-20 FR-2 continue a saved journey", () => {
  it("shows Welcome back and the card, not the form, and skips the intro without the intro flag", () => {
    openWith(paris);

    expect(screen.getByText(copy.start.welcomeBack)).toBeInTheDocument();
    expect(savedCard()).toHaveAccessibleName(
      "Saved journey: Ingrid · Explorer · Day 4 of 30 · Paris · €1,143 · 1/5",
    );
    expect(within(savedCard()).getByText("Ingrid")).toBeInTheDocument();
    expect(within(savedCard()).getByText("1 of 5 stamps")).toBeInTheDocument();
    expect(
      screen.queryByRole("textbox", { name: /Your name/ }),
    ).not.toBeInTheDocument();
    expect(
      screen.getByText(copy.start.replaces, { exact: false }),
    ).toBeInTheDocument();

    fireEvent.click(button(copy.start.continueJourney));
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
    expect(screen.getByText("Day 4 of 30")).toBeInTheDocument();
    expect(screen.getByText("€1,143")).toBeInTheDocument();
    // No arrival card on continue.
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    // A returning player keeps skipping the intro.
    expect(storage().introSeen()).toBe(true);
  });

  it("the next accepted action after Continue saves again", () => {
    openWith(paris);
    fireEvent.click(button(copy.start.continueJourney));
    expect(parseSave(window.localStorage.getItem(KEY), content)).toEqual(paris);

    fireEvent.click(button(/^Rome/));
    fireEvent.click(screen.getByRole("radio", { name: /^Train/ }));
    fireEvent.click(button("Take the train · €90"));
    expect(parseSave(window.localStorage.getItem(KEY), content)).toEqual({
      ...paris,
      position: "rome",
      money: 1053,
      daysUsed: 4,
    });
  });

  it("a saved ended journey continues to the Journey summary", () => {
    const ended = play(
      startJourney({ name: "Ingrid" }),
      travel({ to: "copenhagen", mode: "bus" }),
      travel({ to: "home", mode: "bus" }),
    );
    expect(ended.outcome).toBe("goalNotReached");
    openWith(ended);
    fireEvent.click(button(copy.start.continueJourney));
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.sum.notReached.headline,
      }),
    ).toBeInTheDocument();
  });

  it("a saved failed journey shows the Can't-continue sheet first, then the summary", () => {
    // Bergen → Copenhagen, then Paris and back by bus until Day 30 runs out
    // in Copenhagen with money left: out of days (apply decides).
    const legs: Action[] = [travel({ to: "copenhagen", mode: "bus" })];
    for (let i = 0; i < 7; i++) {
      legs.push(travel({ to: "paris", mode: "bus" }));
      legs.push(travel({ to: "copenhagen", mode: "bus" }));
    }
    const failed = play(startJourney({ name: "Ingrid" }), ...legs);
    expect(failed).toMatchObject({
      outcome: "failed",
      failReason: "outOfDays",
      position: "copenhagen",
    });
    openWith(failed);
    fireEvent.click(button(copy.start.continueJourney));

    const sheet = screen.getByRole("dialog", {
      name: copy.end.outOfDays.headline("Copenhagen"),
    });
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.end.seeJourney }),
    );
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.sum.failed.headline,
      }),
    ).toBeInTheDocument();
  });

  it("a journey where call home is offered continues without the Call home sheet opening by itself", async () => {
    const broke = play(
      startJourney({ name: "Ingrid" }),
      travel({ to: "istanbul", mode: "plane" }),
      travel({ to: "sydney", mode: "plane" }),
      travel({ to: "istanbul", mode: "plane" }),
    );
    expect(callHomeStatus(broke, content).offered).toBe(true);
    openWith(broke);
    fireEvent.click(button(copy.start.continueJourney));
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
    await act(() => new Promise((r) => setTimeout(r, 30)));
    expect(
      screen.queryByRole("dialog", { name: copy.call.title }),
    ).not.toBeInTheDocument();
  });
});

describe("FR-20 FR-1 New journey with a saved journey asks first", () => {
  it("Keep my journey returns to the card unchanged; the confirm focuses its title", () => {
    openWith(paris);
    fireEvent.click(button(copy.start.newJourney));

    const title = screen.getByRole("heading", {
      name: copy.menu.confirm.title,
    });
    expect(title).toHaveFocus();
    expect(
      screen.getByText(
        "Ingrid's journey (Paris, Day 4, 1 stamp) will be lost. It can't be brought back.",
      ),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: copy.start.continueJourney }),
    ).not.toBeInTheDocument();

    fireEvent.click(button(copy.menu.confirm.keep));
    expect(savedCard()).toBeInTheDocument();
    expect(button(copy.start.continueJourney)).toBeInTheDocument();
    expect(button(copy.start.newJourney)).toHaveFocus();
    expect(window.localStorage.getItem(KEY)).toBe(toSave(paris));
  });

  it("Start over removes the save, prefills the name, and the next start saves the new journey", () => {
    openWith(paris);
    fireEvent.click(button(copy.start.newJourney));
    fireEvent.click(button(copy.menu.confirm.startOver));

    expect(window.localStorage.getItem(KEY)).toBeNull();
    const name = screen.getByRole("textbox", { name: /Your name/ });
    expect(name).toHaveValue("Ingrid");
    expect(name).toHaveFocus();

    fireEvent.click(button(copy.start.newJourney));
    // The intro stays skipped for a returning player.
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
    expect(parseSave(window.localStorage.getItem(KEY), content)).toMatchObject({
      travellerName: "Ingrid",
      position: "home",
      daysUsed: 0,
      money: 1500,
    });
  });

  it("Start over after a journey with no name leaves the field empty", () => {
    openWith(play(startJourney({ name: "" })));
    fireEvent.click(button(copy.start.newJourney));
    expect(
      screen.getByText(
        "Your journey (Bergen, Day 1, No stamps) will be lost. It can't be brought back.",
      ),
    ).toBeInTheDocument();
    fireEvent.click(button(copy.menu.confirm.startOver));
    expect(screen.getByRole("textbox", { name: /Your name/ })).toHaveValue("");
  });
});

describe("FR-20 unreadable save and blocked storage", () => {
  it.each([
    ["corrupt JSON", "{oops"],
    ["a wrong version", JSON.stringify({ schemaVersion: 2, state: paris })],
    [
      "an unknown id",
      JSON.stringify({
        schemaVersion: 1,
        state: { ...paris, position: "oslo" },
      }),
    ],
  ])(
    "%s: removed, banner over an empty form, intro flag and name kept",
    async (_name, raw) => {
      const device = storage();
      device.markIntroSeen();
      device.setLastName("Ingrid");
      window.localStorage.setItem(KEY, raw);
      render(<App storage={storage()} />);

      expect(
        await screen.findByText(copy.start.unreadable.text, { exact: false }),
      ).toBeInTheDocument();
      expect(screen.getByRole("status")).toHaveTextContent(
        copy.start.unreadable.fresh,
      );
      expect(window.localStorage.getItem(KEY)).toBeNull();
      expect(screen.getByRole("textbox", { name: /Your name/ })).toHaveValue(
        "",
      );
      expect(
        screen.queryByRole("group", { name: /^Saved journey:/ }),
      ).not.toBeInTheDocument();
      expect(storage().introSeen()).toBe(true);
      expect(storage().lastName()).toBe("Ingrid");

      fireEvent.click(button(copy.start.unreadable.dismiss));
      expect(
        screen.queryByText(copy.start.unreadable.text, { exact: false }),
      ).not.toBeInTheDocument();
      // The Dismiss button is gone, so focus moves to the name field.
      expect(screen.getByRole("textbox", { name: /Your name/ })).toHaveFocus();
    },
  );

  it("storage blocked: no card, the can't-save line, and the game plays in memory", () => {
    render(<App storage={createDeviceStorage(null)} />);
    expect(screen.getByText(copy.start.storageOff)).toBeInTheDocument();
    expect(
      screen.queryByRole("group", { name: /^Saved journey:/ }),
    ).not.toBeInTheDocument();
    fireEvent.click(button(copy.start.newJourney));
    fireEvent.click(button(copy.intro.letsGo));
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
  });

  it("no can't-save line when storage works", async () => {
    render(<App storage={storage()} />);
    await waitFor(() =>
      expect(screen.queryByText(copy.start.storageOff)).not.toBeInTheDocument(),
    );
  });
});
