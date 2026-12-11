// Story 2.4 in the browser at 375 × 812 (FR-8, FR-10, FR-22, UX-DR2, UX-DR6,
// UX-DR7): arrival → "Plan the day" → City day stays open (the arrival card's
// late popstate must not send it back, whenSettled) → a sight → "End the
// day" → Day complete with the stamp, reduced motion → "Back to the map",
// where the passport shows the stamp. Browser Back on City day returns to
// the Map. No horizontal scroll.
import { expect, test, type Page } from "@playwright/test";

async function noHorizontalScroll(page: Page) {
  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw).toBeLessThanOrEqual(cw);
}

test("arrival, City day, Day complete and back to the Map at 375 px", async ({
  page,
}) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  // Counts popstate events, so the test can wait for the arrival card's late
  // one instead of a fixed time (#91 review, finding 6).
  await page.addInitScript(() => {
    const w = window as unknown as { pops: number };
    w.pops = 0;
    window.addEventListener("popstate", () => (w.pops += 1));
  });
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
  await page.evaluate(() => ((window as unknown as { pops: number }).pops = 0));
  await arrival.getByRole("button", { name: "Plan the day" }).click();

  const cityDay = page.getByRole("heading", {
    level: 1,
    name: "A day in Copenhagen",
  });
  await expect(cityDay).toBeFocused();
  // The arrival card's back() has popped (one popstate) and City day's own
  // entry is on top; that late popstate did not send City day back.
  await page.waitForFunction(
    () =>
      (window as unknown as { pops: number }).pops === 1 &&
      (window.history.state as { worldboundSheet?: boolean } | null)
        ?.worldboundSheet === true,
  );
  await expect(cityDay).toBeVisible();
  await noHorizontalScroll(page);

  await page.getByRole("button", { name: /^Nyhavn/ }).click();
  await expect(page.getByRole("button", { name: /^Nyhavn/ })).toHaveAttribute(
    "aria-pressed",
    "true",
  );
  await page.getByRole("button", { name: "End the day — €102" }).click();

  const done = page.getByRole("heading", { level: 1 });
  await expect(done).toContainText("Copenhagen, stamped.");
  await expect(done).toBeFocused();
  await expect(page).toHaveTitle("Day complete — Worldbound");
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: "Back to the map" }).click();

  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
  await expect(
    page.getByRole("button", {
      name: "Explorer passport, 1 of 5 stamps: Copenhagen",
    }),
  ).toBeVisible();
  await expect(page.getByText("€1,328")).toBeVisible();

  // A second city day: browser Back on City day returns to the Map. It is
  // planned from the work card, since Copenhagen has real work (Story 5.2).
  await page.getByRole("button", { name: "Plan another day · €90" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Back in Copenhagen" }),
  ).toBeVisible();
  await page.goBack();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
  await expect(page.getByText("€1,328")).toBeVisible();
});

test("City day and Day complete at 320 px with 200 % text: no sideways scroll, every Add reachable", async ({
  page,
}) => {
  // Story 4.3: the sight prices used to push past the screen edge here.
  await page.setViewportSize({ width: 320, height: 640 });
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await page.getByRole("button", { name: "Take the bus · €70" }).click();
  await page
    .getByRole("dialog", { name: "Welcome to Copenhagen" })
    .getByRole("button", { name: "Plan the day" })
    .click();
  await expect(
    page.getByRole("heading", { level: 1, name: "A day in Copenhagen" }),
  ).toBeVisible();
  await noHorizontalScroll(page);

  for (const sight of [/^Tivoli/, /^Nyhavn/]) {
    const add = page.getByRole("button", { name: sight });
    await add.click();
    await expect(add).toHaveAttribute("aria-pressed", "true");
  }
  await page.getByRole("button", { name: "End the day — €122" }).click();

  // Day complete: the centred headline ("Copenhagen, stamped.") used to run
  // past both edges here.
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    "Copenhagen, stamped.",
  );
  await noHorizontalScroll(page);
  await expect(
    page.getByRole("button", { name: "Back to the map" }),
  ).toBeVisible();
});
