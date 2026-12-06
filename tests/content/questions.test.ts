// FR-16 Decision O: the question files content/questions/<destId>.json
// (Story 5.1, spec-5-1 → Design → Content; Christian's review of #143,
// points 2, 3 and 5). Every rule fails with a ContentError that names the
// file and the path, and content without work stays valid. The sequences here
// are TEST sequences; the real questions are Story 5.2's.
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
  it("ships with an empty questions folder and the work values, so no destination has work yet", () => {
    const content = loadContent();
    expect(content.questions).toEqual([]);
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
