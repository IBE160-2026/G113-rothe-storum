// Shared types for the rules core (AD-1: imports nothing outside src/rules).
// Content types are defined here so the rules can take a `Content` argument
// without importing src/content/ (AD-7). Story 1.3 added GameState, Action,
// ReasonCode and Result (AR-3, AD-2, AD-4).

/** Lowercase kebab id; `home` is Bergen. */
export type PlaceId = string;

export type TransportMode = "plane" | "train" | "bus";

export interface Place {
  id: PlaceId;
  name: string;
  lat: number;
  lon: number;
}

/** Bergen: the start and end of every journey. Has no stamp code or cost factor. */
export interface Home extends Place {
  id: "home";
}

export interface Destination extends Place {
  /** Three-letter city code shown on the stamp. */
  iata: string;
  /** Multiplier on the base accommodation price for a city day. */
  costFactor: number;
  /**
   * The stamp's fixed angle in whole degrees, −12 to +9 (DESIGN → Stamp), so
   * every render of this destination's stamp is identical (NFR-1).
   */
  stampAngle: number;
  /**
   * The fact card shown on arrival (FR-5): 2–3 English sentences, at most 320
   * characters (AD-7, NFR-6). Fact-checked per NFR-8.
   */
  fact: string;
  /**
   * The street drawing behind the Arrival fact card: always
   * `assets/streets/{id}.svg`, a repo file and never a URL (EXPERIENCE →
   * Content Assets). Decorative line art with no people or landmarks.
   */
  streetDrawing: string;
  /** The reference photo the street drawing was traced from (a Wikimedia Commons page, AD-7). */
  streetSource: string;
  /** Who made the street drawing, e.g. "Claude (AI), after a photo by …" (AD-7). */
  streetAuthor: string;
  /** The street drawing's licence (AD-7): CC BY-SA 4.0, or CC0 1.0 after a public-domain or CC0 photo. */
  streetLicence: string;
}

export interface ModeOption {
  mode: TransportMode;
  /** Whole euros. */
  price: number;
  /** Whole days. */
  days: number;
}

/** A route works in both directions with the same price and days. */
export interface Route {
  between: [PlaceId, PlaceId];
  modes: ModeOption[];
}

export interface ModeValues {
  /** Whole euros. */
  startMoney: number;
  /** Whole days. */
  totalDays: number;
}

/** Work values (FR-15, Story 5.1). Positive whole numbers (content schema). */
export interface WorkValues {
  /**
   * Questions per shift; 5 until accommodation tiers exist (PRD §9.2). The
   * 15 questions of a sequence divide into whole shifts (schema).
   */
  questionsPerShift: number;
  /** Whole euros per correct answer. */
  payPerCorrect: number;
  /** Whole days a shift costs. */
  daysPerShift: number;
}

export interface Config {
  /** Keyed by journey mode; Nomad (EXT) adds a record. */
  modes: { explorer: ModeValues } & Record<string, ModeValues>;
  goalStamps: number;
  /**
   * The stamps for the Worldbound rank (FR-25, #148). Leave it out and it is
   * the number of destinations; above `goalStamps`, at most the destinations.
   */
  worldboundStamps?: number;
  /** Whole euros per city day, before the destination's cost factor. */
  baseAccommodationPrice: number;
  callHome: {
    days: number;
    stampPenalty: number;
    price: number;
  };
  /** [EXT] Work (Story 5.1). Required, also while no city has work. */
  work: WorkValues;
}

/**
 * A sight at a destination (FR-10, FR-21). The rules read only `id`, `destId`
 * and `price`; Story 2.2 added the fact, image and licence fields for the UI.
 */
export interface Sight {
  /** Lowercase kebab id, `{destId}-{slug}` (AD-7), e.g. `paris-louvre`. */
  id: string;
  /** The destination the sight belongs to; never `home`. */
  destId: PlaceId;
  name: string;
  /** Whole euros. */
  price: number;
  /** 1–2 English sentences, at most 200 characters (AD-7, NFR-6, NFR-8). */
  fact: string;
  /**
   * `assets/sights/{id}.svg` or `.webp`, relative to the site root (never a
   * URL). The UI uses it as given and never rebuilds it from `id`, so the file
   * can be replaced at the same path with no code change (NFR-7, AD-7).
   * Load it through `<img>` (or CSS), never inline it: the SVG's `:root` theme
   * rule would restyle the page.
   */
  image: string;
  /** Short alt text for the sight card, at most 120 characters. */
  imageAlt: string;
  /** The image's source page URL, or a short note for AI-made images (NFR-8). */
  source: string;
  /**
   * Who made the image; for a photo, the photographer as credited at the
   * source.
   */
  author: string;
  /** Licence name, e.g. "CC BY-SA 4.0" or "CC0 1.0". */
  licence: string;
}

