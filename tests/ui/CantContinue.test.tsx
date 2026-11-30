// @vitest-environment jsdom
// Story 3.2 Can't-continue sheet (FR-13; AD-10: describe blocks start with
// the FR id). Failed journeys need city days on the real content (Story
// 2.4), so these app tests use the real content with a shorter journey: the
// content loader is wrapped to override `totalDays` (a test content fixture,
// spec-3-2 Code Map). Every end is still decided by apply (AD-2).
// - Stranded (11 days): Bergen → Istanbul → Sydney → Istanbul by plane ends
//   with €50 and 5 days used, 6 left; call home is offered but needs 7.
// - Out of days (4 days): Bergen → Copenhagen → Paris by bus uses all 4 days
//   with money left, so nothing fits and call home is not offered.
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

function startOnMap() {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

function trip(to: string, mode: "plane" | "bus", price: number) {
  fireEvent.click(screen.getByRole("button", { name: new RegExp(`^${to}`) }));
  fireEvent.click(
    screen.getByRole("radio", {
      name: new RegExp(`^${copy.route.modeName[mode]}`),
    }),
  );
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb[mode], price),
    }),
  );
}

async function arriveAndPass(to: string, mode: "plane" | "bus", price: number) {
  trip(to, mode, price);
  await screen.findByRole("dialog", { name: copy.arrival.welcome(to) });
  fireEvent.click(
    screen.getByRole("button", { name: copy.arrival.passThrough }),
  );
  await waitFor(() =>
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument(),
  );
}

/** The trip that strands the player (11-day journey). */
async function playStranded() {
  await arriveAndPass("Istanbul", "plane", 250);
  await arriveAndPass("Sydney", "plane", 600);
  trip("Istanbul", "plane", 600);
}

/** The trip that runs out of days (4-day journey). */
async function playOutOfDays() {
  await arriveAndPass("Copenhagen", "bus", 70);
  trip("Paris", "bus", 70);
}

const strandedHeadline = copy.end.stranded.headline(7, 6);

const settle = () => act(() => new Promise((r) => setTimeout(r, 30)));

beforeEach(() => {
  window.history.replaceState(null, "");
});

afterEach(() => {
  journey.totalDays = 30;
  vi.restoreAllMocks();
});

