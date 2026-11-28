// City day (Story 2.4; FR-8, FR-10, FR-21, UX-DR1, UX-DR6, UX-DR7;
// EXPERIENCE → City day, Sight card, Running total, Copy → cityday.*; DESIGN →
// Sight card, Running total; mockup city-day CD1, CD1b, CD2b).
// - The stay is always part of the day; up to 2 sights are toggled into a
//   draft. The total, the money after, each sight's availability and reason
//   come from cityDayPlan() for the current draft (AD-3); the home warning
//   from cityDayStatus() (FR-8, Decision M), and it never blocks.
// - Nothing is charged before "End the day": the draft is local UI state, and
//   only `onEnd` leads to `spendCityDay` (the caller dispatches, AD-2).
//   "‹ Map" discards the draft.
// - A sight already in the album is an "in your album" line, not a toggle;
//   it opens its Polaroid sheet for free (FR-22, Decision G).
// - The running total is a polite live region (EXPERIENCE → Announcements).
// Not here: "Money's tight" (cityday.tight needs a rules query for the
// cheapest fare out, spec-2-4), the full passport cover (Top stack; the
// existing StatusBar strip is used), the [EXT] end-of-day choice.
import { useEffect, useRef, useState } from "react";
import { useContent } from "../../app/content";
import { cityDayPlan, cityDayStatus, daysTotal } from "../../rules/queries";
import type { GameState, SightPlanView } from "../../rules/types";
import { Icon } from "../components/Icon";
import { sightImageUrl } from "../components/Polaroid";
import { StatusBar } from "../components/StatusBar";
import { copy } from "../copy";
import { usePolaroidSheet } from "../hooks/usePolaroidSheet";
import controls from "../styles/controls.module.css";
import styles from "./CityDayScreen.module.css";

interface Props {
  game: GameState;
  /** "‹ Map": back to the Map, nothing charged. */
  onBack: () => void;
  /** "End the day" with the chosen sights; the caller dispatches. */
  onEnd: (sightIds: string[]) => void;
}

function sightReason(view: SightPlanView): string | null {
  if (view.available || view.selected) return null;
  return view.reason === "NOT_ENOUGH_MONEY"
    ? copy.cityDay.sightUnavailable(view.moneyLeft)
    : copy.cityDay.unavailable;
}

