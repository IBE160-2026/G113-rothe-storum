// Story 4.6 part 2 (spec-4-6-digital-playtest): `playtest:report` merges each
// record with its sheet into one full Players row, counts SM-2 and SM-2b out
// of the valid players, lists excluded and discarded sessions and the answer
// source, and stops on two valid records for one P-number.
import { execFileSync } from "node:child_process";
import { mkdtemp, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterEach, beforeEach, describe, expect, it } from "vitest";
import { PLAYERS_COLUMNS } from "../../src/playtest/record";
import {
  DuplicatePlayer,
  formatReport,
  loadPlaceNames,
  readRecords,
} from "../../tools/playtest/report.ts";

const T = "2026-12-03T10:30:00.000Z";
const id = (n: number) => String(n).repeat(32).slice(0, 32);
const record = (n: number, player: string, extra: object = {}) => ({
  version: 1,
  sessionId: id(n),
  player,
  device: "own",
  phone: "iPhone",
  browser: "Safari",
  commit: "abc1234",
  startedAt: `2026-12-03T1${n}:00:00.000Z`,
  consentAt: `2026-12-03T1${n}:00:10.000Z`,
  seenBefore: false,
  journeyStartedAt: `2026-12-03T1${n}:01:00.000Z`,
  endedAt: T,
  reloads: 0,
  events: [
    {
      type: "leg",
      t: 20,
      from: "home",
      to: "london",
      mode: "plane",
      price: 150,
      days: 1,
    },
    {
      type: "leg",
      t: 60,
      from: "london",
      to: "home",
      mode: "plane",
      price: 150,
      days: 1,
    },
  ],
  result: {
    outcome: "goalNotReached",
    stamps: 0,
    daysUsed: 2,
    moneyLeft: 1200,
  },
  answers: {
    q1: "Komme hjem",
    sm2b: "yes",
    sm2bLegs: [1],
    q3Open: "nei",
    q3: ["nothing"],
    q4: 3,
    doneAt: T,
  },
  ...extra,
});
const sheet = (n: number, extra: object = {}) => ({
  version: 1,
  sessionId: id(n),
  updatedAt: T,
  valid: "yes",
  help: "none",
  recordMatches: true,
  ...extra,
});

let dir: string;
beforeEach(async () => {
  dir = await mkdtemp(join(tmpdir(), "wb-report-"));
});
afterEach(async () => {
  await rm(dir, { recursive: true, force: true });
});
const put = (name: string, data: object) =>
  writeFile(join(dir, name), JSON.stringify(data));
const cells = (row: string) =>
  row
    .trim()
    .replace(/^\||\|$/g, "")
    .split("|")
    .map((c) => c.trim());

async function report() {
  const { records, invalid, sheets } = await readRecords(dir);
  return formatReport(records, await loadPlaceNames(), invalid, sheets);
}

