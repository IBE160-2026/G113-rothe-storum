// Story 4.2 (SM-2 prep, NFR-4, UX-DR8): whole journeys played through the
// real UI at 375 × 812, with the real rules and content (no mocks, no
// fixtures in the app). The scripts and their numbers are the documented
// test data in epic-4-context.md (UJ-1, UJ-2) and spec-4-2 (the others); the
// test only clicks and reads what the screens show, it computes no rule.
// - UJ-1 (Ingrid): 5 destinations, 5 stamps, 2 photos, home on time → goal.
// - Home early with 1 stamp → goal not reached.
// - The 30-day limit: buses back and forth until the days run out → failed.
// - UJ-2 (Jonas) up to Rome with €20: every route and the city day are
//   unavailable with their reasons. The rest (Call home, Story 3.2) is
//   blocked; see spec-4-2.
// The end screen is still the temporary one from Story 1.7 (headline, goal
// label, reason); the full Journey summary is Story 3.3.
import { expect, test, type Page } from "@playwright/test";

type Mode = "Plane" | "Train" | "Bus";
const verb: Record<Mode, string> = {
  Plane: "Take the plane",
  Train: "Take the train",
  Bus: "Take the bus",
};

async function noHorizontalScroll(page: Page) {
  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw, "no horizontal scroll").toBeLessThanOrEqual(cw);
}

async function start(page: Page, name: string) {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByLabel(/Your name/).fill(name);
  await page.getByRole("button", { name: "New journey" }).click();
  await expect(page.getByText("Day 1 of 30")).toBeVisible();
  await expect(page.getByText("€1,500")).toBeVisible();
}

/** Picks a destination chip and a mode, and confirms the trip. */
async function travel(page: Page, city: string, mode: Mode, price: number) {
  await page.getByRole("button", { name: new RegExp(`^${city}`) }).click();
  await page
    .getByRole("radio", { name: new RegExp(`^${mode}`) })
    .check({ force: true });
  await page.getByRole("button", { name: `${verb[mode]} · €${price}` }).click();
}

/** After a trip: the arrival card for `city`; returns it. */
async function arrived(page: Page, city: string, eyebrow?: string) {
  const card = page.getByRole("dialog", {
    name: new RegExp(`^(Welcome to|Back in) ${city}$`),
  });
  await expect(card).toBeVisible();
  if (eyebrow) await expect(card.getByText(eyebrow)).toBeVisible();
  return card;
}

/** "Plan the day" on the arrival card, the sights, then "End the day". */
async function cityDay(
  page: Page,
  city: string,
  total: number,
  sights: string[] = [],
) {
  const card = await arrived(page, city);
  await card.getByRole("button", { name: "Plan the day" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: `A day in ${city}` }),
  ).toBeFocused();
  for (const sight of sights) {
    await page.getByRole("button", { name: new RegExp(`^${sight}`) }).click();
  }
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: `End the day — €${total}` }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    `${city}, stamped.`,
  );
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: "Back to the map" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
}

