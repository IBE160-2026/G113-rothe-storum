// FR-16 Decision O: the question files content/questions/<destId>.json
// (Story 5.1, spec-5-1 → Design → Content; Christian's review of #143,
// points 2, 3 and 5). Every rule fails with a ContentError that names the
// file and the path, and content without work stays valid. The sequences here
// are TEST sequences; the real questions are Story 5.2's.
import { readdirSync, readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import {
  ContentError,
  loadContent,
  parseContent,
  questionFiles,
  type RawContent,
} from "../../src/content/load";
import { realRaw, sequenceFor } from "../rules/helpers";

type Sequence = ReturnType<typeof sequenceFor>;

const WORK = { questionsPerShift: 5, payPerCorrect: 24, daysPerShift: 1 };

/** The real content with these question files and work values; `null` removes them. */
function raw(files: Record<string, unknown>, work: unknown = WORK): RawContent {
  const base = realRaw();
  const config = { ...(base.config as Record<string, unknown>), work };
  if (work === null) delete config.work;
  return { ...base, config, questions: files };
}

function problemsOf(content: RawContent): string[] {
  try {
    parseContent(content);
  } catch (error) {
    expect(error).toBeInstanceOf(ContentError);
    return [...(error as ContentError).problems];
  }
  throw new Error("expected a ContentError");
}

const paris = (): Sequence =>
  sequenceFor("paris", ["paris-eiffel-tower", "paris-louvre"]);

/** `paris()` with one change applied to a copy. */
function changed(change: (s: Sequence) => void): Sequence {
  const s = structuredClone(paris());
  change(s);
  return s;
}

type Q = Record<string, unknown>;
const q = (s: Sequence, i: number) => s.questions[i] as unknown as Q;

describe("FR-16 Decision O question files in content", () => {
  it("ships the eight cities' question files, batch 1 and 2, and the work values (Story 5.2)", () => {
    const content = loadContent();
    expect(content.questions.map((s) => s.destId)).toEqual([
      "copenhagen",
      "istanbul",
      "london",
      "new-york",
      "paris",
      "rome",
      "sydney",
      "tokyo",
    ]);
    expect(content.config.work).toEqual(WORK);
  });

  it("accepts a valid 15-question file named after its destination", () => {
    const content = parseContent(raw({ paris: paris() }));
    expect(content.questions).toHaveLength(1);
    expect(content.questions[0]?.questions[0]).toMatchObject({
      source: "https://example.org/test-fixture",
      explanation: "A test explanation.",
      topic: "food",
    });
  });

  it("treats missing question files as no work (the test fixtures)", () => {
    const rest: RawContent = { ...realRaw() };
    delete rest.questions;
    expect(parseContent(rest).questions).toEqual([]);
  });

  it("names each file by its path without the folder and .json, in name order", () => {
    expect(
      Object.keys(
        questionFiles({
          "../../content/questions/rome.json": 1,
          "../../content/questions/paris.json": 2,
        }),
      ),
    ).toEqual(["paris", "rome"]);
  });

  it.each<[string, () => Record<string, unknown>, string]>([
    [
      "14 questions",
      () => ({ paris: changed((s) => s.questions.pop()) }),
      "questions/paris.json: questions: must have exactly 15 questions",
    ],
    [
      "ids out of order",
      () => ({
        paris: changed((s) => {
          const [a, b] = [s.questions[0]!, s.questions[1]!];
          s.questions[0] = b;
          s.questions[1] = a;
        }),
      }),
      'questions/paris.json: questions[0].id: must be "paris-q01" (the sequence\'s fixed order)',
    ],
    [
      "options that repeat",
      () => ({
        paris: changed((s) => (q(s, 0).options = ["A", "a", "C", "D"])),
      }),
      "questions/paris.json: questions[0].options: options must be distinct",
    ],
    [
      "3 options",
      () => ({ paris: changed((s) => (q(s, 0).options = ["A", "B", "C"])) }),
      "questions/paris.json: questions[0].options",
    ],
    [
      "a correct index of 4",
      () => ({ paris: changed((s) => (q(s, 0).correct = 4)) }),
      "questions/paris.json: questions[0].correct",
    ],
    [
      "a missing source",
      () => ({ paris: changed((s) => delete q(s, 2).source) }),
      "questions/paris.json: questions[2].source",
    ],
    [
      "a source that is not a URL",
      () => ({ paris: changed((s) => (q(s, 2).source = "Wikipedia")) }),
      "questions/paris.json: questions[2].source: must be a URL",
    ],
    [
      "a topic that is not a kebab id",
      () => ({ paris: changed((s) => (q(s, 2).topic = "Local Food")) }),
      "questions/paris.json: questions[2].topic",
    ],
    [
      "an unknown field",
      () => ({ paris: changed((s) => (q(s, 2).hint = "x")) }),
      "questions/paris.json: questions[2]",
    ],
    [
      "one sight question",
      () => ({ paris: changed((s) => delete q(s, 9).sightId) }),
      "questions/paris.json: questions: has 1 sight questions (needs exactly 2)",
    ],
    [
      "a sight of another destination",
      () => ({ paris: changed((s) => (q(s, 9).sightId = "rome-colosseum")) }),
      'questions/paris.json: questions[9].sightId: "rome-colosseum" is not a sight of "paris"',
    ],
    [
      "the same sight twice",
      () => ({
        paris: changed((s) => (q(s, 9).sightId = "paris-eiffel-tower")),
      }),
      'questions/paris.json: questions[9].sightId: "paris-eiffel-tower" is named twice (needs 2 different sights)',
    ],
    [
      "2 pictures (D1)",
      () => ({ paris: changed((s) => s.pictures.pop()) }),
      "questions/paris.json: pictures: must have exactly 3 pictures",
    ],
    [
      "a picture no question names (D1)",
      () => ({ paris: changed((s) => delete q(s, 2).picture) }),
      'questions/paris.json: pictures[2].id: "landmark" is not shown by any question',
    ],
    [
      "a picture that does not exist (D1)",
      () => ({ paris: changed((s) => (q(s, 5).picture = "cheese")) }),
      'questions/paris.json: questions[5].picture: "cheese" is not one of the file\'s pictures',
    ],
    [
      "a picture on a sight question (D1, D3)",
      () => ({ paris: changed((s) => (q(s, 3).picture = "food")) }),
      "questions/paris.json: questions[3].picture: must be left out on a sight question",
    ],
    [
      "a picture path outside assets/quiz/<destId>-<id>.svg (D1)",
      () => ({
        paris: changed((s) => (s.pictures[0]!.image = "assets/quiz/food.svg")),
      }),
      'questions/paris.json: pictures[0].image: must be "assets/quiz/paris-food.svg"',
    ],
    [
      "the same picture id twice (D1)",
      () => ({ paris: changed((s) => (s.pictures[1]!.id = "food")) }),
      'questions/paris.json: pictures[1].id: duplicate picture id "food"',
    ],
    [
      "a picture without a licence (D1)",
      () => ({
        paris: changed((s) => delete (s.pictures[0] as Partial<Q>).licence),
      }),
      "questions/paris.json: pictures[0].licence",
    ],
    [
      "a picture source that is not a URL (D1)",
      () => ({
        paris: changed((s) => (s.pictures[0]!.source = "Wikimedia")),
      }),
      "questions/paris.json: pictures[0].source: must be a URL",
    ],
    [
      "picture alt text over 120 characters (D1)",
      () => ({
        paris: changed((s) => (s.pictures[0]!.imageAlt = "x".repeat(121))),
      }),
      "questions/paris.json: pictures[0].imageAlt: must be at most 120 characters",
    ],
    [
      "a file name that differs from its destId",
      () => ({ rome: paris() }),
      'questions/rome.json: destId: must equal the file name "rome"',
    ],
    [
      "an unknown destination",
      () => ({ madrid: sequenceFor("madrid", ["madrid-a", "madrid-b"]) }),
      'questions/madrid.json: destId: unknown destination id "madrid"',
    ],
    [
      "home",
      () => ({
        home: sequenceFor("home", ["paris-eiffel-tower", "paris-louvre"]),
      }),
      'questions/home.json: destId: unknown destination id "home"',
    ],
  ])("rejects %s", (_, files, problem) => {
    const problems = problemsOf(raw(files()));
    expect(
      problems.some((p) => p.startsWith(problem)),
      problems.join("\n"),
    ).toBe(true);
  });

  it.each<[string, unknown, string]>([
    ["missing work values", null, "config.json: work"],
    [
      "a shift length that does not divide 15",
      { ...WORK, questionsPerShift: 4 },
      "config.json: work.questionsPerShift: must divide the 15 questions",
    ],
    [
      "0 days per shift",
      { ...WORK, daysPerShift: 0 },
      "config.json: work.daysPerShift",
    ],
    [
      "pay that is not whole euros",
      { ...WORK, payPerCorrect: 2.5 },
      "config.json: work.payPerCorrect",
    ],
  ])("rejects %s, also with no question files", (_, work, problem) => {
    const problems = problemsOf(raw({}, work));
    expect(
      problems.some((p) => p.startsWith(problem)),
      problems.join("\n"),
    ).toBe(true);
  });
});

// The real files (Story 5.2): the fact check behind each sight answer (FR-16)
// and the D1 pictures, whose files and credits must match.
const QUIZ_DIR = new URL("../../public/assets/quiz/", import.meta.url);
const DRAWINGS_DIR = new URL("../../tools/sight-drawings/", import.meta.url);
const SVG_THEME =
  "<style>:root{color:#0a1826}@media (prefers-color-scheme:dark){:root{color:#f4efe1}}</style>";

describe("Story 5.2 the shipped question files", () => {
  const content = loadContent();
  const pictures = content.questions.flatMap((s) => s.pictures);

  it("FR-16 has each sight answer in that sight's fact", () => {
    for (const sequence of content.questions) {
      for (const question of sequence.questions) {
        if (question.sightId === undefined) continue;
        const sight = content.sights.find((s) => s.id === question.sightId);
        // Lower case and without a leading "The", as the fact words it.
        const answer = question.options[question.correct].replace(/^the /i, "");
        expect(sight?.fact.toLowerCase(), question.id).toContain(
          answer.toLowerCase(),
        );
      }
    }
  });

  // Exact names catch case mismatches that macOS hides, and orphan files.
  it("NFR-7 has exactly one quiz drawing per picture, named as in the files", () => {
    const files = readdirSync(QUIZ_DIR).filter((f) => !f.startsWith("."));
    expect(new Set(files)).toEqual(
      new Set(pictures.map((p) => p.image.replace("assets/quiz/", ""))),
    );
    expect(files).toHaveLength(24);
  });

  it("NFR-7 has 4:3 themed SVG line drawings with no text, script or remote reference", () => {
    for (const p of pictures) {
      const svg = readFileSync(
        new URL(p.image.replace("assets/quiz/", ""), QUIZ_DIR),
        "utf8",
      );
      expect(svg, p.image).toContain('viewBox="0 0 800 600"');
      const rootEnd = svg.indexOf(">", svg.indexOf("<svg")) + 1;
      expect(
        svg.slice(rootEnd).trimStart().startsWith(SVG_THEME),
        p.image,
      ).toBe(true);
      expect(svg, p.image).toContain("currentColor");
      expect(svg, p.image).not.toMatch(
        /<(text|script|image|foreignObject|use)\b/i,
      );
      expect(svg, p.image).not.toMatch(/@import/i);
      expect(svg, p.image).not.toMatch(/href\s*=\s*["']\s*(https?:|\/\/)/i);
      expect(svg, p.image).not.toMatch(/url\(\s*["']?\s*(https?:|\/\/)/i);
    }
  });

  it("NFR-8 credits each picture as its drawing script does", () => {
    for (const p of pictures) {
      const name = p.image.replace("assets/quiz/", "").replace(".svg", "");
      const script = readFileSync(
        new URL(`quiz-${name}.py`, DRAWINGS_DIR),
        "utf8",
      );
      // One credit line per reference photo; the first is the source.
      const credits = script
        .split("\n")
        .filter((line) => line.startsWith("# Reference photo: File:"));
      expect(credits.length, name).toBeGreaterThan(0);
      expect(credits[0], name).toContain(p.source);
      const by = /^Claude \(AI\), after (?:a photo|photos) by (.+)$/.exec(
        p.author,
      );
      expect(by, name).not.toBeNull();
      const photographers = by?.[1].split(" and ") ?? [];
      expect(photographers, name).toHaveLength(credits.length);
      for (const who of photographers) {
        expect(
          credits.some((line) => line.includes(` by ${who} (`)),
          `${name}: ${who}`,
        ).toBe(true);
      }
      expect(p.imageAlt.startsWith("Line drawing of "), name).toBe(true);
    }
  });

  it("NFR-8 licenses each drawing by its photo: CC0 after PD or CC0, else CC BY-SA 4.0", () => {
    for (const p of pictures) {
      const name = p.image.replace("assets/quiz/", "").replace(".svg", "");
      const script = readFileSync(
        new URL(`quiz-${name}.py`, DRAWINGS_DIR),
        "utf8",
      );
      const free = /\((CC0|Public domain)\),/.test(script);
      expect(p.licence, name).toBe(
        free
          ? "CC0 1.0 (AI-generated; any rights waived by the Worldbound team)"
          : "CC BY-SA 4.0",
      );
    }
  });
});
