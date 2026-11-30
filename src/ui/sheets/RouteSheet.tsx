// Route sheet (FR-4; EXPERIENCE → Route sheet, Option row; DESIGN → Route
// sheet, Option row). One row per mode from routesFrom(): price, days, arrival
// day, availability, reason and the home warning are shown exactly as the
// query returns them (AD-3); the UI only formats them.
// - Rows are native radios in one group (one Tab stop, arrow keys select).
// - Unavailable rows: block icon instead of the radio mark, disabled and
//   aria-disabled, reason in the accessible name.
// - Warning rows stay selectable, never block, and link the warning line with
//   aria-describedby; icon + text, never colour alone.
// - Dialog: role="dialog", aria-modal, labelled by the headline, initial focus
//   on the headline, Tab wraps inside (wrapTab, #49), Esc closes.
// Story 1.7: the primary commits the chosen mode through `onConfirm` (the
// screen dispatches `travel`). On a route to Bergen it reads "Continue" and
// swaps the content to Travel home (EXPERIENCE → Route sheet, Travel home
// sheet); "Not now" there swaps back with nothing changed. Esc, ×, scrim and
// Back close the whole sheet in either content. Focus goes to the headline of
// whichever content is shown.
// After #71: the money and day after the chosen trip come from
// travelPreview() (`previewOf`), shown as the consequence line under the
// primary and as the goal line and before/after boxes in Travel home.
// Without `onConfirm` the primary stays unavailable in both cases (#73
// review), so Travel home cannot be reached without a way to commit.
// Story 3.2 (FR-12): while call home is offered (`callHome` is set by the
// Map from callHomeStatus().offered), a "Call home" button replaces the
// primary; offered means no row fits (callHome.ts, callHomeOffered), so the
// route primary would never be usable. It swaps the content to Call home, as
// Travel home does, and "Not now" there swaps back (spec-3-2, D1: no second
// sheet over this one).
import { useEffect, useId, useRef, useState, type KeyboardEvent } from "react";
import type {
  CallHomeStatus,
  RouteView,
  TransportMode,
  TravelOption,
  TravelPreview,
} from "../../rules/types";
import { Icon } from "../components/Icon";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import controls from "../styles/controls.module.css";
import { CallHome, type StampView } from "./CallHome";
import { wrapTab } from "./focusTrap";
import styles from "./RouteSheet.module.css";
import { TravelHome } from "./TravelHome";

interface Props {
  route: RouteView;
  fromName: string;
  toName: string;
  toIsHome: boolean;
  toStamped: boolean;
  /** Current money, for the "you have" part of the reason. */
  money: number;
  /** Days used so far, for the before/after boxes. */
  daysUsed: number;
  /** The journey's total days (daysTotal), for the over-the-limit reason. */
  daysTotal: number;
  /** travelPreview() for a mode on this route (#71, AD-3). */
  previewOf: (mode: TransportMode) => TravelPreview;
  /** Stamps earned so far and the goal, for the Travel home content. */
  stamps: number;
  goalStamps: number;
  onRequestClose: () => void;
  /** Commits the trip. Without it the primary button stays unavailable. */
  onConfirm?: (mode: TransportMode) => void;
  /** Set only while call home is offered (Story 3.2). */
  callHome?: {
    status: CallHomeStatus;
    stamps: readonly StampView[];
    homeName: string;
    onConfirm: () => void;
  };
}

function reasonText(option: TravelOption, money: number, total: number) {
  switch (option.reason) {
    case "NOT_ENOUGH_MONEY":
      return copy.route.notEnoughMoney(money);
    case "NOT_ENOUGH_DAYS":
      return copy.route.notEnoughDays(option.arrivalDay, total);
    case null:
      return null;
    default:
      return copy.route.unavailable;
  }
}

