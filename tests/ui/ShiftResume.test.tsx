// @vitest-environment jsdom
// Story 5.3 Design Notes: a resumed shift (after a 6.1 reload) has no record
// of its earlier answers. The dots show them as neutral "answered", and the
// Shift result drops "{n} of 5" and the before → after values.
import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { ContentProvider } from "../../src/app/content";
import { loadContent } from "../../src/content/load";
import { apply, startJourney } from "../../src/rules/apply";
import type { GameState } from "../../src/rules/types";
import { copy } from "../../src/ui/copy";
import { ShiftResultScreen } from "../../src/ui/screens/ShiftResultScreen";
import { dotStates } from "../../src/ui/screens/shiftRun";

describe("FR-15 Story 5.3 a resumed shift", () => {
  it("dotStates: right, wrong, unknown (null) → answered, then current and pending", () => {
    expect(dotStates([true, false, null], 5, 3)).toEqual([
      "correct",
      "missed",
      "answered",
      "current",
      "pending",
    ]);
    expect(dotStates([null, null, null, null, null], 5, null)).toEqual(
      Array.from({ length: 5 }, () => "answered"),
    );
  });

  it("the Shift result: Shift complete · {city}, no {n} of 5, values after only", () => {
    const content = loadContent();
    const start = apply(null, startJourney({ name: "Amira" }), content);
    if (!start.ok) throw new Error("startJourney rejected");
    const game: GameState = {
      ...start.state,
      position: "tokyo",
      money: 336,
      daysUsed: 18,
      cityDays: { tokyo: 1 },
    };
    render(
      <ContentProvider>
        <ShiftResultScreen
          game={game}
          run={{
            moneyBefore: 288,
            daysUsedBefore: 18,
            results: [null, null, null, null, null],
            resumed: true,
          }}
          onDone={() => {}}
        />
      </ContentProvider>,
    );

    expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent(
      copy.work.complete("Tokyo"),
    );
    expect(screen.queryByText(/of 5 correct/)).toBeNull();
    const money = screen
      .getByText(copy.work.money, { selector: "dt" })
      .closest("div");
    expect(money?.querySelector("dd")?.textContent).toBe("€336");
    const day = screen
      .getByText(copy.work.day, { selector: "dt" })
      .closest("div");
    expect(day?.querySelector("dd")?.textContent).toBe("Day 19");
    expect(
      screen.getAllByText(copy.work.dot.answered(1)).length,
    ).toBeGreaterThan(0);
  });
});
