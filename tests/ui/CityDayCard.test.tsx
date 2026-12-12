// @vitest-environment jsdom
// Story 2.3 (decision A): the city-day card on the Map. States come from
// apply() on the real content and cityDayStatus() (AD-3). "About {city}" is
// the entry that reopens the fact card (AC 2); "Plan the day" goes to City
// day (Story 2.4) and is unavailable with its reason when the city day is.
import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { loadContent } from "../../src/content/load";
import { apply, startJourney } from "../../src/rules/apply";
import { cityDayStatus, shiftStatus } from "../../src/rules/queries";
import type {
  Content,
  GameState,
  Question,
  ShiftStatus,
} from "../../src/rules/types";
import { CityDayCard } from "../../src/ui/components/CityDayCard";
import { copy } from "../../src/ui/copy";
import { sequenceFor } from "../rules/helpers";

const content = loadContent();

function state(overrides: Partial<GameState> = {}): GameState {
  const start = apply(null, startJourney({ name: "Ingrid" }), content);
  if (!start.ok) throw new Error("startJourney rejected");
  return {
    ...start.state,
    position: "paris",
    money: 1270,
    daysUsed: 5,
    ...overrides,
  };
}

function renderCard(game: GameState) {
  const onPlanDay = vi.fn();
  const onAbout = vi.fn();
  const { container } = render(
    <CityDayCard
      city="Paris"
      cityDay={cityDayStatus(game, content)}
      stamped={game.stamps.some((s) => s.id === "paris")}
      money={game.money}
      onPlanDay={onPlanDay}
      onAbout={onAbout}
    />,
  );
  return { onPlanDay, onAbout, container };
}

describe("Story 2.3 city-day card (FR-5, FR-8, FR-10)", () => {
  it("shows the city, the stay price from the rules and both actions", () => {
    const { onPlanDay } = renderCard(state());

    expect(
      screen.getByRole("region", { name: copy.map.card.title("Paris", 80) }),
    ).toBeInTheDocument();
    expect(screen.getByText(copy.map.card.eyebrow("Paris"))).toBeVisible();
    expect(
      screen.getByText(copy.map.card.hintFirst("Paris")),
    ).toBeInTheDocument();

    fireEvent.click(
      screen.getByRole("button", { name: copy.map.card.planDay }),
    );
    expect(onPlanDay).toHaveBeenCalledTimes(1);
  });

  it("AC2 entry: About {city} reports the button so focus can return to it", () => {
    const { onAbout } = renderCard(state());
    const about = screen.getByRole("button", {
      name: copy.map.card.about("Paris"),
    });
    expect(about).toHaveAttribute("aria-haspopup", "dialog");

    fireEvent.click(about);
    expect(onAbout).toHaveBeenCalledExactlyOnceWith(about);
  });

  it("uses the repeat hint when Paris is already stamped", () => {
    renderCard(
      state({ stamps: [{ id: "paris", day: 6 }], cityDays: { paris: 1 } }),
    );
    expect(
      screen.getByText(copy.map.card.hintRepeat("Paris")),
    ).toBeInTheDocument();
  });

  it("shows Plan the day unavailable with the reason when money is short", () => {
    const game = state({ money: 40 });
    expect(cityDayStatus(game, content).reason).toBe("NOT_ENOUGH_MONEY");
    const { onPlanDay } = renderCard(game);

    const plan = screen.getByRole("button", { name: copy.map.card.planDay });
    expect(plan).toHaveAttribute("aria-disabled", "true");
    expect(plan).toHaveAccessibleDescription(copy.arrival.notEnoughMoney(40));
    fireEvent.click(plan);
    expect(onPlanDay).not.toHaveBeenCalled();
  });

  it("renders nothing at home (no city day there)", () => {
    const { container } = renderCard(state({ position: "home" }));
    expect(container).toBeEmptyDOMElement();
  });
});

