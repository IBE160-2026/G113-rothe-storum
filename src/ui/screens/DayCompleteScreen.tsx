// Day complete (Story 2.4; FR-10, FR-22, UX-DR6, UX-DR7; EXPERIENCE → Day
// complete, Motion → Stamp lands, Copy → dc.*; DESIGN → Day complete; mockup
// city-day CD2). Shown after an accepted `spendCityDay`. Everything comes from
// the game state before and after the city day, which the rules decided:
// - First city day here (a new stamp): the 96 px stamp lands (at most 600 ms,
//   skipped with reduced motion, `aria-hidden`); the focused headline
//   announces it. Repeat visit: no stamp moment and the repeat copy.
// - The summary card: spent today (the stay from cityDayStatus() before the
//   day, plus the new album entries' prices), money left, the day now.
// - "New in album": one Polaroid per new album entry, which opens the
//   Polaroid sheet; omitted when no sight was chosen.
// Not here: "View album" opens the Passport (Story 2.5); the stamp's rest
// angle from `stampAngle` (#78 part 2, Christian).
import { useEffect, useRef } from "react";
import { useContent } from "../../app/content";
import { cityDayStatus, daysRemaining, daysTotal } from "../../rules/queries";
import type { GameState } from "../../rules/types";
import { Polaroid, resolveAlbumEntry } from "../components/Polaroid";
import { Stamp } from "../components/Stamp";
import { StatusBar } from "../components/StatusBar";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import { usePolaroidSheet } from "../hooks/usePolaroidSheet";
import controls from "../styles/controls.module.css";
import styles from "./DayCompleteScreen.module.css";

interface Props {
  /** The game state before the city day. */
  before: GameState;
  /** The game state after it. */
  game: GameState;
  /** "Back to the map". */
  onDone: () => void;
}

export function DayCompleteScreen({ before, game, onDone }: Props) {
  const content = useContent();
  const headingRef = useRef<HTMLHeadingElement>(null);
  const polaroid = usePolaroidSheet();

  useEffect(() => {
    headingRef.current?.focus();
    const previous = document.title;
    document.title = copy.dayComplete.pageTitle;
    return () => {
      document.title = previous;
    };
  }, []);

  const destination = content.destinations.find((d) => d.id === game.position);
  if (destination === undefined) return null;
  const city = destination.name;
  const goal = content.config.goalStamps;
  const stamps = game.stamps.length;
  const firstDay = stamps > before.stamps.length;
  const stay = cityDayStatus(before, content).stayPrice ?? 0;
  const newEntries = game.album.slice(before.album.length);
  const prints = newEntries
    .map((entry) => ({ entry, print: resolveAlbumEntry(entry, content) }))
    .filter((p) => p.print !== null);
  const sights = prints.map(({ print }) => ({
    name: print?.sight.name ?? "",
    price: print?.sight.price ?? 0,
  }));
  const total = daysTotal(game, content);

  return (
    <>
      <main className={styles.screen} inert={polaroid.isOpen}>
        <StatusBar game={game} />

        <div className={styles.landed}>
          {firstDay && (
            <div className={styles.stamp} aria-hidden="true">
              <Stamp
                code={destination.iata}
                label={copy.dayComplete.titleFirst(city)}
                size={96}
              />
            </div>
          )}
          <p className={styles.eyebrow}>
            {firstDay
              ? copy.dayComplete.eyebrowFirst(city)
              : copy.dayComplete.eyebrowRepeat}
          </p>
          <h1 ref={headingRef} tabIndex={-1} className={styles.title}>
            {firstDay
              ? copy.dayComplete.titleFirst(city)
              : copy.dayComplete.titleRepeat(city)}
            {firstDay && (
              <span className={controls.visuallyHidden}>
                {copy.dayComplete.titleFirstSr(city, stamps, goal)}
              </span>
            )}
          </h1>
          <p className={styles.lede}>
            {!firstDay
              ? copy.dayComplete.ledeRepeat
              : stamps >= goal
                ? copy.dayComplete.ledeFifth(goal)
                : copy.dayComplete.ledeFirst(stamps, goal)}
          </p>
        </div>

        <dl className={styles.summary}>
          <div className={styles.row}>
            <dt>
              {copy.dayComplete.spent}
              <small>{copy.dayComplete.spentDetail(stay, sights)}</small>
            </dt>
            <dd>{copy.dayComplete.amount(before.money - game.money)}</dd>
          </div>
          <div className={styles.row}>
            <dt>{copy.dayComplete.moneyLeft}</dt>
            <dd>{copy.dayComplete.amount(game.money)}</dd>
          </div>
          <div className={styles.row}>
            <dt>
              {copy.dayComplete.now}
              <small>
                {copy.dayComplete.daysLeft(daysRemaining(game, content))}
              </small>
            </dt>
            <dd>{copy.dayComplete.day(dayLabel(game.daysUsed, total))}</dd>
          </div>
        </dl>

        {prints.length > 0 && (
          <section
            className={styles.album}
            aria-labelledby="day-complete-album"
          >
            <h2 id="day-complete-album" className={styles.eyebrow}>
              {copy.dayComplete.newInAlbum}
            </h2>
            <div className={styles.prints}>
              {prints.map(({ entry, print }, i) =>
                print === null ? null : (
                  <Polaroid
                    key={entry.id}
                    {...print}
                    size="dayComplete"
                    tilt={i % 2 === 0 ? "left" : "right"}
                    onOpen={(el) => polaroid.open(entry, el)}
                  />
                ),
              )}
            </div>
          </section>
        )}

        <div className={styles.foot}>
          <button type="button" className={controls.primary} onClick={onDone}>
            {copy.dayComplete.backToMap}
          </button>
        </div>
      </main>
      {polaroid.sheet}
    </>
  );
}
