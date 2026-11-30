// Story 4.3 (#97; epic-4-context: "the layout survives 200 % text"), at
// 320 px with 200 % text. Found in the 4.3 regression audit of 2026-11-29:
// - a sheet's title next to its × must wrap, not push the × off the screen or
//   make the sheet scroll sideways (the route sheet's × ended at 333 px);
// - a destination chip with its reason ("Not enough money") must stay within
//   the panel (it ended at 321 px);
// - the Can't-continue headline ("You're out of days in Copenhagen.") must
//   wrap inside the sheet (it ended at 326 px, Story 3.2).
import { expect, test, type Page } from "@playwright/test";

/** Text wider than its box, or a scroll container that scrolls sideways. */
async function sideways(page: Page) {
  return page.evaluate(() => {
    const out: string[] = [];
    const root = document.documentElement;
    if (root.scrollWidth > root.clientWidth) out.push("page");
    for (const el of document.querySelectorAll<HTMLElement>("body *")) {
      if (!(el instanceof HTMLElement) || el.clientWidth === 0) continue;
      const style = getComputedStyle(el);
      const scrolls =
        style.overflowX === "auto" || style.overflowX === "scroll";
      if (scrolls && el.scrollWidth > el.clientWidth + 1) {
        out.push(`${el.tagName} ${el.scrollWidth} > ${el.clientWidth}`);
      }
    }
    return out;
  });
}

async function startBig(page: Page) {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
  await page.getByRole("button", { name: "New journey" }).click();
}

test("320 px with 200 % text: the route sheet's × stays on screen", async ({
  page,
}) => {
  await startBig(page);
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  const sheet = page.getByRole("dialog", { name: "Bergen → Copenhagen" });
  await expect(sheet).toBeVisible();
  expect(await sideways(page)).toEqual([]);
  const close = sheet.getByRole("button", { name: "Close" });
  const box = await close.boundingBox();
  expect(box && box.x + box.width).toBeLessThanOrEqual(320);
  await close.click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
});

test("320 px with 200 % text: the arrival card and the menu fit", async ({
  page,
}) => {
  await startBig(page);
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page
    .locator("label")
    .filter({ has: page.getByRole("radio", { name: /^Bus/ }) })
    .click();
  await page.getByRole("button", { name: "Take the bus · €70" }).click();
  await expect(
    page.getByRole("dialog", { name: "Welcome to Copenhagen" }),
  ).toBeVisible();
  expect(await sideways(page)).toEqual([]);
  await page.getByRole("button", { name: "Just passing through" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await page.getByRole("button", { name: "Menu" }).click();
  await expect(page.getByRole("dialog")).toBeVisible();
  expect(await sideways(page)).toEqual([]);
});

test("320 px with 200 % text: the destination chips stay within the screen", async ({
  page,
}) => {
  // Bergen → Istanbul → Sydney → Istanbul by plane leaves €50: every chip
  // from Istanbul carries "Not enough money".
  await startBig(page);
  for (const [to, price] of [
    ["Istanbul", 250],
    ["Sydney", 600],
    ["Istanbul", 600],
  ] as const) {
    await page.getByRole("button", { name: new RegExp(`^${to}`) }).click();
    await page
      .locator("label")
      .filter({ has: page.getByRole("radio", { name: /^Plane/ }) })
      .click();
    await page
      .getByRole("button", { name: `Take the plane · €${price}` })
      .click();
    await page.getByRole("button", { name: "Just passing through" }).click();
    await expect(
      page.getByRole("dialog", { name: new RegExp(`${to}$`) }),
    ).toHaveCount(0);
  }
  // Story 3.2: call home is offered here, and its sheet opens by itself once
  // for this stay. Wait for it explicitly (Christian's note on #127: a
  // count() was a snapshot), then "Not now".
  await page
    .getByRole("dialog", { name: "Call home" })
    .getByRole("button", { name: "Not now" })
    .click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  const chip = page.getByRole("button", { name: /^Copenhagen/ });
  await expect(chip).toContainText("Not enough money");
  expect(await sideways(page)).toEqual([]);
  const box = await chip.boundingBox();
  expect(box && box.x + box.width).toBeLessThanOrEqual(320);
});

test("320 px with 200 % text: the Can't-continue headline wraps inside the sheet", async ({
  page,
}) => {
  // Out of days in Copenhagen, as in journeys.spec.ts: a bus to Copenhagen,
  // 13 buses Paris ↔ Copenhagen, then the last bus uses Days 29–30.
  await startBig(page);
  const bus = async (to: string) => {
    await page.getByRole("button", { name: new RegExp(`^${to}`) }).click();
    await page
      .locator("label")
      .filter({ has: page.getByRole("radio", { name: /^Bus/ }) })
      .click();
    await page.getByRole("button", { name: "Take the bus · €70" }).click();
  };
  await bus("Copenhagen");
  for (let i = 0; i <= 13; i++) {
    await page.getByRole("button", { name: "Just passing through" }).click();
    await expect(page.getByRole("dialog")).toHaveCount(0);
    await bus(i === 13 ? "Copenhagen" : i % 2 === 0 ? "Paris" : "Copenhagen");
  }
  await expect(
    page.getByRole("dialog", { name: "You're out of days in Copenhagen." }),
  ).toBeVisible();
  expect(await sideways(page)).toEqual([]);
});
