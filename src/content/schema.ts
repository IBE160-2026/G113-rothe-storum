// zod schemas for the content files (AD-7). Each schema `satisfies` the matching
// type in src/rules/types.ts, so the data and the rules agree on one shape.
// The per-file schemas check one file each; contentFilesSchema combines them and
// adds the checks zod cannot express per field (duplicates, self routes, unknown
// ids). Each of those runs as soon as the files it reads are valid, even if
// another file is not, so one parse reports every problem it can find.
import { z } from "zod";
import type {
  Config,
  Destination,
  Home,
  ModeOption,
  Question,
  QuestionSequence,
  QuizPicture,
  Route,
  Sight,
  WorkValues,
} from "../rules/types";

const KEBAB_ID = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

const placeId = z
  .string()
  .regex(KEBAB_ID, "must be a lowercase kebab id, for example new-york");
const wholeEuros = z.number().int("must be a whole number of euros");
const wholeDays = z.number().int("must be a whole number of days");
const latitude = z.number().min(-90).max(90);
const longitude = z.number().min(-180).max(180);
const name = z.string().trim().min(1, "must not be empty");
const text = name;

// A sentence ends in . ! or ?, optionally followed by a closing quote or
// bracket, then whitespace or the end. Facts avoid abbreviations with a dot and
// ellipses, so this simple count stays exact (spec 2.2, Design Notes).
const SENTENCE_END = /[.!?]["')]?(?=\s|$)/g;
const FINAL_PUNCTUATION = /[.!?]["')]?$/;
// What the simple count cannot handle, rejected loudly instead of miscounted:
// curly quotes, ellipses, en/em dashes and common abbreviations with a dot.
const TYPOGRAPHY = /[‘’“”…–—]|\.\.\./;
const DOTTED_ABBREVIATION =
  /\b(?:St|Dr|Mr|Mrs|Ms|No|vs|c)\.(?=\s)|\b(?:U\.S|U\.K|e\.g|i\.e)\./;

/** An English fact with min–max sentences and at most maxChars characters. */
const fact = (min: number, max: number, maxChars: number) =>
  text
    .max(maxChars, `must be at most ${maxChars} characters`)
    .refine(
      (value) => !TYPOGRAPHY.test(value),
      "must use straight quotes and no ellipses or long dashes",
    )
    .refine(
      (value) => !DOTTED_ABBREVIATION.test(value),
      'must not use abbreviations with a dot (write "Saint", "US", "circa")',
    )
    .refine((value) => FINAL_PUNCTUATION.test(value), "must end in . ! or ?")
    .refine((value) => {
      const count = value.match(SENTENCE_END)?.length ?? 0;
      return count >= min && count <= max;
    }, `must have ${min}–${max} sentences (avoid abbreviations like "St.")`);

const modeValues = z.strictObject({
  startMoney: wholeEuros.positive(),
  totalDays: wholeDays.positive(),
});

const modes = z
  .object({ explorer: modeValues })
  .catchall(modeValues)
  .superRefine((value, ctx) => {
    for (const key of Object.keys(value)) {
      if (!KEBAB_ID.test(key)) {
        ctx.addIssue({
          code: "custom",
          path: [key],
          message: "mode key must be a lowercase kebab id, for example nomad",
        });
      }
    }
  });

/** Questions per destination with work (FR-16, Decision O). */
export const QUESTIONS_PER_SEQUENCE = 15;
/** Questions about the destination's sights in each sequence (FR-16). */
export const SIGHT_QUESTIONS = 2;

// [EXT] Work values (FR-15). Positive whole numbers, so every shift uses at
// least a day and the journey still always ends (Decision P). A sequence
// divides into whole shifts, so an open shift always has its next question.
const workSchema = z
  .strictObject({
    questionsPerShift: z.number().int().positive(),
    payPerCorrect: wholeEuros.positive(),
    daysPerShift: wholeDays.min(1, "must be at least 1 day"),
  })
  .refine((work) => QUESTIONS_PER_SEQUENCE % work.questionsPerShift === 0, {
    path: ["questionsPerShift"],
    message: `must divide the ${QUESTIONS_PER_SEQUENCE} questions of a sequence into whole shifts`,
  }) satisfies z.ZodType<WorkValues>;

export const configSchema = z
  .strictObject({
    modes,
    goalStamps: z.number().int().positive(),
    worldboundStamps: z.number().int().positive().optional(),
    baseAccommodationPrice: wholeEuros.positive(),
    callHome: z.strictObject({
      days: wholeDays.positive(),
      stampPenalty: z.number().int().nonnegative(),
      price: wholeEuros.nonnegative(),
    }),
    work: workSchema,
  })
  // The Worldbound rank is above the goal (FR-25, #148); that it is not above
  // the number of destinations is a cross-file check (checkWorldbound).
  .superRefine((config, ctx) => {
    if (
      config.worldboundStamps !== undefined &&
      config.worldboundStamps <= config.goalStamps
    ) {
      ctx.addIssue({
        code: "custom",
        path: ["worldboundStamps"],
        message: `must be above goalStamps (${config.goalStamps})`,
      });
    }
  }) satisfies z.ZodType<Config>;

const homeSchema = z.strictObject({
  id: z.literal("home"),
  name,
  lat: latitude,
  lon: longitude,
}) satisfies z.ZodType<Home>;

// The street drawing behind the Arrival fact card is a repo file named after
// the destination id (never a URL), as for sight images (EXPERIENCE → Content
// Assets, #106).
const destinationSchema = z
  .strictObject({
    id: placeId,
    name,
    iata: z.string().regex(/^[A-Z]{3}$/, "must be three capital letters"),
    lat: latitude,
    lon: longitude,
    // At most two decimals, so accommodationPrice() can convert it exactly to
    // whole hundredths (AD-5, #26).
    costFactor: z
      .number()
      .positive()
      .multipleOf(0.01, "must have at most two decimals"),
    // Whole degrees in the range DESIGN → Stamp allows (−12° to +9°, NFR-1).
    stampAngle: z
      .number()
      .int("must be a whole number of degrees")
      .min(-12, "must be at least -12 degrees")
      .max(9, "must be at most 9 degrees"),
    fact: fact(2, 3, 320),
    streetDrawing: text,
    streetSource: text,
    streetAuthor: text,
    streetLicence: text,
  })
  .superRefine((destination, ctx) => {
    if (typeof destination.id !== "string") return;
    if (destination.streetDrawing !== `assets/streets/${destination.id}.svg`) {
      ctx.addIssue({
        code: "custom",
        path: ["streetDrawing"],
        message: "must be assets/streets/<id>.svg",
      });
    }
  }) satisfies z.ZodType<Destination>;

export const destinationsFileSchema = z.strictObject({
  home: homeSchema,
  destinations: z.array(destinationSchema),
});

const modeOptionSchema = z.strictObject({
  mode: z.enum(["plane", "train", "bus"]),
  price: wholeEuros.positive(),
  days: wholeDays.positive(),
}) satisfies z.ZodType<ModeOption>;

const routeSchema = z.strictObject({
  between: z.tuple([placeId, placeId]),
  modes: z.array(modeOptionSchema).min(1, "needs at least one mode"),
}) satisfies z.ZodType<Route>;

export const routesFileSchema = z.strictObject({
  routes: z.array(routeSchema),
});

// Prices are game values from PRD addendum §3, whole euros 8–20. The image is a
// repo file named after the sight id (never a URL); the "exactly 2 per
// destination" rule is the cross-file checkSightCount() below.
const sightSchema = z
  .strictObject({
    id: placeId,
    destId: placeId,
    name,
    price: wholeEuros.min(8).max(20),
    fact: fact(1, 2, 200),
    image: text,
    imageAlt: text.max(120, "must be at most 120 characters"),
    source: text,
    author: text,
    licence: text,
  })
  .superRefine((sight, ctx) => {
    if (typeof sight.id !== "string") return;
    const base = `assets/sights/${sight.id}`;
    if (sight.image !== `${base}.svg` && sight.image !== `${base}.webp`) {
      ctx.addIssue({
        code: "custom",
        path: ["image"],
        message: "must be assets/sights/<id>.svg or .webp",
      });
    }
  }) satisfies z.ZodType<Sight>;

export const sightsFileSchema = z.strictObject({
  sights: z.array(sightSchema),
});

// [EXT] A trivia question (FR-15): 4 distinct options, exactly one correct.
const questionSchema = z
  .strictObject({
    id: placeId,
    prompt: text,
    options: z.tuple([text, text, text, text]),
    correct: z.union([z.literal(0), z.literal(1), z.literal(2), z.literal(3)]),
    source: z.url({ message: "must be a URL (the source page, NFR-8)" }),
    explanation: text.optional(),
    topic: placeId.optional(),
    sightId: placeId.optional(),
    picture: placeId.optional(),
  })
  .superRefine((question, ctx) => {
    if (!Array.isArray(question.options)) return;
    const seen = new Set(question.options.map((o) => o.trim().toLowerCase()));
    if (seen.size !== question.options.length) {
      ctx.addIssue({
        code: "custom",
        path: ["options"],
        message: "options must be distinct",
      });
    }
  }) satisfies z.ZodType<Question>;

/** Quiz drawings per question file (Story 5.2, D1 and D3). */
export const PICTURES_PER_SEQUENCE = 3;

// One quiz drawing, credited like a sight (Story 5.2, D1). Its image path is
// checked against the destId in sequenceSchema.
const quizPictureSchema = z.strictObject({
  id: placeId,
  image: z.string(),
  imageAlt: text.max(120, "must be at most 120 characters"),
  source: z.url({ message: "must be a URL (the reference photo, NFR-8)" }),
  author: text,
  licence: text,
}) satisfies z.ZodType<QuizPicture>;

// The ids are `{destId}-q01` … `{destId}-q15` in order, so the fixed order is
// visible in the file and a moved question is caught.
const sequenceSchema = z
  .strictObject({
    destId: placeId,
    pictures: z
      .array(quizPictureSchema)
      .length(
        PICTURES_PER_SEQUENCE,
        `must have exactly ${PICTURES_PER_SEQUENCE} pictures`,
      ),
    questions: z
      .array(questionSchema)
      .length(
        QUESTIONS_PER_SEQUENCE,
        `must have exactly ${QUESTIONS_PER_SEQUENCE} questions`,
      ),
  })
  .superRefine((sequence, ctx) => {
    if (!Array.isArray(sequence.questions)) return;
    sequence.questions.forEach((q, i) => {
      const id = `${sequence.destId}-q${String(i + 1).padStart(2, "0")}`;
      if (q.id !== id) {
        ctx.addIssue({
          code: "custom",
          path: ["questions", i, "id"],
          message: `must be "${id}" (the sequence's fixed order)`,
        });
      }
    });
    const sightQuestions = sequence.questions.filter(
      (q) => q.sightId !== undefined,
    ).length;
    if (sightQuestions !== SIGHT_QUESTIONS) {
      ctx.addIssue({
        code: "custom",
        path: ["questions"],
        message: `has ${sightQuestions} sight questions (needs exactly ${SIGHT_QUESTIONS})`,
      });
    }
    checkPictures(sequence, ctx);
  }) satisfies z.ZodType<QuestionSequence>;

/**
 * D1: each picture has its own id and the path `assets/quiz/{destId}-{id}.svg`,
 * each question's `picture` names one of them, a sight question has none (it
 * shows its sight's polaroid), and every picture is shown by some question.
 */
function checkPictures(
  sequence: { destId: string; pictures: QuizPicture[]; questions: Question[] },
  ctx: z.RefinementCtx,
): void {
  if (!Array.isArray(sequence.pictures)) return;
  const ids = new Set<string>();
  sequence.pictures.forEach((p, i) => {
    if (ids.has(p.id)) {
      ctx.addIssue({
        code: "custom",
        path: ["pictures", i, "id"],
        message: `duplicate picture id "${p.id}"`,
      });
    }
    ids.add(p.id);
    const image = `assets/quiz/${sequence.destId}-${p.id}.svg`;
    if (p.image !== image) {
      ctx.addIssue({
        code: "custom",
        path: ["pictures", i, "image"],
        message: `must be "${image}"`,
      });
    }
  });
  if (!Array.isArray(sequence.questions)) return;
  const used = new Set<string>();
  sequence.questions.forEach((q, i) => {
    if (q.picture === undefined) return;
    used.add(q.picture);
    const at = ["questions", i, "picture"];
    if (q.sightId !== undefined) {
      ctx.addIssue({
        code: "custom",
        path: at,
        message: "must be left out on a sight question (it shows the sight)",
      });
    } else if (!ids.has(q.picture)) {
      ctx.addIssue({
        code: "custom",
        path: at,
        message: `"${q.picture}" is not one of the file's pictures`,
      });
    }
  });
  sequence.pictures.forEach((p, i) => {
    if (!used.has(p.id)) {
      ctx.addIssue({
        code: "custom",
        path: ["pictures", i, "id"],
        message: `"${p.id}" is not shown by any question`,
      });
    }
  });
}

// One file per destination, content/questions/<destId>.json (spine, Content
// files), keyed here by the file name. A missing folder entry means no work
// there; the file name must equal the sequence's destId.
export const questionsFilesSchema = z
  .record(z.string(), sequenceSchema)
  .superRefine((files, ctx) => {
    for (const [name, sequence] of Object.entries(files)) {
      if (sequence.destId !== name) {
        ctx.addIssue({
          code: "custom",
          path: [name, "destId"],
          message: `must equal the file name "${name}"`,
        });
      }
    }
  });

type DestinationsFile = z.infer<typeof destinationsFileSchema>;
type QuestionsFiles = z.infer<typeof questionsFilesSchema>;
type RoutesFile = z.infer<typeof routesFileSchema>;
type SightsFile = z.infer<typeof sightsFileSchema>;

type Issue = (path: PropertyKey[], message: string) => void;

const issuer =
  (ctx: z.RefinementCtx): Issue =>
  (path, message) =>
    ctx.addIssue({ code: "custom", path, message });

/** Duplicate place ids and iata codes. Reads only destinations.json. */
function checkPlaces(places: DestinationsFile, issue: Issue): void {
  const ids = new Set<string>([places.home.id]);
  const codes = new Set<string>();
  places.destinations.forEach((d, i) => {
    if (ids.has(d.id)) {
      issue(
        ["destinations", "destinations", i, "id"],
        `duplicate place id "${d.id}"`,
      );
    }
    ids.add(d.id);
    if (codes.has(d.iata)) {
      issue(
        ["destinations", "destinations", i, "iata"],
        `duplicate code "${d.iata}"`,
      );
    }
    codes.add(d.iata);
  });
}

/** Self routes, duplicate routes and duplicate modes. Reads only routes.json. */
function checkRoutes(routes: RoutesFile["routes"], issue: Issue): void {
  const pairs = new Set<string>();
  routes.forEach((route, i) => {
    const at = ["routes", "routes", i];
    const [a, b] = route.between;
    if (a === b) issue([...at, "between"], `route from "${a}" to itself`);
    const pair = [a, b].sort().join("|");
    if (pairs.has(pair)) {
      issue([...at, "between"], `duplicate route between "${a}" and "${b}"`);
    }
    pairs.add(pair);
    const seen = new Set<string>();
    route.modes.forEach((option, k) => {
      if (seen.has(option.mode)) {
        issue([...at, "modes", k, "mode"], `duplicate mode "${option.mode}"`);
      }
      seen.add(option.mode);
    });
  });
}

/** Route endpoints that name no place. Reads destinations.json and routes.json. */
function checkEndpoints(
  places: DestinationsFile,
  routes: RoutesFile["routes"],
  issue: Issue,
): void {
  const ids = new Set<string>([
    places.home.id,
    ...places.destinations.map((d) => d.id),
  ]);
  routes.forEach((route, i) => {
    route.between.forEach((id, j) => {
      if (!ids.has(id)) {
        issue(
          ["routes", "routes", i, "between", j],
          `unknown place id "${id}"`,
        );
      }
    });
  });
}

/** Duplicate sight ids. Reads only sights.json. */
function checkSightIds(sights: SightsFile["sights"], issue: Issue): void {
  const ids = new Set<string>();
  sights.forEach((sight, i) => {
    if (ids.has(sight.id)) {
      issue(["sights", "sights", i, "id"], `duplicate sight id "${sight.id}"`);
    }
    ids.add(sight.id);
  });
}

/**
 * Sights whose destId names no destination (home has no sights). Reads
 * destinations.json and sights.json.
 */
function checkSightDestinations(
  places: DestinationsFile,
  sights: SightsFile["sights"],
  issue: Issue,
): void {
  const ids = new Set(places.destinations.map((d) => d.id));
  sights.forEach((sight, i) => {
    if (!ids.has(sight.destId)) {
      issue(
        ["sights", "sights", i, "destId"],
        `unknown destination id "${sight.destId}"`,
      );
    }
  });
}

/**
 * Every destination needs exactly 2 sights (FR-21). Loops over destinations,
 * so a destination with no sights is caught too. Reads destinations.json and
 * sights.json.
 */
function checkSightCount(
  places: DestinationsFile,
  sights: SightsFile["sights"],
  issue: Issue,
): void {
  for (const d of places.destinations) {
    const count = sights.filter((s) => s.destId === d.id).length;
    if (count !== 2) {
      issue(
        ["sights", "sights"],
        `destination "${d.id}" has ${count} sights (needs exactly 2)`,
      );
    }
  }
}

/** A Worldbound threshold no journey can reach (FR-25, #148). Reads config and destinations. */
function checkWorldbound(
  config: z.infer<typeof configSchema>,
  places: DestinationsFile,
  issue: Issue,
): void {
  const count = places.destinations.length;
  if (
    config.worldboundStamps !== undefined &&
    config.worldboundStamps > count
  ) {
    issue(
      ["config", "worldboundStamps"],
      `is ${config.worldboundStamps}, but there are only ${count} destinations`,
    );
  }
}

/** Sequences for unknown places or home (Decision O). Reads destinations and questions. */
function checkSequenceDestinations(
  places: DestinationsFile,
  files: QuestionsFiles,
  issue: Issue,
): void {
  const ids = new Set(places.destinations.map((d) => d.id));
  for (const [name, sequence] of Object.entries(files)) {
    if (!ids.has(sequence.destId)) {
      issue(
        ["questions", name, "destId"],
        `unknown destination id "${sequence.destId}"`,
      );
    }
  }
}

/**
 * The 2 sight questions name 2 different sights of the sequence's
 * destination (FR-16). Reads sights.json and the question files.
 */
function checkSequenceSights(
  sights: SightsFile["sights"],
  files: QuestionsFiles,
  issue: Issue,
): void {
  for (const [name, sequence] of Object.entries(files)) {
    const named = new Set<string>();
    sequence.questions.forEach((q, k) => {
      if (q.sightId === undefined) return;
      const at = ["questions", name, "questions", k, "sightId"];
      const sight = sights.find((s) => s.id === q.sightId);
      if (sight === undefined || sight.destId !== sequence.destId) {
        issue(at, `"${q.sightId}" is not a sight of "${sequence.destId}"`);
      }
      if (named.has(q.sightId)) {
        issue(at, `"${q.sightId}" is named twice (needs 2 different sights)`);
      }
      named.add(q.sightId);
    });
  }
}

// Each check runs as soon as the files it reads are valid on their own, even if
// another file fails, so one parse reports every problem it can find. Every file
// a check reads must be safeParsed in its gate (with a null/missing-file test),
// or bad input crashes with a TypeError instead of a ContentError.
const filesOf = (payload: { value: unknown }) =>
  payload.value as
    | {
        config?: unknown;
        destinations?: unknown;
        routes?: unknown;
        sights?: unknown;
        questions?: unknown;
      }
    | undefined;
const configValid = (payload: { value: unknown }) =>
  configSchema.safeParse(filesOf(payload)?.config).success;
const destinationsValid = (payload: { value: unknown }) =>
  destinationsFileSchema.safeParse(filesOf(payload)?.destinations).success;
const routesValid = (payload: { value: unknown }) =>
  routesFileSchema.safeParse(filesOf(payload)?.routes).success;
const sightsValid = (payload: { value: unknown }) =>
  sightsFileSchema.safeParse(filesOf(payload)?.sights).success;
const questionsValid = (payload: { value: unknown }) =>
  questionsFilesSchema.safeParse(filesOf(payload)?.questions).success;

/** All the content files together, keyed like RawContent in load.ts. */
export const contentFilesSchema = z
  .strictObject({
    config: configSchema,
    destinations: destinationsFileSchema,
    routes: routesFileSchema,
    sights: sightsFileSchema,
    questions: questionsFilesSchema,
  })
  .superRefine((value, ctx) => checkPlaces(value.destinations, issuer(ctx)), {
    when: destinationsValid,
  })
  .superRefine(
    (value, ctx) =>
      checkWorldbound(value.config, value.destinations, issuer(ctx)),
    { when: (payload) => configValid(payload) && destinationsValid(payload) },
  )
  .superRefine((value, ctx) => checkRoutes(value.routes.routes, issuer(ctx)), {
    when: routesValid,
  })
  .superRefine(
    (value, ctx) =>
      checkEndpoints(value.destinations, value.routes.routes, issuer(ctx)),
    { when: (payload) => destinationsValid(payload) && routesValid(payload) },
  )
  .superRefine(
    (value, ctx) => checkSightIds(value.sights.sights, issuer(ctx)),
    {
      when: sightsValid,
    },
  )
  .superRefine(
    (value, ctx) =>
      checkSightDestinations(
        value.destinations,
        value.sights.sights,
        issuer(ctx),
      ),
    { when: (payload) => destinationsValid(payload) && sightsValid(payload) },
  )
  .superRefine(
    (value, ctx) =>
      checkSightCount(value.destinations, value.sights.sights, issuer(ctx)),
    { when: (payload) => destinationsValid(payload) && sightsValid(payload) },
  )
  .superRefine(
    (value, ctx) =>
      checkSequenceDestinations(
        value.destinations,
        value.questions,
        issuer(ctx),
      ),
    {
      when: (payload) => destinationsValid(payload) && questionsValid(payload),
    },
  )
  .superRefine(
    (value, ctx) =>
      checkSequenceSights(value.sights.sights, value.questions, issuer(ctx)),
    { when: (payload) => sightsValid(payload) && questionsValid(payload) },
  );