// Story 5.3: the work variant (FR-15; EXPERIENCE → City-day card [EXT],
// State Patterns → Work unavailable). Tokyo gets a TEST sequence (the real
// content has none until 5.2); Paris has no work. Every value comes from
// shiftStatus() and cityDayStatus() (AD-3).
// (jsdom has no file URLs, so the sequence is added to the loaded content
// as the loader would return it.)
const tokyoSequence = sequenceFor("tokyo", ["tokyo-senso-ji", "tokyo-skytree"]);
const workContent: Content = {
  ...content,
  questions: [
    {
      destId: "tokyo",
      pictures: tokyoSequence.pictures,
      questions: tokyoSequence.questions as Question[],
    },
  ],
};

function inTokyo(overrides: Partial<GameState> = {}): GameState {
  const start = apply(null, startJourney({ name: "Amira" }), workContent);
  if (!start.ok) throw new Error("startJourney rejected");
  return {
    ...start.state,
    position: "tokyo",
    money: 240,
    daysUsed: 15,
    stamps: [{ id: "tokyo", day: 15 }],
    cityDays: { tokyo: 1 },
    ...overrides,
  };
}

function renderWorkCard(
  game: GameState,
  shift: ShiftStatus = shiftStatus(game, workContent),
) {
  const onPlanDay = vi.fn();
  const onStartShift = vi.fn();
  const city =
    workContent.destinations.find((d) => d.id === game.position)?.name ?? "";
  render(
    <CityDayCard
      city={city}
      cityDay={cityDayStatus(game, workContent)}
      stamped={game.stamps.some((s) => s.id === game.position)}
      money={game.money}
      onPlanDay={onPlanDay}
      onAbout={vi.fn()}
      shift={shift}
      cityDaysHere={game.cityDays[game.position] ?? 0}
      answeredHere={game.questionsUsed?.[game.position] ?? 0}
      daysPerShift={workContent.config.work.daysPerShift}
      onStartShift={onStartShift}
    />,
  );
  return { onPlanDay, onStartShift };
}

const startButton = () => screen.getByRole("button", { name: copy.work.start });

