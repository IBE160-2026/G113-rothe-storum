// Read-only queries for the UI (AD-3). They share their checks with `apply`,
// so what the UI shows as available is exactly what `apply` accepts.
import { apply, spendCityDay, travel, workShift } from "./apply";
import {
  callHomeFits,
  callHomeOffered,
  callHomeStampsLost,
  checkCallHome,
} from "./callHome";
import { checkCityDay, destinationAt, stayPrice } from "./cityDay";
import { checkTravel, homeUnreachableAfter } from "./travel";
import {
  checkShift,
  correctAnswers,
  questionsUsedAt,
  sequenceAt,
} from "./work";
import type {
  AnswerFeedback,
  CallHomeStatus,
  CityDayPlan,
  CityDayStatus,
  Content,
  GameState,
  PlaceId,
  Question,
  RouteView,
  ShiftResult,
  ShiftStatus,
  Sight,
  SightPlanView,
  TransportMode,
  TravelOption,
  TravelPreview,
} from "./types";

// Re-exported so callers keep one entry point for queries (#38).
export { daysRemaining, daysTotal } from "./days";

/**
 * Every route from the current position, in content order, with each mode's
 * price, days, arrival day, availability, reason and home warning (FR-4, FR-9).
 */
export function routesFrom(state: GameState, content: Content): RouteView[] {
  const views: RouteView[] = [];
  for (const { between, modes } of content.routes) {
    const [a, b] = between;
    const to = a === state.position ? b : b === state.position ? a : undefined;
    if (to === undefined) continue;
    const options = modes.map(({ mode, price, days }): TravelOption => {
      const check = checkTravel(state, to, mode, content);
      return {
        mode,
        price,
        days,
        arrivalDay: state.daysUsed + days,
        available: check.ok,
        reason: check.ok ? null : check.reason,
        // Warning rows and unavailable rows are exclusive (EXPERIENCE → Option row).
        homeUnreachable:
          check.ok && homeUnreachableAfter(state, to, days, content),
      };
    });
    views.push({ to, options });
  }
  return views;
}

const priceOf = (sights: readonly Sight[]) =>
  sights.reduce((sum, s) => sum + s.price, 0);

/**
 * Whether a city day can be spent here, what the stay costs, and whether home
 * is out of reach after it (FR-8). The same check as
 * `apply(spendCityDay({ sightIds: [] }))` (AD-3). The warning is the same rule
 * as for travel (FR-4): a city day is 1 day at the current position, whatever
 * the sights, so it does not depend on the draft.
 */
export function cityDayStatus(
  state: GameState,
  content: Content,
): CityDayStatus {
  const check = checkCityDay(state, [], content);
  const destination = destinationAt(state, content);
  return {
    available: check.ok,
    reason: check.ok ? null : check.reason,
    stayPrice:
      destination === undefined ? null : stayPrice(destination, content),
    // Warning and unavailable are exclusive, as for travel options.
    homeUnreachable:
      check.ok && homeUnreachableAfter(state, state.position, 1, content),
  };
}

/**
 * The whole city-day draft for the City day screen (FR-8, FR-10, FR-21): the
 * stay, the running total, money after, days used after (#92), the
 * whole-draft check (exactly what `apply(spendCityDay({ sightIds }))`
 * decides) and each sight of this
 * destination in content order. A sight is available when the check accepts
 * the other valid selected sights plus this one (AD-3). Never throws, even
 * when `sightIds` is not an array of strings.
 */
export function cityDayPlan(
  state: GameState,
  sightIds: readonly string[],
  content: Content,
): CityDayPlan {
  const check = checkCityDay(state, sightIds, content);
  const ok = check.ok;
  const reason = check.ok ? null : check.reason;
  const destination = destinationAt(state, content);
  if (destination === undefined) {
    return {
      ok,
      reason,
      stay: null,
      total: null,
      moneyAfter: null,
      daysUsedAfter: null,
      sights: [],
    };
  }
  const draft: unknown = sightIds;
  const selected = new Set<string>(
    Array.isArray(draft) && draft.every((id) => typeof id === "string")
      ? (draft as string[])
      : [],
  );
  const inAlbum = new Set(state.album.map((entry) => entry.id));
  const here = content.sights.filter((s) => s.destId === destination.id);
  // Σ set: distinct selected sights of this destination not in the album.
  const counted = here.filter((s) => selected.has(s.id) && !inAlbum.has(s.id));
  const stay = stayPrice(destination, content);
  const total = stay + priceOf(counted);
  const sights = here.map((sight): SightPlanView => {
    const others = counted.filter((s) => s.id !== sight.id);
    const own = checkCityDay(
      state,
      [...others.map((s) => s.id), sight.id],
      content,
    );
    return {
      id: sight.id,
      inAlbum: inAlbum.has(sight.id),
      selected: selected.has(sight.id),
      available: own.ok,
      reason: own.ok ? null : own.reason,
      moneyLeft: state.money - stay - priceOf(others),
    };
  });
  // #92: the day after comes from apply, so the UI never adds it (AD-3), and
  // a rule change (e.g. FR-23 night departures) needs no UI change. A plan
  // that is not ok keeps today's day, as travelPreview does for a rejected trip.
  let daysUsedAfter = state.daysUsed;
  if (ok) {
    const result = apply(
      state,
      spendCityDay({ sightIds: [...sightIds] }),
      content,
    );
    if (result.ok) daysUsedAfter = result.state.daysUsed;
  }
  return {
    ok,
    reason,
    stay,
    total,
    moneyAfter: state.money - total,
    daysUsedAfter,
    sights,
  };
}

