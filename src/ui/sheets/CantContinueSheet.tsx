// Can't-continue sheet (Story 3.2, FR-13; EXPERIENCE → Can't-continue sheet,
// Copy → end.stranded, end.outOfDays; DESIGN → Can't-continue sheet; mockup
// CH2). Shown by App, over the inert Map, when the rules have ended the
// journey away from home (`outcome` "failed" with its `failReason`); the UI
// never decides that the journey ended (AD-2).
// - Stranded: the eyebrow, the headline "Calling home takes 7 days — you
//   only have {left}.", "This journey can't be completed." and a day bar: one
//   solid cell per day left, an end rule at the last day, dashed cells for the
//   overflow, and the words "{over} too many". Left = daysRemaining(), over =
//   callHomeStatus().days − left (display only), last day = daysTotal().
// - Out of days: "You're out of days in {city}." and the same line, no bar.
// One primary, "See your journey", opens the Journey summary. It cannot be
// dismissed: no ×, the scrim does nothing, Esc does nothing. Back does
// nothing either: App's journey guard keeps the player here, as on the Map and
// the summary (#100, spec-gh-100). The sheet has no history entry of its own.
// Dialog: role="dialog", aria-modal, labelled by the headline, initial focus
// on the headline, Tab wraps inside (wrapTab).
import { useEffect, useId, useRef, type KeyboardEvent } from "react";
import { Icon } from "../components/Icon";
import { copy } from "../copy";
import controls from "../styles/controls.module.css";
import styles from "./CantContinueSheet.module.css";
import { wrapTab } from "./focusTrap";
import sheet from "./sheet.module.css";

export type CantContinue =
  | {
      reason: "stranded";
      /** callHomeStatus().days */
      callHomeDays: number;
      /** daysRemaining() */
      left: number;
      /** daysTotal(): the last day. */
      lastDay: number;
    }
  | { reason: "outOfDays"; city: string };

interface Props {
  end: CantContinue;
  onSeeJourney: () => void;
}

export function CantContinueSheet({ end, onSeeJourney }: Props) {
  const id = useId();
  const titleId = `${id}-title`;
  const sheetRef = useRef<HTMLDivElement>(null);
  const titleRef = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    titleRef.current?.focus();
  }, []);

  function onKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    // Esc does nothing here (EXPERIENCE → Back navigation): no close path.
    if (event.key === "Escape") {
      event.stopPropagation();
      event.preventDefault();
      return;
    }
    if (sheetRef.current) wrapTab(event, sheetRef.current, titleRef.current);
  }

  const stranded = end.reason === "stranded";

  return (
    <div className={sheet.layer}>
      {/* No onClick: the scrim does not close this sheet. */}
      <div className={sheet.scrim} aria-hidden="true" />
      <div
        ref={sheetRef}
        className={sheet.sheet}
        role="dialog"
        aria-modal="true"
        aria-labelledby={titleId}
        data-sheet="cant-continue"
        data-reason={end.reason}
        // EC5: focusable, so a click on its text keeps focus in the sheet,
        // and Esc and Tab still reach onKeyDown (as PolaroidSheet).
        tabIndex={-1}
        onKeyDown={onKeyDown}
      >
        {stranded && (
          <p className={styles.eyebrow}>{copy.end.stranded.eyebrow}</p>
        )}
        <h2 id={titleId} ref={titleRef} tabIndex={-1} className={styles.title}>
          <Icon
            name={stranded ? "phone" : "calendar"}
            size={24}
            className={styles.icon}
          />
          <span>
            {end.reason === "stranded"
              ? copy.end.stranded.headline(end.callHomeDays, end.left)
              : copy.end.outOfDays.headline(end.city)}
          </span>
        </h2>
        <p className={styles.lede}>{copy.end.cantComplete}</p>
        {end.reason === "stranded" && <DayBar {...end} />}
        <button
          type="button"
          className={controls.primary}
          onClick={onSeeJourney}
        >
          {copy.end.seeJourney}
        </button>
      </div>
    </div>
  );
}

function DayBar({
  callHomeDays,
  left,
  lastDay,
}: {
  callHomeDays: number;
  left: number;
  lastDay: number;
}) {
  const t = copy.end.stranded;
  const daysLeft = Math.max(left, 0);
  const over = callHomeDays - daysLeft;
  const first = lastDay - daysLeft + 1;
  const label =
    daysLeft > 1
      ? t.barLabel(first, lastDay, callHomeDays, over)
      : daysLeft === 1
        ? t.barLabelOne(lastDay, callHomeDays, over)
        : t.barLabelNone(callHomeDays);
  return (
    <div className={styles.bar} role="img" aria-label={label}>
      <div className={styles.labels} aria-hidden="true">
        <span>
          {t.daysLeft} <b>{daysLeft}</b>
        </span>
        <span>
          {t.needs} <b>{callHomeDays}</b>
        </span>
      </div>
      <div className={styles.cells} aria-hidden="true">
        {Array.from({ length: daysLeft }, (_, i) => (
          <i key={`in-${i}`} className={styles.in} data-cell="left">
            {first + i}
          </i>
        ))}
        <span className={styles.end} data-cell="end" />
        {Array.from({ length: over }, (_, i) => (
          <i key={`over-${i}`} className={styles.over} data-cell="over">
            {t.overCell(i + 1)}
          </i>
        ))}
      </div>
      <div className={styles.labels} aria-hidden="true">
        <span>
          {t.lastDayLead(lastDay)} <b>{t.lastDay}</b>
        </span>
        <span>{t.tooMany(over)}</span>
      </div>
    </div>
  );
}
