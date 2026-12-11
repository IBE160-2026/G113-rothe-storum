// Story 4.2 (UX-DR8) and groundwork for Story 4.3 (NFR-4, NFR-5): the core
// loop with the keyboard only, dark mode, reduced motion, Back and Esc from
// Day complete, and the running total's live region, in Chrome at 375 × 812.
// Values come from the screens; the journey is the start of UJ-1.
import { expect, test, type Page } from "@playwright/test";
import { noHorizontalScroll, pickMode, start, travel } from "./helpers";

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
  await pickMode(page, "Bus");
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
    // The work card, since Copenhagen has real work (Story 5.2, 5.3).
    .getByRole("region", { name: "Work a shift" })
    .getByRole("button", { name: "Plan another day · €90" })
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
    await pickMode(page, "Bus");
    await page.getByRole("button", { name: "Take the bus · €70" }).click();
    await page
      .getByRole("dialog", { name: "Welcome to Copenhagen" })
      .getByRole("button", { name: "Plan the day" })
      .click();
    await page.getByRole("button", { name: "End the day — €90" }).click();
    // The 96 px landing stamp (the strip's stamps are small).
    const stamp = page.locator("svg[viewBox='0 0 50 50'][width='96']");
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
    await pickMode(page, "Bus");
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

// #95 review, finding 7: the popstate fix in #91 is about the history, so
// the browser's Back is the main way to close a Polaroid on Day complete; ×
// and the scrim are checked too. Each must close only the sheet.
for (const how of ["browser Back", "×", "scrim"] as const) {
  test(`a Polaroid on Day complete closed with ${how} stays on Day complete`, async ({
    page,
  }) => {
    await start(page);
    await page.getByRole("button", { name: "New journey" }).click();
    await travel(page, "Copenhagen", "Bus", 70);
    await page
      .getByRole("dialog", { name: "Welcome to Copenhagen" })
      .getByRole("button", { name: "Plan the day" })
      .click();
    await page.getByRole("button", { name: /^Nyhavn/ }).click();
    await page.getByRole("button", { name: "End the day — €102" }).click();
    const done = page.getByRole("heading", { level: 1 });
    await expect(done).toContainText("Copenhagen, stamped.");

    const print = page.getByRole("button", {
      name: /^Nyhavn canal tour, Copenhagen/,
    });
    await print.click();
    const sheet = page.getByRole("dialog");
    await expect(sheet).toBeVisible();
    await noHorizontalScroll(page);
    if (how === "browser Back") await page.goBack();
    else if (how === "×") {
      await sheet.getByRole("button", { name: "Close" }).click();
    } else {
      // The scrim is the dimmed area above the sheet.
      await page.mouse.click(187, 20);
    }
    await expect(page.getByRole("dialog")).toHaveCount(0);
    await expect(done).toContainText("Copenhagen, stamped.");
    await expect(print).toBeFocused();

    // Day complete's own entry is still there: Back now leaves for the Map.
    await page.goBack();
    await expect(
      page.getByRole("heading", { level: 1, name: "Map" }),
    ).toBeFocused();
  });
}
