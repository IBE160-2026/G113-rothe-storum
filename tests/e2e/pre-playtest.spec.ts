// Story 4.4 preparation (automated, not a human playtest): the situations a
// first-time player can meet that the journeys in journeys.spec.ts do not
// cover, played through the real UI at 375 × 812. Numbers are checked against
// the rules on the real content first (spec-4-2 → Test data).
// - The last days: two city days in Paris from Day 29 (the second warns that
//   home can no longer be reached, Decision M, and then runs out of days).
// - A reload keeps the journey since Story 6.1 (FR-20, PRD Decision S; it was
//   lost under Decision L): Start shows the saved card, and "Start over"
//   starts fresh with the name prefilled. The full autosave flow is in
//   autosave.spec.ts.
// - A second journey after the end starts fresh: Day 1, €1,500, 0/5.
import { expect, test } from "@playwright/test";
import {
  expectStatus,
  noHorizontalScroll,
  passThrough,
  passport,
  pickMode,
  start,
  startsWith,
  travel,
} from "./helpers";

const bus = (page: Parameters<typeof start>[0], city: string) =>
  travel(page, city, "Bus", 70);

test.describe("Story 4.4 preparation at 375 × 812", () => {
  test("the last days: a city day on Day 29, a warned one on Day 30, then out of days", async ({
    page,
  }) => {
    await start(page, "Ada");
    await bus(page, "Copenhagen");
    await passThrough(page, "Copenhagen");
    for (let i = 0; i < 13; i++) {
      const to = i % 2 === 0 ? "Paris" : "Copenhagen";
      await bus(page, to);
      await passThrough(page, to);
    }
    await expectStatus(page, 29, "€520");

    // Day 29: a city day still fits, and home stays reachable afterwards.
    const card = page.getByRole("region", { name: "City day in Paris — €80" });
    await card.getByRole("button", { name: "Plan the day" }).click();
    // City day is shown first, so the missing warning means something (#95
    // review, finding 3: before, this also passed on the Map).
    await expect(
      page.getByRole("heading", { level: 1, name: "A day in Paris" }),
    ).toBeFocused();
    await expect(
      page.getByText("Heads up: after today you can't get home in time."),
    ).toHaveCount(0);
    await noHorizontalScroll(page);
    await page.getByRole("button", { name: "End the day — €80" }).click();
    await page.getByRole("button", { name: "Back to the map" }).click();
    await expect(page.getByText("Day 30 of 30", { exact: true })).toBeVisible();

    // Day 30: the city day is still possible, but the warning says so. Paris
    // has real work (Story 5.2), so after a city day the card is the work
    // variant (Story 5.3) and another city day is its second action.
    await page
      .getByRole("region", { name: "Work a shift" })
      .getByRole("button", { name: "Plan another day · €80" })
      .click();
    await expect(
      page.getByRole("heading", { level: 1, name: "Back in Paris" }),
    ).toBeFocused();
    await expect(
      page.getByText("Heads up: after today you can't get home in time."),
    ).toBeVisible();
    const end = page.getByRole("button", { name: "End the day — €80" });
    await expect(end).not.toHaveAttribute("aria-disabled");
    await end.click();

    // Story 3.2: the Can't-continue sheet first; it cannot be dismissed.
    const cantContinue = page.getByRole("dialog", {
      name: "You're out of days in Paris.",
    });
    await expect(cantContinue).toBeVisible();
    await page.keyboard.press("Escape");
    await expect(cantContinue).toBeVisible();
    await cantContinue
      .getByRole("button", { name: "See your journey" })
      .click();
    await expect(
      page.getByRole("heading", { level: 1, name: "The adventure ends here." }),
    ).toBeFocused();
    await expect(
      page.getByText(
        "Out of days in Paris. Every route teaches something — try again?",
      ),
    ).toBeVisible();
  });

  test("after a reload, Start over starts fresh with the name (Story 6.1)", async ({
    page,
  }) => {
    await start(page, "Ada");
    await bus(page, "Copenhagen");
    await passThrough(page, "Copenhagen");
    await expectStatus(page, 3, "€1,430");

    await page.reload();
    await page.getByRole("button", { name: "New journey" }).click();
    await page.getByRole("button", { name: "Start over" }).click();
    await expect(page.getByLabel(/Your name/)).toHaveValue("Ada");
    await page.getByRole("button", { name: "New journey" }).click();
    await expectStatus(page, 1, "€1,500");
  });

  test("a second journey after the end starts fresh with the same name", async ({
    page,
  }) => {
    await start(page, "Ada");
    await bus(page, "Copenhagen");
    await passThrough(page, "Copenhagen");
    await page.getByRole("button", { name: startsWith("Bergen") }).click();
    await pickMode(page, "Bus");
    await page.getByRole("button", { name: "Continue · €70" }).click();
    await page.getByRole("button", { name: "Take the bus home · €70" }).click();
    await expect(
      page.getByRole("heading", { level: 1, name: "Almost there." }),
    ).toBeVisible();

    await page.getByRole("button", { name: "New journey" }).click();
    await expect(page.getByLabel(/Your name/)).toHaveValue("Ada");
    await page.getByRole("button", { name: "New journey" }).click();
    await expectStatus(page, 1, "€1,500");
    await expect(passport(page, 0, [])).toBeVisible();
  });
});
