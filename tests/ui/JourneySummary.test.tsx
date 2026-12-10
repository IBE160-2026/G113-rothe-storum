// @vitest-environment jsdom
// Story 3.3 Journey summary (FR-7, FR-11, FR-13, FR-14; AD-10: describe blocks
// start with the FR id). The summary only reads the game state and content,
// so most tests render it with ended states built from apply() on the real
// content plus the end fields; the App tests play a real journey to its end.
// `startJourney` is wrapped so the #50 test can make apply reject it (as in
// App.startRejected.test.tsx); every other test passes it through unchanged.
import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { createRef } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { ContentProvider } from "../../src/app/content";
import { createDeviceStorage } from "../../src/app/storage";
import { loadContent } from "../../src/content/load";
import { apply, startJourney } from "../../src/rules/apply";
import type { GameState } from "../../src/rules/types";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";
import { JourneySummary } from "../../src/ui/screens/JourneySummary";

const reject = vi.hoisted(() => ({ on: false }));

vi.mock("../../src/rules/apply", async (importOriginal) => {
  const actual = await importOriginal<typeof import("../../src/rules/apply")>();
  return {
    ...actual,
    startJourney: (payload: { name: string }) =>
      actual.startJourney(reject.on ? { ...payload, mode: "nomad" } : payload),
  };
});

const content = loadContent();

function ended(name: string, overrides: Partial<GameState>): GameState {
  const result = apply(null, startJourney({ name }), content);
  if (!result.ok) throw new Error("startJourney rejected");
  return { ...result.state, ...overrides };
}

const stamps = (...ids: string[]) => ids.map((id, i) => ({ id, day: i + 3 }));

/** UJ-1: Ingrid, 16 days, 5 stamps, €423, two photos, goal reached. */
const UJ1 = ended("Ingrid", {
  daysUsed: 16,
  money: 423,
  stamps: stamps("copenhagen", "paris", "london", "rome", "istanbul"),
  album: [
    { id: "paris-eiffel-tower", day: 6 },
    { id: "paris-louvre", day: 7 },
  ],
  outcome: "goalReached",
});

/** UJ-2: Jonas called home from Rome: 17 days, 3 stamps, €20. */
const UJ2 = ended("Jonas", {
  daysUsed: 17,
  money: 20,
  stamps: stamps("new-york", "paris", "london"),
  calledHome: true,
  outcome: "goalNotReached",
});

function renderSummary(game: GameState) {
  const onNewJourney = vi.fn();
  render(
    <ContentProvider>
      <JourneySummary
        game={game}
        onNewJourney={onNewJourney}
        onOpenMenu={() => {}}
        menuButtonRef={createRef()}
        inert={false}
      />
    </ContentProvider>,
  );
  return onNewJourney;
}

const headline = () => screen.getByRole("heading", { level: 1 });
const stampList = () => screen.getByTestId("summary-stamps");
const goalLine = () => {
  const line = document.querySelector("[data-goal]");
  if (line === null) throw new Error("no goal line");
  return line;
};
const strandedTip = copy.sum.tip.stranded(7, 24);

beforeEach(() => {
  reject.on = false;
  window.localStorage.clear();
  window.history.replaceState(null, "");
});

afterEach(() => {
  vi.restoreAllMocks();
});

