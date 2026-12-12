// @vitest-environment jsdom
// Story 5.3 Shift and Shift result through the app (FR-15, FR-16; AD-10:
// describe blocks start with the FR id). The real content has no question
// files yet, so the content loader is wrapped with a TEST sequence for Tokyo
// and UJ-3's money (workFlow.tsx). TEST question i has the right option
// i % 4; question 4 (index 3) is about Senso-ji, which is in the album.
import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
  within,
} from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import sightsJson from "../../content/sights.json";
import { createDeviceStorage } from "../../src/app/storage";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";
import {
  answer,
  arriveInTokyoAndSpendADay,
  next,
  optionName,
  right,
  settle,
  startOnMap,
  wrong,
} from "./workFlow";

const work = vi.hoisted(() => ({ on: true, totalDays: 30 }));

vi.mock("../../src/content/load", async (importOriginal) => {
  const actual =
    await importOriginal<typeof import("../../src/content/load")>();
  const { workContent } = await import("./workFlow");
  return {
    ...actual,
    loadContent: () => workContent(actual.loadContent(), work),
  };
});

const chips = () => ({
  day: screen.getByText(/^Day \d+ of \d+$/).textContent,
  money: screen
    .getByText(copy.status.money, { selector: "span" })
    .parentElement?.querySelector("span")?.textContent,
});

async function startTheShift() {
  startOnMap();
  await arriveInTokyoAndSpendADay();
  fireEvent.click(screen.getByRole("button", { name: copy.work.start }));
  await screen.findByRole("heading", {
    level: 1,
    name: "Test question 1 about tokyo?",
  });
}

/** UJ-3's first shift: question 1 wrong, the other four right. */
async function workFourOfFive() {
  await startTheShift();
  answer(wrong(0));
  next();
  for (const i of [1, 2, 3, 4]) {
    answer(right(i));
    next();
  }
  await screen.findByRole("heading", {
    level: 1,
    name: copy.work.result(4, 5, 96),
  });
}

beforeEach(() => {
  window.history.replaceState(null, "");
  work.on = true;
  work.totalDays = 30;
});

afterEach(() => {
  vi.restoreAllMocks();
});