export function CityDayScreen({ game, onBack, onEnd }: Props) {
  const content = useContent();
  const headingRef = useRef<HTMLHeadingElement>(null);
  const [selected, setSelected] = useState<string[]>([]);
  const polaroid = usePolaroidSheet();

  useEffect(() => {
    headingRef.current?.focus();
  }, []);

  const destination = content.destinations.find((d) => d.id === game.position);
  if (destination === undefined) return null;
  const city = destination.name;
  const plan = cityDayPlan(game, selected, content);
  const status = cityDayStatus(game, content);
  const stamped = game.stamps.some((s) => s.id === destination.id);
  const total = daysTotal(game, content);
  const sightOf = (id: string) => content.sights.find((s) => s.id === id);
  const chosen = plan.sights
    .filter((v) => v.selected && !v.inAlbum)
    .map((v) => sightOf(v.id))
    .filter((s) => s !== undefined);
  // `{day}` format rule: min(daysUsed + 1, N). A core city day is one day
  // (FR-8); the plan has no day field yet (spec-2-4, deviation).
  const dayBefore = Math.min(game.daysUsed + 1, total);
  const dayAfter = Math.min(game.daysUsed + 2, total);

  function toggle(view: SightPlanView) {
    if (view.selected) {
      setSelected((ids) => ids.filter((id) => id !== view.id));
    } else if (view.available) {
      setSelected((ids) => [...ids, view.id]);
    }
  }

  return (
    <>
      <main className={styles.screen} inert={polaroid.isOpen}>
        <div className={styles.top}>
          <button
            type="button"
            className={`${controls.textLink} ${styles.back}`}
            onClick={onBack}
          >
            <span aria-hidden="true">‹</span>
            {copy.cityDay.back}
          </button>
          <StatusBar game={game} />
        </div>

        <div className={styles.page}>
          <p className={styles.eyebrow}>{copy.cityDay.eyebrow}</p>
          <h1 ref={headingRef} tabIndex={-1} className={styles.title}>
            {stamped
              ? copy.cityDay.titleRepeat(city)
              : copy.cityDay.title(city)}
          </h1>
          {stamped && <p className={styles.note}>{copy.cityDay.repeatLine}</p>}

          <div className={styles.stay}>
            <span>
              {copy.cityDay.stay}
              <small>{copy.cityDay.stayNote}</small>
            </span>
            {plan.stay !== null && <b>{copy.cityDay.price(plan.stay)}</b>}
          </div>

          {status.homeUnreachable && (
            <p className={styles.warning}>
              <Icon name="warning" size={16} />
              {copy.cityDay.warning}
            </p>
          )}

          <div className={styles.section}>
            <h2 className={styles.eyebrow}>{copy.cityDay.sights}</h2>
            <span>{copy.cityDay.sightsNote}</span>
          </div>
          <ul className={styles.sights}>
            {plan.sights.map((view) => {
              const sight = sightOf(view.id);
              if (sight === undefined) return null;
              if (view.inAlbum) {
                const entry = game.album.find((e) => e.id === view.id);
                return (
                  <li key={view.id}>
                    <button
                      type="button"
                      className={`${styles.card} ${styles.albumLine}`}
                      aria-label={copy.cityDay.inAlbumOpen(sight.name)}
                      aria-haspopup="dialog"
                      onClick={(event) => {
                        if (entry) polaroid.open(entry, event.currentTarget);
                      }}
                    >
                      <img src={sightImageUrl(sight)} alt="" />
                      <span>{copy.cityDay.inAlbum(sight.name)}</span>
                    </button>
                  </li>
                );
              }
              const reason = sightReason(view);
              const unavailable = reason !== null;
              const reasonId = `sight-${view.id}-reason`;
              return (
                <li
                  key={view.id}
                  className={`${styles.card} ${unavailable ? styles.na : ""} ${view.selected ? styles.on : ""}`}
                >
                  <img src={sightImageUrl(sight)} alt="" />
                  <div className={styles.body}>
                    <div className={styles.head}>
                      <h3>{sight.name}</h3>
                      <span className={styles.price}>
                        {copy.cityDay.price(sight.price)}
                      </span>
                    </div>
                    {reason ? (
                      <p id={reasonId} className={styles.reason}>
                        <Icon name="block" size={14} />
                        {reason}
                      </p>
                    ) : (
                      <p className={styles.fact}>{sight.fact}</p>
                    )}
                    <button
                      type="button"
                      className={styles.toggle}
                      aria-pressed={view.selected}
                      aria-label={copy.cityDay.toggleLabel(
                        sight.name,
                        sight.price,
                      )}
                      aria-disabled={unavailable || undefined}
                      aria-describedby={reason ? reasonId : undefined}
                      onClick={() => toggle(view)}
                    >
                      {view.selected ? copy.cityDay.added : copy.cityDay.add}
                    </button>
                  </div>
                </li>
              );
            })}
          </ul>
        </div>

        {plan.stay !== null &&
          plan.total !== null &&
          plan.moneyAfter !== null && (
            <div className={styles.total}>
              <p className={styles.sum}>
                <span>
                  {copy.cityDay.sum(
                    plan.stay,
                    chosen.map((s) => ({ name: s.name, price: s.price })),
                  )}
                </span>
                <b>{copy.cityDay.price(plan.total)}</b>
              </p>
              <p className={controls.visuallyHidden} aria-live="polite">
                {copy.cityDay.totalLive(plan.total, plan.moneyAfter)}
              </p>
              <div className={styles.beforeAfter}>
                <p
                  className={styles.box}
                  aria-label={copy.cityDay.moneyAfter(
                    game.money,
                    plan.moneyAfter,
                  )}
                >
                  <Icon name="coin" size={16} />
                  <span className={styles.from}>
                    {copy.cityDay.price(game.money)}
                  </span>
                  <span aria-hidden="true">→</span>
                  <b>{copy.cityDay.price(plan.moneyAfter)}</b>
                </p>
                <p
                  className={styles.box}
                  aria-label={copy.cityDay.dayAfter(dayBefore, dayAfter, total)}
                >
                  <Icon name="calendar" size={16} />
                  <span className={styles.from}>
                    {copy.cityDay.day(dayBefore)}
                  </span>
                  <span aria-hidden="true">→</span>
                  <b>{copy.cityDay.day(dayAfter)}</b>
                  <span className={styles.from}>
                    {copy.cityDay.ofTotal(total)}
                  </span>
                </p>
              </div>
              <button
                type="button"
                className={controls.primary}
                aria-disabled={!plan.ok || undefined}
                onClick={() => {
                  if (plan.ok) onEnd(selected);
                }}
              >
                {copy.cityDay.endDay(plan.total)}
              </button>
            </div>
          )}
      </main>
      {polaroid.sheet}
    </>
  );
}
