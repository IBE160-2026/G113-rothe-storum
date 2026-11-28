// Story 2.3 in the browser at 375 × 812 (FR-5, UX-DR1, UX-DR2, NFR-4): the
// arrival card after a trip, browser Back closes it, and "About {city}" on
// the city-day card reopens the same fact card in read mode; focus returns
// to the opener; no horizontal scroll.
import { expect, test } from "@playwright/test";

test("arrival card and About {city} at 375 px", async ({ page }) => {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await page.getByRole("button", { name: "Take the bus · €70" }).click();

  const arrival = page.getByRole("dialog", { name: "Welcome to Copenhagen" });
  await expect(arrival).toBeVisible();
  await expect(
    arrival.getByRole("heading", { name: "Welcome to Copenhagen" }),
  ).toBeFocused();
  await expect(
    arrival.getByRole("button", { name: "Plan the day" }),
  ).toBeVisible();

  await page.goBack();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();

  const about = page.getByRole("button", { name: "About Copenhagen" });
  await expect(
    page.getByRole("region", { name: "City day in Copenhagen — €90" }),
  ).toBeVisible();
  await about.click();
  const read = page.getByRole("dialog", { name: "About Copenhagen" });
  await expect(read).toBeVisible();
  await expect(read.getByRole("button")).toHaveCount(1);
  const { scrollWidth, clientWidth } = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
  expect(scrollWidth).toBeLessThanOrEqual(clientWidth);
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expect(about).toBeFocused();
});