describe("FR-15 city-day card, work variant (Story 5.3)", () => {
  it("after a city day here: Work a shift, its cost, Start a shift and Plan another day", () => {
    const { onPlanDay, onStartShift } = renderWorkCard(inTokyo());

    expect(
      screen.getByRole("region", { name: copy.work.title }),
    ).toBeInTheDocument();
    expect(screen.getByText(copy.work.meta(1, 5, 120))).toBeInTheDocument();
    expect(screen.getByText(copy.work.noStay)).toBeInTheDocument();
    fireEvent.click(startButton());
    expect(onStartShift).toHaveBeenCalledTimes(1);
    fireEvent.click(
      screen.getByRole("button", { name: copy.work.planAnother(90) }),
    );
    expect(onPlanDay).toHaveBeenCalledTimes(1);
    expect(
      screen.queryByRole("button", { name: copy.map.card.planDay }),
    ).toBeNull();
  });

  it("NO_CITY_DAY_HERE: Plan the day stays primary, with the hint to spend a city day first", () => {
    const game = inTokyo({ cityDays: {}, stamps: [] });
    expect(shiftStatus(game, workContent).reason).toBe("NO_CITY_DAY_HERE");
    renderWorkCard(game);

    expect(
      screen.getByRole("button", { name: copy.map.card.planDay }),
    ).not.toHaveAttribute("aria-disabled");
    expect(
      screen.getByText(copy.work.unavailable.noCityDay),
    ).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: copy.work.start })).toBeNull();
  });

  it("NO_WORK_HERE: the core card, and after a city day the quiet hint (D3)", () => {
    const before = inTokyo({ position: "paris", cityDays: {}, stamps: [] });
    expect(shiftStatus(before, workContent).reason).toBe("NO_WORK_HERE");
    renderWorkCard(before);
    expect(
      screen.queryByText(copy.work.unavailable.noWork("Paris")),
    ).toBeNull();
    expect(
      screen.getByRole("button", { name: copy.map.card.planDay }),
    ).toBeInTheDocument();
  });

  it("NO_WORK_HERE after a city day there: No work in {city} on this trip.", () => {
    renderWorkCard(
      inTokyo({
        position: "paris",
        cityDays: { paris: 1 },
        stamps: [{ id: "paris", day: 6 }],
      }),
    );
    expect(
      screen.getByText(copy.work.unavailable.noWork("Paris")),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("button", { name: copy.map.card.planDay }),
    ).toBeInTheDocument();
    expect(screen.queryByRole("button", { name: copy.work.start })).toBeNull();
  });

  it("NO_QUESTIONS_LEFT, all 15 used: Start a shift is unavailable with its reason", () => {
    const game = inTokyo({ questionsUsed: { tokyo: 15 } });
    expect(shiftStatus(game, workContent).reason).toBe("NO_QUESTIONS_LEFT");
    const { onStartShift } = renderWorkCard(game);

    const start = startButton();
    expect(start).toHaveAttribute("aria-disabled", "true");
    expect(start).toHaveAccessibleDescription(
      "No more work in Tokyo — you've answered all 15 questions here.",
    );
    fireEvent.click(start);
    expect(onStartShift).not.toHaveBeenCalled();
  });

  it("NO_QUESTIONS_LEFT with some left: Not enough questions left for a full shift here.", () => {
    const game = inTokyo();
    renderWorkCard(game, {
      ...shiftStatus(game, workContent),
      available: false,
      reason: "NO_QUESTIONS_LEFT",
      questionsLeft: 3,
      daysUsedAfter: null,
    });
    expect(startButton()).toHaveAccessibleDescription(
      copy.work.unavailable.tooFew,
    );
  });

  it("NOT_ENOUGH_DAYS: No days left for a shift.", () => {
    const game = inTokyo({ daysUsed: 30 });
    expect(shiftStatus(game, workContent).reason).toBe("NOT_ENOUGH_DAYS");
    renderWorkCard(game);
    expect(startButton()).toHaveAttribute("aria-disabled", "true");
    expect(startButton()).toHaveAccessibleDescription(
      copy.work.unavailable.noDays,
    );
  });

  it("an open shift: Continue the shift, and no Plan another day", () => {
    const game = inTokyo({ questionsUsed: { tokyo: 2 }, daysUsed: 16 });
    expect(shiftStatus(game, workContent).open).toBe(true);
    const { onStartShift } = renderWorkCard(game);
    fireEvent.click(screen.getByRole("button", { name: copy.work.continue }));
    expect(onStartShift).toHaveBeenCalledTimes(1);
    expect(
      screen.queryByRole("button", { name: copy.work.planAnother(90) }),
    ).toBeNull();
  });

  it("Plan another day is unavailable with the day's reason when money is short; the shift is not", () => {
    const game = inTokyo({ money: 40 });
    expect(cityDayStatus(game, workContent).reason).toBe("NOT_ENOUGH_MONEY");
    const { onPlanDay } = renderWorkCard(game);

    const plan = screen.getByRole("button", {
      name: copy.work.planAnother(90),
    });
    expect(plan).toHaveAttribute("aria-disabled", "true");
    expect(plan).toHaveAccessibleDescription(copy.arrival.notEnoughMoney(40));
    fireEvent.click(plan);
    expect(onPlanDay).not.toHaveBeenCalled();
    expect(startButton()).not.toHaveAttribute("aria-disabled");
  });

  it("homeUnreachable: the Heads up warning, which never blocks", () => {
    const game = inTokyo();
    renderWorkCard(game, {
      ...shiftStatus(game, workContent),
      homeUnreachable: true,
    });
    expect(screen.getByText(copy.cityDay.warning)).toBeInTheDocument();
    expect(startButton()).not.toHaveAttribute("aria-disabled");
    expect(startButton()).toHaveAccessibleDescription(copy.cityDay.warning);
  });
});
