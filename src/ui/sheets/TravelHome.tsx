// Travel home content (FR-7; EXPERIENCE → Travel home sheet, Copy → home;
// DESIGN → Travel home sheet). It swaps into the Route sheet when the player
// continues on a route to Bergen; "Not now" goes back one step to the route
// content with nothing changed, and the primary commits the trip.
// Answer first: the goal line comes from travelPreview()'s outcome (#71),
// then the numbers (stamps, money and day before/after from the preview),
// then "Your journey ends when you land." Nothing here computes a rule
// (AD-3): the stamp count is the game state, the rest is the preview.
import type { Ref } from "react";
import type { TravelOption, TravelPreview } from "../../rules/types";
import { Icon } from "../components/Icon";
import { copy } from "../copy";
import controls from "../styles/controls.module.css";
import styles from "./RouteSheet.module.css";

interface Props {
  option: TravelOption;
  /** travelPreview() for this option. */
  preview: TravelPreview;
  fromName: string;
  stamps: number;
  goalStamps: number;
  money: number;
  daysUsed: number;
  daysTotal: number;
  titleId: string;
  titleRef: Ref<HTMLHeadingElement>;
  onConfirm: () => void;
  onNotNow: () => void;
}

export function TravelHome({
  option,
  preview,
  fromName,
  stamps,
  goalStamps,
  money,
  daysUsed,
  daysTotal,
  titleId,
  titleRef,
  onConfirm,
  onNotNow,
}: Props) {
  const verb = copy.home.verb[option.mode];
  const reached = preview.outcome === "goalReached";
  // `{day}` format rule: min(daysUsed + 1, N), never "Day 31".
  const dayBefore = Math.min(daysUsed + 1, daysTotal);
  const dayAfter = Math.min(preview.daysUsedAfter + 1, daysTotal);
  return (
    <>
      <p className={styles.status}>
        <Icon name={option.mode} size={16} className={styles.modeIcon} />{" "}
        {copy.home.routeLine(fromName, option.mode, option.price, option.days)}
      </p>
      <h2 id={titleId} ref={titleRef} tabIndex={-1} className={styles.title}>
        {copy.home.title(option.mode, verb)}
      </h2>
      <p
        className={`${styles.goal} ${reached ? styles.goalOk : styles.goalNo}`}
      >
        <Icon name={reached ? "check" : "open"} size={20} />
        {reached
          ? copy.home.goalReached
          : copy.home.goalNotReached(preview.stampsAfter, goalStamps)}
      </p>
      <p className={styles.stamps}>{copy.home.stamps(stamps, goalStamps)}</p>
      <div className={styles.beforeAfter}>
        <p
          className={styles.box}
          aria-label={copy.home.moneyAfter(money, preview.moneyAfter)}
        >
          <Icon name="coin" size={16} className={styles.modeIcon} />
          <span className={styles.from}>{copy.route.price(money)}</span>
          <span aria-hidden="true">→</span>
          <b>{copy.route.price(preview.moneyAfter)}</b>
        </p>
        <p
          className={styles.box}
          aria-label={copy.home.dayAfter(dayBefore, dayAfter, daysTotal)}
        >
          <Icon name="calendar" size={16} className={styles.modeIcon} />
          <span className={styles.from}>{copy.home.day(dayBefore)}</span>
          <span aria-hidden="true">→</span>
          <b>{copy.home.day(dayAfter)}</b>
          <span className={styles.from}>{copy.home.ofTotal(daysTotal)}</span>
        </p>
      </div>
      <p className={styles.ends}>{copy.home.ends}</p>
      <button type="button" className={controls.primary} onClick={onConfirm}>
        {copy.home.primary(verb, option.price)}
      </button>
      <button type="button" className={styles.secondary} onClick={onNotNow}>
        {copy.home.notNow}
      </button>
    </>
  );
}
