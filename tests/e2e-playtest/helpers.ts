// Story 4.6: shared steps for the playtest e2e specs (playtest.spec.ts for
// part 1, digital.spec.ts for part 2). Every step clicks what a facilitator
// or a player clicks and reads what the screens show.
import { expect, type Page } from "@playwright/test";
import {
  cityDay,
  expectStatus,
  noHorizontalScroll,
  passThrough,
  pickMode,
  startsWith,
  travel,
} from "../e2e/helpers";

export const TOKEN = process.env.PLAYTEST_TOKEN!;
export const DIR = process.env.PLAYTEST_DIR!;
export const KEY = "worldbound.playtest.record";

/** Buttons, links and radio labels under 44 × 44 px (NFR-4, as touch-targets.spec). */
export async function smallTargets(page: Page) {
  return page.evaluate(() =>
    [...document.querySelectorAll("button, a, input[type=radio]")]
      .filter((e) => (e as HTMLElement).offsetParent !== null)
      .map((e) => {
        const target = (
          e.tagName === "INPUT" ? e.closest("label") : e
        ) as HTMLElement;
        const box = target.getBoundingClientRect();
        return {
          name: (e.textContent ?? "").trim().slice(0, 30),
          w: Math.round(box.width),
          h: Math.round(box.height),
        };
      })
      .filter((t) => t.w > 0 && (t.w < 44 || t.h < 44))
      .map((t) => `${t.name} ${t.w}×${t.h}`),
  );
}

export async function layoutOk(page: Page) {
  await noHorizontalScroll(page);
  expect(await smallTargets(page), "targets ≥ 44 px").toEqual([]);
}

export async function storedRecord(page: Page) {
  return page.evaluate(
    (key) => JSON.parse(window.localStorage.getItem(key) ?? "null"),
    KEY,
  );
}

/** Setup: chooses everything and taps Hand over (the consent opens). */
export async function setup(
  page: Page,
  { player = "P1", laptop = "Laptop connected" } = {},
) {
  await expect(
    page.getByRole("heading", { level: 1, name: "Playtest setup" }),
  ).toBeVisible();
  await expect(page.getByText(laptop)).toBeVisible();
  await layoutOk(page);
  await page.getByText(player, { exact: true }).click();
  await page.getByText("Facilitator's", { exact: true }).click();
  await page.getByText("iPhone", { exact: true }).click();
  await page.getByText("Safari", { exact: true }).click();
  await page.getByRole("button", { name: "Hand over" }).click();
}

/** After the consent and seen-before: New journey and the intro. */
export async function startGame(page: Page) {
  await page.getByLabel(/Your name/).fill("Testname");
  await page.getByRole("button", { name: "New journey" }).click();
  // A fresh session is a first visit: the intro shows (AC 7).
  await expect(
    page.getByRole("heading", { level: 1, name: "How to play" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Let's go" }).click();
  await expectStatus(page, 1, "€1,500");
}

/** Setup, consent «Ja», seen before «Nei», then the game's Start and intro. */
export async function handOver(
  page: Page,
  options: { player?: string; laptop?: string } = {},
) {
  await setup(page, options);
  // Part 2: the consent and the seen-before question on the phone.
  await page.getByRole("button", { name: "Ja", exact: true }).click();
  await page.getByRole("button", { name: "Nei", exact: true }).click();
  await startGame(page);
}

/** UJ-1 as in journeys.spec.ts: 16 days, 5 stamps, €423. */
export async function playUJ1(page: Page) {
  await travel(page, "Copenhagen", "Bus", 70);
  await cityDay(page, "Copenhagen", 90);
  await travel(page, "Paris", "Bus", 70);
  await cityDay(page, "Paris", 117, ["Eiffel Tower", "Louvre"]);
  await travel(page, "London", "Bus", 50);
  await cityDay(page, "London", 100);
  await travel(page, "Rome", "Plane", 140);
  await cityDay(page, "Rome", 70);
  await travel(page, "Istanbul", "Bus", 80);
  await cityDay(page, "Istanbul", 40);
  await page.getByRole("button", { name: startsWith("Bergen") }).click();
  await pickMode(page, "Plane");
  await page.getByRole("button", { name: "Continue · €250" }).click();
  await page
    .getByRole("dialog", { name: "Fly home to Bergen?" })
    .getByRole("button", { name: "Fly home · €250" })
    .click();
  await expect(
    page.getByRole("heading", { level: 1, name: /What an adventure/ }),
  ).toBeVisible();
}

/** London and straight home: a short journey, goal not reached. */
export async function playShort(page: Page) {
  await travel(page, "London", "Plane", 150);
  await passThrough(page, "London");
  await page.getByRole("button", { name: startsWith("Bergen") }).click();
  await pickMode(page, "Plane");
  await page.getByRole("button", { name: "Continue · €150" }).click();
  await page
    .getByRole("dialog", { name: "Fly home to Bergen?" })
    .getByRole("button", { name: "Fly home · €150" })
    .click();
}

/**
 * Part 2: "New journey" on the summary leads to the questions on the phone.
 * Answers Q1–Q4 quickly and opens Export.
 */
export async function toExport(page: Page) {
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: "Vet ikke", exact: true }).click();
  await page.getByText("Nei", { exact: true }).click();
  await page.getByRole("button", { name: "Neste" }).click();
  // Q3a open, then the Q3b ticks.
  await page.getByRole("textbox").fill("nei");
  await page.getByRole("button", { name: "Neste" }).click();
  await page.getByText("Nei, ingenting", { exact: true }).click();
  await page.getByRole("button", { name: "Neste" }).click();
  await page.getByRole("button", { name: "3", exact: true }).click();
  await page.getByRole("button", { name: "Neste" }).click();
  await page.getByRole("button", { name: "Facilitator: open Export" }).click();
}

export const players = (page: Page) =>
  page.getByRole("textbox", { name: "Players row" });
