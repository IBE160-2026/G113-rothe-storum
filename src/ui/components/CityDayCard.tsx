// City-day card on the Map (Story 2.3, decision A by Thomas 2026-11-28;
// EXPERIENCE → Component Patterns → City-day card, Copy → map.card,
// map.card.repeat, map.card.unavailable; DESIGN → City-day card). Shown at a
// destination, never at home. "Plan the day" opens City day (Story 2.4; the
// caller decides), "About {city}" reopens the Arrival fact card in read mode
// (FR-5). When the city day is unavailable (FR-8), "Plan the day" is
// unavailable with its reason. Availability, reason and price come from
// `cityDayStatus()` (AD-3); "stamped" is the game state.
// Story 3.2: while FR-12 holds (`callHomeStatus().offered`, decided by the
// caller), a secondary "Call home" button with a phone icon reopens the Call
// home sheet (DESIGN → City-day card, Call home variant); the button is
// passed so focus can return to it.
// Story 5.3 (FR-15; EXPERIENCE → City-day card [EXT], State Patterns → Work
// unavailable; DESIGN → City-day card, Work variant): after a city day here
// in a city with work, the card is the "Work a shift" offer: the meta line
// from `shiftStatus()`, "No stay cost on a work day", `button-small` "Start a
// shift" ("Continue the shift" while one is open), the `text-link` "Plan
// another day · {price}" and the reason when no shift can start. Before a
// city day here "Plan the day" stays primary, with "Spend a city day here
// first to find work." as a hint; a city without work adds "No work in
// {city} on this trip." after a city day there (D3). Without `shift` (no
// work rules wired) the card is the core card.
import type { CityDayStatus, ShiftStatus } from "../../rules/types";
import { cityDayReason } from "../cityDayReason";
import { copy } from "../copy";
import { workReason } from "../workReason";
import controls from "../styles/controls.module.css";
import styles from "./CityDayCard.module.css";
import { Icon } from "./Icon";

interface Props {
  city: string;
  /** From `cityDayStatus(state, content)`; `stayPrice` is set away from home. */
  cityDay: CityDayStatus;
  stamped: boolean;
  /** Current money, for the "you have" part of the reason. */
  money: number;
  onPlanDay?: () => void;
  /** Reopens the fact card; the button is passed so focus can return to it. */
  onAbout: (opener: HTMLButtonElement) => void;
  /** Set only while call home is offered: shows the "Call home" button. */
  onCallHome?: (opener: HTMLButtonElement) => void;
  /** [EXT] From `shiftStatus(state, content)` (Story 5.3). */
  shift?: ShiftStatus;
  /** [EXT] City days spent here in this journey (game state). */
  cityDaysHere?: number;
  /** [EXT] Questions answered here in this journey (game state). */
  answeredHere?: number;
  /** [EXT] Days a shift costs (`content.config.work.daysPerShift`). */
  daysPerShift?: number;
  /** [EXT] "Start a shift" / "Continue the shift". */
  onStartShift?: () => void;
}

