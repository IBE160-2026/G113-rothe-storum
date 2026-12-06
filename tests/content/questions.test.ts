// FR-16 Decision O: the question sequences in content/questions.json (Story
// 5.1, spec-5-1 → Design → Content). Every rule fails with a ContentError
// that names the file and the path, and content without work stays valid.
import { describe, expect, it } from "vitest";
import {
  ContentError,
  loadContent,
  parseContent,
  type RawContent,
} from "../../src/content/load";
import { realRaw, sequenceFor } from "../rules/helpers";

type Sequence = ReturnType<typeof sequenceFor>;

const WORK = { questionsPerShift: 5, payPerCorrect: 24, daysPerShift: 1 };

/** `work: null` removes the work values from the real config. */
function raw(sequences: unknown[], work: unknown = WORK): RawContent {
  const base = realRaw();
  const config = Object.fromEntries(
    Object.entries(base.config as Record<string, unknown>).filter(
      ([key]) => key !== "work",
    ),
  );
  return {
    ...base,
    config: work === null ? config : { ...config, work },
    questions: { sequences },
  };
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

describe("FR-16 Decision O question sequences in content", () => {
  it("ships with no sequences and work values, so no destination has work yet", () => {
    const content = loadContent();
    expect(content.questions).toEqual([]);
    expect(content.config.work).toEqual(WORK);
  });

  it("accepts a valid 15-question sequence", () => {
    const content = parseContent(raw([paris()]));
    expect(content.questions).toHaveLength(1);
    expect(content.questions[0]?.questions[3]?.sightId).toBe(
      "paris-eiffel-tower",
    );
  });

  it("treats missing questions as no sequences (the test fixtures)", () => {
    const rest: RawContent = { ...realRaw() };
    delete rest.questions;
    expect(parseContent(rest).questions).toEqual([]);
  });

  it.each<[string, () => unknown[], string]>([
    [
      "14 questions",
      () => [changed((s) => s.questions.pop())],
      "questions.json: sequences[0].questions: must have exactly 15 questions",
    ],
    [
      "ids out of order",
      () => [
        changed((s) => {
          const [a, b] = [s.questions[0]!, s.questions[1]!];
          s.questions[0] = b;
          s.questions[1] = a;
        }),
      ],
      'questions.json: sequences[0].questions[0].id: must be "paris-q01" (the sequence\'s fixed order)',
    ],
    [
      "options that repeat",
      () => [changed((s) => (s.questions[0]!.options = ["A", "a", "C", "D"]))],
      "questions.json: sequences[0].questions[0].options: options must be distinct",
    ],
    [
      "3 options",
      () => [
        changed((s) => (s.questions[0]!.options = ["A", "B", "C"] as never)),
      ],
      "questions.json: sequences[0].questions[0].options",
    ],
    [
      "a correct index of 4",
      () => [changed((s) => (s.questions[0]!.correct = 4))],
      "questions.json: sequences[0].questions[0].correct",
    ],
    [
      "one sight question",
      () => [
        changed((s) => delete (s.questions[9] as { sightId?: string }).sightId),
      ],
      "questions.json: sequences[0].questions: has 1 sight questions (needs exactly 2)",
    ],
    [
      "a sight of another destination",
      () => [
        changed(
          (s) =>
            ((s.questions[9] as { sightId?: string }).sightId =
              "rome-colosseum"),
        ),
      ],
      'questions.json: sequences[0].questions[9].sightId: "rome-colosseum" is not a sight of "paris"',
    ],
    [
      "the same sight twice",
      () => [
        changed(
          (s) =>
            ((s.questions[9] as { sightId?: string }).sightId =
              "paris-eiffel-tower"),
        ),
      ],
      'questions.json: sequences[0].questions[9].sightId: "paris-eiffel-tower" is named twice (needs 2 different sights)',
    ],
    [
      "two sequences for one destination",
      () => [paris(), paris()],
      'questions.json: sequences[1].destId: duplicate sequence for "paris"',
    ],
    [
      "an unknown destination",
      () => [sequenceFor("madrid", ["madrid-a", "madrid-b"])],
      'questions.json: sequences[0].destId: unknown destination id "madrid"',
    ],
    [
      "home",
      () => [sequenceFor("home", ["paris-eiffel-tower", "paris-louvre"])],
      'questions.json: sequences[0].destId: unknown destination id "home"',
    ],
  ])("rejects %s", (_, sequences, problem) => {
    expect(
      problemsOf(raw(sequences())).some((p) => p.startsWith(problem)),
    ).toBe(true);
  });

  it("requires work values once a sequence exists", () => {
    expect(problemsOf(raw([paris()], null))).toEqual([
      "config.json: work: is required when a question sequence exists",
    ]);
  });
});
