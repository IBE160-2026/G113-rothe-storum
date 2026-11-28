// Story 3.2 in the browser at 375 × 812 (FR-12, UX-DR3, NFR-4): the
// travel-only path on the real content makes call home offered (Bergen →
// Istanbul → Sydney → Istanbul by plane: €50, 5 days used, 0 stamps). The
// Call home sheet opens by itself once the arrival card closes; "Not now"
// closes it for good; it reopens from the city-day card and, as swapped
// content, from the route sheet; confirming ends on the Journey summary with
// "Called home". No screen scrolls horizontally.
import { expect, test, type Page } from "@playwright/test";

async function expectNoHorizontalScroll(page: Page) {
  const { scrollWidth, clientWidth } = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
  expect(scrollWidth).toBeLessThanOrEqual(clientWidth);
}

async function fly(page: Page, to: string, price: number) {
  await page.getByRole("button", { name: new RegExp(`^${to}`) }).click();
  await page.getByRole("radio", { name: /^Plane/ }).check({ force: true });
  await page
    .getByRole("button", { name: `Take the plane · €${price}` })
    .click();
  await expect(
    page.getByRole("dialog", { name: `Welcome to ${to}` }),
  ).toBeVisible();
}

async function passThrough(page: Page) {
  await page.getByRole("button", { name: "Just passing through" }).click();
}

test("call home: auto-open, Not now, reopen from card and route sheet, confirm", async ({
  page,
}) => {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();

  await fly(page, "Istanbul", 250);
  await passThrough(page);
  await fly(page, "Sydney", 600);
  await passThrough(page);
  await fly(page, "Istanbul", 600);
  // The arrival card comes first; Call home waits until it closes.
  await expect(page.getByRole("dialog")).toHaveCount(1);
  await passThrough(page);

  const sheet = page.getByRole("dialog", { name: "Call home" });
  await expect(sheet).toBeVisible();
  await expect(sheet.getByRole("heading", { name: "Call home" })).toBeFocused();
  await expect(
    sheet.getByText(
      "This costs 7 days. You have no stamp to lose, and no money is needed.",
    ),
  ).toBeVisible();
  await expect(
    sheet.getByText("Calling home ends your journey without the goal."),
  ).toBeVisible();
  await expect(sheet.getByText("Stamps 0 — nothing to remove")).toBeVisible();
  await expectNoHorizontalScroll(page);

  // Not now: closed, and it does not come back by itself.
  await sheet.getByRole("button", { name: "Not now" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await page.waitForTimeout(200);
  await expect(page.getByRole("dialog")).toHaveCount(0);

  // Reopen from the city-day card; Back closes it, focus returns.
  const cardButton = page.getByRole("button", { name: "Call home" });
  await cardButton.click();
  await expect(page.getByRole("dialog", { name: "Call home" })).toBeVisible();
  await page.goBack();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expect(cardButton).toBeFocused();

  // Reopen from the route sheet: the content swaps, Not now swaps back.
  await page.getByRole("button", { name: /^Rome/ }).click();
  const route = page.getByRole("dialog", { name: "Istanbul → Rome" });
  await expect(route).toBeVisible();
  await expect(
    route.getByRole("button", { name: "Choose how to travel" }),
  ).toHaveCount(0);
  await route.getByRole("button", { name: "Call home" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(1);
  const swapped = page.getByRole("dialog", { name: "Call home" });
  await expect(swapped).toBeVisible();
  await expectNoHorizontalScroll(page);
  await swapped.getByRole("button", { name: "Not now" }).click();
  await expect(
    page.getByRole("dialog", { name: "Istanbul → Rome" }),
  ).toBeVisible();

  // Confirm from the route sheet's Call home content.
  await page
    .getByRole("dialog", { name: "Istanbul → Rome" })
    .getByRole("button", { name: "Call home" })
    .click();
  await page
    .getByRole("dialog", { name: "Call home" })
    .getByRole("button", { name: "Call home" })
    .click();

  await expect(
    page.getByRole("heading", { level: 1, name: "Almost there." }),
  ).toBeVisible();
  await expect(page.getByText("Called home", { exact: true })).toBeVisible();
  await expect(page.getByText("Goal not reached")).toBeVisible();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expectNoHorizontalScroll(page);
});