describe("FR-15 FR-16 UJ-3 a shift in Tokyo, end to end", () => {
  it("each answer shows its feedback before Next question, and the chips stay at the shift-start values", async () => {
    await startTheShift();
    expect(document.title).toBe(copy.titles.shift);
    expect(chips()).toEqual({ day: copy.status.day(3, 30), money: "€240" });
    expect(screen.queryByRole("button", { name: copy.work.next })).toBeNull();

    answer(wrong(0));
    const feedback = screen.getByRole("status");
    expect(feedback).toHaveTextContent(copy.work.wrong);
    expect(feedback).toHaveTextContent("A test explanation.");
    expect(feedback).toHaveFocus();
    // The rules added the day at the first answer; the chips wait.
    expect(chips()).toEqual({ day: copy.status.day(3, 30), money: "€240" });
    next();

    expect(
      screen.getByRole("heading", { level: 1, name: /Test question 2/ }),
    ).toHaveFocus();
    answer(right(1));
    expect(screen.getByRole("status")).toHaveTextContent(copy.work.correct(24));
    expect(screen.getByTestId("earnings")).toHaveTextContent(
      copy.work.soFar(24),
    );
    expect(chips()).toEqual({ day: copy.status.day(3, 30), money: "€240" });
    next();
    answer(right(2));
    next();
    answer(right(3));
    next();
    answer(right(4));
    expect(
      screen.getByRole("button", { name: copy.work.finish }),
    ).toBeInTheDocument();
    expect(screen.getByTestId("earnings")).toHaveTextContent(
      copy.work.soFar(96),
    );
    expect(chips()).toEqual({ day: copy.status.day(3, 30), money: "€240" });
    next();

    const heading = await screen.findByRole("heading", {
      level: 1,
      name: copy.work.result(4, 5, 96),
    });
    expect(heading).toHaveFocus();
    expect(document.title).toBe(copy.titles.shiftResult);
  });

  it("the result shows 4 of 5 correct · +€96, money and day before → after, the unlock line and the work left; the chips catch up", async () => {
    await workFourOfFive();

    expect(screen.getByText(copy.work.complete("Tokyo"))).toBeInTheDocument();
    const money = screen
      .getByText(copy.work.money, { selector: "dt" })
      .closest("div");
    // Seen as "€240 → €336", read with "to" (#89).
    const text = (el: Element | null | undefined) =>
      el?.textContent?.replace(/\s+/g, " ");
    expect(text(money?.querySelector("dd"))).toBe(
      `€240 → ${copy.beforeAfter.to} €336`,
    );
    const day = screen
      .getByText(copy.work.day, { selector: "dt" })
      .closest("div");
    expect(text(day?.querySelector("dd"))).toBe(
      `Day 3 → ${copy.beforeAfter.to} 4`,
    );
    const unlock = screen.getByText(copy.work.unlock.reached("Sydney", 300));
    expect(unlock.closest("p")).toHaveAttribute("data-unlock", "reached");
    expect(
      screen.getByText(
        "Work left in Tokyo: 10 questions, enough for 2 more shifts.",
      ),
    ).toBeInTheDocument();
    expect(chips()).toEqual({ day: copy.status.day(4, 30), money: "€336" });
    // The dots: 1 missed, 4 right, by text.
    const dots = screen.getByRole("list", { name: copy.work.progressLabel });
    expect(within(dots).getByText(copy.work.dot.missed(1))).toBeInTheDocument();
    expect(within(dots).getAllByText(/: right$/)).toHaveLength(4);
  });

  it("Back to the map: Sydney's chip is no longer short, and the card offers the next shift", async () => {
    await workFourOfFive();
    fireEvent.click(screen.getByRole("button", { name: copy.work.backToMap }));

    await screen.findByRole("heading", { level: 1, name: copy.map.heading });
    expect(screen.getByRole("button", { name: /^Sydney/ })).toHaveTextContent(
      copy.map.chipFrom(300),
    );
    expect(
      screen.getByRole("region", { name: copy.work.title }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: copy.work.start }),
    ).not.toHaveAttribute("aria-disabled");
  });

  it("the second shift with 5 right: €336 → €456, Day 4 → 5, 1 more shift", async () => {
    await workFourOfFive();
    fireEvent.click(screen.getByRole("button", { name: copy.work.backToMap }));
    await screen.findByRole("heading", { level: 1, name: copy.map.heading });
    fireEvent.click(screen.getByRole("button", { name: copy.work.start }));
    for (const i of [5, 6, 7, 8, 9]) {
      answer(right(i));
      next();
    }
    await screen.findByRole("heading", {
      level: 1,
      name: copy.work.result(5, 5, 120),
    });
    expect(
      screen.getByText(copy.work.unlock.reached("Istanbul", 450)),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        "Work left in Tokyo: 5 questions, enough for 1 more shift.",
      ),
    ).toBeInTheDocument();
  });
});

describe("FR-15 work.unlock, dashed (Story 5.3)", () => {
  it("1 of 5 right: €240 → €264, a dashed line with the gap to Sydney", async () => {
    await startTheShift();
    answer(right(0));
    next();
    for (const i of [1, 2, 3, 4]) {
      answer(wrong(i));
      next();
    }
    await screen.findByRole("heading", {
      level: 1,
      name: copy.work.result(1, 5, 24),
    });
    const line = screen.getByText(copy.work.unlock.gap(36, "Sydney"));
    expect(line.closest("p")).toHaveAttribute("data-unlock", "gap");
  });
});

describe("FR-15 A good day's work. from 3 of 5 right (Christian, 2026-12-09)", () => {
  async function shiftWith(rightCount: number) {
    await startTheShift();
    for (const i of [0, 1, 2, 3, 4]) {
      answer(i < rightCount ? right(i) : wrong(i));
      next();
    }
    await screen.findByRole("heading", {
      level: 1,
      name: copy.work.result(rightCount, 5, rightCount * 24),
    });
  }

  it("3 of 5 right shows the line", async () => {
    await shiftWith(3);
    expect(screen.getByText(copy.work.goodDay)).toBeInTheDocument();
  });

  it("2 of 5 right leaves it out", async () => {
    await shiftWith(2);
    expect(screen.queryByText(copy.work.goodDay)).toBeNull();
  });
});