export function RouteSheet({
  route,
  fromName,
  toName,
  toIsHome,
  toStamped,
  money,
  daysUsed,
  daysTotal,
  previewOf,
  stamps,
  goalStamps,
  onRequestClose,
  onConfirm,
  callHome,
}: Props) {
  const id = useId();
  const titleId = `${id}-title`;
  const sheetRef = useRef<HTMLDivElement>(null);
  const titleRef = useRef<HTMLHeadingElement>(null);
  const [selected, setSelected] = useState<TransportMode | null>(null);
  const [view, setView] = useState<"route" | "home" | "call">("route");
  const chosen = route.options.find((o) => o.mode === selected && o.available);
  const noneFits = route.options.every((o) => !o.available);
  const showHome = view === "home" && chosen !== undefined;
  const showCall = view === "call" && callHome !== undefined;

  useEffect(() => {
    titleRef.current?.focus();
  }, [showHome, showCall]);

  function onKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (event.key === "Escape") {
      event.stopPropagation();
      onRequestClose();
      return;
    }
    if (sheetRef.current) wrapTab(event, sheetRef.current, titleRef.current);
  }

  const primaryLabel = !chosen
    ? copy.route.choose
    : toIsHome
      ? copy.route.continueHome(chosen.price)
      : copy.route.primary(copy.route.verb[chosen.mode], chosen.price);
  // To Bergen the primary only swaps the content; elsewhere it commits.
  // Either way it needs a way to commit (#73 review).
  const primaryEnabled = chosen !== undefined && onConfirm !== undefined;
  const preview = chosen ? previewOf(chosen.mode) : null;

  function onPrimary() {
    if (!chosen) return;
    if (toIsHome) setView("home");
    else onConfirm?.(chosen.mode);
  }

  const closeButton = (
    <button
      type="button"
      className={controls.iconButton}
      aria-label={copy.route.close}
      onClick={onRequestClose}
    >
      <Icon name="close" size={22} />
    </button>
  );

  if (showCall) {
    return (
      <div className={styles.layer}>
        <div
          className={styles.scrim}
          aria-hidden="true"
          onClick={onRequestClose}
        />
        <div
          ref={sheetRef}
          className={styles.sheet}
          role="dialog"
          aria-modal="true"
          aria-labelledby={titleId}
          data-view="call-home"
          // EC5: focusable, so a click on its text keeps focus in the sheet,
          // and Esc and Tab still reach onKeyDown (as PolaroidSheet).
          tabIndex={-1}
          onKeyDown={onKeyDown}
        >
          <div className={styles.header}>
            <span />
            {closeButton}
          </div>
          <CallHome
            status={callHome.status}
            daysUsed={daysUsed}
            daysTotal={daysTotal}
            stamps={callHome.stamps}
            goalStamps={goalStamps}
            homeName={callHome.homeName}
            money={money}
            titleId={titleId}
            titleRef={titleRef}
            onConfirm={callHome.onConfirm}
            onNotNow={() => setView("route")}
          />
        </div>
      </div>
    );
  }

  if (showHome) {
    return (
      <div className={styles.layer}>
        <div
          className={styles.scrim}
          aria-hidden="true"
          onClick={onRequestClose}
        />
        <div
          ref={sheetRef}
          className={styles.sheet}
          role="dialog"
          aria-modal="true"
          aria-labelledby={titleId}
          // EC5: focusable, so a click on its text keeps focus in the sheet,
          // and Esc and Tab still reach onKeyDown (as PolaroidSheet).
          tabIndex={-1}
          onKeyDown={onKeyDown}
        >
          <div className={styles.header}>
            <span />
            {closeButton}
          </div>
          <TravelHome
            option={chosen}
            preview={previewOf(chosen.mode)}
            fromName={fromName}
            stamps={stamps}
            goalStamps={goalStamps}
            money={money}
            daysUsed={daysUsed}
            daysTotal={daysTotal}
            titleId={titleId}
            titleRef={titleRef}
            onConfirm={() => onConfirm?.(chosen.mode)}
            onNotNow={() => setView("route")}
          />
        </div>
      </div>
    );
  }

  return (
    <div className={styles.layer}>
      <div
        className={styles.scrim}
        aria-hidden="true"
        onClick={onRequestClose}
      />
      <div
        ref={sheetRef}
        className={styles.sheet}
        role="dialog"
        aria-modal="true"
        aria-labelledby={titleId}
        // EC5: focusable, so a click on its text keeps focus in the sheet,
        // and Esc and Tab still reach onKeyDown (as PolaroidSheet).
        tabIndex={-1}
        onKeyDown={onKeyDown}
      >
        <div className={styles.header}>
          <div>
            <h2
              id={titleId}
              ref={titleRef}
              tabIndex={-1}
              className={styles.title}
            >
              {copy.route.header(fromName, toName)}
            </h2>
            {!toIsHome && (
              <p className={styles.status}>
                {toStamped
                  ? copy.route.stamped(toName)
                  : copy.route.notStamped(toName)}
              </p>
            )}
          </div>
          {closeButton}
        </div>

        <fieldset className={styles.options}>
          <legend className={controls.visuallyHidden}>
            {copy.route.options}
          </legend>
          {route.options.map((option) => {
            const reason = reasonText(option, money, daysTotal);
            const warningId = `${id}-${option.mode}-warning`;
            const rowClass = [
              styles.row,
              !option.available && styles.unavailable,
              selected === option.mode && styles.selected,
            ]
              .filter(Boolean)
              .join(" ");
            return (
              <label
                key={option.mode}
                className={rowClass}
                data-mode={option.mode}
              >
                <input
                  type="radio"
                  name={`${id}-mode`}
                  value={option.mode}
                  className={controls.visuallyHidden}
                  checked={selected === option.mode}
                  disabled={!option.available}
                  aria-disabled={!option.available || undefined}
                  aria-describedby={
                    option.homeUnreachable ? warningId : undefined
                  }
                  onChange={() => setSelected(option.mode)}
                />
                <span className={styles.mark} aria-hidden="true">
                  {option.available ? (
                    <span className={styles.radio} />
                  ) : (
                    <Icon name="block" size={20} />
                  )}
                </span>
                <Icon
                  name={option.mode}
                  size={22}
                  className={styles.modeIcon}
                />
                <span className={styles.body}>
                  <span className={styles.mode}>
                    {copy.route.modeName[option.mode]}
                  </span>
                  <span className={styles.meta}>
                    {copy.route.row(
                      option.days,
                      dayLabel(option.arrivalDay, daysTotal),
                    )}
                  </span>
                  {reason && <span className={styles.reason}>{reason}</span>}
                  {option.homeUnreachable && (
                    <span id={warningId} className={styles.warning}>
                      <Icon name="warning" size={16} />
                      {copy.route.warning}
                    </span>
                  )}
                </span>
                <span className={styles.price}>
                  {copy.route.price(option.price)}
                </span>
              </label>
            );
          })}
        </fieldset>

        {noneFits && (
          <p className={styles.noneFits}>
            {copy.route.noneFits(fromName, money)}
          </p>
        )}

        {callHome ? (
          <button
            type="button"
            className={styles.secondary}
            onClick={() => setView("call")}
          >
            <Icon name="phone" size={18} className={styles.modeIcon} />
            {copy.call.primary}
          </button>
        ) : (
          <button
            type="button"
            className={controls.primary}
            aria-disabled={!primaryEnabled || undefined}
            onClick={() => {
              if (primaryEnabled) onPrimary();
            }}
          >
            {primaryLabel}
          </button>
        )}
        {preview && !toIsHome && (
          <p className={styles.consequence}>
            {copy.route.consequence(
              toName,
              dayLabel(preview.daysUsedAfter, daysTotal),
              preview.moneyAfter,
            )}
          </p>
        )}
      </div>
    </div>
  );
}
