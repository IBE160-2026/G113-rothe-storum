// Story 4.6: `npm run playtest:report` (spec-4-6 → The report). Reads the
// record folder on the laptop and prints one Players-table row per record,
// with the game-fact columns filled in, plus two counts. SM-2 and SM-2b are
// not counted: they depend on what the facilitator saw and heard.
//
// Usage: npm run playtest:report [folder]   (default: PLAYTEST_DIR, or
// ~/Documents/Worldbound-playtest/records)
import { readdir, readFile } from "node:fs/promises";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
import {
  PLAYERS_COLUMNS,
  parseRecord,
  playersRow,
  type PlaytestRecord,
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
export async function readRecords(
  dir: string,
): Promise<{ records: PlaytestRecord[]; invalid: string[] }> {
  const files = (await readdir(dir))
    .filter((f) => f.endsWith(".json") && !f.endsWith(".sheet.json"))
    .sort();
  const records: PlaytestRecord[] = [];
  const invalid: string[] = [];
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
  return { records, invalid };
}

export function formatReport(
  records: PlaytestRecord[],
  placeName: (id: string) => string,
  invalid: string[] = [],
): string {
  const header = `| ${PLAYERS_COLUMNS.join(" | ")} |`;
  const rule = `|${PLAYERS_COLUMNS.map(() => "---").join("|")}|`;
  const rows = records.map((r) => playersRow(r, placeName));
  const ended = records.filter((r) => r.result !== undefined).length;
  const goal = records.filter(
    (r) => r.result?.outcome === "goalReached",
  ).length;
  const lines = [
    header,
    rule,
    ...rows,
    "",
    `Reached the Journey summary: ${ended} of ${records.length}`,
    `Goal reached: ${goal} of ${records.length}`,
    "SM-2 and SM-2b are not counted here: the facilitator decides them.",
  ];
  if (invalid.length > 0) {
    lines.push(`Not valid records (skipped): ${invalid.join(", ")}`);
  }
  return lines.join("\n");
}

async function main() {
  const dir = process.argv[2] ?? defaultRecordDir();
  const { records, invalid } = await readRecords(dir);
  console.log(formatReport(records, await loadPlaceNames(), invalid));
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
