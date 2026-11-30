// Story 3.2 in the browser at 375 × 812 (FR-13, UX-DR7, NFR-4): stranded on
// the real content by travel alone. Bergen → Rome by plane, seven buses
// between Rome and Istanbul, then Istanbul → Sydney by plane: Day 25, €140,
// 6 days left, and every route from Sydney costs more. The Can't-continue
// sheet shows the stranded headline and the day bar, the page does not
// scroll sideways, Esc does nothing, and "See your journey" opens the summary.
import { expect, test, type Page } from "@playwright/test";

async function trip(
  page: Page,
  to: string,
  mode: "Plane" | "Bus",
  price: number,
) {
  await page.getByRole("button", { name: new RegExp(`^${to}`) }).click();
  await page
    .getByRole("radio", { name: new RegExp(`^${mode}`) })
    .check({ force: true });
  const verb = mode === "Plane" ? "Take the plane" : "Take the bus";
  await page.getByRole("button", { name: `${verb} · €${price}` }).click();
}

async function arriveAndPass(
  page: Page,
  to: string,
  mode: "Plane" | "Bus",
  price: number,
) {
  await trip(page, to, mode, price);
  await expect(
    page.getByRole("dialog", { name: `Welcome to ${to}` }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Just passing through" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
}

test("stranded: the Can't-continue sheet at 375 px", async ({ page }) => {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();

  await arriveAndPass(page, "Rome", "Plane", 200);
  for (let i = 0; i < 7; i++) {
    await arriveAndPass(page, i % 2 === 0 ? "Istanbul" : "Rome", "Bus", 80);
  }
  await trip(page, "Sydney", "Plane", 600);

  const headline = "Calling home takes 7 days — you only have 6 days left.";
  const sheet = page.getByRole("dialog", { name: headline });
  await expect(sheet).toBeVisible();
  await expect(sheet.getByRole("heading", { name: headline })).toBeFocused();
  await expect(page.getByRole("dialog")).toHaveCount(1);
  await expect(
    sheet.getByRole("img", {
      name: "Days 25 to 30 are left. Calling home needs 7 days, 1 day too many.",
    }),
  ).toBeVisible();
  await expect(sheet.getByText("1 day too many")).toBeVisible();
  await expectNoHorizontalScroll(page);

  await page.keyboard.press("Escape");
  await page.waitForTimeout(200);
  await expect(sheet).toBeVisible();

  await sheet.getByRole("button", { name: "See your journey" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "The adventure ends here." }),
  ).toBeVisible();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expectNoHorizontalScroll(page);
});

async function expectNoHorizontalScroll(page: Page) {
  const { scrollWidth, clientWidth } = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
  expect(scrollWidth).toBeLessThanOrEqual(clientWidth);
}
