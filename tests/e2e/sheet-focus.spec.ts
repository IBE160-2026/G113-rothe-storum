// deferred-work.md (Polaroid sheet review, EC5): a click on plain text in a
// sheet moved focus out of the dialog to the page, and Esc no longer closed
// the sheet. The Polaroid sheet has tabIndex={-1} on its dialog for that;
// the menu and the route sheet now have it too. Story 4.3 (keyboard, UX-DR2).
import { expect, test, type Page } from "@playwright/test";
import { passThrough, pickMode, start, travel } from "./helpers";

test("route sheet: after a click on its text, Esc still closes it", async ({
  page,
}) => {
  await start(page, "Ada");
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  const sheet = page.getByRole("dialog", { name: "Bergen → Copenhagen" });
  await expect(sheet).toBeVisible();
  await sheet.getByText("Copenhagen isn't stamped yet.").click();
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

/** Clicks plain text inside the dialog, near its bottom right padding. */
async function clickInside(page: Page) {
  const box = await page.getByRole("dialog").boundingBox();
  if (box === null) throw new Error("no dialog");
  await page.mouse.click(box.x + box.width - 10, box.y + box.height - 6);
}

test("route sheet, Travel home view: after a click inside, Esc still closes it", async ({
  page,
}) => {
  await start(page, "Ada");
  await travel(page, "Copenhagen", "Bus", 70);
  await passThrough(page, "Copenhagen");
  await page.getByRole("button", { name: /^Bergen/ }).click();
  await pickMode(page, "Bus");
  await page.getByRole("button", { name: /^Continue/ }).click();
  await expect(
    page.getByRole("dialog", { name: /home to Bergen\?$/ }),
  ).toBeVisible();
  await clickInside(page);
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

test("menu: after a click inside, Esc still closes it", async ({ page }) => {
  await start(page, "Ada");
  await page.getByRole("button", { name: "Menu" }).click();
  await expect(page.getByRole("dialog")).toBeVisible();
  await clickInside(page);
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

/** Bergen → Istanbul → Sydney → Istanbul by plane: call home is offered. */
async function toCallHomeOffer(page: Page) {
  await start(page, "Ada");
  await travel(page, "Istanbul", "Plane", 250);
  await passThrough(page, "Istanbul");
  await travel(page, "Sydney", "Plane", 600);
  await passThrough(page, "Sydney");
  await travel(page, "Istanbul", "Plane", 600);
  await page.getByRole("button", { name: "Just passing through" }).click();
  return page.getByRole("dialog", { name: "Call home" });
}

test("arrival card: after a click on its text, Esc still closes it", async ({
  page,
}) => {
  await start(page, "Ada");
  await travel(page, "Copenhagen", "Bus", 70);
  const card = page.getByRole("dialog", { name: "Welcome to Copenhagen" });
  await expect(card).toBeVisible();
  await card.getByText(/capital of Denmark/).click();
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

test("Call home sheet that opens by itself: after a click on its text, Esc still closes it", async ({
  page,
}) => {
  const sheet = await toCallHomeOffer(page);
  await expect(sheet).toBeVisible();
  await sheet
    .getByText("Calling home ends your journey without the goal.")
    .click();
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

test("route sheet, Call home view (D1): after a click on its text, Esc still closes it", async ({
  page,
}) => {
  const auto = await toCallHomeOffer(page);
  await auto.getByRole("button", { name: "Not now" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await page.getByRole("button", { name: /^Rome/ }).click();
  await page
    .getByRole("dialog")
    .getByRole("button", { name: "Call home" })
    .click();
  const view = page.getByRole("dialog", { name: "Call home" });
  await expect(view).toBeVisible();
  await view
    .getByText("Calling home ends your journey without the goal.")
    .click();
  await page.keyboard.press("Escape");
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

test("Can't-continue: after a click on its text, focus stays in the sheet", async ({
  page,
}) => {
  // Out of days in Copenhagen (journeys.spec.ts). Esc does nothing here on
  // purpose and the page behind is inert, so the check is the focus itself:
  // without tabIndex a click moves it to <body>.
  await start(page, "Ada");
  await travel(page, "Copenhagen", "Bus", 70);
  await passThrough(page, "Copenhagen");
  for (let i = 0; i < 13; i++) {
    const to = i % 2 === 0 ? "Paris" : "Copenhagen";
    await travel(page, to, "Bus", 70);
    await passThrough(page, to);
  }
  await travel(page, "Copenhagen", "Bus", 70);
  const sheet = page.getByRole("dialog", {
    name: "You're out of days in Copenhagen.",
  });
  await expect(sheet).toBeVisible();
  await sheet.getByText("This journey can't be completed.").click();
  expect(
    await sheet.evaluate((el) => el.contains(document.activeElement)),
  ).toBe(true);
});

test.describe("dark mode", () => {
  test.use({ colorScheme: "dark" });

  test("the menu and the route sheet get the 1 px rule top edge (DESIGN → Elevation)", async ({
    page,
  }) => {
    await start(page, "Ada");
    const topEdge = () =>
      page
        .getByRole("dialog")
        .evaluate((el) => getComputedStyle(el).borderTopWidth);
    await page.getByRole("button", { name: /^Copenhagen/ }).click();
    expect(await topEdge()).toBe("1px");
    await page.keyboard.press("Escape");
    await expect(page.getByRole("dialog")).toHaveCount(0);
    await page.getByRole("button", { name: "Menu" }).click();
    expect(await topEdge()).toBe("1px");
  });
});