describe("FR-14 UJ-1 summary, goal reached", () => {
  it("shows the headline, the lede, Goal reached, five named stamps and the album, with no tip or tag", () => {
    renderSummary(UJ1);
    expect(headline()).toHaveTextContent("What an adventure, Ingrid.");
    expect(headline()).toHaveFocus();
    expect(
      screen.getByText("Journey complete · home in Bergen"),
    ).toBeInTheDocument();
    expect(
      screen.getByText("16 days, 5 stamps, safely home — a true explorer."),
    ).toBeInTheDocument();
    expect(goalLine()).toHaveTextContent("Goal reached");
    expect(goalLine()).toHaveAttribute("data-goal", "reached");

    const list = within(stampList());
    expect(list.getAllByRole("listitem")).toHaveLength(5);
    for (const city of ["Copenhagen", "Paris", "London", "Rome", "Istanbul"]) {
      expect(
        list.getByRole("img", { name: `${city} stamp` }),
      ).toBeInTheDocument();
      expect(list.getByText(city)).toBeInTheDocument();
    }

    expect(screen.getByText("16 days")).toBeInTheDocument();
    expect(screen.getByText("used of 30")).toBeInTheDocument();
    expect(screen.getByText("€423")).toBeInTheDocument();
    expect(screen.getByText("left over")).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: "Eiffel Tower, Paris, Day 6" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: "Louvre, Paris, Day 7" }),
    ).toBeInTheDocument();

    expect(screen.queryByText(copy.sum.tip.calledHome)).not.toBeInTheDocument();
    expect(screen.queryByText(strandedTip)).not.toBeInTheDocument();
    expect(
      screen.queryByText(copy.sum.notReached.calledHome),
    ).not.toBeInTheDocument();
    expect(
      screen.getByText("Every journey starts fresh from Bergen with €1,500."),
    ).toBeInTheDocument();
  });

  it("draws each stamp at its destination's stampAngle (D3)", () => {
    renderSummary(UJ1);
    for (const id of ["copenhagen", "paris", "london", "rome", "istanbul"]) {
      const dest = content.destinations.find((d) => d.id === id);
      if (dest === undefined) throw new Error(id);
      const stamp = screen.getByRole("img", { name: `${dest.name} stamp` });
      expect(stamp.style.transform).toBe(`rotate(${dest.stampAngle}deg)`);
    }
  });
});

describe("FR-14 FR-12 UJ-2 summary, called home", () => {
  it("shows Almost there, the lede with no next-time clause, the tag, two empty slots and the called-home tip", () => {
    renderSummary(UJ2);
    expect(headline()).toHaveTextContent("Almost there.");
    expect(screen.getByText("3 stamps, safely home.")).toBeInTheDocument();
    expect(screen.queryByText(/next time/)).not.toBeInTheDocument();
    expect(goalLine()).toHaveTextContent("Goal not reached");
    expect(goalLine()).toHaveAttribute("data-goal", "notReached");
    expect(screen.getByText("Called home")).toBeInTheDocument();

    // Empty slots are hidden from screen readers: only earned stamps are
    // exposed as list items.
    expect(within(stampList()).getAllByRole("listitem")).toHaveLength(3);
    const items = Array.from(stampList().querySelectorAll("li"));
    expect(items).toHaveLength(5);
    const names = within(stampList())
      .getAllByRole("img")
      .map((img) => img.getAttribute("aria-label"));
    expect(names).toEqual(["New York stamp", "Paris stamp", "London stamp"]);
    const empty = items.filter((li) => li.querySelector("svg") === null);
    expect(empty.map((li) => li.textContent)).toEqual(["4", "5"]);

    expect(screen.getByText("17 days")).toBeInTheDocument();
    expect(screen.getByText("€20")).toBeInTheDocument();
    expect(screen.getByText(copy.sum.tip.calledHome)).toBeInTheDocument();
    expect(screen.queryByText(strandedTip)).not.toBeInTheDocument();
  });
});

describe("FR-13 FR-14 failed summary, stranded and out of days", () => {
  it("stranded: the failed eyebrow with the city, the reason, Goal not reached and the stranded tip", () => {
    renderSummary(
      ended("Jonas", {
        position: "rome",
        daysUsed: 24,
        stamps: stamps("new-york", "paris", "london", "rome"),
        outcome: "failed",
        failReason: "stranded",
      }),
    );
    expect(screen.getByText("Journey over · in Rome")).toBeInTheDocument();
    expect(headline()).toHaveTextContent("The adventure ends here.");
    expect(
      screen.getByText(
        "Stranded in Rome — no way home in time. Every route teaches something — try again?",
      ),
    ).toBeInTheDocument();
    expect(goalLine()).toHaveTextContent("Goal not reached");
    expect(
      screen.getByText(
        "Calling home takes 7 days. If you're low on money, call by Day 24 so you still make it.",
      ),
    ).toBeInTheDocument();
    expect(within(stampList()).getAllByRole("img")).toHaveLength(4);
  });

  it("out of days: the reason with the city and no tip", () => {
    renderSummary(
      ended("Jonas", {
        position: "tokyo",
        daysUsed: 30,
        outcome: "failed",
        failReason: "outOfDays",
      }),
    );
    expect(screen.getByText("Journey over · in Tokyo")).toBeInTheDocument();
    expect(
      screen.getByText(
        "Out of days in Tokyo. Every route teaches something — try again?",
      ),
    ).toBeInTheDocument();
    expect(goalLine()).toHaveTextContent("Goal not reached");
    expect(screen.queryByText(strandedTip)).not.toBeInTheDocument();
    expect(screen.queryByText(copy.sum.tip.calledHome)).not.toBeInTheDocument();
  });
});

