// Story 4.6 (AC 2–10): the playtest build on a phone-sized viewport, served
// by `preview:playtest` with the record endpoint (playwright.playtest.config).
// The journeys are the documented scripts (UJ-1 and the 30-day limit in
// tests/e2e/journeys.spec.ts), played through the real UI.
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { expect, test, type Page } from "@playwright/test";
import {
  cityDay,
  expectStatus,
  noHorizontalScroll,
  passThrough,
  pickMode,
  startsWith,
  travel,
} from "../e2e/helpers";

const TOKEN = process.env.PLAYTEST_TOKEN!;
const DIR = process.env.PLAYTEST_DIR!;
const KEY = "worldbound.playtest.record";

/** Buttons, links and radio labels under 44 × 44 px (NFR-4, as touch-targets.spec). */
async function smallTargets(page: Page) {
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

async function layoutOk(page: Page) {
  await noHorizontalScroll(page);
  expect(await smallTargets(page), "targets ≥ 44 px").toEqual([]);
}

async function storedRecord(page: Page) {
  return page.evaluate(
    (key) => JSON.parse(window.localStorage.getItem(key) ?? "null"),
    KEY,
  );
}

/** Setup: chooses everything and hands over; then New journey and the intro. */
async function handOver(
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
  await page.getByLabel(/Your name/).fill("Testname");
  await page.getByRole("button", { name: "New journey" }).click();
  // A fresh session is a first visit: the intro shows (AC 7).
  await expect(
    page.getByRole("heading", { level: 1, name: "How to play" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Let's go" }).click();
  await expectStatus(page, 1, "€1,500");
}

/** UJ-1 as in journeys.spec.ts: 16 days, 5 stamps, €423. */
async function playUJ1(page: Page) {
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
async function playShort(page: Page) {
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

const players = (page: Page) =>
  page.getByRole("textbox", { name: "Players row" });

test.beforeEach(async ({ page }) => {
  await page.goto(`/?k=${TOKEN}`);
  await page.evaluate(() => window.localStorage.clear());
  await page.reload();
});

test("AC 2, 3, 4, 7, 8, 10: UJ-1 is recorded, sent to the laptop, exported and deleted", async ({
  page,
}) => {
  // AC 2: Hand over is unavailable, and a tap does nothing, until everything
  // is chosen. (Playwright waits on aria-disabled, so the tap is forced.)
  const button = page.getByRole("button", { name: "Hand over" });
  await expect(button).toHaveAttribute("aria-disabled", "true");
  await button.click({ force: true });
  await expect(
    page.getByRole("heading", { level: 1, name: "Playtest setup" }),
  ).toBeVisible();

  await handOver(page);
  await playUJ1(page);
  await page.getByRole("button", { name: "New journey" }).click();

  // Export (AC 3, AC 7, AC 8).
  await expect(
    page.getByRole("heading", { level: 1, name: "Session P1: export" }),
  ).toBeVisible();
  await expect(page.getByText(/Saved on the laptop ✓/)).toBeVisible();
  const row = await players(page).inputValue();
  expect(row).toContain("| P1 | iPhone / Safari (facilitator's phone) |");
  expect(row).toContain("| goal reached | 5 · 16 · €423 |");
  expect(row).toContain(
    "Bergen → Copenhagen bus; Copenhagen → Paris bus; Paris → London bus; London → Rome plane; Rome → Istanbul bus; Istanbul → Bergen plane",
  );
  await layoutOk(page);
  // The phone check (2026-12-01): the whole Players row shows without
  // scrolling the box, and the record box is more than a few lines tall.
  const box = (name: string) =>
    page.getByRole("textbox", { name }).evaluate((e) => ({
      scroll: e.scrollHeight,
      client: e.clientHeight,
    }));
  const rowBox = await box("Players row");
  expect(rowBox.scroll).toBeLessThanOrEqual(rowBox.client + 1);
  expect((await box("Record")).client).toBeGreaterThan(200);

  // AC 4: no traveller name in the record.
  const record = await storedRecord(page);
  expect(JSON.stringify(record)).not.toContain("Testname");
  expect(record.result).toEqual({
    outcome: "goalReached",
    stamps: 5,
    daysUsed: 16,
    moneyLeft: 423,
  });
  // P13: the journey's start is set and the event times grow from it.
  expect(Date.parse(record.journeyStartedAt)).toBeGreaterThanOrEqual(
    Date.parse(record.startedAt),
  );
  const times: number[] = record.events.map((e: { t: number }) => e.t);
  expect(times).toEqual([...times].sort((x, y) => x - y));
  expect(times.at(-1)).toBeGreaterThan(0);
  expect(
    record.events.filter((e: { type: string }) => e.type === "leg"),
  ).toHaveLength(6);

  // AC 10: the laptop's file equals the record on the phone.
  const onLaptop = JSON.parse(
    await readFile(join(DIR, `${record.sessionId}.json`), "utf8"),
  );
  expect(onLaptop).toEqual(record);

  // AC 7: Delete and finish leaves no worldbound.* key; the next player
  // gets the intro again (handOver checks it).
  await page.getByRole("button", { name: "Delete and finish" }).click();
  const keys = await page.evaluate(() => Object.keys(window.localStorage));
  expect(keys.filter((k) => k.startsWith("worldbound."))).toEqual([]);
  await handOver(page, { player: "P2" });
});

test("AC 5: a reload mid-journey shows Interrupted; Export shows the record so far", async ({
  page,
}) => {
  await handOver(page, { player: "P3" });
  await travel(page, "Copenhagen", "Bus", 70);
  await passThrough(page, "Copenhagen");
  await page.reload();

  await expect(
    page.getByRole("heading", {
      level: 1,
      name: "Session P3 was interrupted",
    }),
  ).toBeVisible();
  await expect(page.getByText(/Bergen → Copenhagen bus\)/)).toBeVisible();
  await expect(page.getByText(/Reloads: 1/)).toBeVisible();
  await layoutOk(page);
  expect((await storedRecord(page)).reloads).toBe(1);

  await page.getByRole("button", { name: "Export" }).click();
  const row = await players(page).inputValue();
  expect(row).toContain("| P3 |");
  expect(row).toContain("Bergen → Copenhagen bus");
  await page.getByRole("button", { name: "Delete and finish" }).click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Playtest setup" }),
  ).toBeVisible();
});

test("AC 6: a journey that ends through Can't continue is recorded with its reason", async ({
  page,
}) => {
  await handOver(page, { player: "P4" });
  // The 30-day script (journeys.spec.ts, Ada).
  await travel(page, "Copenhagen", "Bus", 70);
  await passThrough(page, "Copenhagen");
  for (let i = 0; i < 13; i++) {
    const to = i % 2 === 0 ? "Paris" : "Copenhagen";
    await travel(page, to, "Bus", 70);
    await passThrough(page, to);
  }
  await travel(page, "Copenhagen", "Bus", 70);
  await page
    .getByRole("dialog", { name: "You're out of days in Copenhagen." })
    .getByRole("button", { name: "See your journey" })
    .click();
  await page.getByRole("button", { name: "New journey" }).click();

  await expect(
    page.getByRole("heading", { level: 1, name: "Session P4: export" }),
  ).toBeVisible();
  expect(await players(page).inputValue()).toContain(
    "| failed (out of days) | 0 · 30 · €450 |",
  );
});

test("AC 10: the endpoint's guards, and the game without the laptop", async ({
  page,
  request,
}) => {
  const url = "/__playtest/record";
  expect((await request.put(url, { data: {} })).status()).toBe(403);
  expect(
    (
      await request.put(`${url}?k=${TOKEN}`, { data: "x".repeat(70_000) })
    ).status(),
  ).toBe(413);
  expect(
    (await request.put(`${url}?k=${TOKEN}`, { data: { version: 1 } })).status(),
  ).toBe(400);

  // The laptop is unreachable: the journey and the export still work.
  await page.route("**/__playtest/record**", (route) => route.abort());
  await page.reload();
  await handOver(page, {
    player: "P5",
    laptop: "Laptop not reachable: the record stays on this phone",
  });
  await playShort(page);
  await page.getByRole("button", { name: "New journey" }).click();
  await expect(page.getByText("Not sent: copy the row below")).toBeVisible();
  expect(await players(page).inputValue()).toContain(
    "| home, goal not reached | 0 · 2 · €1200 |",
  );
});

test("AC 9: with storage blocked the build still works and says so", async ({
  page,
}) => {
  await page.addInitScript(() => {
    const fail = () => {
      throw new DOMException("blocked", "SecurityError");
    };
    Object.defineProperty(window, "localStorage", { get: fail });
  });
  await page.reload();
  await expect(
    page.getByText("Storage is blocked: the record lasts only until a reload."),
  ).toBeVisible();
  await handOver(page, { player: "P2" });
  await playShort(page);
  await page.getByRole("button", { name: "New journey" }).click();
  await expect(page.getByText(/Saved on the laptop ✓/)).toBeVisible();
});
