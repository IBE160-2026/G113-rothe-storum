// Read-only queries for the UI (AD-3). They share their checks with `apply`,
// so what the UI shows as available is exactly what `apply` accepts.
import { apply, spendCityDay, travel } from "./apply";
import {
  callHomeFits,
  callHomeOffered,
  callHomeStampsLost,
  checkCallHome,
} from "./callHome";
import { checkCityDay, destinationAt, stayPrice } from "./cityDay";
import { checkTravel, homeUnreachableAfter } from "./travel";
import { daysTotal } from "./days";
import { checkShift, questionsUsedAt, sequenceAt, shiftOpen } from "./work";
import type {
  AnswerView,
  CallHomeStatus,
  CityDayPlan,
  CityDayStatus,
  Content,
  GameState,
  PlaceId,
  QuestionView,
  RankTitle,
  RouteView,
  ShiftStatus,
  ShiftUnlock,
  StuckPrompt,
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
 * Whether the next Work question can be answered here, whether a shift is
 * open, what it can pay and how many questions are left (FR-15, FR-16).
 * `available` and `reason` are the same check as `apply(answerQuestion)`
 * (AD-3). The values are 0 where there is no work.
 */
export function shiftStatus(state: GameState, content: Content): ShiftStatus {
  const check = checkShift(state, content);
  const sequence = sequenceAt(state, content);
  const { questionsPerShift, payPerCorrect, daysPerShift } =
    content.config.work;
  const hasWork = sequence !== undefined;
  const open = state.outcome === null && hasWork && shiftOpen(state, content);
  const starts = check.ok && check.opensShift;
  return {
    available: check.ok,
    reason: check.ok ? null : check.reason,
    open,
    answeredInShift: open ? questionsUsedAt(state) % questionsPerShift : 0,
    questionsLeft: hasWork
      ? Math.max(0, sequence.questions.length - questionsUsedAt(state))
      : 0,
    questionsPerShift: hasWork ? questionsPerShift : 0,
    payPerCorrect: hasWork ? payPerCorrect : 0,
    maxPay: hasWork ? questionsPerShift * payPerCorrect : 0,
    daysUsedAfter: open
      ? state.daysUsed
      : starts
        ? state.daysUsed + daysPerShift
        : null,
    // Warning and unavailable are exclusive, as for travel and city days.
    homeUnreachable:
      starts &&
      homeUnreachableAfter(state, state.position, daysPerShift, content),
  };
}

/**
 * The question the next `answerQuestion` answers, without its answer, so the
 * quiz screen never knows it before the answer is stored (AD-3). `null` when
 * no question can be answered here.
 */
export function nextQuestion(
  state: GameState,
  content: Content,
): QuestionView | null {
  const check = checkShift(state, content);
  if (!check.ok) return null;
  const { id, prompt, options, topic, sightId, picture } = check.question;
  const shown =
    sightId !== undefined
      ? content.sights.find((s) => s.id === sightId)
      : sequenceAt(state, content)?.pictures.find((p) => p.id === picture);
  return {
    id,
    prompt,
    options: [...options],
    topic: topic ?? null,
    sightId: sightId ?? null,
    picture:
      shown === undefined
        ? null
        : { image: shown.image, imageAlt: shown.imageAlt },
    number: (check.index % content.config.work.questionsPerShift) + 1,
  };
}

/**
 * The stored answer to the most recent question here: whether it was right,
 * the correct option and the explanation, for the quiz screen after the
 * player picks (FR-15). `null` when the last action was not an answer.
 */
export function lastAnswer(
  state: GameState,
  content: Content,
): AnswerView | null {
  const stored = state.lastAnswer;
  if (stored === undefined || stored.at !== state.position) return null;
  const question = sequenceAt(state, content)?.questions[stored.question];
  if (question === undefined) return null;
  return {
    questionId: question.id,
    choice: stored.choice,
    correct: question.correct === stored.choice,
    correctOption: question.correct,
    explanation: question.explanation ?? null,
  };
}

/**
 * What the Map opens by itself when the player cannot go on: call home only
 * when it is offered and no Work question can be answered here, so a player
 * who can work is not pushed home (UJ-3, Decision P). `null` otherwise.
 */
export function stuckPrompt(state: GameState, content: Content): StuckPrompt {
  if (state.outcome !== null) return null;
  if (!callHomeOffered(state, content)) return null;
  return checkShift(state, content).ok ? null : "callHome";
}

/**
 * The rank title of a journey that reached the goal (FR-25, Decision U):
 * `config.worldboundStamps` or more (default: every destination) →
 * `worldbound`, more stamps than the goal → `globetrotter`, otherwise
 * `tourist`. `null` for every other outcome, including call home and a
 * journey still running. The thresholds come from content, never new
 * constants. #148: at €24 a shift no journey can bring 8 stamps home, so the
 * real content sets the threshold to 7.
 * A label only: it changes nothing in the journey.
 */
export function rankTitle(
  state: GameState,
  content: Content,
): RankTitle | null {
  if (state.outcome !== "goalReached") return null;
  const stamps = state.stamps.length;
  const worldbound =
    content.config.worldboundStamps ?? content.destinations.length;
  if (stamps >= worldbound) return "worldbound";
  if (stamps > content.config.goalStamps) return "globetrotter";
  return "tourist";
}

/**
 * What the money earned since `moneyBefore` brought within reach from here,
 * for the Shift result (Story 5.3, EXPERIENCE → work.unlock). Among the fares
 * of every route from the current position to a destination not stamped yet
 * that still fit the days left (arriving by the last day) and keep home
 * within reach after the trip, the cheapest priced above `moneyBefore` and
 * within today's money is `reached`; when there is none, the cheapest still
 * above today's money gives the `gap`. Ties keep content order. `null` when
 * no fare is above `moneyBefore`, or once the journey has ended.
 */
export function shiftUnlock(
  state: GameState,
  content: Content,
  moneyBefore: number,
): ShiftUnlock | null {
  if (state.outcome !== null) return null;
  const total = daysTotal(state, content);
  const fares = routesFrom(state, content)
    .flatMap((route) =>
      route.options.map((option) => ({ target: route.to, ...option })),
    )
    .filter(
      (fare) =>
        fare.arrivalDay <= total &&
        fare.price > moneyBefore &&
        // Only destinations not stamped yet, and never a trip after which
        // home is out of reach (Christian, 2026-12-09, review #7/#8).
        content.destinations.some((d) => d.id === fare.target) &&
        !state.stamps.some((s) => s.id === fare.target) &&
        !homeUnreachableAfter(state, fare.target, fare.days, content),
    );
  const cheapest = (list: typeof fares) =>
    list.reduce<(typeof fares)[number] | undefined>(
      (best, fare) =>
        best === undefined || fare.price < best.price ? fare : best,
      undefined,
    );
  const reached = cheapest(fares.filter((f) => f.price <= state.money));
  if (reached !== undefined) {
    return {
      target: reached.target,
      price: reached.price,
      reached: true,
      gap: 0,
    };
  }
  const next = cheapest(fares.filter((f) => f.price > state.money));
  if (next === undefined) return null;
  return {
    target: next.target,
    price: next.price,
    reached: false,
    gap: next.price - state.money,
  };
}
