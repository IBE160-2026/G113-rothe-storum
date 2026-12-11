// Shift result (Story 5.3; FR-15, FR-16; EXPERIENCE → Shift result, Copy →
// work, work.unlock, work.left; DESIGN → Shift result: the Day complete
// layout without a stamp). Shown after the shift's last answer. The chips
// catch up here: the rules paid each answer and added the day at the first
// (spec-5-1 R3), so the money and day before are the presentational
// snapshot taken at "Start a shift" (`run`) and the values after are the
// game state. What the pay unlocked is `shiftUnlock()`, the work left
// `shiftStatus()` (AD-3).
// - "{n} of 5 correct · +€X", money and day before → after, the unlock line
//   (solid with a check when a fare came within reach, dashed otherwise),
//   and "Work left in {city}: …" or the reason there is no more.
// - A resumed shift (Design Notes) has no earlier answers: "Shift complete ·
//   {city}" and the values after only.
// - "Back to the map", Esc and browser Back go to the Map (App).
import { useEffect, useRef } from "react";
import { useContent } from "../../app/content";
import {
  daysRemaining,
  daysTotal,
  shiftStatus,
  shiftUnlock,
} from "../../rules/queries";
import type { GameState } from "../../rules/types";
import { Icon } from "../components/Icon";
import { ProgressDots } from "../components/ProgressDots";
import { StatusBar } from "../components/StatusBar";
import { ToArrow } from "../components/ToArrow";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import controls from "../styles/controls.module.css";
import { workReason } from "../workReason";
import styles from "./DayCompleteScreen.module.css";
import own from "./ShiftResultScreen.module.css";
import { dotStates, type ShiftRun } from "./shiftRun";

interface Props {
  game: GameState;
  run: ShiftRun;
  /** "Back to the map". */
  onDone: () => void;
}

/**
 * "A good day's work." shows from this many right answers (Christian,
 * 2026-12-09, review #10): below it, and on a resumed shift whose count is
 * unknown, the line is left out rather than read as sarcasm.
 */
const GOOD_DAY_MIN_RIGHT = 3;

export function ShiftResultScreen({ game, run, onDone }: Props) {
  const content = useContent();
  const headingRef = useRef<HTMLHeadingElement>(null);
  const onDoneRef = useRef(onDone);
  useDocumentTitle(copy.titles.shiftResult);

  useEffect(() => {
    onDoneRef.current = onDone;
  });

  useEffect(() => {
    headingRef.current?.focus();
    // Esc acts as Back: to the Map (EXPERIENCE → Back navigation).
    function onKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") onDoneRef.current();
    }
    document.addEventListener("keydown", onKeyDown);
    return () => document.removeEventListener("keydown", onKeyDown);
  }, []);

  const names = new Map<string, string>([
    [content.home.id, content.home.name],
    ...content.destinations.map((d): [string, string] => [d.id, d.name]),
  ]);
  const city = names.get(game.position) ?? game.position;
  const status = shiftStatus(game, content);
  const total = daysTotal(game, content);
  const perShift = content.config.work.questionsPerShift;
  const pay = game.money - run.moneyBefore;
  const right = run.results.filter((r) => r === true).length;
  const unlock = shiftUnlock(game, content, run.moneyBefore);
  const ended = game.outcome !== null;
  const answeredHere = game.questionsUsed?.[game.position] ?? 0;
  const workLeft = ended
    ? null
    : status.available
      ? copy.work.left(
          city,
          status.questionsLeft,
          Math.floor(status.questionsLeft / perShift),
        )
      : workReason(status, city, answeredHere);
  const dayBefore = dayLabel(run.daysUsedBefore, total);
  const dayAfter = dayLabel(game.daysUsed, total);

  return (
    <main className={styles.screen}>
      <StatusBar game={game} />

      <div className={styles.landed}>
        <ProgressDots
          states={dotStates(run.results, perShift, null)}
          size="large"
        />
        {!run.resumed && (
          <p className={styles.eyebrow}>{copy.work.complete(city)}</p>
        )}
        <h1 ref={headingRef} tabIndex={-1} className={styles.title}>
          {run.resumed
            ? copy.work.complete(city)
            : copy.work.result(right, perShift, pay)}
        </h1>
        {!run.resumed && right >= GOOD_DAY_MIN_RIGHT && (
          <p className={styles.lede}>{copy.work.goodDay}</p>
        )}
      </div>

      <dl className={styles.summary}>
        <div className={styles.row}>
          <dt>{copy.work.money}</dt>
          <dd>
            {run.resumed ? (
              copy.work.amount(game.money)
            ) : (
              <>
                {copy.work.amount(run.moneyBefore)} <ToArrow />{" "}
                {copy.work.amount(game.money)}
              </>
            )}
          </dd>
        </div>
        <div className={styles.row}>
          <dt>
            {copy.work.day}
            <small>
              {copy.dayComplete.daysLeft(daysRemaining(game, content))}
            </small>
          </dt>
          <dd>
            {run.resumed ? (
              copy.work.dayValue(dayAfter)
            ) : (
              <>
                {copy.work.dayValue(dayBefore)} <ToArrow /> {dayAfter}
              </>
            )}
          </dd>
        </div>
        <div className={styles.row}>
          <dt>
            {copy.work.stay}
            <small>{copy.work.noStay}</small>
          </dt>
          <dd>{copy.work.amount(0)}</dd>
        </div>
      </dl>

      {unlock !== null && (
        <p
          className={unlock.reached ? own.unlockReached : own.unlockGap}
          data-unlock={unlock.reached ? "reached" : "gap"}
        >
          <Icon name={unlock.reached ? "check" : "open"} size={18} />
          <span>
            {unlock.reached
              ? copy.work.unlock.reached(
                  names.get(unlock.target) ?? unlock.target,
                  unlock.price,
                )
              : copy.work.unlock.gap(
                  unlock.gap,
                  names.get(unlock.target) ?? unlock.target,
                )}
          </span>
        </p>
      )}

      {workLeft !== null && <p className={own.workLeft}>{workLeft}</p>}

      <div className={styles.foot}>
        <button type="button" className={controls.primary} onClick={onDone}>
          {copy.work.backToMap}
        </button>
      </div>
    </main>
  );
}
