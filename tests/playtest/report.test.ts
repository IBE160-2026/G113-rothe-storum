// Story 4.6: the Players row and `npm run playtest:report` (AC 7, AC 11).
// The fixture records in tests/fixtures/playtest/ are not from real players:
// P1 has the events and result the recorder gives for UJ-1, P2 is a short
// trip home.
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import { PLAYERS_COLUMNS, playersRow } from "../../src/playtest/record";
import {
  formatReport,
  loadPlaceNames,
  readRecords,
} from "../../tools/playtest/report.ts";

const FIXTURES = fileURLToPath(
  new URL("../fixtures/playtest/", import.meta.url),
);
const REPORT = new URL(
  "../../.docs/test-report/playtest-report.md",
  import.meta.url,
);

/** The cells of a Markdown table row. */
const cells = (row: string) =>
  row
    .trim()
    .replace(/^\||\|$/g, "")
    .split("|")
    .map((c) => c.trim());

describe("Story 4.6 Players row and report", () => {
  it("AC 7: the columns are the Players table's, in order", () => {
    const text = readFileSync(REPORT, "utf8");
    const header = text
      .split("\n")
      .find((line) => line.startsWith("| Player |"));
    expect(header).toBeDefined();
    expect(cells(header!)).toEqual([...PLAYERS_COLUMNS]);
  });

  it("AC 7: a row fills in only the game facts, one cell per column", async () => {
    const { records } = await readRecords(FIXTURES);
    const names = await loadPlaceNames();
    const p2 = records.find((r) => r.player === "P2")!;
    const row = cells(playersRow(p2, names));
    expect(row).toHaveLength(PLAYERS_COLUMNS.length);
    const at = (column: (typeof PLAYERS_COLUMNS)[number]) =>
      row[PLAYERS_COLUMNS.indexOf(column)];
    expect(at("Player")).toBe("P2");
    expect(at("Phone kind / browser")).toBe("Android / Chrome (own phone)");
    expect(at("Outcome")).toBe("home, goal not reached");
    expect(at("Stamps · days used · money left")).toBe("0 · 3 · €1320");
    expect(at("Transport per leg")).toBe(
      "Bergen → Copenhagen bus; Copenhagen → Bergen train",
    );
    // The facilitator's columns stay empty (the record is a check).
    for (const column of [
      "Finished?",
      "Help given",
      "Finished without help?",
      "SM-2b (word for word)",
    ] as const) {
      expect(at(column)).toBe("");
    }
  });

  it("AC 11: two fixture records give two rows, in player order, and the counts", async () => {
    const { records, invalid } = await readRecords(FIXTURES);
    expect(invalid).toEqual([]);
    const out = formatReport(records, await loadPlaceNames());
    const rows = out.split("\n").filter((l) => /^\| P\d /.test(l));
    expect(rows.map((r) => cells(r)[0])).toEqual(["P1", "P2"]);
    expect(out).toContain("Reached the Journey summary: 2 of 2");
    expect(out).toContain("Goal reached: 1 of 2");
  });

  it("AC 11: `npm run playtest:report` works as a Node command (P15)", () => {
    const out = execFileSync(
      process.execPath,
      ["tools/playtest/report.ts", FIXTURES],
      { encoding: "utf8" },
    );
    expect(out.split("\n").filter((l) => /^\| P\d /.test(l))).toHaveLength(2);
    expect(out).toContain("Reached the Journey summary: 2 of 2");
    expect(out).toContain(
      "Bergen → Copenhagen bus; Copenhagen → Paris bus; Paris → London bus",
    );
  });
});
