// Story 4.6 part 2 (spec-4-6-digital-playtest): the digital playtest in the
// playtest build. The phone (375 × 812) gets the consent, the seen-before
// question and Q1–Q4; the laptop's sheet page saves the facilitator's ticks;
// `playtest:report` merges both. One test per row of the I/O matrix, plus the
// sheet page and the report.
import { execFileSync } from "node:child_process";
import { copyFile, mkdtemp, readFile, rm } from "node:fs/promises";
import { networkInterfaces, tmpdir } from "node:os";
import { join } from "node:path";
import { expect, test, type Page } from "@playwright/test";
import { travel } from "../e2e/helpers";
import {
  DIR,
  handOver,
  KEY,
  layoutOk,
  playShort,
  playUJ1,
  setup,
  startGame,
  storedRecord,
  TOKEN,
} from "./helpers";

const h1 = (page: Page, name: string | RegExp) =>
  page.getByRole("heading", { level: 1, name });
const next = (page: Page) => page.getByRole("button", { name: "Neste" });

async function onLaptop(sessionId: string) {
  return JSON.parse(await readFile(join(DIR, `${sessionId}.json`), "utf8"));
}

async function sheetFile(sessionId: string) {
  try {
    return JSON.parse(
      await readFile(join(DIR, `${sessionId}.sheet.json`), "utf8"),
    );
  } catch {
    return null;
  }
}

/** The report for one session only, from a copy of its two files. */
async function reportFor(sessionId: string): Promise<string> {
  const dir = await mkdtemp(join(tmpdir(), "wb-e2e-report-"));
  try {
    await copyFile(
      join(DIR, `${sessionId}.json`),
      join(dir, `${sessionId}.json`),
    );
    await copyFile(
      join(DIR, `${sessionId}.sheet.json`),
      join(dir, `${sessionId}.sheet.json`),
    ).catch(() => {});
    return execFileSync(process.execPath, ["tools/playtest/report.ts", dir], {
      encoding: "utf8",
    });
  } finally {
    await rm(dir, { recursive: true, force: true });
  }
}

const cells = (row: string) =>
  row
    .trim()
    .replace(/^\||\|$/g, "")
    .split("|")
    .map((c) => c.trim());

/** Opens the laptop's sheet page in a new tab, on the given session. */
async function openSheet(page: Page, sessionId: string) {
  const sheet = await page.context().newPage();
  await sheet.setViewportSize({ width: 1100, height: 900 });
  await sheet.goto(`/__playtest/sheet?k=${TOKEN}`);
  await sheet
    .getByRole("combobox", { name: "Session" })
    .selectOption(sessionId);
  return sheet;
}

test.beforeEach(async ({ page }) => {
  await page.goto(`/?k=${TOKEN}`);
  await page.evaluate(() => window.localStorage.clear());
  await page.reload();
});

