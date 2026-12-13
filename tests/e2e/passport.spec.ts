// Story 2.5 in the browser at 375 × 812 (FR-3, FR-22, UX-DR1, UX-DR2):
// the Map's strip opens the Passport on the Stamps tab, arrow keys switch
// tabs, browser Back returns to the Map with focus on the strip; Day
// complete → "View album" opens the Album tab, a print opens the Polaroid
// sheet, Back closes only the sheet, and "‹ Back" (#194) returns to the same Day
// complete. No horizontal scroll, also at 320 px with 200 % text.
import { expect, test, type Page } from "@playwright/test";

async function noHorizontalScroll(page: Page) {
  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw).toBeLessThanOrEqual(cw);
}

async function newJourney(page: Page) {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();
}

const passport = (page: Page) =>
  page.getByRole("heading", { level: 1, name: "Explorer passport" });

test("strip → Stamps tab, arrow keys, Back to the Map at 375 px", async ({
  page,
}) => {
  await newJourney(page);
  const strip = page.getByRole("button", {
    name: "Explorer passport, 0 of 5 stamps",
  });
  const box = await strip.boundingBox();
  expect(box?.height ?? 0).toBeGreaterThanOrEqual(44);
  await strip.click();

  await expect(passport(page)).toBeFocused();
  await expect(page).toHaveTitle("Passport — Worldbound");
  const stampsTab = page.getByRole("tab", { name: /^Stamps/ });
  const albumTab = page.getByRole("tab", { name: /^Album/ });
  await expect(stampsTab).toHaveAttribute("aria-selected", "true");
  await expect(page.getByText("Next city day")).toBeVisible();
  await noHorizontalScroll(page);

  await stampsTab.focus();
  await page.keyboard.press("ArrowRight");
  await expect(albumTab).toBeFocused();
  await expect(albumTab).toHaveAttribute("aria-selected", "true");
  await expect(page.getByText("Your next photo goes here")).toBeVisible();

  await page.goBack();
  await expect(strip).toBeFocused();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeAttached();
});

test("Day complete → View album → print → Back → ‹ Back → Day complete", async ({
  page,
}) => {
  await newJourney(page);
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await page.getByRole("button", { name: "Take the bus · €70" }).click();
  await page
    .getByRole("dialog", { name: "Welcome to Copenhagen" })
    .getByRole("button", { name: "Plan the day" })
    .click();
  await page.getByRole("button", { name: /^Nyhavn/ }).click();
  await page.getByRole("button", { name: "End the day — €102" }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    "Copenhagen, stamped.",
  );

  const viewAlbum = page.getByRole("button", { name: "View album" });
  await viewAlbum.click();
  await expect(passport(page)).toBeFocused();
  await expect(page.getByRole("tab", { name: /^Album/ })).toHaveAttribute(
    "aria-selected",
    "true",
  );
  await noHorizontalScroll(page);

  const print = page.getByRole("button", {
    name: /^Nyhavn canal tour, Copenhagen, Day 3/,
  });
  await print.click();
  await expect(page.getByRole("dialog")).toBeVisible();
  await page.goBack();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expect(print).toBeFocused();
  await expect(passport(page)).toBeVisible();

  // #194: from Day complete the button is "‹ Back" and returns there.
  await page.getByRole("button", { name: "Back", exact: true }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    "Copenhagen, stamped.",
  );
  await expect(viewAlbum).toBeFocused();
  await expect(page).toHaveTitle("Day complete — Worldbound");

  await page.getByRole("button", { name: "Back to the map" }).click();
  await expect(
    page.getByRole("button", {
      name: "Explorer passport, 1 of 5 stamps: Copenhagen",
    }),
  ).toBeVisible();
});

test("Passport at 320 px with 200 % text: no sideways scroll", async ({
  page,
}) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await newJourney(page);
  await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: /^Explorer passport/ }).click();
  await expect(passport(page)).toBeVisible();
  await noHorizontalScroll(page);
  await page.getByRole("tab", { name: /^Album/ }).click();
  await noHorizontalScroll(page);
});
