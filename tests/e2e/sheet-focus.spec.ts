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