describe("FR-11 FR-14 not reached by travel", () => {
  it("3 stamps by travel: next time, 2 more, with no tag and no tip", () => {
    renderSummary(
      ended("Ada", {
        daysUsed: 20,
        stamps: stamps("copenhagen", "paris", "london"),
        outcome: "goalNotReached",
      }),
    );
    expect(headline()).toHaveTextContent("Almost there.");
    expect(
      screen.getByText("3 stamps, safely home — next time, 2 more."),
    ).toBeInTheDocument();
    expect(
      screen.queryByText(copy.sum.notReached.calledHome),
    ).not.toBeInTheDocument();
    expect(screen.queryByText(copy.sum.tip.calledHome)).not.toBeInTheDocument();
  });

  it("0 stamps by travel: No stamps, safely home — next time, 5 more.", () => {
    renderSummary(ended("Ada", { daysUsed: 4, outcome: "goalNotReached" }));
    expect(
      screen.getByText("No stamps, safely home — next time, 5 more."),
    ).toBeInTheDocument();
  });
});

describe("FR-14 FR-12 called home with 0 stamps (D9)", () => {
  it("reads No stamps, safely home. with no next-time clause, and shows the tag", () => {
    renderSummary(
      ended("Ada", {
        daysUsed: 12,
        calledHome: true,
        outcome: "goalNotReached",
      }),
    );
    expect(screen.getByText("No stamps, safely home.")).toBeInTheDocument();
    expect(screen.queryByText(/next time/)).not.toBeInTheDocument();
    expect(screen.getByText("Called home")).toBeInTheDocument();
  });
});

describe("FR-14 FR-1 traveller name", () => {
  it("names the summary after the traveller (D8)", () => {
    renderSummary(UJ2);
    expect(
      screen.getByRole("main", { name: "Jonas's journey" }),
    ).toBeInTheDocument();
  });

  it("without a name: Your journey, What an adventure. and Traveller on the cover", () => {
    renderSummary(ended("", goalOf(UJ1)));
    expect(
      screen.getByRole("main", { name: "Your journey" }),
    ).toBeInTheDocument();
    expect(headline()).toHaveTextContent(/^What an adventure\.$/);
    expect(screen.getByText("Traveller")).toBeInTheDocument();
  });

  it("shows the name on the passport cover", () => {
    renderSummary(UJ2);
    expect(screen.getByText("Jonas")).toBeInTheDocument();
    expect(screen.getByText("EXPLORER PASSPORT")).toBeInTheDocument();
    expect(screen.getByText("3/5")).toBeInTheDocument();
  });
});

/** The end fields of a state, to put on a state with another name. */
function goalOf(game: GameState): Partial<GameState> {
  const { daysUsed, money, stamps: s, album, outcome } = game;
  return { daysUsed, money, stamps: s, album, outcome };
}

describe("FR-14 empty album (D7)", () => {
  it("shows one dashed tile with the summary's text, not the Album tab's", () => {
    renderSummary(UJ2);
    expect(
      screen.getByText("No photos this time. Sights are optional."),
    ).toBeInTheDocument();
    expect(screen.queryByText(copy.polaroid.empty)).not.toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: /, Day \d+$/ }),
    ).not.toBeInTheDocument();
  });
});