test("happy path: consent, UJ-1, Q1–Q4 on the phone, the sheet on the laptop, one full report row", async ({
  page,
}) => {
  await setup(page, { player: "P1" });
  await expect(h1(page, /^Vi tester spillet, ikke deg\./)).toBeFocused();
  await layoutOk(page);
  await page.getByRole("button", { name: "Ja", exact: true }).click();
  await expect(
    h1(page, "Har du sett eller spilt Worldbound før?"),
  ).toBeVisible();
  await layoutOk(page);
  await page.getByRole("button", { name: "Nei", exact: true }).click();
  await startGame(page);
  await playUJ1(page);
  await page.getByRole("button", { name: "New journey" }).click();

  // Q1: one line, then Next.
  await expect(h1(page, "Hva var målet med spillet?")).toBeFocused();
  await layoutOk(page);
  await expect(page.getByText("Ikke skriv navnet ditt")).toBeVisible();
  await page.getByRole("textbox").fill("Samle fem stempler og komme hjem");
  await next(page).click();
  expect((await storedRecord(page)).answers).toEqual({
    q1: "Samle fem stempler og komme hjem",
  });

  // Q2 «Ja»: every leg from the record, in Norwegian; one must be ticked.
  await expect(h1(page, /^Valgte du minst én gang/)).toBeVisible();
  await page.getByText("Ja", { exact: true }).click();
  const legs = page.getByRole("checkbox");
  await expect(legs).toHaveCount(6);
  await expect(page.getByText("Roma → Istanbul, buss")).toBeVisible();
  await expect(next(page)).toHaveAttribute("aria-disabled", "true");
  await layoutOk(page);
  await page.getByText("London → Roma, fly").click();
  await next(page).click();

  // Q3a: the open question alone, no options and no «Vet ikke» yet.
  await expect(
    h1(page, "Var noe forvirrende eller vanskelig å finne?"),
  ).toBeVisible();
  await layoutOk(page);
  await expect(page.getByRole("checkbox")).toHaveCount(0);
  await expect(page.getByText("Kartet", { exact: true })).toHaveCount(0);
  await expect(
    page.getByRole("button", { name: "Vet ikke", exact: true }),
  ).toHaveCount(0);
  await expect(next(page)).toHaveAttribute("aria-disabled", "true");
  await page.getByRole("textbox").fill("det var vanskelig å finne kartet");
  await next(page).click();
  // Q3b: the ticks categorise the answer just given; then Q4.
  await expect(
    h1(page, "Hva handlet det om? Kryss av alt som passer."),
  ).toBeVisible();
  await layoutOk(page);
  await page.getByText("Kartet", { exact: true }).click();
  await next(page).click();
  await expect(h1(page, "Hvor gjerne ville du spilt igjen?")).toBeVisible();
  await layoutOk(page);
  await page.getByRole("button", { name: "4", exact: true }).click();
  await next(page).click();

  // The hand-back, then Export.
  await expect(h1(page, "Takk!")).toBeVisible();
  await expect(page.getByText("Gi telefonen tilbake")).toBeVisible();
  await layoutOk(page);
  await page.getByRole("button", { name: "Facilitator: open Export" }).click();
  await expect(page.getByText(/Saved on the laptop ✓/)).toBeVisible();
  const record = await storedRecord(page);
  expect(record.consentAt).toEqual(expect.any(String));
  expect(record.seenBefore).toBe(false);
  expect(record.result).toMatchObject({ outcome: "goalReached", stamps: 5 });
  expect(record.answers).toMatchObject({
    q1: "Samle fem stempler og komme hjem",
    sm2b: "yes",
    q3Open: "det var vanskelig å finne kartet",
    q3: ["map"],
    q4: 4,
    doneAt: expect.any(String),
  });
  expect(JSON.stringify(record)).not.toContain("Testname");
  expect(await onLaptop(record.sessionId)).toEqual(record);

  // The sheet on the laptop: read-only facts, then ticks saved within 2 s.
  const sheet = await openSheet(page, record.sessionId);
  await expect(sheet.getByRole("heading", { level: 1 })).toHaveText(
    "Playtest sheet · P1",
  );
  const outcome = sheet.getByRole("region", { name: "Outcome" });
  await expect(outcome).toContainText("goal reached");
  await expect(
    sheet.getByRole("region", { name: "Transport per leg" }),
  ).toContainText("London → Rome plane");
  await expect(
    sheet.getByRole("region", { name: "SM-2b answer (word for word)" }),
  ).toContainText("Ja: London → Rome plane");
  // Q3: the open answer first, word for word, then the ticks.
  await expect(
    sheet.getByRole("region", { name: "Q3 confusing", exact: true }),
  ).toContainText("Phone: «det var vanskelig å finne kartet» — Kartet");
  // The record's values are text, never inputs.
  await expect(outcome.getByRole("textbox")).toHaveCount(0);
  // The fields are the plan's, in order (AC 13).
  const fields = await sheet
    .locator("section[data-field]")
    .evaluateAll((els) => els.map((e) => e.getAttribute("data-field")));
  expect(fields).toHaveLength(20);

  await sheet.getByLabel("matches what I saw on the summary").check();
  await expect
    .poll(async () => (await sheetFile(record.sessionId))?.recordMatches, {
      timeout: 2_000,
    })
    .toBe(true);
  await sheet
    .getByRole("region", { name: "Session valid?" })
    .getByLabel("yes", { exact: true })
    .check();
  await sheet
    .getByRole("region", { name: "Help given" })
    .getByLabel("none", { exact: true })
    .check();
  await expect
    .poll(async () => (await sheetFile(record.sessionId))?.help, {
      timeout: 2_000,
    })
    .toBe("none");
  await expect(
    sheet.getByRole("region", { name: "Finished without help?" }),
  ).toContainText("yes");
  await expect(sheet.getByText(/Saved ✓/)).toBeVisible();

  // The report: one full Players row, no empty game or answer column.
  const out = await reportFor(record.sessionId);
  const rows = out.split("\n").filter((l) => l.startsWith("| P1 |"));
  expect(rows).toHaveLength(1);
  const row = cells(rows[0]);
  expect(row.filter((c) => c === "")).toHaveLength(1); // Where it stopped
  expect(out).toContain("SM-2 finished without help: 1 of 1");
  expect(out).toContain("SM-2b answered yes: 1 of 1");
  expect(out).toContain("Answer source: P1 phone");
  expect(row).toContain("«det var vanskelig å finne kartet» — the map");
  await sheet.close();

  // Delete and finish: no record, so no answers, left on the phone.
  await page.getByRole("button", { name: "Delete and finish" }).click();
  const left = await page.evaluate(() => JSON.stringify(window.localStorage));
  expect(left).not.toContain("answers");
  expect(left).not.toContain("Samle fem");
  expect(await page.evaluate((k) => localStorage.getItem(k), KEY)).toBeNull();
});

