// @vitest-environment jsdom
// Story 2.5 (FR-1, FR-3, FR-22, UX-DR1): the Passport screen, the passport
// strip and the "stamped" map label, one describe per acceptance criterion
// and I/O matrix row (spec-2-5). States are built from startJourney on the
// real content; counts, names and days are read from the state and content,
// never computed by the test (AD-3). D5: the FR-3 tests start with "FR-3".
import {
  fireEvent,
  getDefaultNormalizer,
  render,
  screen,
  waitFor,
  within,
} from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { ContentProvider } from "../../src/app/content";
import { loadContent } from "../../src/content/load";
import { apply, startJourney } from "../../src/rules/apply";
import { routesFrom } from "../../src/rules/queries";
import type { AlbumEntry, GameState, Stamp } from "../../src/rules/types";
import { StatusBar } from "../../src/ui/components/StatusBar";
import { VIEW, WorldMap } from "../../src/ui/components/WorldMap";
import { copy } from "../../src/ui/copy";
import { resetBackToClose } from "../../src/ui/hooks/useBackToClose";
import {
  PassportScreen,
  type PassportTab,
} from "../../src/ui/screens/PassportScreen";
import { MenuSheet } from "../../src/ui/sheets/MenuSheet";

const content = loadContent();
const cityName = (id: string) =>
  content.destinations.find((d) => d.id === id)?.name ?? id;
const sightName = (id: string) =>
  content.sights.find((s) => s.id === id)?.name ?? id;

function journey(
  overrides: Partial<GameState> = {},
  name = "Ingrid",
): GameState {
  const result = apply(null, startJourney({ name }), content);
  if (!result.ok) throw new Error("startJourney rejected");
  return { ...result.state, ...overrides };
}

/** The I/O matrix's "Stamps earned" state: CPH day 3, PAR day 6. */
const STAMPS: Stamp[] = [
  { id: "copenhagen", day: 3 },
  { id: "paris", day: 6 },
];
const ALBUM: AlbumEntry[] = [
  { id: "copenhagen-tivoli", day: 3 },
  { id: "paris-eiffel-tower", day: 6 },
];
const earned = () =>
  journey({
    position: "paris",
    money: 1170,
    daysUsed: 6,
    stamps: STAMPS,
    album: ALBUM,
  });

function renderPassport(game: GameState, tab: PassportTab = "stamps") {
  const onBack = vi.fn();
  render(
    <ContentProvider>
      <PassportScreen game={game} initialTab={tab} onBack={onBack} />
    </ContentProvider>,
  );
  return { onBack };
}

const tab = (name: string) =>
  screen.getByRole("tab", { name: new RegExp(`^${name}`) });
const panel = (name: string) =>
  screen.getByRole("tabpanel", { name: new RegExp(`^${name}`) });

beforeEach(() => {
  resetBackToClose();
  window.history.replaceState(null, "");
});

describe("Story 2.5 AC3 / FR-1 passport cover", () => {
  it("shows the mode, the traveller name, the count and the goal line", () => {
    const game = earned();
    renderPassport(game);
    const goal = content.config.goalStamps;

    const heading = screen.getByRole("heading", {
      level: 1,
      name: copy.passport.mode.explorer,
    });
    expect(heading).toHaveFocus();
    expect(screen.getByText(game.travellerName)).toBeInTheDocument();
    expect(game.travellerName).toBe("Ingrid");
    expect(
      screen.getByText(copy.passport.countValue(game.stamps.length, goal)),
    ).toBeInTheDocument();
    expect(
      screen.getByText(copy.passport.goal(goal, content.home.name, 30), {
        normalizer: getDefaultNormalizer({ collapseWhitespace: false }),
      }),
    ).toBeInTheDocument();
    expect(document.title).toBe(copy.passport.pageTitle);
  });

  it('FR-1 shows "Traveller" on the passport when no name was given', () => {
    renderPassport(journey({}, ""));
    expect(screen.getByText("Traveller")).toBeInTheDocument();
  });

  it("shows the day and money in the status line, with no logo or menu (D4)", () => {
    renderPassport(earned());
    expect(
      screen.getByText(copy.passport.statusLine(7, 30, 1170)),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: copy.menu.open }),
    ).not.toBeInTheDocument();
  });
});