/**
 * One trivia question of a destination's sequence (FR-15, FR-16). The rules
 * read only `correct` (and the position in the sequence). The other fields
 * are for the quiz screen (5.3) and the fact check (5.2, NFR-8).
 */
export interface Question {
  /** `{destId}-q01` … `{destId}-q15`, in sequence order. */
  id: string;
  /** Shown on the quiz card. The rules ignore it. */
  prompt: string;
  /** Shown on the quiz card. The rules ignore their text. */
  options: [string, string, string, string];
  /** Index of the one correct option. The only field the rules read. */
  correct: 0 | 1 | 2 | 3;
  /** The source page that confirms the answer (NFR-8 review table). Ignored by the rules. */
  source: string;
  /** Shown after the answer. Ignored by the rules. */
  explanation?: string;
  /** Lowercase kebab category, e.g. `food`, `animal`, `sight`, for the card's picture (5.3). Ignored by the rules. */
  topic?: string;
  /** Set on the 2 questions about the destination's sights (FR-16). Ignored by the rules. */
  sightId?: string;
  /**
   * The id of one of the sequence's `pictures`, shown with the question
   * (Story 5.2, D1). Never on a sight question, which shows its sight's own
   * polaroid. Ignored by the rules.
   */
  picture?: string;
}

/**
 * One of the 3 quiz drawings of a destination (Story 5.2, D1 and D3), credited
 * like a sight's image.
 */
export interface QuizPicture {
  /** Lowercase kebab id, unique in the sequence, e.g. `deer`. */
  id: string;
  /**
   * `assets/quiz/{destId}-{id}.svg`, relative to the site root. Load it
   * through `<img>`, never inline it (as `Sight.image`).
   */
  image: string;
  /** Short alt text, at most 120 characters. */
  imageAlt: string;
  /** The reference photo's source page URL (NFR-8). */
  source: string;
  /** `Claude (AI), after a photo by …`. */
  author: string;
  /** The drawing's licence, e.g. "CC BY-SA 4.0". */
  licence: string;
}

/** A destination's fixed, ordered list of 15 questions (FR-16, Decision O). */
export interface QuestionSequence {
  destId: PlaceId;
  /** Exactly 3, each shown by at least one question (Story 5.2, D1). */
  pictures: QuizPicture[];
  questions: Question[];
}

export interface Content {
  config: Config;
  home: Home;
  destinations: Destination[];
  routes: Route[];
  sights: Sight[];
  /** [EXT] Work: a destination has work only when it has a sequence here. */
  questions: QuestionSequence[];
}

/** Journey mode. `nomad` is [EXT] and not in content yet. */
export type JourneyMode = "explorer" | "nomad";

/** EXPERIENCE State Model; set by Stories 1.4 and 3.1. */
export type Outcome = "goalReached" | "goalNotReached" | "failed";

/** Why a journey ended `failed`; `null` for every other outcome. */
export type FailReason = "outOfDays" | "stranded";

/** Stamps are ordered; the last one is the most recent. */
export interface Stamp {
  id: PlaceId;
  day: number;
}

/** `id` is a sight id. */
export interface AlbumEntry {
  id: string;
  day: number;
}

/**
 * The whole game state (AR-3). Immutable: only apply() produces a new one.
 * The total number of days is derived from content, never stored.
 */
export interface GameState {
  mode: JourneyMode;
  travellerName: string;
  /** False when the player left the name empty and "Traveller" was used. */
  nameGiven: boolean;
  position: PlaceId;
  /** Whole euros. */
  money: number;
  /** Whole days. */
  daysUsed: number;
  stamps: Stamp[];
  album: AlbumEntry[];
  cityDays: Record<PlaceId, number>;
  /**
   * [EXT] Questions used per destination (FR-16), so the next shift starts
   * where the last one stopped. Missing means none used: a journey that has
   * never worked a shift, or a save from before Work (6.1), needs no field.
   */
  questionsUsed?: Record<PlaceId, number>;
  /**
   * [EXT] The most recent answer (Story 5.1), so the quiz screen can show
   * whether it was right only after it is stored. `question` is its index in
   * the sequence at `at`. Missing when the last action was not an answer.
   */
  lastAnswer?: { at: PlaceId; question: number; choice: number };
  calledHome: boolean;
  outcome: Outcome | null;
  failReason: FailReason | null;
}

