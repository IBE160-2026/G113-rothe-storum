// Story 6.1 (FR-20, FR-2, AD-8) at 375 × 812: a journey survives a reload.
// Start shows "Welcome back" and the Saved journey card; "Continue journey"
// lands on the Map with the same city, day and money, and the next trip
// works. "New journey" asks first; "Start over" clears the save. A corrupt
// save is removed with the info banner. axe checks the card and the confirm.
import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";
import {
  cityDay,
  expectStatus,
  noHorizontalScroll,
  passport,
  passThrough,
  pickMode,
  start,
  startsWith,
  travel,
} from "./helpers";

const KEY = "worldbound.journey";

const savedCard = (page: Page) =>
  page.getByRole("group", { name: /^Saved journey:/ });

async function noAxeViolations(page: Page) {
  const { violations } = await new AxeBuilder({ page }).analyze();
  expect(
    violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(" ")}`),
  ).toEqual([]);
}

/** Ingrid flies to Paris and spends a city day: Day 3, €1,240, 1 stamp. */
async function ingridInParis(page: Page) {
  await start(page, "Ingrid");
  await travel(page, "Paris", "Plane", 180);
  await cityDay(page, "Paris", 80);
  await expectStatus(page, 3, "€1,240");
}

test("reload, Continue journey: the Map at the same city, day and money; the next trip works", async ({
  page,
}) => {
  await ingridInParis(page);

  await page.reload();
  await expect(page.getByText("Welcome back")).toBeVisible();
  await expect(savedCard(page)).toHaveAccessibleName(
    "Saved journey: Ingrid · Explorer · Day 3 of 30 · Paris · €1,240 · 1/5",
  );
  await expect(page.getByText("1 of 5 stamps")).toBeVisible();
  await expect(page.getByLabel(/Your name/)).toHaveCount(0);
  await noHorizontalScroll(page);
  await noAxeViolations(page);

  await page.getByRole("button", { name: "Continue journey" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeVisible();
  await expectStatus(page, 3, "€1,240");
  await expect(passport(page, 1, ["Paris"])).toBeVisible();
  // Neither the arrival card nor any other sheet opens again.
  await expect(page.getByRole("dialog")).toHaveCount(0);

  await travel(page, "Rome", "Train", 90);
  await passThrough(page, "Rome");
  await expectStatus(page, 4, "€1,150");

  // The trip was saved too.
  await page.reload();
  await expect(savedCard(page)).toHaveAccessibleName(
    "Saved journey: Ingrid · Explorer · Day 4 of 30 · Rome · €1,150 · 1/5",
  );
});

test("a saved journey skips the intro even without the intro flag", async ({
  page,
}) => {
  await ingridInParis(page);
  await page.evaluate(() =>
    window.localStorage.removeItem("worldbound.introSeen"),
  );
  await page.reload();
  await page.getByRole("button", { name: "Continue journey" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeVisible();
});

test("New journey asks first: Keep my journey, then Start over clears the save", async ({
  page,
}) => {
  await ingridInParis(page);
  await page.reload();

  await page.getByRole("button", { name: "New journey" }).click();
  await expect(
    page.getByRole("heading", { name: "Start a new journey?" }),
  ).toBeFocused();
  await expect(
    page.getByText(
      "Ingrid's journey (Paris, Day 3, 1 stamp) will be lost. It can't be brought back.",
    ),
  ).toBeVisible();
  await noHorizontalScroll(page);
  await noAxeViolations(page);

  await page.getByRole("button", { name: "Keep my journey" }).click();
  await expect(savedCard(page)).toBeVisible();
  await expect(
    page.getByRole("button", { name: "Continue journey" }),
  ).toBeVisible();
  expect(
    await page.evaluate((key) => window.localStorage.getItem(key), KEY),
  ).not.toBeNull();

  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: "Start over" }).click();
  await expect(page.getByLabel(/Your name/)).toHaveValue("Ingrid");
  expect(
    await page.evaluate((key) => window.localStorage.getItem(key), KEY),
  ).toBeNull();

  await page.getByRole("button", { name: "New journey" }).click();
  await expectStatus(page, 1, "€1,500");
  await page.reload();
  await expect(savedCard(page)).toHaveAccessibleName(
    "Saved journey: Ingrid · Explorer · Day 1 of 30 · Bergen · €1,500 · 0/5",
  );
});

test("a corrupt save is removed with the banner over an empty form", async ({
  page,
}) => {
  await page.goto("/");
  await page.evaluate((key) => {
    window.localStorage.setItem("worldbound.introSeen", "1");
    window.localStorage.setItem("worldbound.lastName", "Ingrid");
    window.localStorage.setItem(key, "{not json");
  }, KEY);
  await page.reload();

  const banner = page.getByRole("status").filter({
    hasText:
      "We couldn't read your saved journey, so it's been cleared. Fresh start!",
  });
  await expect(banner).toBeVisible();
  await expect(page.getByLabel(/Your name/)).toHaveValue("");
  await expect(savedCard(page)).toHaveCount(0);
  expect(
    await page.evaluate((key) => window.localStorage.getItem(key), KEY),
  ).toBeNull();
  await noAxeViolations(page);

  // The intro flag is kept: New journey goes straight to the Map.
  await page.getByRole("button", { name: "New journey" }).click();
  await expectStatus(page, 1, "€1,500");
});

test("an ended journey continues to its end screen", async ({ page }) => {
  await start(page, "Ingrid");
  await travel(page, "Copenhagen", "Bus", 70);
  await passThrough(page, "Copenhagen");
  await page.getByRole("button", { name: startsWith("Bergen") }).click();
  await pickMode(page, "Train");
  await page.getByRole("button", { name: "Continue · €110" }).click();
  await page
    .getByRole("dialog", { name: "Take the train home to Bergen?" })
    .getByRole("button", { name: "Take the train home · €110" })
    .click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Almost there." }),
  ).toBeVisible();

  await page.reload();
  await page.getByRole("button", { name: "Continue journey" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Almost there." }),
  ).toBeVisible();
});
