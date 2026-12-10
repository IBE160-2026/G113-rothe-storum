// #100 in Chromium at 375 × 812 (spec-gh-100; EXPERIENCE → IA → Back
// navigation): browser Back on the Map with nothing open stays on the Map,
// Back on the Journey summary stays there, and after "New journey" Back on
// Start keeps the browser default and leaves the page (here to about:blank,
// where the test's page began).
import { expect, test, type Page } from "@playwright/test";
import { passThrough, pickMode, start, travel } from "./helpers";

/**
 * The top entry's state and position. `history.length` also counts forward
 * entries that closed sheets left (a push drops them), so the position comes
 * from Chromium's Navigation API: `index` of the current entry, `entries` in
 * this page's list.
 */
const history = (page: Page) =>
  page.evaluate(() => {
    const nav = (
      window as unknown as {
        navigation: {
          currentEntry: { index: number };
          entries: () => unknown[];
        };
      }
    ).navigation;
    return {
      guard: window.history.state?.worldboundSheet === true,
      index: nav.currentEntry.index,
      entries: nav.entries().length,
      length: window.history.length,
    };
  });

/**
 * Back with the guard on top: the guard is pushed again at the same place,
 * once, with nothing above it, and the history did not grow.
 */
async function backKeepsGuard(page: Page) {
  const before = await history(page);
  expect(before.guard).toBe(true);
  await page.goBack();
  await expect
    .poll(async () => {
      const { guard, index, entries } = await history(page);
      return { guard, index, entries };
    })
    .toEqual({ guard: true, index: before.index, entries: before.index + 1 });
  expect((await history(page)).length).toBeLessThanOrEqual(before.length);
}

test("Back stays on the Map and the summary; on Start it leaves", async ({
  page,
}) => {
  await start(page, "Ingrid");
  const map = page.getByRole("heading", { level: 1, name: "Map" });
  await expect(map).toBeAttached();

  await backKeepsGuard(page);
  await expect(map).toBeAttached();
  await expect(page.getByText("Day 1 of 30", { exact: true })).toBeVisible();
  await expect(page).not.toHaveURL("about:blank");

  // Copenhagen and straight home: the journey ends on the summary.
  await travel(page, "Copenhagen", "Bus", 70);
  await passThrough(page, "Copenhagen");
  await page.getByRole("button", { name: /^Bergen/ }).click();
  await pickMode(page, "Train");
  await page.getByRole("button", { name: "Continue · €110" }).click();
  await page
    .getByRole("button", { name: "Take the train home · €110" })
    .click();
  const summary = page.getByRole("heading", {
    level: 1,
    name: "Almost there.",
  });
  await expect(summary).toBeVisible();

  await backKeepsGuard(page);
  await expect(summary).toBeVisible();
  await expect(page).not.toHaveURL("about:blank");

  await page.getByRole("button", { name: "New journey" }).click();
  await expect(page.getByRole("button", { name: "How to play" })).toBeVisible();
  // The guard was popped silently: Back on Start leaves the page.
  await page.goBack();
  await expect(page).toHaveURL("about:blank");
});
