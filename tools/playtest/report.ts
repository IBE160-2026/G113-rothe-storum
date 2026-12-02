// Story 4.6: `npm run playtest:report` (spec-4-6 → The report). Reads the
// record folder on the laptop and prints one Players-table row per record,
// with the game-fact columns filled in, plus two counts.
//
// Part 2 (spec-4-6-digital-playtest): each record is merged with its
// `<sessionId>.sheet.json` into one full row, for every valid player (not
// excluded, not discarded). SM-2 (finished without help) and SM-2b (yes,
// from the phone or the paper answers) are counted out of the valid players.
// Excluded and discarded sessions are listed, and so is the answer source
// (phone / paper) per player. Two valid records for one P-number stop the
// report with an error: it never picks one silently.
//
// Usage: npm run playtest:report [folder]   (default: PLAYTEST_DIR, or
// ~/Documents/Worldbound-playtest/records)
import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
import {
  DISCARD_TEXT,
  finished,
  mergedAnswers,
  PLAYERS_COLUMNS,
  SCREEN_TEXT,
  parseRecord,
  parseSheet,
  playersRow,
  type PlaytestRecord,
  type PlaytestSheet,
} from "../../src/playtest/record.ts";
import { defaultRecordDir } from "./server.ts";

interface Named {
  id: string;
  name: string;
}

/** Place names from content/destinations.json (home is Bergen). */
export async function loadPlaceNames(
  root = new URL("../../", import.meta.url),
): Promise<(id: string) => string> {
  const raw = JSON.parse(
    await readFile(new URL("content/destinations.json", root), "utf8"),
  ) as { home: Named; destinations: Named[] };
  const names = new Map<string, string>([[raw.home.id, raw.home.name]]);
  for (const d of raw.destinations) names.set(d.id, d.name);
  return (id) => names.get(id) ?? id;
}

/** Valid records in `dir`, by player and start time; the rest are listed. */
export async function readRecords(dir: string): Promise<{
  records: PlaytestRecord[];
  invalid: string[];
  sheets: Map<string, PlaytestSheet>;
}> {
  const all = await readdir(dir);
  const files = all
    .filter((f) => f.endsWith(".json") && !f.endsWith(".sheet.json"))
    .sort();
  const records: PlaytestRecord[] = [];
  const invalid: string[] = [];
  const sheets = new Map<string, PlaytestSheet>();
  for (const file of all.filter((f) => f.endsWith(".sheet.json")).sort()) {
    let sheet: PlaytestSheet | null;
    try {
      sheet = parseSheet(JSON.parse(await readFile(join(dir, file), "utf8")));
    } catch {
      sheet = null;
    }
    if (sheet && file === `${sheet.sessionId}.sheet.json`) {
      sheets.set(sheet.sessionId, sheet);
    } else {
      invalid.push(file);
    }
  }
  for (const file of files) {
    let record: PlaytestRecord | null;
    try {
      record = parseRecord(JSON.parse(await readFile(join(dir, file), "utf8")));
    } catch {
      record = null;
    }
    if (record) records.push(record);
    else invalid.push(file);
  }
  records.sort(
    (a, b) =>
      a.player.localeCompare(b.player) ||
      a.startedAt.localeCompare(b.startedAt),
  );
  return { records, invalid, sheets };
}

/** Two valid records for one P-number: the report stops (never picks one). */
export class DuplicatePlayer extends Error {}

function isDiscarded(
  record: PlaytestRecord,
  sheets: Map<string, PlaytestSheet>,
) {
  return sheets.get(record.sessionId)?.valid === "discarded";
}

/** What a sheet holds that the Players row does not show. */
function sheetFindings(sheet: PlaytestSheet | null): string[] {
  if (!sheet) return [];
  const notes = sheet.notes ?? {};
  const out: string[] = [];
  const quote = (note: string | undefined) => (note ? `: «${note}»` : "");
  const screens = (list: PlaytestSheet["bugs"]) =>
    list?.length ? ` (${list.map((x) => SCREEN_TEXT[x]).join(", ")})` : "";
  if (sheet.recordMatches === false || notes.difference) {
    out.push(
      `record differs from the summary${quote(notes.difference) || " (no note)"}`,
    );
  }
  if (notes.help) out.push(`what was said${quote(notes.help)}`);
  if (sheet.helpOutside) out.push("help outside the game (not help)");
  if (sheet.hesitation?.length || notes.hesitation) {
    out.push(
      `hesitation${screens(sheet.hesitation)}${quote(notes.hesitation)}`,
    );
  }
  if (sheet.bugs?.length || notes.bugs) {
    out.push(`bugs or layout${screens(sheet.bugs)}${quote(notes.bugs)}`);
  }
  if (notes.other) out.push(`other${quote(notes.other)}`);
  return out;
}

