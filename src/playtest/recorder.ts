// Story 4.6: the recorder (spec-4-6 → The record). `diffEvents` is pure: it
// compares two journey states and says what happened between them. The hook
// watches `useJourney().state` and needs no change to the store or the rules.
// It never reads `travellerName` (AC 4).
import { useEffect, useRef } from "react";
import { useContent } from "../app/content";
import { useJourney, type JourneyState } from "../app/store";
import type { Content, GameState } from "../rules/types";
import type { PlaytestEvent, PlaytestResult } from "./record";

/** An event before it gets its time (`t`). */
type WithoutTime<E> = E extends unknown ? Omit<E, "t"> : never;
export type RecordedEvent = WithoutTime<PlaytestEvent>;

export interface JourneyDiff {
  /** A journey started between the two states. */
  started: boolean;
  events: RecordedEvent[];
  /** Set when the journey ended between the two states. */
  ended: PlaytestResult | null;
}

/**
 * The mode of a leg: the option on the route between `from` and `to` whose
 * price and days match the change in money and days. The pairs are unique
 * within each route (a test guards this) but not across routes, so the route
 * is found first.
 */
export function legMode(
  from: string,
  to: string,
  price: number,
  days: number,
  content: Content,
): "plane" | "train" | "bus" | "unknown" {
  const route = content.routes.find(
    ({ between: [a, b] }) =>
      (a === from && b === to) || (a === to && b === from),
  );
  const option = route?.modes.find((m) => m.price === price && m.days === days);
  return option?.mode ?? "unknown";
}

function resultOf(game: GameState): PlaytestResult {
  return {
    outcome: game.outcome ?? "failed",
    ...(game.failReason ? { failReason: game.failReason } : {}),
    stamps: game.stamps.length,
    daysUsed: game.daysUsed,
    moneyLeft: game.money,
  };
}

/** What happened between two journey states. */
export function diffEvents(
  prev: JourneyState,
  next: JourneyState,
  content: Content,
): JourneyDiff {
  const events: RecordedEvent[] = [];
  const before = prev.game;
  const after = next.game;
  // A new game object with no outcome after no game, or after an ended one.
  const started =
    after !== null &&
    after !== before &&
    after.outcome === null &&
    (before === null || before.outcome !== null);

  if (after !== null && before !== null && !started && after !== before) {
    if (after.calledHome && !before.calledHome) {
      events.push({ type: "callHome" });
    } else if (after.position !== before.position) {
      const price = before.money - after.money;
      const days = after.daysUsed - before.daysUsed;
      events.push({
        type: "leg",
        from: before.position,
        to: after.position,
        mode: legMode(before.position, after.position, price, days, content),
        price,
        days,
      });
    } else if (after.daysUsed > before.daysUsed) {
      events.push({
        type: "cityDay",
        at: after.position,
        sights: Math.max(0, after.album.length - before.album.length),
      });
    }
  }

  if (next.rejection !== null && next.rejection !== prev.rejection) {
    events.push({ type: "rejected", code: next.rejection.reason });
  }

  const ended =
    after !== null &&
    after.outcome !== null &&
    (before === null || before.outcome === null || started)
      ? resultOf(after)
      : null;

  return { started, events, ended };
}

/**
 * Calls `onDiff` after every change of the journey state that recorded
 * something. Must sit inside JourneyProvider.
 */
export function useJourneyRecorder(onDiff: (diff: JourneyDiff) => void) {
  const { state } = useJourney();
  const content = useContent();
  const prev = useRef<JourneyState>(state);
  const callback = useRef(onDiff);

  useEffect(() => {
    callback.current = onDiff;
  });

  useEffect(() => {
    if (prev.current === state) return;
    const diff = diffEvents(prev.current, state, content);
    prev.current = state;
    if (diff.started || diff.events.length > 0 || diff.ended) {
      callback.current(diff);
    }
  }, [state, content]);
}