describe("Story 2.5 AC1 / FR-3 stamps on the Passport", () => {
  it("FR-3 new journey: five numbered Empty slots, slot 1 is the next city day", () => {
    renderPassport(journey());
    const stamps = panel(copy.passport.tab.stamps);
    const cells = within(stamps).getAllByRole("listitem");

    expect(cells).toHaveLength(content.config.goalStamps);
    cells.forEach((cell, i) => {
      expect(
        within(cell).getByRole("img", { name: copy.passport.slotLabel(i + 1) }),
      ).toBeInTheDocument();
      expect(within(cell).getByText(copy.passport.empty)).toBeInTheDocument();
    });
    expect(within(cells[0]!).getByText(copy.passport.next)).toBeInTheDocument();
    expect(within(stamps).getAllByText(copy.passport.next)).toHaveLength(1);
    expect(within(stamps).getByText(copy.passport.toGo(5))).toBeInTheDocument();
    expect(tab(copy.passport.tab.stamps)).toHaveTextContent("0");
    expect(tab(copy.passport.tab.album)).toHaveTextContent("0");
  });

  it("FR-3 stamps earned: 80 px stamps in earn order with city and day; slot 3 is next", () => {
    const game = earned();
    renderPassport(game);
    const cells = within(panel(copy.passport.tab.stamps)).getAllByRole(
      "listitem",
    );

    game.stamps.forEach((stamp, i) => {
      const cell = cells[i]!;
      const city = cityName(stamp.id);
      const img = within(cell).getByRole("img", {
        name: copy.passport.stampLabel(city),
      });
      expect(img).toHaveAttribute("width", "80");
      // #123: the destination's fixed angle (DESIGN → Stamp → Angle, NFR-1).
      const angle = content.destinations.find(
        (d) => d.id === stamp.id,
      )?.stampAngle;
      expect(img.style.transform).toBe(`rotate(${angle}deg)`);
      expect(within(cell).getByText(city)).toBeInTheDocument();
      // "Day" and its number are joined by a no-break space.
      expect(cell.textContent).toContain(copy.passport.stampDay(stamp.day));
    });
    expect(cells[0]).toHaveTextContent("Copenhagen");
    expect(cells[1]).toHaveTextContent("Paris");
    expect(within(cells[2]!).getByText(copy.passport.next)).toBeInTheDocument();
    expect(
      within(cells[2]!).getByRole("img", { name: copy.passport.slotLabel(3) }),
    ).toHaveAttribute("data-next", "true");
    expect(
      screen.getByText(copy.passport.toGo(content.config.goalStamps - 2)),
    ).toBeInTheDocument();
    expect(screen.getByText(copy.passport.rule)).toBeInTheDocument();
  });

  it("FR-3 the map strip reads EXPLORER · 2/5 and its name lists both cities", () => {
    const onOpen = vi.fn();
    render(
      <ContentProvider>
        <StatusBar game={earned()} onOpenPassport={onOpen} />
      </ContentProvider>,
    );
    const strip = screen.getByRole("button", {
      name: copy.status.stripLabel(2, 5, ["Copenhagen", "Paris"]),
    });
    expect(strip).toHaveTextContent(copy.status.strip(2, 5));
    // Two 30 px stamps and three 28 px slots, hidden from screen readers.
    const stamps = strip.querySelectorAll<SVGElement>("svg[width='30']");
    expect(stamps).toHaveLength(2);
    // #123: each strip stamp at its destination's fixed angle (NFR-1).
    STAMPS.forEach((stamp, i) => {
      const angle = content.destinations.find(
        (d) => d.id === stamp.id,
      )?.stampAngle;
      expect(stamps[i]!.style.transform).toBe(`rotate(${angle}deg)`);
    });
    const slots = strip.querySelectorAll<HTMLElement>("span[style]");
    expect(slots).toHaveLength(3);
    slots.forEach((slot) => expect(slot.style.width).toBe("28px"));
    fireEvent.click(strip);
    expect(onOpen).toHaveBeenCalledOnce();
  });

  it("FR-3 without an opener (City day, Day complete) the strip is not a button", () => {
    render(
      <ContentProvider>
        <StatusBar game={earned()} />
      </ContentProvider>,
    );
    expect(
      screen.getByRole("img", {
        name: copy.status.stripLabel(2, 5, ["Copenhagen", "Paris"]),
      }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("button")).not.toBeInTheDocument();
  });
});

describe("Story 2.5 AC1 / FR-3 stamped places on the map (D2)", () => {
  function renderMap(game: GameState) {
    render(
      <WorldMap
        content={content}
        game={game}
        routes={routesFrom(game, content)}
        onSelect={() => {}}
      />,
    );
    return screen.getByTestId("world-map");
  }
  const marker = (map: HTMLElement, id: string) =>
    map.querySelector<SVGGElement>(`[data-place="${id}"]`);

  it('FR-3 a stamped place with a name label gets a second line, "stamped"', () => {
    // In Tokyo with New York stamped: both are labelled (current, target).
    const map = renderMap(
      journey({
        position: "tokyo",
        stamps: [
          { id: "new-york", day: 5 },
          { id: "tokyo", day: 9 },
        ],
      }),
    );
    for (const id of ["new-york", "tokyo"]) {
      const g = marker(map, id);
      expect(g?.textContent).toContain(cityName(id));
      expect(g?.querySelector("[data-sublabel]")?.textContent).toBe(
        copy.map.stampedLabel,
      );
    }
    expect(marker(map, "new-york")).toHaveAttribute("data-state", "stamped");
  });

  it("FR-3 the stamped line stays inside the view at the bottom edge (Sydney)", () => {
    const map = renderMap(
      journey({ position: "sydney", stamps: [{ id: "sydney", day: 20 }] }),
    );
    const sub = marker(map, "sydney")?.querySelector("[data-sublabel]");
    expect(sub?.textContent).toBe(copy.map.stampedLabel);
    const y = Number(sub?.getAttribute("y"));
    expect(y).toBeGreaterThan(VIEW.y);
    expect(y).toBeLessThanOrEqual(VIEW.y + VIEW.height);
  });

  it("FR-3 an unstamped label has no second line, and an unlabelled stamped marker has none", () => {
    const map = renderMap(
      journey({ position: "tokyo", stamps: [{ id: "paris", day: 6 }] }),
    );
    const labelled = [
      ...map.querySelectorAll('[data-target="true"], [data-state="current"]'),
    ].filter((g) => g.getAttribute("data-state") !== "stamped");
    expect(labelled.length).toBeGreaterThan(1);
    for (const g of labelled) {
      expect(g.querySelector("text")).not.toBeNull();
      expect(g.querySelector("[data-sublabel]")).toBeNull();
    }
    // Paris sits among the Europe markers: no label (as in 1.6), still the
    // stamped shape.
    const paris = marker(map, "paris");
    expect(paris).toHaveAttribute("data-state", "stamped");
    expect(paris?.querySelector("text")).toBeNull();
  });
});

describe("Story 2.5 AC2 / FR-22 photo album", () => {
  it("FR-22 the album is empty at the start: one wide empty tile and no prints", () => {
    renderPassport(journey(), "album");
    const album = panel(copy.passport.tab.album);
    expect(within(album).queryAllByRole("button")).toHaveLength(0);
    expect(within(album).getByText(copy.polaroid.empty)).toBeInTheDocument();
    expect(
      within(album).getByText(copy.passport.emptyAlbumHint),
    ).toBeInTheDocument();
    expect(within(album).getByText(copy.passport.photos(0))).toBeVisible();
  });

  it("FR-22 shows each visited sight exactly once, in album order, with photo and fact", () => {
    const game = earned();
    renderPassport(game, "album");
    const album = panel(copy.passport.tab.album);
    const prints = within(album).getAllByRole("button");

    expect(prints).toHaveLength(game.album.length);
    game.album.forEach((entry, i) => {
      const sight = content.sights.find((s) => s.id === entry.id);
      if (!sight) throw new Error(entry.id);
      const print = prints[i]!;
      expect(print).toHaveAccessibleName(
        copy.polaroid.label(sight.name, cityName(sight.destId), entry.day),
      );
      expect(print).toHaveTextContent(sight.fact);
      expect(print.querySelector("img")).toHaveAttribute(
        "src",
        expect.stringContaining(sight.image),
      );
      expect(within(album).getAllByText(sight.name)).toHaveLength(1);
    });
    expect(within(album).getByText(copy.passport.photos(2))).toBeVisible();
    expect(tab(copy.passport.tab.album)).toHaveTextContent("2");
  });

  it("FR-22 skips an album entry whose sight is not in the content", () => {
    renderPassport(
      { ...earned(), album: [...ALBUM, { id: "atlantis-gate", day: 7 }] },
      "album",
    );
    const prints = within(panel(copy.passport.tab.album)).getAllByRole(
      "button",
    );
    expect(prints).toHaveLength(2);
    expect(screen.getByText(copy.passport.photos(2))).toBeVisible();
  });

  it("FR-22 a tap opens the Polaroid sheet; × returns focus to that print", async () => {
    renderPassport(earned(), "album");
    const print = screen.getByRole("button", {
      name: new RegExp(`^${sightName("paris-eiffel-tower")}`),
    });
    fireEvent.click(print);
    const sheet = screen.getByRole("dialog", {
      name: sightName("paris-eiffel-tower"),
    });
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.polaroid.close }),
    );
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(print).toHaveFocus();
  });

  it("Back with the sheet open closes only the sheet; the Passport stays", async () => {
    const { onBack } = renderPassport(earned(), "album");
    const print = screen.getByRole("button", {
      name: new RegExp(`^${sightName("copenhagen-tivoli")}`),
    });
    fireEvent.click(print);
    expect(screen.getByRole("dialog")).toBeInTheDocument();

    // Esc on the sheet is the sheet's own; it never reaches the Passport.
    fireEvent.keyDown(screen.getByRole("dialog"), { key: "Escape" });
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(onBack).not.toHaveBeenCalled();

    fireEvent.click(print);
    expect(screen.getByRole("dialog")).toBeInTheDocument();
    window.history.back();
    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(onBack).not.toHaveBeenCalled();
    expect(print).toHaveFocus();
    expect(screen.getByRole("tablist")).toBeInTheDocument();
  });
});