export function CityDayCard({
  city,
  cityDay,
  stamped,
  money,
  onPlanDay,
  onAbout,
  onCallHome,
  shift,
  cityDaysHere = 0,
  answeredHere = 0,
  daysPerShift = 1,
  onStartShift,
}: Props) {
  if (cityDay.stayPrice === null) return null;
  const reason = cityDayReason(cityDay, money);
  const callHomeButton = onCallHome && (
    <button
      type="button"
      className={styles.secondary}
      aria-haspopup="dialog"
      onClick={(event) => onCallHome(event.currentTarget)}
    >
      <Icon name="phone" size={18} className={styles.hintIcon} />
      {copy.map.card.callHome}
    </button>
  );
  const aboutLink = (
    <button
      type="button"
      className={controls.textLink}
      aria-haspopup="dialog"
      onClick={(event) => onAbout(event.currentTarget)}
    >
      {copy.map.card.about(city)}
    </button>
  );

  // Work here: a question sequence and a city day spent here (or a shift
  // already open). Every other reason keeps the core card.
  const workHere =
    shift !== undefined &&
    (shift.open ||
      (cityDaysHere > 0 &&
        shift.reason !== "NO_WORK_HERE" &&
        shift.reason !== "NO_CITY_DAY_HERE"));
  if (shift !== undefined && workHere) {
    const shiftReason = workReason(shift, city, answeredHere);
    return (
      <section
        className={styles.card}
        aria-labelledby="city-day-card-title"
        data-variant="work"
      >
        <p className={styles.eyebrow}>{copy.map.card.eyebrow(city)}</p>
        <h2 id="city-day-card-title" className={styles.title}>
          {copy.work.title}
        </h2>
        <p className={styles.meta}>
          {copy.work.meta(daysPerShift, shift.questionsPerShift, shift.maxPay)}
        </p>
        <p className={styles.hint}>
          <Icon name="coin" size={16} className={styles.hintIcon} />
          {copy.work.noStay}
        </p>
        {shift.homeUnreachable && (
          <p id="city-day-card-warning" className={styles.warning}>
            <Icon name="warning" size={16} className={styles.hintIcon} />
            {copy.cityDay.warning}
          </p>
        )}
        <div className={styles.actions}>
          <button
            type="button"
            className={styles.small}
            aria-disabled={!shift.available || undefined}
            aria-describedby={
              shiftReason
                ? "city-day-card-reason"
                : shift.homeUnreachable
                  ? "city-day-card-warning"
                  : undefined
            }
            onClick={() => {
              if (shift.available) onStartShift?.();
            }}
          >
            {shift.open ? copy.work.continue : copy.work.start}
          </button>
          {!shift.open && (
            <button
              type="button"
              className={controls.textLink}
              aria-disabled={!cityDay.available || undefined}
              aria-describedby={reason ? "city-day-card-day-reason" : undefined}
              onClick={() => {
                if (cityDay.available) onPlanDay?.();
              }}
            >
              {copy.work.planAnother(cityDay.stayPrice)}
            </button>
          )}
          {aboutLink}
        </div>
        {shiftReason && (
          <p id="city-day-card-reason" className={styles.reason}>
            {shiftReason}
          </p>
        )}
        {!shift.open && reason && (
          <p id="city-day-card-day-reason" className={styles.reason}>
            {reason}
          </p>
        )}
        {callHomeButton}
      </section>
    );
  }

  // Story 5.3: before a city day here, or in a city without work after one.
  const workHint =
    shift === undefined
      ? null
      : shift.reason === "NO_CITY_DAY_HERE"
        ? copy.work.unavailable.noCityDay
        : shift.reason === "NO_WORK_HERE" && cityDaysHere > 0
          ? copy.work.unavailable.noWork(city)
          : null;

  return (
    <section className={styles.card} aria-labelledby="city-day-card-title">
      <p className={styles.eyebrow}>{copy.map.card.eyebrow(city)}</p>
      <h2 id="city-day-card-title" className={styles.title}>
        {copy.map.card.title(city, cityDay.stayPrice)}
      </h2>
      <p className={styles.hint}>
        <Icon name="stamp" size={16} className={styles.hintIcon} />
        {stamped
          ? copy.map.card.hintRepeat(city)
          : copy.map.card.hintFirst(city)}
      </p>
      <div className={styles.actions}>
        <button
          type="button"
          className={styles.small}
          aria-disabled={!cityDay.available || undefined}
          aria-describedby={reason ? "city-day-card-reason" : undefined}
          onClick={() => {
            if (cityDay.available) onPlanDay?.();
          }}
        >
          {copy.map.card.planDay}
        </button>
        {aboutLink}
      </div>
      {reason && (
        <p id="city-day-card-reason" className={styles.reason}>
          {reason}
        </p>
      )}
      {workHint && (
        <p className={styles.reason} data-work-hint="">
          {workHint}
        </p>
      )}
      {callHomeButton}
    </section>
  );
}
