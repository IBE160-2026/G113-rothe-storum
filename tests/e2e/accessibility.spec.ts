// Story 4.2 (UX-DR8) and groundwork for Story 4.3 (NFR-4, NFR-5): the core
// loop with the keyboard only, dark mode, reduced motion, Back and Esc from
// Day complete, and the running total's live region, in Chrome at 375 × 812.
// Values come from the screens; the journey is the start of UJ-1.
import { expect, test, type Page } from "@playwright/test";

async function start(page: Page) {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
}

const focusedName = (page: Page) =>
  page.evaluate(() => {
    const el = document.activeElement as HTMLInputElement | null;
    if (el === null) return "";
    const label = el.labels?.[0]?.textContent;
    return (
      el.getAttribute("aria-label") ??
      label?.trim() ??
      el.textContent?.trim() ??
      ""
    );
  });

/** Presses Tab until the focused element's name matches, at most 25 times. */
async function tabTo(page: Page, name: RegExp) {
  for (let i = 0; i < 25; i++) {
    if (name.test(await focusedName(page))) return;
    await page.keyboard.press("Tab");
  }
  throw new Error(`Tab never reached ${name}`);
}

async function noHorizontalScroll(page: Page) {
  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw).toBeLessThanOrEqual(cw);
}

test("keyboard only: start, travel, arrival, city day, Day complete, back to the Map", async ({
  page,
}) => {
  await start(page);
  await tabTo(page, /^New journey$/);
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();

  await tabTo(page, /^Copenhagen/);
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("heading", { name: "Bergen → Copenhagen" }),
  ).toBeFocused();
  await tabTo(page, /^Plane|^Train|^Bus/);
  // One Tab stop for the radio group; arrows move within it.
  await page.keyboard.press("Space");
  await page.keyboard.press("ArrowDown");
  await page.keyboard.press("ArrowDown");
  await expect(page.getByRole("radio", { name: /^Bus/ })).toBeChecked();
  await tabTo(page, /^Take the bus · €70$/);
  await page.keyboard.press("Enter");

  await expect(
    page.getByRole("heading", { name: "Welcome to Copenhagen" }),
  ).toBeFocused();
  await tabTo(page, /^Plan the day$/);
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("heading", { level: 1, name: "A day in Copenhagen" }),
  ).toBeFocused();

  await tabTo(page, /^Nyhavn/);
  await page.keyboard.press("Space");
  await expect(page.getByRole("button", { name: /^Nyhavn/ })).toHaveAttribute(
    "aria-pressed",
    "true",
  );
  // The running total is announced politely after the toggle.
  await expect(page.locator("[aria-live='polite']")).toHaveText(
    "Total €102, money after €1,328",
  );
  await tabTo(page, /^End the day — €102$/);
  await page.keyboard.press("Enter");

  await expect(page.getByRole("heading", { level: 1 })).toBeFocused();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    "Copenhagen, stamped.",
  );
  await tabTo(page, /^Nyhavn canal tour, Copenhagen/);
  await page.keyboard.press("Enter");
  await expect(page.getByRole("dialog")).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expect(
    page.getByRole("button", { name: /^Nyhavn canal tour, Copenhagen/ }),
  ).toBeFocused();
  await tabTo(page, /^Back to the map$/);
  await page.keyboard.press("Enter");
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
});

test("browser Back and Esc from Day complete return to the Map", async ({
  page,
}) => {
  await start(page);
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await page.getByRole("button", { name: "Take the bus · €70" }).click();
  await page
    .getByRole("dialog", { name: "Welcome to Copenhagen" })
    .getByRole("button", { name: "Plan the day" })
    .click();
  await page.getByRole("button", { name: "End the day — €90" }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    "Copenhagen, stamped.",
  );
  await page.goBack();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
  await expect(page.getByText("€1,340")).toBeVisible();

  await page
    .getByRole("region", { name: "City day in Copenhagen — €90" })
    .getByRole("button", { name: "Plan the day" })
    .click();
  await page.getByRole("button", { name: "End the day — €90" }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    "Another day in Copenhagen.",
  );
  await page.keyboard.press("Escape");
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
  await expect(page.getByText("€1,250")).toBeVisible();
});

for (const reducedMotion of ["reduce", "no-preference"] as const) {
  test(`the stamp landing with reduced motion: ${reducedMotion}`, async ({
    page,
  }) => {
    await page.emulateMedia({ reducedMotion });
    await start(page);
    await page.getByRole("button", { name: "New journey" }).click();
    await page.getByRole("button", { name: /^Copenhagen/ }).click();
    await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
    await page.getByRole("button", { name: "Take the bus · €70" }).click();
    await page
      .getByRole("dialog", { name: "Welcome to Copenhagen" })
      .getByRole("button", { name: "Plan the day" })
      .click();
    await page.getByRole("button", { name: "End the day — €90" }).click();
    const stamp = page.locator("svg[viewBox='0 0 50 50']").first();
    await expect(stamp).toBeVisible();
    const animation = await stamp.evaluate(
      (el) => getComputedStyle(el.parentElement as Element).animationName,
    );
    if (reducedMotion === "reduce") expect(animation).toBe("none");
    else expect(animation).not.toBe("none");
  });
}

test.describe("dark mode", () => {
  test.use({ colorScheme: "dark" });

  test("the core screens use the dark theme and never scroll sideways", async ({
    page,
  }) => {
    await start(page);
    const background = () =>
      page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    // DESIGN → dark `background` #0F1B26.
    expect(await background()).toBe("rgb(15, 27, 38)");
    await page.getByRole("button", { name: "New journey" }).click();
    await noHorizontalScroll(page);
    await page.getByRole("button", { name: /^Copenhagen/ }).click();
    await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
    await noHorizontalScroll(page);
    await page.getByRole("button", { name: "Take the bus · €70" }).click();
    await expect(
      page.getByRole("dialog", { name: "Welcome to Copenhagen" }),
    ).toBeVisible();
    await noHorizontalScroll(page);
    await page
      .getByRole("dialog", { name: "Welcome to Copenhagen" })
      .getByRole("button", { name: "Plan the day" })
      .click();
    await noHorizontalScroll(page);
    await page.getByRole("button", { name: "End the day — €90" }).click();
    await noHorizontalScroll(page);
    expect(await background()).toBe("rgb(15, 27, 38)");
  });
});