describe("FR-15 an answered question (EXPERIENCE → Answer row)", () => {
  it("locks all four rows with aria-disabled, names the pick and the right answer, and a second tap changes nothing", async () => {
    await startTheShift();
    answer(wrong(0));

    const rows = screen
      .getAllByRole("button")
      .filter((b) => b.closest("ul") !== null && b.dataset.state !== undefined);
    expect(rows).toHaveLength(4);
    for (const row of rows)
      expect(row).toHaveAttribute("aria-disabled", "true");
    expect(
      screen.getByRole("button", {
        name: copy.work.a11y.wrongPick("B", "B"),
      }),
    ).toHaveAttribute("data-state", "wrongPick");
    expect(
      screen.getByRole("button", { name: copy.work.a11y.right("A", "A") }),
    ).toHaveAttribute("data-state", "right");
    // Visible tags, not colour alone.
    expect(screen.getByText(copy.work.yourAnswer)).toBeInTheDocument();
    expect(screen.getByText(copy.work.rightAnswer)).toBeInTheDocument();

    fireEvent.click(
      screen.getByRole("button", { name: copy.work.a11y.right("A", "A") }),
    );
    expect(screen.getByRole("status")).toHaveTextContent(copy.work.wrong);
    expect(screen.getByRole("status")).toHaveFocus();
  });

  it("a right pick is named as your answer and the right answer", async () => {
    await startTheShift();
    answer(right(0));
    expect(
      screen.getByRole("button", {
        name: copy.work.a11y.rightPick("A", "A"),
      }),
    ).toHaveAttribute("aria-disabled", "true");
  });
});

describe("FR-15 FR-16 the sight question (You saw this in your album)", () => {
  it("opens the Senso-ji polaroid and returns to the question", async () => {
    await startTheShift();
    for (const i of [0, 1, 2]) {
      answer(right(i));
      next();
    }
    expect(
      screen.queryByRole("button", { name: copy.work.sawInAlbum }),
    ).toBeNull();
    answer(right(3));
    const link = screen.getByRole("button", { name: copy.work.sawInAlbum });
    fireEvent.click(link);
    const sheet = screen.getByRole("dialog", { name: "Senso-ji" });
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.polaroid.close }),
    );
    await settle();
    expect(screen.queryByRole("dialog")).toBeNull();
    expect(
      screen.getByRole("heading", { level: 1, name: /Test question 4/ }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: copy.work.sawInAlbum }),
    ).toHaveFocus();
  });
});

// #179 (spec 5.2 decision B): the card shows `QuestionView.picture` with the
// question, before the answer. TEST questions 1–3 name a quiz drawing,
// question 4 is about Senso-ji and question 5 has no picture.
describe("FR-15 the question's picture (spec 5.2 D1, decision B; #179)", () => {
  const card = () =>
    screen.getByRole("heading", { level: 1 }).closest("section") as HTMLElement;

  it("shows the quiz drawing, the sight's polaroid, or no picture", async () => {
    const sensoJi = sightsJson.sights.find((s) => s.id === "tokyo-senso-ji");
    if (sensoJi === undefined) throw new Error("tokyo-senso-ji is missing");
    await startTheShift();

    // Question 1: the quiz drawing, on the card before any answer.
    const drawing = within(card()).getByRole("img", {
      name: "Line drawing of a test food.",
    });
    expect(drawing).toHaveAttribute("src", "/assets/quiz/tokyo-food.svg");
    expect(
      screen.getByRole("button", { name: optionName(0) }),
    ).not.toHaveAttribute("aria-disabled");
    // It stays while the feedback is shown.
    answer(right(0));
    expect(
      within(card()).getByRole("img", { name: "Line drawing of a test food." }),
    ).toBeInTheDocument();
    next();
    expect(
      within(card()).getByRole("img", {
        name: "Line drawing of a test animal.",
      }),
    ).toHaveAttribute("src", "/assets/quiz/tokyo-animal.svg");
    for (const i of [1, 2]) {
      answer(right(i));
      next();
    }

    // Question 4, a sight question: the sight's own polaroid and alt text.
    expect(
      within(card()).getByRole("img", { name: sensoJi.imageAlt }),
    ).toHaveAttribute("src", `/${sensoJi.image}`);
    answer(right(3));
    next();

    // Question 5: no picture at all.
    expect(
      screen.getByRole("heading", { level: 1, name: /Test question 5/ }),
    ).toBeInTheDocument();
    expect(within(card()).queryByRole("img")).toBeNull();
  });
});

