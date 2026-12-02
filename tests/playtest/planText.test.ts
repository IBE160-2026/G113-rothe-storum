// Story 4.6 part 2 (spec-4-6-digital-playtest, P7 and AC 13): the phone's
// Norwegian strings are the plan's fixed wording, and the laptop sheet's
// fields are the plan's observation sheet, in order. Read from
// `.docs/test-report/playtest-plan.md`, so the card and the build never drift.
import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { PHONE_TEXT } from "../../src/playtest/phoneText";
import { Q3_OPTIONS, SHEET_FIELDS } from "../../src/playtest/record";

const plan = readFileSync(
  new URL("../../.docs/test-report/playtest-plan.md", import.meta.url),
  "utf8",
);

/** The text of one `## ` section of the plan. */
function section(title: string): string {
  const start = plan.indexOf(`\n## ${title}`);
  expect(start, title).toBeGreaterThan(-1);
  const end = plan.indexOf("\n## ", start + 4);
  return plan.slice(start, end === -1 ? undefined : end);
}

describe("Story 4.6 part 2 plan wording", () => {
  it("P7: every Norwegian string on the phone is in its own row of the Language table, in order", () => {
    const T = PHONE_TEXT;
    // The start of each row's English cell, and the phone strings the row
    // must quote, in the row's order (so swapped strings fail).
    const rows: [string, string[]][] = [
      ["Consent line", [T.consent]],
      ['"The game itself records', [T.recordSentence]],
      ['"Your answers to the questions', [T.answersSentence]],
      ['"Have you seen or played', [T.seenBefore]],
      ['1. "What was the goal', [T.q1]],
      ["2. SM-2b", [T.q2, T.q2When]],
      ['3. "Was anything', [T.q3]],
      ['4. "How much', [T.q4]],
      ["Buttons", [T.yes, T.no, T.dontKnow, T.next]],
      ["Q3a", [T.q3]],
      ["Q3b heading", [T.q3Categorise]],
      ["Q3 ticks", Q3_OPTIONS.map((o) => o.label)],
      ["Q4 scale", [T.q4Low, T.q4High]],
      ["Under each free-text field", [T.noName]],
      ["After the questions, or seen before", [T.thanks, T.handBack]],
      ["No consent", [T.thanksAnyway, T.handBack]],
    ];
    const lines = section("Language").split("\n");
    const covered = new Set<string>();
    for (const [start, texts] of rows) {
      const found = lines.filter((l) => l.startsWith(`| ${start}`));
      expect(found, start).toHaveLength(1);
      const quoted = [...found[0].matchAll(/«([^»]+)»/g)].map((m) => m[1]);
      expect(quoted, start).toEqual(texts);
      texts.forEach((t) => covered.add(t));
    }
    // Every phone string is checked against a row.
    for (const [key, text] of Object.entries(T)) {
      expect(covered.has(text), key).toBe(true);
    }
    // The Q4 ends are not swapped: 1 is the low end.
    const scale = lines.find((l) => l.startsWith("| Q4 scale"))!;
    expect(scale).toContain(`1 = «${T.q4Low}», 5 = «${T.q4High}»`);
  });

  it("P7: the consent on the phone is the approved line, and the new sentence is in the table", () => {
    const language = section("Language");
    expect(language).toContain(`| Consent line | «${PHONE_TEXT.consent}» |`);
    expect(language).toContain(
      "«Svarene dine på spørsmålene etter spillet lagres bare på testlederens maskin og slettes når rapporten er skrevet.»",
    );
  });

  it("decision 3: Q3 is asked open first, the list only afterwards", () => {
    const language = section("Language");
    const at = (start: string) =>
      language.split("\n").findIndex((l) => l.startsWith(`| ${start}`));
    expect(at("Q3a")).toBeGreaterThan(-1);
    expect(at("Q3a")).toBeLessThan(at("Q3b heading"));
    expect(at("Q3b heading")).toBeLessThan(at("Q3 ticks"));
    expect(section("Digital protocol")).toContain(
      "Read each question aloud, unchanged, from the screen",
    );
  });

  it("P11: no facilitator note in a phone string", () => {
    for (const text of Object.values(PHONE_TEXT)) {
      expect(text).not.toMatch(/\(= ?nei\)|=\s*no/i);
    }
  });

  it("AC 13: the sheet's fields are the observation sheet's, in order", () => {
    const rows = section("Observation sheet")
      .split("\n")
      .filter((l) => l.startsWith("| ") && !l.startsWith("| Field "))
      .map((l) => l.split("|")[1].trim());
    expect(rows).toEqual([...SHEET_FIELDS]);
  });
});
