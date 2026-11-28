// Story 4.4 preparation (automated, not a human playtest): the situations a
// first-time player can meet that the journeys in journeys.spec.ts do not
// cover, played through the real UI at 375 × 812. Numbers are checked against
// the rules on the real content first (spec-4-2 → Test data).
// - The last days: two city days in Paris from Day 29 (the second warns that
//   home can no longer be reached, Decision M, and then runs out of days).
// - No save in the core (PRD Decision L): a reload ends the journey; the name
//   and the intro flag survive, so New journey starts fresh with the name.
// - A second journey after the end starts fresh: Day 1, €1,500, 0/5.
import { expect, test, type Page } from "@playwright/test";

async function start(page: Page, name: string) {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByLabel(/Your name/).fill(name);
  await page.getByRole("button", { name: "New journey" }).click();
}

async function bus(page: Page, city: string) {
  await page.getByRole("button", { name: new RegExp(`^${city}`) }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await page.getByRole("button", { name: "Take the bus · €70" }).click();
}

async function passThrough(page: Page, city: string) {
  await page
    .getByRole("dialog", { name: `Welcome to ${city}` })
    .getByRole("button", { name: "Just passing through" })
    .click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
}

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
    await expect(page.getByText("Day 29 of 30")).toBeVisible();
    await expect(page.getByText("€520")).toBeVisible();

    // Day 29: a city day still fits, and home stays reachable afterwards.
    const card = page.getByRole("region", { name: "City day in Paris — €80" });
    await card.getByRole("button", { name: "Plan the day" }).click();
    await expect(
      page.getByText("Heads up: after today you can't get home in time."),
    ).toHaveCount(0);
    await page.getByRole("button", { name: "End the day — €80" }).click();
    await page.getByRole("button", { name: "Back to the map" }).click();
    await expect(page.getByText("Day 30 of 30")).toBeVisible();

    // Day 30: the city day is still possible, but the warning says so.
    await card.getByRole("button", { name: "Plan the day" }).click();
    await expect(
      page.getByText("Heads up: after today you can't get home in time."),
    ).toBeVisible();
    const end = page.getByRole("button", { name: "End the day — €80" });
    await expect(end).not.toHaveAttribute("aria-disabled");
    await end.click();

    await expect(
      page.getByRole("heading", { level: 1, name: "The adventure ends here." }),
    ).toBeFocused();
    await expect(page.getByText(/Out of days in Paris\./)).toBeVisible();
  });

  test("a reload ends the journey (no save in the core); New journey starts fresh", async ({
    page,
  }) => {
    await start(page, "Ada");
    await bus(page, "Copenhagen");
    await passThrough(page, "Copenhagen");
    await expect(page.getByText("€1,430")).toBeVisible();

    await page.reload();
    await expect(
      page.getByRole("button", { name: "New journey" }),
    ).toBeVisible();
    await expect(page.getByLabel(/Your name/)).toHaveValue("Ada");
    await page.getByRole("button", { name: "New journey" }).click();
    await expect(page.getByText("Day 1 of 30")).toBeVisible();
    await expect(page.getByText("€1,500")).toBeVisible();
  });

  test("a second journey after the end starts fresh with the same name", async ({
    page,
  }) => {
    await start(page, "Ada");
    await bus(page, "Copenhagen");
    await passThrough(page, "Copenhagen");
    await page.getByRole("button", { name: /^Bergen/ }).click();
    await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
    await page.getByRole("button", { name: "Continue · €70" }).click();
    await page.getByRole("button", { name: "Take the bus home · €70" }).click();
    await expect(
      page.getByRole("heading", { level: 1, name: "Almost there." }),
    ).toBeVisible();

    await page.getByRole("button", { name: "New journey" }).click();
    await expect(page.getByLabel(/Your name/)).toHaveValue("Ada");
    await page.getByRole("button", { name: "New journey" }).click();
    await expect(page.getByText("Day 1 of 30")).toBeVisible();
    await expect(page.getByText("€1,500")).toBeVisible();
    await expect(
      page.getByRole("img", { name: "Explorer passport, 0 of 5 stamps" }),
    ).toBeVisible();
  });
});
