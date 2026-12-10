// @vitest-environment jsdom
// Story 1.6 through the app (FR-3, FR-4, UX-DR2, UX-DR4):
// AC 1: status, home and the 8 destinations on the map.
// AC 2: a chip or a marker opens the route sheet.
// AC 3: Esc and browser Back close the sheet and focus returns to the opener.
// Story 5.3 (spec-5-1 R6): the Call home sheet does not open by itself while
// a shift is available. Those tests switch on a TEST sequence for Tokyo
// through the wrapped content loader (workFlow.tsx); all others use the real
// content unchanged.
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
import { answer, arriveInTokyoAndSpendADay, next, settle } from "./workFlow";

const work = vi.hoisted(() => ({ on: false, totalDays: 30 }));

vi.mock("../../src/content/load", async (importOriginal) => {
  const actual =
    await importOriginal<typeof import("../../src/content/load")>();
  const { workContent } = await import("./workFlow");
  return {
    ...actual,
    loadContent: () => workContent(actual.loadContent(), work),
  };
});

afterEach(() => {
  work.on = false;
});

function startOnMap() {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

const chip = (city: string) =>
  screen.getByRole("button", { name: new RegExp(`^${city}`) });

beforeEach(() => {
  window.history.replaceState(null, "");
});

describe("Story 1.6 AC1 / FR-3 map and status", () => {
  it("shows Day 1 of 30, days left, money and 0/5 stamps on a new journey", () => {
    startOnMap();

    expect(screen.getByText(copy.status.day(1, 30))).toBeInTheDocument();
    expect(screen.getByText(copy.status.left(30))).toBeInTheDocument();
    expect(screen.getByText("€1,500")).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: "Explorer passport, 0 of 5 stamps" }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: copy.map.panelTitle("Bergen") }),
    ).toBeInTheDocument();
  });

  it("draws home and the 8 destinations, each state by shape", () => {
    startOnMap();

    const map = screen.getByTestId("world-map");
    expect(map).toHaveAttribute("aria-hidden", "true");
    const markers = map.querySelectorAll("[data-place]");
    expect(markers).toHaveLength(9);
    expect(map.querySelector('[data-place="home"]')).toHaveAttribute(
      "data-state",
      "current",
    );
    expect(
      map.querySelectorAll('[data-state="notYet"]').length,
    ).toBeGreaterThan(0);
  });

  it("lists one chip per route from here with its cheapest price", () => {
    startOnMap();
    expect(chip("Copenhagen")).toHaveTextContent(copy.map.chipFrom(70));
    expect(chip("Sydney")).toHaveTextContent(copy.map.chipFrom(800));
    expect(
      within(screen.getByRole("region")).getAllByRole("button"),
    ).toHaveLength(8);
  });
});

describe("Story 1.6 AC2 / UX-DR4 opening the route sheet", () => {
  it("opens from a chip, with the map behind made inert", () => {
    startOnMap();
    fireEvent.click(chip("Copenhagen"));

    expect(
      screen.getByRole("dialog", { name: "Bergen → Copenhagen" }),
    ).toBeInTheDocument();
    expect(screen.getByRole("main")).toHaveAttribute("inert");
  });

  it("opens from a separate map marker (pointer only); Europe's are decorative", () => {
    startOnMap();
    const map = screen.getByTestId("world-map");
    expect(map.querySelector('[data-place="paris"]')).not.toHaveAttribute(
      "data-target",
    );

    const tokyo = map.querySelector('[data-place="tokyo"]');
    expect(tokyo).toHaveAttribute("data-target", "true");
    fireEvent.click(tokyo as Element);
    expect(
      screen.getByRole("dialog", { name: "Bergen → Tokyo" }),
    ).toBeInTheDocument();
  });
});

describe("Story 1.6 AC3 / UX-DR2 closing the route sheet", () => {
  it("Esc closes and focus returns to the chip that opened it", async () => {
    startOnMap();
    fireEvent.click(chip("Copenhagen"));
    fireEvent.keyDown(screen.getByRole("dialog"), { key: "Escape" });

    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(chip("Copenhagen")).toHaveFocus();
    expect(screen.getByRole("main")).not.toHaveAttribute("inert");
  });

  it("browser Back closes and focus returns to the chip", () => {
    startOnMap();
    fireEvent.click(chip("Paris"));
    expect(screen.getByRole("dialog")).toBeInTheDocument();

    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(chip("Paris")).toHaveFocus();
  });

  it("a marker's sheet hands focus back to the same city's chip", async () => {
    startOnMap();
    const tokyo = screen
      .getByTestId("world-map")
      .querySelector('[data-place="tokyo"]');
    fireEvent.click(tokyo as Element);
    fireEvent.click(screen.getByRole("button", { name: copy.route.close }));

    await waitFor(() =>
      expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
    );
    expect(chip("Tokyo")).toHaveFocus();
  });
});

describe("FR-12 FR-15 Story 5.3 call home is not pushed while a shift is possible (R6)", () => {
  it("with call home offered and a shift available, the sheet does not open by itself and both actions stay reachable", async () => {
    work.on = true;
    startOnMap();
    // €240 in Tokyo: below every fare out (Sydney €300), so call home is
    // offered, and a city day here makes a shift available.
    await arriveInTokyoAndSpendADay();
    await settle();

    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    const card = screen.getByRole("region", { name: copy.work.title });
    expect(
      within(card).getByRole("button", { name: copy.work.start }),
    ).not.toHaveAttribute("aria-disabled");
    fireEvent.click(
      within(card).getByRole("button", { name: copy.map.card.callHome }),
    );
    expect(
      screen.getByRole("dialog", { name: copy.call.title }),
    ).toBeInTheDocument();
  });

  it("once no shift is possible here (all 15 answered) and call home is still offered, it opens by itself as before", async () => {
    work.on = true;
    startOnMap();
    await arriveInTokyoAndSpendADay();
    // Three shifts, every answer wrong: still €240, and no work left.
    for (const first of [0, 5, 10]) {
      fireEvent.click(screen.getByRole("button", { name: copy.work.start }));
      for (let i = first; i < first + 5; i += 1) {
        answer((i + 1) % 4);
        next();
      }
      await screen.findByRole("heading", {
        level: 1,
        name: copy.work.result(0, 5, 0),
      });
      if (first === 10) {
        // The result names why there is no more work, instead of "Work left".
        expect(
          screen.getByText(copy.work.unavailable.usedUp("Tokyo", 15)),
        ).toBeInTheDocument();
        expect(screen.queryByText(/^Work left/)).toBeNull();
      }
      fireEvent.click(
        screen.getByRole("button", { name: copy.work.backToMap }),
      );
      await screen.findByRole("heading", { level: 1, name: copy.map.heading });
      await settle();
      if (first < 10) {
        expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
      }
    }
    expect(
      await screen.findByRole("dialog", { name: copy.call.title }),
    ).toBeInTheDocument();
  });
});