describe("FR-13 can't-continue sheet, stranded", () => {
  it("opens from the trip that ends the journey, with focus on its headline and no arrival card (D4)", async () => {
    journey.totalDays = 11;
    startOnMap();
    await playStranded();

    const sheet = screen.getByRole("dialog", { name: strandedHeadline });
    expect(sheet).toHaveAttribute("aria-modal", "true");
    expect(
      within(sheet).getByRole("heading", { name: strandedHeadline }),
    ).toHaveFocus();
    expect(screen.getAllByRole("dialog")).toHaveLength(1);
    expect(
      screen.queryByRole("dialog", { name: copy.arrival.welcome("Istanbul") }),
    ).not.toBeInTheDocument();
    expect(screen.getByRole("main")).toHaveAttribute("inert");
    await settle();
    // No Call home sheet either: the journey has ended.
    expect(screen.getAllByRole("dialog")).toHaveLength(1);
  });

  it("says why, with the day bar: 6 days left, Day 11 is the last day, 1 day too many", async () => {
    journey.totalDays = 11;
    startOnMap();
    await playStranded();

    const sheet = screen.getByRole("dialog", { name: strandedHeadline });
    expect(
      within(sheet).getByText(
        "Calling home takes 7 days — you only have 6 days left.",
      ),
    ).toBeInTheDocument();
    expect(
      within(sheet).getByText(copy.end.stranded.eyebrow),
    ).toBeInTheDocument();
    expect(within(sheet).getByText(copy.end.cantComplete)).toBeInTheDocument();
    const bar = within(sheet).getByRole("img", {
      name: "Days 6 to 11 are left. Calling home needs 7 days, 1 day too many.",
    });
    expect(bar.querySelectorAll('[data-cell="left"]')).toHaveLength(6);
    expect(bar.querySelectorAll('[data-cell="over"]')).toHaveLength(1);
    expect(bar.querySelector('[data-cell="end"]')).not.toBeNull();
    expect(bar).toHaveTextContent("Day 11 is the last day");
    expect(bar).toHaveTextContent("1 day too many");
    expect(bar).toHaveTextContent("Days left 6");
    expect(bar).toHaveTextContent("Call home needs 7");
  });

  it("1 day left: the bar is read as 'Only Day 6 is left', not 'Days 6 to 6' (#117)", async () => {
    // Istanbul (1) + Sydney (2) + Istanbul (2) uses 5 of 6 days.
    journey.totalDays = 6;
    startOnMap();
    await playStranded();

    const sheet = screen.getByRole("dialog", {
      name: copy.end.stranded.headline(7, 1),
    });
    const bar = within(sheet).getByRole("img", {
      name: "Only Day 6 is left. Calling home needs 7 days, 6 days too many.",
    });
    expect(bar.getAttribute("aria-label")).not.toMatch(/Days \d+ to \d+/);
    expect(bar.querySelectorAll('[data-cell="left"]')).toHaveLength(1);
    expect(bar.querySelectorAll('[data-cell="over"]')).toHaveLength(6);
  });

  it("stranded on the last day: 0 days left, no solid cells, 7 too many", async () => {
    // Istanbul (1) + Sydney (2) + Istanbul (2) uses all 5 days.
    journey.totalDays = 5;
    startOnMap();
    await playStranded();

    const headline = copy.end.stranded.headline(7, 0);
    expect(headline).toBe(
      "Calling home takes 7 days — you only have 0 days left.",
    );
    const sheet = screen.getByRole("dialog", { name: headline });
    const bar = within(sheet).getByRole("img", {
      name: copy.end.stranded.barLabelNone(7),
    });
    expect(bar.querySelectorAll('[data-cell="left"]')).toHaveLength(0);
    expect(bar.querySelectorAll('[data-cell="over"]')).toHaveLength(7);
  });

  it("cannot be dismissed: no ×, Esc and the scrim do nothing; See your journey opens the summary", async () => {
    journey.totalDays = 11;
    startOnMap();
    await playStranded();

    const sheet = screen.getByRole("dialog", { name: strandedHeadline });
    expect(within(sheet).getAllByRole("button")).toHaveLength(1);
    fireEvent.keyDown(sheet, { key: "Escape" });
    const scrim = sheet.previousElementSibling;
    expect(scrim).not.toBeNull();
    fireEvent.click(scrim as Element);
    await settle();
    expect(
      screen.getByRole("dialog", { name: strandedHeadline }),
    ).toBeInTheDocument();

    // Tab stays inside on the one button.
    const button = within(sheet).getByRole("button", {
      name: copy.end.seeJourney,
    });
    button.focus();
    fireEvent.keyDown(button, { key: "Tab" });
    expect(button).toHaveFocus();

    fireEvent.click(button);
    expect(
      await screen.findByRole("heading", {
        level: 1,
        name: copy.sum.failed.headline,
      }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(
      screen.getByText(
        copy.sum.failed.lede(copy.sum.failed.stranded("Istanbul")),
      ),
    ).toBeInTheDocument();
  });

  it("a new journey that fails too shows the sheet again before the summary", async () => {
    journey.totalDays = 11;
    startOnMap();
    await playStranded();
    fireEvent.click(screen.getByRole("button", { name: copy.end.seeJourney }));
    fireEvent.click(
      await screen.findByRole("button", {
        name: copy.sum.footer.newJourney,
      }),
    );
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );
    await playStranded();

    expect(
      screen.getByRole("dialog", { name: strandedHeadline }),
    ).toBeInTheDocument();
    expect(
      screen.queryByRole("heading", { name: copy.sum.failed.headline }),
    ).not.toBeInTheDocument();
  });
});

describe("FR-13 can't-continue sheet, out of days", () => {
  it("says You're out of days in Paris, with no day bar, then opens the summary", async () => {
    journey.totalDays = 4;
    startOnMap();
    await playOutOfDays();

    const headline = copy.end.outOfDays.headline("Paris");
    const sheet = screen.getByRole("dialog", { name: headline });
    expect(
      within(sheet).getByRole("heading", { name: headline }),
    ).toHaveFocus();
    expect(within(sheet).getByText(copy.end.cantComplete)).toBeInTheDocument();
    expect(within(sheet).queryByRole("img")).not.toBeInTheDocument();
    expect(
      within(sheet).queryByText(copy.end.stranded.eyebrow),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("dialog", { name: copy.arrival.welcome("Paris") }),
    ).not.toBeInTheDocument();

    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.end.seeJourney }),
    );
    expect(
      await screen.findByText(
        copy.sum.failed.lede(copy.sum.failed.outOfDays("Paris")),
      ),
    ).toBeInTheDocument();
  });
});