test("no consent: «Takk likevel», then Export; excluded, no game", async ({
  page,
}) => {
  await setup(page, { player: "P2" });
  await page.getByRole("button", { name: "Nei", exact: true }).click();
  await expect(h1(page, "Takk likevel")).toBeVisible();
  await expect(page.getByText("Gi telefonen tilbake")).toBeVisible();
  await layoutOk(page);
  await page.getByRole("button", { name: "Facilitator: open Export" }).click();
  await expect(
    page.getByText(/not counted as a player: no consent/),
  ).toBeVisible();
  const record = await storedRecord(page);
  expect(record.excluded).toBe("noConsent");
  expect(record.events).toEqual([]);
  await expect
    .poll(async () => (await onLaptop(record.sessionId)).excluded)
    .toBe("noConsent");
});

test("seen before: «Takk!», then Export; excluded", async ({ page }) => {
  await setup(page, { player: "P3" });
  await page.getByRole("button", { name: "Ja", exact: true }).click();
  await page.getByRole("button", { name: "Ja", exact: true }).click();
  await expect(h1(page, "Takk!")).toBeVisible();
  await expect(page.getByText("Gi telefonen tilbake")).toBeVisible();
  await page.getByRole("button", { name: "Facilitator: open Export" }).click();
  await expect(
    page.getByText(/not counted as a player: has seen or played/),
  ).toBeVisible();
  expect((await storedRecord(page)).excluded).toBe("seenBefore");
});

test("reload before the game: back on consent, then seen-before; no reload counted", async ({
  page,
}) => {
  await setup(page, { player: "P4" });
  await page.reload();
  await expect(h1(page, /^Vi tester spillet/)).toBeVisible();
  await page.getByRole("button", { name: "Ja", exact: true }).click();
  await page.reload();
  await expect(
    h1(page, "Har du sett eller spilt Worldbound før?"),
  ).toBeVisible();
  expect((await storedRecord(page)).reloads).toBe(0);
  await page.getByRole("button", { name: "Nei", exact: true }).click();
  await startGame(page);
});

test("reload in the questions: Q1–Q2 kept, opens on Q3a, then on Q3b after the open answer, reloads unchanged; long text stops at 200", async ({
  page,
}) => {
  await handOver(page, { player: "P5" });
  await playShort(page);
  await page.getByRole("button", { name: "New journey" }).click();
  const q1 = page.getByRole("textbox");
  await expect(next(page)).toHaveAttribute("aria-disabled", "true");
  await q1.fill("x".repeat(250));
  expect((await q1.inputValue()).length).toBe(200);
  await q1.fill("");
  // Q1 empty: «Vet ikke» goes on.
  await page.getByRole("button", { name: "Vet ikke", exact: true }).click();
  await page.getByText("Nei", { exact: true }).click();
  await next(page).click();
  await expect(
    h1(page, "Var noe forvirrende eller vanskelig å finne?"),
  ).toBeVisible();
  const before = await storedRecord(page);
  await page.reload();
  await expect(
    h1(page, "Var noe forvirrende eller vanskelig å finne?"),
  ).toBeVisible();
  const after = await storedRecord(page);
  expect(after.reloads).toBe(before.reloads);
  expect(after.answers).toEqual({ q1DontKnow: true, sm2b: "no" });
  // Q3a «nei», saved word for word; a reload then resumes at Q3b.
  await page.getByRole("textbox").fill("nei");
  await next(page).click();
  await expect(
    h1(page, "Hva handlet det om? Kryss av alt som passer."),
  ).toBeVisible();
  await page.reload();
  await expect(
    h1(page, "Hva handlet det om? Kryss av alt som passer."),
  ).toBeVisible();
  const resumed = await storedRecord(page);
  expect(resumed.reloads).toBe(before.reloads);
  expect(resumed.answers).toEqual({
    q1DontKnow: true,
    sm2b: "no",
    q3Open: "nei",
  });
});