/**
 * Whether call home is offered, whether it fits, and what it costs, so the UI
 * can show the cost before the player confirms (FR-12). `available` and
 * `reason` are the same check as `apply(callHome())` (AD-3).
 */
export function callHomeStatus(
  state: GameState,
  content: Content,
): CallHomeStatus {
  const check = checkCallHome(state, content);
  const { days, price } = content.config.callHome;
  return {
    offered: state.outcome === null && callHomeOffered(state, content),
    fits: callHomeFits(state, content),
    available: check.ok,
    reason: check.ok ? null : check.reason,
    days,
    stampsLost: callHomeStampsLost(state, content),
    price,
    daysUsedAfter: state.daysUsed + days,
  };
}

/**
 * One trip as it would turn out before the player confirms it: money, days
 * and stamps after it, and the outcome if it ends the journey (FR-6, FR-7,
 * #71). It runs `apply(travel({ to, mode }))` on the state and reads the
 * result, so it is exactly what `apply` decides, including the end rules and
 * Decision N (AD-3). A rejected trip gives the current values and no outcome.
 */
export function travelPreview(
  state: GameState,
  to: PlaceId,
  mode: TransportMode,
  content: Content,
): TravelPreview {
  const result = apply(state, travel({ to, mode }), content);
  const after = result.ok ? result.state : state;
  return {
    ok: result.ok,
    reason: result.ok ? null : result.reason,
    moneyAfter: after.money,
    daysUsedAfter: after.daysUsed,
    stampsAfter: after.stamps.length,
    outcome: result.ok ? after.outcome : null,
    failReason: result.ok ? after.failReason : null,
  };
}

/**
 * Whether a shift can be worked here, what it can pay and how many questions
 * are left (FR-15, FR-16). `available` and `reason` are the same check as
 * `apply(workShift)` (AD-3). The values are 0 where there is no work.
 */
export function shiftStatus(state: GameState, content: Content): ShiftStatus {
  const check = checkShift(state, content);
  const sequence = sequenceAt(state, content);
  const work = sequence === undefined ? undefined : content.config.work;
  const questionsPerShift = work?.questionsPerShift ?? 0;
  const payPerCorrect = work?.payPerCorrect ?? 0;
  const daysPerShift = work?.daysPerShift ?? 0;
  return {
    available: check.ok,
    reason: check.ok ? null : check.reason,
    questionsLeft:
      sequence === undefined
        ? 0
        : Math.max(0, sequence.questions.length - questionsUsedAt(state)),
    questionsPerShift,
    payPerCorrect,
    maxPay: questionsPerShift * payPerCorrect,
    daysUsedAfter: state.daysUsed + daysPerShift,
    // Warning and unavailable are exclusive, as for travel and city days.
    homeUnreachable:
      check.ok &&
      homeUnreachableAfter(state, state.position, daysPerShift, content),
  };
}

/** The next shift's questions in order; `[]` when no shift is available. */
export function shiftQuestions(state: GameState, content: Content): Question[] {
  const check = checkShift(state, content);
  return check.ok ? check.questions : [];
}

/**
 * Whether `choice` is the correct option of the shift's question at `index`,
 * and which option is correct, so the quiz screen shows the answer after each
 * question without checking it itself (FR-15, AD-3). It reads the same
 * questions `apply(workShift)` uses. `undefined` when no shift is available
 * or `index` is outside the shift.
 */
export function answerFeedback(
  state: GameState,
  content: Content,
  index: number,
  choice: number,
): AnswerFeedback | undefined {
  const question = shiftQuestions(state, content)[index];
  if (question === undefined) return undefined;
  return {
    correct: question.correct === choice,
    correctOption: question.correct,
  };
}

/**
 * A shift as it would turn out with these answers, before it is applied: the
 * pay, money and days after, and the outcome if it ends the journey. It runs
 * `apply(workShift({ answers }))` and reads the result, so it is exactly what
 * `apply` decides, including the end rules (AD-3), like `travelPreview`.
 */
export function shiftResult(
  state: GameState,
  answers: readonly number[],
  content: Content,
): ShiftResult {
  const result = apply(state, workShift({ answers: [...answers] }), content);
  const after = result.ok ? result.state : state;
  const check = checkShift(state, content);
  const correct =
    result.ok && check.ok ? (correctAnswers(check.questions, answers) ?? 0) : 0;
  return {
    ok: result.ok,
    reason: result.ok ? null : result.reason,
    correct,
    pay: after.money - state.money,
    moneyAfter: after.money,
    daysUsedAfter: after.daysUsed,
    outcome: result.ok ? after.outcome : null,
    failReason: result.ok ? after.failReason : null,
  };
}
