// Shared steps for the Story 5.3 app tests (FR-15, FR-16). The real content
// has no question files until 5.2 merges (spec-5-3 Design Notes → E2E), so
// these tests wrap the content loader: `workContent` gives Tokyo a TEST
// sequence (`sequenceFor`, never real content) and sets the start money so
// that Amira has €240 after her Senso-ji city day, as in UJ-3. The rules
// still decide everything (AD-2).
//
//   vi.mock("../../src/content/load", async (importOriginal) => {
//     const actual = await importOriginal<typeof import("../../src/content/load")>();
//     const { workContent } = await import("./workFlow");
//     return { ...actual, loadContent: () => workContent(actual.loadContent(), work) };
//   });
import { act, fireEvent, render, screen, within } from "@testing-library/react";
import { expect } from "vitest";
import { createDeviceStorage } from "../../src/app/storage";
import type { Content, Question } from "../../src/rules/types";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";
import { sequenceFor } from "../rules/helpers";

export interface WorkOptions {
  /** Off: the real content unchanged (no work anywhere). */
  on: boolean;
  totalDays: number;
}

/** €600 plane + €90 stay + €8 Senso-ji = €698; €938 leaves €240 (UJ-3). */
export const UJ3_START_MONEY = 938;

export function workContent(content: Content, work: WorkOptions): Content {
  if (!work.on) return content;
  const tokyo = sequenceFor("tokyo", ["tokyo-senso-ji", "tokyo-skytree"]);
  return {
    ...content,
    config: {
      ...content.config,
      modes: {
        ...content.config.modes,
        explorer: {
          startMoney: UJ3_START_MONEY,
          totalDays: work.totalDays,
        },
      },
    },
    questions: [
      {
        destId: tokyo.destId,
        pictures: tokyo.pictures,
        questions: tokyo.questions as Question[],
      },
    ],
  };
}

/** The correct option of TEST question `i` (0-based in the sequence). */
export const right = (i: number) => i % 4;
/** A wrong option for TEST question `i`. */
export const wrong = (i: number) => (i + 1) % 4;
/** The name of option `choice` of a TEST question before it is answered. */
export const optionName = (choice: number) => {
  const letter = copy.work.letters[choice] ?? "";
  return copy.work.a11y.option(letter, letter);
};

export const settle = () => act(() => new Promise((r) => setTimeout(r, 30)));

export function startOnMap() {
  window.localStorage.clear();
  const storage = createDeviceStorage(window.localStorage);
  storage.markIntroSeen();
  render(<App storage={storage} />);
  fireEvent.click(screen.getByRole("button", { name: copy.start.newJourney }));
}

/**
 * UJ-3 up to the Map: Bergen → Tokyo by plane, a city day with Senso-ji,
 * back to the map with €240 on Day 3.
 */
export async function arriveInTokyoAndSpendADay() {
  fireEvent.click(screen.getByRole("button", { name: /^Tokyo/ }));
  fireEvent.click(screen.getByRole("radio", { name: /^Plane/ }));
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.route.primary(copy.route.verb.plane, 600),
    }),
  );
  fireEvent.click(
    within(
      await screen.findByRole("dialog", {
        name: copy.arrival.welcome("Tokyo"),
      }),
    ).getByRole("button", { name: copy.arrival.planDay }),
  );
  await screen.findByRole("heading", {
    level: 1,
    name: copy.cityDay.title("Tokyo"),
  });
  fireEvent.click(
    screen.getByRole("button", {
      name: copy.cityDay.toggleLabel("Senso-ji", 8),
    }),
  );
  fireEvent.click(
    screen.getByRole("button", { name: copy.cityDay.endDay(98) }),
  );
  fireEvent.click(
    screen.getByRole("button", { name: copy.dayComplete.backToMap }),
  );
  await screen.findByRole("heading", { level: 1, name: copy.map.heading });
  await settle();
  expect(screen.getByText("€240")).toBeInTheDocument();
}

/** Answers the question on screen with `choice` and goes on. */
export function answer(choice: number) {
  fireEvent.click(screen.getByRole("button", { name: optionName(choice) }));
}

/** "Next question" (or, after the last answer, the result button). */
export function next() {
  fireEvent.click(
    screen.getByRole("button", {
      name: new RegExp(`^(${copy.work.next}|${copy.work.finish})$`),
    }),
  );
}