describe("Story 2.5 tabs and back (EXPERIENCE → Tabs, Back navigation)", () => {
  it("opens on the asked tab, with tab semantics", () => {
    renderPassport(earned(), "album");
    const stamps = tab(copy.passport.tab.stamps);
    const album = tab(copy.passport.tab.album);

    expect(screen.getByRole("tablist")).toHaveAccessibleName(
      copy.passport.tabList,
    );
    expect(album).toHaveAttribute("aria-selected", "true");
    expect(stamps).toHaveAttribute("aria-selected", "false");
    expect(album).toHaveAttribute("aria-controls", "passport-panel-album");
    expect(album).toHaveAttribute("tabindex", "0");
    expect(stamps).toHaveAttribute("tabindex", "-1");
    expect(panel(copy.passport.tab.album)).toBeVisible();
    expect(
      screen.queryByRole("tabpanel", { name: /^Stamps/ }),
    ).not.toBeInTheDocument();
  });

  it("arrow keys, Home and End move between the tabs and select them", () => {
    renderPassport(earned());
    const stamps = tab(copy.passport.tab.stamps);
    const album = tab(copy.passport.tab.album);

    fireEvent.keyDown(stamps, { key: "ArrowRight" });
    expect(album).toHaveFocus();
    expect(album).toHaveAttribute("aria-selected", "true");
    expect(panel(copy.passport.tab.album)).toBeVisible();

    fireEvent.keyDown(album, { key: "ArrowRight" });
    expect(stamps).toHaveFocus();
    expect(stamps).toHaveAttribute("aria-selected", "true");

    fireEvent.keyDown(stamps, { key: "ArrowLeft" });
    expect(album).toHaveFocus();
    fireEvent.keyDown(album, { key: "Home" });
    expect(stamps).toHaveFocus();
    fireEvent.keyDown(stamps, { key: "End" });
    expect(album).toHaveFocus();

    fireEvent.click(stamps);
    expect(stamps).toHaveAttribute("aria-selected", "true");
  });

  it("‹ Map and Esc call onBack", () => {
    const { onBack } = renderPassport(earned());
    fireEvent.click(screen.getByRole("button", { name: copy.passport.back }));
    expect(onBack).toHaveBeenCalledTimes(1);
    fireEvent.keyDown(document.body, { key: "Escape" });
    expect(onBack).toHaveBeenCalledTimes(2);
  });
});

describe("Story 2.5 / FR-13 menu", () => {
  it('shows "Album" after "How to play" only when the opener passes it', () => {
    const onAlbum = vi.fn();
    const { unmount } = render(
      <MenuSheet onClose={() => {}} onHowToPlay={() => {}} onAlbum={onAlbum} />,
    );
    const rows = within(screen.getByRole("dialog"))
      .getAllByRole("button")
      .map((b) => b.textContent);
    expect(rows.indexOf(copy.menu.album)).toBeGreaterThan(
      rows.indexOf(copy.menu.howToPlay),
    );
    fireEvent.click(screen.getByRole("button", { name: copy.menu.album }));
    expect(onAlbum).toHaveBeenCalledOnce();
    unmount();

    render(<MenuSheet onClose={() => {}} onHowToPlay={() => {}} />);
    expect(
      screen.queryByRole("button", { name: copy.menu.album }),
    ).not.toBeInTheDocument();
  });
});
