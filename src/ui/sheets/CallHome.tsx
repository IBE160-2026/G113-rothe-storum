// Call home content (Story 3.2, FR-12; EXPERIENCE → Call home sheet, Copy →
// call, call.noStamps; DESIGN → Call home sheet; mockup CH1b). Shared by the
// Call home sheet (opened by itself or from the city-day card) and the route
// sheet, which swaps its content to this one (spec-3-2, D1), as it does for
// Travel home.
// Cost first, then the confirm: the cost sentence, "Calling home ends your
// journey without the goal." (Decision N), and a cost block with the day
// before and after, the stamps before and after with the stamp that goes,
// and "Fly home to Bergen". Every number comes from callHomeStatus() and the
// game state (AD-3): `days`, `stampsLost`, `daysUsedAfter`, the last stamp.
// With 0 stamps the no-stamp copy shows and no slot row is drawn. The slot
// that empties is a static dashed ring around the faded stamp; no animation.
// Goal-action confirm: "Call home" is the primary, "Not now" the secondary.
import type { Ref } from "react";
import type { CallHomeStatus } from "../../rules/types";
import { Icon } from "../components/Icon";
import { Stamp, StampSlot } from "../components/Stamp";
import { ToArrow } from "../components/ToArrow";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import controls from "../styles/controls.module.css";
import styles from "./CallHome.module.css";

/** One earned stamp, resolved from the content for display. */
export interface StampView {
  id: string;
  name: string;
  code: string;
  angle: number;
}

interface Props {
  /** callHomeStatus(state, content). */
  status: CallHomeStatus;
  daysUsed: number;
  daysTotal: number;
  /** The stamps earned, in order; the last one is the most recent. */
  stamps: readonly StampView[];
  goalStamps: number;
  homeName: string;
  /** Current money, for an unavailable reason. */
  money: number;
  titleId: string;
  titleRef: Ref<HTMLHeadingElement>;
  onConfirm: () => void;
  onNotNow: () => void;
}

export function CallHome({
  status,
  daysUsed,
  daysTotal,
  stamps,
  goalStamps,
  homeName,
  money,
  titleId,
  titleRef,
  onConfirm,
  onNotNow,
}: Props) {
  const n = stamps.length;
  const lost = status.stampsLost;
  const last = stamps[n - 1];
  const hasStamp = lost > 0 && last !== undefined;
  const slots = Math.max(goalStamps, n);
  const reasonId = `${titleId}-reason`;
  const reason = status.available
    ? null
    : copy.call.unavailable(status.reason, money);

  return (
    <>
      <h2 id={titleId} ref={titleRef} tabIndex={-1} className={styles.title}>
        <Icon name="phone" size={24} className={styles.icon} />
        {copy.call.title}
      </h2>
      {hasStamp ? (
        <p className={styles.lede}>
          {copy.call.costLead} <b>{copy.call.costStrong(status.days, lost)}</b>.{" "}
          {copy.call.costTail}
        </p>
      ) : (
        <p className={styles.lede}>{copy.call.noStamps.cost(status.days)}</p>
      )}
      <p className={styles.ends}>{copy.call.endsWithoutGoal}</p>

      <div className={styles.cost}>
        <p className={styles.row} data-row="day">
          <Icon name="calendar" size={19} className={styles.icon} />
          <span>
            <span className={styles.from}>
              {copy.call.day(dayLabel(daysUsed, daysTotal))}
            </span>{" "}
            <ToArrow /> <b>{dayLabel(status.daysUsedAfter, daysTotal)}</b>
          </span>
        </p>
        <div className={`${styles.row} ${styles.stack}`} data-row="stamps">
          <Icon name="stamp" size={19} className={styles.icon} />
          {hasStamp ? (
            <span className={styles.text}>
              <span className={styles.from}>{copy.call.stamps(n)}</span>{" "}
              <ToArrow /> <b>{n - lost}</b> {copy.call.removed(last.name)}
            </span>
          ) : (
            <span className={styles.text}>{copy.call.noStamps.stamps}</span>
          )}
          {hasStamp && (
            <div className={styles.slots}>
              <span className={styles.slotRow} aria-hidden="true">
                {Array.from({ length: slots }, (_, i) => {
                  const stamp = stamps[i];
                  if (stamp === undefined) {
                    return <StampSlot key={i} numeral={i + 1} size={30} />;
                  }
                  const goes = i >= n - lost;
                  return (
                    <span
                      key={stamp.id}
                      className={goes ? styles.out : styles.kept}
                      data-removed={goes ? "true" : undefined}
                    >
                      <Stamp
                        code={stamp.code}
                        label=""
                        size={goes ? 26 : 30}
                        angle={stamp.angle}
                      />
                    </span>
                  );
                })}
              </span>
              <span className={styles.cap}>
                {copy.call.slot(n)} <b>{copy.call.empties}</b>
              </span>
            </div>
          )}
        </div>
        <p className={styles.row} data-row="home">
          <Icon name="home" size={19} className={styles.icon} />
          <span>
            {copy.call.flyHome} <b>{homeName}</b>
          </span>
        </p>
      </div>

      <div className={styles.pair}>
        <button type="button" className={styles.secondary} onClick={onNotNow}>
          {copy.call.notNow}
        </button>
        <button
          type="button"
          className={controls.primary}
          aria-disabled={!status.available || undefined}
          aria-describedby={reason ? reasonId : undefined}
          onClick={() => {
            if (status.available) onConfirm();
          }}
        >
          <Icon name="phone" size={18} className={styles.primaryIcon} />
          {copy.call.primary}
        </button>
      </div>
      {reason && (
        <p id={reasonId} className={styles.reason}>
          {reason}
        </p>
      )}
    </>
  );
}