/** Closed action union (AD-2). Story 3.1 added callHome. */
export type Action =
  | { type: "startJourney"; name: string; mode?: JourneyMode }
  | { type: "travel"; to: PlaceId; mode: TransportMode }
  | { type: "spendCityDay"; sightIds: string[] }
  | { type: "callHome" }
  | { type: "answerQuestion"; choice: number };

/** Closed reason union (AD-4). The UI maps each code to copy. */
export type ReasonCode =
  | "UNKNOWN_MODE"
  | "NO_JOURNEY"
  | "JOURNEY_ENDED"
  | "NO_ROUTE"
  | "NOT_ENOUGH_MONEY"
  | "NOT_ENOUGH_DAYS"
  | "AT_HOME"
  | "INVALID_SIGHTS"
  | "ALREADY_IN_ALBUM"
  | "CALL_HOME_NOT_OFFERED"
  | "NO_WORK_HERE"
  | "NO_CITY_DAY_HERE"
  | "NO_QUESTIONS_LEFT"
  | "INVALID_ANSWERS"
  | "SHIFT_IN_PROGRESS";

export type Result =
  { ok: true; state: GameState } | { ok: false; reason: ReasonCode };

/** One transport mode on a route, as the route query shows it (FR-4, FR-9). */
export interface TravelOption {
  mode: TransportMode;
  /** Whole euros. */
  price: number;
  /** Whole days. */
  days: number;
  /**
   * `daysUsed + days`: days used once the player has arrived. The "Day X"
   * label after arrival is `arrivalDay + 1` (spine Conventions → Days).
   */
  arrivalDay: number;
  available: boolean;
  /** Why the option is unavailable; `null` when it is available. */
  reason: ReasonCode | null;
  /**
   * After this option, home can no longer be reached in time. Never blocks.
   * Only an available option can carry it: always `false` when `available` is
   * false, so the UI shows it as is (warning and unavailable rows are exclusive).
   */
  homeUnreachable: boolean;
}

/**
 * One trip as it would turn out, before the player confirms it (FR-6, FR-7;
 * #71). Exactly what `apply(travel({ to, mode }))` decides (AD-3). When the
 * trip is rejected, the "after" fields are the current values, unchanged, and
 * `outcome` and `failReason` are `null`, since the trip does not happen.
 */
export interface TravelPreview {
  /** Exactly what `apply(travel({ to, mode }))` accepts. */
  ok: boolean;
  /** Why the trip is rejected; `null` when `ok`. */
  reason: ReasonCode | null;
  /** Whole euros after the trip. */
  moneyAfter: number;
  /** Days used after the trip (the `arrivalDay` of the option). */
  daysUsedAfter: number;
  /** Stamps after the trip. Travel never changes stamps, so today's count. */
  stampsAfter: number;
  /**
   * The outcome the trip ends the journey with, e.g. `goalReached` home with
   * enough stamps; `null` when the journey goes on or the trip is rejected.
   */
  outcome: Outcome | null;
  /** Why a `failed` outcome failed; `null` otherwise. */
  failReason: FailReason | null;
}

/** All modes from the current position to one neighbour. */
export interface RouteView {
  to: PlaceId;
  options: TravelOption[];
}

/** Whether a city day can be spent here at all (FR-8): the draft is empty. */
export interface CityDayStatus {
  available: boolean;
  /** Why the city day is unavailable; `null` when it is available. */
  reason: ReasonCode | null;
  /**
   * Whole euros for the stay, also when the city day is unavailable, so the
   * player sees what it would cost. `null` at home (no cost factor).
   */
  stayPrice: number | null;
  /**
   * After this city day, the fastest way home (ignoring money, FR-4) needs
   * more days than remain. Never blocks. Always `false` when `available` is
   * false (warning and unavailable are exclusive, as for travel).
   */
  homeUnreachable: boolean;
}

/** One sight of the current destination in a city-day draft (FR-10, FR-21). */
export interface SightPlanView {
  id: string;
  inAlbum: boolean;
  selected: boolean;
  /** `checkCityDay` with the other valid selected sights plus this one (AD-3). */
  available: boolean;
  reason: ReasonCode | null;
  /**
   * `money − stay − Σ(other selected sights)`, for copy only ("you'd have
   * €N"); may be negative and never decides availability.
   */
  moneyLeft: number;
}

