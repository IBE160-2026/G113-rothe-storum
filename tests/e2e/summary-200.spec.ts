// Story 3.3 at 200 % text (NFR-4, NFR-5; epic-4-context: "the layout
// survives 200 % text without horizontal scroll"). A 200 % root font size
// stands in for a reader's larger text setting, as in text-200.spec.ts. At
// 320 px the two stat chips ("Day N of 30", "€… left over") wrap instead of
// pushing the money value past the screen edge.
// Not covered yet: the polaroids in the album strip, which need a city day
// (Story 2.4, #91). Their print width is in rem (Polaroid.module.css); add
// them here when #91 is on main.
import { expect, test } from "@playwright/test";

test("200 % text at 320 px: the Journey summary does not scroll sideways", async ({
  page,
}) => {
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
  // Story 2.3 (#83): the arrival card opens after the trip; close it.
  const arrival = page.getByRole("dialog", { name: "Welcome to Copenhagen" });
  await expect(arrival).toBeVisible();
  await arrival.getByRole("button", { name: "Just passing through" }).click();
  await expect(arrival).toHaveCount(0);
  await page.getByRole("button", { name: /^Bergen/ }).click();
  await page.getByRole("radio", { name: /^Train/ }).check({ force: true });
  await page.getByRole("button", { name: "Continue · €110" }).click();
  await page
    .getByRole("button", { name: "Take the train home · €110" })
    .click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Almost there." }),
  ).toBeVisible();

  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw, "no horizontal scroll on the Journey summary").toBeLessThanOrEqual(
    cw,
  );
});