describe("Story 4.6 part 2 report merge", () => {
  it("one full row per valid player; no empty game or answer column", async () => {
    await put(`${id(1)}.json`, record(1, "P1"));
    await put(`${id(1)}.sheet.json`, sheet(1));
    const out = await report();
    const rows = out.split("\n").filter((l) => /^\| P\d /.test(l));
    expect(rows).toHaveLength(1);
    const row = cells(rows[0]);
    const at = (c: (typeof PLAYERS_COLUMNS)[number]) =>
      row[PLAYERS_COLUMNS.indexOf(c)];
    for (const c of PLAYERS_COLUMNS) {
      if (c === "Where it stopped") continue; // finished: nothing to fill in
      expect(at(c), c).not.toBe("");
    }
    expect(at("Finished without help?")).toBe("yes");
    expect(at("SM-2b (word for word)")).toBe("yes; London → Bergen plane");
    // Q3: the open answer first, word for word, then the category.
    expect(at("Q3 confusing")).toBe("«nei» — nothing");
    expect(out).toContain("SM-2 finished without help: 1 of 1");
    expect(out).toContain("SM-2b answered yes: 1 of 1");
    expect(out).toContain("Answer source: P1 phone");
  });

  it("excluded and discarded sessions are listed, not counted", async () => {
    await put(`${id(1)}.json`, record(1, "P1"));
    await put(`${id(1)}.sheet.json`, sheet(1));
    await put(
      `${id(2)}.json`,
      record(2, "P2", {
        excluded: "noConsent",
        consentAt: undefined,
        seenBefore: undefined,
        journeyStartedAt: undefined,
        endedAt: undefined,
        result: undefined,
        events: [],
        answers: undefined,
      }),
    );
    // P3 was discarded and replaced: two P3 records, one valid.
    await put(`${id(3)}.json`, record(3, "P3"));
    await put(
      `${id(3)}.sheet.json`,
      sheet(3, { valid: "discarded", discardReason: "reload" }),
    );
    await put(
      `${id(4)}.json`,
      record(4, "P3", {
        answers: {
          q1DontKnow: true,
          sm2b: "dontKnow",
          q3Open: "kartet var lite",
          q3: ["map"],
          q4: 2,
          doneAt: T,
        },
      }),
    );
    await put(
      `${id(4)}.sheet.json`,
      sheet(4, {
        help: "given",
        helpGiven: [{ kind: "namedRule", screen: "map" }],
        paperAnswers: undefined,
      }),
    );
    const out = await report();
    const rows = out.split("\n").filter((l) => /^\| P\d /.test(l));
    expect(rows.map((r) => cells(r)[0])).toEqual(["P1", "P3"]);
    expect(out).toContain("Valid players: 2");
    expect(out).toContain("SM-2 finished without help: 1 of 2");
    expect(out).toContain("SM-2b answered yes: 1 of 2");
    expect(out).toContain(`Excluded (not players): P2 no consent (${id(2)})`);
    expect(out).toContain(`Discarded: P3 an accidental reload (${id(3)})`);
  });

  it("paper answers after a tooling fault: the source is paper", async () => {
    await put(`${id(1)}.json`, record(1, "P1", { answers: undefined }));
    await put(
      `${id(1)}.sheet.json`,
      sheet(1, {
        paperAnswers: { q1: "Stempler", sm2b: "no", q3: ["days"], q4: 5 },
      }),
    );
    const out = await report();
    expect(out).toContain("Answer source: P1 paper");
    expect(out).toContain("SM-2b answered yes: 0 of 1");
    expect(out).toContain("«Stempler»");
  });

  it("two valid records for one P-number: an error, never a silent pick", async () => {
    await put(`${id(1)}.json`, record(1, "P1"));
    await put(`${id(2)}.json`, record(2, "P1"));
    await expect(report()).rejects.toBeInstanceOf(DuplicatePlayer);
    let failed = false;
    try {
      execFileSync(process.execPath, ["tools/playtest/report.ts", dir], {
        encoding: "utf8",
        stdio: "pipe",
      });
    } catch (error) {
      failed = true;
      const { stderr, status } = error as { stderr: string; status: number };
      expect(stderr).toContain("Two or more valid records for P1");
      // (d) a message, not a stack trace.
      expect(stderr).not.toMatch(/^\s+at /m);
      expect(stderr.trim().split("\n")).toHaveLength(1);
      expect(status).toBe(1);
    }
    expect(failed).toBe(true);
  });

  it("(a) a corrupt or misnamed sheet is listed as skipped", async () => {
    await put(`${id(1)}.json`, record(1, "P1"));
    await writeFile(join(dir, `${id(1)}.sheet.json`), "{not json");
    // A valid sheet under another session's name.
    await put(`${id(2)}.sheet.json`, sheet(3));
    const out = await report();
    expect(out).toContain(
      `Not valid records (skipped): ${id(1)}.sheet.json, ${id(2)}.sheet.json`,
    );
  });

  it("(b) a reload or no end, not discarded: a warning, the counts unchanged", async () => {
    await put(`${id(1)}.json`, record(1, "P1", { reloads: 2 }));
    await put(`${id(1)}.sheet.json`, sheet(1));
    await put(
      `${id(2)}.json`,
      record(2, "P2", {
        endedAt: undefined,
        result: undefined,
        answers: undefined,
      }),
    );
    const out = await report();
    expect(out).toContain("Valid players: 2");
    expect(out).toContain(
      `Check: discard? P1 had 2 reloads during play (${id(1)})`,
    );
    expect(out).toContain(
      `Check: discard? P2 has no end: the session was interrupted (${id(2)})`,
    );
    expect(out).not.toMatch(/Check: discard\? P1 has no end/);
  });

  it("(c) a valid player with no SM-2b answer is listed on its own line", async () => {
    await put(`${id(1)}.json`, record(1, "P1"));
    await put(
      `${id(2)}.json`,
      record(2, "P2", { answers: { q1DontKnow: true } }),
    );
    const out = await report();
    expect(out).toContain("SM-2b answered yes: 1 of 2");
    expect(out).toContain("No SM-2b answer (counted as no): P2");
  });

  it("(e) sheet findings that the row does not show are printed per player", async () => {
    await put(`${id(1)}.json`, record(1, "P1"));
    await put(
      `${id(1)}.sheet.json`,
      sheet(1, {
        recordMatches: false,
        helpOutside: true,
        hesitation: ["map", "route"],
        bugs: ["summary"],
        notes: {
          difference: "Summary said €1210",
          help: "Pointed at the menu",
          hesitation: "Long pause",
          bugs: "Text cut off",
          other: "Asked about the music",
        },
      }),
    );
    await put(`${id(2)}.json`, record(2, "P2"));
    await put(`${id(2)}.sheet.json`, sheet(2));
    const out = await report();
    const section = out.slice(out.indexOf("Findings from the sheets:"));
    expect(section.split("\n").slice(1)).toEqual([
      "- P1: record differs from the summary: «Summary said €1210»; what was said: «Pointed at the menu»; help outside the game (not help); hesitation (Map, Route sheet): «Long pause»; bugs or layout (Journey summary): «Text cut off»; other: «Asked about the music»",
    ]);
  });
});