describe("FR-14 polaroids on the summary", () => {
  it("a tap opens the Polaroid sheet, and closing it returns focus to the polaroid", () => {
    vi.spyOn(window.history, "back").mockImplementation(() => {});
    renderSummary(UJ1);
    const eiffel = screen.getByRole("button", {
      name: "Eiffel Tower, Paris, Day 6",
    });
    fireEvent.click(eiffel);
    const sheet = screen.getByRole("dialog", { name: "Eiffel Tower" });
    expect(screen.getByRole("main", { hidden: true })).toHaveAttribute("inert");

    fireEvent.click(within(sheet).getByRole("button", { name: "Close" }));
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(eiffel).toHaveFocus();
    expect(screen.getByRole("main")).not.toHaveAttribute("inert");
  });
});

describe("FR-25 rank title on the summary (Story 5.3, D4)", () => {
  const all = content.destinations.map((d) => d.id);
  const reachedWith = (n: number) =>
    ended("Ingrid", {
      daysUsed: 28,
      money: 12,
      stamps: stamps(...all.slice(0, n)),
      outcome: "goalReached",
    });

  it.each([
    [5, copy.rank.title.tourist],
    [6, copy.rank.title.globetrotter],
    [7, copy.rank.title.globetrotter],
    [8, copy.rank.title.worldbound],
  ])(
    "goal reached with %i stamps: Rank: %s, as text next to Goal reached",
    (n, title) => {
      renderSummary(reachedWith(n));
      const rank = screen.getByText(copy.rank.label(title));
      expect(rank.closest("[data-rank]")).not.toBeNull();
      expect(goalLine()).toHaveTextContent(copy.sum.reached.goal);
      expect(goalLine().parentElement).toContainElement(rank);
      // The lede is unchanged (D4).
      expect(
        screen.getByText(copy.sum.reached.lede(28, n, "explorer")),
      ).toBeInTheDocument();
    },
  );

  it("shows no rank title when the goal was not reached, called home or failed", () => {
    for (const game of [
      UJ2,
      ended("Ada", { stamps: stamps("paris"), outcome: "goalNotReached" }),
      ended("Ada", {
        position: "rome",
        stamps: stamps(...all.slice(0, 6)),
        outcome: "failed",
        failReason: "stranded",
      }),
    ]) {
      renderSummary(game);
      expect(screen.queryByText(/^Rank: /)).toBeNull();
      cleanup();
    }
  });
});

describe("FR-14 not colour alone", () => {
  it("the goal line has words and an icon when reached", () => {
    renderSummary(UJ1);
    expect(goalLine()).toHaveTextContent("Goal reached");
    expect(goalLine().querySelector("svg")).not.toBeNull();
  });

  it("the goal line has words and an icon when not reached", () => {
    renderSummary(UJ2);
    expect(goalLine()).toHaveTextContent("Goal not reached");
    expect(goalLine().querySelector("svg")).not.toBeNull();
  });
});

// Through the app: a real journey Bergen → Copenhagen → Bergen by bus ends
// at home with 0 stamps (goalNotReached by travel).
function startApp(name: string) {
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.change(screen.getByRole("textbox", { name: /Your name/ }), {
    target: { value: name },
  });
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

function travelBus(city: string, primary: string) {
  fireEvent.click(screen.getByRole("button", { name: new RegExp(`^${city}`) }));
  fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
  fireEvent.click(screen.getByRole("button", { name: primary }));
}

async function playToSummary(name = "Jonas") {
  startApp(name);
  travelBus("Copenhagen", copy.route.primary(copy.route.verb.bus, 70));
  // Story 2.3 (#83): a trip to a destination opens the Arrival fact card.
  const arrival = screen.getByRole("dialog", {
    name: copy.arrival.welcome("Copenhagen"),
  });
  fireEvent.click(
    within(arrival).getByRole("button", { name: copy.arrival.passThrough }),
  );
  await waitFor(() =>
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
  );
  travelBus("Bergen", copy.route.continueHome(70));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.home.primary(copy.home.verb.bus, 70),
    }),
  );
  await screen.findByRole("heading", {
    level: 1,
    name: copy.sum.notReached.headline,
  });
}

const onStart = () =>
  screen.queryByRole("button", { name: copy.start.howToPlay });

