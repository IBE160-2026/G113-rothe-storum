// Story 4.2 (SM-2 prep, NFR-4, UX-DR8): whole journeys played through the
// real UI, on the phone (375 × 812) and desktop (1280 × 800) projects, with the real rules and content (no mocks, no
// fixtures in the app). The scripts and their numbers are the documented
// test data in epic-4-context.md (UJ-1, UJ-2) and spec-4-2 (the others); the
// test only clicks and reads what the screens show, it computes no rule.
// - UJ-1 (Ingrid): 5 destinations, 5 stamps, 2 photos, home on time → goal.
// - Home early with 1 stamp → goal not reached.
// - The 30-day limit: buses back and forth until the days run out → failed.
// - UJ-2 (Jonas): stuck in Rome with €20, every route and the city day
//   unavailable with their reasons; he calls home → "Almost there."
//   (The stranded edge case is in cant-continue.spec.ts.)
// The end of every journey is the Journey summary (Story 3.3); UJ-1 checks it
// in full.
import { expect, test } from "@playwright/test";
import {
  arrived,
  cityDay,
  expectStatus,
  noHorizontalScroll,
  passThrough,
  passport,
  pickMode,
  start,
  startsWith,
  travel,
} from "./helpers";

test.describe("Story 4.2 whole journeys", () => {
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
    await page.getByRole("button", { name: startsWith("Bergen") }).click();
    await pickMode(page, "Plane");
    await page.getByRole("button", { name: "Continue · €250" }).click();
    const home = page.getByRole("dialog", { name: "Fly home to Bergen?" });
    await expect(home.getByText("Goal will be reached")).toBeVisible();
    await expect(home.getByText("Stamps 5/5")).toBeVisible();
    await expect(home.getByText("€673", { exact: true })).toBeVisible();
    await expect(home.getByText("€423", { exact: true })).toBeVisible();
    await noHorizontalScroll(page);
    await home.getByRole("button", { name: "Fly home · €250" }).click();

    // The Journey summary (Story 3.3), as in the UJ-1 script (epic-4-context,
    // EXPERIENCE → UJ-1 climax): 16 days, 5 stamps, €423, two polaroids.
    await expect(
      page.getByRole("heading", {
        level: 1,
        name: "What an adventure, Ingrid.",
      }),
    ).toBeFocused();
    await expect(
      page.getByText("16 days, 5 stamps, safely home — a true explorer."),
    ).toBeVisible();
    await expect(page.getByText("Goal reached", { exact: true })).toBeVisible();
    for (const city of ["Copenhagen", "Paris", "London", "Rome", "Istanbul"]) {
      await expect(
        page.getByRole("img", { name: `${city} stamp` }),
      ).toBeVisible();
    }
    await expect(page.getByText("16 days used of 30")).toBeVisible();
    await expect(page.getByText("€423 left over")).toBeVisible();
    await expect(
      page.getByRole("button", {
        name: /^(Eiffel Tower|Louvre), Paris, Day 6$/,
      }),
    ).toHaveCount(2);
    await noHorizontalScroll(page);
  });

  test("home early with one stamp — goal not reached", async ({ page }) => {
    await start(page, "Ada");
    await travel(page, "Copenhagen", "Bus", 70);
    await cityDay(page, "Copenhagen", 90);
    await page.getByRole("button", { name: startsWith("Bergen") }).click();
    await pickMode(page, "Train");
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

    // The Journey summary (Story 3.3) for an early return.
    await expect(
      page.getByRole("heading", { level: 1, name: "Almost there." }),
    ).toBeFocused();
    await expect(
      page.getByText("1 stamp, safely home — next time, 4 more."),
    ).toBeVisible();
    await expect(
      page.getByText("Goal not reached", { exact: true }),
    ).toBeVisible();
    await noHorizontalScroll(page);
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
    await expectStatus(page, 29, "€520");

    // The last bus uses the last two days: the row never says "Day 31" (#90).
    await page.getByRole("button", { name: startsWith("Copenhagen") }).click();
    await expect(
      page.getByRole("radio", { name: /^Bus/ }),
    ).toHaveAccessibleName(/arrive Day 30/);
    await expect(page.getByText(/Day 31/)).toHaveCount(0);
    await pickMode(page, "Bus");
    await page.getByRole("button", { name: "Take the bus · €70" }).click();

    // Story 3.2: the Can't-continue sheet first; it cannot be dismissed.
    const cantContinue = page.getByRole("dialog", {
      name: "You're out of days in Copenhagen.",
    });
    await expect(cantContinue).toBeVisible();
    await noHorizontalScroll(page);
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
        "Out of days in Copenhagen. Every route teaches something — try again?",
      ),
    ).toBeVisible();
    await expect(
      page.getByText("Goal not reached", { exact: true }),
    ).toBeVisible();
    await noHorizontalScroll(page);
  });

  test("UJ-2 Jonas: stuck in Rome with €20, calls home — Almost there.", async ({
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
    // The last city day in Rome; back on the Map, Call home opens by itself,
    // once for this stay (FR-12, Story 3.2). "Not now" keeps him in Rome.
    await (
      await arrived(page, "Rome")
    )
      .getByRole("button", { name: "Plan the day" })
      .click();
    await page.getByRole("button", { name: "End the day — €70" }).click();
    await page.getByRole("button", { name: "Back to the map" }).click();
    const autoCall = page.getByRole("dialog", { name: "Call home" });
    await expect(autoCall).toBeVisible();
    await expect(
      autoCall.getByText("Calling home ends your journey without the goal."),
    ).toBeVisible();
    await autoCall.getByRole("button", { name: "Not now" }).click();
    await expect(page.getByRole("dialog")).toHaveCount(0);

    await expectStatus(page, 11, "€20");
    // Every route out of Rome is unaffordable (FR-9), home included: short
    // chips, and the route sheet gives the reason on every row.
    const routesOut = ["London", "Paris", "Istanbul", "Bergen"];
    for (const city of routesOut) {
      await expect(
        page.getByRole("button", { name: startsWith(city) }),
      ).toContainText("Not enough money");
    }
    for (const city of routesOut) {
      await page.getByRole("button", { name: startsWith(city) }).click();
      const sheet = page.getByRole("dialog");
      await expect(sheet).toBeVisible();
      // Every mode the route has (Rome → London is plane only).
      const rows = sheet.getByRole("radio");
      expect(await rows.count()).toBeGreaterThan(0);
      for (const row of await rows.all()) {
        await expect(row).toBeDisabled();
        await expect(row).toHaveAccessibleName(
          /Not enough money \(you have €20\)/,
        );
      }
      await page.keyboard.press("Escape");
      await expect(page.getByRole("dialog")).toHaveCount(0);
    }
    // A second city day here is unavailable too, with its reason.
    const card = page.getByRole("region", { name: "City day in Rome — €70" });
    await expect(
      card.getByRole("button", { name: "Plan the day" }),
    ).toHaveAttribute("aria-disabled", "true");
    await expect(
      card.getByText("Not enough for a night here (you have €20)"),
    ).toBeVisible();

    // Call home from the city-day card (FR-12): confirm it.
    await card.getByRole("button", { name: "Call home" }).click();
    const call = page.getByRole("dialog", { name: "Call home" });
    await expect(call).toBeVisible();
    await noHorizontalScroll(page);
    await call.getByRole("button", { name: "Call home" }).click();

    // The summary of UJ-2 (EXPERIENCE → UJ-2 climax): home with 3 stamps,
    // 17 days used, €20 left over, goal not reached, the Called home tag.
    await expect(
      page.getByRole("heading", { level: 1, name: "Almost there." }),
    ).toBeFocused();
    await expect(page.getByText("3 stamps, safely home.")).toBeVisible();
    await expect(
      page.getByText("Goal not reached", { exact: true }),
    ).toBeVisible();
    await expect(page.getByText("Called home", { exact: true })).toBeVisible();
    await expect(page.getByText("17 days used of 30")).toBeVisible();
    await expect(page.getByText("€20 left over")).toBeVisible();
    await noHorizontalScroll(page);
  });
});
