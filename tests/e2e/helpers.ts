// Shared steps for the Story 4.2 and 4.4 e2e specs (#95 review, Christian:
// one copy instead of three slightly different ones). Every step clicks what
// a player clicks and reads what the screens show; none computes a rule.
import { expect, type Page } from "@playwright/test";

export type Mode = "Plane" | "Train" | "Bus";

const verb: Record<Mode, string> = {
  Plane: "Take the plane",
  Train: "Take the train",
  Bus: "Take the bus",
};

/** Escapes a city or mode name for use inside a RegExp. */
export function escapeRegExp(text: string): string {
  return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

/** A name at the start of an accessible name, followed by a non-letter. */
export const startsWith = (name: string) =>
  new RegExp(`^${escapeRegExp(name)}(?![A-Za-z])`);

/**
 * No horizontal scroll: neither the page nor any scroll container (a sheet's
 * body has `overflow-y: auto`, so it scrolls sideways too when a row is too
 * wide), and no text wider than its box (#95 review, finding 4).
 */
export async function noHorizontalScroll(page: Page) {
  const problems = await page.evaluate(() => {
    const out: string[] = [];
    const root = document.documentElement;
    if (root.scrollWidth > root.clientWidth) {
      out.push(`page ${root.scrollWidth} > ${root.clientWidth}`);
    }
    for (const el of document.querySelectorAll<HTMLElement>("body *")) {
      // SVG text (stamp codes, map labels) does not flow; skip it.
      if (!(el instanceof HTMLElement) || el.clientWidth === 0) continue;
      const style = getComputedStyle(el);
      const scrolls =
        style.overflowX === "auto" || style.overflowX === "scroll";
      const text = [...el.childNodes].some(
        (n) => n.nodeType === Node.TEXT_NODE && n.textContent?.trim(),
      );
      if (
        el.scrollWidth > el.clientWidth + 1 &&
        (scrolls || (style.overflowX === "visible" && text))
      ) {
        out.push(
          `${el.tagName.toLowerCase()} "${(el.textContent ?? "").trim().slice(0, 30)}" ${el.scrollWidth} > ${el.clientWidth}`,
        );
      }
    }
    return out;
  });
  expect(problems, "no horizontal scroll").toEqual([]);
}

/** Start with the intro marked as seen; with `name`, New journey too. */
export async function start(page: Page, name?: string) {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  if (name === undefined) return;
  await page.getByLabel(/Your name/).fill(name);
  await page.getByRole("button", { name: "New journey" }).click();
  await expectStatus(page, 1, "€1,500");
}

/** The status bar's day and money, as exact texts. */
export async function expectStatus(page: Page, day: number, money: string) {
  await expect(
    page.getByText(`Day ${day} of 30`, { exact: true }),
  ).toBeVisible();
  await expect(page.getByText(money, { exact: true })).toBeVisible();
}

/**
 * Picks a mode in the route sheet the way a player does: by tapping the row
 * (its label). The radio itself is visually hidden, so it is not clicked
 * with `force` (#95 review, finding 5).
 */
export async function pickMode(page: Page, mode: Mode) {
  const radio = page.getByRole("radio", { name: startsWith(mode) });
  await page.locator("label").filter({ has: radio }).click();
  await expect(radio).toBeChecked();
}

/** Picks a destination chip and a mode, and confirms the trip. */
export async function travel(
  page: Page,
  city: string,
  mode: Mode,
  price: number,
) {
  await page.getByRole("button", { name: startsWith(city) }).click();
  await pickMode(page, mode);
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: `${verb[mode]} · €${price}` }).click();
}

/** After a trip: the arrival card for `city`; returns it. */
export async function arrived(page: Page, city: string, eyebrow?: string) {
  const card = page.getByRole("dialog", {
    name: new RegExp(`^(Welcome to|Back in) ${escapeRegExp(city)}$`),
  });
  await expect(card).toBeVisible();
  if (eyebrow) await expect(card.getByText(eyebrow)).toBeVisible();
  return card;
}

/** "Just passing through" on the arrival card. */
export async function passThrough(page: Page, city: string) {
  const card = await arrived(page, city);
  await card.getByRole("button", { name: "Just passing through" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
}

/** "Plan the day" on the arrival card, the sights, then "End the day". */
export async function cityDay(
  page: Page,
  city: string,
  total: number,
  sights: string[] = [],
) {
  const card = await arrived(page, city);
  await card.getByRole("button", { name: "Plan the day" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: `A day in ${city}` }),
  ).toBeFocused();
  for (const sight of sights) {
    await page.getByRole("button", { name: startsWith(sight) }).click();
  }
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: `End the day — €${total}` }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText(
    `${city}, stamped.`,
  );
  await noHorizontalScroll(page);
  await page.getByRole("button", { name: "Back to the map" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Map" }),
  ).toBeFocused();
}

/**
 * The passport strip by its accessible name and role: an image on City day
 * and Day complete, a button that opens the Passport on the Map (Story 2.5).
 */
export const passport = (page: Page, n: number, cities: string[]) => {
  const name =
    `Explorer passport, ${n} of 5 stamps` +
    (cities.length ? `: ${cities.join(", ")}` : "");
  return page
    .getByRole("img", { name, exact: true })
    .or(page.getByRole("button", { name, exact: true }));
};