describe("FR-15 FR-20 a shift resumed after a reload (#167)", () => {
  it("the pill and right so far count this shift; a resumed shift leaves both out", async () => {
    await startTheShift();
    answer(right(0));
    expect(screen.getByTestId("earnings")).toHaveTextContent(
      copy.work.soFar(24),
    );
    expect(screen.getByText(copy.work.progress(1, 4))).toBeInTheDocument();
    next();
    answer(right(1));
    next();

    // A reload: a new App on the same localStorage (Story 6.1).
    cleanup();
    render(<App storage={createDeviceStorage(window.localStorage)} />);
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.continueJourney }),
    );
    await screen.findByRole("heading", { level: 1, name: copy.map.heading });
    fireEvent.click(
      await screen.findByRole("button", { name: copy.work.continue }),
    );
    await screen.findByRole("heading", {
      level: 1,
      name: "Test question 3 about tokyo?",
    });

    // €48 and two right answers came before the reload; "€0 so far" and
    // "0 right so far" would be wrong.
    expect(screen.queryByTestId("earnings")).toBeNull();
    expect(screen.queryByText(/right so far/)).toBeNull();
    expect(
      screen.getByText(copy.work.progressResumed(3), { selector: "p" }),
    ).toBeInTheDocument();
    answer(right(2));
    expect(screen.queryByTestId("earnings")).toBeNull();
    expect(screen.queryByText(/right so far/)).toBeNull();
    expect(
      screen.getByText(copy.work.progressResumed(2), { selector: "p" }),
    ).toBeInTheDocument();
    expect(screen.getByRole("status")).toHaveTextContent(copy.work.correct(24));
  });
});

describe("FR-15 Back during a shift (EXPERIENCE → Back navigation)", () => {
  it("browser Back and Esc do nothing on a question", async () => {
    await startTheShift();
    answer(right(0));
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    fireEvent.keyDown(document, { key: "Escape" });
    await settle();
    expect(
      screen.getByRole("heading", { level: 1, name: /Test question 1/ }),
    ).toBeInTheDocument();
    next();
    // Still one history entry: a second Back does nothing either.
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    expect(
      screen.getByRole("heading", { level: 1, name: /Test question 2/ }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: optionName(0) }),
    ).toBeInTheDocument();
  });

  it("Esc on the Shift result returns to the Map", async () => {
    await workFourOfFive();
    fireEvent.keyDown(document, { key: "Escape" });
    expect(
      await screen.findByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
  });

  it("browser Back on the Shift result returns to the Map", async () => {
    await workFourOfFive();
    act(() => {
      window.dispatchEvent(new PopStateEvent("popstate"));
    });
    expect(
      await screen.findByRole("heading", { level: 1, name: copy.map.heading }),
    ).toBeInTheDocument();
  });
});

describe("FR-13 FR-15 a last answer that ends the journey", () => {
  it("shows the Shift result first, then the Can't-continue sheet and the summary", async () => {
    // 3 days: the trip, the city day and the shift use them all; with €336
    // and no day left the rules end the journey out of days.
    work.totalDays = 3;
    await workFourOfFive();
    expect(screen.queryByRole("dialog")).toBeNull();
    // No unlock or work line once the journey is over.
    expect(screen.queryByText(/within reach|to go for|Work left/)).toBeNull();

    fireEvent.click(screen.getByRole("button", { name: copy.work.backToMap }));
    const sheet = await screen.findByRole("dialog", {
      name: copy.end.outOfDays.headline("Tokyo"),
    });
    fireEvent.click(
      within(sheet).getByRole("button", { name: copy.end.seeJourney }),
    );
    expect(
      await screen.findByRole("heading", {
        level: 1,
        name: copy.sum.failed.headline,
      }),
    ).toBeInTheDocument();
  });
});