/** A whole city-day draft, as the City day screen shows it (FR-8, FR-10). */
export interface CityDayPlan {
  /** Exactly what `apply(spendCityDay({ sightIds }))` would decide. */
  ok: boolean;
  reason: ReasonCode | null;
  /** The next three are `null` only at home. */
  stay: number | null;
  /** Stay + the distinct valid selected sights not in the album. */
  total: number | null;
  /** `money − total`; negative only when `ok` is false. */
  moneyAfter: number | null;
  /**
   * Days used after the city day, as `apply(spendCityDay({ sightIds }))`
   * leaves them (`daysUsed + 1` in the core, FR-8). When `ok` is false, today's
   * `daysUsed`, since the day does not happen (as `travelPreview`). `null` only
   * at home. The UI shows the label `min(daysUsedAfter + 1, N)` (#92).
   */
  daysUsedAfter: number | null;
  /** This destination's sights in content order; empty at home. */
  sights: SightPlanView[];
}

/**
 * Call home as the UI shows it before the player confirms (FR-12). The same
 * check as `apply(callHome())` (AD-3). The cost fields are given also when call
 * home is not offered, so the UI never computes them.
 */
export interface CallHomeStatus {
  /**
   * At a destination with money below the cheapest mode on every route from
   * it (a destination with no routes counts). Always `false` once the journey
   * has ended.
   */
  offered: boolean;
  /**
   * `callHome.days ≤ daysRemaining`. Offered but not fitting is stranded.
   * Only meaningful while `offered` is true; it is also computed at home and
   * after the end.
   */
  fits: boolean;
  /** Exactly what `apply(callHome())` accepts. */
  available: boolean;
  /** Why call home is unavailable; `null` when it is available. */
  reason: ReasonCode | null;
  /** Whole days call home costs (`callHome.days`). */
  days: number;
  /** Stamps it would remove: `min(stampPenalty, stamps)`, so 0 with no stamps. */
  stampsLost: number;
  /** Whole euros (`callHome.price`). */
  price: number;
  /** `daysUsed + days`: days used once home. */
  daysUsedAfter: number;
}

/** A shift as the Map, the city-day card and the quiz show it (FR-15). */
export interface ShiftStatus {
  /** Exactly what `apply(answerQuestion)` accepts with a valid choice. */
  available: boolean;
  /** Why no question can be answered; `null` when one can. */
  reason: ReasonCode | null;
  /** A shift has started and not all its questions are answered. */
  open: boolean;
  /** Questions answered in the open shift; 0 when none is open. */
  answeredInShift: number;
  /** Questions not yet asked here; 0 where there is no work. */
  questionsLeft: number;
  questionsPerShift: number;
  /** Whole euros per correct answer. */
  payPerCorrect: number;
  /** `questionsPerShift × payPerCorrect`. */
  maxPay: number;
  /**
   * Days used once the shift is worked: today's when it is open (the day is
   * already counted), `daysUsed + daysPerShift` when one can start, `null`
   * when no shift is available (as `cityDayPlan`).
   */
  daysUsedAfter: number | null;
  /** Starting the shift leaves home out of reach; never blocks. */
  homeUnreachable: boolean;
}

/** A question as the quiz screen shows it, without the answer (AD-3). */
export interface QuestionView {
  id: string;
  prompt: string;
  options: [string, string, string, string];
  topic: string | null;
  sightId: string | null;
  /**
   * The picture shown with the question: the quiz drawing it names, or for a
   * sight question its sight's polaroid. `null` when it has neither (D1).
   */
  picture: { image: string; imageAlt: string } | null;
  /** 1-based position in the shift. */
  number: number;
}

/** The stored answer, as the quiz screen shows it after the player picks. */
export interface AnswerView {
  questionId: string;
  choice: number;
  correct: boolean;
  correctOption: number;
  explanation: string | null;
}

/** What the Map opens by itself when the player cannot go on (5.3). */
export type StuckPrompt = "callHome" | null;

/**
 * The rank title on the summary of a journey that reaches the goal (FR-25,
 * Story 5.3): `tourist` at the goal, `globetrotter` above it, `worldbound`
 * from `config.worldboundStamps` (7 in the real content, #148).
 */
export type RankTitle = "tourist" | "globetrotter" | "worldbound";

/**
 * What a shift's pay brought within reach, for the Shift result (Story 5.3,
 * EXPERIENCE → work.unlock). `reached`: the cheapest fare from here that the
 * pay made affordable. Otherwise the cheapest fare still above money, with
 * `gap` the euros still missing (0 when `reached`).
 */
export interface ShiftUnlock {
  target: PlaceId;
  /** Whole euros: the fare. */
  price: number;
  reached: boolean;
  /** Whole euros still missing; 0 when `reached`. */
  gap: number;
}