export function formatReport(
  all: PlaytestRecord[],
  placeName: (id: string) => string,
  invalid: string[] = [],
  sheets: Map<string, PlaytestSheet> = new Map(),
): string {
  const excluded = all.filter((r) => r.excluded);
  const discarded = all.filter((r) => !r.excluded && isDiscarded(r, sheets));
  const records = all.filter((r) => !r.excluded && !isDiscarded(r, sheets));

  const byPlayer = new Map<string, number>();
  for (const r of records)
    byPlayer.set(r.player, (byPlayer.get(r.player) ?? 0) + 1);
  const twice = [...byPlayer].filter(([, n]) => n > 1).map(([p]) => p);
  if (twice.length > 0) {
    throw new DuplicatePlayer(
      `Two or more valid records for ${twice.join(", ")}: mark the replaced session as discarded on its sheet (or delete the record), then run the report again.`,
    );
  }

  const header = `| ${PLAYERS_COLUMNS.join(" | ")} |`;
  const rule = `|${PLAYERS_COLUMNS.map(() => "---").join("|")}|`;
  const sheetOf = (r: PlaytestRecord) => sheets.get(r.sessionId) ?? null;
  const rows = records.map((r) => playersRow(r, placeName, sheetOf(r)));
  const ended = records.filter((r) => r.result !== undefined).length;
  const goal = records.filter(
    (r) => r.result?.outcome === "goalReached",
  ).length;
  const n = records.length;
  const withSheet = records.filter((r) => sheetOf(r)?.help !== undefined);
  const sm2 = withSheet.filter(
    (r) => finished(r) && sheetOf(r)?.help === "none",
  ).length;
  const sm2b = records.filter(
    (r) => mergedAnswers(r, sheetOf(r)).answers.sm2b === "yes",
  ).length;
  const lines = [
    header,
    rule,
    ...rows,
    "",
    `Valid players: ${n}`,
    `Reached the Journey summary: ${ended} of ${n}`,
    `Goal reached: ${goal} of ${n}`,
    `SM-2 finished without help: ${sm2} of ${n}` +
      (withSheet.length < n
        ? ` (${n - withSheet.length} without "Help given" on the sheet, not counted)`
        : ""),
    `SM-2b answered yes: ${sm2b} of ${n} ("don't know" counts as no)`,
    `Answer source: ${
      records
        .map((r) => `${r.player} ${mergedAnswers(r, sheetOf(r)).source}`)
        .join(", ") || "none"
    }`,
  ];
  if (excluded.length > 0) {
    lines.push(
      `Excluded (not players): ${excluded
        .map(
          (r) =>
            `${r.player} ${r.excluded === "noConsent" ? "no consent" : "seen before"} (${r.sessionId})`,
        )
        .join(", ")}`,
    );
  }
  if (discarded.length > 0) {
    lines.push(
      `Discarded: ${discarded
        .map((r) => {
          const reason = sheetOf(r)?.discardReason;
          return `${r.player} ${reason ? DISCARD_TEXT[reason] : "no reason ticked"} (${r.sessionId})`;
        })
        .join(", ")}`,
    );
  }
  const noSm2b = records.filter(
    (r) => mergedAnswers(r, sheetOf(r)).answers.sm2b === undefined,
  );
  if (noSm2b.length > 0) {
    lines.push(
      `No SM-2b answer (counted as no): ${noSm2b.map((r) => r.player).join(", ")}`,
    );
  }
  // Valid sessions that may need discarding; the counts above are unchanged.
  for (const r of records) {
    if (r.reloads > 0) {
      lines.push(
        `Check: discard? ${r.player} had ${r.reloads} reload${r.reloads === 1 ? "" : "s"} during play (${r.sessionId})`,
      );
    }
    if (!r.endedAt) {
      lines.push(
        `Check: discard? ${r.player} has no end: the session was interrupted (${r.sessionId})`,
      );
    }
  }
  if (invalid.length > 0) {
    lines.push(`Not valid records (skipped): ${invalid.join(", ")}`);
  }
  const findings = records.flatMap((r) => {
    const found = sheetFindings(sheetOf(r));
    return found.length ? [`- ${r.player}: ${found.join("; ")}`] : [];
  });
  if (findings.length > 0) {
    lines.push("", "Findings from the sheets:", ...findings);
  }
  return lines.join("\n");
}

async function main() {
  const dir = process.argv[2] ?? defaultRecordDir();
  const { records, invalid, sheets } = await readRecords(dir);
  try {
    console.log(formatReport(records, await loadPlaceNames(), invalid, sheets));
  } catch (error) {
    if (!(error instanceof DuplicatePlayer)) throw error;
    // A message for the facilitator, not a stack trace.
    console.error(error.message);
    process.exitCode = 1;
  }
}

if (
  process.argv[1] &&
  import.meta.url === pathToFileURL(process.argv[1]).href
) {
  main().catch((error: unknown) => {
    console.error(error instanceof Error ? error.message : error);
    process.exitCode = 1;
  });
}