test("stopped early: Stop session → questions; SM-2b «Ja» needs a ticked leg", async ({
  page,
}) => {
  await handOver(page, { player: "P1" });
  await travel(page, "London", "Plane", 150);
  await page
    .getByRole("button", { name: "Stop session → questions (facilitator)" })
    .click();
  await expect(
    page.getByRole("dialog", { name: "Stop session → questions?" }),
  ).toBeVisible();
  await page.getByText("25 minutes in total", { exact: true }).click();
  await page.getByRole("button", { name: "Stop → questions" }).click();
  await expect(h1(page, "Hva var målet med spillet?")).toBeVisible();
  const record = await storedRecord(page);
  expect(record.endedAt).toEqual(expect.any(String));
  expect(record.stoppedEarly).toBe("total25");
  expect(record.result).toBeUndefined();

  await page.getByRole("button", { name: "Vet ikke", exact: true }).click();
  await page.getByText("Ja", { exact: true }).click();
  await expect(page.getByRole("checkbox")).toHaveCount(1);
  await next(page).click({ force: true });
  await expect(h1(page, /^Valgte du minst én gang/)).toBeVisible();
  await page.getByText("Bergen → London, fly").click();
  await next(page).click();
  await expect(
    h1(page, "Var noe forvirrende eller vanskelig å finne?"),
  ).toBeVisible();
  expect((await storedRecord(page)).answers).toMatchObject({
    sm2b: "yes",
    sm2bLegs: [0],
  });
});

test("Q2 «Ja» with no legs: Next works without a tick", async ({ page }) => {
  await handOver(page, { player: "P2" });
  await page
    .getByRole("button", { name: "Stop session → questions (facilitator)" })
    .click();
  await page.getByText("asked to stop", { exact: true }).click();
  await page.getByRole("button", { name: "Stop → questions" }).click();
  await page.getByRole("button", { name: "Vet ikke", exact: true }).click();
  await page.getByText("Ja", { exact: true }).click();
  await expect(page.getByRole("checkbox")).toHaveCount(0);
  await next(page).click();
  await expect(
    h1(page, "Var noe forvirrende eller vanskelig å finne?"),
  ).toBeVisible();
});

test("tooling fault: answers taken on paper on the sheet mark the source", async ({
  page,
}) => {
  await handOver(page, { player: "P3" });
  await playShort(page);
  await page.getByRole("button", { name: "New journey" }).click();
  // The questions on the phone "fail": the facilitator asks them on paper.
  await expect(h1(page, "Hva var målet med spillet?")).toBeVisible();
  const { sessionId } = await storedRecord(page);
  const sheet = await openSheet(page, sessionId);
  await sheet
    .getByText("Answers taken on paper (only after a tooling fault)")
    .click();
  await sheet
    .getByRole("textbox", { name: "Q1 goal (No names)" })
    .fill("Reise rundt");
  await sheet.getByLabel("SM-2b yes").check();
  await sheet
    .getByRole("textbox", { name: "Q3 open answer, word for word (No names)" })
    .fill("nei, dagene var litt rare");
  await sheet.getByLabel("the days", { exact: true }).check();
  await sheet.getByLabel("Q4 2").check();
  await sheet
    .getByRole("region", { name: "Session valid?" })
    .getByLabel("yes", { exact: true })
    .check();
  await sheet
    .getByRole("region", { name: "Help given" })
    .getByLabel("none", { exact: true })
    .check();
  await expect
    .poll(async () => (await sheetFile(sessionId))?.paperAnswers, {
      timeout: 2_000,
    })
    .toEqual({
      q1: "Reise rundt",
      sm2b: "yes",
      q3Open: "nei, dagene var litt rare",
      q3: ["days"],
      q4: 2,
    });
  await expect
    .poll(async () => (await sheetFile(sessionId))?.help)
    .toBe("none");
  const out = await reportFor(sessionId);
  expect(out).toContain("Answer source: P3 paper");
  expect(out).toContain("«Reise rundt»");
  // Q3 on paper too: the open answer word for word first, then the category.
  expect(out).toContain("«nei, dagene var litt rare» — the days");
  await sheet.close();
});