async function passThrough(page: Page, city: string) {
  const card = await arrived(page, city);
  await card.getByRole("button", { name: "Just passing through" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
}

const passport = (page: Page, n: number, cities: string[]) =>
  page.getByRole("img", {
    name:
      `Explorer passport, ${n} of 5 stamps` +
      (cities.length ? `: ${cities.join(", ")}` : ""),
  });

test.describe("Story 4.2 whole journeys at 375 × 812", () => {
  test("UJ-1 Ingrid: five stamps, two photos, home on time — goal reached", async ({
    page,
  }) => {
    await start(page, "Ingrid");

    await travel(page, "Copenhagen", "Bus", 70);
    await arrived(page, "Copenhagen", "You've arrived · Day 3 of 30 · €1,430");
    await noHorizontalScroll(page);
    await cityDay(page, "Copenhagen", 90);
    await expect(passport(page, 1, ["Copenhagen"])).toBeVisible();

    await travel(page, "Paris", "Bus", 70);
    await arrived(page, "Paris", "You've arrived · Day 6 of 30 · €1,270");
    await cityDay(page, "Paris", 117, ["Eiffel Tower", "Louvre"]);

    await travel(page, "London", "Bus", 50);
    await cityDay(page, "London", 100);

    await travel(page, "Rome", "Plane", 140);
    await cityDay(page, "Rome", 70);

    await travel(page, "Istanbul", "Bus", 80);
    await cityDay(page, "Istanbul", 40);
    await expect(
      passport(page, 5, ["Copenhagen", "Paris", "London", "Rome", "Istanbul"]),
    ).toBeVisible();

    // Travel home: the goal line and the numbers before committing.
    await page.getByRole("button", { name: /^Bergen/ }).click();
    await page.getByRole("radio", { name: /^Plane/ }).check({ force: true });
    await page.getByRole("button", { name: "Continue · €250" }).click();
    const home = page.getByRole("dialog", { name: "Fly home to Bergen?" });
    await expect(home.getByText("Goal will be reached")).toBeVisible();
    await expect(home.getByText("Stamps 5/5")).toBeVisible();
    await expect(home.getByText("€673")).toBeVisible();
    await expect(home.getByText("€423")).toBeVisible();
    await noHorizontalScroll(page);
    await home.getByRole("button", { name: "Fly home · €250" }).click();

    await expect(
      page.getByRole("heading", { level: 1, name: "What an adventure." }),
    ).toBeFocused();
    await expect(page.getByText("Goal reached")).toBeVisible();
    await noHorizontalScroll(page);
  });

  test("home early with one stamp — goal not reached", async ({ page }) => {
    await start(page, "Ada");
    await travel(page, "Copenhagen", "Bus", 70);
    await cityDay(page, "Copenhagen", 90);
    await page.getByRole("button", { name: /^Bergen/ }).click();
    await page.getByRole("radio", { name: /^Train/ }).check({ force: true });
    await page.getByRole("button", { name: "Continue · €110" }).click();
    const home = page.getByRole("dialog", {
      name: "Take the train home to Bergen?",
    });
    await expect(
      home.getByText("You have 1 of 5 stamps — goal not reached"),
    ).toBeVisible();
    await home
      .getByRole("button", { name: "Take the train home · €110" })
      .click();

    await expect(
      page.getByRole("heading", { level: 1, name: "Almost there." }),
    ).toBeFocused();
    await expect(page.getByText("Goal not reached")).toBeVisible();
    await page.getByRole("button", { name: "New journey" }).click();
    await expect(
      page.getByRole("button", { name: "How to play" }),
    ).toBeVisible();
  });

  test("the 30-day limit: out of days in Copenhagen — the adventure ends", async ({
    page,
  }) => {
    await start(page, "Ada");
    await travel(page, "Copenhagen", "Bus", 70);
    await passThrough(page, "Copenhagen");
    // 14 buses back and forth (2 days each) reach Paris with 28 days used.
    for (let i = 0; i < 13; i++) {
      const to = i % 2 === 0 ? "Paris" : "Copenhagen";
      await travel(page, to, "Bus", 70);
      await passThrough(page, to);
    }
    await expect(page.getByText("Day 29 of 30")).toBeVisible();
    await expect(page.getByText("€520")).toBeVisible();

    // The last bus uses the last two days: the row never says "Day 31" (#90).
    await page.getByRole("button", { name: /^Copenhagen/ }).click();
    await expect(
      page.getByRole("radio", { name: /^Bus/ }),
    ).toHaveAccessibleName(/arrive Day 30/);
    await expect(page.getByText(/Day 31/)).toHaveCount(0);
    await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
    await page.getByRole("button", { name: "Take the bus · €70" }).click();

    await expect(
      page.getByRole("heading", { level: 1, name: "The adventure ends here." }),
    ).toBeFocused();
    await expect(page.getByText("Out of days in Copenhagen.")).toBeVisible();
    await expect(page.getByText("Goal not reached")).toBeVisible();
    await noHorizontalScroll(page);
  });

  test("UJ-2 Jonas up to Rome with €20: nothing he can afford, with the reasons", async ({
    page,
  }) => {
    await start(page, "Jonas");
    await travel(page, "New York", "Plane", 350);
    await cityDay(page, "New York", 110);
    // Two more city days there: no new stamp (repeat visit).
    for (let i = 0; i < 2; i++) {
      await page
        .getByRole("region", { name: "City day in New York — €110" })
        .getByRole("button", { name: "Plan the day" })
        .click();
      await expect(
        page.getByRole("heading", { level: 1, name: "Back in New York" }),
      ).toBeVisible();
      await page.getByRole("button", { name: "End the day — €110" }).click();
      await expect(
        page.getByRole("heading", {
          level: 1,
          name: "Another day in New York.",
        }),
      ).toBeFocused();
      await page.getByRole("button", { name: "Back to the map" }).click();
    }
    await expect(passport(page, 1, ["New York"])).toBeVisible();

    await travel(page, "Paris", "Plane", 320);
    await cityDay(page, "Paris", 80);
    await travel(page, "London", "Train", 90);
    await cityDay(page, "London", 100);
    await travel(page, "Rome", "Plane", 140);
    await cityDay(page, "Rome", 70);

    await expect(page.getByText("Day 11 of 30")).toBeVisible();
    await expect(page.getByText("€20", { exact: true })).toBeVisible();
    // Every route out is unaffordable (FR-9): short chips, and the sheet
    // gives the reason on every row.
    for (const city of ["London", "Paris", "Istanbul"]) {
      await expect(
        page.getByRole("button", { name: new RegExp(`^${city}`) }),
      ).toContainText("Not enough money");
    }
    await page.getByRole("button", { name: /^Paris/ }).click();
    for (const mode of ["Plane", "Train", "Bus"]) {
      const row = page.getByRole("radio", { name: new RegExp(`^${mode}`) });
      await expect(row).toBeDisabled();
      await expect(row).toHaveAccessibleName(
        /Not enough money \(you have €20\)/,
      );
    }
    await page.keyboard.press("Escape");
    // A second city day here is unavailable too, with its reason.
    const card = page.getByRole("region", { name: "City day in Rome — €70" });
    await expect(
      card.getByRole("button", { name: "Plan the day" }),
    ).toHaveAttribute("aria-disabled", "true");
    await expect(
      card.getByText("Not enough for a night here (you have €20)"),
    ).toBeVisible();
    // Blocked: Call home (Story 3.2) would open here (FR-12). Not tested
    // until it exists.
  });
});
