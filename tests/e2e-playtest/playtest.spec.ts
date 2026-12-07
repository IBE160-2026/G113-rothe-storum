// Story 4.6 (AC 2–10): the playtest build on a phone-sized viewport, served
// by `preview:playtest` with the record endpoint (playwright.playtest.config).
// The journeys are the documented scripts (UJ-1 and the 30-day limit in
// tests/e2e/journeys.spec.ts), played through the real UI.
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { expect, test } from "@playwright/test";
import { passThrough, travel } from "../e2e/helpers";
import {
  DIR,
  handOver,
  layoutOk,
  players,
  playShort,
  playUJ1,
  storedRecord,
  toExport,
  TOKEN,
} from "./helpers";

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
  // Story 6.1: the playtest build never saves the journey (no autosave).
  expect(
    await page.evaluate(() =>
      window.localStorage.getItem("worldbound.journey"),
    ),
  ).toBeNull();
  await toExport(page);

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
  await toExport(page);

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
  await toExport(page);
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
  await toExport(page);
  await expect(page.getByText(/Saved on the laptop ✓/)).toBeVisible();
});