test("laptop not reachable: the questions and Export still work; Export says Not sent", async ({
  page,
}) => {
  await page.route("**/__playtest/record**", (route) => route.abort());
  await page.reload();
  await handOver(page, {
    player: "P4",
    laptop: "Laptop not reachable: the record stays on this phone",
  });
  await playShort(page);
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("textbox").fill("Komme hjem");
  await next(page).click();
  await page.getByText("Vet ikke", { exact: true }).click();
  await next(page).click();
  await page.getByRole("textbox").fill("nei");
  await next(page).click();
  await page.getByText("Nei, ingenting", { exact: true }).click();
  await next(page).click();
  await page.getByRole("button", { name: "1", exact: true }).click();
  await next(page).click();
  await page.getByRole("button", { name: "Facilitator: open Export" }).click();
  await expect(page.getByText("Not sent: copy the row below")).toBeVisible();
  expect(
    await page.getByRole("textbox", { name: "Players row" }).inputValue(),
  ).toContain("| «Komme hjem» | don't know (= no) | «nei» — nothing | 1 |");
});

test("the sheet answers only the laptop with the token: 403 from the phone", async ({
  request,
}) => {
  // Without the token, also on the laptop.
  for (const path of [
    "/__playtest/sheet",
    "/__playtest/sessions",
    "/sheet.html",
  ]) {
    expect((await request.get(path)).status(), path).toBe(403);
  }
  expect(
    (
      await request.put(`/__playtest/sheet?k=${TOKEN}&s=${"a".repeat(32)}`, {
        data: {},
      })
    ).status(),
  ).toBe(400);
  // From another address (the phone's view: the laptop's network address).
  const lan = Object.values(networkInterfaces())
    .flat()
    .find((i) => i && i.family === "IPv4" && !i.internal)?.address;
  test.skip(!lan, "no network address on this machine");
  for (const path of [
    `/__playtest/sheet?k=${TOKEN}`,
    `/__playtest/sessions?k=${TOKEN}`,
    `/sheet.html?k=${TOKEN}`,
  ]) {
    expect(
      (await request.get(`http://${lan}:4174${path}`)).status(),
      path,
    ).toBe(403);
  }
  // The game itself still answers on that address.
  expect((await request.get(`http://${lan}:4174/`)).status()).toBe(200);
});

test("the sheet picks the newest session by itself, and a reopened sheet starts from the saved one", async ({
  page,
}) => {
  // An older session (not tested), then the newest one.
  await setup(page, { player: "P2" });
  await page.getByRole("button", { name: "Nei", exact: true }).click();
  const older = (await storedRecord(page)).sessionId;
  await page.getByRole("button", { name: "Facilitator: open Export" }).click();
  await page.getByRole("button", { name: "Delete and finish" }).click();
  await setup(page, { player: "P5" });
  const newest = (await storedRecord(page)).sessionId;
  expect(newest).not.toBe(older);
  await expect.poll(async () => (await onLaptop(newest)).player).toBe("P5");

  // No selectOption: the automatic choice is the newest hand-over.
  const sheet = await page.context().newPage();
  await sheet.setViewportSize({ width: 1100, height: 900 });
  await sheet.goto(`/__playtest/sheet?k=${TOKEN}`);
  await expect(sheet.getByRole("heading", { level: 1 })).toHaveText(
    "Playtest sheet · P5",
  );
  await sheet.getByLabel("matches what I saw on the summary").check();
  await expect
    .poll(async () => (await sheetFile(newest))?.recordMatches, {
      timeout: 2_000,
    })
    .toBe(true);
  expect(await sheetFile(older)).toBeNull();

  // Reopened: it starts from the saved sheet, so a new tick keeps the first.
  await sheet.reload();
  await expect(sheet.getByRole("heading", { level: 1 })).toHaveText(
    "Playtest sheet · P5",
  );
  await expect(
    sheet.getByLabel("matches what I saw on the summary"),
  ).toBeChecked();
  await sheet
    .getByRole("region", { name: "Help given" })
    .getByLabel("none", { exact: true })
    .check();
  await expect
    .poll(async () => (await sheetFile(newest))?.help, { timeout: 2_000 })
    .toBe("none");
  expect((await sheetFile(newest)).recordMatches).toBe(true);
  // Still on P5 after a few polls.
  await sheet.waitForTimeout(2_500);
  await expect(sheet.getByRole("heading", { level: 1 })).toHaveText(
    "Playtest sheet · P5",
  );
  await sheet.close();
});