describe("FR-7 FR-13 FR-14 summary in the app", () => {
  it("arriving home shows the journey summary", async () => {
    await playToSummary();
    expect(
      screen.getByRole("main", { name: "Jonas's journey" }),
    ).toBeInTheDocument();
    expect(
      screen.getByText("No stamps, safely home — next time, 5 more."),
    ).toBeInTheDocument();
  });

  it("New journey opens Start with the last name prefilled", async () => {
    await playToSummary("Jonas");
    fireEvent.click(
      screen.getByRole("button", { name: copy.sum.footer.newJourney }),
    );
    expect(
      screen.queryByRole("heading", { name: copy.sum.notReached.headline }),
    ).not.toBeInTheDocument();
    expect(onStart()).toBeInTheDocument();
    expect(screen.getByRole("textbox", { name: /Your name/ })).toHaveValue(
      "Jonas",
    );
  });

  it("offers no game action: only the menu and New journey", async () => {
    await playToSummary();
    const names = screen
      .getAllByRole("button")
      .map((b) => b.getAttribute("aria-label") ?? b.textContent);
    expect(names).toEqual([copy.menu.open, copy.sum.footer.newJourney]);
    expect(screen.queryByRole("radio")).not.toBeInTheDocument();
    expect(screen.queryByText(/Call home/)).not.toBeInTheDocument();
    expect(screen.queryByText(/Plan the day/)).not.toBeInTheDocument();
  });

  it("the reduced menu has How to play and New journey; New journey goes straight to Start (D5)", async () => {
    await playToSummary("Jonas");
    fireEvent.click(screen.getByRole("button", { name: copy.menu.open }));
    const menu = screen.getByRole("dialog", { name: copy.menu.title });
    expect(screen.getByRole("main", { hidden: true })).toHaveAttribute("inert");
    const rows = within(menu)
      .getAllByRole("button")
      .map((b) => b.getAttribute("aria-label") ?? b.textContent);
    expect(rows).toEqual([
      copy.menu.close,
      copy.menu.howToPlay,
      copy.menu.newJourney,
    ]);

    fireEvent.click(
      within(menu).getByRole("button", { name: copy.menu.newJourney }),
    );
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(onStart()).toBeInTheDocument();
    expect(screen.getByRole("textbox", { name: /Your name/ })).toHaveValue(
      "Jonas",
    );
  });

  it("closing the menu returns focus to the menu button; How to play returns to the summary", async () => {
    await playToSummary();
    const menuButton = screen.getByRole("button", { name: copy.menu.open });
    fireEvent.click(menuButton);
    fireEvent.keyDown(screen.getByRole("dialog"), { key: "Escape" });
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(menuButton).toHaveFocus();
    expect(screen.getByRole("main")).not.toHaveAttribute("inert");

    fireEvent.click(menuButton);
    fireEvent.click(screen.getByRole("button", { name: copy.menu.howToPlay }));
    fireEvent.click(
      screen.getByRole("button", { name: copy.intro.backToJourney }),
    );
    expect(
      screen.getByRole("heading", {
        level: 1,
        name: copy.sum.notReached.headline,
      }),
    ).toBeInTheDocument();
  });

  it("the in-journey menu has no New journey row", () => {
    startApp("Jonas");
    fireEvent.click(screen.getByRole("button", { name: copy.menu.open }));
    expect(
      within(screen.getByRole("dialog")).queryByRole("button", {
        name: copy.menu.newJourney,
      }),
    ).not.toBeInTheDocument();
  });
});

describe("FR-1 #50 rejected start after a journey", () => {
  it("a rejected startJourney from Start keeps the player off the Map and the summary", async () => {
    await playToSummary("Jonas");
    fireEvent.click(
      screen.getByRole("button", { name: copy.sum.footer.newJourney }),
    );
    reject.on = true;
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );

    expect(
      screen.queryByRole("heading", { level: 1, name: copy.map.heading }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: copy.sum.notReached.headline }),
    ).not.toBeInTheDocument();
    expect(onStart()).toBeInTheDocument();

    reject.on = false;
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
  });
});
